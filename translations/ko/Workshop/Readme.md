# 초보자를 위한 EdgeAI - 워크숍

> **프로덕션용 Edge AI 애플리케이션 구축을 위한 실습 학습 경로**
>
> 첫 채팅 완성부터 다중 에이전트 오케스트레이션까지, 6개의 단계별 세션을 통해 Microsoft Foundry Local을 사용한 로컬 AI 배포를 익혀 보세요.

---

## 🎯 소개

에 오신 것을 환영합니다. **초보자를 위한 EdgeAI 워크숍** — 로컬 하드웨어에서 완전히 실행되는 지능형 애플리케이션을 구축하기 위한 실용적인 실습 안내서입니다. 이 워크숍에서는 Microsoft Foundry Local과 소형 언어 모델을 사용해 난이도가 점차 높아지는 연습을 진행하며, 이론적인 Edge AI 개념을 실제 역량으로 발전시킵니다 (SLM).

### 왜 이 워크숍인가요?

**Edge AI 혁명이 시작됐습니다**

전 세계 조직이 클라우드 의존형 AI에서 엣지 컴퓨팅으로 전환하는 데는 세 가지 중요한 이유가 있습니다.

1. **개인정보 보호 및 규정 준수** - 클라우드로 전송하지 않고 민감한 데이터를 로컬에서 처리 (HIPAA, GDPR, 금융 규정)
2. <strong>성능</strong> - 네트워크 지연 제거 (로컬은 50~500ms, 클라우드 왕복은 500~2000ms)
3. **비용 관리** - 토큰별 API 비용을 없애고 클라우드 비용 없이 확장

**하지만 Edge AI는 다릅니다**

온프레미스에서 AI를 실행하려면 새로운 기술이 필요합니다.
- 리소스 제약에 맞는 모델 선택 및 최적화
- 로컬 서비스 관리 및 하드웨어 가속
- 소형 모델을 위한 프롬프트 엔지니어링
- 엣지 디바이스를 위한 프로덕션 배포 패턴

**이 워크숍에서 이러한 기술을 익힙니다**

집중적인 6개 세션을 거치며 기본적인 로컬 채팅 샘플부터 모델 비교, 검색, 다중 에이전트 패턴까지 익히게 됩니다. 환경과 사용 가능한 시간에 따라 선택형 연습을 진행하세요.

---

## 📚 학습 목표

이 워크숍을 마치면 다음을 수행할 수 있습니다.

### 핵심 역량
1. **로컬 AI 서비스 배포 및 관리**
   - Microsoft Foundry Local 설치 및 구성
   - 엣지 배포에 적합한 모델 선택
   - 모델 수명 주기 관리 (다운로드, 로드, 캐시)
   - 리소스 사용량 모니터링 및 성능 최적화

2. **AI 기반 애플리케이션 구축**
   - OpenAI 호환 채팅 완성 기능을 로컬에서 구현
   - 소형 언어 모델을 위한 효과적인 프롬프트 설계
   - 더 나은 UX를 위한 스트리밍 응답 처리
   - 기존 애플리케이션에 로컬 모델 통합

3. **RAG (검색 증강 생성) 시스템 구축**
   - 임베딩을 사용한 의미 기반 검색 구축
   - 도메인별 지식으로 LLM 응답에 근거 제공
   - 업계 표준 지표로 RAG 품질 평가
   - 프로토타입에서 프로덕션으로 확장

4. **모델 성능 최적화**
   - 사용 사례에 맞는 여러 모델 벤치마킹
   - 지연 시간, 처리량 및 첫 토큰 생성 시간 측정
   - 속도를 기준으로 최적의 모델 선택/품질 간 절충
   - 실제 시나리오에서 SLM과 LLM의 절충점 비교

5. **다중 에이전트 시스템 오케스트레이션**
   - 작업별 전문 에이전트 설계
   - 에이전트 메모리 및 컨텍스트 관리 구현
   - 복잡한 워크플로에서 에이전트 조정
   - 여러 모델에 요청을 지능적으로 라우팅

