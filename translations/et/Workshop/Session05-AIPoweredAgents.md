# 5. sessioon: loo Foundry Localiga kiiresti tehisintellektil põhinevaid agente

## Kokkuvõte

Kavanda ja orkestreeri mitme rolliga tehisintellekti agente, kasutades Foundry Locali väikese latentsuse ja privaatsust tagavat käituskeskkonda. Määratled agentide rollid, mälustrateegiad, tööriistade väljakutsumise mustrid ja täitmisgraafid. Sessioon tutvustab karkassi loomise mustreid, mida saad laiendada Chainliti või LangGraphiga. Alustusprojekt laiendab olemasolevat agentide arhitektuuri näidet, lisades mälu püsivuse ja hindamise konksud.

## Õpieesmärgid

- **Määra rollid**: Süsteemiviibad ja võimekuse piirid
- **Rakenda mälu**: Lühiajaline (vestlus), pikaajaline (vektor / fail), ajutised märkmelehed
- **Loo töövoogude karkass**: Järjestikused, hargnevad ja paralleelsed agendisammud
- **Integreeri tööriistad**: Kergekaaluline funktsioonide tööriistakutse muster
- **Hinda**: Põhiline jälg ja hindamisrubriigil põhinev tulemuse hindamine

## Eeltingimused

- Sessioonid 1–4 läbitud
- Python koos `foundry-local-sdk`, `openai`valikuline `chainlit`
- Kohalikud mudelid töötavad (vähemalt `qwen3-0.6b`)

### Platvormideülene keskkonnakoodinäide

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

Kui käitad agente macOS-ist kaug-Windowsi hosti teenuse vastu:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## Demokava (30 min)

### 1. Määra agentide rollid ja mälu (7 min)

Loo `samples/05-agents/agents_core.py`:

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

### 2. CLI karkassi loomise muster (3 min)

```powershell
python samples/05-agents/agents_core.py
```

### 3. Lisa tööriista väljakutse (7 min)

Laienda, kasutades `samples/05-agents/tools.py`:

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

Muuda `agents_core.py` nii, et see lubaks lihtsat tööriistasüntaksit: kasutaja kirjutab `#tool:get_time` ja agent lisab enne genereerimist tööriista väljundi konteksti.

### 4. Orkestreeritud töövoog (6 min)

Loo `samples/05-agents/orchestrator.py`:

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

### 5. Alustusprojekt: laiendamine `05-agent-architecture` (7 min)

Lisa:
1. Püsiv mälukiht (nt vestluste lisamine JSON-ridadena)
2. Lihtne hindamisrubriik: faktitäpsus / selgus / stiili kohatäitjad
3. Valikuline Chainliti kasutajaliides (kaks vahekaarti: vestlus ja jäljed)
4. Valikuline LangGraphi stiilis olekumasin (kui lisad sõltuvuse) hargnemisotsuste jaoks

## Valideerimise kontroll-loend

```powershell
foundry run qwen3-0.6b
python samples/05-agents/orchestrator.py
```

Oota struktureeritud konveieri väljundit koos tööriista sisestamise märkusega.

## Mälustrateegiate ülevaade

| Kiht | Eesmärk | Näide |
|-------|---------|---------|
| Lühiajaline | Dialoogi järjepidevus | Viimased N sõnumit |
| Episoodiline | Sessiooni meenutamine | JSON iga sessiooni kohta |
| Semantiline | Pikaajaline otsing | Kokkuvõtete vektorsalv |
| Märkmeleht | Arutluskäigu sammud | Mõtteahela tekstisisene kuvamine (privaatne) |

## Hindamise konksud (Kontseptuaalne)

```python
evaluation = {
  "factuality": None,  # manual or heuristic
  "clarity": None,
  "style": None,
  "latency_sec": generation_time,
  "model": model_used
}
```

## Tõrkeotsing

| Probleem | Põhjus | Lahendus |
|-------|------|------------|
| Korduvad vastused | Kontekstiaken on liiga suur/väike | Kohanda mäluakna parameetrit |
| Tööriista ei kutsutud välja | Vale süntaks | Kasuta `#tool:tool_name` vormingut |
| Aeglane orkestreerimine | Mitu külma mudelit | Käivita soojendusviibad enne kasutamist |

## Viited

- Foundry Locali SDK: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- LangGraph (valikuline mõiste): https://github.com/langchain-ai/langgraph
- Chainlit: https://docs.chainlit.io

---

