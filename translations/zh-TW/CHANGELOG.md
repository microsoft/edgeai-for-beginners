# 變更記錄

此處記錄 EdgeAI for Beginners 的所有重要變更。本專案採用日期式項目，並遵循 Keep a Changelog 格式 (新增、變更、修正、移除、文件、移動).

## 2026-12-13

### 變更
- 將 Azure 雲端範例從日期式 `2024-08-01-preview` 端點遷移至正式推出的 Microsoft Foundry Models v1 API，網址為 `/openai/v1/`.
- 將課程需求和安裝範例中的 Python OpenAI SDK 最低版本更新為 3.68.0。
- 說明 Foundry Local 是正式推出的產品，但目前的 Python SDK 套件在 PyPI 上仍為 Alpha，CLI 仍為 Preview；由於尚未確認有正式版 Python SDK，因此課程保留最新的 Python 套件版本指定。
- 將 Workshop 相依套件版本更新為支援課程最低 Python 3.11 版本的最新版本：datasets 5.2.0、NumPy 2.4.6、pandas 3.1.2、scikit-learn 1.9.1 和 Rich 15.0.0。NumPy 2.5 和 scikit-learn 1.10 需要 Python 3.12。
- 更新 Module08 `requests` 版本指定為 2.34.2。
- 將 Workshop Session 2 的 RAGAS 範例和 Notebook 從已棄用的 `ragas.metrics` 執行個體和 `evaluate()` 呼叫遷移至 `ragas.metrics.collections` 搭配 `llm_factory`.
- 更新 Module08 範例 10 中的 LangChain 和 Semantic Kernel 範例，改用 LangChain 1.x `create_agent` 以及 Semantic Kernel 的 `async_client` 和關鍵字 `kernel.invoke` 引數，並提高對應的最低需求版本。

### 移除
- 從 Module08 範例 09 和 10 移除已棄用的 `asyncio` PyPI 回移套件； `asyncio` 已隨 Python 提供。
- 從 Module08 範例 10 移除未使用的 `langchain-community` 相依套件。

## 2026-12-12

### 變更
- 更新 Foundry Local CLI 範例，改用目前的 `foundry run`, `foundry server`，以及模型/快取命令。
- 說明 Foundry Local 會指派動態連接埠，範例應使用 `foundry server status`.
- 移除缺乏依據的課程總時數和 Phi Silica 效能宣稱。
- 更新 Gemma 和 Qwen 指引，以區分可用的模型權重與授權條款，並參照目前的模型卡。

### 修正
- 修正 Workshop 驗證指令碼的匯入比對和 Python 語法錯誤。
- 更新 Workshop 冒煙測試執行器，改以模組方式呼叫範例，並使用目前的 Foundry Local 狀態命令。
- 修正 Markdown CLI Linter，使其允許支援的 `foundry model info`, `download`，並 `unload` 命令；還原其英文範例並新增回歸測試。
- 將 Module08 聊天範例的 Chainlit 相依套件更新為目前已修補的版本。

## 2025-10-30

### 新增 - Module06 AI Agents 全面強化
- **Microsoft Agent Framework 整合** (`Module06/01.IntroduceAgent.md`):
  - 新增 Microsoft Agent Framework 完整章節，介紹適用於正式環境的代理程式開發
  - 提供與 Foundry Local 整合的詳細模式，適用於邊緣部署
  - 提供使用專用 SLM 模型的多代理程式協調範例
  - 提供具備資源管理與監控功能的企業部署模式
  - 介紹邊緣代理程式系統的安全性與法規遵循功能
  - 真實世界的實作範例 (零售、醫療保健、客戶服務)

- **正式環境 SLM 代理程式部署策略**:
  - **Foundry Local**: 完整的企業級邊緣 AI 執行階段文件，涵蓋安裝、設定和正式環境模式
  - **Ollama**: 強化社群導向的部署，提供完整的監控和模型管理功能
  - **VLLM**: 高效能推論引擎，具備進階最佳化技術與企業功能
  - 三個平台的正式環境部署檢查清單和比較表

