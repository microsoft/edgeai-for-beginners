# 模組 08：Microsoft Foundry Local 實戰 - 完整開發者工具套件

## 概覽

[Microsoft Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) 代表邊緣 AI 開發的下一代技術，為開發者提供強大的工具，讓他們可以在本機建置、部署及擴展 AI 應用程式，同時與 Azure AI Foundry 無縫整合。本模組全面涵蓋 Foundry Local，內容由安裝到進階代理程式開發。

**主要技術:**
- Microsoft Foundry Local CLI 和 SDK
- Azure AI Foundry 整合
- 裝置端模型推論
- 本機模型快取和最佳化
- 以代理程式為基礎的架構

## 學習目標

完成本模組後，你將能夠：

- **精通 Foundry Local**: 為 Windows 11 開發安裝、設定及最佳化
- <strong>部署多種模型</strong>: 使用 CLI 命令在本機執行 phi、qwen、deepseek 和 GPT 模型
- <strong>建置正式環境解決方案</strong>: 透過進階提示工程和資料整合建立 AI 應用程式
- <strong>運用開源生態系統</strong>: 整合 Hugging Face 模型和社群貢獻
- **開發 AI 代理程式**: 建置具備 grounding 和協調功能的智能代理程式
- <strong>實作企業模式</strong>: 建立可擴展的模組化 AI 解決方案，以部署至正式環境

## 課程架構

### [1：開始使用 Foundry Local](./01.FoundryLocalSetup.md)
<strong>重點</strong>: 安裝、CLI 設定、模型部署和硬件最佳化

<strong>主要主題</strong>: 完整安裝 • CLI 命令 • 模型快取 • 硬件加速 • 多模型部署

<strong>範例</strong>: [REST 聊天快速入門](./samples/01/README.md) • [OpenAI SDK 整合](./samples/02/README.md) • [模型探索及基準測試](./samples/03/README.md)

<strong>時間</strong>: 2-3 小時 | <strong>程度</strong>: 初級

---

### [2：使用 Azure AI Foundry 建置 AI 解決方案](./02.AzureAIFoundryIntegration.md)
<strong>重點</strong>: 進階提示工程、資料整合和雲端連線

<strong>主要主題</strong>: 提示工程 • 資料整合 • Azure 工作流程 • 效能最佳化 • 監控

<strong>範例</strong>: [Chainlit RAG 應用程式](./samples/04/README.md)

<strong>時間</strong>: 2-3 小時 | <strong>程度</strong>: 中級

---

### [3：Foundry Local 開源模型](./03.OpenSourceModels.md)
<strong>重點</strong>: Hugging Face 整合、自備模型策略和社群模型

<strong>主要主題</strong>: Hugging Face 整合 • 自備模型 • Model Mondays 精選 • 社群貢獻 • 模型選擇

<strong>範例</strong>: [多代理程式協調](./samples/05/README.md)

<strong>時間</strong>: 2-3 小時 | <strong>程度</strong>: 中級

---

### [4：探索尖端模型](./04.CuttingEdgeModels.md)
<strong>重點</strong>: LLM 與 SLM、EdgeAI 實作和進階示範

<strong>主要主題</strong>: 模型比較 • 邊緣與雲端推論 • Phi + ONNX Runtime • Chainlit RAG 應用程式 • WebGPU 最佳化

<strong>範例</strong>: [模型作為工具路由器](./samples/06/README.md)

<strong>時間</strong>: 3-4 小時 | <strong>程度</strong>: 進階

---

### [5：快速建置 AI 驅動的代理程式](./05.AIPoweredAgents.md)
<strong>重點</strong>: 代理程式架構、系統提示、grounding 和協調

<strong>主要主題</strong>: 代理程式設計模式 • 系統提示工程 • Grounding 技巧 • 多代理程式系統 • 正式環境部署

<strong>範例</strong>: [多代理程式協調](./samples/05/README.md) • [進階多代理程式系統](./samples/09/README.md)

<strong>時間</strong>: 3-4 小時 | <strong>程度</strong>: 進階

---

### [6：Foundry Local - 模型作為工具](./06.ModelsAsTools.md)
<strong>重點</strong>: 模組化 AI 解決方案、企業級擴展和正式環境模式

<strong>主要主題</strong>: 模型作為工具 • 裝置端部署 • SDK/API 整合 • 企業架構 • 擴展策略

