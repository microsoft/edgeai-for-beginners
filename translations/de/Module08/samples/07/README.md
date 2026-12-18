# Foundry Local als API-Beispiel

Dieses Beispiel verwendet das Foundry Local v2 Python-SDK, um Katalogmodelle zu laden und den optionalen HTTP-Dienst zu starten. Anschließend werden direkte HTTP-Integrationsmuster vorgestellt.

## Übersicht

Basierend auf den offiziellen Foundry Local-Mustern von Microsoft bietet dieses Beispiel:
- Direkte REST-API-Integration mit FoundryLocalManager
- Benutzerdefinierte HTTP-Client-Implementierung
- Modellverwaltung und Zustandsüberwachung
- Verarbeitung von Streaming- und Nicht-Streaming-Antworten
- Produktionsreife Fehlerbehandlung und Wiederholungslogik

## Voraussetzungen

1. **Installation von Foundry Local**
   ```powershell
   # Install from GitHub releases
   winget install Microsoft.FoundryLocal
   ```

2. **Python-Abhängigkeiten**
   ```bash
   pip install foundry-local-sdk==2.5.0 requests aiohttp
   ```
   Verwenden Sie Python 3.11–3.13 mit den gemeinsamen Anforderungen von Module08.

## Architektur

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Your App      │───▶│  REST API Client │───▶│  Foundry Local  │
│                 │    │                  │    │   Service       │
│ - Custom Logic  │    │ - HTTP Requests  │    │ - Model Loading │
│ - Business Rules│    │ - Authentication │    │ - Inference     │
│ - Data Pipeline │    │ - Error Handling │    │ - Health Check  │
└─────────────────┘    └──────────────────┘    └─────────────────┘
```

## Hauptfunktionen

### 1. **Direkte HTTP-Integration**
- Reine REST-API-Aufrufe ohne SDK-Abhängigkeiten
- Benutzerdefinierte Authentifizierung und Header
- Vollständige Kontrolle über die Anforderungs-/und Antwortverarbeitung

### 2. **Modellverwaltung**
- Dynamisches Laden und Entladen von Modellen
- Zustandsüberwachung und Statusprüfungen
- Erfassung von Leistungsmetriken

### 3. **Produktionsmuster**
- Wiederholungsmechanismen mit exponentiellem Backoff
- Leistungsschalter für Fehlertoleranz
- Umfassende Protokollierung und Überwachung

### 4. **Flexible Antwortverarbeitung**
- Streaming-Antworten für Echtzeitanwendungen
- Stapelverarbeitung für Szenarien mit hohem Durchsatz
- Benutzerdefinierte Antwortanalyse und -validierung

## Anwendungsbeispiele

### Grundlegende API-Integration
```python
from api_client import CompletionRequest, FoundryAPIClient, ResponseStatus

async with FoundryAPIClient(model_alias="qwen3-0.6b") as client:
    response = await client.complete(
        CompletionRequest(prompt="Explain quantum computing", max_tokens=500)
    )
    if response.status != ResponseStatus.SUCCESS:
        raise RuntimeError(response.error_message)
    print(response.content)
```

### Streaming-Integration
```python
# Stream responses for real-time applications
async with FoundryAPIClient(model_alias="qwen3-0.6b") as client:
    async for chunk in client.stream_complete(
        CompletionRequest(prompt="Write a story about AI", stream=True)
    ):
        if chunk.status != ResponseStatus.SUCCESS:
            raise RuntimeError(chunk.error_message)
        print(chunk.content, end="", flush=True)
```

### Zustandsüberwachung
```python
# Check service health
health = await client.health_check()
print(f"Service Status: {health.status}")
print(f"Active Models: {health.loaded_models}")
print(f"Memory Usage: {health.memory_usage}")
```

## Dateistruktur

```
07/
├── README.md              # This documentation
├── requirements.txt       # Python dependencies
├── api_client.py         # Core API client implementation
├── health_monitor.py     # Health checking and monitoring
├── examples/
│   ├── basic_usage.py    # Simple API integration example
│   ├── streaming.py      # Streaming response example
│   ├── batch_processing.py # Batch processing example
│   └── production.py     # Production-ready implementation
└── tests/
    ├── test_api_client.py    # Unit tests for API client
    └── test_integration.py   # Integration tests
