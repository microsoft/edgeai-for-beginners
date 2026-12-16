# Session 5: Byg AI-drevne agenter hurtigt med Foundry Local

## Resumé

Design og orkestrér AI-agenter med flere roller ved hjælp af Foundry Locals runtime med lav latenstid og beskyttelse af privatlivet. Du definerer agentroller, hukommelsesstrategier, mønstre for værktøjskald og eksekveringsgrafer. Sessionen introducerer stilladsmønstre, som du kan udvide med Chainlit eller LangGraph. Startprojektet udvider det eksisterende eksempel på en agentarkitektur med vedvarende hukommelse og evalueringshooks.

## Læringsmål

- **Definér roller**: Systemprompter og grænser for funktionalitet
- **Implementér hukommelse**: Kortsigtet (samtale), langsigtet (vektor / fil), midlertidige kladdefelter
- **Stillads til arbejdsgange**: Sekventielle agenttrin, forgreninger og parallelle trin
- **Integrér værktøjer**: Mønster for letvægtsfunktionskald til værktøjer
- **Evaluér**: Grundlæggende sporing og vurdering af resultater ud fra en bedømmelsesrubrik

## Forudsætninger

- Session 1–4 gennemført
- Python med `foundry-local-sdk`, `openai`, valgfrit `chainlit`
- Lokale modeller, der kører (mindst `qwen3-0.6b`)

### Eksempel på miljøopsætning på tværs af platforme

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

Hvis du kører agenter fra macOS mod en fjernværtstjeneste på Windows:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## Demoforløb (30 min.)

### 1. Definér agentroller og hukommelse (7 min.)

Opret `samples/05-agents/agents_core.py`:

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

### 2. Mønster for CLI-stillads (3 min.)

```powershell
python samples/05-agents/agents_core.py
```

### 3. Tilføj værktøjskald (7 min.)

Udvid med `samples/05-agents/tools.py`:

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

Ændr `agents_core.py` for at tillade enkel syntaks til værktøjskald: brugeren skriver `#tool:get_time` og agenten føjer værktøjets output til konteksten før generering.

### 4. Orkestreret arbejdsgang (6 min.)

Opret `samples/05-agents/orchestrator.py`:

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

### 5. Startprojekt: Udvid `05-agent-architecture` (7 min.)

Tilføj:
1. Lag til vedvarende hukommelse (f.eks. tilføjelse af samtaler som JSON-linjer)
2. Enkel evalueringsrubrik: faktuel korrekthed / tydelighed / pladsholdere for stil
3. Valgfri Chainlit-grænseflade (to faner: samtale og spor)
4. Valgfri tilstandsmaskine i LangGraph-stil (hvis der tilføjes en afhængighed) til beslutninger om forgrening

## Valideringstjekliste

```powershell
foundry run qwen3-0.6b
python samples/05-agents/orchestrator.py
```

Forvent struktureret output fra pipelinen med en note om indsættelse af værktøjer.

## Oversigt over hukommelsesstrategier

| Lag | Formål | Eksempel |
|-------|---------|---------|
| Kortsigtet | Sammenhæng i dialogen | Seneste N beskeder |
| Episodisk | Genkaldelse af session | JSON pr. session |
| Semantisk | Langsigtet hentning | Vektorlager med resuméer |
| Kladdefelt | Ræsonnementstrin | Indlejret ræsonnementskæde (privat) |

## Evalueringshooks (Konceptuelt)

```python
evaluation = {
  "factuality": None,  # manual or heuristic
  "clarity": None,
  "style": None,
  "latency_sec": generation_time,
  "model": model_used
}
```

## Fejlfinding

| Problem | Årsag | Løsning |
|-------|------|------------|
| Gentagne svar | Kontekstvinduet er for stort/lille | Justér parameteren for hukommelsesvinduet |
| Værktøjet blev ikke kaldt | Forkert syntaks | Brug `#tool:tool_name` format |
| Langsom orkestrering | Flere modeller, der starter koldt | Kør opvarmningsprompter på forhånd |

## Referencer

- Foundry Local SDK: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- LangGraph (valgfrit koncept): https://github.com/langchain-ai/langgraph
- Chainlit: https://docs.chainlit.io

