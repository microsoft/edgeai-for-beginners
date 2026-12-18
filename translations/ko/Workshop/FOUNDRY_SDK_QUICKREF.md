# Foundry Local SDK - 빠른 참조

예제는 Foundry Local Python SDK 2.5.0을 대상으로 합니다. 제품은 정식 출시(GA)되었지만 PyPI는
이 Python 패키지를 알파(Alpha)로 분류합니다. Foundry Local CLI는 프리뷰(Preview)입니다.

## 설치

```bash
# Install the pinned Python SDK
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"

# Install Foundry Local service
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew tap microsoft/foundrylocal
brew install foundrylocal
```

## 서비스 관리

```bash
# Start service
foundry server start

# Check status
foundry server status

# Stop service
foundry server stop

# List models
foundry model list

# Download model
foundry model download qwen3-0.6b

# Get model info
foundry model info qwen3-0.6b
```

## 기본 사용 패턴

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

alias = "qwen3-0.6b"
config = Configuration(
    app_name="edgeai-for-beginners-workshop",
    web=Configuration.WebService(urls="http://127.0.0.1:0"),
)
FoundryLocalManager.initialize(config)
manager = FoundryLocalManager.instance

# Download and load the catalog model.
model = manager.catalog.get_model(alias)
if model is None:
    raise ValueError(f"Model {alias!r} was not found in the catalog")
model.download()
model.load()
model_id = model.id

# Start the optional service before reading its bound endpoint.
manager.start_web_service()
client = OpenAI(base_url=f"{manager.urls[0].rstrip('/')}/v1", api_key="none")

# Chat completion
response = client.chat.completions.create(
    model=model_id,
    messages=[{"role": "user", "content": "Hello!"}]
)

print(response.choices[0].message.content)
```

## 스트리밍 응답

```python
stream = client.chat.completions.create(
    model=model_id,
    messages=[{"role": "user", "content": "Tell me a story"}],
    stream=True
)

for chunk in stream:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
```

## 워크숍 유틸리티 (간소화됨)

```python
from workshop_utils import chat_once

# Single call with caching and retry
text, usage = chat_once(
    'phi-4-mini',
    messages=[{"role": "user", "content": "What is AI?"}],
    max_tokens=100,
    temperature=0.7
)

print(text)
print(f"Tokens used: {usage.total_tokens}")
```

## 환경 변수

```python
import os

# Show token usage
os.environ['SHOW_USAGE'] = '1'

# Enable retries
os.environ['RETRY_ON_FAIL'] = '1'

# Set retry delay
os.environ['RETRY_BACKOFF'] = '2.0'

# Connect to an existing local or remote service
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>'

# Optional: bind the SDK-managed local service to a custom address
os.environ['FOUNDRY_LOCAL_BIND_URL'] = 'http://127.0.0.1:<port>'
```

## 일반 모델 별칭

| 별칭 | 크기 | 적합한 용도 |
|-------|------|----------|
| `qwen3-0.6b` | 0.6B | CPU에서 사용할 수 있는 소형 채팅 모델 |
| `phi-4-mini` | ~4B | 일반 용도, 요약 |
| `phi-3.5-mini` | ~3.5B | 코드, 리팩터링 |
| `qwen2.5-0.5b` | ~0.5B | 빠른 분류 |
| `qwen2.5-coder-0.5b` | ~0.5B | 코드 생성 |
| `qwen3-1.7b` | 1.7B | 창작 글쓰기 |

## 오류 처리

```python
from openai import OpenAIError

try:
    text, usage = chat_once('qwen3-0.6b', messages=[...])
except RuntimeError as e:
    print(f"Manager initialization failed: {e}")
    print("Check: foundry server status")
except OpenAIError as e:
    print(f"API call failed: {e}")
    print("Check: foundry model list")
except Exception as e:
    print(f"Unexpected error: {e}")
```

## 문제 해결

### 연결 오류
```bash
# Check service
foundry server status

# Restart
foundry server stop
foundry server start

# Test endpoint
curl http://localhost:<port>/v1/models
```

### 모델을 찾을 수 없음
```bash
# List available
foundry model list

# Download if needed
foundry model download qwen3-0.6b
```

### 가져오기 오류
```bash
# Reinstall SDK
pip uninstall foundry-local-sdk
pip install foundry-local-sdk==2.5.0
```

## 고급: 여러 모델

```python
from workshop_utils import get_client

# Initialize multiple models
models = ['phi-4-mini', 'qwen2.5-0.5b', 'phi-3.5-mini']

clients = {}
for alias in models:
    manager, client, model_id = get_client(alias)
    clients[alias] = (client, model_id)

# Use different models
for alias, (client, model_id) in clients.items():
    response = client.chat.completions.create(
        model=model_id,
        messages=[{"role": "user", "content": "Hello"}],
        max_tokens=50
    )
    print(f"{alias}: {response.choices[0].message.content}")
```

## 성능 팁

1. **클라이언트 캐시**: 재사용 `FoundryLocalManager` 인스턴스를
2. **요청 일괄 처리**: 여러 프롬프트를 순차적으로 처리
3. **조정 max_tokens**: 값이 낮을수록 응답이 빠릅니다
4. **모델 사전 로드**: 프로덕션에서 사용하기 전에 다운로드
5. **사용량 모니터링**: 다음으로 토큰을 추적 `SHOW_USAGE=1`

## 자료

- **GitHub**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Discord**: https://aka.ms/foundry-local-discord
- <strong>이슈</strong>: https://github.com/microsoft/Foundry-Local/issues

---

**빠른 시작:**
```bash
# Install everything
winget install Microsoft.FoundryLocal
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"

# Test in Python
python -c "from foundry_local_sdk import Configuration, FoundryLocalManager; from openai import OpenAI; web=Configuration.WebService(urls='http://127.0.0.1:0'); FoundryLocalManager.initialize(Configuration(app_name='workshop', web=web)); m=FoundryLocalManager.instance; model=m.catalog.get_model('qwen3-0.6b'); model.download(); model.load(); m.start_web_service(); c=OpenAI(base_url=m.urls[0]+'/v1', api_key='none'); r=c.chat.completions.create(model=model.id, messages=[{'role':'user','content':'Hi'}]); print(r.choices[0].message.content)"
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->