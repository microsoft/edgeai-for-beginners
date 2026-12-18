# 변경 로그

EdgeAI for Beginners의 주목할 만한 모든 변경 사항을 여기에 문서화합니다. 이 프로젝트는 날짜 기반 항목과 Keep a Changelog 스타일을 사용합니다 (추가됨, 변경됨, 수정됨, 제거됨, 문서, 이동됨).

## 2026-12-13

### 변경됨
- 날짜가 지정된 Azure 클라우드 예제를 `2024-08-01-preview` 엔드포인트에서 정식 출시된 Microsoft Foundry Models v1 API로 마이그레이션했습니다. `/openai/v1/`.
- 과정 요구 사항과 설치 예제 전체에서 Python OpenAI SDK 최소 버전을 3.68.0으로 업데이트했습니다.
- Foundry Local은 정식 출시 제품이지만 현재 Python SDK 패키지는 PyPI에서 여전히 알파 단계이고 CLI는 여전히 프리뷰 단계임을 문서화했습니다. 정식 출시된 Python SDK 버전이 확인되지 않았으므로 과정에서는 최신 Python 패키지 버전 고정을 유지합니다.
- 과정의 최소 Python 버전인 3.11을 지원하는 최신 릴리스로 Workshop 종속성 버전을 업데이트했습니다. datasets 5.2.0, NumPy 2.4.6, pandas 3.1.2, scikit-learn 1.9.1, Rich 15.0.0입니다. NumPy 2.5와 scikit-learn 1.10에는 Python 3.12가 필요합니다.
- Module08 `requests` 버전을 2.34.2로 업데이트했습니다.
- Workshop 세션 2의 RAGAS 샘플과 노트북에서 더 이상 사용되지 않는 `ragas.metrics` 인스턴스와 `evaluate()` 호출을 `ragas.metrics.collections` 로 마이그레이션했습니다. `llm_factory`.
- Module08 샘플 10의 LangChain 및 Semantic Kernel 예제를 LangChain 1.x `create_agent` 와 Semantic Kernel의 `async_client` 및 키워드 `kernel.invoke` 인수로 업데이트하고, 이에 맞춰 최소 요구 버전을 높였습니다.

### 제거됨
- 더 이상 사용되지 않는 `asyncio` PyPI 백포트를 Module08 샘플 09와 10에서 제거했습니다. `asyncio` 는 Python에 포함되어 있습니다.
- 사용되지 않는 `langchain-community` 종속성을 Module08 샘플 10에서 제거했습니다.

## 2026-12-12

### 변경됨
- Foundry Local CLI 예제를 최신 `foundry run`, `foundry server`, 모델/캐시 명령을 사용하도록 업데이트했습니다.
- Foundry Local이 동적 포트를 할당하며 샘플에서는 표시된 엔드포인트를 사용해야 한다고 명확히 설명했습니다. `foundry server status`.
- 지원되지 않는 과정 전체 소요 시간 및 Phi Silica 성능 관련 주장을 제거했습니다.
- 사용 가능한 모델 가중치와 라이선스 조건을 구분하도록 Gemma 및 Qwen 지침을 업데이트하고 최신 모델 카드를 참조하도록 했습니다.

### 수정됨
- Workshop 검증 스크립트의 가져오기 일치 및 Python 구문 오류를 수정했습니다.
- Workshop 스모크 테스트 실행기가 샘플을 모듈로 호출하고 최신 Foundry Local 상태 명령을 사용하도록 업데이트했습니다.
- Markdown CLI 린터가 지원되는 `foundry model info`, `download`와 `unload` 명령을 허용하도록 수정하고, 영어 예제를 복원했으며 회귀 테스트를 추가했습니다.
- Module08 채팅 샘플의 Chainlit 종속성을 현재 패치가 적용된 릴리스로 업데이트했습니다.

## 2025-10-30

### 추가됨 - Module06 AI 에이전트 종합 개선
- **Microsoft Agent Framework 통합** (`Module06/01.IntroduceAgent.md`):
  - 프로덕션 수준 에이전트 개발을 위한 Microsoft Agent Framework 전체 섹션
  - 엣지 배포를 위한 Foundry Local 상세 통합 패턴
  - 특화된 SLM 모델을 사용하는 다중 에이전트 오케스트레이션 예제
  - 리소스 관리 및 모니터링을 포함한 엔터프라이즈 배포 패턴
  - 엣지 에이전트 시스템을 위한 보안 및 규정 준수 기능
  - 실제 구현 예제 (소매, 의료, 고객 서비스)

