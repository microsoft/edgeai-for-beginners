# 環境設定指南

## 概覽

Workshop 範例使用環境變數進行設定，並集中管理於 `.env` 檔案中，該檔案位於儲存庫根目錄。如此一來，無須修改程式碼即可輕鬆自訂設定。

## 快速入門

### 1. 確認必要條件

```bash
# Check Foundry Local is installed
foundry --version

# Check service is running
foundry server status

# Load a model
foundry run qwen3-0.6b
```

### 2. 設定環境

此 `.env` 檔案已設有合理的預設值。大多數使用者都不需要變更任何設定。

<strong>選用</strong>: 檢視並自訂設定：
```bash
# Edit .env file
notepad .env  # Windows
nano .env     # macOS/Linux
```

### 3. 套用設定

**Python 指令碼:**
```bash
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
# Environment variables automatically loaded
```

**Notebook:**
```python
# Restart kernel after .env changes
# Variables are loaded when cells execute
```

## 環境變數參考

### 核心設定

| 變數 | 預設值 | 說明 |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | `qwen3-0.6b` | 範例使用的預設模型 |
| `FOUNDRY_LOCAL_ENDPOINT` | (空白) | 連線至現有的 OpenAI 相容服務 |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | 選用的本機 SDK Web 服務繫結 URL |
| `PYTHONPATH` | Workshop 路徑 | Python 模組搜尋路徑 |

**設定時機 FOUNDRY_LOCAL_ENDPOINT:**
- 遠端 Foundry Local 執行個體
- 非迴路位址的主機請使用 HTTPS；僅接受 localhost 或迴路 IP 使用 HTTP。

**範例:**
```bash
# Local custom bind port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Remote instance
FOUNDRY_LOCAL_ENDPOINT=https://192.168.1.50:<port>/v1
```

### 工作階段專屬變數

#### 工作階段 02：RAG 管線
| 變數 | 預設值 | 用途 |
|----------|---------|---------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | 嵌入模型 |
| `RAG_QUESTION` | 預先設定 | 測試問題 |

#### 工作階段 03：基準測試
| 變數 | 預設值 | 用途 |
|----------|---------|---------|
| `BENCH_MODELS` | `qwen3-0.6b,qwen2.5-0.5b` | 要進行基準測試的模型 |
| `BENCH_ROUNDS` | `3` | 每個模型的反覆次數 |
| `BENCH_PROMPT` | 預先設定 | 測試提示 |
| `BENCH_STREAM` | `0` | 測量首個 Token 延遲 |

#### 工作階段 04：模型比較
| 變數 | 預設值 | 用途 |
|----------|---------|---------|
| `SLM_ALIAS` | `qwen3-0.6b` | 小型語言模型 |
| `LLM_ALIAS` | `qwen2.5-7b` | 大型語言模型 |
| `COMPARE_PROMPT` | 預先設定 | 比較提示 |
| `COMPARE_RETRIES` | `2` | 重試次數 |

#### 工作階段 05：多代理程式協調
| 變數 | 預設值 | 用途 |
|----------|---------|---------|
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | 研究員代理程式模型 |
| `AGENT_MODEL_EDITOR` | `qwen3-0.6b` | 編輯者代理程式模型 |
| `AGENT_QUESTION` | 預先設定 | 測試問題 |

### 可靠性設定

| 變數 | 預設值 | 用途 |
|----------|---------|---------|
| `SHOW_USAGE` | `1` | 列印 Token 使用量 |
| `RETRY_ON_FAIL` | `1` | 啟用重試邏輯 |
| `RETRY_BACKOFF` | `1.0` | 重試延遲 (秒) |

## 常見設定

### 開發環境設定 (快速反覆測試)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen3-0.6b
BENCH_MODELS=qwen3-0.6b
SHOW_USAGE=1
```

### 正式環境設定 (重視品質)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen2.5-7b
AGENT_MODEL_PRIMARY=phi-4-mini
AGENT_MODEL_EDITOR=qwen2.5-7b
SHOW_USAGE=0
```

### 基準測試設定
```bash
BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b,qwen2.5-7b
BENCH_ROUNDS=5
BENCH_STREAM=1
```

### 多代理程式專業分工
```bash
AGENT_MODEL_PRIMARY=qwen3-0.6b        # Small default model
AGENT_MODEL_EDITOR=qwen2.5-7b         # Quality for editing
```

### 遠端開發
```bash
FOUNDRY_LOCAL_ENDPOINT=https://dev-server.local:<port>/v1
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
```

## 建議模型

### 依使用情境

**一般用途:**
- `phi-4-mini` - 品質與速度均衡

**快速回應:**
- `qwen2.5-0.5b` - 速度極快，適合分類
- `phi-4-mini` - 速度快且品質佳

**高品質:**
- `qwen2.5-7b` - 品質最佳，但需要較多資源
- `phi-4-mini` - 品質不錯，所需資源較少

**程式碼產生:**
- `qwen2.5-coder-0.5b` - 專為程式碼用途打造
- `phi-4-mini` - 通用程式碼模型

### 依可用資源

