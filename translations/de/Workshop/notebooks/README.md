# Workshop-Notebooks

> **Interaktive Jupyter-Notebooks für praxisorientiertes Lernen von Edge AI**
>
> Progressive Tutorials zum Lernen im eigenen Tempo, die von einfachen Chat-Vervollständigungen bis hin zu fortgeschrittenen Multi-Agenten-Systemen mit Microsoft Foundry Local und Small Language Models führen.

---

## 📖 Einführung

Willkommen bei der Sammlung **EdgeAI for Beginners Workshop Notebooks** . Diese interaktiven Jupyter-Notebooks bieten praxisorientierte Lernerfahrungen, bei denen Sie Edge-AI-Code in Echtzeit schreiben, ausführen und damit experimentieren.

### Warum Jupyter-Notebooks?

Im Gegensatz zu herkömmlichen Tutorials bieten diese Notebooks:

- **Interaktives Lernen**: Führen Sie Codezellen aus und sehen Sie sofort die Ergebnisse
- **Experimentieren**: Ändern Sie Parameter und beobachten Sie die Auswirkungen in Echtzeit
- **Dokumentation**: Eingebundene Erklärungen und Markdown-Zellen führen Sie durch die Konzepte
- **Reproduzierbarkeit**: Vollständige, funktionsfähige Beispiele zum Nachschlagen und Wiederverwenden
- **Visualisierung**: Leistungskennzahlen, Embeddings und Ergebnisse direkt im Notebook anzeigen

### Was macht diese Notebooks besonders?

Jedes Notebook wurde nach **produktiven Best Practices**:

✅ **Umfassende Fehlerbehandlung** – Elegante Fehlerbehandlung und aussagekräftige Fehlermeldungen  
✅ **Typhinweise und Dokumentation** – Klare Funktionssignaturen und Docstrings  
✅ **Leistungsüberwachung** – Erfassung der Token-Nutzung und Messung der Latenz  
✅ **Modularer Aufbau** – Wiederverwendbare Muster, die Sie an Ihre Projekte anpassen können  
✅ **Progressiv steigender Schwierigkeitsgrad** – Baut systematisch auf vorherigen Sitzungen auf

---

## 🎯 Lernziele

### Kernkompetenzen, die Sie entwickeln

In diesen Notebooks erwerben Sie folgende Kenntnisse:

1. **Verwaltung lokaler KI-Dienste**
   - Microsoft Foundry Local-Dienste konfigurieren und verwalten
   - Geeignete Modelle für Ihre Hardware auswählen und laden
   - Ressourcennutzung überwachen und Leistung optimieren
   - Diensterkennung und Zustandsprüfungen handhaben

2. **Entwicklung von KI-Anwendungen**
   - OpenAI-kompatible Chat-Vervollständigungen lokal implementieren
   - Streaming-Schnittstellen für eine bessere Benutzererfahrung erstellen
   - Effektive Prompts für Small Language Models entwerfen
   - Lokale Modelle in Anwendungen integrieren

3. **Retrieval Augmented Generation (RAG)**
   - Semantische Suche mit Vektor-Embeddings erstellen
   - LLM-Antworten auf domänenspezifische Dokumente stützen
   - RAG-Qualität mit RAGAS-Metriken bewerten
   - Vom Prototyp zur Produktion skalieren

4. **Leistungsoptimierung**
   - Mehrere Modelle systematisch benchmarken
   - Latenz, Durchsatz und Zeit bis zum ersten Token messen
   - Small Language Models mit Large Language Models vergleichen
   - Optimale Modelle anhand der Leistung auswählen/Kompromisse bei der Qualität

5. **Multi-Agenten-Orchestrierung**
   - Spezialisierte Agenten für unterschiedliche Aufgaben entwerfen
   - Agentengedächtnis und Kontextverwaltung implementieren
   - Mehrere Agenten in komplexen Workflows koordinieren
   - Koordinatormuster für die Zusammenarbeit von Agenten erstellen

6. **Intelligentes Modell-Routing**
   - Absichtserkennung und Musterabgleich implementieren
   - Anfragen automatisch an geeignete Modelle weiterleiten
   - Mehrstufige Pipelines erstellen (planen → ausführen → verfeinern)
   - Skalierbare Architekturen mit Modellen als Tools entwerfen

