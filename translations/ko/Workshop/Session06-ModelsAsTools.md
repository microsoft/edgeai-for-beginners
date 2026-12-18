# 세션 6: Foundry Local – 모델을 도구로 활용하기

## 개요

모델을 로컬 AI 운영 계층 내에서 조합 가능한 도구로 활용합니다. 이 세션에서는 여러 특화 SLM/과 LLM 호출을 연결하고, 작업을 선택적으로 라우팅하며, 애플리케이션에 통합된 SDK 인터페이스를 제공하는 방법을 살펴봅니다. 경량 모델 라우터와 작업 플래너를 만들고 앱 스크립트에 통합한 다음, 프로덕션 워크로드를 위해 Azure AI Foundry로 확장하는 경로를 개략적으로 설명합니다.

## 학습 목표

- <strong>개념화</strong> 선언된 기능을 갖춘 원자적 도구로서의 모델
- <strong>라우팅</strong> 의도에 따른 요청 / 휴리스틱 점수화
- <strong>연결</strong> 여러 단계 작업 전반의 출력 (분해 → 해결 → 개선)
- <strong>통합</strong> 다운스트림 애플리케이션을 위한 통합 클라이언트 API
- <strong>확장</strong> 설계를 클라우드로 (동일한 OpenAI 호환 계약)

## 사전 준비 사항

- 세션 1~5 완료
- 여러 로컬 모델 캐시 (예: `phi-4-mini`, `qwen2.5-coder-0.5b`, `qwen2.5-0.5b`)

### 크로스 플랫폼 환경 스니펫

Windows PowerShell:
```powershell
py -m venv .venv
 .\.venv\Scripts\Activate.ps1
pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

macOS / Linux:
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

원격/macOS에서 VM 서비스에 액세스:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## 데모 진행 순서 (30분)

### 1. 도구 기능 선언 (5분)

생성 `samples/06-tools/models_catalog.py`:

```python
CATALOG = {
  "phi-4-mini": {
    "capabilities": ["general", "reasoning", "summarize"],
    "priority": 2
  },
  "qwen2.5-coder-0.5b": {
    "capabilities": ["code", "refactor", "explain_code"],
    "priority": 1
  },
  "qwen2.5-0.5b": {
    "capabilities": ["fast", "classification", "lightweight"],
    "priority": 3
  }
}
```

### 2. 의도 감지 및 라우팅 (8분)

생성 `samples/06-tools/router.py`:

```python
#!/usr/bin/env python3
"""Model-as-tool router using Foundry Local OpenAI-compatible endpoint."""
from openai import OpenAI
from models_catalog import CATALOG
import re

client = OpenAI(base_url="http://localhost:<port>/v1", api_key="not-needed")

INTENT_RULES = [
  (re.compile(r"code|function|refactor|bug|optimi", re.I), "code"),
  (re.compile(r"summari|abstract|tl;dr", re.I), "summarize"),
  (re.compile(r"classif|label|category", re.I), "classification"),
]

def detect_intent(prompt: str) -> str:
    for pat, intent in INTENT_RULES:
        if pat.search(prompt):
            return intent
    return "general"

def select_model(intent: str) -> str:
    # Score catalog: capability match first, then priority
    scored = []
    for name, meta in CATALOG.items():
        caps = meta["capabilities"]
        match = intent in caps
        scored.append((name, match, meta["priority"]))
    # Sort: match True first, then lowest priority value
    scored.sort(key=lambda t: (not t[1], t[2]))
    return scored[0][0]

def run(prompt: str):
    intent = detect_intent(prompt)
    model = select_model(intent)
    messages = [{"role": "user", "content": prompt}]
    max_tokens = 400
    if "qwen3" in model.casefold():
        # Ask Qwen3 for a direct answer and leave room for visible text.
        messages[0]["content"] += "\n/no_think"
        max_tokens = max(max_tokens, 512)

    resp = client.chat.completions.create(
        model=model,
        messages=messages,
        max_tokens=max_tokens,
        temperature=0.5
    )
    choice = resp.choices[0]
    output = choice.message.content or ""
    if choice.finish_reason == "length":
        print("[WARN] The response may be incomplete because it reached its output limit.")
    elif not output.strip():
        print("[WARN] The model returned no visible answer.")
    return {"intent": intent, "model": model, "output": output}

if __name__ == "__main__":
    tests = [
        "Refactor this Python function for readability",
        "Summarize the importance of local AI governance",
        "Classify this feedback: 'The UI is slow and confusing'"
    ]
    for t in tests:
        r = run(t)
        print(f"Prompt: {t}\nModel: {r['model']} (intent={r['intent']})\nOutput: {r['output'][:160]}...\n")
