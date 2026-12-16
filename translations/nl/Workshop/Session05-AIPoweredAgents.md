# Sessie 5: Bouw snel AI-agents met Foundry Local

## Samenvatting

Ontwerp en orkestreer AI-agents met meerdere rollen met behulp van de runtime van Foundry Local, die een lage latentie en privacybescherming biedt. Je definieert agentrollen, geheugenstrategieën, patronen voor toolaanroepen en uitvoeringsgrafieken. In deze sessie maak je kennis met sjabloonpatronen die je kunt uitbreiden met Chainlit of LangGraph. Het startproject breidt het bestaande voorbeeld van de agentarchitectuur uit met persistente opslag van geheugen en evaluatiehaken.

## Leerdoelen

- **Rollen definiëren**: Systeemprompts en grenzen aan mogelijkheden
- **Geheugen implementeren**: Korte termijn (gesprek), lange termijn (vector / bestand), tijdelijke kladblokken
- **Workflows opzetten**: Sequentiële, vertakkende en parallelle agentstappen
- **Tools integreren**: Lichtgewicht patroon voor het aanroepen van functietools
- **Evalueren**: Basistrace plus op een beoordelingsrubriek gebaseerde score voor resultaten

## Vereisten

- Sessies 1–4 afgerond
- Python met `foundry-local-sdk`, `openai`, optioneel `chainlit`
- Lokale modellen actief (minstens `qwen3-0.6b`)

### Omgevingsfragment voor meerdere platforms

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

Als je agents vanaf macOS uitvoert tegen een externe Windows-hostservice:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## Demoverloop (30 min)

### 1. Agentrollen en geheugen definiëren (7 min)

Maak `samples/05-agents/agents_core.py`:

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

### 2. CLI-patroon voor het opzetten van een structuur (3 min)

```powershell
python samples/05-agents/agents_core.py
```

### 3. Toolaanroepen toevoegen (7 min)

Breid uit met `samples/05-agents/tools.py`:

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

Pas `agents_core.py` aan om een eenvoudige toolsyntaxis mogelijk te maken: de gebruiker schrijft `#tool:get_time` en de agent voegt de tooluitvoer toe aan de context voordat die de tekst genereert.

### 4. Georkestreerde workflow (6 min)

Maak `samples/05-agents/orchestrator.py`:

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

### 5. Startproject: uitbreiden `05-agent-architecture` (7 min)

Voeg toe:
1. Persistente geheugenlaag (bijvoorbeeld gesprekken toevoegen aan een JSON-regelbestand)
2. Eenvoudige evaluatierubriek: feitelijkheid / duidelijkheid / stijlplaceholders
3. Optionele Chainlit-front-end (twee tabbladen: gesprek en traces)
4. Optionele LangGraph-achtige toestandsmachine (als je een afhankelijkheid toevoegt) voor vertakkingsbeslissingen

## Validatiechecklist

```powershell
foundry run qwen3-0.6b
python samples/05-agents/orchestrator.py
```

Verwacht gestructureerde pijplijnuitvoer met een melding over toolinjectie.

## Overzicht van geheugenstrategieën

| Laag | Doel | Voorbeeld |
|-------|---------|---------|
| Korte termijn | Dialoogcontinuïteit | Laatste N berichten |
| Episodisch | Sessies ophalen | JSON per sessie |
| Semantisch | Ophalen op lange termijn | Vectorstore met samenvattingen |
| Kladblok | Redeneringsstappen | Inline-ketenvanredenering (privé) |

## Evaluatiehaken (Conceptueel)

```python
evaluation = {
  "factuality": None,  # manual or heuristic
  "clarity": None,
  "style": None,
  "latency_sec": generation_time,
  "model": model_used
}
```

## Probleemoplossing

| Probleem | Oorzaak | Oplossing |
|-------|------|------------|
| Herhalende antwoorden | Contextvenster te groot/klein | Stel de geheugenvensterparameter af |
| Tool niet aangeroepen | Verkeerde syntaxis | Gebruik de `#tool:tool_name` indeling |
| Trage orkestratie | Meerdere koude modellen | Voer vooraf opwarmprompts uit |

## Naslagbronnen

- Foundry Local SDK: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- LangGraph (optioneel concept): https://github.com/langchain-ai/langgraph
- Chainlit: https://docs.chainlit.io

