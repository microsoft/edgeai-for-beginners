# Sitzung 1: Erste Schritte mit Foundry Local

## Zusammenfassung

Lerne, deine ersten KI-Modelle mit Microsoft Foundry Local zu installieren, zu konfigurieren und auszuführen. Diese praxisorientierte Sitzung bietet eine schrittweise Einführung in die lokale Inferenz – von der Installation bis zum Erstellen deiner ersten Chat-Anwendung mit Modellen wie Phi-4, Qwen und DeepSeek.

**Versionsstatus:** Foundry Local ist ein GA-Produkt, aber das aktuelle Python-SDK
-Paket ist auf PyPI als Alpha eingestuft und die CLI befindet sich in der Vorschau. Dieser Workshop
verwendet für seine Beispiele das aktuelle SDK-Paket. Prüfe den [Paketstatus](https://pypi.org/project/foundry-local-sdk/)
und den [Lebenszyklus der CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
, bevor du diese Schnittstellen in der Produktion verwendest.

## Lernziele

Am Ende dieser Sitzung kannst du:

- **Installation und Konfiguration**: Foundry Local einrichten und die Installation ordnungsgemäß überprüfen
- **CLI-Bedienung meistern**: Die Foundry Local CLI zur Modellverwaltung und Bereitstellung verwenden
- **Dein erstes Modell ausführen**: Ein lokales KI-Modell erfolgreich bereitstellen und damit interagieren
- **Eine Chat-App erstellen**: Eine einfache Chat-Anwendung mit dem Foundry Local Python SDK erstellen
- **Lokale KI verstehen**: Die Grundlagen der lokalen Inferenz und Modellverwaltung verstehen

## Voraussetzungen

### Systemanforderungen

- **Windows**: Windows 11 (22H2 oder höher) ODER **macOS**: macOS 11+ (eingeschränkte Unterstützung)
- **Arbeitsspeicher**: Mindestens 8 GB, 16 GB oder mehr empfohlen
- **Speicherplatz**: Mindestens 10 GB freier Speicherplatz für Modelle
- **Python**: Version 3.11 oder höher installiert
- **Administratorzugriff**: Administratorrechte für die Installation

### Entwicklungsumgebung

- Visual Studio Code mit Python-Erweiterung (empfohlen)
- Zugriff auf die Befehlszeile (PowerShell unter Windows, Terminal unter macOS)
- Git zum Klonen von Repositorys (optional)

## Ablauf des Workshops (30 Minuten)

### Schritt 1: Foundry Local installieren (5 Minuten)

#### Installation unter Windows

Installiere Foundry Local mit dem Windows-Paketmanager:

```powershell
# Install via winget (recommended)
winget install Microsoft.FoundryLocal
```

Alternative: Direkt herunterladen von [Microsoft Learn](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)

#### Installation unter macOS (Eingeschränkte Unterstützung)

> [!NOTE]
> Die Unterstützung für macOS befindet sich derzeit in der Vorschau. Aktuelle Informationen zur Verfügbarkeit findest du in der offiziellen Dokumentation.

Falls verfügbar, installiere es mit Homebrew:

```bash
# If Homebrew formula is available
brew update
brew install foundry-local

# Or manual download (check official docs for latest)
curl -L -o foundry-local.tar.gz "https://download.microsoft.com/foundry-local/latest/macos/foundry-local.tar.gz"
tar -xzf foundry-local.tar.gz
sudo ./install.sh
```

**Alternative für macOS-Nutzer:**
- Verwende eine Windows-11-VM (Parallels/UTM) und führe die Windows-Schritte aus
- Führe es, falls verfügbar, in einem Container aus und konfiguriere es `FOUNDRY_LOCAL_ENDPOINT`

### Schritt 2: Installation überprüfen (3 Minuten)

Starte nach der Installation dein Terminal neu und überprüfe, ob Foundry Local funktioniert:

```powershell
# Check if Foundry Local is installed correctly
foundry --version

# View available commands
foundry --help
```

Die erwartete Ausgabe sollte Versionsinformationen und verfügbare Befehle anzeigen.

### Schritt 3: Python-Umgebung einrichten (5 Minuten)

Erstelle für diesen Workshop eine dedizierte Python-Umgebung:

**Windows:**
```powershell
# Create virtual environment
py -m venv .venv

# Activate environment
.\.venv\Scripts\Activate.ps1

# Upgrade pip and install dependencies
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

**macOS/Linux:**
```bash
# Create virtual environment
python3 -m venv .venv

# Activate environment
source .venv/bin/activate

# Upgrade pip and install dependencies
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### Schritt 4: Dein erstes Modell ausführen (7 Minuten)

Führen wir jetzt unser erstes KI-Modell lokal aus!

#### Beginne mit Phi-4 Mini (Als erstes Modell empfohlen)

```powershell
# Download and start qwen3-0.6b (small CPU model)
foundry run qwen3-0.6b

# Test the model with a simple prompt
foundry complete qwen3-0.6b "Hello, introduce yourself in one sentence"
```

> [!TIP]
> Dieser Befehl lädt das Modell (beim ersten Mal) herunter und startet automatisch den Foundry Local-Dienst.

#### Aktive Prozesse überprüfen

```powershell
# List available models (shows downloaded models)
foundry model list

# Check service status
foundry server status

# See what models are cached locally
foundry cache list
```

#### Andere Modelle ausprobieren

Sobald phi-4-mini funktioniert, kannst du mit anderen Modellen experimentieren:

```powershell
# Larger model with better capabilities
foundry complete gpt-oss-20b "Explain edge AI in simple terms"

# Fast, efficient model
foundry complete qwen2.5-0.5b "What are the benefits of local AI inference?"
```

### Schritt 5: Deine erste Chat-Anwendung erstellen (10 Minuten)

Erstellen wir jetzt eine Python-Anwendung, die die soeben gestarteten Modelle verwendet.

#### Chat-Skript erstellen

Erstelle eine neue Datei mit dem Namen `my_first_chat.py` (oder verwende das bereitgestellte Beispiel):

```python
#!/usr/bin/env python3
"""
My First Foundry Local Chat Application
Using the Foundry Local SDK 2.5.0 Python API
"""

import os
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

def main():
    # Get model alias from environment or use default
    alias = os.getenv("FOUNDRY_LOCAL_ALIAS", "qwen3-0.6b")

    try:
        # Configure and initialize the SDK singleton with its optional web service.
        config = Configuration(
            app_name="edgeai-for-beginners-workshop",
            web=Configuration.WebService(urls="http://127.0.0.1:0"),
        )
        FoundryLocalManager.initialize(config)
        manager = FoundryLocalManager.instance

        # Resolve, download, and load the requested catalog model.
        model = manager.catalog.get_model(alias)
        if model is None:
            raise ValueError(f"Model {alias!r} was not found in the catalog")
        model.download()
        model.load()
        model_id = model.id

        # Start the optional service before reading its bound endpoint.
        manager.start_web_service()
        endpoint = f"{manager.urls[0].rstrip('/')}/v1"
        client = OpenAI(base_url=endpoint, api_key="none")

        print("🤖 Welcome to your first local AI chat!")
        print(f"🤖 Using model: {alias} -> {model_id}")
        print(f"🌐 Endpoint: {endpoint}")
        print("�💡 Type 'quit' to exit\n")

    except Exception as e:
        print(f"❌ Failed to initialize Foundry Local: {e}")
        print("💡 Make sure Foundry Local is installed: foundry --version")
        return

    while True:
        # Get user input
        user_message = input("You: ").strip()

        if user_message.lower() in ['quit', 'exit', 'bye']:
            print("👋 Goodbye!")
            break

        if not user_message:
            continue

        try:
            # Send message to local AI model
            response = client.chat.completions.create(
                model=model_id,
                messages=[
                    {"role": "system", "content": "You are a helpful AI assistant running locally."},
                    {"role": "user", "content": user_message}
                ],
                max_tokens=200,
                temperature=0.7
            )

            # Display the response
            ai_response = response.choices[0].message.content
            print(f"🤖 AI: {ai_response}\n")

        except Exception as e:
            print(f"❌ Error: {e}")
            print("💡 Check service status: foundry server status\n")

if __name__ == "__main__":
    main()
```

> [!TIP]
> **Verwandte Beispiele**: Weitere fortgeschrittene Anwendungsbeispiele findest du hier:
>
> - **Python-Beispiel**: `Workshop/samples/session01/chat_bootstrap.py` – Enthält Streaming-Antworten und Fehlerbehandlung
> - **Jupyter-Notebook**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` – Interaktive Version mit ausführlichen Erläuterungen

#### Chat-Anwendung testen

```powershell
# The SDK initializes Foundry Local and loads the catalog model.
# Just run your chat application
python my_first_chat.py
```

Alternative: Verwende direkt die bereitgestellten Beispiele

```powershell
# Try the complete sample with streaming support
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
```

Oder sieh dir das interaktive Notebook an
Öffne das Workshop-/-Notebooks/session01_chat_bootstrap.ipynb in VS Code

Probiere diese Beispielunterhaltungen aus:

- „Was ist Microsoft Foundry Local?“
- „Nenne 3 Vorteile der lokalen Ausführung von KI-Modellen“
- „Hilf mir, Edge-KI zu verstehen“

## Das hast du erreicht

Glückwunsch! Du hast erfolgreich:

1. ✅ **Foundry Local installiert** und überprüft, dass es funktioniert
2. ✅ **dein erstes KI-Modell gestartet** (qwen3-0.6b) lokal
3. ✅ **verschiedene Modelle getestet** über die Befehlszeile
4. ✅ **eine Chat-Anwendung erstellt** die eine Verbindung zu deiner lokalen KI herstellt
5. ✅ **lokale KI-Inferenz erlebt** ohne Abhängigkeit von der Cloud

## Was ist passiert?

### Lokale KI-Inferenz

- Deine KI-Modelle laufen vollständig auf deinem Computer
- Es werden keine Daten an die Cloud gesendet
- Antworten werden lokal mit deiner CPU/GPU
- generiert

### Modellverwaltung

- `foundry run` lädt Modelle herunter und startet sie
- **Foundry Local SDK 2.5.0** initialisiert den Manager, den optionalen Webdienst und das Katalogmodell
- Modelle werden für die spätere Verwendung lokal zwischengespeichert
- Es können mehrere Modelle heruntergeladen werden, normalerweise läuft jedoch jeweils nur eines
- Der Dienst verwaltet den Lebenszyklus der Modelle automatisch

### SDK- und CLI-Ansätze

- **CLI-Ansatz**: Manuelle Modellverwaltung mit `foundry run <model>`
- **SDK-Ansatz**: Initialisiere `FoundryLocalManager` mit `Configuration`, lade dann ein Katalogmodell herunter und/lade es
- **Empfehlung**: Verwende das SDK für Anwendungen und die CLI zum Testen und Erkunden

## Referenz gängiger Befehle

### Wichtige CLI-Befehle

```powershell
# Installation & Setup
foundry --version              # Check installation
foundry --help                 # View all commands

# Model Management
foundry model list             # List available models
foundry run <model>      # Download and start a model
foundry complete <model> "text"  # One-shot prompt
foundry cache list             # Show downloaded models

# Service Management
foundry server status         # Check if service is running
foundry server start          # Start the service manually
foundry server stop           # Stop the service
```

### Modellempfehlungen

- **qwen3-0.6b**: Kleines Einsteigermodell, das auf der CPU ausgeführt werden kann
- **phi-4-mini**: Größeres Allzweckmodell
- **qwen2.5-0.5b**: Schnellste Inferenz bei minimalem Speicherbedarf
- **gpt-oss-20b**: Höhere Antwortqualität, benötigt mehr Ressourcen
- **qwen2.5-coder-0.5b**: Optimiert für Programmierung und Codeaufgaben

## Fehlerbehebung

### „Foundry-Befehl nicht gefunden“

**Lösung:**

```powershell
# Restart your terminal after installation
# Or manually add to PATH (Windows)
$env:PATH += ";C:\Program Files\Microsoft\FoundryLocal"
```

### „Modell konnte nicht geladen werden“

**Lösung:**

```powershell
# Check available system memory
foundry server status

# Try a smaller model first
foundry run qwen3-0.6b

# Check disk space for model downloads
# Models are stored in: %USERPROFILE%\.foundry\models (Windows)
```

### „Verbindung zu localhost abgelehnt“

**Lösung:**

```powershell
# Check if service is running
foundry server status

# Start service if needed
foundry server start

# Use the URL and port shown by `foundry server status`.
```

## Nächste Schritte

### Unmittelbar nächste Schritte

1. **Experimentiere** mit verschiedenen Modellen und Prompts
2. **Passe** deine Chat-Anwendung an, um verschiedene Modelle auszuprobieren
3. **Erstelle** eigene Prompts und teste die Antworten
4. **Erkunde** Sitzung 2: RAG-Anwendungen erstellen

### Fortgeschrittener Lernpfad

1. **Sitzung 2**: Erstelle KI-Lösungen mit RAG (Retrieval-Augmented Generation)
2. **Sitzung 3**: Vergleiche verschiedene Open-Source-Modelle
3. **Sitzung 4**: Arbeite mit hochmodernen Modellen
4. **Sitzung 5**: Erstelle KI-Systeme mit mehreren Agenten

## Umgebungsvariablen (Optional)

Für fortgeschrittenere Anwendungsfälle kannst du diese Umgebungsvariablen festlegen:

| Variable | Zweck | Beispiel |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | Zu verwendendes Standardmodell | `qwen3-0.6b` |
| `FOUNDRY_LOCAL_ENDPOINT` | Endpunkt-URL überschreiben | `http://localhost:<port>/v1` |

Erstelle eine `.env` Datei in deinem Projektverzeichnis:
```
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
```

Ersetze `<port>` durch den von `foundry server status`.

## Zusätzliche Ressourcen

### Dokumentation

- [Referenz zum Foundry Local Python SDK](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/reference/reference-sdk?pivots=programming-language-python)
- [Installationsanleitung für Foundry Local](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)
- [Modellkatalog](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/models)

### Beispielcode

- **Python-Beispiel für Sitzung 01**: `Workshop/samples/session01/chat_bootstrap.py` – Vollständige Chat-App mit Streaming
- **Notebook für Sitzung 01**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` – Interaktives Tutorial
- [Beispiel 01 für Modul 08](../Module08/samples/01/README.md) – REST-Chat-Schnellstart
- [Beispiel 02 für Modul 08](../Module08/samples/02/README.md) – OpenAI-SDK-Integration
- [Beispiel 03 für Modul 08](../Module08/samples/03/README.md) – Modellerkennung und Benchmarking

### Community

- [GitHub-Diskussionen zu Foundry Local](https://github.com/microsoft/Foundry-Local/discussions)
- [Azure AI Community](https://techcommunity.microsoft.com/category/artificialintelligence)

---

**Dauer der Sitzung**: 30 Minuten praktische Übungen + 15 Minuten Fragen und Antworten
**Schwierigkeitsgrad**: Anfänger
**Voraussetzungen**: Windows 11/macOS 11+, Python 3.11+, Administratorzugriff

## Beispielszenario für den Workshop

### Praxiskontext

**Szenario**: Ein IT-Team in einem Unternehmen muss die KI-Inferenz auf dem Gerät für die Verarbeitung sensiblen Mitarbeiterfeedbacks bewerten, ohne Daten an externe Dienste zu senden.

**Dein Ziel**: Zeige, dass lokale KI-Modelle qualitativ hochwertige Antworten mit einer Latenz von unter einer Sekunde liefern und dabei den vollständigen Datenschutz gewährleisten können.

### Test-Prompts

Verwende diese Prompts, um deine Einrichtung zu überprüfen:

```json
[
    "List two benefits of local inference.",
    "Summarize why keeping data on device improves privacy.",
    "Give one trade-off when choosing a small model over a large model."
]
```

### Erfolgskriterien

- ✅ Auf alle Prompts erfolgen Antworten in weniger als 2 Sekunden
- ✅ Keine Daten verlassen deinen lokalen Computer
- ✅ Die Antworten sind relevant und hilfreich
- ✅ Deine Chat-Anwendung funktioniert reibungslos

Mit dieser Überprüfung stellst du sicher, dass deine Foundry-Local-Einrichtung für die fortgeschrittenen Workshops in den Sitzungen 2 bis 6 bereit ist.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->