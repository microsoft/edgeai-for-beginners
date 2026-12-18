# Beispiel 01: Schnellchat über das OpenAI SDK

Ein einfaches Chatbeispiel, das zeigt, wie das OpenAI SDK mit Microsoft Foundry Local für lokale KI-Inferenz verwendet wird.

## Übersicht

Dieses Beispiel zeigt, wie Sie:
- das OpenAI Python SDK mit Foundry Local verwenden
- sowohl Azure OpenAI- als auch lokale Foundry-Konfigurationen verarbeiten
- eine angemessene Fehlerbehandlung und Fallback-Strategien implementieren
- den FoundryLocalManager für die Dienstverwaltung verwenden

## Voraussetzungen

- **Foundry Local**: Installiert und über PATH verfügbar
- **Python**: 3.11–3.13 (gemeinsamen Anforderungen von Module08)
- **Modell**: Ein in Foundry Local verfügbarer Modellalias (Standard: `qwen3-0.6b`)

## Installation

1. **Python-Umgebung einrichten:**
   ```cmd
   cd Module08
   py -m venv .venv
   .venv\Scripts\activate
   ```

2. **Abhängigkeiten installieren:**
   ```cmd
   pip install -r requirements.txt
   ```

3. **Modell auswählen (optional):** auf `MODEL` einen Katalogalias von Foundry Local setzen. Das SDK lädt das Modell herunter und lädt es.

## Verwendung

### Foundry Local (Standard)

```cmd
# Using FoundryLocalManager (recommended)
python samples\01\chat_quickstart.py "Explain what Foundry Local is"

# Select another catalog alias
set MODEL=qwen2.5-0.5b
python samples\01\chat_quickstart.py "Write a welcome message"
```

### Azure OpenAI

Der Cloud-Pfad verwendet die allgemein verfügbare Microsoft Foundry Models v1-API unter
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; eine datierte API-Versionseinstellung ist nicht erforderlich.

```cmd
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\01\chat_quickstart.py "Hello from Azure OpenAI"
```

## Codefunktionen

### Integration des FoundryLocalManager

Das Beispiel verwendet das offizielle Foundry Local SDK für eine ordnungsgemäße Dienstverwaltung:

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

# Initialize Foundry Local
FoundryLocalManager.initialize(Configuration(app_name="edgeai-sample-01"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen3-0.6b")
model.download()
model.load()
manager.start_web_service()
client = OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="none")
# After use: client.close(); manager.stop_web_service(); model.unload(); manager.close()
```

### Fehlerbehandlung

Das Beispiel meldet Fehler beim Laden von Modellen und bei Anfragen. Azure OpenAI bleibt verfügbar, wenn Endpunkt und Schlüssel konfiguriert sind.

## Umgebungsvariablen

| Variable | Beschreibung | Standardwert | Erforderlich |
|----------|-------------|---------|----------|
| `MODEL` | Foundry Local-Alias oder Azure-Bereitstellungsname | `qwen3-0.6b` | Nein |
| `AZURE_OPENAI_ENDPOINT` | Azure OpenAI-Ressourcenendpunkt, ohne `/openai/v1/` | - | Für Azure |
| `AZURE_OPENAI_API_KEY` | Azure OpenAI-API-Schlüssel | - | Für Azure |

## Fehlerbehebung

### Häufige Probleme

1. **SDK-Importfehler:** Installieren Sie die festgelegten Module08-Anforderungen.

2. **Verbindung abgelehnt:**
   - Stellen Sie sicher, dass der ausgewählte Katalogalias verfügbar und die lokale Laufzeitumgebung installiert ist.

3. **Modell nicht gefunden:**
   - Verfügbare Modelle auflisten: `foundry model ls`
   - Überprüfen Sie den Alias mit `manager.catalog.list_models()` und versuchen Sie den Download erneut.

### Überprüfung

```cmd
# The SDK starts the optional HTTP service and discovers its URL.
```

## Referenzen

- [Foundry Local-Dokumentation](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [OpenAI Python SDK](https://github.com/openai/openai-python)
- [Foundry Local auf GitHub](https://github.com/microsoft/Foundry-Local)
- [OpenAI-kompatible API-Referenz](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->