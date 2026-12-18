# Änderungsprotokoll

Alle bemerkenswerten Änderungen an EdgeAI for Beginners werden hier dokumentiert. Dieses Projekt verwendet datumsbasierte Einträge und den Stil „Keep a Changelog“ (Hinzugefügt, Geändert, Behoben, Entfernt, Dokumentation, Verschoben).

## 2026-12-13

### Geändert
- Azure-Cloud-Beispiele vom datierten `2024-08-01-preview` Endpunkt zur allgemein verfügbaren Microsoft Foundry Models v1-API migriert `/openai/v1/`.
- Die Mindestversion des Python-OpenAI-SDKs in Kursanforderungen und Installationsbeispielen auf 3.68.0 aktualisiert.
- Dokumentiert, dass Foundry Local ein GA-Produkt ist, das aktuelle Python-SDK-Paket auf PyPI jedoch weiterhin Alpha und die CLI weiterhin Preview ist; im Kurs bleibt die neueste Python-Paketversion festgelegt, da keine GA-Version des Python-SDK bestätigt ist.
- Die Abhängigkeitsversionen des Workshops auf die neuesten Releases aktualisiert, die die Mindestversion Python 3.11 des Kurses unterstützen: datasets 5.2.0, NumPy 2.4.6, pandas 3.1.2, scikit-learn 1.9.1 und Rich 15.0.0. NumPy 2.5 und scikit-learn 1.10 erfordern Python 3.12.
- Den `requests` Pin für Module08 auf 2.34.2 aktualisiert.
- Das RAGAS-Beispiel und Notebook für Workshop Session 2 von den veralteten `ragas.metrics` Instanzen und `evaluate()` Aufruf auf `ragas.metrics.collections` mit `llm_factory`.
- Die LangChain- und Semantic-Kernel-Beispiele in Beispiel 10 von Module08 auf LangChain 1.x `create_agent` sowie Semantic Kernels `async_client` und Schlüsselwort `kernel.invoke` Argumente aktualisiert und die entsprechenden Mindestversionen der Anforderungen angehoben.

### Entfernt
- Den veralteten `asyncio` PyPI-Backport aus den Beispielen 09 und 10 von Module08 entfernt; `asyncio` ist in Python enthalten.
- Die ungenutzte `langchain-community` Abhängigkeit aus Beispiel 10 von Module08 entfernt.

## 2026-12-12

### Geändert
- Die Foundry-Local-CLI-Beispiele aktualisiert, sodass sie die aktuellen `foundry run`, `foundry server`sowie Modell-/Cache-Befehle verwenden.
- Klargestellt, dass Foundry Local einen dynamischen Port zuweist und Beispiele den von `foundry server status`.
- angezeigten Endpunkt verwenden sollten.
- Nicht belegte Angaben zur Kursdauer und zur Leistung von Phi Silica entfernt.

### Hinweise zu Gemma und Qwen aktualisiert, um verfügbare Modellgewichte von Lizenzbedingungen abzugrenzen und auf aktuelle Modellkarten zu verweisen.
- Behoben
- Den Importabgleich im Validierungsskript des Workshops und einen Python-Syntaxfehler korrigiert.
- Den Smoke-Runner des Workshops aktualisiert, sodass Beispiele als Module ausgeführt und aktuelle Foundry-Local-Statusbefehle verwendet werden. `foundry model info`, `download`Den Markdown-CLI-Linter so korrigiert, dass er unterstützte `unload` - und
- -Befehle zulässt; die englischen Beispiele wiederhergestellt und Regressionstests hinzugefügt.

## 2025-10-30

### Hinzugefügt – Umfassende Erweiterung der KI-Agenten in Module06
- **Integration des Microsoft Agent Framework** (`Module06/01.IntroduceAgent.md`):
  - Vollständiger Abschnitt zum Microsoft Agent Framework für die Entwicklung produktionsreifer Agenten
  - Detaillierte Integrationsmuster mit Foundry Local für Edge-Bereitstellungen
  - Beispiele zur Multi-Agenten-Orchestrierung mit spezialisierten SLM-Modellen
  - Muster für Unternehmensbereitstellungen mit Ressourcenverwaltung und Überwachung
  - Sicherheits- und Compliance-Funktionen für Edge-Agentensysteme
  - Praxisnahe Implementierungsbeispiele (Einzelhandel, Gesundheitswesen, Kundenservice)

