# সেশন ৬: Foundry Local – টুল হিসেবে মডেল

## সারসংক্ষেপ

স্থানীয় AI অপারেটিং স্তরের মধ্যে মডেলগুলোকে সংযোজনযোগ্য টুল হিসেবে ব্যবহার করুন। এই সেশনে দেখানো হয়েছে কীভাবে একাধিক বিশেষায়িত SLM/LLM কল একসঙ্গে যুক্ত করতে হয়, বেছে বেছে কাজ রাউট করতে হয় এবং অ্যাপ্লিকেশনগুলোর জন্য একটি একীভূত SDK ইন্টারফেস উন্মুক্ত করতে হয়। আপনি একটি হালকা মডেল রাউটার ও টাস্ক প্ল্যানার তৈরি করবেন, সেটিকে একটি অ্যাপ স্ক্রিপ্টে যুক্ত করবেন এবং প্রোডাকশন কাজের জন্য Azure AI Foundry-তে স্কেল করার পথরেখা দেবেন।

## শিক্ষণ-উদ্দেশ্য

- **ধারণা করুন** মডেলগুলো ঘোষিত সক্ষমতাসহ স্বতন্ত্র টুল
- **রাউট করুন** অভিপ্রায়ের ভিত্তিতে অনুরোধ / হিউরিস্টিক স্কোরিং
- **সংযুক্ত করুন** বহু-ধাপের কাজজুড়ে আউটপুট (ভেঙে নিন → সমাধান করুন → পরিমার্জন করুন)
- **একীভূত করুন** পরবর্তী অ্যাপ্লিকেশনের জন্য একটি একীভূত ক্লায়েন্ট API
- **স্কেল করুন** নকশাকে ক্লাউডে (একই OpenAI-সামঞ্জস্যপূর্ণ চুক্তি)

## পূর্বশর্ত

- সেশন ১–৫ সম্পন্ন
- একাধিক স্থানীয় মডেল ক্যাশ করা আছে (যেমন, `phi-4-mini`, `qwen2.5-coder-0.5b`, `qwen2.5-0.5b`)

### ক্রস-প্ল্যাটফর্ম পরিবেশের স্নিপেট

Windows PowerShell:
```powershell
py -m venv .venv
 .\.venv\Scripts\Activate.ps1
pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

macOS / Linux:
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

রিমোট/macOS থেকে VM পরিষেবা অ্যাক্সেস:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## ডেমোর ধাপ (৩০ মিনিট)

### ১. টুল সক্ষমতা ঘোষণা (৫ মিনিট)

তৈরি করুন `samples/06-tools/models_catalog.py`:

```python
CATALOG = {
  "phi-4-mini": {
    "capabilities": ["general", "reasoning", "summarize"],
    "priority": 2
  },
  "qwen2.5-coder-0.5b": {
    "capabilities": ["code", "refactor", "explain_code"],
    "priority": 1
  },
  "qwen2.5-0.5b": {
    "capabilities": ["fast", "classification", "lightweight"],
    "priority": 3
  }
}
```

### ২. অভিপ্রায় শনাক্তকরণ ও রাউটিং (৮ মিনিট)

তৈরি করুন `samples/06-tools/router.py`:

```python
#!/usr/bin/env python3
"""Model-as-tool router using Foundry Local OpenAI-compatible endpoint."""
from openai import OpenAI
from models_catalog import CATALOG
import re

client = OpenAI(base_url="http://localhost:<port>/v1", api_key="not-needed")

INTENT_RULES = [
  (re.compile(r"code|function|refactor|bug|optimi", re.I), "code"),
  (re.compile(r"summari|abstract|tl;dr", re.I), "summarize"),
  (re.compile(r"classif|label|category", re.I), "classification"),
]

def detect_intent(prompt: str) -> str:
    for pat, intent in INTENT_RULES:
        if pat.search(prompt):
            return intent
    return "general"

def select_model(intent: str) -> str:
    # Score catalog: capability match first, then priority
    scored = []
    for name, meta in CATALOG.items():
        caps = meta["capabilities"]
        match = intent in caps
        scored.append((name, match, meta["priority"]))
    # Sort: match True first, then lowest priority value
    scored.sort(key=lambda t: (not t[1], t[2]))
    return scored[0][0]

