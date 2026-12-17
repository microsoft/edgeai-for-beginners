# 變更記錄

此處記錄 EdgeAI for Beginners 的所有重要變更。本專案按日期記錄項目，並採用 Keep a Changelog 格式 (新增、變更、修正、移除、文件、移動).

## 2026-12-13

### 變更
- 已將 Azure 雲端範例由按日期版本的 `2024-08-01-preview` 端點遷移至正式推出的 Microsoft Foundry Models v1 API `/openai/v1/`.
- 已將課程需求及安裝範例中的 Python OpenAI SDK 最低版本更新至 3.68.0。
- 已說明 Foundry Local 是正式推出的產品，但其目前的 Python SDK 套件仍處於 PyPI Alpha 階段，而 CLI 仍處於 Preview 階段；由於尚未確認有正式推出的 Python SDK 版本，課程仍採用最新 Python 套件版本。
- 已將 Workshop 相依套件版本更新至支援課程最低 Python 3.11 版本的最新版本：datasets 5.2.0、NumPy 2.4.6、pandas 3.1.2、scikit-learn 1.9.1 及 Rich 15.0.0。NumPy 2.5 和 scikit-learn 1.10 需要 Python 3.12。
- 已更新 Module08 `requests` 版本鎖定至 2.34.2。
- 已將 Workshop Session 2 的 RAGAS 範例及 Notebook，從已棄用的 `ragas.metrics` 實例及 `evaluate()` 呼叫方式遷移至 `ragas.metrics.collections` ，並使用 `llm_factory`.
- 已更新 Module08 範例 10 中的 LangChain 和 Semantic Kernel 範例，以採用 LangChain 1.x `create_agent` 及 Semantic Kernel 的 `async_client` 和關鍵字 `kernel.invoke` 引數，並提高相應的最低需求版本。

### 移除
- 已從 Module08 範例 09 和 10 中移除已棄用的 `asyncio` PyPI 回移版本； `asyncio` 隨 Python 一併提供。
- 已從 Module08 範例 10 中移除未使用的 `langchain-community` 相依套件。

## 2026-12-12

### 變更
- 已更新 Foundry Local CLI 範例，改用現行的 `foundry run`, `foundry server`，以及模型/快取指令。
- 已說明 Foundry Local 會動態指派連接埠，範例應使用 `foundry server status`.
- 中顯示的端點。
- 已移除缺乏依據的課程總時數及 Phi Silica 效能聲稱。

### 已更新 Gemma 和 Qwen 指引，清楚區分可用的模型權重與授權條款，並連結至現行模型卡。
- 修正 Workshop 驗證指令碼的匯入比對及 Python 語法錯誤。
- 已更新 Workshop smoke runner，透過模組方式執行範例，並使用現行的 Foundry Local 狀態指令。
- 修正 Markdown CLI linter，使其允許支援的 `foundry model info`, `download`及 `unload` 指令；並還原其英文範例及新增回歸測試。
- 已將 Module08 聊天範例的 Chainlit 相依套件更新至現行已修補版本。

## 2025-10-30

### 新增 - Module06 AI Agents 全面強化
- **Microsoft Agent Framework 整合** (`Module06/01.IntroduceAgent.md`):
  - 新增完整的 Microsoft Agent Framework 章節，介紹如何開發適用於正式環境的代理程式
  - 詳細介紹與 Foundry Local 整合的模式，以便在邊緣裝置上部署
  - 使用專門 SLM 模型的多代理程式協調範例
  - 具備資源管理和監控功能的企業部署模式
  - 邊緣代理程式系統的安全性及合規功能
  - 真實世界的實作範例 (零售、醫療保健、客戶服務)

- **正式環境 SLM 代理程式部署策略**:
  - **Foundry Local**: 完整的企業級邊緣 AI 執行環境文件，涵蓋安裝、設定及正式環境模式
  - **Ollama**: 強化以社群為本的部署方式，提供全面的監控和模型管理
  - **VLLM**: 高效能推論引擎，具備進階最佳化技術及企業功能
  - 三個平台的正式環境部署檢查清單及比較表

