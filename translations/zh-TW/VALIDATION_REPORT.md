# EdgeAI 初學者驗證報告

| 審查明細 | 值 |
|---|---|
| 審查日期 | 2026-12-12 |
| 儲存庫 | `microsoft/edgeai-for-beginners` |
| 基底 | `main` 於 `712511ebec6d13090b7fb80a4d097a1d13512af0` |
| 分支 | `content-validation/2026-12-12` |
**範圍:** 僅限英文原始碼；根目錄 `translations/` 與 `translated_images/` 不包含。

## 執行摘要

- 修正了多項過時的 Foundry Local CLI 範例與固定連接埠假設、模型系列主張、課程時長不一致，以及 Workshop 驗證指令碼缺陷。
- 目前的後續修補程式保留可見的空白/截斷警告，並套用 Qwen3 文件記載的 `/no_think` 切換，將有界的 512 個 token 最小值套用至先前遭截斷的兩條預設路徑。在 `8c8920e222565fbb460c7a77aeffbb75e7e34f65` 執行的精確原始碼 Windows 重新測試中，兩條路徑皆傳回非空內容，並具有 `finish_reason=stop` 。這僅驗證了原始的兩條來源流程，並未驗證完整範例或筆記本的執行；也無法據此判定先前回應遭截斷的原因。
- Workshop 現在將 RAGAS 固定為 0.4.4，以因應 CVE-2026-6587。公開的 GHSA 未列出已修補版本，但上游 0.4.4 版的發行說明明確聲稱已修正；獨立的 Python 3.12 安裝、 `pip check`，以及範例中舊版指標/API 的匯入檢查皆已通過。未執行完整的 RAG 評估或模型推論。
- Python 編譯、Workshop 驗證、筆記本 JSON 剖析，以及筆記本程式碼儲存格的靜態語法檢查皆已通過。Workshop 驗證通過 8/個樣本中的 8 個；目前的 Workshop 測試套件有 12/12.
- 先前的 Windows 執行曾在 Workshop session01/05/06 與 Module08 sample02 中觀察到空白回應。 `f2c75e...` 重新測試確認，選取的 Workshop session01/05/06-pipeline 回應並非空白，但仍記錄到 Module08 sample02 串流為空，以及路由器摘要受到長度限制。在 `8c8920e...`，原始的 Module08 sample02 串流路徑傳回 565 個可見字元，而原始的 Workshop session06 摘要路徑傳回 785 個字元；兩者皆使用來源提供的 `/no_think`, `max_tokens=512`, `finish_reason=stop`，且沒有警告。這些測量結果無法判定先前輸出的成因。
- 在精確的 head `d51dcacfb0b8af01ca208cfc5aa2dfa316745c22` 上進行的目標 Windows 檢查，通過了修正後的 session04 筆記本設定與本機推論斷言；這不代表筆記本已完整執行。
- 使用 Foundry Local SDK 2.5.0 進行的獨立 Windows 冒煙測試，通過了處理程序內聊天/串流與 localhost HTTP 聊天/SSE，使用目前的 `qwen3-0.6b` 目錄別名。此測試未驗證課程範例的端對端流程。
- 曾嘗試在前一個 PR 修訂版上無頭執行 13 個筆記本；沒有任何一個完成端對端執行。失敗皆停在缺少設定、SDK 匯入、相依性、缺少 helper 匯入，或測試框架防護條件處。
- Ollama、Agent Framework、雲端、GPU/NPU 與完整筆記本執行仍未驗證。由於缺少鎖定檔，Electron 應用程式也無法乾淨安裝。
- 將 Module08 與 Workshop 範例從舊版 Foundry Local Python API 移轉至 SDK 2.5.0，對齊 OpenAI 需求，在讀取選用 Web 服務的端點前明確啟動該服務，並修正 Workshop 路由器匯入。針對更新後 head 的有限 Windows 檢查確認 helper 與數個範例流程正常；其餘限制記錄於第 4 階段。
- 以 Microsoft Foundry 指引取代 GitHub Models 指引，並從部署範例中移除未經驗證的雲端模型 ID。除非公開生命週期證據證明確切的 GA 模型/版本/方案/區域在 2027-08-12 之前不會遭到棄用，否則雲端範例仍僅為佔位內容；僅有較晚的退役日期並不足夠。
- 使用者確認，嚴格的八個月門檻要求明確證據，證明雲端方案在 2027-08-12 之前不會遭到棄用。未驗證任何確切且符合條件的 GA 方案；已評估的候選項目無法證明符合該期限，因此不推薦任何具體的雲端模型，部署 ID 仍保留為佔位內容。
- 已遮蔽的秘密掃描在可存取的歷史記錄中發現可能含有敏感資料的比對結果；其有效性尚未確認，且不公開細節。由於部分複製內容缺少 Git 物件，所有參照的掃描並不完整，因此本報告不聲稱涵蓋完整歷史記錄。
- 2026-12-13 的 SDK 與 API 更新確認 Foundry Local SDK、OpenAI Python、RAGAS 和 Chainlit 的固定版本皆為最新版本。也更新了其他過時的固定版本，並移轉已棄用的 RAGAS、LangChain 與 Semantic Kernel 用法。已移轉的 Session 2 RAGAS 範例與筆記本，使用快取的 CPU 替代模型完成端對端執行；詳情與限制請見第 3 與第 4 階段。

## 目前 PR 的就緒狀態 (2026-12-13)

本報告更新前審查的程式碼修訂版為 `8a1c7141e387d72739bcbd66eac807229780a9d8`；該修訂版的六項 GitHub 檢查皆已通過：Analyze (動作)、Analyze (javascript-typescript)、Analyze (python)、CodeQL、license/cla 與 lint-markdown-cli。僅含報告的提交將 PR head 更新為 `124a8368b75ba70df2530b2725d10c6ad82966e8`。該提交後最近一次檢查中，license/cla 已通過，Analyze (動作)、Analyze (javascript-typescript)、Analyze (python)與 lint-markdown-cli 尚待執行，且 CodeQL 尚未回報結果。

歷史上的精確 SHA 證據，未在目前 head 重新測試：在 `8c8920e222565fbb460c7a77aeffbb75e7e34f65`，Windows 重新測試各以一次請求測試了原始的兩條預設路徑。Module08 sample02 串流傳回 565 個可見內容字元，Workshop session06 路由器摘要傳回 785 個字元。兩個請求皆使用 `max_tokens=512`、由來源加入的 `/no_think` 切換， `finish_reason=stop`沒有警告，且以 0 結束。未使用任何測試框架提示或選項覆寫。這些結果僅適用於 `8c8920e` ；無法據此證明在 `8a1c714` 重新測試了任一預設路徑，或完整範例/筆記本執行已通過。

**建議:** 讓 PR #225 保持草稿狀態。六項已通過的檢查適用於經審查的程式碼修訂版 `8a1c714`，而非後續僅含報告的提交。上述兩項預設路徑執行時的測量結果屬於歷史紀錄，無法證明目前 head 的行為。完整範例/筆記本是否完成，以及先前遭截斷的原因仍未驗證。其他生命週期、平台、相依性與安全性後續事項如下所述；在維護者審查前，不建議合併。

## 儲存庫清單

以下日期是透過路徑範圍 `git log` 查詢從已擷取的 `origin/main` (656 個可連線提交中取得的最新提交日期；此簽出並非淺層複製)。每個日期僅適用於該列的路徑或路徑群組，不代表儲存庫基準日期。此簽出使用 blob-filtered 部分複製；缺少物件使秘密掃描不完整，但未妨礙這些路徑日期查詢。 `N/A` 表示不適用。「找不到測試」是結構性觀察結果，並不表示程式碼已執行。

