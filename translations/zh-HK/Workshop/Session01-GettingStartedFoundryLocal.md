# 第 1 節：開始使用 Foundry Local

## 摘要

了解如何使用 Microsoft Foundry Local 安裝、設定及執行你的首個 AI 模型。這個實作工作坊會逐步介紹本機推論，從安裝開始，到使用 Phi-4、Qwen 和 DeepSeek 等模型建立你的首個聊天應用程式。

**發布狀態:** Foundry Local 是正式推出（GA）的產品，但目前的 Python SDK
套件在 PyPI 上被列為 Alpha，而 CLI 則處於預覽版。本工作坊
的範例會使用目前的 SDK 套件；使用這些介面於正式環境前，請先查看 [套件狀態](https://pypi.org/project/foundry-local-sdk/)
和 [CLI 生命週期](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
。

## 學習目標

完成本節後，你將能夠：

- <strong>安裝及設定</strong>: 正確設定 Foundry Local 並確認安裝成功
- **掌握 CLI 操作**: 使用 Foundry Local CLI 管理及部署模型
- <strong>執行你的首個模型</strong>: 成功部署並與本機 AI 模型互動
- <strong>建立聊天應用程式</strong>: 使用 Foundry Local Python SDK 建立基本聊天應用程式
- **了解本機 AI**: 掌握本機推論和模型管理的基礎知識

## 先決條件

### 系統需求

- **Windows**: Windows 11 (22H2 或更新版本) 或 **macOS**: macOS 11 或更新版本 (支援有限)
- **RAM**: 最少 8GB，建議 16GB 或以上
- <strong>儲存空間</strong>: 至少 10GB 可用空間供模型使用
- **Python**: 已安裝 3.11 或更新版本
- <strong>管理員存取權限</strong>: 安裝時需要管理員權限

### 開發環境

- Visual Studio Code 及 Python 擴充功能 (建議使用)
- 命令列存取權限 (Windows 使用 PowerShell，macOS 使用 Terminal)
- 用於複製存放庫的 Git (選用)

## 工作坊流程 (30 分鐘)

### 步驟 1：安裝 Foundry Local (5 分鐘)

#### Windows 安裝

使用 Windows 套件管理員安裝 Foundry Local：

```powershell
# Install via winget (recommended)
winget install Microsoft.FoundryLocal
```

替代方法：直接從 [Microsoft Learn](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)

#### 下載 (macOS 支援有限)

> [!NOTE]
> macOS 支援目前處於預覽階段。請查看官方文件以了解最新供應情況。

如有提供，請使用 Homebrew 安裝：

```bash
# If Homebrew formula is available
brew update
brew install foundry-local

# Or manual download (check official docs for latest)
curl -L -o foundry-local.tar.gz "https://download.microsoft.com/foundry-local/latest/macos/foundry-local.tar.gz"
tar -xzf foundry-local.tar.gz
sudo ./install.sh
```

**macOS 使用者的替代方法:**
- 使用 Windows 11 虛擬機器 (Parallels/UTM) 並按照 Windows 的步驟操作
- 如有提供，可透過容器執行並進行設定 `FOUNDRY_LOCAL_ENDPOINT`

### 步驟 2：確認安裝 (3 分鐘)

安裝後，重新啟動終端機並確認 Foundry Local 正常運作：

```powershell
# Check if Foundry Local is installed correctly
foundry --version

# View available commands
foundry --help
```

預期輸出應會顯示版本資訊及可用命令。

### 步驟 3：設定 Python 環境 (5 分鐘)

為本工作坊建立專用的 Python 環境：

**Windows:**
```powershell
# Create virtual environment
py -m venv .venv

# Activate environment
.\.venv\Scripts\Activate.ps1

# Upgrade pip and install dependencies
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

**macOS/Linux:**
```bash
# Create virtual environment
python3 -m venv .venv

# Activate environment
source .venv/bin/activate

# Upgrade pip and install dependencies
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### 步驟 4：執行你的首個模型 (7 分鐘)

現在讓我們在本機執行首個 AI 模型!

#### 從 Phi-4 Mini 開始 (建議的首個模型)

```powershell
# Download and start qwen3-0.6b (small CPU model)
foundry run qwen3-0.6b

# Test the model with a simple prompt
foundry complete qwen3-0.6b "Hello, introduce yourself in one sentence"
```

> [!TIP]
> 此命令會在首次執行時 (下載模型) 並自動啟動 Foundry Local 服務。

#### 查看目前正在執行的項目

```powershell
# List available models (shows downloaded models)
foundry model list

# Check service status
foundry server status

# See what models are cached locally
foundry cache list
```

#### 試用不同模型

phi-4-mini 正常運作後，試試其他模型：

```powershell
# Larger model with better capabilities
foundry complete gpt-oss-20b "Explain edge AI in simple terms"

# Fast, efficient model
foundry complete qwen2.5-0.5b "What are the benefits of local AI inference?"
```

### 步驟 5：建立你的首個聊天應用程式 (10 分鐘)

現在讓我們建立一個 Python 應用程式，使用剛才啟動的模型。

#### 建立聊天指令碼

建立一個名為 `my_first_chat.py` (的新檔案，或使用提供的範例):

```python
#!/usr/bin/env python3
"""
My First Foundry Local Chat Application
Using the Foundry Local SDK 2.5.0 Python API
"""

import os
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

def main():
    # Get model alias from environment or use default
    alias = os.getenv("FOUNDRY_LOCAL_ALIAS", "qwen3-0.6b")

    try:
        # Configure and initialize the SDK singleton with its optional web service.
        config = Configuration(
            app_name="edgeai-for-beginners-workshop",
            web=Configuration.WebService(urls="http://127.0.0.1:0"),
        )
        FoundryLocalManager.initialize(config)
        manager = FoundryLocalManager.instance

        # Resolve, download, and load the requested catalog model.
        model = manager.catalog.get_model(alias)
        if model is None:
            raise ValueError(f"Model {alias!r} was not found in the catalog")
        model.download()
        model.load()
        model_id = model.id

        # Start the optional service before reading its bound endpoint.
        manager.start_web_service()
        endpoint = f"{manager.urls[0].rstrip('/')}/v1"
        client = OpenAI(base_url=endpoint, api_key="none")

        print("🤖 Welcome to your first local AI chat!")
        print(f"🤖 Using model: {alias} -> {model_id}")
        print(f"🌐 Endpoint: {endpoint}")
        print("�💡 Type 'quit' to exit\n")

    except Exception as e:
        print(f"❌ Failed to initialize Foundry Local: {e}")
        print("💡 Make sure Foundry Local is installed: foundry --version")
        return

    while True:
        # Get user input
        user_message = input("You: ").strip()

        if user_message.lower() in ['quit', 'exit', 'bye']:
            print("👋 Goodbye!")
            break

        if not user_message:
            continue

        try:
            # Send message to local AI model
            response = client.chat.completions.create(
                model=model_id,
                messages=[
                    {"role": "system", "content": "You are a helpful AI assistant running locally."},
                    {"role": "user", "content": user_message}
                ],
                max_tokens=200,
                temperature=0.7
            )

            # Display the response
            ai_response = response.choices[0].message.content
            print(f"🤖 AI: {ai_response}\n")

        except Exception as e:
            print(f"❌ Error: {e}")
            print("💡 Check service status: foundry server status\n")

if __name__ == "__main__":
    main()
```

> [!TIP]
> <strong>相關範例</strong>: 如要了解更進階的用法，請參閱：
>
> - **Python 範例**: `Workshop/samples/session01/chat_bootstrap.py` - 包含串流回應及錯誤處理
> - **Jupyter Notebook**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - 附有詳細說明的互動版本

#### 測試你的聊天應用程式

```powershell
# The SDK initializes Foundry Local and loads the catalog model.
# Just run your chat application
python my_first_chat.py
```

替代方法：直接使用提供的範例

```powershell
# Try the complete sample with streaming support
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
```

或瀏覽互動式 Notebook
在 VS Code 中開啟工作坊/notebooks/session01_chat_bootstrap.ipynb

試試以下對話範例：

- 「甚麼是 Microsoft Foundry Local？」
- 「列出在本機執行 AI 模型的 3 個好處」
- 「幫我了解邊緣 AI」

## 你已完成的項目

恭喜! 你已成功：

1. ✅ **安裝 Foundry Local** 並確認其運作正常
2. ✅ **啟動你的首個 AI 模型** (qwen3-0.6b) 並在本機執行
3. ✅ <strong>測試不同模型</strong> 透過命令列操作
4. ✅ <strong>建立聊天應用程式</strong> 並連接至你的本機 AI
5. ✅ **體驗本機 AI 推論** 不依賴雲端服務

## 了解背後的運作方式

### 本機 AI 推論

- 你的 AI 模型完全在電腦上執行
- 不會有任何資料傳送至雲端
- 使用 CPU 在本機產生回應/GPU
- 保障私隱及安全

### 模型管理

- `foundry run` 會下載並啟動模型
- **Foundry Local SDK 2.5.0** 會初始化管理員、可選用的 Web 服務及目錄模型
- 模型會快取至本機，以供日後使用
- 可以下載多個模型，但通常一次只會執行一個
- 服務會自動管理模型生命週期

### SDK 與 CLI 的使用方式

- **CLI 使用方式**: 使用 `foundry run <model>`
- **SDK 使用方式**: 初始化 `FoundryLocalManager` 並透過 `Configuration`下載/並載入目錄模型
- <strong>建議</strong>: 應用程式使用 SDK，測試及探索則使用 CLI

## 常用命令參考

### 基本 CLI 命令

```powershell
# Installation & Setup
foundry --version              # Check installation
foundry --help                 # View all commands

# Model Management
foundry model list             # List available models
foundry run <model>      # Download and start a model
foundry complete <model> "text"  # One-shot prompt
foundry cache list             # Show downloaded models

# Service Management
foundry server status         # Check if service is running
foundry server start          # Start the service manually
foundry server stop           # Stop the service
```

### 模型建議

- **qwen3-0.6b**: 適合入門、支援 CPU 的小型模型
- **phi-4-mini**: 較大型的通用模型
- **qwen2.5-0.5b**: 推論速度最快，記憶體用量極低
- **gpt-oss-20b**: 回應品質較高，但需要更多資源
- **qwen2.5-coder-0.5b**: 專為程式設計和程式碼任務而優化

## 疑難排解

### 「找不到 Foundry 命令」

**解決方法:**

```powershell
# Restart your terminal after installation
# Or manually add to PATH (Windows)
$env:PATH += ";C:\Program Files\Microsoft\FoundryLocal"
```

### 「模型載入失敗」

**解決方法:**

```powershell
# Check available system memory
foundry server status

# Try a smaller model first
foundry run qwen3-0.6b

# Check disk space for model downloads
# Models are stored in: %USERPROFILE%\.foundry\models (Windows)
```

### 「localhost 連線被拒」

**解決方法:**

```powershell
# Check if service is running
foundry server status

# Start service if needed
foundry server start

# Use the URL and port shown by `foundry server status`.
```

## 後續步驟

### 接下來立即進行的事項

1. <strong>試用</strong> 不同模型和提示
2. <strong>修改</strong> 你的聊天應用程式，試用不同模型
3. <strong>建立</strong> 自己的提示並測試回應
4. <strong>探索</strong> 第 2 節：建立 RAG 應用程式

### 進階學習路徑

1. **第 2 節**: 使用 RAG 建立 AI 解決方案 (檢索增強生成)
2. **第 3 節**: 比較不同的開放原始碼模型
3. **第 4 節**: 使用尖端模型
4. **第 5 節**: 建立多代理 AI 系統

## 環境變數 (選用)

如要進行更進階的操作，可以設定以下環境變數：

| 變數 | 用途 | 範例 |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | 要使用的預設模型 | `qwen3-0.6b` |
| `FOUNDRY_LOCAL_ENDPOINT` | 覆寫端點 URL | `http://localhost:<port>/v1` |

在專案目錄中建立 `.env` 檔案：
```
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
```

將 `<port>` 替換為 `foundry server status`.

## 其他資源

### 文件

- [Foundry Local Python SDK 參考](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/reference/reference-sdk?pivots=programming-language-python)
- [Foundry Local 安裝指南](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)
- [模型目錄](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/models)

### 範例程式碼

- **Session01 Python 範例**: `Workshop/samples/session01/chat_bootstrap.py` - 完整的串流聊天應用程式
- **Session01 Notebook**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - 互動式教學
- [Module08 Sample 01](../Module08/samples/01/README.md) - REST 聊天快速入門
- [Module08 Sample 02](../Module08/samples/02/README.md) - OpenAI SDK 整合
- [Module08 Sample 03](../Module08/samples/03/README.md) - 模型探索及基準測試

### 社群

- [Foundry Local GitHub 討論區](https://github.com/microsoft/Foundry-Local/discussions)
- [Azure AI 社群](https://techcommunity.microsoft.com/category/artificialintelligence)

---

<strong>工作坊時間</strong>: 30 分鐘實作 + 15 分鐘問答
<strong>難度級別</strong>: 初級
<strong>先決條件</strong>: Windows 11/macOS 11 或更新版本、Python 3.11 或更新版本、管理員存取權限

## 工作坊範例情境

### 真實情境

<strong>情境</strong>: 某企業 IT 團隊需要評估裝置端 AI 推論，用以處理敏感的員工意見，同時避免將資料傳送至外部服務。

<strong>你的目標</strong>: 展示本機 AI 模型能夠在維持完整資料私隱的同時，以低於一秒的延遲提供優質回應。

### 測試提示

使用以下提示驗證你的設定：

```json
[
    "List two benefits of local inference.",
    "Summarize why keeping data on device improves privacy.",
    "Give one trade-off when choosing a small model over a large model."
]
```

### 成功準則

- ✅ 所有提示均在 2 秒內獲得回應
- ✅ 沒有資料離開你的本機電腦
- ✅ 回應切題且有幫助
- ✅ 聊天應用程式運作流暢

完成此驗證後，即可確保你的 Foundry Local 設定已準備就緒，可參加第 2 至第 6 節的進階工作坊。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->