- **邊緣最佳化 SLM 架構強化**:
  - **ONNX Runtime**: 新增全面的跨平台 SLM 代理程式部署章節
  - 適用於 Windows、Linux、macOS、iOS 及 Android 的通用部署模式
  - 硬件加速選項 (CPU、GPU、NPU) 並具備自動偵測功能
  - 適用於正式環境的功能及代理程式專屬最佳化
  - 結合 Microsoft Agent Framework 的完整實作範例

- <strong>參考資料及延伸閱讀</strong>:
  - 包含 100 多個權威來源的完整資源庫
  - 關於 AI 代理程式和小型語言模型的核心研究論文
  - 所有主要架構及工具的官方文件
  - 業界報告、市場分析及技術基準測試
  - 教育資源、會議及社群論壇
  - 標準、規格及合規架構

### 變更 - Module06 內容現代化
- <strong>強化學習目標</strong>: 新增 Microsoft Agent Framework 精通程度及邊緣部署能力
- <strong>以正式環境為重點</strong>: 由概念性指引轉為可直接實作的指引，並加入正式環境範例
- <strong>程式碼範例</strong>: 已更新所有範例，採用現代 SDK 模式及最佳做法
- <strong>架構模式</strong>: 新增階層式代理程式架構及邊緣至雲端協調
- <strong>效能最佳化</strong>: 加入資源管理及自動擴展建議，進一步加強內容

### 文件 - Module06 結構強化
- **全面涵蓋 Agent Framework**: 由基本概念到企業部署
- <strong>正式環境部署策略</strong>: Foundry Local、Ollama 及 VLLM 的完整指南
- <strong>跨平台最佳化</strong>: 新增 ONNX Runtime，以支援通用部署
- <strong>資源庫</strong>: 豐富的參考資料，助你持續學習及實作

### 新增 - Module06 Model Context Protocol (MCP) 文件更新
- **MCP 入門內容現代化** (`Module06/03.IntroduceMCP.md`):
  - 已根據 modelcontextprotocol.io 的最新 MCP 規格更新 (2025-06-18 版本)
  - 新增官方 USB-C 類比，說明如何標準化 AI 應用程式連線
  - 已根據官方雙層設計更新架構章節 (資料層 + 傳輸層)
  - 擴充核心原語文件，加入伺服器原語 (工具、資源、提示) 及用戶端原語 (取樣、引導輸入、記錄)