| 路徑 | 類型 | 語言或執行階段 | 相依性檔案 | 有測試嗎？ | 最後提交日期 |
|---|---|---|---|---|---|
| `README.md`, `introduction.md`, `STUDY_GUIDE.md`, `CHANGELOG.md`, `AGENTS.md`, `SECURITY.md`, `CODE_OF_CONDUCT.md`, `SUPPORT.md` | 文件 | Markdown | 未發現 | 未找到相關測試 | 2026-09-16 |
| `.env`, `.gitignore` | 設定 | 環境變數、Git | 否/適用 | 否/適用 | 2025-10-28 |
| `.github/dependabot.yml` | 設定 | YAML / Dependabot | 否/適用 | 否/適用 | 2026-08-21 |
| `.github/workflows/` | CI | YAML / GitHub Actions | 工作流程專用 | GitHub Actions 檢查；包含 Markdown CLI lint | 2026-11-02 |
| `.github/ISSUE_TEMPLATE/ISSUE_TEMPLATE.md`, `bug_report.md`, `feature_request.md`, `PULL_REQUEST_TEMPLATE.md` | 設定 | Markdown / GitHub 範本 | 否/適用 | 否/適用 | 2025-09-18 |
| `Module01/README.md`, `01.EdgeAIFundamentals.md`, `02.RealWorldCaseStudies.md`, `03.PracticalImplementationGuide.md`, `04.EdgeDeployment.md` | 文件 | Markdown；範例涵蓋多種執行階段 | 未發現 | 未找到相關測試 | 2025-10-18 |
| `Module02/README.md`, `01.PhiFamily.md`, `02.QwenFamily.md`, `03.GemmaFamily.md`, `04.BitNETFamily.md`, `05.mumodel.md`, `06.phisilica.md` | 文件 | Markdown；模型系列範例涵蓋多種執行階段 | 未發現 | 未找到相關測試 | 2025-10-01 |
| `Module03/README.md`, `01.SLMAdvancedLearning.md`, `02.DeployingSLMinLocalEnv.md`, `03.DeployingSLMinCloud.md` | 文件 | Markdown；本機與雲端範例 | 未發現 | 未找到相關測試 | 2025-10-24 |
| `Module04/README.md`, `01.Introduce.md`, `02.Llamacpp.md`, `03.MicrosoftOlive.md`, `04.openvino.md`, `05.AppleMLX.md`, `06.workflow-synthesis.md`, `07.QualcommQNN.md` | 文件 | Markdown；llama.cpp、Olive、OpenVINO、MLX、QNN | 未發現 | 未找到相關測試 | 2025-10-30 |
| `Module05/README.md`, `01.IntroduceSLMOps.md`, `02.SLMOps-Distillation.md`, `03.SLMOps-Finetuing.md`, `04.SLMOps.Deployment.md` | 文件 | Markdown；SLMOps 範例 | 未發現 | 未找到相關測試 | 2025-07-21 |
| `Module06/README.md`, `01.IntroduceAgent.md`, `02.FunctionCalling.md`, `03.IntroduceMCP.md` | 文件 | Markdown；代理程式與 MCP 範例 | 未發現 | 未找到相關測試 | 2025-10-30 |
| `Module07/README.md`, `aitoolkit.md`, `foundrylocal.md`, `windowdeveloper.md` | 文件 | Markdown；AI Toolkit、Foundry Local、Windows | 未發現 | 未找到相關測試 | 2025-10-21 |
| `Module08/README.md`, `Module08/requirements.txt` | 文件 / 設定 | Markdown、Python 相依性 | `Module08/requirements.txt` | 未找到相關測試 | 2026-03-26 |
| `Module08/samples/01/` (`README.md`, `chat_quickstart.py`, `chat_quickstart.ipynb`) | 範例 / 筆記本 | Python、Jupyter | `Module08/requirements.txt` 共用 | 未找到範例專屬測試 | 2025-09-23 |
| `Module08/samples/02/` (`README.md`, `sdk_quickstart.py`, `sdk_quickstart.ipynb`) | 範例 / 筆記本 | Python、Jupyter | `Module08/requirements.txt` 共用 | 未找到範例專屬測試 | 2025-09-23 |
| `Module08/samples/03/` (`README.md`, `list_and_bench.cmd`, `list_and_bench.sh`) | 範例 | Windows 命令檔、shell | 未發現 | 否 | 2025-10-01 |
| `Module08/samples/04/` (`README.md`, `app.py`, `chainlit.md`, `.chainlit/config.toml`, `chainlit_app.ipynb`, `open-webui-guide.md`, `webgpu-demo/`) | 範例 / 筆記本 / 設定 / 文件 | Python、Chainlit、HTML、JavaScript | `Module08/requirements.txt` 共用；WebGPU 相依性清單不明確 | 未找到範例專屬測試 | 2025-10-01 |
| `Module08/samples/05/` (`README.md`, `agents/`, `multi_agent_orchestration.ipynb`) | 範例 / 筆記本 | Python、Jupyter | `Module08/requirements.txt` 共用 | 未找到範例專屬測試 | 2025-09-24 |
| `Module08/samples/06/` (`README.md`, `router.py`, `model_router.ipynb`) | 範例 / 筆記本 | Python、Jupyter | `Module08/requirements.txt` 共用 | 未找到範例專屬測試 | 2025-10-01 |
| `Module08/samples/07/` (`README.md`, `api_client.py`, `examples/basic_usage.py`, `examples/streaming.py`) | 範例 | Python | `Module08/samples/07/requirements.txt` | 未找到範例專屬測試 | 2025-09-23 |
| `Module08/samples/08/` (`README.md`, `electron.js`, `package.json`, `__tests__/external-links.test.js`) | 範例 / 設定 | JavaScript、Node.js、Electron | `Module08/samples/08/package.json` | 有；external-links 測試 | 2026-12-12 |
| `Module08/samples/09/` (`README.md`, `agentic_system/`) | 範例 | Python | `Module08/samples/09/requirements.txt` | 未找到範例專屬測試 | 2025-09-23 |
| `Module08/samples/10/` (`README.md`, `examples/basic_tools.py`) | 範例 | Python | `Module08/samples/10/requirements.txt` | 未找到範例專屬測試 | 2025-09-23 |
| `Workshop/samples/session01/` (`chat_bootstrap.py`) | 範例 | Python | `Workshop/requirements.txt` 共用 | 共用驗證/冒煙測試指令碼；沒有個別工作階段的測試檔案 | 2025-10-28 |
| `Workshop/samples/session02/` (`rag_eval_ragas.py`, `rag_pipeline.py`) | 範例 | Python | `Workshop/requirements.txt` 共用 | 共用驗證/冒煙測試指令碼；沒有個別工作階段的測試檔案 | 2025-10-28 |
| `Workshop/samples/session03/` (`benchmark_oss_models.py`) | 範例 | Python | `Workshop/requirements.txt` 共用 | 共用驗證/冒煙測試指令碼；沒有個別工作階段的測試檔案 | 2025-10-28 |
| `Workshop/samples/session04/` (`model_compare.py`) | 範例 | Python | `Workshop/requirements.txt` 共用 | 共用驗證/冒煙測試指令碼；沒有個別工作階段的測試檔案 | 2025-10-28 |
| `Workshop/samples/session05/` (`agents_orchestrator.py`) | 範例 | Python | `Workshop/requirements.txt` 共用 | 共用驗證/冒煙測試指令碼；沒有個別工作階段的測試檔案 | 2025-10-28 |
| `Workshop/samples/session06/` (`models_pipeline.py`, `models_router.py`) | 範例 | Python | `Workshop/requirements.txt` 共用 | 共用驗證/冒煙測試指令碼；沒有個別工作階段的測試檔案 | 2025-10-28 |
| `Workshop/notebooks/session01_chat_bootstrap.ipynb`, `session02_rag_pipeline.ipynb`, `session02_rag_eval_ragas.ipynb`, `session03_benchmark_oss_models.ipynb`, `session04_model_compare.ipynb`, `session05_agents_orchestrator.ipynb`, `session06_models_router.ipynb`, `session06_models_pipeline.ipynb` | 筆記本 | Jupyter / Python | `Workshop/requirements.txt` 共用 | 共用指令碼；未找到筆記本專屬測試套件 | 2025-11-18 |
| `Workshop/` 指南/設定 (`Readme.md`、Session01–Session06 指南、快速入門、疑難排解、 `.env.example`, `ENV_CONFIGURATION.md`、快速參考) | 文件 / 設定 | Markdown、環境設定 | `Workshop/requirements.txt` | N/A | 2026-10-10 |
| `Workshop/scripts/` (`lint_markdown_cli.py`, `validate_samples.py`, `test_samples.py`, `export_benchmark_markdown.py`) 與 `Workshop/tests/smoke.py` | 範例 / 驗證指令碼 | Python | `Workshop/requirements.txt` | 有；存在驗證、測試和冒煙測試指令碼 | 2025-10-28 |
| `WorkshopForAgentic/README.md`, `md/01.BuildAIAgentWithSLM.md`, `md/02.AIAgentOrchestrationAndWorkflows.md`, `md/03.Multi-SpeakerPodcastGenerationWithVibeVoice.md` | 文件 | Markdown | 共用 `code/Installations/requirements.txt` 程式碼 | 未找到文件測試 | 2026-01-04 |
| `WorkshopForAgentic/code/01.BasicAgent/00.BasicAgent-agent.ipynb`, `01.BasicAgent-tools.ipynb`, `02.BasicAgent-reasoning.ipynb`, `03.BasicAgent-websearch.ipynb` | 筆記本 | Jupyter / Python | `WorkshopForAgentic/code/Installations/requirements.txt` 共用 | 未找到測試 | 2026-01-18 |
| `WorkshopForAgentic/code/02.Workflow-MultiAgent/` (`01.AgentDevUI`, `02.WorkflowDevUI`, `03.Application` 代理程式/工作流程模組和 README) | 範例 / 設定 / 文件 | Python；資產清單未確認 UI 執行階段 | `WorkshopForAgentic/code/Installations/requirements.txt` 共用； `.env` 存在設定檔 | 未找到測試 | 2026-01-18 |
| `WorkshopForAgentic/code/03.GenerationAudio/` (`run_vibe_voice.sh`, `demo.wav`) 與 `code/Installations/requirements.txt` | 範例 / 設定 | Shell 和音訊產物；資產清單未確認執行階段 | `WorkshopForAgentic/code/Installations/requirements.txt` | 未找到測試 | 2026-01-04 |

