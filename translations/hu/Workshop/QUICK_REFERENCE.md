# Műhelyminták – gyorsreferencia-kártya

**Utolsó frissítés**: 2025. október 8.

---

## 🚀 Gyors kezdés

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

## 📂 Minták áttekintése

| Munkamenet | Minta | Cél | Idő |
|---------|--------|---------|------|
| 01 | `chat_bootstrap.py` | Alapvető csevegés + streamelés | ~30 mp |
| 02 | `rag_pipeline.py` | RAG beágyazásokkal | ~45 mp |
| 02 | `rag_eval_ragas.py` | RAG-kiértékelés | ~60 mp |
| 03 | `benchmark_oss_models.py` | Modell-benchmarkolás | ~2 perc |
| 04 | `model_compare.py` | SLM vs. LLM | ~45 mp |
| 05 | `agents_orchestrator.py` | Többügynökös rendszer | ~60 mp |
| 06 | `models_router.py` | Szándékirányítás | ~45 mp |
| 06 | `models_pipeline.py` | Többlépéses folyamat | ~60 mp |

---

## 🛠️ Környezeti változók

### Alapvető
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

### Munkamenet-specifikus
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

## ✅ Érvényesítés és tesztelés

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

## 🐛 Hibaelhárítás

### Kapcsolódási hiba
```bash
# Check Foundry Local
foundry server status

# Start if needed
foundry server start
foundry run qwen3-0.6b
```

### Importálási hiba
```bash
# Install missing dependencies
pip install sentence-transformers ragas==0.4.4 datasets

# Or install all
pip install -r Workshop/requirements.txt
```

### A modell nem található
```bash
# List available models
foundry model list

# Download model
foundry model download qwen3-0.6b
```

### Lassú teljesítmény
```bash
# Use smaller model
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b

# Reduce benchmark rounds
set BENCH_ROUNDS=1
```

---

## 📖 Gyakori minták

### Alapvető csevegés
```python
from workshop_utils import chat_once

text, usage = chat_once(
    'phi-4-mini',
    messages=[{"role": "user", "content": "Hello"}],
    max_tokens=100,
    temperature=0.7
)
```

### Kliens lekérése
```python
from workshop_utils import get_client

manager, client, model_id = get_client(
    alias='phi-4-mini',
    endpoint=None  # Auto-detect
)
```

### Hibakezelés
```python
try:
    manager, client, model_id = get_client(alias)
except Exception as e:
    print(f"[ERROR] Failed: {e}")
    print("[INFO] Check: foundry server status")
    sys.exit(1)
```

### Streamelés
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

## 📊 Modellválasztás

| Modell | Méret | Ideális felhasználás | Sebesség |
|-------|------|----------|-------|
| `qwen2.5-0.5b` | 0,5B | Gyors osztályozás | ⚡⚡⚡ |
| `qwen2.5-coder-0.5b` | 0,5B | Gyors kódgenerálás | ⚡⚡⚡ |
| `qwen3-1.7b` | 1,7B | Kreatív írás | ⚡⚡ |
| `phi-3.5-mini` | 3,5B | Kód, refaktorálás | ⚡⚡ |
| `qwen3-0.6b` | 0,6B | Általános felhasználás, összefoglalás | ⚡⚡⚡ |
| `phi-4-mini` | 4B | Általános felhasználás, összefoglalás | ⚡⚡ |
| `qwen2.5-7b` | 7B | Összetett gondolkodás | ⚡ |

---

## 🔗 Források

- **SDK-dokumentáció**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Gyors referencia**: `Workshop/FOUNDRY_SDK_QUICKREF.md`

---

## 💡 Tippek

1. **Gyorsítótárazd a klienseket**: `workshop_utils` gyorsítótárat hoz létre neked
2. **Használj kisebb modelleket**: Kezdd el használni a `qwen3-0.6b` teszteléshez
3. **Engedélyezd a használati statisztikákat**: Állítsd be `SHOW_USAGE=1` a tokenek nyomon követéséhez
4. **Kötegelt feldolgozás**: Több prompt egymás utáni feldolgozása
5. **Csökkentsd a max_tokens**: A gyors válaszok késleltetésének csökkentése érdekében

---

## 🎯 Mintafolyamatok

### Tesztelj mindent
```bash
python scripts/validate_samples.py
python scripts/test_samples.py --quick
```

### Végezz benchmarkot a modelleken
```bash
cd samples
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=3
python -m session03.benchmark_oss_models
```

### RAG-folyamat
```bash
cd samples
set RAG_QUESTION="What is RAG?"
python -m session02.rag_pipeline
```

### Többügynökös rendszer
```bash
cd samples
set AGENT_QUESTION="Why edge AI for healthcare?"
python -m session05.agents_orchestrator
```

---

**Gyors segítség**: Futtass bármelyik mintát ezzel: `--help` a `samples` könyvtárból, vagy nézd meg a docstringet:
```bash
python -c "import session01.chat_bootstrap; help(session01.chat_bootstrap)"
```

---

**Minden minta frissítve 2025 októberében a Foundry Local SDK bevált gyakorlataival** ✨

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->