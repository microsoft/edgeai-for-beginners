# 모듈 08: Microsoft Foundry Local 실습 - 완전한 개발자 툴킷

## 개요

[Microsoft Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) 은 엣지 AI 개발의 새로운 세대를 대표합니다. 개발자는 Azure AI Foundry와 원활하게 통합하면서 로컬에서 AI 애플리케이션을 구축, 배포 및 확장할 수 있는 강력한 도구를 사용할 수 있습니다. 이 모듈에서는 설치부터 고급 에이전트 개발까지 Foundry Local을 포괄적으로 다룹니다.

**주요 기술:**
- Microsoft Foundry Local CLI 및 SDK
- Azure AI Foundry 통합
- 온디바이스 모델 추론
- 로컬 모델 캐싱 및 최적화
- 에이전트 기반 아키텍처

## 학습 목표

이 모듈을 완료하면 다음을 수행할 수 있습니다.

- **Foundry Local 완벽히 익히기**: Windows 11 개발 환경에 설치, 구성 및 최적화
- **다양한 모델 배포**: CLI 명령을 사용해 phi, qwen, deepseek 및 GPT 모델을 로컬에서 실행
- **프로덕션 솔루션 구축**: 고급 프롬프트 엔지니어링 및 데이터 통합을 활용한 AI 애플리케이션 제작
- **오픈 소스 생태계 활용**: Hugging Face 모델 및 커뮤니티 기여 통합
- **AI 에이전트 개발**: 그라운딩 및 오케스트레이션 기능을 갖춘 지능형 에이전트 구축
- **엔터프라이즈 패턴 구현**: 프로덕션 배포를 위한 모듈식 확장형 AI 솔루션 제작

## 세션 구성

### [1: Foundry Local 시작하기](./01.FoundryLocalSetup.md)
<strong>초점</strong>: 설치, CLI 설정, 모델 배포 및 하드웨어 최적화

**주요 주제**: 전체 설치 • CLI 명령 • 모델 캐싱 • 하드웨어 가속 • 다중 모델 배포

<strong>샘플</strong>: [REST 채팅 빠른 시작](./samples/01/README.md) • [OpenAI SDK 통합](./samples/02/README.md) • [모델 검색 및 벤치마킹](./samples/03/README.md)

**소요 시간**: 2~3시간 | <strong>수준</strong>: 초급

---

### [2: Azure AI Foundry로 AI 솔루션 구축](./02.AzureAIFoundryIntegration.md)
<strong>초점</strong>: 고급 프롬프트 엔지니어링, 데이터 통합 및 클라우드 연결

**주요 주제**: 프롬프트 엔지니어링 • 데이터 통합 • Azure 워크플로 • 성능 최적화 • 모니터링

<strong>샘플</strong>: [Chainlit RAG 애플리케이션](./samples/04/README.md)

**소요 시간**: 2~3시간 | <strong>수준</strong>: 중급

---

### [3: Foundry Local의 오픈 소스 모델](./03.OpenSourceModels.md)
<strong>초점</strong>: Hugging Face 통합, BYOM 전략 및 커뮤니티 모델

**주요 주제**: Hugging Face 통합 • 자체 모델 가져오기 • Model Mondays 인사이트 • 커뮤니티 기여 • 모델 선택

<strong>샘플</strong>: [다중 에이전트 오케스트레이션](./samples/05/README.md)

**소요 시간**: 2~3시간 | <strong>수준</strong>: 중급

---

### [4: 최첨단 모델 살펴보기](./04.CuttingEdgeModels.md)
<strong>초점</strong>: LLM과 SLM, EdgeAI 구현 및 고급 데모

**주요 주제**: 모델 비교 • 엣지와 클라우드 추론 • Phi + ONNX Runtime • Chainlit RAG 앱 • WebGPU 최적화

<strong>샘플</strong>: [모델 도구 라우터](./samples/06/README.md)

**소요 시간**: 3~4시간 | <strong>수준</strong>: 고급

---

