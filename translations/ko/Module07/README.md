# 챕터 07: EdgeAI 샘플

Edge AI는 인공지능과 엣지 컴퓨팅의 융합으로, 클라우드 연결에 의존하지 않고 기기에서 직접 지능형 처리를 수행할 수 있습니다. 이 장에서는 다양한 플랫폼과 프레임워크를 아우르는 다섯 가지 EdgeAI 구현을 살펴보며, 엣지에서 AI 모델을 실행하는 방식의 다재다능함과 강력한 성능을 보여 줍니다.

## 1. NVIDIA Jetson Orin Nano의 EdgeAI

NVIDIA Jetson Orin Nano는 신용카드 크기의 소형 폼 팩터에서 최대 67 TOPS의 AI 성능을 제공하며, 누구나 이용할 수 있는 엣지 AI 컴퓨팅의 획기적인 도약을 보여 줍니다. 이 강력한 엣지 AI 플랫폼은 취미 활동가, 학생, 전문 개발자 모두가 생성형 AI 개발을 쉽게 이용할 수 있도록 합니다.

### 주요 기능
- 최대 67 TOPS의 AI 성능 제공—이전 제품보다 1.7배 향상
- AI 처리를 위한 1024개의 CUDA 코어와 최대 32개의 Tensor 코어
- 최대 주파수 1.5 GHz의 6코어 Arm Cortex-A78AE v8.2 64비트 CPU
- 가격은 단 $249달러에 불과해 개발자, 학생, 메이커에게 가장 저렴하고 접근하기 쉬운 플랫폼을 제공합니다

### 애플리케이션
Jetson Orin Nano는 비전 트랜스포머, 대규모 언어 모델, 비전-언어 모델을 포함한 최신 생성형 AI 모델을 실행하는 데 탁월합니다. 특히 GenAI 사용 사례에 맞게 설계되었으며, 이제 손바닥 크기의 기기에서 여러 LLM을 실행할 수 있습니다. 대표적인 활용 사례로는 AI 기반 로봇, 스마트 드론, 지능형 카메라, 자율형 엣지 기기 등이 있습니다.

