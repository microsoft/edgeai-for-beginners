# 變更記錄

此處記錄 EdgeAI for Beginners 的所有重要變更。本專案採用按日期記錄的方式，以及 Keep a Changelog 格式 (新增、變更、修正、移除、文件、移動).

## 2026-12-13

### 變更
- 將 Azure 雲端範例由有日期的 `2024-08-01-preview` 端點遷移至正式推出的 Microsoft Foundry Models v1 API，網址為 `/openai/v1/`.
- 將課程需求及安裝範例中的 Python OpenAI SDK 最低版本更新至 3.68.0。
- 記錄 Foundry Local 已是正式推出的產品，但目前的 Python SDK 套件在 PyPI 上仍為 Alpha 版，而其 CLI 仍為 Preview 版；由於尚未確認有正式推出的 Python SDK 版本，課程仍保留最新 Python 套件的版本鎖定。
- 將 Workshop 依賴項版本更新至支援課程 Python 3.11 最低版本的最新發行版：datasets 5.2.0、NumPy 2.4.6、pandas 3.1.2、scikit-learn 1.9.1 及 Rich 15.0.0。NumPy 2.5 和 scikit-learn 1.10 需要 Python 3.12。
- 更新 Module08 `requests` 版本鎖定至 2.34.2。
- 將 Workshop Session 2 的 RAGAS 範例和筆記本從已棄用的 `ragas.metrics` 執行個體及 `evaluate()` 呼叫遷移至 `ragas.metrics.collections` 搭配 `llm_factory`.
- 更新 Module08 範例 10 中的 LangChain 和 Semantic Kernel 範例，以使用 LangChain 1.x `create_agent` 以及 Semantic Kernel 的 `async_client` 和 keyword `kernel.invoke` 引數，並提高相應的最低需求版本。

### 移除
- 從 Module08 範例 09 和 10 中移除已棄用的 `asyncio` PyPI backport； `asyncio` 已隨 Python 提供。
- 從 Module08 範例 10 中移除未使用的 `langchain-community` 依賴項。

## 2026-12-12

### 變更
- 更新 Foundry Local CLI 範例，以使用目前的 `foundry run`, `foundry server`，以及模型/快取指令。
- 說明 Foundry Local 會指派動態連接埠，範例應使用 `foundry server status`.
- 移除缺乏依據的整體課程時長及 Phi Silica 效能聲稱。
- 更新 Gemma 和 Qwen 指引，明確區分可用的模型權重與授權條款，並參考目前的模型卡。

### 修正
- 修正 Workshop 驗證指令碼的匯入項目比對，以及一處 Python 語法錯誤。
- 更新 Workshop smoke runner，以模組方式執行範例，並使用目前的 Foundry Local 狀態指令。
- 修正 Markdown CLI linter，使其允許支援的 `foundry model info`, `download`，以及 `unload` 指令；還原其英文範例並新增回歸測試。
- 將 Module08 聊天範例中的 Chainlit 依賴項更新至目前已修補的版本。

## 2025-10-30

### 新增 - Module06 AI Agent 全面強化
- **Microsoft Agent Framework 整合** (`Module06/01.IntroduceAgent.md`):
  - 完整介紹 Microsoft Agent Framework，助您開發可供正式環境使用的 Agent
  - 與 Foundry Local 的詳細整合模式，支援邊緣部署
  - 使用專門 SLM 模型的多 Agent 協調範例
  - 具備資源管理和監控功能的企業部署模式
  - 邊緣 Agent 系統的安全性及合規功能
  - 真實世界的實作範例 (零售、醫療保健、客戶服務)

- **正式環境 SLM Agent 部署策略**:
  - **Foundry Local**: 完整的企業級邊緣 AI 執行階段文件，涵蓋安裝、設定及正式環境模式
  - **Ollama**: 強化社群導向的部署方式，提供全面的監控和模型管理
  - **VLLM**: 高效能推論引擎，具備進階最佳化技術和企業功能
  - 三個平台的正式環境部署檢查清單和比較表

