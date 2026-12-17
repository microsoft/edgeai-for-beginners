# সেশন ৫: Foundry Local দিয়ে দ্রুত AI-চালিত এজেন্ট তৈরি

## সারসংক্ষেপ

Foundry Local-এর কম লেটেন্সি ও গোপনীয়তা-সুরক্ষাকারী রানটাইম ব্যবহার করে একাধিক ভূমিকার AI এজেন্ট ডিজাইন ও অর্কেস্ট্রেট করুন। আপনি এজেন্টের ভূমিকা, মেমোরি কৌশল, টুল আহ্বানের ধরন এবং এক্সিকিউশন গ্রাফ নির্ধারণ করবেন। এই সেশনে এমন স্ক্যাফোল্ডিং প্যাটার্নের পরিচয় দেওয়া হবে, যা Chainlit বা LangGraph দিয়ে সম্প্রসারণ করা যায়। স্টার্টার প্রজেক্টটি বিদ্যমান এজেন্ট আর্কিটেকচার নমুনাটি সম্প্রসারণ করে মেমোরি স্থায়ীকরণ ও মূল্যায়ন হুক যোগ করে।

## শেখার লক্ষ্য

- **ভূমিকা নির্ধারণ**: সিস্টেম প্রম্পট ও সক্ষমতার সীমা
- **মেমোরি বাস্তবায়ন**: স্বল্পমেয়াদি (কথোপকথন)এবং দীর্ঘমেয়াদি (ভেক্টর / ফাইল); অস্থায়ী স্ক্র্যাচপ্যাড
- **ওয়ার্কফ্লো স্ক্যাফোল্ড করা**: ধারাবাহিক, শাখাবিভক্ত ও সমান্তরাল এজেন্ট ধাপ
- **টুল সমন্বয়**: হালকা ফাংশন টুল কলিং প্যাটার্ন
- **মূল্যায়ন**: মৌলিক ট্রেস ও রুব্রিক-ভিত্তিক ফলাফল স্কোরিং

## পূর্বশর্ত

- সেশন ১–৪ সম্পন্ন
- Python ব্যবহার করুন `foundry-local-sdk`, `openai`; ঐচ্ছিকভাবে `chainlit`
- লোকাল মডেল চালু থাকতে হবে (অন্তত `qwen3-0.6b`)

### ক্রস-প্ল্যাটফর্ম পরিবেশের স্নিপেট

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

macOS থেকে রিমোট Windows হোস্ট সার্ভিসে এজেন্ট চালালে:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## ডেমো ধাপ (৩০ মিনিট)

### ১. এজেন্টের ভূমিকা ও মেমোরি নির্ধারণ (৭ মিনিট)

তৈরি করুন `samples/05-agents/agents_core.py`:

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

### ২. CLI স্ক্যাফোল্ডিং প্যাটার্ন (৩ মিনিট)

```powershell
python samples/05-agents/agents_core.py
```

### ৩. টুল আহ্বান যোগ করুন (৭ মিনিট)

এটি সম্প্রসারণ করুন `samples/05-agents/tools.py`:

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

পরিবর্তন করুন `agents_core.py` সহজ টুল সিনট্যাক্স ব্যবহারের সুযোগ দিতে: ব্যবহারকারী লিখবেন `#tool:get_time` এবং এজেন্ট জেনারেশনের আগে টুলের আউটপুট প্রসঙ্গের মধ্যে যুক্ত করবে।

### ৪. অর্কেস্ট্রেটেড ওয়ার্কফ্লো (৬ মিনিট)

তৈরি করুন `samples/05-agents/orchestrator.py`:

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

### ৫. স্টার্টার প্রজেক্ট: সম্প্রসারণ `05-agent-architecture` (৭ মিনিট)

যোগ করুন:
1. স্থায়ী মেমোরি স্তর (যেমন, কথোপকথন JSON লাইনে যুক্ত করে রাখা)
2. সহজ মূল্যায়ন রুব্রিক: তথ্যনিষ্ঠতা / স্পষ্টতা / শৈলীর স্থানধারক
3. ঐচ্ছিক Chainlit ফ্রন্ট-এন্ড (দুটি ট্যাব: কথোপকথন ও ট্রেস)
4. ঐচ্ছিক LangGraph-ধাঁচের স্টেট মেশিন (নির্ভরতা যোগ করলে) শাখা নির্বাচনের জন্য

