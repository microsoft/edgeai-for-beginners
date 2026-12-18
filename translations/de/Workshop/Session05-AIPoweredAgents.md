# Sitzung 5: KI-gestützte Agenten mit Foundry Local schnell erstellen

## Zusammenfassung

Entwerfen und orchestrieren Sie KI-Agenten mit mehreren Rollen mithilfe der latenzarmen und datenschutzfreundlichen Laufzeitumgebung von Foundry Local. Sie definieren Agentenrollen, Speicherstrategien, Muster für Tool-Aufrufe und Ausführungsgraphen. Die Sitzung stellt Gerüst-Muster vor, die Sie mit Chainlit oder LangGraph erweitern können. Das Starterprojekt erweitert das vorhandene Beispiel für eine Agentenarchitektur um die persistente Speicherung von Erinnerungen und Evaluierungshooks.

## Lernziele

- **Rollen definieren**: System-Prompts und Fähigkeitsgrenzen
- **Speicher implementieren**: Kurzfristig (Konversation), langfristig (Vektor / Datei), temporäre Notizblöcke
- **Workflows als Gerüst erstellen**: Sequentielle, verzweigte und parallele Agentenschritte
- **Tools integrieren**: Muster für leichtgewichtige Funktionsaufrufe von Tools
- **Evaluieren**: Einfache Ablaufverfolgung und rubrikengestützte Bewertung der Ergebnisse

## Voraussetzungen

- Sitzungen 1–4 abgeschlossen
- Python mit `foundry-local-sdk`, `openai`, optional `chainlit`
- Lokal ausgeführte Modelle (mindestens `qwen3-0.6b`)

### Plattformübergreifender Umgebungs-Snippet

Windows:
```powershell
py -m venv .venv
 .\.venv\Scripts\Activate.ps1
pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

macOS:
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

Wenn Agenten unter macOS über einen Remote-Dienst auf einem Windows-Host ausgeführt werden:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## Demo-Ablauf (30 Min.)

### 1. Agentenrollen und Speicher definieren (7 Min.)

Erstellen Sie `samples/05-agents/agents_core.py`:

```python
#!/usr/bin/env python3
"""Minimal multi-agent scaffolding using Foundry Local (OpenAI-compatible)."""
from openai import OpenAI
from dataclasses import dataclass, field
from typing import List, Dict, Any, Callable
import time, json

client = OpenAI(base_url="http://localhost:<port>/v1", api_key="not-needed")

@dataclass
class AgentMessage:
    role: str
    content: str
    meta: Dict[str, Any] = field(default_factory=dict)

@dataclass
class Agent:
    name: str
    system_prompt: str
    tools: Dict[str, Callable] = field(default_factory=dict)
    memory: List[AgentMessage] = field(default_factory=list)

    def remember(self, role: str, content: str, **meta):
        self.memory.append(AgentMessage(role=role, content=content, meta=meta))

    def context(self, window:int=8):
        recent = self.memory[-window:]
        msgs = [ {"role": "system", "content": self.system_prompt}]
        msgs += [ {"role": m.role, "content": m.content} for m in recent ]
        return msgs

    def act(self, user_input: str, model: str = "qwen3-0.6b", temperature: float=0.4):
        self.remember("user", user_input)
        resp = client.chat.completions.create(
            model=model,
            messages=self.context() + [{"role": "user", "content": user_input}],
            temperature=temperature,
            max_tokens=400
        )
        answer = resp.choices[0].message.content
        self.remember("assistant", answer, model=model)
        return answer

researcher = Agent(
    name="Researcher",
    system_prompt="You gather factual, structured insights concisely."
)
writer = Agent(
    name="Writer",
    system_prompt="You rewrite content for clarity and engagement while preserving facts."
)

def demo():
    q = "Explain why edge inference matters for privacy and latency."
    r = researcher.act(q)
    print("Researcher ->", r[:200], "...\n")
    w = writer.act(f"Rewrite more user-friendly: {r}")
    print("Writer ->", w[:200], "...")

if __name__ == "__main__":
    demo()
```

### 2. CLI-Muster zum Erstellen eines Gerüsts (3 Min.)

```powershell
python samples/05-agents/agents_core.py
```

### 3. Tool-Aufruf hinzufügen (7 Min.)

Erweitern Sie mit `samples/05-agents/tools.py`:

```python
from datetime import datetime
import math, json