- **프로덕션 SLM 에이전트 배포 전략**:
  - **Foundry Local**: 설치, 구성 및 프로덕션 패턴을 다루는 엔터프라이즈급 엣지 AI 런타임 종합 문서
  - **Ollama**: 종합 모니터링 및 모델 관리를 포함한 커뮤니티 중심 배포 기능 강화
  - **VLLM**: 고급 최적화 기법과 엔터프라이즈 기능을 갖춘 고성능 추론 엔진
  - 세 플랫폼 모두를 위한 프로덕션 배포 체크리스트 및 비교표

- **엣지 최적화 SLM 프레임워크 개선**:
  - **ONNX Runtime**: 크로스 플랫폼 SLM 에이전트 배포를 위한 새로운 종합 섹션
  - Windows, Linux, macOS, iOS, Android 전반에 적용되는 범용 배포 패턴
  - 하드웨어 가속 옵션 (CPU, GPU, NPU) 자동 감지 기능 포함
  - 프로덕션에 바로 사용할 수 있는 기능 및 에이전트별 최적화
  - Microsoft Agent Framework 통합을 포함한 전체 구현 예제

- **참고 자료 및 추가 읽을거리**:
  - 권위 있는 자료 100개 이상을 포함하는 종합 리소스 라이브러리
  - AI 에이전트 및 소형 언어 모델에 관한 핵심 연구 논문
  - 주요 프레임워크와 도구의 공식 문서
  - 업계 보고서, 시장 분석 및 기술 벤치마크
  - 교육 자료, 콘퍼런스 및 커뮤니티 포럼
  - 표준, 사양 및 규정 준수 프레임워크

### 변경됨 - Module06 콘텐츠 현대화
- **학습 목표 강화**: Microsoft Agent Framework 숙련도 및 엣지 배포 역량 추가
- **프로덕션 중심**: 개념 중심에서 프로덕션 예제를 포함한 구현 가능한 지침으로 전환
- **코드 예제**: 모든 예제를 최신 SDK 패턴과 모범 사례를 사용하도록 업데이트
- **아키텍처 패턴**: 계층형 에이전트 아키텍처 및 엣지-클라우드 간 조정 추가
- **성능 최적화**: 리소스 관리 및 자동 확장 권장 사항을 보강

### 문서 - Module06 구조 개선
- **Agent Framework 종합 설명**: 기본 개념부터 엔터프라이즈 배포까지
- **프로덕션 배포 전략**: Foundry Local, Ollama 및 VLLM에 대한 전체 가이드
- **크로스 플랫폼 최적화**: 범용 배포를 위해 ONNX Runtime 추가
- **리소스 라이브러리**: 지속적인 학습과 구현을 위한 다양한 참고 자료

### 추가됨 - Module06 Model Context Protocol (MCP) 문서 업데이트
- **MCP 소개 현대화** (`Module06/03.IntroduceMCP.md`):
  - modelcontextprotocol.io의 최신 MCP 사양으로 업데이트 (2025-06-18 버전)
  - 표준화된 AI 애플리케이션 연결을 위한 공식 USB-C 비유 추가
  - 공식 2계층 설계를 반영해 아키텍처 섹션 업데이트 (데이터 계층 + 전송 계층)
  - 서버 프리미티브를 포함하도록 핵심 프리미티브 문서 보강 (도구, 리소스, 프롬프트) 및 클라이언트 프리미티브 (샘플링, 유도, 로깅)

