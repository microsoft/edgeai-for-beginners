# API 샘플로 사용하는 Foundry Local

이 샘플은 Foundry Local v2 Python SDK를 사용해 카탈로그 모델을 불러오고 선택적 HTTP 서비스를 시작한 다음, 직접 HTTP를 통합하는 패턴을 보여 줍니다.

## 개요

Microsoft의 공식 Foundry Local 패턴을 기반으로 이 샘플은 다음 기능을 제공합니다.
- FoundryLocalManager를 사용한 직접 REST API 통합
- 사용자 지정 HTTP 클라이언트 구현
- 모델 관리 및 상태 모니터링
- 스트리밍 및 비스트리밍 응답 처리
- 프로덕션에 적합한 오류 처리 및 재시도 로직

## 사전 요구 사항

1. **Foundry Local 설치**
   ```powershell
   # Install from GitHub releases
   winget install Microsoft.FoundryLocal
   ```

2. **Python 종속성**
   ```bash
   pip install foundry-local-sdk==2.5.0 requests aiohttp
   ```
   공유 Module08 요구 사항을 사용하는 Python 3.11–3.13을 사용하세요.

## 아키텍처

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Your App      │───▶│  REST API Client │───▶│  Foundry Local  │
│                 │    │                  │    │   Service       │
│ - Custom Logic  │    │ - HTTP Requests  │    │ - Model Loading │
│ - Business Rules│    │ - Authentication │    │ - Inference     │
│ - Data Pipeline │    │ - Error Handling │    │ - Health Check  │
└─────────────────┘    └──────────────────┘    └─────────────────┘
```

## 주요 기능

### 1. **직접 HTTP 통합**
- SDK 종속성 없이 순수 REST API 호출
- 사용자 지정 인증 및 헤더
- 요청 처리에 대한 완전한 제어/및 응답 처리

### 2. **모델 관리**
- 모델을 동적으로 로드 및 언로드
- 상태 모니터링 및 상태 확인
- 성능 지표 수집

### 3. **프로덕션 패턴**
- 지수 백오프를 적용한 재시도 메커니즘
- 내결함성을 위한 회로 차단기
- 포괄적인 로깅 및 모니터링

### 4. **유연한 응답 처리**
- 실시간 애플리케이션을 위한 스트리밍 응답
- 고처리량 시나리오를 위한 일괄 처리
- 사용자 지정 응답 파싱 및 검증

## 사용 예제

### 기본 API 통합
```python
from api_client import CompletionRequest, FoundryAPIClient, ResponseStatus

async with FoundryAPIClient(model_alias="qwen3-0.6b") as client:
    response = await client.complete(
        CompletionRequest(prompt="Explain quantum computing", max_tokens=500)
    )
    if response.status != ResponseStatus.SUCCESS:
        raise RuntimeError(response.error_message)
    print(response.content)
```

### 스트리밍 통합
```python
# Stream responses for real-time applications
async with FoundryAPIClient(model_alias="qwen3-0.6b") as client:
    async for chunk in client.stream_complete(
        CompletionRequest(prompt="Write a story about AI", stream=True)
    ):
        if chunk.status != ResponseStatus.SUCCESS:
            raise RuntimeError(chunk.error_message)
        print(chunk.content, end="", flush=True)
```

### 상태 모니터링
```python
# Check service health
health = await client.health_check()
print(f"Service Status: {health.status}")
print(f"Active Models: {health.loaded_models}")
print(f"Memory Usage: {health.memory_usage}")
```

## 파일 구조

```
07/
├── README.md              # This documentation
├── requirements.txt       # Python dependencies
├── api_client.py         # Core API client implementation
├── health_monitor.py     # Health checking and monitoring
├── examples/
│   ├── basic_usage.py    # Simple API integration example
│   ├── streaming.py      # Streaming response example
│   ├── batch_processing.py # Batch processing example
│   └── production.py     # Production-ready implementation
└── tests/
    ├── test_api_client.py    # Unit tests for API client
    └── test_integration.py   # Integration tests
```

## Microsoft Foundry Local 통합

이 샘플은 Foundry Local v2.5.0 Python SDK 패턴을 따릅니다.

1. **SDK 통합**: 초기화하고 `Configuration` 다음을 사용합니다. `FoundryLocalManager` 싱글턴
2. **REST 엔드포인트**: 다음 항목을 직접 호출하며 `/v1/chat/completions` 기타 엔드포인트도 호출합니다.
3. <strong>인증</strong>: 로컬 서비스 API 키 값을 사용합니다. `none`
4. **모델 관리**: 모델 핸들을 통해 카탈로그 조회, 다운로드, 로드 및 언로드를 수행합니다.
5. **오류 처리**: Microsoft에서 권장하는 오류 코드 및 응답

## 시작하기

1. **종속성 설치**
   ```bash
   pip install -r requirements.txt
   ```

2. **기본 예제 실행**
   ```bash
   python examples/basic_usage.py
   ```

3. **스트리밍 사용해 보기**
   ```bash
   python examples/streaming.py
   ```

4. **프로덕션 설정**
   ```bash
   python examples/production.py
   ```

## 구성

사용자 지정에 사용할 환경 변수:
- `FOUNDRY_MODEL`: 사용할 기본 모델 (기본값: "qwen3-0.6b")
- `FOUNDRY_TIMEOUT`: 요청 시간 제한(초) (기본값: 30)
- `FOUNDRY_RETRIES`: 재시도 횟수 (기본값: 3)
- `FOUNDRY_LOG_LEVEL`: 로깅 수준 (기본값: "INFO")

## 모범 사례

1. **연결 관리**: 성능 향상을 위해 HTTP 연결을 재사용하세요.
2. **오류 처리**: 지수 백오프를 적용한 적절한 재시도 로직을 구현하세요.
3. **리소스 모니터링**: 모델 메모리 사용량 및 성능을 추적하세요.
4. <strong>보안</strong>: 로컬 서비스에서도 적절한 인증을 사용하세요.
5. <strong>테스트</strong>: 단위 테스트와 통합 테스트를 모두 포함하세요.

## 문제 해결

### 일반적인 문제

**서비스가 응답하지 않음**
```bash
# The sample starts the optional service and reads its URL from manager.urls.
```

**모델 로드 문제**
```bash
# Inspect aliases with manager.catalog.list_models(); the sample downloads the selected alias.
```

**연결 오류**
- 선택한 모델 별칭이 SDK 카탈로그에 있는지 확인하세요.
- 방화벽 설정을 확인하세요.
- 인증 헤더가 올바른지 확인하세요.

## 성능 최적화

1. **연결 풀링**: 여러 요청에 세션 객체를 사용하세요.
2. **비동기 작업**: 동시 요청에 asyncio를 활용하세요.
3. <strong>캐싱</strong>: 적절한 경우 모델 응답을 캐시하세요.
4. <strong>모니터링</strong>: 응답 시간을 추적하고 시간 제한을 조정하세요.

## 학습 성과

이 샘플을 완료하면 다음 내용을 이해하게 됩니다.
- Foundry Local과 직접 REST API 통합
- 사용자 지정 HTTP 클라이언트 구현 패턴
- 프로덕션에 적합한 오류 처리 및 모니터링
- Microsoft Foundry Local 서비스 아키텍처
- 로컬 AI 서비스를 위한 성능 최적화 기법

## 다음 단계

- 샘플 08 살펴보기: Windows 11 채팅 애플리케이션
- 샘플 09 사용해 보기: 다중 에이전트 오케스트레이션
- 샘플 10 알아보기: 도구 통합으로 사용하는 Foundry Local

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->