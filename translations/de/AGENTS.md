# AGENTS.md

> **Entwicklerleitfaden für Beiträge zu EdgeAI for Beginners**
> 
> Dieses Dokument enthält umfassende Informationen für Entwickler, KI-Agenten und Mitwirkende, die an diesem Repository arbeiten. Es behandelt Einrichtung, Entwicklungsabläufe, Tests und bewährte Vorgehensweisen.
> 
> **Zuletzt aktualisiert**: 12. Dezember 2026 | **Dokumentversion**: 3.1

## Inhaltsverzeichnis

- [Projektübersicht](#project-overview)
- [Repository-Struktur](#repository-structure)
- [Voraussetzungen](#prerequisites)
- [Einrichtungsbefehle](#setup-commands)
- [Entwicklungsablauf](#development-workflow)
- [Testanweisungen](#testing-instructions)
- [Richtlinien zum Codierungsstil](#code-style-guidelines)
- [Richtlinien für Pull Requests](#pull-request-guidelines)
- [Übersetzungssystem](#translation-system)
- [Foundry Local-Integration](#foundry-local-integration)
- [Build und Bereitstellung](#build-and-deployment)
- [Häufige Probleme und Fehlerbehebung](#common-issues-and-troubleshooting)
- [Weitere Ressourcen](#additional-resources)
- [Projektspezifische Hinweise](#project-specific-notes)
- [Hilfe erhalten](#getting-help)

## Projektübersicht

EdgeAI for Beginners ist ein umfassendes Bildungs-Repository, das die Entwicklung von Edge-KI mit Small Language Models vermittelt (SLMs). Der Kurs behandelt die Grundlagen von EdgeAI, die Bereitstellung von Modellen, Optimierungstechniken und produktionsreife Implementierungen mit Microsoft Foundry Local und verschiedenen KI-Frameworks.

**Wichtige Technologien:**
- Python 3.8+ für allgemeine Beispiele; Python 3.11+ für Foundry Local SDK-Beispiele
- .NET C# (KI/ML-Beispiele)
- JavaScript/Node.js mit Electron (für Desktopanwendungen)
- Microsoft Foundry Local SDK
- Microsoft Windows ML 
- VSCode AI Toolkit
- OpenAI SDK
- KI-Frameworks: LangChain, Semantic Kernel, Chainlit
- Modelloptimierung: Llama.cpp, Microsoft Olive, OpenVINO, Apple MLX

**Repository-Typ:** Bildungs-Content-Repository mit 8 Modulen und 10 umfassenden Beispielanwendungen

**Architektur:** Mehrmoduliger Lernpfad mit praktischen Beispielen, die Bereitstellungsmuster für Edge-KI demonstrieren

## Repository-Struktur

```
edgeai-for-beginners/
├── introduction.md          # Course introduction and overview
├── Module01-07/            # Core educational modules (Markdown)
├── Module08/               # Foundry Local toolkit with 10 samples
│   ├── samples/01-06/     # Foundation samples (Python)
│   ├── samples/07/        # API client (Python)
│   ├── samples/08/        # Windows 11 chat app (Electron)
│   └── samples/09-10/     # Advanced multi-agent systems (Python)
├── Workshop/               # Hands-on workshop materials
│   ├── samples/           # Workshop Python samples with utilities
│   │   ├── session01/     # Chat bootstrap samples
│   │   ├── session02-06/  # Progressive workshop sessions
│   │   └── util/          # Workshop utility modules
│   ├── notebooks/         # Jupyter notebook tutorials
│   └── scripts/           # Validation and testing tools
├── translations/          # Multi-language translations (50+ languages)
├── translated_images/     # Localized images
└── imgs/                  # Course images and assets
```

## Voraussetzungen

### Erforderliche Tools

- **Python 3.11+** - Für Beispiele mit Foundry Local SDK 2.5.0; für andere Beispiele können eigene Anforderungen gelten
- **Node.js 16+** - Für die Electron-Beispielanwendung
- **Git** - Für die Versionsverwaltung
- **Microsoft Foundry Local** - Zum lokalen Ausführen von KI-Modellen

### Empfohlene Tools

- **Visual Studio Code** - Mit den Erweiterungen Python, Jupyter und Pylance
- **Windows Terminal** - Für eine bessere Befehlszeilenerfahrung (Windows-Benutzer)
- **Docker** - Für die containerisierte Entwicklung (optional)

### Systemanforderungen

- **RAM**: Mindestens 8 GB, für Szenarien mit mehreren Modellen werden mindestens 16 GB empfohlen
- **Speicherplatz**: 10 GB+ freier Speicherplatz für Modelle und Abhängigkeiten
- **Betriebssystem**: Windows 10/11, macOS 11+ oder Linux (Ubuntu 20.04+)
- **Hardware**: CPU mit AVX2-Unterstützung; GPU (CUDA, Qualcomm NPU) optional, aber empfohlen

### Erforderliche Vorkenntnisse

- Grundlegende Kenntnisse der Python-Programmierung
- Vertrautheit mit Befehlszeilenschnittstellen
- Kenntnisse der KI-/ML-Konzepte (für die Entwicklung von Beispielen)
- Git-Abläufe und Pull-Request-Prozesse

## Einrichtungsbefehle

### Repository einrichten

```bash
# Clone the repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners

# No build step required - this is primarily an educational content repository
```

### Python-Beispiele einrichten (Module08- und Workshop-Beispiele)

```bash
# Create and activate virtual environment
python -m venv .venv
# On Windows
.venv\Scripts\activate
# On macOS/Linux
source .venv/bin/activate

# Install Foundry Local SDK and dependencies
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"

# Install additional dependencies for Module08 samples
cd Module08
pip install -r requirements.txt

# Install Workshop dependencies
cd ../Workshop
pip install -r requirements.txt
```

### Node.js-Beispiele einrichten (Beispiel 08 – Windows-Chat-App)

```bash
cd Module08/samples/08
npm install

# Start in development mode
npm run dev

# Build for production
npm run build

# Create installer
npm run dist
```

### Foundry Local einrichten

Foundry Local ist erforderlich, um die Beispiele auszuführen. Laden Sie es aus dem offiziellen Repository herunter und installieren Sie es:

**Installation:**
- **Windows**: `winget install Microsoft.FoundryLocal`
- **macOS**: `brew tap microsoft/foundrylocal && brew install foundrylocal`
- **Manuell**: Herunterladen von der [Releases-Seite](https://github.com/microsoft/Foundry-Local/releases)

**Schnellstart:**
```bash
# Run a small model in the current Foundry Local catalog
foundry run qwen3-0.6b

# List available models
foundry model list

# Check service status
foundry server status
```

**Hinweis**: Foundry Local wählt automatisch die für Ihre Hardware am besten geeignete Modellvariante aus (CUDA-GPU, Qualcomm NPU oder CPU).

### GA-Status und API-Hinweise

- Microsoft hat Foundry Local als allgemein verfügbar angekündigt. Gehen Sie jedoch nicht davon aus, dass für jedes SDK und jedes Tool derselbe Lebenszyklus gilt. Mit Stand vom 13.12.2026 ist das neueste Python-Paket `foundry-local-sdk` 2.5.0 auf PyPI als Alpha klassifiziert; auch das frühere Paket 1.2.4 ist als Alpha klassifiziert. Verwenden Sie für diese Beispiele das festgelegte Paket 2.5.0, bezeichnen Sie dessen Python-API jedoch als Alpha, bis offizielle Paketmetadaten eine GA-Version ausweisen.
- Die Foundry Local CLI ist in Microsoft Learn als Vorschauversion gekennzeichnet. Die neueste CLI-Version ist `cli-preview-0.14.0`; bezeichnen Sie CLI-Anweisungen als Vorschauversion, nicht als GA.
- In den Azure-Cloud-Beispielen des Kurses wird die allgemein verfügbare, OpenAI-kompatible API Microsoft Foundry Models v1 verwendet. Legen Sie die Basis-URL fest auf `<resource-endpoint>/openai/v1/`; fügen Sie keinen datumsbezogenen `api-version` Parameter hinzu. Der Kurs verwendet derzeit nicht `azure-ai-projects`, fügen Sie es daher nicht als ungenutzte Abhängigkeit hinzu.
- Die Mindestversion des Python-OpenAI-Clients in den Kursumgebungen ist `3.68.0`. Achten Sie darauf, diese Mindestversion in den Anforderungsdateien und den Installationszellen der Notebooks einheitlich zu halten.

Offizielle Statusangaben:

- [Ankündigung zur GA-Version von Foundry Local](https://devblogs.microsoft.com/foundry/foundry-local-ga/)
- [Foundry Local Python SDK auf PyPI](https://pypi.org/project/foundry-local-sdk/)
- [Referenz zur Foundry Local CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
- [Lebenszyklus der Microsoft Foundry Models v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [OpenAI Python SDK auf PyPI](https://pypi.org/project/openai/)

## Entwicklungsablauf

### Inhalte entwickeln

Dieses Repository enthält hauptsächlich **pädagogische Markdown-Inhalte**. Beachten Sie bei Änderungen Folgendes:

1. Bearbeiten Sie `.md` Dateien in den entsprechenden Modulverzeichnissen
2. Halten Sie sich an die vorhandenen Formatierungsmuster
3. Stellen Sie sicher, dass Codebeispiele korrekt und getestet sind
4. Aktualisieren Sie bei Bedarf die entsprechenden übersetzten Inhalte (oder überlassen Sie dies der Automatisierung)

### Beispielanwendungen entwickeln

Für die Python-Beispiele in Module08 (Beispiele 01–07, 09–10):
```bash
cd Module08
python samples/01/chat_quickstart.py "Test message"
```

Für die Python-Beispiele des Workshops:
```bash
cd Workshop/samples/session01
python chat_bootstrap.py "Test message"
```

Für das Electron-Beispiel (Beispiel 08):
```bash
cd Module08/samples/08
npm run dev  # Development with hot reload
```

### Beispielanwendungen testen

Für Python-Beispiele gibt es keine automatisierten Tests, sie lassen sich jedoch durch Ausführen überprüfen:
```bash
# Test basic chat functionality
python samples/01/chat_quickstart.py "Hello"

# Test with specific model
set MODEL=phi-4-mini
python samples/02/openai_sdk_client.py
```

Das Electron-Beispiel verfügt über eine Testinfrastruktur:
```bash
cd Module08/samples/08
npm test           # Run unit tests
npm run test:e2e   # Run end-to-end tests
npm run lint       # Check code style
```

## Testanweisungen

### Inhalte validieren

Das Repository verwendet automatisierte Übersetzungsabläufe. Für Übersetzungen sind keine manuellen Tests erforderlich.

**Manuelle Validierung bei Inhaltsänderungen:**
1. Überprüfen Sie die Markdown-Darstellung mithilfe der Vorschau von `.md` Dateien
2. Stellen Sie sicher, dass alle Links auf gültige Ziele verweisen
3. Testen Sie alle in der Dokumentation enthaltenen Codeausschnitte
4. Prüfen Sie, ob Bilder korrekt geladen werden

### Beispielanwendungen testen

**Module08-/Beispiele/08 (Electron-App) wird umfassend getestet:**
```bash
cd Module08/samples/08

# Run all tests
npm test

# Run unit tests only
npm test -- --testPathPattern=unit

# Run integration tests
npm run test:integration

# Run E2E tests
npm run test:e2e

# Check test coverage
npm test -- --coverage
```

**Python-Beispiele sollten manuell getestet werden:**
```bash
# Module08 samples
python samples/01/chat_quickstart.py "Test prompt"
python samples/04/chainlit_rag.py
python samples/09/multi_agent_system.py

# Workshop samples
cd Workshop/samples/session01
python chat_bootstrap.py "Test prompt"

# Use Workshop validation tools
cd Workshop/scripts
python validate_samples.py  # Validate syntax and imports
python test_samples.py      # Run smoke tests
```

## Richtlinien zum Codierungsstil

### Markdown-Inhalte

- Verwenden Sie eine einheitliche Überschriftenhierarchie (# für den Titel, ## für Hauptabschnitte, ### für Unterabschnitte)
- Geben Sie bei Codeblöcken die Sprache an: ```python, ```bash, ```javascript
- Halten Sie sich bei Tabellen, Listen und Hervorhebungen an die vorhandene Formatierung
- Sorgen Sie für gut lesbare Zeilen (streben Sie ~80–100 Zeichen an, dies ist jedoch keine strikte Vorgabe)
- Verwenden Sie für interne Verweise relative Links

### Python-Codierungsstil

- Halten Sie sich an die PEP-8-Konventionen
- Verwenden Sie nach Möglichkeit Typannotationen
- Fügen Sie Docstrings für Funktionen und Klassen hinzu
- Verwenden Sie aussagekräftige Variablennamen
- Halten Sie Funktionen fokussiert und prägnant

### JavaScript-/Node.js-Codierungsstil

```bash
# Electron sample follows ESLint configuration
cd Module08/samples/08
npm run lint        # Check for style issues
npm run lint:fix    # Auto-fix style issues
npm run format      # Format with Prettier
```

**Wichtige Konventionen:**
- ESLint-Konfiguration im Beispiel 08 enthalten
- Prettier zur Codeformatierung
- Verwenden Sie moderne ES6+-Syntax
- Halten Sie sich an die vorhandenen Muster in der Codebasis

## Richtlinien für Pull Requests

### Beitragsablauf

1. **Forken Sie das Repository** und erstellen Sie einen neuen Branch aus `main`
2. **Nehmen Sie Ihre Änderungen vor** und befolgen Sie dabei die Richtlinien zum Codierungsstil
3. **Testen Sie gründlich** und verwenden Sie dazu die obigen Testanweisungen
4. **Erstellen Sie Commits mit aussagekräftigen Nachrichten** und halten Sie sich an das Format für Conventional Commits
5. **Pushen Sie die Änderungen in Ihren Fork** und erstellen Sie einen Pull Request
6. **Reagieren Sie auf Feedback** der Maintainer während der Überprüfung

### Konvention für Branch-Namen

- `feature/<module>-<description>` - Für neue Funktionen oder Inhalte
- `fix/<module>-<description>` - Für Fehlerbehebungen
- `docs/<description>` - Für Verbesserungen der Dokumentation
- `refactor/<description>` - Für Code-Refactoring

### Format für Commit-Nachrichten

Halten Sie sich an [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(<scope>): <description>

[optional body]

[optional footer]
```

**Beispiele:**
```
feat(Module08): add intent-based routing notebook
docs(AGENTS): update Foundry Local setup instructions
fix(samples/08): resolve Electron build issue
```

### Titelformat
```
[ModuleXX] Brief description of change
```
oder
```
[Module08/samples/XX] Description for sample changes
```

### Verhaltenskodex

Alle Mitwirkenden müssen den [Verhaltenskodex für Open Source von Microsoft](https://opensource.microsoft.com/codeofconduct/)befolgen. Bitte lesen Sie [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) bevor Sie einen Beitrag leisten.

### Vor dem Einreichen

**Bei Inhaltsänderungen:**
- Sehen Sie sich eine Vorschau aller geänderten Markdown-Dateien an
- Prüfen Sie, ob Links und Bilder funktionieren
- Achten Sie auf Tipp- und Grammatikfehler

**Bei Änderungen an Beispielcode (Module08-/Beispiele/08):**
```bash
npm run lint
npm test
```

**Bei Änderungen an Python-Beispielen:**
- Testen Sie, ob sich das Beispiel erfolgreich ausführen lässt
- Prüfen Sie, ob die Fehlerbehandlung funktioniert
- Überprüfen Sie die Kompatibilität mit Foundry Local

### Überprüfungsprozess

- Änderungen an Bildungsinhalten werden auf Richtigkeit und Verständlichkeit geprüft
- Codebeispiele werden auf ihre Funktionalität getestet
- Übersetzungsaktualisierungen werden automatisch von GitHub Actions verarbeitet

## Übersetzungssystem

**WICHTIG:** Dieses Repository verwendet automatische Übersetzungen über GitHub Actions.

- Die Übersetzungen befinden sich im Verzeichnis `/translations/` Verzeichnis (über 50 Sprachen)
- Automatisiert über den `co-op-translator.yml` Workflow
- **Übersetzungsdateien NICHT manuell bearbeiten** - sie werden überschrieben
- Bearbeiten Sie nur englische Quelldateien im Stammverzeichnis und in den Modulverzeichnissen
- Übersetzungen werden beim Push in den Branch `main` automatisch erstellt

## Foundry Local-Integration

Für die meisten Beispiele in Module08 muss Microsoft Foundry Local ausgeführt werden.

### Installation und Einrichtung

**Foundry Local installieren:**
```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Python SDK installieren:**
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### Foundry Local starten
```bash
# Start the runtime and run a small model from the current catalog
foundry run qwen3-0.6b

# Check service status
foundry server status

# List available models
foundry model list
```

### SDK-Verwendung (Python)
```python
from foundry_local_sdk import (
    ChatSession,
    Configuration,
    FoundryLocalManager,
    MessageItem,
    Request,
    TextItem,
)

FoundryLocalManager.initialize(Configuration(app_name="EdgeAIForBeginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen3-0.6b")
if model is None:
    raise RuntimeError("The qwen3-0.6b alias is not available in this catalog.")
model.download()
model.load()

with ChatSession(model) as session:
    with Request().add_item(MessageItem.user("Hello!")) as request:
        with session.process_request(request) as response:
            for item in response:
                if isinstance(item, TextItem):
                    print(item.text)

model.unload()
manager.close()
```

### Foundry Local überprüfen
```bash
# Service status and endpoint
foundry server status

# List loaded models (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models

# Note: Port is displayed when running 'foundry server status'
```

### Umgebungsvariablen für Beispiele

Die meisten Beispiele verwenden die folgenden Umgebungsvariablen:
```bash
# Foundry Local configuration
# Model alias used by the local samples
set MODEL=qwen3-0.6b
# The in-process SDK does not require an API key. HTTP samples may use a
# placeholder key when they explicitly start the optional local web service.
set API_KEY=none

# Optional HTTP endpoint (only for samples using the web service).
# Replace PORT with the port reported by the running service.
set BASE_URL=http://localhost:PORT

# Microsoft Foundry project clients use this endpoint with Microsoft Entra ID.
set FOUNDRY_PROJECT_ENDPOINT=https://your-resource.services.ai.azure.com/api/projects/your-project

# OpenAI-compatible Microsoft Foundry endpoints accept a key or bearer token.
set AZURE_INFERENCE_CREDENTIAL=your-key-or-token
```

**Hinweis**: Foundry Local SDK 2.5.0 führt Inferenz standardmäßig prozessintern aus. Bei Beispielen, die OpenAI-kompatibles HTTP verwenden, muss der optionale Webdienst ausdrücklich gestartet und die von ihm angegebene URL verwendet werden. Katalogaliase und verfügbare Varianten hängen von der Hardware ab und können sich im Lauf der Zeit ändern. Das Python-Paket ist als Alpha klassifiziert; die CLI ist eine Vorschauversion.

## Build und Bereitstellung

### Inhalte bereitstellen

Dieses Repository besteht hauptsächlich aus Dokumentation – für die Inhalte ist kein Build-Prozess erforderlich.

### Beispielanwendungen erstellen

**Electron-Anwendung (Module08-/Beispiele/08):**
```bash
cd Module08/samples/08

# Development build
npm run dev

# Production build
npm run build

# Create Windows installer
npm run dist

# Create portable executable
npm run pack
```

**Python-Beispiele:**
Kein Build-Prozess – die Beispiele werden direkt mit dem Python-Interpreter ausgeführt.

## Häufige Probleme und Fehlerbehebung

> **Tipp**: Sehen Sie in den [GitHub-Issues](https://github.com/microsoft/edgeai-for-beginners/issues) nach bekannten Problemen und Lösungen.

### Kritische Probleme (Blockierend)

#### Foundry Local wird nicht ausgeführt
**Problem:** Beispiele schlagen mit Verbindungsfehlern fehl

**Lösung:**
```bash
# Check if service is running
foundry server status

# Start service with a model
foundry run qwen3-0.6b

# Or explicitly start service
foundry server start

# List loaded models
foundry model list

# Verify via REST API (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models
```

### Häufige Probleme (Mittelschwer)

#### Probleme mit der virtuellen Python-Umgebung
**Problem:** Modulimportfehler

**Lösung:**
```bash
# Ensure virtual environment is activated
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

#### Probleme beim Erstellen von Electron
**Problem:** Fehler bei npm install oder beim Build

**Lösung:**
```bash
cd Module08/samples/08
# Clean install
npm run clean
rm -rf node_modules package-lock.json
npm install
```

### Probleme mit Workflows (Geringfügig)

#### Konflikte im Übersetzungsworkflow
**Problem:** Der Übersetzungs-PR steht im Konflikt mit Ihren Änderungen

**Lösung:**
- Bearbeiten Sie nur englische Quelldateien
- Überlassen Sie Übersetzungen dem automatisierten Übersetzungsworkflow
- Falls Konflikte auftreten, führen Sie `main` in Ihren Branch zusammen, nachdem die Übersetzungen zusammengeführt wurden

#### Fehler beim Herunterladen von Modellen
**Problem:** Foundry Local kann keine Modelle herunterladen

**Lösung:**
```bash
# Check internet connectivity
# Clear model cache and retry
foundry cache remove <model-alias>
foundry run <model-alias>

# Check available disk space (models can be 2-16GB)
# Verify firewall settings allow downloads
```

## Weitere Ressourcen

### Lernpfade
- **Einsteigerpfad:** Module 01–02 (7–9 Stunden)
- **Fortgeschrittenenpfad:** Module 03–04 (9–11 Stunden)
- **Aufbaupfad:** Module 05–07 (12–15 Stunden)
- **Expertenpfad:** Modul 08 (8–10 Stunden)
- **Praktischer Workshop:** Workshopmaterialien (6–8 Stunden)

### Wichtige Modulinhalte
- **Modul01:** Grundlagen von EdgeAI und Fallstudien aus der Praxis
- **Modul02:** Small Language Model (SLM) Familien und Architekturen
- **Modul03:** Strategien für lokale und cloudbasierte Bereitstellung
- **Module04:** Modelloptimierung mit mehreren Frameworks (Llama.cpp, Microsoft Olive, OpenVINO, Qualcomm QNN, Apple MLX)
- **Module05:** SLMOps – Produktionsbetrieb
- **Module06:** KI-Agenten und Funktionsaufrufe
- **Module07:** Plattformspezifische Implementierungen
- **Module08:** Foundry Local-Toolkit mit 10 umfassenden Beispielen

### Externe Abhängigkeiten
- [Microsoft Foundry Local](https://github.com/microsoft/Foundry-Local) - Lokale KI-Modelllaufzeit mit OpenAI-kompatibler API
  - [Dokumentation](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
  - [Python-SDK 2.5.0](https://github.com/microsoft/Foundry-Local/blob/releases/rel-2.5.0/sdk_v2/python/README.md)
  - [JavaScript-SDK](https://github.com/microsoft/Foundry-Local/tree/main/sdk/javascript)
- [Llama.cpp](https://github.com/ggml-org/llama.cpp) - Optimierungsframework
- [Microsoft Olive](https://microsoft.github.io/Olive/) - Toolkit zur Modelloptimierung
- [OpenVINO](https://docs.openvino.ai/) - Optimierungs-Toolkit von Intel

## Projektspezifische Hinweise

### Beispielanwendungen für Module08

Das Repository umfasst 10 umfassende Beispielanwendungen:

1. **01-REST Chat Quickstart** - Grundlegende OpenAI-SDK-Integration
2. **02-OpenAI SDK Integration** - Erweiterte SDK-Funktionen
3. **03-Model Discovery & Benchmarking** - Tools zum Modellvergleich
4. **04-Chainlit RAG Application** - Retrieval-Augmented Generation
5. **05-Multi-Agent Orchestration** - Grundlegende Koordination von Agenten
6. **06-Models-as-Tools Router** - Intelligentes Modell-Routing
7. **07-Direct API Client** - API-Integration auf niedriger Ebene
8. **08-Windows 11 Chat App** - Native Electron-Desktopanwendung
9. **09-Advanced Multi-Agent System** - Komplexe Agenten-Orchestrierung
10. **10-Foundry Tools Framework** - LangChain/Semantic-Kernel-Integration

### Workshop-Beispielanwendungen

Der Workshop umfasst 6 aufeinander aufbauende Sitzungen mit praktischen Implementierungen:

1. **Sitzung 01** - Chat-Grundgerüst mit Foundry Local-Integration
2. **Sitzung 02** - RAG-Pipeline und Evaluierung mit RAGAS
3. **Sitzung 03** - Benchmarking von Open-Source-Modellen
4. **Sitzung 04** - Modellvergleich und -auswahl
5. **Sitzung 05** - Multi-Agenten-Orchestrierungssysteme
6. **Sitzung 06** - Modell-Routing und Pipeline-Verwaltung

Jedes Beispiel veranschaulicht verschiedene Aspekte der Edge-KI-Entwicklung mit Foundry Local.

### Leistungsaspekte

- SLMs sind für den Edge-Einsatz optimiert (2–16 GB RAM)
- Lokale Inferenz ermöglicht Antwortzeiten von 50–500 ms
- Quantisierungstechniken erzielen eine Größenreduzierung um 75 % bei 85 % Leistungserhalt
- Echtzeit-Konversationsfunktionen mit lokalen Modellen

### Sicherheit und Datenschutz

- Die gesamte Verarbeitung erfolgt lokal – es werden keine Daten an die Cloud gesendet
- Geeignet für datenschutzsensible Anwendungen (Gesundheitswesen, Finanzwesen)
- Erfüllt Anforderungen an die Datensouveränität
- Foundry Local wird vollständig auf lokaler Hardware ausgeführt

## Hilfe erhalten

### Dokumentation

- **Haupt-README**: [README.md](README.md) - Repository-Übersicht und Lernpfade
- **Lernleitfaden**: [STUDY_GUIDE.md](STUDY_GUIDE.md) - Lernmaterialien und Zeitplan
- **Support**: [SUPPORT.md](SUPPORT.md) - So erhalten Sie Hilfe
- **Sicherheit**: [SECURITY.md](SECURITY.md) - Sicherheitsprobleme melden

### Community-Support

- **GitHub-Issues**: [Fehler melden oder Funktionen vorschlagen](https://github.com/microsoft/edgeai-for-beginners/issues)
- **GitHub Discussions**: [Fragen stellen und Ideen austauschen](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **Foundry Local-Issues**: [Technische Probleme mit Foundry Local](https://github.com/microsoft/Foundry-Local/issues)

### Kontakt

- **Maintainer**: Siehe [CODEOWNERS](https://github.com/microsoft/edgeai-for-beginners/blob/main/.github/CODEOWNERS)
- **Sicherheitsprobleme**: Befolgen Sie die verantwortungsvolle Offenlegung gemäß [SECURITY.md](SECURITY.md)
- **Microsoft-Support**: Für Enterprise-Support wenden Sie sich an den Microsoft-Kundendienst

### Weitere Ressourcen

- **Microsoft Learn**: [Lernpfade zu KI und maschinellem Lernen](https://learn.microsoft.com/training/browse/?products=ai-services)
- **Foundry Local-Dokumentation**: [Offizielle Dokumentation](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
- **Community-Beispiele**: Sehen Sie sich [GitHub Discussions](https://github.com/microsoft/edgeai-for-beginners/discussions) an, um Beiträge aus der Community zu finden

---

**Dies ist ein Bildungs-Repository, das sich der Vermittlung der Edge-KI-Entwicklung widmet. Der wichtigste Beitrag besteht darin, Bildungsinhalte zu verbessern und/Beispielanwendungen hinzuzufügen und zu erweitern, die Edge-KI-Konzepte veranschaulichen.**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->