- **邊緣最佳化 SLM 架構強化**:
  - **ONNX Runtime**: 新增完整章節，介紹跨平台 SLM 代理程式部署
  - 適用於 Windows、Linux、macOS、iOS 和 Android 的通用部署模式
  - 硬體加速選項 (CPU、GPU、NPU) 並支援自動偵測
  - 適用於正式環境的功能和代理程式專屬最佳化
  - 搭配 Microsoft Agent Framework 整合的完整實作範例

- <strong>參考資料與延伸閱讀</strong>:
  - 完整的資源庫，收錄 100 多個具權威性的來源
  - AI 代理程式和小型語言模型的核心研究論文
  - 所有主要架構和工具的官方文件
  - 產業報告、市場分析和技術基準測試
  - 教育資源、研討會和社群論壇
  - 標準、規格和法規遵循架構

### 變更 - Module06 內容現代化
- <strong>強化學習目標</strong>: 新增 Microsoft Agent Framework 精通能力和邊緣部署功能
- <strong>聚焦正式環境</strong>: 從概念性指引轉為可直接實作的指引，並提供正式環境範例
- <strong>程式碼範例</strong>: 更新所有範例，改用現代 SDK 模式和最佳實務
- <strong>架構模式</strong>: 新增階層式代理程式架構，以及邊緣到雲端的協調功能
- <strong>效能最佳化</strong>: 新增資源管理和自動調整建議

### 文件 - Module06 結構強化
- **完整涵蓋 Agent Framework**: 從基本概念到企業部署
- <strong>正式環境部署策略</strong>: Foundry Local、Ollama 和 VLLM 的完整指南
- <strong>跨平台最佳化</strong>: 新增 ONNX Runtime，支援通用部署
- <strong>資源庫</strong>: 提供豐富參考資料，協助持續學習與實作

### 新增 - Module06 Model Context Protocol (MCP) 文件更新
- **MCP 入門內容現代化** (`Module06/03.IntroduceMCP.md`):
  - 更新為 modelcontextprotocol.io 上的最新 MCP 規格 (2025-06-18 版本)
  - 新增官方 USB-C 類比，說明標準化 AI 應用程式連線
  - 使用官方雙層設計更新架構章節 (資料層 + 傳輸層)
  - 強化核心基元文件，加入伺服器基元 (工具、資源、提示) 以及用戶端基元 (取樣、引導式輸入、記錄)

