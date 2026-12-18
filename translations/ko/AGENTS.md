# AGENTS.md

> **EdgeAI for Beginners 기여자를 위한 개발자 가이드**
> 
> 이 문서는 이 저장소에서 작업하는 개발자, AI 에이전트 및 기여자를 위한 종합 정보를 제공합니다. 설정, 개발 워크플로, 테스트 및 모범 사례를 다룹니다.
> 
> **최종 업데이트**: 2026년 12월 12일 | **문서 버전**: 3.1

## 목차

- [프로젝트 개요](#project-overview)
- [저장소 구조](#repository-structure)
- [필수 요건](#prerequisites)
- [설정 명령](#setup-commands)
- [개발 워크플로](#development-workflow)
- [테스트 안내](#testing-instructions)
- [코드 스타일 가이드라인](#code-style-guidelines)
- [풀 리퀘스트 가이드라인](#pull-request-guidelines)
- [번역 시스템](#translation-system)
- [Foundry Local 통합](#foundry-local-integration)
- [빌드 및 배포](#build-and-deployment)
- [일반적인 문제 및 문제 해결](#common-issues-and-troubleshooting)
- [추가 자료](#additional-resources)
- [프로젝트별 참고 사항](#project-specific-notes)
- [도움 받기](#getting-help)

## 프로젝트 개요

EdgeAI for Beginners는 소형 언어 모델을 활용한 엣지 AI 개발을 가르치는 종합 교육 저장소입니다 (SLM)이 과정에서는 Microsoft Foundry Local과 다양한 AI 프레임워크를 사용하여 EdgeAI 기본 개념, 모델 배포, 최적화 기법 및 프로덕션 준비가 완료된 구현을 다룹니다.

**주요 기술:**
- 일반 샘플에는 Python 3.8 이상, Foundry Local SDK 샘플에는 Python 3.11 이상
- .NET C# (AI/ML 샘플)
- JavaScript/Electron을 사용하는 Node.js (데스크톱 애플리케이션용)
- Microsoft Foundry Local SDK
- Microsoft Windows ML 
- VSCode AI Toolkit
- OpenAI SDK
- AI 프레임워크: LangChain, Semantic Kernel, Chainlit
- 모델 최적화: Llama.cpp, Microsoft Olive, OpenVINO, Apple MLX

**저장소 유형:** 8개 모듈과 10개의 종합 샘플 애플리케이션이 포함된 교육 콘텐츠 저장소

**아키텍처:** 엣지 AI 배포 패턴을 보여주는 실습 샘플이 포함된 다중 모듈 학습 과정

## 저장소 구조

```
edgeai-for-beginners/
├── introduction.md          # Course introduction and overview
├── Module01-07/            # Core educational modules (Markdown)
├── Module08/               # Foundry Local toolkit with 10 samples
│   ├── samples/01-06/     # Foundation samples (Python)
│   ├── samples/07/        # API client (Python)
│   ├── samples/08/        # Windows 11 chat app (Electron)
│   └── samples/09-10/     # Advanced multi-agent systems (Python)
├── Workshop/               # Hands-on workshop materials
│   ├── samples/           # Workshop Python samples with utilities
│   │   ├── session01/     # Chat bootstrap samples
│   │   ├── session02-06/  # Progressive workshop sessions
│   │   └── util/          # Workshop utility modules
│   ├── notebooks/         # Jupyter notebook tutorials
│   └── scripts/           # Validation and testing tools
├── translations/          # Multi-language translations (50+ languages)
├── translated_images/     # Localized images
└── imgs/                  # Course images and assets
```

## 필수 요건

### 필수 도구

- **Python 3.11+** - Foundry Local SDK 2.5.0 샘플용. 다른 예제에는 별도의 요구 사항이 있을 수 있습니다.
- **Node.js 16+** - Electron 샘플 애플리케이션용
- **Git** - 버전 관리용
- **Microsoft Foundry Local** - AI 모델을 로컬에서 실행하는 데 사용

### 권장 도구

- **Visual Studio Code** - Python, Jupyter 및 Pylance 확장 포함
- **Windows Terminal** - 더욱 편리한 명령줄 환경용 (Windows 사용자)
- **Docker** - 컨테이너 기반 개발용 (선택 사항)

### 시스템 요구 사항

- **RAM**: 최소 8GB, 다중 모델 시나리오에는 16GB 이상 권장
- **저장 공간**: 모델 및 종속성을 위한 여유 공간 10GB 이상
- **운영 체제**: Windows 10/11, macOS 11 이상 또는 Linux (Ubuntu 20.04 이상)
- <strong>하드웨어</strong>: AVX2를 지원하는 CPU; GPU (CUDA, Qualcomm NPU) 선택 사항이지만 권장

### 사전 지식

- Python 프로그래밍에 대한 기본적인 이해
- 명령줄 인터페이스 사용 경험
- AI/ML 개념에 대한 이해 (샘플 개발용)
- Git 워크플로 및 풀 리퀘스트 프로세스

## 설정 명령

### 저장소 설정

```bash
# Clone the repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners

# No build step required - this is primarily an educational content repository
```

### Python 샘플 설정 (Module08 및 Workshop 샘플)

```bash
# Create and activate virtual environment
python -m venv .venv
# On Windows
.venv\Scripts\activate
# On macOS/Linux
source .venv/bin/activate

# Install Foundry Local SDK and dependencies
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"

# Install additional dependencies for Module08 samples
cd Module08
pip install -r requirements.txt

# Install Workshop dependencies
cd ../Workshop
pip install -r requirements.txt
```

### Node.js 샘플 설정 (샘플 08 - Windows Chat App)

```bash
cd Module08/samples/08
npm install

# Start in development mode
npm run dev

# Build for production
npm run build

# Create installer
npm run dist
```

### Foundry Local 설정

샘플을 실행하려면 Foundry Local이 필요합니다. 공식 저장소에서 다운로드하고 설치하세요:

**설치:**
- **Windows**: `winget install Microsoft.FoundryLocal`
- **macOS**: `brew tap microsoft/foundrylocal && brew install foundrylocal`
- <strong>수동</strong>: 다음에서 다운로드 [릴리스 페이지](https://github.com/microsoft/Foundry-Local/releases)

**빠른 시작:**
```bash
# Run a small model in the current Foundry Local catalog
foundry run qwen3-0.6b

# List available models
foundry model list

# Check service status
foundry server status
```

<strong>참고</strong>: Foundry Local은 하드웨어에 가장 적합한 모델 변형을 자동으로 선택합니다 (CUDA GPU, Qualcomm NPU 또는 CPU).

### GA 상태 및 API 안내

- Microsoft는 Foundry Local의 일반 공급을 발표했지만, 각 SDK 또는 도구의 수명 주기가 동일하다고 가정하지 마세요. 2026-12-13 기준 최신 Python 패키지는 `foundry-local-sdk` 2.5.0이며, PyPI에서 Alpha로 분류되어 있습니다. 이전 1.2.4 패키지도 Alpha로 분류되어 있습니다. 이 샘플에는 버전이 고정된 2.5.0 패키지를 사용하되, 공식 패키지 메타데이터에 GA 릴리스가 명시될 때까지 Python API를 Alpha로 설명하세요.
- Foundry Local CLI는 Microsoft Learn에서 Preview로 표시됩니다. 최신 CLI 릴리스는 `cli-preview-0.14.0`입니다. CLI 안내는 GA가 아니라 Preview로 설명하세요.
- 이 과정의 Azure 클라우드 예제는 일반 공급된 Microsoft Foundry Models v1 OpenAI 호환 API를 사용합니다. 기본 URL은 다음과 같이 설정하세요: `<resource-endpoint>/openai/v1/`; 날짜가 지정된 `api-version` 매개 변수는 추가하지 마세요. 이 과정에서는 현재 `azure-ai-projects`을 사용하지 않으므로, 사용하지 않는 종속성으로 추가하지 마세요.
- 과정 환경에서 사용하는 OpenAI Python 클라이언트의 최소 버전은 `3.68.0`입니다. requirements 파일과 노트북 설치 셀에서 이 최소 버전을 일치시키세요.

공식 상태 참조 자료:

- [Foundry Local GA 발표](https://devblogs.microsoft.com/foundry/foundry-local-ga/)
- [PyPI의 Foundry Local Python SDK](https://pypi.org/project/foundry-local-sdk/)
- [Foundry Local CLI 참조](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
- [Microsoft Foundry Models v1 API 수명 주기](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [PyPI의 OpenAI Python SDK](https://pypi.org/project/openai/)

## 개발 워크플로

### 콘텐츠 개발

이 저장소에는 주로 **Markdown 교육 콘텐츠가 포함되어 있습니다**. 변경할 때는 다음을 따르세요:

1. 적절한 모듈 디렉터리의 `.md` 파일을 편집하세요
2. 기존 서식 패턴을 따르세요
3. 코드 예제가 정확하고 테스트되었는지 확인하세요
4. 필요한 경우 해당 번역 콘텐츠를 업데이트하세요 (또는 자동화에 맡기세요)

### 샘플 애플리케이션 개발

Module08 Python 샘플의 경우 (샘플 01~07, 09~10):
```bash
cd Module08
python samples/01/chat_quickstart.py "Test message"
```

Workshop Python 샘플의 경우:
```bash
cd Workshop/samples/session01
python chat_bootstrap.py "Test message"
```

Electron 샘플의 경우 (샘플 08):
```bash
cd Module08/samples/08
npm run dev  # Development with hot reload
```

### 샘플 애플리케이션 테스트

Python 샘플에는 자동화된 테스트가 없지만, 실행하여 검증할 수 있습니다:
```bash
# Test basic chat functionality
python samples/01/chat_quickstart.py "Hello"

# Test with specific model
set MODEL=phi-4-mini
python samples/02/openai_sdk_client.py
```

Electron 샘플에는 테스트 인프라가 있습니다:
```bash
cd Module08/samples/08
npm test           # Run unit tests
npm run test:e2e   # Run end-to-end tests
npm run lint       # Check code style
```

## 테스트 안내

### 콘텐츠 유효성 검사

이 저장소는 자동 번역 워크플로를 사용합니다. 번역에 대한 수동 테스트는 필요하지 않습니다.

**콘텐츠 변경 사항 수동 검증:**
1. 미리 보기로 Markdown 렌더링을 검토하세요 `.md` 파일
2. 모든 링크가 유효한 대상을 가리키는지 확인하세요
3. 문서에 포함된 코드 조각을 테스트하세요
4. 이미지가 올바르게 표시되는지 확인하세요

### 샘플 애플리케이션 테스트

**Module08/샘플/08 (Electron 앱) 은 포괄적인 테스트를 갖추고 있습니다:**
```bash
cd Module08/samples/08

# Run all tests
npm test

# Run unit tests only
npm test -- --testPathPattern=unit

# Run integration tests
npm run test:integration

# Run E2E tests
npm run test:e2e

# Check test coverage
npm test -- --coverage
```

**Python 샘플은 수동으로 테스트해야 합니다:**
```bash
# Module08 samples
python samples/01/chat_quickstart.py "Test prompt"
python samples/04/chainlit_rag.py
python samples/09/multi_agent_system.py

# Workshop samples
cd Workshop/samples/session01
python chat_bootstrap.py "Test prompt"

# Use Workshop validation tools
cd Workshop/scripts
python validate_samples.py  # Validate syntax and imports
python test_samples.py      # Run smoke tests
```

## 코드 스타일 가이드라인

### Markdown 콘텐츠

- 제목 계층 구조를 일관되게 사용하세요 (# 제목에는 ## 주요 섹션에는 ### 하위 섹션에는)
- 언어 지정자가 포함된 코드 블록을 사용하세요: ```python, ```bash, ```javascript
- 표, 목록 및 강조에는 기존 서식을 따르세요
- 읽기 편한 줄 길이를 유지하세요 (다음을 목표로 하세요 ~80~100자. 단, 엄격한 제한은 아닙니다)
- 내부 참조에는 상대 링크를 사용하세요

### Python 코드 스타일

- PEP 8 규칙을 따르세요
- 적절한 경우 타입 힌트를 사용하세요
- 함수와 클래스에 독스트링을 포함하세요
- 의미 있는 변수 이름을 사용하세요
- 함수는 한 가지 역할에 집중하고 간결하게 작성하세요

### JavaScript/Node.js 코드 스타일

```bash
# Electron sample follows ESLint configuration
cd Module08/samples/08
npm run lint        # Check for style issues
npm run lint:fix    # Auto-fix style issues
npm run format      # Format with Prettier
```

**주요 규칙:**
- 샘플 08에 ESLint 설정이 제공됩니다
- 코드 서식에는 Prettier를 사용하세요
- 최신 ES6+ 구문을 사용하세요
- 코드베이스의 기존 패턴을 따르세요

## 풀 리퀘스트 가이드라인

### 기여 워크플로

1. **저장소를 포크하세요** 그리고 다음에서 새 브랜치를 만드세요 `main`
2. **변경 사항을 적용하세요** 코드 스타일 가이드라인을 따르세요
3. **철저히 테스트하세요** 위의 테스트 안내를 따르세요
4. **명확한 메시지로 커밋하세요** Conventional Commits 형식을 따르세요
5. **포크에 푸시하세요** 그리고 풀 리퀘스트를 만드세요
6. **피드백에 응답하세요** 검토 중 유지 관리 담당자가 제공하는 피드백에 응답하세요

### 브랜치 이름 지정 규칙

- `feature/<module>-<description>` - 새 기능 또는 콘텐츠용
- `fix/<module>-<description>` - 버그 수정용
- `docs/<description>` - 문서 개선용
- `refactor/<description>` - 코드 리팩터링용

### 커밋 메시지 형식

다음을 따르세요 [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(<scope>): <description>

[optional body]

[optional footer]
```

**예시:**
```
feat(Module08): add intent-based routing notebook
docs(AGENTS): update Foundry Local setup instructions
fix(samples/08): resolve Electron build issue
```

### 제목 형식
```
[ModuleXX] Brief description of change
```
또는
```
[Module08/samples/XX] Description for sample changes
```

### 행동 강령

모든 기여자는 다음을 준수해야 합니다 [Microsoft 오픈 소스 행동 강령](https://opensource.microsoft.com/codeofconduct/)을 검토하세요 [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) 기여하기 전에 확인하세요.

### 제출 전 확인 사항

**콘텐츠 변경 사항의 경우:**
- 수정한 모든 Markdown 파일을 미리 보기하세요
- 링크와 이미지가 작동하는지 확인하세요
- 오타와 문법 오류를 확인하세요

**샘플 코드 변경 사항의 경우 (Module08/샘플/08):**
```bash
npm run lint
npm test
```

**Python 샘플 변경 사항의 경우:**
- 샘플이 오류 없이 실행되는지 테스트하세요
- 오류 처리가 작동하는지 확인하세요
- Foundry Local과의 호환성을 확인하세요

### 검토 프로세스

- 교육 콘텐츠 변경 사항은 정확성과 명확성을 기준으로 검토됩니다
- 코드 샘플은 기능을 테스트합니다
- 번역 업데이트는 GitHub Actions에서 자동으로 처리됩니다

## 번역 시스템

**중요:** 이 저장소에서는 GitHub Actions를 통해 자동 번역을 수행합니다.

- 번역 파일은 `/translations/` 디렉터리에 있습니다 (50개 이상의 언어)
- 다음 워크플로를 통해 `co-op-translator.yml` 자동으로 처리됩니다
- **번역 파일을 직접 편집하지 마세요** - 덮어쓰여집니다
- 루트 및 모듈 디렉터리의 영어 원본 파일만 편집하세요
- 번역은 다음 브랜치에 푸시할 때 자동으로 생성됩니다 `main` 브랜치

## Foundry Local 통합

대부분의 Module08 샘플을 실행하려면 Microsoft Foundry Local이 실행 중이어야 합니다.

### 설치 및 설정

**Foundry Local 설치:**
```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Python SDK 설치:**
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### Foundry Local 시작
```bash
# Start the runtime and run a small model from the current catalog
foundry run qwen3-0.6b

# Check service status
foundry server status

# List available models
foundry model list
```

### SDK 사용 (Python)
```python
from foundry_local_sdk import (
    ChatSession,
    Configuration,
    FoundryLocalManager,
    MessageItem,
    Request,
    TextItem,
)

FoundryLocalManager.initialize(Configuration(app_name="EdgeAIForBeginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen3-0.6b")
if model is None:
    raise RuntimeError("The qwen3-0.6b alias is not available in this catalog.")
model.download()
model.load()

with ChatSession(model) as session:
    with Request().add_item(MessageItem.user("Hello!")) as request:
        with session.process_request(request) as response:
            for item in response:
                if isinstance(item, TextItem):
                    print(item.text)

model.unload()
manager.close()
```

### Foundry Local 확인
```bash
# Service status and endpoint
foundry server status

# List loaded models (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models

# Note: Port is displayed when running 'foundry server status'
```

### 샘플용 환경 변수

대부분의 샘플은 다음 환경 변수를 사용합니다:
```bash
# Foundry Local configuration
# Model alias used by the local samples
set MODEL=qwen3-0.6b
# The in-process SDK does not require an API key. HTTP samples may use a
# placeholder key when they explicitly start the optional local web service.
set API_KEY=none

# Optional HTTP endpoint (only for samples using the web service).
# Replace PORT with the port reported by the running service.
set BASE_URL=http://localhost:PORT

# Microsoft Foundry project clients use this endpoint with Microsoft Entra ID.
set FOUNDRY_PROJECT_ENDPOINT=https://your-resource.services.ai.azure.com/api/projects/your-project

# OpenAI-compatible Microsoft Foundry endpoints accept a key or bearer token.
set AZURE_INFERENCE_CREDENTIAL=your-key-or-token
```

<strong>참고</strong>: Foundry Local SDK 2.5.0은 기본적으로 프로세스 내에서 추론을 실행합니다. OpenAI 호환 HTTP를 사용하는 샘플에서는 선택적 웹 서비스를 명시적으로 시작하고 서비스가 제공하는 URL을 사용해야 합니다. 카탈로그 별칭과 사용 가능한 변형은 하드웨어에 따라 다르며 시간이 지나면서 변경될 수 있습니다. Python 패키지는 Alpha로 분류되고 CLI는 Preview입니다.

## 빌드 및 배포

### 콘텐츠 배포

이 저장소는 주로 문서로 구성되어 있으므로 콘텐츠 빌드 프로세스가 필요하지 않습니다.

### 샘플 애플리케이션 빌드

**Electron 애플리케이션 (Module08/샘플/08):**
```bash
cd Module08/samples/08

# Development build
npm run dev

# Production build
npm run build

# Create Windows installer
npm run dist

# Create portable executable
npm run pack
```

**Python 샘플:**
빌드 프로세스가 없습니다. 샘플은 Python 인터프리터로 직접 실행합니다.

## 일반적인 문제 및 문제 해결

> <strong>팁</strong>: 다음에서 확인하세요 [GitHub Issues](https://github.com/microsoft/edgeai-for-beginners/issues) 알려진 문제와 해결 방법을 확인하세요.

### 심각한 문제 (차단됨)

#### Foundry Local이 실행되지 않음
**문제:** 샘플 실행 시 연결 오류가 발생함

**해결 방법:**
```bash
# Check if service is running
foundry server status

# Start service with a model
foundry run qwen3-0.6b

# Or explicitly start service
foundry server start

# List loaded models
foundry model list

# Verify via REST API (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models
```

### 일반적인 문제 (보통)

#### Python 가상 환경 문제
**문제:** 모듈 가져오기 오류

**해결 방법:**
```bash
# Ensure virtual environment is activated
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

#### Electron 빌드 문제
**문제:** npm install 또는 빌드 실패

**해결 방법:**
```bash
cd Module08/samples/08
# Clean install
npm run clean
rm -rf node_modules package-lock.json
npm install
```

### 워크플로 문제 (경미)

#### 번역 워크플로 충돌
**문제:** 번역 PR과 변경 사항 간 충돌

**해결 방법:**
- 영어 원본 파일만 편집하세요
- 번역은 자동화된 워크플로에 맡기세요
- 충돌이 발생하면 번역이 병합된 후 `main` 을 브랜치에 병합하세요

#### 모델 다운로드 실패
**문제:** Foundry Local에서 모델을 다운로드하지 못함

**해결 방법:**
```bash
# Check internet connectivity
# Clear model cache and retry
foundry cache remove <model-alias>
foundry run <model-alias>

# Check available disk space (models can be 2-16GB)
# Verify firewall settings allow downloads
```

## 추가 자료

### 학습 경로
- **초급 경로:** 모듈 01~02 (7~9시간)
- **중급 경로:** 모듈 03~04 (9~11시간)
- **고급 경로:** 모듈 05~07 (12~15시간)
- **전문가 경로:** 모듈 08 (8~10시간)
- **실습 워크숍:** Workshop 자료 (6~8시간)

### 주요 모듈 콘텐츠
- **Module01:** EdgeAI 기본 개념 및 실제 사례 연구
- **Module02:** 소형 언어 모델 (SLM) 제품군 및 아키텍처
- **Module03:** 로컬 및 클라우드 배포 전략
- **Module04:** 여러 프레임워크를 활용한 모델 최적화 (Llama.cpp, Microsoft Olive, OpenVINO, Qualcomm QNN, Apple MLX)
- **Module05:** SLMOps - 프로덕션 운영
- **Module06:** AI 에이전트 및 함수 호출
- **Module07:** 플랫폼별 구현
- **Module08:** 10개의 포괄적인 샘플을 포함한 Foundry Local 툴킷

### 외부 종속성
- [Microsoft Foundry Local](https://github.com/microsoft/Foundry-Local) - OpenAI 호환 API를 제공하는 로컬 AI 모델 런타임
  - [문서](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
  - [Python SDK 2.5.0](https://github.com/microsoft/Foundry-Local/blob/releases/rel-2.5.0/sdk_v2/python/README.md)
  - [JavaScript SDK](https://github.com/microsoft/Foundry-Local/tree/main/sdk/javascript)
- [Llama.cpp](https://github.com/ggml-org/llama.cpp) - 최적화 프레임워크
- [Microsoft Olive](https://microsoft.github.io/Olive/) - 모델 최적화 툴킷
- [OpenVINO](https://docs.openvino.ai/) - Intel의 최적화 툴킷

## 프로젝트별 참고 사항

### Module08 샘플 애플리케이션

저장소에는 10개의 포괄적인 샘플 애플리케이션이 포함되어 있습니다:

1. **01-REST Chat Quickstart** - 기본 OpenAI SDK 통합
2. **02-OpenAI SDK Integration** - 고급 SDK 기능
3. **03-Model Discovery & Benchmarking** - 모델 비교 도구
4. **04-Chainlit RAG Application** - 검색 증강 생성
5. **05-Multi-Agent Orchestration** - 기본 에이전트 조정
6. **06-Models-as-Tools Router** - 지능형 모델 라우팅
7. **07-Direct API Client** - 저수준 API 통합
8. **08-Windows 11 Chat App** - 네이티브 Electron 데스크톱 애플리케이션
9. **09-Advanced Multi-Agent System** - 복잡한 에이전트 오케스트레이션
10. **10-Foundry Tools Framework** - LangChain/Semantic Kernel 통합

### 워크숍 샘플 애플리케이션

워크숍에는 실제 구현을 다루는 단계별 세션 6개가 포함되어 있습니다:

1. **세션 01** - Foundry Local 통합을 통한 채팅 시작
2. **세션 02** - RAGAS를 사용한 RAG 파이프라인 및 평가
3. **세션 03** - 오픈 소스 모델 벤치마킹
4. **세션 04** - 모델 비교 및 선택
5. **세션 05** - 다중 에이전트 오케스트레이션 시스템
6. **세션 06** - 모델 라우팅 및 파이프라인 관리

각 샘플은 Foundry Local을 활용한 엣지 AI 개발의 다양한 측면을 보여 줍니다.

### 성능 고려 사항

- SLM은 엣지 배포에 최적화되어 있습니다 (2~16GB RAM)
- 로컬 추론은 50~500ms의 응답 시간을 제공합니다
- 양자화 기법을 사용하면 성능의 85%를 유지하면서 크기를 75% 줄일 수 있습니다
- 로컬 모델을 통한 실시간 대화 기능

### 보안 및 개인정보 보호

- 모든 처리는 로컬에서 이루어지며 데이터가 클라우드로 전송되지 않습니다
- 개인정보 보호가 중요한 애플리케이션에 적합합니다 (의료, 금융)
- 데이터 주권 요구 사항을 충족합니다
- Foundry Local은 전적으로 로컬 하드웨어에서 실행됩니다

## 도움 받기

### 문서

- **기본 README**: [README.md](README.md) - 저장소 개요 및 학습 경로
- **학습 가이드**: [STUDY_GUIDE.md](STUDY_GUIDE.md) - 학습 자료 및 일정
- <strong>지원</strong>: [SUPPORT.md](SUPPORT.md) - 도움을 받는 방법
- <strong>보안</strong>: [SECURITY.md](SECURITY.md) - 보안 문제 신고

### 커뮤니티 지원

- **GitHub 이슈**: [버그를 신고하거나 기능을 요청하세요](https://github.com/microsoft/edgeai-for-beginners/issues)
- **GitHub 토론**: [질문하고 아이디어를 공유하세요](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **Foundry Local 이슈**: [Foundry Local 관련 기술 문제](https://github.com/microsoft/Foundry-Local/issues)

### 연락처

- **유지 관리 담당자**: 참조: [CODEOWNERS](https://github.com/microsoft/edgeai-for-beginners/blob/main/.github/CODEOWNERS)
- **보안 문제**: 의 책임 있는 공개 절차를 따르세요: [SECURITY.md](SECURITY.md)
- **Microsoft 지원**: 기업 지원은 Microsoft 고객 서비스에 문의하세요

### 추가 리소스

- **Microsoft Learn**: [AI 및 머신러닝 학습 경로](https://learn.microsoft.com/training/browse/?products=ai-services)
- **Foundry Local 문서**: [공식 문서](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
- **커뮤니티 샘플**: 확인해 보세요: [GitHub 토론](https://github.com/microsoft/edgeai-for-beginners/discussions) 커뮤니티 기여 내용

---

**이 저장소는 엣지 AI 개발 교육을 목적으로 합니다. 주요 기여 방식은 교육 콘텐츠를 개선하고 다음을 추가하는 것입니다/엣지 AI 개념을 보여 주는 샘플 애플리케이션을 개선하는 것입니다.**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->