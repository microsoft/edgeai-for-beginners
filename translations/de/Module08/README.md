# Modul 08: Praktische Arbeit mit Microsoft Foundry Local – vollständiges Entwickler-Toolkit

## Übersicht

[Microsoft Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) steht für die nächste Generation der Edge-KI-Entwicklung und bietet Entwicklern leistungsstarke Tools, um KI-Anwendungen lokal zu erstellen, bereitzustellen und zu skalieren und dabei eine nahtlose Integration mit Azure AI Foundry zu gewährleisten. Dieses Modul behandelt Foundry Local umfassend – von der Installation bis zur fortgeschrittenen Agentenentwicklung.

**Wichtige Technologien:**
- Microsoft Foundry Local CLI und SDK
- Integration mit Azure AI Foundry
- Modellinferenz auf dem Gerät
- Lokales Modell-Caching und Optimierung
- Agentenbasierte Architekturen

## Lernziele

Nach Abschluss dieses Moduls können Sie:

- **Foundry Local beherrschen**: Foundry Local installieren, konfigurieren und für die Entwicklung unter Windows 11 optimieren
- **Verschiedene Modelle bereitstellen**: Phi-, Qwen-, DeepSeek- und GPT-Modelle lokal mit CLI-Befehlen ausführen
- **Produktionsreife Lösungen entwickeln**: KI-Anwendungen mit fortgeschrittenem Prompt Engineering und Datenintegration erstellen
- **Das Open-Source-Ökosystem nutzen**: Hugging-Face-Modelle und Beiträge aus der Community integrieren
- **KI-Agenten entwickeln**: Intelligente Agenten mit Grounding- und Orchestrierungsfunktionen erstellen
- **Unternehmensmuster implementieren**: Modulare, skalierbare KI-Lösungen für den Produktiveinsatz erstellen

## Aufbau der Lerneinheiten

### [1: Erste Schritte mit Foundry Local](./01.FoundryLocalSetup.md)
**Schwerpunkt**: Installation, CLI-Einrichtung, Modellbereitstellung und Hardwareoptimierung

**Wichtige Themen**: Vollständige Installation • CLI-Befehle • Modell-Caching • Hardwarebeschleunigung • Bereitstellung mehrerer Modelle

**Beispiel**: [REST-Chat-Schnelleinstieg](./samples/01/README.md) • [OpenAI-SDK-Integration](./samples/02/README.md) • [Modellerkennung und Benchmarking](./samples/03/README.md)

**Dauer**: 2–3 Stunden | **Niveau**: Anfänger

---

### [2: KI-Lösungen mit Azure AI Foundry entwickeln](./02.AzureAIFoundryIntegration.md)
**Schwerpunkt**: Fortgeschrittenes Prompt Engineering, Datenintegration und Cloud-Anbindung

**Wichtige Themen**: Prompt Engineering • Datenintegration • Azure-Workflows • Leistungsoptimierung • Überwachung

**Beispiel**: [Chainlit-RAG-Anwendung](./samples/04/README.md)

**Dauer**: 2–3 Stunden | **Niveau**: Fortgeschritten

---

### [3: Open-Source-Modelle mit Foundry Local](./03.OpenSourceModels.md)
**Schwerpunkt**: Hugging-Face-Integration, BYOM-Strategien und Community-Modelle

**Wichtige Themen**: Hugging-Face-Integration • Eigene Modelle einbinden • Erkenntnisse aus Model Mondays • Beiträge aus der Community • Modellauswahl

**Beispiel**: [Multi-Agenten-Orchestrierung](./samples/05/README.md)

**Dauer**: 2–3 Stunden | **Niveau**: Fortgeschritten

---

### [4: Modernste Modelle erkunden](./04.CuttingEdgeModels.md)
**Schwerpunkt**: LLMs im Vergleich zu SLMs, EdgeAI-Implementierung und fortgeschrittene Demos

**Wichtige Themen**: Modellvergleich • Inferenz am Edge im Vergleich zur Cloud • Phi + ONNX Runtime • Chainlit-RAG-App • WebGPU-Optimierung

**Beispiel**: [Router für Modelle als Tools](./samples/06/README.md)

**Dauer**: 3–4 Stunden | **Niveau**: Fortgeschritten

---

