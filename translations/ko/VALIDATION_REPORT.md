# 초보자를 위한 EdgeAI 검증 보고서

| 검토 세부 정보 | 값 |
|---|---|
| 검토 날짜 | 2026-12-12 |
| 저장소 | `microsoft/edgeai-for-beginners` |
| 기준 커밋 | `main` 기준 `712511ebec6d13090b7fb80a4d097a1d13512af0` |
| 브랜치 | `content-validation/2026-12-12` |
**범위:** 영어 원문만 해당하며, 루트 `translations/` 및 `translated_images/` 는 제외됩니다.

## 요약

- 오래된 Foundry Local CLI 예시와 고정 포트 가정, 모델 계열 관련 주장, 과정 기간의 불일치, Workshop 검증 스크립트의 결함을 여러 곳 수정했습니다.
- 현재 후속 패치는 표시되는 빈 응답/잘림 경고를 유지하고, 이전에 잘렸던 두 기본 경로에 Qwen3의 문서화된 `/no_think` 전환을 적용해 최소 토큰 수를 512로 제한합니다. 정확한 원본을 사용한 Windows 재테스트에서 `8c8920e222565fbb460c7a77aeffbb75e7e34f65` 비어 있지 않은 콘텐츠가 반환되었으며 `finish_reason=stop` 두 경로 모두에 적용되었습니다. 이는 원래의 두 소스 흐름만 검증하며, 샘플이나 노트북 전체 실행을 검증하지 않습니다. 이전 응답이 잘린 이유를 밝혀내지는 못합니다.
- Workshop은 CVE-2026-6587 대응을 위해 RAGAS 0.4.4를 고정합니다. 공개 GHSA에는 패치된 버전이 명시되어 있지 않지만, 업스트림 0.4.4 릴리스 노트에는 수정되었다고 명시되어 있습니다. 격리된 Python 3.12 설치와 `pip check`및 샘플의 레거시 메트릭/API 가져오기 검사가 통과했습니다. 전체 RAG 평가와 모델 추론은 실행하지 않았습니다.
- Python 컴파일, Workshop 검증, 노트북 JSON 구문 분석, 노트북 코드 셀의 정적 구문 검사가 통과했습니다. Workshop 검증은 8개/샘플 중 8개가 통과했으며, 현재 Workshop 테스트 모음은 12개가 통과했습니다./12.
- 이전 Windows 실행에서는 Workshop session01/05/06 및 Module08 sample02에서 빈 응답이 관찰되었습니다. `f2c75e...` 재테스트에서는 선택된 Workshop session01/05/06-pipeline 응답이 비어 있지 않음을 확인했지만, Module08 sample02 스트림은 여전히 비어 있었고 라우터 요약은 길이 제한에 걸렸습니다. `8c8920e...`원래 Module08 sample02 스트리밍 경로는 표시 가능한 문자 565개를 반환했고, 원래 Workshop session06 요약 경로는 785개를 반환했습니다. 두 경로 모두 소스에서 제공한 `/no_think`, `max_tokens=512`, `finish_reason=stop`를 사용했고 경고는 없었습니다. 이 측정 결과로 이전 출력의 원인을 확인할 수는 없습니다.
- 정확한 head에서 수행한 Windows 집중 검사에서 `d51dcacfb0b8af01ca208cfc5aa2dfa316745c22` 수정된 session04 노트북 설정과 로컬 추론 어설션이 통과했습니다. 이 결과가 노트북 전체 실행을 입증하지는 않습니다.
- Foundry Local SDK 2.5.0을 사용한 격리된 Windows 스모크 테스트에서 프로세스 내 채팅/스트리밍과 localhost HTTP 채팅/SSE가 현재 `qwen3-0.6b` 카탈로그 별칭을 사용해 통과했습니다. 과정 샘플을 처음부터 끝까지 검증한 것은 아닙니다.
- 이전 PR 리비전에서 노트북 13개의 헤드리스 실행을 시도했지만, 어느 것도 처음부터 끝까지 완료되지 않았습니다. 누락된 구성, SDK 가져오기, 종속성, 누락된 헬퍼 가져오기 또는 테스트 하네스 가드에서 실행이 중단되었습니다.
- Ollama, Agent Framework, 클라우드, GPU/NPU 및 노트북 전체 실행은 검증되지 않았습니다. 잠금 파일이 없어 Electron 앱도 새로 설치할 수 없습니다.
- Module08 및 Workshop 예제를 레거시 Foundry Local Python API에서 SDK 2.5.0으로 마이그레이션하고, OpenAI 요구 사항을 일치시켰으며, 선택적 웹 서비스를 명시적으로 시작한 뒤 엔드포인트를 읽도록 하고 Workshop 라우터 가져오기를 수정했습니다. 업데이트된 head에서 수행한 제한적 Windows 검사로 헬퍼와 여러 샘플 흐름을 확인했습니다. 남은 제한 사항은 4단계에 기록되어 있습니다.
- GitHub Models 안내를 Microsoft Foundry 안내로 대체하고, 배포 예제에서 검증되지 않은 클라우드 모델 ID를 제거했습니다. 공개 수명 주기 증거를 통해 정확한 GA 모델/버전/제공/지역이 2027-08-12 이전에 사용 중단되지 않음을 입증하지 않는 한, 클라우드 예제는 자리 표시자로 남습니다. 이후의 사용 중단 날짜만으로는 충분하지 않습니다.
- 사용자는 엄격한 8개월 기준을 충족하려면 클라우드 제공 항목이 2027-08-12 이전에 사용 중단되지 않을 것이라는 명시적 증거가 필요하다고 확인했습니다. 기준을 충족하는 정확한 GA 제공 항목은 검증되지 않았으며, 평가한 후보로는 해당 기간을 입증할 수 없습니다. 따라서 구체적인 클라우드 모델은 권장하지 않으며 배포 ID는 자리 표시자로 남겨 둡니다.
- 민감 정보 스캔에서 접근 가능한 기록 중 잠재적 민감 데이터와 일치하는 항목이 발견되었습니다. 유효성은 확인되지 않았으며 세부 정보는 공개하지 않습니다. 부분 클론에 Git 객체가 없어 전체 참조 스캔이 불완전했으므로, 이 보고서는 전체 기록을 포괄적으로 검사했다고 주장하지 않습니다.
- 2026-12-13에 SDK와 API를 새로 검토한 결과 Foundry Local SDK, OpenAI Python, RAGAS 및 Chainlit의 고정 버전이 최신임을 확인했습니다. 또한 오래된 다른 고정 버전을 업데이트하고 더 이상 사용되지 않는 RAGAS, LangChain 및 Semantic Kernel 사용을 마이그레이션했습니다. 마이그레이션한 Session 2 RAGAS 샘플과 노트북은 캐시된 CPU 대체 모델을 사용해 처음부터 끝까지 실행되었습니다. 자세한 내용과 제한 사항은 3단계와 4단계에 있습니다.

## 현재 PR 준비 상태 (2026-12-13)

이 보고서 전용 업데이트 이전에 검토한 코드 리비전은 `8a1c7141e387d72739bcbd66eac807229780a9d8`이며, 해당 리비전에서는 GitHub 검사 6개가 모두 통과했습니다. Analyze (actions)와 Analyze (javascript-typescript)와 Analyze (python)및 CodeQL, license/cla, lint-markdown-cli가 통과했습니다. 보고서 전용 커밋으로 PR head가 `124a8368b75ba70df2530b2725d10c6ad82966e8`로 이동했습니다. 해당 커밋 후 최신 검사에서 license/cla는 통과했고, Analyze (actions)와 Analyze (javascript-typescript)와 Analyze (python)및 lint-markdown-cli는 대기 중이었으며 CodeQL 결과는 보고되지 않았습니다.

현재 head에서 재검증하지 않은 과거의 정확한 SHA 기준 증거: `8c8920e222565fbb460c7a77aeffbb75e7e34f65`Windows 재테스트에서 원래의 두 기본 경로를 각각 한 번씩 실행했습니다. Module08 sample02 스트리밍은 표시 가능한 콘텐츠 문자 565개를 반환했고, Workshop session06 라우터 요약은 785개를 반환했습니다. 두 요청 모두 `max_tokens=512`와 소스에서 추가한 `/no_think` 전환을 사용했고, `finish_reason=stop`경고 없이 종료 코드 0으로 끝났습니다. 하네스 프롬프트나 옵션 재정의는 사용하지 않았습니다. 이 결과는 `8c8920e` 에만 적용됩니다. 두 기본 경로 중 어느 쪽이 `8a1c714` 에서 재테스트되었는지 또는 샘플/노트북 실행 전체가 통과했는지를 입증하지는 않습니다.

**권고 사항:** PR #225는 초안 상태로 유지하세요. 통과한 검사 6개는 검토된 코드 리비전 `8a1c714`에 해당하며, 이후의 보고서 전용 커밋에는 해당하지 않습니다. 위의 두 기본 경로 실행 측정값은 과거 기록이며 현재 head에서의 동작을 입증하지 않습니다. 샘플/노트북 전체 실행 여부와 이전 잘림의 원인은 아직 검증되지 않았습니다. 아래에 기록한 기타 수명 주기, 플랫폼, 종속성 및 보안 후속 작업도 남아 있습니다. 유지 관리자 검토 전에는 병합을 권장하지 않습니다.

## 저장소 인벤토리

아래 날짜는 가져온 `git log` 도달 가능한 656개 커밋을 대상으로 경로 범위를 지정해 `origin/main` (조회했을 때 반환된 가장 최근 커밋 날짜입니다. 체크아웃은 얕은 클론이 아닙니다). 각 날짜는 해당 행의 경로나 경로 그룹에 적용되며, 저장소 기준 시점에는 적용되지 않습니다. 체크아웃은 blob 필터를 적용한 부분 클론입니다. 객체가 누락되어 민감 정보 스캔은 불완전하지만, 해당 경로의 날짜 조회에는 문제가 없었습니다. `N/A` 는 해당 없음이라는 뜻입니다. “테스트를 찾을 수 없음”은 구조상의 관찰 결과이며, 코드가 실행되었다는 주장은 아닙니다.