**자세히 알아보기**: [NVIDIA의 Jetson Orin Nano SuperComputer: EdgeAI의 차세대 핵심 기술](https://medium.com/data-science-in-your-pocket/nvidias-jetson-orin-nano-supercomputer-the-next-big-thing-in-edgeai-e9eff687ae62)

## 2. .NET MAUI 및 ONNX Runtime GenAI를 활용한 모바일 애플리케이션의 EdgeAI

.NET MAUI를 사용해 생성형 AI와 대규모 언어 모델을 ((LLM)) 크로스 플랫폼 모바일 애플리케이션에 통합하는 방법을 보여 주는 솔루션입니다 ((멀티플랫폼 앱 UI)) 이자 ONNX Runtime GenAI를 사용하는 방식입니다. 이를 통해 .NET 개발자는 Android와 iOS 기기에서 네이티브로 실행되는 정교한 AI 기반 모바일 애플리케이션을 만들 수 있습니다.

### 주요 기능
- .NET MAUI 프레임워크를 기반으로 하며, Android와 iOS 애플리케이션 모두에 단일 코드베이스를 제공합니다
- ONNX Runtime GenAI를 통합해 모바일 기기에서 생성형 AI 모델을 직접 실행할 수 있습니다
- CPU, GPU, 모바일 전용 AI 프로세서를 비롯해 모바일 기기에 맞게 설계된 다양한 하드웨어 가속기를 지원합니다
- ONNX Runtime을 통해 iOS용 CoreML, Android용 NNAPI 등 플랫폼별 최적화를 제공합니다
- 전처리 및 후처리, 추론, 로짓 처리, 검색 및 샘플링, KV 캐시 관리 등 생성형 AI의 전체 루프를 구현합니다

### 개발상의 이점
개발자는 .NET MAUI 접근 방식을 통해 기존 C# 및 .NET 기술을 활용하면서 크로스 플랫폼 AI 애플리케이션을 개발할 수 있습니다. ONNX Runtime GenAI 프레임워크는 Llama, Mistral, Phi, Gemma 등 여러 모델 아키텍처를 지원합니다. 최적화된 ARM64 커널은 INT4 양자화 행렬 곱셈을 가속화해 모바일 하드웨어에서 효율적인 성능을 보장하면서도 익숙한 .NET 개발 환경을 유지합니다.

### 사용 사례
.NET 기술을 사용해 AI 기반 모바일 애플리케이션을 만들려는 개발자에게 이상적인 솔루션입니다. 여기에는 지능형 챗봇, 이미지 인식 앱, 언어 번역 도구, 개인 맞춤형 추천 시스템이 포함되며, 이들은 향상된 개인정보 보호와 오프라인 사용을 위해 기기에서 완전히 실행됩니다.

**자세히 알아보기**: [.NET MAUI ONNX Runtime GenAI 예제](https://github.com/microsoft/onnxruntime-genai/tree/jialli/genny-maui/examples/csharp/GennyMaui)

## 3. Small Language Models Engine을 활용한 Azure의 EdgeAI

Microsoft의 Azure 기반 EdgeAI 솔루션은 소형 언어 모델을 ((SLM)) 클라우드와 엣지를 결합한 하이브리드 환경에 효율적으로 배포하는 데 중점을 둡니다. 이 접근 방식은 클라우드 규모의 AI 서비스와 엣지 배포 요구 사항 사이의 간극을 좁힙니다.

### 아키텍처의 이점
- Azure AI 서비스와 원활하게 통합
- SLM을/(LLM 및 멀티모달 모델 포함) ONNX Runtime을 사용해 기기와 클라우드에서 실행
- 엔터프라이즈 규모의 배포에 최적화
- 지속적인 모델 업데이트 및 관리 지원

### 사용 사례
Azure EdgeAI 구현은 클라우드 관리 기능을 갖춘 엔터프라이즈급 AI 배포가 필요한 시나리오에 적합합니다. 여기에는 지능형 문서 처리, 실시간 분석, 클라우드와 엣지 컴퓨팅 리소스를 모두 활용하는 하이브리드 AI 워크플로가 포함됩니다.

**자세히 알아보기**: [Azure EdgeAI SLM Engine](https://github.com/microsoft/onnxruntime-genai/tree/main/examples/slm_engine)

## [4. Windows ML을 활용한 EdgeAI](./windowdeveloper.md)

Windows ML은 Windows AI Foundry의 기반으로, 기기 내 모델 추론 성능을 최적화하고 배포를 간소화하는 Microsoft의 최첨단 런타임입니다. 이 플랫폼을 통해 개발자는 PC 하드웨어의 모든 기능을 활용하는 AI 기반 Windows 애플리케이션을 만들 수 있습니다.

### 플랫폼 기능
- 버전 24H2를 실행하는 모든 Windows 11 PC에서 작동 (빌드 26100) 이상
- NPU나 GPU가 없는 PC를 포함해 모든 x64 및 ARM64 PC 하드웨어에서 작동
- 개발자가 자체 모델을 가져와 CPU, GPU, NPU를 아우르는 AMD, Intel, NVIDIA, Qualcomm 등 실리콘 파트너 생태계 전반에 효율적으로 배포할 수 있습니다
- 인프라 API를 활용하면 개발자는 서로 다른 실리콘을 대상으로 앱을 여러 버전으로 빌드할 필요가 없습니다

### 개발상의 이점
Windows ML은 하드웨어와 실행 공급자를 추상화하므로 코드 작성에 집중할 수 있습니다. 또한 최신 NPU, GPU, CPU가 출시되면 이를 지원하도록 Windows ML이 자동으로 업데이트됩니다. 이 플랫폼은 다양한 Windows 하드웨어 생태계 전반에서 AI 개발을 위한 통합 프레임워크를 제공합니다.

**자세히 알아보기**: 
- [Windows ML 개요](https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/overview)
- [Windows EdgeAI 개발 가이드](./windowdeveloper.md) - Windows Edge AI 개발을 위한 종합 가이드

## [5. Foundry Local 애플리케이션을 활용한 EdgeAI](./foundrylocal.md)

Foundry Local을 사용하면 Windows 및 Mac 개발자가 로컬 리소스를 활용해 .NET에서 검색 증강 생성 애플리케이션을 ((RAG)) 만들 수 있습니다. 로컬 언어 모델과 의미 검색 기능을 결합하는 이 방식은 로컬 인프라에서 완전히 작동하는 개인정보 보호 중심의 AI 솔루션을 제공합니다.

### 기술 아키텍처
- Phi 언어 모델, 로컬 임베딩, Semantic Kernel을 결합해 RAG 시나리오를 구현합니다
- 임베딩을 벡터 (배열로 사용합니다. 이는 콘텐츠와 그 의미를 나타내는 부동 소수점 값입니다) 로 구성됩니다
- Semantic Kernel은 주요 오케스트레이터 역할을 하며, Phi와 Smart Components를 통합해 원활한 RAG 파이프라인을 구성합니다
- SQLite와 Qdrant를 포함한 로컬 벡터 데이터베이스를 지원합니다

### 구현상의 이점
RAG, 즉 검색 증강 생성은 쉽게 말해 "정보를 찾아 프롬프트에 넣는" 방식입니다. 이 로컬 구현은 데이터 개인정보 보호를 보장하면서 맞춤형 지식 기반에 근거한 지능형 응답을 제공합니다. 데이터 주권과 오프라인 작동 기능이 필요한 엔터프라이즈 시나리오에서 특히 유용합니다.

**자세히 알아보기**: 
- [Foundry Local](./foundrylocal.md)
- [Foundry Local RAG 샘플](https://github.com/microsoft/Foundry-Local/tree/main/samples/dotNET/rag)

### Windows Foundry Local

Microsoft Foundry Local은 Windows에서 모델을 로컬로 실행하기 위해 ONNX Runtime을 기반으로 하는 OpenAI 호환 REST 서버를 제공합니다. 아래는 검증된 간략한 요약입니다. 자세한 내용은 공식 문서를 참조하세요.

- 시작하기: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- 아키텍처: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- CLI 참조: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- 이 저장소의 전체 Windows 가이드: [foundrylocal.md](./foundrylocal.md)

Windows에서 설치 또는 업그레이드 (cmd.exe):
```cmd
winget install Microsoft.FoundryLocal
winget upgrade --id Microsoft.FoundryLocal
foundry --version
```

CLI 범주 살펴보기:
```cmd
foundry model --help
foundry server --help
foundry cache --help
```

모델을 실행하고 동적 엔드포인트 확인하기:
```cmd
foundry run qwen3-0.6b
foundry server status
```

Windows Foundry Local v2.5.0 예제에서 `qwen3-0.6b` 는 CLI 별칭입니다. 모델과 변형의 사용 가능 여부는 대상 기기에 따라 달라질 수 있습니다. 카탈로그 세부 정보는 [Foundry Local 가이드](./foundrylocal.md) 를 참조하세요.

모델 목록을 확인하는 간단한 REST 테스트 (상태 정보에 표시된 PORT로 바꾸세요):
```cmd
curl -s http://localhost:PORT/v1/models
```

팁:
- SDK 통합: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- 자체 모델 가져오기 (컴파일): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## Windows EdgeAI 개발 리소스

Windows 플랫폼을 대상으로 개발하는 분들을 위해 Windows EdgeAI 생태계 전반을 다루는 종합 가이드를 마련했습니다. 이 자료에는 Windows AI Foundry에 관한 상세 정보와 Windows용 EdgeAI 개발에 필요한 API, 도구, 모범 사례가 포함되어 있습니다.

### Windows AI Foundry 플랫폼
Windows AI Foundry 플랫폼은 Windows 기기에서의 Edge AI 개발을 위해 특별히 설계된 종합적인 도구 및 API 제품군을 제공합니다. 여기에는 NPU 가속 하드웨어에 대한 전용 지원, Windows ML 통합, 플랫폼별 최적화 기법이 포함됩니다.

**종합 가이드**: [Windows EdgeAI 개발 가이드](./windowdeveloper.md)

이 가이드에서 다루는 내용:
- Windows AI Foundry 플랫폼 개요 및 구성 요소
- NPU 하드웨어에서 효율적으로 추론하기 위한 Phi Silica API
- 이미지 처리 및 OCR을 위한 컴퓨터 비전 API
- Windows ML 런타임 통합 및 최적화
- 로컬 개발 및 테스트를 위한 Foundry Local CLI
- Windows 기기용 하드웨어 최적화 전략
- 실용적인 구현 예제 및 모범 사례

### [Edge AI 개발용 AI Toolkit](./aitoolkit.md)
Visual Studio Code를 사용하는 개발자에게 AI Toolkit 확장은 Edge AI 애플리케이션의 개발, 테스트, 배포를 위해 특별히 설계된 종합 개발 환경을 제공합니다. 이 툴킷은 VS Code 내에서 전체 Edge AI 개발 워크플로를 간소화합니다.

**개발 가이드**: [Edge AI 개발용 AI Toolkit](./aitoolkit.md)

AI Toolkit 가이드에서 다루는 내용:
- 엣지 배포를 위한 모델 검색 및 선택
- 로컬 테스트 및 최적화 워크플로
- 엣지 모델을 위한 ONNX 및 Ollama 통합
- 모델 변환 및 양자화 기법
- 엣지 시나리오를 위한 에이전트 개발
- 성능 평가 및 모니터링
- 배포 준비 및 모범 사례

## 결론

이 다섯 가지 EdgeAI 구현은 오늘날 이용 가능한 엣지 AI 솔루션의 성숙도와 다양성을 보여 줍니다. Jetson Orin Nano와 같은 하드웨어 가속 엣지 기기부터 ONNX Runtime GenAI와 Windows ML 같은 소프트웨어 프레임워크에 이르기까지, 개발자는 지능형 애플리케이션을 엣지에 배포할 수 있는 전례 없는 선택지를 갖게 되었습니다. 

이들 플랫폼의 공통점은 AI 기능을 누구나 활용할 수 있도록 한다는 것입니다. 이를 통해 다양한 기술 수준과 사용 사례를 가진 개발자도 정교한 머신러닝을 이용할 수 있습니다. 모바일 애플리케이션, 데스크톱 소프트웨어, 임베디드 시스템 중 무엇을 만들든, 이러한 EdgeAI 솔루션은 엣지에서 효율적이고 안전하게 작동하는 차세대 지능형 애플리케이션의 기반을 제공합니다.

각 플랫폼은 고유한 이점을 제공합니다. Jetson Orin Nano는 하드웨어 가속 엣지 컴퓨팅에, ONNX Runtime GenAI는 크로스 플랫폼 모바일 개발에, Azure EdgeAI는 엔터프라이즈 클라우드-엣지 통합에, Windows ML은 Windows 네이티브 애플리케이션에, Foundry Local은 개인정보 보호 중심의 RAG 구현에 적합합니다. 이들을 함께 활용하면 EdgeAI 개발을 위한 포괄적인 생태계를 구성할 수 있습니다.

[다음: AI Toolkit](aitoolkit.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->