- **Strategien zur Bereitstellung produktiver SLM-Agenten**:
  - **Foundry Local**: Vollständige Dokumentation einer Edge-KI-Laufzeitumgebung für Unternehmen mit Installation, Konfiguration und Mustern für den Produktiveinsatz
  - **Ollama**: Erweiterte, auf die Community ausgerichtete Bereitstellung mit umfassender Überwachung und Modellverwaltung
  - **VLLM**: Hochleistungs-Inferenz-Engine mit fortgeschrittenen Optimierungstechniken und Unternehmensfunktionen
  - Checklisten für Produktivbereitstellungen und Vergleichstabellen für alle drei Plattformen

- **Erweiterung Edge-optimierter SLM-Frameworks**:
  - **ONNX Runtime**: Neuer umfassender Abschnitt zur plattformübergreifenden Bereitstellung von SLM-Agenten
  - Universelle Bereitstellungsmuster für Windows, Linux, macOS, iOS und Android
  - Hardwarebeschleunigungsoptionen (CPU, GPU, NPU) mit automatischer Erkennung
  - Produktionsreife Funktionen und agentenspezifische Optimierungen
  - Vollständige Implementierungsbeispiele mit Integration des Microsoft Agent Framework

- **Referenzen und weiterführende Literatur**:
  - Umfassende Ressourcensammlung mit über 100 maßgeblichen Quellen
  - Zentrale Forschungsarbeiten zu KI-Agenten und Small Language Models
  - Offizielle Dokumentation aller wichtigen Frameworks und Tools
  - Branchenberichte, Marktanalysen und technische Benchmarks
  - Lernressourcen, Konferenzen und Community-Foren
  - Standards, Spezifikationen und Compliance-Frameworks

### Geändert – Modernisierung der Inhalte von Module06
- **Erweiterte Lernziele**: Kompetenzen im Microsoft Agent Framework und Fähigkeiten zur Edge-Bereitstellung hinzugefügt
- **Fokus auf Produktiveinsatz**: Von konzeptionellen Inhalten zu umsetzungsrelevanten Anleitungen mit Praxisbeispielen gewechselt
- **Codebeispiele**: Alle Beispiele auf moderne SDK-Muster und Best Practices aktualisiert
- **Architekturmuster**: Hierarchische Agentenarchitekturen und Edge-Cloud-Koordination hinzugefügt
- **Leistungsoptimierung**: Um Empfehlungen zur Ressourcenverwaltung und automatischen Skalierung erweitert

### Dokumentation – Strukturverbesserung von Module06
- **Umfassende Abdeckung des Agent Framework**: Von grundlegenden Konzepten bis zur Unternehmensbereitstellung
- **Strategien für die Produktivbereitstellung**: Vollständige Anleitungen zu Foundry Local, Ollama und VLLM
- **Plattformübergreifende Optimierung**: ONNX Runtime für universelle Bereitstellungen hinzugefügt
- **Ressourcenbibliothek**: Umfangreiche Referenzen für weiteres Lernen und die Implementierung

### Hinzugefügt – Model Context Protocol in Module06 (MCP) Aktualisierung der Dokumentation
- **Modernisierung der MCP-Einführung** (`Module06/03.IntroduceMCP.md`):
  - Mit den neuesten MCP-Spezifikationen von modelcontextprotocol.io aktualisiert (Version vom 18.06.2025)
  - Offizielle USB-C-Analogie für standardisierte Verbindungen zwischen KI-Anwendungen hinzugefügt
  - Architekturabschnitt mit dem offiziellen Zwei-Ebenen-Entwurf aktualisiert (Datenebene + Transporteebene)
  - Dokumentation der zentralen Grundelemente um Server-Grundelemente erweitert (Tools, Ressourcen, Prompts) und Client-Grundelemente (Sampling, Elicitation, Logging)

