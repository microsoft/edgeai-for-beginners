# EdgeAI for Beginners 驗證報告

| 審查詳情 | 值 |
|---|---|
| 審查日期 | 2026-12-12 |
| 儲存庫 | `microsoft/edgeai-for-beginners` |
| 基底 | `main` 於 `712511ebec6d13090b7fb80a4d097a1d13512af0` |
| 分支 | `content-validation/2026-12-12` |
**範圍:** 僅限英文來源；根目錄中的 `translations/` 及 `translated_images/` 均不包括。

## 執行摘要

- 修正了多個過時的 Foundry Local CLI 範例及固定連接埠假設、模型系列說明、課程時長不一致，以及 Workshop 驗證指令碼缺陷。
- 目前的後續修補程式保留可見的空白/截斷警告，並將 Qwen3 文件記載的 `/no_think` 切換設定套用至兩個先前遭截斷的預設路徑，最低值限制為 512 個 token。在 `8c8920e222565fbb460c7a77aeffbb75e7e34f65` 進行的精確來源 Windows 重測，兩條路徑均傳回非空內容，並顯示 `finish_reason=stop` 。這只驗證了兩條原始來源流程，並非完整執行範例或筆記本；亦未確定先前回應遭截斷的原因。
- Workshop 現在固定使用 RAGAS 0.4.4，以應對 CVE-2026-6587。公開的 GHSA 未列出已修補版本，但上游 0.4.4 版本說明明確聲稱已修正；獨立的 Python 3.12 安裝、 `pip check`，以及範例中的舊版指標/API 匯入檢查均已通過。未執行完整 RAG 評估及模型推論。
- Python 編譯、Workshop 驗證、筆記本 JSON 剖析，以及筆記本程式碼儲存格的靜態語法檢查均已通過。Workshop 驗證通過 8/個樣本；目前的 Workshop 測試套件通過 12/12.
- 較早的 Windows 執行曾在 Workshop session01/05/06 及 Module08 sample02 中觀察到空白回應。 `f2c75e...` 重測確認所選 Workshop session01/05/06-pipeline 回應並非空白，但仍記錄到 Module08 sample02 串流為空，以及路由器摘要受長度限制。在 `8c8920e...`時，原始 Module08 sample02 串流路徑顯示 565 個字元，而原始 Workshop session06 摘要路徑顯示 785 個字元；兩者均使用來源提供的 `/no_think`, `max_tokens=512`, `finish_reason=stop`，且沒有警告。這些量度無法找出較早輸出出現問題的原因。
- 在 Windows 上針對精確 head `d51dcacfb0b8af01ca208cfc5aa2dfa316745c22` 進行的定向檢查，通過了修正後的 session04 筆記本設定及本機推論斷言；這並不代表筆記本已完整執行。
- 使用 Foundry Local SDK 2.5.0 的獨立 Windows 冒煙測試，通過了程序內聊天/串流及 localhost HTTP 聊天/SSE，並使用目前的 `qwen3-0.6b` 目錄別名。這並未端對端驗證課程範例。
- 曾嘗試在前一個 PR 修訂版本上無頭執行 13 個筆記本；沒有任何一個能端對端完成。失敗均停在缺少設定、SDK 匯入、相依項目、缺少 helper 匯入或測試框架防護。
- Ollama、Agent Framework、雲端、GPU/NPU 及完整筆記本執行仍未經驗證。由於缺少鎖定檔，Electron 應用程式亦無法全新安裝。
- 已將 Module08 及 Workshop 範例從舊版 Foundry Local Python API 遷移至 SDK 2.5.0、統一 OpenAI 需求、在讀取端點前明確啟動可選的 Web 服務，並修正 Workshop 路由器匯入。受限範圍內的更新版本 Windows 檢查確認 helper 及數個範例流程正常；其餘限制記錄於第 4 階段。
- 已將 GitHub Models 指引替換為 Microsoft Foundry 指引，並從部署範例移除未經驗證的雲端模型 ID。雲端範例仍為佔位內容，除非公開生命週期證據能證明確切的 GA 模型/版本/提供項目/地區不會在 2027-08-12 前棄用；僅有較後的退役日期並不足夠。
- 使用者確認，嚴格的八個月門檻要求有明確證據，證明雲端產品不會在 2027-08-12 前棄用。未有驗證任何符合條件的確切 GA 產品；已評估的候選項目未能證明具備所需期限，因此不建議任何具體雲端模型，部署 ID 亦維持為佔位內容。
- 已遮蔽的秘密資料掃描在可存取的歷史記錄中找到可能含敏感資料的匹配項；其有效性尚未確認，詳情不予披露。由於部分複製項目缺少 Git 物件，所有 ref 的掃描並不完整，因此本報告不聲稱涵蓋完整歷史記錄。
- 2026-12-13 的 SDK 及 API 更新確認，Foundry Local SDK、OpenAI Python、RAGAS 及 Chainlit 的固定版本均為最新版本。更新亦涵蓋其他過時的固定版本，並遷移已棄用的 RAGAS、LangChain 及 Semantic Kernel 用法。已遷移的 Session 2 RAGAS 範例及筆記本，使用快取的 CPU 替代模型端對端執行；詳情及限制見第 3 及第 4 階段。

## 目前 PR 準備狀況 (2026-12-13)

本報告更新前審查的程式碼修訂版本為 `8a1c7141e387d72739bcbd66eac807229780a9d8`；該修訂版本的六項 GitHub 檢查全部通過：Analyze (動作)、Analyze (javascript-typescript)、Analyze (python)、CodeQL、license/cla 及 lint-markdown-cli。僅更新報告的提交將 PR head 移至 `124a8368b75ba70df2530b2725d10c6ad82966e8`。該提交後最近一次檢查中，license/cla 已通過，Analyze (動作)、Analyze (javascript-typescript)、Analyze (python)及 lint-markdown-cli 仍待處理，而 CodeQL 尚未回報結果。

以下為歷史上的精確 SHA 證據，並未在目前 head 重新測試：在 `8c8920e222565fbb460c7a77aeffbb75e7e34f65`時，Windows 重測執行了兩條原始預設路徑，每條各發出一次請求。Module08 sample02 串流傳回 565 個可見內容字元，而 Workshop session06 路由器摘要傳回 785 個字元。兩個請求均使用 `max_tokens=512`、來源新增的 `/no_think` 切換設定、 `finish_reason=stop`沒有警告，並以狀態碼 0 結束。沒有使用測試框架提示或選項覆寫。這些結果僅適用於 `8c8920e` ；不能證明在 `8a1c714` 時重新測試了任何一條預設路徑，也不能證明完整範例或/筆記本執行已通過。

**建議:** 讓 PR #225 維持草稿狀態。六項已通過的檢查適用於經審查的程式碼修訂版本 `8a1c714`，而非較後的僅更新報告提交。上述兩項預設路徑執行量度屬於歷史結果，無法證明目前 head 的行為。完整範例及/筆記本是否完成，以及先前截斷的原因，仍未經驗證。以下亦記錄了其他生命週期、平台、相依項目及安全性後續工作；在維護者審查前不建議合併。

## 儲存庫清單

以下日期為針對路徑的 `git log` 查詢所得、從已擷取的 `origin/main` (656 個可連通提交記錄中，按路徑回報的最新提交日期；checkout 並非淺層複製)。每個日期均適用於該列中的路徑或路徑組合，並非儲存庫基準日期。此 checkout 使用按 blob 篩選的部分複製；物件缺失令秘密資料掃描不完整，但沒有妨礙這些路徑日期查詢。 `N/A` 表示不適用。「找不到測試」是結構性觀察結果，並非聲稱曾執行程式碼。