---

## 🎓 Lernergebnisse

### Was Sie erstellen werden

| Notebook | Ergebnis | Nachgewiesene Kompetenzen | Schwierigkeitsgrad |
|----------|-------------|---------------------|------------|
| **Sitzung 01** | Chat-App mit Streaming | Diensteinrichtung, einfache Vervollständigungen, Streaming-UX | ⭐ Anfänger |
| **Sitzung 02 (RAG)** | RAG-Pipeline mit Auswertung | Embeddings, semantische Suche, Qualitätsmetriken | ⭐⭐ Mittelstufe |
| **Sitzung 02 (Auswertung)** | RAG-Qualitätsauswertung | RAGAS-Metriken, systematische Auswertung | ⭐⭐ Mittelstufe |
| **Sitzung 03** | Benchmark für mehrere Modelle | Leistungsmessung, Modellvergleich | ⭐⭐ Mittelstufe |
| **Sitzung 04** | Vergleich von SLM und LLM | Kompromissanalyse, Optimierungsstrategien | ⭐⭐⭐ Fortgeschritten |
| **Sitzung 05** | Multi-Agenten-Orchestrator | Agentendesign, Gedächtnis, Koordination | ⭐⭐⭐ Fortgeschritten |
| **Sitzung 06 (Router)** | Intelligentes Routing-System | Absichtserkennung, Modellauswahl | ⭐⭐⭐ Fortgeschritten |
| **Sitzung 06 (Pipeline)** | Mehrstufige Pipeline | Planung/Ausführung/Verfeinerungs-Workflows | ⭐⭐⭐ Fortgeschritten |

### Kompetenzentwicklung

```
Session 01 ────► Session 02 ────► Session 03 ────► Session 04 ────► Session 05-06
   Basic            RAG             Benchmarking      Comparison      Multi-Agent
   Chat             Systems         & Performance     & Optimization  Orchestration
   
Foundation    │   Intermediate   │   Advanced       │   Expert
──────────────┴──────────────────┴──────────────────┴──────────────►
```

---

## 📅 Workshop-Zeitplan

### 🚀 Halbtägiger Workshop (3,5 Stunden)

**Ideal für: Teamschulungen, Hackathons, Konferenz-Workshops**

| Uhrzeit | Dauer | Sitzung | Themen | Aktivitäten |
|------|----------|---------|--------|------------|
| **0:00** | 30 Min. | Einrichtung und Einführung | Einrichtung der Umgebung, Installation von Foundry Local | Abhängigkeiten installieren, Einrichtung überprüfen |
| **0:30** | 30 Min. | Sitzung 01 | Einfache Chat-Vervollständigungen, Streaming | Notebook ausführen, Prompts ändern |
| **1:00** | 45 Min. | Sitzung 02 | RAG-Pipeline, Embeddings, Auswertung | RAG-System erstellen, Anfragen testen |
| **1:45** | 15 Min. | Pause | ☕ Kaffee und Fragen | — |
| **2:00** | 30 Min. | Sitzung 03 | Benchmarking mehrerer Modelle | Mindestens 3 Modelle vergleichen |
| **2:30** | 30 Min. | Sitzung 04 | Kompromisse zwischen SLM und LLM | Leistung analysieren/Qualität |
| **3:00** | 30 Min. | Sitzung 05–06 | Multi-Agenten-Systeme und Routing | Fortgeschrittene Muster erkunden |

**Ergebnis**: Die Teilnehmenden nehmen 6 funktionierende Edge-AI-Anwendungen und produktionsreife Code-Muster mit.

---

### 🎓 Ganztägiger Workshop (6 Stunden)

**Ideal für: Intensivschulungen, Bootcamps, Universitätskurse**

