# Leitfaden zur Umgebungskonfiguration

## Übersicht

Die Workshop-Beispiele verwenden Umgebungsvariablen zur Konfiguration, die zentral in der `.env` Datei im Stammverzeichnis des Repositorys gespeichert ist. So lassen sich die Einstellungen ganz einfach anpassen, ohne den Code zu ändern.

## Schnellstart

### 1. Voraussetzungen überprüfen

```bash
# Check Foundry Local is installed
foundry --version

# Check service is running
foundry server status

# Load a model
foundry run qwen3-0.6b
```

### 2. Umgebung konfigurieren

Die `.env` Datei ist bereits mit sinnvollen Standardwerten konfiguriert. Die meisten Benutzer müssen nichts ändern.

**Optional**: Einstellungen überprüfen und anpassen:
```bash
# Edit .env file
notepad .env  # Windows
nano .env     # macOS/Linux
```

### 3. Konfiguration anwenden

**Für Python-Skripte:**
```bash
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
# Environment variables automatically loaded
```

**Für Notebooks:**
```python
# Restart kernel after .env changes
# Variables are loaded when cells execute
```

## Referenz der Umgebungsvariablen

### Kernkonfiguration

| Variable | Standardwert | Beschreibung |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | `qwen3-0.6b` | Standardmodell für Beispiele |
| `FOUNDRY_LOCAL_ENDPOINT` | (leer) | Mit einem vorhandenen OpenAI-kompatiblen Dienst verbinden |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | Optionale Bindungs-URL des lokalen SDK-Webdienstes |
| `PYTHONPATH` | Workshop-Pfade | Suchpfad für Python-Module |

**Wann festlegen FOUNDRY_LOCAL_ENDPOINT:**
- Remote-Instanz von Foundry Local
- Für Hosts außerhalb des Loopbacks HTTPS verwenden; HTTP ist nur für localhost oder eine Loopback-IP zulässig.

**Beispiel:**
```bash
# Local custom bind port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Remote instance
FOUNDRY_LOCAL_ENDPOINT=https://192.168.1.50:<port>/v1
```

### Sitzungsspezifische Variablen

#### Sitzung 02: RAG-Pipeline
| Variable | Standardwert | Zweck |
|----------|---------|---------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | Einbettungsmodell |
| `RAG_QUESTION` | Vorkonfiguriert | Testfrage |

#### Sitzung 03: Benchmarking
| Variable | Standardwert | Zweck |
|----------|---------|---------|
| `BENCH_MODELS` | `qwen3-0.6b,qwen2.5-0.5b` | Zu benchmarkende Modelle |
| `BENCH_ROUNDS` | `3` | Iterationen pro Modell |
| `BENCH_PROMPT` | Vorkonfiguriert | Test-Prompt |
| `BENCH_STREAM` | `0` | Latenz bis zum ersten Token messen |

#### Sitzung 04: Modellvergleich
| Variable | Standardwert | Zweck |
|----------|---------|---------|
| `SLM_ALIAS` | `qwen3-0.6b` | Kleines Sprachmodell |
| `LLM_ALIAS` | `qwen2.5-7b` | Großes Sprachmodell |
| `COMPARE_PROMPT` | Vorkonfiguriert | Vergleichs-Prompt |
| `COMPARE_RETRIES` | `2` | Wiederholungsversuche |

#### Sitzung 05: Multi-Agenten-Orchestrierung
| Variable | Standardwert | Zweck |
|----------|---------|---------|
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | Modell des Recherche-Agenten |
| `AGENT_MODEL_EDITOR` | `qwen3-0.6b` | Modell des Redaktions-Agenten |
| `AGENT_QUESTION` | Vorkonfiguriert | Testfrage |

### Zuverlässigkeitskonfiguration

| Variable | Standardwert | Zweck |
|----------|---------|---------|
| `SHOW_USAGE` | `1` | Tokenverbrauch ausgeben |
| `RETRY_ON_FAIL` | `1` | Wiederholungslogik aktivieren |
| `RETRY_BACKOFF` | `1.0` | Wiederholungsverzögerung (Sekunden) |