### [5: AI 기반 에이전트 빠르게 구축](./05.AIPoweredAgents.md)
<strong>초점</strong>: 에이전트 아키텍처, 시스템 프롬프트, 그라운딩 및 오케스트레이션

**주요 주제**: 에이전트 설계 패턴 • 시스템 프롬프트 엔지니어링 • 그라운딩 기법 • 다중 에이전트 시스템 • 프로덕션 배포

<strong>샘플</strong>: [다중 에이전트 오케스트레이션](./samples/05/README.md) • [고급 다중 에이전트 시스템](./samples/09/README.md)

**소요 시간**: 3~4시간 | <strong>수준</strong>: 고급

---

### [6: Foundry Local - 모델을 도구로 사용](./06.ModelsAsTools.md)
<strong>초점</strong>: 모듈식 AI 솔루션, 엔터프라이즈 확장 및 프로덕션 패턴

**주요 주제**: 도구로서의 모델 • 온디바이스 배포 • SDK/API 통합 • 엔터프라이즈 아키텍처 • 확장 전략

<strong>샘플</strong>: [모델 도구 라우터](./samples/06/README.md) • [Foundry Tools 프레임워크](./samples/10/README.md)

**소요 시간**: 3~4시간 | <strong>수준</strong>: 전문가

---

### [7: 직접 API 통합 패턴](./samples/07/README.md)
<strong>초점</strong>: 최대한의 제어를 위해 SDK 종속성 없이 순수 REST API 통합

**주요 주제**: HTTP 클라이언트 구현 • 사용자 지정 인증 • 모델 상태 모니터링 • 스트리밍 응답 • 프로덕션 오류 처리

<strong>샘플</strong>: [직접 API 클라이언트](./samples/07/README.md)

**소요 시간**: 2~3시간 | <strong>수준</strong>: 중급

---

### [8: Windows 11 네이티브 채팅 애플리케이션](./samples/08/README.md)
<strong>초점</strong>: Foundry Local 통합을 통해 최신 네이티브 채팅 애플리케이션 구축

**주요 주제**: Electron 개발 • Fluent Design System • 네이티브 Windows 통합 • 실시간 스트리밍 • 채팅 인터페이스 설계

<strong>샘플</strong>: [Windows 11 채팅 애플리케이션](./samples/08/README.md)

**소요 시간**: 3~4시간 | <strong>수준</strong>: 고급

---

### [9: 고급 다중 에이전트 오케스트레이션](./samples/09/README.md)
<strong>초점</strong>: 정교한 에이전트 조정, 특수 작업 위임 및 협업형 AI 워크플로

**주요 주제**: 지능형 에이전트 조정 • 함수 호출 패턴 • 에이전트 간 통신 • 워크플로 오케스트레이션 • 품질 보증 메커니즘

<strong>샘플</strong>: [고급 다중 에이전트 시스템](./samples/09/README.md)

**소요 시간**: 4~5시간 | <strong>수준</strong>: 전문가

---

### [10: Foundry Local을 도구 프레임워크로 사용](./samples/10/README.md)
<strong>초점</strong>: 기존 애플리케이션 및 프레임워크에 Foundry Local을 통합하는 도구 우선 아키텍처

**주요 주제**: LangChain 통합 • Semantic Kernel 함수 • REST API 프레임워크 • CLI 도구 • Jupyter 통합 • 프로덕션 배포 패턴

<strong>샘플</strong>: [Foundry Tools 프레임워크](./samples/10/README.md)

**소요 시간**: 4~5시간 | <strong>수준</strong>: 전문가

## 사전 요구 사항

Foundry Local은 기본적으로 동적 포트를 할당합니다. v2를 사용하는 Python 샘플
SDK는 선택적 HTTP 서비스를 시작하고 서비스 URL을 다음에서 읽습니다. `manager.urls`; 외부
클라이언트에는 다음에 표시된 포트가 필요할 수 있습니다. `foundry server status`.

