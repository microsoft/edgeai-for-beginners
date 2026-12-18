# EdgeAI 初學者驗證報告

| 審查詳情 | 值 |
|---|---|
| 審查日期 | 2026-12-12 |
| 存放庫 | `microsoft/edgeai-for-beginners` |
| 基準版本 | `main` 於 `712511ebec6d13090b7fb80a4d097a1d13512af0` |
| 分支 | `content-validation/2026-12-12` |
**範圍:** 僅限英文原文；根目錄 `translations/` 和 `translated_images/` 均不包括。

## 摘要

- 修正多個過時的 Foundry Local CLI 範例及固定連接埠假設、模型系列說明、課程時長不一致，以及 Workshop 驗證指令碼缺陷。
- 目前的後續修補程式保留可見的空白/截斷警告，並在兩個先前遭截斷的預設路徑中，套用 Qwen3 文件記載的 `/no_think` 切換方式，並將最小值限制為 512 個 token。在 `8c8920e222565fbb460c7a77aeffbb75e7e34f65` 進行的精確原始碼 Windows 重測中，兩個路徑均傳回非空內容，並附有 `finish_reason=stop` 。這只驗證了兩個原始來源流程，並非完整執行範例或 Notebook；亦未確定先前回應遭截斷的原因。
- Workshop 現在固定使用 RAGAS 0.4.4，以應對 CVE-2026-6587。公開的 GHSA 未列出已修補版本，但上游 0.4.4 版本說明明確聲稱已修正；獨立的 Python 3.12 安裝、 `pip check`，以及範例中舊版指標/API 匯入檢查均已通過。未有執行完整 RAG 評估及模型推論。
- Python 編譯、Workshop 驗證、Notebook JSON 剖析，以及 Notebook 靜態程式碼儲存格語法檢查均已通過。Workshop 驗證通過 8/個範例中的 8 個；目前的 Workshop 測試套件通過 12/12.
- 較早的 Windows 執行中，觀察到 Workshop session01/05/06 和 Module08 sample02 出現空白回應。 `f2c75e...` 重測確認 Workshop session01/05/06-pipeline 回應非空，但 Module08 sample02 資料流仍為空，路由器摘要亦受長度限制。在 `8c8920e...`，原始 Module08 sample02 串流路徑傳回 565 個可見字元，而原始 Workshop session06 摘要路徑傳回 785 個；兩者均使用來源提供的 `/no_think`, `max_tokens=512`, `finish_reason=stop`，亦沒有警告。這些測量結果未能指出較早輸出出現問題的原因。
- 在精確的 head `d51dcacfb0b8af01ca208cfc5aa2dfa316745c22` 上進行的目標 Windows 檢查，通過了修正後的 session04 Notebook 設定及本機推論斷言；這不能證明 Notebook 已完整執行。
- 使用 Foundry Local SDK 2.5.0 進行的獨立 Windows 冒煙測試，通過了程序內聊天/串流及 localhost HTTP 聊天/SSE，並使用目前的 `qwen3-0.6b` 目錄別名。這並未端對端驗證課程範例。
- 曾嘗試在前一個 PR 修訂版本上無頭執行 13 個 Notebook；沒有一個能端對端完成。執行均因缺少設定、SDK 匯入、相依項目、缺少輔助程式匯入或測試框架防護條件而停止。
- Ollama、Agent Framework、雲端、GPU/NPU 及完整 Notebook 執行仍未經驗證。由於缺少鎖定檔，Electron 應用程式亦無法全新安裝。
- 將 Module08 和 Workshop 範例由舊版 Foundry Local Python API 遷移至 SDK 2.5.0、統一 OpenAI 需求、在讀取端點前明確啟動選用的網絡服務，並修正 Workshop 路由器匯入。在更新後的 head 上進行的有限 Windows 檢查，確認輔助程式及數個範例流程正常；其餘限制記錄於第 4 階段。
- 以 Microsoft Foundry 指引取代 GitHub Models 指引，並從部署範例中移除未經驗證的雲端模型 ID。除非有公開生命週期證據證明確切的 GA 模型/版本/方案/及區域在 2027-08-12 前不會被棄用，否則雲端範例仍只作佔位用途；僅有較遲的退役日期並不足夠。
- 使用者確認，嚴格的八個月門檻要求有明確證據，證明雲端方案在 2027-08-12 前不會被棄用。未有驗證任何完全符合條件的 GA 方案；已評估的候選方案不足以證明符合該期限，因此不建議任何具體雲端模型，部署 ID 仍保留為佔位符。
- 經遮蓋的秘密資料掃描在可存取的歷史記錄中發現可能包含敏感資料的匹配項；其有效性未經確認，詳情不予披露。由於部分複製存放庫缺少 Git 物件，所有 ref 的掃描並未完成，因此本報告不會聲稱已涵蓋完整歷史記錄。
- 2026-12-13 的 SDK 和 API 更新確認 Foundry Local SDK、OpenAI Python、RAGAS 及 Chainlit 的固定版本均為最新版本。更新亦處理其他過時的固定版本，並遷移已棄用的 RAGAS、LangChain 及 Semantic Kernel 用法。已遷移的 Session 2 RAGAS 範例及 Notebook，使用快取的 CPU 替代模型端對端執行；詳情及限制載於第 3 及第 4 階段。

## 目前 PR 的就緒狀態 (2026-12-13)

本報告更新前審查的程式碼修訂版本為 `8a1c7141e387d72739bcbd66eac807229780a9d8`；該修訂版本的六項 GitHub 檢查均已通過：Analyze (動作)、Analyze (JavaScript/TypeScript)、Analyze (Python)、CodeQL、license/cla 及 lint-markdown-cli。僅包含報告的提交將 PR head 更新為 `124a8368b75ba70df2530b2725d10c6ad82966e8`。該提交後最近一次檢查中，license/cla 已通過，Analyze (動作)、Analyze (JavaScript/TypeScript)、Analyze (Python)及 lint-markdown-cli 尚待處理，而 CodeQL 尚未報告結果。

歷史精確 SHA 的證據，並非在目前的 head 上重新測試：在 `8c8920e222565fbb460c7a77aeffbb75e7e34f65`，Windows 重測各執行了一次兩個原始預設路徑。Module08 sample02 串流傳回 565 個可見內容字元，而 Workshop session06 路由器摘要傳回 785 個字元。兩項請求均使用 `max_tokens=512`、來源加入的 `/no_think` 切換方式， `finish_reason=stop`沒有警告，並以 0 結束。沒有使用測試框架提示或選項覆寫。這些結果只適用於 `8c8920e` ；不能證明在 `8a1c714` 重新測試了任何一個預設路徑，亦不能證明完整範例或/Notebook 執行已通過。

**建議:** 維持 PR #225 為草稿。六項已通過的檢查適用於經審查的程式碼修訂版本 `8a1c714`，而非其後僅包含報告的提交。以上兩項預設路徑的執行時測量結果屬於歷史資料，不能證明目前 head 的行為。完整範例或/Notebook 是否完成，以及較早截斷問題的原因，仍未經驗證。其他生命週期、平台、相依項目及安全性後續事項如下文所述；在維護者審查前，不建議合併。

## 存放庫概覽

以下日期為針對路徑的 `git log` 查詢，在已擷取的 `origin/main` (個可連線提交中傳回的最新提交日期；目前檢出內容並非淺層複製)。每個日期只適用於該列中的路徑或路徑組合，並非存放庫基準日期。目前檢出內容使用 blob 篩選的部分複製；缺少物件令秘密資料掃描未能完成，但沒有妨礙這些路徑日期查詢。 `N/A` 表示不適用。「找不到測試」是結構上的觀察結果，並不代表程式碼已執行。