- **Umfassende MCP-Referenzen und -Ressourcen**:
  - Hinzugefügt **MCP für Einsteiger** Link (https://aka.ms/mcp-for-beginners) 
  - Offizielle MCP-Dokumentation und -Spezifikationen (modelcontextprotocol.io)
  - Entwicklungsressourcen, darunter MCP Inspector und Referenzimplementierungen
  - Technische Standards (JSON-RPC 2.0, JSON Schema, OpenAPI, Server-Sent Events)


### Hinzugefügt – Qualcomm-QNN-Integration in Module04
- **Neuer Abschnitt 7: Qualcomm QNN Optimization Suite** (`Module04/05.QualcommQNN.md`):
  - Umfassender Leitfaden mit über 400 Zeilen zur einheitlichen KI-Inferenz-Framework-Suite von Qualcomm
  - Detaillierte Behandlung heterogener Datenverarbeitung (Hexagon NPU, Adreno GPU, Kryo CPU)
  - Hardwarebewusste Optimierung für Snapdragon-Plattformen mit intelligenter Workload-Verteilung
  - Fortgeschrittene Quantisierungstechniken (INT8, INT16, gemischte Präzision) für die Bereitstellung auf Mobilgeräten
  - Energieeffiziente Inferenzoptimierung für akkubetriebene Geräte und Echtzeitanwendungen
  - Vollständige Installationsanleitung mit Einrichtung des QNN SDK und Konfiguration der Umgebung
  - Praxisbeispiele: Konvertierung von PyTorch zu QNN, Multi-Backend-Optimierung, Generierung von Kontext-Binärdateien
  - Fortgeschrittene Nutzungsmuster: benutzerdefinierte Backend-Konfiguration, dynamische Quantisierung, Leistungsprofilierung
  - Umfassender Abschnitt zur Fehlerbehebung und Community-Ressourcen

- **Struktur von Module04 erweitert**:
  - README.md aktualisiert und um 7 aufeinander aufbauende Abschnitte ergänzt (waren 6)
  - Qualcomm QNN zur Tabelle der Leistungsbenchmarks hinzugefügt (5- bis 15-fache Leistungssteigerung, 50–80 % weniger Speicherbedarf)
  - Umfassende Lernergebnisse zur Bereitstellung mobiler KI und Energieoptimierung

### Geändert – Aktualisierungen der Dokumentation von Module04
- **Dokumentation zu Microsoft Olive erweitert** (`Module04/03.MicrosoftOlive.md`):
  - Umfassenden Abschnitt „Olive Recipes Repository“ mit über 100 vorgefertigten Optimierungsrezepten hinzugefügt
  - Detaillierte Übersicht der unterstützten Modellfamilien (Phi, Llama, Qwen, Gemma, Mistral, DeepSeek)
  - Praxisbeispiele zur Anpassung von Rezepten und zu Community-Beiträgen
  - Um Leistungsbenchmarks und Integrationshinweise erweitert

- **Abschnitte in Module04 neu angeordnet**:
  - Apple MLX in Abschnitt 5 verschoben (war Abschnitt 6)
  - Workflow Synthesis in Abschnitt 6 verschoben (war Abschnitt 7)  
  - Qualcomm QNN als Abschnitt 7 eingeordnet (spezialisierter Fokus auf Mobilgeräte/und Edge)
  - Alle Dateiverweise und Navigationslinks entsprechend aktualisiert

### Behoben – Validierung der Workshop-Beispiele
- **chat_bootstrap.py-Validierung und -Reparatur**:
  - Beschädigte Importanweisung korrigiert (`util.util.workshop_utils` → `util.workshop_utils`)
  - Fehlende Datei `__init__.py` im util-Paket erstellt, damit Python-Module korrekt aufgelöst werden
  - Erforderliche Abhängigkeiten installiert (openai, foundry-local-sdk) in der conda-Umgebung
  - Die Ausführung der Beispiele mit Standard- und benutzerdefinierten Prompts erfolgreich validiert
  - Integration mit dem Foundry-Local-Dienst und dem Laden von Modellen bestätigt (phi-4-mini mit CUDA-Optimierung)

### Dokumentation – Umfassende Aktualisierungen der Anleitungen
- **README.md von Module04 vollständig neu strukturiert**:
  - Qualcomm QNN neben OpenVINO, Olive und MLX als wichtiges Optimierungs-Framework hinzugefügt
  - Lernergebnisse des Kapitels um die Bereitstellung mobiler KI und Energieoptimierung ergänzt
  - Leistungsvergleichstabelle um QNN-Kennzahlen und Anwendungsfälle für/Edge-Anwendungen und Mobilgeräte erweitert
  - Logischen Übergang von Unternehmenslösungen zu plattformspezifischen Optimierungen beibehalten

- **Querverweise und Navigation**:
  - Alle internen Links und Dateiverweise an die neue Abschnittsnummerierung angepasst
  - Beschreibung der Workflow Synthesis um mobile, Desktop- und Cloud-Umgebungen erweitert
  - Umfassende Ressourcenlinks zum Qualcomm-Entwicklerökosystem hinzugefügt

## 2025-10-08

### Hinzugefügt – Umfassende Aktualisierung des Workshops
- **README.md des Workshops vollständig neu geschrieben**:
  - Umfassende Einführung zum Mehrwert von Edge-KI hinzugefügt (Datenschutz, Leistung, Kosten)
  - 6 zentrale Lernziele mit detaillierten Kompetenzen erstellt
  - Tabelle der Lernergebnisse mit Ergebnissen und Kompetenzmatrix hinzugefügt
  - Abschnitt zu berufsrelevanten Kompetenzen für die Industrie aufgenommen
  - Schnellstartanleitung mit Voraussetzungen und Einrichtung in drei Schritten hinzugefügt
  - Ressourcentabellen für Python-Beispiele erstellt (8 Dateien mit Laufzeiten)
  - Tabelle der Jupyter-Notebooks hinzugefügt (8 Notebooks mit Schwierigkeitsgraden)
  - Dokumentationstabelle erstellt (7 wichtige Dokumente mit Hinweisen zur passenden Verwendung)
  - Lernpfadempfehlungen für unterschiedliche Kenntnisstufen hinzugefügt

- **Infrastruktur zur Validierung und zum Testen des Workshops**:
  - Erstellt `scripts/validate_samples.py` – Umfassendes Validierungstool für Syntax, Importe und Best Practices
  - Erstellt `scripts/test_samples.py` – Smoke-Test-Runner für alle Python-Beispiele
  - Validierungsdokumentation hinzugefügt zu `scripts/README.md`

- **Umfassende Dokumentation**:
  - Erstellt `SAMPLES_UPDATE_SUMMARY.md` – Detaillierte Anleitung mit über 400 Zeilen zu allen Verbesserungen
  - Erstellt `UPDATE_COMPLETE.md` – Zusammenfassung für Führungskräfte zum Abschluss der Aktualisierung
  - Erstellt `QUICK_REFERENCE.md` – Schnellreferenz für den Workshop

### Geändert – Modernisierung der Python-Beispiele des Workshops
- **Alle 8 Python-Beispiele gemäß Best Practices aktualisiert**:
  - Fehlerbehandlung durch try-except-Blöcke um alle I/O-Operationen verbessert/E/A-Operationen
  - Typannotationen und umfassende Docstrings hinzugefügt
  - Einheitliches [INFO]/[ERROR]/[RESULT] Logging-Muster implementiert
  - Optionale Importe mit Installationshinweisen abgesichert
  - Nutzerfeedback in allen Beispielen verbessert

- **session01/chat_bootstrap.py**:
  - Clientinitialisierung mit umfassenden Fehlermeldungen erweitert
  - Fehlerbehandlung beim Streaming mit Validierung der Chunks verbessert
  - Bessere Ausnahmebehandlung bei Nichtverfügbarkeit des Dienstes hinzugefügt

- **session02/rag_pipeline.py**:
  - Importprüfungen für sentence-transformers mit Installationshinweisen hinzugefügt
  - Fehlerbehandlung für Einbettungs- und Generierungsvorgänge erweitert
  - Ausgabeformatierung durch strukturierte Ergebnisse verbessert

- **session02/rag_eval_ragas.py**:
  - Optionale Importe abgesichert (ragas, datasets) mit benutzerfreundlichen Fehlermeldungen
  - Fehlerbehandlung für Bewertungsmetriken hinzugefügt
  - Ausgabeformatierung für Bewertungsergebnisse verbessert

- **session03/benchmark_oss_models.py**:
  - Eleganten Rückfallmodus implementiert (wird bei Modellfehlern fortgesetzt)
  - Detaillierte Fortschrittsmeldungen und Fehlerbehandlung pro Modell hinzugefügt
  - Statistikberechnung mit umfassender Fehlerbehandlung erweitert

- **session04/model_compare.py**:
  - Typannotationen hinzugefügt (Tuple-Rückgabetypen)
  - Ausgabeformatierung durch strukturierte JSON-Ergebnisse erweitert
  - Fehlerbehandlung pro Modell mit Wiederherstellung implementiert

- **session05/agents_orchestrator.py**:
  - Agent.act erweitert() um umfassende Docstrings
  - Fehlerbehandlung in der Pipeline mit protokollierter Ausführung jeder einzelnen Stufe hinzugefügt
  - Speicherverwaltung und Zustandsverfolgung verbessert

- **session06/models_router.py**:
  - Funktionsdokumentation für alle Routing-Komponenten erweitert
  - Detaillierte Protokollierung in der() route-Funktion hinzugefügt
  - Testausgabe durch strukturierte Ergebnisse verbessert

- **session06/models_pipeline.py**:
  - Fehlerbehandlung zur Chat-() Hilfsfunktion hinzugefügt
  - Pipeline() um Protokollierung der Stufen und Fortschrittsmeldungen erweitert
  - Hauptfunktion() um umfassende Fehlerbehandlung erweitert

### Dokumentation – Verbesserung der Workshop-Dokumentation
- Haupt-README.md aktualisiert und um einen Workshop-Abschnitt mit Schwerpunkt auf praxisorientiertem Lernpfad ergänzt
- Erweitert STUDY_GUIDE.md um einen umfassenden Workshop-Abschnitt mit folgenden Inhalten:
  - Lernziele und Studienschwerpunkte
  - Fragen zur Selbsteinschätzung
  - Praktische Übungen mit Zeitschätzungen
  - Zeitaufteilung für konzentriertes und berufsbegleitendes Lernen
  - Workshop zur Vorlage für den Lernfortschritt hinzugefügt
- Zeitplan von 20 auf 30 Stunden aktualisiert (einschließlich Workshop)
- Beschreibungen der Workshop-Beispiele und Lernergebnisse zur README hinzugefügt

### Behoben
- Uneinheitliche Muster der Fehlerbehandlung in den Workshop-Beispielen beseitigt
- Importfehler bei optionalen Abhängigkeiten durch geeignete Schutzprüfungen behoben
- Fehlende Typannotationen in wichtigen Funktionen ergänzt
- Unzureichendes Nutzerfeedback in Fehlersituationen verbessert
- Validierungsprobleme durch eine umfassende Testinfrastruktur behoben

---

## 2025-09-23

### Änderungen – umfassende Modernisierung von Modul 08
- **Umfassende Anpassung an die Repository-Muster von Microsoft Foundry Local**
  - Alle Codebeispiele wurden aktualisiert und verwenden nun das moderne `FoundryLocalManager` sowie die OpenAI-SDK-Integration
  - Veraltete manuelle `requests` Aufrufe wurden durch die korrekte SDK-Nutzung ersetzt
  - Implementierungsmuster an die offizielle Microsoft-Dokumentation und die Beispiele angepasst

- **Modernisierung von 05.AIPoweredAgents.md**:
  - Multi-Agenten-Orchestrierung auf moderne SDK-Muster umgestellt
  - Koordinator-Implementierung um erweiterte Funktionen ergänzt (Feedback-Schleifen, Leistungsüberwachung)
  - Umfassende Fehlerbehandlung und Dienstzustandsprüfungen hinzugefügt
  - Korrekte Verweise auf lokale Beispiele integriert (`samples/05/multi_agent_orchestration.ipynb`)
  - Funktionsaufruf-Beispiele auf das moderne `tools` Parameter statt des veralteten `functions`
  - Produktionsreife Muster mit Überwachung und Statistikverfolgung hinzugefügt

- **06.ModelsAsTools.md vollständig überarbeitet**:
  - Einfache Werkzeugregistrierung durch eine intelligente Modell-Router-Implementierung ersetzt
  - Schlüsselwortbasierte Modellauswahl für verschiedene Aufgabentypen hinzugefügt (Allgemein, Schlussfolgerung, Code, Kreatives)
  - Umgebungsgestützte Konfiguration mit flexibler Modellzuweisung integriert
  - Umfassende Dienstzustandsüberwachung und Fehlerbehandlung ergänzt
  - Muster für den Produktiveinsatz mit Anforderungsüberwachung und Leistungsverfolgung hinzugefügt
  - An die lokale Implementierung in `samples/06/router.py` und `samples/06/model_router.ipynb`

- **Verbesserungen der Dokumentationsstruktur**:
  - Übersichtsabschnitte hinzugefügt, die Modernisierung und SDK-Angleichung hervorheben
  - Durch Emojis und bessere Formatierung die Lesbarkeit verbessert
  - Im gesamten Dokument korrekte Verweise auf lokale Beispieldateien hinzugefügt
  - Anleitungen für produktionsreife Implementierungen und bewährte Vorgehensweisen ergänzt

### Hinzugefügt
- Umfassende Übersichtsabschnitte in den Modul-08-Dateien, die die Integration moderner SDKs hervorheben
- Architektur-Highlights mit erweiterten Funktionen (Multi-Agenten-Systeme, intelligentes Routing)
- Direkte Verweise auf lokale Beispielimplementierungen zum praktischen Ausprobieren
- Anleitungen für den Produktiveinsatz mit Überwachungs- und Fehlerbehandlungsmustern
- Interaktive Jupyter-Notebook-Beispiele mit erweiterten Funktionen und Benchmarks

### Behoben
- Abweichungen zwischen der Dokumentation und den tatsächlichen Beispielimplementierungen
- Veraltete SDK-Nutzungsmuster im gesamten Modul 08
- Fehlende Verweise auf die umfassende lokale Beispielsammlung
- Uneinheitliche Implementierungsansätze in verschiedenen Abschnitten

---

## 2025-09-18

### Hinzugefügt
- Modul 08: Microsoft Foundry Local – vollständiges Entwickler-Toolkit
  - Sechs Sitzungen: Einrichtung, Azure-AI-Foundry-Integration, Open-Source-Modelle, wegweisende Demos, Agenten und Modelle als Werkzeuge
  - Ausführbare Beispiele unter `Module08/samples/01`–`06` mit Windows-cmd-Anweisungen
    - `01` REST-Schnellchat (`chat_quickstart.py`)
    - `02` SDK-Schnellstart mit OpenAI/Unterstützung für Foundry Local und Azure OpenAI (`sdk_quickstart.py`)
    - `03` CLI-Auflistung und Benchmark (`list_and_bench.cmd`)
    - `04` Chainlit-Demo (`app.py`)
    - `05` Multi-Agenten-Orchestrierung (`python -m samples.05.agents.coordinator`)
    - `06` Modelle-als-Werkzeuge-Router (`router.py`)
- Azure-OpenAI-Unterstützung im SDK-Beispiel von Sitzung 2 mit Konfiguration über Umgebungsvariablen
- `.vscode/settings.json` so konfigurieren, dass es auf `Module08/.venv` verweist, und die Auflösung der Python-Analyse verbessern
- `.env` mit `PYTHONPATH` Hinweis für VS Code/Pylance-Unterstützung

### Geändert
- Das Standardmodell wurde auf `phi-4-mini` in der Dokumentation und den Beispielen von Modul 08 aktualisiert; verbleibende `phi-3.5` Erwähnungen in Modul 08 wurden entfernt
- Router (`Module08/samples/06/router.py`) Verbesserungen:
  - Endpunkterkennung über `foundry service status` mit Regex-Parsing
  - `/v1/models` Zustandsprüfung beim Start
  - Über Umgebungsvariablen konfigurierbares Modellregister (`GENERAL_MODEL`, `REASONING_MODEL`, `CODE_MODEL`, `TOOL_REGISTRY` JSON)
- Anforderungen aktualisiert: `Module08/requirements.txt` enthält jetzt `openai` (zusätzlich zu `requests`, `chainlit`)
- Hinweise zum Chainlit-Beispiel präzisiert und Fehlerbehebung ergänzt; Importauflösung über Workspace-Einstellungen

### Behoben
- Importprobleme behoben:
  - Der Router ist nicht mehr von einem nicht vorhandenen `utils` Modul abhängig; Funktionen sind direkt eingebunden
  - Der Koordinator verwendet einen relativen Import (`from .specialists import ...`) und wird über den Modulpfad aufgerufen
  - VS Code/Pylance-Konfiguration zur Auflösung von `chainlit` und Paketimporten
- Kleinen Tippfehler in `STUDY_GUIDE.md` korrigiert und Unterstützung für Modul 08 hinzugefügt

### Entfernt
- Nicht verwendetes `Module08/infra/obs.py` gelöscht und das leere `infra/` Verzeichnis entfernt; Beobachtbarkeitsmuster bleiben in der Dokumentation als Option erhalten

### Verschoben
- Demos von Modul 08 zusammengeführt unter `Module08/samples` mit nach Sitzungsnummern geordneten Ordnern
  - Chainlit-App verschoben nach `samples/04`
  - Agenten verschoben nach `samples/05` und `__init__.py` Dateien zur Paketauflösung hinzugefügt

### Dokumentation
- Sitzungsdokumentation von Modul 08 und alle Beispiel-READMEs um Verweise auf Microsoft Learn und vertrauenswürdige Anbieter ergänzt
- `Module08/README.md` mit Übersichtsbeispielen, Routerkonfiguration und Validierungstipps aktualisiert
- `Module07/README.md` Abschnitt zu Foundry Local unter Windows anhand der Learn-Dokumentation überprüft
- `STUDY_GUIDE.md` aktualisiert:
  - Modul 08 zur Übersicht, zu den Zeitplänen und zum Fortschritts-Tracker hinzugefügt
  - Umfassenden Abschnitt „Referenzen“ hinzugefügt (Foundry Local, Azure AI, Olive, ONNX Runtime, OpenVINO, MLX, Llama.cpp, vLLM, Ollama, AI Toolkit, Windows ML)

---

## Historische (Zusammenfassung)
- Kursarchitektur und Module festgelegt (Module 01–07)
- Inhalte iterativ modernisiert, Formatierung vereinheitlicht und Fallstudien hinzugefügt
- Abdeckung von Optimierungs-Frameworks erweitert (Llama.cpp, Olive, OpenVINO, Apple MLX)

## Unveröffentlicht / Backlog (Vorschläge)
- Optionale Smoke-Tests pro Beispiel zur Überprüfung der Verfügbarkeit von Foundry Local
- Übersetzungen überprüfen, damit die Modellverweise einheitlich sind (z. B. `phi-4-mini`) wo zutreffend
- Minimale pyright-Konfiguration hinzufügen, falls Teams eine strenge Prüfung für den gesamten Workspace bevorzugen

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->