def run(prompt: str):
    intent = detect_intent(prompt)
    model = select_model(intent)
    messages = [{"role": "user", "content": prompt}]
    max_tokens = 400
    if "qwen3" in model.casefold():
        # Ask Qwen3 for a direct answer and leave room for visible text.
        messages[0]["content"] += "\n/no_think"
        max_tokens = max(max_tokens, 512)

    resp = client.chat.completions.create(
        model=model,
        messages=messages,
        max_tokens=max_tokens,
        temperature=0.5
    )
    choice = resp.choices[0]
    output = choice.message.content or ""
    if choice.finish_reason == "length":
        print("[WARN] The response may be incomplete because it reached its output limit.")
    elif not output.strip():
        print("[WARN] The model returned no visible answer.")
    return {"intent": intent, "model": model, "output": output}

if __name__ == "__main__":
    tests = [
        "Refactor this Python function for readability",
        "Summarize the importance of local AI governance",
        "Classify this feedback: 'The UI is slow and confusing'"
    ]
    for t in tests:
        r = run(t)
        print(f"Prompt: {t}\nModel: {r['model']} (intent={r['intent']})\nOutput: {r['output'][:160]}...\n")
```

### ৩. বহু-ধাপের কাজ সংযুক্তকরণ (৭ মিনিট)

তৈরি করুন `samples/06-tools/pipeline.py`:

```python
#!/usr/bin/env python3
"""Multi-step pipeline: plan -> solve -> refine using specialized models."""
from openai import OpenAI
from router import detect_intent, select_model

client = OpenAI(base_url="http://localhost:<port>/v1", api_key="not-needed")

def chat(model, content, temp=0.4):
    r = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": content}],
        max_tokens=350,
        temperature=temp
    )
    return r.choices[0].message.content

def pipeline(task: str):
    plan_model = select_model("general")
    plan = chat(plan_model, f"Break the task into 3 ordered steps. Task: {task}")
    steps = [s for s in plan.split('\n') if s.strip()][:3]
    outputs = []
    for step in steps:
        intent = detect_intent(step)
        model = select_model(intent)
        out = chat(model, step)
        outputs.append((step, model, out))
    refine_model = select_model("summarize")
    combined = '\n'.join(o[2] for o in outputs)
    refined = chat(refine_model, f"Condense results into a cohesive answer:\n{combined}")
    return {"plan": plan, "steps": outputs, "final": refined}

if __name__ == '__main__':
    result = pipeline("Generate a refactored version of a slow Python loop and summarize performance gains.")
    print("PLAN:\n", result['plan'])
    print("FINAL:\n", result['final'][:400])