## Gängige Konfigurationen

### Entwicklungsumgebung (Schnelle Iteration)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen3-0.6b
BENCH_MODELS=qwen3-0.6b
SHOW_USAGE=1
```

### Produktionsumgebung (Qualitätsfokus)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen2.5-7b
AGENT_MODEL_PRIMARY=phi-4-mini
AGENT_MODEL_EDITOR=qwen2.5-7b
SHOW_USAGE=0
```

### Benchmarking-Konfiguration
```bash
BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b,qwen2.5-7b
BENCH_ROUNDS=5
BENCH_STREAM=1
```

### Spezialisierung für Multi-Agenten
```bash
AGENT_MODEL_PRIMARY=qwen3-0.6b        # Small default model
AGENT_MODEL_EDITOR=qwen2.5-7b         # Quality for editing
```

### Remote-Entwicklung
```bash
FOUNDRY_LOCAL_ENDPOINT=https://dev-server.local:<port>/v1
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
```

## Empfohlene Modelle

### Nach Anwendungsfall

**Allgemeiner Einsatz:**
- `phi-4-mini` - Ausgewogenes Verhältnis von Qualität und Geschwindigkeit

**Schnelle Antworten:**
- `qwen2.5-0.5b` - Sehr schnell, gut für Klassifizierungen geeignet
- `phi-4-mini` - Schnell und von guter Qualität

**Hohe Qualität:**
- `qwen2.5-7b` - Beste Qualität, höherer Ressourcenverbrauch
- `phi-4-mini` - Gute Qualität bei geringerem Ressourcenverbrauch

**Codegenerierung:**
- `qwen2.5-coder-0.5b` - Für Code spezialisiert
- `phi-4-mini` - Allgemeine Programmierung

### Nach verfügbaren Ressourcen