### [5: KI-gestützte Agenten schnell entwickeln](./05.AIPoweredAgents.md)
**Schwerpunkt**: Agentenarchitekturen, System-Prompts, Grounding und Orchestrierung

**Wichtige Themen**: Muster für das Agentendesign • Engineering von System-Prompts • Grounding-Techniken • Multi-Agenten-Systeme • Produktiveinsatz

**Beispiel**: [Multi-Agenten-Orchestrierung](./samples/05/README.md) • [Fortgeschrittenes Multi-Agenten-System](./samples/09/README.md)

**Dauer**: 3–4 Stunden | **Niveau**: Fortgeschritten

---

### [6: Foundry Local – Modelle als Tools](./06.ModelsAsTools.md)
**Schwerpunkt**: Modulare KI-Lösungen, Skalierung in Unternehmen und Muster für den Produktiveinsatz

**Wichtige Themen**: Modelle als Tools • Bereitstellung auf dem Gerät • SDK/API-Integration • Unternehmensarchitekturen • Skalierungsstrategien

**Beispiel**: [Router für Modelle als Tools](./samples/06/README.md) • [Foundry-Tools-Framework](./samples/10/README.md)

**Dauer**: 3–4 Stunden | **Niveau**: Experte

---

### [7: Muster für die direkte API-Integration](./samples/07/README.md)
**Schwerpunkt**: Reine REST-API-Integration ohne SDK-Abhängigkeiten für maximale Kontrolle

**Wichtige Themen**: Implementierung eines HTTP-Clients • Benutzerdefinierte Authentifizierung • Überwachung des Modellzustands • Streaming-Antworten • Fehlerbehandlung für den Produktiveinsatz

**Beispiel**: [Direkter API-Client](./samples/07/README.md)

**Dauer**: 2–3 Stunden | **Niveau**: Fortgeschritten

---

### [8: Native Chat-Anwendung für Windows 11](./samples/08/README.md)
**Schwerpunkt**: Entwicklung moderner nativer Chat-Anwendungen mit Foundry-Local-Integration

**Wichtige Themen**: Electron-Entwicklung • Fluent Design System • Native Windows-Integration • Echtzeit-Streaming • Gestaltung der Chat-Oberfläche

**Beispiel**: [Chat-Anwendung für Windows 11](./samples/08/README.md)

**Dauer**: 3–4 Stunden | **Niveau**: Fortgeschritten

---

### [9: Fortgeschrittene Multi-Agenten-Orchestrierung](./samples/09/README.md)
**Schwerpunkt**: Anspruchsvolle Agentenkoordination, Delegierung spezialisierter Aufgaben und kollaborative KI-Workflows

**Wichtige Themen**: Intelligente Agentenkoordination • Muster für Funktionsaufrufe • Kommunikation zwischen Agenten • Workflow-Orchestrierung • Mechanismen zur Qualitätssicherung

**Beispiel**: [Fortgeschrittenes Multi-Agenten-System](./samples/09/README.md)

**Dauer**: 4–5 Stunden | **Niveau**: Experte

---

### [10: Foundry Local als Tools-Framework](./samples/10/README.md)
**Schwerpunkt**: Toolorientierte Architektur zur Integration von Foundry Local in bestehende Anwendungen und Frameworks

**Wichtige Themen**: LangChain-Integration • Semantic-Kernel-Funktionen • REST-API-Frameworks • CLI-Tools • Jupyter-Integration • Bereitstellungsmuster für den Produktiveinsatz

**Beispiel**: [Foundry-Tools-Framework](./samples/10/README.md)

**Dauer**: 4–5 Stunden | **Niveau**: Experte

## Voraussetzungen

Foundry Local weist standardmäßig einen dynamischen Port zu. Python-Beispiele, die das v2
SDK verwenden, starten den optionalen HTTP-Dienst und lesen dessen URL aus `manager.urls`; externe
Clients benötigen möglicherweise den angezeigten Port von `foundry server status`.

### Systemanforderungen
- **Betriebssystem**: Windows 11 (22H2 oder höher)
- **Arbeitsspeicher**: 16 GB RAM (32 GB für größere Modelle empfohlen)
- **Speicherplatz**: 50 GB freier Speicherplatz für das Modell-Caching
- **Hardware**: Gerät mit NPU empfohlen (Copilot+ PC), GPU optional
- **Netzwerk**: Schnelle Internetverbindung für den erstmaligen Modell-Download

