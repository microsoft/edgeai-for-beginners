# Kadi ya Marejeleo ya Haraka ya Sampuli za Warsha

**Ilisasishwa Mwisho**: Oktoba 8, 2025

---

## 🚀 Anza Haraka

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

## 📂 Muhtasari wa Sampuli

| Kipindi | Sampuli | Kusudi | Muda |
|---------|--------|---------|------|
| 01 | `chat_bootstrap.py` | Gumzo la msingi + utiririshaji | ~sekunde 30 |
| 02 | `rag_pipeline.py` | RAG yenye embeddings | ~sekunde 45 |
| 02 | `rag_eval_ragas.py` | Tathmini ya RAG | ~sekunde 60 |
| 03 | `benchmark_oss_models.py` | Ulinganishaji wa modeli | ~dakika 2 |
| 04 | `model_compare.py` | SLM dhidi ya LLM | ~sekunde 45 |
| 05 | `agents_orchestrator.py` | Mfumo wa mawakala wengi | ~sekunde 60 |
| 06 | `models_router.py` | Uelekezaji wa dhamira | ~sekunde 45 |
| 06 | `models_pipeline.py` | Mchakato wa hatua nyingi | ~sekunde 60 |

---

## 🛠️ Vigeu vya Mazingira

### Muhimu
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

### Mahususi kwa Kipindi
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

## ✅ Uthibitishaji na Majaribio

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

## 🐛 Utatuzi wa Matatizo

### Hitilafu ya Muunganisho
```bash
# Check Foundry Local
foundry server status

# Start if needed
foundry server start
foundry run qwen3-0.6b
```

### Hitilafu ya Uingizaji
```bash
# Install missing dependencies
pip install sentence-transformers ragas==0.4.4 datasets

# Or install all
pip install -r Workshop/requirements.txt
```

### Modeli Haipatikani
```bash
# List available models
foundry model list

# Download model
foundry model download qwen3-0.6b
```

### Utendaji wa Polepole
```bash
# Use smaller model
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b

# Reduce benchmark rounds
set BENCH_ROUNDS=1
```

---

## 📖 Miundo ya Kawaida

### Gumzo la Msingi
```python
from workshop_utils import chat_once

text, usage = chat_once(
    'phi-4-mini',
    messages=[{"role": "user", "content": "Hello"}],
    max_tokens=100,
    temperature=0.7
)
```

### Pata Mteja
```python
from workshop_utils import get_client

manager, client, model_id = get_client(
    alias='phi-4-mini',
    endpoint=None  # Auto-detect
)
```

### Utunzaji wa Hitilafu
```python
try:
    manager, client, model_id = get_client(alias)
except Exception as e:
    print(f"[ERROR] Failed: {e}")
    print("[INFO] Check: foundry server status")
    sys.exit(1)
```

### Utiririshaji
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

## 📊 Uteuzi wa Modeli

| Modeli | Ukubwa | Inafaa kwa | Kasi |
|-------|------|----------|-------|
| `qwen2.5-0.5b` | 0.5B | Uainishaji wa haraka | ⚡⚡⚡ |
| `qwen2.5-coder-0.5b` | 0.5B | Uzalishaji wa haraka wa msimbo | ⚡⚡⚡ |
| `qwen3-1.7b` | 1.7B | Uandishi bunifu | ⚡⚡ |
| `phi-3.5-mini` | 3.5B | Msimbo, urekebishaji wa msimbo | ⚡⚡ |
| `qwen3-0.6b` | 0.6B | Matumizi ya jumla, muhtasari | ⚡⚡⚡ |
| `phi-4-mini` | 4B | Matumizi ya jumla, muhtasari | ⚡⚡ |
| `qwen2.5-7b` | 7B | Uwezo changamano wa kufikiri | ⚡ |

---

## 🔗 Rasilimali

- **Hati za SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Marejeleo ya Haraka**: `Workshop/FOUNDRY_SDK_QUICKREF.md`

---

## 💡 Vidokezo

1. **Weka wateja kwenye akiba**: `workshop_utils` huwahifadhi kwenye akiba kwa ajili yako
2. **Tumia modeli ndogo**: Anza na `qwen3-0.6b` kwa majaribio
3. **Wezesha takwimu za matumizi**: Weka `SHOW_USAGE=1` ili kufuatilia tokeni
4. **Uchakataji wa kundi**: Chakata vidokezo vingi mfululizo
5. **Punguza max_tokens max_tokens**: Hupunguza ucheleweshaji kwa majibu ya haraka

---

## 🎯 Mitiririko ya Kazi ya Sampuli

### Jaribu Kila Kitu
```bash
python scripts/validate_samples.py
python scripts/test_samples.py --quick
```

### Linganisha Modeli
```bash
cd samples
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=3
python -m session03.benchmark_oss_models
```

### Mchakato wa RAG
```bash
cd samples
set RAG_QUESTION="What is RAG?"
python -m session02.rag_pipeline
```

### Mfumo wa Mawakala Wengi
```bash
cd samples
set AGENT_QUESTION="Why edge AI for healthcare?"
python -m session05.agents_orchestrator
```

---

**Msaada wa Haraka**: Endesha sampuli yoyote kwa kutumia `--help` kutoka kwenye `samples` saraka au angalia docstring:
```bash
python -c "import session01.chat_bootstrap; help(session01.chat_bootstrap)"
```

---

**Sampuli zote zilisasaishwa Oktoba 2025 kwa kufuata mbinu bora za Foundry Local SDK** ✨

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->