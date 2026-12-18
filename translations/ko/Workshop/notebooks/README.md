# 워크숍 노트북

> **실습형 Edge AI 학습을 위한 대화형 Jupyter Notebook**
>
> Microsoft Foundry Local 및 Small Language Model을 사용해 기본 채팅 완성부터 고급 멀티 에이전트 시스템까지 단계적으로 익히는 자기 주도형 튜토리얼입니다.

---

## 📖 소개

에 오신 것을 환영합니다 **초보자를 위한 EdgeAI 워크숍 노트북** 모음입니다. 이 대화형 Jupyter Notebook은 Edge AI 코드를 실시간으로 작성하고 실행하며 실험해 볼 수 있는 실습형 학습 경험을 제공합니다.

### Jupyter Notebook을 사용하는 이유

일반적인 튜토리얼과 달리, 이 노트북은 다음과 같은 기능을 제공합니다.

- **대화형 학습**: 코드 셀을 실행하고 즉시 결과 확인
- <strong>실험</strong>: 매개변수를 수정하고 실시간으로 변화를 관찰
- <strong>문서화</strong>: 인라인 설명과 Markdown 셀을 통해 개념 학습
- <strong>재현성</strong>: 참고하고 재사용할 수 있는 완전한 작동 예제
- <strong>시각화</strong>: 성능 지표, 임베딩, 결과를 노트북 내에서 확인

### 이 노트북만의 특별한 점

각 노트북은 다음을 따르도록 설계되었습니다. **프로덕션 환경에 바로 적용할 수 있는 모범 사례**:

✅ **포괄적인 오류 처리** - 안정적인 대체 처리와 유용한 오류 메시지  
✅ **타입 힌트 및 문서화** - 명확한 함수 시그니처와 독스트링  
✅ **성능 모니터링** - 토큰 사용량 추적 및 지연 시간 측정  
✅ **모듈식 설계** - 프로젝트에 맞게 조정할 수 있는 재사용 가능한 패턴  
✅ **점진적 복잡성** - 이전 세션의 내용을 체계적으로 확장

---

## 🎯 학습 목표

### 개발하게 될 핵심 역량

이 노트북을 차례로 학습하면서 다음 역량을 익힙니다.

1. **로컬 AI 서비스 관리**
   - Microsoft Foundry Local 서비스 구성 및 관리
   - 하드웨어에 적합한 모델 선택 및 로드
   - 리소스 사용량 모니터링 및 성능 최적화
   - 서비스 검색 및 상태 확인 처리

2. **AI 애플리케이션 개발**
   - OpenAI 호환 채팅 완성을 로컬에서 구현
   - 더 나은 사용자 경험을 위한 스트리밍 인터페이스 구축
   - Small Language Model에 효과적인 프롬프트 설계
   - 로컬 모델을 애플리케이션에 통합

3. **검색 증강 생성 (RAG)**
   - 벡터 임베딩을 사용한 시맨틱 검색 생성
   - 도메인별 문서에 LLM 응답 근거 제공
   - RAGAS 지표를 사용한 RAG 품질 평가
   - 프로토타입에서 프로덕션까지 확장

4. **성능 최적화**
   - 여러 모델을 체계적으로 벤치마킹
   - 지연 시간, 처리량, 첫 토큰 시간 측정
   - Small Language Model과 Large Language Model 비교
   - 성능을 기준으로 최적의 모델 선택/품질 간의 절충점

5. **멀티 에이전트 오케스트레이션**
   - 각기 다른 작업을 위한 특화 에이전트 설계
   - 에이전트 메모리 및 컨텍스트 관리 구현
   - 복잡한 워크플로에서 여러 에이전트 조정
   - 에이전트 협업을 위한 코디네이터 패턴 구축

6. **지능형 모델 라우팅**
   - 의도 감지 및 패턴 매칭 구현
   - 쿼리를 적절한 모델로 자동 라우팅
   - 다단계 파이프라인 구축 (계획 → 실행 → 개선)
   - 확장 가능한 모델-as-tools 아키텍처 설계

---

## 🎓 학습 성과

### 만들게 될 결과물