---

**Sessionsvarighed**: 30 min.  
**Sværhedsgrad**: Avanceret

## Eksempelscenarie og kobling til workshoppen

| Workshopsvejledning | Scenarie | Formål | Eksempel på prompt |
|-----------------|----------|-----------|----------------|
| `samples/session05/agents_orchestrator.py` / `notebooks/session05_agents_orchestrator.ipynb` | Vidensresearchbot, der udarbejder resuméer til ledere | Pipeline med to agenter (research → redaktionel finpudsning) med mulighed for forskellige modeller | Forklar, hvorfor edge-inferens er vigtig for compliance. |
| (Udvidet) `tools.py` koncept | Tilføj værktøjer til estimering af tid og tokens | Demonstrér et letvægtsmønster for værktøjskald | #værktøj:get_time |

### Scenariefortælling
Compliance-dokumentationsteamet har brug for hurtige interne notater, der bygger på lokal viden, uden at udkast sendes til cloudtjenester. En researcher-agent indsamler korte, faktuelle punkter, og en redaktøragent omskriver dem, så de er tydelige for ledere. Der kan tildeles forskellige modelaliasser for at optimere latenstiden (hurtig SLM) i forhold til stilistisk finpudsning (større model kun efter behov).

### Eksempel på miljø med flere modeller
```powershell
cd Workshop/samples
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=gpt-oss-20b
python -m session05.agents_orchestrator
```

### Sporstruktur (Valgfrit)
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

Gem hvert trin i en JSONL-fil til senere vurdering ud fra en bedømmelsesrubrik.

### Valgfrie forbedringer

| Tema | Forbedring | Fordel | Implementeringsskitse |
|-------|------------|---------|-----------------------|
| Roller med flere modeller | Forskellige modeller for hver agent (`AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR`) | Specialisering og hastighed | Vælg aliasmiljøvariabler, og kald `chat_once` med et alias for hver rolle |
| Strukturerede spor | JSON-spor for hver handling(værktøj,input,latenstid,tokens) | Fejlfinding og evaluering | Føj en dict til en liste; skriv `.jsonl` til sidst |
| Vedvarende hukommelse | Genindlæselig dialogkontekst | Sammenhæng mellem sessioner | Gem `Agent.memory` til `sessions/<ts>.json` |
| Værktøjsregister | Dynamisk værktøjsregistrering | Udvidelsesmuligheder | Vedligehold `TOOLS` dict, og inspicér navne/beskrivelse |
| Nyt forsøg og ventetid | Robuste kæder med mange trin | Reducer midlertidige fejl | Pak `act` ind med try/except og eksponentiel ventetid |
| Vurdering efter bedømmelsesrubrik | Automatiske kvalitative mærkater | Følg forbedringer | Andet gennemløb med prompt til modellen: "Vurdér tydeligheden fra 1 til 5" |
| Vektorhukommelse | Semantisk genkaldelse | Fyldig langsigtet kontekst | Indlejr resuméer, og hent de øverste k ind i systembeskeden |
| Svar i streaming | Oplevet hurtigere respons | Forbedret brugeroplevelse | Brug streaming, når det bliver tilgængeligt, og send delvise tokens løbende |
| Deterministiske tests | Regressionskontrol | Stabil CI | Kør med `temperature=0`, faste promptfrø |
| Parallel forgrening | Hurtigere udforskning | Gennemløb | Brug `concurrent.futures` til uafhængige agenttrin |

#### Eksempel på sporpost

```python
trace.append({
    "agent": agent.name,
    "input": prompt,
    "output_tokens": getattr(usage,'completion_tokens',None),
    "latency_ms": round((end-start)*1000,2),
    "tools_used": list(tool_calls)
})
```

#### Enkel evalueringsprompt

```python
score_prompt = f"Rate clarity (1-5) ONLY as a number for this answer:\n{answer}"
rating, _ = chat_once(PRIMARY_ALIAS, messages=[{"role":"user","content":score_prompt}], max_tokens=4, temperature=0)
```

Gem (`answer`, `rating`) par for at opbygge en historisk kvalitetsgraf.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->