未找到獨立的課程範本資料夾、專用測驗應用程式或存放庫本機分類/撰寫技能。翻譯政策透過 Co-op Translator 自動執行；未編輯根目錄中產生的翻譯目錄。

## 第二階段：議題與提取要求

初步試跑發現兩個尚未解決的議題、前 90 天內沒有已關閉的議題，以及四個尚未解決的社群 PR (沒有 Dependabot PR)。未發現重複議題。所有項目起初都沒有標籤和指派對象。四個 PR 的 CLA 檢查皆通過，但未顯示其他必要檢查，而且 GitHub 回報 `UNSTABLE`；不建議合併。

### 議題

| # | 標題 | 模組 | 類別 / 嚴重性 | 狀態與重複項目 | 已採取的行動 |
|---|---|---|---|---|---|
| [#214](https://github.com/microsoft/edgeai-for-beginners/issues/214) | [zh-MO] 修正 Module06 Function Calling 教學中的目錄失效與無效企業版程式碼 | Module06 | 錯誤 / 內容錯誤；中 | 開啟；無重複項目；有相關 PR #215 隨後已關閉 | 已新增 `bug` 標籤並張貼核准的留言。為修正英文原始內容而保持開啟；請勿編輯產生的翻譯。 |
| [#210](https://github.com/microsoft/edgeai-for-beginners/issues/210) | 提案：為 Module 04 新增 llama.cpp 的 NXP i.MX 8M Plus 指南 | Module04 | 功能增強；嚴重性 N/A | 開啟；無重複項目；有相關 PR #212 | 已新增 `enhancement` 標籤並張貼核准的留言。保持開啟，等待維護者審查修訂後的 FRDM-i.MX95 範圍。 |

### 提取要求

| # | 標題 | 類型 | CI / 衝突 | 風險 | 已採取的行動 |
|---|---|---|---|---|---|
| [#215](https://github.com/microsoft/edgeai-for-beginners/pull/215) | [Module06] 修正 zh-MO Function Calling 教學，並在原始檔中補上程式碼區塊結尾標記 | 社群 | CLA 已通過；未顯示其他檢查；未回報衝突 | 修改了產生的翻譯檔案 | 已新增 `documentation`，張貼核准的翻譯政策留言，並依核准結果關閉。 |
| [#213](https://github.com/microsoft/edgeai-for-beginners/pull/213) | [Fix] Workshop 與 Module07：將失效的相對連結指向現有頁面 | 社群 | CLA 已通過；未顯示其他檢查；未回報衝突 | 包含巢狀翻譯路徑，產生政策不明確 | 已新增 `documentation` 並張貼核准的暫緩留言，等待維護者審查。 |
| [#212](https://github.com/microsoft/edgeai-for-beginners/pull/212) | 文件(module04)：新增 FRDM-i.MX95 實驗 | 社群 | CLA 已通過；未顯示其他檢查；未回報衝突 | 新增的硬體專屬實驗有兩個審查事項需要解決 | 已新增 `documentation` 並提交核准的要求變更審查。 |
| [#211](https://github.com/microsoft/edgeai-for-beginners/pull/211) | [Module06] 新增 MCP 記憶體與文件搜尋參考資料 | 社群 | CLA 已通過；未顯示其他檢查；未回報衝突 | 廠商專屬資源需要中立性審查 | 已新增 `documentation` 並張貼核准的暫緩留言。 |

沒有 PR 合併。沒有其他議題/本報告建議關閉 PR。

## 第三階段：內容調查結果與變更

### 已進行的變更

- 更新英文原始內容中的 Foundry Local CLI 範例與 linter。linter 不再拒絕文件記載的 `foundry model info`, `download`，以及 `unload` 指令；有效範例已恢復。端點指南使用由下列項目回報的端點： `foundry server status`.
- 從選定的 Module08 和 Workshop 範例中移除固定連接埠的備援設定。若需要手動指定端點，範例現在會要求學習者自行設定，而非默認假設某個連接埠。
- 修正或註明 Module02 中 Gemma、Qwen、Phi 系列和 Phi Silica 的名稱、大小、授權、內容長度、效能及 API 宣稱。
- 從簡介中移除缺乏支持或來源的效能與商業影響數據，並調整課程時數指引。Module08 的工作階段估計總計 28–38 小時，且範例工作時數有重疊。
- 修正 Workshop 驗證指令碼缺陷，並新增本機環境、認證資料和模型快取的忽略模式。
- 將 Module08 聊天應用程式的 Chainlit 需求更新為 2.12.0；靜態原始碼審查未發現使用變更後的 MCP 設定路徑。
- 將 Module08 和 Workshop 的 Python 範例與筆記本遷移至 Foundry Local SDK 2.5.0，該版本預設使用 `foundry_local_sdk` 套件和處理程序內推論。調整 OpenAI 需求，明確啟動選用的 Web 服務後再使用其繫結的 URL，對 HTTP 要求使用解析後的模型 ID，顯示要求失敗資訊，並修正 Workshop session06 路由器匯入路徑。
- 以 Microsoft Foundry 專案/用戶端指引和部署名稱佔位符，取代已退役的 GitHub Models 操作指南。範例要求確認確切的 GA 模型/版本/供應/區域生命週期；不會將較晚的退役日期視為較晚的棄用日期證明。
- 依據官方標籤頁面更新可執行的 Ollama 標籤，並新增警告：代管的 Phi-4 Managed Compute 供應項目會在雲端模型截止期限之前退役。本機/開放權重模型的可用性與雲端退役分開處理。
- 釐清 Chainlit 的全介面繫結屬於部署設定，必須搭配網路控制措施。
- 修正 Module07、Workshop 和 WorkshopForAgentic 英文指南中的過期相對連結。
- 根據官方來源重新核對宣告的 SDK 和套件： [PyPI](https://pypi.org/) 中繼資料以及 [Foundry Local v2.5.0 版本](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0) 於 2026-12-13 發布。Foundry Local SDK 2.5.0 (是最新版本，仍分類為 Alpha)；OpenAI Python 3.68.0、RAGAS 0.4.4 和 Chainlit 2.12.0 均為目前版本。Workshop 的版本固定值現採用支援 Python 3.11 的最新版本：datasets 5.2.0、NumPy 2.4.6、pandas 3.1.2、scikit-learn 1.9.1 和 Rich 15.0.0。NumPy 2.5 和 scikit-learn 1.10 需要 Python 3.12。Module08 `requests` 目前為 2.34.2。
- 將 Session 2 的 RAGAS 範例和筆記本遷移至 `ragas.metrics.collections` 並使用 `llm_factory`，因為 RAGAS 0.4.4 已將 `ragas.metrics` 執行個體標示為將於 v1.0 移除。將範例 10 的程式片段更新為 LangChain 1.x `create_agent` 以及 Semantic Kernel 的 `async_client` 和 keyword 引數。 `kernel.invoke` 從範例 09 `asyncio` 10 移除已棄用的/PyPI 回移植套件，以及未使用的 `langchain-community` 相依性。

### 仍待處理的重要調查結果

這些是靜態分析的調查結果；並非所有外部來源都能連線，且不確定的宣稱均有標示。

| 領域 | 調查結果 | 嚴重性 | 狀態 / 證據 |
|---|---|---|---|
| Foundry Local SDK | SDK 2.5.0 使用 `foundry_local_sdk`，需要 `openai>=2.24.0`，並透過 `Configuration.WebService`設定選用的 Web 服務；讀取繫結的 URL 前必須明確啟動該服務，而 HTTP 推論需要解析後的模型變體 ID，而非目錄別名。舊程式碼使用舊版匯入和版本固定值；範例 05/06 也會隱藏 404 錯誤並正常結束。 | 高 | 已實作 SDK 遷移、相依性調整、 `WebService` 設定、明確啟動、顯示要求失敗資訊，以及路由器路徑修正。 [標記為 SDK 2.5.0 的設定來源](https://github.com/microsoft/Foundry-Local/blob/releases/rel-2.5.0/sdk_v2/python/src/foundry_local_sdk/configuration.py) 確認了建構函式。前一個 PR head `f166b3b64beaa85dedb65a3b9a3702e1fd00e16c` 上的 Windows 證據確認了遷移問題；在 `e9febb0fe11e78186cc88ca80d44ff93ebb75acc` 上進行的有限 Windows 重新驗證確認了修正後的輔助函式和範例流程。剩餘的執行階段限制列於第四階段。 |
| Electron 範例 08 | `electron-builder@28.3.2` 不存在於 npm 中繼資料； `package-lock.json` 缺少，且 README/中的指令碼引用了範例目錄中不存在的路徑。 | 高 | 未解決。 `npm ci` 在沒有鎖定檔的情況下無法繼續；無法進行相依性安裝/或建置。 |
| WorkshopForAgentic | 多個範例使用過時的 Microsoft Agent Framework API 和較舊的 Ollama 用戶端參數；套件版本與執行階段需求不一致。 | 高 | 未解決；無法進行套件安裝，也無法執行 Ollama/DevUI 測試。 |
| Module01 | 靜態審查發現過時或不受支援的 PyTorch 量化、DirectML、OpenVINO、TensorRT、Qualcomm 和 Windows API 程式碼片段。 | 中至高 | 未解決。部分宣稱所依據的廠商文件無法連線；審查證據和信心程度記錄於原始碼稽核筆記。 |
| Module04 | Olive、OpenVINO、MLX 和 Qualcomm QNN 課程包含已棄用或不受支援的指令、旗標、套件額外項目和 API。 | 高 | 未解決；無法完整取得或執行目前的文件和相依項目。 |
| Module05 | Azure ML 範例使用了不受支援的 `DistillationJob` 建構模式；其他 Olive 命令與設定也需要檢視。 | 中高 | 已將 Azure ML 範例替換為文件所述的 SDK v2 `distillation()` API 與模型佔位符，因為沒有任何確切方案經過生命週期政策驗證。Olive 微調與 auto-opt 命令模式符合 [Olive 0.12.0 CLI 文件](https://microsoft.github.io/Olive/0.12.0/how-to/cli/cli-finetune.html)；其他自訂設定與資料集詳細資訊仍未經驗證。未執行任何 Azure 工作或 Olive 執行作業。 |
| Module06 | 部分 Agent Framework/MCP 範例與傳輸術語仍需檢視；尚未有任何雲端候選項目經過嚴格的停用前緩衝期驗證。 | 高 | 已更新 Foundry Local SDK 範例，DashScope 模型仍為佔位符。MCP/版本與其餘 Agent Framework 說明仍需驗證。 |
| 連結與來源 | 本機路徑檢查涵蓋 312 個內部 Markdown/筆記本連結與 7 個本機圖片路徑；修正相對連結後，沒有缺少目標。由於網路限制，標題錨點驗證，以及對許多 Learn、Hugging Face、Ollama、供應商和 MCP URL 的可靠檢查仍未完成。 | N/A | 不要因主機無法連線就推斷連結回應 404。請從能連上來源的網路重新檢查外部連結與標題錨點。 |

這些修正無法證明每個程式碼片段或執行階段都是最新的。下表將雲端退役承諾與本機/開放模型目錄的可用性分開列示；沒有退役日期不代表保證持續可用。

## 模型清單與生命週期

已於 2026-12-12 檢查英文文件、範例、筆記本與設定。雲端八個月截止日為 2027-08-12。已公告較早退役日期的託管 Phi-4 Managed Compute 方案，不建議用於新的雲端部署。其他雲端範例使用部署佔位符，而非選定的模型 ID。此外，也已檢查下列每個可執行 Foundry Local 別名在當前目錄快照中的狀態。目錄中有列出，只能證明該快照中的可用性，並不保證生命週期至少還有八個月。

| 仍在使用的模型名稱、別名與 ID | 供應商與用途 | 截至 2026-12-12 的可用性證據 | 生命週期與決策 |
|---|---|---|---|
| `Phi-4`, `Phi-4-mini-instruct`, `Phi-4-multimodal-instruct`, `Phi-4-reasoning` | Microsoft Foundry Managed Compute 方案；亦以本機/開放權重模型家族的形式討論 | [Microsoft Foundry 退役時程](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule)，檢查日期為 2026-12-12；本課程區分託管方案與本機權重 | 這四個託管方案列出的退役日期為 2027-01-17，早於截止日。此日期不適用於本機/開放權重副本。不要將這些託管方案用於新的雲端部署。 |
| `your-deployment-name` (包括先前的 `gpt-4` 範例)；Foundry 專案端點與 OpenAI 相容的資源端點 | Microsoft Foundry 雲端範例 | 目前的 Foundry 專案/用戶端與 OpenAI 相容端點指南，見 [Microsoft Learn](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/quickstart-github-models)，檢查日期為 2026-12-12 | 僅為佔位符；未選定任何雲端模型 ID。已確認嚴格的停用截止日，但未能驗證任何確切且符合資格的 GA 方案在 2027-08-12 前仍未停用。GitHub Models 已於 2026-07-30 退役；目前沒有可執行的 GitHub Models ID。 |
| `DASHSCOPE_MODEL` 使用 `qwen_dashscope` 供應商 | Alibaba Cloud Model Studio/Module06 中的 DashScope 範例 | 保留供應商設定；未硬編碼具體模型 ID。請參閱 [Alibaba Cloud Model Studio 停用時程](https://www.alibabacloud.com/help/en/model-studio/model-depreciation)，檢查日期為 2026-12-12 | 未驗證或選定任何特定模型。必須有明確的供應商生命週期證據，證明確切模型在 2027-08-12 前不會停用；僅有較晚的退役日期並不足夠。未發出任何雲端呼叫。 |
| Foundry Local 別名： `qwen3-0.6b`, `qwen3-1.7b`, `phi-4-mini`, `phi-3.5-mini`, `qwen2.5-0.5b`, `qwen2.5-1.5b`, `qwen2.5-7b`, `qwen2.5-14b`, `qwen2.5-coder-0.5b`, `qwen2.5-coder-7b`, `gpt-oss-20b`, `deepseek-r1-7b`, `mistral-7b-v0.2`；解析後的變體 `qwen3-0.6b-generic-cpu:4` | Microsoft Foundry Local SDK/CLI、本機推論範例 | 每個可執行別名都已比對至 [Foundry Local on Azure Local 目錄快照](https://github.com/Azure-Samples/foundry-local-model-catalog/blob/87fb51b3926b4e5c41520bfbc3419972cf91a228/MODEL_CATALOG.md)中非封存的聊天完成成品 (共 219 個項目)。Windows SDK 2.5.0 執行階段另列出 51 個模型，並解析 `qwen3-0.6b` 至 `qwen3-0.6b-generic-cpu:4`；其他別名未在該桌面執行階段上逐一查詢。 | Azure Local 快照確認的是目錄項目，並不代表每台裝置上的桌面 SDK 都可使用這些項目。未找到已發布的個別模型退役時程或八個月保證。僅在說明文字中出現的名稱包括 `Phi-4`、單獨的 `deepseek-r1`以及 `llama-3.2`; `phi-4-mini-cpu` 僅作為反面範例出現。這些名稱並未記載為可執行的 Foundry Local 別名。 |
| Ollama 本機標籤： `phi4-mini:3.8b`, `phi4-mini:3.8b-fp16`, `phi4-mini:3.8b-q8_0`, `phi4-mini:3.8b-q4_K_M`, `phi3.5:3.8b-mini-instruct-q5_K_M`, `qwen2.5:3b`, `qwen2.5:0.5b-instruct-q5_0`, `qwen2.5:7b-instruct-q4_K_M`, `nomic-embed-text:latest`, `llama3.2:1b-instruct-q4_K_M`, `llama3.2:3b-instruct-q4_K_M`, `codellama:7b-code-q4_K_M`, `codegemma:7b-code-q4_K_M`, `llama3.1:8b-instruct-q4_K_M`, `tinyllama:1.1b-chat-v0.6-q4_K_M`, `qwen3:8b`；說明文字中的/範例名稱包括 `phi3`, `gemma3`, `llama3`, `mistral`以及 `codellama` | Ollama 本機模型，出現在 Modules03/06 與 WorkshopForAgentic | 已檢查官方 [Ollama 標籤頁面](https://ollama.com/library) ，檢查日期為 2026-12-12；已將確切的 TinyLlama 標籤修正為目前列出的標籤。Linux 驗證環境無法直接擷取頁面。 | Ollama 的 [模型生命週期指南](https://docs.ollama.com/cloud/model-lifecycle)於 2026-12-12 檢查，指出雲端退役不影響本機模型，且未列出已排定的雲端退役。未公布個別標籤的退役日期；目前的程式庫清單並非生命週期保證。 |
| 自訂 Ollama Modelfile 名稱： `enterprise-assistant`, `enterprise-model`, `production-model`, `phi4-mini-reasoning`, `phi4-mini-coder`, `phi4-mini-fc:3.8b-fp16` | 使用者建立的本機名稱，不是上游模型 ID | 由英文範例中的本機 Modelfile 建立 | 上游退役日期不適用於使用者建立的名稱；請另行檢查底層模型與來源。 |
| Hugging Face/開放權重 ID： `microsoft/Phi-4-mini-instruct`, `microsoft/Phi-3-mini-4k-instruct`, `microsoft/Phi-3.5-mini-instruct`, `Qwen/Qwen2.5-1.5B-Instruct`, `Qwen/Qwen2.5-7B-Instruct`, `Qwen/Qwen2.5-0.5B-Instruct`, `Qwen/Qwen2.5-Coder-7B-Instruct`, `Qwen/Qwen2.5-Math-7B-Instruct`, `google/gemma-3-4b-it`, `google/gemma-3n-E2B-it`, `google/gemma-3-8b-it`, `microsoft/bitnet-b1.58-2B-4T`, `meta-llama/Llama-3.2-1B-Instruct`, `meta-llama/Llama-3.2-3B-Instruct`, `meta-llama/Llama-3.1-405B-Instruct`, `deepseek-ai/DeepSeek-V3`, `microsoft/DialoGPT-small`, `microsoft/DialoGPT-medium`, `mlx-community/Mistral-7B-Instruct-v0.3-4bit`, `mistralai/Mistral-7B-Instruct-v0.2`, `mistralai/Mistral-7B-v0.1`, `mlx-community/CodeLlama-7b-Instruct-hf-4bit`, `mlx-community/Phi-3-mini-4k-instruct-4bit`, `qwen/Qwen-7B-Chat`, `vibevoice/VibeVoice-7B`, `sentence-transformers/all-MiniLM-L6-v2`以及 `mnist-12` ONNX 模型 | 本機/Modules02–06、Module08、Workshop 與 WorkshopForAgentic 中的自我託管或瀏覽器範例 | 此存放庫引用了這些 ID；已於 2026-12-12 檢查官方 [Hugging Face 模型卡](https://huggingface.co/models) 及特定連結的模型卡（在可連線時）。有些模型主機無法直接擷取。 | 引用的模型卡中繼資料未列出已發布的退役日期。必須在使用時確認可用性；這並不代表保證至少還有八個月。 `vibevoice/VibeVoice-7B` 仍在此分支中引用；堆疊 PR #230 會以官方內容取代該實驗路徑 `microsoft/VibeVoice-Realtime-0.5B`. |

僅以家族說明、反面範例或使用者自訂 Ollama Modelfile 名稱出現的模型名稱，不視為選定的部署項目。未對任何雲端模型執行推論測試；亦未驗證雲端驗證是否可用。

### 雲端生命週期截止檢查

該 [Microsoft 官方退役時程](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) 區分了停用欄位與退役日期。候選項目 `gpt-4.1-nano` 版本 `2025-04-14` 在 [Foundry 模型目錄](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure)中列為 GA，而 [區域可用性表](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability) 列出其在 East US 2 提供 Global Standard。其生命週期欄位指出，停用日期為 **“不早於 2027-04-14”** ，退役日期為 **2028-04-13**. 退役日期晚於截止日，但最早公布的停用日期早於截止日；因此，這個候選項目無法證明模型到 2027-08-12 前仍未停用。依照使用者確認的政策，不選用此項目。部署名稱/與資源設定仍使用佔位符。

該 [退役時程](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) 將 `gpt-oss-120b` 版本 `1` 列為 GA，退役日期為 2027-09-15；然而 [Microsoft Foundry 模型目錄](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) 將此方案標示為 Preview。由於這些官方頁面對生命週期狀態的說法不一致，因此不將其列為建議項目。

### Foundry Local 別名目錄交叉檢查

2026-12-09 的 Azure Local 目錄快照包含英文來源清單中全部 13 個可執行 Foundry Local 別名目前可用的 CPU 聊天完成成品。此快照是 Foundry Local on Azure Local 的登錄/目錄參考資料；不保證每個成品都會出現在每台 Foundry Local SDK 2.5.0 桌面裝置上。實際執行階段的可用性仍取決於硬體/目錄。

| 可執行別名 | 列出的 CPU 模型變體 |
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

## 階段 4：範例與筆記本驗證

狀態會區分靜態驗證與實際執行階段測試。 `🔒` 表示因所需的本機服務、認證、硬體或平台而無法進行執行階段驗證。 `❌` 表示有文件記載的全新安裝/建置目前無法完成。

Windows 筆記本使用隔離程序執行並明確設定環境；完成隔離安裝後，略過筆記本中的套件安裝儲存格。驗證器未修改已儲存的 Foundry 設定或預設模型快取。

| 範例或筆記本群組 | 狀態 | 命令/證據與限制 |
|---|---|---|
| Module07 平台範例 | 🔒 需要平台驗證 | 此簽出版本中只有文件；未找到可供建置的 Windows 專案。Windows ML/在 Linux 上無法執行 Phi Silica。 |
| Module08 範例 01 | ✅ 目標成功與失敗路徑皆通過；筆記本待驗證 | 在確切的 Windows HEAD `ee9ac9d209f378f97c4fac184750bc6a25f20ccd`上，目標 HTTP 200 推論與結構化 404 處理皆正常結束。筆記本仍需要已設定的 HTTP 端點。 |
| Module08 範例 02 | ✅ 確切來源版本的預設串流案例通過；完整範例待驗證 | 在確切的來源版本 `8c8920e222565fbb460c7a77aeffbb75e7e34f65`中，原始串流路徑使用 `max_tokens=512` 以及來源新增的 `/no_think` 切換選項，並回傳 565 個可見內容字元，且 `finish_reason=stop`沒有警告，並以結束碼 0 結束。先前的 `f2c75e...` 空/長度結果仍有記錄如下；未推斷其原因。未宣稱完整範例或筆記本已通過。 |
| Module08 範例 03 | ✅ 基準測試執行完成 | 在確切的 HEAD 上進行所要求的 Windows 檢查後， `ee9ac9d209f378f97c4fac184750bc6a25f20ccd` 已完成基準測試流程。未提出更廣泛的探索或模型生命週期聲明。 |
| Module08 範例 04 | 🔒 套件可用性阻礙 | Chainlit 已更新至 2.12.0，但其 `literalai` 相依性無法在隔離的驗證環境中安裝。更新後的 SDK 整合尚未經過乾淨安裝或執行階段檢查。 |
| Module08 範例 05 | ✅ 針對性成功與失敗路徑測試通過 | 在確切的 Windows HEAD `ee9ac9d209f378f97c4fac184750bc6a25f20ccd`上，針對 HTTP 200 與結構化 404 案例的測試皆順利結束。先前的三次呼叫推論也通過；不宣稱已完整執行 Notebook。 |
| Module08 範例 06 | ✅ 針對性成功與失敗路徑測試通過；Notebook 待處理 | 在確切的 Windows HEAD `ee9ac9d209f378f97c4fac184750bc6a25f20ccd`上，針對 HTTP 200 與結構化 404 案例的測試皆順利結束。Notebook 隔離防護仍受測試框架限制。 |
| Module08 範例 07 | 🔒 套件可用性阻礙 | 需求已調整為符合 SDK 2.5.0；驗證環境中的相依性安裝受阻，因此未測試直接 API、串流及 SDK 呼叫。 |
| Module08 範例 08 (Electron) | 🔒 未執行；未驗證乾淨安裝 | JavaScript SDK 2.0.0/執行階段 2.5.0 指引與程式碼已更新。Node/npm 安裝與執行階段檢查未獲授權；缺少的 `package-lock.json` 仍使可重現的乾淨安裝無法進行，Electron builder manifest 問題也尚未解決。 |
| Module08 範例 09 | ❌ 因不完整的 agentic_system 套件 | 在 Windows 上，於 `f55fc4844a2d2b516176afbae08904bfebb9746c`時，SDK/OpenAI 匯入成功，但範例因缺少 `agentic_system.base_agent`而停止。簽出的套件也缺少其協調器匯入的其他模組；這需要更廣泛的實作，因此不應視為 SDK 失敗。 |
| Module08 範例 10 | ✅ 針對性成功與失敗路徑測試通過 | 在確切的 Windows HEAD `ee9ac9d209f378f97c4fac184750bc6a25f20ccd`上，工具在 HTTP 200 時傳回文字，並在 404 時傳回結構化失敗；兩個子程序皆順利結束。 |
| Workshop Python 工作階段 01–06 (8 個指令碼) | ⚠️ 僅測試選定案例；未完整通過指令碼/Notebook | 在 `f2c75e...`，session01 標準/串流傳回 442/503 個字元，session05 研究/最終輸出為 25/25，session06 管線計畫/步驟/最終輸出為 236/82/175/161/171；全部以 `stop`結尾。保留模型的路由器摘要傳回 131 個字元，並顯示截斷警告。在確切的原始程式碼修訂版本 `finish_reason=length` 上，原始路由器摘要路徑傳回 785 個可見字元，並附有 `8c8920e222565fbb460c7a77aeffbb75e7e34f65`，來源新增的 `max_tokens=512`，未顯示警告，且結束代碼為 0。只有 session01 先前的推理預算原因有直接測量；未推斷路由器先前長度結果的原因。未呼叫任何未快取路由。Session02 RAG 評估 `/no_think`, `finish_reason=stop`推論仍因缺少/而受阻；另外，在隔離的 Python 3.12 環境中，RAGAS 0.4.4 安裝成功 `sentence_transformers`且 API 匯入相容性測試通過。 `pip check` Module08 Notebook |
| 嘗試 5 個 (⚠️ 僅執行靜態檢查；未在更新後的 HEAD 上執行) | 在前一個 HEAD | 上，以無頭模式 `f166b3b64beaa85dedb65a3b9a3702e1fd00e16c`嘗試執行 13 個 Notebook，端對端測試通過數為零。首次失敗原因為缺少 `nbconvert` 、Chainlit、舊版 SDK 匯入項目，或測試框架防護。這些 Notebook 之後已完成遷移並通過語法檢查，但尚未證明能在目前的 HEAD 上進行推論或完整執行。 `BASE_URL`Workshop Notebook |
| 選定儲存格，以及 session04 的針對性檢查 (⚠️ 僅執行選定的設定檢查；未完整執行 Notebook) | 下文記錄了先前選定的設定檢查及 session04 修正。在確切的 Windows HEAD | 上，session04 Notebook 的針對性設定與實際非空推論皆通過。不宣稱已完整執行 Notebook。Session06 路由器未快取的程式碼 `ee9ac9d209f378f97c4fac184750bc6a25f20ccd`分類模型仍受下載防護阻擋。/WorkshopForAgentic Act 1 Notebook |
| 🔒 未執行 (4) | 靜態語法檢查通過；Windows 前一版本的檢查啟動了第一個程式碼儲存格，但因缺少相依性而停止。未驗證 Ollama 模型下載及目前的 Agent Framework 行為。 | WorkshopForAgentic Acts 2–3 |
| 🔒 需要 Ollama | Agent Framework / 音訊執行階段 / Python 編譯通過；未執行工作流程、DevUI、語音產生及人工核准關卡。靜態檢視發現 API 用法不相容。 | Modules 03–06 內嵌程式碼 |
| 🔒 未執行 | 僅對 Markdown 程式碼片段進行靜態檢視。未找到專用的可執行測試框架。 | Windows 執行階段證據 |

### 原始 Windows 檢查是在凍結的前一版本 PR HEAD

上進行。環境使用 Windows、Python `f166b3b64beaa85dedb65a3b9a3702e1fd00e16c`Foundry Local SDK **3.13.14**, OpenAI SDK **2.5.0**, 以及唯讀檢視 CLI **3.65.0**, CLI 說明確認了 **0.14.0**. ，以及 `model info`, `model download`；這並非實際執行命令。 `model unload`2 個模擬工具測試 **2/這**, 8 個靜態驗證器 **8/對**, 53 個 Python 檔案進行 AST 檢查 <strong>並對</strong>, 17 個 Notebook 進行語法檢查 **皆通過。另一次無頭模式執行嘗試執行 13 個 Notebook，端對端測試通過數為零；上表列出阻礙。在 Foundry Local SDK 2.5.0 冒煙測試中，處理程序內聊天** 串流與 localhost HTTP 聊天 `nbconvert` SSE 皆通過，別名/解析為/593 MB、CPU，且未標記為已棄用；該執行階段目錄列出 51 個模型 `qwen3-0.6b`。SDK 2.5.0 需要 `qwen3-0.6b-generic-cpu:4` (；Workshop 舊版 OpenAI 版本鎖定及較舊的範例專用 SDK 版本鎖定並不相容，現已調整一致。應用程式、快取及記錄檔路徑皆已隔離；未變更已儲存的 Foundry 設定與預設快取。)另一次在 Windows 上對 PR HEAD `openai>=2.24.0`進行的檢查，確認先前已對原始 Module08 範例 01

06 成功執行 HTTP 200 推論；在該較早的 HEAD 上，sample02 收到串流 HTTP 200。在確切的執行階段測試 HEAD `f55fc4844a2d2b516176afbae08904bfebb9746c` 上，Module08 範例 01/05/10 的針對性成功案例與結構化 404 案例皆順利結束，且 sample03 的基準測試完成。Sample02 收到 HTTP 200，但顯示零個回應字元；之後再次執行則傳回 247 個內容字元，並以 `ee9ac9d209f378f97c4fac184750bc6a25f20ccd`結束；原因仍未確認。在同一個 HEAD 上，Workshop session03 基準測試執行、session04 受控的相同模型比較，以及共用 helper 皆通過。Session01 標準/05/06/串流、session05 最終輸出、session06 管線的第三個 `finish_reason=length`最終輸出，以及保留模型的路由器摘要，儘管 HTTP 200，仍顯示零個字元。另一次診斷直接測量 Workshop session01 的標準回應：120 個 completion token 中有 119 個用於推理，內容為零；串流 token 用量無法取得。/Qwen3-0.6B 模型卡/將 [記載為軟性開關；此證據支持僅將其套用於 session01。](https://huggingface.co/Qwen/Qwen3-0.6B) 在來源修訂版本 `/no_think` 上進行的限界重測執行了五個程序，收到 11 個 HTTP 200 回應，且沒有程序失敗或逾時。Module08 sample02 串流在

時仍傳回零個可見內容；並出現達到上限時的空內容警告。Workshop session01 標準 `f2c75e2583fb8b0d36c9f69ba9246ad3f352c6db` 串流傳回 442 `finish_reason=length`503 個內容字元，並帶有/及/；兩者皆存在於來源提供的提示中。Workshop session05 研究 `finish_reason=stop` 最終輸出為 25 `/no_think` 25 個字元；session06 管線計畫、第 1–3 步及最終輸出傳回 236/171 個字元；全部以/結尾。先前 session05 與管線的空輸出在這些選定案例中未再現。保留模型的路由器摘要傳回 131 個字元，以/82/175/161/結尾，並顯示截斷警告 `stop`demo 預覽顯示 100 個字元 `length`。這些是針對來源流程的檢查，並非完整範例或 Notebook 執行；未推斷 sample02 或路由器輸出的原因。未呼叫任何未快取的路由；session02 的相依性阻礙及上文記錄的 session04 針對性 Notebook 結果均維持不變。 (在確切的來源修訂版本)上，Windows 工作階段只執行了兩個要求的原始來源預設路徑，每個流程各發出一個 HTTP 200 請求。Module08 sample02 串流使用

以及來源新增的 `8c8920e222565fbb460c7a77aeffbb75e7e34f65`開關，傳回 565 個可見字元，以 `max_tokens=512` 結尾，未顯示警告，且結束代碼為 0。Workshop session06 路由器使用其未變更的來源提示，來自 `/no_think` ，並使用相同的來源設定選項；傳回 785 個可見字元 `finish_reason=stop`demo 預覽顯示 100 個 `__main__.tests[1]`，以 (結尾，未顯示警告，且結束代碼為 0。沒有測試框架提示)選項覆寫、額外流程、重試、失敗或逾時。此結果驗證這兩個預設路徑，但無法確定先前截斷的原因，也不代表範例 `stop`Notebook 已完整通過。Windows 工作階段回報兩個模型皆已卸載、兩個管理器皆已關閉、兩個所屬服務皆已停止、沒有剩餘的私有 Python 程序，且暫存應用程式/記錄檔/中繼資料狀態已移除。該工作階段未進行安裝、下載、來源或 GitHub 變更，也未變更已儲存設定/或預設快取。/在/上進行的限界 Windows 再驗證，確認使用

成功初始化 helper；Workshop session 01 `e9febb0fe11e78186cc88ca80d44ff93ebb75acc` 06 管線的實際 HTTP 200 推論通過，其中 session01 使用串流。Session02 仍因缺少 `Configuration.WebService(urls=...)`而受阻。Session06 路由器的一般摘要使用保留模型，而下載防護拒絕了選定的未快取專用模型。七個直接端點政策案例通過/03/04/05/拒絕遠端 HTTP、HTTPS 語法上可接受，並允許迴路端 HTTP `sentence_transformers`；未發出遠端端點請求。Module08 sample05 的 HTTP 404 現在會以非零狀態結束；sample10 的 HTTP 200 與結構化 404 探測皆順利結束，且沒有 atexit 例外。此 HEAD 上選定的八項 Notebook 設定檢查並非完整 Notebook 執行；結果如上所述。在確切的目前 HEAD (上，原始 session04 的第 7)15 個儲存格通過 `d51dcacfb0b8af01ca208cfc5aa2dfa316745c22`；端點設定完成，且傳回的用戶端已完成綁定。透過 Notebook 原始/9/13/進行的限界斷言，使用保留的模型變體傳回 HTTP 200、非空的問候文字，以及總計 28 個 token。此針對性成功不代表 Notebook 已完整執行，也不會改變其餘阻礙。所有所屬資源皆已停止 `nbconvert`、關閉並卸載；沒有剩餘的私有 Python 程序。暫存 SDK `run()` Jupyter 狀態已清理，未進行安裝、模型下載、來源/或公開變更，也未變更已儲存設定/或預設快取。/其他驗證：/靜態 JSON

程式碼儲存格語法檢查：17 個 Notebook 和 148 個一般 Python 程式碼儲存格；IPython 魔法命令未納入 AST 剖析。

- : 通過；此結果不能取代相依性安裝或 Electron 測試。/: 已對 97 個 Markdown 檔案執行並通過。Workshop 測試套件通過
- `node --check Module08/samples/08/electron.js`Workshop 範例驗證通過
- `python Workshop/scripts/lint_markdown_cli.py --verbose`已變更範例的 **12/12**; Notebook 程式碼通過 Python 編譯、Notebook JSON 解析及變更之程式碼儲存格語法檢查。 **8/8**. 在/進行的確切來源重測，確認兩個預設路徑在來源設定的 Qwen3 選項下皆傳回非空文字，並帶有
- 。此結果無法確定先前截斷的原因，也不代表範例 `8c8920e222565fbb460c7a77aeffbb75e7e34f65` Notebook 已完整執行。 `finish_reason=stop` 由於先前的套件可用性阻礙，完整的 Workshop 相依性安裝仍未獲驗證；在 Python 3.12 上，RAGAS 0.4.4 及其相依性的獨立重點安裝成功，且/以及範例 API 匯入探測皆通過。未納入內部套件來源的任何細節。重點 Windows 環境確認 Foundry Local SDK 2.5.0 需要
- ，且需求現已調整一致。 `pip check` 無法使用； `openai>=2.24.0`因缺少 Electron lockfile 而無法執行；未找到任何 .NET 專案檔案可供 `pip-audit` Linux 環境缺少 `npm audit --omit=dev` 和 `dotnet list package --vulnerable`.
- ；Windows 提供了上述隔離的 SDK 與 Notebook 檢查。未找到任何 .NET 專案檔案。未安裝 Azure CLI，因此未驗證雲端驗證，也未執行雲端測試。無法進行 GPU 和 NPU 驗證。 `foundry`, `ollama`2026-12-13 SDK `jupyter`/`nbconvert`API 更新，在 Windows 上使用 Python 3.13.14，於隔離的虛擬環境中透過設定的套件索引執行
- 未記錄任何套件來源細節/額外驗證： (未記錄任何套件來源細節):
  - **相依性解析:** 已更新的 Workshop 集合安裝完成， `pip check` 過程乾淨，且 Python 3.11、3.12 和 3.13 的純二進位檔解析皆通過。範例 09 在相同版本上也成功解析。範例 10 在 Python 3.13 上安裝成功， `pip check` 過程乾淨，但跨版本試執行遭到阻擋，因為 Semantic Kernel 的 `pybars4` 相依套件僅發布原始碼發行版。Module08 的解析仍遭阻擋，因為測試索引缺少 Chainlit 指定的版本 `literalai==0.1.201`，該版本可在 PyPI 上取得。
  - **使用的 OpenAI 版本:** 測試索引上最新的 OpenAI 發行版為 3.65.0，因此 API 形狀是以 3.65.0 而非最低要求的 3.68.0 進行檢查。
  - **儲存庫檢查:** Workshop 測試通過 12/12，範例驗證通過 8/8，Markdown CLI lint 也通過。
  - **RAGAS 端對端執行:** 遷移後的 Session 2 指令碼執行兩次，皆以結束碼 0 成功完成。其 Notebook 程式碼儲存格也執行成功，三項指標皆有結果，且結束碼為 0。兩者皆使用 `FOUNDRY_LOCAL_ENDPOINT` 連線至一個隔離的 SDK 2.5.0 網路服務，該服務提供快取的 `qwen3.5-0.8b-generic-cpu:3`，而非預設 `qwen3-0.6b`.
  - **LangChain 與 Semantic Kernel:** LangChain `create_agent` 和 Semantic Kernel 的聊天及 `kernel.invoke` 呼叫皆成功連至相同端點。由於該模型拒絕結構化工具呼叫，因此未執行工具呼叫。
  - **隔離:** 應用程式和記錄檔路徑皆已隔離，快取的模型檔案也未變更。SDK 以相同大小重新寫入快取的 `foundry.modelinfo.json` 中繼資料檔案；未比對其內容。

## 階段 5：安全性審查

| ID | 領域 | 發現事項 | 嚴重性 | CVE 或 CWE | 修正方式 | 揭露管道 |
|---|---|---|---|---|---|---|
| S1 | 限制存取的安全性後續調查 | 經遮蔽的掃描在可存取的歷史紀錄中發現可能符合憑證模式的內容。其有效性與影響尚未確認；詳情不予公開。 | 高 (暫定；需要私下驗證) | 不予公開 | 私下驗證；若有效，請撤銷/並輪替，且評估歷史紀錄的補救方式。此處不包含公開細節或憑證值。 | 私下回報管道；未提交報告。 |
| S2 | 本機伺服器曝露 | 先前有數個本機範例會繫結至所有介面。 | 低 | CWE-668 | 已將本機預設值改為 loopback；雲端容器範例仍使用容器繫結，並要求透過已驗證且受存取控制的入口進入。 | 公開文件修正 |
| S3 | Chainlit 相依套件 | 先前宣告的發行版本受到私下相依套件警示影響；詳情不予公開。 | 高 (警示詳情不予公開) | 不予公開 | 已將宣告的發行版本更新為 2.12.0；由於測試環境中的套件供應狀況，乾淨安裝和執行階段驗證仍遭阻擋。 | 公開相依套件更新；公告詳情仍為私密資訊 |
| S4 | RAG 評估相依套件 | [GHSA-95ww-475f-pr4f](https://github.com/advisories/GHSA-95ww-475f-pr4f) 將 `>=0.2.3, <=0.4.3` 列為受影響版本，且沒有已修補的版本。 [上游 RAGAS 0.4.4 發行說明](https://github.com/vibrantlabsai/ragas/releases/tag/v0.4.4) 明確指出已修正 CVE-2026-6587。 | 低 | CVE-2026-6587 | 已將 Workshop 的 RAGAS 固定為 0.4.4，不在受影響範圍內。隔離的 Python 3.12 安裝以及 `pip check` 皆已通過；範例中舊版指標的匯入方式、 `Dataset`, `ChatOpenAI`，以及 `evaluate` 引數皆相容。未執行完整評估/模型推論。2026-12-13 後續追蹤：範例和 Notebook 現在使用 `ragas.metrics.collections` API，階段 4 記錄了兩者的端對端執行結果。 | 公開相依套件更新 |
| S5 | Workshop 遠端端點 | 非 loopback 的 HTTP 端點可能會在未加密傳輸的情況下傳送提示和回應。 | 中 | CWE-319 | 此輔助程式現在要求使用 HTTPS，但 localhost/loopback 除外；一項重點單元測試和七個 Windows 端點原則案例皆通過。未向遠端端點發出請求。 | 已在此 PR 中修正 |

遮蔽後的掃描嘗試掃描全部六個本機 refs 和稀疏工作樹。掃描當時涵蓋七個僅存在於分支的提交，但因缺少 2,785 個 Git 物件，在完整歷史掃描完成前便停止；未掃描稀疏檢出排除項目和遭忽略的工作樹檔案。後續變更則另外以 Gitleaks 掃描其變更檔案，未發現相符項目。此檢出並非淺層檢出，且有 656 個提交可從 `origin/main`抵達，但這並不代表已完整涵蓋機密掃描。歷史發現事項需要私下驗證；私密公告/回報端點無法使用，因此未提交報告。協調人確認 Dependabot 警示和安全性更新、機密掃描及推送保護皆已啟用；未回傳未解決的機密掃描警示。個別私密相依套件警示的詳情仍不予公開，且未變更其版本。S4 記錄了公開的 RAGAS 公告及上游 v0.4.4 發行版的修正。這不代表所有相依套件或範例都安全： `pip-audit`, `npm audit`以及 .NET 弱點檢查皆未完成。在檢查的工作流程集合中未找到 CodeQL 工作流程，但 PR 的 CodeQL 狀態檢查已通過。此處未重現任何憑證值或位置。

重點唯讀程式碼審查發現了 S5。目前的原始碼變更已套用 HTTPS 要求，且迴歸測試和七個 Windows 端點原則案例皆通過；未向遠端端點發出請求，最終緩解措施也尚未經過獨立複審。歷史比對結果和未完成的相依套件稽核仍未解決。

## 階段 6：新發現事項分類

| ID | 模組或路徑 | 發現事項 | 類別 / 標籤 | 嚴重性 | 決策 | 相關 Issue 或 PR |
|---|---|---|---|---|---|---|
| T1 | 英文文件和 Workshop Notebook | Foundry Local CLI 指令過時，且端點假設固定 | 內容錯誤 / `documentation` | 高 | 在此分支修正；其餘舊版 SDK/API 用法需要進一步重點追蹤 | #214 與 Module06 相關；大多數路徑沒有直接相符項目 |
| T2 | Module02 和簡介 | 模型識別碼錯誤、對模型支援的宣稱不正確，以及缺乏來源的量化宣稱 | 內容錯誤 / `documentation` | 中至高 | 已套用修正；不確定的宣稱已加註限定或移除 | 未發現 |
| T3 | Workshop/指令碼 | 驗證指令碼有語法/匯入/狀態/輸出處理缺陷 | 損壞的範例 / `bug` | 中 | 在此分支修正；驗證器通過 8/8 | 未發現 |
| T4a | Module08 範例 01–07 和 09–10 | Foundry Local Python SDK 呼叫未能一致符合宣告的相依套件版本 | 損壞的範例 / `bug` | 高 | 已提交核准的 Issue [#219](https://github.com/microsoft/edgeai-for-beginners/issues/219)；記錄支援的版本，並遷移或固定受影響範例的版本。 | 無直接相符項目； #214 涉及翻譯報告 |
| T4b | WorkshopForAgentic Acts 1–3 | Agent Framework 和 Ollama 範例使用不一致或過時的 API 和相依套件 | 損壞的範例 / `bug` | 高 | 已提交核准的 Issue [#223](https://github.com/microsoft/edgeai-for-beginners/issues/223)；在宣稱端對端支援之前，先使套件版本、API 和設定說明保持一致。 | 未發現 |
| T5 | Module08 範例 08 | 宣告的 Electron builder 版本無效、缺少 lockfile，且 README/缺少指令碼路徑 | 損壞的範例 / `bug` | 高 | 已提交核准的 Issue [#224](https://github.com/microsoft/edgeai-for-beginners/issues/224)；修正資訊清單和所引用的檔案，然後驗證安裝/建置/測試。 | 未發現 |
| T8 | 相依套件 | 有一項私密警示沒有已修補的發行版；套件/公告詳情在此不予公開 | 安全性 / 私密 | 低 (警示中繼資料) | 供維護者參考；上游尚無修正前未變更版本。 | 私密 Dependabot 警示 |
| T6a | Module01 | 平台和推論範例包含不受支援或過時的 API 用法 | 內容錯誤 / `documentation` | 中至高 | 已提交核准的 Issue [#218](https://github.com/microsoft/edgeai-for-beginners/issues/218)；依據官方參考資料檢查可執行的程式碼片段。 | 未發現 |
| T6b | Module04 | 最佳化架構的指令、旗標和套件額外功能需要驗證和修正 | 內容錯誤 / `documentation` | 高 | 已提交核准的 Issue [#222](https://github.com/microsoft/edgeai-for-beginners/issues/222)；驗證每個架構操作指南，並更新不受支援的步驟。 | #210 是獨立的硬體指南增強項目 |
| T6c | Module05 | 蒸餾和微調範例包含不受支援的 Azure ML/Olive 進入點或未驗證的設定 | 內容錯誤 / `documentation` | 中至高 | 已提交核准的 Issue [#220](https://github.com/microsoft/edgeai-for-beginners/issues/220)；Azure ML 呼叫模式已修正，Olive CLI 模式也已依據官方文件檢查，但仍需驗證方案選擇和其他設定。 | 未發現 |
| T6d | Module06 | Agent Framework、函式呼叫和 MCP 範例需要驗證 API/版本 | 內容錯誤 / `documentation` | 高 | 已提交核准的 Issue [#221](https://github.com/microsoft/edgeai-for-beginners/issues/221)；依據目前的官方參考資料更新範例和傳輸方式術語。 | #214 與翻譯報告相關； #211 提出獨立的 MCP 資源 |
| T7 | 限制存取的安全性發現事項 | 可能含有敏感資料的比對結果需要私下驗證；詳情不予公開 | 安全性 / 私密 | 驗證前未指派 | 需要私下回報；因端點無法使用，未提交報告。 | 沒有公開 Issue/PR |

Fleet PR #226 在 Module01 處理 Issue #218 時，只檢查了供應商文件的索引摘錄。無法進行硬體執行，數個供應商網站也無法連線，且無法使用自動機密掃描和 CodeQL；新增文字已人工檢查。這並不能證明硬體驗證或自動化安全性/程式碼掃描涵蓋範圍。其後續 head `268fd9f2d00835a165d51783aa0ae7200677db17` 回報更新後的 Python/、.NET 先決條件和 SDK/CLI 指引，但僅進行 CPU API 檢查。未執行 TensorRT GPU、Apple Metal 和 Qualcomm/NPU 驗證。文件也記錄了 Olive 0.13.0 匯入失敗的條件式 `opentelemetry-sdk<1.46` 因應措施。

其他獨立堆疊 PR 的證據不代表此 PR 或其基底的證據。Fleet PR [#227](https://github.com/microsoft/edgeai-for-beginners/pull/227) (Module05，head `6adbac677ed383566eae997e78607048e378336c`) 回報 Azure SDK 匯入和離線作業建構、Olive 0.13.0 旗標/額外功能及圍欄程式碼語法皆已驗證。該 PR 未執行雲端訓練、GPU 微調、模型下載或 ONNX 轉換。蒸餾 API 仍屬實驗性，且未驗證任何符合資格的雲端模型將於八個月內棄用。Fleet PR [#228](https://github.com/microsoft/edgeai-for-beginners/pull/228) (Module06) 回報官方 SDK 參考資料/簽章、Python 語法、計算器/企業模擬測試，以及實際的 MCP 2.3.0 loopback 往返測試；但未執行即時模型推論，也未進行專門的自動機密掃描、審查或 CodeQL 掃描。 #214 的英文 TOC 已可正常解析； #228 修正了缺少的圍欄和計算器，未變更翻譯。這些驗證僅適用於各自獨立的堆疊 PR。

Fleet PR [#229](https://github.com/microsoft/edgeai-for-beginners/pull/229) (Module08/範例/08 Electron，head `2caa3987571bc1bc328e3ef4f3b76cb20ad3b46d`) 回報九項隔離測試、以現有 Node 執行的語法檢查、JSON/路徑檢查，以及八項相依套件中繼資料檢查。未執行 npm、啟動應用程式、產生 lockfile，或驗證 Windows 安裝、推論、封裝或即時目錄；目錄/網站 DNS 無法使用，因此只檢查已發布的 SDK 2.5.0 介面。Fleet PR [#230](https://github.com/microsoft/edgeai-for-beginners/pull/230) (WorkshopForAgentic，head `58a34022e1bd1cb2d071cac6f2bfadfd80f61485`) 回報套件安裝、API 簽章、編譯，以及七項模擬的 Notebook/核准測試。未執行端對端 Ollama、DevUI、網頁搜尋或音訊流程，也未進行專門的公告、機密、審查或 CodeQL 掃描。其後續 head `2532c0d06178ed1a6ddbed40e07060a01b948ba3` 以官方 `microsoft/VibeVoice-Realtime-0.5B` 取代社群版 VibeVoice-7B 路徑，並回報以 CPU 產生 21.5 秒的雙人聲音訊片段；完整集數、GPU、/MPS 和可聽見的免責聲明聆聽檢查仍未驗證。這些驗證僅適用於各自獨立的堆疊 PR。

Fleet PR [#231](https://github.com/microsoft/edgeai-for-beginners/pull/231)，處理問題 #222，透過五個 Module04 教學逐步解說，並以 `content-validation/2026-12-12`，回報成功完成 Linux/Python 3.12 OpenVINO/NNCF 合成 CPU 量化與壓縮，以及 QNN ONNX 準備和參考推論。也回報通過 21 項 Python、53 項 Bash 和 1 項 JSONL 語法檢查；已發布 Olive 套件的旗標與 MLX 剖析器檢查；以及 GenAI API 檢視。未執行原生 llama.cpp 建置、完整模型匯出/生成、Metal/GPU/NPU/QNN SDK 執行；也未下載任何權重。Olive 原始碼回應 404，且直接從 Qualcomm 取得檔案失敗，因此採用了已發布套件和官方搜尋結果作為證據。無法使用受管理的審查、CodeQL、機密掃描和安全公告工具；本機模式掃描和 `pip check` 通過。這仍是獨立的 Fleet 證據，並非對 #225 的驗證；沒有任何內容被合併或關閉。

使用者核准試跑計畫後，才提交了上述七個公開問題。每個問題都使用既有的錯誤回報範本，以及既有的 `bug` 或 `documentation` 標籤。受限的安全性發現未公開提交。

## 階段 7：內容更新範圍

這些編輯著重於已確認且高度可信的修正，而非重寫每一課。各模組 README 尚未全部採用一致的概覽/目標/先決條件/設定/執行/疑難排解/安全性/後續步驟架構，而且有幾個程式碼範例仍與目前的套件不相容。未編輯任何翻譯。 `CHANGELOG.md` 記錄了本次審查的更新。

## 階段 8：交付阻礙與建議的後續步驟

- 私下確認受限掃描的比對結果；如果是有效憑證，請予以輪替並評估是否需要修復歷史記錄。未提交任何私人報告；由於無法取得必要的 Git 物件，掃描涵蓋完整歷史記錄的範圍並不完整。
- 在宣稱 Module08 或 Workshop 端對端相容之前，先修正目前的 Foundry Local SDK 不相容問題。
- 修復 Electron 範例的相依性清單/和鎖定檔，以及缺少的參照檔案，然後執行其單元測試與建置檢查。
- 將 WorkshopForAgentic 移植至目前的 Agent Framework/和 Ollama API，並執行第 1 至第 3 幕，包括核准關卡。
- 替換或明確標示未經驗證的 Module01/04/05/06 API 程式碼片段為概念性內容，然後對照可存取的官方來源進行驗證。
- 在已配置的環境中執行筆記本並稽核相依性；在支援的硬體上驗證僅限 Windows 和 GPU/NPU 範例。
- 取得維護者權限後檢查 Dependabot、機密掃描和 CodeQL 設定；只有在儲存庫擁有者決定政策後才加入 CodeQL。
- 與維護者檢視獨立的私人相依性警示；除非有支援的緩解措施，否則不要變更其需求。
- 本報告隨審查 PR 一併提交。上述端對端驗證和私人後續處理的限制仍明確列出，且需要維護者留意。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->