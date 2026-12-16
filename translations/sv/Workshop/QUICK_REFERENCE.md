# Workshopexempel – snabbguide

**Senast uppdaterad**: 8 oktober 2025

---

## 🚀 Snabbstart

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

## 📂 Översikt över exempel

| Tillfälle | Exempel | Syfte | Tid |
|---------|--------|---------|------|
| 01 | `chat_bootstrap.py` | Grundläggande chatt + strömning | ~30 s |
| 02 | `rag_pipeline.py` | RAG med inbäddningar | ~45 s |
| 02 | `rag_eval_ragas.py` | RAG-utvärdering | ~60 s |
| 03 | `benchmark_oss_models.py` | Modellbenchmarking | ~2 min |
| 04 | `model_compare.py` | SLM kontra LLM | ~45 s |
| 05 | `agents_orchestrator.py` | Multiagentsystem | ~60 s |
| 06 | `models_router.py` | Intentdirigering | ~45 s |
| 06 | `models_pipeline.py` | Flerstegspipeline | ~60 s |

---

## 🛠️ Miljövariabler

### Nödvändiga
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

### Sessionsspecifika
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

## ✅ Validering och testning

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

## 🐛 Felsökning

### Anslutningsfel
```bash
# Check Foundry Local
foundry server status

# Start if needed
foundry server start
foundry run qwen3-0.6b
```

### Importfel
```bash
# Install missing dependencies
pip install sentence-transformers ragas==0.4.4 datasets

# Or install all
pip install -r Workshop/requirements.txt
```

### Modellen hittas inte
```bash
# List available models
foundry model list

# Download model
foundry model download qwen3-0.6b
```

### Långsam prestanda
```bash
# Use smaller model
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b

# Reduce benchmark rounds
set BENCH_ROUNDS=1
```

---

## 📖 Vanliga mönster

### Grundläggande chatt
```python
from workshop_utils import chat_once

text, usage = chat_once(
    'phi-4-mini',
    messages=[{"role": "user", "content": "Hello"}],
    max_tokens=100,
    temperature=0.7
)
```

### Hämta klient
```python
from workshop_utils import get_client

manager, client, model_id = get_client(
    alias='phi-4-mini',
    endpoint=None  # Auto-detect
)
```

### Felhantering
```python
try:
    manager, client, model_id = get_client(alias)
except Exception as e:
    print(f"[ERROR] Failed: {e}")
    print("[INFO] Check: foundry server status")
    sys.exit(1)
```

### Strömning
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

## 📊 Modellval

| Modell | Storlek | Passar bäst för | Hastighet |
|-------|------|----------|-------|
| `qwen2.5-0.5b` | 0,5B | Snabb klassificering | ⚡⚡⚡ |
| `qwen2.5-coder-0.5b` | 0,5B | Snabb kodgenerering | ⚡⚡⚡ |
| `qwen3-1.7b` | 1,7B | Kreativt skrivande | ⚡⚡ |
| `phi-3.5-mini` | 3,5B | Kod, refaktorering | ⚡⚡ |
| `qwen3-0.6b` | 0,6B | Allmänt, sammanfattning | ⚡⚡⚡ |
| `phi-4-mini` | 4B | Allmänt, sammanfattning | ⚡⚡ |
| `qwen2.5-7b` | 7B | Komplex slutledning | ⚡ |

---

## 🔗 Resurser

- **SDK-dokumentation**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Snabbreferens**: `Workshop/FOUNDRY_SDK_QUICKREF.md`

---

## 💡 Tips

1. **Cacha klienter**: `workshop_utils` cachar åt dig
2. **Använd mindre modeller**: Börja med `qwen3-0.6b` för testning
3. **Aktivera användningsstatistik**: Ange `SHOW_USAGE=1` för att hålla koll på token
4. **Batchbearbetning**: Bearbeta flera promptar sekventiellt
5. **Sänk max_tokens**: Minskar svarstiden för snabba svar

---

## 🎯 Exempel på arbetsflöden

### Testa allt
```bash
python scripts/validate_samples.py
python scripts/test_samples.py --quick
```

### Benchmarka modeller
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

**Snabbhjälp**: Kör valfritt exempel med `--help` från katalogen `samples` eller kontrollera docstringen:
```bash
python -c "import session01.chat_bootstrap; help(session01.chat_bootstrap)"
```

---

**Alla exempel uppdaterades i oktober 2025 enligt bästa praxis för Foundry Local SDK ✨** ✨

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->