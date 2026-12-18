# Session 5: Foundry Local ဖြင့် AI စွမ်းအားသုံး Agent များကို လျင်မြန်စွာ တည်ဆောက်ခြင်း

## အကျဉ်းချုပ်

Foundry Local ၏ latency နည်းပြီး ကိုယ်ရေးအချက်အလက်ကို ကာကွယ်ပေးသော runtime ကို အသုံးချကာ အခန်းကဏ္ဍမျိုးစုံရှိ AI agent များကို ဒီဇိုင်းဆွဲ၍ စီမံညွှန်ကြားပါ။ Agent အခန်းကဏ္ဍများ၊ memory နည်းဗျူဟာများ၊ tool ခေါ်ယူမှုပုံစံများနှင့် execution graph များကို သတ်မှတ်ပါမည်။ Chainlit သို့မဟုတ် LangGraph ဖြင့် တိုးချဲ့နိုင်သော scaffolding ပုံစံများကို ဤအစီအစဉ်တွင် မိတ်ဆက်ပါမည်။ Starter project သည် ရှိပြီးသား agent architecture နမူနာကို အခြေခံ၍ memory ဆက်လက်သိမ်းဆည်းမှုနှင့် evaluation ချိတ်ဆက်ရန်အချက်များကို ထည့်သွင်းထားသည်။

## သင်ယူရမည့် ရည်မှန်းချက်များ

- **အခန်းကဏ္ဍများ သတ်မှတ်ခြင်း**: System prompt များနှင့် လုပ်ဆောင်နိုင်စွမ်း၏ အကန့်အသတ်များ
- **Memory ကို အကောင်အထည်ဖော်ခြင်း**: ကာလတို (စကားဝိုင်း)၊ ကာလရှည် (vector / ဖိုင်)၊ ယာယီ scratchpad များ
- **Workflow များကို တည်ဆောက်ခြင်း**: အစဉ်လိုက်၊ ခွဲထွက်သွားသော၊ နှင့် အပြိုင်လုပ်ဆောင်သော agent အဆင့်များ
- **Tool များ ပေါင်းစပ်ခြင်း**: ပေါ့ပါးသော function tool ခေါ်ယူမှုပုံစံ
- **အကဲဖြတ်ခြင်း**: အခြေခံ trace နှင့် rubric အခြေပြု ရလဒ်အမှတ်ပေးခြင်း

## ကြိုတင်လိုအပ်ချက်များ

- အစီအစဉ် 1–4 ပြီးစီးထားခြင်း
- Python ကို အသုံးပြုပြီး `foundry-local-sdk`, `openai`၊ ရွေးချယ်နိုင်သည် `chainlit`
- Local model များ အလုပ်လုပ်နေပြီး (အနည်းဆုံး `qwen3-0.6b`)

### ပလက်ဖောင်းစုံ ပတ်ဝန်းကျင်အတွက် အတိုချုံးကုဒ်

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

macOS မှ agent များကို remote Windows host service နှင့် ချိတ်ဆက်အသုံးပြုပါက:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## သရုပ်ပြအစီအစဉ် (မိနစ် 30)

### 1. Agent အခန်းကဏ္ဍများနှင့် Memory သတ်မှတ်ခြင်း (7 မိနစ်)

ဖန်တီးပါ `samples/05-agents/agents_core.py`:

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

### 2. CLI Scaffolding ပုံစံ (3 မိနစ်)

```powershell
python samples/05-agents/agents_core.py
```

### 3. Tool ခေါ်ယူမှု ထည့်သွင်းခြင်း (7 မိနစ်)

ဖြင့် တိုးချဲ့ပါ `samples/05-agents/tools.py`:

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

ပြင်ဆင်ပါ `agents_core.py` ရိုးရှင်းသော tool syntax ကို ခွင့်ပြုရန်: အသုံးပြုသူက ရေးသားသည် `#tool:get_time` ပြီးနောက် agent သည် ထုတ်လုပ်ခြင်းမပြုမီ tool output ကို context ထဲသို့ ထည့်သွင်းပေးသည်။

