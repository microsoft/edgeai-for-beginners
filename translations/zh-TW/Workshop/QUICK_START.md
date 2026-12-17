# Workshop 快速入門指南

## 先決條件

### 1. 安裝 Foundry Local

請依照官方安裝指南操作：
https://github.com/microsoft/Foundry-Local

```bash
# Start Foundry Local service
foundry server start

# Load a small CPU-capable model
foundry run qwen3-0.6b

# Verify service is running
foundry server status
```

### 2. 安裝 Python 相依套件

在 Workshop 目錄中執行：

```bash
# Create virtual environment (recommended)
python -m venv .venv

# Activate virtual environment
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# Install requirements
pip install -r requirements.txt
```

## 執行 Workshop 範例

### 工作階段 01：基本聊天

```bash
cd Workshop/samples
python -m session01.chat_bootstrap "What are the benefits of local AI?"
```

**環境變數:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
```

### 工作階段 02：RAG 管線

```bash
cd Workshop/samples
python -m session02.rag_pipeline
```

**環境變數:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set RAG_QUESTION="Why use RAG with local inference?"
set EMBED_MODEL=sentence-transformers/all-MiniLM-L6-v2
```

### 工作階段 02：RAG 評估 (Ragas)

```bash
cd Workshop/samples
python -m session02.rag_eval_ragas
```

<strong>注意</strong>: 需要透過安裝其他相依套件 `requirements.txt`

### 工作階段 03：基準測試

```bash
cd Workshop/samples
python -m session03.benchmark_oss_models
```

**環境變數:**
```bash
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=5
set BENCH_PROMPT="Explain RAG briefly"
set BENCH_STREAM=1
```

<strong>輸出</strong>: 包含延遲、輸送量及首個 Token 指標的 JSON

### 工作階段 04：模型比較

```bash
cd Workshop/samples
python -m session04.model_compare
```

**環境變數:**
```bash
set SLM_ALIAS=qwen3-0.6b
set LLM_ALIAS=qwen2.5-7b
set COMPARE_PROMPT="List 5 benefits of local AI inference"
```

### 工作階段 05：多代理程式協調

```bash
cd Workshop/samples
python -m session05.agents_orchestrator
```

**環境變數:**
```bash
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=qwen3-0.6b
set AGENT_QUESTION="Explain why edge AI matters for compliance"
```

### 工作階段 06：模型路由器

```bash
cd Workshop/samples
python -m session06.models_router
```

<strong>測試路由邏輯</strong> 涵蓋多種意圖 (程式碼、摘要、分類)

### 工作階段 06：管線

```bash
python -m session06.models_pipeline
```

<strong>複雜的多步驟管線</strong> 包含規劃、執行及精修

## 指令碼

### 匯出基準測試報告

```bash
cd Workshop/scripts
python export_benchmark_markdown.py \
    --models "qwen3-0.6b,qwen2.5-0.5b" \
    --prompt "Explain RAG briefly" \
    --rounds 3 \
    --output benchmark_report.md
```

<strong>輸出</strong>: Markdown 表格 + JSON 指標

### Markdown CLI 模式檢查工具

```bash
python lint_markdown_cli.py --verbose
```

<strong>用途</strong>: 偵測文件中已棄用的 CLI 模式

## 測試

### 冒煙測試

```bash
cd Workshop
python -m tests.smoke
```

<strong>測試</strong>: 關鍵範例的基本功能

## 疑難排解

### 服務未執行

```bash
# Check status
foundry server status

# Start if not running
foundry server start

# Load a model
foundry run phi-4-mini
```

### 模組匯入錯誤

```bash
# Ensure virtual environment is activated
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# Reinstall dependencies
pip install -r requirements.txt
```

### 連線錯誤

```bash
# Check endpoint
foundry server status

# Set explicit endpoint if needed
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>
```

### 找不到模型

```bash
# List available models
foundry model list

# Download and run a model
foundry run phi-4-mini
```

## 環境變數參考

### 核心設定
| 變數 | 預設值 | 說明 |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | 視情況而定 | 要使用的模型別名 |
| `FOUNDRY_LOCAL_ENDPOINT` | (空白) | 連線至現有的 OpenAI 相容服務 |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | 選用的本機 SDK 服務繫結 URL |
| `SHOW_USAGE` | `0` | 顯示 Token 使用統計資料 |
| `RETRY_ON_FAIL` | `1` | 啟用重試邏輯 |
| `RETRY_BACKOFF` | `1.0` | 初始重試延遲 (秒) |

### 依工作階段分類
| 變數 | 預設值 | 說明 |
|----------|---------|-------------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | 嵌入模型 |
| `RAG_QUESTION` | 請參閱範例 | RAG 測試問題 |
| `BENCH_MODELS` | 視情況而定 | 以逗號分隔的模型 |
| `BENCH_ROUNDS` | `3` | 基準測試迭代次數 |
| `BENCH_PROMPT` | 請參閱範例 | 基準測試提示 |
| `BENCH_STREAM` | `0` | 測量首個 Token 延遲 |
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | 主要代理程式模型 |
| `AGENT_MODEL_EDITOR` | 主要 | 編輯器代理程式模型 |
| `SLM_ALIAS` | `qwen3-0.6b` | 小型語言模型 |
| `LLM_ALIAS` | `qwen2.5-7b` | 大型語言模型 |
| `COMPARE_PROMPT` | 請參閱範例 | 比較提示 |

## 建議模型

### 開發與測試
- **qwen3-0.6b** - 適合以小型 CPU 可執行模型起步
- **phi-4-mini** - 品質與速度均衡
- **qwen2.5-0.5b** - 分類速度非常快
- **qwen3-1.7b** - 較大型的 Qwen 3 選項

### 正式環境情境
- **phi-4-mini** - 通用用途
- **qwen2.5-coder-0.5b** - 程式碼產生
- **qwen2.5-7b** - 高品質回應

## SDK 文件

- **Foundry Local**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python

## 取得協助

1. 檢查服務狀態： `foundry server status`
2. 檢視記錄：檢查 Foundry Local 服務記錄
3. 查看 SDK 文件： https://github.com/microsoft/Foundry-Local
4. 檢閱範例程式碼：所有範例皆附有詳細的文件字串

## 後續步驟

1. 依序完成所有 Workshop 工作階段
2. 嘗試使用不同模型
3. 修改範例以符合您的使用情境

---

<strong>上次更新日期</strong>: 2025-01-08  
**Workshop 版本**: 最新  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->