**Geringe Ressourcen (< 8 GB RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-0.5b
SLM_ALIAS=qwen2.5-0.5b
LLM_ALIAS=phi-4-mini
```

**Mittlere Ressourcen (8–16 GB RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=phi-4-mini
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-7b
```

**Hohe Ressourcen (16 GB+ RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-7b
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-14b
```

## Erweiterte Konfiguration

### Benutzerdefinierte Endpunkte

```bash
# Connect to an existing service
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>

# Remote staging service
FOUNDRY_LOCAL_ENDPOINT=https://staging.internal:<port>/v1

# Remote production service
FOUNDRY_LOCAL_ENDPOINT=https://prod.internal:<port>/v1

# To change the local SDK service's listening address instead:
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>
```

### Temperatur und Sampling (Im Code überschreiben)

```python
# In your scripts/notebooks
os.environ['TEMPERATURE'] = '0.7'
os.environ['TOP_P'] = '0.9'
```

### Hybride Azure-OpenAI-Konfiguration

```bash
# Use local for development
FOUNDRY_LOCAL_ALIAS=phi-4-mini

# Configure Azure for production fallback
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
AZURE_OPENAI_API_KEY=your-key-here
```

Die Azure-Cloud-Beispiele verwenden die allgemein verfügbare Foundry Models v1 API unter
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; es ist keine datierte `api-version` Einstellung erforderlich.
Weitere Informationen zum [Lebenszyklus der v1-API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

## Fehlerbehebung

### Umgebungsvariablen werden nicht geladen

**Symptome:**
- Skripte verwenden falsche Modelle
- Verbindungsfehler
- Variablen werden nicht erkannt

**Lösungen:**
```bash
# 1. Verify .env exists in repository root
ls -la .env  # macOS/Linux
dir .env     # Windows

# 2. Check file is not .env.txt (Windows)
# Ensure no hidden extension

# 3. For notebooks: Restart kernel
# Kernel > Restart

# 4. For scripts: Check working directory
pwd  # Should be in Workshop or repository root
```

### Probleme mit der Dienstverbindung

**Symptome:**
- Fehler „Verbindung abgelehnt“
- „Dienst nicht verfügbar“
- Zeitüberschreitungsfehler

**Lösungen:**
```bash
# 1. Check service status
foundry server status

# 2. Start if not running
foundry server start

# 3. Verify endpoint
# Check port in status output
foundry server status | grep "Port"

# 4. Update .env if needed
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>
```

### Modell nicht gefunden

**Symptome:**
- Fehler „Modell nicht gefunden“
- „Alias nicht erkannt“

**Lösungen:**
```bash
# 1. List available models
foundry model list

# 2. Load required model
foundry run phi-4-mini

# 3. Update .env with available model
FOUNDRY_LOCAL_ALIAS=<available-model>
```

### Importfehler

**Symptome:**
- Fehler „Modul nicht gefunden“

**Lösungen:**

```bash
# 1. Activate virtual environment
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# 2. Install dependencies
pip install -r requirements.txt
```

## Konfiguration testen

### Laden der Umgebung überprüfen

```python
# test_env.py
import os
from dotenv import load_dotenv

load_dotenv()

print("Core Configuration:")
print(f"  FOUNDRY_LOCAL_ALIAS: {os.getenv('FOUNDRY_LOCAL_ALIAS')}")
print(f"  FOUNDRY_LOCAL_ENDPOINT: {os.getenv('FOUNDRY_LOCAL_ENDPOINT') or 'auto'}")

print("\nSession 04:")
print(f"  SLM_ALIAS: {os.getenv('SLM_ALIAS')}")
print(f"  LLM_ALIAS: {os.getenv('LLM_ALIAS')}")

print("\nSession 05:")
print(f"  AGENT_MODEL_PRIMARY: {os.getenv('AGENT_MODEL_PRIMARY')}")
print(f"  AGENT_MODEL_EDITOR: {os.getenv('AGENT_MODEL_EDITOR')}")
```

### Verbindung zu Foundry Local testen

```python
# test_connection.py
import os
from foundry_local_sdk import Configuration, FoundryLocalManager

alias = os.getenv('FOUNDRY_LOCAL_ALIAS', 'qwen3-0.6b')
endpoint = os.getenv('FOUNDRY_LOCAL_BIND_URL', 'http://127.0.0.1:0').rstrip('/')
if endpoint.endswith('/v1'):
    endpoint = endpoint[:-3]

try:
    config = Configuration(
        app_name="edgeai-for-beginners-workshop",
        web=Configuration.WebService(urls=endpoint),
    )
    FoundryLocalManager.initialize(config)
    manager = FoundryLocalManager.instance
    model = manager.catalog.get_model(alias)
    if model is None:
        raise ValueError(f"Model {alias!r} was not found in the catalog")
    model.download()
    model.load()
    manager.start_web_service()
    print(f"✓ Connected to {manager.urls[0]}/v1")
    print(f"✓ Model: {model.id}")
except Exception as e:
    print(f"✗ Connection failed: {e}")
```

## Bewährte Sicherheitspraktiken

### 1. Geheimnisse niemals einchecken

```bash
# .gitignore should include:
.env
.env.local
*.key
```

### 2. Separate .env-Dateien verwenden

```bash
.env              # Default configuration
.env.local        # Local overrides (gitignored)
.env.production   # Production config (secure storage)
```

### 3. API-Schlüssel regelmäßig ändern

```bash
# For Azure OpenAI or other cloud services
# Regularly rotate keys and update .env
```

### 4. Umgebungsspezifische Konfiguration verwenden

```bash
# Connect to an existing development service
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1

# Or bind the local SDK web service to a custom port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Production (use secrets management)
FOUNDRY_LOCAL_ENDPOINT=${PROD_FOUNDRY_ENDPOINT}
```

## SDK-Dokumentation

- **Hauptrepository**: https://github.com/microsoft/Foundry-Local
- **Python-SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **API-Dokumentation**: Im SDK-Repository nach den neuesten Informationen suchen

## Weitere Ressourcen

- `QUICK_START.md` - Einstiegshandbuch
- `Workshop/samples/*/README.md` - Anleitung zu den jeweiligen Beispielen

---

**Zuletzt aktualisiert**: 2025-01-08  
**Version**: 2.0  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->