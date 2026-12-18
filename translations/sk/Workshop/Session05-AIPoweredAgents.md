# Relácia 5: Rýchla tvorba agentov s umelou inteligenciou pomocou Foundry Local

## Abstrakt

Navrhujte a koordinujte viacrolových agentov umelej inteligencie s využitím prostredia Foundry Local s nízkou latenciou, ktoré chráni súkromie. Definujete roly agentov, stratégie pamäte, vzory vyvolávania nástrojov a grafy vykonávania. Na relácii sa predstavia vzory na vytváranie základnej štruktúry, ktoré môžete rozšíriť pomocou Chainlit alebo LangGraph. Úvodný projekt rozširuje existujúcu ukážku architektúry agentov o trvalé ukladanie pamäte a háčiky na vyhodnocovanie.

## Ciele vzdelávania

- **Definovanie rolí**: Systémové výzvy a hranice schopností
- **Implementácia pamäte**: Krátkodobá (konverzačná), dlhodobá (vektorová / súborová), dočasné poznámkové bloky
- **Vytváranie základnej štruktúry pracovných postupov**: Postupné, vetviace sa a paralelné kroky agenta
- **Integrácia nástrojov**: Jednoduchý vzor volania funkčných nástrojov
- **Vyhodnocovanie**: Základné trasovanie a bodovanie výsledkov podľa rubriky

## Predpoklady

- Dokončené relácie 1–4
- Python s `foundry-local-sdk`, `openai`, voliteľne `chainlit`
- Spustené lokálne modely (aspoň `qwen3-0.6b`)

### Ukážka prostredia pre viacero platforiem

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

Ak spúšťate agentov v systéme macOS voči vzdialenej službe hostovanej v systéme Windows:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## Priebeh ukážky (30 min)

### 1. Definovanie rolí agentov a pamäte (7 min)

Vytvorte `samples/05-agents/agents_core.py`:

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

### 2. Vzor vytvárania základnej štruktúry pomocou CLI (3 min)

```powershell
python samples/05-agents/agents_core.py
```

### 3. Pridanie vyvolávania nástrojov (7 min)

Rozšírte pomocou `samples/05-agents/tools.py`:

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

Upravte `agents_core.py` tak, aby umožňoval jednoduchú syntax nástrojov: používateľ zadá `#tool:get_time` a agent pred generovaním rozšíri výstup nástroja do kontextu.

### 4. Orchestrácia pracovného postupu (6 min)

Vytvorte `samples/05-agents/orchestrator.py`:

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

### 5. Úvodný projekt: Rozšírenie `05-agent-architecture` (7 min)

Pridajte:
1. Vrstva trvalej pamäte (napríklad pridávanie konverzácií do súboru JSON po riadkoch)
2. Jednoduchá vyhodnocovacia rubrika: faktická správnosť / zrozumiteľnosť / zástupné hodnoty štýlu
3. Voliteľné rozhranie Chainlit (dve karty: konverzácia a stopy)
4. Voliteľný stavový automat v štýle LangGraph (ak pridávate závislosť) pre rozhodnutia o vetvení

## Kontrolný zoznam overenia

```powershell
foundry run qwen3-0.6b
python samples/05-agents/orchestrator.py
```

Očakávajte štruktúrovaný výstup procesu s poznámkou o vložení nástroja.

## Prehľad stratégií pamäte

| Vrstva | Účel | Príklad |
|-------|---------|---------|
| Krátkodobá | Nadväznosť dialógu | Posledných N správ |
| Epizodická | Pripomenutie relácie | JSON pre každú reláciu |
| Sémantická | Dlhodobé vyhľadávanie | Vektorové úložisko súhrnov |
| Poznámkový blok | Kroky uvažovania | Vnorený reťazec myšlienok (súkromný) |

## Háčiky na vyhodnocovanie (Koncepčné)

```python
evaluation = {
  "factuality": None,  # manual or heuristic
  "clarity": None,
  "style": None,
  "latency_sec": generation_time,
  "model": model_used
}
```

## Riešenie problémov

| Problém | Príčina | Riešenie |
|-------|------|------------|
| Opakujúce sa odpovede | Príliš veľké kontextové okno/malé | Upravte parameter okna pamäte |
| Nástroj sa nevyvolal | Nesprávna syntax | Použite formát `#tool:tool_name` formát |
| Pomalá orchestrácia | Viacero modelov pri studenom štarte | Vopred spustite zahrievacie výzvy |

## Referencie

- Foundry Local SDK: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- LangGraph (voliteľný koncept): https://github.com/langchain-ai/langgraph
- Chainlit: https://docs.chainlit.io

