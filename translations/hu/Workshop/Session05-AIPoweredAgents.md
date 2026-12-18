# 5. alkalom: AI-alapú ügynökök gyors létrehozása a Foundry Local használatával

## Összefoglaló

Tervezzen és hangoljon össze több szerepkörű AI-ügynököket a Foundry Local alacsony késleltetésű, adatvédelmet biztosító futtatókörnyezetével. Határozza meg az ügynökszerepeket, a memóriakezelési stratégiákat, az eszközhívási mintákat és a végrehajtási gráfokat. Az alkalom bemutatja azokat a kiinduló mintákat, amelyeket Chainlit vagy LangGraph használatával bővíthet. A kezdőprojekt a meglévő ügynökarchitektúra-mintát bővíti a memória megőrzésével és az értékelési horgokkal.

## Tanulási célok

- **Szerepkörök meghatározása**: Rendszerpromptok és képességhatárok
- **Memória megvalósítása**: Rövid távú (beszélgetési), hosszú távú (vektoros / fájlalapú)és ideiglenes jegyzettömbök
- **Munkafolyamatok kialakítása**: Szekvenciális, elágazó és párhuzamos ügynöklépések
- **Eszközök integrálása**: Könnyű függvényhívási minta eszközökhöz
- **Értékelés**: Alapvető nyomkövetés és rubrikaalapú eredménypontozás

## Előfeltételek

- Az 1–4. alkalom elvégzése
- Python használata `foundry-local-sdk`, `openai`, opcionális `chainlit`
- Helyben futó modellek (legalább `qwen3-0.6b`)

### Platformfüggetlen környezeti kódrészlet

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

Ha az ügynököket macOS-ről, egy távoli Windows-gépen futó szolgáltatás használatával futtatja:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## Bemutató menete (30 perc)

### 1. Ügynökszerepek és memória meghatározása (7 perc)

Hozzon létre egyet: `samples/05-agents/agents_core.py`:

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

### 2. CLI-alapú kialakítási minta (3 perc)

```powershell
python samples/05-agents/agents_core.py
```

### 3. Eszközhívás hozzáadása (7 perc)

Bővítse ezzel: `samples/05-agents/tools.py`:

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

Módosítsa a következőt: `agents_core.py` hogy egyszerű eszközszintaxist tegyen lehetővé: a felhasználó ezt írja be: `#tool:get_time` az ügynök pedig a generálás előtt beilleszti az eszköz kimenetét a kontextusba.

### 4. Összehangolt munkafolyamat (6 perc)

Hozzon létre egyet: `samples/05-agents/orchestrator.py`:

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

### 5. Kezdőprojekt: bővítés `05-agent-architecture` (7 perc)

Adja hozzá:
1. Tartós memóriaréteg (például a beszélgetések hozzáfűzése JSON-sorok formájában)
2. Egyszerű értékelési rubrika: tényszerűség / érthetőség / stílushelyőrzők
3. Opcionális Chainlit-felület (két lap: beszélgetés és nyomkövetések)
4. Opcionális, LangGraph-stílusú állapotgép (függőség hozzáadása esetén) elágazási döntésekhez

## Ellenőrzőlista

```powershell
foundry run qwen3-0.6b
python samples/05-agents/orchestrator.py
```

A kimenetben strukturált folyamatot és az eszköz beillesztésére vonatkozó megjegyzést várjon.

## A memóriakezelési stratégiák áttekintése

| Réteg | Cél | Példa |
|-------|---------|---------|
| Rövid távú | Párbeszéd folytonossága | Utolsó N üzenet |
| Epizodikus | Munkamenet felidézése | JSON munkamenetenként |
| Szemantikus | Hosszú távú visszakeresés | Összefoglalók vektortára |
| Jegyzettömb | Gondolatmenet lépései | Beágyazott gondolatmenet (privát) |

## Értékelési horgok (Elméleti)

```python
evaluation = {
  "factuality": None,  # manual or heuristic
  "clarity": None,
  "style": None,
  "latency_sec": generation_time,
  "model": model_used
}
```

## Hibaelhárítás

| Probléma | Ok | Megoldás |
|-------|------|------------|
| Ismétlődő válaszok | Túl nagy kontextusablak/kicsi | Hangolja a memóriakeret paraméterét |
| Az eszköz nem hívódik meg | Hibás szintaxis | Használja ezt: `#tool:tool_name` formátum |
| Lassú összehangolás | Több hidegen induló modell | Futtasson előzetesen bemelegítő promptokat |

## Hivatkozások

- Foundry Local SDK: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- LangGraph (opcionális koncepció): https://github.com/langchain-ai/langgraph
- Chainlit: https://docs.chainlit.io