<strong>範例</strong>: [模型作為工具路由器](./samples/06/README.md) • [Foundry Tools Framework](./samples/10/README.md)

<strong>時間</strong>: 3-4 小時 | <strong>程度</strong>: 專家

---

### [7：直接 API 整合模式](./samples/07/README.md)
<strong>重點</strong>: 不依賴 SDK，純粹透過 REST API 整合，以實現最大控制權

<strong>主要主題</strong>: HTTP 用戶端實作 • 自訂驗證 • 模型健康狀態監控 • 串流回應 • 正式環境錯誤處理

<strong>範例</strong>: [直接 API 用戶端](./samples/07/README.md)

<strong>時間</strong>: 2-3 小時 | <strong>程度</strong>: 中級

---

### [8：Windows 11 原生聊天應用程式](./samples/08/README.md)
<strong>重點</strong>: 建置與 Foundry Local 整合的新式原生聊天應用程式

<strong>主要主題</strong>: Electron 開發 • Fluent Design System • Windows 原生整合 • 即時串流 • 聊天介面設計

<strong>範例</strong>: [Windows 11 聊天應用程式](./samples/08/README.md)

<strong>時間</strong>: 3-4 小時 | <strong>程度</strong>: 進階

---

### [9：進階多代理程式協調](./samples/09/README.md)
<strong>重點</strong>: 精密的代理程式協作、專門任務委派和協作式 AI 工作流程

<strong>主要主題</strong>: 智能代理程式協作 • 函式呼叫模式 • 跨代理程式通訊 • 工作流程協調 • 品質保證機制

<strong>範例</strong>: [進階多代理程式系統](./samples/09/README.md)

<strong>時間</strong>: 4-5 小時 | <strong>程度</strong>: 專家

---

### [10：Foundry Local 作為工具架構](./samples/10/README.md)
<strong>重點</strong>: 以工具為先的架構，用於將 Foundry Local 整合至現有應用程式和架構

<strong>主要主題</strong>: LangChain 整合 • Semantic Kernel 函式 • REST API 架構 • CLI 工具 • Jupyter 整合 • 正式環境部署模式

<strong>範例</strong>: [Foundry Tools Framework](./samples/10/README.md)

<strong>時間</strong>: 4-5 小時 | <strong>程度</strong>: 專家

## 先決條件

Foundry Local 預設會指派動態連接埠。使用 v2
SDK 的 Python 範例會啟動選用的 HTTP 服務，並從 `manager.urls`讀取其 URL；外部
用戶端可能需要使用 `foundry server status`.

### 系統需求
- <strong>作業系統</strong>: Windows 11 (22H2 或更新版本)
- <strong>記憶體</strong>: 16GB RAM (較大型模型建議使用 32GB)
- <strong>儲存空間</strong>: 50GB 可用空間，用於模型快取
- <strong>硬件</strong>: 建議使用支援 NPU 的裝置 (Copilot+ PC)，GPU 為選用
- <strong>網絡</strong>: 首次下載模型需要高速互聯網

### 開發環境
- Visual Studio Code（附 AI Toolkit 擴充功能）
- Python 3.11–3.13 和 pip (與共用的 Module08 requirements 相容)
- 用於版本控制的 Git
- PowerShell 或命令提示字元
- Azure CLI (雲端整合時選用)

### 知識先決條件
- 對 AI 有基本認識/ML 概念
- 熟悉命令列
- Python 程式設計基礎
- REST API 概念
- 對提示和模型推論有基本認識

## 模組時間表

<strong>各節估算總時數</strong>: 將全部十節的估算時間相加後為 28-38 小時。多個課節會重用相同範例，因此此總和並不代表完成每個獨特範例一次所需的時間。

| 課節 | 重點範疇 | 範例 | 時間 | 複雜程度 |
|---------|------------|---------|------|------------|
|  1 | 設定及基礎知識 | 01, 02, 03 | 2-3 小時 | 初級 |
|  2 | AI 解決方案 | 04 | 2-3 小時 | 中級 |
|  3 | 開源 | 05 | 2-3 小時 | 中級 |
|  4 | 進階模型 | 06 | 3-4 小時 | 進階 |
|  5 | AI 代理程式 | 05, 09 | 3-4 小時 | 進階 |
|  6 | 企業工具 | 06, 10 | 3-4 小時 | 專家 |
|  7 | 直接 API 整合 | 07 | 2-3 小時 | 中級 |
|  8 | Windows 11 聊天應用程式 | 08 | 3-4 小時 | 進階 |
|  9 | 進階多代理程式 | 09 | 4-5 小時 | 專家 |
| 10 | 工具架構 | 10 | 4-5 小時 | 專家 |

