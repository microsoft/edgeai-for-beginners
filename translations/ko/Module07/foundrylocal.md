# Windows 및 Mac에서의 Foundry Local

이 가이드에서는 Windows와 Mac에 Microsoft Foundry Local을 설치하고 실행하며 통합하는 방법을 안내합니다. 모든 단계와 명령은 Microsoft Learn 문서를 기준으로 검증되었습니다.

- 시작하기: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- 아키텍처: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- CLI 참조: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- SDK 통합: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- HF 모델 컴파일 (BYOM): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models
- Windows AI: 로컬과 클라우드 비교: https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers

## 1) 설치 / Windows에서 업그레이드

- 설치:
```cmd
winget install Microsoft.FoundryLocal
```
- 업그레이드:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```
- 버전 확인:
```cmd
foundry --version
```
     
**설치 / Mac**

**macOS**: 
터미널을 열고 다음 명령을 실행합니다:
```bash
   brew tap microsoft/foundrylocal
   brew install foundrylocal
```

## 2) CLI 기본 사항 (세 가지 범주)

- 모델:
```cmd
foundry model --help
foundry model list
foundry run qwen3-0.6b
```
- 서비스:
```cmd
foundry server --help
foundry server status
foundry status
```
- 캐시:
```cmd
foundry cache --help
foundry cache list
```

참고:
- 서비스는 OpenAI 호환 REST API를 제공합니다. 엔드포인트 포트는 동적으로 할당되므로, 다음을 사용해 `foundry server status` 포트를 확인하세요.
- 편리하게 사용하려면 SDK를 이용하세요. 지원되는 경우 SDK가 엔드포인트 검색을 자동으로 처리합니다.
- Windows용 Foundry Local v2.5.0에서 small-chat 별칭은 `qwen3-0.6b` 에 매핑됩니다 `qwen3-0.6b-generic-cpu:4`. CLI에서는 별칭을 사용하고 OpenAI 호환 요청에서는 확인된 변형 ID를 사용하세요. 카탈로그 항목과 사용 가능한 변형은 장치, 하드웨어 및 카탈로그의 이용 가능 여부에 따라 달라집니다. 대상 컴퓨터에서 `foundry model list` 를 확인하세요.
- 다음을 참조하세요: [Foundry Local v2.5.0 릴리스 노트](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0), [v2.5.0 SDK 빠른 시작](https://github.com/microsoft/foundry-local/blob/releases/rel-2.5.0/README.md)및 [최신 SDK 참조 문서](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current).

## 3) 로컬 엔드포인트 검색 (동적 포트)

Foundry Local은 서비스가 시작될 때마다 동적 포트를 할당합니다:
```cmd
foundry server status
```
보고된 `http://localhost:<PORT>` 을 기본 URL로 `base_url` OpenAI 호환 경로와 함께 사용하세요 (예: `/v1/chat/completions`).

## 4) OpenAI Python SDK로 빠르게 테스트하기

```cmd
set BASE_URL=http://localhost:PORT
python - <<PY
from openai import OpenAI
client = OpenAI(base_url="%BASE_URL%/v1", api_key="")
resp = client.chat.completions.create(
    model="qwen3-0.6b-generic-cpu:4",
    messages=[{"role":"user","content":"Say hello from Foundry Local."}],
    max_tokens=64,
)
print(resp.choices[0].message.content)
PY
```
참조:
- SDK 통합: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

## 5) 자체 모델 사용 (Olive로 컴파일)

카탈로그에 없는 모델이 필요하다면 Olive를 사용해 Foundry Local용 ONNX로 컴파일하세요.

전체적인 흐름 (단계는 문서를 참조하세요):
```cmd
foundry cache cd models
foundry cache list
foundry run qwen3-0.6b
```
문서:
- BYOM 컴파일: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## 6) 문제 해결

- 서비스 상태와 로그 확인:
```cmd
foundry server status
foundry status
```
- 캐시 삭제 또는 이동:
```cmd
foundry cache list
foundry cache remove <model>
foundry cache cd <path>
```
- 최신 프리뷰로 업데이트:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```

## 7) 관련 Windows 개발자 환경

- Foundry Local과 Windows ML을 포함한 Windows의 로컬 및 클라우드 AI 선택지:
  https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers
- Foundry Local을 사용하는 VS Code AI Toolkit (을 사용해 `foundry server status` 채팅 엔드포인트 URL을 가져오세요):
  https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture#key-components

[다음: Windows 개발자](./windowdeveloper.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->