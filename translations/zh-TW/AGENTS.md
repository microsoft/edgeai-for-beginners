# AGENTS.md

> **EdgeAI for Beginners 貢獻者開發指南**
> 
> 本文件為使用此儲存庫的開發人員、AI 代理程式與貢獻者提供完整資訊，涵蓋環境設定、開發工作流程、測試與最佳實務。
> 
> <strong>最後更新日期</strong>: 2026 年 12 月 12 日 | <strong>文件版本</strong>: 3.1

## 目錄

- [專案概覽](#project-overview)
- [儲存庫結構](#repository-structure)
- [必要條件](#prerequisites)
- [設定指令](#setup-commands)
- [開發工作流程](#development-workflow)
- [測試說明](#testing-instructions)
- [程式碼風格指南](#code-style-guidelines)
- [提取要求指南](#pull-request-guidelines)
- [翻譯系統](#translation-system)
- [Foundry Local 整合](#foundry-local-integration)
- [建置與部署](#build-and-deployment)
- [常見問題與疑難排解](#common-issues-and-troubleshooting)
- [其他資源](#additional-resources)
- [專案特定注意事項](#project-specific-notes)
- [取得協助](#getting-help)

## 專案概覽

EdgeAI for Beginners 是一個完整的教育儲存庫，旨在教授小型語言模型 (SLM)的 Edge AI 開發。課程涵蓋 EdgeAI 基礎知識、模型部署、最佳化技術，以及使用 Microsoft Foundry Local 和各種 AI 架構進行可供正式環境使用的實作。

**主要技術:**
- 一般範例使用 Python 3.8+；Foundry Local SDK 範例使用 Python 3.11+
- .NET C# (AI/ML 範例)
- JavaScript/搭配 Electron 的 Node.js (適用於桌面應用程式)
- Microsoft Foundry Local SDK
- Microsoft Windows ML 
- VSCode AI Toolkit
- OpenAI SDK
- AI 架構：LangChain、Semantic Kernel、Chainlit
- 模型最佳化：Llama.cpp、Microsoft Olive、OpenVINO、Apple MLX

**儲存庫類型:** 教育內容儲存庫，包含 8 個模組和 10 個完整的範例應用程式

**架構:** 多模組學習路徑，搭配展示 Edge AI 部署模式的實用範例

## 儲存庫結構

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

## 必要條件

### 必要工具

- **Python 3.11+** - 適用於 Foundry Local SDK 2.5.0 範例；其他範例可能有各自的需求
- **Node.js 16+** - 適用於 Electron 範例應用程式
- **Git** - 用於版本控制
- **Microsoft Foundry Local** - 用於在本機執行 AI 模型

### 建議工具

- **Visual Studio Code** - 搭配 Python、Jupyter 和 Pylance 擴充功能
- **Windows Terminal** - 提供更好的命令列使用體驗 (Windows 使用者)
- **Docker** - 用於容器化開發 (選用)

### 系統需求

- <strong>記憶體</strong>: 最低 8GB；多模型情境建議 16GB 以上
- <strong>儲存空間</strong>: 模型和相依套件需要 10GB 以上的可用空間
- <strong>作業系統</strong>: Windows 10/11、macOS 11+ 或 Linux (Ubuntu 20.04+)
- <strong>硬體</strong>: 支援 AVX2 的 CPU；GPU (CUDA、Qualcomm NPU) 為選用，但建議使用

### 知識先備條件

- 具備 Python 程式設計基礎
- 熟悉命令列介面
- 了解 AI/ML 概念 (以開發範例)
- Git 工作流程與提取要求程序

## 設定指令

### 儲存庫設定

```bash
# Clone the repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners

# No build step required - this is primarily an educational content repository
```

### Python 範例設定 (Module08 和 Workshop 範例)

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

執行範例需要 Foundry Local。請從官方儲存庫下載並安裝：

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

<strong>注意</strong>: Foundry Local 會自動為您的硬體選取最佳模型變體 (CUDA GPU、Qualcomm NPU 或 CPU).

### 正式上市狀態與 API 指引

- Microsoft 宣布 Foundry Local 已正式上市，但不要假設每個 SDK 或工具的生命週期狀態都相同。截至 2026-12-13，最新的 Python 套件 `foundry-local-sdk` 2.5.0 在 PyPI 上標示為 Alpha；較早的 1.2.4 套件也標示為 Alpha。這些範例請使用固定版本 2.5.0 套件，但在官方套件中繼資料確認 GA 版本之前，請將其 Python API 描述為 Alpha。
- Foundry Local CLI 在 Microsoft Learn 上標示為 Preview。最新的 CLI 發行版本為 `cli-preview-0.14.0`；CLI 說明應描述為 Preview，而非 GA。
- 課程中的 Azure 雲端範例使用已正式上市且與 OpenAI 相容的 Microsoft Foundry Models v1 API。請將基底 URL 設為 `<resource-endpoint>/openai/v1/`；不要加入有日期的 `api-version` 參數。課程目前不使用 `azure-ai-projects`，因此請勿將其加入為未使用的相依套件。
- 課程環境中 OpenAI Python 用戶端的最低版本為 `3.68.0`。請讓這個最低版本在 requirements 檔案和 Notebook 安裝儲存格中保持一致。

官方狀態參考資料：

- [Foundry Local 正式上市公告](https://devblogs.microsoft.com/foundry/foundry-local-ga/)
- [PyPI 上的 Foundry Local Python SDK](https://pypi.org/project/foundry-local-sdk/)
- [Foundry Local CLI 參考資料](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
- [Microsoft Foundry Models v1 API 生命週期](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [PyPI 上的 OpenAI Python SDK](https://pypi.org/project/openai/)

## 開發工作流程

### 內容開發

此儲存庫主要包含 **Markdown 教育內容**. 進行變更時：

1. 編輯適當模組目錄中的 `.md` 檔案
2. 遵循現有格式模式
3. 確保程式碼範例正確且已測試
4. 必要時更新對應的翻譯內容 (或交由自動化處理)

### 範例應用程式開發

針對 Module08 Python 範例 (範例 01-07、09-10):
```bash
cd Module08
python samples/01/chat_quickstart.py "Test message"
```

針對 Workshop Python 範例：
```bash
cd Workshop/samples/session01
python chat_bootstrap.py "Test message"
```

針對 Electron 範例 (範例 08):
```bash
cd Module08/samples/08
npm run dev  # Development with hot reload
```

### 範例應用程式測試

Python 範例沒有自動化測試，但可透過執行程式進行驗證：
```bash
# Test basic chat functionality
python samples/01/chat_quickstart.py "Hello"

# Test with specific model
set MODEL=phi-4-mini
python samples/02/openai_sdk_client.py
```

Electron 範例具備測試基礎架構：
```bash
cd Module08/samples/08
npm test           # Run unit tests
npm run test:e2e   # Run end-to-end tests
npm run lint       # Check code style
```

## 測試說明

### 內容驗證

此儲存庫使用自動化翻譯工作流程。翻譯不需要手動測試。

**內容變更的手動驗證:**
1. 預覽 `.md` 檔案，以檢查 Markdown 呈現結果
2. 確認所有連結都指向有效的目標
3. 測試文件中包含的任何程式碼片段
4. 確認圖片可正常載入

### 範例應用程式測試

**Module08/範例/08 (Electron 應用程式) 具備完整的測試:**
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

## 程式碼風格指南

### Markdown 內容

- 使用一致的標題層級 (# 作為標題， ## 作為主要區段， ### 作為子區段)
- 加入包含語言指定符的程式碼區塊： ```python, ```bash、 ```javascript
- 遵循現有表格、清單和強調格式
- 保持行文易讀 (以 ~80-100 個字元為目標，但不嚴格限制)
- 內部參照請使用相對連結

### Python 程式碼風格

- 遵循 PEP 8 慣例
- 適當時使用型別提示
- 為函式和類別加入文件字串
- 使用有意義的變數名稱
- 讓函式專注且精簡

### JavaScript/Node.js 程式碼風格

```bash
# Electron sample follows ESLint configuration
cd Module08/samples/08
npm run lint        # Check for style issues
npm run lint:fix    # Auto-fix style issues
npm run format      # Format with Prettier
```

**主要慣例:**
- 範例 08 提供 ESLint 設定
- 使用 Prettier 格式化程式碼
- 使用現代 ES6+ 語法
- 遵循程式碼庫中的現有模式

## 提取要求指南

### 貢獻工作流程

1. <strong>複製儲存庫</strong> 並從 `main`
2. <strong>建立新分支</strong> 依照程式碼風格指南進行變更
3. <strong>徹底測試</strong> 並遵循上述測試說明
4. <strong>使用清楚的訊息提交</strong> 並遵循 Conventional Commits 格式
5. <strong>推送至您的複本</strong> 並建立提取要求
6. <strong>回覆維護者</strong> 在審查期間提供的意見

### 分支命名慣例

- `feature/<module>-<description>` - 新功能或內容
- `fix/<module>-<description>` - 錯誤修正
- `docs/<description>` - 文件改善
- `refactor/<description>` - 程式碼重構

### 提交訊息格式

請遵循 [Conventional Commits](https://www.conventionalcommits.org/):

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

### 行為準則

所有貢獻者都必須遵循 [Microsoft 開放原始碼行為準則](https://opensource.microsoft.com/codeofconduct/)。貢獻前請先閱讀 [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) 。

### 提交前

**針對內容變更:**
- 預覽所有已修改的 Markdown 檔案
- 確認連結和圖片可正常運作
- 檢查錯字和文法錯誤

**針對範例程式碼變更 (Module08/範例/08):**
```bash
npm run lint
npm test
```

**針對 Python 範例變更:**
- 測試範例能否成功執行
- 確認錯誤處理正常運作
- 確認與 Foundry Local 的相容性

### 審查流程

- 教育內容變更會經過準確性與清晰度審查
- 會測試程式碼範例的功能
- 翻譯更新由 GitHub Actions 自動處理

## 翻譯系統

**重要:** 此儲存庫透過 GitHub Actions 使用自動化翻譯。

- 翻譯位於 `/translations/` 目錄 (50 多種語言)
- 透過 `co-op-translator.yml` 工作流程自動化
- <strong>請勿手動編輯翻譯檔案</strong> - 這些檔案會遭到覆寫
- 僅編輯根目錄和模組目錄中的英文來源檔案
- 翻譯會在推送至 `main` 分支時自動產生

## Foundry Local 整合

大多數 Module08 範例都需要執行中的 Microsoft Foundry Local。

### 安裝與設定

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

### SDK 使用方式 (Python)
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

大多數範例會使用以下環境變數：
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

<strong>注意</strong>: Foundry Local SDK 2.5.0 預設會在處理程序內執行推論。使用 OpenAI 相容 HTTP 的範例必須明確啟動選用的 Web 服務，並使用該服務回報的 URL。目錄別名和可用變體取決於硬體，且可能隨時間改變。Python 套件標示為 Alpha；CLI 標示為 Preview。

## 建置與部署

### 內容部署

此儲存庫主要是文件，內容不需要建置流程。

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
不需要建置流程，直接使用 Python 直譯器執行範例即可。

## 常見問題與疑難排解

> <strong>提示</strong>: 請查看 [GitHub Issues](https://github.com/microsoft/edgeai-for-beginners/issues) 以了解已知問題和解決方案。

### 嚴重問題 (阻礙執行)

#### Foundry Local 未執行
**問題:** 範例因連線錯誤而失敗

**解決方案:**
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

### 常見問題 (中度)

#### Python 虛擬環境問題
**問題:** 模組匯入錯誤

**解決方案:**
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

**解決方案:**
```bash
cd Module08/samples/08
# Clean install
npm run clean
rm -rf node_modules package-lock.json
npm install
```

### 工作流程問題 (輕微)

#### 翻譯工作流程衝突
**問題:** 翻譯提取要求與您的變更發生衝突

**解決方案:**
- 僅編輯英文來源檔案
- 讓自動化翻譯工作流程處理翻譯
- 如果發生衝突，請在翻譯合併後將 `main` 合併至您的分支

#### 模型下載失敗
**問題:** Foundry Local 無法下載模型

**解決方案:**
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
- **實作工作坊:** Workshop 教材 (6-8 小時)

### 主要模組內容
- **Module01:** EdgeAI 基礎知識和真實案例研究
- **Module02:** 小型語言模型 (SLM) 系列和架構
- **Module03:** 本機與雲端部署策略
- **Module04:** 使用多種架構進行模型最佳化 (Llama.cpp、Microsoft Olive、OpenVINO、Qualcomm QNN、Apple MLX)
- **Module05:** SLMOps－正式環境營運
- **Module06:** AI 代理程式與函式呼叫
- **Module07:** 平台專屬實作
- **Module08:** Foundry Local 工具組，包含 10 個完整範例

### 外部相依項目
- [Microsoft Foundry Local](https://github.com/microsoft/Foundry-Local) - 與 OpenAI 相容 API 的本機 AI 模型執行環境
  - [文件](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
  - [Python SDK 2.5.0](https://github.com/microsoft/Foundry-Local/blob/releases/rel-2.5.0/sdk_v2/python/README.md)
  - [JavaScript SDK](https://github.com/microsoft/Foundry-Local/tree/main/sdk/javascript)
- [Llama.cpp](https://github.com/ggml-org/llama.cpp) - 最佳化架構
- [Microsoft Olive](https://microsoft.github.io/Olive/) - 模型最佳化工具組
- [OpenVINO](https://docs.openvino.ai/) - Intel 的最佳化工具組

## 專案專屬注意事項

### Module08 範例應用程式

此存放庫包含 10 個完整的範例應用程式：

1. **01-REST 聊天快速入門** - 基本的 OpenAI SDK 整合
2. **02-OpenAI SDK 整合** - 進階 SDK 功能
3. **03-模型探索與基準測試** - 模型比較工具
4. **04-Chainlit RAG 應用程式** - 檢索增強生成
5. **05-多代理程式協調** - 基本代理程式協調
6. **06-模型即工具路由器** - 智慧模型路由
7. **07-直接 API 用戶端** - 低階 API 整合
8. **08-Windows 11 聊天應用程式** - 原生 Electron 桌面應用程式
9. **09-進階多代理程式系統** - 複雜的代理程式協調
10. **10-Foundry Tools 架構** - LangChain/Semantic Kernel 整合

### 工作坊範例應用程式

工作坊包含 6 個循序漸進的課程，並提供實作內容：

1. **課程 01** - 使用 Foundry Local 整合啟動聊天功能
2. **課程 02** - 使用 RAGAS 建立 RAG 管線並進行評估
3. **課程 03** - 開放原始碼模型的基準測試
4. **課程 04** - 模型比較與選擇
5. **課程 05** - 多代理程式協調系統
6. **課程 06** - 模型路由與管線管理

每個範例都展示 Foundry Local 在邊緣 AI 開發中的不同面向。

### 效能考量

- SLM 已針對邊緣部署進行最佳化 (2-16GB RAM)
- 本機推論可在 50-500 毫秒內回應
- 量化技術可將模型大小縮減 75%，同時保留 85% 的效能
- 透過本機模型實現即時對話功能

### 安全性與隱私權

- 所有處理作業都在本機進行，不會將資料傳送至雲端
- 適用於注重隱私的應用程式 (醫療保健、金融)
- 符合資料主權要求
- Foundry Local 完全在本機硬體上執行

## 取得協助

### 文件

- **主要 README**: [README.md](README.md) - 存放庫概覽與學習路徑
- <strong>學習指南</strong>: [STUDY_GUIDE.md](STUDY_GUIDE.md) - 學習資源與時程
- <strong>支援</strong>: [SUPPORT.md](SUPPORT.md) - 如何取得協助
- <strong>安全性</strong>: [SECURITY.md](SECURITY.md) - 回報安全性問題

### 社群支援

- **GitHub 問題**: [回報錯誤或提出功能需求](https://github.com/microsoft/edgeai-for-beginners/issues)
- **GitHub 討論區**: [提出問題並分享想法](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **Foundry Local 問題**: [Foundry Local 的技術問題](https://github.com/microsoft/Foundry-Local/issues)

### 聯絡方式

- <strong>維護者</strong>: 請參閱 [CODEOWNERS](https://github.com/microsoft/edgeai-for-beginners/blob/main/.github/CODEOWNERS)
- <strong>安全性問題</strong>: 請依照 [SECURITY.md](SECURITY.md)
- **Microsoft 支援**: 如需企業支援，請聯絡 Microsoft 客戶服務

### 其他資源

- **Microsoft Learn**: [AI 與機器學習學習路徑](https://learn.microsoft.com/training/browse/?products=ai-services)
- **Foundry Local 文件**: [官方文件](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
- <strong>社群範例</strong>: 請查看 [GitHub 討論區](https://github.com/microsoft/edgeai-for-beginners/discussions) 以取得社群貢獻內容

---

**這是一個以教學為重點的存放庫，旨在教授邊緣 AI 開發。主要的貢獻方式是改進教學內容，並新增/強化展示邊緣 AI 概念的範例應用程式.**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->