- **全面的 MCP 參考資料及資源**:
  - 新增 **MCP 入門** 連結 (https://aka.ms/mcp-for-beginners) 
  - MCP 官方文件及規格 (modelcontextprotocol.io)
  - 開發資源，包括 MCP Inspector 及參考實作
  - 技術標準 (JSON-RPC 2.0、JSON Schema、OpenAPI、Server-Sent Events)


### 新增 - Module04 Qualcomm QNN 整合
- **新章節 7：Qualcomm QNN 最佳化套件** (`Module04/05.QualcommQNN.md`):
  - 超過 400 行的完整指南，介紹 Qualcomm 統一 AI 推論架構
  - 詳細介紹異質運算 (Hexagon NPU、Adreno GPU、Kryo CPU)
  - 為 Snapdragon 平台提供硬件感知最佳化及智能工作負載分配
  - 進階量化技術 (INT8、INT16、混合精度) 以支援流動裝置部署
  - 為電池供電裝置及即時應用程式提供節能推論最佳化
  - 完整安裝指南，涵蓋 QNN SDK 設定及環境配置
  - 實用範例：PyTorch 轉換至 QNN、多後端最佳化、內容二進制檔產生
  - 進階使用模式：自訂後端設定、動態量化、效能分析
  - 全面的疑難排解章節及社群資源

- **強化 Module04 結構**:
  - 已更新 README.md，加入 7 個循序漸進的章節 (原為 6 個)
  - 已將 Qualcomm QNN 加入效能基準測試表 (速度提升 5 至 15 倍，記憶體用量減少 50% 至 80%)
  - 全面涵蓋流動 AI 部署及功耗最佳化的學習成果

### 變更 - Module04 文件更新
- **強化 Microsoft Olive 文件** (`Module04/03.MicrosoftOlive.md`):
  - 新增完整的「Olive Recipes Repository」章節，涵蓋 100 多個預先建置的最佳化配方
  - 詳細介紹支援的模型系列 (Phi、Llama、Qwen、Gemma、Mistral、DeepSeek)
  - 提供配方自訂及社群貢獻的實用範例
  - 加入效能基準測試及整合指引，進一步加強內容

- **調整 Module04 章節次序**:
  - Apple MLX 移至第 5 節 (原為第 6 節)
  - Workflow Synthesis 移至第 6 節 (原為第 7 節)  
  - Qualcomm QNN 列為第 7 節 (專為流動裝置而設/著重邊緣運算)
  - 已相應更新所有檔案參照及導覽連結

### 修正 - Workshop 範例驗證
- **chat_bootstrap.py 驗證及修復**:
  - 已修正損壞的匯入陳述式 (`util.util.workshop_utils` → `util.workshop_utils`)
  - 已在 util 套件中建立缺少的 `__init__.py` ，以正確解析 Python 模組
  - 已安裝所需相依套件 (openai、foundry-local-sdk) 至 conda 環境
  - 已成功驗證使用預設提示及自訂提示執行範例
  - 已確認與 Foundry Local 服務及模型載入功能整合 (使用 CUDA 最佳化的 phi-4-mini)

### 文件 - 全面指南更新
- **全面重整 Module04 README.md**:
  - 將 Qualcomm QNN 加入主要最佳化架構，與 OpenVINO、Olive、MLX 並列
  - 已更新章節學習成果，加入流動 AI 部署及功耗最佳化
  - 已擴充效能比較表，加入 QNN 指標及流動裝置/邊緣運算應用案例
  - 維持由企業解決方案至平台專屬最佳化的合理次序

- <strong>交叉參照及導覽</strong>:
  - 已更新所有內部連結及檔案參照，以配合新的章節編號
  - 已擴充 workflow synthesis 說明，涵蓋流動裝置、桌面及雲端環境
  - 新增 Qualcomm 開發者生態系統的完整資源連結

## 2025-10-08

### 新增 - Workshop 全面更新
- **全面重寫 Workshop README.md**:
  - 新增完整介紹，說明 Edge AI 的價值主張 (私隱、效能、成本)
  - 訂立 6 個核心學習目標，並詳細說明所需能力
  - 新增學習成果表，列出交付項目及能力矩陣
  - 加入職涯技能章節，提升業界關聯性
  - 新增快速入門指南，列出先決條件及三步設定流程
  - 為 Python 範例建立資源表 (8 個檔案及執行時間)
  - 新增 Jupyter Notebook 表格 (8 個 Notebook 及難度評級)
  - 建立文件表格 (7 份主要文件及「適用時機」指引)
  - 新增適合不同技能程度的學習路徑建議

- **Workshop 驗證及測試基礎架構**:
  - 已建立 `scripts/validate_samples.py` - 全面的驗證工具，用於檢查語法、匯入項目及最佳做法
  - 已建立 `scripts/test_samples.py` - 用於所有 Python 範例的 smoke test runner
  - 已將驗證文件加入 `scripts/README.md`

- <strong>全面的文件</strong>:
  - 已建立 `SAMPLES_UPDATE_SUMMARY.md` - 超過 400 行的詳細指南，涵蓋所有改進
  - 已建立 `UPDATE_COMPLETE.md` - 更新完成情況的摘要
  - 已建立 `QUICK_REFERENCE.md` - Workshop 快速參考卡

### 變更 - Workshop Python 範例現代化
- **已按最佳做法更新全部 8 個 Python 範例**:
  - 已在所有 I/O 操作周圍加入 try-except 區塊，以加強錯誤處理/操作
  - 新增型別提示及完整的 docstring
  - 實作一致的 [INFO]/[ERROR]/[RESULT] 記錄模式
  - 保護選用匯入項目，並提供安裝提示
  - 改善所有範例中的使用者回饋

- **session01/chat_bootstrap.py**:
  - 加強用戶端初始化，提供全面的錯誤訊息
  - 改善串流錯誤處理，並驗證資料區塊
  - 加強服務無法使用時的例外處理

- **session02/rag_pipeline.py**:
  - 為 sentence-transformers 加入匯入防護及安裝提示
  - 加強嵌入及生成操作的錯誤處理
  - 以結構化結果改善輸出格式

- **session02/rag_eval_ragas.py**:
  - 保護選用匯入項目 (ragas、datasets) 並提供易於理解的錯誤訊息
  - 新增評估指標的錯誤處理
  - 改善評估結果的輸出格式

- **session03/benchmark_oss_models.py**:
  - 實作優雅降級 (即使模型失敗亦會繼續執行)
  - 新增詳細的進度報告及各模型的錯誤處理
  - 加強統計計算，並提供全面的錯誤復原能力

- **session04/model_compare.py**:
  - 新增型別提示 (Tuple 回傳型別)
  - 以結構化 JSON 結果改善輸出格式
  - 實作各模型的錯誤處理及復原機制

- **session05/agents_orchestrator.py**:
  - 強化 Agent.act() 並加入完整的 docstring
  - 新增管道錯誤處理，並逐階段記錄
  - 改善記憶體管理及狀態追蹤

- **session06/models_router.py**:
  - 完善所有路由元件的函式文件
  - 在 route() 函式中加入詳細記錄
  - 以結構化結果改善測試輸出

- **session06/models_pipeline.py**:
  - 為 chat() 輔助函式新增錯誤處理
  - 強化管道() ，加入階段記錄及進度報告
  - 改善 main() 函式，加入全面的錯誤復原機制

### 文件 - Workshop 文件強化
- 已更新主 README.md，加入 Workshop 章節，介紹實作學習路徑
- 已擴充 STUDY_GUIDE.md，加入完整的 Workshop 章節，包括：
  - 學習目標及研習重點
  - 自我評估問題
  - 實作練習及所需時間
  - 密集及兼讀學習的時間分配
  - 已將 Workshop 加入進度追蹤範本
- 已將時間分配指南由 20 小時更新至 30 小時 (包括 Workshop)
- 已在 README 加入 Workshop 範例說明及學習成果

### 已修正
- 解決 Workshop 範例中不一致的錯誤處理模式
- 透過適當的防護機制，修正選用相依套件的匯入錯誤
- 修正重要函式中缺少的型別提示
- 改善錯誤情況下不足的使用者回饋
- 透過全面的測試基礎架構修正驗證問題

---

## 2025-09-23

### 已更改－主要模組 08 現代化
- **全面按照 Microsoft Foundry-Local 儲存庫模式進行統一**
  - 已更新所有程式碼範例，以使用新式 `FoundryLocalManager` 及 OpenAI SDK 整合
  - 已將已棄用的手動 `requests` 呼叫改為正確使用 SDK
  - 按照 Microsoft 官方文件及範例統一實作模式

- **05.AIPoweredAgents.md 現代化**:
  - 已更新多代理程式協調，改用新式 SDK 模式
  - 強化協調器實作，加入進階功能 (回饋迴圈、效能監察)
  - 加入全面的錯誤處理及服務健康狀態檢查
  - 加入指向本機範例的適當參考 (`samples/05/multi_agent_orchestration.ipynb`)
  - 已更新函式呼叫範例，改用新式 `tools` 參數，取代已棄用的 `functions`
  - 加入具備監察及統計追蹤功能、適用於正式環境的模式

- **06.ModelsAsTools.md 全面改寫**:
  - 以智能模型路由器實作取代基本工具註冊表
  - 加入以關鍵字為基礎的模型選擇，適用於不同工作類型 (一般、推理、程式碼、創作)
  - 整合以環境為基礎的設定，靈活指定模型
  - 加強全面的服務健康狀態監察及錯誤處理
  - 加入正式環境部署模式，並追蹤要求及效能
  - 與本機實作保持一致，位於 `samples/06/router.py` 及 `samples/06/model_router.ipynb`

- <strong>改善文件結構</strong>:
  - 加入概覽章節，重點介紹現代化及 SDK 統一
  - 加入表情符號並改善格式，提升可讀性
  - 在文件各處加入適當的本機範例檔案參考
  - 加入適用於正式環境的實作指引及最佳做法

### 新增
- 模組 08 檔案中的全面概覽章節，重點介紹新式 SDK 整合
- 架構重點，展示進階功能 (多代理程式系統、智能路由)
- 直接參考本機實作範例，方便實際操作
- 正式環境部署指引，涵蓋監察及錯誤處理模式
- 具備進階功能及基準測試的互動式 Jupyter 筆記本範例

### 已修正
- 文件與實際範例實作之間的不一致
- 模組 08 各處過時的 SDK 使用模式
- 欠缺對全面本機範例程式庫的參考
- 不同章節採用不一致的實作方法

---

## 2025-09-18

### 新增
- 模組 08：Microsoft Foundry Local－完整開發人員工具套件
  - 六個環節：設定、Azure AI Foundry 整合、開源模型、尖端示範、代理程式及模型作為工具
  - 可執行範例位於 `Module08/samples/01`–`06` 並附有 Windows cmd 指示
    - `01` REST 快速聊天 (`chat_quickstart.py`)
    - `02` 使用 OpenAI 的 SDK 快速入門/支援 Foundry Local 及 Azure OpenAI (`sdk_quickstart.py`)
    - `03` CLI 列表及基準測試 (`list_and_bench.cmd`)
    - `04` Chainlit 示範 (`app.py`)
    - `05` 多代理程式協調 (`python -m samples.05.agents.coordinator`)
    - `06` 模型作為工具路由器 (`router.py`)
- 第 2 節 SDK 範例支援 Azure OpenAI，並以環境變數進行設定
- `.vscode/settings.json` 以指向 `Module08/.venv` 並改善 Python 分析功能的解析
- `.env` 使用 `PYTHONPATH` VS Code 提示/Pylance 感知

### 已更改
- 預設模型已更新為 `phi-4-mini` 在模組 08 文件及範例中；已移除模組 08 內剩餘的 `phi-3.5` 提及
- 路由器 (`Module08/samples/06/router.py`) 改進：
  - 透過以下方式探索端點： `foundry service status` 並使用 regex 解析
  - `/v1/models` 啟動時進行健康狀態檢查
  - 可透過環境變數設定的模型註冊表 (`GENERAL_MODEL`, `REASONING_MODEL`, `CODE_MODEL`, `TOOL_REGISTRY` JSON)
- 已更新需求： `Module08/requirements.txt` 現在包含 `openai` (以及 `requests`, `chainlit`)
- 已釐清 Chainlit 範例指引並加入疑難排解；透過工作區設定解決匯入解析問題

### 已修正
- 已解決匯入問題：
  - 路由器不再依賴不存在的 `utils` 模組；函式已直接內嵌
  - 協調器使用相對匯入 (`from .specialists import ...`) 並透過模組路徑呼叫
  - VS Code/用以解析的 Pylance 設定 `chainlit` 及套件匯入
- 已修正 `STUDY_GUIDE.md` 中的小錯字，並加入模組 08 的涵蓋內容

### 已移除
- 已刪除未使用的 `Module08/infra/obs.py` 並移除空置的 `infra/` 目錄；文件中仍保留可選用的可觀測性模式

### 已移動
- 已將模組 08 示範整合至 `Module08/samples` 並按環節編號分類資料夾
  - 已將 Chainlit 應用程式移至 `samples/04`
  - 已將代理程式移至 `samples/05` 並加入 `__init__.py` 檔案，以便解析套件

### 文件
- 模組 08 各環節文件及所有範例 README 均已加入 Microsoft Learn 及可信賴供應商的參考資料
- `Module08/README.md` 已更新，加入範例概覽、路由器設定及驗證提示
- `Module07/README.md` Windows Foundry Local 章節已根據 Learn 文件核實
- `STUDY_GUIDE.md` 已更新：
  - 已將模組 08 加入概覽、時間表及進度追蹤表
  - 已加入全面的參考資料章節 (Foundry Local、Azure AI、Olive、ONNX Runtime、OpenVINO、MLX、Llama.cpp、vLLM、Ollama、AI Toolkit、Windows ML)

---

## 歷史 (摘要)
- 已確立課程架構及各模組 (模組 01–07)
- 反覆更新內容、統一格式並加入案例研究
- 擴充最佳化框架的涵蓋範圍 (Llama.cpp、Olive、OpenVINO、Apple MLX)

## 未發布 / 待辦事項 (建議)
- 可選擇為每個範例執行冒煙測試，以驗證 Foundry Local 是否可用
- 檢視翻譯，統一模型參考資料 (例如 `phi-4-mini`) 在適當情況下
- 如團隊偏好在整個工作區採用嚴格設定，請加入最基本的 pyright 設定

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->