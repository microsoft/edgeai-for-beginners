# Leitfaden zur Entwicklung von Edge-KI für Windows

## Einführung

Willkommen bei der Entwicklung von Edge-KI für Windows – Ihrem umfassenden Leitfaden zum Erstellen intelligenter Anwendungen, die mithilfe der Windows AI Foundry-Plattform von Microsoft die Leistungsfähigkeit geräteinterner KI nutzen. Dieser Leitfaden richtet sich speziell an Windows-Entwickler, die modernste Edge-KI-Funktionen in ihre Anwendungen integrieren und dabei das gesamte Spektrum der Windows-Hardwarebeschleunigung nutzen möchten.

### Die Vorteile von Windows AI

Windows AI Foundry ist eine einheitliche, zuverlässige und sichere Plattform, die den gesamten Lebenszyklus der KI-Entwicklung unterstützt – von der Modellauswahl und Feinabstimmung bis hin zu Optimierung und Bereitstellung auf CPU-, GPU-, NPU- und hybriden Cloud-Architekturen. Die Plattform macht KI-Entwicklung für alle zugänglich und bietet:

- **Hardwareabstraktion**: Nahtlose Bereitstellung auf AMD-, Intel-, NVIDIA- und Qualcomm-Silizium
- **Intelligenz direkt auf dem Gerät**: Datenschutzfreundliche KI, die vollständig auf lokaler Hardware ausgeführt wird
- **Optimierte Leistung**: Modelle, die für Windows-Hardwarekonfigurationen voroptimiert sind
- **Unternehmenstauglich**: Sicherheits- und Compliance-Funktionen in Produktionsqualität

### Windows ML 
Windows Machine Learning (ML) ermöglicht es C#, C++- und Python-Entwicklern, ONNX-KI-Modelle lokal auf Windows-PCs mithilfe der ONNX Runtime auszuführen, wobei die Verwaltung der Ausführungsanbieter für unterschiedliche Hardware automatisch erfolgt (CPUs, GPUs, NPUs). [ONNX Runtime](https://onnxruntime.ai/docs/) kann mit Modellen aus PyTorch, Tensorflow/Keras, TFLite, scikit-learn und anderen Frameworks verwendet werden.