- **종합 MCP 참고 자료 및 리소스**:
  - 추가 **초보자를 위한 MCP** 링크 (https://aka.ms/mcp-for-beginners) 
  - 공식 MCP 문서 및 사양 (modelcontextprotocol.io)
  - MCP Inspector 및 참조 구현을 포함한 개발 리소스
  - 기술 표준 (JSON-RPC 2.0, JSON Schema, OpenAPI, Server-Sent Events)


### 추가됨 - Module04 Qualcomm QNN 통합
- **새로운 섹션 7: Qualcomm QNN 최적화 제품군** (`Module04/05.QualcommQNN.md`):
  - Qualcomm의 통합 AI 추론 프레임워크를 다루는 400줄 이상의 종합 가이드
  - 이기종 컴퓨팅에 대한 상세 설명 (Hexagon NPU, Adreno GPU, Kryo CPU)
  - 지능형 워크로드 분산을 통해 Snapdragon 플랫폼에 맞춘 하드웨어 인식 최적화
  - 고급 양자화 기법 (INT8, INT16, 혼합 정밀도) 모바일 배포용
  - 배터리 구동 장치와 실시간 애플리케이션을 위한 전력 효율적인 추론 최적화
  - QNN SDK 설정 및 환경 구성을 포함한 전체 설치 가이드
  - 실용적인 예제: PyTorch에서 QNN으로 변환, 다중 백엔드 최적화, 컨텍스트 바이너리 생성
  - 고급 사용 패턴: 사용자 지정 백엔드 구성, 동적 양자화, 성능 프로파일링
  - 종합 문제 해결 섹션 및 커뮤니티 리소스

- **Module04 구조 개선**:
  - 점진적으로 구성된 7개 섹션을 포함하도록 README.md 업데이트 (기존에는 6개)
  - 성능 벤치마크 표에 Qualcomm QNN 추가 (속도 5~15배 향상, 메모리 50~80% 감소)
  - 모바일 AI 배포 및 전력 최적화를 위한 종합 학습 성과

### 변경됨 - Module04 문서 업데이트
- **Microsoft Olive 문서 개선** (`Module04/03.MicrosoftOlive.md`):
  - 100개 이상의 사전 구축된 최적화 레시피를 다루는 종합적인 "Olive Recipes Repository" 섹션 추가
  - 지원되는 모델 계열에 대한 상세 설명 (Phi, Llama, Qwen, Gemma, Mistral, DeepSeek)
  - 레시피 사용자 지정 및 커뮤니티 기여를 위한 실용적인 사용 예제
  - 성능 벤치마크 및 통합 지침으로 보강

- **Module04 섹션 순서 변경**:
  - Apple MLX를 섹션 5로 이동 (기존에는 섹션 6)
  - Workflow Synthesis를 섹션 6으로 이동 (기존에는 섹션 7)  
  - Qualcomm QNN을 섹션 7에 배치 (특화된 모바일/엣지 중심)
  - 이에 따라 모든 파일 참조와 탐색 링크 업데이트

### 수정됨 - Workshop 샘플 검증
- **chat_bootstrap.py 검증 및 수정**:
  - 손상된 가져오기 구문 수정 (`util.util.workshop_utils` → `util.workshop_utils`)
  - 누락된 `__init__.py` 파일을 util 패키지에 생성하여 올바른 Python 모듈 확인을 지원
  - 필수 종속성 설치 (openai, foundry-local-sdk) conda 환경에 설치
  - 기본 프롬프트와 사용자 지정 프롬프트 모두에서 샘플 실행을 성공적으로 검증
  - Foundry Local 서비스 및 모델 로딩과의 통합 확인 (CUDA 최적화를 적용한 phi-4-mini)

### 문서 - 종합 가이드 업데이트
- **Module04 README.md 전면 재구성**:
  - OpenVINO, Olive, MLX와 함께 주요 최적화 프레임워크로 Qualcomm QNN 추가
  - 모바일 AI 배포 및 전력 최적화를 포함하도록 장별 학습 성과 업데이트
  - QNN 지표와 모바일 사용 사례를 포함하도록 성능 비교표 개선/엣지 사용 사례
  - 엔터프라이즈 솔루션에서 플랫폼별 최적화로 이어지는 논리적 흐름 유지

- **상호 참조 및 탐색**:
  - 새 섹션 번호에 맞춰 모든 내부 링크와 파일 참조 업데이트
  - 모바일, 데스크톱 및 클라우드 환경을 포함하도록 워크플로 합성 설명 개선
  - Qualcomm 개발자 생태계에 대한 종합 리소스 링크 추가

## 2025-10-08

### 추가됨 - Workshop 종합 업데이트
- **Workshop README.md 전면 개정**:
  - Edge AI의 가치 제안을 설명하는 종합적인 소개 추가 (개인 정보 보호, 성능, 비용)
  - 세부 역량을 포함한 핵심 학습 목표 6개 작성
  - 산출물과 역량 매트릭스를 포함한 학습 성과 표 추가
  - 업계 관련성을 위한 취업 준비 기술 섹션 포함
  - 사전 요구 사항과 3단계 설정을 포함한 빠른 시작 가이드 추가
  - Python 샘플용 리소스 표 작성 (실행 시간이 포함된 파일 8개)
  - Jupyter 노트북 표 추가 (난이도 평가가 포함된 노트북 8개)
  - 문서 표 작성 ("사용 시점" 안내가 포함된 주요 문서 7개)
  - 다양한 기술 수준을 위한 학습 경로 권장 사항 추가

- **Workshop 검증 및 테스트 인프라**:
  - 생성 `scripts/validate_samples.py` - 구문, 가져오기 및 모범 사례를 종합적으로 검증하는 도구
  - 생성 `scripts/test_samples.py` - 모든 Python 샘플을 위한 스모크 테스트 실행기
  - 검증 문서를 다음에 추가 `scripts/README.md`

- **종합 문서**:
  - 생성 `SAMPLES_UPDATE_SUMMARY.md` - 모든 개선 사항을 다루는 400줄 이상의 상세 가이드
  - 생성 `UPDATE_COMPLETE.md` - 업데이트 완료에 대한 경영진 요약
  - 생성 `QUICK_REFERENCE.md` - Workshop 빠른 참조 카드

### 변경됨 - Workshop Python 샘플 현대화
- **Python 샘플 8개 모두를 모범 사례에 맞게 업데이트**:
  - 모든 I/O 작업에 try-except 블록을 적용해 오류 처리 개선/O 작업
  - 타입 힌트와 포괄적인 독스트링 추가
  - 일관된 [INFO]/[ERROR]/[RESULT] 로깅 패턴 구현
  - 설치 안내와 함께 선택적 가져오기를 보호
  - 모든 샘플에서 사용자 피드백 개선

- **session01/chat_bootstrap.py**:
  - 포괄적인 오류 메시지로 클라이언트 초기화 개선
  - 청크 검증으로 스트리밍 오류 처리 개선
  - 서비스를 사용할 수 없을 때의 예외 처리 개선

- **session02/rag_pipeline.py**:
  - 설치 안내와 함께 sentence-transformers의 가져오기 가드 추가
  - 임베딩 및 생성 작업의 오류 처리 개선
  - 구조화된 결과를 사용해 출력 형식 개선

- **session02/rag_eval_ragas.py**:
  - 선택적 가져오기 보호 (ragas, datasets) 사용자 친화적인 오류 메시지 제공
  - 평가 지표 오류 처리 추가
  - 평가 결과의 출력 형식 개선

- **session03/benchmark_oss_models.py**:
  - 점진적 성능 저하 처리 구현 (모델 오류가 발생해도 계속 실행)
  - 상세한 진행 상황 보고 및 모델별 오류 처리 추가
  - 종합적인 오류 복구를 통해 통계 계산 개선

- **session04/model_compare.py**:
  - 타입 힌트 추가 (Tuple 반환 형식)
  - 구조화된 JSON 결과로 출력 형식 개선
  - 복구 기능을 포함한 모델별 오류 처리 구현

- **session05/agents_orchestrator.py**:
  - Agent.act 개선() 포괄적인 독스트링 추가
  - 단계별 로깅을 포함한 파이프라인 오류 처리 추가
  - 메모리 관리 및 상태 추적 개선

- **session06/models_router.py**:
  - 모든 라우팅 구성 요소의 함수 문서 개선
  - route에 상세 로깅 추가() 함수
  - 구조화된 결과로 테스트 출력 개선

- **session06/models_pipeline.py**:
  - chat에 오류 처리 추가() 헬퍼 함수
  - 파이프라인 개선() 단계별 로깅 및 진행 상황 보고 포함
  - main 개선() 포괄적인 오류 복구 기능 포함

### 문서 - Workshop 문서 개선
- 실습 중심 학습 경로를 강조하는 Workshop 섹션으로 기본 README.md 업데이트
- 개선된 STUDY_GUIDE.md에 다음 내용을 포함하는 종합 Workshop 섹션 추가:
  - 학습 목표 및 학습 중점 영역
  - 자가 평가 질문
  - 예상 시간이 포함된 실습
  - 집중 학습 및 파트타임 학습을 위한 시간 배분
  - 진행 상황 추적 템플릿에 Workshop 추가
- 시간 배분 가이드를 20시간에서 30시간으로 업데이트 (Workshop 포함)
- README에 Workshop 샘플 설명 및 학습 성과 추가

### 수정됨
- Workshop 샘플 전반의 일관되지 않은 오류 처리 패턴 해결
- 적절한 가드를 추가해 선택적 종속성 가져오기 오류 수정
- 중요 함수에서 누락된 타입 힌트 수정
- 오류 상황에서 부족했던 사용자 피드백 개선
- 종합적인 테스트 인프라로 검증 문제 수정

---

## 2025-09-23

### 변경 사항 - 주요 모듈 08 현대화
- **Microsoft Foundry-Local 저장소 패턴에 대한 전반적인 정렬**
  - 모든 코드 예제를 최신 `FoundryLocalManager` 및 OpenAI SDK 통합을 사용하도록 업데이트
  - 더 이상 사용되지 않는 수동 `requests` 호출을 적절한 SDK 사용 방식으로 대체
  - 공식 Microsoft 문서 및 샘플에 맞춰 구현 패턴 정렬

- **05.AIPoweredAgents.md 현대화**:
  - 최신 SDK 패턴을 사용하도록 다중 에이전트 오케스트레이션 업데이트
  - 고급 기능을 추가해 코디네이터 구현 개선 (피드백 루프, 성능 모니터링)
  - 포괄적인 오류 처리 및 서비스 상태 확인 추가
  - 로컬 샘플에 대한 적절한 참조 통합 (`samples/05/multi_agent_orchestration.ipynb`)
  - 최신 `tools` 매개변수를 사용하도록 함수 호출 예제 업데이트; 더 이상 사용되지 않는 `functions`
  - 모니터링 및 통계 추적을 포함한 프로덕션 수준 패턴 추가

- **06.ModelsAsTools.md 전면 재작성**:
  - 기본 도구 레지스트리를 지능형 모델 라우터 구현으로 대체
  - 다양한 작업 유형에 사용할 키워드 기반 모델 선택 추가 (일반, 추론, 코드, 창작)
  - 유연한 모델 할당을 지원하는 환경 기반 구성 통합
  - 포괄적인 서비스 상태 모니터링 및 오류 처리 기능 강화
  - 요청 모니터링 및 성능 추적을 포함한 프로덕션 배포 패턴 추가
  - 다음의 로컬 구현에 맞춤 `samples/06/router.py` 및 `samples/06/model_router.ipynb`

- **문서 구조 개선**:
  - 현대화 및 SDK 정렬을 강조하는 개요 섹션 추가
  - 가독성 향상을 위해 이모지와 서식 개선
  - 문서 전반에 로컬 샘플 파일에 대한 적절한 참조 추가
  - 프로덕션 수준의 구현 지침 및 모범 사례 포함

### 추가됨
- 최신 SDK 통합을 강조하는 모듈 08 파일의 포괄적인 개요 섹션
- 고급 기능을 보여주는 아키텍처 하이라이트 (다중 에이전트 시스템, 지능형 라우팅)
- 직접 체험할 수 있도록 로컬 샘플 구현을 직접 참조
- 모니터링 및 오류 처리 패턴을 포함한 프로덕션 배포 지침
- 고급 기능과 벤치마크를 포함한 대화형 Jupyter 노트북 예제

### 수정됨
- 문서와 실제 샘플 구현 간의 정렬 불일치
- 모듈 08 전반의 오래된 SDK 사용 패턴
- 포괄적인 로컬 샘플 라이브러리에 대한 참조 누락
- 각 섹션 간 일관되지 않은 구현 방식

---

## 2025-09-18

### 추가됨
- 모듈 08: Microsoft Foundry Local – 완전한 개발자 도구 키트
  - 6개 세션: 설정, Azure AI Foundry 통합, 오픈 소스 모델, 최신 데모, 에이전트, 도구로서의 모델
  - 실행 가능한 샘플 위치 `Module08/samples/01`–`06` Windows cmd 지침 포함
    - `01` REST 빠른 채팅 (`chat_quickstart.py`)
    - `02` OpenAI를 사용하는 SDK 빠른 시작/Foundry Local 및 Azure OpenAI 지원 (`sdk_quickstart.py`)
    - `03` CLI 목록 및 벤치마크 (`list_and_bench.cmd`)
    - `04` Chainlit 데모 (`app.py`)
    - `05` 다중 에이전트 오케스트레이션 (`python -m samples.05.agents.coordinator`)
    - `06` 도구로서의 모델 라우터 (`router.py`)
- 환경 변수 구성을 사용하여 세션 2 SDK 샘플에서 Azure OpenAI 지원
- `.vscode/settings.json` 가리키도록 `Module08/.venv` 하고 Python 분석 확인 기능 개선
- `.env` 포함 `PYTHONPATH` VS Code용 힌트/Pylance 인식 지원

### 변경됨
- 기본 모델을 다음으로 업데이트 `phi-4-mini` 모듈 08 문서 및 샘플 전반에 적용하고, 모듈 08 내의 나머지 `phi-3.5` 언급을 제거
- 라우터 (`Module08/samples/06/router.py`) 개선 사항:
  - 다음을 통한 엔드포인트 검색 `foundry service status` 정규식 구문 분석 사용
  - `/v1/models` 시작 시 상태 확인
  - 환경 변수로 구성 가능한 모델 레지스트리 (`GENERAL_MODEL`, `REASONING_MODEL`, `CODE_MODEL`, `TOOL_REGISTRY` JSON)
- 요구 사항 업데이트: `Module08/requirements.txt` 이제 다음을 포함 `openai` (와 함께 `requests`, `chainlit`)
- Chainlit 샘플 지침을 명확히 하고 문제 해결 방법 추가; 작업 영역 설정을 통한 가져오기 확인

### 수정됨
- 가져오기 문제 해결:
  - 라우터가 더 이상 존재하지 않는 모듈에 의존하지 않음 `utils` 모듈; 함수는 인라인으로 포함
  - 코디네이터에서 상대 가져오기 사용 (`from .specialists import ...`) 모듈 경로로 호출
  - VS Code/다음을 확인하기 위한 Pylance 구성 `chainlit` 및 패키지 가져오기
- 의 사소한 오타 수정 `STUDY_GUIDE.md` 모듈 08 적용 범위 추가

### 제거됨
- 사용하지 않는 항목 삭제 `Module08/infra/obs.py` 빈 디렉터리 제거 `infra/` 관찰 가능성 패턴은 문서에서 선택 사항으로 유지

### 이동됨
- 모듈 08 데모를 다음 경로 아래로 통합 `Module08/samples` 세션 번호가 붙은 폴더 사용
  - Chainlit 앱을 다음 위치로 이동 `samples/04`
  - 에이전트를 다음 위치로 이동 `samples/05` 다음을 추가 `__init__.py` 패키지 확인을 위한 파일

### 문서
- 모듈 08 세션 문서 및 모든 샘플 README에 Microsoft Learn 및 신뢰할 수 있는 공급업체 참조 추가
- `Module08/README.md` 샘플 개요, 라우터 구성 및 유효성 검사 팁으로 업데이트
- `Module07/README.md` Windows Foundry Local 섹션을 Learn 문서와 대조해 검증
- `STUDY_GUIDE.md` 업데이트됨:
  - 개요, 일정, 진행 상황 추적기에 모듈 08 추가
  - 포괄적인 참고 자료 섹션 추가 (Foundry Local, Azure AI, Olive, ONNX Runtime, OpenVINO, MLX, Llama.cpp, vLLM, Ollama, AI Toolkit, Windows ML)

---

## 이전 (요약)
- 과정 아키텍처 및 모듈 구축 (모듈 01–07)
- 반복적인 콘텐츠 현대화, 서식 표준화 및 사례 연구 추가
- 최적화 프레임워크 범위 확대 (Llama.cpp, Olive, OpenVINO, Apple MLX)

## 미출시 / 백로그 (제안 사항)
- Foundry Local 사용 가능 여부를 검증하는 선택적 샘플별 스모크 테스트
- 모델 참조에 맞게 번역 검토 (예: `phi-4-mini`) 적절한 경우
- 팀에서 작업 영역 전체에 엄격한 검사를 적용하려는 경우 최소한의 pyright 구성을 추가

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->