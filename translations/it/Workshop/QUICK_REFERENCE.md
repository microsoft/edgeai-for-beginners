# Esempi del workshop - Scheda di consultazione rapida

**Ultimo aggiornamento**: 8 ottobre 2025

---

## 🚀 Avvio rapido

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

## 📂 Panoramica degli esempi

| Sessione | Esempio | Scopo | Durata |
|---------|--------|---------|------|
| 01 | `chat_bootstrap.py` | Chat di base + streaming | ~30 s |
| 02 | `rag_pipeline.py` | RAG con embedding | ~45 s |
| 02 | `rag_eval_ragas.py` | Valutazione RAG | ~60 s |
| 03 | `benchmark_oss_models.py` | Confronto delle prestazioni dei modelli | ~2 min |
| 04 | `model_compare.py` | SLM vs LLM | ~45 s |
| 05 | `agents_orchestrator.py` | Sistema multi-agente | ~60 s |
| 06 | `models_router.py` | Instradamento degli intenti | ~45 s |
| 06 | `models_pipeline.py` | Pipeline a più passaggi | ~60 s |

---

## 🛠️ Variabili d'ambiente

### Essenziali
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

### Specifiche della sessione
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

## ✅ Convalida e test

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

## 🐛 Risoluzione dei problemi

### Errore di connessione
```bash
# Check Foundry Local
foundry server status

# Start if needed
foundry server start
foundry run qwen3-0.6b
```

### Errore di importazione
```bash
# Install missing dependencies
pip install sentence-transformers ragas==0.4.4 datasets

# Or install all
pip install -r Workshop/requirements.txt
```

### Modello non trovato
```bash
# List available models
foundry model list

# Download model
foundry model download qwen3-0.6b
```

### Prestazioni lente
```bash
# Use smaller model
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b

# Reduce benchmark rounds
set BENCH_ROUNDS=1
```

---

## 📖 Pattern comuni

### Chat di base
```python
from workshop_utils import chat_once

text, usage = chat_once(
    'phi-4-mini',
    messages=[{"role": "user", "content": "Hello"}],
    max_tokens=100,
    temperature=0.7
)
```

### Ottenere il client
```python
from workshop_utils import get_client

manager, client, model_id = get_client(
    alias='phi-4-mini',
    endpoint=None  # Auto-detect
)
```

### Gestione degli errori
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

## 📊 Selezione del modello

| Modello | Dimensione | Ideale per | Velocità |
|-------|------|----------|-------|
| `qwen2.5-0.5b` | 0.5B | Classificazione rapida | ⚡⚡⚡ |
| `qwen2.5-coder-0.5b` | 0.5B | Generazione rapida di codice | ⚡⚡⚡ |
| `qwen3-1.7b` | 1.7B | Scrittura creativa | ⚡⚡ |
| `phi-3.5-mini` | 3.5B | Codice, refactoring | ⚡⚡ |
| `qwen3-0.6b` | 0.6B | Uso generale, riepiloghi | ⚡⚡⚡ |
| `phi-4-mini` | 4B | Uso generale, riepiloghi | ⚡⚡ |
| `qwen2.5-7b` | 7B | Ragionamento complesso | ⚡ |

---

## 🔗 Risorse

- **Documentazione dell'SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Riferimento rapido**: `Workshop/FOUNDRY_SDK_QUICKREF.md`

---

## 💡 Suggerimenti

1. **Memorizza i client nella cache**: `workshop_utils` memorizza gli elementi nella cache per te
2. **Usa modelli più piccoli**: Inizia con `qwen3-0.6b` per i test
3. **Abilita le statistiche di utilizzo**: Imposta `SHOW_USAGE=1` per tenere traccia dei token
4. **Elaborazione in batch**: Elabora più prompt in sequenza
5. **Riduci max_tokens**: Riduce la latenza per risposte rapide

---

## 🎯 Flussi di lavoro di esempio

### Testa tutto
```bash
python scripts/validate_samples.py
python scripts/test_samples.py --quick
```

### Confronta le prestazioni dei modelli
```bash
cd samples
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=3
python -m session03.benchmark_oss_models
```

### Pipeline RAG
```bash
cd samples
set RAG_QUESTION="What is RAG?"
python -m session02.rag_pipeline
```

### Sistema multi-agente
```bash
cd samples
set AGENT_QUESTION="Why edge AI for healthcare?"
python -m session05.agents_orchestrator
```

---

**Assistenza rapida**: Esegui qualsiasi esempio con `--help` dalla `samples` directory oppure consulta la docstring:
```bash
python -c "import session01.chat_bootstrap; help(session01.chat_bootstrap)"
```

---

**Tutti gli esempi sono stati aggiornati a ottobre 2025 secondo le best practice dell'SDK Foundry Local ✨** ✨

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->