# ಕಾರ್ಯಾಗಾರದ ಮಾದರಿಗಳು - ತ್ವರಿತ ಉಲ್ಲೇಖ ಕಾರ್ಡ್

**ಕೊನೆಯದಾಗಿ ನವೀಕರಿಸಿದ್ದು**: ಅಕ್ಟೋಬರ್ 8, 2025

---

## 🚀 ತ್ವರಿತ ಪ್ರಾರಂಭ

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

## 📂 ಮಾದರಿಗಳ ಅವಲೋಕನ

| ಸೆಷನ್ | ಮಾದರಿ | ಉದ್ದೇಶ | ಸಮಯ |
|---------|--------|---------|------|
| 01 | `chat_bootstrap.py` | ಮೂಲ ಚಾಟ್ + ಸ್ಟ್ರೀಮಿಂಗ್ | ~30 ಸೆಕೆಂಡು |
| 02 | `rag_pipeline.py` | ಎಂಬೆಡಿಂಗ್‌ಗಳೊಂದಿಗೆ RAG | ~45 ಸೆಕೆಂಡು |
| 02 | `rag_eval_ragas.py` | RAG ಮೌಲ್ಯಮಾಪನ | ~60 ಸೆಕೆಂಡು |
| 03 | `benchmark_oss_models.py` | ಮಾದರಿ ಬೆಂಚ್‌ಮಾರ್ಕಿಂಗ್ | ~2 ನಿಮಿಷ |
| 04 | `model_compare.py` | SLM ವಿರುದ್ಧ LLM | ~45 ಸೆಕೆಂಡು |
| 05 | `agents_orchestrator.py` | ಬಹು-ಏಜೆಂಟ್ ವ್ಯವಸ್ಥೆ | ~60 ಸೆಕೆಂಡು |
| 06 | `models_router.py` | ಉದ್ದೇಶ ರೂಟಿಂಗ್ | ~45 ಸೆಕೆಂಡು |
| 06 | `models_pipeline.py` | ಬಹು-ಹಂತದ ಪೈಪ್‌ಲೈನ್ | ~60 ಸೆಕೆಂಡು |

---

## 🛠️ ಪರಿಸರ ವೇರಿಯೇಬಲ್‌ಗಳು

### ಅಗತ್ಯವಿರುವವು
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

### ಸೆಷನ್‌ಗೆ ನಿರ್ದಿಷ್ಟವಾದವು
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

## ✅ ಮೌಲ್ಯೀಕರಣ ಮತ್ತು ಪರೀಕ್ಷೆ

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

## 🐛 ಸಮಸ್ಯೆ ನಿವಾರಣೆ

### ಸಂಪರ್ಕ ದೋಷ
```bash
# Check Foundry Local
foundry server status

# Start if needed
foundry server start
foundry run qwen3-0.6b
```

### ಆಮದು ದೋಷ
```bash
# Install missing dependencies
pip install sentence-transformers ragas==0.4.4 datasets

# Or install all
pip install -r Workshop/requirements.txt
```

### ಮಾದರಿ ಕಂಡುಬಂದಿಲ್ಲ
```bash
# List available models
foundry model list

# Download model
foundry model download qwen3-0.6b
```

### ನಿಧಾನ ಕಾರ್ಯಕ್ಷಮತೆ
```bash
# Use smaller model
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b

# Reduce benchmark rounds
set BENCH_ROUNDS=1
```

---

## 📖 ಸಾಮಾನ್ಯ ಮಾದರಿಗಳು

### ಮೂಲ ಚಾಟ್
```python
from workshop_utils import chat_once

text, usage = chat_once(
    'phi-4-mini',
    messages=[{"role": "user", "content": "Hello"}],
    max_tokens=100,
    temperature=0.7
)
```

### ಕ್ಲೈಂಟ್ ಪಡೆಯಿರಿ
```python
from workshop_utils import get_client

manager, client, model_id = get_client(
    alias='phi-4-mini',
    endpoint=None  # Auto-detect
)
```

### ದೋಷ ನಿರ್ವಹಣೆ
```python
try:
    manager, client, model_id = get_client(alias)
except Exception as e:
    print(f"[ERROR] Failed: {e}")
    print("[INFO] Check: foundry server status")
    sys.exit(1)
```

### ಸ್ಟ್ರೀಮಿಂಗ್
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

## 📊 ಮಾದರಿ ಆಯ್ಕೆ