- **完整的 MCP 參考資料與資源**:
  - 新增 **MCP 入門** 連結 (https://aka.ms/mcp-for-beginners) 
  - MCP 官方文件和規格 (modelcontextprotocol.io)
  - 開發資源，包括 MCP Inspector 和參考實作
  - 技術標準 (JSON-RPC 2.0、JSON Schema、OpenAPI、Server-Sent Events)


### 新增 - Module04 Qualcomm QNN 整合
- **新章節 7：Qualcomm QNN 最佳化套件** (`Module04/05.QualcommQNN.md`):
  - 超過 400 行的完整指南，介紹 Qualcomm 統一 AI 推論架構
  - 詳細介紹異質運算 (Hexagon NPU、Adreno GPU、Kryo CPU)
  - 針對 Snapdragon 平台進行硬體感知最佳化，並智慧分配工作負載
  - 進階量化技術 (INT8、INT16、混合精度) 適用於行動裝置部署
  - 針對電池供電裝置和即時應用程式最佳化省電推論
  - 完整安裝指南，涵蓋 QNN SDK 設定和環境組態
  - 實用範例：PyTorch 轉換為 QNN、多後端最佳化、情境二進位檔產生
  - 進階使用模式：自訂後端設定、動態量化、效能分析
  - 完整的疑難排解章節和社群資源

- **強化 Module04 結構**:
  - 更新 README.md，納入 7 個循序漸進的章節 (原為 6 個)
  - 將 Qualcomm QNN 加入效能基準測試表 (速度提升 5–15 倍，記憶體減少 50–80%)
  - 提供行動 AI 部署和省電最佳化的完整學習成果

### 變更 - Module04 文件更新
- **強化 Microsoft Olive 文件** (`Module04/03.MicrosoftOlive.md`):
  - 新增完整的「Olive Recipes Repository」章節，涵蓋 100 多個預先建置的最佳化配方
  - 詳細介紹支援的模型系列 (Phi、Llama、Qwen、Gemma、Mistral、DeepSeek)
  - 提供配方自訂和社群貢獻的實用範例
  - 補充效能基準測試和整合指引

- **調整 Module04 章節順序**:
  - Apple MLX 移至第 5 節 (原為第 6 節)
  - 工作流程綜整移至第 6 節 (原為第 7 節)  
  - 將 Qualcomm QNN 列為第 7 節 (專為行動裝置/邊緣運算設計)
  - 相應更新所有檔案參照和導覽連結

### 修正 - Workshop 範例驗證
- **chat_bootstrap.py 驗證與修復**:
  - 修正損毀的匯入陳述式 (`util.util.workshop_utils` → `util.workshop_utils`)
  - 在 util 套件中建立缺少的 `__init__.py` ，以正確解析 Python 模組
  - 安裝必要的相依套件 (openai、foundry-local-sdk) 於 conda 環境中
  - 成功驗證範例可使用預設提示和自訂提示執行
  - 確認與 Foundry Local 服務及模型載入整合 (使用 CUDA 最佳化的 phi-4-mini)

### 文件 - 全面指南更新
- **全面重整 Module04 README.md**:
  - 將 Qualcomm QNN 加入主要最佳化架構，與 OpenVINO、Olive、MLX 並列
  - 更新章節學習成果，納入行動 AI 部署和省電最佳化
  - 強化效能比較表，加入 QNN 指標和行動裝置/邊緣使用案例
  - 維持從企業解決方案到平台專屬最佳化的邏輯順序

- <strong>交叉參照與導覽</strong>:
  - 更新所有內部連結和檔案參照，以符合新的章節編號
  - 強化工作流程綜整說明，納入行動裝置、桌面和雲端環境
  - 新增 Qualcomm 開發者生態系的完整資源連結

## 2025-10-08

### 新增 - Workshop 全面更新
- **全面改寫 Workshop README.md**:
  - 新增完整介紹，說明 Edge AI 的價值主張 (隱私、效能、成本)
  - 建立 6 個核心學習目標，並詳列能力指標
  - 新增學習成果表，列出交付項目和能力矩陣
  - 納入職涯技能章節，提升產業相關性
  - 新增快速入門指南，說明先決條件和三步驟設定
  - 為 Python 範例建立資源表 (8 個檔案，附執行時間)
  - 新增 Jupyter Notebook 表格 (8 個 Notebook，附難度評級)
  - 建立文件表格 (7 份重要文件，附「適用時機」指引)
  - 新增適合不同技能程度的學習路徑建議

- **Workshop 驗證和測試基礎架構**:
  - 建立 `scripts/validate_samples.py` - 完整驗證工具，檢查語法、匯入和最佳實務
  - 建立 `scripts/test_samples.py` - 所有 Python 範例的冒煙測試執行器
  - 將驗證文件新增至 `scripts/README.md`

- <strong>完整文件</strong>:
  - 建立 `SAMPLES_UPDATE_SUMMARY.md` - 超過 400 行的詳細指南，涵蓋所有改進項目
  - 建立 `UPDATE_COMPLETE.md` - 更新完成情況的執行摘要
  - 建立 `QUICK_REFERENCE.md` - Workshop 快速參考卡

### 變更 - Workshop Python 範例現代化
- **以最佳實務更新全部 8 個 Python 範例**:
  - 在所有 I/O 操作外新增 try-except 區塊，以強化錯誤處理
  - 新增型別提示和完整的文件字串
  - 實作一致的 [INFO]/[ERROR]/[RESULT] 記錄模式
  - 為選用匯入項目提供安裝提示，並加以保護
  - 改善所有範例中的使用者回饋

- **session01/chat_bootstrap.py**:
  - 強化用戶端初始化，提供完整錯誤訊息
  - 透過區塊驗證改善串流錯誤處理
  - 新增更完善的例外處理，以因應服務無法使用的情況

- **session02/rag_pipeline.py**:
  - 為 sentence-transformers 新增匯入防護和安裝提示
  - 強化嵌入和生成操作的錯誤處理
  - 使用結構化結果改善輸出格式

- **session02/rag_eval_ragas.py**:
  - 為選用匯入項目提供保護 (ragas、datasets) 並提供易於使用者理解的錯誤訊息
  - 新增評估指標的錯誤處理
  - 強化評估結果的輸出格式

- **session03/benchmark_oss_models.py**:
  - 實作平順降級 (即使模型失敗仍繼續執行)
  - 新增詳細進度回報和逐模型錯誤處理
  - 強化統計資料計算，提供完整錯誤復原能力

- **session04/model_compare.py**:
  - 新增型別提示 (Tuple 回傳型別)
  - 使用結構化 JSON 結果改善輸出格式
  - 實作逐模型錯誤處理和復原機制

- **session05/agents_orchestrator.py**:
  - 強化 Agent.act() 並新增完整的文件字串
  - 新增管線錯誤處理，並逐階段記錄
  - 改善記憶體管理和狀態追蹤

- **session06/models_router.py**:
  - 強化所有路由元件的函式文件
  - 在 route 中新增詳細記錄() 函式
  - 使用結構化結果改善測試輸出

- **session06/models_pipeline.py**:
  - 在 chat 中新增錯誤處理() 輔助函式
  - 強化管線() 加入階段記錄和進度回報
  - 改善 main() 提供完整錯誤復原能力

### 文件 - 強化 Workshop 文件
- 更新主要 README.md，新增 Workshop 章節，介紹實作導向的學習路徑
- 強化 STUDY_GUIDE.md，新增完整的 Workshop 章節，包括：
  - 學習目標和研讀重點
  - 自我評量問題
  - 附預估時間的實作練習
  - 密集和兼職學習的時間分配
  - 將 Workshop 加入進度追蹤範本
- 將時間分配指南從 20 小時更新為 30 小時 (包括 Workshop)
- 在 README 中新增 Workshop 範例說明和學習成果

### 修正
- 解決 Workshop 範例間錯誤處理模式不一致的問題
- 透過適當的防護修正選用相依套件匯入錯誤
- 修正重要函式缺少型別提示的問題
- 改善錯誤情境中使用者回饋不足的問題
- 透過完整測試基礎架構修正驗證問題

---

## 2025-09-23

### 已變更－主要模組 08 現代化
- **全面遵循 Microsoft Foundry-Local 儲存庫模式**
  - 將所有程式碼範例更新為使用新式 `FoundryLocalManager` 整合與 OpenAI SDK
  - 將已棄用的手動 `requests` 呼叫改為正確使用 SDK
  - 實作模式符合 Microsoft 官方文件與範例

- **05.AIPoweredAgents.md 現代化**:
  - 更新多代理程式協調流程，採用新式 SDK 模式
  - 強化協調器實作，加入進階功能 (回饋迴圈、效能監控)
  - 新增完善的錯誤處理與服務健康狀態檢查
  - 正確整合本機範例的參照 (`samples/05/multi_agent_orchestration.ipynb`)
  - 更新函式呼叫範例，改用新式 `tools` 參數，而非已棄用的 `functions`
  - 新增可供正式環境使用的模式，並追蹤監控與統計資料

- **06.ModelsAsTools.md 完整改寫**:
  - 以智慧模型路由器實作取代基本工具登錄
  - 新增依關鍵字為不同工作類型選擇模型的功能 (一般、推理、程式碼、創意)
  - 整合以環境為基礎的設定，彈性指派模型
  - 強化服務健康狀態監控與錯誤處理
  - 新增正式環境部署模式，監控請求與追蹤效能
  - 與本機實作保持一致，位於 `samples/06/router.py` 和 `samples/06/model_router.ipynb`

- <strong>改善文件結構</strong>:
  - 新增概覽章節，突顯現代化與 SDK 對齊情形
  - 加入表情符號並改善格式，提升可讀性
  - 在整份文件中加入本機範例檔案的正確參照
  - 納入可供正式環境使用的實作指引與最佳做法

### 新增
- 模組 08 檔案中的完整概覽章節，突顯新式 SDK 整合
- 架構亮點，展現進階功能 (多代理程式系統、智慧路由)
- 直接參照本機範例實作，方便動手體驗
- 提供正式環境部署指引，涵蓋監控與錯誤處理模式
- 具備進階功能與基準測試的互動式 Jupyter Notebook 範例

### 已修正
- 文件與實際範例實作之間的對齊落差
- 模組 08 各處使用過時的 SDK 模式
- 缺少完整本機範例程式庫的參照
- 不同章節的實作方式不一致

---

## 2025-09-18

### 新增
- 模組 08：Microsoft Foundry Local－完整開發人員工具組
  - 六個單元：設定、Azure AI Foundry 整合、開放原始碼模型、尖端示範、代理程式與模型即工具
  - 可執行範例位於 `Module08/samples/01`–`06` 附 Windows cmd 指令
    - `01` REST 快速聊天 (`chat_quickstart.py`)
    - `02` 使用 OpenAI 的 SDK 快速入門/支援 Foundry Local 和 Azure OpenAI (`sdk_quickstart.py`)
    - `03` CLI 清單與基準測試 (`list_and_bench.cmd`)
    - `04` Chainlit 示範 (`app.py`)
    - `05` 多代理程式協調流程 (`python -m samples.05.agents.coordinator`)
    - `06` 模型即工具路由器 (`router.py`)
- 在第 2 單元 SDK 範例中支援 Azure OpenAI，並透過環境變數進行設定
- `.vscode/settings.json` 指向 `Module08/.venv` 並改善 Python 分析的解析
- `.env` 搭配 `PYTHONPATH` 供 VS Code 使用的提示/Pylance 支援

### 已變更
- 預設模型更新為 `phi-4-mini` 套用至模組 08 的文件與範例；移除模組 08 中剩餘的 `phi-3.5` 提及
- 路由器 (`Module08/samples/06/router.py`) 改進項目：
  - 透過以下方式探索端點： `foundry service status` 使用 Regex 解析
  - `/v1/models` 啟動時執行健康狀態檢查
  - 可透過環境變數設定的模型登錄 (`GENERAL_MODEL`, `REASONING_MODEL`, `CODE_MODEL`, `TOOL_REGISTRY` JSON)
- 已更新需求： `Module08/requirements.txt` 現在包含 `openai` (以及 `requests`, `chainlit`)
- 釐清 Chainlit 範例指引並新增疑難排解；透過工作區設定解決匯入解析問題

### 已修正
- 已解決匯入問題：
  - 路由器不再依賴不存在的 `utils` 模組；函式已直接內嵌
  - 協調器使用相對匯入 (`from .specialists import ...`) 並透過模組路徑呼叫
  - VS Code/Pylance 設定，用於解析 `chainlit` 與套件匯入
- 修正 `STUDY_GUIDE.md` 中的輕微拼字錯誤，並新增模組 08 涵蓋範圍

### 已移除
- 刪除未使用的 `Module08/infra/obs.py` 並移除空的 `infra/` 目錄；文件中仍保留可選的可觀測性模式

### 已移動
- 將模組 08 示範整合至 `Module08/samples` 並依單元編號建立資料夾
  - 將 Chainlit 應用程式移至 `samples/04`
  - 將代理程式移至 `samples/05` 並新增 `__init__.py` 檔案以利套件解析

### 文件
- 豐富模組 08 各單元文件與所有範例 README，加入 Microsoft Learn 與可信賴廠商的參考資料
- `Module08/README.md` 已更新，加入範例總覽、路由器設定與驗證提示
- `Module07/README.md` 已根據 Learn 文件驗證 Windows Foundry Local 章節
- `STUDY_GUIDE.md` 已更新：
  - 將模組 08 加入總覽、時程表與進度追蹤器
  - 新增完整的參考資料章節 (Foundry Local、Azure AI、Olive、ONNX Runtime、OpenVINO、MLX、Llama.cpp、vLLM、Ollama、AI Toolkit、Windows ML)

---

## 歷史 (摘要)
- 已建立課程架構與各模組 (模組 01–07)
- 反覆進行內容現代化、格式標準化，並新增案例研究
- 擴充最佳化架構的涵蓋範圍 (Llama.cpp、Olive、OpenVINO、Apple MLX)

## 未發布 / 待辦事項 (提案)
- 可選的個別範例冒煙測試，用來驗證 Foundry Local 是否可用
- 檢視翻譯，確保模型參照一致 (例如 `phi-4-mini`) 適用時
- 如果團隊偏好全工作區採用嚴格設定，則新增最精簡的 pyright 設定

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->