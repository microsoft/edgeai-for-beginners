# 5 sesija: greitai kurkite DI agentus su Foundry Local

## Santrauka

Kurkite ir koordinuokite kelių vaidmenų DI agentus, naudodami mažos delsos ir privatumą užtikrinančią Foundry Local vykdymo aplinką. Apibrėšite agentų vaidmenis, atminties strategijas, įrankių iškvietimo šablonus ir vykdymo grafus. Sesijoje pristatomi karkaso kūrimo šablonai, kuriuos galėsite išplėsti naudodami Chainlit arba LangGraph. Pradinis projektas išplečia esamą agentų architektūros pavyzdį, įtraukdamas atminties išsaugojimą ir vertinimo kabliukus.

## Mokymosi tikslai

- **Apibrėžti vaidmenis**: Sisteminės užklausos ir galimybių ribos
- **Įdiegti atmintį**: Trumpalaikė (pokalbio), ilgalaikė (vektorinė / failų)ir laikini juodraščiai
- **Sukurti darbo eigų karkasą**: Nuoseklūs, šakoti ir lygiagretūs agentų žingsniai
- **Integruoti įrankius**: Lengvas funkcijų iškvietimo šablonas
- **Įvertinti**: Paprastas sekimas ir kriterijais pagrįstas rezultatų vertinimas

## Būtinosios sąlygos

- Užbaigtos 1–4 sesijos
- Python su `foundry-local-sdk`, `openai`, pasirinktinai `chainlit`
- Veikia vietiniai modeliai (bent `qwen3-0.6b`)

### Kelioms platformoms skirtos aplinkos fragmentas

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

Jei agentai paleidžiami iš macOS aplinkos, o paslauga veikia nuotoliniame Windows pagrindiniame kompiuteryje:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## Demonstracijos eiga (30 min.)

### 1. Apibrėžti agentų vaidmenis ir atmintį (7 min.)

Sukurti `samples/05-agents/agents_core.py`:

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

### 2. CLI karkaso kūrimo šablonas (3 min.)

```powershell
python samples/05-agents/agents_core.py
```

### 3. Pridėti įrankio iškvietimą (7 min.)

Išplėsti naudojant `samples/05-agents/tools.py`:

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

Pakeisti `agents_core.py` kad būtų galima naudoti paprastą įrankio sintaksę: naudotojas rašo `#tool:get_time` o agentas prieš generuodamas į kontekstą įtraukia įrankio išvestį.

### 4. Orkestruota darbo eiga (6 min.)

Sukurti `samples/05-agents/orchestrator.py`:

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

### 5. Pradinis projektas: išplėsti `05-agent-architecture` (7 min.)

Pridėti:
1. Nuolatinės atminties sluoksnį (pvz., pokalbius papildant JSON eilučių įrašais)
2. Paprasti vertinimo kriterijai: faktų tikslumas / aiškumas / stiliaus vietaženkliai
3. Pasirenkama Chainlit sąsaja (du skirtukai: pokalbis ir sekimo įrašai)
4. Pasirenkama LangGraph tipo būsenų mašina (jei pridedama priklausomybė) šakojimo sprendimams

## Patikros sąrašas

```powershell
foundry run qwen3-0.6b
python samples/05-agents/orchestrator.py
```

Tikimasi struktūruotos konvejerio išvesties su pastaba apie įrankio įterpimą.

## Atminties strategijų apžvalga

| Sluoksnis | Paskirtis | Pavyzdys |
|-------|---------|---------|
| Trumpalaikė | Dialogo tęstinumas | Paskutinės N žinučių |
| Epizodinė | Sesijos prisiminimas | JSON kiekvienai sesijai |
| Semantinė | Ilgalaikė paieška | Santraukų vektorių saugykla |
| Juodraštis | Samprotavimo žingsniai | Tiesioginė minčių grandinė (privati) |

## Vertinimo kabliukai (Koncepcinis)

```python
evaluation = {
  "factuality": None,  # manual or heuristic
  "clarity": None,
  "style": None,
  "latency_sec": generation_time,
  "model": model_used
}
```

## Trikčių šalinimas

| Problema | Priežastis | Sprendimas |
|-------|------|------------|
| Pasikartojantys atsakymai | Per didelis konteksto langas/mažas | Sureguliuoti atminties lango parametrą |
| Įrankis neiškviečiamas | Neteisinga sintaksė | Naudoti `#tool:tool_name` formatą |
| Lėta orkestracija | Keli šaltieji modeliai | Iš anksto paleisti įšilimo užklausas |

## Nuorodos

- Foundry Local SDK: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- LangGraph (pasirenkama koncepcija): https://github.com/langchain-ai/langgraph
- Chainlit: https://docs.chainlit.io

---

**Sesijos trukmė**: 30 min.  
**Sudėtingumas**: Pažengusiems