### 시스템 요구 사항
- **운영 체제**: Windows 11 (22H2 이상)
- <strong>메모리</strong>: 16GB RAM (대형 모델에는 32GB 권장)
- **저장 공간**: 모델 캐싱을 위한 여유 공간 50GB
- <strong>하드웨어</strong>: NPU 탑재 장치 권장 (Copilot+ PC), GPU는 선택 사항
- <strong>네트워크</strong>: 초기 모델 다운로드를 위한 고속 인터넷

### 개발 환경
- AI Toolkit 확장이 포함된 Visual Studio Code
- Python 3.11–3.13 및 pip (공유 Module08 요구 사항과 호환)
- 버전 관리용 Git
- PowerShell 또는 명령 프롬프트
- Azure CLI (클라우드 통합 시 선택 사항)

### 사전 지식
- AI에 대한 기본 이해/ML 개념
- 명령줄 사용 경험
- Python 프로그래밍 기초
- REST API 개념
- 프롬프트 작성 및 모델 추론에 대한 기본 지식

## 모듈 일정

**섹션별 예상 시간의 합계**: 10개 섹션의 예상 시간을 모두 더하면 28~38시간입니다. 여러 섹션에서 동일한 샘플을 재사용하므로, 이 합계는 각 고유 샘플을 한 번씩 완료하는 데 필요한 시간을 나타내지 않습니다.

| 세션 | 중점 분야 | 샘플 | 시간 | 복잡도 |
|---------|------------|---------|------|------------|
|  1 | 설정 및 기초 | 01, 02, 03 | 2~3시간 | 초급 |
|  2 | AI 솔루션 | 04 | 2~3시간 | 중급 |
|  3 | 오픈 소스 | 05 | 2~3시간 | 중급 |
|  4 | 고급 모델 | 06 | 3~4시간 | 고급 |
|  5 | AI 에이전트 | 05, 09 | 3~4시간 | 고급 |
|  6 | 엔터프라이즈 도구 | 06, 10 | 3~4시간 | 전문가 |
|  7 | 직접 API 통합 | 07 | 2~3시간 | 중급 |
|  8 | Windows 11 채팅 앱 | 08 | 3~4시간 | 고급 |
|  9 | 고급 다중 에이전트 | 09 | 4~5시간 | 전문가 |
| 10 | 도구 프레임워크 | 10 | 4~5시간 | 전문가 |

## 주요 리소스

