# 환경 구성 가이드

## 개요

Workshop 샘플은 구성을 위해 환경 변수를 사용하며, 환경 변수는 저장소 루트의 `.env` 파일에서 중앙 관리됩니다. 따라서 코드를 수정하지 않고도 쉽게 사용자 지정할 수 있습니다.

## 빠른 시작

### 1. 사전 요구 사항 확인

```bash
# Check Foundry Local is installed
foundry --version

# Check service is running
foundry server status

# Load a model
foundry run qwen3-0.6b
```

### 2. 환경 구성

이미 적절한 기본값으로 구성되어 있는 `.env` 파일입니다. 대부분의 사용자는 아무것도 변경할 필요가 없습니다.

**선택 사항**: 설정을 검토하고 사용자 지정합니다:
```bash
# Edit .env file
notepad .env  # Windows
nano .env     # macOS/Linux
```

### 3. 구성 적용

**Python 스크립트의 경우:**
```bash
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
# Environment variables automatically loaded
```

**노트북의 경우:**
```python
# Restart kernel after .env changes
# Variables are loaded when cells execute
```

## 환경 변수 참조

### 핵심 구성

| 변수 | 기본값 | 설명 |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | `qwen3-0.6b` | 샘플의 기본 모델 |
| `FOUNDRY_LOCAL_ENDPOINT` | (비어 있음) | 기존 OpenAI 호환 서비스에 연결 |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | 선택적 로컬 SDK 웹 서비스 바인딩 URL |
| `PYTHONPATH` | Workshop 경로 | Python 모듈 검색 경로 |

**설정 시점 FOUNDRY_LOCAL_ENDPOINT:**
- 원격 Foundry Local 인스턴스
- 루프백이 아닌 호스트에는 HTTPS를 사용하세요. HTTP는 localhost 또는 루프백 IP에서만 허용됩니다.

**예시:**
```bash
# Local custom bind port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Remote instance
FOUNDRY_LOCAL_ENDPOINT=https://192.168.1.50:<port>/v1
```

### 세션별 변수

#### 세션 02: RAG 파이프라인
| 변수 | 기본값 | 용도 |
|----------|---------|---------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | 임베딩 모델 |
| `RAG_QUESTION` | 사전 구성됨 | 테스트 질문 |

#### 세션 03: 벤치마킹
| 변수 | 기본값 | 용도 |
|----------|---------|---------|
| `BENCH_MODELS` | `qwen3-0.6b,qwen2.5-0.5b` | 벤치마킹할 모델 |
| `BENCH_ROUNDS` | `3` | 모델당 반복 횟수 |
| `BENCH_PROMPT` | 사전 구성됨 | 테스트 프롬프트 |
| `BENCH_STREAM` | `0` | 첫 토큰 지연 시간 측정 |

#### 세션 04: 모델 비교
| 변수 | 기본값 | 용도 |
|----------|---------|---------|
| `SLM_ALIAS` | `qwen3-0.6b` | 소형 언어 모델 |
| `LLM_ALIAS` | `qwen2.5-7b` | 대형 언어 모델 |
| `COMPARE_PROMPT` | 사전 구성됨 | 비교 프롬프트 |
| `COMPARE_RETRIES` | `2` | 재시도 횟수 |

#### 세션 05: 멀티 에이전트 오케스트레이션
| 변수 | 기본값 | 용도 |
|----------|---------|---------|
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | 리서처 에이전트 모델 |
| `AGENT_MODEL_EDITOR` | `qwen3-0.6b` | 편집자 에이전트 모델 |
| `AGENT_QUESTION` | 사전 구성됨 | 테스트 질문 |

### 안정성 구성

| 변수 | 기본값 | 용도 |
|----------|---------|---------|
| `SHOW_USAGE` | `1` | 토큰 사용량 출력 |
| `RETRY_ON_FAIL` | `1` | 재시도 로직 활성화 |
| `RETRY_BACKOFF` | `1.0` | 재시도 지연 시간 (초) |