```

### 3. 여러 단계 작업 연결 (7분)

생성 `samples/06-tools/pipeline.py`:

```python
#!/usr/bin/env python3
"""Multi-step pipeline: plan -> solve -> refine using specialized models."""
from openai import OpenAI
from router import detect_intent, select_model

client = OpenAI(base_url="http://localhost:<port>/v1", api_key="not-needed")

def chat(model, content, temp=0.4):
    r = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": content}],
        max_tokens=350,
        temperature=temp
    )
    return r.choices[0].message.content

def pipeline(task: str):
    plan_model = select_model("general")
    plan = chat(plan_model, f"Break the task into 3 ordered steps. Task: {task}")
    steps = [s for s in plan.split('\n') if s.strip()][:3]
    outputs = []
    for step in steps:
        intent = detect_intent(step)
        model = select_model(intent)
        out = chat(model, step)
        outputs.append((step, model, out))
    refine_model = select_model("summarize")
    combined = '\n'.join(o[2] for o in outputs)
    refined = chat(refine_model, f"Condense results into a cohesive answer:\n{combined}")
    return {"plan": plan, "steps": outputs, "final": refined}

if __name__ == '__main__':
    result = pipeline("Generate a refactored version of a slow Python loop and summarize performance gains.")
    print("PLAN:\n", result['plan'])
    print("FINAL:\n", result['final'][:400])
