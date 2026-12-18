# Windows Edge AI 개발 가이드

## 소개

Windows Edge AI 개발에 오신 것을 환영합니다. 이 가이드는 Microsoft의 Windows AI Foundry 플랫폼을 사용해 온디바이스 AI의 강력한 기능을 활용하는 지능형 애플리케이션을 구축하는 방법을 종합적으로 안내합니다. Windows 하드웨어 가속을 폭넓게 활용하면서 최첨단 Edge AI 기능을 애플리케이션에 통합하려는 Windows 개발자를 위해 특별히 설계되었습니다.

### Windows AI의 이점

Windows AI Foundry는 모델 선택과 미세 조정부터 최적화, CPU, GPU, NPU 및 하이브리드 클라우드 아키텍처 전반에 걸친 배포까지 AI 개발 수명 주기 전체를 지원하는 통합적이고 신뢰할 수 있으며 안전한 플랫폼입니다. 이 플랫폼은 다음 기능을 제공하여 AI 개발을 대중화합니다.

- **하드웨어 추상화**: AMD, Intel, NVIDIA 및 Qualcomm 실리콘 전반에 걸친 원활한 배포
- **온디바이스 인텔리전스**: 로컬 하드웨어에서 전적으로 실행되는 개인정보 보호형 AI
- **최적화된 성능**: Windows 하드웨어 구성에 맞게 사전 최적화된 모델
- **엔터프라이즈 지원**: 프로덕션급 보안 및 규정 준수 기능

### Windows ML 
Windows Machine Learning (ML) 을 통해 C#, C++ 및 Python 개발자는 ONNX Runtime을 통해 Windows PC에서 ONNX AI 모델을 로컬로 실행할 수 있으며, 하드웨어에 따라 실행 공급자를 자동으로 관리합니다 (CPU, GPU, NPU). [ONNX Runtime](https://onnxruntime.ai/docs/) 은 PyTorch, Tensorflow의 모델과 함께 사용할 수 있습니다/Keras, TFLite, scikit-learn 및 기타 프레임워크.


