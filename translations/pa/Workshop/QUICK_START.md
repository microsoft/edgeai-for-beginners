# ਵਰਕਸ਼ਾਪ ਤੁਰੰਤ ਸ਼ੁਰੂਆਤੀ ਗਾਈਡ

## ਪੂਰਵ-ਲੋੜਾਂ

### 1. Foundry Local ਇੰਸਟਾਲ ਕਰੋ

ਅਧਿਕਾਰਤ ਇੰਸਟਾਲੇਸ਼ਨ ਗਾਈਡ ਦੀ ਪਾਲਣਾ ਕਰੋ:
https://github.com/microsoft/Foundry-Local

```bash
# Start Foundry Local service
foundry server start

# Load a small CPU-capable model
foundry run qwen3-0.6b

# Verify service is running
foundry server status
```

### 2. Python ਨਿਰਭਰਤਾਵਾਂ ਇੰਸਟਾਲ ਕਰੋ

Workshop ਡਾਇਰੈਕਟਰੀ ਤੋਂ:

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

## ਵਰਕਸ਼ਾਪ ਦੇ ਨਮੂਨੇ ਚਲਾਉਣਾ

### ਸੈਸ਼ਨ 01: ਮੁੱਢਲੀ ਗੱਲਬਾਤ

```bash
cd Workshop/samples
python -m session01.chat_bootstrap "What are the benefits of local AI?"
```

**ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
```

### ਸੈਸ਼ਨ 02: RAG ਪਾਈਪਲਾਈਨ

```bash
cd Workshop/samples
python -m session02.rag_pipeline
```

**ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set RAG_QUESTION="Why use RAG with local inference?"
set EMBED_MODEL=sentence-transformers/all-MiniLM-L6-v2
```

### ਸੈਸ਼ਨ 02: RAG ਮੁਲਾਂਕਣ (Ragas)

```bash
cd Workshop/samples
python -m session02.rag_eval_ragas
```

**ਨੋਟ**: ਇਸ ਰਾਹੀਂ ਇੰਸਟਾਲ ਕੀਤੀਆਂ ਵਾਧੂ ਨਿਰਭਰਤਾਵਾਂ ਦੀ ਲੋੜ ਹੈ `requirements.txt`

### ਸੈਸ਼ਨ 03: ਬੈਂਚਮਾਰਕਿੰਗ

```bash
cd Workshop/samples
python -m session03.benchmark_oss_models
```

**ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ:**
```bash
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=5
set BENCH_PROMPT="Explain RAG briefly"
set BENCH_STREAM=1
```

**ਆਉਟਪੁੱਟ**: ਲੈਟੈਂਸੀ, ਥਰੂਪੁੱਟ ਅਤੇ ਪਹਿਲੇ ਟੋਕਨ ਦੇ ਮਾਪਾਂ ਵਾਲਾ JSON

### ਸੈਸ਼ਨ 04: ਮਾਡਲਾਂ ਦੀ ਤੁਲਨਾ

```bash
cd Workshop/samples
python -m session04.model_compare
```

**ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ:**
```bash
set SLM_ALIAS=qwen3-0.6b
set LLM_ALIAS=qwen2.5-7b
set COMPARE_PROMPT="List 5 benefits of local AI inference"
```

### ਸੈਸ਼ਨ 05: ਬਹੁ-ਏਜੰਟ ਆਰਕੇਸਟ੍ਰੇਸ਼ਨ

```bash
cd Workshop/samples
python -m session05.agents_orchestrator
```

**ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ:**
```bash
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=qwen3-0.6b
set AGENT_QUESTION="Explain why edge AI matters for compliance"
```

### ਸੈਸ਼ਨ 06: ਮਾਡਲ ਰਾਊਟਰ

```bash
cd Workshop/samples
python -m session06.models_router
```

**ਰੂਟਿੰਗ ਤਰਕ ਦੀ ਜਾਂਚ ਕਰਦਾ ਹੈ** ਕਈ ਇਰਾਦਿਆਂ ਨਾਲ (ਕੋਡ, ਸੰਖੇਪ, ਵਰਗੀਕਰਨ)

### ਸੈਸ਼ਨ 06: ਪਾਈਪਲਾਈਨ

```bash
python -m session06.models_pipeline
```

**ਗੁੰਝਲਦਾਰ ਬਹੁ-ਪੜਾਵੀ ਪਾਈਪਲਾਈਨ** ਯੋਜਨਾਬੰਦੀ, ਕਾਰਜਨਵਿਅਨ ਅਤੇ ਸੁਧਾਰ ਸਮੇਤ