| 노트북 | 결과물 | 시연하는 역량 | 난이도 |
|----------|-------------|---------------------|------------|
| **세션 01** | 스트리밍 채팅 앱 | 서비스 설정, 기본 완성, 스트리밍 UX | ⭐ 초급 |
| **세션 02 (RAG)** | 평가 기능이 포함된 RAG 파이프라인 | 임베딩, 시맨틱 검색, 품질 지표 | ⭐⭐ 중급 |
| **세션 02 (평가)** | RAG 품질 평가기 | RAGAS 지표, 체계적 평가 | ⭐⭐ 중급 |
| **세션 03** | 멀티 모델 벤치마크 | 성능 측정, 모델 비교 | ⭐⭐ 중급 |
| **세션 04** | SLM과 LLM 비교기 | 절충점 분석, 최적화 전략 | ⭐⭐⭐ 고급 |
| **세션 05** | 멀티 에이전트 오케스트레이터 | 에이전트 설계, 메모리, 조정 | ⭐⭐⭐ 고급 |
| **세션 06 (라우터)** | 지능형 라우팅 시스템 | 의도 감지, 모델 선택 | ⭐⭐⭐ 고급 |
| **세션 06 (파이프라인)** | 다단계 파이프라인 | 계획/실행/워크플로 개선 | ⭐⭐⭐ 고급 |

### 역량 향상 과정

```
Session 01 ────► Session 02 ────► Session 03 ────► Session 04 ────► Session 05-06
   Basic            RAG             Benchmarking      Comparison      Multi-Agent
   Chat             Systems         & Performance     & Optimization  Orchestration
   
Foundation    │   Intermediate   │   Advanced       │   Expert
──────────────┴──────────────────┴──────────────────┴──────────────►
```

---

## 📅 워크숍 일정

### 🚀 반나절 워크숍 (3.5시간)

**추천 대상: 팀 교육, 해커톤, 컨퍼런스 워크숍**

| 시간 | 소요 시간 | 세션 | 주제 | 활동 |
|------|----------|---------|--------|------------|
| **0:00** | 30분 | 설정 및 소개 | 환경 설정, Foundry Local 설치 | 종속성 설치, 설정 확인 |
| **0:30** | 30분 | 세션 01 | 기본 채팅 완성, 스트리밍 | 노트북 실행, 프롬프트 수정 |
| **1:00** | 45분 | 세션 02 | RAG 파이프라인, 임베딩, 평가 | RAG 시스템 구축, 쿼리 테스트 |
| **1:45** | 15분 | 휴식 | ☕ 커피 및 질의응답 | — |
| **2:00** | 30분 | 세션 03 | 멀티 모델 벤치마킹 | 3개 이상 모델 비교 |
| **2:30** | 30분 | 세션 04 | SLM과 LLM 간의 절충점 | 성능 분석/품질 |
| **3:00** | 30분 | 세션 05-06 | 멀티 에이전트 시스템 및 라우팅 | 고급 패턴 살펴보기 |

<strong>결과물</strong>: 참가자는 작동하는 Edge AI 애플리케이션 6개와 프로덕션에 바로 적용할 수 있는 코드 패턴을 완성합니다.

---

### 🎓 종일 워크숍 (6시간)

**추천 대상: 심화 교육, 부트캠프, 대학 강의**

| 시간 | 소요 시간 | 세션 | 주제 | 활동 |
|------|----------|---------|--------|------------|
| **0:00** | 45분 | 설정 및 이론 | 환경 설정, Edge AI 기초 | 설치, 확인, 사용 사례 논의 |
| **0:45** | 45분 | 세션 01 | 채팅 완성 심층 학습 | 기본 채팅 및 스트리밍 채팅 구현 |
| **1:30** | 30분 | 휴식 | ☕ 커피 및 네트워킹 | — |
| **2:00** | 60분 | 세션 02 (두 가지 모두) | RAG 파이프라인 및 RAGAS 평가 | 완전한 RAG 시스템 구축 |
| **3:00** | 30분 | 실습 랩 1 | 도메인에 맞춘 사용자 지정 RAG | 자체 문서에 적용 |
| **3:30** | 30분 | 점심 | 🍽️ | — |
| **4:00** | 45분 | 세션 03 | 벤치마킹 방법론 | 체계적인 모델 비교 |
| **4:45** | 45분 | 세션 04 | 최적화 전략 | SLM과 LLM 분석 |
| **5:30** | 60분 | 세션 05-06 | 고급 오케스트레이션 | 멀티 에이전트 시스템, 라우팅 |
| **6:30** | 30분 | 실습 랩 2 | 사용자 지정 에이전트 시스템 구축 | 자체 오케스트레이터 설계 |

<strong>결과물</strong>: Edge AI 패턴에 대한 깊이 있는 이해와 사용자 지정 프로젝트 2개

---

