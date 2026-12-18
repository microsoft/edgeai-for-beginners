# Beispiel 02: OpenAI-SDK-Integration

Zeigt eine fortgeschrittene Integration mit dem OpenAI-Python-SDK, die sowohl Microsoft Foundry Local als auch Azure OpenAI mit Streaming-Antworten und ordnungsgemäßer Fehlerbehandlung unterstützt.

## Übersicht

Dieses Beispiel zeigt:
- Nahtloses Wechseln zwischen Foundry Local und Azure OpenAI
- Streaming von Chat-Vervollständigungen für eine bessere Benutzererfahrung
- Die ordnungsgemäße Verwendung des FoundryLocalManager-SDK
- Robuste Fehlerbehandlung und Fallback-Mechanismen
- Produktionsreife Code-Muster

Der Azure-Cloud-Pfad verwendet die GA-Version der Microsoft Foundry Models v1 API. Legen Sie den
Ressourcenendpunkt ohne Pfad fest; das Beispiel fügt `/openai/v1/` an und benötigt keine
Einstellung für einen `api-version` Pfad.

## Voraussetzungen

- **Foundry Local**: Installiert (Das SDK lädt das ausgewählte Modell und kann den optionalen HTTP-Dienst starten)
- **Python**: 3.11–3.13 mit den gemeinsamen Anforderungen von Module08 und dem OpenAI-SDK
- **Azure OpenAI**: Gültiger Endpunkt und API-Schlüssel (für Cloud-Inferenz)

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

3. **Lokales Modell auswählen (optional):** setzen `MODEL` auf einen Katalogalias; standardmäßig ist `qwen3-0.6b`.

Das Streaming-Beispiel gibt eine Warnung aus, wenn das Modell keinen sichtbaren Text zurückgibt oder sein
Ausgabelimit erreicht. Eine erfolgreiche HTTP-Antwort bedeutet nicht immer, dass die Antwort vollständig ist.
Beim standardmäßigen Foundry-Local-Qwen3-Modell fügt der Schnellstart den dokumentierten
`/no_think` Schalter hinzu und verwendet mindestens 512 Ausgabetokens, damit die kurze Demo genügend Platz
für sichtbaren Text hat. Andere Anbieter und Modellaliase behalten ihre bisherigen Einstellungen bei.

## Anwendungsszenarien

### Foundry Local (Standard)

**Option 1: FoundryLocalManager verwenden (Empfohlen)**
```cmd
# Automatic service discovery and model management
set MODEL=qwen3-0.6b
python samples\02\sdk_quickstart.py
```

### Azure OpenAI

```cmd
# Azure OpenAI configuration
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\02\sdk_quickstart.py
```

## Codearchitektur

### Client-Factory-Muster

Das Beispiel verwendet ein Factory-Muster, um geeignete Clients zu erstellen:

```python
def create_foundry_client():
    """Load a local model and create its OpenAI-compatible client."""
    alias = os.environ.get("MODEL", "qwen3-0.6b")
    FoundryLocalManager.initialize(Configuration(app_name="edgeai-sample-02"))
    manager = FoundryLocalManager.instance
    model = manager.catalog.get_model(alias)
    model.download()
    model.load()
    manager.start_web_service()
    client = OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="none")
    return client, model.id, manager, model

# After local use: client.close(); manager.stop_web_service(); model.unload(); manager.close()

def create_azure_client():
    """Create Azure OpenAI client."""
    client = OpenAI(
        base_url=f"{endpoint.rstrip('/')}/openai/v1/",
        api_key=api_key
    )
    return client, model
```

### Streaming-Antworten

Das Beispiel zeigt Streaming für die Antwortgenerierung in Echtzeit:

```python
stream = client.chat.completions.create(
    model=model,
    messages=[{"role": "user", "content": prompt}],
    stream=True
)

for chunk in stream:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
```

## Umgebungsvariablen

### Foundry-Local-Konfiguration

| Variable | Beschreibung | Standardwert | Erforderlich |
|----------|-------------|---------|----------|
| `MODEL` | Foundry-Local-Alias oder Azure-Bereitstellungsname | `qwen3-0.6b` | Nein |

### Azure-OpenAI-Konfiguration

| Variable | Beschreibung | Standardwert | Erforderlich |
|----------|-------------|---------|----------|
| `AZURE_OPENAI_ENDPOINT` | Azure-OpenAI-Ressourcenendpunkt | - | Ja |
| `AZURE_OPENAI_API_KEY` | Azure-OpenAI-API-Schlüssel | - | Ja |
| `MODEL` | Azure-Bereitstellungsname | `your-deployment-name` | Ja |

## Erweiterte Funktionen

### Automatische Diensterkennung

Das Beispiel erkennt anhand der Umgebungsvariablen automatisch den geeigneten Dienst:

1. **Azure-Modus**: Wenn `AZURE_OPENAI_ENDPOINT` und `AZURE_OPENAI_API_KEY` festgelegt sind
2. **Foundry Local**: Wird standardmäßig verwendet, wenn keine Azure-Anmeldedaten konfiguriert sind

### Fehlerbehandlung

- Klare Fehlermeldungen zur Fehlerbehebung
- Klare Fehlermeldungen zur Fehlerbehebung
- Ordnungsgemäße Ausnahmebehandlung bei Netzwerkproblemen
- Überprüfung erforderlicher Umgebungsvariablen

## Überlegungen zur Leistung

### Abwägungen zwischen lokalem Betrieb und Cloud

**Vorteile von Foundry Local:**
- ✅ Keine API-Kosten
- ✅ Datenschutz (Es verlassen keine Daten das Gerät)
- ✅ Geringe Latenz bei unterstützten Modellen
- ✅ Funktioniert offline

**Vorteile von Azure OpenAI:**
- ✅ Zugriff auf die neuesten großen Modelle
- ✅ Höherer Durchsatz
- ✅ Keine lokale Rechenleistung erforderlich
- ✅ SLA auf Enterprise-Niveau

## Fehlerbehebung

### Häufige Probleme

1. **SDK-Importfehler:**
   ```cmd
   pip install foundry-local-sdk
   ```

2. **Azure-Authentifizierungsfehler:**
   ```cmd
   # Verify your endpoint format
   echo %AZURE_OPENAI_ENDPOINT%
   # Should be: https://your-resource.openai.azure.com
   ```

3. **Modell nicht verfügbar:**
   ```cmd
   # For Azure OpenAI
   # Check your deployment name in Azure Portal
   ```

### Integritätsprüfungen

```cmd
# Foundry Local starts its optional HTTP service through the Python SDK.

# Azure OpenAI
curl -H "api-key: %AZURE_OPENAI_API_KEY%" "%AZURE_OPENAI_ENDPOINT%/openai/v1/models"
```

## Nächste Schritte

- **Beispiel 03**: Modellerkennung und Benchmarking
- **Beispiel 04**: Erstellen einer Chainlit-RAG-Anwendung
- **Beispiel 05**: Multi-Agenten-Orchestrierung
- **Beispiel 06**: Weiterleitung von Modellen als Tools

## Referenzen

- [Azure-OpenAI-Dokumentation](https://learn.microsoft.com/azure/ai-services/openai/)
- [Lebenszyklus der Microsoft Foundry Models v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [Foundry-Local-SDK-Referenz](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [Dokumentation zum OpenAI-Python-SDK](https://github.com/openai/openai-python)
- [Leitfaden zu Streaming-Vervollständigungen](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->