## 重要資源

**官方文件:**
- [Microsoft Foundry Local GitHub](https://github.com/microsoft/Foundry-Local) - 原始碼和官方範例
- [Azure AI Foundry 文件](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/) - 完整設定和使用指南
- [Model Mondays 系列](https://aka.ms/model-mondays) - 每週模型精選和教學

**社群及支援:**
- [Foundry Local 討論區](https://github.com/microsoft/Foundry-Local/discussions) - 社群問答和功能要求
- [Microsoft AI 開發者社群](https://techcommunity.microsoft.com/category/artificialintelligence) - 最新消息和最佳實務

## 學習成果

完成本模組後，你將具備以下能力：

### 技術精通
- <strong>部署及管理</strong>: 在開發和正式環境中安裝 Foundry Local
- <strong>整合模型</strong>: 無縫使用來自 Microsoft、Hugging Face 和社群來源的各類模型系列
- <strong>建置應用程式</strong>: 建立具備進階功能和最佳化的正式環境就緒 AI 應用程式
- <strong>開發代理程式</strong>: 實作具備 grounding、推理和工具整合功能的精密 AI 代理程式

### 策略理解
- <strong>架構決策</strong>: 在本機部署與雲端部署之間作出明智選擇
- <strong>效能最佳化</strong>: 針對不同硬件配置最佳化推論效能
- <strong>企業級擴展</strong>: 設計可由本機原型擴展至企業部署的應用程式
- <strong>私隱及安全性</strong>: 透過本機推論實作保障私隱的 AI 解決方案

### 創新能力
- <strong>快速原型製作</strong>: 快速建置及測試涵蓋全部 10 種範例模式的 AI 應用程式概念
- <strong>社群整合</strong>: 運用開源模型並為生態系統作出貢獻
- <strong>進階模式</strong>: 實作包括 RAG、代理程式和工具整合在內的尖端 AI 模式
- <strong>架構精通</strong>: 以專家級方式整合 LangChain、Semantic Kernel、Chainlit 和 Electron
- <strong>正式環境部署</strong>: 將可擴展的 AI 解決方案由本機原型部署至企業系統
- <strong>為未來做好準備的開發</strong>: 建置可支援新興 AI 技術和模式的應用程式

## 開始使用

1. <strong>環境設定</strong>: 確保使用 Windows 11 和建議硬件 (請參閱先決條件)
2. **安裝 Foundry Local**: 依照課節 1 完成安裝和設定
3. **執行範例 01**: 從基本 REST API 整合開始，以確認設定正確
4. <strong>逐步完成範例</strong>: 完成範例 01-10，全面掌握相關知識

## 成功指標

追蹤你完成全部 10 個全面範例的進度：

### 基礎級別 (範例 01-03)
- [ ] 成功安裝及設定 Foundry Local
- [ ] 完成 REST API 整合 (範例 01)
- [ ] 實作 OpenAI SDK 相容性 (範例 02)
- [ ] 執行模型探索和基準測試 (範例 03)

### 應用程式級別 (範例 04-06)
- [ ] 部署及執行至少 4 種不同的模型系列
- [ ] 建置可運作的 RAG 聊天應用程式 (範例 04)
- [ ] 建立多代理程式協調系統 (範例 05)
- [ ] 實作智能模型路由 (範例 06)

### 進階整合級別 (範例 07-10)
- [ ] 建置正式環境就緒的 API 用戶端 (範例 07)
- [ ] 開發 Windows 11 原生聊天應用程式 (範例 08)
- [ ] 實作進階多代理程式系統 (範例 09)
- [ ] 建立全面的工具架構 (範例 10)

### 精通指標
- [ ] 成功執行全部 10 個範例，且沒有錯誤
- [ ] 至少為 3 個範例自訂特定用途
- [ ] 在類似正式環境中部署 2 個或以上的範例
- [ ] 為範例程式碼提供改進或擴充功能
- [ ] 將 Foundry Local 模式整合至個人/及專業項目

## 快速入門指南 - 全部 10 個範例

### 環境設定 (所有範例均須設定)

```powershell
# 1. Clone and navigate to Module08
cd Module08

# 2. Create Python virtual environment
py -m venv .venv
.\.venv\Scripts\activate

# 3. Install base dependencies
pip install -r requirements.txt

# 4. Install Foundry Local (if not already installed)
winget install Microsoft.FoundryLocal

# 5. Verify Foundry Local and its catalog
foundry --version
foundry model ls
```

### 核心基礎範例 (01-06)

**範例 01：REST 聊天快速入門**
```powershell
# The SDK downloads/loads its catalog model and starts the optional HTTP service.
python samples/01/chat_quickstart.py
```

**範例 02：OpenAI SDK 整合**
```powershell
# Run SDK demo
python samples/02/sdk_quickstart.py
```

**範例 03：模型探索及基準測試**
```powershell
# Run comprehensive model testing
samples/03/list_and_bench.cmd

# Or run individual components
foundry model ls
foundry run qwen2.5-0.5b
python Workshop/samples/session03/benchmark_oss_models.py
```

**範例 04：Chainlit RAG 應用程式**
```powershell
# Start RAG chat application
chainlit run samples/04/app.py -w
# Opens browser at http://localhost:<port>
```

**範例 05：多代理程式協調**
```powershell
# Run agent coordinator demo
python -m samples.05.agents.coordinator

# Run specific agent examples
python samples/05/examples/specialists_demo.py
```

**範例 06：模型作為工具路由器**
```powershell
# Optional catalog alias overrides
set GENERAL_MODEL=qwen3-0.6b
set CODE_MODEL=qwen2.5-0.5b

# Run intelligent router
python samples/06/router.py "Analyze this Python code for performance issues"
```

### 進階整合範例 (07-10)

**範例 07：直接 API 用戶端**
```powershell
# Navigate to sample directory
cd samples/07

# Install additional dependencies
pip install -r requirements.txt

# Run basic API examples
python examples/basic_usage.py

# Try streaming responses
python examples/streaming.py

# Test production patterns
python examples/production.py
```

**範例 08：Windows 11 聊天應用程式**
```powershell
# Navigate to sample directory
cd samples/08

# Install Node.js dependencies
npm install

# Start Electron application
npm start

# Or build for production
npm run build
```

**範例 09：進階多代理程式系統**
```powershell
# Navigate to sample directory
cd samples/09

# Install agent system dependencies
pip install -r requirements.txt

# Run basic coordination example
python examples/basic_coordination.py

# Try complex workflow
python examples/complex_workflow.py

# Interactive agent demo
python examples/interactive_demo.py
```

**範例 10：Foundry Tools Framework**
```powershell
# Navigate to sample directory
cd samples/10

# Install framework dependencies
pip install -r requirements.txt

# Run basic tools demo
python examples/basic_tools.py

# Start REST API server
python examples/rest_api_server.py
# API available at http://localhost:8080

# Try CLI application
python examples/cli_application.py --help

# Launch Jupyter notebook
jupyter notebook examples/jupyter_notebook.ipynb

# Test LangChain integration
python examples/langchain_demo.py
```

### 常見問題疑難排解

**Foundry Local 連線錯誤**
```powershell
# Check service status
foundry model ls

# Restart if needed
foundry restart

# Verify endpoint accessibility
curl http://localhost:<port>/v1/models
```

<strong>模型載入問題</strong>
```powershell
# Inspect catalog aliases with `foundry model ls`; Python SDK samples download
# and load their selected models through their catalog model handles.
```

<strong>相依性問題</strong>
```powershell
# Upgrade pip and reinstall
python -m pip install --upgrade pip
pip install -r requirements.txt --force-reinstall

# For Node.js samples
npm cache clean --force
npm install
```

## 摘要

本模組代表邊緣 AI 開發的尖端成果，結合 Microsoft 企業級工具與開源生態系統的靈活性和創新能力。透過掌握全部 10 個全面的 Foundry Local 範例，你將躋身 AI 應用程式開發的最前沿。

**完整學習路徑:**
- <strong>基礎</strong> (範例 01–03)：API 整合及模型管理
- <strong>應用程式</strong> (範例 04–06)：RAG、代理程式及智能路由 
- <strong>進階</strong> (範例 07–10)：生產環境框架及企業整合

如需整合 Azure OpenAI (工作階段 2)，請參閱各個範例的 README 檔案，了解所需的環境變數及 API 版本設定。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->