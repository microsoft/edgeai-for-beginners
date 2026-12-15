# Ukázky workshopu – stručná referenční karta

**Poslední aktualizace**: 8. října 2025

---

## 🚀 Rychlý start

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

## 📂 Přehled ukázek

| Relace | Ukázka | Účel | Čas |
|---------|--------|---------|------|
| 01 | `chat_bootstrap.py` | Základní chat + streamování | ~30 s |
| 02 | `rag_pipeline.py` | RAG s embeddings | ~45 s |
| 02 | `rag_eval_ragas.py` | Vyhodnocení RAG | ~60 s |
| 03 | `benchmark_oss_models.py` | Benchmarking modelů | ~2 min |
| 04 | `model_compare.py` | SLM vs. LLM | ~45 s |
| 05 | `agents_orchestrator.py` | Systém s více agenty | ~60 s |
| 06 | `models_router.py` | Směrování záměrů | ~45 s |
| 06 | `models_pipeline.py` | Vícekrokové zpracování | ~60 s |

---

## 🛠️ Proměnné prostředí

### Základní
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

### Specifické pro relaci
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

## ✅ Ověření a testování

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

## 🐛 Řešení problémů

### Chyba připojení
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

### Model nebyl nalezen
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

## 📖 Běžné vzory

### Základní chat
```python
from workshop_utils import chat_once

text, usage = chat_once(
    'phi-4-mini',
    messages=[{"role": "user", "content": "Hello"}],
    max_tokens=100,
    temperature=0.7
)
```

### Získání klienta
```python
from workshop_utils import get_client

manager, client, model_id = get_client(
    alias='phi-4-mini',
    endpoint=None  # Auto-detect
)
```

### Zpracování chyb
```python
try:
    manager, client, model_id = get_client(alias)
except Exception as e:
    print(f"[ERROR] Failed: {e}")
    print("[INFO] Check: foundry server status")
    sys.exit(1)
```

### Streamování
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

## 📊 Výběr modelu

| Model | Velikost | Vhodné pro | Rychlost |
|-------|------|----------|-------|
| `qwen2.5-0.5b` | 0,5B | Rychlá klasifikace | ⚡⚡⚡ |
| `qwen2.5-coder-0.5b` | 0,5B | Rychlé generování kódu | ⚡⚡⚡ |
| `qwen3-1.7b` | 1,7B | Kreativní psaní | ⚡⚡ |
| `phi-3.5-mini` | 3,5B | Kód, refaktoring | ⚡⚡ |
| `qwen3-0.6b` | 0,6B | Obecné použití, shrnutí | ⚡⚡⚡ |
| `phi-4-mini` | 4B | Obecné použití, shrnutí | ⚡⚡ |
| `qwen2.5-7b` | 7B | Složité uvažování | ⚡ |

---

## 🔗 Zdroje

- **Dokumentace SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Stručný přehled**: `Workshop/FOUNDRY_SDK_QUICKREF.md`

---

## 💡 Tipy

1. **Ukládejte klienty do mezipaměti**: `workshop_utils` ukládá do mezipaměti za vás
2. **Používejte menší modely**: Začněte s `qwen3-0.6b` pro testování
3. **Povolte statistiky využití**: Nastavte `SHOW_USAGE=1` ke sledování tokenů
4. **Dávkové zpracování**: Zpracujte více promptů postupně
5. **Snižte max_tokens max_tokens**: Snižuje latenci pro rychlé odpovědi

---

## 🎯 Pracovní postupy ukázek

### Otestujte vše
```bash
python scripts/validate_samples.py
python scripts/test_samples.py --quick
```

### Porovnejte výkon modelů
```bash
cd samples
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=3
python -m session03.benchmark_oss_models
```

### RAG pipeline
```bash
cd samples
set RAG_QUESTION="What is RAG?"
python -m session02.rag_pipeline
```

### Systém s více agenty
```bash
cd samples
set AGENT_QUESTION="Why edge AI for healthcare?"
python -m session05.agents_orchestrator
```

---

**Rychlá nápověda**: Spusťte libovolnou ukázku pomocí `--help` z adresáře `samples` nebo si prohlédněte dokumentační řetězec:
```bash
python -c "import session01.chat_bootstrap; help(session01.chat_bootstrap)"
```

---

**Všechny ukázky byly aktualizovány v říjnu 2025 podle osvědčených postupů pro Foundry Local SDK** ✨

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->