---

**Sessieduur**: 30 min  
**Moeilijkheidsgraad**: Gevorderd

## Voorbeeldscenario en workshopindeling

| Workshopscript | Scenario | Doelstelling | Voorbeeldprompt |
|-----------------|----------|-----------|----------------|
| `samples/session05/agents_orchestrator.py` / `notebooks/session05_agents_orchestrator.ipynb` | Bot voor kennisonderzoek die samenvattingen voor leidinggevenden maakt | Pijplijn met twee agents (onderzoek → redactionele verfijning) met optioneel verschillende modellen | Leg uit waarom inferentie aan de edge belangrijk is voor compliance. |
| (Uitgebreid) `tools.py` concept | Tools voor tijds- en tokenschating toevoegen | Lichtgewicht patroon voor toolaanroepen demonstreren | #tool:get_time |

### Scenarionarratief
Het team voor compliancedocumentatie heeft behoefte aan snelle interne samenvattingen op basis van lokale kennis, zonder concepten naar clouddiensten te sturen. Een onderzoeksagent verzamelt beknopte feitelijke opsommingen; een redacteuragent herschrijft deze zodat ze voor leidinggevenden duidelijk zijn. Er kunnen verschillende modelaliassen worden toegewezen om de latentie te optimaliseren (snel SLM) tegenover stilistische verfijning (alleen een groter model wanneer nodig).

### Voorbeeldomgeving met meerdere modellen
```powershell
cd Workshop/samples
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=gpt-oss-20b
python -m session05.agents_orchestrator
```

### Tracestructuur (Optioneel)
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

Sla elke stap op in een JSONL-bestand om later te beoordelen aan de hand van een rubric.

### Optionele uitbreidingen

| Thema | Uitbreiding | Voordeel | Schets van de implementatie |
|-------|------------|---------|-----------------------|
| Rollen met meerdere modellen | Verschillende modellen per agent (`AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR`) | Specialisatie en snelheid | Selecteer aliasomgevingsvariabelen, roep aan `chat_once` met een alias per rol |
| Gestructureerde traces | JSON-trace van elke bewerking(tool,invoer,latentie,tokens) | Foutopsporing en evaluatie | Voeg een dict toe aan een lijst; schrijf deze weg `.jsonl` aan het einde |
| Persistente geheugenopslag | Opnieuw laadbare dialoogcontext | Sessiecontinuïteit | Schrijf `Agent.memory` naar `sessions/<ts>.json` |
| Toolregister | Dynamische tooldetectie | Uitbreidbaarheid | Onderhoud `TOOLS` dict en inspecteer namen/beschrijving |
| Opnieuw proberen en back-off | Robuuste lange ketens | Minder tijdelijke fouten | Wikkel `act` in een try/except plus exponentiële back-off |
| Beoordeling met rubric | Geautomatiseerde kwalitatieve labels | Verbeteringen bijhouden | Secundaire prompt voor het model: "Beoordeel de duidelijkheid van 1 tot 5" |
| Vectorgeheugen | Semantisch terughalen | Rijke langetermijncontext | Maak embeddings van samenvattingen en haal de top-k op in het systeembericht |
| Gestreamde antwoorden | Sneller ervaren antwoord | Verbeterde UX | Gebruik streaming zodra dit beschikbaar is en verstuur gedeeltelijke tokens direct |
| Deterministische tests | Regressiecontrole | Stabiele CI | Voer uit met `temperature=0`, vaste promptseeds |
| Parallelle vertakkingen | Snellere verkenning | Doorvoer | Gebruik `concurrent.futures` voor onafhankelijke agentstappen |

#### Voorbeeld van een tracerecord

```python
trace.append({
    "agent": agent.name,
    "input": prompt,
    "output_tokens": getattr(usage,'completion_tokens',None),
    "latency_ms": round((end-start)*1000,2),
    "tools_used": list(tool_calls)
})
```

#### Eenvoudige evaluatieprompt

```python
score_prompt = f"Rate clarity (1-5) ONLY as a number for this answer:\n{answer}"
rating, _ = chat_once(PRIMARY_ALIAS, messages=[{"role":"user","content":score_prompt}], max_tokens=4, temperature=0)
```

Sla (`answer`, `rating`) paren op om een historische kwaliteitstrend op te bouwen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->