**低資源 (< 8GB RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-0.5b
SLM_ALIAS=qwen2.5-0.5b
LLM_ALIAS=phi-4-mini
```

**中等資源 (8-16GB RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=phi-4-mini
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-7b
```

**高資源 (16GB 以上 RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-7b
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-14b
```

## 進階設定

### 自訂端點

```bash
# Connect to an existing service
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>

# Remote staging service
FOUNDRY_LOCAL_ENDPOINT=https://staging.internal:<port>/v1

# Remote production service
FOUNDRY_LOCAL_ENDPOINT=https://prod.internal:<port>/v1

# To change the local SDK service's listening address instead:
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>
```

### Temperature 與取樣 (在程式碼中覆寫)

```python
# In your scripts/notebooks
os.environ['TEMPERATURE'] = '0.7'
os.environ['TOP_P'] = '0.9'
```

### Azure OpenAI 混合式設定

```bash
# Use local for development
FOUNDRY_LOCAL_ALIAS=phi-4-mini

# Configure Azure for production fallback
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
AZURE_OPENAI_API_KEY=your-key-here
```

Azure 雲端範例使用正式推出的 Foundry Models v1 API：
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`；不需要設定日期版本 `api-version` 。
請參閱 [v1 API 生命週期](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

## 疑難排解

### 未載入環境變數

**症狀:**
- 指令碼使用了錯誤的模型
- 連線錯誤
- 無法辨識變數

**解決方法:**
```bash
# 1. Verify .env exists in repository root
ls -la .env  # macOS/Linux
dir .env     # Windows

# 2. Check file is not .env.txt (Windows)
# Ensure no hidden extension

# 3. For notebooks: Restart kernel
# Kernel > Restart

# 4. For scripts: Check working directory
pwd  # Should be in Workshop or repository root
```

### 服務連線問題

**症狀:**
- 「連線遭拒」錯誤
- 「服務無法使用」
- 逾時錯誤

**解決方法:**
```bash
# 1. Check service status
foundry server status

# 2. Start if not running
foundry server start

# 3. Verify endpoint
# Check port in status output
foundry server status | grep "Port"

# 4. Update .env if needed
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>
```

### 找不到模型

**症狀:**
- 「找不到模型」錯誤
- 「無法辨識別名」

**解決方法:**
```bash
# 1. List available models
foundry model list

# 2. Load required model
foundry run phi-4-mini

# 3. Update .env with available model
FOUNDRY_LOCAL_ALIAS=<available-model>
```

### 匯入錯誤

**症狀:**
- 「找不到模組」錯誤

**解決方法:**

```bash
# 1. Activate virtual environment
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# 2. Install dependencies
pip install -r requirements.txt
```

## 測試設定

### 確認環境載入狀態

```python
# test_env.py
import os
from dotenv import load_dotenv

load_dotenv()

print("Core Configuration:")
print(f"  FOUNDRY_LOCAL_ALIAS: {os.getenv('FOUNDRY_LOCAL_ALIAS')}")
print(f"  FOUNDRY_LOCAL_ENDPOINT: {os.getenv('FOUNDRY_LOCAL_ENDPOINT') or 'auto'}")

print("\nSession 04:")
print(f"  SLM_ALIAS: {os.getenv('SLM_ALIAS')}")
print(f"  LLM_ALIAS: {os.getenv('LLM_ALIAS')}")

print("\nSession 05:")
print(f"  AGENT_MODEL_PRIMARY: {os.getenv('AGENT_MODEL_PRIMARY')}")
print(f"  AGENT_MODEL_EDITOR: {os.getenv('AGENT_MODEL_EDITOR')}")
```

### 測試 Foundry Local 連線

```python
# test_connection.py
import os
from foundry_local_sdk import Configuration, FoundryLocalManager

alias = os.getenv('FOUNDRY_LOCAL_ALIAS', 'qwen3-0.6b')
endpoint = os.getenv('FOUNDRY_LOCAL_BIND_URL', 'http://127.0.0.1:0').rstrip('/')
if endpoint.endswith('/v1'):
    endpoint = endpoint[:-3]

try:
    config = Configuration(
        app_name="edgeai-for-beginners-workshop",
        web=Configuration.WebService(urls=endpoint),
    )
    FoundryLocalManager.initialize(config)
    manager = FoundryLocalManager.instance
    model = manager.catalog.get_model(alias)
    if model is None:
        raise ValueError(f"Model {alias!r} was not found in the catalog")
    model.download()
    model.load()
    manager.start_web_service()
    print(f"✓ Connected to {manager.urls[0]}/v1")
    print(f"✓ Model: {model.id}")
except Exception as e:
    print(f"✗ Connection failed: {e}")
```

## 安全性最佳實務

### 1. 絕不提交機密資訊

```bash
# .gitignore should include:
.env
.env.local
*.key
```

### 2. 使用個別的 .env 檔案

```bash
.env              # Default configuration
.env.local        # Local overrides (gitignored)
.env.production   # Production config (secure storage)
```

### 3. 定期輪替 API 金鑰

```bash
# For Azure OpenAI or other cloud services
# Regularly rotate keys and update .env
```

### 4. 使用環境專屬設定

```bash
# Connect to an existing development service
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1

# Or bind the local SDK web service to a custom port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Production (use secrets management)
FOUNDRY_LOCAL_ENDPOINT=${PROD_FOUNDRY_ENDPOINT}
```

## SDK 說明文件

- <strong>主要儲存庫</strong>: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **API 說明文件**: 請查看 SDK 儲存庫以取得最新資訊

## 其他資源

- `QUICK_START.md` - 入門指南
- `Workshop/samples/*/README.md` - 範例專屬指南

---

<strong>上次更新</strong>: 2025-01-08  
<strong>版本</strong>: 2.0  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->