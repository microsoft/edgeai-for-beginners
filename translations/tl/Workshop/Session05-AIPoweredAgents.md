# Session 5: Mabilis na Bumuo ng mga Ahenteng Pinapagana ng AI gamit ang Foundry Local

## Abstrak

Magdisenyo at mag-orkestra ng mga AI agent na may iba’t ibang tungkulin gamit ang runtime ng Foundry Local na may mababang latency at nagpapanatili ng privacy. Tutukuyin mo ang mga tungkulin ng agent, estratehiya sa memorya, mga pattern ng pagtawag sa tool, at mga execution graph. Ipinapakilala sa session ang mga pattern ng scaffolding na maaari mong palawakin gamit ang Chainlit o LangGraph. Pinalalawak ng starter project ang kasalukuyang sample na arkitektura ng agent upang magdagdag ng pagpapatuloy ng memorya at mga hook para sa pagsusuri.

## Mga Layunin sa Pagkatuto

- **Tukuyin ang mga Tungkulin**: Mga system prompt at hangganan ng kakayahan
- **Magpatupad ng Memorya**: Panandalian (pag-uusap), pangmatagalan (vector / file), at mga pansamantalang scratchpad
- **Bumuo ng Balangkas ng mga Workflow**: Sunud-sunod, nagsasanga, at magkakasabay na hakbang ng agent
- **Isama ang mga Tool**: Magaan na pattern ng pagtawag sa function tool
- **Suriin**: Pangunahing trace at pagmamarka ng kinalabasan batay sa rubric

## Mga Kinakailangan

- Nakumpleto na ang Sessions 1–4
- Python na may `foundry-local-sdk`, `openai`, opsyonal `chainlit`
- Mga lokal na modelong tumatakbo (kahit isa `qwen3-0.6b`)

### Snippet ng Kapaligirang Cross-Platform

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

Kung nagpapatakbo ng mga agent mula sa macOS laban sa remote na serbisyo ng Windows host:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## Daloy ng Demo (30 min)

### 1. Tukuyin ang mga Tungkulin ng Agent at Memorya (7 min)

Gumawa ng `samples/05-agents/agents_core.py`:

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

### 2. Pattern ng CLI Scaffolding (3 min)

```powershell
python samples/05-agents/agents_core.py
```

### 3. Magdagdag ng Pagtawag sa Tool (7 min)

Palawakin gamit ang `samples/05-agents/tools.py`:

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

Baguhin ang `agents_core.py` upang payagan ang simpleng syntax ng tool: isinusulat ng user ang `#tool:get_time` at isinasama ng agent sa konteksto ang output ng tool bago bumuo ng tugon.

### 4. Orkestradong Workflow (6 min)

Gumawa ng `samples/05-agents/orchestrator.py`:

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

### 5. Starter Project: Palawakin ang `05-agent-architecture` (7 min)

Idagdag ang:
1. Patuloy na layer ng memorya (hal., pagdaragdag ng mga pag-uusap sa JSON lines)
2. Simpleng rubric sa pagsusuri: pagiging makatotohanan / linaw / mga placeholder ng istilo
3. Opsyonal na front-end ng Chainlit (dalawang tab: pag-uusap at mga trace)
4. Opsyonal na state machine na istilong LangGraph (kung magdaragdag ng dependency) para sa mga pasyang may sangay

## Checklist ng Pagpapatunay

```powershell
foundry run qwen3-0.6b
python samples/05-agents/orchestrator.py
```

Asahan ang nakaayos na output ng pipeline na may tala tungkol sa pag-iniksyon ng tool.

## Pangkalahatang-ideya ng mga Estratehiya sa Memorya

| Layer | Layunin | Halimbawa |
|-------|---------|---------|
| Panandalian | Pagpapatuloy ng diyalogo | Huling N mensahe |
| Episodiko | Paggunita sa session | JSON bawat session |
| Semantiko | Pangmatagalang pagkuha ng impormasyon | Vector store ng mga buod |
| Scratchpad | Mga hakbang sa pangangatwiran | Inline na chain-of-thought (pribado) |

## Mga Hook sa Pagsusuri (Konseptuwal)

```python
evaluation = {
  "factuality": None,  # manual or heuristic
  "clarity": None,
  "style": None,
  "latency_sec": generation_time,
  "model": model_used
}
```

## Pag-troubleshoot

| Isyu | Sanhi | Solusyon |
|-------|------|------------|
| Paulit-ulit na mga sagot | Masyadong malaki ang context window/maliit | Isaayos ang parameter ng memory window |
| Hindi tinawag ang tool | Maling syntax | Gamitin ang `#tool:tool_name` format |
| Mabagal na orkestrasyon | Maraming cold model | Magpatakbo muna ng mga warmup prompt |

## Mga Sanggunian

- Foundry Local SDK: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- LangGraph (opsyonal na konsepto): https://github.com/langchain-ai/langgraph
- Chainlit: https://docs.chainlit.io

---

