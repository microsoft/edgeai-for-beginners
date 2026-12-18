# 워크숍 노트북 - 빠른 시작 가이드

## 목차

- [사전 준비 사항](#prerequisites)
- [초기 설정](#initial-setup)
- [세션 04: 모델 비교](#session-04-model-comparison)
- [세션 05: 다중 에이전트 오케스트레이터](#session-05-multi-agent-orchestrator)
- [세션 06: 의도 기반 모델 라우팅](#session-06-intent-based-model-routing)
- [환경 변수](#environment-variables)
- [일반 명령](#common-commands)

---

## 사전 준비 사항

### 1. Foundry Local 설치

**Windows:**
```bash
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**설치 확인:**
```bash
foundry --version
```

### 2. Python 종속성 설치

```bash
cd Workshop
pip install -r requirements.txt
```

또는 개별적으로 설치:
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0" numpy requests
```

---

## 초기 설정

### Foundry Local 서비스 시작

**노트북을 실행하기 전에 필요:**

```bash
# Start the service
foundry server start

# Verify it's running
foundry server status
```

예상 출력:
```
✅ Service started successfully
Endpoint: http://localhost:<port>
```

### 모델 다운로드 및 로드

노트북에서는 기본적으로 다음 모델을 사용합니다:

```bash
# Download models (first time only - may take several minutes)
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini
foundry model download qwen2.5-0.5b

# Load models into memory
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

### 설정 확인

```bash
# List loaded models
foundry model list

# Check service health
curl http://localhost:<port>/v1/models
```

---

## 세션 04: 모델 비교

### 목적
소형 언어 모델 (SLM) 대형 언어 모델 (LLM).

### 빠른 설정

```bash
# Start service (if not already running)
foundry server start

# Load required models
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

### 노트북 실행

1. <strong>열기</strong> `session04_model_compare.ipynb` VS Code 또는 Jupyter에서
2. **커널 다시 시작** (커널 → 커널 다시 시작)
3. **모든 셀 실행** 순서대로

### 주요 구성

**기본 모델:**
- **SLM:** `phi-4-mini` (~RAM 4GB, 더 빠름)
- **LLM:** `qwen2.5-1.5b` (~RAM 3GB, 메모리 최적화)

**환경 변수 (선택 사항):**
```python
import os
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'
```

### 예상 출력

```
================================================================================
COMPARISON SUMMARY
================================================================================
Alias                Latency(s)      Tokens     Route
--------------------------------------------------------------------------------
phi-4-mini           1.234           150        chat.completions
qwen2.5-1.5b           2.456           180        chat.completions
================================================================================

💡 SLM is 1.99x faster than LLM for this prompt
```

### 사용자 지정

**다른 모델 사용:**
```python
os.environ['SLM_ALIAS'] = 'phi-3.5-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
```

**사용자 지정 프롬프트:**
```python
os.environ['COMPARE_PROMPT'] = 'Explain quantum computing in simple terms'
```

### 검증 체크리스트

- [ ] 셀 12에 올바른 모델이 표시됨 (phi-4-mini, qwen2.5-1.5b)
- [ ] 셀 12에 올바른 엔드포인트가 표시됨 (포트 <port>)
- [ ] 셀 16 진단 통과 (✅ 서비스가 실행 중)
- [ ] 셀 20 사전 실행 확인 통과 (두 모델 모두 정상)
- [ ] 셀 22 비교가 지연 시간 값을 표시하며 완료됨
- [ ] 셀 24 검증에 🎉 모든 검사 통과가 표시됨!

### 예상 소요 시간
- **첫 실행:** 5~10분 (모델 다운로드 포함)
- **이후 실행:** 1~2분

---

## 세션 05: 다중 에이전트 오케스트레이터

### 목적
Foundry Local SDK를 사용한 다중 에이전트 협업을 시연합니다. 에이전트가 함께 작업해 결과물을 개선합니다.

### 빠른 설정

```bash
# Start service
foundry server start

# Load models
foundry run phi-4-mini  # Primary model
foundry run qwen2.5-7b  # Optional: higher quality editor
```

### 노트북 실행

1. <strong>열기</strong> `session05_agents_orchestrator.ipynb`
2. **커널 다시 시작**
3. **모든 셀 실행** 순서대로

### 주요 구성

**기본 설정 (두 에이전트에 동일한 모델 사용):**
```python
PRIMARY_ALIAS = 'phi-4-mini'
EDITOR_ALIAS = 'phi-4-mini'  # Uses same model
```

**고급 설정 (서로 다른 모델):**
```python
import os
os.environ['AGENT_MODEL_PRIMARY'] = 'phi-4-mini'     # Fast for research
os.environ['AGENT_MODEL_EDITOR'] = 'qwen2.5-7b'      # High quality for editing
```

### 아키텍처

```
User Question
    ↓
Researcher Agent (phi-4-mini)
  → Gathers bullet points
    ↓
Editor Agent (phi-4-mini or qwen2.5-7b)
  → Refines into executive summary
    ↓
Final Output
```

### 예상 출력

```
================================================================================
[Pipeline] Question: Explain why edge AI matters for compliance.
================================================================================

[Stage 1: Research]
Output: • Edge AI processes data locally, reducing transmission...

[Stage 2: Editorial Refinement]
Output: Executive Summary: Edge AI enhances compliance by keeping data...

[FINAL OUTPUT]
Executive Summary: Edge AI enhances compliance by keeping sensitive data
on-premises and reduces latency through local processing.

[METADATA]
Models used: {'researcher': 'phi-4-mini', 'editor': 'phi-4-mini'}
```

### 확장

**에이전트 추가:**
```python
critic = Agent(
    name='Critic',
    system='Review content for accuracy',
    client=client,
    model_id=model_id
)
```

**일괄 테스트:**
```python
test_questions = [
    "What are benefits of local AI?",
    "How does RAG improve accuracy?",
]

for q in test_questions:
    result = pipeline(q, verbose=False)
    print(result['final'])
```

### 예상 소요 시간
- **첫 실행:** 3~5분
- **이후 실행:** 질문당 1~2분

---

## 세션 06: 의도 기반 모델 라우팅

### 목적
감지된 의도에 따라 프롬프트를 전문 모델로 지능적으로 라우팅합니다.

### 빠른 설정

```bash
# Start service
foundry server start

# Load all routing models (CPU variants recommended)
foundry run qwen3-0.6b
foundry run phi-4-mini
foundry run phi-3.5-mini
```

**참고:** 세션 06은 호환성을 극대화하기 위해 기본적으로 CPU 모델을 사용합니다.

### 노트북 실행

1. <strong>열기</strong> `session06_models_router.ipynb`
2. **커널 다시 시작**
3. **모든 셀 실행** 순서대로

### 주요 구성

**기본 카탈로그 (CPU 모델):**
```python
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

**대안 (GPU 모델):**
```python
# Uncomment GPU catalog in Cell #6 if you have sufficient VRAM (8GB+)
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

### 의도 감지

라우터는 정규식 패턴으로 의도를 감지합니다:

| 의도 | 패턴 예시 | 라우팅 대상 |
|--------|-----------------|-----------|
| `code` | "refactor", "implement function" | phi-3.5-mini |
| `classification` | "categorize", "classify this" | qwen2.5-0.5b |
| `summarize` | "summarize", "tl;dr" | qwen3-0.6b |
| `general` | 그 외 모든 항목 | qwen3-0.6b |

### 예상 출력

```
✓ Using CPU-optimized models (default configuration)
  Models: qwen3-0.6b, qwen2.5-0.5b, phi-3.5-mini

Routing prompts to specialized models...
============================================================

Prompt: Refactor this Python function for readability
  Intent: code           | Model: phi-3.5-mini
  Output: Here's a refactored version...
  Tokens: 156

Prompt: Categorize this email as urgent or normal
  Intent: classification | Model: qwen2.5-0.5b
  Output: Category: Normal
  Tokens: 45

✓ Success! All prompts routed correctly.
```

### 사용자 지정

**사용자 지정 의도 추가:**
```python
import re

# Add to RULES
RULES.append((re.compile('translate|翻译', re.I), 'translation'))

# Add capability to catalog
CATALOG['qwen3-0.6b']['capabilities'].append('translation')
```

**토큰 추적 사용:**
```python
import os
os.environ['SHOW_USAGE'] = '1'
```

### GPU 모델로 전환

VRAM이 8GB 이상인 경우:

1. 에서 **셀 #6**, CPU 카탈로그를 주석 처리하고
2. GPU 카탈로그의 주석 처리를 해제합니다
3. GPU 모델을 로드합니다:
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-0.5b
   foundry run phi-3.5-mini
   ```
4. 커널을 다시 시작하고 노트북을 다시 실행합니다

### 예상 소요 시간
- **첫 실행:** 5~10분 (모델 로드)
- **이후 실행:** 테스트당 30~60초

---

## 환경 변수

### 전역 구성

Jupyter를 시작하기 전에 설정/VS Code:

**Windows (명령 프롬프트):**
```cmd
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
set SHOW_USAGE=1
set RETRY_ON_FAIL=1
```

**Windows (PowerShell):**
```powershell
$env:FOUNDRY_LOCAL_ENDPOINT="http://localhost:<port>/v1"
$env:SHOW_USAGE="1"
$env:RETRY_ON_FAIL="1"
```

**macOS/Linux:**
```bash
export FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
export SHOW_USAGE=1
export RETRY_ON_FAIL=1
```

### 노트북 내 구성

노트북을 시작할 때 설정:

```python
import os

# Foundry Local configuration
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'

# Model selection
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'

# Agent models
os.environ['AGENT_MODEL_PRIMARY'] = 'phi-4-mini'
os.environ['AGENT_MODEL_EDITOR'] = 'qwen2.5-7b'

# Debugging
os.environ['SHOW_USAGE'] = '1'       # Show token usage
os.environ['RETRY_ON_FAIL'] = '1'    # Enable retries
os.environ['RETRY_BACKOFF'] = '2.0'  # Retry delay
```

---

## 일반 명령

### 서비스 관리

```bash
# Start service
foundry server start

# Check status
foundry server status

# Stop service
foundry server stop

# View logs
foundry server logs
```

### 모델 관리

```bash
# List all available models in catalog
foundry model list

# List loaded models
foundry model list

# Download a model
foundry model download phi-4-mini

# Load a model
foundry run phi-4-mini

# Unload a model
foundry model unload phi-4-mini

# Remove a model
foundry cache remove phi-4-mini

# Get model info
foundry model info phi-4-mini
```

### 엔드포인트 테스트

```bash
# Check service health
curl http://localhost:<port>/health

# List available models via API
curl http://localhost:<port>/v1/models

# Test model completion
# Use the exact variant ID returned by /v1/models, not the catalog alias.
curl http://localhost:<port>/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "qwen3-0.6b-generic-cpu:4",
    "messages": [{"role":"user","content":"Hello"}],
    "max_tokens": 50
  }'
```

### 진단 명령

```bash
# Check everything
foundry --version
foundry server status
foundry model list
foundry device info

# GPU status (NVIDIA)
nvidia-smi

# NPU status (Qualcomm)
foundry device info
```

---

## 모범 사례

### 노트북을 시작하기 전에

1. **서비스가 실행 중인지 확인:**
   ```bash
   foundry server status
   ```

2. **모델이 로드되었는지 확인:**
   ```bash
   foundry model list
   ```

3. **노트북 커널 다시 시작** 다시 실행하는 경우

4. **모든 출력 지우기** 깨끗한 실행을 위해

### 리소스 관리

1. **기본적으로 CPU 모델 사용** 호환성을 위해
2. **GPU 모델로 전환** VRAM이 8GB 이상인 경우에만
3. **다른 GPU 애플리케이션 종료** 실행하기 전에
4. **서비스를 계속 실행 상태로 유지** 노트북 세션 사이에
5. **리소스 사용량 모니터링** 작업 관리자에서 / nvidia-smi

### 문제 해결

1. **항상 먼저 서비스 확인** 코드를 디버깅하기 전에
2. **커널 다시 시작** 오래된 구성이 표시되는 경우
3. **진단 셀 다시 실행** 변경 사항을 적용한 후
4. **모델 이름 확인** 로드된 모델과 일치하는지
5. **엔드포인트 포트 확인** 서비스 상태와 일치하는지

---

## 빠른 참조: 모델 별칭

### 일반 모델

| 별칭 | 크기 | 주요 용도 | RAM/VRAM | 변형 |
|-------|------|----------|----------|----------|
| `phi-4-mini` | ~4B | 일반 채팅, 요약 | 4~6GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `phi-3.5-mini` | ~3.5B | 코드 생성, 리팩터링 | 3~5GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `qwen2.5-1.5b` | ~3B | 일반 작업, 효율성 | 3~4GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-1.5b` | ~1.5B | 빠르고 리소스 사용량이 적음 | 2~3GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-0.5b` | ~0.5B | 분류, 최소한의 리소스 사용 | 1~2GB | `-cpu`, `-cuda-gpu` |

### 변형 이름 지정

- **기본 이름** (예: `phi-4-mini`): 하드웨어에 가장 적합한 변형을 자동으로 선택합니다
- **`-cpu`**: CPU 최적화 버전으로 어디서나 작동
- **`-cuda-gpu`**: NVIDIA GPU 최적화 버전으로 VRAM 8GB 이상 필요
- **`-npu`**: Qualcomm NPU 최적화 버전으로 NPU 드라이버 필요

**권장 사항:** 기본 이름 사용 (접미사 없이) Foundry Local이 가장 적합한 변형을 자동으로 선택하도록 합니다.

---

## 성공 확인 지표

다음이 표시되면 준비가 완료된 것입니다:

✅ `foundry server status` 에 "running" 표시
✅ `foundry model list` 필요한 모델 표시
✅ 올바른 엔드포인트에서 서비스에 액세스 가능
✅ 상태 확인에서 200 OK 반환
✅ 노트북 진단 셀 통과
✅ 출력에 연결 오류 없음

---

## 도움말

### 문서
- **메인 리포지토리**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **CLI 참조**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **문제 해결**: 참조 `troubleshooting.md` 이 디렉터리에서

### GitHub 이슈
- https://github.com/microsoft/Foundry-Local/issues
- https://github.com/microsoft/edgeai-for-beginners/issues

---

**최종 업데이트:** 2025년 10월 8일
**버전:** 워크숍 노트북 2.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->