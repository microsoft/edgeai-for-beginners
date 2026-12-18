# Sitzung 6: Foundry Local – Modelle als Tools

## Zusammenfassung

Betrachten Sie Modelle als kombinierbare Tools innerhalb einer lokalen KI-Betriebsschicht. In dieser Sitzung erfahren Sie, wie Sie mehrere spezialisierte SLM-/und LLM-Aufrufe verketten, Aufgaben gezielt weiterleiten und Anwendungen eine einheitliche SDK-Schnittstelle bereitstellen. Sie erstellen einen schlanken Modell-Router mit Aufgabenplaner, integrieren ihn in ein App-Skript und skizzieren den Skalierungspfad zu Azure AI Foundry für Produktions-Workloads.

## Lernziele

- **Konzeptualisieren** Modelle als atomare Tools mit deklarierten Fähigkeiten
- **Weiterleiten** von Anfragen anhand der Absicht / und heuristischer Bewertung
- **Verketten** von Ausgaben über mehrstufige Aufgaben hinweg (zerlegen → lösen → verfeinern)
- **Integrieren** einer einheitlichen Client-API für nachgelagerte Anwendungen
- **Skalierungs-** design für die Cloud (derselbe OpenAI-kompatible Vertrag)

## Voraussetzungen

- Sitzungen 1–5 abgeschlossen
- Mehrere lokale Modelle im Cache (z. B. `phi-4-mini`, `qwen2.5-coder-0.5b`, `qwen2.5-0.5b`)

### Plattformübergreifender Umgebungs-Schnipsel

Windows PowerShell:
```powershell
py -m venv .venv
 .\.venv\Scripts\Activate.ps1
pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

macOS / Linux:
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

Remote-/Zugriff auf den VM-Dienst von macOS aus:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## Demo-Ablauf (30 Min.)

### 1. Deklaration der Tool-Fähigkeiten (5 Min.)

Erstellen `samples/06-tools/models_catalog.py`:

```python
CATALOG = {
  "phi-4-mini": {
    "capabilities": ["general", "reasoning", "summarize"],
    "priority": 2
  },
  "qwen2.5-coder-0.5b": {
    "capabilities": ["code", "refactor", "explain_code"],
    "priority": 1
  },
  "qwen2.5-0.5b": {
    "capabilities": ["fast", "classification", "lightweight"],
    "priority": 3
  }
}
```

### 2. Erkennung und Weiterleitung nach Absicht (8 Min.)

Erstellen `samples/06-tools/router.py`:

```python
#!/usr/bin/env python3
"""Model-as-tool router using Foundry Local OpenAI-compatible endpoint."""
from openai import OpenAI
from models_catalog import CATALOG
import re

client = OpenAI(base_url="http://localhost:<port>/v1", api_key="not-needed")

INTENT_RULES = [
  (re.compile(r"code|function|refactor|bug|optimi", re.I), "code"),
  (re.compile(r"summari|abstract|tl;dr", re.I), "summarize"),
  (re.compile(r"classif|label|category", re.I), "classification"),
]

def detect_intent(prompt: str) -> str:
    for pat, intent in INTENT_RULES:
        if pat.search(prompt):
            return intent
    return "general"

def select_model(intent: str) -> str:
    # Score catalog: capability match first, then priority
    scored = []
    for name, meta in CATALOG.items():
        caps = meta["capabilities"]
        match = intent in caps
        scored.append((name, match, meta["priority"]))
    # Sort: match True first, then lowest priority value
    scored.sort(key=lambda t: (not t[1], t[2]))
    return scored[0][0]

def run(prompt: str):
    intent = detect_intent(prompt)
    model = select_model(intent)
    messages = [{"role": "user", "content": prompt}]
    max_tokens = 400
    if "qwen3" in model.casefold():
        # Ask Qwen3 for a direct answer and leave room for visible text.
        messages[0]["content"] += "\n/no_think"
        max_tokens = max(max_tokens, 512)

    resp = client.chat.completions.create(
        model=model,
        messages=messages,
        max_tokens=max_tokens,
        temperature=0.5
    )
    choice = resp.choices[0]
    output = choice.message.content or ""
    if choice.finish_reason == "length":
        print("[WARN] The response may be incomplete because it reached its output limit.")
    elif not output.strip():
        print("[WARN] The model returned no visible answer.")
    return {"intent": intent, "model": model, "output": output}

if __name__ == "__main__":
    tests = [
        "Refactor this Python function for readability",
        "Summarize the importance of local AI governance",
        "Classify this feedback: 'The UI is slow and confusing'"
    ]
    for t in tests:
        r = run(t)
        print(f"Prompt: {t}\nModel: {r['model']} (intent={r['intent']})\nOutput: {r['output'][:160]}...\n")