**Sessiooni kestus**: 30 min  
**Raskusaste**: Edasijõudnu

## Näidisstsenaarium ja töötoa seostamine

| Töötoa skript | Stsenaarium | Eesmärk | Viiba näide |
|-----------------|----------|-----------|----------------|
| `samples/session05/agents_orchestrator.py` / `notebooks/session05_agents_orchestrator.ipynb` | Teadmusuuringute bot, mis koostab juhtidele sobivaid kokkuvõtteid | Kahe agendiga konveier (uuring → toimetuslik viimistlus) valikuliselt eri mudelitega | Selgita, miks servaarvutus on vastavuse tagamiseks oluline. |
| (Laiendatud) `tools.py` mõiste | Lisa aja- ja tokenikasutuse hindamise tööriistad | Näita kergekaalulist tööriista väljakutsumise mustrit | #tööriist:get_time |

### Stsenaariumi kirjeldus
Vastavusdokumentatsiooni meeskond vajab kiireid sisemisi kokkuvõtteid, mis põhinevad kohalikul teadmusel, ilma et mustandeid pilveteenustesse saadetaks. Uurijaagent kogub lühikesed faktipunktid; toimetajaagent sõnastab need juhtidele arusaadavalt ümber. Latentsuse optimeerimiseks saab määrata eri mudelite aliased (kiire väike keelemudel) võrreldes stiililise viimistlusega (suurem mudel ainult vajaduse korral).

### Mitme mudeliga keskkonna näide
```powershell
cd Workshop/samples
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=gpt-oss-20b
python -m session05.agents_orchestrator
```

### Jälje struktuur (Valikuline)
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

Salvesta iga samm JSONL-faili, et seda hiljem hindamisrubriigi järgi hinnata.

### Valikulised täiendused

| Teema | Täiendus | Kasu | Teostuse visand |
|-------|------------|---------|-----------------------|
| Mitme mudeli rollid | Eri mudelid iga agendi jaoks (`AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR`) | Spetsialiseerumine ja kiirus | Vali aliased keskkonnamuutujatest, kutsu välja `chat_once` rollipõhise aliasega |
| Struktureeritud jäljed | Iga toimingu JSON-jälg(tööriist, sisend, latentsus, tokenid) | Silumine ja hindamine | Lisa sõnastik loendisse; kirjuta `.jsonl` lõpus |
| Mälu püsivus | Taaslaaditav dialoogikontekst | Sessiooni järjepidevus | Salvesta `Agent.memory` asukohta `sessions/<ts>.json` |
| Tööriistaregister | Dünaamiline tööriistade avastamine | Laiendatavus | Halda `TOOLS` sõnastikku ja tuvasta nimed introspektsiooni abil/kirjeldus |
| Uuesti proovimine ja viivitusega korduskatse | Töökindlad pikad ahelad | Vähenda ajutisi tõrkeid | Ümbritse `act` try-ga/except-i ja eksponentsiaalse viivitusega korduskatsega |
| Hindamisrubriigi alusel hindamine | Automatiseeritud kvalitatiivsed sildid | Jälgi täiustusi | Teisene päring mudelile: „Hinda selgust skaalal 1–5“ |
| Vektormälu | Semantiline meenutamine | Rikkalik pikaajaline kontekst | Manusta kokkuvõtted, too parimad k süsteemisõnumisse |
| Voogvastused | Tajutavalt kiirem vastamine | Kasutuskogemuse parendus | Kasuta voogedastust, kui see on saadaval, ja saada osalised tokenid kohe välja |
| Deterministlikud testid | Regressioonide kontroll | Stabiilne CI | Käivita koos `temperature=0`, fikseeritud viibaseemnetega |
| Paralleelne hargnemine | Kiirem uurimine | Läbilaskevõime | Kasuta `concurrent.futures` sõltumatute agendisammude jaoks |

#### Jäljekirje näide

```python
trace.append({
    "agent": agent.name,
    "input": prompt,
    "output_tokens": getattr(usage,'completion_tokens',None),
    "latency_ms": round((end-start)*1000,2),
    "tools_used": list(tool_calls)
})
```

#### Lihtne hindamisviip

```python
score_prompt = f"Rate clarity (1-5) ONLY as a number for this answer:\n{answer}"
rating, _ = chat_once(PRIMARY_ALIAS, messages=[{"role":"user","content":score_prompt}], max_tokens=4, temperature=0)
```

Salvesta (`answer`, `rating`) paarid ajaloolise kvaliteedigraafiku koostamiseks.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->