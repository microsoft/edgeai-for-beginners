# Workshop-Schnellstartanleitung

## Voraussetzungen

### 1. Foundry Local installieren

Folgen Sie der offiziellen Installationsanleitung:
https://github.com/microsoft/Foundry-Local

```bash
# Start Foundry Local service
foundry server start

# Load a small CPU-capable model
foundry run qwen3-0.6b

# Verify service is running
foundry server status
```

### 2. Python-Abhängigkeiten installieren

Im Workshop-Verzeichnis:

```bash
# Create virtual environment (recommended)
python -m venv .venv

# Activate virtual environment
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# Install requirements
pip install -r requirements.txt
```

## Workshop-Beispiele ausführen

### Sitzung 01: Einfacher Chat

```bash
cd Workshop/samples
python -m session01.chat_bootstrap "What are the benefits of local AI?"
```

**Umgebungsvariablen:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
```

### Sitzung 02: RAG-Pipeline

```bash
cd Workshop/samples
python -m session02.rag_pipeline
```

**Umgebungsvariablen:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set RAG_QUESTION="Why use RAG with local inference?"
set EMBED_MODEL=sentence-transformers/all-MiniLM-L6-v2
```

### Sitzung 02: RAG-Evaluierung (Ragas)

```bash
cd Workshop/samples
python -m session02.rag_eval_ragas
```

**Hinweis**: Erfordert zusätzliche Abhängigkeiten, die installiert werden über `requirements.txt`

### Sitzung 03: Benchmarking

```bash
cd Workshop/samples
python -m session03.benchmark_oss_models
```

**Umgebungsvariablen:**
```bash
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=5
set BENCH_PROMPT="Explain RAG briefly"
set BENCH_STREAM=1
```

**Ausgabe**: JSON mit Latenz-, Durchsatz- und Erst-Token-Metriken

### Sitzung 04: Modellvergleich

```bash
cd Workshop/samples
python -m session04.model_compare
```

**Umgebungsvariablen:**
```bash
set SLM_ALIAS=qwen3-0.6b
set LLM_ALIAS=qwen2.5-7b
set COMPARE_PROMPT="List 5 benefits of local AI inference"
```

### Sitzung 05: Multi-Agenten-Orchestrierung

```bash
cd Workshop/samples
python -m session05.agents_orchestrator
```

**Umgebungsvariablen:**
```bash
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=qwen3-0.6b
set AGENT_QUESTION="Explain why edge AI matters for compliance"
```

### Sitzung 06: Modell-Router

```bash
cd Workshop/samples
python -m session06.models_router
```

**Testet die Routing-Logik** mit mehreren Intents (Code, Zusammenfassung, Klassifizierung)

### Sitzung 06: Pipeline

```bash
python -m session06.models_pipeline
```

**Komplexe mehrstufige Pipeline** mit Planung, Ausführung und Verfeinerung

## Skripte

### Benchmark-Bericht exportieren

```bash
cd Workshop/scripts
python export_benchmark_markdown.py \
    --models "qwen3-0.6b,qwen2.5-0.5b" \
    --prompt "Explain RAG briefly" \
    --rounds 3 \
    --output benchmark_report.md
```

**Ausgabe**: Markdown-Tabelle + JSON-Metriken

### Markdown-CLI-Muster prüfen

```bash
python lint_markdown_cli.py --verbose
```

**Zweck**: Veraltete CLI-Muster in der Dokumentation erkennen

## Tests

### Rauchtests

```bash
cd Workshop
python -m tests.smoke
```

**Testet**: die grundlegende Funktionalität wichtiger Beispiele

## Fehlerbehebung

### Dienst wird nicht ausgeführt

```bash
# Check status
foundry server status

# Start if not running
foundry server start

# Load a model
foundry run phi-4-mini
```

### Fehler beim Importieren von Modulen

```bash
# Ensure virtual environment is activated
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# Reinstall dependencies
pip install -r requirements.txt
```

### Verbindungsfehler

```bash
# Check endpoint
foundry server status

# Set explicit endpoint if needed
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>
```

### Modell nicht gefunden

```bash
# List available models
foundry model list

# Download and run a model
foundry run phi-4-mini
```

## Referenz zu Umgebungsvariablen

### Kernkonfiguration
| Variable | Standardwert | Beschreibung |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | Variiert | Zu verwendender Modellalias |
| `FOUNDRY_LOCAL_ENDPOINT` | (leer) | Verbindung zu einem vorhandenen OpenAI-kompatiblen Dienst herstellen |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | Optionale Bindungs-URL für den lokalen SDK-Dienst |
| `SHOW_USAGE` | `0` | Token-Nutzungsstatistiken anzeigen |
| `RETRY_ON_FAIL` | `1` | Wiederholungslogik aktivieren |
| `RETRY_BACKOFF` | `1.0` | Anfängliche Verzögerung vor einem Wiederholungsversuch (Sekunden) |

### Sitzungsspezifisch
| Variable | Standardwert | Beschreibung |
|----------|---------|-------------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | Embedding-Modell |
| `RAG_QUESTION` | Siehe Beispiel | RAG-Testfrage |
| `BENCH_MODELS` | Variiert | Durch Kommas getrennte Modelle |
| `BENCH_ROUNDS` | `3` | Benchmark-Durchläufe |
| `BENCH_PROMPT` | Siehe Beispiel | Benchmark-Prompt |
| `BENCH_STREAM` | `0` | Latenz bis zum ersten Token messen |
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | Primäres Agentenmodell |
| `AGENT_MODEL_EDITOR` | Primär | Modell des Editor-Agenten |
| `SLM_ALIAS` | `qwen3-0.6b` | Kleines Sprachmodell |
| `LLM_ALIAS` | `qwen2.5-7b` | Großes Sprachmodell |
| `COMPARE_PROMPT` | Siehe Beispiel | Vergleichs-Prompt |

## Empfohlene Modelle

### Entwicklung und Tests
- **qwen3-0.6b** - Kleiner, CPU-fähiger Einstiegspunkt
- **phi-4-mini** - Ausgewogenes Verhältnis von Qualität und Geschwindigkeit
- **qwen2.5-0.5b** - Sehr schnell bei Klassifizierungen
- **qwen3-1.7b** - Größere Option aus der Qwen-3-Reihe

### Produktionsszenarien
- **phi-4-mini** - Für allgemeine Zwecke
- **qwen2.5-coder-0.5b** - Codegenerierung
- **qwen2.5-7b** - Hochwertige Antworten

## SDK-Dokumentation

- **Foundry Local**: https://github.com/microsoft/Foundry-Local
- **Python-SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python

## Hilfe erhalten

1. Dienststatus prüfen: `foundry server status`
2. Protokolle anzeigen: Protokolle des Foundry-Local-Dienstes prüfen
3. SDK-Dokumentation prüfen: https://github.com/microsoft/Foundry-Local
4. Beispielcode durchsehen: Alle Beispiele enthalten ausführliche Docstrings

## Nächste Schritte

1. Alle Workshop-Sitzungen der Reihe nach absolvieren
2. Mit verschiedenen Modellen experimentieren
3. Beispiele für Ihre Anwendungsfälle anpassen

---

**Zuletzt aktualisiert**: 2025-01-08  
**Workshop-Version**: Aktuell  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->