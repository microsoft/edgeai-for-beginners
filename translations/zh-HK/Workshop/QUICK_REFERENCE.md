# 工作坊範例－快速參考卡

<strong>最後更新日期</strong>: 2025 年 10 月 8 日

---

## 🚀 快速開始

```bash
# 1. Ensure Foundry Local is running
foundry server status
foundry run qwen3-0.6b

# 2. Install dependencies
pip install -r Workshop/requirements.txt

# 3. Run a sample
cd Workshop/samples
python -m session01.chat_bootstrap "What is edge AI?"
```

---

## 📂 範例概覽

| 工作階段 | 範例 | 用途 | 時間 |
|---------|--------|---------|------|
| 01 | `chat_bootstrap.py` | 基本聊天＋串流 | ~30 秒 |
| 02 | `rag_pipeline.py` | 使用嵌入向量進行 RAG | ~45 秒 |
| 02 | `rag_eval_ragas.py` | RAG 評估 | ~60 秒 |
| 03 | `benchmark_oss_models.py` | 模型效能測試 | ~2 分鐘 |
| 04 | `model_compare.py` | SLM 與 LLM 比較 | ~45 秒 |
| 05 | `agents_orchestrator.py` | 多代理系統 | ~60 秒 |
| 06 | `models_router.py` | 意圖路由 | ~45 秒 |
| 06 | `models_pipeline.py` | 多步驟管線 | ~60 秒 |

---

## 🛠️ 環境變數

### 必要項目
```bash
# Choose model
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b

# Connect to an existing service (optional)
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1

# Or bind the local SDK service to a custom port
set FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Show token usage
set SHOW_USAGE=1
```

### 特定工作階段
```bash
# Session 02: RAG
set RAG_QUESTION="What is local inference?"
set EMBED_MODEL=sentence-transformers/all-MiniLM-L6-v2

# Session 03: Benchmarking
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=3
set BENCH_STREAM=1

# Session 04: Comparison
set SLM_ALIAS=qwen3-0.6b
set LLM_ALIAS=qwen2.5-7b

# Session 05: Agents
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_QUESTION="Why use edge AI?"

# Session 06: Pipeline
set PIPELINE_TASK="Your task here"
```

---

## ✅ 驗證與測試

```bash
# Validate syntax and imports
python scripts/validate_samples.py

# Validate specific session
python scripts/validate_samples.py --session 01

# Run smoke tests
python scripts/test_samples.py --quick

# Verbose testing
python scripts/test_samples.py --verbose
```

---

## 🐛 疑難排解

### 連線錯誤
```bash
# Check Foundry Local
foundry server status

# Start if needed
foundry server start
foundry run qwen3-0.6b
```

### 匯入錯誤
```bash
# Install missing dependencies
pip install sentence-transformers ragas==0.4.4 datasets

# Or install all
pip install -r Workshop/requirements.txt
```

### 找不到模型
```bash
# List available models
foundry model list

# Download model
foundry model download qwen3-0.6b
```

### 效能緩慢
```bash
# Use smaller model
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b

# Reduce benchmark rounds
set BENCH_ROUNDS=1
```

---

## 📖 常用模式

### 基本聊天
```python
from workshop_utils import chat_once

text, usage = chat_once(
    'phi-4-mini',
    messages=[{"role": "user", "content": "Hello"}],
    max_tokens=100,
    temperature=0.7
)
```

### 取得用戶端
```python
from workshop_utils import get_client

manager, client, model_id = get_client(
    alias='phi-4-mini',
    endpoint=None  # Auto-detect
)
```

### 錯誤處理
```python
try:
    manager, client, model_id = get_client(alias)
except Exception as e:
    print(f"[ERROR] Failed: {e}")
    print("[INFO] Check: foundry server status")
    sys.exit(1)
```

### 串流
```python
stream = client.chat.completions.create(
    model=model_id,
    messages=messages,
    stream=True
)

for chunk in stream:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
```

---

## 📊 模型選擇

| 模型 | 大小 | 最適合用途 | 速度 |
|-------|------|----------|-------|
| `qwen2.5-0.5b` | 0.5B | 快速分類 | ⚡⚡⚡ |
| `qwen2.5-coder-0.5b` | 0.5B | 快速產生程式碼 | ⚡⚡⚡ |
| `qwen3-1.7b` | 1.7B | 創意寫作 | ⚡⚡ |
| `phi-3.5-mini` | 3.5B | 程式碼、重構 | ⚡⚡ |
| `qwen3-0.6b` | 0.6B | 一般用途、摘要 | ⚡⚡⚡ |
| `phi-4-mini` | 4B | 一般用途、摘要 | ⚡⚡ |
| `qwen2.5-7b` | 7B | 複雜推理 | ⚡ |

---

## 🔗 資源

- **SDK 文件**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- <strong>快速參考</strong>: `Workshop/FOUNDRY_SDK_QUICKREF.md`

---

## 💡 提示

1. <strong>快取用戶端</strong>: `workshop_utils` 會為你快取
2. <strong>使用較小的模型</strong>: 先使用 `qwen3-0.6b` 進行測試
3. <strong>啟用用量統計</strong>: 設定 `SHOW_USAGE=1` 以追蹤 token 用量
4. <strong>批次處理</strong>: 依序處理多個提示
5. **降低 max_tokens**: 縮短快速回應的延遲時間

---

## 🎯 範例工作流程

### 測試所有項目
```bash
python scripts/validate_samples.py
python scripts/test_samples.py --quick
```

### 為模型進行效能測試
```bash
cd samples
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=3
python -m session03.benchmark_oss_models
```

### RAG 管線
```bash
cd samples
set RAG_QUESTION="What is RAG?"
python -m session02.rag_pipeline
```

### 多代理系統
```bash
cd samples
set AGENT_QUESTION="Why edge AI for healthcare?"
python -m session05.agents_orchestrator
```

---

<strong>快速協助</strong>: 使用以下項目執行任何範例 `--help` 中的 `samples` 目錄，或查看 docstring：
```bash
python -c "import session01.chat_bootstrap; help(session01.chat_bootstrap)"
```

---

**所有範例已於 2025 年 10 月更新，並採用 Foundry Local SDK 最佳實務 ✨** ✨

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->