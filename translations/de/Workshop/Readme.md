# EdgeAI für Einsteiger – Workshop

> **Praxisorientierter Lernpfad zur Entwicklung produktionsreifer Edge-AI-Anwendungen**
>
> Meistern Sie die lokale Bereitstellung von KI mit Microsoft Foundry Local – von der ersten Chat-Vervollständigung bis zur Orchestrierung mehrerer Agenten in 6 aufeinander aufbauenden Sitzungen.

---

## 🎯 Einführung

Willkommen beim **EdgeAI für Einsteiger-Workshop** – Ihrem praxisorientierten Leitfaden zur Entwicklung intelligenter Anwendungen, die vollständig auf lokaler Hardware ausgeführt werden. Dieser Workshop macht aus theoretischen Edge-AI-Konzepten praktische Fähigkeiten: In zunehmend anspruchsvollen Übungen lernen Sie Microsoft Foundry Local und Small Language Models kennen (SLMs).

### Warum dieser Workshop?

**Die Edge-AI-Revolution ist da**

Organisationen weltweit wechseln aus drei wichtigen Gründen von cloudabhängiger KI zum Edge Computing:

1. **Datenschutz und Compliance** – Verarbeiten Sie sensible Daten lokal, ohne sie in die Cloud zu übertragen (HIPAA, DSGVO, Finanzvorschriften)
2. **Leistung** – Eliminieren Sie Netzwerklatenz (50–500 ms lokal gegenüber 500–2000 ms für den Roundtrip über die Cloud)
3. **Kostenkontrolle** – Entfallen Sie Kosten pro API-Token und skalieren Sie ohne Cloud-Ausgaben

**Doch Edge-KI funktioniert anders**

Der lokale Betrieb von KI erfordert neue Kompetenzen:
- Modellauswahl und Optimierung bei begrenzten Ressourcen
- Verwaltung lokaler Dienste und Hardwarebeschleunigung
- Prompt Engineering für kleinere Modelle
- Muster für die Bereitstellung auf Edge-Geräten

**Dieser Workshop vermittelt diese Kompetenzen**

In sechs fokussierten Sitzungen entwickeln Sie sich von einem einfachen lokalen Chat-Beispiel hin zu Modellvergleichen, Retrieval und Multi-Agent-Mustern. Wählen Sie je nach Setup und verfügbarer Zeit optionale Übungen aus.

---

## 📚 Lernziele

Nach Abschluss dieses Workshops können Sie:

### Kernkompetenzen
1. **Lokale KI-Dienste bereitstellen und verwalten**
   - Microsoft Foundry Local installieren und konfigurieren
   - Geeignete Modelle für die Edge-Bereitstellung auswählen
   - Den Lebenszyklus von Modellen verwalten (herunterladen, laden, zwischenspeichern)
   - Ressourcenverbrauch überwachen und Leistung optimieren

2. **KI-gestützte Anwendungen entwickeln**
   - OpenAI-kompatible Chat-Vervollständigungen lokal implementieren
   - Effektive Prompts für Small Language Models entwickeln
   - Streaming-Antworten für eine bessere UX verarbeiten
   - Lokale Modelle in bestehende Anwendungen integrieren

3. **RAG-Systeme erstellen (Retrieval Augmented Generation) Systeme**
   - Semantische Suche mit Embeddings erstellen
   - LLM-Antworten mit domänenspezifischem Wissen fundieren
   - Die RAG-Qualität anhand branchenüblicher Metriken bewerten
   - Vom Prototyp zur Produktion skalieren

4. **Modellleistung optimieren**
   - Mehrere Modelle für Ihren Anwendungsfall benchmarken
   - Latenz, Durchsatz und Zeit bis zum ersten Token messen
   - Optimale Modelle nach Geschwindigkeit/und Qualität abwägen
   - Abwägungen zwischen SLMs und LLMs in realen Szenarien vergleichen