| Uhrzeit | Dauer | Sitzung | Themen | Aktivitäten |
|------|----------|---------|--------|------------|
| **0:00** | 45 Min. | Einrichtung und Theorie | Einrichtung der Umgebung, Grundlagen von Edge AI | Installieren, überprüfen, Anwendungsfälle besprechen |
| **0:45** | 45 Min. | Sitzung 01 | Vertiefung der Chat-Vervollständigungen | Einfache Chats und Streaming-Chats implementieren |
| **1:30** | 30 Min. | Pause | ☕ Kaffee und Networking | — |
| **2:00** | 60 Min. | Sitzung 02 (beide) | RAG-Pipeline und RAGAS-Auswertung | Vollständiges RAG-System erstellen |
| **3:00** | 30 Min. | Praxislabor 1 | Benutzerdefiniertes RAG für Ihre Domäne | Auf eigene Dokumente anwenden |
| **3:30** | 30 Min. | Mittagessen | 🍽️ | — |
| **4:00** | 45 Min. | Sitzung 03 | Benchmarking-Methodik | Systematischer Modellvergleich |
| **4:45** | 45 Min. | Sitzung 04 | Optimierungsstrategien | Analyse von SLM und LLM |
| **5:30** | 60 Min. | Sitzung 05–06 | Fortgeschrittene Orchestrierung | Multi-Agenten-Systeme, Routing |
| **6:30** | 30 Min. | Praxislabor 2 | Benutzerdefiniertes Agentensystem erstellen | Eigenen Orchestrator entwerfen |

**Ergebnis**: Fundiertes Verständnis von Edge-AI-Mustern sowie 2 eigene Projekte.

---

### 📚 Selbstbestimmtes Lernen (2 Wochen)

**Ideal für: Einzelpersonen, Online-Kurse, Selbststudium**

#### Woche 1: Grundlagen (6 Stunden)

| Tag | Schwerpunkt | Dauer | Notebooks | Hausaufgaben |
|-----|-------|----------|-----------|----------|
| **Mo.** | Einrichtung und Grundlagen | 1,5 Std. | Sitzung 01 | Prompts ändern, Streaming testen |
| **Mi.** | RAG-Grundlagen | 2 Std. | Sitzung 02 (beide) | Eigene Dokumente hinzufügen |
| **Fr.** | Benchmarking | 1,5 Std. | Sitzung 03 | Weitere Modelle vergleichen |
| **Sa.** | Wiederholung und Übung | 1 Std. | Alle aus Woche 1 | Übungen abschließen, Fehler beheben |

#### Woche 2: Fortgeschrittene Themen (5 Stunden)

| Tag | Schwerpunkt | Dauer | Notebooks | Hausaufgaben |
|-----|-------|----------|-----------|----------|
| **Mo.** | Optimierung | 1,5 Std. | Sitzung 04 | Kompromisse dokumentieren |
| **Mi.** | Multi-Agenten-Systeme | 2 Std. | Sitzung 05 | Benutzerdefinierte Agenten entwerfen |
| **Fr.** | Intelligentes Routing | 1,5 Std. | Sitzung 06 (beide) | Routing-Logik erstellen |
| **Sa.** | Abschlussprojekt | 2 Std. | Integration | Mehrere Muster kombinieren |

**Ergebnis**: Beherrschung von Edge-AI-Mustern sowie ein Portfolio-Projekt.

---

## 📔 Notebook-Beschreibungen

### 📘 Sitzung 01: Chat-Bootstrap
**Datei**: `session01_chat_bootstrap.ipynb`  
**Dauer**: 20–30 Minuten  
**Voraussetzungen**: Keine  
**Schwierigkeitsgrad**: ⭐ Anfänger

**Das lernen Sie**:
- Foundry Local Python SDK installieren und konfigurieren
- Verwenden Sie `FoundryLocalManager` zur automatischen Diensterkennung
- Einfache Chat-Vervollständigungen mit einer OpenAI-kompatiblen API implementieren
- Streaming-Antworten für eine bessere Benutzererfahrung erstellen
- Fehler und Nichtverfügbarkeit von Diensten elegant handhaben

**Kernkonzepte**: Dienstverwaltung, Chat-Vervollständigungen, Streaming, Fehlerbehandlung

**Das erstellen Sie**: Interaktive Chat-Anwendung mit Streaming-Unterstützung

---

### 📗 Sitzung 02: RAG-Pipeline
**Datei**: `session02_rag_pipeline.ipynb`  
**Dauer**: 30–45 Minuten  
**Voraussetzungen**: Sitzung 01  
**Schwierigkeitsgrad**: ⭐⭐ Mittelstufe