6. **프로덕션용 솔루션 배포**
   - 오류 처리 및 재시도 로직 구현
   - 토큰 사용량 및 시스템 리소스 모니터링
   - 모델을 도구로 사용하는 패턴으로 확장 가능한 아키텍처 구축
   - 엣지에서 하이브리드로의 마이그레이션 경로 계획 (엣지 + 클라우드)

---

## 🎓 학습 성과

### 만들게 될 것

이 워크숍을 마치면 다음을 만들게 됩니다.

| 세션 | 결과물 | 시연하는 기술 |
|---------|-------------|---------------------|
| **1** | 스트리밍 기능을 갖춘 채팅 애플리케이션 | 서비스 설정, 기본 완성 기능, 스트리밍 UX |
| **2** | 평가 기능이 포함된 RAG 시스템 | 임베딩, 의미 기반 검색, 품질 지표 |
| **3** | 다중 모델 벤치마크 도구 모음 | 성능 측정, 모델 비교 |
| **4** | SLM과 LLM 비교 도구 | 절충점 분석, 최적화 전략 |
| **5** | 다중 에이전트 오케스트레이터 | 에이전트 설계, 메모리 관리, 조정 |
| **6** | 지능형 라우팅 시스템 | 의도 감지, 모델 선택, 확장성 |

### 역량 매트릭스

| 기술 수준 | 세션 1~2 | 세션 3~4 | 세션 5~6 |
|-------------|-------------|-------------|-------------|
| <strong>초급</strong> | ✅ 설정 및 기본 사항 | ⚠️ 도전적 | ❌ 너무 고급 |
| <strong>중급</strong> | ✅ 빠른 복습 | ✅ 핵심 학습 | ⚠️ 추가 도전 과제 |
| <strong>고급</strong> | ✅ 수월하게 진행 | ✅ 다듬기 | ✅ 프로덕션 패턴 |

### 경력에 도움이 되는 기술

**이 워크숍을 마치면 다음을 수행할 준비가 됩니다:**

✅ **개인정보 보호를 우선하는 애플리케이션 구축**
- PHI를 처리하는 의료 애플리케이션/PII를 로컬에서 처리
- 규정 준수 요건이 있는 금융 서비스
- 데이터 주권이 필요한 정부 시스템

✅ **엣지 환경에 맞게 최적화**
- 리소스가 제한된 IoT 디바이스
- 오프라인 우선 모바일 애플리케이션
- 지연 시간이 짧은 실시간 시스템

✅ **지능형 아키텍처 설계**
- 복잡한 워크플로를 위한 다중 에이전트 시스템
- 하이브리드 엣지-클라우드 배포
- 비용 최적화 AI 인프라

✅ **Edge AI 이니셔티브 주도**
- 프로젝트의 Edge AI 실현 가능성 평가
- 적합한 모델 및 프레임워크 선택
- 확장 가능한 로컬 AI 솔루션 설계

---

## 🗺️ 워크숍 구성

### 세션 개요 (세션 6개 × 30분 = 3시간)

| 세션 | 주제 | 중점 내용 | 소요 시간 |
|---------|-------|-------|----------|
| **1** | Foundry Local 시작하기 | 설치, 검증, 첫 완성 기능 | 30분 |
| **2** | RAG로 AI 솔루션 구축 | 프롬프트 엔지니어링, 임베딩, 평가 | 30분 |
| **3** | 오픈 소스 모델 | 모델 탐색, 벤치마킹, 선택 | 30분 |
| **4** | 최신 모델 | SLM과 LLM, 최적화, 프레임워크 | 30분 |
| **5** | AI 기반 에이전트 | 에이전트 설계, 오케스트레이션, 메모리 | 30분 |
| **6** | 도구로서의 모델 | 라우팅, 체이닝, 확장 전략 | 30분 |

