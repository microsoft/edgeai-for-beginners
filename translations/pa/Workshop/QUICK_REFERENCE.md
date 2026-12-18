# ਵਰਕਸ਼ਾਪ ਦੇ ਨਮੂਨੇ - ਤੁਰੰਤ ਹਵਾਲਾ ਕਾਰਡ

**ਆਖਰੀ ਵਾਰ ਅੱਪਡੇਟ ਕੀਤਾ**: 8 ਅਕਤੂਬਰ, 2025

---

## 🚀 ਤੁਰੰਤ ਸ਼ੁਰੂਆਤ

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

## 📂 ਨਮੂਨਿਆਂ ਦੀ ਝਲਕ

| ਸੈਸ਼ਨ | ਨਮੂਨਾ | ਉਦੇਸ਼ | ਸਮਾਂ |
|---------|--------|---------|------|
| 01 | `chat_bootstrap.py` | ਮੁੱਢਲੀ ਚੈਟ + ਸਟ੍ਰੀਮਿੰਗ | ~30 ਸਕਿੰਟ |
| 02 | `rag_pipeline.py` | ਐਮਬੈਡਿੰਗਾਂ ਨਾਲ RAG | ~45 ਸਕਿੰਟ |
| 02 | `rag_eval_ragas.py` | RAG ਮੁਲਾਂਕਣ | ~60 ਸਕਿੰਟ |
| 03 | `benchmark_oss_models.py` | ਮਾਡਲ ਬੈਂਚਮਾਰਕਿੰਗ | ~2 ਮਿੰਟ |
| 04 | `model_compare.py` | SLM ਬਨਾਮ LLM | ~45 ਸਕਿੰਟ |
| 05 | `agents_orchestrator.py` | ਬਹੁ-ਏਜੰਟ ਸਿਸਟਮ | ~60 ਸਕਿੰਟ |
| 06 | `models_router.py` | ਇਰਾਦਾ ਰੂਟਿੰਗ | ~45 ਸਕਿੰਟ |
| 06 | `models_pipeline.py` | ਬਹੁ-ਪੜਾਅ ਪਾਈਪਲਾਈਨ | ~60 ਸਕਿੰਟ |

---

## 🛠️ ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ

### ਲਾਜ਼ਮੀ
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

### ਸੈਸ਼ਨ-ਵਿਸ਼ੇਸ਼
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

## ✅ ਪ੍ਰਮਾਣਿਕਤਾ ਅਤੇ ਜਾਂਚ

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

## 🐛 ਸਮੱਸਿਆ-ਨਿਪਟਾਰਾ

### ਕਨੈਕਸ਼ਨ ਗਲਤੀ
```bash
# Check Foundry Local
foundry server status

# Start if needed
foundry server start
foundry run qwen3-0.6b
```

### ਇੰਪੋਰਟ ਗਲਤੀ
```bash
# Install missing dependencies
pip install sentence-transformers ragas==0.4.4 datasets

# Or install all
pip install -r Workshop/requirements.txt
```

### ਮਾਡਲ ਨਹੀਂ ਮਿਲਿਆ
```bash
# List available models
foundry model list

# Download model
foundry model download qwen3-0.6b
```

### ਹੌਲੀ ਕਾਰਗੁਜ਼ਾਰੀ
```bash
# Use smaller model
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b

# Reduce benchmark rounds
set BENCH_ROUNDS=1
```

---

## 📖 ਆਮ ਪੈਟਰਨ

### ਮੁੱਢਲੀ ਚੈਟ
```python
from workshop_utils import chat_once

text, usage = chat_once(
    'phi-4-mini',
    messages=[{"role": "user", "content": "Hello"}],
    max_tokens=100,
    temperature=0.7
)
```

### ਕਲਾਇੰਟ ਪ੍ਰਾਪਤ ਕਰੋ
```python
from workshop_utils import get_client

manager, client, model_id = get_client(
    alias='phi-4-mini',
    endpoint=None  # Auto-detect
)
```

### ਗਲਤੀ ਸੰਭਾਲਣਾ
```python
try:
    manager, client, model_id = get_client(alias)
except Exception as e:
    print(f"[ERROR] Failed: {e}")
    print("[INFO] Check: foundry server status")
    sys.exit(1)
```

### ਸਟ੍ਰੀਮਿੰਗ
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

## 📊 ਮਾਡਲ ਦੀ ਚੋਣ

