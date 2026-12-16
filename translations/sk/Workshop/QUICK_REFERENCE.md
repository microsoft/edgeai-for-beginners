# Ukážky workshopu – stručná referenčná príručka

**Posledná aktualizácia**: 8. októbra 2025

---

## 🚀 Rýchly štart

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

## 📂 Prehľad ukážok

| Relácia | Ukážka | Účel | Čas |
|---------|--------|---------|------|
| 01 | `chat_bootstrap.py` | Základný chat + streamovanie | ~30 s |
| 02 | `rag_pipeline.py` | RAG s embeddingami | ~45 s |
| 02 | `rag_eval_ragas.py` | Vyhodnocovanie RAG | ~60 s |
| 03 | `benchmark_oss_models.py` | Porovnávanie výkonu modelov | ~2 min |
| 04 | `model_compare.py` | SLM vs. LLM | ~45 s |
| 05 | `agents_orchestrator.py` | Systém s viacerými agentmi | ~60 s |
| 06 | `models_router.py` | Smerovanie zámerov | ~45 s |
| 06 | `models_pipeline.py` | Viackrokový proces | ~60 s |

---

## 🛠️ Premenné prostredia

### Základné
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

### Špecifické pre reláciu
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

## ✅ Overovanie a testovanie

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

## 🐛 Riešenie problémov

### Chyba pripojenia
```bash
# Check Foundry Local
foundry server status

# Start if needed
foundry server start
foundry run qwen3-0.6b
```

### Chyba importu
```bash
# Install missing dependencies
pip install sentence-transformers ragas==0.4.4 datasets

# Or install all
pip install -r Workshop/requirements.txt
```

### Model sa nenašiel
```bash
# List available models
foundry model list

# Download model
foundry model download qwen3-0.6b
```

### Pomalý výkon
```bash
# Use smaller model
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b

# Reduce benchmark rounds
set BENCH_ROUNDS=1
```

---

## 📖 Bežné vzory

### Základný chat
```python
from workshop_utils import chat_once

text, usage = chat_once(
    'phi-4-mini',
    messages=[{"role": "user", "content": "Hello"}],
    max_tokens=100,
    temperature=0.7
)
```

### Získanie klienta
```python
from workshop_utils import get_client

manager, client, model_id = get_client(
    alias='phi-4-mini',
    endpoint=None  # Auto-detect
)
```

### Spracovanie chýb
```python
try:
    manager, client, model_id = get_client(alias)
except Exception as e:
    print(f"[ERROR] Failed: {e}")
    print("[INFO] Check: foundry server status")
    sys.exit(1)
```

### Streamovanie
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

## 📊 Výber modelu

| Model | Veľkosť | Najvhodnejšie na | Rýchlosť |
|-------|------|----------|-------|
| `qwen2.5-0.5b` | 0,5B | Rýchla klasifikácia | ⚡⚡⚡ |
| `qwen2.5-coder-0.5b` | 0,5B | Rýchle generovanie kódu | ⚡⚡⚡ |
| `qwen3-1.7b` | 1,7B | Tvorivé písanie | ⚡⚡ |
| `phi-3.5-mini` | 3,5B | Kód, refaktoring | ⚡⚡ |
| `qwen3-0.6b` | 0,6B | Všeobecné úlohy, sumarizácia | ⚡⚡⚡ |
| `phi-4-mini` | 4B | Všeobecné úlohy, sumarizácia | ⚡⚡ |
| `qwen2.5-7b` | 7B | Zložité uvažovanie | ⚡ |

---

## 🔗 Zdroje

- **Dokumentácia SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Stručná príručka**: `Workshop/FOUNDRY_SDK_QUICKREF.md`

---

## 💡 Tipy

1. **Ukladajte klientov do vyrovnávacej pamäte**: `workshop_utils` ukladá ich do vyrovnávacej pamäte za vás
2. **Používajte menšie modely**: Začnite s `qwen3-0.6b` na testovanie
3. **Povoľte štatistiky používania**: Nastavte `SHOW_USAGE=1` na sledovanie počtu tokenov
4. **Dávkové spracovanie**: Postupne spracujte viacero promptov
5. **Znížte hodnotu max_tokens**: Skráti čas odozvy pri rýchlych odpovediach

---

## 🎯 Pracovné postupy ukážok

### Otestujte všetko
```bash
python scripts/validate_samples.py
python scripts/test_samples.py --quick
```

### Porovnajte výkon modelov
```bash
cd samples
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=3
python -m session03.benchmark_oss_models
```

### Proces RAG
```bash
cd samples
set RAG_QUESTION="What is RAG?"
python -m session02.rag_pipeline
```

### Systém s viacerými agentmi
```bash
cd samples
set AGENT_QUESTION="Why edge AI for healthcare?"
python -m session05.agents_orchestrator
```

---

**Rýchla pomoc**: Spustite ľubovoľnú ukážku pomocou `--help` z adresára `samples` alebo si pozrite docstring:
```bash
python -c "import session01.chat_bootstrap; help(session01.chat_bootstrap)"
```

---

**Všetky ukážky boli aktualizované v októbri 2025 v súlade s osvedčenými postupmi Foundry Local SDK** ✨

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->