### Entwicklungsumgebung
- Visual Studio Code mit der Erweiterung AI Toolkit
- Python 3.11–3.13 und pip (kompatibel mit den gemeinsamen Anforderungen von Module08)
- Git zur Versionsverwaltung
- PowerShell oder Eingabeaufforderung
- Azure CLI (optional für die Cloud-Integration)

### Vorausgesetzte Kenntnisse
- Grundlegendes Verständnis von KI/ML-Konzepten
- Vertrautheit mit der Befehlszeile
- Grundlagen der Python-Programmierung
- REST-API-Konzepten
- Grundkenntnisse zu Prompting und Modellinferenz

## Zeitplan des Moduls

**Geschätzte Gesamtdauer der Abschnitte**: 28–38 Stunden, wenn die geschätzte Dauer aller zehn Abschnitte addiert wird. In mehreren Abschnitten werden dieselben Beispiele verwendet. Diese Summe entspricht daher nicht der Zeit, die benötigt wird, um jedes einzelne Beispiel einmal abzuschließen.

| Einheit | Schwerpunkt | Beispiele | Dauer | Komplexität |
|---------|------------|---------|------|------------|
|  1 | Einrichtung und Grundlagen | 01, 02, 03 | 2–3 Stunden | Anfänger |
|  2 | KI-Lösungen | 04 | 2–3 Stunden | Fortgeschritten |
|  3 | Open Source | 05 | 2–3 Stunden | Fortgeschritten |
|  4 | Fortgeschrittene Modelle | 06 | 3–4 Stunden | Fortgeschritten |
|  5 | KI-Agenten | 05, 09 | 3–4 Stunden | Fortgeschritten |
|  6 | Unternehmenstools | 06, 10 | 3–4 Stunden | Experte |
|  7 | Direkte API-Integration | 07 | 2–3 Stunden | Fortgeschritten |
|  8 | Chat-App für Windows 11 | 08 | 3–4 Stunden | Fortgeschritten |
|  9 | Fortgeschrittene Multi-Agenten-Systeme | 09 | 4–5 Stunden | Experte |
| 10 | Tools-Framework | 10 | 4–5 Stunden | Experte |

## Wichtige Ressourcen