```

### 4. 시작 프로젝트 조정 `06-models-as-tools` (5분)

개선 사항:
- 스트리밍 토큰 지원 추가 (점진적 UI 업데이트)
- 신뢰도 점수화 추가: 어휘 중복 또는 프롬프트 기준표
- 추적 JSON 내보내기 (의도 → 모델 → 지연 시간 → 토큰 사용량)
- 반복되는 하위 단계에 캐시 재사용 구현

### 5. Azure 확장 경로 (5분)

| 계층 | 로컬 (Foundry) | 클라우드 (Azure AI Foundry) | 전환 전략 |
|-------|-----------------|--------------------------|---------------------|
| 라우팅 | 휴리스틱 Python | 지속형 마이크로서비스 | 컨테이너화 및 API 배포 |
| 모델 | 캐시된 SLM | 관리형 배포 | 로컬 이름을 배포 ID에 매핑 |
| 관측 가능성 | CLI 통계/수동 | 중앙 집중식 로깅 및 메트릭 | 구조화된 추적 이벤트 추가 |
| 보안 | 로컬 호스트만 | Azure 인증 / 네트워킹 | 비밀에 키 자격 증명 모음 도입 |
| 비용 | 장치 리소스 | 사용량 기준 과금 | 예산 가드레일 추가 |

## 검증 체크리스트

```powershell
foundry run phi-4-mini
foundry run qwen2.5-coder-0.5b
python samples/06-tools/router.py
python samples/06-tools/pipeline.py
```

의도 기반 모델 선택과 최종 개선 출력이 예상됩니다.

## 문제 해결

| 문제 | 원인 | 해결 방법 |
|---------|-------|-----|
| 모든 작업이 같은 모델로 라우팅됨 | 규칙이 약함 | 정규식 집합 보강 INTENT_RULES 정규식 집합 |
| 파이프라인이 중간 단계에서 실패함 | 모델이 로드되지 않음 | 실행 `foundry run <model>` |
| 출력의 응집도가 낮음 | 개선 단계가 없음 | 요약 단계 추가/검증 단계 |

## 참고 자료

- Foundry Local SDK: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- Azure AI Foundry 문서: https://learn.microsoft.com/azure/ai-foundry
- 프롬프트 품질 패턴: 세션 2 참조

---

**세션 시간**: 30분  
<strong>난이도</strong>: 전문가

## 샘플 시나리오 및 워크숍 매핑

| 워크숍 스크립트 / 노트북 | 시나리오 | 목표 | 데이터 세트 / 카탈로그 출처 |
|------------------------------|----------|-----------|---------------------------|
| `samples/session06/models_router.py` / `notebooks/session06_models_router.ipynb` | 다양한 의도 프롬프트를 처리하는 개발자 어시스턴트 (리팩터링, 요약, 분류) | 휴리스틱 의도 → 토큰 사용량에 따른 모델 별칭 라우팅 | 인라인 `CATALOG` + 정규식 `RULES` |
| `samples/session06/models_pipeline.py` / `notebooks/session06_models_pipeline.ipynb` | 복잡한 코딩 지원 작업을 위한 다단계 계획 및 개선 | 분해 → 특화된 실행 → 요약 개선 단계 | 동일 `CATALOG`; 계획 출력에서 단계를 도출 |

### 시나리오 설명
엔지니어링 생산성 도구가 다양한 작업을 받습니다. 코드 리팩터링, 아키텍처 메모 요약, 피드백 분류 등이 이에 해당합니다. 지연 시간과 리소스 사용량을 최소화하기 위해 소형 범용 모델이 계획과 요약을 수행하고, 코드 특화 모델이 리팩터링을 처리하며, 경량 분류 지원 모델이 피드백에 레이블을 지정합니다. 파이프라인 스크립트는 연결과 개선을 보여 주며, 라우터 스크립트는 적응형 단일 프롬프트 라우팅을 분리해 보여 줍니다.

### 카탈로그 스냅샷
```python
CATALOG = {
    "phi-4-mini": {"capabilities": ["general", "summarize"], "priority": 2},
    "qwen2.5-coder-0.5b": {"capabilities": ["code", "refactor"], "priority": 1},
    "qwen2.5-0.5b": {"capabilities": ["classification", "fast"], "priority": 3}
}
```

### 테스트 프롬프트 예시
```json
[
    "Refactor this Python function for readability",
    "Summarize the importance of small language models",
    "Classify this feedback: The UI is slow but pretty",
    "Generate a refactored version of a slow Python loop and summarize performance gains."
]
```

### 추적 확장 (선택 사항)
단계별 추적 JSON 줄 추가 `models_pipeline.py`:
```python
trace.append({
    "step": step_idx,
    "intent": intent,
    "alias": alias,
    "latency_ms": round((end-start)*1000,2),
    "tokens": getattr(usage,'total_tokens',None)
})
```

### 에스컬레이션 휴리스틱 (아이디어)
계획에 "optimize", "security"와 같은 키워드가 포함되거나 단계 길이가 > 280자 → 더 큰 모델로 에스컬레이션 (예: `gpt-oss-20b`) 해당 단계에만 적용합니다.

### 선택적 개선 사항

| 영역 | 개선 사항 | 가치 | 힌트 |
|------|-------------|-------|------|
| 캐싱 | 관리자 및 클라이언트 객체 재사용 | 지연 시간 및 오버헤드 감소 | 사용 `workshop_utils.get_client` |
| 사용량 메트릭 | 토큰 및 단계별 지연 시간 기록 | 프로파일링 및 최적화 | 라우팅된 호출마다 시간을 측정하고 추적 목록에 저장 |
| 적응형 라우팅 | 신뢰도 / 비용 고려 | 품질과 비용 간 균형 개선 | 점수화 추가: 프롬프트가 > N자이거나 정규식이 도메인과 일치하면 더 큰 모델로 에스컬레이션 |
| 동적 기능 레지스트리 | 카탈로그 핫 리로드 | 재시작이나 재배포 불필요 | 로드 `catalog.json` 런타임에 로드하고 파일 타임스탬프 감시 |
| 대체 전략 | 장애 발생 시 복원력 | 가용성 향상 | 기본 항목을 시도하고 예외 발생 시 대체 별칭 사용 |
| 스트리밍 파이프라인 | 빠른 피드백 | UX 개선 | 각 단계를 스트리밍하고 최종 개선 입력을 버퍼링 |
| 벡터 의도 임베딩 | 더 세밀한 라우팅 | 의도 정확도 향상 | 프롬프트를 임베딩하고, 클러스터링한 뒤 중심점을 기능에 매핑 |
| 추적 내보내기 | 감사 가능한 연결 과정 | 규정 준수/보고 | JSON 줄 출력: 단계, 의도, 모델, latency_ms, 토큰 |
| 비용 시뮬레이션 | 클라우드 이전 비용 추정 | 예산 계획 | 가상 비용 할당/모델별 토큰당 비용 및 작업별 합계 |
| 결정론적 모드 | 재현성 재현 | 안정적인 벤치마킹 | 환경 변수: `temperature=0`, 고정 단계 수 |

#### 추적 구조 예시

```python
trace.append({
  "step": idx,
  "intent": intent,
  "alias": alias,
  "latency_ms": round((end-start)*1000,2),
  "tokens": getattr(usage,'total_tokens',None)
})
```

#### 적응형 에스컬레이션 개요

```python
if len(prompt) > 280 or 'compliance' in prompt.lower():
    # escalate to larger reasoning model if available
    alias = 'gpt-oss-20b'
```

#### 모델 카탈로그 핫 리로드

```python
import json, time, os
CATALOG_PATH = 'catalog.json'
last_mtime = 0
def get_catalog():
    global last_mtime, CATALOG
    m = os.path.getmtime(CATALOG_PATH)
    if m != last_mtime:
        CATALOG = json.load(open(CATALOG_PATH))
        last_mtime = m
    return CATALOG
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->