**Das lernen Sie**:
- Retrieval Augmented Generation implementieren (RAG) Muster
- Vektor-Embeddings mit sentence-transformers erstellen
- Semantische Suche mit Kosinusähnlichkeit erstellen
- LLM-Antworten auf Domänendokumente stützen
- Optionale Abhängigkeiten mit Importprüfungen handhaben

**Kernkonzepte**: RAG-Architektur, Embeddings, semantische Suche, Vektorähnlichkeit

**Das erstellen Sie**: Dokumentengestütztes Frage-Antwort-System

---

### 📗 Sitzung 02: RAG-Auswertung mit RAGAS
**Datei**: `session02_rag_eval_ragas.ipynb`  
**Dauer**: 30–45 Minuten  
**Voraussetzungen**: Sitzung 02: RAG-Pipeline  
**Schwierigkeitsgrad**: ⭐⭐ Mittelstufe

**Das lernen Sie**:
- RAG-Qualität anhand branchenüblicher Metriken bewerten
- Kontextrelevanz, Antwortrelevanz und Faktentreue messen
- Das RAGAS-Framework zur systematischen Auswertung verwenden
- Probleme mit der RAG-Qualität erkennen und beheben
- Auswertungsdatensätze für Ihre Domäne erstellen

**Kernkonzepte**: RAG-Auswertung, RAGAS-Metriken, Qualitätsmessung, systematisches Testen

**Das erstellen Sie**: Framework zur Bewertung der RAG-Qualität

---

### 📙 Sitzung 03: OSS-Modelle benchmarken
**Datei**: `session03_benchmark_oss_models.ipynb`  
**Dauer**: 30–45 Minuten  
**Voraussetzungen**: Sitzung 01  
**Schwierigkeitsgrad**: ⭐⭐ Mittelstufe

**Das lernen Sie**:
- Mehrere Modelle systematisch benchmarken
- Latenz, Durchsatz und Zeit bis zum ersten Token messen
- Elegante Fehlerbehandlung bei Modellausfällen implementieren
- Leistung modellübergreifend vergleichen
- Benchmark-Ergebnisse visualisieren und analysieren

**Kernkonzepte**: Leistungsbenchmarking, Latenzmessung, Modellvergleich, statistische Analyse

**Das erstellen Sie**: Benchmark-Suite für mehrere Modelle

---

### 📙 Sitzung 04: Modellvergleich (SLM und LLM)
**Datei**: `session04_model_compare.ipynb`  
**Dauer**: 30–45 Minuten  
**Voraussetzungen**: Sitzungen 01, 03  
**Schwierigkeitsgrad**: ⭐⭐⭐ Fortgeschritten

**Das lernen Sie**:
- Small Language Models mit Large Language Models vergleichen
- Kompromisse zwischen Leistung und Qualität analysieren
- Kennzahlen zur Eignung für Edge-Geräte messen
- Optimale Modelle für Bereitstellungsbeschränkungen auswählen
- Entscheidungskriterien für die Modellauswahl dokumentieren

**Kernkonzepte**: Modellauswahl, Kompromissanalyse, Optimierungsstrategien, Bereitstellungsplanung

**Das erstellen Sie**: Framework zum Vergleich von SLM und LLM

---

### 📕 Sitzung 05: Multi-Agenten-Orchestrator
**Datei**: `session05_agents_orchestrator.ipynb`  
**Dauer**: 45–60 Minuten  
**Voraussetzungen**: Sitzungen 01–02  
**Schwierigkeitsgrad**: ⭐⭐⭐ Fortgeschritten

**Das lernen Sie**:
- Spezialisierte Agenten für unterschiedliche Aufgaben entwerfen
- Agentengedächtnis und Kontextverwaltung implementieren
- Koordinatormuster für die Zusammenarbeit von Agenten erstellen
- Agentenkommunikation und Übergaben handhaben
- Leistung von Multi-Agenten-Systemen überwachen

**Kernkonzepte**: Agentenarchitektur, Koordinatormuster, Gedächtnisverwaltung, Agentenorchestrierung

**Das erstellen Sie**: Multi-Agenten-System mit Koordinator und spezialisierten Agenten

