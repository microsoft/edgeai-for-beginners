# 샘플 02: OpenAI SDK 통합

OpenAI Python SDK와의 고급 통합을 보여 줍니다. Microsoft Foundry Local과 Azure OpenAI를 모두 지원하며, 스트리밍 응답과 적절한 오류 처리를 제공합니다.

## 개요

이 샘플에서는 다음을 보여 줍니다.
- Foundry Local과 Azure OpenAI 간 원활한 전환
- 더 나은 사용자 경험을 위한 스트리밍 채팅 완료
- FoundryLocalManager SDK의 올바른 사용
- 견고한 오류 처리 및 대체 메커니즘
- 프로덕션 환경에 바로 적용할 수 있는 코드 패턴

Azure 클라우드 경로는 정식 출시(GA)된 Microsoft Foundry Models v1 API를 사용합니다. 다음을 설정하세요.
경로 없이 리소스 엔드포인트를 지정하세요. 샘플에서 경로를 덧붙이며 `/openai/v1/` 을 사용하지 않습니다
설정을 `api-version` 요구하지 않습니다.

## 필수 조건

- **Foundry Local**: 설치됨 (SDK가 선택한 모델을 로드하고 선택적 HTTP 서비스를 시작할 수 있음)
- **Python**: 공유 Module08 요구 사항 및 OpenAI SDK를 사용하는 3.11–3.13
- **Azure OpenAI**: 유효한 엔드포인트 및 API 키 (클라우드 추론용)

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

3. **로컬 모델 선택 (선택 사항):** 설정합니다 `MODEL` 을 카탈로그 별칭으로 지정합니다. 기본값은 `qwen3-0.6b`.

스트리밍 예제에서는 모델이 표시할 텍스트를 반환하지 않거나 출력 한도에 도달하면 경고를 표시합니다.
HTTP 성공 응답이라고 해서 항상 답변이 완성된 것은 아닙니다.
기본 Foundry Local Qwen3 모델을 사용할 경우, 빠른 시작 예제에서는 문서에 설명된
`/no_think` 스위치를 추가하고, 짧은 데모에서 표시할 텍스트를 충분히 생성하도록 출력 토큰을 512개 이상 사용합니다.
다른 공급자와 모델 별칭은 기존 설정을 그대로 유지합니다.

## 사용 시나리오

### Foundry Local (기본값)

**옵션 1: FoundryLocalManager 사용 (권장)**
```cmd
# Automatic service discovery and model management
set MODEL=qwen3-0.6b
python samples\02\sdk_quickstart.py
```

### Azure OpenAI

```cmd
# Azure OpenAI configuration
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\02\sdk_quickstart.py
```

## 코드 아키텍처

### 클라이언트 팩터리 패턴

이 샘플은 적절한 클라이언트를 생성하기 위해 팩터리 패턴을 사용합니다.

```python
def create_foundry_client():
    """Load a local model and create its OpenAI-compatible client."""
    alias = os.environ.get("MODEL", "qwen3-0.6b")
    FoundryLocalManager.initialize(Configuration(app_name="edgeai-sample-02"))
    manager = FoundryLocalManager.instance
    model = manager.catalog.get_model(alias)
    model.download()
    model.load()
    manager.start_web_service()
    client = OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="none")
    return client, model.id, manager, model

# After local use: client.close(); manager.stop_web_service(); model.unload(); manager.close()

def create_azure_client():
    """Create Azure OpenAI client."""
    client = OpenAI(
        base_url=f"{endpoint.rstrip('/')}/openai/v1/",
        api_key=api_key
    )
    return client, model
```

### 스트리밍 응답

이 샘플에서는 실시간 응답 생성을 위한 스트리밍을 보여 줍니다.

```python
stream = client.chat.completions.create(
    model=model,
    messages=[{"role": "user", "content": prompt}],
    stream=True
)

for chunk in stream:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
```

## 환경 변수

### Foundry Local 구성

| 변수 | 설명 | 기본값 | 필수 |
|----------|-------------|---------|----------|
| `MODEL` | Foundry Local 별칭 또는 Azure 배포 이름 | `qwen3-0.6b` | 아니요 |

### Azure OpenAI 구성

| 변수 | 설명 | 기본값 | 필수 |
|----------|-------------|---------|----------|
| `AZURE_OPENAI_ENDPOINT` | Azure OpenAI 리소스 엔드포인트 | - | 예 |
| `AZURE_OPENAI_API_KEY` | Azure OpenAI API 키 | - | 예 |
| `MODEL` | Azure 배포 이름 | `your-deployment-name` | 예 |

## 고급 기능

### 자동 서비스 검색

이 샘플은 환경 변수를 기준으로 적절한 서비스를 자동으로 감지합니다.

1. **Azure 모드**: 인 경우 `AZURE_OPENAI_ENDPOINT` 및 `AZURE_OPENAI_API_KEY` 이 설정되어 있습니다
2. **Foundry Local**: Azure 자격 증명이 구성되지 않은 경우 기본적으로 사용됩니다

### 오류 처리

- 문제 해결을 위한 명확한 오류 메시지
- 문제 해결을 위한 명확한 오류 메시지
- 네트워크 문제에 대한 적절한 예외 처리
- 필수 환경 변수의 유효성 검사

## 성능 고려 사항

### 로컬과 클라우드의 장단점

**Foundry Local의 장점:**
- ✅ API 비용 없음
- ✅ 데이터 개인정보 보호 (데이터가 기기 밖으로 나가지 않음)
- ✅ 지원되는 모델에서 짧은 지연 시간
- ✅ 오프라인 작동

**Azure OpenAI의 장점:**
- ✅ 최신 대규모 모델에 액세스
- ✅ 더 높은 처리량
- ✅ 로컬 컴퓨팅 리소스가 필요하지 않음
- ✅ 엔터프라이즈급 SLA

## 문제 해결

### 일반적인 문제

1. **SDK 가져오기 오류:**
   ```cmd
   pip install foundry-local-sdk
   ```

2. **Azure 인증 오류:**
   ```cmd
   # Verify your endpoint format
   echo %AZURE_OPENAI_ENDPOINT%
   # Should be: https://your-resource.openai.azure.com
   ```

3. **모델을 사용할 수 없음:**
   ```cmd
   # For Azure OpenAI
   # Check your deployment name in Azure Portal
   ```

### 상태 확인

```cmd
# Foundry Local starts its optional HTTP service through the Python SDK.

# Azure OpenAI
curl -H "api-key: %AZURE_OPENAI_API_KEY%" "%AZURE_OPENAI_ENDPOINT%/openai/v1/models"
```

## 다음 단계

- **샘플 03**: 모델 검색 및 벤치마킹
- **샘플 04**: Chainlit RAG 애플리케이션 구축
- **샘플 05**: 다중 에이전트 오케스트레이션
- **샘플 06**: 도구로서의 모델 라우팅

## 참고 자료

- [Azure OpenAI 설명서](https://learn.microsoft.com/azure/ai-services/openai/)
- [Microsoft Foundry Models v1 API 수명 주기](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [Foundry Local SDK 참조](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [OpenAI Python SDK 설명서](https://github.com/openai/openai-python)
- [스트리밍 완료 가이드](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->