### 📚 자기 주도 학습 (2주)

**추천 대상: 개인 학습자, 온라인 강좌, 독학**

#### 1주 차: 기초 (6시간)

| 요일 | 중점 내용 | 소요 시간 | 노트북 | 과제 |
|-----|-------|----------|-----------|----------|
| <strong>월요일</strong> | 설정 및 기초 | 1.5시간 | 세션 01 | 프롬프트 수정, 스트리밍 테스트 |
| <strong>수요일</strong> | RAG 기초 | 2시간 | 세션 02 (두 가지 모두) | 자체 문서 추가 |
| <strong>금요일</strong> | 벤치마킹 | 1.5시간 | 세션 03 | 추가 모델 비교 |
| <strong>토요일</strong> | 복습 및 연습 | 1시간 | 1주 차 전체 | 연습문제 완료, 디버깅 |

#### 2주 차: 고급 (5시간)

| 요일 | 중점 내용 | 소요 시간 | 노트북 | 과제 |
|-----|-------|----------|-----------|----------|
| <strong>월요일</strong> | 최적화 | 1.5시간 | 세션 04 | 절충점 문서화 |
| <strong>수요일</strong> | 멀티 에이전트 시스템 | 2시간 | 세션 05 | 사용자 지정 에이전트 설계 |
| <strong>금요일</strong> | 지능형 라우팅 | 1.5시간 | 세션 06 (두 가지 모두) | 라우팅 로직 구축 |
| <strong>토요일</strong> | 최종 프로젝트 | 2시간 | 통합 | 여러 패턴 결합 |

<strong>결과물</strong>: Edge AI 패턴에 대한 숙련도와 포트폴리오 프로젝트

---

## 📔 노트북 설명

### 📘 세션 01: 채팅 시작하기
<strong>파일</strong>: `session01_chat_bootstrap.ipynb`  
**소요 시간**: 20~30분  
**선수 조건**: 없음  
<strong>난이도</strong>: ⭐ 초급

**학습 내용**:
- Foundry Local Python SDK 설치 및 구성
- 사용 `FoundryLocalManager` 서비스를 자동으로 검색하려면
- OpenAI 호환 API로 기본 채팅 완성 구현
- 더 나은 사용자 경험을 위해 스트리밍 응답 구축
- 오류 및 서비스 이용 불가 상황을 안정적으로 처리

**핵심 개념**: 서비스 관리, 채팅 완성, 스트리밍, 오류 처리

**만들게 될 결과물**: 스트리밍을 지원하는 대화형 채팅 애플리케이션

---

### 📗 세션 02: RAG 파이프라인
<strong>파일</strong>: `session02_rag_pipeline.ipynb`  
**소요 시간**: 30~45분  
**선수 조건**: 세션 01  
<strong>난이도</strong>: ⭐⭐ 중급

**학습 내용**:
- 검색 증강 생성 구현 (RAG) 패턴
- sentence-transformers로 벡터 임베딩 생성
- 코사인 유사도를 이용한 시맨틱 검색 구축
- 도메인 문서를 근거로 LLM 응답 생성
- 임포트 가드를 사용해 선택적 종속성 처리

**핵심 개념**: RAG 아키텍처, 임베딩, 시맨틱 검색, 벡터 유사도

**만들게 될 결과물**: 문서를 근거로 답변하는 질의응답 시스템

---

### 📗 세션 02: RAGAS를 사용한 RAG 평가
<strong>파일</strong>: `session02_rag_eval_ragas.ipynb`  
**소요 시간**: 30~45분  
**선수 조건**: 세션 02 RAG 파이프라인  
<strong>난이도</strong>: ⭐⭐ 중급

**학습 내용**:
- 업계 표준 지표로 RAG 품질 평가
- 컨텍스트 관련성, 답변 관련성, 충실도 측정
- 체계적인 평가를 위해 RAGAS 프레임워크 사용
- RAG 품질 문제 식별 및 해결
- 도메인에 맞는 평가 데이터셋 구축

**핵심 개념**: RAG 평가, RAGAS 지표, 품질 측정, 체계적 테스트

**만들게 될 결과물**: RAG 품질 평가 프레임워크

---

### 📙 세션 03: OSS 모델 벤치마킹
<strong>파일</strong>: `session03_benchmark_oss_models.ipynb`  
**소요 시간**: 30~45분  
**선수 조건**: 세션 01  
<strong>난이도</strong>: ⭐⭐ 중급