---

### 📕 Sitzung 06: Modell-Router
**Datei**: `session06_models_router.ipynb`  
**Dauer**: 30–45 Minuten  
**Voraussetzungen**: Sitzungen 01, 03  
**Schwierigkeitsgrad**: ⭐⭐⭐ Fortgeschritten

**Das lernen Sie**:
- Absichtserkennung und Musterabgleich implementieren
- Schlüsselwortbasiertes Modell-Routing erstellen
- Anfragen automatisch an geeignete Modelle weiterleiten
- Registrierungen mehrerer Modelle konfigurieren
- Routing-Entscheidungen und Leistung überwachen

**Kernkonzepte**: Absichtserkennung, Modell-Routing, Musterabgleich, intelligente Auswahl

**Das erstellen Sie**: Intelligentes Modell-Routing-System

---

### 📕 Sitzung 06: Mehrstufige Pipeline
**Datei**: `session06_models_pipeline.ipynb`  
**Dauer**: 30–45 Minuten  
**Voraussetzungen**: Sitzungen 01, 06: Router  
**Schwierigkeitsgrad**: ⭐⭐⭐ Fortgeschritten

**Das lernen Sie**:
- Mehrstufige KI-Pipelines erstellen (planen → ausführen → verfeinern)
- Router für eine intelligente Modellauswahl integrieren
- Fehlerbehandlung und Wiederherstellung für Pipelines implementieren
- Pipelines-Leistung und -Phasen überwachen
- Skalierbare Architekturen mit Modellen als Tools entwerfen

**Kernkonzepte**: Pipeline-Architektur, mehrstufige Verarbeitung, Fehlerbehebung, Skalierbarkeitsmuster

**Das erstellen Sie**: Intelligente mehrstufige Pipeline mit Routing

---

## 🚀 Erste Schritte

### Voraussetzungen

**Systemanforderungen**:
- **Betriebssystem**: Windows 10/11, macOS 11+ oder Linux (Ubuntu 20.04+)
- **RAM**: mindestens 8 GB, empfohlen 16 GB oder mehr
- **Speicherplatz**: 10 GB oder mehr freier Speicherplatz für Modelle
- **Hardware**: CPU mit AVX2; GPU (CUDA, Qualcomm NPU) optional

**Softwareanforderungen**:
- **Python 3.11+** mit pip
- **Jupyter Notebook** oder **VS Code** mit Jupyter-Erweiterung
- **Microsoft Foundry Local** installiert und konfiguriert
- **Git** (zum Klonen des Repositorys)

### Installationsschritte

#### 1. Foundry Local installieren

**Windows**:
```cmd
winget install Microsoft.FoundryLocal
```

**macOS**:
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Installation überprüfen**:
```bash
foundry --version
```

#### 2. Python-Umgebung einrichten

```bash
# Navigate to Workshop directory
cd Workshop

# Create virtual environment
python -m venv .venv

# Activate virtual environment
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

#### 3. Foundry Local starten

```bash
# Load a model (auto-downloads if needed)
foundry run phi-4-mini

# Verify service is running
foundry server status
```

#### 4. Jupyter starten

```bash
# Start Jupyter Notebook
jupyter notebook notebooks/

# Or use VS Code with Jupyter extension
code notebooks/
```

### Schnellüberprüfung

Führen Sie diesen Code in einer Python-Zelle aus, um die Einrichtung zu überprüfen:

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
import openai

# Initialize SDK and the optional OpenAI-compatible web service.
config = Configuration(
    app_name="edgeai-for-beginners-workshop",
    web=Configuration.WebService(urls="http://127.0.0.1:0"),
)
FoundryLocalManager.initialize(config)
manager = FoundryLocalManager.instance

# Resolve and load the catalog model.
model = manager.catalog.get_model("phi-4-mini")
if model is None:
    raise ValueError("Model 'phi-4-mini' was not found in the catalog")
model.download()
model.load()
manager.start_web_service()

# Configure OpenAI client
client = openai.OpenAI(
    base_url=f"{manager.urls[0].rstrip('/')}/v1",
    api_key="none"
)

# Test chat completion
response = client.chat.completions.create(
    model=model.id,
    messages=[{"role": "user", "content": "Hello!"}]
)

print(response.choices[0].message.content)
```