5. **Multi-Agent-Systeme orchestrieren**
   - Spezialisierte Agenten für unterschiedliche Aufgaben entwerfen
   - Agentenspeicher und Kontextverwaltung implementieren
   - Agenten in komplexen Workflows koordinieren
   - Anfragen intelligent über mehrere Modelle verteilen

6. **Produktionsreife Lösungen bereitstellen**
   - Fehlerbehandlung und Wiederholungslogik implementieren
   - Tokenverbrauch und Systemressourcen überwachen
   - Skalierbare Architekturen mit „Model-as-Tools“-Mustern entwickeln
   - Migrationspfade von Edge zu Hybrid planen (Edge + Cloud)

---

## 🎓 Lernergebnisse

### Was Sie entwickeln werden

Am Ende dieses Workshops haben Sie Folgendes erstellt:

| Sitzung | Ergebnis | Nachgewiesene Fähigkeiten |
|---------|-------------|---------------------|
| **1** | Chat-Anwendung mit Streaming | Diensteinrichtung, einfache Vervollständigungen, Streaming-UX |
| **2** | RAG-System mit Evaluierung | Embeddings, semantische Suche, Qualitätsmetriken |
| **3** | Benchmark-Suite für mehrere Modelle | Leistungsmessung, Modellvergleich |
| **4** | SLM- und LLM-Vergleich | Analyse von Kompromissen, Optimierungsstrategien |
| **5** | Multi-Agent-Orchestrator | Agentendesign, Speicherverwaltung, Koordination |
| **6** | Intelligentes Routing-System | Absichtserkennung, Modellauswahl, Skalierbarkeit |

### Kompetenzmatrix

| Kompetenzniveau | Sitzung 1–2 | Sitzung 3–4 | Sitzung 5–6 |
|-------------|-------------|-------------|-------------|
| **Anfänger** | ✅ Einrichtung und Grundlagen | ⚠️ Anspruchsvoll | ❌ Zu fortgeschritten |
| **Fortgeschritten** | ✅ Kurze Wiederholung | ✅ Zentrale Lerninhalte | ⚠️ Erweiterungsziele |
| **Experte** | ✅ Schnell durcharbeiten | ✅ Vertiefung | ✅ Produktionsmuster |

### Berufsrelevante Fähigkeiten

**Nach diesem Workshop sind Sie darauf vorbereitet,:**

✅ **datenschutzorientierte Anwendungen zu entwickeln**
- Gesundheitsanwendungen, die PHI verarbeiten/PII lokal
- Finanzdienstleistungen mit Compliance-Anforderungen
- Behördensysteme mit Anforderungen an die Datensouveränität

✅ **Für Edge-Umgebungen optimieren**
- IoT-Geräte mit begrenzten Ressourcen
- Offline-First-Mobilanwendungen
- Echtzeitsysteme mit geringer Latenz

✅ **Intelligente Architekturen entwerfen**
- Multi-Agent-Systeme für komplexe Workflows
- Hybride Edge-Cloud-Bereitstellungen
- Kostenoptimierte KI-Infrastruktur

✅ **Edge-AI-Initiativen leiten**
- Die Umsetzbarkeit von Edge AI für Projekte bewerten
- Geeignete Modelle und Frameworks auswählen
- Skalierbare lokale KI-Lösungen architektonisch entwerfen

---

## 🗺️ Workshop-Aufbau

### Sitzungsübersicht (6 Sitzungen × 30 Minuten = 3 Stunden)

| Sitzung | Thema | Schwerpunkt | Dauer |
|---------|-------|-------|----------|
| **1** | Erste Schritte mit Foundry Local | Installation, Überprüfung, erste Vervollständigungen | 30 Min. |
| **2** | KI-Lösungen mit RAG entwickeln | Prompt Engineering, Embeddings, Evaluierung | 30 Min. |
| **3** | Open-Source-Modelle | Modellentdeckung, Benchmarking, Auswahl | 30 Min. |
| **4** | Spitzenmodelle | SLM und LLM, Optimierung, Frameworks | 30 Min. |
| **5** | KI-gestützte Agenten | Agentendesign, Orchestrierung, Speicher | 30 Min. |
| **6** | Modelle als Werkzeuge | Routing, Verkettung, Skalierungsstrategien | 30 Min. |

