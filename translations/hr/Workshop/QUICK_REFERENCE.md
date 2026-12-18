# Uzorci za radionicu – kratki referentni vodič

**Posljednje ažuriranje**: 8. listopada 2025.

---

## 🚀 Brzi početak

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

## 📂 Pregled uzoraka

| Sesija | Uzorak | Svrha | Trajanje |
|---------|--------|---------|------|
| 01 | `chat_bootstrap.py` | Osnovni chat + strujanje | ~30 s |
| 02 | `rag_pipeline.py` | RAG s ugrađivanjima | ~45 s |
| 02 | `rag_eval_ragas.py` | Procjena RAG-a | ~60 s |
| 03 | `benchmark_oss_models.py` | Usporedba performansi modela | ~2 min |
| 04 | `model_compare.py` | SLM nasuprot LLM-u | ~45 s |
| 05 | `agents_orchestrator.py` | Višeagentski sustav | ~60 s |
| 06 | `models_router.py` | Usmjeravanje prema namjeri | ~45 s |
| 06 | `models_pipeline.py` | Višestupanjski tijek rada | ~60 s |

---

## 🛠️ Varijable okruženja

### Osnovno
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

### Specifično za sesiju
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

## ✅ Provjera valjanosti i testiranje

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

## 🐛 Otklanjanje poteškoća

### Pogreška povezivanja
```bash
# Check Foundry Local
foundry server status

# Start if needed
foundry server start
foundry run qwen3-0.6b
```

### Pogreška pri uvozu
```bash
# Install missing dependencies
pip install sentence-transformers ragas==0.4.4 datasets

# Or install all
pip install -r Workshop/requirements.txt
```

### Model nije pronađen
```bash
# List available models
foundry model list

# Download model
foundry model download qwen3-0.6b
```

### Spor rad
```bash
# Use smaller model
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b

# Reduce benchmark rounds
set BENCH_ROUNDS=1
```

---

## 📖 Uobičajeni obrasci

### Osnovni chat
```python
from workshop_utils import chat_once

text, usage = chat_once(
    'phi-4-mini',
    messages=[{"role": "user", "content": "Hello"}],
    max_tokens=100,
    temperature=0.7
)
```

### Dohvaćanje klijenta
```python
from workshop_utils import get_client

manager, client, model_id = get_client(
    alias='phi-4-mini',
    endpoint=None  # Auto-detect
)
```

### Rukovanje pogreškama
```python
try:
    manager, client, model_id = get_client(alias)
except Exception as e:
    print(f"[ERROR] Failed: {e}")
    print("[INFO] Check: foundry server status")
    sys.exit(1)
```

### Strujanje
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

## 📊 Odabir modela

| Model | Veličina | Najprikladniji za | Brzina |
|-------|------|----------|-------|
| `qwen2.5-0.5b` | 0.5B | Brza klasifikacija | ⚡⚡⚡ |
| `qwen2.5-coder-0.5b` | 0.5B | Brzo generiranje koda | ⚡⚡⚡ |
| `qwen3-1.7b` | 1.7B | Kreativno pisanje | ⚡⚡ |
| `phi-3.5-mini` | 3.5B | Kod, refaktoriranje | ⚡⚡ |
| `qwen3-0.6b` | 0.6B | Opća namjena, sažeci | ⚡⚡⚡ |
| `phi-4-mini` | 4B | Opća namjena, sažeci | ⚡⚡ |
| `qwen2.5-7b` | 7B | Složeno zaključivanje | ⚡ |

---

## 🔗 Resursi

- **Dokumentacija SDK-a**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Brzi pregled**: `Workshop/FOUNDRY_SDK_QUICKREF.md`

---

## 💡 Savjeti

1. **Predmemorirajte klijente**: `workshop_utils` predmemorira za vas
2. **Koristite manje modele**: Započnite s `qwen3-0.6b` za testiranje
3. **Omogućite statistiku korištenja**: Postavite `SHOW_USAGE=1` za praćenje tokena
4. **Skupna obrada**: Obradite više upita uzastopno
5. **Smanjite max_tokens**: Smanjuje latenciju za brze odgovore

---

## 🎯 Primjeri tijekova rada

### Testirajte sve
```bash
python scripts/validate_samples.py
python scripts/test_samples.py --quick
```

### Usporedite performanse modela
```bash
cd samples
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=3
python -m session03.benchmark_oss_models
```

### RAG tijek rada
```bash
cd samples
set RAG_QUESTION="What is RAG?"
python -m session02.rag_pipeline
```

### Višeagentski sustav
```bash
cd samples
set AGENT_QUESTION="Why edge AI for healthcare?"
python -m session05.agents_orchestrator
```

---

**Brza pomoć**: Pokrenite bilo koji uzorak pomoću `--help` iz direktorija `samples` ili provjerite docstring:
```bash
python -c "import session01.chat_bootstrap; help(session01.chat_bootstrap)"
```

---

**Svi su uzorci ažurirani u listopadu 2025. prema najboljim praksama za Foundry Local SDK ✨** ✨

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->