| 경로 | 유형 | 언어 또는 런타임 | 종속성 파일 | 테스트 존재 여부 | 마지막 커밋 날짜 |
|---|---|---|---|---|---|
| `README.md`, `introduction.md`, `STUDY_GUIDE.md`, `CHANGELOG.md`, `AGENTS.md`, `SECURITY.md`, `CODE_OF_CONDUCT.md`, `SUPPORT.md` | 문서 | Markdown | 식별된 항목 없음 | 연결된 테스트를 찾을 수 없음 | 2026-09-16 |
| `.env`, `.gitignore` | 구성 | 환경 변수, Git | 해당 없음/해당 없음 | 해당 없음/해당 없음 | 2025-10-28 |
| `.github/dependabot.yml` | 구성 | YAML / Dependabot | 해당 없음/해당 없음 | 해당 없음/해당 없음 | 2026-08-21 |
| `.github/workflows/` | CI | YAML / GitHub Actions | 워크플로별 | GitHub Actions 검사; Markdown CLI 린트 포함 | 2026-11-02 |
| `.github/ISSUE_TEMPLATE/ISSUE_TEMPLATE.md`, `bug_report.md`, `feature_request.md`, `PULL_REQUEST_TEMPLATE.md` | 구성 | Markdown / GitHub 템플릿 | 해당 없음/해당 없음 | 해당 없음/해당 없음 | 2025-09-18 |
| `Module01/README.md`, `01.EdgeAIFundamentals.md`, `02.RealWorldCaseStudies.md`, `03.PracticalImplementationGuide.md`, `04.EdgeDeployment.md` | 문서 | Markdown; 예제는 여러 런타임에 걸쳐 있음 | 식별된 항목 없음 | 연결된 테스트를 찾을 수 없음 | 2025-10-18 |
| `Module02/README.md`, `01.PhiFamily.md`, `02.QwenFamily.md`, `03.GemmaFamily.md`, `04.BitNETFamily.md`, `05.mumodel.md`, `06.phisilica.md` | 문서 | Markdown; 모델 계열 예제는 여러 런타임에 걸쳐 있음 | 식별된 항목 없음 | 연결된 테스트를 찾을 수 없음 | 2025-10-01 |
| `Module03/README.md`, `01.SLMAdvancedLearning.md`, `02.DeployingSLMinLocalEnv.md`, `03.DeployingSLMinCloud.md` | 문서 | Markdown; 로컬 및 클라우드 예제 | 식별된 항목 없음 | 연결된 테스트를 찾을 수 없음 | 2025-10-24 |
| `Module04/README.md`, `01.Introduce.md`, `02.Llamacpp.md`, `03.MicrosoftOlive.md`, `04.openvino.md`, `05.AppleMLX.md`, `06.workflow-synthesis.md`, `07.QualcommQNN.md` | 문서 | Markdown; llama.cpp, Olive, OpenVINO, MLX, QNN | 식별된 항목 없음 | 연결된 테스트를 찾을 수 없음 | 2025-10-30 |
| `Module05/README.md`, `01.IntroduceSLMOps.md`, `02.SLMOps-Distillation.md`, `03.SLMOps-Finetuing.md`, `04.SLMOps.Deployment.md` | 문서 | Markdown; SLMOps 예제 | 식별된 항목 없음 | 연결된 테스트를 찾을 수 없음 | 2025-07-21 |
| `Module06/README.md`, `01.IntroduceAgent.md`, `02.FunctionCalling.md`, `03.IntroduceMCP.md` | 문서 | Markdown; 에이전트 및 MCP 예제 | 식별된 항목 없음 | 연결된 테스트를 찾을 수 없음 | 2025-10-30 |
| `Module07/README.md`, `aitoolkit.md`, `foundrylocal.md`, `windowdeveloper.md` | 문서 | Markdown; AI Toolkit, Foundry Local, Windows | 식별된 항목 없음 | 연결된 테스트를 찾을 수 없음 | 2025-10-21 |
| `Module08/README.md`, `Module08/requirements.txt` | 문서 / 구성 | Markdown, Python 종속성 | `Module08/requirements.txt` | 연결된 테스트를 찾을 수 없음 | 2026-03-26 |
| `Module08/samples/01/` (`README.md`, `chat_quickstart.py`, `chat_quickstart.ipynb`) | 샘플 / 노트북 | Python, Jupyter | `Module08/requirements.txt` 공유 | 샘플별 테스트를 찾을 수 없음 | 2025-09-23 |
| `Module08/samples/02/` (`README.md`, `sdk_quickstart.py`, `sdk_quickstart.ipynb`) | 샘플 / 노트북 | Python, Jupyter | `Module08/requirements.txt` 공유 | 샘플별 테스트를 찾을 수 없음 | 2025-09-23 |
| `Module08/samples/03/` (`README.md`, `list_and_bench.cmd`, `list_and_bench.sh`) | 샘플 | Windows 명령 파일, 셸 | 식별된 항목 없음 | 아니요 | 2025-10-01 |
| `Module08/samples/04/` (`README.md`, `app.py`, `chainlit.md`, `.chainlit/config.toml`, `chainlit_app.ipynb`, `open-webui-guide.md`, `webgpu-demo/`) | 샘플 / 노트북 / 구성 / 문서 | Python, Chainlit, HTML, JavaScript | `Module08/requirements.txt` 공유; WebGPU 종속성 매니페스트는 불명확 | 샘플별 테스트를 찾을 수 없음 | 2025-10-01 |
| `Module08/samples/05/` (`README.md`, `agents/`, `multi_agent_orchestration.ipynb`) | 샘플 / 노트북 | Python, Jupyter | `Module08/requirements.txt` 공유 | 샘플별 테스트를 찾을 수 없음 | 2025-09-24 |
| `Module08/samples/06/` (`README.md`, `router.py`, `model_router.ipynb`) | 샘플 / 노트북 | Python, Jupyter | `Module08/requirements.txt` 공유 | 샘플별 테스트를 찾을 수 없음 | 2025-10-01 |
| `Module08/samples/07/` (`README.md`, `api_client.py`, `examples/basic_usage.py`, `examples/streaming.py`) | 샘플 | Python | `Module08/samples/07/requirements.txt` | 샘플별 테스트를 찾을 수 없음 | 2025-09-23 |
| `Module08/samples/08/` (`README.md`, `electron.js`, `package.json`, `__tests__/external-links.test.js`) | 샘플 / 구성 | JavaScript, Node.js, Electron | `Module08/samples/08/package.json` | 예; 외부 링크 테스트 | 2026-12-12 |
| `Module08/samples/09/` (`README.md`, `agentic_system/`) | 샘플 | Python | `Module08/samples/09/requirements.txt` | 샘플별 테스트를 찾을 수 없음 | 2025-09-23 |
| `Module08/samples/10/` (`README.md`, `examples/basic_tools.py`) | 샘플 | Python | `Module08/samples/10/requirements.txt` | 샘플별 테스트를 찾을 수 없음 | 2025-09-23 |
| `Workshop/samples/session01/` (`chat_bootstrap.py`) | 샘플 | Python | `Workshop/requirements.txt` 공유 | 공유 검증/스크립트 스모크 테스트; 세션별 테스트 파일 없음 | 2025-10-28 |
| `Workshop/samples/session02/` (`rag_eval_ragas.py`, `rag_pipeline.py`) | 샘플 | Python | `Workshop/requirements.txt` 공유 | 공유 검증/스크립트 스모크 테스트; 세션별 테스트 파일 없음 | 2025-10-28 |
| `Workshop/samples/session03/` (`benchmark_oss_models.py`) | 샘플 | Python | `Workshop/requirements.txt` 공유 | 공유 검증/스크립트 스모크 테스트; 세션별 테스트 파일 없음 | 2025-10-28 |
| `Workshop/samples/session04/` (`model_compare.py`) | 샘플 | Python | `Workshop/requirements.txt` 공유 | 공유 검증/스크립트 스모크 테스트; 세션별 테스트 파일 없음 | 2025-10-28 |
| `Workshop/samples/session05/` (`agents_orchestrator.py`) | 샘플 | Python | `Workshop/requirements.txt` 공유 | 공유 검증/스크립트 스모크 테스트; 세션별 테스트 파일 없음 | 2025-10-28 |
| `Workshop/samples/session06/` (`models_pipeline.py`, `models_router.py`) | 샘플 | Python | `Workshop/requirements.txt` 공유 | 공유 검증/스크립트 스모크 테스트; 세션별 테스트 파일 없음 | 2025-10-28 |
| `Workshop/notebooks/session01_chat_bootstrap.ipynb`, `session02_rag_pipeline.ipynb`, `session02_rag_eval_ragas.ipynb`, `session03_benchmark_oss_models.ipynb`, `session04_model_compare.ipynb`, `session05_agents_orchestrator.ipynb`, `session06_models_router.ipynb`, `session06_models_pipeline.ipynb` | 노트북 | Jupyter / Python | `Workshop/requirements.txt` 공유 | 공유 스크립트; 노트북 전용 테스트 모음은 찾을 수 없음 | 2025-11-18 |
| `Workshop/` 가이드/구성 (`Readme.md`, Session01–Session06 가이드, 빠른 시작, 문제 해결, `.env.example`, `ENV_CONFIGURATION.md`, 빠른 참조) | 문서 / 구성 | Markdown, 환경 구성 | `Workshop/requirements.txt` | 아니요/해당 없음 | 2026-10-10 |
| `Workshop/scripts/` (`lint_markdown_cli.py`, `validate_samples.py`, `test_samples.py`, `export_benchmark_markdown.py`) 및 `Workshop/tests/smoke.py` | 샘플 / 검증 스크립트 | Python | `Workshop/requirements.txt` | 예; 검증, 테스트 및 스모크 스크립트가 있음 | 2025-10-28 |
| `WorkshopForAgentic/README.md`, `md/01.BuildAIAgentWithSLM.md`, `md/02.AIAgentOrchestrationAndWorkflows.md`, `md/03.Multi-SpeakerPodcastGenerationWithVibeVoice.md` | 문서 | Markdown | 코드 `code/Installations/requirements.txt` 용 공통 | 문서 테스트를 찾을 수 없음 | 2026-01-04 |
| `WorkshopForAgentic/code/01.BasicAgent/00.BasicAgent-agent.ipynb`, `01.BasicAgent-tools.ipynb`, `02.BasicAgent-reasoning.ipynb`, `03.BasicAgent-websearch.ipynb` | 노트북 | Jupyter / Python | `WorkshopForAgentic/code/Installations/requirements.txt` 공유 | 테스트를 찾을 수 없음 | 2026-01-18 |
| `WorkshopForAgentic/code/02.Workflow-MultiAgent/` (`01.AgentDevUI`, `02.WorkflowDevUI`, `03.Application` 에이전트/워크플로 모듈 및 README) | 샘플 / 구성 / 문서 | Python; UI 런타임은 인벤토리에서 확인되지 않음 | `WorkshopForAgentic/code/Installations/requirements.txt` 공유; `.env` 구성 파일이 있음 | 테스트를 찾을 수 없음 | 2026-01-18 |
| `WorkshopForAgentic/code/03.GenerationAudio/` (`run_vibe_voice.sh`, `demo.wav`) 및 `code/Installations/requirements.txt` | 샘플 / 구성 | Shell 및 오디오 아티팩트; 런타임은 인벤토리에서 확인되지 않음 | `WorkshopForAgentic/code/Installations/requirements.txt` | 테스트를 찾을 수 없음 | 2026-01-04 |

별도의 강의 템플릿 폴더, 전용 퀴즈 애플리케이션 또는 저장소 내 분류/작성 기술은 발견되지 않았습니다. 번역 정책은 Co-op Translator를 통해 자동화되며, 생성된 루트 번역 트리는 수정하지 않았습니다.

## 2단계: 이슈 및 풀 리퀘스트

초기 드라이 런에서 열린 이슈 2개, 직전 90일 동안 종료된 이슈 없음, 열린 커뮤니티 PR 4개가 확인되었습니다 (Dependabot PR은 없음). 중복 이슈는 확인되지 않았습니다. 처음에는 모든 항목에 라벨과 담당자가 지정되지 않았습니다. PR 4개 모두 CLA 검사를 통과했지만, 다른 필수 검사는 표시되지 않았고 GitHub는 `UNSTABLE`로 보고했습니다. 병합을 권장하지 않았습니다.

### 이슈

