# Workshopvoorbeelden - beknopte referentiekaart

**Laatst bijgewerkt**: 8 oktober 2025

---

## 🚀 Snel aan de slag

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

## 📂 Overzicht van voorbeelden

| Sessie | Voorbeeld | Doel | Tijd |
|---------|--------|---------|------|
| 01 | `chat_bootstrap.py` | Eenvoudige chat + streaming | ~30s |
| 02 | `rag_pipeline.py` | RAG met embeddings | ~45s |
| 02 | `rag_eval_ragas.py` | RAG-evaluatie | ~60s |
| 03 | `benchmark_oss_models.py` | Modelbenchmarking | ~2m |
| 04 | `model_compare.py` | SLM versus LLM | ~45s |
| 05 | `agents_orchestrator.py` | Multi-agentsysteem | ~60s |
| 06 | `models_router.py` | Intentieroutering | ~45s |
| 06 | `models_pipeline.py` | Pipeline met meerdere stappen | ~60s |

---

## 🛠️ Omgevingsvariabelen

### Essentieel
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

### Sessiespecifiek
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

## ✅ Validatie en testen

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

## 🐛 Problemen oplossen

### Verbindingsfout
```bash
# Check Foundry Local
foundry server status

# Start if needed
foundry server start
foundry run qwen3-0.6b
```

### Importfout
```bash
# Install missing dependencies
pip install sentence-transformers ragas==0.4.4 datasets

# Or install all
pip install -r Workshop/requirements.txt
```

### Model niet gevonden
```bash
# List available models
foundry model list

# Download model
foundry model download qwen3-0.6b
```

### Trage prestaties
```bash
# Use smaller model
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b

# Reduce benchmark rounds
set BENCH_ROUNDS=1
```

---

## 📖 Veelgebruikte patronen

### Eenvoudige chat
```python
from workshop_utils import chat_once

text, usage = chat_once(
    'phi-4-mini',
    messages=[{"role": "user", "content": "Hello"}],
    max_tokens=100,
    temperature=0.7
)
```

### Client ophalen
```python
from workshop_utils import get_client

manager, client, model_id = get_client(
    alias='phi-4-mini',
    endpoint=None  # Auto-detect
)
```

### Foutafhandeling
```python
try:
    manager, client, model_id = get_client(alias)
except Exception as e:
    print(f"[ERROR] Failed: {e}")
    print("[INFO] Check: foundry server status")
    sys.exit(1)
```

### Streaming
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

## 📊 Model kiezen

| Model | Grootte | Geschikt voor | Snelheid |
|-------|------|----------|-------|
| `qwen2.5-0.5b` | 0.5B | Snelle classificatie | ⚡⚡⚡ |
| `qwen2.5-coder-0.5b` | 0.5B | Snel code genereren | ⚡⚡⚡ |
| `qwen3-1.7b` | 1.7B | Creatief schrijven | ⚡⚡ |
| `phi-3.5-mini` | 3.5B | Code, refactoring | ⚡⚡ |
| `qwen3-0.6b` | 0.6B | Algemeen, samenvatten | ⚡⚡⚡ |
| `phi-4-mini` | 4B | Algemeen, samenvatten | ⚡⚡ |
| `qwen2.5-7b` | 7B | Complex redeneren | ⚡ |

---

## 🔗 Bronnen

- **SDK-documentatie**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Snelle referentie**: `Workshop/FOUNDRY_SDK_QUICKREF.md`

---

## 💡 Tips

1. **Clients cachen**: `workshop_utils` cacht voor je
2. **Gebruik kleinere modellen**: Begin met `qwen3-0.6b` om te testen
3. **Gebruiksstatistieken inschakelen**: Stel `SHOW_USAGE=1` in om tokens bij te houden
4. **Batchverwerking**: Verwerk meerdere prompts achter elkaar
5. **Verlaag max_tokens**: Verlaagt de latentie voor snelle reacties

---

## 🎯 Voorbeeldworkflows

### Test alles
```bash
python scripts/validate_samples.py
python scripts/test_samples.py --quick
```

### Modellen benchmarken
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

### Multi-agentsysteem
```bash
cd samples
set AGENT_QUESTION="Why edge AI for healthcare?"
python -m session05.agents_orchestrator
```

---

**Snelle hulp**: Voer elk voorbeeld uit met `--help` uit de `samples` map of controleer de docstring:
```bash
python -c "import session01.chat_bootstrap; help(session01.chat_bootstrap)"
```

---

**Alle voorbeelden zijn in oktober 2025 bijgewerkt met best practices voor de Foundry Local SDK ✨** ✨

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->