---

**Az alkalom időtartama**: 30 perc  
**Nehézség**: Haladó

## Példaforgatókönyv és a workshophoz való illesztés

| Workshop-forgatókönyv | Forgatókönyv | Cél | Példaprompt |
|-----------------|----------|-----------|----------------|
| `samples/session05/agents_orchestrator.py` / `notebooks/session05_agents_orchestrator.ipynb` | Vezetőknek szánt összefoglalókat készítő tudáskutató bot | Kétügynökös folyamat (kutatás → szerkesztői csiszolás) opcionálisan különböző modellekkel | Magyarázza el, miért fontos a peremhálózati következtetés a megfelelőség szempontjából. |
| (Kibővített) `tools.py` koncepció | Idő- és tokenbecslő eszközök hozzáadása | Könnyű eszközhívási minta bemutatása | #eszköz:get_time |

### A forgatókönyv leírása
A megfelelőségi dokumentációs csapatnak gyors, belső tájékoztatókra van szüksége, amelyeket helyi tudásforrásokból állítanak össze, anélkül hogy a piszkozatokat felhőszolgáltatásoknak küldenék el. Egy kutatóügynök tömör, tényszerű pontokat gyűjt; egy szerkesztőügynök pedig a vezetők számára világosabbá fogalmazza át őket. A késleltetés optimalizálására különböző modellálnevek rendelhetők hozzá. (gyors SLM) a stílusbeli finomítással szemben (nagyobb modell csak szükség esetén).

### Példa többmodelles környezetre
```powershell
cd Workshop/samples
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=gpt-oss-20b
python -m session05.agents_orchestrator
```

### Nyomkövetés felépítése (Opcionális)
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

Minden lépést mentsen JSONL-fájlba a későbbi rubrikaalapú pontozáshoz.

### Opcionális továbbfejlesztések

| Téma | Továbbfejlesztés | Előny | Megvalósítási vázlat |
|-------|------------|---------|-----------------------|
| Többmodellű szerepkörök | Külön modellek ügynökönként (`AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR`) | Szakosodás és sebesség | Válasszon álnevet a környezeti változók alapján, és hívja meg a következőt: `chat_once` szerepkörönkénti álnévvel |
| Strukturált nyomkövetések | JSON-nyomkövetés minden műveletről(eszköz, bemenet, késleltetés, tokenek) | Hibakeresés és értékelés | Fűzzön egy szótárat a listához; írja ki `.jsonl` a végén |
| Memória megőrzése | Újratölthető párbeszédkontextus | Munkamenetek közötti folytonosság | Írja ki `Agent.memory` a következőbe: `sessions/<ts>.json` |
| Eszköznyilvántartás | Dinamikus eszközfelderítés | Bővíthetőség | Tartsa karban a következőt: `TOOLS` szótár, és vizsgálja meg a neveket/leírás |
| Újrapróbálkozás és visszalépés | Robusztus, hosszú láncok | Az átmeneti hibák csökkentése | Csomagolja be a következőt: `act` try/except és exponenciális várakozás |
| Rubrikapontozás | Automatikus minőségi címkék | A fejlődés nyomon követése | Második körös prompt a modellnek: „Értékelje az érthetőséget 1–5-ig” |
| Vektormemória | Szemantikus felidézés | Gazdag, hosszú távú kontextus | Ágyazza be az összefoglalókat, majd kérje le a legjobb k elemet a rendszerüzenetbe |
| Válaszok folyamatos közvetítése | Gyorsabbnak érzékelt válasz | Felhasználói élmény javítása | Használjon adatfolyamot, amikor elérhető, és továbbítsa a részleges tokeneket |
| Determinisztikus tesztek | Regressziók ellenőrzése | Stabil CI | Futtassa a következővel: `temperature=0`, rögzített promptmagokkal |
| Párhuzamos elágazás | Gyorsabb feltárás | Áteresztőképesség | Használja a következőt: `concurrent.futures` független ügynöklépésekhez |

#### Példa nyomkövetési rekordra

```python
trace.append({
    "agent": agent.name,
    "input": prompt,
    "output_tokens": getattr(usage,'completion_tokens',None),
    "latency_ms": round((end-start)*1000,2),
    "tools_used": list(tool_calls)
})
```

#### Egyszerű értékelő prompt

```python
score_prompt = f"Rate clarity (1-5) ONLY as a number for this answer:\n{answer}"
rating, _ = chat_once(PRIMARY_ALIAS, messages=[{"role":"user","content":score_prompt}], max_tokens=4, temperature=0)
```

Őrizze meg a következőket: (`answer`, `rating`) párokat, hogy időbeli minőségi grafikont készíthessen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->