| 路徑 | 類型 | 語言或執行階段 | 相依項目檔案 | 有測試？ | 最後提交日期 |
|---|---|---|---|---|---|
| `README.md`, `introduction.md`, `STUDY_GUIDE.md`, `CHANGELOG.md`, `AGENTS.md`, `SECURITY.md`, `CODE_OF_CONDUCT.md`, `SUPPORT.md` | 文件 | Markdown | 未有識別到 | 找不到相關測試 | 2026-09-16 |
| `.env`, `.gitignore` | 設定 | 環境變數、Git | N/A | N/A | 2025-10-28 |
| `.github/dependabot.yml` | 設定 | YAML / Dependabot | N/A | N/A | 2026-08-21 |
| `.github/workflows/` | CI | YAML / GitHub Actions | 工作流程專用 | GitHub Actions 檢查；包括 Markdown CLI lint | 2026-11-02 |
| `.github/ISSUE_TEMPLATE/ISSUE_TEMPLATE.md`, `bug_report.md`, `feature_request.md`, `PULL_REQUEST_TEMPLATE.md` | 設定 | Markdown / GitHub 範本 | N/A | N/A | 2025-09-18 |
| `Module01/README.md`, `01.EdgeAIFundamentals.md`, `02.RealWorldCaseStudies.md`, `03.PracticalImplementationGuide.md`, `04.EdgeDeployment.md` | 文件 | Markdown；範例涵蓋多種執行階段 | 未有識別到 | 找不到相關測試 | 2025-10-18 |
| `Module02/README.md`, `01.PhiFamily.md`, `02.QwenFamily.md`, `03.GemmaFamily.md`, `04.BitNETFamily.md`, `05.mumodel.md`, `06.phisilica.md` | 文件 | Markdown；模型系列範例涵蓋多種執行階段 | 未有識別到 | 找不到相關測試 | 2025-10-01 |
| `Module03/README.md`, `01.SLMAdvancedLearning.md`, `02.DeployingSLMinLocalEnv.md`, `03.DeployingSLMinCloud.md` | 文件 | Markdown；本機及雲端範例 | 未有識別到 | 找不到相關測試 | 2025-10-24 |
| `Module04/README.md`, `01.Introduce.md`, `02.Llamacpp.md`, `03.MicrosoftOlive.md`, `04.openvino.md`, `05.AppleMLX.md`, `06.workflow-synthesis.md`, `07.QualcommQNN.md` | 文件 | Markdown；llama.cpp、Olive、OpenVINO、MLX、QNN | 未有識別到 | 找不到相關測試 | 2025-10-30 |
| `Module05/README.md`, `01.IntroduceSLMOps.md`, `02.SLMOps-Distillation.md`, `03.SLMOps-Finetuing.md`, `04.SLMOps.Deployment.md` | 文件 | Markdown；SLMOps 範例 | 未有識別到 | 找不到相關測試 | 2025-07-21 |
| `Module06/README.md`, `01.IntroduceAgent.md`, `02.FunctionCalling.md`, `03.IntroduceMCP.md` | 文件 | Markdown；代理程式及 MCP 範例 | 未有識別到 | 找不到相關測試 | 2025-10-30 |
| `Module07/README.md`, `aitoolkit.md`, `foundrylocal.md`, `windowdeveloper.md` | 文件 | Markdown；AI Toolkit、Foundry Local、Windows | 未有識別到 | 找不到相關測試 | 2025-10-21 |
| `Module08/README.md`, `Module08/requirements.txt` | 文件 / 設定 | Markdown、Python 相依項目 | `Module08/requirements.txt` | 找不到相關測試 | 2026-03-26 |
| `Module08/samples/01/` (`README.md`, `chat_quickstart.py`, `chat_quickstart.ipynb`) | 範例 / Notebook | Python、Jupyter | `Module08/requirements.txt` 共用 | 找不到範例專屬測試 | 2025-09-23 |
| `Module08/samples/02/` (`README.md`, `sdk_quickstart.py`, `sdk_quickstart.ipynb`) | 範例 / Notebook | Python、Jupyter | `Module08/requirements.txt` 共用 | 找不到範例專屬測試 | 2025-09-23 |
| `Module08/samples/03/` (`README.md`, `list_and_bench.cmd`, `list_and_bench.sh`) | 範例 | Windows 指令檔、Shell | 未有識別到 | 否 | 2025-10-01 |
| `Module08/samples/04/` (`README.md`, `app.py`, `chainlit.md`, `.chainlit/config.toml`, `chainlit_app.ipynb`, `open-webui-guide.md`, `webgpu-demo/`) | 範例 / Notebook / 設定 / 文件 | Python、Chainlit、HTML、JavaScript | `Module08/requirements.txt` 共用；WebGPU 相依項目清單不明確 | 找不到範例專屬測試 | 2025-10-01 |
| `Module08/samples/05/` (`README.md`, `agents/`, `multi_agent_orchestration.ipynb`) | 範例 / Notebook | Python、Jupyter | `Module08/requirements.txt` 共用 | 找不到範例專屬測試 | 2025-09-24 |
| `Module08/samples/06/` (`README.md`, `router.py`, `model_router.ipynb`) | 範例 / Notebook | Python、Jupyter | `Module08/requirements.txt` 共用 | 找不到範例專屬測試 | 2025-10-01 |
| `Module08/samples/07/` (`README.md`, `api_client.py`, `examples/basic_usage.py`, `examples/streaming.py`) | 範例 | Python | `Module08/samples/07/requirements.txt` | 找不到範例專屬測試 | 2025-09-23 |
| `Module08/samples/08/` (`README.md`, `electron.js`, `package.json`, `__tests__/external-links.test.js`) | 範例 / 設定 | JavaScript、Node.js、Electron | `Module08/samples/08/package.json` | 有；external-links 測試 | 2026-12-12 |
| `Module08/samples/09/` (`README.md`, `agentic_system/`) | 範例 | Python | `Module08/samples/09/requirements.txt` | 找不到範例專屬測試 | 2025-09-23 |
| `Module08/samples/10/` (`README.md`, `examples/basic_tools.py`) | 範例 | Python | `Module08/samples/10/requirements.txt` | 找不到範例專屬測試 | 2025-09-23 |
| `Workshop/samples/session01/` (`chat_bootstrap.py`) | 範例 | Python | `Workshop/requirements.txt` 共用 | 共用驗證/冒煙測試指令碼；沒有每個工作階段專屬的測試檔案 | 2025-10-28 |
| `Workshop/samples/session02/` (`rag_eval_ragas.py`, `rag_pipeline.py`) | 範例 | Python | `Workshop/requirements.txt` 共用 | 共用驗證/冒煙測試指令碼；沒有每個工作階段專屬的測試檔案 | 2025-10-28 |
| `Workshop/samples/session03/` (`benchmark_oss_models.py`) | 範例 | Python | `Workshop/requirements.txt` 共用 | 共用驗證/冒煙測試指令碼；沒有每個工作階段專屬的測試檔案 | 2025-10-28 |
| `Workshop/samples/session04/` (`model_compare.py`) | 範例 | Python | `Workshop/requirements.txt` 共用 | 共用驗證/冒煙測試指令碼；沒有每個工作階段專屬的測試檔案 | 2025-10-28 |
| `Workshop/samples/session05/` (`agents_orchestrator.py`) | 範例 | Python | `Workshop/requirements.txt` 共用 | 共用驗證/冒煙測試指令碼；沒有每個工作階段專屬的測試檔案 | 2025-10-28 |
| `Workshop/samples/session06/` (`models_pipeline.py`, `models_router.py`) | 範例 | Python | `Workshop/requirements.txt` 共用 | 共用驗證/冒煙測試指令碼；沒有每個工作階段專屬的測試檔案 | 2025-10-28 |
| `Workshop/notebooks/session01_chat_bootstrap.ipynb`, `session02_rag_pipeline.ipynb`, `session02_rag_eval_ragas.ipynb`, `session03_benchmark_oss_models.ipynb`, `session04_model_compare.ipynb`, `session05_agents_orchestrator.ipynb`, `session06_models_router.ipynb`, `session06_models_pipeline.ipynb` | 筆記本 | Jupyter / Python | `Workshop/requirements.txt` 共用 | 共用指令碼；找不到筆記本專屬測試套件 | 2025-11-18 |
| `Workshop/` 指南/設定 (`Readme.md`、Session01–Session06 指南、快速入門、疑難排解、 `.env.example`, `ENV_CONFIGURATION.md`、快速參考) | 文件 / 設定 | Markdown、環境設定 | `Workshop/requirements.txt` | 不/適用 | 2026-10-10 |
| `Workshop/scripts/` (`lint_markdown_cli.py`, `validate_samples.py`, `test_samples.py`, `export_benchmark_markdown.py`) 及 `Workshop/tests/smoke.py` | 範例 / 驗證指令碼 | Python | `Workshop/requirements.txt` | 有；設有驗證、測試和冒煙測試指令碼 | 2025-10-28 |
| `WorkshopForAgentic/README.md`, `md/01.BuildAIAgentWithSLM.md`, `md/02.AIAgentOrchestrationAndWorkflows.md`, `md/03.Multi-SpeakerPodcastGenerationWithVibeVoice.md` | 文件 | Markdown | 共用 `code/Installations/requirements.txt` 用於程式碼 | 找不到文件測試 | 2026-01-04 |
| `WorkshopForAgentic/code/01.BasicAgent/00.BasicAgent-agent.ipynb`, `01.BasicAgent-tools.ipynb`, `02.BasicAgent-reasoning.ipynb`, `03.BasicAgent-websearch.ipynb` | 筆記本 | Jupyter / Python | `WorkshopForAgentic/code/Installations/requirements.txt` 共用 | 找不到測試 | 2026-01-18 |
| `WorkshopForAgentic/code/02.Workflow-MultiAgent/` (`01.AgentDevUI`, `02.WorkflowDevUI`, `03.Application` 代理/工作流程模組及 README) | 範例 / 設定 / 文件 | Python；清單未確認 UI 執行階段 | `WorkshopForAgentic/code/Installations/requirements.txt` 共用； `.env` 有設定檔 | 找不到測試 | 2026-01-18 |
| `WorkshopForAgentic/code/03.GenerationAudio/` (`run_vibe_voice.sh`, `demo.wav`) 及 `code/Installations/requirements.txt` | 範例 / 設定 | Shell 和音訊產物；清單未確認執行階段 | `WorkshopForAgentic/code/Installations/requirements.txt` | 找不到測試 | 2026-01-04 |