### 4. စီမံညွှန်ကြားထားသော Workflow (6 မိနစ်)

ဖန်တီးပါ `samples/05-agents/orchestrator.py`:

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

### 5. Starter Project ကို တိုးချဲ့ခြင်း `05-agent-architecture` (7 မိနစ်)

ထည့်ပါ:
1. ဆက်လက်သိမ်းဆည်းနိုင်သော memory အလွှာ (ဥပမာ၊ စကားဝိုင်းများကို JSON lines ဖြင့် အဆက်မပြတ် ထည့်သွင်းသိမ်းဆည်းခြင်း)
2. ရိုးရှင်းသော အကဲဖြတ် rubric: အချက်အလက်မှန်ကန်မှု / ရှင်းလင်းမှု / စတိုင်အတွက် နေရာလွတ်များ
3. ရွေးချယ်နိုင်သော Chainlit ရှေ့ပိုင်း (tab နှစ်ခု: စကားဝိုင်းနှင့် trace များ)
4. ရွေးချယ်နိုင်သော LangGraph ပုံစံ state machine (dependency ထည့်မည်ဆိုပါက) ခွဲထွက်ဆုံးဖြတ်ချက်များအတွက်

## အတည်ပြုစစ်ဆေးရန် စာရင်း

```powershell
foundry run qwen3-0.6b
python samples/05-agents/orchestrator.py
```

tool ထည့်သွင်းထားကြောင်း မှတ်ချက်ပါသော ဖွဲ့စည်းပုံကျ pipeline output ကို မျှော်လင့်ပါ။

## Memory နည်းဗျူဟာများ၏ အကျဉ်းချုပ်

| အလွှာ | ရည်ရွယ်ချက် | ဥပမာ |
|-------|---------|---------|
| ကာလတို | ဆွေးနွေးမှု ဆက်လက်ဖြစ်ပေါ်မှု | နောက်ဆုံး N ခုသော စာတိုများ |
| ဖြစ်စဉ်အခြေပြု | Session ကို ပြန်လည်မှတ်မိခြင်း | Session တစ်ခုစီအတွက် JSON |
| အဓိပ္ပာယ်ဆိုင်ရာ | ကာလရှည် ပြန်လည်ရှာဖွေခြင်း | အနှစ်ချုပ်များ၏ vector store |
| Scratchpad | ဆင်ခြင်မှုအဆင့်များ | အတွင်းပိုင်း chain-of-thought (သီးသန့်) |

## အကဲဖြတ်မှု ချိတ်ဆက်ရန်အချက်များ (သဘောတရားပိုင်း)

```python
evaluation = {
  "factuality": None,  # manual or heuristic
  "clarity": None,
  "style": None,
  "latency_sec": generation_time,
  "model": model_used
}
```

## ပြဿနာဖြေရှင်းခြင်း

| ပြဿနာ | အကြောင်းရင်း | ဖြေရှင်းနည်း |
|-------|------|------------|
| ထပ်ခါတလဲလဲ ဖြေဆိုခြင်း | Context window အလွန်ကြီးခြင်း/သေးငယ် | memory window ပါရာမီတာကို ချိန်ညှိပါ |
| Tool ကို မခေါ်ယူခြင်း | syntax မှားနေခြင်း | အသုံးပြုပါ `#tool:tool_name` ပုံစံ |
| Orchestration နှေးကွေးခြင်း | အေးနေသော model အများအပြား | ကြိုတင်လုပ်ဆောင်သည့် warmup prompt များ |

## ကိုးကားချက်များ

- Foundry Local SDK: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- LangGraph (ရွေးချယ်နိုင်သော သဘောတရား): https://github.com/langchain-ai/langgraph
- Chainlit: https://docs.chainlit.io

---

**အစီအစဉ်ကြာချိန်**: မိနစ် 30  
**အခက်အခဲ**: အဆင့်မြင့်

## နမူနာအခြေအနေနှင့် Workshop ချိတ်ဆက်မှု