| ಮಾದರಿ | ಗಾತ್ರ | ಯಾವುದಕ್ಕೆ ಸೂಕ್ತ | ವೇಗ |
|-------|------|----------|-------|
| `qwen2.5-0.5b` | ವೇಗದ ವರ್ಗೀಕರಣ | ವೇಗದ ವರ್ಗೀಕರಣ | ⚡⚡⚡ |
| `qwen2.5-coder-0.5b` | ತ್ವರಿತ ಕೋಡ್ ರಚನೆ | ತ್ವರಿತ ಕೋಡ್ ರಚನೆ | ⚡⚡⚡ |
| `qwen3-1.7b` | ಸೃಜನಾತ್ಮಕ ಬರವಣಿಗೆ | ಸೃಜನಾತ್ಮಕ ಬರವಣಿಗೆ | ⚡⚡ |
| `phi-3.5-mini` | ಕೋಡ್, ರಿಫ್ಯಾಕ್ಟರಿಂಗ್ | ಕೋಡ್, ರಿಫ್ಯಾಕ್ಟರಿಂಗ್ | ⚡⚡ |
| `qwen3-0.6b` | ಸಾಮಾನ್ಯ ಬಳಕೆ, ಸಾರಾಂಶ | ಸಾಮಾನ್ಯ ಬಳಕೆ, ಸಾರಾಂಶ | ⚡⚡⚡ |
| `phi-4-mini` | ಸಾಮಾನ್ಯ ಬಳಕೆ, ಸಾರಾಂಶ | ಸಾಮಾನ್ಯ ಬಳಕೆ, ಸಾರಾಂಶ | ⚡⚡ |
| `qwen2.5-7b` | ಸಂಕೀರ್ಣ ತಾರ್ಕಿಕ ಚಿಂತನೆ | ಸಂಕೀರ್ಣ ತಾರ್ಕಿಕ ಚಿಂತನೆ | ⚡ |

---

## 🔗 ಸಂಪನ್ಮೂಲಗಳು

- **SDK ದಸ್ತಾವೇಜುಗಳು**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **ತ್ವರಿತ ಉಲ್ಲೇಖ**: `Workshop/FOUNDRY_SDK_QUICKREF.md`

---

## 💡 ಸಲಹೆಗಳು

1. **ಕ್ಲೈಂಟ್‌ಗಳನ್ನು ಕ್ಯಾಶ್ ಮಾಡಿ**: `workshop_utils` ನಿಮಗಾಗಿ ಕ್ಯಾಶ್ ಮಾಡುತ್ತದೆ
2. **ಚಿಕ್ಕ ಮಾದರಿಗಳನ್ನು ಬಳಸಿ**: ಇದರಿಂದ ಪ್ರಾರಂಭಿಸಿ `qwen3-0.6b` ಪರೀಕ್ಷೆಗಾಗಿ
3. **ಬಳಕೆಯ ಅಂಕಿಅಂಶಗಳನ್ನು ಸಕ್ರಿಯಗೊಳಿಸಿ**: ಹೊಂದಿಸಿ `SHOW_USAGE=1` ಟೋಕನ್‌ಗಳನ್ನು ಟ್ರ್ಯಾಕ್ ಮಾಡಲು
4. **ಬ್ಯಾಚ್ ಪ್ರೊಸೆಸಿಂಗ್**: ಬಹು ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ಅನುಕ್ರಮವಾಗಿ ಪ್ರಕ್ರಿಯೆಗೊಳಿಸಿ
5. **ಕಡಿಮೆ max_tokens**: ತ್ವರಿತ ಪ್ರತಿಕ್ರಿಯೆಗಳ ವಿಳಂಬವನ್ನು ಕಡಿಮೆ ಮಾಡುತ್ತದೆ

---

## 🎯 ಮಾದರಿ ವರ್ಕ್‌ಫ್ಲೋಗಳು

### ಎಲ್ಲವನ್ನೂ ಪರೀಕ್ಷಿಸಿ
```bash
python scripts/validate_samples.py
python scripts/test_samples.py --quick
```

### ಮಾದರಿಗಳ ಬೆಂಚ್‌ಮಾರ್ಕ್ ಮಾಡಿ
```bash
cd samples
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=3
python -m session03.benchmark_oss_models
```

### RAG ಪೈಪ್‌ಲೈನ್
```bash
cd samples
set RAG_QUESTION="What is RAG?"
python -m session02.rag_pipeline
```

### ಬಹು-ಏಜೆಂಟ್ ವ್ಯವಸ್ಥೆ
```bash
cd samples
set AGENT_QUESTION="Why edge AI for healthcare?"
python -m session05.agents_orchestrator
```

---

**ತ್ವರಿತ ಸಹಾಯ**: ಯಾವುದೇ ಮಾದರಿಯನ್ನು ರನ್ ಮಾಡಿ `--help` ಇದರಿಂದ `samples` ಡೈರೆಕ್ಟರಿಯಿಂದ ಅಥವಾ ಡಾಕ್‌ಸ್ಟ್ರಿಂಗ್ ಪರಿಶೀಲಿಸಿ:
```bash
python -c "import session01.chat_bootstrap; help(session01.chat_bootstrap)"
```

---

**ಎಲ್ಲಾ ಮಾದರಿಗಳನ್ನು ಅಕ್ಟೋಬರ್ 2025ರಲ್ಲಿ Foundry Local SDKಯ ಅತ್ಯುತ್ತಮ ಅಭ್ಯಾಸಗಳೊಂದಿಗೆ ನವೀಕರಿಸಲಾಗಿದೆ ✨** ✨

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->