| ਮਾਡਲ | ਆਕਾਰ | ਇਸ ਲਈ ਸਭ ਤੋਂ ਵਧੀਆ | ਗਤੀ |
|-------|------|----------|-------|
| `qwen2.5-0.5b` | 0.5B | ਤੇਜ਼ ਵਰਗੀਕਰਨ | ⚡⚡⚡ |
| `qwen2.5-coder-0.5b` | 0.5B | ਤੇਜ਼ ਕੋਡ ਬਣਾਉਣਾ | ⚡⚡⚡ |
| `qwen3-1.7b` | 1.7B | ਰਚਨਾਤਮਕ ਲਿਖਤ | ⚡⚡ |
| `phi-3.5-mini` | 3.5B | ਕੋਡ, ਰੀਫੈਕਟਰਿੰਗ | ⚡⚡ |
| `qwen3-0.6b` | 0.6B | ਆਮ ਵਰਤੋਂ, ਸਾਰ | ⚡⚡⚡ |
| `phi-4-mini` | 4B | ਆਮ ਵਰਤੋਂ, ਸਾਰ | ⚡⚡ |
| `qwen2.5-7b` | 7B | ਗੁੰਝਲਦਾਰ ਤਰਕ | ⚡ |

---

## 🔗 ਸਰੋਤ

- **SDK ਦਸਤਾਵੇਜ਼**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **ਤੁਰੰਤ ਹਵਾਲਾ**: `Workshop/FOUNDRY_SDK_QUICKREF.md`

---

## 💡 ਸੁਝਾਅ

1. **ਕਲਾਇੰਟਾਂ ਨੂੰ ਕੈਸ਼ ਕਰੋ**: `workshop_utils` ਤੁਹਾਡੇ ਲਈ ਕੈਸ਼ ਕਰਦਾ ਹੈ
2. **ਛੋਟੇ ਮਾਡਲ ਵਰਤੋ**: ਇਸ ਨਾਲ ਸ਼ੁਰੂ ਕਰੋ `qwen3-0.6b` ਜਾਂਚ ਲਈ
3. **ਵਰਤੋਂ ਦੇ ਅੰਕੜੇ ਚਾਲੂ ਕਰੋ**: ਸੈੱਟ ਕਰੋ `SHOW_USAGE=1` ਟੋਕਨਾਂ ਨੂੰ ਟ੍ਰੈਕ ਕਰਨ ਲਈ
4. **ਬੈਚ ਪ੍ਰੋਸੈਸਿੰਗ**: ਕਈ ਪ੍ਰੌਂਪਟਾਂ ਨੂੰ ਲੜੀਵਾਰ ਪ੍ਰੋਸੈਸ ਕਰੋ
5. **ਘੱਟ max_tokens**: ਤੇਜ਼ ਜਵਾਬਾਂ ਲਈ ਲੇਟੈਂਸੀ ਘਟਾਉਂਦਾ ਹੈ

---

## 🎯 ਨਮੂਨਾ ਵਰਕਫਲੋ

### ਹਰ ਚੀਜ਼ ਦੀ ਜਾਂਚ ਕਰੋ
```bash
python scripts/validate_samples.py
python scripts/test_samples.py --quick
```

### ਮਾਡਲਾਂ ਦਾ ਬੈਂਚਮਾਰਕ ਕਰੋ
```bash
cd samples
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=3
python -m session03.benchmark_oss_models
```

### RAG ਪਾਈਪਲਾਈਨ
```bash
cd samples
set RAG_QUESTION="What is RAG?"
python -m session02.rag_pipeline
```

### ਬਹੁ-ਏਜੰਟ ਸਿਸਟਮ
```bash
cd samples
set AGENT_QUESTION="Why edge AI for healthcare?"
python -m session05.agents_orchestrator
```

---

**ਤੁਰੰਤ ਮਦਦ**: ਕੋਈ ਵੀ ਨਮੂਨਾ ਇਸ ਨਾਲ ਚਲਾਓ `--help` ਤੋਂ `samples` ਡਾਇਰੈਕਟਰੀ ਜਾਂ docstring ਵੇਖੋ:
```bash
python -c "import session01.chat_bootstrap; help(session01.chat_bootstrap)"
```

---

**ਸਾਰੇ ਨਮੂਨੇ ਅਕਤੂਬਰ 2025 ਵਿੱਚ Foundry Local SDK ਦੇ ਸਰਵੋਤਮ ਅਭਿਆਸਾਂ ਅਨੁਸਾਰ ਅੱਪਡੇਟ ਕੀਤੇ ਗਏ ਹਨ** ✨

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->