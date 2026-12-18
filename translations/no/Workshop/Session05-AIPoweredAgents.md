# Økt 5: Bygg AI-agenter raskt med Foundry Local

## Sammendrag

Utform og orkestrer AI-agenter med flere roller ved hjelp av Foundry Locals kjøretidsmiljø med lav forsinkelse og personvern. Du skal definere agentroller, minnestrategier, mønstre for verktøykall og kjøringsgrafer. Økten introduserer stillasmønstre som du kan utvide med Chainlit eller LangGraph. Startprosjektet utvider det eksisterende eksemplet på en agentarkitektur med vedvarende minne og evalueringskoblinger.

## Læringsmål

- **Definere roller**: Systemmeldinger og grenser for funksjonalitet
- **Implementere minne**: Korttids (samtale), langsiktig (vektor / fil), midlertidige kladdeblokker
- **Bygge arbeidsflyter**: Sekvensielle, forgrenede og parallelle agenttrinn
- **Integrere verktøy**: En lettvektsmetode for funksjonskall fra verktøy
- **Evaluere**: Enkel sporing og vurdering av resultater basert på kriterier

## Forutsetninger

- Økt 1–4 fullført
- Python med `foundry-local-sdk`, `openai`, valgfritt `chainlit`
- Lokale modeller som kjører (minst `qwen3-0.6b`)

### Plattformuavhengig miljøutdrag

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

Hvis du kjører agenter fra macOS mot en ekstern Windows-vertstjeneste:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## Demonstrasjonsflyt (30 min)

### 1. Definere agentroller og minne (7 min)

Opprett `samples/05-agents/agents_core.py`:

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

### 2. Mønster for CLI-stillas (3 min)

```powershell
python samples/05-agents/agents_core.py
```

### 3. Legge til verktøykall (7 min)

Utvid med `samples/05-agents/tools.py`:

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

Endre `agents_core.py` for å tillate enkel verktøysyntaks: brukeren skriver `#tool:get_time` og agenten utvider verktøyresultatet til konteksten før generering.

### 4. Orkestrert arbeidsflyt (6 min)

Opprett `samples/05-agents/orchestrator.py`:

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

### 5. Startprosjekt: Utvid `05-agent-architecture` (7 min)

Legg til:
1. Lag for vedvarende minne (f.eks. ved å legge til samtaler i JSON Lines-format)
2. Enkelt evalueringskriterium: faktatrohet / tydelighet / stilplassholdere
3. Valgfritt Chainlit-grensesnitt (to faner: samtale og sporinger)
4. Valgfri tilstandsmaskin i LangGraph-stil (hvis du legger til en avhengighet) for forgreningsbeslutninger

## Valideringssjekkliste

```powershell
foundry run qwen3-0.6b
python samples/05-agents/orchestrator.py
```

Forvent strukturert utdata fra pipelinen med et notat om innsetting av verktøy.

## Oversikt over minnestrategier

| Lag | Formål | Eksempel |
|-------|---------|---------|
| Korttidsminne | Kontinuitet i dialogen | De siste N meldingene |
| Episodisk | Gjenfinning av økter | JSON per økt |
| Semantisk | Langsiktig gjenfinning | Vektorlager med sammendrag |
| Kladdeblokk | Resonneringstrinn | Innebygd tankerekke (privat) |

## Evalueringskoblinger (Konseptuelt)

```python
evaluation = {
  "factuality": None,  # manual or heuristic
  "clarity": None,
  "style": None,
  "latency_sec": generation_time,
  "model": model_used
}
```

## Feilsøking

| Problem | Årsak | Løsning |
|-------|------|------------|
| Gjentakende svar | Kontekstvinduet er for stort/lite | Juster parameteren for minnevinduet |
| Verktøyet ble ikke kalt | Feil syntaks | Bruk `#tool:tool_name` formatet |
| Langsom orkestrering | Flere modeller som må startes fra kald tilstand | Kjør oppvarmingsmeldinger på forhånd |

## Referanser

- Foundry Local SDK: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- LangGraph (valgfritt konsept): https://github.com/langchain-ai/langgraph
- Chainlit: https://docs.chainlit.io