```

## Microsoft Foundry Local-Integration

Dieses Beispiel folgt dem Muster des Foundry Local v2.5.0 Python-SDK:

1. **SDK-Integration**: Initialisiert `Configuration` und verwendet `FoundryLocalManager` Singleton
2. **REST-Endpunkte**: Direkte Aufrufe von `/v1/chat/completions` und anderen Endpunkten
3. **Authentifizierung**: Verwendet den API-Schlüsselwert des lokalen Dienstes `none`
4. **Modellverwaltung**: Katalogsuche, Download, Laden und Entladen über Modell-Handles
5. **Fehlerbehandlung**: Von Microsoft empfohlene Fehlercodes und Antworten

## Erste Schritte

1. **Abhängigkeiten installieren**
   ```bash
   pip install -r requirements.txt
   ```

2. **Grundlegendes Beispiel ausführen**
   ```bash
   python examples/basic_usage.py
   ```

3. **Streaming ausprobieren**
   ```bash
   python examples/streaming.py
   ```

4. **Produktionsumgebung einrichten**
   ```bash
   python examples/production.py
   ```

## Konfiguration

Umgebungsvariablen zur Anpassung:
- `FOUNDRY_MODEL`: Zu verwendendes Standardmodell (Standard: "qwen3-0.6b")
- `FOUNDRY_TIMEOUT`: Anforderungs-Timeout in Sekunden (Standard: 30)
- `FOUNDRY_RETRIES`: Anzahl der Wiederholungsversuche (Standard: 3)
- `FOUNDRY_LOG_LEVEL`: Protokollierungsstufe (Standard: "INFO")

## Bewährte Vorgehensweisen

1. **Verbindungsverwaltung**: Verwenden Sie HTTP-Verbindungen wieder, um die Leistung zu verbessern
2. **Fehlerbehandlung**: Implementieren Sie eine geeignete Wiederholungslogik mit exponentiellem Backoff
3. **Ressourcenüberwachung**: Überwachen Sie den Speicherverbrauch und die Leistung von Modellen
4. **Sicherheit**: Verwenden Sie auch bei lokalen Diensten eine geeignete Authentifizierung
5. **Tests**: Schließen Sie sowohl Unit- als auch Integrationstests ein

## Problembehandlung

### Häufige Probleme

**Dienst antwortet nicht**
```bash
# The sample starts the optional service and reads its URL from manager.urls.
```

**Probleme beim Laden von Modellen**
```bash
# Inspect aliases with manager.catalog.list_models(); the sample downloads the selected alias.
```

**Verbindungsfehler**
- Prüfen Sie, ob der ausgewählte Modellalias im SDK-Katalog vorhanden ist
- Prüfen Sie die Firewall-Einstellungen
- Stellen Sie sicher, dass die Authentifizierungs-Header korrekt sind

## Leistungsoptimierung

1. **Verbindungspooling**: Verwenden Sie Sitzungsobjekte für mehrere Anforderungen
2. **Asynchrone Vorgänge**: Nutzen Sie asyncio für gleichzeitige Anforderungen
3. **Zwischenspeicherung**: Speichern Sie Modellantworten bei Bedarf im Cache
4. **Überwachung**: Überwachen Sie Antwortzeiten und passen Sie Timeouts an

## Lernergebnisse

Nach Abschluss dieses Beispiels verstehen Sie:
- Direkte REST-API-Integration mit Foundry Local
- Muster zur Implementierung benutzerdefinierter HTTP-Clients
- Produktionsreife Fehlerbehandlung und Überwachung
- Die Architektur des Microsoft Foundry Local-Dienstes
- Techniken zur Leistungsoptimierung für lokale KI-Dienste

## Nächste Schritte

- Beispiel 08 erkunden: Chat-Anwendung für Windows 11
- Beispiel 09 ausprobieren: Multi-Agenten-Orchestrierung
- Beispiel 10 kennenlernen: Foundry Local als Tools-Integration

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->