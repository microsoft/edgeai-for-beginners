# 초보자를 위한 EdgeAI 


![강의 표지 이미지](../../translated_images/ko/cover.eb18d1b9605d754b.webp)

[![GitHub 기여자](https://img.shields.io/github/contributors/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/graphs/contributors)
[![GitHub 이슈](https://img.shields.io/github/issues/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/issues)
[![GitHub 풀 리퀘스트](https://img.shields.io/github/issues-pr/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/pulls)
[![풀 리퀘스트 환영](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)

[![GitHub 포크](https://img.shields.io/github/forks/microsoft/edgeai-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/edgeai-for-beginners/fork)


[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

이 자료를 사용하려면 다음 단계를 따르세요:

1. **저장소 포크하기**: 클릭 [![GitHub 포크](https://img.shields.io/github/forks/microsoft/edgeai-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/edgeai-for-beginners/fork)
2. **저장소 복제하기**:   `git clone https://github.com/microsoft/edgeai-for-beginners.git`
3. [**Azure AI Foundry Discord에 참여해 전문가 및 다른 개발자와 만나기**](https://discord.com/invite/ByRwuEEgH4)


### 🌐 다국어 지원

#### 번역 관리: [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[아랍어](../ar/README.md) | [벵골어](../bn/README.md) | [불가리아어](../bg/README.md) | [버마어 (미얀마)](../my/README.md) | [중국어 (간체)](../zh-CN/README.md) | [중국어 (번체, 홍콩)](../zh-HK/README.md) | [중국어 (번체, 마카오)](../zh-MO/README.md) | [중국어 (번체, 대만)](../zh-TW/README.md) | [크로아티아어](../hr/README.md) | [체코어](../cs/README.md) | [덴마크어](../da/README.md) | [네덜란드어](../nl/README.md) | [에스토니아어](../et/README.md) | [핀란드어](../fi/README.md) | [프랑스어](../fr/README.md) | [독일어](../de/README.md) | [그리스어](../el/README.md) | [히브리어](../he/README.md) | [힌디어](../hi/README.md) | [헝가리어](../hu/README.md) | [인도네시아어](../id/README.md) | [이탈리아어](../it/README.md) | [일본어](../ja/README.md) | [칸나다어](../kn/README.md) | [크메르어](../km/README.md) | [한국어](./README.md) | [리투아니아어](../lt/README.md) | [말레이어](../ms/README.md) | [말라얄람어](../ml/README.md) | [마라티어](../mr/README.md) | [네팔어](../ne/README.md) | [나이지리아 피진어](../pcm/README.md) | [노르웨이어](../no/README.md) | [페르시아어 (파르시어)](../fa/README.md) | [폴란드어](../pl/README.md) | [포르투갈어 (브라질)](../pt-BR/README.md) | [포르투갈어 (포르투갈)](../pt-PT/README.md) | [펀자브어 (구르무키 문자)](../pa/README.md) | [루마니아어](../ro/README.md) | [러시아어](../ru/README.md) | [세르비아어 (키릴 문자)](../sr/README.md) | [슬로바키아어](../sk/README.md) | [슬로베니아어](../sl/README.md) | [스페인어](../es/README.md) | [스와힐리어](../sw/README.md) | [스웨덴어](../sv/README.md) | [타갈로그어 (필리핀어)](../tl/README.md) | [타밀어](../ta/README.md) | [텔루구어](../te/README.md) | [태국어](../th/README.md) | [터키어](../tr/README.md) | [우크라이나어](../uk/README.md) | [우르두어](../ur/README.md) | [베트남어](../vi/README.md)

> **로컬에서 복제하는 방법?**
>
> 이 저장소에는 50개 이상의 언어 번역이 포함되어 있어 다운로드 용량이 크게 늘어납니다. 번역 없이 복제하려면 sparse checkout을 사용하세요:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/edgeai-for-beginners.git
> cd edgeai-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/edgeai-for-beginners.git
> cd edgeai-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> 이렇게 하면 훨씬 빠르게 다운로드하면서 강의를 완료하는 데 필요한 모든 것을 얻을 수 있습니다.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

**추가로 지원되는 번역 언어 목록은 [여기](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md)**
## 소개

환영합니다 **초보자를 위한 EdgeAI** – 엣지 인공지능의 혁신적인 세계를 탐험하는 종합적인 여정입니다. 이 강의는 강력한 AI 역량과 엣지 디바이스에서의 실제 배포 사이의 간극을 메워, 데이터가 생성되고 의사결정이 필요한 바로 그곳에서 AI의 잠재력을 활용할 수 있도록 합니다.

### 배우게 될 내용

이 강의에서는 기본 개념부터 프로덕션에 바로 사용할 수 있는 구현까지 다음 내용을 다룹니다:
- **소형 언어 모델 (SLM)** 엣지 배포에 최적화
- **하드웨어 인식 최적화** 다양한 플랫폼 전반
- **실시간 추론** 개인정보 보호 기능 포함
- **프로덕션 배포** 엔터프라이즈 애플리케이션 전략

### 엣지 AI가 중요한 이유

엣지 AI는 오늘날의 중요한 과제를 해결하는 패러다임의 전환입니다:
- **개인정보 보호 및 보안**: 민감한 데이터를 클라우드에 노출하지 않고 로컬에서 처리
- **실시간 성능**: 시간에 민감한 애플리케이션에서 네트워크 지연 제거
- **비용 효율성**: 대역폭 및 클라우드 컴퓨팅 비용 절감
- **복원력 있는 운영**: 네트워크 중단 중에도 기능 유지
- **규제 준수**: 데이터 주권 요구사항 충족

### 엣지 AI

엣지 AI란 추론을 위해 클라우드 리소스에 의존하지 않고, 데이터가 생성되는 곳 가까이의 하드웨어에서 AI 알고리즘과 언어 모델을 로컬로 실행하는 것을 말합니다. 지연 시간을 줄이고 개인정보 보호를 강화하며 실시간 의사결정을 가능하게 합니다.

### 핵심 원칙:
- **온디바이스 추론**: 엣지 디바이스에서 AI 모델 실행 (휴대전화, 라우터, 마이크로컨트롤러, 산업용 PC)
- **오프라인 기능**: 지속적인 인터넷 연결 없이 작동
- **낮은 지연 시간**: 실시간 시스템에 적합한 즉각적인 응답
- **데이터 주권**: 민감한 데이터를 로컬에 보관해 보안 및 규제 준수 향상

### 소형 언어 모델 (SLM)

Phi-4, Mistral-7B, Gemma와 같은 SLM은 더 큰 LLM을 최적화한 버전으로, 다음을 위해 학습되거나 증류되었습니다:
- **메모리 사용량 감소**: 엣지 디바이스의 제한된 메모리를 효율적으로 사용
- **컴퓨팅 요구량 감소**: CPU 및 엣지 GPU 성능에 최적화
- **더 빠른 시작 시간**: 응답성이 뛰어난 애플리케이션을 위한 신속한 초기화

다음과 같은 제약 조건을 충족하면서 강력한 NLP 기능을 제공합니다:
- **임베디드 시스템**: IoT 디바이스 및 산업용 컨트롤러
- **모바일 디바이스**: 오프라인 기능을 갖춘 스마트폰 및 태블릿
- **IoT 디바이스**: 리소스가 제한된 센서 및 스마트 디바이스
- **엣지 서버**: GPU 리소스가 제한된 로컬 처리 장치
- **개인용 컴퓨터**: 데스크톱 및 노트북 배포 시나리오

## 강의 모듈 및 탐색

| 모듈 | 주제 | 중점 분야 | 주요 내용 | 수준 | 소요 시간 |
|--------|-------|------------|-------------|--------|----------|
| [📖 00 ](./introduction.md) | [EdgeAI 소개](./introduction.md) | 기초 및 배경 | EdgeAI 개요 • 산업 응용 사례 • SLM 소개 • 학습 목표 | 초급 | 1~2시간 |
| [📚 01](../../Module01) | [EdgeAI 기초](./Module01/README.md) | 클라우드 AI와 엣지 AI 비교 | EdgeAI 기초 • 실제 사례 연구 • 구현 가이드 • 엣지 배포 | 초급 | 3~4시간 |
| [🧠 02](../../Module02) | [SLM 모델 기초](./Module02/README.md) | 모델 계열 및 아키텍처 | Phi 계열 • Qwen 계열 • Gemma 계열 • BitNET • μModel • Phi-Silica | 초급 | 4~5시간 |
| [🚀 03](../../Module03) | [SLM 배포 실습](./Module03/README.md) | 로컬 및 클라우드 배포 | 고급 학습 • 로컬 환경 • 클라우드 배포 | 중급 | 4~5시간 |
| [⚙️ 04](../../Module04) | [모델 최적화 도구 키트](./Module04/README.md) | 크로스 플랫폼 최적화 | 소개 • Llama.cpp • Microsoft Olive • OpenVINO • Apple MLX • 워크플로 종합 | 중급 | 5~6시간 |
| [🔧 05](../../Module05) | [SLMOps 프로덕션](./Module05/README.md) | 프로덕션 운영 | SLMOps 소개 • 모델 증류 • 파인 튜닝 • 프로덕션 배포 | 고급 | 5~6시간 |
| [🤖 06](../../Module06) | [AI 에이전트 및 함수 호출](./Module06/README.md) | 에이전트 프레임워크 및 MCP | 에이전트 소개 • 함수 호출 • 모델 컨텍스트 프로토콜 | 고급 | 4~5시간 |
| [💻 07](../../Module07) | [플랫폼 구현](./Module07/README.md) | 크로스 플랫폼 샘플 | AI Toolkit • Foundry Local • Windows 개발 | 고급 | 3~4시간 |
| [🏭 08](../../Module08) | [Foundry Local 도구 키트](./Module08/README.md) | 프로덕션에 바로 사용할 수 있는 샘플 | 샘플 애플리케이션 (아래 세부 정보 참조) | 전문가 | 가변적; 섹션별 예상 시간 참조 |

### 🏭 **모듈 08: 샘플 애플리케이션**

- [01: REST 채팅 빠른 시작](./Module08/samples/01/README.md)
- [02: OpenAI SDK 통합](./Module08/samples/02/README.md)
- [03: 모델 검색 및 벤치마킹](./Module08/samples/03/README.md)
- [04: Chainlit RAG 애플리케이션](./Module08/samples/04/README.md)
- [05: 다중 에이전트 오케스트레이션](./Module08/samples/05/README.md)
- [06: 도구로서의 모델 라우터](./Module08/samples/06/README.md)
- [07: 직접 API 클라이언트](./Module08/samples/07/README.md)
- [08: Windows 11 채팅 앱](./Module08/samples/08/README.md)
- [09: 고급 다중 에이전트 시스템](./Module08/samples/09/README.md)
- [10: Foundry Tools 프레임워크](./Module08/samples/10/README.md)

### 🎓 **워크숍: 실습 학습 과정**

프로덕션에 바로 사용할 수 있는 구현이 포함된 종합 실습 워크숍 자료:

- **[워크숍 가이드](./Workshop/Readme.md)** - 학습 목표, 성과 및 자료 탐색에 관한 전체 안내
- **Python 샘플** (6개 세션) - 모범 사례, 오류 처리 및 종합 문서를 반영해 업데이트
- **Jupyter 노트북** (대화형 8개) - 벤치마크와 성능 모니터링을 포함한 단계별 튜토리얼
- **세션 가이드** - 각 워크숍 세션에 대한 상세 Markdown 가이드
- **검증 도구** - 코드 품질을 확인하고 스모크 테스트를 실행하는 스크립트

**만들게 될 것:**
- 스트리밍을 지원하는 로컬 AI 채팅 애플리케이션
- 품질 평가를 포함한 RAG 파이프라인 (RAGAS)
- 다중 모델 벤치마킹 및 비교 도구
- 다중 에이전트 오케스트레이션 시스템
- 작업 기반 선택을 통한 지능형 모델 라우팅

### 🎙️ **에이전트 워크숍: 실습 - AI 팟캐스트 스튜디오**

처음부터 AI 기반 팟캐스트 제작 파이프라인 구축! 이 몰입형 워크숍에서는 아이디어를 전문적인 팟캐스트 에피소드로 바꾸는 완전한 다중 에이전트 시스템을 만드는 방법을 배웁니다.

**[🎬 AI 팟캐스트 스튜디오 워크숍 시작하기](./WorkshopForAgentic/README.md)**

<strong>미션</strong>: 직접 만들 AI 에이전트만으로 구동되는 기술 팟캐스트 'Future Bytes'를 시작하세요. 클라우드 의존성도, API 비용도 없습니다. 모든 작업은 로컬 컴퓨터에서 실행됩니다.

**이 워크숍만의 차별점:**
- **🤖 실제 다중 에이전트 오케스트레이션** - 조사하고, 글을 쓰고, 오디오를 제작하는 전문 AI 에이전트 구축
- **🎯 완전한 제작 파이프라인** - 주제 선정부터 최종 팟캐스트 오디오 출력까지
- **💻 100% 로컬 배포** - Ollama 및 로컬 모델 사용 (Qwen-3-8B) 으로 완벽한 개인정보 보호와 제어를 구현
- **🎤 음성 텍스트 변환 통합** - 스크립트를 자연스러운 다중 화자 대화로 변환
- **✋ 휴먼 인 더 루프 워크플로** - 승인 단계를 통해 자동화를 유지하면서 품질을 보장

**3막 학습 여정:**

| 막 | 중점 분야 | 핵심 기술 | 소요 시간 |
|-----|-------|------------|----------|
| **[1막: AI 어시스턴트 만나기](./WorkshopForAgentic/md/01.BuildAIAgentWithSLM.md)** | 첫 AI 에이전트 구축 | 도구 통합 • 웹 검색 • 문제 해결 • 에이전트 추론 | 2~3시간 |
| **[2막: 프로덕션 팀 구성하기](./WorkshopForAgentic/md/02.AIAgentOrchestrationAndWorkflows.md)** | 여러 에이전트 오케스트레이션 | 팀 조정 • 승인 워크플로 • DevUI 인터페이스 • 사람의 감독 | 3~4시간 |
| **[3막: 팟캐스트에 생명 불어넣기](./WorkshopForAgentic/md/03.Multi-SpeakerPodcastGenerationWithVibeVoice.md)** | 팟캐스트 오디오 생성 | 텍스트 음성 변환 • 다중 화자 합성 • 장편 오디오 • 완전 자동화 | 2~3시간 |

**사용 기술:**
- **Microsoft Agent Framework** - 다중 에이전트 오케스트레이션 및 조정
- **Ollama** - 로컬 AI 모델 런타임 (클라우드 불필요)
- **Qwen-3-8B** - 에이전트 작업에 최적화된 오픈 소스 언어 모델
- **텍스트 음성 변환 API** - 팟캐스트 생성을 위한 자연스러운 음성 합성

**하드웨어 지원:**
- ✅ **CPU 모드** - 최신 컴퓨터라면 어디서나 작동 (RAM 8GB 이상 권장)
- 🚀 **GPU 가속** - NVIDIA GPU를 사용하면 추론 속도가 크게 향상/AMD GPU
- ⚡ **NPU 지원** - 차세대 신경망 처리 장치 가속

**추천 대상:**
- 다중 에이전트 AI 시스템을 배우는 개발자
- AI 자동화 및 워크플로에 관심 있는 모든 사람
- AI 지원 제작을 탐구하는 콘텐츠 제작자
- 실용적인 AI 오케스트레이션 패턴을 공부하는 학생

**개발 시작하기**: [🎙️ AI 팟캐스트 스튜디오 워크숍 →](./WorkshopForAgentic/README.md)

### 📊 **학습 경로 요약**
- **초급 경로**: Edge AI 기초와 SLM 모델 계열을 다루는 모듈 01~02
- **중급 경로**: 로컬 및 클라우드 배포와 모델 최적화를 다루는 모듈 03~04
- **고급 경로**: SLMOps, AI 에이전트, 플랫폼 구현을 다루는 모듈 05~07
- **전문가 경로**: Foundry Local 샘플 10개를 다루는 모듈 08

## 만들게 될 것

### 🎯 핵심 역량
- **Edge AI 아키텍처**: 클라우드 통합을 지원하는 로컬 우선 AI 시스템 설계
- **모델 최적화**: 엣지 배포를 위해 모델을 양자화하고 압축한 다음, 대상 장치에서 품질과 성능 측정
- **다중 플랫폼 배포**: Windows, 모바일, 임베디드 및 클라우드-엣지 하이브리드 시스템
- **프로덕션 운영**: 프로덕션 환경의 엣지 AI 모니터링, 확장 및 유지 관리

### 🏗️ 실습 프로젝트
- **Foundry Local 채팅 앱**: 모델 전환 기능이 있는 Windows 11 네이티브 애플리케이션
- **다중 에이전트 시스템**: 복잡한 워크플로를 위한 전문 에이전트가 포함된 코디네이터  
- **RAG 애플리케이션**: 벡터 검색을 이용한 로컬 문서 처리
- **모델 라우터**: 작업 분석을 바탕으로 모델을 지능적으로 선택
- **API 프레임워크**: 스트리밍 및 상태 모니터링을 지원하는 프로덕션용 클라이언트
- **크로스 플랫폼 도구**: LangChain/Semantic Kernel 통합 패턴

### 🏢 산업 분야 적용
<strong>제조</strong> • <strong>의료</strong> • <strong>자율주행차</strong> • **스마트 시티** • **모바일 앱**

## 빠른 시작

**권장 학습 경로** (소요 시간은 선택한 모듈, 샘플 및 연습에 따라 달라집니다):

0. **📖 소개** ([Introduction.md](./introduction.md)): EdgeAI 기초 + 산업 맥락 + 학습 프레임워크
1. **📚 기초** (모듈 01~02): EdgeAI 개념 + SLM 모델 계열
2. **⚙️ 최적화** (모듈 03~04): 배포 + 양자화 프레임워크  
3. **🚀 프로덕션** (모듈 05~06): SLMOps + AI 에이전트 + 함수 호출
4. **💻 구현** (모듈 07~08): 플랫폼 샘플 + Foundry Local 도구 키트

각 모듈에는 이론, 실습 및 프로덕션에 바로 사용할 수 있는 코드 샘플이 포함됩니다.

## 경력 발전 효과

**기술 직무**: EdgeAI 솔루션 아키텍트 • ML 엔지니어 (엣지) • IoT AI 개발자 • 모바일 AI 개발자

**산업 분야**: 제조 4.0 • 의료 기술 • 자율 시스템 • 핀테크 • 소비자 가전

**포트폴리오 프로젝트**: 다중 에이전트 시스템 • 프로덕션 RAG 앱 • 크로스 플랫폼 배포 • 성능 최적화

## 리포지토리 구조

```
edgeai-for-beginners/
├── 📖 introduction.md  # Foundation: EdgeAI Overview & Learning Framework
├── 📚 Module01-04/     # Fundamentals → SLMs → Deployment → Optimization  
├── 🔧 Module05-06/     # SLMOps → AI Agents → Function Calling
├── 💻 Module07/        # Platform Samples (VS Code, Windows, Jetson, Mobile)
├── 🏭 Module08/        # Foundry Local Toolkit + 10 Comprehensive Samples
│   ├── samples/01-06/  # Foundation: REST, SDK, RAG, Agents, Routing
│   └── samples/07-10/  # Advanced: API Client, Windows App, Enterprise Agents, Tools
├── 🌐 translations/    # Multi-language support (50+ languages)
└── 📋 STUDY_GUIDE.md   # Structured learning paths & time allocation
```

## 강좌 주요 내용

✅ **단계별 학습**: 이론 → 실습 → 프로덕션 배포  
✅ **실제 사례 연구**: Microsoft, Japan Airlines, 엔터프라이즈 구현 사례  
✅ **실습 샘플**: Foundry Local 샘플 10개, Workshop Python 세션 6개, 노트북 8개
✅ **성능 중심**: 대상 장치에서 모델 품질, 지연 시간 및 리소스 사용량 측정
✅ **다중 플랫폼**: Windows, 모바일, 임베디드, 클라우드-엣지 하이브리드  
✅ **프로덕션 준비 완료**: 모니터링, 확장, 보안, 규정 준수 프레임워크

📖 **[학습 가이드 제공](STUDY_GUIDE.md)**: 체계적인 학습 경로와 자가 평가 도구를 활용해, 가능한 시간에 맞는 활동을 선택하세요.

---

**EdgeAI는 AI 배포의 미래입니다**: 로컬 우선, 개인정보 보호, 효율성을 특징으로 합니다. 이러한 기술을 익혀 차세대 지능형 애플리케이션을 구축하세요.

## 다른 강좌

저희 팀은 다른 강좌도 제작합니다! 확인해 보세요:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![초보자를 위한 LangChain4j](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![초보자를 위한 LangChain.js](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![초보자를 위한 LangChain](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / 엣지 / MCP / 에이전트
[![초보자를 위한 AZD](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![초보자를 위한 Edge AI](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![초보자를 위한 MCP](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![초보자를 위한 AI 에이전트](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### 생성형 AI 시리즈
[![초보자를 위한 생성형 AI](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![생성형 AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![생성형 AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![생성형 AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### 핵심 학습
[![초보자를 위한 ML](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![초보자를 위한 데이터 과학](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![초보자를 위한 AI](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![초보자를 위한 사이버 보안](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![초보자를 위한 웹 개발](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![초보자를 위한 IoT](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![초보자를 위한 XR 개발](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot 시리즈
[![AI 페어 프로그래밍을 위한 Copilot](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![C용 Copilot#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot 어드벤처](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

## 도움 받기

막히거나 AI 앱 구축에 관해 궁금한 점이 있으면 다음에 참여하세요:

[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

제품에 대한 의견을 보내거나 구축 중 오류를 신고하려면 다음을 방문하세요:

[![Microsoft Foundry 개발자 포럼](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->