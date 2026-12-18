# 샘플 01: OpenAI SDK를 통한 빠른 채팅

이 간단한 채팅 예제에서는 로컬 AI 추론을 위해 OpenAI SDK를 Microsoft Foundry Local과 함께 사용하는 방법을 보여 줍니다.

## 개요

이 샘플에서는 다음 방법을 보여 줍니다.
- Foundry Local에서 OpenAI Python SDK 사용
- Azure OpenAI 구성과 로컬 Foundry 구성 모두 처리
- 적절한 오류 처리 및 대체 전략 구현
- 서비스 관리를 위해 FoundryLocalManager 사용

## 사전 요구 사항

- **Foundry Local**: 설치되어 있고 PATH에서 사용할 수 있어야 함
- **Python**: 3.11–3.13 (공유 Module08 요구 사항)
- <strong>모델</strong>: Foundry Local에서 사용할 수 있는 모델 별칭 (기본값: `qwen3-0.6b`)

## 설치

1. **Python 환경 설정:**
   ```cmd
   cd Module08
   py -m venv .venv
   .venv\Scripts\activate
   ```

2. **종속성 설치:**
   ```cmd
   pip install -r requirements.txt
   ```

3. **모델 선택 (선택 사항):** Foundry Local 카탈로그 별칭으로 설정합니다. SDK가 해당 모델을 다운로드하고 로드합니다. `MODEL` 로 설정합니다. SDK가 해당 모델을 다운로드하고 로드합니다.

## 사용법

### Foundry Local (기본값)

```cmd
# Using FoundryLocalManager (recommended)
python samples\01\chat_quickstart.py "Explain what Foundry Local is"

# Select another catalog alias
set MODEL=qwen2.5-0.5b
python samples\01\chat_quickstart.py "Write a welcome message"
```

### Azure OpenAI

클라우드 경로에서는 일반 공급 중인 Microsoft Foundry Models v1 API를 사용하며, API는
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`에서 사용할 수 있습니다. 날짜가 지정된 API 버전 설정은 필요하지 않습니다.

```cmd
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\01\chat_quickstart.py "Hello from Azure OpenAI"
```

## 코드 기능

### FoundryLocalManager 통합

이 샘플에서는 적절한 서비스 관리를 위해 공식 Foundry Local SDK를 사용합니다.

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

# Initialize Foundry Local
FoundryLocalManager.initialize(Configuration(app_name="edgeai-sample-01"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen3-0.6b")
model.download()
model.load()
manager.start_web_service()
client = OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="none")
# After use: client.close(); manager.stop_web_service(); model.unload(); manager.close()
```

### 오류 처리

이 샘플은 모델 로드 및 요청 오류를 보고합니다. 엔드포인트와 키가 구성되어 있으면 Azure OpenAI도 계속 사용할 수 있습니다.

## 환경 변수

| 변수 | 설명 | 기본값 | 필수 |
|----------|-------------|---------|----------|
| `MODEL` | Foundry Local 별칭 또는 Azure 배포 이름 | `qwen3-0.6b` | 아니요 |
| `AZURE_OPENAI_ENDPOINT` | Azure OpenAI 리소스 엔드포인트(URL 포함 안 함) `/openai/v1/` | - | Azure의 경우 |
| `AZURE_OPENAI_API_KEY` | Azure OpenAI API 키 | - | Azure의 경우 |

## 문제 해결

### 일반적인 문제

1. **SDK 가져오기 오류:** 고정된 Module08 요구 사항을 설치하세요.

2. **연결이 거부됨:**
   - 선택한 카탈로그 별칭을 사용할 수 있고 로컬 런타임이 설치되어 있는지 확인하세요.

3. **모델을 찾을 수 없음:**
   - 사용 가능한 모델 목록을 표시합니다. `foundry model ls`
   - 다음 명령으로 별칭을 확인하고 `manager.catalog.list_models()` 다운로드를 다시 시도하세요.

### 확인

```cmd
# The SDK starts the optional HTTP service and discovers its URL.
```

## 참고 자료

- [Foundry Local 문서](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [OpenAI Python SDK](https://github.com/openai/openai-python)
- [Foundry Local GitHub](https://github.com/microsoft/Foundry-Local)
- [OpenAI 호환 API 참조](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->