## 일반적인 구성

### 개발 환경 설정 (빠른 반복 작업)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen3-0.6b
BENCH_MODELS=qwen3-0.6b
SHOW_USAGE=1
```

### 프로덕션 환경 설정 (품질 중시)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen2.5-7b
AGENT_MODEL_PRIMARY=phi-4-mini
AGENT_MODEL_EDITOR=qwen2.5-7b
SHOW_USAGE=0
```

### 벤치마킹 환경 설정
```bash
BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b,qwen2.5-7b
BENCH_ROUNDS=5
BENCH_STREAM=1
```

### 멀티 에이전트 전문화
```bash
AGENT_MODEL_PRIMARY=qwen3-0.6b        # Small default model
AGENT_MODEL_EDITOR=qwen2.5-7b         # Quality for editing
```

### 원격 개발
```bash
FOUNDRY_LOCAL_ENDPOINT=https://dev-server.local:<port>/v1
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
```

## 권장 모델

### 사용 사례별

**범용:**
- `phi-4-mini` - 품질과 속도의 균형

**빠른 응답:**
- `qwen2.5-0.5b` - 매우 빠르며 분류에 적합
- `phi-4-mini` - 빠르면서 품질도 우수

**높은 품질:**
- `qwen2.5-7b` - 최고의 품질, 더 많은 리소스 사용
- `phi-4-mini` - 우수한 품질, 더 적은 리소스 사용

**코드 생성:**
- `qwen2.5-coder-0.5b` - 코드에 특화됨
- `phi-4-mini` - 범용 코딩

### 사용 가능한 리소스별

**리소스가 적은 경우 (< RAM 8GB):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-0.5b
SLM_ALIAS=qwen2.5-0.5b
LLM_ALIAS=phi-4-mini
```

**중간 수준의 리소스 (RAM 8~16GB):**
```bash
FOUNDRY_LOCAL_ALIAS=phi-4-mini
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-7b
```

**리소스가 많은 경우 (RAM 16GB 이상):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-7b
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-14b
```

## 고급 구성

### 사용자 지정 엔드포인트

```bash
# Connect to an existing service
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>

# Remote staging service
FOUNDRY_LOCAL_ENDPOINT=https://staging.internal:<port>/v1

# Remote production service
FOUNDRY_LOCAL_ENDPOINT=https://prod.internal:<port>/v1

# To change the local SDK service's listening address instead:
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>
```

### 온도 및 샘플링 (코드에서 재정의)

```python
# In your scripts/notebooks
os.environ['TEMPERATURE'] = '0.7'
os.environ['TOP_P'] = '0.9'
```

### Azure OpenAI 하이브리드 설정

```bash
# Use local for development
FOUNDRY_LOCAL_ALIAS=phi-4-mini

# Configure Azure for production fallback
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
AZURE_OPENAI_API_KEY=your-key-here
```

Azure 클라우드 샘플은 정식 출시된 Foundry Models v1 API를 사용하므로
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`날짜가 지정된 `api-version` 설정은 필요하지 않습니다.
자세한 내용은 [v1 API 수명 주기](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

## 문제 해결

### 환경 변수가 로드되지 않음

**증상:**
- 스크립트에서 잘못된 모델 사용
- 연결 오류
- 변수가 인식되지 않음

**해결 방법:**
```bash
# 1. Verify .env exists in repository root
ls -la .env  # macOS/Linux
dir .env     # Windows

# 2. Check file is not .env.txt (Windows)
# Ensure no hidden extension

# 3. For notebooks: Restart kernel
# Kernel > Restart

# 4. For scripts: Check working directory
pwd  # Should be in Workshop or repository root
```

### 서비스 연결 문제

**증상:**
- "연결 거부됨" 오류
- "서비스를 사용할 수 없음"
- 시간 초과 오류

**해결 방법:**
```bash
# 1. Check service status
foundry server status

