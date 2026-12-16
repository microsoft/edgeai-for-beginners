# Workshopeksempler – hurtigreferanse

**Sist oppdatert**: 8. oktober 2025

---

## 🚀 Hurtigstart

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

## 📂 Eksempeloversikt

| Økt | Eksempel | Formål | Tid |
|---------|--------|---------|------|
| 01 | `chat_bootstrap.py` | Grunnleggende chat + strømming | ~30 s |
| 02 | `rag_pipeline.py` | RAG med embeddings | ~45 s |
| 02 | `rag_eval_ragas.py` | RAG-evaluering | ~60 s |
| 03 | `benchmark_oss_models.py` | Modellbenchmarking | ~2 min |
| 04 | `model_compare.py` | SLM kontra LLM | ~45 s |
| 05 | `agents_orchestrator.py` | Multiagentsystem | ~60 s |
| 06 | `models_router.py` | Intentruting | ~45 s |
| 06 | `models_pipeline.py` | Flertrinnspipeline | ~60 s |

---

## 🛠️ Miljøvariabler

### Viktig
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

### Øktspesifikt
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

## ✅ Validering og testing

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

## 🐛 Feilsøking

### Tilkoblingsfeil
```bash
# Check Foundry Local
foundry server status

# Start if needed
foundry server start
foundry run qwen3-0.6b
```

### Importfeil
```bash
# Install missing dependencies
pip install sentence-transformers ragas==0.4.4 datasets

# Or install all
pip install -r Workshop/requirements.txt
```

### Finner ikke modellen
```bash
# List available models
foundry model list

# Download model
foundry model download qwen3-0.6b
```

### Treg ytelse
```bash
# Use smaller model
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b

# Reduce benchmark rounds
set BENCH_ROUNDS=1
```

---

## 📖 Vanlige mønstre

### Grunnleggende chat
```python
from workshop_utils import chat_once

text, usage = chat_once(
    'phi-4-mini',
    messages=[{"role": "user", "content": "Hello"}],
    max_tokens=100,
    temperature=0.7
)
```

### Hent klient
```python
from workshop_utils import get_client

manager, client, model_id = get_client(
    alias='phi-4-mini',
    endpoint=None  # Auto-detect
)
```

### Feilhåndtering
```python
try:
    manager, client, model_id = get_client(alias)
except Exception as e:
    print(f"[ERROR] Failed: {e}")
    print("[INFO] Check: foundry server status")
    sys.exit(1)
```

### Strømming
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

## 📊 Modellvalg

| Modell | Størrelse | Best egnet for | Hastighet |
|-------|------|----------|-------|
| `qwen2.5-0.5b` | 0.5B | Rask klassifisering | ⚡⚡⚡ |
| `qwen2.5-coder-0.5b` | 0.5B | Rask kodegenerering | ⚡⚡⚡ |
| `qwen3-1.7b` | 1.7B | Kreativ skriving | ⚡⚡ |
| `phi-3.5-mini` | 3.5B | Kode, refaktorering | ⚡⚡ |
| `qwen3-0.6b` | 0.6B | Generelt, oppsummering | ⚡⚡⚡ |
| `phi-4-mini` | 4B | Generelt, oppsummering | ⚡⚡ |
| `qwen2.5-7b` | 7B | Kompleks resonnering | ⚡ |

---

## 🔗 Ressurser

- **SDK-dokumentasjon**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Hurtigreferanse**: `Workshop/FOUNDRY_SDK_QUICKREF.md`

---

## 💡 Tips

1. **Mellomlagre klienter**: `workshop_utils` bufrer for deg
2. **Bruk mindre modeller**: Begynn med `qwen3-0.6b` for testing
3. **Aktiver bruksstatistikk**: Angi `SHOW_USAGE=1` for å spore tokener
4. **Batchbehandling**: Behandle flere ledetekster sekvensielt
5. **Senk max_tokens**: Reduserer forsinkelsen for raske svar

---

## 🎯 Eksempelflyter

### Test alt
```bash
python scripts/validate_samples.py
python scripts/test_samples.py --quick
```

### Benchmark modeller
```bash
cd samples
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=3
python -m session03.benchmark_oss_models
```

### RAG-pipeline
```bash
cd samples
set RAG_QUESTION="What is RAG?"
python -m session02.rag_pipeline
```

### Multiagentsystem
```bash
cd samples
set AGENT_QUESTION="Why edge AI for healthcare?"
python -m session05.agents_orchestrator
```

---

**Rask hjelp**: Kjør et hvilket som helst eksempel med `--help` fra `samples` katalogen, eller sjekk docstringen:
```bash
python -c "import session01.chat_bootstrap; help(session01.chat_bootstrap)"
```

---

**Alle eksempler ble oppdatert i oktober 2025 med beste praksis for Foundry Local SDK ✨** ✨

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->