# 워크숍 빠른 시작 가이드

## 사전 요구 사항

### 1. Foundry Local 설치

공식 설치 가이드를 따르세요:
https://github.com/microsoft/Foundry-Local

```bash
# Start Foundry Local service
foundry server start

# Load a small CPU-capable model
foundry run qwen3-0.6b

# Verify service is running
foundry server status
```

### 2. Python 종속성 설치

Workshop 디렉터리에서 실행하세요:

```bash
# Create virtual environment (recommended)
python -m venv .venv

# Activate virtual environment
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# Install requirements
pip install -r requirements.txt
```

## 워크숍 샘플 실행

### 세션 01: 기본 채팅

```bash
cd Workshop/samples
python -m session01.chat_bootstrap "What are the benefits of local AI?"
```

**환경 변수:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
```

### 세션 02: RAG 파이프라인

```bash
cd Workshop/samples
python -m session02.rag_pipeline
```

**환경 변수:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set RAG_QUESTION="Why use RAG with local inference?"
set EMBED_MODEL=sentence-transformers/all-MiniLM-L6-v2
```

### 세션 02: RAG 평가 (Ragas)

```bash
cd Workshop/samples
python -m session02.rag_eval_ragas
```

<strong>참고</strong>: 다음을 통해 추가 종속성을 설치해야 합니다 `requirements.txt`

### 세션 03: 벤치마킹

```bash
cd Workshop/samples
python -m session03.benchmark_oss_models
```

**환경 변수:**
```bash
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=5
set BENCH_PROMPT="Explain RAG briefly"
set BENCH_STREAM=1
```

<strong>출력</strong>: 지연 시간, 처리량, 첫 토큰 관련 지표가 포함된 JSON

### 세션 04: 모델 비교

```bash
cd Workshop/samples
python -m session04.model_compare
```

**환경 변수:**
```bash
set SLM_ALIAS=qwen3-0.6b
set LLM_ALIAS=qwen2.5-7b
set COMPARE_PROMPT="List 5 benefits of local AI inference"
```

### 세션 05: 멀티 에이전트 오케스트레이션

```bash
cd Workshop/samples
python -m session05.agents_orchestrator
```

**환경 변수:**
```bash
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=qwen3-0.6b
set AGENT_QUESTION="Explain why edge AI matters for compliance"
```

### 세션 06: 모델 라우터

```bash
cd Workshop/samples
python -m session06.models_router
```

**다음에 따라 라우팅 로직을 테스트합니다** 여러 인텐트 (코드, 요약, 분류)

### 세션 06: 파이프라인

```bash
python -m session06.models_pipeline
```

**복잡한 다단계 파이프라인** 계획, 실행, 개선 단계 포함

## 스크립트

### 벤치마크 보고서 내보내기

```bash
cd Workshop/scripts
python export_benchmark_markdown.py \
    --models "qwen3-0.6b,qwen2.5-0.5b" \
    --prompt "Explain RAG briefly" \
    --rounds 3 \
    --output benchmark_report.md
```

<strong>출력</strong>: Markdown 표 + JSON 지표

### Markdown CLI 패턴 린트

```bash
python lint_markdown_cli.py --verbose
```

<strong>목적</strong>: 문서에서 더 이상 사용되지 않는 CLI 패턴을 탐지합니다

## 테스트

### 스모크 테스트

```bash
cd Workshop
python -m tests.smoke
```

**테스트 대상**: 주요 샘플의 기본 기능

## 문제 해결

### 서비스가 실행되고 있지 않음

```bash
# Check status
foundry server status

# Start if not running
foundry server start

# Load a model
foundry run phi-4-mini
```

### 모듈 가져오기 오류

```bash
# Ensure virtual environment is activated
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# Reinstall dependencies
pip install -r requirements.txt
```

### 연결 오류

```bash
# Check endpoint
foundry server status

# Set explicit endpoint if needed
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>
```

### 모델을 찾을 수 없음

```bash
# List available models
foundry model list

# Download and run a model
foundry run phi-4-mini
```

## 환경 변수 참조

### 핵심 구성
| 변수 | 기본값 | 설명 |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | 상황에 따라 다름 | 사용할 모델 별칭 |
| `FOUNDRY_LOCAL_ENDPOINT` | (비어 있음) | 기존 OpenAI 호환 서비스에 연결 |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | 선택적 로컬 SDK 서비스 바인딩 URL |
| `SHOW_USAGE` | `0` | 토큰 사용량 통계 표시 |
| `RETRY_ON_FAIL` | `1` | 재시도 로직 사용 |
| `RETRY_BACKOFF` | `1.0` | 초기 재시도 지연 시간 (초) |

### 세션별 설정
| 변수 | 기본값 | 설명 |
|----------|---------|-------------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | 임베딩 모델 |
| `RAG_QUESTION` | 샘플 참조 | RAG 테스트 질문 |
| `BENCH_MODELS` | 상황에 따라 다름 | 쉼표로 구분된 모델 |
| `BENCH_ROUNDS` | `3` | 벤치마크 반복 횟수 |
| `BENCH_PROMPT` | 샘플 참조 | 벤치마크 프롬프트 |
| `BENCH_STREAM` | `0` | 첫 토큰 지연 시간 측정 |
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | 기본 에이전트 모델 |
| `AGENT_MODEL_EDITOR` | 기본 | 편집기 에이전트 모델 |
| `SLM_ALIAS` | `qwen3-0.6b` | 소형 언어 모델 |
| `LLM_ALIAS` | `qwen2.5-7b` | 대형 언어 모델 |
| `COMPARE_PROMPT` | 샘플 참조 | 비교 프롬프트 |

## 권장 모델

### 개발 및 테스트
- **qwen3-0.6b** - CPU에서 실행할 수 있는 소형 모델로 시작하기에 적합
- **phi-4-mini** - 품질과 속도의 균형
- **qwen2.5-0.5b** - 분류 작업에 매우 빠름
- **qwen3-1.7b** - 더 큰 Qwen 3 모델 옵션

### 프로덕션 시나리오
- **phi-4-mini** - 범용
- **qwen2.5-coder-0.5b** - 코드 생성
- **qwen2.5-7b** - 고품질 응답

## SDK 문서

- **Foundry Local**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python

## 도움말

1. 서비스 상태를 확인하세요: `foundry server status`
2. 로그 보기: Foundry Local 서비스 로그 확인
3. SDK 문서 확인: https://github.com/microsoft/Foundry-Local
4. 샘플 코드 검토: 모든 샘플에 상세한 독스트링이 포함되어 있습니다

## 다음 단계

1. 모든 워크숍 세션을 순서대로 완료하세요
2. 다양한 모델을 시험해 보세요
3. 사용 사례에 맞게 샘플을 수정하세요

---

**최종 업데이트 날짜**: 2025-01-08  
**워크숍 버전**: 최신  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->