```

### 3. Verkettung mehrstufiger Aufgaben (7 Min.)

Erstellen `samples/06-tools/pipeline.py`:

```python
#!/usr/bin/env python3
"""Multi-step pipeline: plan -> solve -> refine using specialized models."""
from openai import OpenAI
from router import detect_intent, select_model

client = OpenAI(base_url="http://localhost:<port>/v1", api_key="not-needed")

def chat(model, content, temp=0.4):
    r = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": content}],
        max_tokens=350,
        temperature=temp
    )
    return r.choices[0].message.content

def pipeline(task: str):
    plan_model = select_model("general")
    plan = chat(plan_model, f"Break the task into 3 ordered steps. Task: {task}")
    steps = [s for s in plan.split('\n') if s.strip()][:3]
    outputs = []
    for step in steps:
        intent = detect_intent(step)
        model = select_model(intent)
        out = chat(model, step)
        outputs.append((step, model, out))
    refine_model = select_model("summarize")
    combined = '\n'.join(o[2] for o in outputs)
    refined = chat(refine_model, f"Condense results into a cohesive answer:\n{combined}")
    return {"plan": plan, "steps": outputs, "final": refined}

if __name__ == '__main__':
    result = pipeline("Generate a refactored version of a slow Python loop and summarize performance gains.")
    print("PLAN:\n", result['plan'])
    print("FINAL:\n", result['final'][:400])