**공식 문서:**
- [Microsoft Foundry Local GitHub](https://github.com/microsoft/Foundry-Local) - 소스 코드 및 공식 샘플
- [Azure AI Foundry 문서](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/) - 전체 설정 및 사용 가이드
- [Model Mondays 시리즈](https://aka.ms/model-mondays) - 주간 모델 하이라이트 및 튜토리얼

**커뮤니티 및 지원:**
- [Foundry Local 토론](https://github.com/microsoft/Foundry-Local/discussions) - 커뮤니티 Q&A 및 기능 요청
- [Microsoft AI 개발자 커뮤니티](https://techcommunity.microsoft.com/category/artificialintelligence) - 최신 뉴스 및 모범 사례

## 학습 성과

이 모듈을 완료하면 다음을 수행할 수 있습니다.

### 기술 숙련도
- **배포 및 관리**: 개발 및 프로덕션 환경 전반에서 Foundry Local 설치 관리
- **모델 통합**: Microsoft, Hugging Face 및 커뮤니티 소스의 다양한 모델 계열을 원활하게 활용
- **애플리케이션 구축**: 고급 기능과 최적화를 갖춘 프로덕션 준비형 AI 애플리케이션 제작
- **에이전트 개발**: 그라운딩, 추론 및 도구 통합을 갖춘 정교한 AI 에이전트 구현

### 전략적 이해
- **아키텍처 결정**: 로컬 배포와 클라우드 배포 중에서 정보에 기반한 선택
- **성능 최적화**: 다양한 하드웨어 구성에서 추론 성능 최적화
- **엔터프라이즈 확장**: 로컬 프로토타입에서 엔터프라이즈 배포까지 확장 가능한 애플리케이션 설계
- **개인 정보 보호 및 보안**: 로컬 추론을 통한 개인정보 보호형 AI 솔루션 구현

### 혁신 역량
- **신속한 프로토타이핑**: 10가지 샘플 패턴 전반에서 AI 애플리케이션 개념을 빠르게 구축하고 테스트
- **커뮤니티 통합**: 오픈 소스 모델을 활용하고 생태계에 기여
- **고급 패턴**: RAG, 에이전트 및 도구 통합을 비롯한 최첨단 AI 패턴 구현
- **프레임워크 숙련**: LangChain, Semantic Kernel, Chainlit 및 Electron의 전문가 수준 통합
- **프로덕션 배포**: 로컬 프로토타입부터 엔터프라이즈 시스템까지 확장 가능한 AI 솔루션 배포
- **미래 지향적 개발**: 새롭게 등장하는 AI 기술 및 패턴을 활용할 수 있는 애플리케이션 구축

## 시작하기

1. **환경 설정**: 권장 하드웨어를 갖춘 Windows 11인지 확인 (사전 요구 사항 참조)
2. **Foundry Local 설치**: 설치 및 구성 전체 과정은 세션 1을 따르세요.
3. **샘플 01 실행**: 설정을 확인하기 위해 기본 REST API 통합부터 시작
4. **샘플 순서대로 진행**: 포괄적인 숙련을 위해 샘플 01~10 완료

## 성공 지표

전체 10개 샘플을 진행하며 학습 과정을 추적하세요.

### 기초 수준 (샘플 01~03)
- [ ] Foundry Local을 성공적으로 설치하고 구성
- [ ] REST API 통합 완료 (샘플 01)
- [ ] OpenAI SDK 호환성 구현 (샘플 02)
- [ ] 모델 검색 및 벤치마킹 수행 (샘플 03)

### 애플리케이션 수준 (샘플 04~06)
- [ ] 서로 다른 모델 계열을 최소 4개 배포 및 실행
- [ ] 기능성 RAG 채팅 애플리케이션 구축 (샘플 04)
- [ ] 다중 에이전트 오케스트레이션 시스템 제작 (샘플 05)
- [ ] 지능형 모델 라우팅 구현 (샘플 06)

### 고급 통합 수준 (샘플 07~10)
- [ ] 프로덕션 준비형 API 클라이언트 구축 (샘플 07)
- [ ] Windows 11 네이티브 채팅 애플리케이션 개발 (샘플 08)
- [ ] 고급 다중 에이전트 시스템 구현 (샘플 09)
- [ ] 종합적인 도구 프레임워크 제작 (샘플 10)

### 숙련도 지표
- [ ] 오류 없이 10개 샘플 모두 성공적으로 실행
- [ ] 특정 사용 사례에 맞게 샘플을 최소 3개 사용자 지정
- [ ] 프로덕션과 유사한 환경에 샘플 2개 이상 배포
- [ ] 샘플 코드 개선 또는 확장에 기여
- [ ] 개인 프로젝트에 Foundry Local 패턴 통합/전문 프로젝트

## 빠른 시작 가이드 - 전체 10개 샘플

### 환경 설정 (모든 샘플에 필요)

```powershell
# 1. Clone and navigate to Module08
cd Module08

# 2. Create Python virtual environment
py -m venv .venv
.\.venv\Scripts\activate

# 3. Install base dependencies
pip install -r requirements.txt

# 4. Install Foundry Local (if not already installed)
winget install Microsoft.FoundryLocal

# 5. Verify Foundry Local and its catalog
foundry --version
foundry model ls
```

### 핵심 기초 샘플 (01-06)

**샘플 01: REST 채팅 빠른 시작**
```powershell
# The SDK downloads/loads its catalog model and starts the optional HTTP service.
python samples/01/chat_quickstart.py
```

**샘플 02: OpenAI SDK 통합**
```powershell
# Run SDK demo
python samples/02/sdk_quickstart.py
```

**샘플 03: 모델 검색 및 벤치마킹**
```powershell
# Run comprehensive model testing
samples/03/list_and_bench.cmd

# Or run individual components
foundry model ls
foundry run qwen2.5-0.5b
python Workshop/samples/session03/benchmark_oss_models.py
```

**샘플 04: Chainlit RAG 애플리케이션**
```powershell
# Start RAG chat application
chainlit run samples/04/app.py -w
# Opens browser at http://localhost:<port>
```

**샘플 05: 다중 에이전트 오케스트레이션**
```powershell
# Run agent coordinator demo
python -m samples.05.agents.coordinator

# Run specific agent examples
python samples/05/examples/specialists_demo.py
```

**샘플 06: 모델 도구 라우터**
```powershell
# Optional catalog alias overrides
set GENERAL_MODEL=qwen3-0.6b
set CODE_MODEL=qwen2.5-0.5b

# Run intelligent router
python samples/06/router.py "Analyze this Python code for performance issues"
```

### 고급 통합 샘플 (07-10)

**샘플 07: 직접 API 클라이언트**
```powershell
# Navigate to sample directory
cd samples/07

# Install additional dependencies
pip install -r requirements.txt

# Run basic API examples
python examples/basic_usage.py

# Try streaming responses
python examples/streaming.py

# Test production patterns
python examples/production.py
```

**샘플 08: Windows 11 채팅 애플리케이션**
```powershell
# Navigate to sample directory
cd samples/08

# Install Node.js dependencies
npm install

# Start Electron application
npm start

# Or build for production
npm run build
```

**샘플 09: 고급 다중 에이전트 시스템**
```powershell
# Navigate to sample directory
cd samples/09

# Install agent system dependencies
pip install -r requirements.txt

# Run basic coordination example
python examples/basic_coordination.py

# Try complex workflow
python examples/complex_workflow.py

# Interactive agent demo
python examples/interactive_demo.py
```

**샘플 10: Foundry Tools 프레임워크**
```powershell
# Navigate to sample directory
cd samples/10

# Install framework dependencies
pip install -r requirements.txt

# Run basic tools demo
python examples/basic_tools.py

# Start REST API server
python examples/rest_api_server.py
# API available at http://localhost:8080

# Try CLI application
python examples/cli_application.py --help

# Launch Jupyter notebook
jupyter notebook examples/jupyter_notebook.ipynb

# Test LangChain integration
python examples/langchain_demo.py
```

### 일반적인 문제 해결

**Foundry Local 연결 오류**
```powershell
# Check service status
foundry model ls

# Restart if needed
foundry restart

# Verify endpoint accessibility
curl http://localhost:<port>/v1/models
```

**모델 로드 문제**
```powershell
# Inspect catalog aliases with `foundry model ls`; Python SDK samples download
# and load their selected models through their catalog model handles.
```

**종속성 문제**
```powershell
# Upgrade pip and reinstall
python -m pip install --upgrade pip
pip install -r requirements.txt --force-reinstall

# For Node.js samples
npm cache clean --force
npm install
```

## 요약

이 모듈은 Microsoft의 엔터프라이즈급 도구와 오픈 소스 생태계의 유연성 및 혁신을 결합하여 엣지 AI 개발의 최전선을 보여 줍니다. 10개의 종합 샘플을 모두 통해 Foundry Local을 능숙하게 활용하면 AI 애플리케이션 개발의 최전선에 설 수 있습니다.

**전체 학습 경로:**
- <strong>기초</strong> (샘플 01~03): API 통합 및 모델 관리
- <strong>애플리케이션</strong> (샘플 04~06): RAG, 에이전트 및 지능형 라우팅 
- <strong>고급</strong> (샘플 07~10): 프로덕션 프레임워크 및 엔터프라이즈 통합

Azure OpenAI 통합에 대해서는 (세션 2)에서 필요한 환경 변수 및 API 버전 설정을 확인하려면 각 샘플의 README 파일을 참조하세요.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->