---

## 🚀 Schnellstart

### Voraussetzungen

**Systemanforderungen:**
- **Betriebssystem**: Windows 10/11, macOS 11+ oder Linux (Ubuntu 20.04+)
- **RAM**: Mindestens 8 GB, empfohlen 16 GB oder mehr
- **Speicherplatz**: Mindestens 10 GB freier Speicherplatz für Modelle
- **CPU**: Moderner Prozessor mit AVX2-Unterstützung
- **GPU** (optional): CUDA-kompatibel oder Qualcomm-NPU zur Beschleunigung

**Softwareanforderungen:**
- **Python 3.11+** ([Herunterladen](https://www.python.org/downloads/))
- **Microsoft Foundry Local** ([Installationsanleitung](#1-install-foundry-local))
- **Git** ([Herunterladen](https://git-scm.com/downloads))
- **Visual Studio Code** (empfohlen) ([Herunterladen](https://code.visualstudio.com/))

### Einrichtung in 3 Schritten

#### 1. Foundry Local installieren

**Windows:**
```powershell
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Installation überprüfen:**
```bash
foundry --version
foundry server status
```

**Starten Sie Foundry Local für dieses Beispiel mit einem expliziten Port**

```bash
# Choose a port for this example; Foundry Local may otherwise use a dynamic port.
foundry server start --port 58123

# Or use a different port
foundry server start --port 58000
```

**Überprüfen, ob es funktioniert:**
```bash
# Check service status
foundry server status

# Test the endpoint
curl http://127.0.0.1:58123/v1/models
```
**Verfügbare Modelle finden**
Um zu sehen, welche Modelle in Ihrer Foundry-Local-Instanz verfügbar sind, können Sie den Modelle-Endpunkt abfragen:

```bash
# cmd/bash/powershell
foundry model list
```

Web-Endpunkt verwenden 

```bash
# Windows PowerShell
powershell -Command "Invoke-RestMethod -Uri 'http://127.0.0.1:58123/v1/models' -Method Get"

# Or using curl (if available)
curl http://127.0.0.1:58123/v1/models
```

#### 2. Repository klonen und Abhängigkeiten installieren

```bash
# Clone repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners/Workshop

# Create virtual environment
python -m venv .venv

# Activate virtual environment
# Windows:
.\.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

#### 3. Erstes Beispiel ausführen

```bash
# Start Foundry Local and load a model
foundry run phi-4-mini

# Run the chat bootstrap sample
cd samples
python -m session01.chat_bootstrap "What is edge AI?"
```

**✅ Erfolg!** Sie sollten eine Streaming-Antwort zu Edge AI sehen.

---

## 📦 Workshop-Ressourcen

### Python-Beispiele

Aufeinander aufbauende praktische Beispiele, die jedes Konzept veranschaulichen:

| Sitzung | Beispiel | Beschreibung | Laufzeit |
|---------|--------|-------------|----------|
| 1 | [`chat_bootstrap.py`](../../../Workshop/samples/session01/chat_bootstrap.py) | Einfacher Chat und Streaming | ~30 s |
| 2 | [`rag_pipeline.py`](../../../Workshop/samples/session02/rag_pipeline.py) | RAG mit Embeddings | ~45 s |
| 2 | [`rag_eval_ragas.py`](../../../Workshop/samples/session02/rag_eval_ragas.py) | Evaluierung der RAG-Qualität | ~60 s |
| 3 | [`benchmark_oss_models.py`](../../../Workshop/samples/session03/benchmark_oss_models.py) | Benchmarking mehrerer Modelle | ~2–3 Min. |
| 4 | [`model_compare.py`](../../../Workshop/samples/session04/model_compare.py) | Vergleich von SLM und LLM | ~45 s |
| 5 | [`agents_orchestrator.py`](../../../Workshop/samples/session05/agents_orchestrator.py) | Multi-Agent-System | ~60 s |
| 6 | [`models_router.py`](../../../Workshop/samples/session06/models_router.py) | Absichtsbasierte Weiterleitung | ~45 s |
| 6 | [`models_pipeline.py`](../../../Workshop/samples/session06/models_pipeline.py) | Mehrstufige Pipeline | ~60 s |

### Jupyter-Notebooks

Interaktive Erkundung mit Erläuterungen und Visualisierungen:

| Sitzung | Notebook | Beschreibung | Schwierigkeitsgrad |
|---------|----------|-------------|------------|
| 1 | [`session01_chat_bootstrap.ipynb`](./notebooks/session01_chat_bootstrap.ipynb) | Chat-Grundlagen und Streaming | ⭐ Anfänger |
| 2 | [`session02_rag_pipeline.ipynb`](./notebooks/session02_rag_pipeline.ipynb) | RAG-System entwickeln | ⭐⭐ Fortgeschritten |
| 2 | [`session02_rag_eval_ragas.ipynb`](./notebooks/session02_rag_eval_ragas.ipynb) | RAG-Qualität bewerten | ⭐⭐ Fortgeschritten |
| 3 | [`session03_benchmark_oss_models.ipynb`](./notebooks/session03_benchmark_oss_models.ipynb) | Modell-Benchmarking | ⭐⭐ Fortgeschritten |
| 4 | [`session04_model_compare.ipynb`](./notebooks/session04_model_compare.ipynb) | Modelle vergleichen | ⭐⭐ Fortgeschritten |
| 5 | [`session05_agents_orchestrator.ipynb`](./notebooks/session05_agents_orchestrator.ipynb) | Agentenorchestrierung | ⭐⭐⭐ Experte |
| 6 | [`session06_models_router.ipynb`](./notebooks/session06_models_router.ipynb) | Absichtsbasiertes Routing | ⭐⭐⭐ Experte |
| 6 | [`session06_models_pipeline.ipynb`](./notebooks/session06_models_pipeline.ipynb) | Pipeline-Orchestrierung | ⭐⭐⭐ Experte |

### Dokumentation

Umfassende Anleitungen und Referenzen:

| Dokument | Beschreibung | Verwendung |
|----------|-------------|----------|
| [QUICK_START.md](./QUICK_START.md) | Anleitung für den schnellen Einstieg | Erste Schritte von Grund auf |
| [QUICK_REFERENCE.md](./QUICK_REFERENCE.md) | Spickzettel zu Befehlen und APIs | Wenn Sie schnelle Antworten benötigen |
| [FOUNDRY_SDK_QUICKREF.md](./FOUNDRY_SDK_QUICKREF.md) | SDK-Muster und Beispiele | Beim Schreiben von Code |
| [ENV_CONFIGURATION.md](./ENV_CONFIGURATION.md) | Leitfaden zu Umgebungsvariablen | Beim Konfigurieren von Beispielen |
| [notebooks/TROUBLESHOOTING.md](./notebooks/TROUBLESHOOTING.md) | Häufige Probleme und Lösungen | Bei der Fehlersuche |

---

## 🎓 Empfehlungen für den Lernpfad

### Für Anfänger (3–4 Stunden)
1. ✅ Sitzung 1: Erste Schritte (Konzentrieren Sie sich auf Einrichtung und einfachen Chat)
2. ✅ Sitzung 2: RAG-Grundlagen (Lassen Sie die Evaluierung zunächst aus)
3. ✅ Sitzung 3: Einfaches Benchmarking (Nur 2 Modelle)
4. ⏭️ Sitzungen 4–6 zunächst überspringen
5. 🔄 Kehren Sie nach der Entwicklung Ihrer ersten Anwendung zu den Sitzungen 4–6 zurück

### Für Entwickler mit mittlerer Erfahrung (3 Stunden)
1. ⚡ Sitzung 1: Schnelle Überprüfung der Einrichtung
2. ✅ Sitzung 2: Vollständige RAG-Pipeline mit Evaluierung
3. ✅ Vollständige Benchmark-Suite
4. ✅ Sitzung 4: Modelloptimierung
5. ✅ Sitzungen 5–6: Schwerpunkt auf Architekturmuster

### Für erfahrene Praktiker (2–3 Stunden)
1. ⚡ Sitzungen 1–3: Kurze Wiederholung und Überprüfung
2. ✅ Sitzung 4: Vertiefte Optimierung
3. ✅ Sitzung 5: Multi-Agent-Architektur
4. ✅ Sitzung 6: Produktionsmuster und Skalierung
5. 🚀 Erweitern: Entwickeln Sie eigene Routing-Logik und hybride Bereitstellungen

---

## Workshop-Sitzungspaket (Kompakte 30-Minuten-Labs)

Wenn Sie dem komprimierten Workshop-Format mit 6 Sitzungen folgen, nutzen Sie diese speziellen Leitfäden (jeder davon entspricht den umfassenderen Moduldokumenten oben und ergänzt sie):

| Workshop-Sitzung | Leitfaden | Thematischer Schwerpunkt |
|------------------|-------|------------|
| 1 | [Session01-GettingStartedFoundryLocal](./Session01-GettingStartedFoundryLocal.md) | Installation, Überprüfung, phi und GPT-OSS-20B ausführen, Beschleunigung |
| 2 | [Session02-BuildAISolutionsRAG](./Session02-BuildAISolutionsRAG.md) | Prompt Engineering, RAG-Muster, Fundierung mit CSV- und Dokumentdaten, Migration |
| 3 | [Session03-OpenSourceModels](./Session03-OpenSourceModels.md) | Hugging-Face-Integration, Benchmarking, Modellauswahl |
| 4 | [Session04-CuttingEdgeModels](./Session04-CuttingEdgeModels.md) | SLM und LLM, WebGPU, Chainlit-RAG, ONNX-Beschleunigung |
| 5 | [Session05-AIPoweredAgents](./Session05-AIPoweredAgents.md) | Agentenrollen, Speicher, Werkzeuge, Orchestrierung |
| 6 | [Session06-ModelsAsTools](./Session06-ModelsAsTools.md) | Routing, Verkettung, Skalierungspfad zu Azure |

Jede Sitzungsdatei enthält: Abstract, Lernziele, einen 30-minütigen Demo-Ablauf, ein Starterprojekt, eine Validierungscheckliste, Tipps zur Fehlerbehebung und Verweise auf das offizielle Foundry Local Python SDK.

### Beispielskripte

Workshop-Abhängigkeiten installieren (Windows):

```powershell
cd Workshop
py -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
```

macOS / Linux:

```bash
cd Workshop
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Wenn der Foundry Local-Dienst auf einem anderen (Windows) Rechner oder einer VM als auf macOS ausgeführt wird, exportieren Sie den Endpunkt:

```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

| Sitzung | Skript(e) | Beschreibung |
|---------|-----------|-------------|
| 1 | `samples/session01/chat_bootstrap.py` | Dienst initialisieren und Streaming-Chat |
| 2 | `samples/session02/rag_pipeline.py` | Minimales RAG (In-Memory-Embeddings) |
|   | `samples/session02/rag_eval_ragas.py` | RAG-Evaluierung mit ragas-Metriken |
| 3 | `samples/session03/benchmark_oss_models.py` | Latenz- und Durchsatz-Benchmarking mehrerer Modelle |
| 4 | `samples/session04/model_compare.py` | SLM- und LLM-Vergleich (Latenz und Beispielausgabe) |
| 5 | `samples/session05/agents_orchestrator.py` | Zwei-Agenten-Pipeline: Recherche → Redaktion |
| 6 | `samples/session06/models_router.py` | Demo für intentbasiertes Routing |
|   | `samples/session06/models_pipeline.py` | Mehrstufige Planung/Ausführen/Verfeinerungskette |

### Umgebungsvariablen (In allen Beispielen gemeinsam)

| Variable | Zweck | Beispiel |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | Standardalias für ein einzelnes Modell in einfachen Beispielen | `qwen3-0.6b` |
| `SLM_ALIAS` / `LLM_ALIAS` | Explizites SLM im Vergleich zu einem größeren Modell | `qwen3-0.6b` / `qwen2.5-7b` |
| `BENCH_MODELS` | Kommagetrennte Liste von Aliasen für das Benchmarking | `qwen2.5-0.5b,mistral-7b-v0.2` |
| `BENCH_ROUNDS` | Benchmark-Wiederholungen pro Modell | `3` |
| `BENCH_PROMPT` | Beim Benchmarking verwendeter Prompt | `Explain retrieval augmented generation briefly.` |
| `EMBED_MODEL` | Sentence-Transformers-Embedding-Modell | `sentence-transformers/all-MiniLM-L6-v2` |
| `RAG_QUESTION` | Testabfrage für die RAG-Pipeline überschreiben | `Why use RAG with local inference?` |
| `AGENT_QUESTION` | Abfrage für die Agenten-Pipeline überschreiben | `Explain why edge AI matters for compliance.` |
| `AGENT_MODEL_PRIMARY` | Modellalias für den Recherche-Agenten | `qwen3-0.6b` |
| `AGENT_MODEL_EDITOR` | Modellalias für den Redaktions-Agenten (kann abweichen) | `gpt-oss-20b` |
| `SHOW_USAGE` | Wenn `1`, wird die Token-Nutzung pro Completion ausgegeben | `1` |
| `RETRY_ON_FAIL` | Wenn `1`, wird bei vorübergehenden Chat-Fehlern einmal erneut versucht | `1` |
| `RETRY_BACKOFF` | Sekunden bis zum erneuten Versuch | `1.0` |

Wenn eine Variable nicht festgelegt ist, greifen die Skripte auf sinnvolle Standardwerte zurück. Für Demos mit nur einem Modell benötigen Sie normalerweise nur `FOUNDRY_LOCAL_ALIAS`.

### Hilfsmodul

Alle Beispiele verwenden jetzt einen gemeinsamen Helfer `samples/workshop_utils.py` mit folgenden Funktionen:

* Zwischengespeicherte `FoundryLocalManager` + Erstellung eines OpenAI-Clients
* `chat_once()` Helfer mit optionalem erneuten Versuch und Ausgabe der Nutzung
* Einfache Berichterstattung zur Token-Nutzung (aktivieren über `SHOW_USAGE=1`)

Dadurch werden Duplikate vermieden und bewährte Methoden für die effiziente Orchestrierung lokaler Modelle veranschaulicht.

## Optionale Erweiterungen (Sitzungsübergreifend)

| Thema | Erweiterung | Sitzungen | Umgebungsvariable / Umschalter |
|-------|-------------|----------|--------------|
| Determinismus | Feste Temperatur und stabile Prompt-Sätze | 1–6 | Festlegen `temperature=0`, `top_p=1` |
| Transparenz der Token-Nutzung | Vermittlung konstanter Kosten/und Effizienz | 1–6 | `SHOW_USAGE=1` |
| Streaming des ersten Tokens | Metrik für wahrgenommene Latenz | 1,3,4,6 | `BENCH_STREAM=1` (Benchmark) |
| Wiederholungsstabilität | Bewältigt vorübergehende Verzögerungen beim Kaltstart | Alle | `RETRY_ON_FAIL=1` + `RETRY_BACKOFF` |
| Agenten mit mehreren Modellen | Spezialisierung durch unterschiedliche Rollen | 5 | `AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR` |
| Adaptives Routing | Heuristiken zu Intention und Kosten | 6 | Router um Eskalationslogik erweitern |
| Vektorspeicher | Langfristiger semantischer Abruf | 2,5,6 | FAISS integrieren/Chroma-Embedding-Index |
| Trace-Export | Auditierung und Evaluierung | 2,5,6 | JSON-Zeilen für jeden Schritt anhängen |
| Qualitätsrubriken | Qualitative Nachverfolgung | 3–6 | Sekundäre Bewertungs-Prompts |
| Smoke-Tests | Schnelle Validierung vor dem Workshop | Alle | `python Workshop/tests/smoke.py` |

### Deterministischer Schnellstart

```powershell
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
python Workshop\tests\smoke.py
```

Bei wiederholter Eingabe identischer Daten sind stabile Token-Zahlen zu erwarten.

### RAG-Evaluierung (Sitzung 2)

Verwenden Sie `rag_eval_ragas.py` zum Berechnen von Antwortrelevanz, Faktentreue und Kontextpräzision anhand eines kleinen synthetischen Datensatzes:

```powershell
cd Workshop/samples
python -m session02.rag_eval_ragas
```

Erweitern Sie dies, indem Sie eine größere JSONL-Datei mit Fragen, Kontexten und Referenzantworten bereitstellen und sie anschließend in ein Hugging Face `Dataset`.

## Anhang zur Genauigkeit von CLI-Befehlen

Der Workshop verwendet bewusst ausschließlich aktuell dokumentierte / stabile Foundry Local-CLI-Befehle.

### Verwendete stabile Befehle

| Kategorie | Befehl | Zweck |
|----------|---------|---------|
| Kern | `foundry --version` | Installierte Version anzeigen |
| Dienst | `foundry server start` | Lokalen Dienst starten (falls nicht automatisch gestartet) |
| Dienst | `foundry server status` | Dienststatus anzeigen |
| Modelle | `foundry model list` | Katalog auflisten / verfügbare Modelle |
| Modelle | `foundry model download <alias>` | Modellgewichte in den Cache herunterladen |
| Modelle | `foundry run <alias>` | Ein Modell ausführen; die CLI lädt es bei Bedarf herunter |
| Modelle | `foundry model unload <alias>` | Ein Modell aus dem Speicher entladen |
| Modelle | `foundry complete <model> "<prompt>"` | Einen einmaligen Prompt senden |
| Dienst | `foundry server stop` | Foundry Local-Server stoppen |
| Cache | `foundry cache remove <alias>` | Ein zwischengespeichertes Modell entfernen |
| Cache | `foundry cache list` | Zwischengespeicherte (heruntergeladene) Modelle auflisten |

### Muster für einmalige Prompts

Verwenden Sie anstelle eines veralteten `model chat` Unterbefehls Folgendes:

```powershell
foundry complete <alias> "Your question here"
```

Damit wird ein einzelner Prompt ausgeführt/und anschließend der Antwortzyklus beendet.

### Entfernte / Zu vermeidende Muster

| Veraltet / Nicht dokumentiert | Ersatz / Empfehlung |
|---------------------------|------------------------|
| `foundry model chat <model> "..."` | `foundry complete <model> "..."` |
| `foundry model list --running` | Verwenden Sie einfaches `foundry model list` |
| `foundry model list --cached` | Verwenden Sie `foundry cache list` |
| `foundry model stats <model>` | Verwenden Sie ein Benchmark-Python-Skript und Betriebssystemwerkzeuge (Task-Manager / `nvidia-smi`) |
| `foundry model benchmark ...` | `samples/session03/benchmark_oss_models.py` |

### Benchmarking und Telemetrie

- Latenz, p95, Tokens/Sek.: `samples/session03/benchmark_oss_models.py`
- Latenz bis zum ersten Token (Streaming): festlegen `BENCH_STREAM=1`
- Ressourcennutzung: Betriebssystem-Monitore (Task-Manager, Aktivitätsanzeige, `nvidia-smi`).

Sobald sich neue CLI-Telemetriebefehle im Upstream stabilisiert haben, können sie mit minimalen Änderungen an den Sitzungs-Markdown-Dateien integriert werden.

### Automatisierte Lint-Prüfung

Ein automatischer Linter verhindert, dass veraltete CLI-Muster in eingerückten Codeblöcken von Markdown-Dateien erneut eingeführt werden:

Skript: `Workshop/scripts/lint_markdown_cli.py`

Veraltete Muster sind innerhalb von Codeblöcken gesperrt.

Empfohlene Alternativen:
| Veraltet | Ersatz |
|------------|-------------|
| `foundry model chat <a> "..."` | `foundry complete <a> "..."` |
| `model list --running` | `model list` |
| `model list --cached` | `cache list` |
| `model stats` | Benchmark-Skript + Systemwerkzeuge |
| `model benchmark` | `samples/session03/benchmark_oss_models.py` |
| `model list --available` | `model list` |

Lokal ausführen:
```powershell
python Workshop\scripts\lint_markdown_cli.py --verbose
```

GitHub-Aktion: `.github/workflows/markdown-cli-lint.yml` wird bei jedem Push und Pull Request ausgeführt.

Optionaler Pre-Commit-Hook:
```bash
echo "python Workshop/scripts/lint_markdown_cli.py" > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```

## Schnellübersicht zur Migration von CLI zu SDK

| Aufgabe | CLI-Einzeiler | SDK (Python) Entsprechung | Hinweise |
|------|---------------|-------------------------|-------|
| Ein Modell einmal ausführen (Prompt) | `foundry complete qwen3-0.6b "Hello"` | Initialisieren `FoundryLocalManager` mit `Configuration`, verwenden `manager.catalog.get_model("qwen3-0.6b")`, herunterladen/laden, aufrufen `manager.start_web_service()`und anschließend verwenden `manager.urls[0] + "/v1"` | Singleton des SDK 2.5.0 und optionales Webdienst-Muster |
| Herunterladen (Cache) Modell | `foundry model download qwen2.5-0.5b` | `model = manager.catalog.get_model("qwen2.5-0.5b"); model.download()` | Modell im SDK-Katalog auflösen |
| Katalog auflisten | `foundry model list` | `# use manager for each alias or maintain known list` | Die CLI fasst Einträge zusammen; das SDK instanziiert derzeit jeden Alias einzeln |
| Zwischengespeicherte Modelle auflisten | `foundry cache list` | Mit der Foundry Local-CLI heruntergeladene Modelle überprüfen | SDK 2.5.0 verwaltet Modelle über den Katalog |
| Endpunkt-URL abrufen | (implizit) | `manager.urls[0] + "/v1"` | Erfordert die Konfiguration des optionalen Webdienstes |
| Ein Modell vorwärmen | `foundry run <alias>` dann erster Prompt | `chat_once(alias, messages=[...])` (Hilfsprogramm) | Hilfsprogramme bewältigen das Aufwärmen nach anfänglicher Kaltstartlatenz |
| Latenz messen | `python -m session03.benchmark_oss_models` | `import benchmark_oss_models` (oder neues Exportskript) | Für konsistente Metriken das Skript bevorzugen |
| Stoppen / Modell entladen | `foundry model unload <alias>` | (Nicht verfügbar – Dienstprozess neu starten / Prozess) | Für den Workshop-Ablauf normalerweise nicht erforderlich |
| Token-Nutzung abrufen | (Ausgabe anzeigen) | `resp.usage.total_tokens` | Wird bereitgestellt, wenn das Backend ein Nutzungsobjekt zurückgibt |

## Benchmark-Markdown-Export

Verwenden Sie das Skript `Workshop/scripts/export_benchmark_markdown.py` um einen neuen Benchmark auszuführen (dieselbe Logik wie `samples/session03/benchmark_oss_models.py`) und eine GitHub-freundliche Markdown-Tabelle sowie unverarbeitetes JSON auszugeben.

### Beispiel

```powershell
python Workshop\scripts\export_benchmark_markdown.py --models "qwen2.5-0.5b,mistral-7b-v0.2" --prompt "Explain retrieval augmented generation briefly." --rounds 3 --output benchmark_report.md
```

Generierte Dateien:
| Datei | Inhalt |
|------|----------|
| `benchmark_report.md` | Markdown-Tabelle + Hinweise zur Interpretation |
| `benchmark_report.json` | Array mit Rohmetriken (zum Vergleichen / zur Trendverfolgung) |

Legen Sie `BENCH_STREAM=1` in der Umgebung fest, um, sofern unterstützt, die Latenz bis zum ersten Token einzubeziehen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->