**학습 내용**:
- 여러 모델을 체계적으로 벤치마킹
- 지연 시간, 처리량, 첫 토큰 시간 측정
- 모델 장애에 대비한 안정적인 대체 처리 구현
- 모델 계열별 성능 비교
- 벤치마크 결과 시각화 및 분석

**핵심 개념**: 성능 벤치마킹, 지연 시간 측정, 모델 비교, 통계 분석

**만들게 될 결과물**: 멀티 모델 벤치마킹 도구 모음

---

### 📙 세션 04: 모델 비교 (SLM과 LLM)
<strong>파일</strong>: `session04_model_compare.ipynb`  
**소요 시간**: 30~45분  
**선수 조건**: 세션 01, 03  
<strong>난이도</strong>: ⭐⭐⭐ 고급

**학습 내용**:
- Small Language Model과 Large Language Model 비교
- 성능과 품질 간의 절충점 분석
- 엣지 적합성 지표 측정
- 배포 제약 조건에 맞는 최적의 모델 선택
- 모델 선택 기준 문서화

**핵심 개념**: 모델 선택, 절충점 분석, 최적화 전략, 배포 계획

**만들게 될 결과물**: SLM과 LLM 비교 프레임워크

---

### 📕 세션 05: 멀티 에이전트 오케스트레이터
<strong>파일</strong>: `session05_agents_orchestrator.ipynb`  
**소요 시간**: 45~60분  
**선수 조건**: 세션 01~02  
<strong>난이도</strong>: ⭐⭐⭐ 고급

**학습 내용**:
- 각기 다른 작업을 위한 특화 에이전트 설계
- 에이전트 메모리 및 컨텍스트 관리 구현
- 에이전트 협업을 위한 코디네이터 패턴 구축
- 에이전트 간 통신 및 인계 처리
- 멀티 에이전트 시스템 성능 모니터링

**핵심 개념**: 에이전트 아키텍처, 코디네이터 패턴, 메모리 관리, 에이전트 오케스트레이션

**만들게 될 결과물**: 코디네이터와 전문가 에이전트로 구성된 멀티 에이전트 시스템

---

### 📕 세션 06: 모델 라우터
<strong>파일</strong>: `session06_models_router.ipynb`  
**소요 시간**: 30~45분  
**선수 조건**: 세션 01, 03  
<strong>난이도</strong>: ⭐⭐⭐ 고급

**학습 내용**:
- 의도 감지 및 패턴 매칭 구현
- 키워드 기반 모델 라우팅 구축
- 쿼리를 적절한 모델로 자동 라우팅
- 멀티 모델 레지스트리 구성
- 라우팅 결정 및 성능 모니터링

**핵심 개념**: 의도 감지, 모델 라우팅, 패턴 매칭, 지능형 선택

**만들게 될 결과물**: 지능형 모델 라우팅 시스템

---

### 📕 세션 06: 다단계 파이프라인
<strong>파일</strong>: `session06_models_pipeline.ipynb`  
**소요 시간**: 30~45분  
**선수 조건**: 세션 01, 세션 06 라우터  
<strong>난이도</strong>: ⭐⭐⭐ 고급

**학습 내용**:
- 다단계 AI 파이프라인 구축 (계획 → 실행 → 개선)
- 지능형 모델 선택을 위해 라우터 통합
- 파이프라인 오류 처리 및 복구 구현
- 파이프라인 성능 및 단계 모니터링
- 확장 가능한 모델-as-tools 아키텍처 설계

**핵심 개념**: 파이프라인 아키텍처, 다단계 처리, 오류 복구, 확장성 패턴

**만들게 될 결과물**: 라우팅 기능을 갖춘 지능형 다단계 파이프라인

---

## 🚀 시작하기

### 선수 조건

**시스템 요구 사항**:
- **운영 체제**: Windows 10/11, macOS 11+ 또는 Linux (Ubuntu 20.04+)
- **RAM**: 최소 8GB, 16GB 이상 권장
- **저장 공간**: 모델용 여유 공간 10GB 이상
- <strong>하드웨어</strong>: AVX2를 지원하는 CPU; GPU (CUDA, Qualcomm NPU) 는 선택 사항

**소프트웨어 요구 사항**:
- **Python 3.11+** 및 pip
- **Jupyter Notebook** 또는 **VS Code** 및 Jupyter 확장
- **Microsoft Foundry Local** 설치 및 구성
- **Git** (저장소 복제용)

### 설치 단계

#### 1. Foundry Local 설치

**Windows**:
```cmd
winget install Microsoft.FoundryLocal
```

