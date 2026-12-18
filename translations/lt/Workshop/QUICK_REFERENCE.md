# Dirbtuvių pavyzdžiai – trumpa atmintinė

**Atnaujinta**: 2025 m. spalio 8 d.

---

## 🚀 Greita pradžia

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

## 📂 Pavyzdžių apžvalga

| Sesija | Pavyzdys | Paskirtis | Trukmė |
|---------|--------|---------|------|
| 01 | `chat_bootstrap.py` | Pagrindinis pokalbis + srautinis perdavimas | ~30 s |
| 02 | `rag_pipeline.py` | RAG su įterpiniais | ~45 s |
| 02 | `rag_eval_ragas.py` | RAG vertinimas | ~60 s |
| 03 | `benchmark_oss_models.py` | Modelių našumo palyginimas | ~2 min. |
| 04 | `model_compare.py` | SLM ir LLM palyginimas | ~45 s |
| 05 | `agents_orchestrator.py` | Daugiaveikė sistema | ~60 s |
| 06 | `models_router.py` | Užklausų nukreipimas pagal ketinimą | ~45 s |
| 06 | `models_pipeline.py` | Kelių etapų procesas | ~60 s |

---

## 🛠️ Aplinkos kintamieji

### Būtini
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

### Konkrečiai sesijai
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

## ✅ Patikra ir testavimas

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

## 🐛 Trikčių šalinimas

### Ryšio klaida
```bash
# Check Foundry Local
foundry server status

# Start if needed
foundry server start
foundry run qwen3-0.6b
```

### Importavimo klaida
```bash
# Install missing dependencies
pip install sentence-transformers ragas==0.4.4 datasets

# Or install all
pip install -r Workshop/requirements.txt
```

### Modelis nerastas
```bash
# List available models
foundry model list

# Download model
foundry model download qwen3-0.6b
```

### Lėtas veikimas
```bash
# Use smaller model
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b

# Reduce benchmark rounds
set BENCH_ROUNDS=1
```

---

## 📖 Dažniausi šablonai

### Pagrindinis pokalbis
```python
from workshop_utils import chat_once

text, usage = chat_once(
    'phi-4-mini',
    messages=[{"role": "user", "content": "Hello"}],
    max_tokens=100,
    temperature=0.7
)
```

### Gauti klientą
```python
from workshop_utils import get_client

manager, client, model_id = get_client(
    alias='phi-4-mini',
    endpoint=None  # Auto-detect
)
```

### Klaidų apdorojimas
```python
try:
    manager, client, model_id = get_client(alias)
except Exception as e:
    print(f"[ERROR] Failed: {e}")
    print("[INFO] Check: foundry server status")
    sys.exit(1)
```

### Srautinis perdavimas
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

## 📊 Modelio pasirinkimas

| Modelis | Dydis | Tinka | Sparta |
|-------|------|----------|-------|
| `qwen2.5-0.5b` | 0,5B | Greitai klasifikacijai | ⚡⚡⚡ |
| `qwen2.5-coder-0.5b` | 0,5B | Greitam kodo generavimui | ⚡⚡⚡ |
| `qwen3-1.7b` | 1,7B | Kūrybiniam rašymui | ⚡⚡ |
| `phi-3.5-mini` | 3,5B | Kodui, refaktorizavimui | ⚡⚡ |
| `qwen3-0.6b` | 0,6B | Bendrosioms užduotims, santraukoms | ⚡⚡⚡ |
| `phi-4-mini` | 4B | Bendrosioms užduotims, santraukoms | ⚡⚡ |
| `qwen2.5-7b` | 7B | Sudėtingam samprotavimui | ⚡ |

---

## 🔗 Ištekliai

- **SDK dokumentacija**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Trumpa atmintinė**: `Workshop/FOUNDRY_SDK_QUICKREF.md`

---

## 💡 Patarimai

1. **Saugokite klientus talpykloje**: `workshop_utils` talpykloje išsaugo už jus
2. **Naudokite mažesnius modelius**: Pradėkite nuo `qwen3-0.6b` bandymams
3. **Įjunkite naudojimo statistiką**: Nustatykite `SHOW_USAGE=1` kad galėtumėte stebėti žetonus
4. **Paketinis apdorojimas**: Nuosekliai apdorokite kelias užklausas
5. **Sumažinkite max_tokens**: Sumažina greitų atsakymų delsą

---

## 🎯 Pavyzdinės darbo eigos

### Išbandyti viską
```bash
python scripts/validate_samples.py
python scripts/test_samples.py --quick
```

### Palyginti modelių našumą
```bash
cd samples
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=3
python -m session03.benchmark_oss_models
```

### RAG procesas
```bash
cd samples
set RAG_QUESTION="What is RAG?"
python -m session02.rag_pipeline
```

### Daugiaveikė sistema
```bash
cd samples
set AGENT_QUESTION="Why edge AI for healthcare?"
python -m session05.agents_orchestrator
```

---

**Greita pagalba**: Paleiskite bet kurį pavyzdį naudodami `--help` iš `samples` katalogo arba peržiūrėkite dokumentacijos eilutę:
```bash
python -c "import session01.chat_bootstrap; help(session01.chat_bootstrap)"
```

---

**Visi pavyzdžiai atnaujinti 2025 m. spalį, laikantis geriausios Foundry Local SDK naudojimo praktikos** ✨

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->