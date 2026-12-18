# 세션 1: Foundry Local 시작하기

## 개요

Microsoft Foundry Local을 사용하여 첫 AI 모델을 설치하고 구성한 뒤 실행하는 방법을 알아봅니다. 이 실습 세션에서는 Phi-4, Qwen, DeepSeek와 같은 모델을 사용해 로컬 추론을 설치부터 첫 채팅 애플리케이션 구축까지 단계별로 소개합니다.

**출시 상태:** Foundry Local은 GA 제품이지만 현재 Python SDK
패키지는 PyPI에서 Alpha로 분류되어 있으며 CLI는 Preview 상태입니다. 이 워크숍
예제에서는 현재 SDK 패키지를 사용합니다. 프로덕션 환경에서 이러한 인터페이스를 사용하기 전에 [패키지 상태](https://pypi.org/project/foundry-local-sdk/)
및 [CLI 수명 주기](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
를 확인하세요.

## 학습 목표

이 세션을 마치면 다음을 할 수 있습니다.

- **설치 및 구성**: 설치 여부를 올바르게 확인하여 Foundry Local 설정
- **CLI 작업 익히기**: 모델 관리 및 배포에 Foundry Local CLI 사용
- **첫 모델 실행**: 로컬 AI 모델을 성공적으로 배포하고 상호작용
- **채팅 앱 구축**: Foundry Local Python SDK를 사용하여 기본 채팅 애플리케이션 만들기
- **로컬 AI 이해**: 로컬 추론 및 모델 관리의 기본 개념 이해

## 사전 요구 사항

### 시스템 요구 사항

- **Windows**: Windows 11 (22H2 이상) 또는 **macOS**: macOS 11 이상 (제한적 지원)
- **RAM**: 최소 8GB, 16GB 이상 권장
- **저장 공간**: 모델용 여유 공간 10GB 이상
- **Python**: 3.11 이상 설치
- **관리자 액세스**: 설치에 필요한 관리자 권한

### 개발 환경

- Python 확장이 포함된 Visual Studio Code (권장)
- 명령줄 액세스 (Windows의 PowerShell, macOS의 Terminal)
- 저장소 복제용 Git (선택 사항)

## 워크숍 진행 순서 (30분)

### 1단계: Foundry Local 설치 (5분)

#### Windows 설치

Windows 패키지 관리자를 사용하여 Foundry Local을 설치합니다.

```powershell
# Install via winget (recommended)
winget install Microsoft.FoundryLocal
```

대안: 다음에서 직접 다운로드 [Microsoft Learn](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)

#### macOS 설치 (제한적 지원)

> [!NOTE]
> macOS 지원은 현재 미리 보기 상태입니다. 최신 제공 여부는 공식 문서를 확인하세요.

사용할 수 있는 경우 Homebrew를 사용하여 설치합니다.

```bash
# If Homebrew formula is available
brew update
brew install foundry-local

# Or manual download (check official docs for latest)
curl -L -o foundry-local.tar.gz "https://download.microsoft.com/foundry-local/latest/macos/foundry-local.tar.gz"
tar -xzf foundry-local.tar.gz
sudo ./install.sh
```

**macOS 사용자를 위한 대안:**
- Windows 11 VM 사용 (Parallels/UTM) 을 사용하고 Windows 단계를 따르세요
- 사용할 수 있는 경우 컨테이너를 통해 실행하고 구성 `FOUNDRY_LOCAL_ENDPOINT`

### 2단계: 설치 확인 (3분)

설치한 후 터미널을 다시 시작하고 Foundry Local이 작동하는지 확인합니다.

```powershell
# Check if Foundry Local is installed correctly
foundry --version

# View available commands
foundry --help
```

예상 출력에는 버전 정보와 사용 가능한 명령이 표시됩니다.

### 3단계: Python 환경 설정 (5분)

이 워크숍을 위한 전용 Python 환경을 만듭니다.

**Windows:**
```powershell
# Create virtual environment
py -m venv .venv

# Activate environment
.\.venv\Scripts\Activate.ps1

# Upgrade pip and install dependencies
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

**macOS/Linux:**
```bash
# Create virtual environment
python3 -m venv .venv

# Activate environment
source .venv/bin/activate

# Upgrade pip and install dependencies
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### 4단계: 첫 모델 실행 (7분)

이제 첫 AI 모델을 로컬에서 실행해 보겠습니다!

#### Phi-4 Mini로 시작하기 (첫 모델로 권장)

```powershell
# Download and start qwen3-0.6b (small CPU model)
foundry run qwen3-0.6b

# Test the model with a simple prompt
foundry complete qwen3-0.6b "Hello, introduce yourself in one sentence"
```

> [!TIP]
> 이 명령은 모델을 다운로드하고 (처음 실행할 때) Foundry Local 서비스를 자동으로 시작합니다.

#### 실행 중인 항목 확인

```powershell
# List available models (shows downloaded models)
foundry model list

# Check service status
foundry server status

# See what models are cached locally
foundry cache list
```

#### 다른 모델 사용해 보기

phi-4-mini가 작동하면 다른 모델도 사용해 보세요.

```powershell
# Larger model with better capabilities
foundry complete gpt-oss-20b "Explain edge AI in simple terms"

# Fast, efficient model
foundry complete qwen2.5-0.5b "What are the benefits of local AI inference?"
```

### 5단계: 첫 채팅 애플리케이션 구축 (10분)

이제 방금 시작한 모델을 사용하는 Python 애플리케이션을 만들어 보겠습니다.

#### 채팅 스크립트 만들기

라는 이름으로 새 파일을 만듭니다 `my_first_chat.py` (또는 제공된 샘플을 사용합니다):

```python
#!/usr/bin/env python3
"""
My First Foundry Local Chat Application
Using the Foundry Local SDK 2.5.0 Python API
"""

import os
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

def main():
    # Get model alias from environment or use default
    alias = os.getenv("FOUNDRY_LOCAL_ALIAS", "qwen3-0.6b")

    try:
        # Configure and initialize the SDK singleton with its optional web service.
        config = Configuration(
            app_name="edgeai-for-beginners-workshop",
            web=Configuration.WebService(urls="http://127.0.0.1:0"),
        )
        FoundryLocalManager.initialize(config)
        manager = FoundryLocalManager.instance

        # Resolve, download, and load the requested catalog model.
        model = manager.catalog.get_model(alias)
        if model is None:
            raise ValueError(f"Model {alias!r} was not found in the catalog")
        model.download()
        model.load()
        model_id = model.id

        # Start the optional service before reading its bound endpoint.
        manager.start_web_service()
        endpoint = f"{manager.urls[0].rstrip('/')}/v1"
        client = OpenAI(base_url=endpoint, api_key="none")

        print("🤖 Welcome to your first local AI chat!")
        print(f"🤖 Using model: {alias} -> {model_id}")
        print(f"🌐 Endpoint: {endpoint}")
        print("�💡 Type 'quit' to exit\n")

    except Exception as e:
        print(f"❌ Failed to initialize Foundry Local: {e}")
        print("💡 Make sure Foundry Local is installed: foundry --version")
        return

    while True:
        # Get user input
        user_message = input("You: ").strip()

        if user_message.lower() in ['quit', 'exit', 'bye']:
            print("👋 Goodbye!")
            break

        if not user_message:
            continue

        try:
            # Send message to local AI model
            response = client.chat.completions.create(
                model=model_id,
                messages=[
                    {"role": "system", "content": "You are a helpful AI assistant running locally."},
                    {"role": "user", "content": user_message}
                ],
                max_tokens=200,
                temperature=0.7
            )

            # Display the response
            ai_response = response.choices[0].message.content
            print(f"🤖 AI: {ai_response}\n")

        except Exception as e:
            print(f"❌ Error: {e}")
            print("💡 Check service status: foundry server status\n")

if __name__ == "__main__":
    main()
```

> [!TIP]
> **관련 예제**: 더 고급 사용법은 다음을 참조하세요.
>
> - **Python 샘플**: `Workshop/samples/session01/chat_bootstrap.py` - 스트리밍 응답 및 오류 처리 포함
> - **Jupyter Notebook**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - 자세한 설명이 포함된 대화형 버전

#### 채팅 애플리케이션 테스트

```powershell
# The SDK initializes Foundry Local and loads the catalog model.
# Just run your chat application
python my_first_chat.py
```

대안: 제공된 샘플을 바로 사용

```powershell
# Try the complete sample with streaming support
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
```

또는 대화형 노트북을 살펴보세요
워크숍/노트북/session01_chat_bootstrap.ipynb를 VS Code에서 엽니다

다음 예시 대화를 시도해 보세요.

- “Microsoft Foundry Local이란 무엇인가요?”
- “AI 모델을 로컬에서 실행할 때의 이점 3가지를 나열해 주세요.”
- “엣지 AI를 이해하도록 도와주세요.”

## 배운 내용

축하합니다! 다음 작업을 성공적으로 완료했습니다.

1. ✅ **Foundry Local 설치** 및 작동 여부 확인
2. ✅ **첫 AI 모델 시작** (qwen3-0.6b) 로컬에서
3. ✅ **여러 모델 테스트** 명령줄을 통해
4. ✅ **채팅 애플리케이션 구축** 로컬 AI에 연결되는
5. ✅ **로컬 AI 추론 경험** 클라우드에 의존하지 않고

## 실행 과정 이해하기

### 로컬 AI 추론

- AI 모델은 컴퓨터에서만 실행됩니다
- 클라우드로 데이터가 전송되지 않습니다
- CPU를 사용하여 응답이 로컬에서 생성됩니다/GPU
- 개인 정보 보호 및 보안이 유지됩니다

### 모델 관리

- `foundry run` 모델을 다운로드하고 시작합니다
- **Foundry Local SDK 2.5.0** 관리자, 선택적 웹 서비스 및 카탈로그 모델을 초기화합니다
- 모델은 나중에 사용할 수 있도록 로컬에 캐시됩니다
- 여러 모델을 다운로드할 수 있지만 일반적으로 한 번에 하나만 실행됩니다
- 서비스가 모델 수명 주기를 자동으로 관리합니다

### SDK와 CLI 방식

- **CLI 방식**: 를 사용하여 모델을 수동으로 관리 `foundry run <model>`
- **SDK 방식**: 초기화 `FoundryLocalManager` 를 사용하여 `Configuration`한 다음 다운로드/하고 카탈로그 모델을 로드
- **권장 사항**: 애플리케이션에는 SDK를, 테스트와 탐색에는 CLI를 사용하세요

## 자주 사용하는 명령어 참고

### 필수 CLI 명령어

```powershell
# Installation & Setup
foundry --version              # Check installation
foundry --help                 # View all commands

# Model Management
foundry model list             # List available models
foundry run <model>      # Download and start a model
foundry complete <model> "text"  # One-shot prompt
foundry cache list             # Show downloaded models

# Service Management
foundry server status         # Check if service is running
foundry server start          # Start the service manually
foundry server stop           # Stop the service
```

### 모델 권장 사항

- **qwen3-0.6b**: CPU에서 실행 가능한 소형 입문용 모델
- **phi-4-mini**: 더 큰 범용 모델
- **qwen2.5-0.5b**: 가장 빠른 추론, 최소 메모리 사용
- **gpt-oss-20b**: 더 높은 품질의 응답, 더 많은 리소스 필요
- **qwen2.5-coder-0.5b**: 프로그래밍 및 코드 작업에 최적화

## 문제 해결

### “Foundry 명령을 찾을 수 없음”

**해결 방법:**

```powershell
# Restart your terminal after installation
# Or manually add to PATH (Windows)
$env:PATH += ";C:\Program Files\Microsoft\FoundryLocal"
```

### “모델을 로드하지 못함”

**해결 방법:**

```powershell
# Check available system memory
foundry server status

# Try a smaller model first
foundry run qwen3-0.6b

# Check disk space for model downloads
# Models are stored in: %USERPROFILE%\.foundry\models (Windows)
```

### “localhost 연결이 거부됨”

**해결 방법:**

```powershell
# Check if service is running
foundry server status

# Start service if needed
foundry server start

# Use the URL and port shown by `foundry server status`.
```

## 다음 단계

### 바로 실행할 다음 작업

1. **실험해 보기** 다양한 모델과 프롬프트를 사용하여
2. <strong>수정하기</strong> 채팅 애플리케이션을 수정하여 다른 모델 시도
3. <strong>만들기</strong> 자체 프롬프트를 만들고 응답 테스트
4. <strong>살펴보기</strong> 세션 2: RAG 애플리케이션 구축

### 심화 학습 경로

1. **세션 2**: RAG를 사용하여 AI 솔루션 구축 (검색 증강 생성)
2. **세션 3**: 다양한 오픈 소스 모델 비교
3. **세션 4**: 최첨단 모델 사용
4. **세션 5**: 멀티 에이전트 AI 시스템 구축

## 환경 변수 (선택 사항)

더 고급 사용법을 위해 다음 환경 변수를 설정할 수 있습니다.

| 변수 | 용도 | 예제 |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | 사용할 기본 모델 | `qwen3-0.6b` |
| `FOUNDRY_LOCAL_ENDPOINT` | 엔드포인트 URL 재정의 | `http://localhost:<port>/v1` |

프로젝트 디렉터리에 `.env` 파일을 만듭니다.
```
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
```

를 `<port>` 으로 바꾸세요. 포트는 `foundry server status`.

## 추가 리소스

### 문서

- [Foundry Local Python SDK 참조](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/reference/reference-sdk?pivots=programming-language-python)
- [Foundry Local 설치 가이드](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)
- [모델 카탈로그](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/models)

### 샘플 코드

- **Session01 Python 샘플**: `Workshop/samples/session01/chat_bootstrap.py` 스트리밍 기능이 포함된 완전한 채팅 앱
- **Session01 Notebook**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` 대화형 튜토리얼
- [Module08 Sample 01](../Module08/samples/01/README.md) REST 채팅 빠른 시작
- [Module08 Sample 02](../Module08/samples/02/README.md) OpenAI SDK 통합
- [Module08 Sample 03](../Module08/samples/03/README.md) 모델 검색 및 벤치마킹

### 커뮤니티

- [Foundry Local GitHub 토론](https://github.com/microsoft/Foundry-Local/discussions)
- [Azure AI 커뮤니티](https://techcommunity.microsoft.com/category/artificialintelligence)

---

**세션 시간**: 실습 30분 + 질의응답 15분
<strong>난이도</strong>: 초급
**사전 요구 사항**: Windows 11/macOS 11 이상, Python 3.11 이상, 관리자 액세스

## 워크숍 예제 시나리오

### 실제 상황

<strong>시나리오</strong>: 한 기업의 IT 팀이 민감한 직원 피드백을 외부 서비스로 전송하지 않고 처리하기 위해 온디바이스 AI 추론을 평가해야 합니다.

<strong>목표</strong>: 완전한 데이터 프라이버시를 유지하면서 로컬 AI 모델이 1초 미만의 지연 시간으로 양질의 응답을 제공할 수 있음을 보여 줍니다.

### 테스트 프롬프트

설정을 검증하려면 다음 프롬프트를 사용하세요.

```json
[
    "List two benefits of local inference.",
    "Summarize why keeping data on device improves privacy.",
    "Give one trade-off when choosing a small model over a large model."
]
```

### 성공 기준

- ✅ 모든 프롬프트에 2초 이내로 응답
- ✅ 로컬 컴퓨터 밖으로 데이터가 전송되지 않음
- ✅ 관련성 있고 유용한 응답
- ✅ 채팅 애플리케이션이 원활하게 작동

이 검증을 통해 Foundry Local 설정이 세션 2~6의 심화 워크숍을 진행할 준비가 되었는지 확인할 수 있습니다.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->