- **邊緣最佳化 SLM 框架強化**:
  - **ONNX Runtime**: 新增完整專節，介紹跨平台 SLM Agent 部署
  - 適用於 Windows、Linux、macOS、iOS 及 Android 的通用部署模式
  - 硬件加速選項 (CPU、GPU、NPU) 並具備自動偵測功能
  - 適用於正式環境的功能和 Agent 專屬最佳化
  - 整合 Microsoft Agent Framework 的完整實作範例

- <strong>參考資料及延伸閱讀</strong>:
  - 包含 100 多個權威來源的完整資源庫
  - 有關 AI Agent 和小型語言模型的核心研究論文
  - 所有主要框架和工具的官方文件
  - 業界報告、市場分析及技術基準測試
  - 教育資源、會議及社群論壇
  - 標準、規格及合規框架

### 變更 - Module06 內容現代化
- <strong>強化學習目標</strong>: 新增 Microsoft Agent Framework 精通內容及邊緣部署能力
- <strong>着重正式環境應用</strong>: 由概念性指引轉為可直接實作的指引，並加入正式環境範例
- <strong>程式碼範例</strong>: 更新所有範例，以採用現代 SDK 模式和最佳實務
- <strong>架構模式</strong>: 新增階層式 Agent 架構及邊緣至雲端協調
- <strong>效能最佳化</strong>: 加入資源管理和自動擴縮建議，進一步強化內容

### 文件 - 強化 Module06 結構
- **全面涵蓋 Agent Framework**: 由基本概念至企業部署
- <strong>正式環境部署策略</strong>: Foundry Local、Ollama 和 VLLM 的完整指南
- <strong>跨平台最佳化</strong>: 新增 ONNX Runtime，支援通用部署
- <strong>資源庫</strong>: 提供豐富參考資料，供持續學習和實作

### 新增 - Module06 Model Context Protocol (MCP) 文件更新
- **MCP 入門內容現代化** (`Module06/03.IntroduceMCP.md`):
  - 根據 modelcontextprotocol.io 的最新 MCP 規格更新 (2025-06-18 版本)
  - 新增官方 USB-C 類比，說明標準化 AI 應用程式連接
  - 根據官方雙層設計更新架構章節 (資料層 + 傳輸層)
  - 透過加入伺服器原語，完善核心原語文件 (工具、資源、提示) 以及客戶端原語 (取樣、引導提供、記錄)

