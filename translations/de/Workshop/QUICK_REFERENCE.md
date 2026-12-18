# Workshop-Beispiele – Schnellreferenz

**Zuletzt aktualisiert**: 8. Oktober 2025

---

## 🚀 Schnellstart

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

## 📂 Beispielübersicht

| Sitzung | Beispiel | Zweck | Dauer |
|---------|--------|---------|------|
| 01 | `chat_bootstrap.py` | Einfacher Chat + Streaming | ~30 s |
| 02 | `rag_pipeline.py` | RAG mit Embeddings | ~45 s |
| 02 | `rag_eval_ragas.py` | RAG-Evaluierung | ~60 s |
| 03 | `benchmark_oss_models.py` | Modell-Benchmarking | ~2 min |
| 04 | `model_compare.py` | SLM vs. LLM | ~45 s |
| 05 | `agents_orchestrator.py` | Multi-Agenten-System | ~60 s |
| 06 | `models_router.py` | Intent-Routing | ~45 s |
| 06 | `models_pipeline.py` | Mehrstufige Pipeline | ~60 s |

---

## 🛠️ Umgebungsvariablen

### Erforderlich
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

### Sitzungsspezifisch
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

## ✅ Validierung und Tests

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

## 🐛 Fehlerbehebung

### Verbindungsfehler
```bash
# Check Foundry Local
foundry server status

# Start if needed
foundry server start
foundry run qwen3-0.6b
```

### Importfehler
```bash
# Install missing dependencies
pip install sentence-transformers ragas==0.4.4 datasets

# Or install all
pip install -r Workshop/requirements.txt
```

### Modell nicht gefunden
```bash
# List available models
foundry model list

# Download model
foundry model download qwen3-0.6b
```

### Langsame Leistung
```bash
# Use smaller model
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b

# Reduce benchmark rounds
set BENCH_ROUNDS=1
```

---

## 📖 Häufige Muster

### Einfacher Chat
```python
from workshop_utils import chat_once

text, usage = chat_once(
    'phi-4-mini',
    messages=[{"role": "user", "content": "Hello"}],
    max_tokens=100,
    temperature=0.7
)
```

### Client abrufen
```python
from workshop_utils import get_client

manager, client, model_id = get_client(
    alias='phi-4-mini',
    endpoint=None  # Auto-detect
)
```

### Fehlerbehandlung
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

## 📊 Modellauswahl

| Modell | Größe | Am besten geeignet für | Geschwindigkeit |
|-------|------|----------|-------|
| `qwen2.5-0.5b` | 0,5B | Schnelle Klassifizierung | ⚡⚡⚡ |
| `qwen2.5-coder-0.5b` | 0,5B | Schnelle Codegenerierung | ⚡⚡⚡ |
| `qwen3-1.7b` | 1,7B | Kreatives Schreiben | ⚡⚡ |
| `phi-3.5-mini` | 3,5B | Code, Refactoring | ⚡⚡ |
| `qwen3-0.6b` | 0,6B | Allgemeine Aufgaben, Zusammenfassungen | ⚡⚡⚡ |
| `phi-4-mini` | 4B | Allgemeine Aufgaben, Zusammenfassungen | ⚡⚡ |
| `qwen2.5-7b` | 7B | Komplexes Schlussfolgern | ⚡ |

---

## 🔗 Ressourcen

- **SDK-Dokumentation**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Schnellreferenz**: `Workshop/FOUNDRY_SDK_QUICKREF.md`

---

## 💡 Tipps

1. **Clients zwischenspeichern**: `workshop_utils` übernimmt das Zwischenspeichern für Sie
2. **Kleinere Modelle verwenden**: Beginnen Sie mit `qwen3-0.6b` zum Testen
3. **Nutzungsstatistiken aktivieren**: Legen Sie `SHOW_USAGE=1` fest, um Tokens zu verfolgen
4. **Stapelverarbeitung**: Mehrere Prompts nacheinander verarbeiten
5. **Niedriger max_tokens**: Verringert die Latenz bei schnellen Antworten

---

## 🎯 Beispiel-Workflows

### Alles testen
```bash
python scripts/validate_samples.py
python scripts/test_samples.py --quick
```

### Modelle benchmarken
```bash
cd samples
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=3
python -m session03.benchmark_oss_models
```

### RAG-Pipeline
```bash
cd samples
set RAG_QUESTION="What is RAG?"
python -m session02.rag_pipeline
```

### Multi-Agenten-System
```bash
cd samples
set AGENT_QUESTION="Why edge AI for healthcare?"
python -m session05.agents_orchestrator
```

---

**Schnelle Hilfe**: Führen Sie ein beliebiges Beispiel aus mit `--help` aus dem `samples` Verzeichnis oder sehen Sie in der Docstring nach:
```bash
python -c "import session01.chat_bootstrap; help(session01.chat_bootstrap)"
```

---

**Alle Beispiele wurden im Oktober 2025 mit Best Practices für das Foundry Local SDK aktualisiert ✨** ✨

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->