## ਸਕ੍ਰਿਪਟਾਂ

### ਬੈਂਚਮਾਰਕ ਰਿਪੋਰਟ ਨਿਰਯਾਤ ਕਰੋ

```bash
cd Workshop/scripts
python export_benchmark_markdown.py \
    --models "qwen3-0.6b,qwen2.5-0.5b" \
    --prompt "Explain RAG briefly" \
    --rounds 3 \
    --output benchmark_report.md
```

**ਆਉਟਪੁੱਟ**: Markdown ਸਾਰਣੀ + JSON ਮਾਪ

### Markdown CLI ਪੈਟਰਨਾਂ ਦੀ ਜਾਂਚ ਕਰੋ

```bash
python lint_markdown_cli.py --verbose
```

**ਉਦੇਸ਼**: ਦਸਤਾਵੇਜ਼ਾਂ ਵਿੱਚ ਪੁਰਾਣੇ CLI ਪੈਟਰਨਾਂ ਦੀ ਪਛਾਣ ਕਰੋ

## ਟੈਸਟਿੰਗ

### ਸਮੋਕ ਟੈਸਟ

```bash
cd Workshop
python -m tests.smoke
```

**ਜਾਂਚ ਕਰਦਾ ਹੈ**: ਮੁੱਖ ਨਮੂਨਿਆਂ ਦੀ ਮੁੱਢਲੀ ਕਾਰਗੁਜ਼ਾਰੀ

## ਸਮੱਸਿਆ-ਨਿਵਾਰਣ

### ਸੇਵਾ ਚੱਲ ਨਹੀਂ ਰਹੀ

```bash
# Check status
foundry server status

# Start if not running
foundry server start

# Load a model
foundry run phi-4-mini
```

### ਮੋਡੀਊਲ ਇੰਪੋਰਟ ਕਰਨ ਵਿੱਚ ਤਰੁੱਟੀਆਂ

```bash
# Ensure virtual environment is activated
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# Reinstall dependencies
pip install -r requirements.txt
```

### ਕਨੈਕਸ਼ਨ ਦੀਆਂ ਤਰੁੱਟੀਆਂ

```bash
# Check endpoint
foundry server status

# Set explicit endpoint if needed
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>
```

### ਮਾਡਲ ਨਹੀਂ ਮਿਲਿਆ

```bash
# List available models
foundry model list

# Download and run a model
foundry run phi-4-mini
```

## ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ ਹਵਾਲਾ

### ਮੁੱਖ ਸੰਰਚਨਾ
| ਵੇਰੀਏਬਲ | ਮੂਲ ਮੁੱਲ | ਵੇਰਵਾ |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | ਬਦਲਦਾ ਰਹਿੰਦਾ ਹੈ | ਵਰਤਣ ਲਈ ਮਾਡਲ ਉਪਨਾਮ |
| `FOUNDRY_LOCAL_ENDPOINT` | (ਖਾਲੀ) | ਮੌਜੂਦਾ OpenAI-ਅਨੁਕੂਲ ਸੇਵਾ ਨਾਲ ਜੁੜੋ |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | ਵਿਕਲਪਿਕ ਸਥਾਨਕ SDK ਸੇਵਾ ਬਾਈਂਡ URL |
| `SHOW_USAGE` | `0` | ਟੋਕਨ ਵਰਤੋਂ ਦੇ ਅੰਕੜੇ ਦਿਖਾਓ |
| `RETRY_ON_FAIL` | `1` | ਮੁੜ-ਕੋਸ਼ਿਸ਼ ਤਰਕ ਚਾਲੂ ਕਰੋ |
| `RETRY_BACKOFF` | `1.0` | ਮੁੜ-ਕੋਸ਼ਿਸ਼ ਦੀ ਸ਼ੁਰੂਆਤੀ ਦੇਰੀ (ਸਕਿੰਟ) |