| 路徑 | 類型 | 語言或執行階段 | 相依項目檔案 | 有測試？ | 最後提交日期 |
|---|---|---|---|---|---|
| `README.md`, `introduction.md`, `STUDY_GUIDE.md`, `CHANGELOG.md`, `AGENTS.md`, `SECURITY.md`, `CODE_OF_CONDUCT.md`, `SUPPORT.md` | 文件 | Markdown | 未發現 | 找不到相關測試 | 2026-09-16 |
| `.env`, `.gitignore` | 設定 | 環境變數、Git | 否/不適用 | 否/不適用 | 2025-10-28 |
| `.github/dependabot.yml` | 設定 | YAML / Dependabot | 否/不適用 | 否/不適用 | 2026-08-21 |
| `.github/workflows/` | CI | YAML / GitHub Actions | 工作流程專用 | GitHub Actions 檢查；包括 Markdown CLI lint | 2026-11-02 |
| `.github/ISSUE_TEMPLATE/ISSUE_TEMPLATE.md`, `bug_report.md`, `feature_request.md`, `PULL_REQUEST_TEMPLATE.md` | 設定 | Markdown / GitHub 範本 | 否/不適用 | 否/不適用 | 2025-09-18 |
| `Module01/README.md`, `01.EdgeAIFundamentals.md`, `02.RealWorldCaseStudies.md`, `03.PracticalImplementationGuide.md`, `04.EdgeDeployment.md` | 文件 | Markdown；範例涵蓋多種執行階段 | 未發現 | 找不到相關測試 | 2025-10-18 |
| `Module02/README.md`, `01.PhiFamily.md`, `02.QwenFamily.md`, `03.GemmaFamily.md`, `04.BitNETFamily.md`, `05.mumodel.md`, `06.phisilica.md` | 文件 | Markdown；模型系列範例涵蓋多種執行階段 | 未發現 | 找不到相關測試 | 2025-10-01 |
| `Module03/README.md`, `01.SLMAdvancedLearning.md`, `02.DeployingSLMinLocalEnv.md`, `03.DeployingSLMinCloud.md` | 文件 | Markdown；本機及雲端範例 | 未發現 | 找不到相關測試 | 2025-10-24 |
| `Module04/README.md`, `01.Introduce.md`, `02.Llamacpp.md`, `03.MicrosoftOlive.md`, `04.openvino.md`, `05.AppleMLX.md`, `06.workflow-synthesis.md`, `07.QualcommQNN.md` | 文件 | Markdown；llama.cpp、Olive、OpenVINO、MLX、QNN | 未發現 | 找不到相關測試 | 2025-10-30 |
| `Module05/README.md`, `01.IntroduceSLMOps.md`, `02.SLMOps-Distillation.md`, `03.SLMOps-Finetuing.md`, `04.SLMOps.Deployment.md` | 文件 | Markdown；SLMOps 範例 | 未發現 | 找不到相關測試 | 2025-07-21 |
| `Module06/README.md`, `01.IntroduceAgent.md`, `02.FunctionCalling.md`, `03.IntroduceMCP.md` | 文件 | Markdown；agent 及 MCP 範例 | 未發現 | 找不到相關測試 | 2025-10-30 |
| `Module07/README.md`, `aitoolkit.md`, `foundrylocal.md`, `windowdeveloper.md` | 文件 | Markdown；AI Toolkit、Foundry Local、Windows | 未發現 | 找不到相關測試 | 2025-10-21 |
| `Module08/README.md`, `Module08/requirements.txt` | 文件 / 設定 | Markdown、Python 相依項目 | `Module08/requirements.txt` | 找不到相關測試 | 2026-03-26 |
| `Module08/samples/01/` (`README.md`, `chat_quickstart.py`, `chat_quickstart.ipynb`) | 範例 / 筆記本 | Python、Jupyter | `Module08/requirements.txt` 共用 | 找不到範例專用測試 | 2025-09-23 |
| `Module08/samples/02/` (`README.md`, `sdk_quickstart.py`, `sdk_quickstart.ipynb`) | 範例 / 筆記本 | Python、Jupyter | `Module08/requirements.txt` 共用 | 找不到範例專用測試 | 2025-09-23 |
| `Module08/samples/03/` (`README.md`, `list_and_bench.cmd`, `list_and_bench.sh`) | 範例 | Windows 命令檔、shell | 未發現 | 否 | 2025-10-01 |
| `Module08/samples/04/` (`README.md`, `app.py`, `chainlit.md`, `.chainlit/config.toml`, `chainlit_app.ipynb`, `open-webui-guide.md`, `webgpu-demo/`) | 範例 / 筆記本 / 設定 / 文件 | Python、Chainlit、HTML、JavaScript | `Module08/requirements.txt` 共用；WebGPU 相依項目清單不明確 | 找不到範例專用測試 | 2025-10-01 |
| `Module08/samples/05/` (`README.md`, `agents/`, `multi_agent_orchestration.ipynb`) | 範例 / 筆記本 | Python、Jupyter | `Module08/requirements.txt` 共用 | 找不到範例專用測試 | 2025-09-24 |
| `Module08/samples/06/` (`README.md`, `router.py`, `model_router.ipynb`) | 範例 / 筆記本 | Python、Jupyter | `Module08/requirements.txt` 共用 | 找不到範例專用測試 | 2025-10-01 |
| `Module08/samples/07/` (`README.md`, `api_client.py`, `examples/basic_usage.py`, `examples/streaming.py`) | 範例 | Python | `Module08/samples/07/requirements.txt` | 找不到範例專用測試 | 2025-09-23 |
| `Module08/samples/08/` (`README.md`, `electron.js`, `package.json`, `__tests__/external-links.test.js`) | 範例 / 設定 | JavaScript、Node.js、Electron | `Module08/samples/08/package.json` | 有；external-links 測試 | 2026-12-12 |
| `Module08/samples/09/` (`README.md`, `agentic_system/`) | 範例 | Python | `Module08/samples/09/requirements.txt` | 找不到範例專用測試 | 2025-09-23 |
| `Module08/samples/10/` (`README.md`, `examples/basic_tools.py`) | 範例 | Python | `Module08/samples/10/requirements.txt` | 未找到範例專屬測試 | 2025-09-23 |
| `Workshop/samples/session01/` (`chat_bootstrap.py`) | 範例 | Python | `Workshop/requirements.txt` 共用 | 共用驗證/煙霧測試指令碼；沒有每節課程的測試檔案 | 2025-10-28 |
| `Workshop/samples/session02/` (`rag_eval_ragas.py`, `rag_pipeline.py`) | 範例 | Python | `Workshop/requirements.txt` 共用 | 共用驗證/煙霧測試指令碼；沒有每節課程的測試檔案 | 2025-10-28 |
| `Workshop/samples/session03/` (`benchmark_oss_models.py`) | 範例 | Python | `Workshop/requirements.txt` 共用 | 共用驗證/煙霧測試指令碼；沒有每節課程的測試檔案 | 2025-10-28 |
| `Workshop/samples/session04/` (`model_compare.py`) | 範例 | Python | `Workshop/requirements.txt` 共用 | 共用驗證/煙霧測試指令碼；沒有每節課程的測試檔案 | 2025-10-28 |
| `Workshop/samples/session05/` (`agents_orchestrator.py`) | 範例 | Python | `Workshop/requirements.txt` 共用 | 共用驗證/煙霧測試指令碼；沒有每節課程的測試檔案 | 2025-10-28 |
| `Workshop/samples/session06/` (`models_pipeline.py`, `models_router.py`) | 範例 | Python | `Workshop/requirements.txt` 共用 | 共用驗證/煙霧測試指令碼；沒有每節課程的測試檔案 | 2025-10-28 |
| `Workshop/notebooks/session01_chat_bootstrap.ipynb`, `session02_rag_pipeline.ipynb`, `session02_rag_eval_ragas.ipynb`, `session03_benchmark_oss_models.ipynb`, `session04_model_compare.ipynb`, `session05_agents_orchestrator.ipynb`, `session06_models_router.ipynb`, `session06_models_pipeline.ipynb` | 筆記本 | Jupyter / Python | `Workshop/requirements.txt` 共用 | 共用指令碼；未找到筆記本專屬測試套件 | 2025-11-18 |
| `Workshop/` 指南/配置 (`Readme.md`、Session01–Session06 指南、快速入門、疑難排解、 `.env.example`, `ENV_CONFIGURATION.md`、快速參考) | 文件 / 配置 | Markdown、環境配置 | `Workshop/requirements.txt` | 否/否 | 2026-10-10 |
| `Workshop/scripts/` (`lint_markdown_cli.py`, `validate_samples.py`, `test_samples.py`, `export_benchmark_markdown.py`) 及 `Workshop/tests/smoke.py` | 範例 / 驗證指令碼 | Python | `Workshop/requirements.txt` | 有；存在驗證、測試及煙霧測試指令碼 | 2025-10-28 |
| `WorkshopForAgentic/README.md`, `md/01.BuildAIAgentWithSLM.md`, `md/02.AIAgentOrchestrationAndWorkflows.md`, `md/03.Multi-SpeakerPodcastGenerationWithVibeVoice.md` | 文件 | Markdown | 共用 `code/Installations/requirements.txt` 程式碼 | 未找到文件測試 | 2026-01-04 |
| `WorkshopForAgentic/code/01.BasicAgent/00.BasicAgent-agent.ipynb`, `01.BasicAgent-tools.ipynb`, `02.BasicAgent-reasoning.ipynb`, `03.BasicAgent-websearch.ipynb` | 筆記本 | Jupyter / Python | `WorkshopForAgentic/code/Installations/requirements.txt` 共用 | 未找到測試 | 2026-01-18 |
| `WorkshopForAgentic/code/02.Workflow-MultiAgent/` (`01.AgentDevUI`, `02.WorkflowDevUI`, `03.Application` 代理程式/工作流程模組及 README) | 範例 / 配置 / 文件 | Python；清單未能確認 UI 執行階段 | `WorkshopForAgentic/code/Installations/requirements.txt` 共用； `.env` 存在配置檔案 | 未找到測試 | 2026-01-18 |
| `WorkshopForAgentic/code/03.GenerationAudio/` (`run_vibe_voice.sh`, `demo.wav`) 及 `code/Installations/requirements.txt` | 範例 / 配置 | Shell 及音訊產物；清單未能確認執行階段 | `WorkshopForAgentic/code/Installations/requirements.txt` | 未找到測試 | 2026-01-04 |