| Workshop ဇာတ်ညွှန်း | အခြေအနေ | ရည်မှန်းချက် | နမူနာ Prompt |
|-----------------|----------|-----------|----------------|
| `samples/session05/agents_orchestrator.py` / `notebooks/session05_agents_orchestrator.ipynb` | အမှုဆောင်အဆင့်ဖတ်ရှုသူများအတွက် သင့်လျော်သော အနှစ်ချုပ်များ ထုတ်လုပ်သည့် အသိပညာသုတေသန bot | Agent နှစ်ခုပါ pipeline (သုတေသန → အယ်ဒီတာပိုင်း ပြင်ဆင်မှု) မော်ဒယ်ကွဲပြားစွာ ရွေးချယ်နိုင်သည် | စည်းမျဉ်းလိုက်နာမှုအတွက် edge inference အရေးကြီးရသည့် အကြောင်းရင်းကို ရှင်းပြပါ။ |
| (တိုးချဲ့ထားသော) `tools.py` သဘောတရား | အချိန်နှင့် token ခန့်မှန်းခြင်း tool များ ထည့်ပါ | ပေါ့ပါးသော tool ခေါ်ယူမှုပုံစံကို သရုပ်ပြပါ | #tool:get_time |

### အခြေအနေ ဇာတ်ကြောင်း
စည်းမျဉ်းလိုက်နာမှုဆိုင်ရာ စာရွက်စာတမ်းအဖွဲ့သည် cloud ဝန်ဆောင်မှုများသို့ မူကြမ်းများ မပို့ဘဲ local အသိပညာအရင်းအမြစ်များမှ လျင်မြန်သော အတွင်းပိုင်းအကျဉ်းချုပ်များကို လိုအပ်နေသည်။ သုတေသန agent တစ်ခုက တိုတောင်းပြီး အချက်အလက်မှန်ကန်သော အချက်များကို စုဆောင်းသည်။ အယ်ဒီတာ agent တစ်ခုက အမှုဆောင်များအတွက် ရှင်းလင်းပြတ်သားစေရန် ပြန်လည်ရေးသားသည်။ latency ကို အကောင်းဆုံးဖြစ်စေရန် မော်ဒယ် alias များကို သီးခြားစီ သတ်မှတ်နိုင်သည် (မြန်ဆန်သော SLM) စတိုင်ပိုင်း ပြုပြင်မွမ်းမံမှုနှင့် နှိုင်းယှဉ်လျှင် (လိုအပ်သည့်အခါမှသာ ပိုကြီးသော model ကို အသုံးပြုသည်).

### မော်ဒယ်အများအပြားပါ ပတ်ဝန်းကျင် ဥပမာ
```powershell
cd Workshop/samples
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=gpt-oss-20b
python -m session05.agents_orchestrator
```

### Trace ဖွဲ့စည်းပုံ (ရွေးချယ်နိုင်သည်)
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

နောက်ပိုင်း rubric ဖြင့် အမှတ်ပေးနိုင်ရန် အဆင့်တိုင်းကို JSONL ဖိုင်တစ်ခုစီတွင် သိမ်းဆည်းပါ။

### ရွေးချယ်နိုင်သော တိုးချဲ့မှုများ

