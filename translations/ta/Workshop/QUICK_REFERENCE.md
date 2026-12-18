# பயிற்சிப் பட்டறை மாதிரிகள் - விரைவு குறிப்பு அட்டை

**கடைசியாகப் புதுப்பிக்கப்பட்டது**: அக்டோபர் 8, 2025

---

## 🚀 விரைவுத் தொடக்கம்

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

## 📂 மாதிரி மேலோட்டம்

| அமர்வு | மாதிரி | நோக்கம் | நேரம் |
|---------|--------|---------|------|
| 01 | `chat_bootstrap.py` | அடிப்படை உரையாடல் + ஸ்ட்ரீமிங் | ~30 வி |
| 02 | `rag_pipeline.py` | எம்பெடிங்குகளுடன் RAG | ~45 வி |
| 02 | `rag_eval_ragas.py` | RAG மதிப்பீடு | ~60 வி |
| 03 | `benchmark_oss_models.py` | மாதிரி செயல்திறன் ஒப்பீடு | ~2 நி |
| 04 | `model_compare.py` | SLM மற்றும் LLM ஒப்பீடு | ~45 வி |
| 05 | `agents_orchestrator.py` | பல முகவர் அமைப்பு | ~60 வி |
| 06 | `models_router.py` | நோக்க வழிமாற்றம் | ~45 வி |
| 06 | `models_pipeline.py` | பல-படி செயலாக்கத் தொடர் | ~60 வி |

---

## 🛠️ சூழல் மாறிகள்

### அத்தியாவசியமானவை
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

### அமர்வுக்குரியவை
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

## ✅ சரிபார்த்தல் மற்றும் சோதனை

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

## 🐛 சிக்கல் தீர்த்தல்

### இணைப்புப் பிழை
```bash
# Check Foundry Local
foundry server status

# Start if needed
foundry server start
foundry run qwen3-0.6b
```

### இறக்குமதிப் பிழை
```bash
# Install missing dependencies
pip install sentence-transformers ragas==0.4.4 datasets

# Or install all
pip install -r Workshop/requirements.txt
```

### மாதிரி கிடைக்கவில்லை
```bash
# List available models
foundry model list

# Download model
foundry model download qwen3-0.6b
```

### மெதுவான செயல்திறன்
```bash
# Use smaller model
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b

# Reduce benchmark rounds
set BENCH_ROUNDS=1
```

---

## 📖 பொதுவான வடிவங்கள்

### அடிப்படை உரையாடல்
```python
from workshop_utils import chat_once

text, usage = chat_once(
    'phi-4-mini',
    messages=[{"role": "user", "content": "Hello"}],
    max_tokens=100,
    temperature=0.7
)
```

### கிளையண்டைப் பெறுதல்
```python
from workshop_utils import get_client

manager, client, model_id = get_client(
    alias='phi-4-mini',
    endpoint=None  # Auto-detect
)
```

### பிழையைக் கையாளுதல்
```python
try:
    manager, client, model_id = get_client(alias)
except Exception as e:
    print(f"[ERROR] Failed: {e}")
    print("[INFO] Check: foundry server status")
    sys.exit(1)
```

### ஸ்ட்ரீமிங்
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

## 📊 மாதிரித் தேர்வு

| மாதிரி | அளவு | சிறந்த பயன்பாடு | வேகம் |
|-------|------|----------|-------|
| `qwen2.5-0.5b` | 0.5B | விரைவான வகைப்படுத்தல் | ⚡⚡⚡ |
| `qwen2.5-coder-0.5b` | 0.5B | விரைவான குறியீடு உருவாக்கம் | ⚡⚡⚡ |
| `qwen3-1.7b` | 1.7B | படைப்பாற்றல் எழுத்து | ⚡⚡ |
| `phi-3.5-mini` | 3.5B | குறியீடு, மறுசீரமைத்தல் | ⚡⚡ |
| `qwen3-0.6b` | 0.6B | பொதுப் பயன்பாடு, சுருக்கம் | ⚡⚡⚡ |
| `phi-4-mini` | 4B | பொதுப் பயன்பாடு, சுருக்கம் | ⚡⚡ |
| `qwen2.5-7b` | 7B | சிக்கலான பகுத்தறிவு | ⚡ |

---

## 🔗 வளங்கள்

- **SDK ஆவணங்கள்**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **விரைவு குறிப்பு**: `Workshop/FOUNDRY_SDK_QUICKREF.md`

---

## 💡 குறிப்புகள்

1. **கிளையண்டுகளைத் தேக்ககப்படுத்துங்கள்**: `workshop_utils` உங்களுக்காகத் தேக்ககப்படுத்தும்
2. **சிறிய மாதிரிகளைப் பயன்படுத்துங்கள்**: இதிலிருந்து தொடங்குங்கள் `qwen3-0.6b` சோதனைக்காக
3. **பயன்பாட்டுப் புள்ளிவிவரங்களை இயக்கவும்**: அமைக்கவும் `SHOW_USAGE=1` டோக்கன்களைக் கண்காணிக்க
4. **தொகுப்புச் செயலாக்கம்**: பல ப்ராம்ப்ட்களை வரிசையாகச் செயலாக்குங்கள்
5. **குறைக்கவும் max_tokens**: விரைவான பதில்களுக்கான தாமதத்தைக் குறைக்கிறது

---

## 🎯 மாதிரி பணிச்செயல் தொடர்கள்

### அனைத்தையும் சோதிக்கவும்
```bash
python scripts/validate_samples.py
python scripts/test_samples.py --quick
```

### மாதிரிகளின் செயல்திறனை ஒப்பிடுங்கள்
```bash
cd samples
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=3
python -m session03.benchmark_oss_models
```

### RAG செயலாக்கத் தொடர்
```bash
cd samples
set RAG_QUESTION="What is RAG?"
python -m session02.rag_pipeline
```

### பல முகவர் அமைப்பு
```bash
cd samples
set AGENT_QUESTION="Why edge AI for healthcare?"
python -m session05.agents_orchestrator
```

---

**விரைவு உதவி**: எந்த மாதிரியையும் இயக்கவும் `--help` கோப்பகத்திலிருந்து `samples` அல்லது docstring-ஐப் பார்க்கவும்:
```bash
python -c "import session01.chat_bootstrap; help(session01.chat_bootstrap)"
```

---

**அனைத்து மாதிரிகளும் Foundry Local SDK சிறந்த நடைமுறைகளுடன் அக்டோபர் 2025-இல் புதுப்பிக்கப்பட்டன ✨** ✨

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->