def tool_time(_:str)->str:
    return f"Current UTC time: {datetime.utcnow().isoformat()}"

def tool_estimate_tokens(text:str)->str:
    approx = len(text.split()) * 1.35
    return f"Estimated tokens ~ {int(approx)}"

TOOLS = {
    "get_time": tool_time,
    "estimate_tokens": tool_estimate_tokens
}
```

Ändern Sie `agents_core.py` so, dass eine einfache Tool-Syntax möglich ist: Der Benutzer schreibt `#tool:get_time` und der Agent fügt die Tool-Ausgabe vor der Generierung zum Kontext hinzu.

### 4. Orchestrierter Workflow (6 Min.)

Erstellen Sie `samples/05-agents/orchestrator.py`:

```python
from agents_core import researcher, writer, Agent
from tools import TOOLS
from openai import OpenAI

client = OpenAI(base_url="http://localhost:<port>/v1", api_key="not-needed")

def inject_tools(agent: Agent, user_input: str) -> str:
    if user_input.startswith('#tool:'):
        name = user_input.split(':',1)[1].strip()
        if name in TOOLS:
            out = TOOLS[name](../../../Workshop/"")
            agent.remember("tool", out, tool=name)
            return f"Tool[{name}] => {out}"
    return None

def pipeline(question: str):
    tool_note = inject_tools(researcher, '#tool:get_time')
    r = researcher.act(question)
    w = writer.act(f"Improve readability:\n{r}\nAdd a friendly summary line.")
    return {"raw": r, "refined": w, "tool": tool_note}

if __name__ == '__main__':
    result = pipeline("List three concrete benefits of local SLM inference for regulated industries.")
    for k,v in result.items():
        print(f"== {k.upper()} ==\n{v}\n")
```

### 5. Starterprojekt: Erweitern `05-agent-architecture` (7 Min.)

Hinzufügen:
1. Persistente Speicherebene (z. B. Konversationen als JSON-Zeilen anhängen)
2. Einfache Evaluierungsrubrik: Faktentreue / Klarheit / Platzhalter für Stil
3. Optionales Chainlit-Frontend (zwei Tabs: Konversation und Ablaufverfolgungen)
4. Optionale Zustandsmaschine im LangGraph-Stil (falls eine Abhängigkeit hinzugefügt wird) für Verzweigungsentscheidungen

## Validierungscheckliste

```powershell
foundry run qwen3-0.6b
python samples/05-agents/orchestrator.py
```

Erwarten Sie eine strukturierte Pipeline-Ausgabe mit einem Hinweis auf die Tool-Injektion.

## Übersicht über Speicherstrategien

| Ebene | Zweck | Beispiel |
|-------|---------|---------|
| Kurzfristig | Dialogkontinuität | Letzte N Nachrichten |
| Episodisch | Sitzungserinnerung | JSON pro Sitzung |
| Semantisch | Langfristiger Abruf | Vektorspeicher mit Zusammenfassungen |
| Notizblock | Denkschritte | Inline-Chain-of-Thought (privat) |

## Evaluierungshooks (Konzeptionell)

```python
evaluation = {
  "factuality": None,  # manual or heuristic
  "clarity": None,
  "style": None,
  "latency_sec": generation_time,
  "model": model_used
}
```

## Fehlerbehebung

| Problem | Ursache | Lösung |
|-------|------|------------|
| Wiederholte Antworten | Kontextfenster zu groß/klein | Speicherfenster-Parameter anpassen |
| Tool nicht aufgerufen | Falsche Syntax | Verwenden Sie das `#tool:tool_name` Format |
| Langsame Orchestrierung | Mehrere nicht vorgewärmte Modelle | Aufwärm-Prompts vorab ausführen |

## Referenzen

- Foundry Local SDK: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- LangGraph (optionales Konzept): https://github.com/langchain-ai/langgraph
- Chainlit: https://docs.chainlit.io

---

**Sitzungsdauer**: 30 Min.  
**Schwierigkeitsgrad**: Fortgeschritten

## Beispielszenario und Workshop-Zuordnung