**Erwartete Ausgabe**: Eine Begrüßungsantwort des lokalen Modells.

---

## 📝 Bewährte Vorgehensweisen für den Workshop

### Für Kursleitende

**Vor dem Workshop**:
- ✅ Installationsanweisungen 1 Woche im Voraus verschicken
- ✅ Alle Notebooks auf der Zielhardware testen
- ✅ Eine Anleitung zur Fehlerbehebung für häufige Probleme vorbereiten
- ✅ Ersatzmodelle bereithalten (phi-3.5-mini, falls phi-4-mini nicht funktioniert)
- ✅ Einen gemeinsamen Chat-Kanal für Fragen einrichten

**Während des Workshops**:
- ✅ Mit einer kurzen Überprüfung der Umgebung beginnen (5 Minuten)
- ✅ Ressourcen zur Fehlerbehebung sofort teilen
- ✅ Zum Experimentieren und Ändern anregen
- ✅ Pausen gezielt einsetzen (nach jeweils 2 Sitzungen)
- ✅ TAs für individuelle Unterstützung zur Verfügung stellen

**Nach dem Workshop**:
- ✅ Vollständig funktionsfähige Notebooks und Lösungen teilen
- ✅ Links zu zusätzlichen Ressourcen bereitstellen
- ✅ Eine Umfrage zur Verbesserung erstellen
- ✅ Sprechstunden für anschließende Fragen anbieten

### Für Teilnehmende

**Deinen Lernerfolg maximieren**:
- ✅ Einrichtung abschließen, bevor der Workshop beginnt
- ✅ Jede Codezelle selbst ausführen (nicht nur lesen)
- ✅ Mit Parametern und Prompts experimentieren
- ✅ Erkenntnisse und Stolperfallen notieren
- ✅ Fragen stellen, wenn du nicht weiterkommst (wahrscheinlich haben andere dieselbe Frage)

**Häufige Fehler, die du vermeiden solltest**:
- ❌ Die Reihenfolge der Zellenausführung überspringen (Zellen der Reihe nach ausführen)
- ❌ Fehlermeldungen nicht sorgfältig lesen
- ❌ Durch die Inhalte hetzen, ohne sie zu verstehen
- ❌ Erläuterungen im Markdown ignorieren
- ❌ Geänderte Notebooks nicht speichern

**Tipps zur Fehlerbehebung**:
1. **Dienst wird nicht ausgeführt**: Prüfen `foundry server status`
2. **Importfehler**: Überprüfen, ob die virtuelle Umgebung aktiviert ist
3. **Modell nicht gefunden**: Ausführen `foundry model list` um geladene Modelle aufzulisten
4. **Langsame Leistung**: RAM-Auslastung überprüfen und andere Anwendungen schließen
5. **Unerwartete Ergebnisse**: Kernel neu starten und alle Zellen von oben ausführen

---

## 🔗 Weitere Ressourcen

### Workshop-Materialien

- **[Zentrale Workshop-Anleitung](../Readme.md)** – Übersicht, Lernziele, Karrierechancen
- **[Python-Beispiele](../../../../Workshop/samples)** – Zugehörige Python-Skripte für jede Sitzung
- **[Sitzungsanleitungen](../../../../Workshop)** – Detaillierte Markdown-Anleitungen (Sitzung 01–06)
- **[Skripte](../../../../Workshop/scripts)** – Dienstprogramme zur Validierung und zum Testen
- **[Fehlerbehebung](./TROUBLESHOOTING.md)** – Häufige Probleme und Lösungen
- **[Schnellstart](./quickstart.md)** – Anleitung für einen schnellen Einstieg

### Dokumentation