**Offizielle Dokumentation:**
- [Microsoft-Foundry-Local-GitHub](https://github.com/microsoft/Foundry-Local) – Quellcode und offizielle Beispiele
- [Azure-AI-Foundry-Dokumentation](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/) – Vollständige Einrichtungs- und Bedienungsanleitung
- [Model-Mondays-Reihe](https://aka.ms/model-mondays) – Wöchentliche Modellvorstellungen und Tutorials

**Community und Support:**
- [Foundry-Local-Diskussionen](https://github.com/microsoft/Foundry-Local/discussions) – Fragen und Antworten der Community sowie Funktionswünsche
- [Microsoft AI Developer Community](https://techcommunity.microsoft.com/category/artificialintelligence) – Neueste Nachrichten und bewährte Methoden

## Lernergebnisse

Nach Abschluss dieses Moduls sind Sie in der Lage:

### Technische Kompetenz
- **Bereitstellen und Verwalten**: von Foundry-Local-Installationen in Entwicklungs- und Produktionsumgebungen
- **Modelle integrieren**: Nahtlos mit verschiedenen Modellfamilien von Microsoft, Hugging Face und der Community arbeiten
- **Anwendungen entwickeln**: Produktionsreife KI-Anwendungen mit fortgeschrittenen Funktionen und Optimierungen erstellen
- **Agenten entwickeln**: Anspruchsvolle KI-Agenten mit Grounding, Schlussfolgerungen und Tool-Integration implementieren

### Strategisches Verständnis
- **Architekturentscheidungen**: Fundierte Entscheidungen zwischen lokaler Bereitstellung und Cloud-Bereitstellung treffen
- **Leistungsoptimierung**: Die Inferenzleistung für unterschiedliche Hardwarekonfigurationen optimieren
- **Skalierung in Unternehmen**: Anwendungen entwerfen, die sich von lokalen Prototypen bis hin zu unternehmensweiten Bereitstellungen skalieren lassen
- **Datenschutz und Sicherheit**: Datenschutzfreundliche KI-Lösungen mit lokaler Inferenz implementieren

### Innovationskompetenz
- **Schnelles Prototyping**: Konzepte für KI-Anwendungen anhand aller 10 Beispielmuster schnell entwickeln und testen
- **Integration in die Community**: Open-Source-Modelle nutzen und zum Ökosystem beitragen
- **Fortgeschrittene Muster**: Modernste KI-Muster wie RAG, Agenten und Tool-Integration implementieren
- **Frameworks sicher beherrschen**: Integration auf Expertenniveau mit LangChain, Semantic Kernel, Chainlit und Electron
- **Produktivsetzung**: Skalierbare KI-Lösungen von lokalen Prototypen bis hin zu Unternehmenssystemen bereitstellen
- **Zukunftssichere Entwicklung**: Anwendungen entwickeln, die für neue KI-Technologien und -Muster gerüstet sind

## Erste Schritte

1. **Umgebung einrichten**: Windows 11 mit der empfohlenen Hardware sicherstellen (siehe Voraussetzungen)
2. **Foundry Local installieren**: Für die vollständige Installation und Konfiguration Einheit 1 durcharbeiten
3. **Beispiel 01 ausführen**: Mit der grundlegenden REST-API-Integration beginnen, um die Einrichtung zu überprüfen
4. **Die Beispiele der Reihe nach durcharbeiten**: Die Beispiele 01–10 absolvieren, um umfassende Kenntnisse zu erwerben

## Erfolgskriterien

Verfolgen Sie Ihre Fortschritte anhand aller 10 umfassenden Beispiele:

### Grundlagenstufe (Beispiele 01–03)
- [ ] Foundry Local erfolgreich installieren und konfigurieren
- [ ] REST-API-Integration abschließen (Beispiel 01)
- [ ] OpenAI-SDK-Kompatibilität implementieren (Beispiel 02)
- [ ] Modellerkennung und Benchmarking durchführen (Beispiel 03)

### Anwendungsstufe (Beispiele 04–06)
- [ ] Mindestens 4 verschiedene Modellfamilien bereitstellen und ausführen
- [ ] Eine funktionsfähige RAG-Chat-Anwendung entwickeln (Beispiel 04)
- [ ] Ein Multi-Agenten-Orchestrierungssystem erstellen (Beispiel 05)
- [ ] Intelligentes Modell-Routing implementieren (Beispiel 06)

### Stufe der fortgeschrittenen Integration (Beispiele 07–10)
- [ ] Einen produktionsreifen API-Client entwickeln (Beispiel 07)
- [ ] Eine native Chat-Anwendung für Windows 11 entwickeln (Beispiel 08)
- [ ] Ein fortgeschrittenes Multi-Agenten-System implementieren (Beispiel 09)
- [ ] Ein umfassendes Tools-Framework erstellen (Beispiel 10)

### Kompetenznachweise
- [ ] Alle 10 Beispiele fehlerfrei ausführen
- [ ] Mindestens 3 Beispiele für bestimmte Anwendungsfälle anpassen
- [ ] Mindestens 2 Beispiele in produktionsähnlichen Umgebungen bereitstellen
- [ ] Verbesserungen oder Erweiterungen zum Beispielcode beitragen
- [ ] Foundry-Local-Muster in persönliche/und berufliche Projekte integrieren

## Schnellstartanleitung – alle 10 Beispiele

### Umgebung einrichten (Für alle Beispiele erforderlich)

```powershell
# 1. Clone and navigate to Module08
cd Module08

# 2. Create Python virtual environment
py -m venv .venv
.\.venv\Scripts\activate

# 3. Install base dependencies
pip install -r requirements.txt

# 4. Install Foundry Local (if not already installed)
winget install Microsoft.FoundryLocal

# 5. Verify Foundry Local and its catalog
foundry --version
foundry model ls
```

### Grundlegende Beispiele (01-06)

**Beispiel 01: REST-Chat-Schnelleinstieg**
```powershell
# The SDK downloads/loads its catalog model and starts the optional HTTP service.
python samples/01/chat_quickstart.py
```

**Beispiel 02: OpenAI-SDK-Integration**
```powershell
# Run SDK demo
python samples/02/sdk_quickstart.py
```

**Beispiel 03: Modellerkennung und Benchmarking**
```powershell
# Run comprehensive model testing
samples/03/list_and_bench.cmd

# Or run individual components
foundry model ls
foundry run qwen2.5-0.5b
python Workshop/samples/session03/benchmark_oss_models.py
```

**Beispiel 04: Chainlit-RAG-Anwendung**
```powershell
# Start RAG chat application
chainlit run samples/04/app.py -w
# Opens browser at http://localhost:<port>
```

**Beispiel 05: Multi-Agenten-Orchestrierung**
```powershell
# Run agent coordinator demo
python -m samples.05.agents.coordinator

# Run specific agent examples
python samples/05/examples/specialists_demo.py
```

**Beispiel 06: Router für Modelle als Tools**
```powershell
# Optional catalog alias overrides
set GENERAL_MODEL=qwen3-0.6b
set CODE_MODEL=qwen2.5-0.5b

# Run intelligent router
python samples/06/router.py "Analyze this Python code for performance issues"
```

### Beispiele zur fortgeschrittenen Integration (07-10)

**Beispiel 07: Direkter API-Client**
```powershell
# Navigate to sample directory
cd samples/07

# Install additional dependencies
pip install -r requirements.txt

# Run basic API examples
python examples/basic_usage.py

# Try streaming responses
python examples/streaming.py

# Test production patterns
python examples/production.py
```

**Beispiel 08: Chat-Anwendung für Windows 11**
```powershell
# Navigate to sample directory
cd samples/08

# Install Node.js dependencies
npm install

# Start Electron application
npm start

# Or build for production
npm run build
```

**Beispiel 09: Fortgeschrittenes Multi-Agenten-System**
```powershell
# Navigate to sample directory
cd samples/09

# Install agent system dependencies
pip install -r requirements.txt

# Run basic coordination example
python examples/basic_coordination.py

# Try complex workflow
python examples/complex_workflow.py

# Interactive agent demo
python examples/interactive_demo.py
```

**Beispiel 10: Foundry Tools Framework**
```powershell
# Navigate to sample directory
cd samples/10

# Install framework dependencies
pip install -r requirements.txt

# Run basic tools demo
python examples/basic_tools.py

# Start REST API server
python examples/rest_api_server.py
# API available at http://localhost:8080

# Try CLI application
python examples/cli_application.py --help

# Launch Jupyter notebook
jupyter notebook examples/jupyter_notebook.ipynb

# Test LangChain integration
python examples/langchain_demo.py
```

### Behebung häufiger Probleme

**Verbindungsfehler bei Foundry Local**
```powershell
# Check service status
foundry model ls

# Restart if needed
foundry restart

# Verify endpoint accessibility
curl http://localhost:<port>/v1/models
```

**Probleme beim Laden von Modellen**
```powershell
# Inspect catalog aliases with `foundry model ls`; Python SDK samples download
# and load their selected models through their catalog model handles.
```

**Abhängigkeitsprobleme**
```powershell
# Upgrade pip and reinstall
python -m pip install --upgrade pip
pip install -r requirements.txt --force-reinstall

# For Node.js samples
npm cache clean --force
npm install
```

## Zusammenfassung

Dieses Modul steht an der Spitze der Edge-KI-Entwicklung und vereint die Tools von Microsoft auf Enterprise-Niveau mit der Flexibilität und Innovationskraft des Open-Source-Ökosystems. Wenn Sie Foundry Local anhand aller 10 umfassenden Beispiele meistern, gehören Sie zu den Vorreitern bei der Entwicklung von KI-Anwendungen.

**Vollständiger Lernpfad:**
- **Grundlagen** (Beispiele 01–03): API-Integration und Modellverwaltung
- **Anwendungen** (Beispiele 04–06): RAG, Agents und intelligentes Routing 
- **Fortgeschritten** (Beispiele 07–10): Produktionsframeworks und Enterprise-Integration

Für die Integration von Azure OpenAI (Sitzung 2), finden Sie in den README-Dateien der einzelnen Beispiele Informationen zu den erforderlichen Umgebungsvariablen und API-Versionseinstellungen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->