```

### ৪. স্টার্টার প্রজেক্ট: অভিযোজিত করুন `06-models-as-tools` (৫ মিনিট)

উন্নয়নসমূহ:
- স্ট্রিমিং টোকেন সমর্থন যোগ করুন (ক্রমাগত UI আপডেট)
- আস্থার স্কোরিং যোগ করুন: শব্দগত মিল বা প্রম্পট রুব্রিক
- ট্রেস JSON এক্সপোর্ট করুন (অভিপ্রায় → মডেল → লেটেন্সি → টোকেন ব্যবহার)
- পুনরাবৃত্ত উপধাপের জন্য ক্যাশ পুনর্ব্যবহার বাস্তবায়ন করুন

### ৫. Azure-এ স্কেল করার পথ (৫ মিনিট)

| স্তর | স্থানীয় (Foundry) | ক্লাউড (Azure AI Foundry) | রূপান্তর কৌশল |
|-------|-----------------|--------------------------|---------------------|
| রাউটিং | হিউরিস্টিক Python | টেকসই মাইক্রোসার্ভিস | কনটেইনারে প্যাকেজ করে API ডিপ্লয় করুন |
| মডেল | ক্যাশ করা SLM | পরিচালিত ডিপ্লয়মেন্ট | স্থানীয় নামকে ডিপ্লয়মেন্ট ID-তে ম্যাপ করুন |
| পর্যবেক্ষণযোগ্যতা | CLI পরিসংখ্যান/ম্যানুয়াল | কেন্দ্রীয় লগিং ও মেট্রিক | কাঠামোবদ্ধ ট্রেস ইভেন্ট যোগ করুন |
| নিরাপত্তা | শুধু স্থানীয় হোস্ট | Azure প্রমাণীকরণ / নেটওয়ার্কিং | গোপন তথ্যের জন্য কী ভল্ট চালু করুন |
| ব্যয় | ডিভাইসের রিসোর্স | ব্যবহারভিত্তিক বিলিং | বাজেটের সীমা-নিয়ন্ত্রণ যোগ করুন |

## যাচাইকরণ চেকলিস্ট

```powershell
foundry run phi-4-mini
foundry run qwen2.5-coder-0.5b
python samples/06-tools/router.py
python samples/06-tools/pipeline.py
```

অভিপ্রায়ভিত্তিক মডেল নির্বাচন এবং পরিমার্জিত চূড়ান্ত আউটপুট প্রত্যাশিত।

## সমস্যা সমাধান

| সমস্যা | কারণ | সমাধান |
|---------|-------|-----|
| সব কাজ একই মডেলে রাউট হচ্ছে | দুর্বল নিয়ম | সমৃদ্ধ করুন INTENT_RULES regex সেট |
| পাইপলাইন মাঝপথে ব্যর্থ হয় | মডেল লোড করা নেই | চালান `foundry run <model>` |
| আউটপুটের সংহতি কম | পরিমার্জনের ধাপ নেই | সারসংক্ষেপ যোগ করুন/যাচাইকরণের ধাপ |

## তথ্যসূত্র

- Foundry Local SDK: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- Azure AI Foundry ডকুমেন্টেশন: https://learn.microsoft.com/azure/ai-foundry
- প্রম্পটের গুণমানের ধরন: সেশন ২ দেখুন

---

**সেশনের সময়কাল**: ৩০ মিনিট  
**কঠিনতার মাত্রা**: বিশেষজ্ঞ

## নমুনা পরিস্থিতি ও কর্মশালার ম্যাপিং

| কর্মশালার স্ক্রিপ্ট / নোটবুক | পরিস্থিতি | উদ্দেশ্য | ডেটাসেট / ক্যাটালগের উৎস |
|------------------------------|----------|-----------|---------------------------|
| `samples/session06/models_router.py` / `notebooks/session06_models_router.ipynb` | মিশ্র অভিপ্রায়ের প্রম্পট সামলানো ডেভেলপার সহকারী (রিফ্যাক্টর, সারসংক্ষেপ তৈরি, শ্রেণিবদ্ধকরণ) | হিউরিস্টিক অভিপ্রায় → টোকেন ব্যবহারসহ মডেল অ্যালিয়াস রাউটিং | ইনলাইন `CATALOG` + regex `RULES` |
| `samples/session06/models_pipeline.py` / `notebooks/session06_models_pipeline.ipynb` | জটিল কোডিং সহায়তার কাজের জন্য বহু-ধাপের পরিকল্পনা ও পরিমার্জন | ভেঙে নেওয়া → বিশেষায়িত সম্পাদন → সারসংক্ষেপ ও পরিমার্জনের ধাপ | একই `CATALOG`; ধাপগুলো পরিকল্পনার আউটপুট থেকে নির্ধারিত |

### পরিস্থিতির বিবরণ
একটি প্রকৌশল উৎপাদনশীলতা টুল বিভিন্ন ধরনের কাজ পায়: কোড রিফ্যাক্টর করা, আর্কিটেকচার-সংক্রান্ত নোটের সারসংক্ষেপ তৈরি করা, প্রতিক্রিয়া শ্রেণিবদ্ধ করা। লেটেন্সি ও রিসোর্স ব্যবহার কমাতে একটি ছোট সাধারণ মডেল পরিকল্পনা ও সারসংক্ষেপ তৈরি করে, কোডে বিশেষায়িত একটি মডেল রিফ্যাক্টর করার কাজ সামলায়, আর শ্রেণিবদ্ধকরণে সক্ষম একটি হালকা মডেল প্রতিক্রিয়ায় লেবেল দেয়। পাইপলাইন স্ক্রিপ্টে কাজ সংযুক্তকরণ ও পরিমার্জন দেখানো হয়েছে; রাউটার স্ক্রিপ্টে অভিযোজিত একক-প্রম্পট রাউটিং আলাদা করে দেখানো হয়েছে।

### ক্যাটালগের স্ন্যাপশট
```python
CATALOG = {
    "phi-4-mini": {"capabilities": ["general", "summarize"], "priority": 2},
    "qwen2.5-coder-0.5b": {"capabilities": ["code", "refactor"], "priority": 1},
    "qwen2.5-0.5b": {"capabilities": ["classification", "fast"], "priority": 3}
}
```

### পরীক্ষার প্রম্পটের উদাহরণ
```json
[
    "Refactor this Python function for readability",
    "Summarize the importance of small language models",
    "Classify this feedback: The UI is slow but pretty",
    "Generate a refactored version of a slow Python loop and summarize performance gains."
]
```

### ট্রেস সম্প্রসারণ (ঐচ্ছিক)
প্রতি ধাপের জন্য ট্রেস JSON লাইন যোগ করুন `models_pipeline.py`:
```python
trace.append({
    "step": step_idx,
    "intent": intent,
    "alias": alias,
    "latency_ms": round((end-start)*1000,2),
    "tokens": getattr(usage,'total_tokens',None)
})
```

### এসকেলেশন হিউরিস্টিক (ধারণা)
পরিকল্পনায় যদি "optimize", "security"-এর মতো কীওয়ার্ড থাকে, অথবা ধাপের দৈর্ঘ্য > ২৮০ অক্ষর → বড় মডেলে এসকেলেট করুন (যেমন, `gpt-oss-20b`) শুধু সেই ধাপের জন্য।

### ঐচ্ছিক উন্নয়ন

| ক্ষেত্র | উন্নয়ন | উপকারিতা | ইঙ্গিত |
|------|-------------|-------|------|
| ক্যাশিং | ম্যানেজার ও ক্লায়েন্ট অবজেক্ট পুনর্ব্যবহার করুন | কম লেটেন্সি, কম ওভারহেড | ব্যবহার করুন `workshop_utils.get_client` |
| ব্যবহারের মেট্রিক | টোকেন ও প্রতি-ধাপের লেটেন্সি সংগ্রহ করুন | প্রোফাইলিং ও অপ্টিমাইজেশন | প্রতিটি রাউট করা কলের সময় মাপুন; ট্রেস তালিকায় সংরক্ষণ করুন |
| অভিযোজিত রাউটিং | আস্থা / ব্যয়-সচেতন | গুণমান ও ব্যয়ের মধ্যে ভালো ভারসাম্য | স্কোরিং যোগ করুন: যদি প্রম্পটে > N অক্ষর থাকে বা regex ডোমেইনের সঙ্গে মেলে → আরও বড় মডেলে এসকেলেট করুন |
| গতিশীল সক্ষমতা রেজিস্ট্রি | ক্যাটালগ হট রিলোড করুন | পুনরায় চালু বা ডিপ্লয় করার প্রয়োজন নেই | লোড করুন `catalog.json` রানটাইমে; ফাইলের টাইমস্ট্যাম্প পর্যবেক্ষণ করুন |
| ফলব্যাক কৌশল | ব্যর্থতার মধ্যেও দৃঢ়তা | উচ্চতর প্রাপ্যতা | প্রাথমিকটি চেষ্টা করুন → ব্যতিক্রম হলে ফলব্যাক অ্যালিয়াস ব্যবহার করুন |
| স্ট্রিমিং পাইপলাইন | আগেভাগে প্রতিক্রিয়া | UX-এর উন্নতি | প্রতিটি ধাপ স্ট্রিম করুন এবং চূড়ান্ত পরিমার্জনের ইনপুট বাফারে রাখুন |
| ভেক্টর অভিপ্রায় এমবেডিং | আরও সূক্ষ্ম রাউটিং | অভিপ্রায় শনাক্তকরণে বেশি নির্ভুলতা | প্রম্পট এমবেড করুন, ক্লাস্টার করুন এবং সেন্ট্রয়েডকে সক্ষমতার সঙ্গে ম্যাপ করুন |
| ট্রেস এক্সপোর্ট | নিরীক্ষাযোগ্য কাজের ধারা | সম্মতি/প্রতিবেদন | JSON লাইন নির্গত করুন: ধাপ, অভিপ্রায়, মডেল, latency_ms, টোকেন |
| ব্যয় সিমুলেশন | ক্লাউডের আগের হিসাব | বাজেট পরিকল্পনা | কাল্পনিক ব্যয় নির্ধারণ করুন/প্রতি মডেলে টোকেন এবং প্রতি কাজের মোট ব্যয় |
| নির্ধারিত মোড | পুনরুৎপাদনযোগ্যতা | স্থিতিশীল বেঞ্চমার্কিং | পরিবেশ: `temperature=0`, ধাপের সংখ্যা নির্দিষ্ট |

#### ট্রেস কাঠামোর উদাহরণ

```python
trace.append({
  "step": idx,
  "intent": intent,
  "alias": alias,
  "latency_ms": round((end-start)*1000,2),
  "tokens": getattr(usage,'total_tokens',None)
})
```

#### অভিযোজিত এসকেলেশনের খসড়া

```python
if len(prompt) > 280 or 'compliance' in prompt.lower():
    # escalate to larger reasoning model if available
    alias = 'gpt-oss-20b'
```

#### মডেল ক্যাটালগ হট রিলোড

```python
import json, time, os
CATALOG_PATH = 'catalog.json'
last_mtime = 0
def get_catalog():
    global last_mtime, CATALOG
    m = os.path.getmtime(CATALOG_PATH)
    if m != last_mtime:
        CATALOG = json.load(open(CATALOG_PATH))
        last_mtime = m
    return CATALOG
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->