## যাচাইকরণ তালিকা

```powershell
foundry run qwen3-0.6b
python samples/05-agents/orchestrator.py
```

টুল ইনজেকশনের নোটসহ কাঠামোবদ্ধ পাইপলাইন আউটপুট প্রত্যাশা করুন।

## মেমোরি কৌশলের সারসংক্ষেপ

| স্তর | উদ্দেশ্য | উদাহরণ |
|-------|---------|---------|
| স্বল্পমেয়াদি | সংলাপের ধারাবাহিকতা | সর্বশেষ Nটি বার্তা |
| এপিসোডিক | সেশনের স্মৃতি | প্রতি সেশনের JSON |
| সেম্যান্টিক | দীর্ঘমেয়াদি পুনরুদ্ধার | সারাংশের ভেক্টর স্টোর |
| স্ক্র্যাচপ্যাড | যুক্তির ধাপ | ইনলাইন চেইন-অব-থট (ব্যক্তিগত) |

## মূল্যায়ন হুক (ধারণাগত)

```python
evaluation = {
  "factuality": None,  # manual or heuristic
  "clarity": None,
  "style": None,
  "latency_sec": generation_time,
  "model": model_used
}
```

## সমস্যা সমাধান

| সমস্যা | কারণ | সমাধান |
|-------|------|------------|
| পুনরাবৃত্তিমূলক উত্তর | প্রসঙ্গ উইন্ডো খুব বড়/ছোট | মেমোরি উইন্ডো প্যারামিটার সমন্বয় করুন |
| টুল আহ্বান করা হয়নি | ভুল সিনট্যাক্স | ব্যবহার করুন `#tool:tool_name` ফরম্যাট |
| ধীর অর্কেস্ট্রেশন | একাধিক কোল্ড মডেল | আগে থেকে ওয়ার্মআপ প্রম্পট চালান |

## তথ্যসূত্র

- Foundry Local SDK: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- LangGraph (ঐচ্ছিক ধারণা): https://github.com/langchain-ai/langgraph
- Chainlit: https://docs.chainlit.io

---

**সেশনের সময়কাল**: ৩০ মিনিট  
**কঠিনতার মাত্রা**: উন্নত

## নমুনা পরিস্থিতি ও কর্মশালার মানচিত্র

| কর্মশালার স্ক্রিপ্ট | পরিস্থিতি | উদ্দেশ্য | প্রম্পটের উদাহরণ |
|-----------------|----------|-----------|----------------|
| `samples/session05/agents_orchestrator.py` / `notebooks/session05_agents_orchestrator.ipynb` | নির্বাহী পর্যায়ের পাঠকের উপযোগী সারাংশ তৈরি করা জ্ঞান-গবেষণা বট | দুই-এজেন্টের পাইপলাইন (গবেষণা → সম্পাদকীয় পরিমার্জন) ঐচ্ছিকভাবে ভিন্ন মডেল ব্যবহারসহ | অনুবর্তিতা নিশ্চিত করতে এজ ইনফারেন্স কেন গুরুত্বপূর্ণ, তা ব্যাখ্যা করুন। |
| (সম্প্রসারিত) `tools.py` ধারণা | সময় ও টোকেন অনুমান করার টুল যোগ করুন | হালকা টুল আহ্বান প্যাটার্ন প্রদর্শন করুন | #টুল:get_time |

### পরিস্থিতির বিবরণ
অনুবর্তিতা-সংক্রান্ত নথিপত্রের দলটির এমন দ্রুত অভ্যন্তরীণ ব্রিফ দরকার, যা স্থানীয় জ্ঞানভান্ডার থেকে তৈরি হবে এবং খসড়া ক্লাউড সার্ভিসে পাঠাবে না। একজন গবেষক এজেন্ট সংক্ষিপ্ত ও তথ্যভিত্তিক বুলেট সংগ্রহ করে; একজন সম্পাদক এজেন্ট সেগুলো নির্বাহী পর্যায়ে স্পষ্টভাবে উপস্থাপনের জন্য পুনর্লিখন করে। লেটেন্সি সর্বোত্তম করতে আলাদা মডেল অ্যালিয়াস নির্ধারণ করা যায় (দ্রুত SLM) বনাম শৈলীগত পরিমার্জন (প্রয়োজন হলেই কেবল বড় মডেল).