```

### 4. Starterprojekt: Anpassen `06-models-as-tools` (5 Min.)

Verbesserungen:
- Streaming von Tokens hinzufügen (schrittweise UI-Aktualisierung)
- Konfidenzbewertung hinzufügen: lexikalische Überschneidung oder Prompt-Rubrik
- Trace als JSON exportieren (Absicht → Modell → Latenz → Tokenverbrauch)
- Cache-Wiederverwendung für wiederholte Teilschritte implementieren

### 5. Skalierungspfad zu Azure (5 Min.)

| Ebene | Lokal (Foundry) | Cloud (Azure AI Foundry) | Übergangsstrategie |
|-------|-----------------|--------------------------|---------------------|
| Weiterleitung | Heuristik in Python | Dauerhafter Microservice | Als Container bereitstellen und API deployen |
| Modelle | SLMs im Cache | Verwaltete Bereitstellungen | Lokale Namen Bereitstellungs-IDs zuordnen |
| Beobachtbarkeit | CLI-Statistiken/manuell | Zentrale Protokollierung und Metriken | Strukturierte Trace-Ereignisse hinzufügen |
| Sicherheit | Nur lokaler Host | Azure-Authentifizierung / Netzwerk | Key Vault für Geheimnisse einführen |
| Kosten | Geräteressourcen | Nutzungsabhängige Abrechnung | Budgetgrenzen hinzufügen |

## Validierungscheckliste

```powershell
foundry run phi-4-mini
foundry run qwen2.5-coder-0.5b
python samples/06-tools/router.py
python samples/06-tools/pipeline.py
```

Erwarten Sie eine Modellauswahl anhand der Absicht und eine abschließend verfeinerte Ausgabe.

## Fehlerbehebung

| Problem | Ursache | Lösung |
|---------|-------|-----|
| Alle Aufgaben werden an dasselbe Modell weitergeleitet | Zu schwache Regeln | Regex-Satz INTENT_RULES erweitern |
| Pipeline schlägt mitten in einem Schritt fehl | Modell nicht geladen | Ausführen `foundry run <model>` |
| Geringer Zusammenhalt der Ausgabe | Keine Verfeinerungsphase | Zusammenfassung/und Validierungsschritt hinzufügen |

## Referenzen

- Foundry Local SDK: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- Azure AI Foundry-Dokumentation: https://learn.microsoft.com/azure/ai-foundry
- Muster für Prompt-Qualität: siehe Sitzung 2

---

**Sitzungsdauer**: 30 Min.  
**Schwierigkeitsgrad**: Fortgeschritten

## Zuordnung von Beispielszenario und Workshop

| Workshop-Skripte / Notebooks | Szenario | Ziel | Datensatz / Katalogquelle |
|------------------------------|----------|-----------|---------------------------|
| `samples/session06/models_router.py` / `notebooks/session06_models_router.ipynb` | Entwicklerassistent für Prompts mit gemischter Absicht (Refactoring, Zusammenfassen, Klassifizieren) | Heuristische Weiterleitung von Absicht zu Modellalias mit Tokenverbrauch | Inline `CATALOG` + Regex `RULES` |
| `samples/session06/models_pipeline.py` / `notebooks/session06_models_pipeline.ipynb` | Mehrstufige Planung und Verfeinerung für eine komplexe Programmierhilfe-Aufgabe | Zerlegung → spezialisierte Ausführung → Verfeinerungsschritt durch Zusammenfassung | Gleich `CATALOG`; Schritte aus der Planausgabe abgeleitet |

### Szenarioerzählung
Ein Tool zur Steigerung der Entwicklungsproduktivität erhält unterschiedliche Aufgaben: Code refaktorisieren, Architekturhinweise zusammenfassen und Feedback klassifizieren. Um Latenz und Ressourcenverbrauch zu minimieren, plant ein kleines allgemeines Modell und erstellt Zusammenfassungen, ein auf Code spezialisiertes Modell übernimmt das Refactoring und ein leichtgewichtiges, für Klassifizierung geeignetes Modell kennzeichnet das Feedback. Das Pipeline-Skript veranschaulicht Verkettung und Verfeinerung; das Router-Skript kapselt die adaptive Weiterleitung einzelner Prompts.

### Katalogübersicht
```python
CATALOG = {
    "phi-4-mini": {"capabilities": ["general", "summarize"], "priority": 2},
    "qwen2.5-coder-0.5b": {"capabilities": ["code", "refactor"], "priority": 1},
    "qwen2.5-0.5b": {"capabilities": ["classification", "fast"], "priority": 3}
}
```

### Beispiel-Testprompts
```json
[
    "Refactor this Python function for readability",
    "Summarize the importance of small language models",
    "Classify this feedback: The UI is slow but pretty",
    "Generate a refactored version of a slow Python loop and summarize performance gains."
]
```

### Trace-Erweiterung (Optional)
JSON-Zeilen mit Trace-Daten pro Schritt hinzufügen für `models_pipeline.py`:
```python
trace.append({
    "step": step_idx,
    "intent": intent,
    "alias": alias,
    "latency_ms": round((end-start)*1000,2),
    "tokens": getattr(usage,'total_tokens',None)
})
```

### Eskalierungsheuristik (Idee)
Wenn der Plan Schlüsselwörter wie „optimieren“, „Sicherheit“ oder eine Schrittlänge von > 280 Zeichen enthält → auf ein größeres Modell eskalieren (z. B. `gpt-oss-20b`) nur für diesen Schritt.

### Optionale Verbesserungen

| Bereich | Verbesserung | Nutzen | Hinweis |
|------|-------------|-------|------|
| Caching | Manager- und Client-Objekte wiederverwenden | Geringere Latenz, weniger Overhead | Verwenden `workshop_utils.get_client` |
| Nutzungsmetriken | Tokens und Latenz pro Schritt erfassen | Profiling und Optimierung | Dauer jedes weitergeleiteten Aufrufs messen; in der Trace-Liste speichern |
| Adaptive Weiterleitung | Konfidenz / kostenbewusst | Besserer Kompromiss zwischen Qualität und Kosten | Bewertung hinzufügen: Wenn der Prompt > N Zeichen umfasst oder eine Regex auf die Domäne zutrifft → auf ein größeres Modell eskalieren |
| Dynamische Fähigkeitsregistrierung | Katalog im laufenden Betrieb neu laden | Kein Neustart und erneutes Deployment | Laden `catalog.json` zur Laufzeit; Zeitstempel der Datei überwachen |
| Fallback-Strategie | Robustheit bei Ausfällen | Höhere Verfügbarkeit | Primärmodell versuchen → bei Ausnahme auf Alias zurückgreifen |
| Streaming-Pipeline | Frühes Feedback | Verbesserte UX | Jeden Schritt streamen und die Eingabe für die abschließende Verfeinerung puffern |
| Vektor-Embeddings für Absichten | Nuanciertere Weiterleitung | Höhere Genauigkeit bei der Absichtserkennung | Prompt einbetten, clustern und Zentroid einer Fähigkeit zuordnen |
| Trace-Export | Nachvollziehbare Kette | Compliance-/Berichterstattung | JSON-Zeilen ausgeben: Schritt, Absicht, Modell, latency_ms, Tokens |
| Kostensimulation | Schätzung vor der Cloud | Budgetplanung | Fiktive Kosten zuweisen/Token pro Modell und aggregiert pro Aufgabe |
| Deterministischer Modus | Reproduzierbarkeit | Stabiles Benchmarking | Umgebungsvariable: `temperature=0`, feste Anzahl von Schritten |

#### Beispiel für Trace-Struktur

```python
trace.append({
  "step": idx,
  "intent": intent,
  "alias": alias,
  "latency_ms": round((end-start)*1000,2),
  "tokens": getattr(usage,'total_tokens',None)
})
```

#### Skizze zur adaptiven Eskalation

```python
if len(prompt) > 280 or 'compliance' in prompt.lower():
    # escalate to larger reasoning model if available
    alias = 'gpt-oss-20b'
```

#### Katalog für Modelle im laufenden Betrieb neu laden

```python
import json, time, os
CATALOG_PATH = 'catalog.json'
last_mtime = 0
def get_catalog():
    global last_mtime, CATALOG
    m = os.path.getmtime(CATALOG_PATH)
    if m != last_mtime:
        CATALOG = json.load(open(CATALOG_PATH))
        last_mtime = m
    return CATALOG
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->