**Tagal ng Session**: 30 min  
**Antas ng Hirap**: Mataas

## Sample na Sitwasyon at Pagmamapa ng Workshop

| Script ng Workshop | Sitwasyon | Layunin | Halimbawang Prompt |
|-----------------|----------|-----------|----------------|
| `samples/session05/agents_orchestrator.py` / `notebooks/session05_agents_orchestrator.ipynb` | Bot sa pagsasaliksik ng kaalaman na gumagawa ng mga buod na angkop sa mga ehekutibo | Pipeline na may dalawang agent (pagsasaliksik → pag-edit para pagandahin ang pagkakasulat) na may opsyonal na magkakaibang modelo | Ipaliwanag kung bakit mahalaga ang edge inference para sa pagsunod sa mga regulasyon. |
| (Pinalawak na) `tools.py` konsepto | Magdagdag ng mga tool sa pagtatantiya ng oras at token | Ipakita ang magaan na pattern ng pagtawag sa tool | #tool:get_time |

### Salaysay ng Sitwasyon
Kailangan ng pangkat na naghahanda ng dokumentasyon para sa pagsunod sa mga regulasyon ng mabilis na panloob na mga briefing mula sa lokal na kaalaman nang hindi ipinapadala ang mga draft sa mga cloud service. Nangangalap ang isang researcher agent ng maiikli at makatotohanang puntos; muling isinusulat naman ito ng isang editor agent para maging malinaw sa mga ehekutibo. Maaaring magtalaga ng magkakaibang alias ng modelo upang ma-optimize ang latency (mabilis na SLM) kumpara sa pinahusay na istilo (mas malaking modelo lamang kapag kailangan).

### Halimbawang Kapaligirang Multi-Model
```powershell
cd Workshop/samples
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=gpt-oss-20b
python -m session05.agents_orchestrator
```

### Istruktura ng Trace (Opsyonal)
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

Ituloy ang bawat hakbang sa isang JSONL file para mamarkahan gamit ang rubric sa ibang pagkakataon.

### Mga Opsyonal na Pagpapahusay

| Tema | Pagpapahusay | Benepisyo | Balangkas ng Pagpapatupad |
|-------|------------|---------|-----------------------|
| Mga Tungkulin ng Multi-Model | Magkakaibang modelo para sa bawat agent (`AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR`) | Espesyalisasyon at bilis | Pumili ng mga alias env var, tumawag sa `chat_once` gamit ang alias para sa bawat tungkulin |
| Mga Nakaayos na Trace | JSON trace ng bawat pagkilos(tool,input,latency,tokens) | Pag-debug at pagsusuri | Idagdag ang dict sa isang listahan; isulat ito `.jsonl` sa dulo |
| Pagpapatuloy ng Memorya | Muling maikakargang konteksto ng diyalogo | Pagpapatuloy ng session | I-dump ang `Agent.memory` sa `sessions/<ts>.json` |
| Registry ng Tool | Dinamikong pagtuklas ng tool | Napapalawak | Panatilihin ang `TOOLS` dict at siyasatin ang mga pangalan/desc |
| Muling Pagsubok at Backoff | Matatag na mahahabang chain | Bawasan ang mga pansamantalang pagkabigo | I-wrap ang `act` gamit ang try/except at exponential backoff |
| Pagmamarka Gamit ang Rubric | Mga awtomatikong kwalitatibong label | Subaybayan ang mga pagpapabuti | Ikalawang yugto ng pag-prompt sa modelo: "Markahan ang linaw mula 1–5" |
| Vector Memory | Semantikong paggunita | Masaganang pangmatagalang konteksto | I-embed ang mga buod, kunin ang top-k at ilagay sa system message |
| Mga Streaming na Tugon | Mas mabilis na pakiramdam ng pagtugon | Pagpapahusay sa UX | Gumamit ng streaming kapag available na at mag-flush ng mga bahagyang token |
| Mga Deterministikong Pagsubok | Pagkontrol sa regression | Matatag na CI | Patakbuhin gamit ang `temperature=0`, at mga nakapirming prompt seed |
| Sabay-sabay na Pagsasanga | Mas mabilis na paggalugad | Throughput | Gamitin ang `concurrent.futures` para sa mga hakbang ng agent na magkakahiwalay |

#### Halimbawa ng Trace Record

```python
trace.append({
    "agent": agent.name,
    "input": prompt,
    "output_tokens": getattr(usage,'completion_tokens',None),
    "latency_ms": round((end-start)*1000,2),
    "tools_used": list(tool_calls)
})
```

#### Simpleng Prompt sa Pagsusuri

```python
score_prompt = f"Rate clarity (1-5) ONLY as a number for this answer:\n{answer}"
rating, _ = chat_once(PRIMARY_ALIAS, messages=[{"role":"user","content":score_prompt}], max_tokens=4, temperature=0)
```

Ituloy ang (`answer`, `rating`) mga pares upang makabuo ng makasaysayang graph ng kalidad.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->