| Workshop-Skript | Szenario | Ziel | Beispiel-Prompt |
|-----------------|----------|-----------|----------------|
| `samples/session05/agents_orchestrator.py` / `notebooks/session05_agents_orchestrator.ipynb` | Recherche-Bot, der für Führungskräfte geeignete Zusammenfassungen erstellt | Pipeline mit zwei Agenten (Recherche → redaktionelle Überarbeitung) mit optional unterschiedlichen Modellen | Erklären Sie, warum Edge-Inferenz für die Compliance wichtig ist. |
| (Erweitertes) `tools.py` Konzept | Tools zur Schätzung von Zeit und Token hinzufügen | Muster für leichtgewichtige Tool-Aufrufe demonstrieren | #tool:get_time |

### Szenarioerzählung
Das Team für Compliance-Dokumentation benötigt schnelle interne Briefings auf Basis lokalen Wissens, ohne Entwürfe an Cloud-Dienste zu senden. Ein Recherche-Agent sammelt prägnante Fakten in Stichpunkten; ein Redaktions-Agent formuliert sie verständlicher für Führungskräfte um. Verschiedene Modell-Aliase können zugewiesen werden, um die Latenz zu optimieren (schnelles SLM) gegenüber stilistischer Überarbeitung (größeres Modell nur bei Bedarf).

### Beispiel für eine Umgebung mit mehreren Modellen
```powershell
cd Workshop/samples
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=gpt-oss-20b
python -m session05.agents_orchestrator
```

### Ablaufverfolgungsstruktur (Optional)
```json
{
    "step": 1,
    "agent": "Researcher",
    "latency_ms": 412.3,
    "tokens_in": 22,
    "tokens_out": 168,
    "model": "qwen3-0.6b"
}
```

Speichern Sie jeden Schritt zur späteren Bewertung anhand der Rubrik in einer JSONL-Datei.

### Optionale Erweiterungen

| Thema | Erweiterung | Nutzen | Implementierungsskizze |
|-------|------------|---------|-----------------------|
| Rollen mit mehreren Modellen | Unterschiedliche Modelle pro Agent (`AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR`) | Spezialisierung und Geschwindigkeit | Alias über Umgebungsvariablen auswählen, aufrufen `chat_once` mit Alias pro Rolle |
| Strukturierte Ablaufverfolgungen | JSON-Ablaufverfolgung jeder Aktion(Tool, Eingabe, Latenz, Token) | Debugging und Evaluierung | Dict an eine Liste anhängen; schreiben `.jsonl` am Ende |
| Persistente Speicherung von Erinnerungen | Erneut ladbarer Dialogkontext | Sitzungskontinuität | Speichern Sie `Agent.memory` in `sessions/<ts>.json` |
| Tool-Registry | Dynamische Tool-Erkennung | Erweiterbarkeit | Verwalten Sie `TOOLS` das Dict und ermitteln Sie Namen/Beschreibung |
| Wiederholungsversuche und Backoff | Robuste lange Ketten | Vorübergehende Fehler reduzieren | Umschließen Sie `act` mit try/except und exponentiellem Backoff |
| Bewertung anhand einer Rubrik | Automatisierte qualitative Kennzeichnungen | Verbesserungen nachverfolgen | Sekundärer Durchlauf mit Prompt an das Modell: „Bewerte die Klarheit mit 1–5“ |
| Vektorspeicher für Erinnerungen | Semantische Erinnerung | Umfangreicher langfristiger Kontext | Zusammenfassungen einbetten und die Top-k-Ergebnisse in die Systemnachricht abrufen |
| Streaming-Antworten | Schneller wahrgenommene Antwort | Verbesserung der UX | Streaming verwenden, sobald verfügbar, und Teil-Token ausgeben |
| Deterministische Tests | Regressionskontrolle | Stabile CI | Ausführen mit `temperature=0`, festen Prompt-Seeds |
| Parallele Verzweigung | Schnellere Exploration | Durchsatz | Verwenden Sie `concurrent.futures` für unabhängige Agentenschritte |

#### Beispiel für einen Ablaufverfolgungseintrag

```python
trace.append({
    "agent": agent.name,
    "input": prompt,
    "output_tokens": getattr(usage,'completion_tokens',None),
    "latency_ms": round((end-start)*1000,2),
    "tools_used": list(tool_calls)
})
```

#### Einfacher Evaluierungs-Prompt

```python
score_prompt = f"Rate clarity (1-5) ONLY as a number for this answer:\n{answer}"
rating, _ = chat_once(PRIMARY_ALIAS, messages=[{"role":"user","content":score_prompt}], max_tokens=4, temperature=0)
```

Speichern Sie (`answer`, `rating`) Paare, um einen historischen Qualitätsgraphen zu erstellen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->