## Pavyzdinis scenarijus ir seminaro sąsajos

| Seminaro scenarijus | Scenarijus | Tikslas | Užklausos pavyzdys |
|-----------------|----------|-----------|----------------|
| `samples/session05/agents_orchestrator.py` / `notebooks/session05_agents_orchestrator.ipynb` | Žinių paieškos robotas, rengiantis vadovams pritaikytas santraukas | Dviejų agentų konvejeris (tyrimas → redakcinis tobulinimas) su galimybe naudoti skirtingus modelius | Paaiškinkite, kodėl kraštinis išvedimas svarbus atitikties reikalavimams. |
| (Išplėstinė) `tools.py` koncepcija | Pridėti laiko ir žetonų skaičiavimo įrankius | Pademonstruoti paprastą įrankio iškvietimo šabloną | #įrankis:get_time |

### Scenarijaus aprašymas
Atitikties dokumentacijos komandai reikia greitai parengti vidines pažymas, pagrįstas vietinėmis žiniomis, ir nesiųsti juodraščių į debesijos paslaugas. Tyrėjo agentas surenka glaustus faktinius punktus, o redaktoriaus agentas juos perrašo taip, kad vadovams būtų aišku. Galima priskirti skirtingus modelių pseudonimus, siekiant optimizuoti delsą (greitas SLM) palyginti su stilistiniu tobulinimu (didesnis modelis tik tada, kai reikia).

### Kelių modelių aplinkos pavyzdys
```powershell
cd Workshop/samples
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=gpt-oss-20b
python -m session05.agents_orchestrator
```

### Sekimo įrašo struktūra (Pasirinktinai)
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

Išsaugokite kiekvieną žingsnį JSONL faile, kad vėliau galėtumėte įvertinti pagal kriterijus.

### Pasirenkami patobulinimai

| Tema | Patobulinimas | Nauda | Įgyvendinimo eskizas |
|-------|------------|---------|-----------------------|
| Kelių modelių vaidmenys | Skirtingi modeliai kiekvienam agentui (`AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR`) | Specializacija ir sparta | Pasirinkti pseudonimą aplinkos kintamuosiuose, iškviesti `chat_once` naudojant kiekvienam vaidmeniui skirtą pseudonimą |
| Struktūruoti sekimo įrašai | Kiekvieno veiksmo JSON sekimo įrašas(įrankis, įvestis, delsa, žetonai) | Derinimas ir vertinimas | Pridėti žodyną į sąrašą; įrašyti `.jsonl` pabaigoje |
| Atminties išsaugojimas | Iš naujo įkeliamas dialogo kontekstas | Sesijos tęstinumas | Išrašyti `Agent.memory` į `sessions/<ts>.json` |
| Įrankių registras | Dinaminis įrankių aptikimas | Išplečiamumas | Palaikyti `TOOLS` žodyną ir peržiūrėti pavadinimus/desc |
| Pakartojimas ir laukimo didinimas | Patikimos ilgos grandinės | Sumažinti laikinas triktis | Apgaubti `act` naudojant try/except ir eksponentinį laukimo didinimą |
| Vertinimas pagal kriterijus | Automatinės kokybinės etiketės | Stebėti patobulinimus | Antrinis etapas, kai modeliui pateikiama užklausa: „Įvertinkite aiškumą nuo 1 iki 5“ |
| Vektorinė atmintis | Semantinis prisiminimas | Išsamus ilgalaikis kontekstas | Įterpti santraukas, atrinkti geriausius k rezultatus į sisteminį pranešimą |
| Srautiniai atsakymai | Greičiau suvokiamas atsakas | UX patobulinimas | Kai tik bus galima, naudoti srautinį perdavimą ir perduoti dalinius žetonus |
| Deterministiniai testai | Regresijų kontrolė | Stabilus CI | Paleisti su `temperature=0`, fiksuotomis užklausų pradinėmis reikšmėmis |
| Lygiagretus šakojimas | Greitesnis tyrinėjimas | Pralaidumas | Naudoti `concurrent.futures` nepriklausomiems agentų žingsniams |

#### Sekimo įrašo pavyzdys

```python
trace.append({
    "agent": agent.name,
    "input": prompt,
    "output_tokens": getattr(usage,'completion_tokens',None),
    "latency_ms": round((end-start)*1000,2),
    "tools_used": list(tool_calls)
})
```

#### Paprasta vertinimo užklausa

```python
score_prompt = f"Rate clarity (1-5) ONLY as a number for this answer:\n{answer}"
rating, _ = chat_once(PRIMARY_ALIAS, messages=[{"role":"user","content":score_prompt}], max_tokens=4, temperature=0)
```

Išsaugoti (`answer`, `rating`) poras, kad būtų galima sudaryti istorinį kokybės grafiką.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->