**macOS**:
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**설치 확인**:
```bash
foundry --version
```

#### 2. Python 환경 설정

```bash
# Navigate to Workshop directory
cd Workshop

# Create virtual environment
python -m venv .venv

# Activate virtual environment
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

#### 3. Foundry Local 시작

```bash
# Load a model (auto-downloads if needed)
foundry run phi-4-mini

# Verify service is running
foundry server status
```

#### 4. Jupyter 실행

```bash
# Start Jupyter Notebook
jupyter notebook notebooks/

# Or use VS Code with Jupyter extension
code notebooks/
```

### 빠른 확인

설정을 확인하려면 Python 셀에서 다음을 실행하세요:

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
import openai

# Initialize SDK and the optional OpenAI-compatible web service.
config = Configuration(
    app_name="edgeai-for-beginners-workshop",
    web=Configuration.WebService(urls="http://127.0.0.1:0"),
)
FoundryLocalManager.initialize(config)
manager = FoundryLocalManager.instance

# Resolve and load the catalog model.
model = manager.catalog.get_model("phi-4-mini")
if model is None:
    raise ValueError("Model 'phi-4-mini' was not found in the catalog")
model.download()
model.load()
manager.start_web_service()

# Configure OpenAI client
client = openai.OpenAI(
    base_url=f"{manager.urls[0].rstrip('/')}/v1",
    api_key="none"
)

# Test chat completion
response = client.chat.completions.create(
    model=model.id,
    messages=[{"role": "user", "content": "Hello!"}]
)

print(response.choices[0].message.content)
```

**예상 출력**: 로컬 모델의 인사 응답입니다.

---

## 📝 워크숍 모범 사례

### 강사용

**워크숍 시작 전**:
- ✅ 설치 안내를 1주일 전에 보내기
- ✅ 대상 하드웨어에서 모든 노트북 테스트하기
- ✅ 일반적인 문제에 대한 문제 해결 안내서 준비하기
- ✅ 대체 모델 준비하기 (phi-4-mini에 문제가 있을 경우 phi-3.5-mini 사용)
- ✅ 질문을 위한 공용 채팅 채널 설정하기

**워크숍 진행 중**:
- ✅ 간단한 환경 점검으로 시작하기 (5분)
- ✅ 문제 해결 자료 즉시 공유하기
- ✅ 실험과 수정 권장하기
- ✅ 적절한 시점에 휴식하기 (2개 세션마다)
- ✅ 1:1 도움을 제공할 조교 배치하기

**워크숍 종료 후**:
- ✅ 작동하는 노트북과 해답 전체 공유하기
- ✅ 추가 자료 링크 제공하기
- ✅ 개선을 위한 피드백 설문 만들기
- ✅ 후속 질문을 위한 오피스 아워 제공하기

### 학습자용

**학습 효과 극대화하기**:
- ✅ 워크숍 시작 전에 설정 완료하기
- ✅ 모든 코드 셀 직접 실행하기 (읽기만 하지 마세요)
- ✅ 매개변수와 프롬프트 실험하기
- ✅ 유용한 정보와 주의 사항 메모하기
- ✅ 막히면 질문하기 (다른 사람도 같은 질문이 있을 가능성이 높습니다)

**피해야 할 일반적인 실수**:
- ❌ 셀 실행 순서 건너뛰기 (순서대로 실행하세요)
- ❌ 오류 메시지를 꼼꼼히 읽지 않기
- ❌ 이해하지 않고 서두르기
- ❌ Markdown 설명 무시하기
- ❌ 수정한 노트북 저장하지 않기

**디버깅 팁**:
1. **서비스가 실행되지 않음**: 확인 `foundry server status`
2. **가져오기 오류**: 가상 환경이 활성화되어 있는지 확인하세요
3. **모델을 찾을 수 없음**: 실행 `foundry model list` 로드된 모델을 나열하려면
4. **성능이 느림**: RAM 사용량을 확인하고 다른 애플리케이션을 닫으세요
5. **예상치 못한 결과**: 커널을 다시 시작하고 처음부터 모든 셀을 실행하세요

---

## 🔗 추가 자료

### 워크숍 자료

- **[워크숍 기본 안내서](../Readme.md)** - 개요, 학습 목표, 진로 성과
- **[Python 샘플](../../../../Workshop/samples)** - 각 세션에 해당하는 Python 스크립트
- **[세션 안내서](../../../../Workshop)** - 자세한 Markdown 안내서 (Session01-06)
- **[스크립트](../../../../Workshop/scripts)** - 검증 및 테스트 유틸리티
- **[문제 해결](./TROUBLESHOOTING.md)** - 일반적인 문제와 해결 방법
- **[빠른 시작](./quickstart.md)** - 빠르게 시작하는 안내서

