# 5. seja: Hitro ustvarjanje agentov z umetno inteligenco s Foundry Local

## Povzetek

Načrtujte in orkestrirajte večvlogovne agente UI z uporabo okolja Foundry Local z nizko zakasnitvijo, ki varuje zasebnost. Določili boste vloge agentov, strategije pomnilnika, vzorce klicanja orodij in grafe izvajanja. Seja predstavi vzorce za vzpostavitev ogrodja, ki jih lahko razširite s Chainlitom ali LangGraphom. Začetni projekt razširi obstoječi vzorec arhitekture agentov z dodajanjem trajnega pomnilnika in kljuk za vrednotenje.

## Učni cilji

- **Določanje vlog**: Sistemski pozivi in meje zmogljivosti
- **Izvedba pomnilnika**: Kratkoročni (pogovorni), dolgoročni (vektorski / datotečni), začasni beležniški
- **Vzpostavitev ogrodja potekov dela**: Zaporedni, razvejani in vzporedni koraki agentov
- **Integracija orodij**: Vzorec lahkega klicanja funkcijskih orodij
- **Vrednotenje**: Osnovno sledenje in ocenjevanje rezultatov na podlagi kriterijev

## Predpogoji

- Opravljene seje 1–4
- Python z `foundry-local-sdk`, `openai`, po želji `chainlit`
- Delujoči lokalni modeli (vsaj `qwen3-0.6b`)

### Izsek okolja za več platform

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

Če agente iz macOS-a izvajate prek storitve gostitelja Windows v oddaljenem okolju:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## Potek predstavitve (30 min)

### 1. Določitev vlog agentov in pomnilnika (7 min)

Ustvarite `samples/05-agents/agents_core.py`:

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

### 2. Vzorec vzpostavitve ogrodja CLI (3 min)

```powershell
python samples/05-agents/agents_core.py
```

### 3. Dodajanje klicanja orodij (7 min)

Razširite z `samples/05-agents/tools.py`:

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

Spremenite `agents_core.py` tako, da omogočite preprosto sintakso orodij: uporabnik napiše `#tool:get_time` agent pa razširi izhod orodja v kontekst pred ustvarjanjem.

### 4. Orkestriran potek dela (6 min)

Ustvarite `samples/05-agents/orchestrator.py`:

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

### 5. Začetni projekt: razširitev `05-agent-architecture` (7 min)

Dodajte:
1. Plast trajnega pomnilnika (npr. dodajanje pogovorov v JSON Lines)
2. Preprosta ocenjevalna lestvica: točnost / jasnost / nadomestna mesta za slog
3. Izbirni uporabniški vmesnik Chainlit (dva zavihka: pogovor in sledi)
4. Izbirni avtomat stanj v slogu LangGraph (če dodate odvisnost) za odločitve o razvejanju

## Kontrolni seznam za preverjanje

```powershell
foundry run qwen3-0.6b
python samples/05-agents/orchestrator.py
```

Pričakujte strukturiran izhod cevovoda z opombo o vstavljanju orodja.

## Pregled strategij pomnilnika

| Plast | Namen | Primer |
|-------|---------|---------|
| Kratkoročni | Neprekinjenost dialoga | Zadnjih N sporočil |
| Epizodni | Priklic seje | JSON za vsako sejo |
| Semantični | Dolgoročno pridobivanje | Vektorska zbirka povzetkov |
| Beležka | Koraki sklepanja | Vmesna veriga misli (zasebno) |

## Kljuke za vrednotenje (Konceptualno)

```python
evaluation = {
  "factuality": None,  # manual or heuristic
  "clarity": None,
  "style": None,
  "latency_sec": generation_time,
  "model": model_used
}
```

## Odpravljanje težav

| Težava | Vzrok | Rešitev |
|-------|------|------------|
| Ponavljajoči se odgovori | Preveliko kontekstno okno/majhno | Prilagodite parameter okna pomnilnika |
| Orodje ni bilo poklicano | Napačna sintaksa | Uporabite `#tool:tool_name` obliko |
| Počasna orkestracija | Več modelov s hladnim zagonom | Predhodno pošljite ogrevalne pozive |

## Viri

- Foundry Local SDK: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- LangGraph (neobvezen koncept): https://github.com/langchain-ai/langgraph
- Chainlit: https://docs.chainlit.io

---