![WindowsML Ein Diagramm, das zeigt, wie ein ONNX-Modell Windows ML durchläuft und anschließend NPUs, GPUs und CPUs erreicht.](https://learn.microsoft.com/en-us/windows/ai/images/winml-diagram.png)

Windows ML stellt eine gemeinsam genutzte, systemweite Kopie der ONNX Runtime für Windows bereit und ermöglicht außerdem das dynamische Herunterladen von Ausführungsanbietern (EPs).

### Warum Windows für Edge-KI?

**Universelle Hardwareunterstützung**
Windows ML optimiert Hardware automatisch im gesamten Windows-Ökosystem. So wird sichergestellt, dass Ihre KI-Anwendungen unabhängig von der zugrunde liegenden Siliziumarchitektur optimal funktionieren.

**Integrierte KI-Runtime**
Die integrierte Windows ML-Inferenz-Engine macht komplexe Einrichtungsschritte überflüssig. Entwickler können sich dadurch auf die Anwendungslogik statt auf Infrastrukturfragen konzentrieren.

**Optimierung für Copilot+ PCs**
Speziell entwickelte APIs für Windows-Geräte der nächsten Generation mit dedizierten neuronalen Verarbeitungseinheiten (NPUs) und außergewöhnlicher Leistung pro Watt.

**Entwicklerökosystem**
Umfangreiche Tools wie die Visual Studio-Integration, umfassende Dokumentation und Beispielanwendungen beschleunigen die Entwicklungszyklen.

## Lernziele

Nach Abschluss dieses Leitfadens zur Entwicklung von Edge-KI für Windows beherrschen Sie die grundlegenden Fähigkeiten zum Erstellen produktionsreifer KI-Anwendungen auf der Windows-Plattform.

### Zentrale technische Kompetenzen

**Windows AI Foundry souverän nutzen**
- Die Architektur und Komponenten der Windows AI Foundry-Plattform verstehen
- Den gesamten Lebenszyklus der KI-Entwicklung im Windows-Ökosystem durchlaufen
- Bewährte Sicherheitsverfahren für KI-Anwendungen auf dem Gerät umsetzen
- Anwendungen für verschiedene Windows-Hardwarekonfigurationen optimieren

**Kompetenz bei der API-Integration**
- Windows-KI-APIs für Text-, Bildverarbeitungs- und multimodale Anwendungen beherrschen
- Das Phi Silica-Sprachmodell für Textgenerierung und Schlussfolgerungen integrieren
- Computer-Vision-Funktionen mithilfe integrierter Bildverarbeitungs-APIs bereitstellen
- Vortrainierte Modelle mithilfe von LoRA (Low-Rank Adaptation) Techniken anpassen

**Foundry Local implementieren**
- Open-Source-Sprachmodelle mithilfe der Foundry Local-CLI durchsuchen, bewerten und bereitstellen
- Modelloptimierung und Quantisierung für die lokale Bereitstellung verstehen
- Offline-KI-Funktionen implementieren, die ohne Internetverbindung funktionieren
- Modelllebenszyklen und Updates in Produktionsumgebungen verwalten

**Windows ML-Bereitstellung**
- Benutzerdefinierte ONNX-Modelle mithilfe von Windows ML in Windows-Anwendungen integrieren
- Automatische Hardwarebeschleunigung über CPU-, GPU- und NPU-Architekturen hinweg nutzen
- Echtzeit-Inferenz mit optimaler Ressourcennutzung implementieren
- Skalierbare KI-Anwendungen für verschiedene Kategorien von Windows-Geräten entwerfen

### Fähigkeiten zur Anwendungsentwicklung

**Plattformübergreifende Windows-Entwicklung**
- KI-gestützte Anwendungen mit .NET MAUI für die universelle Bereitstellung unter Windows erstellen
- KI-Funktionen in Win32-, UWP- und Progressive-Web-Anwendungen integrieren
- Responsive Benutzeroberflächen entwerfen, die sich an KI-Verarbeitungszustände anpassen
- Asynchrone KI-Vorgänge mit geeigneten UX-Mustern handhaben

**Leistungsoptimierung**
- Die KI-Inferenzleistung auf verschiedenen Hardwarekonfigurationen profilieren und optimieren
- Effiziente Speicherverwaltung für große Sprachmodelle implementieren
- Anwendungen entwerfen, die sich an die verfügbaren Hardwarefunktionen anpassen und bei Bedarf eingeschränkt weiterarbeiten
- Caching-Strategien für häufig verwendete KI-Vorgänge anwenden

**Produktionsreife**
- Umfassende Fehlerbehandlung und Fallback-Mechanismen implementieren
- Telemetrie und Überwachung der Leistung von KI-Anwendungen entwerfen
- Bewährte Sicherheitsverfahren für die lokale Speicherung und Ausführung von KI-Modellen anwenden
- Bereitstellungsstrategien für Unternehmens- und Verbraucher-Apps planen

### Geschäftliches und strategisches Verständnis

**Architektur von KI-Anwendungen**
- Hybride Architekturen entwerfen, die lokale und cloudbasierte KI-Verarbeitung optimal kombinieren
- Kompromisse zwischen Modellgröße, Genauigkeit und Inferenzgeschwindigkeit bewerten
- Datenflussarchitekturen planen, die den Datenschutz wahren und zugleich intelligente Funktionen ermöglichen
- Kosteneffiziente KI-Lösungen implementieren, die mit den Anforderungen der Benutzer skalieren

**Marktpositionierung**
- Wettbewerbsvorteile nativer Windows-KI-Anwendungen verstehen
- Anwendungsfälle identifizieren, bei denen geräteinterne KI ein besseres Benutzererlebnis bietet
- Markteinführungsstrategien für KI-gestützte Windows-Anwendungen entwickeln
- Anwendungen so positionieren, dass sie die Vorteile des Windows-Ökosystems nutzen

## KI-Beispiele für das Windows App SDK

Das Windows App SDK bietet umfassende Beispiele für die KI-Integration in mehreren Frameworks und Bereitstellungsszenarien. Diese Beispiele sind wichtige Referenzen, um Entwicklungsmuster für Windows-KI zu verstehen.

### Windows AI Foundry-Beispiele

| Beispiel | Framework | Schwerpunkt | Wichtige Funktionen |
|--------|-----------|------------|-------------|
| [cs-winui](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsAIFoundry/cs-winui) | C# WinUI 3 | Integration der Windows-KI-APIs | Vollständige WinUI-App mit Windows-KI-APIs, ARM64-Optimierung und paketierter Bereitstellung |

**Wichtige Technologien:**
- Windows-KI-APIs
- WinUI 3-Framework
- ARM64-Plattformoptimierung
- Kompatibilität mit Copilot+ PCs
- Bereitstellung paketierter Apps

**Voraussetzungen:**
- Windows 11; Copilot+ PC empfohlen
- Visual Studio 2022
- ARM64-Buildkonfiguration
- Windows App SDK 1.8.1+

### Windows ML-Beispiele

#### C++-Beispiele

| Beispiel | Typ | Schwerpunkt | Wichtige Funktionen |
|--------|------|------------|-------------|
| [CppConsoleDesktop](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Konsolen-App | Windows ML-Grundlagen | Ermittlung von EPs, Befehlszeilenoptionen, Modellkompilierung |
| [CppConsoleDesktop.FrameworkDependent](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Konsolen-App | Frameworkbereitstellung | Gemeinsam genutzte Runtime, geringerer Bereitstellungsumfang |
| [CppConsoleDesktop.SelfContained](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Konsolen-App | Eigenständige Bereitstellung | Eigenständige Bereitstellung ohne Runtime-Abhängigkeiten |
| [CppConsoleDll](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | DLL | Bibliotheksverwendung | WindowsML in einer gemeinsam genutzten Bibliothek, Speicherverwaltung |
| [CppResnetBuildDemo](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Demo | ResNet-Tutorial | Modellkonvertierung, EP-Kompilierung, Build 2025-Tutorial |

#### C# Beispiele

**Konsolenanwendungen**

| Beispiel | Typ | Schwerpunkt | Wichtige Funktionen |
|--------|------|------------|-------------|
| [CSharpConsoleDesktop](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs) | Konsolen-App | C-Grundlagen# Integration | Verwendung gemeinsam genutzter Hilfsfunktionen, Befehlszeilenschnittstelle |
| [ResnetBuildDemoCS](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs) | Demo | ResNet-Tutorial | Modellkonvertierung, EP-Kompilierung, Build 2025-Tutorial |

**GUI-Anwendungen**

| Beispiel | Framework | Schwerpunkt | Wichtige Funktionen |
|--------|-----------|------------|-------------|
| [cs-wpf](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-wpf) | WPF | Desktop-GUI | Bildklassifizierung mit WPF-Oberfläche |
| [cs-winforms](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-winforms) | Windows Forms | Klassische GUI | Bildklassifizierung mit Windows Forms |
| [cs-winui](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-winui) | WinUI 3 | Moderne GUI | Bildklassifizierung mit WinUI 3-Oberfläche |

#### Python-Beispiele

| Beispiel | Sprache | Schwerpunkt | Wichtige Funktionen |
|--------|----------|------------|-------------|
| [SqueezeNetPython](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/python) | Python | Bildklassifizierung | WinML-Python-Bindings, stapelweise Bildverarbeitung |

### Voraussetzungen für Beispiele

**Systemanforderungen:**
- Windows 11-PC mit Version 24H2 (Build 26100) oder höher
- Visual Studio 2022 mit C++- und .NET-Workloads
- Windows App SDK 1.8.1 oder höher
- Python 3.10–3.13 für Python-Beispiele auf x64- und ARM64-Geräten

**Spezifisch für Windows AI Foundry:**
- Copilot+ PC für optimale Leistung empfohlen
- ARM64-Buildkonfiguration für Windows AI-Beispiele
- Paketidentität erforderlich (Nicht paketierte Apps werden nicht mehr unterstützt)

### Allgemeiner Beispielablauf

Die meisten Windows ML-Beispiele folgen diesem Standardmuster:

1. **Umgebung initialisieren** - ONNX Runtime-Umgebung erstellen
2. **Ausführungsanbieter registrieren** - Verfügbare Hardwarebeschleuniger ermitteln und registrieren (CPU, GPU, NPU)
3. **Modell laden** - ONNX-Modell laden und optional für die Zielhardware kompilieren
4. **Eingabe vorverarbeiten** - Bilder/Daten in das Eingabeformat des Modells konvertieren
5. **Inferenz ausführen** - Modell ausführen und Vorhersagen abrufen
6. **Ergebnisse verarbeiten** - Softmax anwenden und die besten Vorhersagen anzeigen

### Verwendete Modelldateien

| Modell | Zweck | Enthalten | Hinweise |
|-------|---------|----------|-------|
| SqueezeNet | Leichtgewichtige Bildklassifizierung | ✅ Enthalten | Vortrainiert und sofort einsatzbereit |
| ResNet-50 | Hochpräzise Bildklassifizierung | ❌ Konvertierung erforderlich | Verwenden Sie [AI Toolkit](https://code.visualstudio.com/docs/intelligentapps/modelconversion) zur Konvertierung |

### Hardwareunterstützung

Alle Beispiele erkennen und nutzen automatisch die verfügbare Hardware:
- **CPU** - Universelle Unterstützung auf allen Windows-Geräten
- **GPU** - Automatische Erkennung und Optimierung für verfügbare Grafikhardware
- **NPU** - Nutzt neuronale Verarbeitungseinheiten auf unterstützten Geräten (Copilot+ PCs)

## Komponenten der Windows AI Foundry-Plattform

### 1. Windows-KI-APIs

Windows-KI-APIs bieten sofort einsatzbereite KI-Funktionen, die von geräteinternen Modellen unterstützt werden und für Effizienz und Leistung auf Copilot+ PC-Geräten optimiert sind. Die Einrichtung ist minimal.

#### Zentrale API-Kategorien

**Phi Silica-Sprachmodell**
- Kleines, aber leistungsstarkes Sprachmodell für Textgenerierung und Schlussfolgerungen
- Für Echtzeit-Inferenz bei minimalem Stromverbrauch optimiert
- Unterstützung benutzerdefinierter Feinabstimmung mithilfe von LoRA-Techniken
- Integration mit der semantischen Suche und dem Wissensabruf von Windows

**Computer-Vision-APIs**
- **Texterkennung (OCR)**: Text mit hoher Genauigkeit aus Bildern extrahieren
- **Bild-Superauflösung**: Bilder mithilfe lokaler KI-Modelle hochskalieren
- **Bildsegmentierung**: Bestimmte Objekte in Bildern erkennen und isolieren
- **Bildbeschreibung**: Detaillierte Textbeschreibungen für visuelle Inhalte erstellen
- **Objekte entfernen**: Unerwünschte Objekte mithilfe KI-gestützter Inpainting-Techniken aus Bildern entfernen

**Multimodale Funktionen**
- **Integration von Bild- und Sprachverarbeitung**: Text- und Bildverständnis kombinieren
- **Semantische Suche**: Abfragen von Multimedia-Inhalten in natürlicher Sprache ermöglichen
- **Wissensabruf**: Intelligente Sucherlebnisse mit lokalen Daten erstellen

### 2. Foundry Local

Foundry Local ermöglicht Entwicklern den schnellen Zugriff auf sofort einsatzbereite Open-Source-Sprachmodelle auf Windows-Silizium. Modelle können durchsucht, getestet, verwendet und in lokalen Anwendungen bereitgestellt werden.

#### Foundry Local-Beispielanwendungen

Das [Foundry Local-Repository](https://github.com/microsoft/Foundry-Local/tree/main/samples) bietet umfassende Beispiele für mehrere Programmiersprachen und Frameworks und veranschaulicht verschiedene Integrationsmuster und Anwendungsfälle.

| Beispiel | Sprache/Framework | Schwerpunkt | Wichtige Funktionen |
|--------|-------------------|------------|-------------|
| [dotNET/rag](https://github.com/microsoft/Foundry-Local/tree/main/samples/dotNET/rag) | C# / .NET | RAG-Implementierung | Semantic Kernel-Integration, Qdrant-Vektorspeicher, JINA-Embeddings, Dokumentaufnahme, Streaming-Chat |
| [electron/foundry-chat](https://github.com/microsoft/Foundry-Local/tree/main/samples/electron/foundry-chat) | JavaScript / Electron | Desktop-Chat-App | Plattformübergreifender Chat, lokale und/cloudbasierte Modellumschaltung, OpenAI SDK-Integration, Echtzeit-Streaming |
| [js/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/js/hello-foundry-local) | JavaScript / Node.js | Grundlegende Integration | Einfache SDK-Verwendung, Modellinitialisierung, grundlegende Chatfunktionalität |
| [python/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/python/hello-foundry-local) | Python | Grundlegende Integration | Verwendung des Python SDK, gestreamte Antworten, OpenAI-kompatible API |
| [rust/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/rust/hello-foundry-local) | Rust | Systemintegration | SDK-Nutzung auf niedriger Ebene, asynchrone Vorgänge, reqwest-HTTP-Client |

#### Beispielkategorien nach Anwendungsfall

**RAG (Retrieval-Augmented Generation)**
- **dotNET/rag**: Vollständige RAG-Implementierung mit Semantic Kernel, der Qdrant-Vektordatenbank und JINA-Embeddings
- **Architektur**: Dokumentaufnahme → Textsegmentierung → Vektor-Embeddings → Ähnlichkeitssuche → kontextbezogene Antworten
- **Technologien**: Microsoft.SemanticKernel, Qdrant.Client, BERT-ONNX-Embeddings, Streaming-Chatvervollständigung

**Desktopanwendungen**
- **electron/foundry-chat**: Produktionsreife Chat-Anwendung mit lokaler und/cloudbasierter Modellumschaltung
- **Funktionen**: Modellauswahl, gestreamte Antworten, Fehlerbehandlung, plattformübergreifende Bereitstellung
- **Architektur**: Electron-Hauptprozess, IPC-Kommunikation, sichere Preload-Skripte

**Beispiele zur SDK-Integration**
- **JavaScript (Node.js)**: Grundlegende Modellinteraktion und gestreamte Antworten
- **Python**: Verwendung einer OpenAI-kompatiblen API mit asynchronem Streaming
- **Rust**: Integration auf niedriger Ebene mit reqwest und tokio für asynchrone Vorgänge

#### Voraussetzungen für Foundry Local-Beispiele

**Systemanforderungen:**
- Windows 11 mit installiertem Foundry Local
- Node.js v16+ für JavaScript/Beispiele
- .NET 8.0+ für C# Beispiele
- Python 3.10+ für Python-Beispiele
- Rust 1.70+ für Rust-Beispiele

**Installation:**
```powershell
# Install Foundry Local
winget install Microsoft.FoundryLocal

# Verify installation
foundry --version
foundry model list
```

#### Einrichtung der einzelnen Beispiele

**dotNET-RAG-Beispiel:**
```powershell
# Install required packages via NuGet
# Microsoft.SemanticKernel.Connectors.Onnx
# Microsoft.SemanticKernel.Connectors.Qdrant
# Qdrant.Client

# Start Qdrant vector database
docker run -p 6333:6333 qdrant/qdrant

# Run Jupyter notebook
jupyter notebook rag_foundrylocal_demo.ipynb
```

**Electron-Chat-Beispiel:**
```powershell
# Set environment variables for cloud fallback
$env:YOUR_API_KEY="your-cloud-api-key"
$env:YOUR_ENDPOINT="your-cloud-endpoint"
$env:YOUR_MODEL_NAME="your-cloud-model"

# Install dependencies and run
npm install
npm start
```

**JavaScript/Python/Rust-Beispiele:**
```powershell
# Download model (confirmed Windows v2.5.0 small-chat alias)
foundry run qwen3-0.6b

# Run respective sample
node src/app.js          # JavaScript
python src/app.py        # Python
cargo run               # Rust
```

#### Hauptfunktionen

**Modellkatalog**
- Umfassende Sammlung voroptimierter Open-Source-Modelle
- Für CPUs, GPUs und NPUs optimierte Modelle zur sofortigen Bereitstellung
- Unterstützung beliebter Modellfamilien, darunter Llama, Mistral, Phi und spezialisierte Domänenmodelle

**CLI-Integration**
- Befehlszeilenschnittstelle für die Modellverwaltung und -bereitstellung
- Automatisierte Optimierungs- und Quantisierungsabläufe
- Integration in beliebte Entwicklungsumgebungen und CI/CD-Pipelines

**Lokale Bereitstellung**
- Vollständiger Offlinebetrieb ohne Cloud-Abhängigkeiten
- Unterstützung benutzerdefinierter Modellformate und Konfigurationen
- Effizientes Bereitstellen von Modellen mit automatischer Hardwareoptimierung

### 3. Windows ML

Windows ML dient als zentrale KI-Plattform und integrierte Inferenzlaufzeitumgebung unter Windows. Entwickler können damit benutzerdefinierte Modelle effizient im vielfältigen Windows-Hardwareökosystem bereitstellen.

#### Vorteile der Architektur

**Universelle Hardwareunterstützung**
- Automatische Optimierung für Chips von AMD, Intel, NVIDIA und Qualcomm
- Unterstützung der Ausführung auf CPU, GPU und NPU mit nahtlosem Wechsel
- Hardwareabstraktion, die plattformspezifischen Optimierungsaufwand überflüssig macht

**Flexibilität bei Modellen**
- Unterstützung des ONNX-Modellformats mit automatischer Konvertierung aus beliebten Frameworks
- Bereitstellung benutzerdefinierter Modelle mit Leistung auf Produktionsniveau
- Integration in bestehende Windows-Anwendungsarchitekturen

**Integration in Unternehmen**
- Kompatibilität mit Windows-Sicherheits- und Compliance-Frameworks
- Unterstützung von Tools für die Bereitstellung und Verwaltung in Unternehmen
- Integration in Systeme zur Verwaltung und Überwachung von Windows-Geräten

## Entwicklungsablauf

### Phase 1: Umgebung einrichten und Tools konfigurieren

**Vorbereitung der Entwicklungsumgebung**
1. Visual Studio 2022 mit den Workloads für C++ und .NET installieren
2. Windows App SDK 1.8.1 oder höher installieren
3. Windows AI Foundry-CLI-Tools konfigurieren
4. Die AI Toolkit-Erweiterung für Visual Studio Code einrichten
5. Tools für Leistungsprofiling und -überwachung bereitstellen
6. Eine ARM64-Buildkonfiguration für die Copilot+ PC-Optimierung sicherstellen

**Beispielrepository einrichten**
1. Das Repository klonen: [Repository mit Windows App SDK-Beispielen](https://github.com/microsoft/WindowsAppSDK-Samples)
2. Zu `Samples/WindowsAIFoundry/cs-winui` navigieren, um Beispiele für Windows AI APIs anzuzeigen
3. Zu `Samples/WindowsML` navigieren, um umfassende Beispiele für Windows ML anzuzeigen
4. Die [Buildanforderungen](https://learn.microsoft.com/windows/apps/windows-app-sdk/system-requirements) für die Zielplattformen überprüfen

**AI Dev Gallery erkunden**
- Beispielanwendungen und Referenzimplementierungen erkunden
- Windows AI APIs anhand interaktiver Demonstrationen testen
- Quellcode auf bewährte Verfahren und Muster überprüfen
- Relevante Beispiele für den konkreten Anwendungsfall ermitteln

### Phase 2: Modellauswahl und Integration

**Anforderungsanalyse**
- Funktionale Anforderungen an KI-Funktionen definieren
- Leistungsvorgaben und Optimierungsziele festlegen
- Datenschutz- und Sicherheitsanforderungen bewerten
- Bereitstellungsarchitektur und Skalierungsstrategien planen

**Modellbewertung**
- Mit Foundry Local Open-Source-Modelle für den jeweiligen Anwendungsfall testen
- Windows AI APIs anhand der Anforderungen an benutzerdefinierte Modelle vergleichen
- Kompromisse zwischen Modellgröße, Genauigkeit und Inferenzgeschwindigkeit bewerten
- Integrationsansätze mit ausgewählten Modellen prototypisch umsetzen

### Phase 3: Anwendungsentwicklung

**Kernintegration**
- Windows AI APIs mit geeigneter Fehlerbehandlung integrieren
- Benutzeroberflächen entwerfen, die KI-Verarbeitungsabläufe berücksichtigen
- Caching- und Optimierungsstrategien für die Modellinferenz implementieren
- Telemetrie und Überwachung der Leistung von KI-Vorgängen hinzufügen

**Testen und Validieren**
- Anwendungen auf unterschiedlichen Windows-Hardwarekonfigurationen testen
- Leistungskennzahlen unter verschiedenen Lastbedingungen überprüfen
- Automatisierte Tests zur Sicherstellung zuverlässiger KI-Funktionen implementieren
- Benutzerfreundlichkeit der KI-gestützten Funktionen testen

### Phase 4: Optimierung und Bereitstellung

**Leistungsoptimierung**
- Anwendungsleistung auf den verschiedenen Zielhardwarekonfigurationen profilieren
- Speichernutzung und Strategien zum Laden von Modellen optimieren
- Adaptives Verhalten basierend auf den verfügbaren Hardwarefunktionen implementieren
- Benutzererlebnis für unterschiedliche Leistungsszenarien optimieren

**Produktionsbereitstellung**
- Anwendungen mit den erforderlichen KI-Modellabhängigkeiten paketieren
- Aktualisierungsmechanismen für Modelle und Anwendungslogik implementieren
- Überwachung und Analyse für Produktionsumgebungen konfigurieren
- Einführungsstrategien für Unternehmens- und Verbraucherbereitstellungen planen

## Praktische Implementierungsbeispiele

### Beispiel 1: Anwendung zur intelligenten Dokumentverarbeitung

Eine Windows-Anwendung erstellen, die Dokumente mithilfe verschiedener KI-Funktionen verarbeitet:

**Verwendete Technologien:**
- Phi Silica zum Zusammenfassen von Dokumenten und Beantworten von Fragen
- OCR-APIs zum Extrahieren von Text aus gescannten Dokumenten
- Bildbeschreibungs-APIs zur Analyse von Diagrammen und Schaubildern
- Benutzerdefinierte ONNX-Modelle zur Dokumentklassifizierung

**Implementierungsansatz:**
- Eine modulare Architektur mit austauschbaren KI-Komponenten entwerfen
- Asynchrone Verarbeitung großer Dokumentstapel implementieren
- Fortschrittsanzeigen und Abbruchmöglichkeiten für lang laufende Vorgänge hinzufügen
- Offlinefunktionen für die Verarbeitung vertraulicher Dokumente einbeziehen

### Beispiel 2: System zur Verwaltung von Einzelhandelsinventar

Ein KI-gestütztes Inventarsystem für Einzelhandelsanwendungen erstellen:

**Verwendete Technologien:**
- Bildsegmentierung zur Produkterkennung
- Benutzerdefinierte Bildverarbeitungsmodelle zur Klassifizierung von Marken und Kategorien
- Bereitstellung spezialisierter Sprachmodelle für den Einzelhandel mit Foundry Local
- Integration in bestehende POS- und Inventarsysteme

**Implementierungsansatz:**
- Kameraintegration zum Scannen von Produkten in Echtzeit entwickeln
- Barcode- und visuelle Produkterkennung implementieren
- Abfragen zum Inventar in natürlicher Sprache mithilfe lokaler Sprachmodelle hinzufügen
- Eine skalierbare Architektur für die Bereitstellung in mehreren Filialen entwerfen

### Beispiel 3: Assistent für die Dokumentation im Gesundheitswesen

Ein datenschutzfreundliches Tool zur Dokumentation im Gesundheitswesen entwickeln:

**Verwendete Technologien:**
- Phi Silica zum Erstellen medizinischer Notizen und zur Unterstützung klinischer Entscheidungen
- OCR zum Digitalisieren handschriftlicher Patientenakten
- Benutzerdefinierte medizinische Sprachmodelle, bereitgestellt über Windows ML
- Lokaler Vektorspeicher zum Abrufen medizinischen Wissens

**Implementierungsansatz:**
- Vollständigen Offlinebetrieb zum Schutz der Patientendaten sicherstellen
- Validierung und Vorschläge für medizinische Terminologie implementieren
- Auditprotokollierung zur Einhaltung gesetzlicher Vorschriften hinzufügen
- Integration in bestehende Systeme für elektronische Gesundheitsakten entwerfen

## Strategien zur Leistungsoptimierung

### Hardwarebewusste Entwicklung

**NPU-Optimierung**
- Anwendungen so entwerfen, dass sie die NPU-Funktionen von Copilot+ PCs nutzen
- Reibungsloses Ausweichen auf die GPU/oder die CPU auf Geräten ohne NPU implementieren
- Modellformate für die NPU-spezifische Beschleunigung optimieren
- NPU-Auslastung und thermische Eigenschaften überwachen

**Speicherverwaltung**
- Effiziente Strategien zum Laden und Zwischenspeichern von Modellen implementieren
- Speicherabbildung für große Modelle verwenden, um die Startzeit zu verkürzen
- Speichersparende Anwendungen für Geräte mit begrenzten Ressourcen entwerfen
- Modellquantisierung zur Speicheroptimierung implementieren

**Energieeffizienz**
- KI-Vorgänge für möglichst geringen Stromverbrauch optimieren
- Adaptive Verarbeitung basierend auf dem Akkustatus implementieren
- Effiziente Hintergrundverarbeitung für kontinuierliche KI-Vorgänge entwerfen
- Tools zur Leistungsmessung verwenden, um den Energieverbrauch zu optimieren

### Überlegungen zur Skalierbarkeit

**Multithreading**
- Threadsichere KI-Vorgänge für die gleichzeitige Verarbeitung entwerfen
- Die Arbeitsverteilung auf verfügbare Kerne effizient implementieren
- Async-/await-Muster für nicht blockierende KI-Vorgänge verwenden
- Optimierung des Threadpools für unterschiedliche Hardwarekonfigurationen planen

**Caching-Strategien**
- Intelligentes Caching für häufig verwendete KI-Vorgänge implementieren
- Strategien zur Cache-Invalidierung bei Modellaktualisierungen entwerfen
- Persistentes Caching für aufwendige Vorverarbeitungsvorgänge verwenden
- Verteiltes Caching für Szenarien mit mehreren Benutzern implementieren

## Bewährte Sicherheits- und Datenschutzverfahren

### Datenschutz

**Lokale Verarbeitung**
- Sicherstellen, dass vertrauliche Daten das lokale Gerät niemals verlassen
- Sichere Speicherung für KI-Modelle und temporäre Daten implementieren
- Windows-Sicherheitsfunktionen zur Anwendungsisolierung verwenden
- Gespeicherte Modelle und Zwischenergebnisse der Verarbeitung verschlüsseln

**Modellsicherheit**
- Modellintegrität vor dem Laden und Ausführen überprüfen
- Sichere Mechanismen zur Modellaktualisierung implementieren
- Signierte Modelle verwenden, um Manipulationen zu verhindern
- Zugriffskontrollen für Modelldateien und Konfigurationen anwenden

### Compliance-Aspekte

**Einhaltung gesetzlicher Vorschriften**
- Anwendungen so entwerfen, dass sie die Anforderungen der DSGVO, HIPAA und weiterer Vorschriften erfüllen
- Auditprotokollierung für KI-Entscheidungsprozesse implementieren
- Transparenzfunktionen für KI-generierte Ergebnisse bereitstellen
- Benutzern Kontrolle über die KI-Datenverarbeitung ermöglichen

**Unternehmenssicherheit**
- Integration in die Windows-Sicherheitsrichtlinien für Unternehmen
- Verwaltete Bereitstellung über Unternehmensverwaltungstools unterstützen
- Rollenbasierte Zugriffskontrollen für KI-Funktionen implementieren
- Administratoren Steuerelemente für KI-Funktionen bereitstellen

## Fehlerbehebung und Debugging

### Häufige Herausforderungen bei der Entwicklung

**Probleme mit der Buildkonfiguration**
- ARM64-Plattformkonfiguration für Windows AI API-Beispiele sicherstellen
- Kompatibilität der Windows App SDK-Version überprüfen (1.8.1 oder höher erforderlich)
- Überprüfen, ob die Paketidentität korrekt konfiguriert ist (für Windows AI APIs erforderlich)
- Sicherstellen, dass die Buildtools die Zielversion des Frameworks unterstützen

**Probleme beim Laden von Modellen**
- Kompatibilität des ONNX-Modells mit Windows ML überprüfen
- Integrität der Modelldatei und Formatvoraussetzungen überprüfen
- Hardwareanforderungen bestimmter Modelle überprüfen
- Probleme bei der Speicherzuweisung während des Modellladens beheben
- Registrierung des Ausführungsanbieters für die Hardwarebeschleunigung sicherstellen

**Aspekte des Bereitstellungsmodus**
- **Eigenständiger Modus**: Vollständig unterstützt, jedoch mit größerem Bereitstellungsumfang
- **Frameworkabhängiger Modus**: Kompakter, erfordert jedoch eine gemeinsam genutzte Laufzeitumgebung
- **Nicht paketierte Anwendungen**: Für Windows AI APIs nicht mehr unterstützt
- Verwenden Sie `dotnet run -p:Platform=ARM64 -p:SelfContained=true` für eine eigenständige ARM64-Bereitstellung

**Leistungsprobleme**
- Anwendungsleistung auf verschiedenen Hardwarekonfigurationen profilieren
- Engpässe in KI-Verarbeitungspipelines ermitteln
- Vor- und Nachverarbeitung von Daten optimieren
- Leistungsüberwachung und Warnmeldungen implementieren

**Integrationsprobleme**
- Probleme bei der API-Integration mithilfe geeigneter Fehlerbehandlung beheben
- Eingabedatenformate und Anforderungen an die Vorverarbeitung überprüfen
- Randfälle und Fehlerbedingungen gründlich testen
- Umfassende Protokollierung zur Behebung von Problemen in der Produktionsumgebung implementieren

### Tools und Techniken zur Fehlerbehebung

**Visual Studio-Integration**
- Den AI Toolkit-Debugger zur Analyse der Modellausführung verwenden
- Leistungsprofiling für KI-Vorgänge implementieren
- Asynchrone KI-Vorgänge mit geeigneter Ausnahmebehandlung debuggen
- Tools zur Speicherprofilierung zur Optimierung verwenden

**Windows AI Foundry-Tools**
- Foundry Local CLI zum Testen und Validieren von Modellen nutzen
- Tools zum Testen von Windows AI APIs zur Überprüfung der Integration verwenden
- Benutzerdefinierte Protokollierung zur Überwachung von KI-Vorgängen implementieren
- Automatisierte Tests zur Sicherstellung zuverlässiger KI-Funktionen erstellen

## Anwendungen zukunftssicher gestalten

### Neue Technologien

**Hardware der nächsten Generation**
- Anwendungen so entwerfen, dass sie künftige NPU-Funktionen nutzen
- Größere und komplexere Modelle einplanen
- Adaptive Architekturen für sich weiterentwickelnde Hardware implementieren
- Quantenfähige Algorithmen zur Sicherstellung künftiger Kompatibilität berücksichtigen

**Erweiterte KI-Funktionen**
- Auf die Integration multimodaler KI für weitere Datentypen vorbereiten
- Echtzeit-Zusammenarbeit von KI-Systemen auf mehreren Geräten einplanen
- Architektur für föderiertes Lernen entwerfen
- Hybride Architekturen für Edge- und Cloud-Intelligenz berücksichtigen

### Kontinuierliches Lernen und Anpassen

**Modellaktualisierungen**
- Nahtlose Mechanismen zur Modellaktualisierung implementieren
- Anwendungen so entwerfen, dass sie sich an verbesserte Modellfunktionen anpassen
- Abwärtskompatibilität mit vorhandenen Modellen einplanen
- A-/B-Tests zur Bewertung der Modellleistung implementieren

**Weiterentwicklung von Funktionen**
- Modulare Architekturen entwerfen, die neue KI-Funktionen aufnehmen können
- Integration neuer Windows AI APIs einplanen
- Funktionsflags für die schrittweise Einführung neuer Funktionen implementieren
- Benutzeroberflächen entwerfen, die sich an erweiterte KI-Funktionen anpassen

## Fazit

Die Entwicklung von Edge-KI für Windows vereint leistungsstarke KI-Funktionen mit der robusten, sicheren und skalierbaren Windows-Plattform. Wer das Windows AI Foundry-Ökosystem beherrscht, kann intelligente Anwendungen entwickeln, die ein hervorragendes Benutzererlebnis bieten und gleichzeitig höchste Datenschutz-, Sicherheits- und Leistungsstandards erfüllen.

Die Kombination aus Windows AI APIs, Foundry Local und Windows ML bietet eine unvergleichliche Grundlage für die Entwicklung der nächsten Generation intelligenter Windows-Anwendungen. Während sich die KI weiterentwickelt, stellt die Windows-Plattform sicher, dass Ihre Anwendungen mit neuen Technologien Schritt halten und zugleich im vielfältigen Windows-Hardwareökosystem kompatibel und leistungsfähig bleiben.

Ganz gleich, ob Sie Verbraucher- oder Unternehmensanwendungen oder spezialisierte Branchenlösungen entwickeln: Die Entwicklung von Edge-KI für Windows ermöglicht intelligente, reaktionsschnelle und tief integrierte Erlebnisse, die das volle Potenzial moderner Windows-Geräte ausschöpfen.

## Zusätzliche Ressourcen

### Dokumentation und Lernmaterialien
- [Dokumentation zu Windows AI Foundry](https://learn.microsoft.com/windows/ai/)
- [Referenz zu Windows AI APIs](https://learn.microsoft.com/windows/ai/apis/)
- [Erste Schritte bei der Entwicklung einer App mit Windows AI APIs](https://learn.microsoft.com/windows/ai/apis/model-setup)
- [Erste Schritte mit Foundry Local](https://learn.microsoft.com/windows/ai/foundry-local/get-started/)
- [Übersicht über Windows ML](https://learn.microsoft.com/windows/ai/new-windows-ml/overview/)
- [Systemanforderungen für das Windows App SDK](https://docs.microsoft.com/windows/apps/windows-app-sdk/system-requirements)
- [Entwicklungsumgebung für das Windows App SDK einrichten](https://docs.microsoft.com/windows/apps/windows-app-sdk/set-up-your-development-environment)
- 

### Beispielrepositorys und Code
- [Windows App SDK-Beispiele – Windows AI Foundry](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsAIFoundry)
- [Windows App SDK-Beispiele – Windows ML](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML)
- [Beispiele für ONNX Runtime-Inferenz](https://github.com/microsoft/onnxruntime-inference-examples)
- [Repository mit Windows App SDK-Beispielen](https://github.com/microsoft/WindowsAppSDK-Samples)

### Entwicklungstools
- [AI Toolkit für Visual Studio Code](https://learn.microsoft.com/windows/ai/toolkit/)
- [AI Dev Gallery](https://learn.microsoft.com/windows/ai/ai-dev-gallery/)
- [Windows AI-Beispiele](https://learn.microsoft.com/windows/ai/samples/)
- [Tools zur Modellkonvertierung](https://code.visualstudio.com/docs/intelligentapps/modelconversion)

### Technischer Support
- [Dokumentation zu Windows ML](https://learn.microsoft.com/windows/ai/new-windows-ml/overview)
- [Dokumentation zu ONNX Runtime](https://onnxruntime.ai/docs/)
- [Dokumentation zum Windows App SDK](https://docs.microsoft.com/windows/apps/windows-app-sdk/)
- [Probleme melden – Windows App SDK-Beispiele](https://github.com/microsoft/WindowsAppSDK-Samples/issues)

### Community und Support
- [Windows Developer Community](https://developer.microsoft.com/en-us/windows/)
- [Windows AI Foundry-Blog](https://blogs.windows.com/windowsdeveloper/)
- [KI-Schulungen auf Microsoft Learn](https://learn.microsoft.com/training/browse/?products=windows&subjects=artificial-intelligence)

---

*Dieser Leitfaden wird mit dem sich rasch weiterentwickelnden Windows-KI-Ökosystem kontinuierlich aktualisiert. Regelmäßige Aktualisierungen gewährleisten, dass er mit den neuesten Plattformfunktionen und bewährten Entwicklungsverfahren Schritt hält.*

[08. Praxisleitfaden zu Microsoft Foundry Local – vollständiges Entwickler-Toolkit](../Module08/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->