未找到獨立的課程範本資料夾、專用測驗應用程式，或存放於程式碼庫內的分類處理/寫作技能。翻譯政策透過 Co-op Translator 自動執行；未有編輯根目錄下自動生成的翻譯目錄。

## 第二階段：問題及拉取請求

初步試行發現兩個未結問題、此前 90 日內沒有已結問題，以及四個社群未結 PR (沒有 Dependabot PR)。未發現重複問題。所有項目起初均沒有標籤或指派人員。全部四個 PR 的 CLA 檢查均已通過，但未見其他必要檢查；GitHub 顯示 `UNSTABLE`；報告沒有建議合併任何 PR。

### 問題

| # | 標題 | 模組 | 類別 / 嚴重程度 | 狀態及重複項目 | 已採取的行動 |
|---|---|---|---|---|---|
| [#214](https://github.com/microsoft/edgeai-for-beginners/issues/214) | [zh-MO] 修正 Module06 Function Calling 教程中失效的目錄及無效的 enterprise 程式碼 | Module06 | 錯誤 / 內容錯誤；中等 | 未結；沒有重複項目；有相關 PR #215 隨後已關閉 | 已新增 `bug` 標籤並發佈已批准的評論。請保持未結，等待英文原文修正；不要編輯自動生成的翻譯。 |
| [#210](https://github.com/microsoft/edgeai-for-beginners/issues/210) | 提案：為 NXP i.MX 8M Plus 在 Module 04 加入 llama.cpp 指南 | Module04 | 功能改進；嚴重程度：否/不適用 | 未結；沒有重複項目；有相關 PR #212 | 已新增 `enhancement` 標籤並發佈已批准的評論。請保持未結，待維護者審核修訂後的 FRDM-i.MX95 範圍。 |

### 拉取請求

| # | 標題 | 類型 | CI / 衝突 | 風險 | 已採取的行動 |
|---|---|---|---|---|---|
| [#215](https://github.com/microsoft/edgeai-for-beginners/pull/215) | [Module06] 修正 zh-MO Function Calling 教程，並在原始碼中補上程式碼區塊結尾標記 | 社群 | CLA 已通過；未見其他檢查；沒有報告衝突 | 修改了自動生成的翻譯檔案 | 已新增 `documentation`，發佈已批准的翻譯政策評論，並按批准結案。 |
| [#213](https://github.com/microsoft/edgeai-for-beginners/pull/213) | [Fix] Workshop 及 Module07：將失效的相對連結指向現有頁面 | 社群 | CLA 已通過；未見其他檢查；沒有報告衝突 | 包含巢狀翻譯路徑，生成政策不明確 | 已新增 `documentation` 並發佈已批准的暫緩評論，等待維護者審核。 |
| [#212](https://github.com/microsoft/edgeai-for-beginners/pull/212) | 文件(module04)：加入 FRDM-i.MX95 實驗 | 社群 | CLA 已通過；未見其他檢查；沒有報告衝突 | 新增了硬件專屬實驗；有兩項審核意見需要解決 | 已新增 `documentation` 並提交了已批准的要求修改審核意見。 |
| [#211](https://github.com/microsoft/edgeai-for-beginners/pull/211) | [Module06] 加入 MCP 記憶及文件搜尋參考資料 | 社群 | CLA 已通過；未見其他檢查；沒有報告衝突 | 供應商專屬資源需要進行中立性審核 | 已新增 `documentation` 並發佈已批准的暫緩評論。 |

沒有合併任何 PR。報告建議額外結束問題/及 PR。

## 第三階段：內容發現及修改

### 已作出的修改

- 更新了英文原文中的 Foundry Local CLI 範例及檢查器。檢查器不再拒絕文件所述的 `foundry model info`, `download`，以及 `unload` 指令；有效範例已恢復。端點指引採用由以下項目回報的端點 `foundry server status`.
- 從選定的 Module08 及 Workshop 範例中移除固定連接埠後備設定。如需手動設定端點，範例現在會要求學員自行配置，而非默認假設某個連接埠。
- 修正或補充了 Module02 中 Gemma、Qwen、Phi 系列及 Phi Silica 的名稱、大小、授權、上下文、效能及 API 說明。
- 從簡介中移除缺乏支持或來源的效能及業務影響數據，並統一課程時長指引。Module08 各節課程估算合計為 28–38 小時，且範例工作時數有所重疊。
- 修正 Workshop 驗證指令碼缺陷，並加入本機環境、憑證及模型快取的忽略模式。
- 將 Module08 聊天應用程式的 Chainlit 需求更新至 2.12.0；靜態原始碼審查未發現有使用已更改的 MCP 配置路徑。
- 將 Module08 及 Workshop 的 Python 範例和筆記本遷移至 Foundry Local SDK 2.5.0，該版本預設使用 `foundry_local_sdk` 套件及程序內推論。統一 OpenAI 需求；在使用已綁定的 URL 前明確啟動可選的網絡服務；HTTP 請求使用已解析的模型 ID；顯示請求失敗情況；並修正 Workshop session06 路由器的匯入路徑。
- 以 Microsoft Foundry 專案/用戶端指引及部署名稱佔位符取代已停止使用的 GitHub Models 操作示範。範例要求核實正式推出（GA）的確切模型/版本/方案/及地區生命週期；不會將較後的停止日期視為較後的棄用日期的證明。
- 根據官方標籤頁面更新可執行的 Ollama 標籤，並加入警告，說明託管的 Phi-4 Managed Compute 方案會在雲端模型截止日期前停止提供。本機/開放權重模型的可用性與雲端停止提供分開處理。
- 已澄清，Chainlit 綁定所有介面屬部署配置，需要網絡控制。
- 修正 Module07、Workshop 及 WorkshopForAgentic 英文指南中的過時相對連結。
- 根據官方資料重新核實已聲明的 SDK 及套件 [PyPI](https://pypi.org/) 中繼資料及 [Foundry Local v2.5.0 發佈資訊](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0) （日期為 2026-12-13）。Foundry Local SDK 2.5.0 (是最新版本，仍被列為 Alpha 級別)；OpenAI Python 3.68.0、RAGAS 0.4.4 及 Chainlit 2.12.0 均為最新版本。Workshop 固定使用的版本現為支援 Python 3.11 的最新版本：datasets 5.2.0、NumPy 2.4.6、pandas 3.1.2、scikit-learn 1.9.1 及 Rich 15.0.0。NumPy 2.5 及 scikit-learn 1.10 要求 Python 3.12。Module08 `requests` 現為 2.34.2。
- 將 Session 2 的 RAGAS 範例及筆記本遷移至 `ragas.metrics.collections` ，並使用 `llm_factory`，因為 RAGAS 0.4.4 已將 `ragas.metrics` 實例標記為棄用，並計劃在 v1.0 移除。將範例 10 的程式碼片段更新為 LangChain 1.x `create_agent` 及 Semantic Kernel 的 `async_client` 與關鍵字 `kernel.invoke` 參數。從範例 09 `asyncio` 及 10 移除了已棄用的/PyPI 回移套件，以及未使用的 `langchain-community` 相依性。

### 仍待處理的重要發現

以下為靜態分析結果；並非所有外部來源均可存取，不確定的說法已標示。

| 範疇 | 發現 | 嚴重程度 | 狀態 / 證據 |
|---|---|---|---|
| Foundry Local SDK | SDK 2.5.0 使用 `foundry_local_sdk`，要求使用 `openai>=2.24.0`，並透過 `Configuration.WebService`配置可選的網絡服務；讀取已綁定的 URL 前，必須明確啟動該服務；HTTP 推論則需要已解析的模型變體 ID，而非目錄別名。舊程式碼使用舊版匯入方式及固定版本；範例 05/及 06 亦會忽略 404 錯誤並成功結束。 | 高 | SDK 遷移、相依性統一、 `WebService` 配置、明確啟動、顯示請求失敗情況，以及路由器路徑修正均已完成。 [標記為 SDK 2.5.0 的配置原始碼](https://github.com/microsoft/Foundry-Local/blob/releases/rel-2.5.0/sdk_v2/python/src/foundry_local_sdk/configuration.py) 證實了建構函數。前一 PR 頭提交上的 Windows 證據 `f166b3b64beaa85dedb65a3b9a3702e1fd00e16c` 確認了遷移問題；於 `e9febb0fe11e78186cc88ca80d44ff93ebb75acc` 進行的有限度 Windows 重新驗證確認了修正後的輔助函數及範例流程。其餘執行階段限制見第四階段。 |
| Electron 範例 08 | `electron-builder@28.3.2` 在 npm 中繼資料中不存在； `package-lock.json` 缺少，而且 README/指令碼引用了範例目錄中不存在的路徑。 | 高 | 尚未解決。 `npm ci` 沒有鎖定檔便無法繼續；未能進行相依性安裝/或建置。 |
| WorkshopForAgentic | 多個範例使用過時的 Microsoft Agent Framework API 及舊版 Ollama 用戶端參數；套件版本與執行階段需求亦不一致。 | 高 | 尚未解決；無法進行套件安裝及端對端 Ollama/DevUI 測試。 |
| Module01 | 靜態審查發現 PyTorch 量化、DirectML、OpenVINO、TensorRT、Qualcomm 及 Windows API 程式碼片段已過時或不受支援。 | 中至高 | 尚未解決。部分聲明所依據的供應商文件無法存取；審查證據及可信度已記錄於原始碼審核備註。 |
| Module04 | Olive、OpenVINO、MLX 及 Qualcomm QNN 課程包含已棄用或不受支援的指令、旗標、套件額外功能及 API。 | 高 | 尚未解決；未能完整取得或執行現行文件及相依項目。 |
| Module05 | Azure ML 範例使用了不受支援的 `DistillationJob` 建構模式；其他 Olive 指令和設定亦需要檢查。 | 中至高 | 已將 Azure ML 範例替換為文件所述的 SDK v2 `distillation()` API 和模型佔位符，因為根據生命週期政策，未能核實任何確切的產品。Olive 微調和 auto-opt 指令模式符合 [Olive 0.12.0 CLI 文件](https://microsoft.github.io/Olive/0.12.0/how-to/cli/cli-finetune.html)；其他自訂設定和資料集詳情仍未核實。未有執行 Azure 工作或 Olive 執行程序。 |
| Module06 | 部分 Agent Framework/MCP 範例和傳輸術語仍需要檢查；未有候選雲端模型通過嚴格的棄用前可用期限核實。 | 高 | 已更新 Foundry Local SDK 範例，DashScope 模型仍為佔位符。MCP/版本和其餘 Agent Framework 說明仍有待核實。 |
| 連結和來源 | 本機路徑檢查涵蓋 312 個 Markdown 內部/筆記本連結和 7 個本機圖片路徑；修正相對連結後，沒有缺失目標。由於網絡限制，標題錨點驗證，以及對許多 Learn、Hugging Face、Ollama、供應商和 MCP URL 的可靠檢查仍未完成。 | 不/適用 | 不要因主機無法連線而推斷其回應 404。請透過可連線至來源的網絡重新檢查外部連結和標題錨點。 |

這些修正並不能證明所有程式碼片段或執行階段都是最新的。下表將雲端退役承諾與本機/開放模型目錄的可用性分開列示；沒有退役日期並不代表保證可繼續使用。

## 模型清單和生命週期

已於 2026-12-12 檢查英文文件、範例、筆記本和設定。雲端八個月期限為 2027-08-12。已公布較早退役日期的託管 Phi-4 Managed Compute 產品不建議用於新的雲端部署。其他雲端範例使用部署佔位符，而非選定的模型 ID。亦已檢查下列每個可執行 Foundry Local 別名的最新目錄快照。目錄中有列出，只能證明該快照中的可用性，並不保證其生命週期達八個月。

| 仍有提及的模型名稱、別名和 ID | 供應商和用途 | 截至 2026-12-12 的可用性證據 | 生命週期和決策 |
|---|---|---|---|
| `Phi-4`, `Phi-4-mini-instruct`, `Phi-4-multimodal-instruct`, `Phi-4-reasoning` | Microsoft Foundry Managed Compute 產品；亦有以本機形式討論/開放權重模型系列 | [Microsoft Foundry 退役時間表](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule)，檢查日期為 2026-12-12；課程會區分託管產品和本機權重 | 這四項託管產品列明將於 2027-01-17 退役，早於期限。此日期不適用於本機/開放權重副本。新的雲端部署請勿選用這些託管產品。 |
| `your-deployment-name` (包括先前的 `gpt-4` 範例)；Foundry 專案端點和 OpenAI 相容資源端點 | Microsoft Foundry 雲端範例 | 目前的 Foundry 專案/用戶端及 OpenAI 相容端點指南，見 [Microsoft Learn](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/quickstart-github-models)，檢查日期為 2026-12-12 | 僅為佔位符；未有選定雲端模型 ID。已確認嚴格的棄用期限，但未能核實任何確切且符合條件、可確保至 2027-08-12 仍未棄用的 GA 產品。GitHub Models 已於 2026-07-30 退役；沒有保留可執行的 GitHub Models ID。 |
| `DASHSCOPE_MODEL` 使用 `qwen_dashscope` 供應商 | Alibaba Cloud Model Studio/Module06 中的 DashScope 範例 | 保留供應商設定；沒有硬編碼具體模型 ID。請參閱 [Alibaba Cloud Model Studio 棄用時間表](https://www.alibabacloud.com/help/en/model-studio/model-depreciation)，檢查日期為 2026-12-12 | 未有核實或選定特定模型。必須有明確的供應商生命週期證據，證明該確切模型不會在 2027-08-12 前棄用；僅有較遲的退役日期並不足夠。未有進行雲端呼叫。 |
| Foundry Local 別名： `qwen3-0.6b`, `qwen3-1.7b`, `phi-4-mini`, `phi-3.5-mini`, `qwen2.5-0.5b`, `qwen2.5-1.5b`, `qwen2.5-7b`, `qwen2.5-14b`, `qwen2.5-coder-0.5b`, `qwen2.5-coder-7b`, `gpt-oss-20b`, `deepseek-r1-7b`, `mistral-7b-v0.2`；已解析的變體 `qwen3-0.6b-generic-cpu:4` | Microsoft Foundry Local SDK/CLI、本機推論範例 | 每個可執行別名均已與下列快照中未封存的聊天完成項目配對 [Foundry Local on Azure Local 目錄快照](https://github.com/Azure-Samples/foundry-local-model-catalog/blob/87fb51b3926b4e5c41520bfbc3419972cf91a228/MODEL_CATALOG.md)，快照日期為 2026-12-09 (219 個項目)。Windows SDK 2.5.0 執行階段另行列出 51 個模型，並解析為 `qwen3-0.6b` ；其他別名未有在該桌面執行階段逐一查詢。 `qwen3-0.6b-generic-cpu:4`Azure Local 快照只確認目錄項目，並不代表每部裝置均可使用桌面 SDK。未找到已公布的逐模型退役時間表或八個月保證。僅在文字中提及的名稱包括 | 、裸名稱 `Phi-4`和 `deepseek-r1`， `llama-3.2`; `phi-4-mini-cpu` 只作為否定範例。這些名稱沒有記載為可執行的 Foundry Local 別名。 |
| Ollama 本機標籤： `phi4-mini:3.8b`, `phi4-mini:3.8b-fp16`, `phi4-mini:3.8b-q8_0`, `phi4-mini:3.8b-q4_K_M`, `phi3.5:3.8b-mini-instruct-q5_K_M`, `qwen2.5:3b`, `qwen2.5:0.5b-instruct-q5_0`, `qwen2.5:7b-instruct-q4_K_M`, `nomic-embed-text:latest`, `llama3.2:1b-instruct-q4_K_M`, `llama3.2:3b-instruct-q4_K_M`, `codellama:7b-code-q4_K_M`, `codegemma:7b-code-q4_K_M`, `llama3.1:8b-instruct-q4_K_M`, `tinyllama:1.1b-chat-v0.6-q4_K_M`, `qwen3:8b`；文字中的/範例名稱包括 `phi3`, `gemma3`, `llama3`, `mistral`和 `codellama` | Ollama 本機模型，見 Modules03/06 和 WorkshopForAgentic | 官方 [Ollama 標籤頁面](https://ollama.com/library) 已於 2026-12-12 檢查；已將確切的 TinyLlama 標籤修正為目前有列出的標籤。Linux 驗證環境無法直接擷取頁面。 | Ollama 的 [模型生命週期指南](https://docs.ollama.com/cloud/model-lifecycle)，檢查日期為 2026-12-12，指出雲端退役不影響本機模型，且沒有列出已安排的雲端退役。沒有公布逐標籤退役日期；目前的程式庫清單並非生命週期保證。 |
| 自訂 Ollama Modelfile 名稱： `enterprise-assistant`, `enterprise-model`, `production-model`, `phi4-mini-reasoning`, `phi4-mini-coder`, `phi4-mini-fc:3.8b-fp16` | 使用者建立的本機名稱，並非上游模型 ID | 由英文範例中的本機 Modelfile 建立 | 上游退役日期不適用於使用者建立的名稱；請另行檢查底層模型和來源。 |
| Hugging Face/開放權重 ID： `microsoft/Phi-4-mini-instruct`, `microsoft/Phi-3-mini-4k-instruct`, `microsoft/Phi-3.5-mini-instruct`, `Qwen/Qwen2.5-1.5B-Instruct`, `Qwen/Qwen2.5-7B-Instruct`, `Qwen/Qwen2.5-0.5B-Instruct`, `Qwen/Qwen2.5-Coder-7B-Instruct`, `Qwen/Qwen2.5-Math-7B-Instruct`, `google/gemma-3-4b-it`, `google/gemma-3n-E2B-it`, `google/gemma-3-8b-it`, `microsoft/bitnet-b1.58-2B-4T`, `meta-llama/Llama-3.2-1B-Instruct`, `meta-llama/Llama-3.2-3B-Instruct`, `meta-llama/Llama-3.1-405B-Instruct`, `deepseek-ai/DeepSeek-V3`, `microsoft/DialoGPT-small`, `microsoft/DialoGPT-medium`, `mlx-community/Mistral-7B-Instruct-v0.3-4bit`, `mistralai/Mistral-7B-Instruct-v0.2`, `mistralai/Mistral-7B-v0.1`, `mlx-community/CodeLlama-7b-Instruct-hf-4bit`, `mlx-community/Phi-3-mini-4k-instruct-4bit`, `qwen/Qwen-7B-Chat`, `vibevoice/VibeVoice-7B`, `sentence-transformers/all-MiniLM-L6-v2`以及 `mnist-12` ONNX 模型 | 本機/Modules02–06、Module08、Workshop 和 WorkshopForAgentic 中的自我託管或瀏覽器範例 | 儲存庫引用了這些 ID；官方 [Hugging Face 模型卡](https://huggingface.co/models) 及其連結的特定模型卡已於 2026-12-12 在可連線的情況下檢查。部分模型主機無法直接擷取。 | 引用的模型卡中繼資料未有列出已公布的退役日期。使用時必須檢查可用性；這並不代表保證可用八個月。 `vibevoice/VibeVoice-7B` 仍在此分支中引用；堆疊 PR #230 以官方方案取代該實驗路徑 `microsoft/VibeVoice-Realtime-0.5B`. |

只以系列名稱文字、否定範例或使用者提供的自訂 Ollama Modelfile 名稱出現的模型名稱，不視為已選定的部署。未有對任何雲端模型進行推論測試；亦未核實雲端驗證是否可用。

### 雲端生命週期期限檢查

官方 [Microsoft 退役時間表](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) 區分棄用欄位和退役日期。候選模型的 `gpt-4.1-nano` 版本 `2025-04-14` 在 [Foundry 模型目錄](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure)中列為 GA，而 [區域可用性表](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability) 列出其於 East US 2 提供 Global Standard。其生命週期資料列顯示，棄用日期 **“不早於 2027-04-14”** ，退役日期為 **2028-04-13**. 退役日期晚於期限，但已公布的最早棄用日期早於期限；因此，此候選模型不能證明其至 2027-08-12 仍未棄用。根據使用者確認的政策，不予選用。部署名稱/和資源設定仍為佔位符。

該 [退役時間表](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) 列明 `gpt-oss-120b` 版本 `1` 為 GA，退役日期為 2027-09-15；但 [Microsoft Foundry 模型目錄](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) 將該產品標示為 Preview。由於這些官方頁面的生命週期狀態不一致，因此不建議採用。

### Foundry Local 別名目錄交叉檢查

2026-12-09 的 Azure Local 目錄快照，包含英文來源清單中全部 13 個可執行 Foundry Local 別名目前的 CPU 聊天完成項目。此快照是 Foundry Local on Azure Local 的登錄檔/目錄參考；並不保證每個項目都會出現在每部 Foundry Local SDK 2.5.0 桌面裝置上。確切的執行階段可用性取決於硬件/和目錄。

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

## 階段 4：範例和筆記本驗證

狀態用以區分靜態驗證和實際執行階段測試。 `🔒` 表示因所需的本機服務、憑證、硬件或平台而無法進行執行階段驗證。 `❌` 表示有文件記錄的乾淨安裝/建置目前無法完成。

Windows 筆記本使用隔離程序並明確設定環境；完成隔離安裝後，略過筆記本中的套件安裝儲存格。驗證器沒有更改已儲存的 Foundry 設定或預設模型快取。

| 範例或筆記本組別 | 狀態 | 指令/證據和限制 |
|---|---|---|
| Module07 平台範例 | 🔒 需要平台驗證 | 此檢出版本僅有文件；未找到可建置的 Windows 專案。Windows ML/無法在 Linux 上執行 Phi Silica。 |
| Module08 範例 01 | ✅ 指定的成功和失敗路徑均已通過；筆記本待驗證 | 在確切的 Windows HEAD `ee9ac9d209f378f97c4fac184750bc6a25f20ccd`上，指定的 HTTP 200 推論和結構化 404 處理均順利結束。筆記本仍需要已設定的 HTTP 端點。 |
| Module08 範例 02 | ✅ 確切來源中的預設串流案例已通過；完整範例待驗證 | 在確切的來源修訂版本 `8c8920e222565fbb460c7a77aeffbb75e7e34f65`上，原有串流路徑使用了 `max_tokens=512` 以及來源新增的 `/no_think` 開關，並傳回 565 個可見內容字元，其中 `finish_reason=stop`沒有警告，結束碼為 0。先前的 `f2c75e...` 空/長度結果仍有記錄於下文；不推測其原因。未有聲稱完整範例或筆記本已通過。 |
| Module08 範例 03 | ✅ 基準測試執行已完成 | 在確切 HEAD 上進行的指定 Windows 檢查 `ee9ac9d209f378f97c4fac184750bc6a25f20ccd` 已完成基準測試流程。沒有就更廣泛的探索或模型生命週期作出聲稱。 |
| 模組08 範例 04 | 🔒 套件無法提供，構成阻礙 | Chainlit 已更新至 2.12.0，但其 `literalai` 相依項目無法在隔離的驗證環境中安裝。更新後的 SDK 整合尚未完成乾淨安裝或執行時檢查。 |
| 模組08 範例 05 | ✅ 針對性的成功及失敗路徑測試已通過 | 在精確的 Windows head 上 `ee9ac9d209f378f97c4fac184750bc6a25f20ccd`，針對 HTTP 200 和結構化 404 的測試均順利結束。較早前的三次呼叫推論亦已通過；此處不聲稱已完整執行筆記本。 |
| 模組08 範例 06 | ✅ 針對性的成功及失敗路徑測試已通過；筆記本待執行 | 在精確的 Windows head 上 `ee9ac9d209f378f97c4fac184750bc6a25f20ccd`，針對 HTTP 200 和結構化 404 的測試均順利結束。筆記本隔離防護仍受測試框架限制。 |
| 模組08 範例 07 | 🔒 套件無法提供，構成阻礙 | 需求已與 SDK 2.5.0 對齊；驗證環境阻止安裝相依項目，因此未測試直接 API、串流及 SDK 呼叫。 |
| 模組08 範例 08 (Electron) | 🔒 未執行；未驗證乾淨安裝 | JavaScript SDK 2.0.0/執行時 2.5.0 的指引及程式碼已更新。Node/npm 安裝及執行時檢查未獲授權；缺少的 `package-lock.json` 仍令可重現的乾淨安裝無法進行，而 Electron builder manifest 問題仍未解決。 |
| 模組08 範例 09 | ❌ 因 agentic_system 套件 | 在 Windows 上， `f55fc4844a2d2b516176afbae08904bfebb9746c`SDK/OpenAI 匯入成功，但範例在缺少 `agentic_system.base_agent`時停止。已簽出的套件亦缺少其協調程式所匯入的其他模組；這需要更廣泛的實作，不應視為 SDK 故障。 |
| 模組08 範例 10 | ✅ 針對性的成功及失敗路徑測試已通過 | 在精確的 Windows head 上 `ee9ac9d209f378f97c4fac184750bc6a25f20ccd`，工具在 HTTP 200 時傳回文字，並在 404 時傳回結構化失敗；兩個子程序均順利結束。 |
| Workshop Python 工作階段 01–06 (8 個指令碼) | ⚠️ 僅測試所選案例；未完整通過指令碼/筆記本 | 在 `f2c75e...`，工作階段01 的標準/串流傳回 442/503 個字元；工作階段05 的研究/最終輸出為 25/25；工作階段06 的管線計劃/步驟/最終輸出為 236/82/175/161/171；全部均以 `stop`結束。保留模型的路由器摘要傳回 131 個字元，並顯示截斷警告。在精確的來源修訂版本 `finish_reason=length` 上，原始路由器摘要路徑傳回 785 個可見字元，並有 `8c8920e222565fbb460c7a77aeffbb75e7e34f65`，來源新增的 `max_tokens=512`，沒有警告，且結束代碼為 0。只有工作階段01 較早前因推理預算造成的情況有直接測量；未推斷路由器較早前長度結果的成因。未呼叫任何未快取路由。工作階段02 的 RAG 評估 `/no_think`, `finish_reason=stop`推論仍因缺少/而受阻；另外，RAGAS 0.4.4 已在隔離的 Python 3.12 環境中成功安裝 `sentence_transformers`及 API 匯入相容性。 `pip check` 模組08 筆記本 |
| 已嘗試 5 個 (⚠️ 僅靜態檢查；未在更新後的 head 上執行) | 在前一個 head 上 | ，無頭模式 `f166b3b64beaa85dedb65a3b9a3702e1fd00e16c`已嘗試執行 13 個筆記本，沒有任何端對端測試通過。最先出現的錯誤是缺少 `nbconvert` 、Chainlit、舊版 SDK 匯入，或測試框架防護。筆記本其後已完成遷移及語法檢查，但未有證據顯示曾在目前的 head 上進行推論或完整執行。 `BASE_URL`Workshop 筆記本 |
| 所選儲存格，另加工作階段04 的針對性檢查 (⚠️ 僅檢查所選設定步驟；未完整執行筆記本) | 較早前所選設定檢查及工作階段04 修正記錄如下。在精確的 Windows head 上 | ，工作階段04 筆記本的針對性設定及實際非空推論均已通過。此處不聲稱已完整執行筆記本。工作階段06 路由器未快取的程式碼 `ee9ac9d209f378f97c4fac184750bc6a25f20ccd`分類模型仍受下載防護阻止。/WorkshopForAgentic Act 1 筆記本 |
| 🔒 未執行 (4) | 靜態語法檢查已通過；在 Windows 前一版本上的檢查啟動了首個程式碼儲存格，但因缺少相依項目而停止。未驗證 Ollama 模型下載及目前的 Agent Framework 行為。 | WorkshopForAgentic Acts 2–3 |
| 🔒 需要 Ollama | Agent Framework / 音訊執行時 / Python 編譯已通過；未執行工作流程、DevUI、語音生成及人工審批關卡。靜態檢視發現 API 用法不相容。 | 模組 03–06 的行內程式碼 |
| 🔒 未執行 | 僅對 Markdown 片段進行靜態檢視。未找到專用的可執行測試框架。 | Windows 執行時證據 |

### 原始 Windows 檢查是在已凍結的前一個 PR head

上進行。環境使用 Windows、Python `f166b3b64beaa85dedb65a3b9a3702e1fd00e16c`、Foundry Local SDK **3.13.14**, 、OpenAI SDK **2.5.0**, ，並只讀檢視 CLI **3.65.0**, CLI 說明已確認 **0.14.0**. ，以及 `model info`, `model download`；這並非執行命令。 `model unload`2 項模擬工具測試 **2/該**, 8 項靜態驗證器 **8/項針對**, 53 個 Python 檔案的 AST 檢查 **，以及對**, 17 個筆記本的語法檢查 **均已通過。另一次無頭模式** 執行嘗試了 13 個筆記本，沒有任何端對端測試通過；上表列出相關阻礙。在 Foundry Local SDK 2.5.0 冒煙測試中，程序內聊天 `nbconvert` 串流及 localhost HTTP 聊天/SSE 均已通過，並使用別名/，解析為 `qwen3-0.6b`593 MB、CPU，且未標示為已棄用；該執行時目錄列出 51 個模型 `qwen3-0.6b-generic-cpu:4` (。SDK 2.5.0 要求)；Workshop 舊版 OpenAI 固定版本及較舊的範例專用 SDK 固定版本均不相容，現已完成對齊。應用程式、快取及記錄路徑均已隔離；已儲存的 Foundry 設定及預設快取沒有變更。 `openai>=2.24.0`另一次在 Windows 上對 PR head

進行的檢查確認，較早前原始 Module08 範例 01 `f55fc4844a2d2b516176afbae08904bfebb9746c` 06 曾成功進行 HTTP 200 推論；範例02 在該較早的 head 上收到串流 HTTP 200。在精確的執行時測試 head/05/上，針對 Module08 範例 01 `ee9ac9d209f378f97c4fac184750bc6a25f20ccd`10 的成功案例及結構化 404 案例均順利結束，而範例03 的基準測試亦已完成。範例02 收到 HTTP 200，但顯示零個回應字元；之後再次測試傳回 247 個內容字元，並以/05/06/結束；其成因仍未確認。在同一 head 上，Workshop 工作階段03 的基準測試執行、工作階段04 的受控同模型比較，以及共用輔助程式均已通過。工作階段01 的標準 `finish_reason=length`串流、工作階段05 的最終輸出、工作階段06 管線的第三個/最終輸出，以及保留模型的路由器摘要，雖然收到 HTTP 200，卻均顯示零個字元。另一次診斷直接測得 Workshop 工作階段01 的標準回應使用了 120 個完成 token 中的 119 個作推理，內容為零；串流 token 用量無法取得。/Qwen3-0.6B 模型卡 [記載](https://huggingface.co/Qwen/Qwen3-0.6B) 作為軟性開關；此證據只支持將其用於工作階段01。 `/no_think` 在來源修訂版本

上的有限重測執行了五個程序，收到 11 個 HTTP 200 回應，沒有程序失敗或逾時。Module08 範例02 的串流在 `f2c75e2583fb8b0d36c9f69ba9246ad3f352c6db` 仍傳回零個可見內容；其達到上限時的空內容警告亦有顯示。Workshop 工作階段01 的標準 `finish_reason=length`串流傳回 442/503 個內容字元，並有/及 `finish_reason=stop` 兩者均存在於來源提供的提示中。Workshop 工作階段05 的研究 `/no_think` 最終輸出為 25/25 個字元；工作階段06 管線計劃、步驟 1–3 及最終輸出共傳回 236/171 個字元；全部均以/82/175/161/結束。較早前工作階段05 及管線的空輸出，未有在這些所選案例中重現。保留模型的路由器摘要傳回 131 個字元，以 `stop`結束，並顯示截斷警告 `length`示範預覽顯示 100 個字元 (。這些是針對來源流程的檢查，並非完整執行範例或筆記本；未推斷範例02 或路由器輸出的成因。未呼叫任何未快取的路由器路由；工作階段02 的相依項目阻礙及上文工作階段04 的針對性筆記本結果維持不變。)在精確的來源修訂版本

上，Windows 工作階段只執行了兩個所要求的原始來源預設路徑，每個流程各進行一次 HTTP 200 請求。Module08 範例02 串流使用 `8c8920e222565fbb460c7a77aeffbb75e7e34f65`及來源新增的 `max_tokens=512` 開關，傳回 565 個可見字元，以 `/no_think` 結束，沒有顯示警告，且結束代碼為 0。Workshop 工作階段06 路由器使用其未變更的來源提示，來自 `finish_reason=stop`，並使用相同的來源設定選項；傳回 785 個可見字元 `__main__.tests[1]`示範預覽顯示 100 個字元 (，以)結束，沒有顯示警告，且結束代碼為 0。沒有測試框架提示 `stop`選項覆寫、額外流程、重試、失敗或逾時。結果確認這兩個預設路徑可正常運作，但不能確定較早前截斷的成因，亦不代表完整範例/筆記本測試已通過。Windows 工作階段報告兩個模型均已卸載、兩個管理器均已關閉、兩個由測試擁有的服務均已停止、沒有殘留私人 Python 程序，並已移除暫存應用程式/記錄/中繼資料狀態。該工作階段沒有進行安裝、下載、來源或 GitHub 變更，也沒有變更已儲存設定或/預設快取。/在

上進行的有限 Windows 再驗證確認，使用 `e9febb0fe11e78186cc88ca80d44ff93ebb75acc` 成功初始化輔助程式；Workshop 工作階段 01 `Configuration.WebService(urls=...)`06 管線的實際 HTTP 200 推論已通過，工作階段01 使用串流。工作階段02 仍因缺少/03/04/05/而受阻。工作階段06 路由器的一般摘要使用保留模型，而所選的未快取專用模型則遭下載防護拒絕。七項直接端點政策案例已通過 `sentence_transformers`拒絕遠端 HTTP、HTTPS 語法上獲接受，以及允許 loopback HTTP (；沒有發出遠端端點請求。Module08 範例05 的 HTTP 404 現在會以非零狀態結束；範例10 的 HTTP 200 及結構化 404 探測均順利結束，沒有 atexit 例外。此 head 上所選的八項筆記本設定檢查並非完整執行筆記本；結果已記錄於上文。在精確的目前 head)上，原始工作階段04 的儲存格 7 `d51dcacfb0b8af01ca208cfc5aa2dfa316745c22`15 已通過/9/13/；端點設定完成，並已綁定傳回的用戶端。透過筆記本原始 `nbconvert`進行的有限斷言，使用保留的模型變體，傳回 HTTP 200、非空的問候文字及總共 28 個 token。此針對性成功不代表完整執行筆記本，也不會改變其餘阻礙。所有由測試擁有的資源均已停止 `run()` 關閉及卸載；沒有殘留私人 Python 程序。暫存 SDK/Jupyter 狀態已清理，沒有進行安裝、模型下載、來源/公開變更，亦沒有變更已儲存設定或/預設快取。/其他驗證：

靜態 JSON

- 程式碼儲存格語法檢查：17 個筆記本及 148 個一般 Python 程式碼儲存格；IPython magic 已排除在 AST 解析之外。/：已通過；這不能取代相依項目安裝或 Electron 測試。
- `node --check Module08/samples/08/electron.js`：已通過，涵蓋 97 個 Markdown 檔案。Workshop 測試套件已通過
- `python Workshop/scripts/lint_markdown_cli.py --verbose`Workshop 範例驗證已通過 **12/12**; 已變更範例的 **8/8**. 筆記本程式碼已通過 Python 編譯、筆記本 JSON 解析及已變更程式碼儲存格語法檢查。/在
- 進行的精確來源重測確認，兩個預設路徑均使用 `8c8920e222565fbb460c7a77aeffbb75e7e34f65` 及其來源設定的 Qwen3 選項傳回非空文字。此結果不能確定較早前截斷的成因，也不代表完整範例 `finish_reason=stop` 筆記本已完成。/由於較早前遇到套件無法提供的阻礙，完整安裝 Workshop 相依項目仍未獲驗證；在 Python 3.12 上，RAGAS 0.4.4 及其相依項目的針對性隔離安裝已成功，且
- 及範例 API 匯入探測均已通過。沒有包含內部套件來源的詳細資料。針對性的 Windows 環境確認 Foundry Local SDK 2.5.0 要求 `pip check` ，而需求現已對齊。 `openai>=2.24.0`無法使用； `pip-audit` 因缺少 Electron lockfile 而無法執行；未找到 .NET 專案檔案，無法進行 `npm audit --omit=dev` Linux 環境缺少 `dotnet list package --vulnerable`.
- 及 `foundry`, `ollama`；Windows 則提供了上文所述的隔離 SDK 及筆記本檢查。未找到 .NET 專案檔案。未安裝 Azure CLI，因此未驗證雲端驗證，亦未執行雲端測試。無法進行 GPU 及 NPU 驗證。 `jupyter`/`nbconvert`2026-12-13 SDK
- API 更新，在 Windows 上以 Python 3.13.14 於隔離虛擬環境中執行，並使用已設定的套件索引/沒有記錄套件來源的詳細資料 (沒有記錄套件來源的詳細資料):
  - **相依項目解析:** 已更新的 Workshop 套件組已安裝，並且 `pip check` 乾淨安裝及僅二進位檔解析均已在 Python 3.11、3.12 和 3.13 上通過。同一批版本亦成功解析範例 09。範例 10 在 Python 3.13 上安裝時 `pip check` 安裝乾淨，但跨版本試行執行受到阻礙，因為 Semantic Kernel 的 `pybars4` 相依項目只發佈了來源發行套件。Module08 的解析仍受阻，因為測試索引缺少 Chainlit 固定使用的版本 `literalai==0.1.201`，而此版本已在 PyPI 發佈。
  - **所用的 OpenAI 版本:** 測試索引上最新的 OpenAI 發行版本是 3.65.0，因此 API 形式以 3.65.0 而非 3.68.0 的最低版本作檢查。
  - **儲存庫檢查:** Workshop 測試全部通過，12/12；範例驗證通過，8/8；Markdown CLI lint 檢查亦已通過。
  - **RAGAS 端對端執行:** 遷移後的 Session 2 指令碼執行了兩次，退出碼為 0。其 Notebook 程式碼儲存格亦全部執行，三項指標均成功，退出碼為 0。兩者均使用 `FOUNDRY_LOCAL_ENDPOINT` 連接至一個隔離的 SDK 2.5.0 網絡服務，該服務提供快取的 `qwen3.5-0.8b-generic-cpu:3`，而非預設的 `qwen3-0.6b`.
  - **LangChain 和 Semantic Kernel:** LangChain `create_agent` 與 Semantic Kernel 的聊天及 `kernel.invoke` 呼叫均成功連接至同一端點。由於該模型拒絕結構化工具呼叫，因此未執行工具呼叫。
  - **隔離:** 應用程式和日誌路徑均已隔離，快取的模型檔案亦未更改。SDK 以相同大小重寫了快取的 `foundry.modelinfo.json` 中繼資料檔案；沒有比對其內容。

## 階段 5：安全審查

| ID | 範疇 | 發現 | 嚴重程度 | CVE 或 CWE | 修正措施 | 披露途徑 |
|---|---|---|---|---|---|---|
| S1 | 受限制的安全跟進 | 經編輯遮蔽的掃描在可存取的歷史記錄中發現一項可能符合憑證模式的內容。其有效性和影響尚未確認；詳情不予披露。 | 高 (暫定；需要私下驗證) | 不予披露 | 私下驗證；如有效，請撤銷/並更換憑證，並評估如何補救歷史記錄。此處不會公開任何詳情或憑證值。 | 私人報告途徑；未有提交報告。 |
| S2 | 本機伺服器暴露 | 數個本機範例先前會繫結至所有網絡介面。 | 低 | CWE-668 | 已將本機預設設定改為 loopback；雲端容器範例仍會繫結至容器介面，並要求使用經驗證且受存取控制的入口。 | 公開文件修正 |
| S3 | Chainlit 相依項目 | 先前宣告的發行版本受到私人相依項目警示影響；詳情不予披露。 | 高 (警示詳情不予披露) | 不予披露 | 已將宣告的發行版本更新至 2.12.0；由於測試環境無法取得套件，乾淨安裝和執行時驗證仍受阻。 | 公開相依項目更新；諮詢詳情仍屬私人資料 |
| S4 | RAG 評估相依項目 | [GHSA-95ww-475f-pr4f](https://github.com/advisories/GHSA-95ww-475f-pr4f) 將 `>=0.2.3, <=0.4.3` 列為受影響版本，且沒有已修補版本。 [上游 RAGAS 0.4.4 發行說明](https://github.com/vibrantlabsai/ragas/releases/tag/v0.4.4) 明確指出已修正 CVE-2026-6587。 | 低 | CVE-2026-6587 | 已將 Workshop 的 RAGAS 固定至 0.4.4，版本不在受影響範圍內。隔離的 Python 3.12 安裝及 `pip check` 均已通過；範例的舊版指標匯入、 `Dataset`, `ChatOpenAI`，以及 `evaluate` 引數均相容。未執行完整評估/模型推論。2026-12-13 跟進：範例和 Notebook 現已使用 `ragas.metrics.collections` API，階段 4 亦記錄了其端對端執行結果。 | 公開相依項目更新 |
| S5 | Workshop 遠端端點 | 非 loopback 的 HTTP 端點可在沒有傳輸加密的情況下傳送提示和回應。 | 中 | CWE-319 | helper 現在要求使用 HTTPS，但 localhost/loopback 除外；一項針對性單元測試及七項 Windows 端點政策測試均已通過。未有向遠端端點發出請求。 | 已在此 PR 中修正 |

經編輯遮蔽的掃描嘗試掃描所有六個本機 refs 及稀疏工作樹。掃描時涵蓋了七個僅存在於分支的提交，但由於缺少 2,785 個 Git 物件，未能完成完整歷史記錄掃描；稀疏檢出排除的檔案及遭忽略的工作樹檔案亦未有掃描。其後的跟進變更則以 Gitleaks 單獨掃描了已變更檔案，沒有發現匹配項。此檢出並非淺層檢出，從 `origin/main`可到達 656 個提交，但這並不代表已完整涵蓋秘密掃描。歷史記錄中的發現需要私下驗證；私人諮詢/報告端點無法使用，因此未有提交報告。協調人確認 Dependabot 警示和安全更新、秘密掃描及推送保護均已啟用；沒有回傳任何未解決的秘密掃描警示。另一項私人相依項目警示的詳情仍不予披露，且其版本未有更改。S4 記錄了公開的 RAGAS 安全公告及上游 v0.4.4 發行版的修正。這並不表示所有相依項目或範例都安全： `pip-audit`, `npm audit`，而 .NET 漏洞檢查亦未完成。在已檢查的工作流程集合中未找到 CodeQL 工作流程，但 PR 的 CodeQL 狀態檢查已通過。此處不會重現任何憑證值或位置。

針對性的唯讀程式碼審查發現了 S5。目前的原始碼變更已加入 HTTPS 要求，回歸測試及七項 Windows 端點政策測試均已通過；沒有向遠端端點發出請求，最終緩解措施亦未經獨立重新審查。歷史匹配項及未完成的相依項目審核仍未解決。

## 階段 6：新發現事項分類

| ID | 模組或路徑 | 發現 | 類別 / 標籤 | 嚴重程度 | 決定 | 相關 issue 或 PR |
|---|---|---|---|---|---|---|
| T1 | 英文文件及 Workshop Notebook | Foundry Local CLI 指令過時，且端點假設固定不變 | 內容錯誤 / `documentation` | 高 | 在此分支修正；其餘舊版 SDK/API 用法需要針對性跟進 | #214 與 Module06 相關；大部分路徑沒有直接對應項目 |
| T2 | Module02 及導言 | 模型識別碼錯誤、對模型的不受支援說法，以及缺乏來源的量化主張 | 內容錯誤 / `documentation` | 中至高 | 已套用修正；不確定的說法已加上限定或移除 | 未有識別到 |
| T3 | Workshop/指令碼 | 驗證指令碼有語法/匯入/狀態/輸出處理缺陷 | 損壞的範例 / `bug` | 中 | 在此分支修正；驗證器通過 8/8 | 未有識別到 |
| T4a | Module08 範例 01–07 及 09–10 | Foundry Local Python SDK 呼叫未能一致符合所宣告的相依項目版本 | 損壞的範例 / `bug` | 高 | 已提交經批准的 issue [#219](https://github.com/microsoft/edgeai-for-beginners/issues/219)；記錄支援的版本，並遷移或固定受影響的範例。 | 沒有直接對應項目； #214 涉及翻譯報告 |
| T4b | WorkshopForAgentic Acts 1–3 | Agent Framework 和 Ollama 範例使用不一致或過時的 API 及相依項目 | 損壞的範例 / `bug` | 高 | 已提交經批准的 issue [#223](https://github.com/microsoft/edgeai-for-beginners/issues/223)；在宣稱支援端對端功能前，先統一套件版本、API 和設定指引。 | 未有識別到 |
| T5 | Module08 範例 08 | 所宣告的 Electron builder 版本無效、缺少 lockfile，而 README/中亦缺少指令碼路徑 | 損壞的範例 / `bug` | 高 | 已提交經批准的 issue [#224](https://github.com/microsoft/edgeai-for-beginners/issues/224)；修正資訊清單及所引用的檔案，然後驗證安裝/建置/測試。 | 未有識別到 |
| T8 | 相依項目 | 一項私人警示沒有已修補的發行版本；套件/諮詢詳情在此不予披露 | 安全 / 私人 | 低 (警示中繼資料) | 供維護者記錄；在上游修正推出前，未有更改版本。 | 私人 Dependabot 警示 |
| T6a | Module01 | 平台和推論範例包含不受支援或過時的 API 用法 | 內容錯誤 / `documentation` | 中至高 | 已提交經批准的 issue [#218](https://github.com/microsoft/edgeai-for-beginners/issues/218)；根據官方參考資料檢查可執行的程式碼片段。 | 未有識別到 |
| T6b | Module04 | 最佳化框架指令、旗標及套件 extras 需要核實和修正 | 內容錯誤 / `documentation` | 高 | 已提交經批准的 issue [#222](https://github.com/microsoft/edgeai-for-beginners/issues/222)；逐一核實各框架的操作說明，並更新不受支援的步驟。 | #210 是另一項硬件指南增補項目 |
| T6c | Module05 | 蒸餾和微調範例包含不受支援的 Azure ML/Olive 進入點或未經核實的設定 | 內容錯誤 / `documentation` | 中至高 | 已提交經批准的 issue [#220](https://github.com/microsoft/edgeai-for-beginners/issues/220)；Azure ML 呼叫方式已修正，Olive CLI 方式亦已根據官方文件檢查，但方案選擇及其他設定仍待核實。 | 未有識別到 |
| T6d | Module06 | Agent Framework、函式呼叫及 MCP 範例需要核實 API/版本 | 內容錯誤 / `documentation` | 高 | 已提交經批准的 issue [#221](https://github.com/microsoft/edgeai-for-beginners/issues/221)；根據現行官方參考資料更新範例及傳輸術語。 | #214 與翻譯報告相關； #211 提議另一項 MCP 資源 |
| T7 | 受限制的安全發現 | 可能含有敏感資料的匹配項需要私下驗證；詳情不予披露 | 安全 / 私人 | 待驗證，尚未分配 | 需要私人報告；由於端點無法使用，未有提交報告。 | 沒有公開 issue/PR |

Fleet PR #226，處理 issue #218 在 Module01 中僅根據已索引摘錄檢查供應商文件。無法進行硬件執行測試，多個供應商網站亦無法連線；自動化秘密掃描和 CodeQL 均無法使用，因此新增文字以人手檢查。這並不能證明硬件驗證或自動化安全/程式碼掃描涵蓋已完成。其後的最新版本 `268fd9f2d00835a165d51783aa0ae7200677db17` 報告更新後的 Python/.NET 先決條件及 SDK/CLI 指引，僅進行 CPU API 檢查。TensorRT GPU、Apple Metal 及 Qualcomm/NPU 驗證均未執行。文件亦記錄了有條件的 `opentelemetry-sdk<1.46` Olive 0.13.0 匯入失敗的解決方法。

其他獨立堆疊 PR 的額外證據，不代表本 PR 或其基礎分支的證據。Fleet PR [#227](https://github.com/microsoft/edgeai-for-beginners/pull/227) (Module05，最新版本 `6adbac677ed383566eae997e78607048e378336c`) 報告了 Azure SDK 匯入及離線工作建構、Olive 0.13.0 旗標/extras 及圍欄程式碼語法均已核實。未有執行雲端訓練、GPU 微調、模型下載或 ONNX 轉換。蒸餾 API 仍屬實驗性，亦未核實符合條件的雲端模型八個月棄用日期。Fleet PR [#228](https://github.com/microsoft/edgeai-for-beginners/pull/228) (Module06) 報告了官方 SDK 參考資料/簽章、Python 語法、計算器/企業級 mock，以及真實的 MCP 2.3.0 loopback 往返測試；未有執行即時模型推論，亦未進行專門的自動化秘密掃描、審查或 CodeQL 掃描。 #214 的英文 TOC 已可正常解析； #228 修正了缺失的圍欄及計算器，翻譯未有更動。這些驗證只適用於各自獨立的堆疊 PR。

Fleet PR [#229](https://github.com/microsoft/edgeai-for-beginners/pull/229) (Module08/範例/08 Electron，最新版本 `2caa3987571bc1bc328e3ef4f3b76cb20ad3b46d`) 報告了九項隔離測試、現有 Node 語法檢查、JSON/路徑檢查及八項相依項目中繼資料檢查。未有執行 npm、啟動應用程式、產生 lockfile，或驗證 Windows 安裝、推論、封裝及即時目錄；由於目錄/網站 DNS 無法使用，因此只檢查了已發佈的 SDK 2.5.0 介面。Fleet PR [#230](https://github.com/microsoft/edgeai-for-beginners/pull/230) (WorkshopForAgentic，最新版本 `58a34022e1bd1cb2d071cac6f2bfadfd80f61485`) 報告了套件安裝、API 簽章、編譯及七項模擬 Notebook/核准測試。未有執行端對端 Ollama、DevUI、網絡搜尋或音訊流程，亦未進行專門的諮詢、秘密、審查或 CodeQL 掃描。其後的最新版本 `2532c0d06178ed1a6ddbed40e07060a01b948ba3` 以官方版本取代社群版 VibeVoice-7B 路徑，並使用 `microsoft/VibeVoice-Realtime-0.5B` 報告了一段 21.5 秒的雙人聲 CPU 音訊片段；完整節目、GPU/MPS 及可聽取免責聲明的檢查仍未經驗證。這些驗證只適用於各自獨立的堆疊 PR。

Fleet PR [#231](https://github.com/microsoft/edgeai-for-beginners/pull/231)，處理問題 #222，透過五個 Module04 演示逐步教學，並針對 `content-validation/2026-12-12`，報告 Linux/Python 3.12 OpenVINO/NNCF 合成 CPU 量化與壓縮，以及 QNN ONNX 準備和參考推論。另報告 21 項 Python、53 項 Bash 及 1 項 JSONL 語法檢查；已檢查已發布的 Olive 套件旗標和 MLX 剖析器；亦已檢視 GenAI API。未執行原生 llama.cpp 建置、完整模型匯出/生成、Metal/GPU/NPU/QNN SDK 執行；亦未下載任何權重。Olive 原始碼回傳 404，而 Qualcomm 的直接下載失敗，因此改用已發布套件及官方搜尋結果作為依據。無法使用受管理的審查、CodeQL、機密掃描及安全公告工具；本機模式掃描和 `pip check` 均已通過。這仍是獨立的 fleet 證據，並非對 #225 的驗證；沒有任何內容被合併或關閉。

以上七個公開問題是在用戶批准試行計劃後提交。每個問題均使用現有的錯誤報告範本及現有的 `bug` 或 `documentation` 標籤。受限制的安全發現沒有公開提交。

## 第 7 階段：內容更新範圍

編輯集中於已確認且可信度高的修正，而非重寫每一課。各模組的 README 尚未統一採用概覽/目標/先決條件/設定/執行/疑難排解/安全/後續步驟的結構，且多個程式碼範例仍與目前套件不相容。沒有編輯任何翻譯。 `CHANGELOG.md` 記錄了本次審查的更新。

## 第 8 階段：交付阻礙及建議的後續步驟

- 私下核實受限制掃描所匹配的項目；如屬有效憑證，請更換該憑證，並評估是否需要修復歷史紀錄。沒有提交私人報告；由於無法取得所需的 Git 物件，掃描未能完整涵蓋所有歷史紀錄。
- 在聲稱 Module08 或 Workshop 已端對端相容前，先修正目前 Foundry Local SDK 不匹配的問題。
- 修復 Electron 範例的依賴項清單/鎖定檔及缺失的引用檔案，然後執行其單元測試和建置檢查。
- 將 WorkshopForAgentic 移植至目前的 Agent Framework/及 Ollama API，並執行 Acts 1–3，包括核准關卡。
- 替換或明確標示未經驗證的 Module01/04/05//06 API 程式碼片段為概念示例，然後根據可存取的官方來源核實。
- 在已配置環境中執行 Notebook，並審核依賴項；在受支援的硬件上驗證僅限 Windows 及 GPU/NPU 範例。
- 以維護者權限檢查 Dependabot、機密掃描及 CodeQL 設定；只有在儲存庫擁有人決定相關政策後，才加入 CodeQL。
- 與維護者審查另一項私人依賴項警示；除非有可行的緩解措施支持，否則不要更改其要求。
- 本報告隨審查 PR 一併提交。上述端對端及私人跟進的限制仍明確列出，並需要維護者處理。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->