| အကြောင်းအရာ | တိုးချဲ့မှု | အကျိုးကျေးဇူး | အကောင်အထည်ဖော်ပုံ အကြမ်းဖျဉ်း |
|-------|------------|---------|-----------------------|
| မော်ဒယ်အများအပြားအတွက် အခန်းကဏ္ဍများ | agent တစ်ခုစီအတွက် သီးခြား model များ (`AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR`) | အထူးပြုလုပ်နိုင်မှုနှင့် မြန်နှုန်း | alias env vars ကို ရွေးချယ်ပြီး ခေါ်ပါ `chat_once` အခန်းကဏ္ဍတစ်ခုစီအတွက် သီးခြား alias ဖြင့် |
| ဖွဲ့စည်းပုံကျ Trace များ | လုပ်ဆောင်ချက်တစ်ခုစီ၏ JSON trace(tool၊ input၊ latency၊ tokens) | အမှားရှာဖွေခြင်းနှင့် အကဲဖြတ်ခြင်း | dict ကို list ထဲသို့ ပေါင်းထည့်ပြီး ရေးသားပါ `.jsonl` အဆုံးတွင် |
| Memory ဆက်လက်သိမ်းဆည်းခြင်း | ပြန်တင်နိုင်သော ဆွေးနွေးမှု context | Session အဆက်မပြတ် ဆက်လက်လုပ်ဆောင်နိုင်ခြင်း | Dump လုပ်ပါ `Agent.memory` ထဲသို့ `sessions/<ts>.json` |
| Tool Registry | Tool များကို အလိုအလျောက် ရှာဖွေတွေ့ရှိခြင်း | တိုးချဲ့နိုင်မှု | ထိန်းသိမ်းပါ `TOOLS` dict နှင့် အမည်များကို စစ်ဆေးရှာဖွေပါ/ဖော်ပြချက် |
| ပြန်ကြိုးစားခြင်းနှင့် Backoff | ရှည်လျားသော chain များကို ယုံကြည်စိတ်ချရစေခြင်း | ယာယီပျက်ကွက်မှုများကို လျှော့ချခြင်း | ခြုံပတ်ရေးသားပါ `act` try ဖြင့်/except နှင့် အဆတိုး backoff ကို အသုံးပြုပါ |
| Rubric အမှတ်ပေးခြင်း | အလိုအလျောက် အရည်အသွေးဆိုင်ရာ အညွှန်းများ | တိုးတက်မှုများကို ခြေရာခံခြင်း | ဒုတိယအကြိမ် model ကို prompt ပေးခြင်း: "ရှင်းလင်းမှုကို 1-5 အထိ အမှတ်ပေးပါ" |
| Vector Memory | အဓိပ္ပာယ်အရ ပြန်လည်မှတ်မိခြင်း | ကြွယ်ဝသော ကာလရှည် context | အနှစ်ချုပ်များကို embed လုပ်ပြီး top-k ကို system message ထဲသို့ ပြန်ရယူထည့်သွင်းပါ |
| အဖြေများကို Streaming ဖြင့် ပို့ခြင်း | အသုံးပြုသူခံစားရသော တုံ့ပြန်မှု မြန်ဆန်ခြင်း | UX တိုးတက်မှု | ရရှိလာသည်နှင့် streaming ကို အသုံးပြုပြီး တစ်စိတ်တစ်ပိုင်း token များကို ချက်ချင်းပို့ပါ |
| သတ်မှတ်ထားသော စမ်းသပ်မှုများ | Regression ကို ထိန်းချုပ်ခြင်း | တည်ငြိမ်သော CI | ဖြင့် လုပ်ဆောင်ပါ `temperature=0`၊ သတ်မှတ်ထားသော prompt seed များ |
| အပြိုင်ခွဲထွက်လုပ်ဆောင်ခြင်း | စူးစမ်းလေ့လာမှု ပိုမိုမြန်ဆန်ခြင်း | လုပ်ဆောင်နိုင်စွမ်း | အသုံးပြုပါ `concurrent.futures` သီးခြားဖြစ်သော agent အဆင့်များအတွက် |

#### Trace မှတ်တမ်း ဥပမာ

```python
trace.append({
    "agent": agent.name,
    "input": prompt,
    "output_tokens": getattr(usage,'completion_tokens',None),
    "latency_ms": round((end-start)*1000,2),
    "tools_used": list(tool_calls)
})
```

#### ရိုးရှင်းသော အကဲဖြတ် Prompt

```python
score_prompt = f"Rate clarity (1-5) ONLY as a number for this answer:\n{answer}"
rating, _ = chat_once(PRIMARY_ALIAS, messages=[{"role":"user","content":score_prompt}], max_tokens=4, temperature=0)
```

သိမ်းဆည်းပါ (`answer`, `rating`) အတွဲများကို အသုံးပြု၍ အချိန်နှင့်အမျှ အရည်အသွေးကို ပြသသည့် ဂရပ်တစ်ခု တည်ဆောက်ပါ။

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->