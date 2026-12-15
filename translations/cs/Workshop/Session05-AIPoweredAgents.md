# Lekce 5: Rychlá tvorba agentů s umělou inteligencí pomocí Foundry Local

## Abstrakt

Navrhněte a koordinujte víceagentní systémy s různými rolemi s využitím runtime Foundry Local s nízkou latencí a ochranou soukromí. Definujete role agentů, strategie správy paměti, způsoby volání nástrojů a grafy vykonávání. Lekce představuje vzory pro vytvoření základní struktury, které můžete rozšířit pomocí Chainlit nebo LangGraph. Výchozí projekt rozšiřuje stávající ukázkovou architekturu agentů o trvalé ukládání paměti a háčky pro vyhodnocování.

## Cíle vzdělávání

- **Definovat role**: Systémové prompty a hranice schopností
- **Implementovat paměť**: Krátkodobá (konverzace), dlouhodobá (vektorová / souborová), dočasné pracovní poznámky
- **Vytvořit základ pracovních postupů**: Sekvenční, větvené a paralelní kroky agentů
- **Integrovat nástroje**: Odlehčený vzor volání funkčních nástrojů
- **Vyhodnocovat**: Základní trasování a bodování výsledků podle kritérií

## Předpoklady

- Dokončené lekce 1–4
- Python s `foundry-local-sdk`, `openai`, volitelně `chainlit`
- Spuštěné místní modely (alespoň `qwen3-0.6b`)

### Ukázka prostředí napříč platformami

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

Pokud spouštíte agenty z macOS vůči vzdálené službě hostované ve Windows:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## Průběh ukázky (30 min)

### 1. Definování rolí agentů a paměti (7 min)

Vytvořte `samples/05-agents/agents_core.py`:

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

### 2. Vzor vytvoření základní struktury pomocí CLI (3 min)

```powershell
python samples/05-agents/agents_core.py
```

### 3. Přidání volání nástrojů (7 min)

Rozšiřte pomocí `samples/05-agents/tools.py`:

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

Upravte `agents_core.py` tak, aby umožňoval jednoduchou syntaxi nástrojů: uživatel napíše `#tool:get_time` a agent před generováním rozšíří výstup nástroje do kontextu.

### 4. Koordinovaný pracovní postup (6 min)

Vytvořte `samples/05-agents/orchestrator.py`:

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

### 5. Výchozí projekt: Rozšíření `05-agent-architecture` (7 min)

Přidejte:
1. Vrstva trvalé paměti (např. připojování konverzací ve formátu JSON Lines)
2. Jednoduchá hodnoticí kritéria: faktická správnost / srozumitelnost / zástupné prvky stylu
3. Volitelné rozhraní Chainlit (dvě karty: konverzace a trasování)
4. Volitelný stavový automat ve stylu LangGraph (pokud přidáte závislost) pro rozhodování o větvení

## Kontrolní seznam ověření

```powershell
foundry run qwen3-0.6b
python samples/05-agents/orchestrator.py
```

Očekávejte strukturovaný výstup pipeline s poznámkou o vložení nástroje.

## Přehled strategií správy paměti

| Vrstva | Účel | Příklad |
|-------|---------|---------|
| Krátkodobá | Návaznost dialogu | Posledních N zpráv |
| Epizodická | Vybavení relace | JSON pro každou relaci |
| Sémantická | Dlouhodobé vyhledávání | Vektorové úložiště souhrnů |
| Pracovní poznámky | Kroky uvažování | Vložený řetězec myšlenek (soukromý) |

## Háčky pro vyhodnocování (Koncepční)

```python
evaluation = {
  "factuality": None,  # manual or heuristic
  "clarity": None,
  "style": None,
  "latency_sec": generation_time,
  "model": model_used
}
```

## Řešení problémů

| Problém | Příčina | Řešení |
|-------|------|------------|
| Opakující se odpovědi | Příliš velké kontextové okno/malé | Upravte parametr okna paměti |
| Nástroj nebyl vyvolán | Nesprávná syntaxe | Použijte `#tool:tool_name` formát |
| Pomalá koordinace | Více modelů se studeným startem | Předběžné zahřívací prompty |

## Reference

- Foundry Local SDK: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- LangGraph (volitelný koncept): https://github.com/langchain-ai/langgraph
- Chainlit: https://docs.chainlit.io