# 2. Start if not running
foundry server start

# 3. Verify endpoint
# Check port in status output
foundry server status | grep "Port"

# 4. Update .env if needed
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>
```

### 모델을 찾을 수 없음

**증상:**
- "모델을 찾을 수 없음" 오류
- "별칭을 인식할 수 없음"

**해결 방법:**
```bash
# 1. List available models
foundry model list

# 2. Load required model
foundry run phi-4-mini

# 3. Update .env with available model
FOUNDRY_LOCAL_ALIAS=<available-model>
```

### 가져오기 오류

**증상:**
- "모듈을 찾을 수 없음" 오류

**해결 방법:**

```bash
# 1. Activate virtual environment
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# 2. Install dependencies
pip install -r requirements.txt
```

## 구성 테스트

### 환경 변수 로드 확인

```python
# test_env.py
import os
from dotenv import load_dotenv

load_dotenv()

print("Core Configuration:")
print(f"  FOUNDRY_LOCAL_ALIAS: {os.getenv('FOUNDRY_LOCAL_ALIAS')}")
print(f"  FOUNDRY_LOCAL_ENDPOINT: {os.getenv('FOUNDRY_LOCAL_ENDPOINT') or 'auto'}")

print("\nSession 04:")
print(f"  SLM_ALIAS: {os.getenv('SLM_ALIAS')}")
print(f"  LLM_ALIAS: {os.getenv('LLM_ALIAS')}")

print("\nSession 05:")
print(f"  AGENT_MODEL_PRIMARY: {os.getenv('AGENT_MODEL_PRIMARY')}")
print(f"  AGENT_MODEL_EDITOR: {os.getenv('AGENT_MODEL_EDITOR')}")
```

### Foundry Local 연결 테스트

```python
# test_connection.py
import os
from foundry_local_sdk import Configuration, FoundryLocalManager

alias = os.getenv('FOUNDRY_LOCAL_ALIAS', 'qwen3-0.6b')
endpoint = os.getenv('FOUNDRY_LOCAL_BIND_URL', 'http://127.0.0.1:0').rstrip('/')
if endpoint.endswith('/v1'):
    endpoint = endpoint[:-3]

try:
    config = Configuration(
        app_name="edgeai-for-beginners-workshop",
        web=Configuration.WebService(urls=endpoint),
    )
    FoundryLocalManager.initialize(config)
    manager = FoundryLocalManager.instance
    model = manager.catalog.get_model(alias)
    if model is None:
        raise ValueError(f"Model {alias!r} was not found in the catalog")
    model.download()
    model.load()
    manager.start_web_service()
    print(f"✓ Connected to {manager.urls[0]}/v1")
    print(f"✓ Model: {model.id}")
except Exception as e:
    print(f"✗ Connection failed: {e}")
```

## 보안 모범 사례

### 1. 비밀 정보를 커밋하지 마세요

```bash
# .gitignore should include:
.env
.env.local
*.key
```

### 2. 별도의 .env 파일 사용

```bash
.env              # Default configuration
.env.local        # Local overrides (gitignored)
.env.production   # Production config (secure storage)
```

### 3. API 키 교체

```bash
# For Azure OpenAI or other cloud services
# Regularly rotate keys and update .env
```

### 4. 환경별 구성 사용

```bash
# Connect to an existing development service
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1

# Or bind the local SDK web service to a custom port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Production (use secrets management)
FOUNDRY_LOCAL_ENDPOINT=${PROD_FOUNDRY_ENDPOINT}
```

## SDK 문서

- **기본 저장소**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **API 문서**: 최신 정보는 SDK 저장소에서 확인하세요

## 추가 리소스

- `QUICK_START.md` - 시작 가이드
- `Workshop/samples/*/README.md` - 샘플별 가이드

---

**마지막 업데이트**: 2025-01-08  
<strong>버전</strong>: 2.0  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->