### 문서

- **[Foundry Local 문서](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)** - Microsoft 공식 문서
- **[OpenAI Python SDK](https://github.com/openai/openai-python)** - OpenAI SDK 참조 문서
- **[Sentence Transformers](https://www.sbert.net/)** - 임베딩 모델 문서
- **[RAGAS Framework](https://docs.ragas.io/)** - RAG 평가 지표

### 커뮤니티

- **[GitHub Discussions](https://github.com/microsoft/edgeai-for-beginners/discussions)** - 질문하고 프로젝트 공유하기
- **[Azure AI Foundry Discord](https://discord.com/invite/ByRwuEEgH4)** - 실시간 커뮤니티 지원
- **[Stack Overflow](https://stackoverflow.com/questions/tagged/foundry-local)** - 기술 Q&A

---

## 🎯 권장 학습 경로

### 초급 트랙 (여기서 시작)

1. **세션 01** - 채팅 시작하기
2. **세션 02** - RAG 파이프라인
3. **세션 03** - 모델 벤치마크

**소요 시간**: ~2시간 | <strong>중점</strong>: 기본 패턴

---

### 중급 트랙

1. 초급 트랙 완료
2. **세션 02** - RAG 평가
3. **세션 04** - 모델 비교

**소요 시간**: ~4시간 | <strong>중점</strong>: 품질과 최적화

---

### 고급 트랙 (전체 워크숍)

1. 중급 트랙 완료
2. **세션 05** - 멀티 에이전트 오케스트레이터
3. **세션 06** - 모델 라우터
4. **세션 06** - 다단계 파이프라인

**소요 시간**: ~6시간 | <strong>중점</strong>: 프로덕션 패턴

---

### 맞춤 프로젝트 트랙

1. 초급 트랙 완료 (세션 01-03)
2. 목표에 따라 고급 세션 하나를 선택하세요:
   - **RAG 앱 구축?** → 세션 02 평가
   - **성능 최적화?** → 세션 04 비교
   - **복잡한 워크플로?** → 세션 05 오케스트레이터
   - **확장 가능한 아키텍처?** → 세션 06 라우터 + 파이프라인

**소요 시간**: ~3시간 | <strong>중점</strong>: 프로젝트별 기술

---

## 📊 성공 지표

다음 마일스톤으로 진행 상황을 추적하세요:

- [ ] **설정 완료** - Foundry Local 실행 중, 모든 종속 항목 설치 완료
- [ ] **첫 채팅** - 세션 01 완료, 스트리밍 채팅 작동
- [ ] **RAG 구축** - 세션 02 완료, 문서 질의응답 시스템 작동
- [ ] **모델 벤치마크 완료** - 세션 03 완료, 성능 데이터 수집
- [ ] **트레이드오프 분석 완료** - 세션 04 완료, 모델 선택 기준 문서화
- [ ] **에이전트 오케스트레이션 완료** - 세션 05 완료, 멀티 에이전트 시스템 작동
- [ ] **라우팅 구현 완료** - 세션 06 완료, 지능형 모델 선택 기능 작동
- [ ] **맞춤 프로젝트** - 워크숍 패턴을 자신의 사용 사례에 적용

---

## 🤝 기여하기

문제를 발견했거나 제안 사항이 있으신가요? 기여를 환영합니다!

- **문제 보고**: [GitHub Issues](https://github.com/microsoft/edgeai-for-beginners/issues)
- **개선 제안**: [GitHub Discussions](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **PR 제출**: 다음 지침을 따르세요 [기여 가이드라인](../../AGENTS.md)

---

## 📄 라이선스

이 워크숍은 다음 프로젝트의 일부입니다: [EdgeAI for Beginners](https://github.com/microsoft/edgeai-for-beginners) 저장소이며 다음 라이선스가 적용됩니다: [MIT License](../../../../LICENSE).

---

**프로덕션 환경에 적합한 Edge AI 애플리케이션을 구축할 준비가 되셨나요??**  
**다음으로 시작하세요 [세션 01: 채팅 시작하기](./session01_chat_bootstrap.ipynb) →**

---

*마지막 업데이트: 2025년 10월 8일 | 워크숍 버전: 2.0*

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->