找不到獨立的課程範本資料夾、專用測驗應用程式或儲存庫本機分類/撰寫技能。翻譯政策透過 Co-op Translator 自動執行；沒有編輯產生於根目錄的翻譯樹。

## 第 2 階段：議題及提取要求

初步試行發現有兩個未解決議題，前 90 日沒有已關閉的議題，以及四個未解決的社群 PR (沒有 Dependabot PR)。沒有發現重複議題。所有項目初時均沒有標籤或指派對象。四個 PR 的 CLA 檢查均已通過，但看不到其他必要檢查，而 GitHub 顯示 `UNSTABLE`；因此沒有建議合併。

### 議題

| # | 標題 | 模組 | 類別 / 嚴重程度 | 狀態及重複項目 | 已採取的行動 |
|---|---|---|---|---|---|
| [#214](https://github.com/microsoft/edgeai-for-beginners/issues/214) | [zh-MO] 修正 Module06 Function Calling 教學中的目錄失效及無效企業版程式碼 | Module06 | 程式錯誤 / 內容錯誤；中 | 未解決；沒有重複項目；有相關 PR #215 隨後已關閉 | 已新增 `bug` 標籤並發佈已核准的留言。維持未解決，以待修正英文原文；不要編輯產生的翻譯。 |
| [#210](https://github.com/microsoft/edgeai-for-beginners/issues/210) | 提案：為 Module 04 新增 NXP i.MX 8M Plus 的 llama.cpp 指南 | Module04 | 功能改善；嚴重程度不/適用 | 未解決；沒有重複項目；有相關 PR #212 | 已新增 `enhancement` 標籤並發佈已核准的留言。維持未解決，以待維護者審閱修訂後的 FRDM-i.MX95 範圍。 |

### 提取要求

| # | 標題 | 類型 | CI / 衝突 | 風險 | 已採取的行動 |
|---|---|---|---|---|---|
| [#215](https://github.com/microsoft/edgeai-for-beginners/pull/215) | [Module06] 修正 zh-MO Function Calling 教學並在原始碼中補上程式碼區塊結尾 | 社群 | CLA 已通過；看不到其他檢查；沒有回報衝突 | 修改了產生的翻譯檔案 | 已新增 `documentation`，發佈已核准的翻譯政策留言，並按核准結果關閉。 |
| [#213](https://github.com/microsoft/edgeai-for-beginners/pull/213) | [Fix] Workshop 和 Module07：將失效的相對連結指向現有頁面 | 社群 | CLA 已通過；看不到其他檢查；沒有回報衝突 | 包含巢狀翻譯路徑，產生政策不明確 | 已新增 `documentation` 並發佈已核准的暫緩留言，等待維護者審閱。 |
| [#212](https://github.com/microsoft/edgeai-for-beginners/pull/212) | 文件(module04)：新增 FRDM-i.MX95 實驗 | 社群 | CLA 已通過；看不到其他檢查；沒有回報衝突 | 新增硬件專屬實驗；需要解決兩項審閱意見 | 已新增 `documentation` 並提交已核准的要求修改審閱。 |
| [#211](https://github.com/microsoft/edgeai-for-beginners/pull/211) | [Module06] 新增 MCP 記憶體及文件搜尋參考 | 社群 | CLA 已通過；看不到其他檢查；沒有回報衝突 | 供應商專屬資源需要中立性審閱 | 已新增 `documentation` 並發佈已核准的暫緩留言。 |

沒有合併任何 PR。沒有額外議題/本報告建議關閉 PR。

## 第 3 階段：內容調查結果及修改

### 已作出的修改

- 更新英文原始碼中的 Foundry Local CLI 範例及 linter。linter 不再拒絕文件所記載的 `foundry model info`, `download`，以及 `unload` 指令；有效範例已恢復。端點指引使用由以下項目回報的端點 `foundry server status`.
- 從選定的 Module08 及 Workshop 範例移除固定連接埠備用方案。需要手動設定端點時，範例現會要求學員自行設定，而非默認假設某個連接埠。
- 修正或補充 Module02 中 Gemma、Qwen、Phi 系列及 Phi Silica 的名稱、大小、授權、內容長度、效能及 API 說明。
- 從簡介中移除缺乏支持或來源的效能及業務影響數字，並統一課程時數指引。Module08 的工作階段估算總計 28–38 小時，且部分時間與範例練習重疊。
- 修正 Workshop 驗證指令碼缺陷，並加入本機環境、憑證及模型快取的忽略模式。
- 將 Module08 聊天應用程式的 Chainlit 需求更新至 2.12.0；靜態原始碼審閱未發現使用已變更 MCP 設定路徑的情況。
- 將 Module08 和 Workshop 的 Python 範例及筆記本遷移至 Foundry Local SDK 2.5.0，該版本預設使用 `foundry_local_sdk` 套件及處理程序內推理。統一 OpenAI 需求，在使用其綁定 URL 前明確啟動可選的 Web 服務，HTTP 請求使用已解析的模型 ID，顯示請求失敗，並修正 Workshop session06 路由器匯入路徑。
- 以 Microsoft Foundry 專案/用戶端指引及部署名稱佔位符取代已淘汰的 GitHub Models 操作指南。範例要求核實確切的 GA 模型/版本/供應/區域生命週期；不會將較後的淘汰日期視為較後棄用日期的證明。
- 根據官方標籤頁面更新可執行的 Ollama 標籤，並加入警告：託管的 Phi-4 Managed Compute 供應項目會在雲端模型截止日期前淘汰。本機/開放權重模型的可用性會與雲端淘汰分開處理。
- 已說明 Chainlit 全介面綁定屬於部署設定，並需要網絡控制。
- 修正 Module07、Workshop 及 WorkshopForAgentic 英文指南中過時的相對連結。
- 根據官方資料重新核對已聲明的 SDK 及套件 [PyPI](https://pypi.org/) 中繼資料及 [Foundry Local v2.5.0 發佈版本](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0) 於 2026-12-13。Foundry Local SDK 2.5.0 (是最新版本，仍分類為 Alpha)、OpenAI Python 3.68.0、RAGAS 0.4.4 及 Chainlit 2.12.0 均為目前版本。Workshop 固定版本現採用支援 Python 3.11 的最新版本：datasets 5.2.0、NumPy 2.4.6、pandas 3.1.2、scikit-learn 1.9.1 及 Rich 15.0.0。NumPy 2.5 及 scikit-learn 1.10 要求 Python 3.12。Module08 `requests` 現為 2.34.2。
- 將 Session 2 的 RAGAS 範例及筆記本遷移至 `ragas.metrics.collections` 並使用 `llm_factory`，因為 RAGAS 0.4.4 將棄用 `ragas.metrics` 這些實例，並於 v1.0 移除。將範例 10 的程式片段更新至 LangChain 1.x `create_agent` 以及 Semantic Kernel 的 `async_client` 和關鍵字 `kernel.invoke` 引數。從範例 09 `asyncio` 及 10 移除已棄用的 PyPI 回移套件，以及/未使用的 `langchain-community` 範例 10 中的相依性。

### 仍需處理的重要調查結果

這些是靜態分析結果；並非所有外部來源均可連線，對不確定的說法已作標記。

| 範疇 | 調查結果 | 嚴重程度 | 狀態 / 證據 |
|---|---|---|---|
| Foundry Local SDK | SDK 2.5.0 使用 `foundry_local_sdk`，要求 `openai>=2.24.0`，透過以下方式設定可選的 Web 服務 `Configuration.WebService`，要求在讀取綁定 URL 前明確啟動該服務，而 HTTP 推理需要已解析的模型變體 ID，而非目錄別名。舊程式碼使用舊式匯入及固定版本；範例 05/和 06 亦會隱藏 404 錯誤並成功結束。 | 高 | 已實作 SDK 遷移、相依性統一、 `WebService` 設定、明確啟動、顯示請求失敗，以及路由器路徑修正。 [已標記的 SDK 2.5.0 設定來源](https://github.com/microsoft/Foundry-Local/blob/releases/rel-2.5.0/sdk_v2/python/src/foundry_local_sdk/configuration.py) 確認了建構函式。前置 PR head 的 Windows 證據 `f166b3b64beaa85dedb65a3b9a3702e1fd00e16c` 已確認遷移問題；在 `e9febb0fe11e78186cc88ca80d44ff93ebb75acc` 上進行的有限 Windows 重新驗證，確認已修正的輔助程式及範例流程。其餘執行階段限制見第 4 階段。 |
| Electron 範例 08 | `electron-builder@28.3.2` 在 npm 中繼資料中不存在； `package-lock.json` 有所缺漏，而 README/指令碼引用了範例目錄中不存在的路徑。 | 高 | 尚未解決。 `npm ci` 沒有 lockfile 就無法繼續；未能進行相依性安裝/或建置。 |
| WorkshopForAgentic | 多個範例使用過時的 Microsoft Agent Framework API 及舊版 Ollama 用戶端參數；套件版本和執行階段需求亦不一致。 | 高 | 尚未解決；無法進行套件安裝及端對端 Ollama/DevUI 測試。 |
| Module01 | 靜態審閱發現過時或不受支援的 PyTorch 量化、DirectML、OpenVINO、TensorRT、Qualcomm 及 Windows API 程式片段。 | 中至高 | 尚未解決。部分說法的供應商文件無法連線；審閱證據及可信度已記錄在原始碼稽核備註中。 |
| Module04 | Olive、OpenVINO、MLX 及 Qualcomm QNN 課程包含已棄用或不受支援的指令、旗標、套件附加元件及 API。 | 高 | 尚未解決；未能完整取得或執行目前文件及相依項。 |
| Module05 | Azure ML 範例使用了不受支援的 `DistillationJob` 建構模式；其他 Olive 命令和設定亦需要檢視。 | 中至高 | 已將 Azure ML 範例換成文件記載的 SDK v2 `distillation()` API 和模型佔位符，因為未有根據生命週期政策核實任何確切產品。Olive 微調和 auto-opt 命令模式符合 [Olive 0.12.0 CLI 文件](https://microsoft.github.io/Olive/0.12.0/how-to/cli/cli-finetune.html)；其他自訂設定和資料集詳細資料仍未核實。未有執行 Azure 工作或 Olive 執行作業。 |
| Module06 | 部分 Agent Framework/MCP 範例和傳輸術語仍需檢視；尚未有任何雲端候選項目通過嚴格的棄用期限核實。 | 高 | 已更新 Foundry Local SDK 範例，DashScope 模型仍為佔位符。MCP/版本和其餘 Agent Framework 聲明仍有待核實。 |
| 連結和來源 | 本機路徑檢查涵蓋 312 個內部 Markdown/筆記本連結和 7 個本機圖片路徑；修正相對連結後，沒有遺漏目標。由於網絡限制，標題片段驗證以及多個 Learn、Hugging Face、Ollama、供應商和 MCP URL 的可靠檢查仍未完成。 | N/A | 不要因主機無法連線而推斷其回應 404。請從可連線至相關來源的網絡重新檢查外部連結和標題片段。 |

這些修正並不能證明每個程式碼片段或執行環境均為最新。下表將雲端退役承諾與本機/開放模型目錄可用性分開列出；沒有退役日期並不保證會持續提供。

## 模型清單和生命週期

已於 2026-12-12 檢查英文文件、範例、筆記本和設定。八個月雲端期限為 2027-08-12。不建議在新的雲端部署中使用已公布較早退役日期的託管 Phi-4 Managed Compute 產品。其他雲端範例使用部署佔位符，而非已選定的模型 ID。亦已檢查下列每個可執行 Foundry Local 別名的最新目錄快照。目錄中列出模型只證明該快照顯示模型可用，並不代表有八個月的生命週期保證。

| 仍然出現的模型名稱、別名和 ID | 供應商和用途 | 截至 2026-12-12 的可用性證據 | 生命週期和決策 |
|---|---|---|---|
| `Phi-4`, `Phi-4-mini-instruct`, `Phi-4-multimodal-instruct`, `Phi-4-reasoning` | Microsoft Foundry Managed Compute 產品；亦以本機/開放權重模型系列討論 | [Microsoft Foundry 退役時間表](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule)，檢查日期為 2026-12-12；本課程會區分託管產品和本機權重 | 四個託管產品均列明於 2027-01-17 退役，早於期限。此日期不適用於本機/開放權重副本。不要在新的雲端部署中選用這些託管產品。 |
| `your-deployment-name` (包括以前的 `gpt-4` 範例)；Foundry 專案端點和 OpenAI 相容資源端點 | Microsoft Foundry 雲端範例 | 目前的 Foundry 專案/用戶端和 OpenAI 相容端點指引見於 [Microsoft Learn](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/quickstart-github-models)，檢查日期為 2026-12-12 | 僅為佔位符；沒有選定雲端模型 ID。已確認嚴格的棄用期限，但未核實有任何確切且符合條件的 GA 產品會在 2027-08-12 前保持未棄用狀態。GitHub Models 已於 2026-07-30 退役；沒有保留可執行的 GitHub Models ID。 |
| `DASHSCOPE_MODEL` 使用 `qwen_dashscope` 供應商 | Alibaba Cloud Model Studio/Module06 中的 DashScope 範例 | 保留供應商設定；沒有硬編碼具體模型 ID。請參閱 [Alibaba Cloud Model Studio 棄用時間表](https://www.alibabacloud.com/help/en/model-studio/model-depreciation)，檢查日期為 2026-12-12 | 未有核實或選定任何特定模型。必須有明確的供應商生命週期證據，證明確切模型不會在 2027-08-12 前遭棄用；僅有較後的退役日期並不足夠。未有進行雲端呼叫。 |
| Foundry Local 別名： `qwen3-0.6b`, `qwen3-1.7b`, `phi-4-mini`, `phi-3.5-mini`, `qwen2.5-0.5b`, `qwen2.5-1.5b`, `qwen2.5-7b`, `qwen2.5-14b`, `qwen2.5-coder-0.5b`, `qwen2.5-coder-7b`, `gpt-oss-20b`, `deepseek-r1-7b`, `mistral-7b-v0.2`；已解析的變體 `qwen3-0.6b-generic-cpu:4` | Microsoft Foundry Local SDK/CLI、本機推論範例 | 每個可執行別名均已比對至 [Foundry Local on Azure Local 目錄快照](https://github.com/Azure-Samples/foundry-local-model-catalog/blob/87fb51b3926b4e5c41520bfbc3419972cf91a228/MODEL_CATALOG.md)中的非封存聊天完成項目；快照日期為 2026-12-09 (219 個項目)。Windows SDK 2.5.0 執行階段亦獨立列出 51 個模型，並解析 `qwen3-0.6b` 至 `qwen3-0.6b-generic-cpu:4`；未有在該桌面執行階段逐一查詢其他別名。 | Azure Local 快照確認目錄中有相關項目，但不代表每部裝置上的桌面 SDK 均可用。未有找到已公布的逐模型退役時間表或八個月保證。只在文字中提及的名稱包括 `Phi-4`、純粹的 `deepseek-r1`以及 `llama-3.2`; `phi-4-mini-cpu` ，只作為反面例子出現。這些項目並無記錄為可執行的 Foundry Local 別名。 |
| Ollama 本機標籤： `phi4-mini:3.8b`, `phi4-mini:3.8b-fp16`, `phi4-mini:3.8b-q8_0`, `phi4-mini:3.8b-q4_K_M`, `phi3.5:3.8b-mini-instruct-q5_K_M`, `qwen2.5:3b`, `qwen2.5:0.5b-instruct-q5_0`, `qwen2.5:7b-instruct-q4_K_M`, `nomic-embed-text:latest`, `llama3.2:1b-instruct-q4_K_M`, `llama3.2:3b-instruct-q4_K_M`, `codellama:7b-code-q4_K_M`, `codegemma:7b-code-q4_K_M`, `llama3.1:8b-instruct-q4_K_M`, `tinyllama:1.1b-chat-v0.6-q4_K_M`, `qwen3:8b`；文字中的/範例名稱包括 `phi3`, `gemma3`, `llama3`, `mistral`以及 `codellama` | Ollama 本機模型，涵蓋 Modules03/至 06 和 WorkshopForAgentic | 已於 2026-12-12 檢查官方 [Ollama 標籤頁面](https://ollama.com/library) ；確切的 TinyLlama 標籤已修正為目前列出的標籤。Linux 驗證環境無法直接擷取頁面。 | Ollama 的 [模型生命週期指引](https://docs.ollama.com/cloud/model-lifecycle)於 2026-12-12 檢查，指明雲端退役不會影響本機模型，亦沒有列出已排期的雲端退役。沒有公布逐標籤的退役日期；目前的程式庫列表並非生命週期保證。 |
| 自訂 Ollama Modelfile 名稱： `enterprise-assistant`, `enterprise-model`, `production-model`, `phi4-mini-reasoning`, `phi4-mini-coder`, `phi4-mini-fc:3.8b-fp16` | 使用者建立的本機名稱，並非上游模型 ID | 由英文範例中的本機 Modelfile 建立 | 上游退役日期不適用於使用者建立的名稱；請另行檢查底層模型和來源。 |
| Hugging Face/開放權重 ID： `microsoft/Phi-4-mini-instruct`, `microsoft/Phi-3-mini-4k-instruct`, `microsoft/Phi-3.5-mini-instruct`, `Qwen/Qwen2.5-1.5B-Instruct`, `Qwen/Qwen2.5-7B-Instruct`, `Qwen/Qwen2.5-0.5B-Instruct`, `Qwen/Qwen2.5-Coder-7B-Instruct`, `Qwen/Qwen2.5-Math-7B-Instruct`, `google/gemma-3-4b-it`, `google/gemma-3n-E2B-it`, `google/gemma-3-8b-it`, `microsoft/bitnet-b1.58-2B-4T`, `meta-llama/Llama-3.2-1B-Instruct`, `meta-llama/Llama-3.2-3B-Instruct`, `meta-llama/Llama-3.1-405B-Instruct`, `deepseek-ai/DeepSeek-V3`, `microsoft/DialoGPT-small`, `microsoft/DialoGPT-medium`, `mlx-community/Mistral-7B-Instruct-v0.3-4bit`, `mistralai/Mistral-7B-Instruct-v0.2`, `mistralai/Mistral-7B-v0.1`, `mlx-community/CodeLlama-7b-Instruct-hf-4bit`, `mlx-community/Phi-3-mini-4k-instruct-4bit`, `qwen/Qwen-7B-Chat`, `vibevoice/VibeVoice-7B`, `sentence-transformers/all-MiniLM-L6-v2`以及 `mnist-12` ONNX 模型 | 本機/Modules02–06、Module08、Workshop 和 WorkshopForAgentic 中的自行託管或瀏覽器範例 | 儲存庫引用了這些 ID；官方 [Hugging Face 模型卡](https://huggingface.co/models) 和特定連結的模型卡，凡可連線者均已於 2026-12-12 檢查。部分模型主機無法直接擷取。 | 引用的模型卡中繼資料未有列出已公布的退役日期。使用時必須檢查可用性；這並不代表有八個月的保證。 `vibevoice/VibeVoice-7B` 仍在此分支中引用；堆疊 PR #230 以官方版本取代該實驗室路徑 `microsoft/VibeVoice-Realtime-0.5B`. |

只以系列文字、反面例子或使用者提供的自訂 Ollama Modelfile 名稱出現的模型名稱，不視為已選定的部署項目。未有對任何雲端模型進行推論測試；亦未核實雲端驗證是否可用。

### 雲端生命週期期限檢查

該 [Microsoft 官方退役時間表](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) 區分棄用欄位和退役日期。候選項目的 `gpt-4.1-nano` 版本 `2025-04-14` 在 [Foundry 模型目錄](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure)中列為 GA，而 [區域可用性表](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability) 列明 East US 2 可使用 Global Standard。其生命週期資料列指出，棄用日期 **“不早於 2027-04-14”** ，而退役日期為 **2028-04-13**. 退役日期晚於期限，但最早公布的棄用日期早於期限；因此，這個候選項目不能證明模型會在 2027-08-12 前維持未棄用狀態。根據使用者確認的政策，不會選用此項目。部署名稱/和資源設定仍為佔位符。

該 [退役時間表](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) 列出 `gpt-oss-120b` 版本 `1` 為 GA，退役日期為 2027-09-15；但 [Microsoft Foundry 模型目錄](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) 將該產品標示為 Preview。由於這些官方頁面對生命週期狀態的說法不一致，因此不會將其列作建議。

### Foundry Local 別名目錄交叉檢查

2026-12-09 的 Azure Local 目錄快照，包含英文來源清單中全部 13 個可執行 Foundry Local 別名目前的 CPU 聊天完成項目。此快照是 Foundry Local on Azure Local 的登錄目錄參考/，並非保證每個項目都會出現在每部 Foundry Local SDK 2.5.0 桌面裝置上。確切的執行階段可用性仍取決於硬件/和目錄。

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

狀態用以區分靜態驗證和實際執行測試。 `🔒` 表示因所需的本機服務、憑證、硬件或平台而無法進行執行階段驗證。 `❌` 表示目前無法完成有文件記錄的乾淨安裝/建置。

Windows 筆記本使用獨立程序和明確的環境設定執行；完成這些獨立安裝後，略過了筆記本中的套件安裝儲存格。驗證工具沒有更改已儲存的 Foundry 設定或預設模型快取。

| 範例或筆記本組別 | 狀態 | 命令/證據和限制 |
|---|---|---|
| Module07 平台範例 | 🔒 需要平台驗證 | 此簽出版本中只有文件；找不到可供建置的 Windows 專案。Windows ML/在 Linux 上無法執行 Phi Silica。 |
| Module08 範例 01 | ✅ 已通過針對性的成功和失敗路徑；筆記本待測 | 在確切的 Windows HEAD 版本上 `ee9ac9d209f378f97c4fac184750bc6a25f20ccd`，針對性的 HTTP 200 推論和結構化 404 處理均順利完成。筆記本仍需要已設定的 HTTP 端點。 |
| Module08 範例 02 | ✅ 已通過確切來源版本的預設串流案例；完整範例待測 | 在確切的來源修訂版本上 `8c8920e222565fbb460c7a77aeffbb75e7e34f65`，原有串流路徑使用 `max_tokens=512` 和來源加入的 `/no_think` 開關，並傳回 565 個可見內容字元，且 `finish_reason=stop`，沒有警告，退出碼為 0。較早前的 `f2c75e...` 空/長度結果仍有記錄如下；不推斷其原因。不宣稱完整範例或筆記本已通過測試。 |
| Module08 範例 03 | ✅ 基準測試執行已完成 | 在確切的 HEAD 版本上按要求進行的 Windows 檢查 `ee9ac9d209f378f97c4fac184750bc6a25f20ccd` 已完成基準測試流程。沒有對更廣泛的探索或模型生命週期作出聲稱。 |
| Module08 範例 04 | 🔒 套件供應受阻 | Chainlit 已更新至 2.12.0，但其 `literalai` 相依套件未能在隔離驗證環境中安裝。更新後的 SDK 整合尚未完成乾淨安裝或執行時檢查。 |
| Module08 範例 05 | ✅ 目標成功及失敗路徑測試通過 | 在確切的 Windows head `ee9ac9d209f378f97c4fac184750bc6a25f20ccd`上，目標 HTTP 200 和結構化 404 案例均順利結束。較早前的三次呼叫推論亦已通過；此處不聲稱已完整執行筆記本。 |
| Module08 範例 06 | ✅ 目標成功及失敗路徑測試通過；筆記本待執行 | 在確切的 Windows head `ee9ac9d209f378f97c4fac184750bc6a25f20ccd`上，目標 HTTP 200 和結構化 404 案例均順利結束。筆記本隔離防護仍受測試框架限制。 |
| Module08 範例 07 | 🔒 套件供應受阻 | 需求已與 SDK 2.5.0 對齊；驗證環境阻礙了相依套件安裝，因此未有測試直接 API、串流及 SDK 呼叫。 |
| Module08 範例 08 (Electron) | 🔒 未執行；未驗證乾淨安裝 | JavaScript SDK 2.0.0/已更新 runtime 2.5.0 指引及程式碼。Node/npm 安裝及執行時檢查未獲授權；缺少的 `package-lock.json` 仍令可重現的乾淨安裝無法進行，而 Electron builder manifest 問題亦未解決。 |
| Module08 範例 09 | ❌ 因不完整的 agentic_system 套件而受阻 | 在 Windows 上， `f55fc4844a2d2b516176afbae08904bfebb9746c`SDK/OpenAI 匯入成功，但範例在缺少 `agentic_system.base_agent`時停止。已簽出的套件亦缺少其 orchestrator 匯入的其他模組；這需要更廣泛的實作，並非 SDK 故障。 |
| Module08 範例 10 | ✅ 目標成功及失敗路徑測試通過 | 在確切的 Windows head `ee9ac9d209f378f97c4fac184750bc6a25f20ccd`上，工具在 HTTP 200 時傳回文字，並在 404 時傳回結構化失敗；兩個子程序均順利結束。 |
| Workshop Python 工作階段 01–06 (8 個指令碼) | ⚠️ 僅測試選定案例；未完整通過指令碼/筆記本 | 在 `f2c75e...`，session01 標準/串流傳回 442/503 個字元，session05 研究/最終 25/25，而 session06 pipeline plan/步驟/最終 236/82/175/161/171；全部以 `stop`結束。保留模型的 router 摘要傳回 131 個字元，並顯示截斷警告。在確切的來源修訂版本 `finish_reason=length` 上，原本的 router 摘要路徑傳回 785 個可見字元，並帶有 `8c8920e222565fbb460c7a77aeffbb75e7e34f65`、來源新增的 `max_tokens=512`，沒有警告，並以退出碼 0 結束。只有 session01 早前的推理預算原因有直接測量；不推斷 router 早前字數結果的原因。沒有呼叫任何未快取的路由。session02 RAG 評估 `/no_think`, `finish_reason=stop`推論仍因缺少/而受阻；另外，RAGAS 0.4.4 安裝在隔離的 Python 3.12 環境中通過 `sentence_transformers`及 API 匯入相容性檢查。 `pip check` Module08 筆記本 |
| 曾嘗試 5 個 (⚠️ 僅完成靜態檢查；未在更新後的 head 上執行) | 在前一個 head | 上，以無頭模式 `f166b3b64beaa85dedb65a3b9a3702e1fd00e16c`曾嘗試執行 13 個筆記本，但沒有任何端對端測試通過。最先遇到的錯誤是缺少 `nbconvert` 、Chainlit、舊版 SDK 匯入項目，或測試框架防護。筆記本其後已完成遷移及語法檢查，但尚未示範在目前 head 上進行推論或完整執行。 `BASE_URL`Workshop 筆記本 |
| 選定儲存格，以及 session04 的目標檢查 (⚠️ 僅完成選定的設定檢查；未完整執行筆記本) | 下文記錄了較早前選定的設定檢查及 session04 修正。在確切的 Windows head | 上，session04 筆記本的目標設定及實際非空推論均已通過。此處不聲稱已完整執行筆記本。session06 router 未快取程式碼 `ee9ac9d209f378f97c4fac184750bc6a25f20ccd`分類模型仍受下載防護阻擋。/WorkshopForAgentic Act 1 筆記本 |
| 🔒 未執行 (4) | 靜態語法檢查已通過；在 Windows 前一個版本的檢查中，啟動的第一個程式碼儲存格因缺少相依項目而停止。未有驗證 Ollama 模型下載及目前的 Agent Framework 行為。 | WorkshopForAgentic Acts 2–3 |
| 🔒 需要 Ollama | Agent Framework / 音訊 runtime / Python 編譯已通過；未執行工作流程、DevUI、語音生成及人工審批閘。靜態檢視發現 API 用法不相容。 | Modules 03–06 內嵌程式碼 |
| 🔒 未執行 | 只對 Markdown 程式碼片段進行靜態檢視。未找到專用的可執行測試框架。 | Windows 執行時證據 |

### 最初的 Windows 檢查是在凍結的前一個 PR head

上進行。環境使用 Windows、Python `f166b3b64beaa85dedb65a3b9a3702e1fd00e16c`Foundry Local SDK **3.13.14**, OpenAI SDK **2.5.0**, 以及只讀檢視 CLI **3.65.0**, CLI 說明已確認 **0.14.0**. ，以及 `model info`, `model download`；這並非執行指令。 `model unload`2 項模擬工具測試 **2/這**, 8 項靜態驗證器 **8/對**, 53 個 Python 檔案進行 AST 檢查 <strong>及對</strong>, 17 個筆記本進行語法檢查 **均已通過。另一次無頭執行曾嘗試執行 13 個筆記本，但沒有任何端對端測試通過；上表記錄了受阻原因。在 Foundry Local SDK 2.5.0 冒煙測試中，程序內聊天** 串流及 localhost HTTP 聊天 `nbconvert` SSE 均以別名/通過，並解析為/593 MB、CPU，且未標記為已棄用；該 runtime 目錄列出 51 個模型 `qwen3-0.6b`。SDK 2.5.0 需要 `qwen3-0.6b-generic-cpu:4` (；Workshop 舊有的 OpenAI 版本鎖定及較舊的範例專用 SDK 版本鎖定均不相容，現已對齊。應用程式、快取及記錄檔路徑均已隔離；已儲存的 Foundry 設定及預設快取沒有變更。)在 PR head `openai>=2.24.0`上進行的另一項 Windows 檢查，確認先前對原本的 Module08 範例 01

06 推論時曾收到 HTTP 200；在較早的 head 上，sample02 亦曾收到串流 HTTP 200。在確切經過 runtime 測試的 head `f55fc4844a2d2b516176afbae08904bfebb9746c` 上，Module08 範例 01/05/10 的目標成功及結構化 404 案例均順利結束，而 sample03 的基準測試亦已完成。sample02 收到 HTTP 200，但顯示零個回應字元；其後重試則傳回 247 個內容字元，並以 `ee9ac9d209f378f97c4fac184750bc6a25f20ccd`結束；原因仍未確認。在同一個 head 上，Workshop session03 基準測試執行、session04 受控同模型比較及共用 helper 均已通過。session01 標準/05/06/串流、session05 最終輸出、session06 pipeline 的第三個 `finish_reason=length`最終輸出，以及保留模型的 router 摘要，雖然 HTTP 200，卻均顯示零個字元。另一項診斷直接測量到 Workshop session01 的標準回應：120 個 completion token 中有 119 個用於推理，內容為零。無法取得串流 token 用量。/Qwen3-0.6B 模型卡/記載 [為軟性開關；此證據支持只對 session01 套用。](https://huggingface.co/Qwen/Qwen3-0.6B) 在來源修訂版本 `/no_think` 上進行的有限重測執行了五個程序，收到 11 個 HTTP 200 回應，沒有程序失敗或逾時。Module08 sample02 串流在

仍傳回零個可見內容；並出現達到上限時內容為空的警告。Workshop session01 標準 `f2c75e2583fb8b0d36c9f69ba9246ad3f352c6db` 串流傳回 442 `finish_reason=length`503 個內容字元，並帶有/及/，兩者均存在於來源提供的提示中。Workshop session05 研究 `finish_reason=stop` 最終傳回 25 `/no_think` 25 個字元；session06 pipeline plan、步驟 1–3 及最終輸出傳回 236/171 個字元；全部以/結束。較早前 session05 及 pipeline 的空輸出，在這些選定案例中沒有重現。保留模型的 router 摘要傳回 131 個字元，以/82/175/161/結尾，並顯示截斷警告 `stop`demo 預覽會顯示 100 個字元 `length`。這些是針對來源流程的檢查，並非完整執行範例或筆記本；不推斷 sample02 或 router 輸出的原因。沒有呼叫任何未快取的 router 路由；session02 的相依項目阻礙及上文記錄的 session04 目標筆記本結果均維持不變。 (在確切的來源修訂版本)上，Windows 工作階段只執行了兩個所要求的原始來源預設路徑，每個流程各發出一個 HTTP 200 請求。Module08 sample02 串流使用

及來源新增的 `8c8920e222565fbb460c7a77aeffbb75e7e34f65`開關，傳回 565 個可見字元，以 `max_tokens=512` 結束，沒有顯示警告，並以退出碼 0 結束。Workshop session06 router 使用其未變更的來源提示（來自 `/no_think` ），並使用相同的來源設定選項；它傳回 785 個可見字元 `finish_reason=stop`demo 預覽會顯示 100 個 `__main__.tests[1]`，以 (結尾，沒有顯示警告，並以退出碼 0 結束。沒有測試框架提示)選項覆寫、額外流程、重試、失敗或逾時。結果驗證了這兩條預設路徑，但未能確定早前截斷的原因，也不代表完整通過範例 `stop`筆記本。Windows 工作階段回報兩個模型均已卸載、兩個管理器均已關閉、兩個由工作階段擁有的服務均已停止、沒有剩餘私有 Python 程序，並已移除暫存應用程式/記錄檔/中繼資料狀態。該工作階段沒有進行安裝、下載、來源或 GitHub 變更，亦沒有變更已儲存設定/或預設快取。/在/上進行有限的 Windows 再驗證，確認 helper 已成功初始化，使用

；Workshop session 01 `e9febb0fe11e78186cc88ca80d44ff93ebb75acc` 06 pipeline 的實際 HTTP 200 推論已通過，session01 使用串流。session02 仍因缺少 `Configuration.WebService(urls=...)`而受阻。session06 router 的一般摘要使用保留模型，而選定的未快取專用模型則被下載防護拒絕。七個直接端點政策案例均已通過/03/04/05/拒絕遠端 HTTP、HTTPS 在語法上獲接受，以及允許 loopback HTTP `sentence_transformers`；沒有發出遠端端點請求。Module08 sample05 的 HTTP 404 現在會以非零狀態結束；sample10 的 HTTP 200 及結構化 404 探測均順利結束，沒有 atexit 例外。此 head 上選定的八項筆記本設定檢查並非完整執行筆記本；結果如上所記。在確切的目前 head (上，原本 session04 儲存格 7)15 已透過 `d51dcacfb0b8af01ca208cfc5aa2dfa316745c22`；端點設定完成，並已綁定傳回的 client。透過筆記本原有的/9/13/進行有限斷言，使用保留的模型變體傳回 HTTP 200、非空問候文字及總共 28 個 token。此目標成功不代表已完整執行筆記本，亦不會改變其餘受阻項目。所有自有資源均已停止 `nbconvert`、關閉及卸載；沒有剩餘私有 Python 程序。暫存 SDK `run()` Jupyter 狀態已清理，沒有進行安裝、模型下載、來源/公開變更，亦沒有變更已儲存設定/或預設快取。/其他驗證：/靜態 JSON

程式碼儲存格語法檢查：17 個筆記本及 148 個一般 Python 程式碼儲存格；IPython magic 未納入 AST 解析。

- : 已通過；這不能取代相依套件安裝或 Electron 測試。/: 已對 97 個 Markdown 檔案通過。Workshop 測試套件通過
- `node --check Module08/samples/08/electron.js`Workshop 範例驗證已通過
- `python Workshop/scripts/lint_markdown_cli.py --verbose`已變更的範例 **12/12**; 筆記本程式碼通過 Python 編譯、筆記本 JSON 解析及已變更程式碼儲存格的語法檢查。 **8/8**. 在/進行的確切來源重測，確認兩條預設路徑在其來源設定的 Qwen3 選項下會傳回非空文字，並帶有
- 。結果未能確定早前截斷的原因，亦不代表完整完成範例 `8c8920e222565fbb460c7a77aeffbb75e7e34f65` 筆記本。 `finish_reason=stop` 由於早前遇到套件供應問題，完整安裝 Workshop 相依套件仍未獲驗證；在 Python 3.12 上，RAGAS 0.4.4 及其相依套件的獨立重點安裝已成功，而且/以及範例 API 匯入探測均已通過。沒有包含內部套件來源的詳細資料。重點 Windows 環境確認 Foundry Local SDK 2.5.0 需要
- ，而需求現已對齊。 `pip check` 無法使用； `openai>=2.24.0`無法執行，因為缺少 Electron lockfile；未找到 .NET 專案檔案 `pip-audit` Linux 環境缺少 `npm audit --omit=dev` 及 `dotnet list package --vulnerable`.
- ；Windows 提供了上文所述的隔離 SDK 及筆記本檢查。未找到 .NET 專案檔案。未安裝 Azure CLI，因此未驗證雲端驗證，亦未執行雲端測試。無法進行 GPU 及 NPU 驗證。 `foundry`, `ollama`2026-12-13 SDK `jupyter`/`nbconvert`API 更新在 Windows 上執行，使用 Python 3.13.14，並在隔離的虛擬環境中透過已設定的套件索引
- 未記錄套件來源詳細資料/Windows 執行時證據 (未記錄套件來源詳細資料):
  - **依賴項解析:** 已安裝更新後的 Workshop 集合，並以 `pip check` clean，且 Python 3.11、3.12 和 3.13 均通過僅二進位檔解析。相同版本的 Sample 09 亦成功解析。Sample 10 在 Python 3.13 上安裝成功，並且 `pip check` clean，但由於 Semantic Kernel 的 `pybars4` 依賴項只發布 source distribution，因此跨版本試執行受到阻礙。由於測試索引缺少 Chainlit 指定的 `literalai==0.1.201`，而該版本已在 PyPI 發布，Module08 的解析仍受阻。
  - **所用的 OpenAI 版本:** 測試索引上最新的 OpenAI 版本為 3.65.0，因此 API 形式是以 3.65.0 而非 3.68.0 的最低版本作檢查。
  - **Repository 檢查:** Workshop 測試通過 12/12，sample 驗證通過 8/8，Markdown CLI lint 亦通過。
  - **RAGAS 端對端執行:** 已遷移的 Session 2 指令碼執行兩次，均以 exit 0 結束。其 notebook 程式碼儲存格亦成功執行，三項指標均以 exit 0 結束。兩者均使用 `FOUNDRY_LOCAL_ENDPOINT` 連接至託管快取的獨立 SDK 2.5.0 網絡服務， `qwen3.5-0.8b-generic-cpu:3`而非預設 `qwen3-0.6b`.
  - **LangChain 和 Semantic Kernel:** LangChain `create_agent` 和 Semantic Kernel 的 chat 和 `kernel.invoke` 呼叫均成功連接至同一端點。由於該模型拒絕結構化工具呼叫，因此未執行工具呼叫。
  - **隔離:** 應用程式和日誌路徑已隔離，快取的模型檔案亦未更改。SDK 以相同大小重寫了快取的 `foundry.modelinfo.json` metadata 檔案；其內容未作比較。

## 階段 5：安全性審查

| ID | 範疇 | 發現 | 嚴重程度 | CVE 或 CWE | 修正 | 披露途徑 |
|---|---|---|---|---|---|---|
| S1 | 受限制的安全性跟進 | 經刪節的掃描在可存取的歷史記錄中發現可能符合憑證模式的項目。其有效性和影響尚未確認；詳情不予披露。 | 高 (暫定；需要私下核實) | 不予披露 | 私下核實；如有效，請撤銷/並輪替憑證，以及評估如何修復歷史記錄。本文不會公開任何詳情或憑證值。 | 私下舉報途徑；未有提交舉報。 |
| S2 | 本機伺服器暴露 | 數個本機範例之前會繫結至所有介面。 | 低 | CWE-668 | 已將本機預設值改為 loopback；雲端容器範例仍會繫結至容器，現時要求使用經驗證且設有存取控制的入口。 | 已修正公開文件 |
| S3 | Chainlit 依賴項 | 先前宣告的版本受到私有依賴項警示影響；詳情不予披露。 | 高 (警示詳情不予披露) | 不予披露 | 已將宣告的版本更新至 2.12.0；由於測試環境中的套件供應情況，乾淨安裝和執行階段驗證仍受阻。 | 公開的依賴項更新；公告詳情仍屬私有 |
| S4 | RAG 評估依賴項 | [GHSA-95ww-475f-pr4f](https://github.com/advisories/GHSA-95ww-475f-pr4f) 列出 `>=0.2.3, <=0.4.3` 為受影響版本，且沒有已修補版本。 [上游 RAGAS 0.4.4 發行說明](https://github.com/vibrantlabsai/ragas/releases/tag/v0.4.4) 明確指出已修正 CVE-2026-6587。 | 低 | CVE-2026-6587 | 已將 Workshop 的 RAGAS 固定至 0.4.4，避免落入受影響範圍。獨立的 Python 3.12 安裝和 `pip check` 均已通過；sample 的舊版指標匯入、 `Dataset`, `ChatOpenAI`以及 `evaluate` 引數均相容。未執行完整評估/模型推論。2026-12-13 跟進：sample 和 notebook 現在使用 `ragas.metrics.collections` API，階段 4 亦記錄了兩者的端對端執行。 | 公開的依賴項更新 |
| S5 | Workshop 遠端端點 | 非 loopback 的 HTTP 端點可能會在沒有傳輸加密的情況下傳送提示和回應。 | 中 | CWE-319 | helper 現在要求使用 HTTPS，localhost/loopback 除外；一項重點單元測試和七項 Windows 端點政策測試均已通過。未有向遠端端點發出請求。 | 已在此 PR 修正 |

經刪節的掃描嘗試檢查全部六個本機 refs 和精簡工作樹。掃描當時涵蓋七個僅存在於分支的提交，但由於缺少 2,785 個 Git 物件，在完成完整歷史記錄掃描前便停止；未有掃描精簡檢出排除的檔案和被忽略的工作樹檔案。之後的跟進變更則另外以 Gitleaks 掃描了有變更的檔案，沒有發現符合項目。此檢出並非淺層檢出，從中有 656 個可到達的提交 `origin/main`，但這並不代表已完整涵蓋機密資料掃描。歷史發現需要私下核實；私有公告的/舉報端點無法使用，因此未有提交舉報。協調人確認 Dependabot 警示和安全性更新、機密資料掃描及推送保護均已啟用；未有回傳尚未處理的機密資料掃描警示。獨立私有依賴項警示的詳情仍不予披露，其版本亦未更改。S4 記錄了公開的 RAGAS 公告和上游 v0.4.4 發行修正。這並不代表每項依賴項或 sample 都安全： `pip-audit`, `npm audit`，而 .NET 漏洞檢查亦未完成。在已檢查的工作流程集合中未找到 CodeQL 工作流程，不過 PR 的 CodeQL 狀態檢查已通過。本文不會重現任何憑證值或位置。

重點唯讀程式碼審查識別出 S5。目前的原始碼變更已套用 HTTPS 要求，回歸測試和七項 Windows 端點政策測試亦已通過；未有向遠端端點發出請求，最終緩解措施亦未經獨立覆核。歷史項目和未完成的依賴項審核仍未解決。

## 階段 6：新發現項目分類

| ID | 模組或路徑 | 發現 | 類別 / 標籤 | 嚴重程度 | 決定 | 關聯 issue 或 PR |
|---|---|---|---|---|---|---|
| T1 | 英文文件和 Workshop notebooks | Foundry Local CLI 指令過時，且端點假設固定 | 內容錯誤 / `documentation` | 高 | 在此分支修正；仍有舊版 SDK/API 用法需要重點跟進 | #214 與 Module06 相關；大部分路徑沒有直接匹配 |
| T2 | Module02 和簡介 | 模型識別碼錯誤、聲稱支援不受支援的模型，以及缺乏來源的量化聲稱 | 內容錯誤 / `documentation` | 中至高 | 已套用修正；不確定的聲稱已加上限定或移除 | 未有識別出 |
| T3 | Workshop/scripts | 驗證指令碼存在語法、/匯入、/狀態、/輸出處理缺陷 | 損壞的範例 / `bug` | 中 | 在此分支修正；驗證器通過 8/8 | 未有識別出 |
| T4a | Module08 samples 01–07 和 09–10 | Foundry Local Python SDK 呼叫未能一貫配合所宣告的依賴項版本 | 損壞的範例 / `bug` | 高 | 已提交獲批 issue [#219](https://github.com/microsoft/edgeai-for-beginners/issues/219)；記錄支援的版本，並遷移或固定受影響的 samples。 | 沒有直接匹配； #214 涉及翻譯報告 |
| T4b | WorkshopForAgentic Act 1–3 | Agent Framework 和 Ollama 範例使用不一致或過時的 API 和依賴項 | 損壞的範例 / `bug` | 高 | 已提交獲批 issue [#223](https://github.com/microsoft/edgeai-for-beginners/issues/223)；在聲稱支援端對端操作前，先統一套件版本、API 和設定說明。 | 未有識別出 |
| T5 | Module08 sample 08 | 所宣告的 Electron builder 版本無效、缺少 lockfile，而且 README/缺少指令碼路徑 | 損壞的範例 / `bug` | 高 | 已提交獲批 issue [#224](https://github.com/microsoft/edgeai-for-beginners/issues/224)；修復 manifest 和所引用的檔案，然後驗證安裝、/建置和/測試。 | 未有識別出 |
| T8 | 依賴項 | 一項私有警示沒有已修補版本；套件/公告詳情在此不予披露 | 安全性 / 私有 | 低 (警示 metadata) | 供維護者記錄；在上游修正推出前，未有更改版本。 | 私有 Dependabot 警示 |
| T6a | Module01 | 平台和推論範例包含不受支援或過時的 API 用法 | 內容錯誤 / `documentation` | 中至高 | 已提交獲批 issue [#218](https://github.com/microsoft/edgeai-for-beginners/issues/218)；根據官方參考資料檢查可執行的程式碼片段。 | 未有識別出 |
| T6b | Module04 | 最佳化框架指令、旗標和套件 extras 需要核實和修正 | 內容錯誤 / `documentation` | 高 | 已提交獲批 issue [#222](https://github.com/microsoft/edgeai-for-beginners/issues/222)；核實各框架的操作指南，並更新不受支援的步驟。 | #210 是另一項硬件指南改進 |
| T6c | Module05 | 蒸餾和微調範例包含不受支援的 Azure ML/Olive 入口點或未經核實的設定 | 內容錯誤 / `documentation` | 中至高 | 已提交獲批 issue [#220](https://github.com/microsoft/edgeai-for-beginners/issues/220)；Azure ML 呼叫模式已修正，Olive CLI 模式亦已根據官方文件檢查，但 offer 選擇和其他設定仍有待核實。 | 未有識別出 |
| T6d | Module06 | Agent Framework、函數呼叫和 MCP 範例需要核實 API/版本 | 內容錯誤 / `documentation` | 高 | 已提交獲批 issue [#221](https://github.com/microsoft/edgeai-for-beginners/issues/221)；根據現行官方參考資料更新範例和傳輸術語。 | #214 與翻譯報告相關； #211 提議另一項 MCP 資源 |
| T7 | 受限制的安全性發現 | 可能符合敏感資料的項目需要私下核實；詳情不予披露 | 安全性 / 私有 | 待核實，尚未指派 | 需要私下舉報；由於端點無法使用，未有提交舉報。 | 沒有公開 issue/PR |

Fleet PR #226，處理 Module01 的 issue #218 僅根據已索引摘錄檢查供應商文件。無法進行硬件執行測試，數個供應商網站亦無法連線，而且自動化機密資料掃描和 CodeQL 均無法使用；新增文字已經人工檢查。這並不能證明硬件驗證或自動化安全性/程式碼掃描涵蓋範圍。其後續 head `268fd9f2d00835a165d51783aa0ae7200677db17` 報告更新了 Python/.NET 先決條件和 SDK/CLI 指引，並只進行 CPU API 檢查。TensorRT GPU、Apple Metal 和 Qualcomm/NPU 驗證均未執行。當中亦記錄了 Olive 0.13.0 匯入失敗的條件式 `opentelemetry-sdk<1.46` 因應方法。

其他獨立堆疊 PR 的證據，不能作為此 PR 或其基底的證據。Fleet PR [#227](https://github.com/microsoft/edgeai-for-beginners/pull/227) (Module05 的 head `6adbac677ed383566eae997e78607048e378336c`) 報告了 Azure SDK 匯入和離線工作建構、Olive 0.13.0 旗標/extras，以及已核實的 fenced-code 語法。它沒有執行雲端訓練、GPU 微調、模型下載或 ONNX 轉換。蒸餾 API 仍屬實驗性，亦未有核實任何符合條件的八個月雲端模型棄用日期。Fleet PR [#228](https://github.com/microsoft/edgeai-for-beginners/pull/228) (Module06) 報告了官方 SDK 參考資料/簽章、Python 語法、calculator/enterprise mocks，以及真實的 MCP 2.3.0 loopback 往返測試；未有執行即時模型推論，亦未有進行專門的自動化機密資料掃描、審查或 CodeQL 掃描。 #214 的英文 TOC 已可正常解析； #228 修正了缺少的 fence 和 calculator，翻譯則未有改動。這些驗證只適用於各自獨立的堆疊 PR。

Fleet PR [#229](https://github.com/microsoft/edgeai-for-beginners/pull/229) (Module08/samples/08 Electron 的 head `2caa3987571bc1bc328e3ef4f3b76cb20ad3b46d`) 報告了九項獨立測試、現有 Node 語法檢查、JSON/路徑檢查，以及八項依賴項 metadata 檢查。它沒有執行 npm、啟動應用程式、產生 lockfile，或驗證 Windows 安裝、推論、封裝或即時目錄；目錄/網站 DNS 無法使用，因此只檢查了已發布的 SDK 2.5.0 介面。Fleet PR [#230](https://github.com/microsoft/edgeai-for-beginners/pull/230) (WorkshopForAgentic 的 head `58a34022e1bd1cb2d071cac6f2bfadfd80f61485`) 報告了套件安裝、API 簽章、編譯，以及七項以 mock 模擬的 notebook/核准測試。它沒有執行端對端 Ollama、DevUI、網絡搜尋或音訊流程，亦未有進行專門的公告、機密資料、審查或 CodeQL 掃描。其後續 head `2532c0d06178ed1a6ddbed40e07060a01b948ba3` 以官方版本取代社群版 VibeVoice-7B 路徑，並 `microsoft/VibeVoice-Realtime-0.5B` 報告了 21.5 秒的雙聲線 CPU 音訊片段；完整集數、GPU/MPS，以及聆聽可聽見的免責聲明等檢查仍未核實。這些驗證只適用於各自獨立的堆疊 PR。

Fleet PR [#231](https://github.com/microsoft/edgeai-for-beginners/pull/231)，處理問題 #222，涵蓋五個 Module04 演練，並以 `content-validation/2026-12-12`，報告已成功完成 Linux/Python 3.12 OpenVINO/NNCF 合成 CPU 量化及壓縮，以及 QNN ONNX 準備和參考推論。另報告通過 21 項 Python、53 項 Bash 和 1 項 JSONL 語法檢查；已發布 wheel 的 Olive 旗標和 MLX 剖析器檢查；以及 GenAI API 檢視。沒有執行原生 llama.cpp 建置、完整模型匯出/生成、Metal/GPU/NPU/QNN SDK 執行；亦沒有下載任何權重。Olive 原始碼回傳 404，Qualcomm 直接擷取失敗，因此採用了已發布套件和官方搜尋的證據。無法使用受管理的審查、CodeQL、秘密掃描和公告工具；本機模式掃描和 `pip check` 均已通過。這仍是獨立的 fleet 證據，並非對 #225 的驗證；沒有任何內容被合併或關閉。

以上七項公開 issue 是在使用者批准乾跑計劃後提交的。每項均使用現有的錯誤報告範本及現有的 `bug` 或 `documentation` 標籤。受限制的安全性發現沒有公開提交。

## 階段 7：內容更新範圍

修改集中於已確認且高度可信的更正，而非重寫每一課。各模組 README 尚未全部採用一致的概覽/目標/先決條件/設定/執行/疑難排解/安全性/後續步驟架構，且若干程式碼範例仍與目前的套件不相容。沒有編輯任何翻譯。 `CHANGELOG.md` 記錄本次審查的更新。

## 階段 8：交付阻礙及建議的後續步驟

- 私下核實受限制掃描所匹配的項目；如果它是仍有效的憑證，請撤銷並更換，並評估是否需要修復歷史記錄。沒有提交私人報告；由於無法取得所需的 Git 物件，掃描對完整歷史記錄的覆蓋並不完整。
- 先修正目前 Foundry Local SDK 不相容的問題，再聲稱 Module08 或 Workshop 已端對端相容。
- 修復 Electron 範例的相依項目清單/鎖定檔案及缺少的參照檔案，然後執行其單元測試和建置檢查。
- 將 WorkshopForAgentic 移植至目前的 Agent Framework/和 Ollama API，並執行第 1 至 3 幕，包括核准關卡。
- 將 Module01 中未經驗證的 API 片段替換掉，或明確標示為/04/05/06 API 片段的概念示例，然後根據可存取的官方來源加以核實。
- 在已配置的環境中執行 notebook 並進行相依項目稽核；在支援的硬件上驗證僅限 Windows 及 GPU/NPU 範例。
- 以維護者權限檢視 Dependabot、秘密掃描和 CodeQL 設定；只有在儲存庫擁有者決定政策後，才加入 CodeQL。
- 與維護者檢視另一項私人相依項目警示；除非有獲支援的緩解方案，否則不要更改其要求。
- 本報告隨審查 PR 一併提交。上述端對端和私人跟進工作的限制仍明確列出，並需要維護者跟進。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->