### বহু-মডেলের পরিবেশের উদাহরণ
```powershell
cd Workshop/samples
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=gpt-oss-20b
python -m session05.agents_orchestrator
```

### ট্রেসের কাঠামো (ঐচ্ছিক)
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

পরবর্তী সময়ে রুব্রিক দিয়ে স্কোর করার জন্য প্রতিটি ধাপ JSONL ফাইলে স্থায়ীভাবে সংরক্ষণ করুন।

### ঐচ্ছিক উন্নয়ন

| বিষয় | উন্নয়ন | সুবিধা | বাস্তবায়নের খসড়া |
|-------|------------|---------|-----------------------|
| বহু-মডেলের ভূমিকা | প্রতি এজেন্টে আলাদা মডেল (`AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR`) | বিশেষায়ন ও গতি | পরিবেশ ভেরিয়েবল থেকে অ্যালিয়াস নির্বাচন করুন, কল করুন `chat_once` প্রতি ভূমিকার অ্যালিয়াসসহ |
| কাঠামোবদ্ধ ট্রেস | প্রতিটি কাজের JSON ট্রেস(tool,input,latency,tokens) | ডিবাগ ও মূল্যায়ন | একটি তালিকায় ডিক্ট যোগ করুন; লিখুন `.jsonl` শেষে |
| মেমোরি স্থায়ীকরণ | পুনরায় লোড করা যায় এমন সংলাপের প্রসঙ্গ | সেশনের ধারাবাহিকতা | ডাম্প করুন `Agent.memory` এতে `sessions/<ts>.json` |
| টুল রেজিস্ট্রি | গতিশীল টুল আবিষ্কার | সম্প্রসারণযোগ্যতা | রক্ষণাবেক্ষণ করুন `TOOLS` ডিক্ট এবং নামগুলো আত্মপরিদর্শন করুন/বর্ণনা |
| পুনঃচেষ্টা ও ব্যাকঅফ | দীর্ঘ চেইনের নির্ভরযোগ্যতা | সাময়িক ব্যর্থতা কমানো | মুড়ে দিন `act` try দিয়ে/except ও সূচকীয় ব্যাকঅফ |
| রুব্রিক স্কোরিং | স্বয়ংক্রিয় গুণগত লেবেল | উন্নতি ট্র্যাক করুন | দ্বিতীয় ধাপে মডেলকে প্রম্পট করুন: “স্পষ্টতাকে ১–৫ স্কেলে রেট করুন” |
| ভেক্টর মেমোরি | সেম্যান্টিক স্মরণ | সমৃদ্ধ দীর্ঘমেয়াদি প্রসঙ্গ | সারাংশ এমবেড করুন, সিস্টেম বার্তায় শীর্ষ-k ফলাফল পুনরুদ্ধার করুন |
| স্ট্রিমিং উত্তর | প্রতিক্রিয়া দ্রুত মনে হওয়া | UX উন্নতি | স্ট্রিমিং উপলভ্য হলে ব্যবহার করুন এবং আংশিক টোকেন পাঠান |
| নির্ধারণবাদী পরীক্ষা | রিগ্রেশন নিয়ন্ত্রণ | স্থিতিশীল CI | এটি চালান `temperature=0`নির্দিষ্ট প্রম্পট সিডসহ |
| সমান্তরাল শাখাবিভাজন | দ্রুততর অনুসন্ধান | থ্রুপুট | ব্যবহার করুন `concurrent.futures` স্বাধীন এজেন্ট ধাপের জন্য |

#### ট্রেস রেকর্ডের উদাহরণ

```python
trace.append({
    "agent": agent.name,
    "input": prompt,
    "output_tokens": getattr(usage,'completion_tokens',None),
    "latency_ms": round((end-start)*1000,2),
    "tools_used": list(tool_calls)
})
```

#### সাধারণ মূল্যায়ন প্রম্পট

```python
score_prompt = f"Rate clarity (1-5) ONLY as a number for this answer:\n{answer}"
rating, _ = chat_once(PRIMARY_ALIAS, messages=[{"role":"user","content":score_prompt}], max_tokens=4, temperature=0)
```

স্থায়ীভাবে সংরক্ষণ করুন (`answer`, `rating`) জোড়া, যাতে ঐতিহাসিক গুণমানের গ্রাফ তৈরি করা যায়।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->