![WindowsML ONNX 모델이 Windows ML을 거쳐 NPU, GPU 및 CPU에 도달하는 과정을 보여주는 다이어그램입니다.](https://learn.microsoft.com/en-us/windows/ai/images/winml-diagram.png)

Windows ML은 Windows 전체에서 공유되는 ONNX Runtime 복사본과 실행 공급자를 동적으로 다운로드하는 기능을 제공합니다 (EP).

### Edge AI에 Windows를 선택해야 하는 이유

**범용 하드웨어 지원**
Windows ML은 전체 Windows 생태계에서 하드웨어를 자동으로 최적화하므로, 기반 실리콘 아키텍처와 관계없이 AI 애플리케이션이 최적의 성능을 발휘하도록 합니다.

**통합 AI 런타임**
기본 제공되는 Windows ML 추론 엔진은 복잡한 설정 요건을 없애므로 개발자는 인프라 문제보다 애플리케이션 로직에 집중할 수 있습니다.

**Copilot+ PC 최적화**
전용 신경망 처리 장치가 탑재된 차세대 Windows 디바이스를 위해 특별히 설계된 API (NPU) 를 통해 와트당 탁월한 성능을 제공합니다.

**개발자 생태계**
Visual Studio 통합, 포괄적인 문서 및 개발 주기를 단축하는 샘플 애플리케이션 등 풍부한 도구를 제공합니다.

## 학습 목표

이 Windows Edge AI 개발 가이드를 완료하면 Windows 플랫폼에서 프로덕션에 바로 사용할 수 있는 AI 애플리케이션을 구축하는 데 필요한 핵심 기술을 익히게 됩니다.

### 핵심 기술 역량

**Windows AI Foundry 마스터하기**
- Windows AI Foundry 플랫폼의 아키텍처와 구성 요소 이해
- Windows 생태계 내에서 전체 AI 개발 수명 주기 탐색
- 온디바이스 AI 애플리케이션을 위한 보안 모범 사례 구현
- 다양한 Windows 하드웨어 구성에 맞게 애플리케이션 최적화

**API 통합 전문성**
- 텍스트, 비전 및 멀티모달 애플리케이션용 Windows AI API 숙지
- 텍스트 생성 및 추론을 위한 Phi Silica 언어 모델 통합 구현
- 기본 제공 이미지 처리 API를 사용해 컴퓨터 비전 기능 배포
- LoRA를 사용해 사전 학습된 모델 사용자 지정 (저랭크 적응) 기법

**Foundry Local 구현**
- Foundry Local CLI를 사용해 오픈 소스 언어 모델 탐색, 평가 및 배포
- 로컬 배포를 위한 모델 최적화 및 양자화 이해
- 인터넷 연결 없이 작동하는 오프라인 AI 기능 구현
- 프로덕션 환경에서 모델 수명 주기 및 업데이트 관리

**Windows ML 배포**
- Windows ML을 사용해 사용자 지정 ONNX 모델을 Windows 애플리케이션에 적용
- CPU, GPU 및 NPU 아키텍처 전반에서 자동 하드웨어 가속 활용
- 리소스를 최적으로 활용하는 실시간 추론 구현
- 다양한 Windows 디바이스 범주에 맞는 확장 가능한 AI 애플리케이션 설계

### 애플리케이션 개발 기술

**크로스 플랫폼 Windows 개발**
- 범용 Windows 배포를 위해 .NET MAUI로 AI 기반 애플리케이션 구축
- Win32, UWP 및 프로그레시브 웹 애플리케이션에 AI 기능 통합
- AI 처리 상태에 적응하는 반응형 UI 디자인 구현
- 적절한 사용자 경험 패턴을 적용해 비동기 AI 작업 처리

**성능 최적화**
- 다양한 하드웨어 구성에서 AI 추론 성능 프로파일링 및 최적화
- 대규모 언어 모델을 위한 효율적인 메모리 관리 구현
- 사용 가능한 하드웨어 기능에 따라 원활하게 성능을 낮추는 애플리케이션 설계
- 자주 사용하는 AI 작업에 캐싱 전략 적용

**프로덕션 준비**
- 포괄적인 오류 처리 및 대체 메커니즘 구현
- AI 애플리케이션 성능을 위한 텔레메트리 및 모니터링 설계
- 로컬 AI 모델 저장 및 실행을 위한 보안 모범 사례 적용
- 엔터프라이즈 및 소비자 애플리케이션을 위한 배포 전략 수립

### 비즈니스 및 전략적 이해

**AI 애플리케이션 아키텍처**
- 로컬 AI 처리와 클라우드 AI 처리 간 균형을 최적화하는 하이브리드 아키텍처 설계
- 모델 크기, 정확도 및 추론 속도 간의 상충 관계 평가
- 개인정보를 보호하면서 인텔리전스를 구현하는 데이터 흐름 아키텍처 계획
- 사용자 요구에 맞춰 확장되는 비용 효율적인 AI 솔루션 구현

**시장 포지셔닝**
- Windows 네이티브 AI 애플리케이션의 경쟁 우위 이해
- 온디바이스 AI가 더 나은 사용자 경험을 제공하는 사용 사례 파악
- AI 강화 Windows 애플리케이션의 시장 진출 전략 수립
- Windows 생태계의 이점을 활용하도록 애플리케이션 포지셔닝

## Windows App SDK AI 샘플

Windows App SDK는 여러 프레임워크와 배포 시나리오 전반에서 AI 통합을 보여주는 포괄적인 샘플을 제공합니다. 이러한 샘플은 Windows AI 개발 패턴을 이해하는 데 필수적인 참고 자료입니다.

### Windows AI Foundry 샘플

| 샘플 | 프레임워크 | 중점 영역 | 주요 기능 |
|--------|-----------|------------|-------------|
| [cs-winui](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsAIFoundry/cs-winui) | C# WinUI 3 | Windows AI API 통합 | Windows AI API, ARM64 최적화 및 패키지 배포를 보여주는 완전한 WinUI 앱 |

**주요 기술:**
- Windows AI API
- WinUI 3 프레임워크
- ARM64 플랫폼 최적화
- Copilot+ PC 호환성
- 패키지 앱 배포

**필수 조건:**
- Copilot+ PC 권장 Windows 11
- Visual Studio 2022
- ARM64 빌드 구성
- Windows App SDK 1.8.1 이상

### Windows ML 샘플

#### C++ 샘플

| 샘플 | 유형 | 중점 영역 | 주요 기능 |
|--------|------|------------|-------------|
| [CppConsoleDesktop](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | 콘솔 앱 | 기본 Windows ML | EP 검색, 명령줄 옵션, 모델 컴파일 |
| [CppConsoleDesktop.FrameworkDependent](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | 콘솔 앱 | 프레임워크 배포 | 공유 런타임, 더 작은 배포 공간 |
| [CppConsoleDesktop.SelfContained](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | 콘솔 앱 | 자체 포함 배포 | 독립 실행형 배포, 런타임 종속성 없음 |
| [CppConsoleDll](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | DLL | 라이브러리 사용 | 공유 라이브러리의 WindowsML, 메모리 관리 |
| [CppResnetBuildDemo](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | 데모 | ResNet 튜토리얼 | 모델 변환, EP 컴파일, Build 2025 튜토리얼 |

#### C# 샘플

**콘솔 애플리케이션**

| 샘플 | 유형 | 중점 영역 | 주요 기능 |
|--------|------|------------|-------------|
| [CSharpConsoleDesktop](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs) | 콘솔 앱 | 기본 C# 통합 | 공유 도우미 사용, 명령줄 인터페이스 |
| [ResnetBuildDemoCS](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs) | 데모 | ResNet 튜토리얼 | 모델 변환, EP 컴파일, Build 2025 튜토리얼 |

**GUI 애플리케이션**

| 샘플 | 프레임워크 | 중점 영역 | 주요 기능 |
|--------|-----------|------------|-------------|
| [cs-wpf](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-wpf) | WPF | 데스크톱 GUI | WPF 인터페이스를 사용한 이미지 분류 |
| [cs-winforms](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-winforms) | Windows Forms | 기존 GUI | Windows Forms를 사용한 이미지 분류 |
| [cs-winui](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-winui) | WinUI 3 | 현대적 GUI | WinUI 3 인터페이스를 사용한 이미지 분류 |

#### Python 샘플

| 샘플 | 언어 | 중점 영역 | 주요 기능 |
|--------|----------|------------|-------------|
| [SqueezeNetPython](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/python) | Python | 이미지 분류 | WinML Python 바인딩, 일괄 이미지 처리 |

### 샘플 필수 조건

**시스템 요구 사항:**
- 버전 24H2를 실행하는 Windows 11 PC (빌드 26100) 이상
- C++ 및 .NET 워크로드가 포함된 Visual Studio 2022
- Windows App SDK 1.8.1 이상
- x64 및 ARM64 디바이스의 Python 샘플용 Python 3.10~3.13

**Windows AI Foundry 관련:**
- 최적의 성능을 위해 Copilot+ PC 권장
- Windows AI 샘플용 ARM64 빌드 구성
- 패키지 ID 필요 (패키지되지 않은 앱은 더 이상 지원되지 않음)

### 일반적인 샘플 워크플로

대부분의 Windows ML 샘플은 다음 표준 패턴을 따릅니다.

1. **환경 초기화** - ONNX Runtime 환경 생성
2. **실행 공급자 등록** - 사용 가능한 하드웨어 가속기 검색 및 등록 (CPU, GPU, NPU)
3. **모델 로드** - ONNX 모델을 로드하고, 필요하면 대상 하드웨어용으로 컴파일
4. **입력 전처리** - 이미지/데이터를 모델 입력 형식으로 변환
5. **추론 실행** - 모델을 실행하고 예측 결과 가져오기
6. **결과 처리** - softmax를 적용하고 상위 예측 결과 표시

### 사용되는 모델 파일

| 모델 | 용도 | 포함 여부 | 참고 |
|-------|---------|----------|-------|
| SqueezeNet | 경량 이미지 분류 | ✅ 포함 | 사전 학습되어 바로 사용 가능 |
| ResNet-50 | 고정밀 이미지 분류 | ❌ 변환 필요 | 변환에는 [AI Toolkit](https://code.visualstudio.com/docs/intelligentapps/modelconversion) 을 사용하세요 |

### 하드웨어 지원

모든 샘플은 사용 가능한 하드웨어를 자동으로 감지하고 활용합니다.
- **CPU** - 모든 Windows 디바이스에서 범용 지원
- **GPU** - 사용 가능한 그래픽 하드웨어를 자동으로 감지하고 최적화
- **NPU** - 지원되는 디바이스의 신경망 처리 장치 활용 (Copilot+ PC)

## Windows AI Foundry 플랫폼 구성 요소

### 1. Windows AI API

Windows AI API는 온디바이스 모델을 기반으로 바로 사용할 수 있는 AI 기능을 제공하며, 최소한의 설정만으로 Copilot+ PC 디바이스에서 효율성과 성능을 높이도록 최적화되어 있습니다.

#### 핵심 API 범주

**Phi Silica 언어 모델**
- 텍스트 생성 및 추론을 위한 작지만 강력한 언어 모델
- 전력 소비를 최소화하면서 실시간 추론에 최적화
- LoRA 기법을 사용한 사용자 지정 미세 조정 지원
- Windows 의미 검색 및 지식 검색과 통합

**컴퓨터 비전 API**
- **텍스트 인식 (OCR)**: 높은 정확도로 이미지에서 텍스트 추출
- **이미지 초해상도**: 로컬 AI 모델을 사용해 이미지 확대
- **이미지 분할**: 이미지에서 특정 객체 식별 및 분리
- **이미지 설명**: 시각적 콘텐츠에 대한 상세한 텍스트 설명 생성
- **객체 지우기**: AI 기반 인페인팅으로 이미지에서 원치 않는 객체 제거

**멀티모달 기능**
- **비전-언어 통합**: 텍스트와 이미지 이해 결합
- **의미 검색**: 멀티미디어 콘텐츠 전반에서 자연어 질의 지원
- **지식 검색**: 로컬 데이터를 활용한 지능형 검색 경험 구축

### 2. Foundry Local

Foundry Local은 Windows Silicon에서 바로 사용할 수 있는 오픈 소스 언어 모델에 빠르게 접근할 수 있도록 개발자에게 제공하며, 로컬 애플리케이션에서 모델을 탐색하고 테스트하고 상호 작용하며 배포할 수 있습니다.

#### Foundry Local 샘플 애플리케이션

다음 [Foundry Local 리포지토리](https://github.com/microsoft/Foundry-Local/tree/main/samples) 에서는 여러 프로그래밍 언어와 프레임워크에 걸친 포괄적인 샘플을 제공하여 다양한 통합 패턴과 사용 사례를 보여줍니다.

| 샘플 | 언어/프레임워크 | 중점 영역 | 주요 기능 |
|--------|-------------------|------------|-------------|
| [dotNET/rag](https://github.com/microsoft/Foundry-Local/tree/main/samples/dotNET/rag) | C# / .NET | RAG 구현 | Semantic Kernel 통합, Qdrant 벡터 저장소, JINA 임베딩, 문서 수집, 스트리밍 채팅 |
| [electron/foundry-chat](https://github.com/microsoft/Foundry-Local/tree/main/samples/electron/foundry-chat) | JavaScript / Electron | 데스크톱 채팅 앱 | 크로스 플랫폼 채팅, 로컬/클라우드 모델 전환, OpenAI SDK 통합, 실시간 스트리밍 |
| [js/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/js/hello-foundry-local) | JavaScript / Node.js | 기본 통합 | 간단한 SDK 사용, 모델 초기화, 기본 채팅 기능 |
| [python/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/python/hello-foundry-local) | Python | 기본 통합 | Python SDK 사용, 스트리밍 응답, OpenAI 호환 API |
| [rust/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/rust/hello-foundry-local) | Rust | 시스템 통합 | 저수준 SDK 사용, 비동기 작업, reqwest HTTP 클라이언트 |

#### 사용 사례별 샘플 범주

**RAG (검색 증강 생성)**
- **dotNET/rag**: Semantic Kernel, Qdrant 벡터 데이터베이스 및 JINA 임베딩을 사용한 완전한 RAG 구현
- <strong>아키텍처</strong>: 문서 수집 → 텍스트 분할 → 벡터 임베딩 → 유사도 검색 → 컨텍스트 인식 응답
- <strong>기술</strong>: Microsoft.SemanticKernel, Qdrant.Client, BERT ONNX 임베딩, 스트리밍 채팅 완성

**데스크톱 애플리케이션**
- **electron/foundry-chat**: 로컬 모델과/클라우드 모델 간 전환을 지원하는 프로덕션 준비 완료 채팅 애플리케이션
- <strong>기능</strong>: 모델 선택기, 스트리밍 응답, 오류 처리, 크로스 플랫폼 배포
- <strong>아키텍처</strong>: Electron 메인 프로세스, IPC 통신, 보안 프리로드 스크립트

**SDK 통합 예제**
- **JavaScript (Node.js)**: 기본 모델 상호 작용 및 스트리밍 응답
- **Python**: 비동기 스트리밍을 지원하는 OpenAI 호환 API 사용
- **Rust**: 비동기 작업을 위한 reqwest 및 tokio 저수준 통합

#### Foundry Local 샘플 필수 조건

**시스템 요구 사항:**
- Foundry Local이 설치된 Windows 11
- JavaScript 샘플용 Node.js v16+/Electron 샘플
- C 샘플용 .NET 8.0+# 샘플
- Python 샘플용 Python 3.10+
- Rust 샘플용 Rust 1.70+

**설치:**
```powershell
# Install Foundry Local
winget install Microsoft.FoundryLocal

# Verify installation
foundry --version
foundry model list
```

#### 샘플별 설정

**dotNET RAG 샘플:**
```powershell
# Install required packages via NuGet
# Microsoft.SemanticKernel.Connectors.Onnx
# Microsoft.SemanticKernel.Connectors.Qdrant
# Qdrant.Client

# Start Qdrant vector database
docker run -p 6333:6333 qdrant/qdrant

# Run Jupyter notebook
jupyter notebook rag_foundrylocal_demo.ipynb
```

**Electron 채팅 샘플:**
```powershell
# Set environment variables for cloud fallback
$env:YOUR_API_KEY="your-cloud-api-key"
$env:YOUR_ENDPOINT="your-cloud-endpoint"
$env:YOUR_MODEL_NAME="your-cloud-model"

# Install dependencies and run
npm install
npm start
```

**JavaScript/Python/Rust 샘플:**
```powershell
# Download model (confirmed Windows v2.5.0 small-chat alias)
foundry run qwen3-0.6b

# Run respective sample
node src/app.js          # JavaScript
python src/app.py        # Python
cargo run               # Rust
```

#### 주요 기능

**모델 카탈로그**
- 최적화된 오픈 소스 모델의 포괄적인 컬렉션
- CPU, GPU, NPU에 최적화되어 즉시 배포할 수 있는 모델
- Llama, Mistral, Phi 및 특수 도메인 모델을 비롯한 인기 모델 제품군 지원

**CLI 통합**
- 모델 관리 및 배포를 위한 명령줄 인터페이스
- 자동화된 최적화 및 양자화 워크플로
- 인기 개발 환경 및 CI와의 통합/CD 파이프라인

**로컬 배포**
- 클라우드에 의존하지 않는 완전한 오프라인 작동
- 사용자 지정 모델 형식 및 구성 지원
- 자동 하드웨어 최적화를 통한 효율적인 모델 서빙

### 3. Windows ML

Windows ML은 Windows의 핵심 AI 플랫폼이자 통합 추론 런타임으로, 개발자가 광범위한 Windows 하드웨어 생태계 전반에 사용자 지정 모델을 효율적으로 배포할 수 있게 합니다.

#### 아키텍처의 이점

**범용 하드웨어 지원**
- AMD, Intel, NVIDIA 및 Qualcomm 실리콘에 대한 자동 최적화
- 투명한 전환을 통한 CPU, GPU 및 NPU 실행 지원
- 플랫폼별 최적화 작업을 없애는 하드웨어 추상화

**모델 유연성**
- 인기 프레임워크에서 자동 변환되는 ONNX 모델 형식 지원
- 프로덕션 수준의 성능을 제공하는 사용자 지정 모델 배포
- 기존 Windows 애플리케이션 아키텍처와의 통합

**엔터프라이즈 통합**
- Windows 보안 및 규정 준수 프레임워크와 호환
- 엔터프라이즈 배포 및 관리 도구 지원
- Windows 장치 관리 및 모니터링 시스템과의 통합

## 개발 워크플로

### 1단계: 환경 설정 및 도구 구성

**개발 환경 준비**
1. C++ 및 .NET 워크로드를 포함하여 Visual Studio 2022 설치
2. Windows App SDK 1.8.1 이상 설치
3. Windows AI Foundry CLI 도구 구성
4. Visual Studio Code용 AI Toolkit 확장 설정
5. 성능 프로파일링 및 모니터링 도구 준비
6. Copilot+ PC 최적화를 위한 ARM64 빌드 구성 확인

**샘플 리포지토리 설정**
1. 복제 [Windows App SDK Samples 리포지토리](https://github.com/microsoft/WindowsAppSDK-Samples)
2. 다음으로 이동 `Samples/WindowsAIFoundry/cs-winui` Windows AI API 예제
3. 다음으로 이동 `Samples/WindowsML` 포괄적인 Windows ML 예제
4. 검토 [빌드 요구 사항](https://learn.microsoft.com/windows/apps/windows-app-sdk/system-requirements) 대상 플랫폼

**AI Dev Gallery 살펴보기**
- 샘플 애플리케이션 및 참조 구현 살펴보기
- 대화형 데모로 Windows AI API 테스트
- 모범 사례와 패턴을 확인하기 위해 소스 코드 검토
- 사용 사례에 적합한 샘플 찾기

### 2단계: 모델 선택 및 통합

**요구 사항 분석**
- AI 기능의 기능 요구 사항 정의
- 성능 제약 조건 및 최적화 목표 설정
- 개인 정보 보호 및 보안 요구 사항 평가
- 배포 아키텍처 및 확장 전략 계획

**모델 평가**
- Foundry Local을 사용하여 사용 사례에 맞는 오픈 소스 모델 테스트
- 사용자 지정 모델 요구 사항을 기준으로 Windows AI API 벤치마킹
- 모델 크기, 정확도 및 추론 속도 간의 상충 관계 평가
- 선택한 모델을 사용해 통합 방식 프로토타이핑

### 3단계: 애플리케이션 개발

**핵심 통합**
- 적절한 오류 처리를 포함해 Windows AI API 통합 구현
- AI 처리 워크플로를 수용하는 사용자 인터페이스 설계
- 모델 추론을 위한 캐싱 및 최적화 전략 구현
- AI 작업 성능을 위한 원격 분석 및 모니터링 추가

**테스트 및 검증**
- 다양한 Windows 하드웨어 구성에서 애플리케이션 테스트
- 다양한 부하 조건에서 성능 지표 검증
- AI 기능의 신뢰성을 위한 자동화 테스트 구현
- AI 강화 기능에 대한 사용자 경험 테스트 수행

### 4단계: 최적화 및 배포

**성능 최적화**
- 대상 하드웨어 구성 전반에서 애플리케이션 성능 프로파일링
- 메모리 사용량 및 모델 로드 전략 최적화
- 사용 가능한 하드웨어 기능에 따라 적응하는 동작 구현
- 다양한 성능 시나리오에 맞게 사용자 경험 미세 조정

**프로덕션 배포**
- 적절한 AI 모델 종속성을 포함해 애플리케이션 패키징
- 모델 및 애플리케이션 로직의 업데이트 메커니즘 구현
- 프로덕션 환경을 위한 모니터링 및 분석 구성
- 엔터프라이즈 및 소비자 배포를 위한 출시 전략 계획

## 실제 구현 예제

### 예제 1: 지능형 문서 처리 애플리케이션

여러 AI 기능을 사용해 문서를 처리하는 Windows 애플리케이션을 구축합니다:

**사용 기술:**
- 문서 요약 및 질의응답을 위한 Phi Silica
- 스캔한 문서에서 텍스트를 추출하는 OCR API
- 차트 및 다이어그램 분석을 위한 이미지 설명 API
- 문서 분류를 위한 사용자 지정 ONNX 모델

**구현 방법:**
- 플러그형 AI 구성 요소를 사용하는 모듈식 아키텍처 설계
- 대규모 문서 일괄 처리를 위한 비동기 처리 구현
- 장시간 실행되는 작업에 진행률 표시기 및 취소 지원 추가
- 민감한 문서 처리를 위한 오프라인 기능 포함

### 예제 2: 소매 재고 관리 시스템

소매 애플리케이션을 위한 AI 기반 재고 시스템을 만듭니다:

**사용 기술:**
- 제품 식별을 위한 이미지 분할
- 브랜드 및 카테고리 분류를 위한 사용자 지정 비전 모델
- 특화된 소매 언어 모델의 Foundry Local 배포
- 기존 POS 및 재고 시스템과의 통합

**구현 방법:**
- 실시간 제품 스캔을 위한 카메라 통합 구축
- 바코드 및 시각적 제품 인식 구현
- 로컬 언어 모델을 사용한 자연어 재고 조회 기능 추가
- 다중 매장 배포를 위한 확장 가능한 아키텍처 설계

### 예제 3: 의료 기록 작성 도우미

개인 정보를 보호하는 의료 기록 작성 도구를 개발합니다:

**사용 기술:**
- 의료 기록 생성 및 임상 의사 결정 지원을 위한 Phi Silica
- 손으로 작성한 의료 기록의 디지털화를 위한 OCR
- Windows ML을 통해 배포되는 사용자 지정 의료 언어 모델
- 의료 지식 검색을 위한 로컬 벡터 저장소

**구현 방법:**
- 환자 개인 정보 보호를 위해 완전한 오프라인 작동 보장
- 의학 용어 검증 및 제안 기능 구현
- 규정 준수를 위한 감사 로깅 추가
- 기존 전자 건강 기록 시스템과의 통합 설계

## 성능 최적화 전략

### 하드웨어 인식 개발

**NPU 최적화**
- Copilot+ PC에서 NPU 기능을 활용하도록 애플리케이션 설계
- GPU로 원활하게 대체하도록 구현/NPU가 없는 장치에서는 CPU 사용
- NPU 전용 가속에 맞게 모델 형식 최적화
- NPU 사용률 및 열 특성 모니터링

**메모리 관리**
- 효율적인 모델 로드 및 캐싱 전략 구현
- 대규모 모델의 메모리 매핑을 사용해 시작 시간 단축
- 리소스가 제한된 장치를 위한 메모리 절약형 애플리케이션 설계
- 메모리 최적화를 위한 모델 양자화 구현

**배터리 효율**
- 최소한의 전력만 소비하도록 AI 작업 최적화
- 배터리 상태에 따라 적응형 처리 구현
- 지속적인 AI 작업을 위한 효율적인 백그라운드 처리 설계
- 전력 프로파일링 도구를 사용해 에너지 사용량 최적화

### 확장성 고려 사항

<strong>멀티스레딩</strong>
- 동시 처리를 위한 스레드 안전 AI 작업 설계
- 사용 가능한 코어 전체에 효율적인 작업 분배 구현
- 비동기/비차단 AI 작업을 위한 await 패턴 사용
- 다양한 하드웨어 구성에 맞는 스레드 풀 최적화 계획

**캐싱 전략**
- 자주 사용하는 AI 작업을 위한 지능형 캐싱 구현
- 모델 업데이트를 위한 캐시 무효화 전략 설계
- 비용이 많이 드는 전처리 작업에 영구 캐싱 사용
- 다중 사용자 시나리오를 위한 분산 캐싱 구현

## 보안 및 개인 정보 보호 모범 사례

### 데이터 보호

**로컬 처리**
- 민감한 데이터가 로컬 장치를 벗어나지 않도록 보장
- AI 모델 및 임시 데이터를 위한 보안 저장소 구현
- 애플리케이션 샌드박싱에 Windows 보안 기능 사용
- 저장된 모델 및 중간 처리 결과에 암호화 적용

**모델 보안**
- 로드 및 실행 전에 모델 무결성 검증
- 보안 모델 업데이트 메커니즘 구현
- 변조 방지를 위해 서명된 모델 사용
- 모델 파일 및 구성에 대한 액세스 제어 적용

### 규정 준수 고려 사항

**규제 기준 준수**
- GDPR, HIPAA 및 기타 규제 요구 사항을 충족하도록 애플리케이션 설계
- AI 의사 결정 프로세스를 위한 감사 로깅 구현
- AI 생성 결과에 대한 투명성 기능 제공
- AI 데이터 처리에 대한 사용자 제어 기능 제공

**엔터프라이즈 보안**
- Windows 엔터프라이즈 보안 정책과 통합
- 엔터프라이즈 관리 도구를 통한 관리형 배포 지원
- AI 기능에 역할 기반 액세스 제어 구현
- AI 기능에 대한 관리자 제어 기능 제공

## 문제 해결 및 디버깅

### 일반적인 개발 과제

**빌드 구성 문제**
- Windows AI API 샘플에 ARM64 플랫폼 구성이 적용되었는지 확인
- Windows App SDK 버전 호환성 확인 (1.8.1 이상 필요)
- 패키지 ID가 올바르게 구성되었는지 확인 (Windows AI API에 필요)
- 빌드 도구가 대상 프레임워크 버전을 지원하는지 검증

**모델 로드 문제**
- ONNX 모델과 Windows ML의 호환성 검증
- 모델 파일 무결성 및 형식 요구 사항 확인
- 특정 모델의 하드웨어 기능 요구 사항 확인
- 모델 로드 중 메모리 할당 문제 디버깅
- 하드웨어 가속을 위한 실행 공급자 등록 확인

**배포 모드 고려 사항**
- **자체 포함 모드**: 완전히 지원되지만 배포 크기가 더 큼
- **프레임워크 종속 모드**: 크기는 작지만 공유 런타임이 필요함
- **패키징되지 않은 애플리케이션**: Windows AI API에서 더 이상 지원되지 않음
- 사용 `dotnet run -p:Platform=ARM64 -p:SelfContained=true` 자체 포함 ARM64 배포용

**성능 문제**
- 다양한 하드웨어 구성에서 애플리케이션 성능 프로파일링
- AI 처리 파이프라인의 병목 현상 식별
- 데이터 전처리 및 후처리 작업 최적화
- 성능 모니터링 및 경고 구현

**통합 문제**
- 적절한 오류 처리를 통해 API 통합 문제 디버깅
- 입력 데이터 형식 및 전처리 요구 사항 검증
- 엣지 사례 및 오류 조건을 철저히 테스트
- 프로덕션 문제 디버깅을 위한 포괄적인 로깅 구현

### 디버깅 도구 및 기법

**Visual Studio 통합**
- 모델 실행 분석에 AI Toolkit 디버거 사용
- AI 작업을 위한 성능 프로파일링 구현
- 적절한 예외 처리를 통해 비동기 AI 작업 디버깅
- 최적화를 위해 메모리 프로파일링 도구 사용

**Windows AI Foundry 도구**
- 모델 테스트 및 검증에 Foundry Local CLI 활용
- 통합 확인에 Windows AI API 테스트 도구 사용
- AI 작업 모니터링을 위한 사용자 지정 로깅 구현
- AI 기능의 신뢰성을 위한 자동화 테스트 작성

## 애플리케이션의 미래 대비

### 새롭게 부상하는 기술

**차세대 하드웨어**
- 미래의 NPU 기능을 활용하도록 애플리케이션 설계
- 더 커지고 복잡해지는 모델에 대비
- 진화하는 하드웨어에 적응하는 아키텍처 구현
- 미래 호환성을 위해 양자 컴퓨팅 대응 알고리즘 고려

**고급 AI 기능**
- 더 많은 데이터 유형을 아우르는 멀티모달 AI 통합에 대비
- 여러 장치 간 실시간 협업형 AI 계획
- 연합 학습 기능을 고려한 설계
- 엣지-클라우드 하이브리드 인텔리전스 아키텍처 고려

### 지속적인 학습 및 적응

**모델 업데이트**
- 원활한 모델 업데이트 메커니즘 구현
- 향상된 모델 기능에 적응하도록 애플리케이션 설계
- 기존 모델과의 하위 호환성 계획
- A/모델 성능 평가를 위한 B 테스트 구현

**기능 발전**
- 새로운 AI 기능을 수용하는 모듈식 아키텍처 설계
- 새롭게 등장하는 Windows AI API의 통합 계획
- 기능을 점진적으로 출시하기 위한 기능 플래그 구현
- 향상된 AI 기능에 적응하는 사용자 인터페이스 설계

## 결론

Windows Edge AI 개발은 강력한 AI 기능과 견고하고 안전하며 확장 가능한 Windows 플랫폼의 융합을 나타냅니다. Windows AI Foundry 생태계를 능숙하게 활용하면 개발자는 개인 정보 보호, 보안 및 성능의 최고 수준을 유지하면서 탁월한 사용자 경험을 제공하는 지능형 애플리케이션을 만들 수 있습니다.

Windows AI API, Foundry Local 및 Windows ML의 조합은 차세대 지능형 Windows 애플리케이션을 구축하기 위한 비할 데 없는 기반을 제공합니다. AI가 계속 발전함에 따라 Windows 플랫폼은 다양한 Windows 하드웨어 생태계 전반에서 호환성과 성능을 유지하면서 애플리케이션이 새롭게 등장하는 기술에 맞춰 확장되도록 보장합니다.

소비자용 애플리케이션, 엔터프라이즈 솔루션 또는 특수 산업용 도구를 구축하든, Windows Edge AI 개발을 통해 최신 Windows 장치의 잠재력을 최대한 활용하는 지능적이고 응답성이 뛰어나며 깊이 통합된 경험을 만들 수 있습니다.

## 추가 리소스

### 문서 및 학습
- [Windows AI Foundry 문서](https://learn.microsoft.com/windows/ai/)
- [Windows AI API 참조](https://learn.microsoft.com/windows/ai/apis/)
- [Windows AI API를 사용한 앱 개발 시작하기](https://learn.microsoft.com/windows/ai/apis/model-setup)
- [Foundry Local 시작하기](https://learn.microsoft.com/windows/ai/foundry-local/get-started/)
- [Windows ML 개요](https://learn.microsoft.com/windows/ai/new-windows-ml/overview/)
- [Windows App SDK 시스템 요구 사항](https://docs.microsoft.com/windows/apps/windows-app-sdk/system-requirements)
- [Windows App SDK 개발 환경 설정](https://docs.microsoft.com/windows/apps/windows-app-sdk/set-up-your-development-environment)
- 

### 샘플 리포지토리 및 코드
- [Windows App SDK 샘플 - Windows AI Foundry](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsAIFoundry)
- [Windows App SDK 샘플 - Windows ML](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML)
- [ONNX Runtime 추론 예제](https://github.com/microsoft/onnxruntime-inference-examples)
- [Windows App SDK Samples 리포지토리](https://github.com/microsoft/WindowsAppSDK-Samples)

### 개발 도구
- [Visual Studio Code용 AI Toolkit](https://learn.microsoft.com/windows/ai/toolkit/)
- [AI Dev Gallery](https://learn.microsoft.com/windows/ai/ai-dev-gallery/)
- [Windows AI 샘플](https://learn.microsoft.com/windows/ai/samples/)
- [모델 변환 도구](https://code.visualstudio.com/docs/intelligentapps/modelconversion)

### 기술 지원
- [Windows ML 문서](https://learn.microsoft.com/windows/ai/new-windows-ml/overview)
- [ONNX Runtime 문서](https://onnxruntime.ai/docs/)
- [Windows App SDK 문서](https://docs.microsoft.com/windows/apps/windows-app-sdk/)
- [문제 보고 - Windows App SDK Samples](https://github.com/microsoft/WindowsAppSDK-Samples/issues)

### 커뮤니티 및 지원
- [Windows 개발자 커뮤니티](https://developer.microsoft.com/en-us/windows/)
- [Windows AI Foundry 블로그](https://blogs.windows.com/windowsdeveloper/)
- [Microsoft Learn AI 교육](https://learn.microsoft.com/training/browse/?products=windows&subjects=artificial-intelligence)

---

*이 가이드는 빠르게 발전하는 Windows AI 생태계에 맞춰 함께 발전하도록 설계되었습니다. 정기적인 업데이트를 통해 최신 플랫폼 기능 및 개발 모범 사례를 반영합니다.*

[08. Microsoft Foundry Local 실습 - 완전한 개발자 도구 키트](../Module08/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->