---

**Trvanie relácie**: 30 min  
**Náročnosť**: Pokročilá

## Vzorový scenár a mapovanie workshopu

| Scenár workshopu | Scenár | Cieľ | Príklad výzvy |
|-----------------|----------|-----------|----------------|
| `samples/session05/agents_orchestrator.py` / `notebooks/session05_agents_orchestrator.ipynb` | Bot na prieskum znalostí, ktorý vytvára súhrny vhodné pre vedenie spoločnosti | Proces s dvoma agentmi (prieskum → redakčné doladenie) s možnosťou použiť odlišné modely | Vysvetlite, prečo je inferencia na okraji siete dôležitá z hľadiska súladu s predpismi. |
| (Rozšírený) `tools.py` koncept | Pridajte nástroje na odhad času a počtu tokenov | Ukážte jednoduchý vzor vyvolávania nástrojov | #nástroj:get_time |

### Opis scenára
Tím pre dokumentáciu súladu s predpismi potrebuje rýchle interné prehľady založené na lokálnych znalostiach bez odosielania návrhov do cloudových služieb. Agent výskumník zhromažďuje stručné faktické body; agent redaktor ich preformuluje tak, aby boli zrozumiteľné vedeniu spoločnosti. Na optimalizáciu latencie možno priradiť odlišné aliasy modelov (rýchly SLM) oproti štylistickému doladeniu (väčší model iba v prípade potreby).

### Príklad prostredia s viacerými modelmi
```powershell
cd Workshop/samples
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=gpt-oss-20b
python -m session05.agents_orchestrator
```

### Štruktúra stopy (Voliteľné)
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

Každý krok uložte do súboru JSONL na neskoršie bodovanie podľa rubriky.

### Voliteľné vylepšenia

| Téma | Vylepšenie | Prínos | Náčrt implementácie |
|-------|------------|---------|-----------------------|
| Roly s viacerými modelmi | Odlišné modely pre jednotlivých agentov (`AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR`) | Špecializácia a rýchlosť | Vyberte alias z premenných prostredia, zavolajte `chat_once` s aliasom pre príslušnú rolu |
| Štruktúrované stopy | JSON stopa každej akcie(tool,input,latency,tokens) | Ladenie a vyhodnocovanie | Pripojte slovník k zoznamu; na konci zapíšte `.jsonl` na konci |
| Trvalé ukladanie pamäte | Znovu načítateľný kontext dialógu | Nadväznosť relácií | Vypíšte `Agent.memory` do `sessions/<ts>.json` |
| Register nástrojov | Dynamické vyhľadávanie nástrojov | Rozšíriteľnosť | Uchovávajte `TOOLS` slovník a skúmajte názvy/zostupne |
| Opakovanie pokusu a exponenciálne čakanie | Odolné dlhé reťazce | Obmedzenie dočasných zlyhaní | Obaľte `act` pomocou try/except a exponenciálneho čakania |
| Bodovanie podľa rubriky | Automatické kvalitatívne označenia | Sledovanie zlepšení | Sekundárny priechod, v ktorom sa modelu zadá výzva: „Ohodnoťte zrozumiteľnosť od 1 do 5“ |
| Vektorová pamäť | Sémantické vybavovanie | Bohatý dlhodobý kontext | Vektorizujte súhrny a načítajte najlepších k kandidátov do systémovej správy |
| Streamované odpovede | Subjektívne rýchlejšia odozva | Vylepšenie používateľského zážitku | Keď bude streamovanie dostupné, použite ho a priebežne odosielajte čiastočné tokeny |
| Deterministické testy | Kontrola regresií | Stabilná integrácia CI | Spúšťajte s `temperature=0`, pevnými hodnotami seed výziev |
| Paralelné vetvenie | Rýchlejšie skúmanie možností | Priepustnosť | Použite `concurrent.futures` pre nezávislé kroky agentov |

#### Príklad záznamu stopy

```python
trace.append({
    "agent": agent.name,
    "input": prompt,
    "output_tokens": getattr(usage,'completion_tokens',None),
    "latency_ms": round((end-start)*1000,2),
    "tools_used": list(tool_calls)
})
```

#### Jednoduchá vyhodnocovacia výzva

```python
score_prompt = f"Rate clarity (1-5) ONLY as a number for this answer:\n{answer}"
rating, _ = chat_once(PRIMARY_ALIAS, messages=[{"role":"user","content":score_prompt}], max_tokens=4, temperature=0)
```

Uložte (`answer`, `rating`) dvojice na vytvorenie historického grafu kvality.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->