---

**Øktvarighet**: 30 min  
**Vanskelighetsgrad**: Avansert

## Eksempelscenario og tilordning til workshop

| Workshoppmanual | Scenario | Mål | Eksempel på ledetekst |
|-----------------|----------|-----------|----------------|
| `samples/session05/agents_orchestrator.py` / `notebooks/session05_agents_orchestrator.ipynb` | Bot for kunnskapsinnhenting som lager sammendrag tilpasset ledere | Pipeline med to agenter (research → redaksjonell finpuss) med mulighet for ulike modeller | Forklar hvorfor inferens på kanten er viktig for samsvarskrav. |
| (Utvidet) `tools.py` konsept | Legg til verktøy for beregning av tid og tokenbruk | Demonstrer et lettvektsmønster for verktøykall | #verktøy:get_time |

### Scenariefortelling
Teamet for samsvarsdokumentasjon trenger raske interne sammendrag basert på lokal kunnskap, uten å sende utkast til skytjenester. En researcher-agent samler korte, faktabaserte punkter; en redaktør-agent skriver dem om slik at de blir tydelige for ledere. Det kan tilordnes egne modellaliaser for å optimalisere forsinkelsen (rask SLM) sammenlignet med stilistisk finpuss (større modell bare når det er nødvendig).

### Eksempel på miljø med flere modeller
```powershell
cd Workshop/samples
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=gpt-oss-20b
python -m session05.agents_orchestrator
```

### Sporingsstruktur (Valgfritt)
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

Lagre hvert trinn i en JSONL-fil for senere vurdering etter kriterier.

### Valgfrie forbedringer

| Tema | Forbedring | Fordel | Implementeringsskisse |
|-------|------------|---------|-----------------------|
| Roller med flere modeller | Ulike modeller for hver agent (`AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR`) | Spesialisering og hastighet | Velg alias fra miljøvariabler, kall `chat_once` med alias per rolle |
| Strukturerte sporinger | JSON-sporing av hver handling(verktøy, inndata, forsinkelse, token) | Feilsøking og evaluering | Legg til en ordbok i en liste; skriv `.jsonl` til slutt |
| Vedvarende minne | Dialogkontekst som kan lastes inn på nytt | Kontinuitet mellom økter | Skriv ut `Agent.memory` til `sessions/<ts>.json` |
| Verktøyregister | Dynamisk oppdagelse av verktøy | Utvidbarhet | Vedlikehold `TOOLS` ordbok og inspiser navn/beskrivelse |
| Nye forsøk og ventetid | Robuste, lange kjeder | Reduser midlertidige feil | Pakk inn `act` med try/except og eksponentiell ventetid |
| Vurdering etter kriterier | Automatiserte kvalitative etiketter | Følg med på forbedringer | Sekundært trinn med ledetekst til modellen: «Vurder tydelighet fra 1 til 5» |
| Vektorminne | Semantisk gjenfinning | Omfattende langtidskontekst | Lag innbygginger av sammendrag, og hent de øverste k inn i systemmeldingen |
| Strømmende svar | Raskere opplevd responstid | Forbedret brukeropplevelse | Bruk strømming når det blir tilgjengelig, og send delvise token fortløpende |
| Deterministiske tester | Regresjonskontroll | Stabil CI | Kjør med `temperature=0`, faste frø for ledetekster |
| Parallell forgrening | Raskere utforsking | Gjennomstrømming | Bruk `concurrent.futures` for uavhengige agenttrinn |

#### Eksempel på sporingspost

```python
trace.append({
    "agent": agent.name,
    "input": prompt,
    "output_tokens": getattr(usage,'completion_tokens',None),
    "latency_ms": round((end-start)*1000,2),
    "tools_used": list(tool_calls)
})
```

#### Enkel evalueringsledetekst

```python
score_prompt = f"Rate clarity (1-5) ONLY as a number for this answer:\n{answer}"
rating, _ = chat_once(PRIMARY_ALIAS, messages=[{"role":"user","content":score_prompt}], max_tokens=4, temperature=0)
```

Lagre (`answer`, `rating`) par for å lage en historisk kvalitetsgraf.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->