| # | 제목 | 모듈 | 범주 / 심각도 | 상태 및 중복 여부 | 조치 |
|---|---|---|---|---|---|
| [#214](https://github.com/microsoft/edgeai-for-beginners/issues/214) | [zh-MO] Module06 Function Calling 튜토리얼의 목차 오류 및 잘못된 엔터프라이즈 코드 수정 | Module06 | 버그 / 콘텐츠 오류; 중간 | 열림; 중복 없음; 관련 PR 있음 #215는 이후 종료됨 | 추가함 `bug` 라벨을 추가하고 승인된 댓글을 게시했습니다. 영어 원본을 수정할 때까지 열린 상태로 유지합니다. 생성된 번역은 편집하지 않습니다. |
| [#210](https://github.com/microsoft/edgeai-for-beginners/issues/210) | 제안: Module 04에 NXP i.MX 8M Plus용 llama.cpp 가이드 추가 | Module04 | 개선; 심각도 해당 없음/해당 없음 | 열림; 중복 없음; 관련 PR 있음 #212 | 추가함 `enhancement` 라벨을 추가하고 승인된 댓글을 게시했습니다. 수정된 FRDM-i.MX95 범위에 대한 유지관리자의 검토를 위해 열린 상태로 유지합니다. |

### 풀 리퀘스트

| # | 제목 | 유형 | CI / 충돌 | 위험 | 조치 |
|---|---|---|---|---|---|
| [#215](https://github.com/microsoft/edgeai-for-beginners/pull/215) | [Module06] zh-MO Function Calling 튜토리얼 수정 및 원본 코드 펜스 닫기 | 커뮤니티 | CLA 통과; 다른 검사는 표시되지 않음; 충돌 보고 없음 | 생성된 번역 파일 수정 | 추가함 `documentation`, 승인된 번역 정책 댓글을 게시하고 승인된 것으로 종료했습니다. |
| [#213](https://github.com/microsoft/edgeai-for-beginners/pull/213) | [Fix] Workshop 및 Module07: 잘못된 상대 링크를 기존 페이지로 연결 | 커뮤니티 | CLA 통과; 다른 검사는 표시되지 않음; 충돌 보고 없음 | 생성 정책이 불분명한 중첩 번역 경로 포함 | 추가함 `documentation` 유지관리자 검토를 기다리는 승인된 보류 댓글을 게시했습니다. |
| [#212](https://github.com/microsoft/edgeai-for-beginners/pull/212) | 문서(module04): FRDM-i.MX95 실습 추가 | 커뮤니티 | CLA 통과; 다른 검사는 표시되지 않음; 충돌 보고 없음 | 새 하드웨어 전용 실습; 검토 사항 두 가지 해결 필요 | 추가함 `documentation` 승인된 변경 요청 검토를 제출했습니다. |
| [#211](https://github.com/microsoft/edgeai-for-beginners/pull/211) | [Module06] MCP 메모리 및 문서 검색 참고 자료 추가 | 커뮤니티 | CLA 통과; 다른 검사는 표시되지 않음; 충돌 보고 없음 | 공급업체별 리소스의 중립성 검토 필요 | 추가함 `documentation` 승인된 보류 댓글을 게시했습니다. |

병합된 PR은 없습니다. 추가 이슈/PR 종료는 이 보고서에서 제안합니다.

## 3단계: 콘텐츠 조사 결과 및 변경 사항

### 변경 사항

- 영어 원본 Foundry Local CLI 예제와 린터를 업데이트했습니다. 린터는 더 이상 문서화된 `foundry model info`, `download`및 `unload` 명령을 거부하지 않으며, 유효한 예제가 복구되었습니다. 엔드포인트 안내는 다음에서 보고한 엔드포인트를 사용합니다 `foundry server status`.
- 선택된 Module08 및 Workshop 예제에서 고정 포트 대체 처리를 제거했습니다. 수동 엔드포인트가 필요한 경우, 샘플은 포트를 암묵적으로 가정하지 않고 학습자에게 직접 구성하도록 요청합니다.
- Module02에서 Gemma, Qwen, Phi 계열 및 Phi Silica의 이름, 크기, 라이선스, 컨텍스트, 성능 및 API 관련 주장을 수정하거나 단서를 추가했습니다.
- 소개에서 근거가 없거나 출처가 없는 성능 및 비즈니스 영향 수치를 제거하고 과정 소요 시간 안내를 조정했습니다. Module08의 세션 예상 시간은 총 28–38시간이며 샘플 작업이 중복됩니다.
- Workshop 검증 스크립트 결함을 수정하고 로컬 환경, 자격 증명 및 모델 캐시를 무시하는 패턴을 추가했습니다.
- Module08 채팅 애플리케이션의 Chainlit 요구 사항을 2.12.0으로 업데이트했습니다. 정적 소스 검토 결과 변경된 MCP 구성 경로의 사용은 확인되지 않았습니다.
- Module08 및 Workshop의 Python 예제와 노트북을 Foundry Local SDK 2.5.0으로 마이그레이션했습니다. 이 버전은 기본적으로 `foundry_local_sdk` 패키지와 프로세스 내 추론을 사용합니다. OpenAI 요구 사항을 조정하고, 바인딩된 URL을 사용하기 전에 선택적 웹 서비스를 명시적으로 시작했으며, HTTP 요청에 확인된 모델 ID를 사용하고, 요청 실패를 표시하고, Workshop session06 라우터 가져오기 경로를 수정했습니다.
- 사용이 종료된 GitHub Models 안내를 Microsoft Foundry 프로젝트/클라이언트 안내와 배포 이름 자리 표시자로 대체했습니다. 예제에서는 정확한 GA 모델/버전/제공/지역의 수명 주기를 확인하도록 요구하며, 나중의 사용 종료 날짜를 이후의 지원 중단 날짜에 대한 증거로 취급하지 않습니다.
- 공식 태그 페이지를 기준으로 실행 가능한 Ollama 태그를 업데이트하고, 호스팅 Phi-4 Managed Compute 제공이 클라우드 모델 사용 종료 시점보다 먼저 종료된다는 경고를 추가했습니다. 로컬/오픈 웨이트 사용 가능 여부는 클라우드 사용 종료와 별도로 다룹니다.
- Chainlit의 모든 인터페이스 바인딩은 네트워크 제어가 필요한 배포 구성임을 명확히 했습니다.
- Module07, Workshop 및 WorkshopForAgentic 영어 가이드에서 오래된 상대 링크를 수정했습니다.
- 선언된 SDK와 패키지를 공식 [PyPI](https://pypi.org/) 메타데이터 및 [Foundry Local v2.5.0 릴리스](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0) 2026-12-13 기준으로 다시 확인했습니다. Foundry Local SDK 2.5.0은 (최신 릴리스이며 여전히 Alpha로 분류됨), OpenAI Python 3.68.0, RAGAS 0.4.4 및 Chainlit 2.12.0이 최신 버전입니다. Workshop 고정 버전은 Python 3.11을 지원하는 최신 릴리스를 사용합니다. datasets 5.2.0, NumPy 2.4.6, pandas 3.1.2, scikit-learn 1.9.1 및 Rich 15.0.0입니다. NumPy 2.5와 scikit-learn 1.10에는 Python 3.12가 필요합니다. Module08 `requests` 은 이제 2.34.2입니다.
- Session 2 RAGAS 샘플과 노트북을 다음으로 마이그레이션했습니다 `ragas.metrics.collections` 사용하도록 `llm_factory`했습니다. RAGAS 0.4.4에서 `ragas.metrics` 인스턴스는 v1.0에서 제거 예정으로 지원 중단되기 때문입니다. 샘플 10의 코드 조각을 LangChain 1.x에 맞게 업데이트하고 `create_agent` Semantic Kernel의 `async_client` 및 keyword `kernel.invoke` 인수에 맞췄습니다. 지원 중단된 `asyncio` PyPI 백포트를 샘플 09/10에서 제거하고 사용되지 않는 `langchain-community` 종속성을 샘플 10에서 제거했습니다.

### 추가 작업이 필요한 주요 조사 결과

이는 정적 분석 결과입니다. 모든 외부 출처에 접근할 수 있었던 것은 아니며, 불확실한 주장은 불확실한 것으로 표시했습니다.

| 영역 | 조사 결과 | 심각도 | 상태 / 근거 |
|---|---|---|---|
| Foundry Local SDK | SDK 2.5.0은 `foundry_local_sdk`을 사용하고 `openai>=2.24.0`을 사용하여 선택적 웹 서비스를 구성하며 `Configuration.WebService`바인딩된 URL을 읽기 전에 해당 서비스를 명시적으로 시작해야 합니다. HTTP 추론에는 카탈로그 별칭이 아니라 확인된 모델 변형 ID가 필요합니다. 이전 코드는 레거시 가져오기 및 버전 고정을 사용했으며, 샘플 05/06에서는 404를 무시하고 성공적으로 종료했습니다. | 높음 | SDK 마이그레이션, 종속성 조정, `WebService` 구성, 명시적 시작, 요청 실패 표시 및 라우터 경로 수정이 구현되었습니다. [태그가 지정된 SDK 2.5.0 구성 소스](https://github.com/microsoft/Foundry-Local/blob/releases/rel-2.5.0/sdk_v2/python/src/foundry_local_sdk/configuration.py) 에서 생성자 구성을 확인했습니다. 이전 PR 헤드의 Windows 근거 `f166b3b64beaa85dedb65a3b9a3702e1fd00e16c` 에서 마이그레이션 문제를 확인했습니다. 제한된 범위의 Windows 재검증에서는 `e9febb0fe11e78186cc88ca80d44ff93ebb75acc` 수정된 헬퍼와 샘플 흐름을 확인했습니다. 남은 런타임 제한 사항은 4단계에 있습니다. |
| Electron 샘플 08 | `electron-builder@28.3.2` 은 npm 메타데이터에 존재하지 않습니다. `package-lock.json` 이 누락되었으며 README/스크립트는 샘플 디렉터리에 없는 경로를 참조합니다. | 높음 | 미해결. `npm ci` 잠금 파일 없이는 진행할 수 없습니다. 종속성 설치/빌드는 수행할 수 없었습니다. |
| WorkshopForAgentic | 여러 예제에서 오래된 Microsoft Agent Framework API와 이전 Ollama 클라이언트 매개변수를 사용합니다. 패키지 버전과 런타임 요구 사항도 일관되지 않습니다. | 높음 | 미해결; 패키지 설치 및 Ollama/DevUI 테스트를 이용할 수 없었습니다. |
| Module01 | 정적 검토에서 오래되었거나 지원되지 않는 PyTorch 양자화, DirectML, OpenVINO, TensorRT, Qualcomm 및 Windows API 코드 조각을 발견했습니다. | 중간–높음 | 미해결. 일부 주장에 대한 공급업체 문서에 접근할 수 없었습니다. 검토 근거와 신뢰도는 소스 감사 노트에 기록되어 있습니다. |
| Module04 | Olive, OpenVINO, MLX 및 Qualcomm QNN 강의에는 지원 중단되었거나 지원되지 않는 명령, 플래그, 패키지 추가 기능 및 API가 포함되어 있습니다. | 높음 | 미해결; 최신 문서와 종속성을 완전히 확보하거나 실행할 수 없었습니다. |
| Module05 | Azure ML 예제는 지원되지 않는 `DistillationJob` 구성 패턴을 사용했습니다. 다른 Olive 명령과 구성도 검토해야 합니다. | 중간~높음 | Azure ML 샘플을 문서화된 SDK v2 `distillation()` API 및 모델 자리표시자로 교체했습니다. 수명 주기 정책에 따라 정확한 제공 항목을 검증하지 못했기 때문입니다. Olive 미세 조정 및 auto-opt 명령 패턴은 [Olive 0.12.0 CLI 문서](https://microsoft.github.io/Olive/0.12.0/how-to/cli/cli-finetune.html)와 일치합니다. 다른 사용자 지정 구성과 데이터 세트 세부 정보는 아직 검증되지 않았습니다. Azure 작업이나 Olive 실행은 수행하지 않았습니다. |
| Module06 | 일부 Agent Framework/MCP 예제와 전송 관련 용어를 여전히 검토해야 합니다. 엄격한 지원 중단 유예 기간을 충족하는 클라우드 후보는 검증되지 않았습니다. | 높음 | Foundry Local SDK 예제를 업데이트했고 DashScope 모델은 자리표시자로 남겨 두었습니다. MCP/버전과 나머지 Agent Framework 관련 주장은 여전히 검증이 필요합니다. |
| 링크 및 출처 | 로컬 경로 검사에서 내부 Markdown/노트북 링크 312개와 로컬 이미지 경로 7개를 확인했습니다. 상대 링크 수정 후 누락된 대상은 없었습니다. 네트워크 제한으로 인해 제목 앵커 검증과 여러 Learn, Hugging Face, Ollama, 공급업체 및 MCP URL의 신뢰할 수 있는 검사는 아직 완료되지 않았습니다. | 아니요/예 | 호스트에 접속할 수 없다고 해서 404로 추정하지 마세요. 출처에 접속할 수 있는 네트워크에서 외부 링크와 제목 앵커를 다시 확인하세요. |

수정 사항만으로 모든 코드 조각이나 런타임이 최신 상태임이 입증되는 것은 아닙니다. 아래 표는 클라우드 서비스 종료 약정과 로컬/오픈 모델 카탈로그 이용 가능성을 구분합니다. 서비스 종료 날짜가 없다고 해서 계속 이용 가능하다는 보장은 아닙니다.

## 모델 인벤토리 및 수명 주기

2026-12-12에 영어 문서, 샘플, 노트북 및 구성 전반을 확인한 인벤토리입니다. 8개월 클라우드 기준일은 2027-08-12입니다. 더 이른 서비스 종료 날짜가 발표된 호스팅 Phi-4 Managed Compute 제공 항목은 새로운 클라우드 배포에 권장하지 않습니다. 다른 클라우드 예제에서는 선택한 모델 ID가 아니라 배포 자리표시자를 사용합니다. 아래에 나열된 실행 가능한 Foundry Local 별칭도 현재 카탈로그 스냅샷에서 각각 확인했습니다. 카탈로그에 있다는 것은 해당 스냅샷에서 이용 가능함을 보여 줄 뿐, 8개월 수명 주기를 보장하지는 않습니다.

| 남아 있는 모델 이름, 별칭 및 ID | 공급자 및 용도 | 2026-12-12 기준 이용 가능성 근거 | 수명 주기 및 결정 |
|---|---|---|---|
| `Phi-4`, `Phi-4-mini-instruct`, `Phi-4-multimodal-instruct`, `Phi-4-reasoning` | Microsoft Foundry Managed Compute 제공 항목. 로컬/오픈 가중치 모델 계열로도 언급됨 | [Microsoft Foundry 서비스 종료 일정](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule), 2026-12-12 확인. 강의에서는 호스팅 제공 항목과 로컬 가중치를 구분합니다 | 호스팅 제공 항목 4개는 기준일보다 앞선 2027-01-17에 서비스 종료 예정으로 기재되어 있습니다. 이 날짜는 로컬/오픈 가중치 사본에는 적용되지 않습니다. 이러한 호스팅 제공 항목을 새로운 클라우드 배포에 선택하지 마세요. |
| `your-deployment-name` (이전 `gpt-4` 예제 포함); Foundry 프로젝트 엔드포인트 및 OpenAI 호환 리소스 엔드포인트 | Microsoft Foundry 클라우드 예제 | 현재 Foundry 프로젝트/클라이언트 및 OpenAI 호환 엔드포인트 안내는 [Microsoft Learn](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/quickstart-github-models)에서 2026-12-12에 확인했습니다 | 자리표시자만 사용합니다. 선택된 클라우드 모델 ID는 없습니다. 엄격한 지원 중단 기준일은 확인했지만, 2027-08-12까지 지원 중단되지 않을 자격을 갖춘 GA 제공 항목을 정확히 검증하지 못했습니다. GitHub Models는 2026-07-30에 서비스가 종료되었습니다. 실행 가능한 GitHub Models ID는 남아 있지 않습니다. |
| `DASHSCOPE_MODEL` 및 `qwen_dashscope` 공급자 | Alibaba Cloud Model Studio/Module06의 DashScope 예제 | 공급자 구성은 유지되지만 구체적인 모델 ID는 하드코딩되어 있지 않습니다. 다음을 참조하세요: [Alibaba Cloud Model Studio 지원 중단 일정](https://www.alibabacloud.com/help/en/model-studio/model-depreciation), 2026-12-12 확인 | 특정 모델은 검증되거나 선택되지 않았습니다. 정확한 모델이 2027-08-12 이전에 지원 중단되지 않는다는 명시적인 공급자 수명 주기 근거가 필요합니다. 이후의 서비스 종료 날짜만으로는 충분하지 않습니다. 클라우드 호출은 수행하지 않았습니다. |
| Foundry Local 별칭: `qwen3-0.6b`, `qwen3-1.7b`, `phi-4-mini`, `phi-3.5-mini`, `qwen2.5-0.5b`, `qwen2.5-1.5b`, `qwen2.5-7b`, `qwen2.5-14b`, `qwen2.5-coder-0.5b`, `qwen2.5-coder-7b`, `gpt-oss-20b`, `deepseek-r1-7b`, `mistral-7b-v0.2`; 확인된 변형 `qwen3-0.6b-generic-cpu:4` | Microsoft Foundry Local SDK/CLI, 로컬 추론 예제 | 실행 가능한 모든 별칭을 [Foundry Local on Azure Local 카탈로그 스냅샷](https://github.com/Azure-Samples/foundry-local-model-catalog/blob/87fb51b3926b4e5c41520bfbc3419972cf91a228/MODEL_CATALOG.md)에서 보관 처리되지 않은 채팅 완성 아티팩트와 대조했습니다. 스냅샷 날짜는 2026-12-09입니다 (개 항목)입니다. Windows SDK 2.5.0 런타임에는 별도로 모델 51개가 나열되어 있었고, 다른 별칭은 해당 데스크톱 런타임에서 개별 조회하지 않았습니다 `qwen3-0.6b` 로 `qwen3-0.6b-generic-cpu:4`연결되었습니다. | Azure Local 스냅샷은 카탈로그 항목을 확인해 줄 뿐, 모든 장치에서 데스크톱 SDK를 사용할 수 있음을 확인해 주지는 않습니다. 모델별로 공개된 서비스 종료 일정이나 8개월 보장은 찾지 못했습니다. 설명에만 등장하는 이름인 `Phi-4`, 단독 `deepseek-r1`및 `llama-3.2`; `phi-4-mini-cpu` 는 부정적인 예제로만 등장합니다. 이는 실행 가능한 Foundry Local 별칭으로 문서화되어 있지 않습니다. |
| Ollama 로컬 태그: `phi4-mini:3.8b`, `phi4-mini:3.8b-fp16`, `phi4-mini:3.8b-q8_0`, `phi4-mini:3.8b-q4_K_M`, `phi3.5:3.8b-mini-instruct-q5_K_M`, `qwen2.5:3b`, `qwen2.5:0.5b-instruct-q5_0`, `qwen2.5:7b-instruct-q4_K_M`, `nomic-embed-text:latest`, `llama3.2:1b-instruct-q4_K_M`, `llama3.2:3b-instruct-q4_K_M`, `codellama:7b-code-q4_K_M`, `codegemma:7b-code-q4_K_M`, `llama3.1:8b-instruct-q4_K_M`, `tinyllama:1.1b-chat-v0.6-q4_K_M`, `qwen3:8b`; 설명의/예제 이름에는 `phi3`, `gemma3`, `llama3`, `mistral`도 포함됩니다 `codellama` | Module03/06 및 WorkshopForAgentic의 Ollama 로컬 모델 | 공식 [Ollama 태그 페이지](https://ollama.com/library) 를 2026-12-12에 확인했습니다. 정확한 TinyLlama 태그를 현재 목록에 있는 태그로 수정했습니다. Linux 검증 환경에서는 페이지를 직접 가져올 수 없었습니다. | Ollama의 [모델 수명 주기 안내](https://docs.ollama.com/cloud/model-lifecycle)는 2026-12-12에 확인했으며, 클라우드 서비스 종료는 로컬 모델에 영향을 주지 않고 예정된 클라우드 서비스 종료도 없다고 설명합니다. 태그별 서비스 종료 날짜는 공개되어 있지 않습니다. 현재 라이브러리 목록이 수명 주기를 보장하지는 않습니다. |
| 사용자 지정 Ollama Modelfile 이름: `enterprise-assistant`, `enterprise-model`, `production-model`, `phi4-mini-reasoning`, `phi4-mini-coder`, `phi4-mini-fc:3.8b-fp16` | 사용자가 만든 로컬 이름이며, 업스트림 모델 ID가 아닙니다 | 영문 예제의 로컬 Modelfile에서 생성됨 | 사용자 지정 이름에는 업스트림 서비스 종료 날짜가 적용되지 않습니다. 기반 모델과 출처는 별도로 확인하세요. |
| Hugging Face/오픈 가중치 ID: `microsoft/Phi-4-mini-instruct`, `microsoft/Phi-3-mini-4k-instruct`, `microsoft/Phi-3.5-mini-instruct`, `Qwen/Qwen2.5-1.5B-Instruct`, `Qwen/Qwen2.5-7B-Instruct`, `Qwen/Qwen2.5-0.5B-Instruct`, `Qwen/Qwen2.5-Coder-7B-Instruct`, `Qwen/Qwen2.5-Math-7B-Instruct`, `google/gemma-3-4b-it`, `google/gemma-3n-E2B-it`, `google/gemma-3-8b-it`, `microsoft/bitnet-b1.58-2B-4T`, `meta-llama/Llama-3.2-1B-Instruct`, `meta-llama/Llama-3.2-3B-Instruct`, `meta-llama/Llama-3.1-405B-Instruct`, `deepseek-ai/DeepSeek-V3`, `microsoft/DialoGPT-small`, `microsoft/DialoGPT-medium`, `mlx-community/Mistral-7B-Instruct-v0.3-4bit`, `mistralai/Mistral-7B-Instruct-v0.2`, `mistralai/Mistral-7B-v0.1`, `mlx-community/CodeLlama-7b-Instruct-hf-4bit`, `mlx-community/Phi-3-mini-4k-instruct-4bit`, `qwen/Qwen-7B-Chat`, `vibevoice/VibeVoice-7B`, `sentence-transformers/all-MiniLM-L6-v2`및 `mnist-12` ONNX 모델 | 로컬/Module02–06, Module08, Workshop 및 WorkshopForAgentic의 자체 호스팅 또는 브라우저 예제 | 저장소는 이러한 ID를 참조합니다. 공식 [Hugging Face 모델 카드](https://huggingface.co/models) 와 연결된 특정 카드 중 접속 가능한 항목은 2026-12-12에 확인했습니다. 일부 모델 호스트에는 직접 접속할 수 없었습니다 | 인용된 모델 카드 메타데이터에서 공개된 서비스 종료 날짜는 찾지 못했습니다. 사용 시점에 이용 가능 여부를 확인해야 합니다. 이것이 8개월 보장을 의미하지는 않습니다. `vibevoice/VibeVoice-7B` 는 이 브랜치에서 여전히 참조되고 있습니다. 스택형 PR #230은 해당 실습 경로를 공식 경로로 교체합니다 `microsoft/VibeVoice-Realtime-0.5B`. |

계열 설명, 부정적인 예제 또는 사용자가 제공한 사용자 지정 Ollama Modelfile 이름에만 등장하는 모델 이름은 선택된 배포로 취급하지 않습니다. 클라우드 모델의 추론 테스트는 수행하지 않았으며, 클라우드 인증이 가능한지도 확인하지 않았습니다.

### 클라우드 수명 주기 기준일 확인

공식 [Microsoft 서비스 종료 일정](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) 은 지원 중단 필드와 서비스 종료 날짜를 구분합니다. 후보 `gpt-4.1-nano` 버전은 `2025-04-14` 에서 GA로 기재되어 있으며, [Foundry 모델 카탈로그](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure)와 [지역별 이용 가능성 표](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability) 에는 East US 2에서 Global Standard를 사용할 수 있다고 나와 있습니다. 수명 주기 행에는 지원 중단 날짜가 **“2027-04-14 이후”** 이고 서비스 종료 날짜는 **2028-04-13**. 라고 표시되어 있습니다. 서비스 종료 날짜는 기준일 이후지만, 가장 빠르게 게시된 지원 중단 날짜는 기준일 이전입니다. 따라서 이 후보가 2027-08-12까지 지원 중단되지 않을 것임을 입증하지 못합니다. 사용자가 확인한 정책에 따라 선택하지 않습니다. 배포 이름과/리소스 설정은 자리표시자로 남겨 둡니다.

해당 [서비스 종료 일정에는](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) 이 `gpt-oss-120b` 버전이 2027-09-15 서비스 종료 예정인 GA로 기재되어 있지만, `1` 는 [Microsoft Foundry 모델 카탈로그](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) 에서 해당 제공 항목을 Preview로 표시합니다. 공식 페이지 간 수명 주기 상태가 일치하지 않으므로 권장 대상에서 제외합니다.

### Foundry Local 별칭 카탈로그 교차 확인

2026-12-09 Azure Local 카탈로그 스냅샷에는 영문 출처 인벤토리에 있는 실행 가능한 Foundry Local 별칭 13개 모두에 대해 현재 CPU 채팅 완성 아티팩트가 포함되어 있습니다. 이 스냅샷은/Foundry Local on Azure Local의 레지스트리 카탈로그 참조이며, 모든 아티팩트가 모든 Foundry Local SDK 2.5.0 데스크톱 장치에 표시된다는 보장은 아닙니다. 정확한 런타임 이용 가능 여부는 하드웨어와/카탈로그에 따라 달라집니다.

| 실행 가능한 별칭 | 나열된 CPU 모델 변형 |
|---|---|
| `qwen3-0.6b` | `qwen3-0.6b-generic-cpu:4` |
| `qwen3-1.7b` | `qwen3-1.7b-generic-cpu:2` |
| `phi-4-mini` | `Phi-4-mini-instruct-generic-cpu:5` |
| `phi-3.5-mini` | `Phi-3.5-mini-instruct-generic-cpu:2` |
| `qwen2.5-0.5b` | `qwen2.5-0.5b-instruct-generic-cpu:4` |
| `qwen2.5-1.5b` | `qwen2.5-1.5b-instruct-generic-cpu:4` |
| `qwen2.5-7b` | `qwen2.5-7b-instruct-generic-cpu:4` |
| `qwen2.5-14b` | `qwen2.5-14b-instruct-generic-cpu:4` |
| `qwen2.5-coder-0.5b` | `qwen2.5-coder-0.5b-instruct-generic-cpu:4` |
| `qwen2.5-coder-7b` | `qwen2.5-coder-7b-instruct-generic-cpu:4` |
| `gpt-oss-20b` | `gpt-oss-20b-generic-cpu:1` |
| `deepseek-r1-7b` | `deepseek-r1-distill-qwen-7b-generic-cpu:4` |
| `mistral-7b-v0.2` | `mistralai-Mistral-7B-Instruct-v0-2-generic-cpu:3` |

## 4단계: 샘플 및 노트북 검증

상태는 정적 검증과 실제 런타임 테스트를 구분합니다. `🔒` 는 필수 로컬 서비스, 자격 증명, 하드웨어 또는 플랫폼 때문에 런타임 검증을 수행할 수 없었음을 의미합니다. `❌` 는 문서화된 클린 설치/빌드를 현재 완료할 수 없음을 의미합니다.

Windows 노트북은 격리된 프로세스와 명시적인 환경 설정을 사용해 실행했습니다. 격리된 설치를 마친 후 노트북의 패키지 설치 셀은 건너뛰었습니다. 검증기는 저장된 Foundry 설정이나 기본 모델 캐시를 변경하지 않았습니다.

| 샘플 또는 노트북 그룹 | 상태 | 명령/근거 및 제한 사항 |
|---|---|---|
| Module07 플랫폼 예제 | 🔒 플랫폼 검증 필요 | 이 체크아웃에서는 문서만 확인했습니다. 빌드할 Windows 프로젝트는 찾지 못했습니다. Windows ML/Phi Silica 실행은 Linux에서 불가능했습니다. |
| Module08 샘플 01 | ✅ 지정한 성공 및 실패 경로 통과, 노트북은 보류 | 정확한 Windows 헤드에서 `ee9ac9d209f378f97c4fac184750bc6a25f20ccd`대상 HTTP 200 추론과 구조화된 404 처리가 정상적으로 종료되었습니다. 노트북을 실행하려면 HTTP 엔드포인트 구성이 필요합니다. |
| Module08 샘플 02 | ✅ 정확한 소스의 기본 스트리밍 사례 통과, 전체 샘플은 보류 | 정확한 소스 리비전에서 `8c8920e222565fbb460c7a77aeffbb75e7e34f65`원래 스트리밍 경로는 `max_tokens=512` 소스에 추가된 `/no_think` 전환을 사용했고, 경고 없이 콘텐츠 문자 565개를 표시한 뒤 종료 코드 0을 반환했습니다. `finish_reason=stop`이전의 `f2c75e...` 빈/길이 결과는 아래에 문서화되어 있지만, 원인은 추정하지 않았습니다. 전체 샘플이나 노트북을 통과했다고 주장하지 않습니다. |
| Module08 샘플 03 | ✅ 벤치마크 실행 완료 | 정확한 헤드에서 요청된 Windows 검사로 `ee9ac9d209f378f97c4fac184750bc6a25f20ccd` 벤치마크 흐름을 완료했습니다. 더 폭넓은 검색이나 모델 수명 주기에 관한 주장은 하지 않습니다. |
| Module08 sample 04 | 🔒 패키지 사용 가능성으로 인한 차단 | Chainlit이 2.12.0으로 업데이트되었지만 `literalai` 격리된 검증 환경에 종속성을 설치할 수 없었습니다. 업데이트된 SDK 통합은 정상적인 설치나 런타임 검사를 거치지 않았습니다. |
| Module08 sample 05 | ✅ 지정된 성공 및 실패 경로 통과 | 정확한 Windows 헤드에서 `ee9ac9d209f378f97c4fac184750bc6a25f20ccd`, 지정된 HTTP 200 및 구조화된 404 사례가 오류 없이 종료되었습니다. 이전의 3회 호출 추론도 통과했으며, 전체 노트북 실행을 의미하지는 않습니다. |
| Module08 sample 06 | ✅ 지정된 성공 및 실패 경로 통과; 노트북 실행은 보류 | 정확한 Windows 헤드에서 `ee9ac9d209f378f97c4fac184750bc6a25f20ccd`, 지정된 HTTP 200 및 구조화된 404 사례가 오류 없이 종료되었습니다. 노트북 격리 가드는 테스트 하네스의 제한으로 남아 있습니다. |
| Module08 sample 07 | 🔒 패키지 사용 가능성으로 인한 차단 | 요구 사항을 SDK 2.5.0에 맞췄지만 검증 환경에서 종속성 설치가 차단되어 직접 API 호출, 스트리밍, SDK 호출은 테스트하지 않았습니다. |
| Module08 sample 08 (Electron) | 🔒 실행하지 않음; 정상 설치 여부 미검증 | JavaScript SDK 2.0.0/런타임 2.5.0 지침과 코드를 업데이트했습니다. Node/npm 설치 및 런타임 검사는 승인되지 않았습니다. 누락된 `package-lock.json` 때문에 재현 가능한 정상 설치가 여전히 불가능하며, Electron 빌더 매니페스트 문제도 해결되지 않았습니다. |
| Module08 sample 09 | ❌ 불완전한 agentic_system 패키지로 인해 차단됨 | Windows에서 `f55fc4844a2d2b516176afbae08904bfebb9746c`의 SDK/OpenAI 가져오기는 성공했지만 샘플은 누락된 `agentic_system.base_agent`에서 중단되었습니다. 체크아웃한 패키지에는 오케스트레이터가 가져오는 추가 모듈도 없습니다. 이는 더 광범위한 구현이 필요한 문제이므로 SDK 오류로 표시하지 않습니다. |
| Module08 sample 10 | ✅ 지정된 성공 및 실패 경로 통과 | 정확한 Windows 헤드에서 `ee9ac9d209f378f97c4fac184750bc6a25f20ccd`, 도구가 HTTP 200에서 텍스트를 반환하고 구조화된 404 실패를 반환했으며, 두 하위 프로세스 모두 오류 없이 종료되었습니다. |
| Workshop Python 세션 01–06 (스크립트 8개) | ⚠️ 일부 사례만 확인; 전체 스크립트/노트북 테스트는 통과하지 않음 | 에서 `f2c75e...`session01 표준/스트리밍은 442/503자를 반환했고, session05 조사/최종 출력은 25/25자, session06 파이프라인 계획/단계/최종 출력은 236/82/175/161/171자였습니다. 모두 `stop`로 끝났습니다. 보존된 모델을 사용하는 라우터 요약은 131자를 반환했고 `finish_reason=length` 를 표시했습니다. 정확한 소스 리비전에서 `8c8920e222565fbb460c7a77aeffbb75e7e34f65`원래 라우터 요약 경로는 표시된 문자 785자를 반환했고 `max_tokens=512`를 표시했으며, 소스에서 추가한 `/no_think`, `finish_reason=stop`는 경고 없이 종료 코드 0을 반환했습니다. 직접 측정된 것은 session01의 이전 추론 예산 원인뿐이며, 라우터의 이전 길이 결과에 대해서는 원인을 추론하지 않습니다. 캐시되지 않은 경로는 호출하지 않았습니다. session02 RAG 평가/추론은 누락된 `sentence_transformers`로 인해 여전히 차단되어 있습니다. 별도로 격리된 Python 3.12 환경에서 RAGAS 0.4.4 설치 `pip check` 및 API 가져오기 호환성 검사를 통과했습니다. |
| Module08 노트북 (5개 시도) | ⚠️ 정적 검사만 수행; 업데이트된 헤드에서 실행하지 않음 | 이전 헤드에서 `f166b3b64beaa85dedb65a3b9a3702e1fd00e16c`헤드리스 방식으로 `nbconvert` 노트북 13개를 시도했지만 종단 간 테스트를 통과한 것은 없습니다. 최초 실패 원인은 `BASE_URL`누락, Chainlit, 레거시 SDK 가져오기 또는 테스트 하네스 가드였습니다. 이후 노트북을 마이그레이션하고 구문 검사를 했지만, 현재 헤드에서 추론이나 전체 실행을 수행한 것은 확인되지 않았습니다. |
| Workshop 노트북 (선택한 셀과 session04의 지정 검사) | ⚠️ 일부 설정 검사만 수행; 전체 노트북 실행은 하지 않음 | 이전의 일부 설정 검사와 session04 수정 사항은 아래에 기록되어 있습니다. 정확한 Windows 헤드에서 `ee9ac9d209f378f97c4fac184750bc6a25f20ccd`, session04 노트북의 지정된 설정 검사와 실제 비어 있지 않은 추론 결과가 통과했습니다. 전체 노트북 실행을 의미하지는 않습니다. session06 라우터의 캐시되지 않은 코드/분류 모델은 다운로드 가드로 인해 여전히 차단되었습니다. |
| WorkshopForAgentic Act 1 노트북 (4) | 🔒 실행하지 않음 | 정적 구문 검사는 통과했습니다. 이전 Windows 헤드 검사에서는 첫 번째 코드 셀을 실행했지만 종속성 누락으로 중단되었습니다. Ollama 모델 다운로드와 현재 Agent Framework 동작은 확인하지 않았습니다. |
| WorkshopForAgentic Acts 2–3 | 🔒 Ollama 필요 / Agent Framework / 오디오 런타임 | Python 컴파일은 통과했지만 워크플로, DevUI, 음성 생성, 사람 승인 단계는 실행하지 않았습니다. 정적 검토에서 호환되지 않는 API 사용이 발견되었습니다. |
| 모듈 03–06의 인라인 코드 | 🔒 실행하지 않음 | Markdown 코드 조각은 정적으로만 검토했습니다. 전용 실행 테스트 하네스는 찾지 못했습니다. |

### Windows 런타임 증거

원래 Windows 검사는 고정된 이전 PR 헤드에서 수행했습니다 `f166b3b64beaa85dedb65a3b9a3702e1fd00e16c`. 환경은 Windows, Python **3.13.14**, Foundry Local SDK **2.5.0**, OpenAI SDK **3.65.0**, 및 CLI에 대한 읽기 전용 검사 **0.14.0**. CLI 도움말에서 확인했으며 `model info`, `model download`와 `model unload`이는 명령 실행이 아니었습니다. **2/모의 유틸리티 테스트 2개**, 및 **8/정적 검사기 8개**, 다음에 대한 AST 검사 **Python 파일 53개**, 및 구문 검사 **노트북 17개** 가 통과했습니다. 별도의 헤드리스 `nbconvert` 실행에서는 노트북 13개를 시도했지만 종단 간 테스트를 통과한 것은 없습니다. 위 표에 차단 요인이 기록되어 있습니다. Foundry Local SDK 2.5.0 스모크 테스트에서는 프로세스 내 채팅/스트리밍과 localhost HTTP 채팅/SSE가 별칭 `qwen3-0.6b`으로 통과했으며, 이는 `qwen3-0.6b-generic-cpu:4` (593MB, CPU로 확인되었고 사용 중단으로 표시되지 않았습니다. 해당 런타임 카탈로그에는 모델 51개가 나열되어 있었습니다). SDK 2.5.0에는 `openai>=2.24.0`가 필요합니다. Workshop의 기존 OpenAI 고정 버전과 샘플별 이전 SDK 고정 버전은 호환되지 않았으며 현재는 버전을 맞췄습니다. 앱, 캐시, 로그 경로는 격리했으며 저장된 Foundry 설정과 기본 캐시는 변경하지 않았습니다.

PR 헤드에서 별도로 수행한 Windows 검사 `f55fc4844a2d2b516176afbae08904bfebb9746c` 에서는 원래 Module08 샘플 01/05/06에 대해 이전에 HTTP 200 추론이 확인되었습니다. sample02는 이전 헤드에서 스트리밍 HTTP 200을 받았습니다. 정확한 런타임 테스트 헤드에서 `ee9ac9d209f378f97c4fac184750bc6a25f20ccd`, Module08 샘플 01/05/06/10의 지정된 성공 사례와 구조화된 404 사례가 오류 없이 종료되었고, sample03 벤치마크도 완료되었습니다. sample02는 HTTP 200을 받았지만 응답 문자가 0개로 표시되었고, 이후 반복 실행에서는 콘텐츠 247자를 반환한 뒤 `finish_reason=length`로 끝났습니다. 원인은 확인되지 않았습니다. 같은 헤드에서 Workshop session03 벤치마크 실행, session04의 통제된 동일 모델 비교, 공유 헬퍼가 통과했습니다. session01 표준/스트리밍, session05 최종 출력, session06 파이프라인의 세 번째/최종 출력, 보존된 모델을 사용하는 라우터 요약은 HTTP 200에도 문자가 0개로 표시되었습니다. 별도 진단에서 Workshop session01의 표준 응답은 콘텐츠 없이 완료 토큰 120개 중 119개를 추론에 사용한 것으로 직접 측정되었습니다. 스트리밍 토큰 사용량은 확인할 수 없었습니다. [Qwen3-0.6B 모델 카드](https://huggingface.co/Qwen/Qwen3-0.6B) 에서는 `/no_think` 를 소프트 스위치로 안내합니다. 이 증거는 session01에만 이를 적용하는 것을 뒷받침합니다.

소스 리비전 `f2c75e2583fb8b0d36c9f69ba9246ad3f352c6db` 에 대한 제한적 재검사에서는 프로세스 5개를 실행해 프로세스 실패나 시간 초과 없이 HTTP 200 응답 11개를 받았습니다. Module08 sample02 스트리밍은 여전히 `finish_reason=length`에서 표시 가능한 콘텐츠를 전혀 반환하지 않았습니다. 제한 도달 시 빈 응답 경고가 표시되었습니다. Workshop session01 표준/스트리밍은 442/503자의 콘텐츠를 반환했으며 `finish_reason=stop` 와 `/no_think` 가 소스에서 제공한 두 프롬프트에 모두 포함되어 있었습니다. Workshop session05 조사/최종 출력은 25/25자였습니다. session06 파이프라인 계획, 단계 1–3, 최종 출력은 236/82/175/161/171자를 반환했으며 모두 `stop`로 끝났습니다. session05와 파이프라인의 이전 빈 출력은 이번 선택 사례에서는 재현되지 않았습니다. 보존된 모델을 사용하는 라우터 요약은 131자를 반환하고 `length`로 끝났으며 잘림 경고를 표시했습니다 (데모 미리보기에는 100자가 표시됩니다). 이는 선택된 소스 흐름 검사일 뿐, 전체 샘플이나 노트북 실행은 아닙니다. sample02 또는 라우터 출력의 원인을 추론하지 않습니다. 캐시되지 않은 라우터 경로는 호출하지 않았으며, session02의 종속성 차단과 session04의 지정 노트북 결과는 위와 동일합니다.

정확한 소스 리비전에서 `8c8920e222565fbb460c7a77aeffbb75e7e34f65`, Windows 세션은 요청된 원본 소스의 기본 경로 두 개만 실행했으며 각 흐름에서 HTTP 200 요청을 하나씩 보냈습니다. Module08 sample02 스트리밍은 `max_tokens=512` 및 소스에서 추가한 `/no_think` 스위치를 사용해 표시 가능한 문자 565자를 반환하고 `finish_reason=stop`로 끝났으며 경고 없이 종료 코드 0을 반환했습니다. Workshop session06 라우터는 `__main__.tests[1]`의 변경되지 않은 소스 프롬프트와 동일한 소스 설정 옵션을 사용했습니다. 표시 가능한 문자 785자를 반환했고 (데모 미리보기에는 100자가 표시됩니다), `stop`로 끝났으며 경고 없이 종료 코드 0을 반환했습니다. 하네스에서 프롬프트/옵션을 덮어쓰거나 추가 흐름, 재시도, 실패 또는 시간 초과가 발생하지 않았습니다. 이 결과는 이전 잘림의 원인이나 전체 샘플/노트북 테스트 통과를 입증하지 않고, 이 두 기본 경로만 검증합니다. Windows 세션 보고에 따르면 두 모델은 언로드되었고 두 매니저는 종료되었으며 소유한 서비스 두 개도 중단되었습니다. 남아 있는 비공개 Python 프로세스는 없었고 임시 애플리케이션/로그/메타데이터 상태가 제거되었습니다. 해당 세션에서 설치, 다운로드, 소스 또는 GitHub 변경, 저장된 설정/또는 기본 캐시 변경은 없었습니다.

Windows에서 제한적으로 재검증한 결과 `e9febb0fe11e78186cc88ca80d44ff93ebb75acc` 를 사용한 헬퍼 초기화가 성공했으며 `Configuration.WebService(urls=...)`를 통해 Workshop session01/03/04/05/06 파이프라인에서 실제 HTTP 200 추론이 통과했습니다. session01은 스트리밍을 사용했습니다. session02는 누락된 `sentence_transformers`로 인해 계속 차단되었습니다. session06 라우터의 일반 요약은 보존된 모델을 사용했으며, 선택한 캐시되지 않은 특수 모델은 다운로드 가드에서 거부되었습니다. 엔드포인트 정책을 직접 확인한 7개 사례가 통과했습니다 (원격 HTTP는 거부되고, HTTPS는 구문상 허용되며, 루프백 HTTP는 허용되었습니다); 원격 엔드포인트 요청은 보내지 않았습니다. Module08 sample05의 HTTP 404는 이제 0이 아닌 종료 코드를 반환합니다. sample10의 HTTP 200 및 구조화된 404 프로브는 모두 atexit 예외 없이 정상 종료되었습니다. 이 헤드에서 선택한 노트북 설정 검사 8개는 전체 노트북 실행이 아니며 결과는 위에 기록되어 있습니다. 정확한 현재 헤드에서 `d51dcacfb0b8af01ca208cfc5aa2dfa316745c22`, 원래 session04 셀 7/9/13/15는 `nbconvert`를 통해 통과했습니다. 엔드포인트 설정이 완료되었고 반환된 클라이언트가 바인딩되었습니다. 노트북의 원래 `run()` 를 통해 제한적으로 어설션을 실행한 결과, 보존된 모델 변형을 사용해 HTTP 200, 비어 있지 않은 인사말 텍스트, 총 토큰 28개가 반환되었습니다. 이 지정 검사의 성공이 전체 노트북 실행을 의미하거나 나머지 차단 요인을 바꾸지는 않습니다. 소유한 모든 리소스는 중단/되고 종료 및 언로드되었습니다. 비공개 Python 프로세스는 남아 있지 않았습니다. 임시 SDK/Jupyter 상태를 정리했으며 설치, 모델 다운로드, 소스/공개 변경 또는 저장된 설정/기본 캐시 변경은 없었습니다.

추가 검증:

- 정적 JSON/코드 셀 구문 검사: 노트북 17개와 일반 Python 코드 셀 148개. IPython 매직은 AST 구문 분석에서 제외했습니다.
- `node --check Module08/samples/08/electron.js`: 통과. 종속성 설치나 Electron 테스트를 대체하지는 않습니다.
- `python Workshop/scripts/lint_markdown_cli.py --verbose`: Markdown 파일 97개를 대상으로 통과했습니다. Workshop 테스트 모음은 통과합니다 **12/12**; Workshop 샘플 검증 통과 **8/8**. 변경된 샘플/노트북 코드는 Python 컴파일, 노트북 JSON 구문 분석, 변경된 코드 셀의 구문 검사를 통과했습니다.
- 정확한 소스 재검사는 `8c8920e222565fbb460c7a77aeffbb75e7e34f65` 소스에서 설정한 Qwen3 옵션에서 두 기본 경로가 비어 있지 않은 텍스트를 반환하고 `finish_reason=stop` 임을 확인합니다. 이 결과는 이전 잘림의 원인이나 전체 샘플/노트북 완료를 입증하지 않습니다.
- 이전 패키지 사용 가능성 차단으로 인해 전체 Workshop 종속성 설치 여부는 여전히 검증되지 않았습니다. Python 3.12에서 RAGAS 0.4.4와 그 종속성만 따로 설치하는 데는 성공했고, `pip check` 및 샘플 API 가져오기 프로브도 통과했습니다. 내부 패키지 소스에 관한 세부 정보는 포함하지 않았습니다. 제한된 Windows 환경에서 Foundry Local SDK 2.5.0에 `openai>=2.24.0`가 필요함을 확인했으며, 이제 요구 사항을 이에 맞췄습니다. `pip-audit` 을 사용할 수 없습니다; `npm audit --omit=dev` Electron 잠금 파일이 없어 실행할 수 없었습니다. 다음을 위한 .NET 프로젝트 파일도 찾지 못했습니다 `dotnet list package --vulnerable`.
- Linux 환경에는 `foundry`, `ollama`및 `jupyter`/`nbconvert`가 없었습니다. Windows에서 위에 설명한 격리된 SDK 및 노트북 검사를 수행했습니다. .NET 프로젝트 파일은 찾지 못했습니다. Azure CLI가 설치되어 있지 않아 클라우드 인증을 확인하지 않았고 클라우드 테스트도 실행하지 않았습니다. GPU 및 NPU 검증은 수행할 수 없었습니다.
- 2026-12-13 SDK/API 업데이트. 구성된 패키지 인덱스를 사용하는 격리된 가상 환경에서 Python 3.13.14를 탑재한 Windows에서 실행 (패키지 소스 세부 정보는 기록하지 않았습니다):
  - **의존성 해결:** 업데이트된 Workshop 집합을 다음과 함께 설치한 상태에서 `pip check` 문제없이 완료되었으며 Python 3.11, 3.12, 3.13에서 바이너리 전용 해결도 통과했습니다. Sample 09도 동일한 버전에서 해결되었습니다. Sample 10은 Python 3.13에서 다음 항목과 함께 설치되었습니다. `pip check` 문제없이 완료되었지만, Semantic Kernel의 다음 항목 때문에 버전 간 드라이 런은 차단되었습니다. `pybars4` 의존성은 소스 배포본만 게시합니다. Module08 해결은 테스트 인덱스에 Chainlit이 고정한 다음 항목이 없어 여전히 차단되어 있습니다. `literalai==0.1.201`, 이는 PyPI에 게시되어 있습니다.
  - **사용된 OpenAI 버전:** 테스트 인덱스의 최신 OpenAI 릴리스는 3.65.0이었으므로, API 형태는 최소 요구 버전인 3.68.0이 아니라 3.65.0으로 확인했습니다.
  - **저장소 검사:** Workshop 테스트 12개 중/12개가 통과했고, 샘플 검증 8개 중/8개가 통과했으며 Markdown CLI 린트도 통과했습니다.
  - **RAGAS 엔드투엔드 실행:** 마이그레이션한 Session 2 스크립트를 두 번 실행해 종료 코드 0을 확인했습니다. 노트북 코드 셀도 세 가지 지표를 모두 사용해 실행되었고 종료 코드 0을 반환했습니다. 두 경우 모두 다음을 사용했습니다. `FOUNDRY_LOCAL_ENDPOINT` 캐시된 항목을 호스팅하는 격리된 SDK 2.5.0 웹 서비스에 대해 `qwen3.5-0.8b-generic-cpu:3`가 아닌, 기본값인 `qwen3-0.6b`.
  - **LangChain 및 Semantic Kernel:** LangChain `create_agent` 및 Semantic Kernel의 채팅 및 `kernel.invoke` 호출은 동일한 엔드포인트에서 성공했습니다. 해당 모델이 구조화된 도구 호출을 거부했으므로 도구 호출 실행은 수행하지 않았습니다.
  - **격리:** 앱 및 로그 경로를 격리했으며 캐시된 모델 파일은 변경되지 않았습니다. SDK가 캐시의 다음 파일을 동일한 크기로 다시 작성했지만 `foundry.modelinfo.json` 내용은 비교하지 않았습니다.

## 5단계: 보안 검토

| ID | 영역 | 발견 사항 | 심각도 | CVE 또는 CWE | 수정 사항 | 공개 경로 |
|---|---|---|---|---|---|---|
| S1 | 제한된 보안 후속 조치 | 비식별 처리한 스캔에서 접근 가능한 기록에 자격 증명 패턴과 일치할 가능성이 있는 항목이 발견되었습니다. 유효성 및 영향은 확인되지 않았으며 세부 정보는 공개하지 않습니다. | 높음 (잠정적; 비공개 검증 필요) | 비공개 | 비공개로 검증; 유효하다면 폐기/및 교체하고 기록 수정 필요성을 평가합니다. 공개 세부 정보나 자격 증명 값은 포함하지 않았습니다. | 비공개 보고 경로; 보고서는 제출하지 않았습니다. |
| S2 | 로컬 서버 노출 | 이전에는 여러 로컬 예제가 모든 인터페이스에 바인딩되었습니다. | 낮음 | CWE-668 | 로컬 기본값을 루프백으로 변경했습니다. 클라우드 컨테이너 예제는 컨테이너 바인딩을 유지하며, 이제 인증 및 접근 제어가 적용된 인그레스가 필요합니다. | 공개 문서 수정 |
| S3 | Chainlit 의존성 | 이전에 선언된 릴리스는 비공개 의존성 알림의 영향을 받았습니다. 세부 정보는 공개하지 않습니다. | 높음 (알림 세부 정보 비공개) | 비공개 | 선언된 릴리스를 2.12.0으로 업데이트했습니다. 테스트 환경에서 패키지를 구할 수 없어 클린 설치 및 런타임 검증은 여전히 차단되어 있습니다. | 공개 의존성 업데이트; 권고 세부 정보는 비공개 유지 |
| S4 | RAG 평가 의존성 | [GHSA-95ww-475f-pr4f](https://github.com/advisories/GHSA-95ww-475f-pr4f) 를 영향을 받는 버전으로 지정하며 패치된 버전은 없습니다. 다음 `>=0.2.3, <=0.4.3` 영향을 받는 버전으로 지정하며 패치된 버전은 없습니다. [상류 RAGAS 0.4.4 릴리스 노트](https://github.com/vibrantlabsai/ragas/releases/tag/v0.4.4) 에는 CVE-2026-6587 수정 사항이 명시적으로 기재되어 있습니다. | 낮음 | CVE-2026-6587 | Workshop의 RAGAS를 영향 범위 밖인 0.4.4로 고정했습니다. 격리된 Python 3.12 설치와 `pip check` 는 통과했습니다. 샘플의 레거시 메트릭 가져오기, `Dataset`, `ChatOpenAI`및 `evaluate` 인수는 호환되었습니다. 전체 평가의/모델 추론은 실행하지 않았습니다. 2026-12-13 후속 조치: 샘플과 노트북은 이제 `ragas.metrics.collections` API를 사용하며, 4단계에 엔드투엔드 실행 결과를 기록했습니다. | 공개 의존성 업데이트 |
| S5 | Workshop 원격 엔드포인트 | 루프백이 아닌 HTTP 엔드포인트는 전송 암호화 없이 프롬프트와 응답을 보낼 수 있었습니다. | 중간 | CWE-319 | 이제 도우미는 localhost/루프백을 제외한 경우 HTTPS를 요구합니다. 집중 단위 테스트와 Windows 엔드포인트 정책 사례 7개가 통과했습니다. 원격 엔드포인트 요청은 전송하지 않았습니다. | 이 PR에서 수정됨 |

비식별 처리한 스캔은 로컬 참조 6개와 희소 작업 트리를 모두 대상으로 했습니다. 스캔 당시 브랜치에만 있는 커밋 7개를 검사했지만, Git 객체 2,785개가 누락되어 전체 기록 검사가 끝나기 전에 중단되었습니다. 희소 체크아웃에서 제외된 파일과 무시된 작업 트리 파일은 스캔하지 않았습니다. 이후 후속 변경 사항은 변경된 파일에 한해 Gitleaks로 별도 스캔했으며 일치 항목이 없었습니다. 체크아웃은 얕은 클론이 아니며 `origin/main`에서 접근 가능한 커밋은 656개지만, 이것이 완전한 비밀 정보 스캔 범위를 의미하지는 않습니다. 과거 발견 사항은 비공개 검증이 필요합니다. 비공개 권고/보고 엔드포인트를 사용할 수 없어 보고서를 제출하지 않았습니다. 코디네이터는 Dependabot 알림 및 보안 업데이트, 비밀 정보 스캔, 푸시 보호가 활성화되어 있다고 확인했습니다. 열린 비밀 정보 스캔 알림은 반환되지 않았습니다. 별도의 비공개 의존성 알림 세부 정보는 계속 비공개이며, 해당 버전은 변경하지 않았습니다. 공개 RAGAS 권고와 상류 v0.4.4 릴리스의 수정 사항은 S4에 문서화되어 있습니다. 이는 모든 의존성이나 샘플이 안전하다는 주장이 아닙니다. `pip-audit`, `npm audit`및 .NET 취약성 검사는 완료되지 않았습니다. 확인한 워크플로 집합에서는 CodeQL 워크플로를 찾지 못했지만, PR의 CodeQL 상태 검사는 통과했습니다. 자격 증명 값이나 위치는 여기에 재현하지 않았습니다.

읽기 전용 집중 코드 검토에서 S5를 확인했습니다. 현재 소스 변경 사항은 HTTPS 요구 사항을 적용하며, 회귀 테스트와 Windows 엔드포인트 정책 사례 7개가 통과했습니다. 원격 엔드포인트 요청은 전송하지 않았으며 최종 완화 조치는 독립적으로 재검토되지 않았습니다. 과거 일치 항목과 불완전한 의존성 감사는 해결되지 않은 상태입니다.

## 6단계: 신규 발견 사항 분류

| ID | 모듈 또는 경로 | 발견 사항 | 범주 / 레이블 | 심각도 | 결정 | 연결된 이슈 또는 PR |
|---|---|---|---|---|---|---|
| T1 | 영어 문서 및 Workshop 노트북 | 오래된 Foundry Local CLI 명령 및 고정 엔드포인트 가정 | 콘텐츠 오류 / `documentation` | 높음 | 이 브랜치에서 수정; 나머지 구 SDK/API 사용은 집중 후속 조치가 필요 | #214는 Module06과 관련 있음; 대부분의 경로와 직접 일치하는 항목은 없음 |
| T2 | Module02 및 소개 | 잘못된 모델 식별자, 지원되지 않는 모델에 대한 주장, 출처가 없는 정량적 주장 | 콘텐츠 오류 / `documentation` | 중간–높음 | 수정 적용; 불확실한 주장은 단서를 달거나 제거함 | 확인된 항목 없음 |
| T3 | Workshop/스크립트 | 검증 스크립트에 구문/가져오기/상태/출력 처리 결함이 있었음 | 작동하지 않는 샘플 / `bug` | 중간 | 이 브랜치에서 수정; 검증기 8개 통과/8 | 확인된 항목 없음 |
| T4a | Module08 샘플 01–07 및 09–10 | Foundry Local Python SDK 호출이 선언된 의존성 버전과 일관되게 일치하지 않음 | 작동하지 않는 샘플 / `bug` | 높음 | 승인된 이슈 제출 [#219](https://github.com/microsoft/edgeai-for-beginners/issues/219); 지원 버전을 문서화하고 영향을 받는 샘플을 마이그레이션하거나 버전을 고정합니다. | 직접 일치 항목 없음; #214는 번역 보고서에 관한 이슈 |
| T4b | WorkshopForAgentic 1–3막 | Agent Framework 및 Ollama 예제에서 일관되지 않거나 오래된 API와 의존성을 사용함 | 작동하지 않는 샘플 / `bug` | 높음 | 승인된 이슈 제출 [#223](https://github.com/microsoft/edgeai-for-beginners/issues/223); 엔드투엔드 지원을 주장하기 전에 패키지 버전, API, 설정 안내를 일치시킵니다. | 확인된 항목 없음 |
| T5 | Module08 샘플 08 | 선언된 Electron 빌더 버전이 유효하지 않고, 잠금 파일이 없으며, README/스크립트 경로가 누락됨 | 작동하지 않는 샘플 / `bug` | 높음 | 승인된 이슈 제출 [#224](https://github.com/microsoft/edgeai-for-beginners/issues/224); 매니페스트와 참조 파일을 수정한 다음 설치를 검증합니다./빌드/테스트. | 확인된 항목 없음 |
| T8 | 의존성 | 비공개 알림 중 하나에 패치된 릴리스가 없음; 패키지/권고 세부 정보는 여기에 공개하지 않음 | 보안 / 비공개 | 낮음 (알림 메타데이터) | 관리자용 기록; 상류 수정 사항이 없어 버전을 변경하지 않았습니다. | 비공개 Dependabot 알림 |
| T6a | Module01 | 플랫폼 및 추론 예제에 지원되지 않거나 오래된 API 사용이 포함됨 | 콘텐츠 오류 / `documentation` | 중간–높음 | 승인된 이슈 제출 [#218](https://github.com/microsoft/edgeai-for-beginners/issues/218); 실행 가능한 코드 조각을 공식 참조 문서와 대조합니다. | 확인된 항목 없음 |
| T6b | Module04 | 최적화 프레임워크 명령, 플래그 및 패키지 추가 기능의 검증과 수정이 필요함 | 콘텐츠 오류 / `documentation` | 높음 | 승인된 이슈 제출 [#222](https://github.com/microsoft/edgeai-for-beginners/issues/222); 각 프레임워크 안내를 검증하고 지원되지 않는 단계를 업데이트합니다. | #210은 별도의 하드웨어 안내 개선 사항 |
| T6c | Module05 | 증류 및 미세 조정 예제에 지원되지 않는 Azure ML/Olive 진입점 또는 검증되지 않은 구성이 포함됨 | 콘텐츠 오류 / `documentation` | 중간–높음 | 승인된 이슈 제출 [#220](https://github.com/microsoft/edgeai-for-beginners/issues/220); Azure ML 호출 패턴을 수정하고 Olive CLI 패턴을 공식 문서와 대조했지만, 제공 항목 선택 및 다른 구성은 추가 검증이 필요합니다. | 확인된 항목 없음 |
| T6d | Module06 | Agent Framework, 함수 호출 및 MCP 예제의 API/버전 검증이 필요함 | 콘텐츠 오류 / `documentation` | 높음 | 승인된 이슈 제출 [#221](https://github.com/microsoft/edgeai-for-beginners/issues/221); 최신 공식 참조 문서에 맞춰 예제와 전송 용어를 업데이트합니다. | #214는 번역 보고서와 관련 있음; #211은 별도의 MCP 리소스를 제안함 |
| T7 | 제한된 보안 발견 사항 | 민감한 데이터와 일치할 가능성이 있어 비공개 검증이 필요함; 세부 정보는 공개하지 않음 | 보안 / 비공개 | 검증 대기 중으로 미할당 | 비공개 보고가 필요함; 엔드포인트를 사용할 수 없어 보고서를 제출하지 않았습니다. | 공개 이슈 없음/PR |

Fleet PR #226, 이슈 218을 처리하며 Module01에서 확인한 내용은 색인된 발췌문으로만 벤더 문서를 검토했습니다. 하드웨어 실행은 불가능했고 여러 벤더 사이트에 접근할 수 없었으며, 자동 비밀 정보 스캔과 CodeQL도 사용할 수 없어 추가된 텍스트를 수동으로 검사했습니다. 이는 하드웨어 검증이나 자동 보안 #코드 스캔 범위가 확보되었음을 입증하지 않습니다. 이후 헤드/는 업데이트된 Python `268fd9f2d00835a165d51783aa0ae7200677db17` 및 .NET 필수 구성 요소와 SDK/CPU API 검사만 포함한 CLI 안내를 보고합니다. TensorRT GPU, Apple Metal, Qualcomm/NPU 검증은 실행하지 않았습니다. 또한 Olive 0.13.0 가져오기 실패에 대한 조건부/해결 방법도 문서화합니다. `opentelemetry-sdk<1.46` Olive 0.13.0 가져오기 실패에 대한 해결 방법을 문서화합니다.

별도로 스택된 PR의 추가 근거는 이 PR 또는 해당 기반의 근거가 아닙니다. Fleet PR [#227](https://github.com/microsoft/edgeai-for-beginners/pull/227) (Module05의 헤드는 `6adbac677ed383566eae997e78607048e378336c`) Azure SDK 가져오기와 오프라인 작업 구성을 보고하고, Olive 0.13.0 플래그/추가 기능 및 펜스 코드 구문을 검증했습니다. 클라우드 학습, GPU 미세 조정, 모델 다운로드 또는 ONNX 변환은 실행하지 않았습니다. 증류 API는 여전히 실험 단계이며, 8개월 이내에 해당하는 클라우드 모델 사용 중단 날짜는 확인되지 않았습니다. Fleet PR [#228](https://github.com/microsoft/edgeai-for-beginners/pull/228) (Module06은) 공식 SDK 참조 자료의/시그니처, Python 구문, 계산기/엔터프라이즈 모의 객체, 실제 MCP 2.3.0 루프백 왕복 테스트를 보고했습니다. 실시간 모델 추론이나 전용 자동 비밀 정보 스캔, 검토 또는 CodeQL 스캔은 실행하지 않았습니다. #214의 영어 목차는 이미 올바르게 연결됩니다. #228은 번역을 건드리지 않고 누락된 펜스와 계산기를 수정합니다. 이러한 검증은 각기 독립된 스택 PR에만 적용됩니다.

Fleet PR [#229](https://github.com/microsoft/edgeai-for-beginners/pull/229) (Module08/샘플/08 Electron의 헤드는 `2caa3987571bc1bc328e3ef4f3b76cb20ad3b46d`) 격리된 테스트 9개, 기존 Node 구문 검사, JSON/경로 검사, 의존성 메타데이터 검사 8개를 보고합니다. npm을 실행하거나 애플리케이션을 시작하거나 잠금 파일을 생성하지 않았으며, Windows 설치, 추론, 패키징 또는 실제 카탈로그도 검증하지 않았습니다. 카탈로그/사이트 DNS를 사용할 수 없어 게시된 SDK 2.5.0 인터페이스만 확인했습니다. Fleet PR [#230](https://github.com/microsoft/edgeai-for-beginners/pull/230) (WorkshopForAgentic의 헤드는 `58a34022e1bd1cb2d071cac6f2bfadfd80f61485`) 패키지 설치, API 시그니처, 컴파일 및 모의 노트북 승인 테스트 7개를 보고합니다. 엔드투엔드 Ollama, DevUI, 웹 검색 또는 오디오 흐름이나 전용 권고, 비밀 정보, 검토 또는 CodeQL 스캔은 실행하지 않았습니다. 이후 헤드/커뮤니티 VibeVoice-7B 경로를 공식 경로로 대체하고 `2532c0d06178ed1a6ddbed40e07060a01b948ba3` 21.5초 길이의 2인 음성 CPU 클립을 보고합니다. 전체 에피소드, GPU `microsoft/VibeVoice-Realtime-0.5B` MPS 및 청취 가능한 고지 확인은 검증되지 않은 상태입니다. 이러한 검증은 각기 독립된 스택 PR에만 적용됩니다./MPS 및 청취 가능한 고지 확인은 검증되지 않은 상태입니다. 이러한 검증은 각기 독립된 스택 PR에만 적용됩니다.

Fleet PR [#231](https://github.com/microsoft/edgeai-for-beginners/pull/231), 문제 #222를 다섯 가지 Module04 워크스루를 통해 다루고 다음을 대상으로 하는 `content-validation/2026-12-12`, Linux에서 다음의 성공을 보고합니다:/Python 3.12 OpenVINO/NNCF 합성 CPU 양자화 및 압축, 그리고 QNN ONNX 준비 및 참조 추론. 또한 Python 구문 검사 21건, Bash 구문 검사 53건, JSONL 구문 검사 1건, 릴리스된 Olive 패키지의 플래그 및 MLX 파서 검사, GenAI API 검사 결과도 보고합니다. 네이티브 llama.cpp 빌드, 전체 모델 내보내기/생성, Metal/GPU/NPU/QNN SDK 실행은 수행하지 않았으며, 가중치도 다운로드하지 않았습니다. Olive 소스는 404를 반환했고 Qualcomm 직접 다운로드도 실패하여, 릴리스된 패키지 및 공식 검색 결과를 근거로 사용했습니다. 관리형 검토, CodeQL, 비밀 정보 검사 및 보안 권고 도구를 사용할 수 없어 로컬 패턴 검사와 `pip check` 를 통과했습니다. 이는 별도의 플릿 근거이며 다음에 대한 검증은 아닙니다: #225. 병합하거나 종료한 항목은 없습니다.

위의 공개 이슈 7건은 사용자가 드라이런 계획을 승인한 후 등록했습니다. 각 이슈에는 기존 버그 보고서 템플릿과 기존 `bug` 또는 `documentation` 라벨을 사용했습니다. 제한된 보안 발견 사항은 공개적으로 등록하지 않았습니다.

## 7단계: 콘텐츠 업데이트 범위

모든 강의를 다시 작성하기보다는 확인된 신뢰도 높은 수정 사항에 집중했습니다. 모듈 README에는 아직 일관된 개요/목표/사전 요구 사항/설정/실행/문제 해결/보안/다음 단계 구조가 모두 갖춰져 있지 않으며, 여러 코드 샘플이 현재 패키지와 호환되지 않습니다. 번역은 수정하지 않았습니다. `CHANGELOG.md` 이 검토의 업데이트 내용을 기록합니다.

## 8단계: 전달 차단 요소 및 권장 다음 단계

- 제한된 검사에서 발견된 일치 항목을 비공개로 확인하세요. 유효한 자격 증명이라면 이를 교체하고 기록 내역을 수정할 필요가 있는지 평가하세요. 비공개 보고서는 제출하지 않았으며, 필요한 Git 객체를 사용할 수 없어 전체 기록에 대한 검사는 완전하지 않습니다.
- Module08 또는 Workshop의 엔드투엔드 호환성을 주장하기 전에 현재 Foundry Local SDK 불일치를 해결하세요.
- Electron 샘플의 종속 항목 매니페스트를 수정하고/잠금 파일과 참조된 누락 파일을 복구한 다음 단위 테스트와 빌드 검사를 실행하세요.
- WorkshopForAgentic을 현재 Agent Framework/및 Ollama API로 포팅하고 승인 게이트를 포함해 Act 1–3을 실행하세요.
- 검증되지 않은 Module01/04/05/06 API 코드 조각을 개념 설명으로 대체하거나 명시적으로 표시한 다음, 접근 가능한 공식 출처를 통해 검증하세요.
- 환경이 준비된 곳에서 노트북 실행 및 종속성 감사를 수행하고, Windows 전용 및 GPU/NPU 샘플을 지원되는 하드웨어에서 검증하세요.
- 관리자 권한으로 Dependabot, 비밀 정보 검사 및 CodeQL 설정을 살펴보세요. 저장소 소유자가 정책을 결정한 후에만 CodeQL을 추가하세요.
- 별도의 비공개 종속성 알림을 관리자와 검토하세요. 지원되는 완화 방법 없이 해당 요구 사항을 변경하지 마세요.
- 이 보고서는 검토 PR과 함께 제공됩니다. 위에 명시한 엔드투엔드 및 비공개 후속 조치의 제약 사항은 여전히 유효하며 관리자의 주의가 필요합니다.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->