---

**Délka lekce**: 30 min  
**Obtížnost**: Pokročilá

## Ukázkový scénář a mapování workshopu

| Scénář workshopu | Scénář | Cíl | Ukázkový prompt |
|-----------------|----------|-----------|----------------|
| `samples/session05/agents_orchestrator.py` / `notebooks/session05_agents_orchestrator.ipynb` | Bot pro výzkum znalostí vytvářející souhrny vhodné pro vedoucí pracovníky | Pipeline se dvěma agenty (výzkum → redakční úpravy) s možností použití různých modelů | Vysvětlete, proč je odvozování na okraji sítě důležité z hlediska souladu s předpisy. |
| (Rozšířený) `tools.py` koncept | Přidání nástrojů pro odhad času a počtu tokenů | Ukázka odlehčeného vzoru volání nástrojů | #nástroj:get_time |

### Popis scénáře
Tým pro dokumentaci souladu s předpisy potřebuje rychle vytvářet interní stručné podklady z místních znalostí, aniž by odesílal koncepty do cloudových služeb. Výzkumný agent shromažďuje stručné faktické body; redakční agent je přeformuluje tak, aby byly srozumitelné vedoucím pracovníkům. Pro optimalizaci latence lze přiřadit různé aliasy modelů (rychlý SLM) oproti stylistickému vylepšení (větší model pouze v případě potřeby).

### Příklad prostředí s více modely
```powershell
cd Workshop/samples
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=gpt-oss-20b
python -m session05.agents_orchestrator
```

### Struktura trasování (Volitelné)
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

Každý krok ukládejte do souboru JSONL pro pozdější bodování podle kritérií.

### Volitelná vylepšení

| Téma | Vylepšení | Přínos | Náčrt implementace |
|-------|------------|---------|-----------------------|
| Role více modelů | Různé modely pro jednotlivé agenty (`AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR`) | Specializace a rychlost | Vyberte alias z proměnných prostředí, zavolejte `chat_once` s aliasem pro danou roli |
| Strukturované trasování | Trasování každé akce ve formátu JSON(nástroj, vstup, latence, tokeny) | Ladění a vyhodnocování | Připojte slovník k seznamu; na konci jej zapište `.jsonl` na konci |
| Trvalé ukládání paměti | Znovu načitatelný kontext dialogu | Návaznost relace | Uložte `Agent.memory` do `sessions/<ts>.json` |
| Registr nástrojů | Dynamické vyhledávání nástrojů | Rozšiřitelnost | Udržujte `TOOLS` slovník a zjišťujte názvy/popis |
| Opakování pokusů a exponenciální prodleva | Odolné dlouhé řetězce | Omezení přechodných selhání | Obalte `act` pomocí try/except a exponenciální prodlevy |
| Bodování podle kritérií | Automatizované kvalitativní štítky | Sledování zlepšení | Druhý průchod s promptem pro model: „Ohodnoť srozumitelnost od 1 do 5“ |
| Vektorová paměť | Sémantické vybavování | Bohatý dlouhodobý kontext | Vložte souhrny a načtěte top-k výsledků do systémové zprávy |
| Streamované odpovědi | Rychlejší subjektivně vnímaná odezva | Vylepšení uživatelského prostředí | Jakmile bude streamování dostupné, použijte ho a průběžně odesílejte dílčí tokeny |
| Deterministické testy | Kontrola regresí | Stabilní CI | Spusťte s `temperature=0`, pevně nastavenými počátečními hodnotami promptu |
| Paralelní větvení | Rychlejší průzkum | Propustnost | Použijte `concurrent.futures` pro nezávislé kroky agentů |

#### Příklad záznamu trasování

```python
trace.append({
    "agent": agent.name,
    "input": prompt,
    "output_tokens": getattr(usage,'completion_tokens',None),
    "latency_ms": round((end-start)*1000,2),
    "tools_used": list(tool_calls)
})
```

#### Jednoduchý hodnoticí prompt

```python
score_prompt = f"Rate clarity (1-5) ONLY as a number for this answer:\n{answer}"
rating, _ = chat_once(PRIMARY_ALIAS, messages=[{"role":"user","content":score_prompt}], max_tokens=4, temperature=0)
```

Ukládejte (`answer`, `rating`) dvojice k sestavení historického grafu kvality.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->