- **全面的 MCP 參考資料及資源**:
  - 新增 **MCP 入門** 連結 (https://aka.ms/mcp-for-beginners) 
  - MCP 官方文件及規格 (modelcontextprotocol.io)
  - 開發資源，包括 MCP Inspector 和參考實作
  - 技術標準 (JSON-RPC 2.0、JSON Schema、OpenAPI、Server-Sent Events)


### 新增 - Module04 Qualcomm QNN 整合
- **全新第 7 節：Qualcomm QNN 最佳化套件** (`Module04/05.QualcommQNN.md`):
  - 超過 400 行的完整指南，介紹 Qualcomm 的統一 AI 推論框架
  - 詳細介紹異質運算 (Hexagon NPU、Adreno GPU、Kryo CPU)
  - 為 Snapdragon 平台提供硬件感知最佳化，並具備智慧工作負載分配功能
  - 進階量化技術 (INT8、INT16、混合精度) 用於流動裝置部署
  - 為電池供電裝置及即時應用程式提供節能推論最佳化
  - 完整安裝指南，涵蓋 QNN SDK 設定及環境組態
  - 實用範例：PyTorch 轉換至 QNN、多後端最佳化、內容二進制檔案生成
  - 進階使用模式：自訂後端組態、動態量化、效能剖析
  - 全面的疑難排解章節及社群資源

- **強化 Module04 結構**:
  - 更新 README.md，加入 7 個循序漸進的章節 (原為 6 個)
  - 在效能基準測試表中新增 Qualcomm QNN (速度提升 5 至 15 倍，記憶體用量減少 50% 至 80%)
  - 為流動 AI 部署及功耗最佳化提供全面的學習成果

### 變更 - Module04 文件更新
- **強化 Microsoft Olive 文件** (`Module04/03.MicrosoftOlive.md`):
  - 新增完整的「Olive Recipes Repository」章節，涵蓋 100 多個預先建置的最佳化配方
  - 詳細介紹支援的模型系列 (Phi、Llama、Qwen、Gemma、Mistral、DeepSeek)
  - 加入配方自訂及社群貢獻的實用範例
  - 加入效能基準測試及整合指引，進一步完善內容

- **重新排列 Module04 章節**:
  - 將 Apple MLX 移至第 5 節 (原為第 6 節)
  - 將 Workflow Synthesis 移至第 6 節 (原為第 7 節)  
  - 將 Qualcomm QNN 列為第 7 節 (專為流動裝置/邊緣運算而設)
  - 相應更新所有檔案參照及導覽連結

### 修正 - Workshop 範例驗證
- **chat_bootstrap.py 驗證及修復**:
  - 修正損毀的匯入陳述式 (`util.util.workshop_utils` → `util.workshop_utils`)
  - 建立缺少的 `__init__.py` ，以便在 util 套件中正確解析 Python 模組
  - 安裝所需依賴項 (openai、foundry-local-sdk) 於 conda 環境中
  - 成功驗證範例可使用預設及自訂提示執行
  - 確認與 Foundry Local 服務及模型載入功能整合 (採用 CUDA 最佳化的 phi-4-mini)

### 文件 - 全面更新指南
- **全面重整 Module04 README.md**:
  - 將 Qualcomm QNN 列為主要最佳化框架，與 OpenVINO、Olive、MLX 並列
  - 更新章節學習成果，納入流動 AI 部署及功耗最佳化
  - 以 QNN 數據及流動裝置用途強化效能比較表/邊緣應用案例
  - 維持由企業方案至平台專屬最佳化的清晰遞進

- <strong>交叉參照及導覽</strong>:
  - 為配合新的章節編號，更新所有內部連結及檔案參照
  - 擴充工作流程綜合說明，納入流動裝置、桌面及雲端環境
  - 新增 Qualcomm 開發者生態系統的完整資源連結

## 2025-10-08

### 新增 - Workshop 全面更新
- **全面改寫 Workshop README.md**:
  - 新增完整引言，說明 Edge AI 的價值主張 (私隱、效能、成本)
  - 制定 6 項核心學習目標，並詳列各項能力
  - 新增學習成果表，列出交付成果及能力矩陣
  - 加入職涯準備技能章節，提升業界相關性
  - 新增快速入門指南，列明先決條件及三步設定流程
  - 為 Python 範例建立資源表 (8 個檔案及執行時間)
  - 新增 Jupyter 筆記本表 (8 個筆記本及難度評級)
  - 建立文件表 (7 份主要文件及「適用時機」指引)
  - 新增適合不同技能程度的學習路徑建議

- **Workshop 驗證及測試基礎架構**:
  - 建立 `scripts/validate_samples.py` - 全面驗證工具，用於檢查語法、匯入項目及最佳實務
  - 建立 `scripts/test_samples.py` - 所有 Python 範例的 smoke test runner
  - 將驗證文件新增至 `scripts/README.md`

- <strong>全面的文件</strong>:
  - 建立 `SAMPLES_UPDATE_SUMMARY.md` - 超過 400 行的詳細指南，涵蓋所有改進
  - 建立 `UPDATE_COMPLETE.md` - 更新完成情況的執行摘要
  - 建立 `QUICK_REFERENCE.md` - Workshop 快速參考卡

### 變更 - Workshop Python 範例現代化
- **更新全部 8 個 Python 範例，以採用最佳實務**:
  - 在所有 I/O 操作中加入 try-except 區塊，強化錯誤處理
  - 新增類型提示及完整的文件字串
  - 實施一致的 [INFO]/[ERROR]/[RESULT] 記錄模式
  - 為可選匯入項目加入安裝提示及保護措施
  - 改善所有範例的使用者回饋

- **session01/chat_bootstrap.py**:
  - 完善用戶端初始化，提供完整的錯誤訊息
  - 透過區塊驗證改善串流錯誤處理
  - 新增更完善的例外處理，以應對服務無法使用的情況

- **session02/rag_pipeline.py**:
  - 為 sentence-transformers 加入匯入保護及安裝提示
  - 完善嵌入及生成操作的錯誤處理
  - 以結構化結果改善輸出格式

- **session02/rag_eval_ragas.py**:
  - 為可選匯入項目加入保護措施 (ragas、datasets) 並提供易於理解的錯誤訊息
  - 新增評估指標的錯誤處理
  - 完善評估結果的輸出格式

- **session03/benchmark_oss_models.py**:
  - 實施平穩降級機制 (即使模型失敗，仍會繼續執行)
  - 新增詳細進度報告及逐個模型的錯誤處理
  - 完善統計計算，提供全面的錯誤復原機制

- **session04/model_compare.py**:
  - 新增類型提示 (Tuple 傳回類型)
  - 以結構化 JSON 結果改善輸出格式
  - 實施逐個模型的錯誤處理及復原機制

- **session05/agents_orchestrator.py**:
  - 完善 Agent.act() 並加入完整的文件字串
  - 新增管線錯誤處理，並逐階段記錄日誌
  - 改善記憶體管理及狀態追蹤

- **session06/models_router.py**:
  - 完善所有路由元件的函式文件
  - 在 route() 函式中新增詳細記錄
  - 以結構化結果改善測試輸出

- **session06/models_pipeline.py**:
  - 為 chat() 輔助函式新增錯誤處理
  - 完善管線() 加入階段記錄及進度報告
  - 改善 main() 並加入全面的錯誤復原機制

### 文件 - 強化 Workshop 文件
- 更新主 README.md，加入 Workshop 章節，突顯實作學習路徑
- 完善 STUDY_GUIDE.md，加入完整的 Workshop 章節，包括：
  - 學習目標及研習重點
  - 自我評估問題
  - 附有預計時間的實作練習
  - 集中學習及兼讀學習的時間分配
  - 將 Workshop 加入進度追蹤範本
- 將時間分配指南由 20 小時更新至 30 小時 (包括 Workshop)
- 在 README 中新增 Workshop 範例說明及學習成果

### 修正
- 解決 Workshop 範例中不一致的錯誤處理模式
- 透過適當的保護措施修正可選依賴項的匯入錯誤
- 修正重要函式中缺少的類型提示
- 改善錯誤情況下不足的使用者回饋
- 透過全面的測試基礎架構修正驗證問題

---

## 2025-09-23

### 重大變更－Module 08 現代化
- **全面遵循 Microsoft Foundry-Local 儲存庫模式**
  - 更新所有程式碼範例，改用現代化的 `FoundryLocalManager` 並整合 OpenAI SDK
  - 將已棄用的手動 `requests` 呼叫替換為正確的 SDK 用法
  - 使實作模式符合 Microsoft 官方文件和範例

- **05.AIPoweredAgents.md 現代化**:
  - 更新多代理協調功能，採用現代 SDK 模式
  - 強化協調器實作，加入進階功能 (意見回饋循環、效能監控)
  - 加入全面的錯誤處理和服務健康狀態檢查
  - 加入指向本機範例的適當參考 (`samples/05/multi_agent_orchestration.ipynb`)
  - 更新函式呼叫範例，改用現代化的 `tools` 參數，取代已棄用的 `functions`
  - 加入可供正式環境使用的模式，並追蹤監控和統計資料

- **06.ModelsAsTools.md 全面重寫**:
  - 以智慧模型路由器實作取代基本工具登錄
  - 加入按關鍵字為不同工作類型選擇模型的功能 (一般、推理、程式碼、創作)
  - 整合以環境為基礎的配置，靈活指派模型
  - 加入全面的服務健康狀態監控和錯誤處理
  - 加入正式環境部署模式，監控要求和追蹤效能
  - 使其符合本機實作，位於 `samples/06/router.py` 和 `samples/06/model_router.ipynb`

- <strong>文件結構改進</strong>:
  - 加入概覽章節，突顯現代化和 SDK 對齊情況
  - 加入表情符號並改善格式，提升易讀性
  - 在整份文件中加入本機範例檔案的適當參考
  - 加入可供正式環境使用的實作指引和最佳做法

### 新增
- Module 08 檔案中的全面概覽章節，突顯現代 SDK 整合
- 架構重點，展示進階功能 (多代理系統、智慧路由)
- 直接參考本機範例實作，方便親自操作
- 提供正式環境部署指引，包括監控和錯誤處理模式
- 互動式 Jupyter 筆記本範例，包含進階功能和基準測試

### 已修正
- 文件與實際範例實作之間的對齊差異
- Module 08 中各處過時的 SDK 用法模式
- 缺少對全面本機範例程式庫的參考
- 不同章節的實作方式不一致

---

## 2025-09-18

### 新增
- Module 08：Microsoft Foundry Local－完整開發人員工具組
  - 六個課程：設定、Azure AI Foundry 整合、開源模型、前沿示範、代理和模型作為工具
  - 可執行的範例位於 `Module08/samples/01`–`06` 並附有 Windows cmd 指示
    - `01` REST 快速聊天 (`chat_quickstart.py`)
    - `02` 使用 OpenAI 的 SDK 快速入門/支援 Foundry Local 和 Azure OpenAI (`sdk_quickstart.py`)
    - `03` CLI 清單和基準測試 (`list_and_bench.cmd`)
    - `04` Chainlit 示範 (`app.py`)
    - `05` 多代理協調 (`python -m samples.05.agents.coordinator`)
    - `06` 模型作為工具路由器 (`router.py`)
- 在第 2 課的 SDK 範例中加入 Azure OpenAI 支援，並透過環境變數進行配置
- `.vscode/settings.json` 以指向 `Module08/.venv` 並改善 Python 分析的解析
- `.env` 並附有 `PYTHONPATH` 提示，供 VS Code/Pylance 辨識

### 變更
- 預設模型更新為 `phi-4-mini` 適用於 Module 08 文件和範例；移除 Module 08 中剩餘的 `phi-3.5` 提及
- 路由器 (`Module08/samples/06/router.py`) 改進：
  - 透過以下方式探索端點： `foundry service status` 使用 regex 剖析
  - `/v1/models` 啟動時進行健康狀態檢查
  - 可透過環境變數配置的模型登錄 (`GENERAL_MODEL`, `REASONING_MODEL`, `CODE_MODEL`, `TOOL_REGISTRY` JSON)
- 更新需求： `Module08/requirements.txt` 現在包括 `openai` (以及 `requests`, `chainlit`)
- 釐清 Chainlit 範例指引並加入疑難排解；透過工作區設定解析匯入

### 已修正
- 解決匯入問題：
  - 路由器不再依賴不存在的 `utils` 模組；相關函式已內嵌
  - 協調器使用相對匯入 (`from .specialists import ...`) 並透過模組路徑呼叫
  - VS Code/Pylance 配置，用以解析 `chainlit` 和套件匯入
- 更正 `STUDY_GUIDE.md` 中的小型錯字，並加入 Module 08 涵蓋內容

### 已移除
- 刪除未使用的 `Module08/infra/obs.py` 並移除空的 `infra/` 目錄；文件中仍將可觀測性模式保留為選用內容

### 已移動
- 將 Module 08 示範整合至 `Module08/samples` 並按課程序號建立資料夾
  - 將 Chainlit 應用程式移至 `samples/04`
  - 將代理移至 `samples/05` 並新增 `__init__.py` 檔案，以解析套件

### 文件
- 豐富 Module 08 各課程文件及所有範例 README，加入 Microsoft Learn 和可信賴供應商的參考資料
- `Module08/README.md` 已更新，加入範例概覽、路由器配置和驗證提示
- `Module07/README.md` 已根據 Learn 文件驗證 Windows Foundry Local 章節
- `STUDY_GUIDE.md` 已更新：
  - 在概覽、課程安排和進度追蹤表中加入 Module 08
  - 加入全面的參考資料章節 (Foundry Local、Azure AI、Olive、ONNX Runtime、OpenVINO、MLX、Llama.cpp、vLLM、Ollama、AI Toolkit、Windows ML)

---

## 歷史 (摘要)
- 已建立課程架構和模組 (Modules 01–07)
- 反覆更新內容、統一格式，並加入案例研究
- 擴充最佳化框架的涵蓋範圍 (Llama.cpp、Olive、OpenVINO、Apple MLX)

## 尚未發佈 / 待辦清單 (提案)
- 可選的個別範例冒煙測試，以驗證 Foundry Local 是否可用
- 檢視翻譯，確保模型參考一致 (例如 `phi-4-mini`) 在適當情況下
- 如團隊偏好在整個工作區採用嚴格設定，請加入最精簡的 pyright 配置

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->