**Trajanje seje**: 30 min  
**Zahtevnost**: Napredno

## Vzorčni scenarij in razporeditev delavnice

| Scenarij delavnice | Scenarij | Cilj | Primer poziva |
|-----------------|----------|-----------|----------------|
| `samples/session05/agents_orchestrator.py` / `notebooks/session05_agents_orchestrator.ipynb` | Bot za raziskovanje znanja, ki pripravlja povzetke za vodstvo | Cevovod z dvema agentoma (raziskava → uredniška izpilitev) z možnostjo uporabe ločenih modelov | Pojasnite, zakaj je sklepanje na robu pomembno za skladnost. |
| (Razširjeni) `tools.py` koncept | Dodajte orodja za ocenjevanje časa in števila žetonov | Prikažite vzorec lahkega klicanja orodij | #orodje:get_time |

### Opis scenarija
Ekipa za dokumentacijo o skladnosti potrebuje hitre interne povzetke, pripravljene na podlagi lokalnega znanja, ne da bi osnutke pošiljala v storitve v oblaku. Raziskovalni agent zbere kratke, stvarne alineje; uredniški agent jih preoblikuje v jasen povzetek za vodstvo. Ločene vzdevke modelov je mogoče dodeliti za optimizacijo zakasnitve (hiter SLM) v primerjavi s slogovno izboljšavo (večji model samo po potrebi).

### Primer okolja z več modeli
```powershell
cd Workshop/samples
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=gpt-oss-20b
python -m session05.agents_orchestrator
```

### Struktura sledi (Neobvezno)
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

Vsak korak shranite v datoteko JSONL za poznejše ocenjevanje po lestvici.

### Izbirne izboljšave

| Tema | Izboljšava | Prednost | Oris izvedbe |
|-------|------------|---------|-----------------------|
| Vloge z več modeli | Različni modeli za posamezne agente (`AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR`) | Specializacija in hitrost | Izberite vzdevke v spremenljivkah okolja, pokličite `chat_once` z vzdevkom za posamezno vlogo |
| Strukturirane sledi | Sled JSON za vsako dejanje(orodje, vhod, zakasnitev, žetoni) | Odpravljanje napak in vrednotenje | Dodajte slovar v seznam; zapišite `.jsonl` na koncu |
| Trajni pomnilnik | Kontekst dialoga, ki ga je mogoče znova naložiti | Neprekinjenost seje | Izpišite `Agent.memory` v `sessions/<ts>.json` |
| Register orodij | Dinamično odkrivanje orodij | Razširljivost | Vzdržujte `TOOLS` slovar in preglejte imena/opis |
| Ponovni poskusi in čakanje | Zanesljive dolge verige | Zmanjšanje začasnih napak | Ovijte `act` s try/except ter eksponentnim podaljševanjem čakanja |
| Ocenjevanje po lestvici | Samodejne kvalitativne oznake | Spremljanje izboljšav | Sekundarni poziv modelu: »Ocenite jasnost od 1 do 5« |
| Vektorski pomnilnik | Semantični priklic | Bogatejši dolgoročni kontekst | Vdelajte povzetke, pridobite najboljših k v sistemsko sporočilo |
| Pretočni odgovori | Hitrejši zaznani odziv | Izboljšana uporabniška izkušnja | Ko bo na voljo, uporabite pretakanje in pošiljajte delne žetone sproti |
| Deterministični testi | Nadzor regresij | Stabilen CI | Zaženite z `temperature=0`, fiksnimi semeni pozivov |
| Vzporedno razvejanje | Hitrejše raziskovanje | Prepustnost | Uporabite `concurrent.futures` za neodvisne korake agentov |

#### Primer zapisa sledi

```python
trace.append({
    "agent": agent.name,
    "input": prompt,
    "output_tokens": getattr(usage,'completion_tokens',None),
    "latency_ms": round((end-start)*1000,2),
    "tools_used": list(tool_calls)
})
```

#### Preprost poziv za vrednotenje

```python
score_prompt = f"Rate clarity (1-5) ONLY as a number for this answer:\n{answer}"
rating, _ = chat_once(PRIMARY_ALIAS, messages=[{"role":"user","content":score_prompt}], max_tokens=4, temperature=0)
```

Shranite (`answer`, `rating`) pare za izdelavo zgodovinskega grafa kakovosti.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->