### ਸੈਸ਼ਨ-ਵਿਸ਼ੇਸ਼
| ਵੇਰੀਏਬਲ | ਮੂਲ ਮੁੱਲ | ਵੇਰਵਾ |
|----------|---------|-------------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | ਐਂਬੈਡਿੰਗ ਮਾਡਲ |
| `RAG_QUESTION` | ਨਮੂਨਾ ਵੇਖੋ | RAG ਟੈਸਟ ਸਵਾਲ |
| `BENCH_MODELS` | ਬਦਲਦਾ ਰਹਿੰਦਾ ਹੈ | ਕੌਮਿਆਂ ਨਾਲ ਵੱਖ ਕੀਤੇ ਮਾਡਲ |
| `BENCH_ROUNDS` | `3` | ਬੈਂਚਮਾਰਕ ਦੁਹਰਾਵਾਂ |
| `BENCH_PROMPT` | ਨਮੂਨਾ ਵੇਖੋ | ਬੈਂਚਮਾਰਕ ਪ੍ਰੌਂਪਟ |
| `BENCH_STREAM` | `0` | ਪਹਿਲੇ ਟੋਕਨ ਦੀ ਲੈਟੈਂਸੀ ਮਾਪੋ |
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | ਮੁੱਖ ਏਜੰਟ ਮਾਡਲ |
| `AGENT_MODEL_EDITOR` | ਮੁੱਖ | ਸੰਪਾਦਕ ਏਜੰਟ ਮਾਡਲ |
| `SLM_ALIAS` | `qwen3-0.6b` | ਛੋਟਾ ਭਾਸ਼ਾਈ ਮਾਡਲ |
| `LLM_ALIAS` | `qwen2.5-7b` | ਵੱਡਾ ਭਾਸ਼ਾਈ ਮਾਡਲ |
| `COMPARE_PROMPT` | ਨਮੂਨਾ ਵੇਖੋ | ਤੁਲਨਾ ਪ੍ਰੌਂਪਟ |

## ਸਿਫ਼ਾਰਸ਼ੀ ਮਾਡਲ

### ਵਿਕਾਸ ਅਤੇ ਟੈਸਟਿੰਗ
- **qwen3-0.6b** - CPU ਉੱਤੇ ਚੱਲਣ ਵਾਲਾ ਛੋਟਾ ਸ਼ੁਰੂਆਤੀ ਵਿਕਲਪ
- **phi-4-mini** - ਗੁਣਵੱਤਾ ਅਤੇ ਗਤੀ ਦਾ ਸੰਤੁਲਿਤ ਮੇਲ
- **qwen2.5-0.5b** - ਵਰਗੀਕਰਨ ਲਈ ਬਹੁਤ ਤੇਜ਼
- **qwen3-1.7b** - Qwen 3 ਦਾ ਵੱਡਾ ਵਿਕਲਪ

### ਉਤਪਾਦਨ ਸਥਿਤੀਆਂ
- **phi-4-mini** - ਆਮ ਵਰਤੋਂ ਲਈ
- **qwen2.5-coder-0.5b** - ਕੋਡ ਬਣਾਉਣ ਲਈ
- **qwen2.5-7b** - ਉੱਚ ਗੁਣਵੱਤਾ ਵਾਲੇ ਜਵਾਬ

## SDK ਦਸਤਾਵੇਜ਼

- **Foundry Local**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python

## ਮਦਦ ਪ੍ਰਾਪਤ ਕਰੋ

1. ਸੇਵਾ ਦੀ ਸਥਿਤੀ ਜਾਂਚੋ: `foundry server status`
2. ਲੌਗ ਵੇਖੋ: Foundry Local ਸੇਵਾ ਦੇ ਲੌਗ ਜਾਂਚੋ
3. SDK ਦਸਤਾਵੇਜ਼ ਜਾਂਚੋ: https://github.com/microsoft/Foundry-Local
4. ਨਮੂਨਾ ਕੋਡ ਵੇਖੋ: ਸਾਰੇ ਨਮੂਨਿਆਂ ਵਿੱਚ ਵਿਸਤ੍ਰਿਤ ਡੌਕਸਟਰਿੰਗ ਹਨ

## ਅਗਲੇ ਕਦਮ

1. ਵਰਕਸ਼ਾਪ ਦੇ ਸਾਰੇ ਸੈਸ਼ਨ ਕ੍ਰਮਵਾਰ ਪੂਰੇ ਕਰੋ
2. ਵੱਖ-ਵੱਖ ਮਾਡਲਾਂ ਨਾਲ ਪ੍ਰਯੋਗ ਕਰੋ
3. ਆਪਣੇ ਵਰਤੋਂ ਦੇ ਮਾਮਲਿਆਂ ਅਨੁਸਾਰ ਨਮੂਨਿਆਂ ਵਿੱਚ ਸੋਧ ਕਰੋ

---

**ਆਖਰੀ ਅੱਪਡੇਟ**: 2025-01-08  
**ਵਰਕਸ਼ਾਪ ਸੰਸਕਰਣ**: ਨਵੀਨਤਮ  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->