- **[Foundry Local-Dokumentation](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)** – Offizielle Microsoft-Dokumentation
- **[OpenAI Python SDK](https://github.com/openai/openai-python)** – Referenz zum OpenAI SDK
- **[Sentence Transformers](https://www.sbert.net/)** – Dokumentation zu Embedding-Modellen
- **[RAGAS-Framework](https://docs.ragas.io/)** – Metriken zur RAG-Bewertung

### Community

- **[GitHub-Diskussionen](https://github.com/microsoft/edgeai-for-beginners/discussions)** – Fragen stellen und Projekte teilen
- **[Azure AI Foundry Discord](https://discord.com/invite/ByRwuEEgH4)** – Unterstützung durch die Community in Echtzeit
- **[Stack Overflow](https://stackoverflow.com/questions/tagged/foundry-local)** – Technische Fragen und Antworten

---

## 🎯 Empfehlungen zum Lernpfad

### Einsteigerpfad (Hier beginnen)

1. **Sitzung 01** – Chat-Einrichtung
2. **Sitzung 02** – RAG-Pipeline
3. **Sitzung 03** – Modelle vergleichen

**Dauer**: ~2 Stunden | **Schwerpunkt**: Grundlegende Muster

---

### Fortgeschrittenenpfad

1. Einsteigerpfad abschließen
2. **Sitzung 02** – RAG-Bewertung
3. **Sitzung 04** – Modellvergleich

**Dauer**: ~4 Stunden | **Schwerpunkt**: Qualität und Optimierung

---

### Expertenpfad (Vollständiger Workshop)

1. Fortgeschrittenenpfad abschließen
2. **Sitzung 05** – Multi-Agent-Orchestrator
3. **Sitzung 06** – Modell-Router
4. **Sitzung 06** – Mehrstufige Pipeline

**Dauer**: ~6 Stunden | **Schwerpunkt**: Muster für den Produktionseinsatz

---

### Individueller Projektpfad

1. Einsteigerpfad abschließen (Sitzungen 01–03)
2. Wähle EINE fortgeschrittene Sitzung passend zu deinem Ziel:
   - **RAG-App erstellen?** → Sitzung 02: Bewertung
   - **Leistung optimieren?** → Sitzung 04: Vergleich
   - **Komplexe Workflows?** → Sitzung 05: Orchestrator
   - **Skalierbare Architektur?** → Sitzung 06: Router + Pipeline

**Dauer**: ~3 Stunden | **Schwerpunkt**: Projektspezifische Fähigkeiten

---

## 📊 Erfolgskennzahlen

Verfolge deinen Fortschritt anhand dieser Meilensteine:

- [ ] **Einrichtung abgeschlossen** – Foundry Local läuft, alle Abhängigkeiten sind installiert
- [ ] **Erster Chat** – Sitzung 01 abgeschlossen, Streaming-Chat funktioniert
- [ ] **RAG erstellt** – Sitzung 02 abgeschlossen, Dokumenten-Frage-Antwort-System funktioniert
- [ ] **Modelle verglichen** – Sitzung 03 abgeschlossen, Leistungsdaten erfasst
- [ ] **Kompromisse analysiert** – Sitzung 04 abgeschlossen, Kriterien für die Modellauswahl dokumentiert
- [ ] **Agenten orchestriert** – Sitzung 05 abgeschlossen, Multi-Agent-System funktioniert
- [ ] **Routing implementiert** – Sitzung 06 abgeschlossen, intelligente Modellauswahl funktioniert
- [ ] **Eigenes Projekt** – Workshop-Muster auf deinen eigenen Anwendungsfall angewendet

---

## 🤝 Mitwirken

Einen Fehler gefunden oder einen Vorschlag? Beiträge sind willkommen!

- **Fehler melden**: [GitHub Issues](https://github.com/microsoft/edgeai-for-beginners/issues)
- **Verbesserungen vorschlagen**: [GitHub-Diskussionen](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **Pull Requests einreichen**: Folge [Richtlinien für Beiträge](../../AGENTS.md)

---

## 📄 Lizenz

Dieser Workshop ist Teil des Repositorys [EdgeAI für Einsteiger](https://github.com/microsoft/edgeai-for-beginners) und steht unter der [MIT-Lizenz](../../../../LICENSE).

---

**Bereit, Edge-AI-Anwendungen für den Produktionseinsatz zu entwickeln?**  
**Beginne mit [Sitzung 01: Chat-Einrichtung](./session01_chat_bootstrap.ipynb) →**

---

*Zuletzt aktualisiert: 8. Oktober 2025 | Workshop-Version: 2.0*

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->