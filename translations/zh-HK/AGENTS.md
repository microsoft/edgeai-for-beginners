# AGENTS.md

> **EdgeAI for Beginners 開發者貢獻指南**
> 
> 本文為在此存放庫工作的開發者、AI 代理程式及貢獻者提供全面資訊，涵蓋環境設定、開發工作流程、測試及最佳實務。
> 
> <strong>最後更新日期</strong>: 2026 年 12 月 12 日 | <strong>文件版本</strong>: 3.1

## 目錄

- [專案概覽](#project-overview)
- [存放庫結構](#repository-structure)
- [先決條件](#prerequisites)
- [設定指令](#setup-commands)
- [開發工作流程](#development-workflow)
- [測試指引](#testing-instructions)
- [程式碼風格指引](#code-style-guidelines)
- [Pull Request 指引](#pull-request-guidelines)
- [翻譯系統](#translation-system)
- [Foundry Local 整合](#foundry-local-integration)
- [建置及部署](#build-and-deployment)
- [常見問題及疑難排解](#common-issues-and-troubleshooting)
- [其他資源](#additional-resources)
- [專案專屬備註](#project-specific-notes)
- [取得協助](#getting-help)

## 專案概覽

EdgeAI for Beginners 是一個全面的教育存放庫，透過 Small Language Models (（SLM）)教授 Edge AI 開發。課程涵蓋 EdgeAI 基礎知識、模型部署、最佳化技術，以及使用 Microsoft Foundry Local 和各種 AI 架構進行可供正式環境使用的實作。

**主要技術:**
- 一般範例使用 Python 3.8+；Foundry Local SDK 範例使用 Python 3.11+
- .NET C# (AI/ML 範例)
- JavaScript/使用 Electron 的 Node.js (桌面應用程式)
- Microsoft Foundry Local SDK
- Microsoft Windows ML 
- VSCode AI Toolkit
- OpenAI SDK
- AI 架構：LangChain、Semantic Kernel、Chainlit
- 模型最佳化：Llama.cpp、Microsoft Olive、OpenVINO、Apple MLX

**存放庫類型:** 教育內容存放庫，包含 8 個模組及 10 個全面的範例應用程式

**架構:** 多模組學習路徑，透過實用範例展示 Edge AI 部署模式

## 存放庫結構

```
edgeai-for-beginners/
├── introduction.md          # Course introduction and overview
├── Module01-07/            # Core educational modules (Markdown)
├── Module08/               # Foundry Local toolkit with 10 samples
│   ├── samples/01-06/     # Foundation samples (Python)
│   ├── samples/07/        # API client (Python)
│   ├── samples/08/        # Windows 11 chat app (Electron)
│   └── samples/09-10/     # Advanced multi-agent systems (Python)
├── Workshop/               # Hands-on workshop materials
│   ├── samples/           # Workshop Python samples with utilities
│   │   ├── session01/     # Chat bootstrap samples
│   │   ├── session02-06/  # Progressive workshop sessions
│   │   └── util/          # Workshop utility modules
│   ├── notebooks/         # Jupyter notebook tutorials
│   └── scripts/           # Validation and testing tools
├── translations/          # Multi-language translations (50+ languages)
├── translated_images/     # Localized images
└── imgs/                  # Course images and assets
```

## 先決條件

### 必要工具

- **Python 3.11+** - 適用於 Foundry Local SDK 2.5.0 範例；其他範例可能有各自的需求
- **Node.js 16+** - 適用於 Electron 範例應用程式
- **Git** - 用於版本控制
- **Microsoft Foundry Local** - 用於在本機執行 AI 模型

### 建議使用的工具

- **Visual Studio Code** - 配合 Python、Jupyter 及 Pylance 擴充功能使用
- **Windows Terminal** - 提供更佳的命令列使用體驗 (Windows 使用者)
- **Docker** - 用於容器化開發 (（可選）)

### 系統需求

- **RAM**: 最低 8GB；多模型情境建議使用 16GB 或以上
- <strong>儲存空間</strong>: 模型及相依項目需要 10GB 或以上的可用空間
- <strong>作業系統</strong>: Windows 10/11、macOS 11+ 或 Linux (Ubuntu 20.04+)
- <strong>硬件</strong>: 支援 AVX2 的 CPU；GPU (CUDA、Qualcomm NPU) （可選，但建議使用）

### 知識先決條件

- 具備 Python 程式設計基礎知識
- 熟悉命令列介面
- 了解 AI/ML 概念 (以便開發範例)
- Git 工作流程及 pull request 程序

## 設定指令

### 存放庫設定

```bash
# Clone the repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners

# No build step required - this is primarily an educational content repository
```

### Python 範例設定 (Module08 及 Workshop 範例)

```bash
# Create and activate virtual environment
python -m venv .venv
# On Windows
.venv\Scripts\activate
# On macOS/Linux
source .venv/bin/activate

# Install Foundry Local SDK and dependencies
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"

# Install additional dependencies for Module08 samples
cd Module08
pip install -r requirements.txt

# Install Workshop dependencies
cd ../Workshop
pip install -r requirements.txt
```

### Node.js 範例設定 (範例 08 - Windows 聊天應用程式)

```bash
cd Module08/samples/08
npm install

# Start in development mode
npm run dev

# Build for production
npm run build

# Create installer
npm run dist
```

### Foundry Local 設定

執行範例需要 Foundry Local。請從官方存放庫下載並安裝：

**安裝:**
- **Windows**: `winget install Microsoft.FoundryLocal`
- **macOS**: `brew tap microsoft/foundrylocal && brew install foundrylocal`
- <strong>手動</strong>: 從以下位置下載 [發行版本頁面](https://github.com/microsoft/Foundry-Local/releases)

**快速入門:**
```bash
# Run a small model in the current Foundry Local catalog
foundry run qwen3-0.6b

# List available models
foundry model list

# Check service status
foundry server status
```

<strong>注意</strong>: Foundry Local 會自動為你的硬件選擇最佳模型變體 (CUDA GPU、Qualcomm NPU 或 CPU).

### 正式發佈狀態及 API 指引

- Microsoft 宣佈 Foundry Local 已正式發佈，但不要假設每個 SDK 或工具都處於相同的生命週期階段。截至 2026-12-13，最新的 Python 套件 `foundry-local-sdk` 2.5.0 在 PyPI 上仍被分類為 Alpha；較早的 1.2.4 套件亦被分類為 Alpha。這些範例使用固定版本 2.5.0 套件，但在官方套件中繼資料標明 GA 版本之前，請將其 Python API 描述為 Alpha。
- Foundry Local CLI 在 Microsoft Learn 上標示為 Preview。最新的 CLI 版本為 `cli-preview-0.14.0`；請將 CLI 指示描述為 Preview，而非 GA。
- 課程中的 Azure 雲端範例使用已正式推出、與 OpenAI 相容的 Microsoft Foundry Models v1 API。請將基礎 URL 設為 `<resource-endpoint>/openai/v1/`；不要加入有日期的 `api-version` 參數。課程目前不會使用 `azure-ai-projects`，因此不要將它加入為未使用的相依項目。
- 課程環境中 Python OpenAI 用戶端的最低版本為 `3.68.0`。請確保 requirements 檔案及 notebook 安裝儲存格中的最低版本一致。

官方狀態參考資料：

- [Foundry Local 正式推出公告](https://devblogs.microsoft.com/foundry/foundry-local-ga/)
- [PyPI 上的 Foundry Local Python SDK](https://pypi.org/project/foundry-local-sdk/)
- [Foundry Local CLI 參考資料](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
- [Microsoft Foundry Models v1 API 生命週期](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [PyPI 上的 OpenAI Python SDK](https://pypi.org/project/openai/)

## 開發工作流程

### 內容開發

此存放庫主要包含 **Markdown 教育內容**. 進行變更時：

1. 編輯適當模組目錄中的 `.md` 檔案
2. 遵循現有的格式模式
3. 確保程式碼範例準確並經過測試
4. 如有需要，更新相應的翻譯內容 (或交由自動化處理)

### 範例應用程式開發

對於 Module08 Python 範例 (範例 01-07、09-10):
```bash
cd Module08
python samples/01/chat_quickstart.py "Test message"
```

對於 Workshop Python 範例：
```bash
cd Workshop/samples/session01
python chat_bootstrap.py "Test message"
```

對於 Electron 範例 (範例 08):
```bash
cd Module08/samples/08
npm run dev  # Development with hot reload
```

### 範例應用程式測試

Python 範例沒有自動化測試，但可透過執行範例進行驗證：
```bash
# Test basic chat functionality
python samples/01/chat_quickstart.py "Hello"

# Test with specific model
set MODEL=phi-4-mini
python samples/02/openai_sdk_client.py
```

Electron 範例設有測試基礎架構：
```bash
cd Module08/samples/08
npm test           # Run unit tests
npm run test:e2e   # Run end-to-end tests
npm run lint       # Check code style
```

## 測試指引

### 內容驗證

此存放庫使用自動化翻譯工作流程。翻譯無需手動測試。

**內容變更的手動驗證:**
1. 預覽以下檔案，檢查 Markdown 呈現效果： `.md` 檔案
2. 確認所有連結都指向有效的目標
3. 測試文件中的所有程式碼片段
4. 檢查圖片是否正確載入

### 範例應用程式測試

**Module08/範例/08 (Electron 應用程式) 設有全面的測試:**
```bash
cd Module08/samples/08

# Run all tests
npm test

# Run unit tests only
npm test -- --testPathPattern=unit

# Run integration tests
npm run test:integration

# Run E2E tests
npm run test:e2e

# Check test coverage
npm test -- --coverage
```

**Python 範例應手動測試:**
```bash
# Module08 samples
python samples/01/chat_quickstart.py "Test prompt"
python samples/04/chainlit_rag.py
python samples/09/multi_agent_system.py

# Workshop samples
cd Workshop/samples/session01
python chat_bootstrap.py "Test prompt"

# Use Workshop validation tools
cd Workshop/scripts
python validate_samples.py  # Validate syntax and imports
python test_samples.py      # Run smoke tests
```

## 程式碼風格指引

### Markdown 內容

- 使用一致的標題層級 (# 用於標題、 ## 用於主要章節、 ### 用於子章節)
- 加入指定語言的程式碼區塊： ```python, ```bash、 ```javascript
- 表格、清單及強調格式遵循現有格式
- 確保行文易讀 (目標為 ~80-100 個字元，但不作硬性規定)
- 內部參考使用相對連結

### Python 程式碼風格

- 遵循 PEP 8 慣例
- 適當時使用型別提示
- 為函式及類別加入 docstring
- 使用有意義的變數名稱
- 讓函式維持精簡並專注於單一用途

### JavaScript/Node.js 程式碼風格

```bash
# Electron sample follows ESLint configuration
cd Module08/samples/08
npm run lint        # Check for style issues
npm run lint:fix    # Auto-fix style issues
npm run format      # Format with Prettier
```

**主要慣例:**
- 範例 08 中提供 ESLint 設定
- 使用 Prettier 格式化程式碼
- 使用現代 ES6+ 語法
- 遵循程式碼庫中的現有模式

## Pull Request 指引

### 貢獻工作流程

1. **Fork 此存放庫** 並從 `main`
2. <strong>建立新分支</strong> 按照程式碼風格指引進行變更
3. <strong>徹底測試</strong> 並遵循上述測試指引
4. <strong>以清晰的訊息提交</strong> 並遵循 Conventional Commits 格式
5. **推送至你的 fork** 並建立 pull request
6. <strong>回應</strong> 維護者在審查期間提出的意見

### 分支命名慣例

- `feature/<module>-<description>` - 新功能或內容
- `fix/<module>-<description>` - 錯誤修正
- `docs/<description>` - 文件改進
- `refactor/<description>` - 程式碼重構

### 提交訊息格式

遵循 [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(<scope>): <description>

[optional body]

[optional footer]
```

**範例:**
```
feat(Module08): add intent-based routing notebook
docs(AGENTS): update Foundry Local setup instructions
fix(samples/08): resolve Electron build issue
```

### 標題格式
```
[ModuleXX] Brief description of change
```
或
```
[Module08/samples/XX] Description for sample changes
```

### 行為守則

所有貢獻者必須遵守 [Microsoft 開源行為守則](https://opensource.microsoft.com/codeofconduct/)。請在貢獻前 [CODE_OF_CONDUCT閱讀 .md](CODE_OF_CONDUCT.md) 。

### 提交前

**內容變更:**
- 預覽所有已修改的 Markdown 檔案
- 確認連結及圖片正常運作
- 檢查錯字及文法錯誤

**範例程式碼變更 (Module08/範例/08):**
```bash
npm run lint
npm test
```

**Python 範例變更:**
- 測試範例能否成功執行
- 確認錯誤處理正常運作
- 檢查與 Foundry Local 的相容性

### 審查流程

- 教育內容變更會接受準確性及清晰度審查
- 程式碼範例會進行功能測試
- 翻譯更新由 GitHub Actions 自動處理

## 翻譯系統

**重要:** 此存放庫透過 GitHub Actions 自動翻譯。

- 翻譯位於 `/translations/` 目錄 (50 多種語言)
- 透過 `co-op-translator.yml` 工作流程自動處理
- <strong>請勿手動編輯翻譯檔案</strong> - 這些檔案會被覆寫
- 只編輯根目錄及模組目錄中的英文來源檔案
- 翻譯會在推送至 `main` 分支時自動產生

## Foundry Local 整合

大部分 Module08 範例都需要 Foundry Local 正在執行。

### 安裝及設定

**安裝 Foundry Local:**
```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**安裝 Python SDK:**
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### 啟動 Foundry Local
```bash
# Start the runtime and run a small model from the current catalog
foundry run qwen3-0.6b

# Check service status
foundry server status

# List available models
foundry model list
```

### SDK 用法 (Python)
```python
from foundry_local_sdk import (
    ChatSession,
    Configuration,
    FoundryLocalManager,
    MessageItem,
    Request,
    TextItem,
)

FoundryLocalManager.initialize(Configuration(app_name="EdgeAIForBeginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen3-0.6b")
if model is None:
    raise RuntimeError("The qwen3-0.6b alias is not available in this catalog.")
model.download()
model.load()

with ChatSession(model) as session:
    with Request().add_item(MessageItem.user("Hello!")) as request:
        with session.process_request(request) as response:
            for item in response:
                if isinstance(item, TextItem):
                    print(item.text)

model.unload()
manager.close()
```

### 驗證 Foundry Local
```bash
# Service status and endpoint
foundry server status

# List loaded models (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models

# Note: Port is displayed when running 'foundry server status'
```

### 範例的環境變數

大部分範例都會使用以下環境變數：
```bash
# Foundry Local configuration
# Model alias used by the local samples
set MODEL=qwen3-0.6b
# The in-process SDK does not require an API key. HTTP samples may use a
# placeholder key when they explicitly start the optional local web service.
set API_KEY=none

# Optional HTTP endpoint (only for samples using the web service).
# Replace PORT with the port reported by the running service.
set BASE_URL=http://localhost:PORT

# Microsoft Foundry project clients use this endpoint with Microsoft Entra ID.
set FOUNDRY_PROJECT_ENDPOINT=https://your-resource.services.ai.azure.com/api/projects/your-project

# OpenAI-compatible Microsoft Foundry endpoints accept a key or bearer token.
set AZURE_INFERENCE_CREDENTIAL=your-key-or-token
```

<strong>注意</strong>: Foundry Local SDK 2.5.0 預設會在程序內執行推論。使用 OpenAI 相容 HTTP 的範例必須明確啟動可選的 Web 服務，並使用該服務回報的 URL。目錄別名及可用變體會因硬件而異，亦可能隨時間變更。Python 套件被分類為 Alpha；CLI 則為 Preview。

## 建置及部署

### 內容部署

此存放庫主要是文件，因此內容無需建置程序。

### 範例應用程式建置

**Electron 應用程式 (Module08/範例/08):**
```bash
cd Module08/samples/08

# Development build
npm run dev

# Production build
npm run build

# Create Windows installer
npm run dist

# Create portable executable
npm run pack
```

**Python 範例:**
無需建置程序，可直接使用 Python 解譯器執行範例。

## 常見問題及疑難排解

> <strong>提示</strong>: 查看 [GitHub 問題](https://github.com/microsoft/edgeai-for-beginners/issues) 以了解已知問題及解決方法。

### 嚴重問題 (阻塞性)

#### Foundry Local 未有執行
**問題:** 範例因連線錯誤而無法執行

**解決方法:**
```bash
# Check if service is running
foundry server status

# Start service with a model
foundry run qwen3-0.6b

# Or explicitly start service
foundry server start

# List loaded models
foundry model list

# Verify via REST API (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models
```

### 常見問題 (中等)

#### Python 虛擬環境問題
**問題:** 模組匯入錯誤

**解決方法:**
```bash
# Ensure virtual environment is activated
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

#### Electron 建置問題
**問題:** npm install 或建置失敗

**解決方法:**
```bash
cd Module08/samples/08
# Clean install
npm run clean
rm -rf node_modules package-lock.json
npm install
```

### 工作流程問題 (輕微)

#### 翻譯工作流程衝突
**問題:** 翻譯 PR 與你的變更發生衝突

**解決方法:**
- 只編輯英文來源檔案
- 讓自動化翻譯工作流程處理翻譯
- 如發生衝突，請在翻譯合併後將 `main` 合併至你的分支

#### 模型下載失敗
**問題:** Foundry Local 無法下載模型

**解決方法:**
```bash
# Check internet connectivity
# Clear model cache and retry
foundry cache remove <model-alias>
foundry run <model-alias>

# Check available disk space (models can be 2-16GB)
# Verify firewall settings allow downloads
```

## 其他資源

### 學習路徑
- **初學者路徑:** 模組 01-02 (7-9 小時)
- **中級路徑:** 模組 03-04 (9-11 小時)
- **進階路徑:** 模組 05-07 (12-15 小時)
- **專家路徑:** 模組 08 (8-10 小時)
- **實作工作坊:** 工作坊教材 (6-8 小時)

### 主要模組內容
- **Module01:** EdgeAI 基礎知識及真實案例研究
- **Module02:** Small Language Model (（SLM）) 系列及架構
- **Module03:** 本機及雲端部署策略
- **Module04:** 使用多種框架進行模型最佳化 (Llama.cpp、Microsoft Olive、OpenVINO、Qualcomm QNN、Apple MLX)
- **Module05:** SLMOps - 生產環境營運
- **Module06:** AI 代理及函式呼叫
- **Module07:** 平台專屬實作
- **Module08:** Foundry Local 工具組，包含 10 個全面的範例

### 外部相依項目
- [Microsoft Foundry Local](https://github.com/microsoft/Foundry-Local) - 與 OpenAI 相容 API 的本機 AI 模型執行階段
  - [文件](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
  - [Python SDK 2.5.0](https://github.com/microsoft/Foundry-Local/blob/releases/rel-2.5.0/sdk_v2/python/README.md)
  - [JavaScript SDK](https://github.com/microsoft/Foundry-Local/tree/main/sdk/javascript)
- [Llama.cpp](https://github.com/ggml-org/llama.cpp) - 最佳化框架
- [Microsoft Olive](https://microsoft.github.io/Olive/) - 模型最佳化工具組
- [OpenVINO](https://docs.openvino.ai/) - Intel 的最佳化工具組

## 專案專屬備註

### Module08 範例應用程式

此存放庫包含 10 個全面的範例應用程式：

1. **01-REST Chat Quickstart** - 基本 OpenAI SDK 整合
2. **02-OpenAI SDK Integration** - 進階 SDK 功能
3. **03-Model Discovery & Benchmarking** - 模型比較工具
4. **04-Chainlit RAG Application** - 檢索增強生成
5. **05-Multi-Agent Orchestration** - 基本代理協調
6. **06-Models-as-Tools Router** - 智能模型路由
7. **07-Direct API Client** - 低階 API 整合
8. **08-Windows 11 Chat App** - 原生 Electron 桌面應用程式
9. **09-Advanced Multi-Agent System** - 複雜的代理協調
10. **10-Foundry Tools Framework** - LangChain/Semantic Kernel 整合

### 工作坊範例應用程式

工作坊包含 6 個循序漸進的環節，並提供實際實作：

1. **環節 01** - 使用 Foundry Local 整合來啟動聊天功能
2. **環節 02** - 使用 RAGAS 建立 RAG 管線及進行評估
3. **環節 03** - 為開放原始碼模型進行基準測試
4. **環節 04** - 模型比較及選擇
5. **環節 05** - 多代理協調系統
6. **環節 06** - 模型路由及管線管理

每個範例都展示 Foundry Local 邊緣 AI 開發的不同方面。

### 效能考量

- SLM 經過最佳化，適合邊緣部署 (2-16GB RAM)
- 本機推論的回應時間為 50-500 毫秒
- 量化技術可將大小縮減 75%，同時保留 85% 的效能
- 透過本機模型實現即時對話功能

### 安全性及私隱

- 所有處理程序均在本機進行，不會將資料傳送至雲端
- 適用於對私隱敏感的應用程式 (醫療保健、金融)
- 符合資料主權要求
- Foundry Local 完全在本機硬件上執行

## 取得協助

### 文件

- **主要 README**: [README.md](README.md) - 存放庫概覽及學習路徑
- <strong>學習指南</strong>: [STUDY_GUIDE.md](STUDY_GUIDE.md) - 學習資源及時間表
- <strong>支援</strong>: [SUPPORT.md](SUPPORT.md) - 如何取得協助
- <strong>安全性</strong>: [SECURITY.md](SECURITY.md) - 回報安全性問題

### 社群支援

- **GitHub Issues**: [回報錯誤或提出功能要求](https://github.com/microsoft/edgeai-for-beginners/issues)
- **GitHub Discussions**: [提出問題及分享想法](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **Foundry Local Issues**: [Foundry Local 的技術問題](https://github.com/microsoft/Foundry-Local/issues)

### 聯絡方式

- <strong>維護者</strong>: 請參閱 [CODEOWNERS](https://github.com/microsoft/edgeai-for-beginners/blob/main/.github/CODEOWNERS)
- <strong>安全性問題</strong>: 請依照以下文件所述的負責任披露流程 [SECURITY.md](SECURITY.md)
- **Microsoft 支援**: 如需企業支援，請聯絡 Microsoft 客戶服務

### 其他資源

- **Microsoft Learn**: [AI 及機器學習學習路徑](https://learn.microsoft.com/training/browse/?products=ai-services)
- **Foundry Local 文件**: [官方文件](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
- <strong>社群範例</strong>: 請查看 [GitHub Discussions](https://github.com/microsoft/edgeai-for-beginners/discussions) 以了解社群貢獻

---

**這是一個以教授 Edge AI 開發為重點的教育存放庫。主要的貢獻方式是改進教育內容，以及新增/展示 Edge AI 概念的範例應用程式.**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->