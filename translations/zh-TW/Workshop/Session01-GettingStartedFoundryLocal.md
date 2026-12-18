# 第 1 場：開始使用 Foundry Local

## 摘要

學習如何使用 Microsoft Foundry Local 安裝、設定及執行您的第一個 AI 模型。本場實作課程將逐步介紹本機推論，從安裝開始，到使用 Phi&#45;4、Qwen 和 DeepSeek 等模型建置您的第一個聊天應用程式。

**版本狀態:** Foundry Local 是正式推出（GA）的產品，但目前的 Python SDK
套件在 PyPI 上被歸類為 Alpha，而 CLI 則為 Preview。本工作坊
範例使用目前的 SDK 套件；在正式環境中使用這些介面之前，請先查看 [套件狀態](https://pypi.org/project/foundry-local-sdk/)
與 [CLI 生命週期](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
。

## 學習目標

完成本場課程後，您將能夠：

- <strong>安裝與設定</strong>: 設定 Foundry Local，並適當驗證安裝
- **熟悉 CLI 操作**: 使用 Foundry Local CLI 管理及部署模型
- <strong>執行您的第一個模型</strong>: 成功部署並與本機 AI 模型互動
- <strong>建置聊天應用程式</strong>: 使用 Foundry Local Python SDK 建立基本聊天應用程式
- **了解本機 AI**: 掌握本機推論與模型管理的基礎知識

## 先決條件

### 系統需求

- **Windows**: Windows 11 (22H2 或更新版本) 或 **macOS**: macOS 11 以上版本 (支援有限)
- **RAM**: 至少 8GB，建議 16GB 以上
- <strong>儲存空間</strong>: 至少 10GB 可用空間供模型使用
- **Python**: 已安裝 3&#46;11 或更新版本
- <strong>管理員存取權限</strong>: 安裝需要管理員權限

### 開發環境

- Visual Studio Code 與 Python 擴充功能 (建議)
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

替代方式：直接從 [Microsoft Learn](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)

#### 下載 (macOS 安裝)

> [!NOTE]
> 支援有限

macOS 支援目前仍處於預覽階段。請查看官方文件以取得最新可用資訊。

```bash
# If Homebrew formula is available
brew update
brew install foundry-local

# Or manual download (check official docs for latest)
curl -L -o foundry-local.tar.gz "https://download.microsoft.com/foundry-local/latest/macos/foundry-local.tar.gz"
tar -xzf foundry-local.tar.gz
sudo ./install.sh
```

**如果可以使用，請透過 Homebrew 安裝：:**
- macOS 使用者的替代方式 (使用 Windows 11 虛擬機器/Parallels) UTM
- 並按照 Windows 步驟操作 `FOUNDRY_LOCAL_ENDPOINT`

### 如果可用，也可以透過容器執行並進行設定 (步驟 2：驗證安裝)

3 分鐘

```powershell
# Check if Foundry Local is installed correctly
foundry --version

# View available commands
foundry --help
```

安裝後，重新啟動終端機並確認 Foundry Local 正常運作：

### 預期輸出應顯示版本資訊及可用命令。 (步驟 3：設定 Python 環境)

5 分鐘

**為本工作坊建立專用的 Python 環境：:**
```powershell
# Create virtual environment
py -m venv .venv

# Activate environment
.\.venv\Scripts\Activate.ps1

# Upgrade pip and install dependencies
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

**Windows/macOS:**
```bash
# Create virtual environment
python3 -m venv .venv

# Activate environment
source .venv/bin/activate

# Upgrade pip and install dependencies
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### Linux (步驟 4：執行您的第一個模型)

7 分鐘!

#### 現在就來本機執行第一個 AI 模型 (從 Phi&#45;4 Mini 開始)

```powershell
# Download and start qwen3-0.6b (small CPU model)
foundry run qwen3-0.6b

# Test the model with a simple prompt
foundry complete qwen3-0.6b "Hello, introduce yourself in one sentence"
```

> [!TIP]
> 建議的第一個模型 (此命令會在) 第一次使用時

#### 下載模型，並自動啟動 Foundry Local 服務。

```powershell
# List available models (shows downloaded models)
foundry model list

# Check service status
foundry server status

# See what models are cached locally
foundry cache list
```

#### 查看目前執行的項目

嘗試不同的模型

```powershell
# Larger model with better capabilities
foundry complete gpt-oss-20b "Explain edge AI in simple terms"

# Fast, efficient model
foundry complete qwen2.5-0.5b "What are the benefits of local AI inference?"
```

### phi&#45;4&#45;mini 正常運作後，可以試試其他模型： (步驟 5：建置您的第一個聊天應用程式)

10 分鐘

#### 現在來建立一個使用剛才啟動之模型的 Python 應用程式。

建立聊天指令碼 `my_first_chat.py` (建立一個名為):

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
> <strong>的新檔案</strong>: 或使用提供的範例
>
> - <strong>相關範例</strong>: `Workshop/samples/session01/chat_bootstrap.py` 如需更進階的用法，請參閱：
> - **Python 範例**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` &#45; 包含串流回應與錯誤處理

#### Jupyter Notebook

```powershell
# The SDK initializes Foundry Local and loads the catalog model.
# Just run your chat application
python my_first_chat.py
```

&#45; 附有詳細說明的互動版本

```powershell
# Try the complete sample with streaming support
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
```

測試您的聊天應用程式
替代方式：直接使用提供的範例/或瀏覽互動式 Notebook/session01_chat_bootstrap在 VS Code 中開啟工作坊

notebooks

- &#46;ipynb
- 試著進行以下對話：
- 「什麼是 Microsoft Foundry Local？」

## 「列出在本機執行 AI 模型的 3 個優點」

「幫我了解邊緣 AI」! 您已完成的事項

1. ✅ <strong>恭喜</strong> 您已成功：
2. ✅ **安裝 Foundry Local** (並確認其正常運作) 啟動您的第一個 AI 模型
3. ✅ **qwen3&#45;0&#46;6b** 並在本機執行
4. ✅ <strong>測試不同的模型</strong> 透過命令列
5. ✅ <strong>建置聊天應用程式</strong> 並連線至您的本機 AI

## 體驗本機 AI 推論

### 且不依賴雲端服務

- 了解過程
- 本機 AI 推論
- 您的 AI 模型完全在電腦上執行/不會將資料傳送至雲端
- 使用 CPU

### 或 GPU 在本機產生回應

- `foundry run` 維護隱私與安全性
- <strong>模型管理</strong> 會下載並啟動模型
- Foundry Local SDK 2&#46;5&#46;0
- 會初始化管理員、選用的 Web 服務及目錄中的模型
- 模型會快取在本機，以供日後使用

### 可以下載多個模型，但通常一次只會執行一個

- <strong>服務會自動管理模型生命週期</strong>: SDK 與 CLI 的使用方式 `foundry run <model>`
- **CLI 使用方式**: 使用 `FoundryLocalManager` 手動管理模型 `Configuration`SDK 使用方式/使用
- <strong>初始化</strong>: ，然後下載

## 並載入目錄中的模型

### 建議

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

### 應用程式使用 SDK，測試和探索則使用 CLI

- <strong>常用命令參考</strong>: 必要的 CLI 命令
- <strong>模型建議</strong>: qwen3&#45;0&#46;6b
- **適合入門、可在 CPU 上執行的小型模型**: phi&#45;4&#45;mini
- <strong>較大型的通用模型</strong>: qwen2&#46;5&#45;0&#46;5b
- **推論速度最快，記憶體用量最低**: gpt&#45;oss&#45;20b

## 回應品質較高，但需要更多資源

### qwen2&#46;5&#45;coder&#45;0&#46;5b

**針對程式設計與程式碼任務最佳化:**

```powershell
# Restart your terminal after installation
# Or manually add to PATH (Windows)
$env:PATH += ";C:\Program Files\Microsoft\FoundryLocal"
```

### 疑難排解

**「找不到 Foundry 命令」:**

```powershell
# Check available system memory
foundry server status

# Try a smaller model first
foundry run qwen3-0.6b

# Check disk space for model downloads
# Models are stored in: %USERPROFILE%\.foundry\models (Windows)
```

### 解決方案

**「模型載入失敗」:**

```powershell
# Check if service is running
foundry server status

# Start service if needed
foundry server start

# Use the URL and port shown by `foundry server status`.
```

## 解決方案

### 「localhost 上的連線遭拒」

1. <strong>解決方案</strong> 後續步驟
2. <strong>接下來可以立即採取的行動</strong> 試驗
3. <strong>不同的模型與提示</strong> 修改
4. **您的聊天應用程式，試用不同模型** 建立

### 自己的提示並測試回應

1. <strong>探索</strong>: 第 2 場：建置 RAG 應用程式 (進階學習路徑)
2. **第 2 場**: 使用 RAG 建置 AI 解決方案
3. <strong>檢索增強生成</strong>: 第 3 場
4. <strong>比較不同的開放原始碼模型</strong>: 第 4 場

## 使用尖端模型 (第 5 場)

建置多代理程式 AI 系統

| 環境變數 | 選用 | 如需更進階的用法，您可以設定以下環境變數： |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | 變數 | `qwen3-0.6b` |
| `FOUNDRY_LOCAL_ENDPOINT` | 用途 | `http://localhost:<port>/v1` |

範例 `.env` 要使用的預設模型
```
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
```

覆寫端點 URL `<port>` 在專案目錄中建立 `foundry server status`.

## 檔案：

### 將

- [替換為](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/reference/reference-sdk?pivots=programming-language-python)
- [所顯示的連接埠](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)
- [其他資源](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/models)

### 文件

- **Foundry Local Python SDK 參考**: `Workshop/samples/session01/chat_bootstrap.py` Foundry Local 安裝指南
- <strong>模型目錄</strong>: `Workshop/notebooks/session01_chat_bootstrap.ipynb` 範例程式碼
- [Session01 Python 範例](../Module08/samples/01/README.md) &#45; 完整的聊天應用程式，包含串流功能
- [Session01 Notebook](../Module08/samples/02/README.md) &#45; 互動式教學課程
- [Module08 Sample 01](../Module08/samples/03/README.md) &#45; REST 聊天快速入門

### Module08 Sample 02

- [&#45; OpenAI SDK 整合](https://github.com/microsoft/Foundry-Local/discussions)
- [Module08 Sample 03](https://techcommunity.microsoft.com/category/artificialintelligence)

---

**&#45; 模型探索與效能測試**: 社群
**Foundry Local GitHub 討論區**: Azure AI 社群
<strong>課程時間</strong>: 30 分鐘實作 &#43; 15 分鐘問答/難度

## 初學者

### 先決條件

**Windows 11**: macOS 11 以上版本、Python 3&#46;11 以上版本、管理員存取權限

<strong>工作坊範例情境</strong>: 真實情境

### 情境

企業 IT 團隊需要評估裝置端 AI 推論，以便處理敏感的員工意見回饋，而不將資料傳送至外部服務。

```json
[
    "List two benefits of local inference.",
    "Summarize why keeping data on device improves privacy.",
    "Give one trade-off when choosing a small model over a large model."
]
```

### 您的目標

- 展示本機 AI 模型能在維護完整資料隱私的同時，以不到一秒的延遲提供高品質回應。
- 測試提示
- 使用以下提示驗證您的設定：
- 成功標準

✅ 所有提示都能在 2 秒內取得回應

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->