---

## 🚀 빠른 시작

### 사전 요구 사항

**시스템 요구 사항:**
- **운영 체제**: Windows 10/11, macOS 11+ 또는 Linux (Ubuntu 20.04+)
- **RAM**: 최소 8GB, 16GB 이상 권장
- **저장 공간**: 모델용 여유 공간 10GB 이상
- **CPU**: AVX2를 지원하는 최신 프로세서
- **GPU** (선택 사항): 가속을 위한 CUDA 호환 장치 또는 Qualcomm NPU

**소프트웨어 요구 사항:**
- **Python 3.11+** ([다운로드](https://www.python.org/downloads/))
- **Microsoft Foundry Local** ([설치 안내서](#1-install-foundry-local))
- **Git** ([다운로드](https://git-scm.com/downloads))
- **Visual Studio Code** (권장) ([다운로드](https://code.visualstudio.com/))

### 3단계로 설정

#### 1. Foundry Local 설치

**Windows:**
```powershell
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**설치 확인:**
```bash
foundry --version
foundry server status
```

**이 예제를 위해 명시적인 포트로 Foundry Local 시작**

```bash
# Choose a port for this example; Foundry Local may otherwise use a dynamic port.
foundry server start --port 58123

# Or use a different port
foundry server start --port 58000
```

**작동 여부 확인:**
```bash
# Check service status
foundry server status

# Test the endpoint
curl http://127.0.0.1:58123/v1/models
```
**사용 가능한 모델 찾기**
Foundry Local 인스턴스에서 사용할 수 있는 모델을 확인하려면 모델 엔드포인트를 조회하면 됩니다.

```bash
# cmd/bash/powershell
foundry model list
```

웹 엔드포인트 사용 

```bash
# Windows PowerShell
powershell -Command "Invoke-RestMethod -Uri 'http://127.0.0.1:58123/v1/models' -Method Get"

# Or using curl (if available)
curl http://127.0.0.1:58123/v1/models
```

#### 2. 리포지토리 복제 및 종속성 설치

```bash
# Clone repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners/Workshop

# Create virtual environment
python -m venv .venv

# Activate virtual environment
# Windows:
.\.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

#### 3. 첫 샘플 실행

```bash
# Start Foundry Local and load a model
foundry run phi-4-mini

# Run the chat bootstrap sample
cd samples
python -m session01.chat_bootstrap "What is edge AI?"
```

**✅ 성공!** Edge AI에 관한 스트리밍 응답이 표시되어야 합니다.

---

## 📦 워크숍 자료

### Python 샘플

각 개념을 익힐 수 있도록 단계별 실습 예제를 제공합니다.

| 세션 | 샘플 | 설명 | 실행 시간 |
|---------|--------|-------------|----------|
| 1 | [`chat_bootstrap.py`](../../../Workshop/samples/session01/chat_bootstrap.py) | 기본 및 스트리밍 채팅 | ~30초 |
| 2 | [`rag_pipeline.py`](../../../Workshop/samples/session02/rag_pipeline.py) | 임베딩을 사용하는 RAG | ~45초 |
| 2 | [`rag_eval_ragas.py`](../../../Workshop/samples/session02/rag_eval_ragas.py) | RAG 품질 평가 | ~60초 |
| 3 | [`benchmark_oss_models.py`](../../../Workshop/samples/session03/benchmark_oss_models.py) | 다중 모델 벤치마킹 | ~2~3분 |
| 4 | [`model_compare.py`](../../../Workshop/samples/session04/model_compare.py) | SLM과 LLM 비교 | ~45초 |
| 5 | [`agents_orchestrator.py`](../../../Workshop/samples/session05/agents_orchestrator.py) | 다중 에이전트 시스템 | ~60초 |
| 6 | [`models_router.py`](../../../Workshop/samples/session06/models_router.py) | 의도 기반 라우팅 | ~45초 |
| 6 | [`models_pipeline.py`](../../../Workshop/samples/session06/models_pipeline.py) | 다단계 파이프라인 | ~60초 |

### Jupyter 노트북

설명과 시각화를 통해 대화형으로 탐색합니다.

| 세션 | 노트북 | 설명 | 난이도 |
|---------|----------|-------------|------------|
| 1 | [`session01_chat_bootstrap.ipynb`](./notebooks/session01_chat_bootstrap.ipynb) | 채팅 기본 사항 및 스트리밍 | ⭐ 초급 |
| 2 | [`session02_rag_pipeline.ipynb`](./notebooks/session02_rag_pipeline.ipynb) | RAG 시스템 구축 | ⭐⭐ 중급 |
| 2 | [`session02_rag_eval_ragas.ipynb`](./notebooks/session02_rag_eval_ragas.ipynb) | RAG 품질 평가 | ⭐⭐ 중급 |
| 3 | [`session03_benchmark_oss_models.ipynb`](./notebooks/session03_benchmark_oss_models.ipynb) | 모델 벤치마킹 | ⭐⭐ 중급 |
| 4 | [`session04_model_compare.ipynb`](./notebooks/session04_model_compare.ipynb) | 모델 비교 | ⭐⭐ 중급 |
| 5 | [`session05_agents_orchestrator.ipynb`](./notebooks/session05_agents_orchestrator.ipynb) | 에이전트 오케스트레이션 | ⭐⭐⭐ 고급 |
| 6 | [`session06_models_router.ipynb`](./notebooks/session06_models_router.ipynb) | 의도 라우팅 | ⭐⭐⭐ 고급 |
| 6 | [`session06_models_pipeline.ipynb`](./notebooks/session06_models_pipeline.ipynb) | 파이프라인 오케스트레이션 | ⭐⭐⭐ 고급 |

### 문서

종합 가이드 및 참고 자료:

| 문서 | 설명 | 사용 시점 |
|----------|-------------|----------|
| [QUICK_START.md](./QUICK_START.md) | 빠른 설정 안내서 | 처음부터 시작할 때 |
| [QUICK_REFERENCE.md](./QUICK_REFERENCE.md) | 명령 및 API 요약표 | 빠른 답변이 필요할 때 |
| [FOUNDRY_SDK_QUICKREF.md](./FOUNDRY_SDK_QUICKREF.md) | SDK 패턴 및 예제 | 코드를 작성할 때 |
| [ENV_CONFIGURATION.md](./ENV_CONFIGURATION.md) | 환경 변수 안내서 | 샘플을 구성할 때 |
| [notebooks/TROUBLESHOOTING.md](./notebooks/TROUBLESHOOTING.md) | 일반적인 문제 및 해결 방법 | 문제 디버깅 |

---

## 🎓 학습 경로 권장 사항

### 초보자용 (3~4시간)
1. ✅ 세션 1: 시작하기 (설정 및 기본 채팅에 집중)
2. ✅ 세션 2: RAG 기본 사항 (처음에는 평가를 건너뛰기)
3. ✅ 세션 3: 간단한 벤치마킹 (모델 2개만 사용)
4. ⏭️ 지금은 세션 4~6 건너뛰기
5. 🔄 첫 애플리케이션을 만든 후 세션 4~6으로 돌아오기

### 중급 개발자용 (3시간)
1. ⚡ 세션 1: 빠른 설정 검증
2. ✅ 세션 2: 평가를 포함한 전체 RAG 파이프라인
3. ✅ 세션 3: 전체 벤치마킹 도구 모음
4. ✅ 세션 4: 모델 최적화
5. ✅ 세션 5~6: 아키텍처 패턴에 집중

### 고급 실무자용 (2~3시간)
1. ⚡ 세션 1~3: 빠르게 복습하고 검증
2. ✅ 세션 4: 최적화 심층 탐구
3. ✅ 세션 5: 다중 에이전트 아키텍처
4. ✅ 세션 6: 프로덕션 패턴 및 확장
5. 🚀 확장: 사용자 지정 라우팅 로직 및 하이브리드 배포 구축

---

## 워크숍 세션 팩 (집중형 30분 실습)

압축된 6세션 워크숍 형식을 따르는 경우, 이 전용 가이드를 사용하세요 (각 가이드는 위의 광범위한 모듈 문서에 대응하며 이를 보완합니다):

| 워크숍 세션 | 가이드 | 핵심 중점 |
|------------------|-------|------------|
| 1 | [Session01-GettingStartedFoundryLocal](./Session01-GettingStartedFoundryLocal.md) | 설치, 검증, phi 및 GPT-OSS-20B 실행, 가속 |
| 2 | [Session02-BuildAISolutionsRAG](./Session02-BuildAISolutionsRAG.md) | 프롬프트 엔지니어링, RAG 패턴, CSV 및 문서 기반 근거 제공, 마이그레이션 |
| 3 | [Session03-OpenSourceModels](./Session03-OpenSourceModels.md) | Hugging Face 통합, 벤치마킹, 모델 선택 |
| 4 | [Session04-CuttingEdgeModels](./Session04-CuttingEdgeModels.md) | SLM과 LLM, WebGPU, Chainlit RAG, ONNX 가속 |
| 5 | [Session05-AIPoweredAgents](./Session05-AIPoweredAgents.md) | 에이전트 역할, 메모리, 도구, 오케스트레이션 |
| 6 | [Session06-ModelsAsTools](./Session06-ModelsAsTools.md) | 라우팅, 체이닝, Azure로의 확장 경로 |

각 세션 파일에는 개요, 학습 목표, 30분 데모 진행 흐름, 시작 프로젝트, 검증 체크리스트, 문제 해결 방법, 공식 Foundry Local Python SDK 참조가 포함됩니다.

### 예제 스크립트

워크숍 종속성 설치 (Windows):

```powershell
cd Workshop
py -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
```

macOS / Linux:

```bash
cd Workshop
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

macOS와 다른 (Windows) 컴퓨터 또는 VM에서 Foundry Local 서비스를 실행하는 경우 엔드포인트를 내보냅니다:

```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

| 세션 | 스크립트(들) | 설명 |
|---------|-----------|-------------|
| 1 | `samples/session01/chat_bootstrap.py` | 서비스 부트스트랩 및 스트리밍 채팅 |
| 2 | `samples/session02/rag_pipeline.py` | 최소 RAG (인메모리 임베딩) |
|   | `samples/session02/rag_eval_ragas.py` | ragas 메트릭을 사용한 RAG 평가 |
| 3 | `samples/session03/benchmark_oss_models.py` | 다중 모델 지연 시간 및 처리량 벤치마킹 |
| 4 | `samples/session04/model_compare.py` | SLM과 LLM 비교 (지연 시간 및 샘플 출력) |
| 5 | `samples/session05/agents_orchestrator.py` | 두 에이전트의 리서치 → 편집 파이프라인 |
| 6 | `samples/session06/models_router.py` | 의도 기반 라우팅 데모 |
|   | `samples/session06/models_pipeline.py` | 다단계 계획/실행/개선 체인 |

### 환경 변수 (모든 예제에 공통)

| 변수 | 용도 | 예시 |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | 기본 예제에서 사용할 기본 단일 모델 별칭 | `qwen3-0.6b` |
| `SLM_ALIAS` / `LLM_ALIAS` | 비교를 위한 명시적 SLM 및 대형 모델 | `qwen3-0.6b` / `qwen2.5-7b` |
| `BENCH_MODELS` | 벤치마크할 별칭의 쉼표 구분 목록 | `qwen2.5-0.5b,mistral-7b-v0.2` |
| `BENCH_ROUNDS` | 모델별 벤치마크 반복 횟수 | `3` |
| `BENCH_PROMPT` | 벤치마킹에 사용할 프롬프트 | `Explain retrieval augmented generation briefly.` |
| `EMBED_MODEL` | Sentence-transformers 임베딩 모델 | `sentence-transformers/all-MiniLM-L6-v2` |
| `RAG_QUESTION` | RAG 파이프라인의 테스트 쿼리 재정의 | `Why use RAG with local inference?` |
| `AGENT_QUESTION` | 에이전트 파이프라인 쿼리 재정의 | `Explain why edge AI matters for compliance.` |
| `AGENT_MODEL_PRIMARY` | 리서치 에이전트의 모델 별칭 | `qwen3-0.6b` |
| `AGENT_MODEL_EDITOR` | 편집자 에이전트의 모델 별칭 (서로 다를 수 있음) | `gpt-oss-20b` |
| `SHOW_USAGE` | 다음 변수가 설정되면 `1`, 완료별 토큰 사용량을 출력합니다 | `1` |
| `RETRY_ON_FAIL` | 다음 변수가 설정되면 `1`, 일시적인 채팅 오류가 발생할 경우 한 번 재시도합니다 | `1` |
| `RETRY_BACKOFF` | 재시도 전 대기 시간(초) | `1.0` |

변수가 설정되지 않으면 스크립트는 적절한 기본값으로 대체합니다. 단일 모델 데모에서는 일반적으로 다음 항목만 있으면 됩니다 `FOUNDRY_LOCAL_ALIAS`.

### 유틸리티 모듈

이제 모든 예제에서 다음 도우미를 함께 사용합니다 `samples/workshop_utils.py` 다음 기능 제공:

* 캐시된 `FoundryLocalManager` 및 OpenAI 클라이언트 생성
* `chat_once()` 선택적 재시도 및 사용량 출력 기능이 있는 도우미
* 간단한 토큰 사용량 보고 (다음을 통해 활성화 `SHOW_USAGE=1`)

이를 통해 중복을 줄이고 효율적인 로컬 모델 오케스트레이션의 모범 사례를 보여 줍니다.

## 선택적 개선 사항 (세션 전반)

| 주제 | 개선 사항 | 세션 | 환경 변수 / 전환 |
|-------|-------------|----------|--------------|
| 결정성 | 고정된 temperature 및 안정적인 프롬프트 세트 | 1–6 | 설정 `temperature=0`, `top_p=1` |
| 토큰 사용량 가시성 | 일관된 비용/효율성 교육 | 1–6 | `SHOW_USAGE=1` |
| 첫 토큰 스트리밍 | 체감 지연 시간 메트릭 | 1,3,4,6 | `BENCH_STREAM=1` (벤치마크) |
| 재시도 복원력 | 일시적인 콜드 스타트 처리 | 전체 | `RETRY_ON_FAIL=1` + `RETRY_BACKOFF` |
| 다중 모델 에이전트 | 역할별 이기종 전문화 | 5 | `AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR` |
| 적응형 라우팅 | 의도 및 비용 휴리스틱 | 6 | 에스컬레이션 로직으로 라우터 확장 |
| 벡터 메모리 | 장기적인 의미 기반 회상 | 2,5,6 | FAISS 통합/Chroma 임베딩 인덱스 |
| 추적 내보내기 | 감사 및 평가 | 2,5,6 | 단계별 JSON 라인 추가 |
| 품질 평가 기준 | 정성적 추적 | 3–6 | 보조 점수 프롬프트 |
| 스모크 테스트 | 워크숍 전 빠른 검증 | 전체 | `python Workshop/tests/smoke.py` |

### 결정성 빠른 시작

```powershell
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
python Workshop\tests\smoke.py
```

동일한 입력을 반복하면 토큰 수가 안정적으로 유지되는지 확인합니다.

### RAG 평가 (세션 2)

다음을 사용해 `rag_eval_ragas.py` 작은 합성 데이터 세트에서 답변 관련성, 충실도, 컨텍스트 정밀도를 계산합니다:

```powershell
cd Workshop/samples
python -m session02.rag_eval_ragas
```

더 큰 질문, 컨텍스트, 정답이 포함된 JSONL을 제공한 다음 Hugging Face로 변환하여 확장할 수 있습니다 `Dataset`.

## CLI 명령 정확성 부록

이 워크숍에서는 현재 문서화된 안정적인 Foundry Local CLI 명령만 사용합니다. / 안정적인 Foundry Local CLI 명령만 사용합니다.

### 참조된 안정 명령

| 범주 | 명령 | 용도 |
|----------|---------|---------|
| 핵심 | `foundry --version` | 설치된 버전 표시 |
| 서비스 | `foundry server start` | 로컬 서비스 시작 (자동으로 시작되지 않은 경우) |
| 서비스 | `foundry server status` | 서비스 상태 표시 |
| 모델 | `foundry model list` | 카탈로그 목록 표시 / 사용 가능한 모델 |
| 모델 | `foundry model download <alias>` | 모델 가중치를 캐시에 다운로드 |
| 모델 | `foundry run <alias>` | 모델 실행. 필요한 경우 CLI가 모델을 다운로드합니다 |
| 모델 | `foundry model unload <alias>` | 메모리에서 모델 언로드 |
| 모델 | `foundry complete <model> "<prompt>"` | 일회성 프롬프트 전송 |
| 서비스 | `foundry server stop` | Foundry Local 서버 중지 |
| 캐시 | `foundry cache remove <alias>` | 캐시된 모델 제거 |
| 캐시 | `foundry cache list` | 캐시된 모델 목록 표시 (다운로드된) 모델 |

### 일회성 프롬프트 패턴

더 이상 사용되지 않는 `model chat` 하위 명령 대신 다음을 사용합니다:

```powershell
foundry complete <alias> "Your question here"
```

이 명령은 단일 프롬프트 응답 주기를 실행한 다음 종료합니다./응답 주기를 실행한 다음 종료합니다.

### 제거된 / 사용하지 말아야 할 패턴

| 더 이상 사용되지 않음 / 문서화되지 않음 | 대체 방법 / 안내 |
|---------------------------|------------------------|
| `foundry model chat <model> "..."` | `foundry complete <model> "..."` |
| `foundry model list --running` | 일반적인 `foundry model list` |
| `foundry model list --cached` | 다음 사용 `foundry cache list` |
| `foundry model stats <model>` | 벤치마크 Python 스크립트 및 OS 도구 사용 (작업 관리자 / `nvidia-smi`) |
| `foundry model benchmark ...` | `samples/session03/benchmark_oss_models.py` |

### 벤치마킹 및 원격 분석

- 지연 시간, p95, 토큰/초: `samples/session03/benchmark_oss_models.py`
- 첫 토큰 지연 시간 (스트리밍): 다음을 설정합니다 `BENCH_STREAM=1`
- 리소스 사용량: OS 모니터 (작업 관리자, Activity Monitor, `nvidia-smi`).

새 CLI 원격 분석 명령이 업스트림에서 안정화되면 세션 마크다운을 최소한으로 수정하여 추가할 수 있습니다.

### 자동 린트 검사

자동 린터는 마크다운 파일의 펜스 코드 블록에 더 이상 사용되지 않는 CLI 패턴이 다시 들어가는 것을 방지합니다:

스크립트: `Workshop/scripts/lint_markdown_cli.py`

코드 펜스 안에서는 더 이상 사용되지 않는 패턴이 차단됩니다.

권장 대체 방법:
| 더 이상 사용되지 않음 | 대체 방법 |
|------------|-------------|
| `foundry model chat <a> "..."` | `foundry complete <a> "..."` |
| `model list --running` | `model list` |
| `model list --cached` | `cache list` |
| `model stats` | 벤치마크 스크립트 및 시스템 도구 |
| `model benchmark` | `samples/session03/benchmark_oss_models.py` |
| `model list --available` | `model list` |

로컬에서 실행:
```powershell
python Workshop\scripts\lint_markdown_cli.py --verbose
```

GitHub Action: `.github/workflows/markdown-cli-lint.yml` 모든 푸시 및 PR에서 실행됩니다.

선택적 pre-commit 후크:
```bash
echo "python Workshop/scripts/lint_markdown_cli.py" > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```

## CLI → SDK 빠른 마이그레이션 표

| 작업 | CLI 한 줄 명령 | SDK (Python) 동등한 방법 | 참고 |
|------|---------------|-------------------------|-------|
| 모델을 한 번 실행 (프롬프트) | `foundry complete qwen3-0.6b "Hello"` | 다음으로 초기화 `FoundryLocalManager` 사용 `Configuration`, 다음을 사용 `manager.catalog.get_model("qwen3-0.6b")`, 다운로드/모델을 로드하고 호출한 다음 `manager.start_web_service()`를 사용 `manager.urls[0] + "/v1"` | SDK 2.5.0 싱글턴 및 선택적 웹 서비스 패턴 |
| 다운로드 (캐시) 모델 | `foundry model download qwen2.5-0.5b` | `model = manager.catalog.get_model("qwen2.5-0.5b"); model.download()` | SDK 카탈로그에서 모델 확인 |
| 카탈로그 목록 표시 | `foundry model list` | `# use manager for each alias or maintain known list` | CLI는 항목을 모아서 표시하고, SDK는 현재 별칭별로 인스턴스를 생성합니다 |
| 캐시된 모델 목록 표시 | `foundry cache list` | Foundry Local CLI를 사용하여 다운로드한 모델 검사 | SDK 2.5.0은 카탈로그를 통해 모델을 관리합니다 |
| 엔드포인트 URL 가져오기 | (암시적) | `manager.urls[0] + "/v1"` | 선택적 웹 서비스를 구성해야 합니다 |
| 모델 워밍업 | `foundry run <alias>` 그런 다음 첫 번째 프롬프트 | `chat_once(alias, messages=[...])` (유틸리티) | 유틸리티가 초기 콜드 지연 시간 워밍업을 처리합니다 |
| 지연 시간 측정 | `python -m session03.benchmark_oss_models` | `import benchmark_oss_models` (또는 새 내보내기 스크립트) | 일관된 메트릭을 위해 스크립트를 사용하는 것이 좋습니다 |
| 중지 / 모델 언로드 | `foundry model unload <alias>` | (노출되지 않음 – 서비스 프로세스 재시작 / 프로세스) | 일반적으로 워크숍 흐름에서는 필요하지 않습니다 |
| 토큰 사용량 가져오기 | (출력 보기) | `resp.usage.total_tokens` | 백엔드가 usage 객체를 반환하면 제공됩니다 |

## 벤치마크 마크다운 내보내기

스크립트를 사용해 `Workshop/scripts/export_benchmark_markdown.py` 새 벤치마크를 실행하고 (와 동일한 로직으로 `samples/session03/benchmark_oss_models.py`) GitHub에서 보기 편한 마크다운 표와 원시 JSON을 출력합니다.

### 예시

```powershell
python Workshop\scripts\export_benchmark_markdown.py --models "qwen2.5-0.5b,mistral-7b-v0.2" --prompt "Explain retrieval augmented generation briefly." --rounds 3 --output benchmark_report.md
```

생성된 파일:
| 파일 | 내용 |
|------|----------|
| `benchmark_report.md` | 마크다운 표 및 해석 힌트 |
| `benchmark_report.json` | 원시 메트릭 배열 (차이 비교용 / 추세 추적) |

환경에서 다음을 설정하면 `BENCH_STREAM=1` 지원되는 경우 첫 토큰 지연 시간을 포함합니다.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->