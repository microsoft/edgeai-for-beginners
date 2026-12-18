# Session 6: Foundry Local – ကိရိယာများအဖြစ် မော်ဒယ်များ

## အကျဉ်းချုပ်

မော်ဒယ်များကို ဒေသတွင်း AI လည်ပတ်မှုအလွှာအတွင်း ပေါင်းစပ်အသုံးပြုနိုင်သော ကိရိယာများအဖြစ် သတ်မှတ်ပါ။ ဤသင်ခန်းစာတွင် အထူးပြုထားသော SLM/LLM ခေါ်ဆိုမှုများစွာကို ချိတ်ဆက်အသုံးပြုပုံ၊ လုပ်ငန်းတာဝန်များကို ရွေးချယ်လမ်းကြောင်းပြောင်းပေးပုံနှင့် အက်ပ်များအတွက် တစ်စုတစ်စည်းတည်းသော SDK မျက်နှာပြင်ကို ဖော်ထုတ်ပေးပုံတို့ကို ပြသထားသည်။ ပေါ့ပါးသော မော်ဒယ်လမ်းကြောင်းရွေးချယ်စနစ် + လုပ်ငန်းတာဝန်စီစဉ်စနစ်ကို တည်ဆောက်ပြီး အက်ပ်စခရစ်တွင် ပေါင်းစပ်ကာ ထုတ်လုပ်မှုလုပ်ငန်းများအတွက် Azure AI Foundry သို့ တိုးချဲ့နိုင်မည့် လမ်းကြောင်းကို အကြမ်းဖျင်းတင်ပြမည်။

## သင်ယူမှုရည်မှန်းချက်များ

- **အယူအဆဖော်ထုတ်ခြင်း** ကြေညာထားသော စွမ်းဆောင်ရည်များပါဝင်သည့် အခြေခံကိရိယာများအဖြစ် မော်ဒယ်များကို သဘောပေါက်နားလည်ခြင်း
- **လမ်းကြောင်းရွေးချယ်ခြင်း** ရည်ရွယ်ချက်အပေါ်မူတည်၍ တောင်းဆိုချက်များကို / ဟျူရစ်စတစ် အမှတ်ပေးမှုဖြင့်
- **ချိတ်ဆက်လုပ်ဆောင်ခြင်း** အဆင့်များစွာပါ လုပ်ငန်းတာဝန်များအတွင်း ရလဒ်များကို (ခွဲခြမ်း → ဖြေရှင်း → ပြန်လည်ပြင်ဆင်)
- **ပေါင်းစပ်ခြင်း** နောက်ဆက်တွဲအက်ပ်များအတွက် တစ်စုတစ်စည်းတည်းသော client API
- **တိုးချဲ့ခြင်း** ဒီဇိုင်းကို cloud သို့ (တူညီသော OpenAI-compatible စာချုပ်)

## လိုအပ်ချက်များ

- Sessions 1–5 ပြီးဆုံးထားရန်
- ဒေသတွင်း မော်ဒယ်များစွာကို cache လုပ်ထားရန် (ဥပမာ `phi-4-mini`, `qwen2.5-coder-0.5b`, `qwen2.5-0.5b`)

### ပလက်ဖောင်းစုံ ပတ်ဝန်းကျင်အတွက် ကုဒ်အတိုအထွာ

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

အဝေးရှိ/macOS မှ VM ဝန်ဆောင်မှုကို ဝင်ရောက်အသုံးပြုခြင်း:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## သရုပ်ပြအစီအစဉ် (မိနစ် ၃၀)

### 1. ကိရိယာစွမ်းရည် ကြေညာခြင်း (၅ မိနစ်)

ဖန်တီးရန် `samples/06-tools/models_catalog.py`:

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

### 2. ရည်ရွယ်ချက်သိရှိခြင်းနှင့် လမ်းကြောင်းရွေးချယ်ခြင်း (၈ မိနစ်)

ဖန်တီးရန် `samples/06-tools/router.py`:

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

### 3. အဆင့်များစွာပါ လုပ်ငန်းတာဝန် ချိတ်ဆက်ဆောင်ရွက်ခြင်း (၇ မိနစ်)

ဖန်တီးရန် `samples/06-tools/pipeline.py`:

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

### 4. စတင်အသုံးပြုရန် ပရောဂျက်ကို ပြင်ဆင်ရန် `06-models-as-tools` (၅ မိနစ်)

တိုးမြှင့်ပြင်ဆင်မှုများ:
- တိုကင်များကို အဆက်မပြတ်ထုတ်လွှင့်ပေးသည့် ပံ့ပိုးမှု ထည့်ရန် (တဖြည်းဖြည်း UI အပ်ဒိတ်လုပ်ခြင်း)
- ယုံကြည်မှုအမှတ်ပေးစနစ် ထည့်ရန်: စကားလုံးဆိုင်ရာ ထပ်တူညီမှု သို့မဟုတ် prompt စံနှုန်း
- ခြေရာခံမှတ်တမ်းကို JSON အဖြစ် ထုတ်ရန် (ရည်ရွယ်ချက် → မော်ဒယ် → latency → တိုကင်အသုံးပြုမှု)
- ထပ်ခါတလဲလဲလုပ်ဆောင်သည့် အဆင့်ခွဲများအတွက် cache ပြန်လည်အသုံးပြုမှုကို အကောင်အထည်ဖော်ရန်

### 5. Azure သို့ တိုးချဲ့မည့်လမ်းကြောင်း (၅ မိနစ်)

| အလွှာ | ဒေသတွင်း (Foundry) | Cloud (Azure AI Foundry) | ကူးပြောင်းရေး မဟာဗျူဟာ |
|-------|-----------------|--------------------------|---------------------|
| လမ်းကြောင်းရွေးချယ်ခြင်း | ဟျူရစ်စတစ် Python | တာရှည်ခံ မိုက်ခရိုဆားဗစ် | ကွန်တိန်နာအဖြစ် ထုပ်ပိုးပြီး API ကို ဖြန့်ချိရန် |
| မော်ဒယ်များ | cache လုပ်ထားသော SLM များ | စီမံခန့်ခွဲထားသော ဖြန့်ချိမှုများ | ဒေသတွင်းအမည်များကို ဖြန့်ချိမှု ID များနှင့် ချိတ်ဆက်ရန် |
| စောင့်ကြည့်လေ့လာနိုင်မှု | CLI စာရင်းအင်းများ/လက်ဖြင့် | ဗဟိုမှတ်တမ်းတင်ခြင်းနှင့် မက်ထရစ်များ | ဖွဲ့စည်းပုံကျသော trace ဖြစ်ရပ်များ ထည့်ရန် |
| လုံခြုံရေး | ဒေသတွင်း host သာ | Azure အထောက်အထားစိစစ်ခြင်း / ကွန်ရက်ချိတ်ဆက်မှု | လျှို့ဝှက်ချက်များအတွက် key vault မိတ်ဆက်ရန် |
| ကုန်ကျစရိတ် | စက်ပစ္စည်းရင်းမြစ် | သုံးစွဲမှုပေါ်မူတည်၍ ငွေတောင်းခံခြင်း | ဘတ်ဂျက်ကန့်သတ်ထိန်းချုပ်မှုများ ထည့်ရန် |

## အတည်ပြုစစ်ဆေးရန် စာရင်း

```powershell
foundry run phi-4-mini
foundry run qwen2.5-coder-0.5b
python samples/06-tools/router.py
python samples/06-tools/pipeline.py
```

ရည်ရွယ်ချက်အခြေပြု မော်ဒယ်ရွေးချယ်မှုနှင့် နောက်ဆုံးပြင်ဆင်ပြီး ရလဒ်ကို မျှော်လင့်ပါ။

## ပြဿနာဖြေရှင်းခြင်း

| ပြဿနာ | အကြောင်းရင်း | ဖြေရှင်းနည်း |
|---------|-------|-----|
| လုပ်ငန်းတာဝန်အားလုံးကို မော်ဒယ်တစ်ခုတည်းသို့ လမ်းကြောင်းပြောင်းပေးနေသည် | စည်းမျဉ်းများ အားနည်းနေသည် | တိုးချဲ့ပါ INTENT_RULES regex အစု |
| လုပ်ဆောင်မှုအစီအစဉ်သည် အဆင့်အလယ်တွင် ပျက်သွားသည် | လိုအပ်သော မော်ဒယ်ကို မတင်ထားပါ | လုပ်ဆောင်ပါ `foundry run <model>` |
| ရလဒ်များ အချိတ်အဆက်မရှိခြင်း | ပြန်လည်ပြင်ဆင်သည့်အဆင့် မရှိခြင်း | အကျဉ်းချုပ်ရေးခြင်းကို ထည့်ရန်/အတည်ပြုစစ်ဆေးမှု အဆင့် |

## ကိုးကားချက်များ

- Foundry Local SDK: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- Azure AI Foundry စာရွက်စာတမ်းများ: https://learn.microsoft.com/azure/ai-foundry
- Prompt အရည်အသွေးပုံစံများ: Session 2 ကိုကြည့်ပါ

---

**Session ကြာချိန်**: မိနစ် ၃၀  
**အခက်အခဲအဆင့်**: ကျွမ်းကျင်သူ

## နမူနာအခြေအနေနှင့် အလုပ်ရုံဆွေးနွေးပွဲ ချိတ်ဆက်မှု

| အလုပ်ရုံဆွေးနွေးပွဲ စခရစ်များ / Notebook များ | အခြေအနေ | ရည်ရွယ်ချက် | ဒေတာအစု / Catalog ရင်းမြစ် |
|------------------------------|----------|-----------|---------------------------|
| `samples/session06/models_router.py` / `notebooks/session06_models_router.ipynb` | ရည်ရွယ်ချက်ရောနှောနေသော prompt များကို ကိုင်တွယ်သည့် Developer assistant (ပြန်လည်ဖွဲ့စည်းခြင်း၊ အကျဉ်းချုပ်ခြင်း၊ အမျိုးအစားခွဲခြားခြင်း) | ဟျူရစ်စတစ် ရည်ရွယ်ချက် → မော်ဒယ်အမည်လွှဲ လမ်းကြောင်းရွေးချယ်ခြင်းနှင့် တိုကင်အသုံးပြုမှု | အတွင်းထည့်သွင်းထားသော `CATALOG` + regex `RULES` |
| `samples/session06/models_pipeline.py` / `notebooks/session06_models_pipeline.ipynb` | ရှုပ်ထွေးသော coding အကူအညီလုပ်ငန်းအတွက် အဆင့်များစွာ စီစဉ်ခြင်းနှင့် ပြန်လည်ပြင်ဆင်ခြင်း | ခွဲခြမ်းခြင်း → အထူးပြုလုပ်ဆောင်ခြင်း → အကျဉ်းချုပ်ပြီး ပြန်လည်ပြင်ဆင်သည့်အဆင့် | တူညီသော `CATALOG`; အဆင့်များကို အစီအစဉ်ရလဒ်မှ ရယူထားသည် |

### အခြေအနေဇာတ်ကြောင်း
အင်ဂျင်နီယာလုပ်ငန်း ထိရောက်မှုမြှင့်တင်ရေးကိရိယာတစ်ခုသည် ကုဒ်ပြန်လည်ဖွဲ့စည်းခြင်း၊ ဗိသုကာဆိုင်ရာမှတ်စုများကို အကျဉ်းချုပ်ခြင်း၊ တုံ့ပြန်ချက်များကို အမျိုးအစားခွဲခြားခြင်း စသည့် မတူညီသောလုပ်ငန်းများကို လက်ခံရရှိသည်။ latency နှင့် ရင်းမြစ်အသုံးပြုမှုကို လျှော့ချရန်၊ ယေဘုယျရည်ရွယ်ချက်သုံး မော်ဒယ်ငယ်တစ်ခုက အစီအစဉ်ရေးဆွဲပြီး အကျဉ်းချုပ်ပေးကာ၊ ကုဒ်အတွက် အထူးပြုထားသော မော်ဒယ်တစ်ခုက ကုဒ်ပြန်လည်ဖွဲ့စည်းခြင်းကို ကိုင်တွယ်ပြီး၊ ပေါ့ပါးသော အမျိုးအစားခွဲခြားနိုင်သည့် မော်ဒယ်တစ်ခုက တုံ့ပြန်ချက်များကို အညွှန်းတပ်ပေးသည်။ Pipeline စခရစ်က ချိတ်ဆက်လုပ်ဆောင်မှု + ပြန်လည်ပြင်ဆင်မှုကို သရုပ်ပြပြီး၊ router စခရစ်က လိုက်လျောညီထွေရှိသော prompt တစ်ခုတည်းအတွက် လမ်းကြောင်းရွေးချယ်မှုကို သီးခြားကိုင်တွယ်သည်။

### Catalog အကျဉ်းချုပ်
```python
CATALOG = {
    "phi-4-mini": {"capabilities": ["general", "summarize"], "priority": 2},
    "qwen2.5-coder-0.5b": {"capabilities": ["code", "refactor"], "priority": 1},
    "qwen2.5-0.5b": {"capabilities": ["classification", "fast"], "priority": 3}
}
```

### စမ်းသပ်ရန် Prompt နမူနာများ
```json
[
    "Refactor this Python function for readability",
    "Summarize the importance of small language models",
    "Classify this feedback: The UI is slow but pretty",
    "Generate a refactored version of a slow Python loop and summarize performance gains."
]
```

### Trace တိုးချဲ့မှု (ရွေးချယ်နိုင်သည်)
အဆင့်တစ်ခုစီအတွက် trace JSON လိုင်းများ ထည့်ရန် `models_pipeline.py`:
```python
trace.append({
    "step": step_idx,
    "intent": intent,
    "alias": alias,
    "latency_ms": round((end-start)*1000,2),
    "tokens": getattr(usage,'total_tokens',None)
})
```

### အဆင့်မြှင့်တင်ရန် ဟျူရစ်စတစ် (အကြံဉာဏ်)
အစီအစဉ်တွင် "optimize", "security" ကဲ့သို့သော သော့ချက်စာလုံးများ ပါဝင်ခြင်း သို့မဟုတ် အဆင့်အလျား > စာလုံး ၂၈၀ → ပိုကြီးသော မော်ဒယ်သို့ အဆင့်မြှင့်ရန် (ဥပမာ `gpt-oss-20b`) ထိုအဆင့်အတွက်သာ။

### ရွေးချယ်နိုင်သော တိုးမြှင့်ပြင်ဆင်မှုများ

| ကဏ္ဍ | တိုးမြှင့်ပြင်ဆင်မှု | တန်ဖိုး | အကြံပြုချက် |
|------|-------------|-------|------|
| Cache လုပ်ခြင်း | မန်နေဂျာ + client အရာဝတ္ထုများကို ပြန်လည်အသုံးပြုရန် | latency နည်းပြီး အပိုဝန်ထုပ်ဝန်ပိုး လျော့နည်းခြင်း | အသုံးပြုပါ `workshop_utils.get_client` |
| အသုံးပြုမှု မက်ထရစ်များ | တိုကင်များနှင့် အဆင့်တစ်ခုစီ၏ latency ကို မှတ်တမ်းတင်ရန် | စွမ်းဆောင်ရည်တိုင်းတာခြင်းနှင့် အကောင်းဆုံးဖြစ်အောင် ပြင်ဆင်ခြင်း | လမ်းကြောင်းရွေးချယ်ထားသော ခေါ်ဆိုမှုတစ်ခုစီ၏ အချိန်ကိုတိုင်းပြီး trace စာရင်းတွင် သိမ်းရန် |
| လိုက်လျောညီထွေသော လမ်းကြောင်းရွေးချယ်ခြင်း | ယုံကြည်မှု / ကုန်ကျစရိတ်ကို ထည့်သွင်းစဉ်းစားသော | အရည်အသွေးနှင့် ကုန်ကျစရိတ်အကြား ပိုမိုကောင်းမွန်သော အပေးအယူ | အမှတ်ပေးစနစ် ထည့်ရန်: prompt သည် > N စာလုံးရှိလျှင် သို့မဟုတ် regex သည် ဒိုမိန်းကို ကိုက်ညီလျှင် → ပိုကြီးသော မော်ဒယ်သို့ အဆင့်မြှင့်ရန် |
| Dynamic Capability Registry | catalog ကို အလုပ်လုပ်နေစဉ် ပြန်တင်ရန် | ပြန်လည်စတင်ခြင်း သို့မဟုတ် ပြန်လည်ဖြန့်ချိခြင်း မလိုအပ် | တင်ရန် `catalog.json` အလုပ်လုပ်နေစဉ်; ဖိုင်အချိန်မှတ်တမ်းကို စောင့်ကြည့်ရန် |
| အစားထိုးအသုံးပြုမှု မဟာဗျူဟာ | ချို့ယွင်းမှုများအတွင်း ခံနိုင်ရည်ရှိခြင်း | ရရှိနိုင်မှု ပိုမိုမြင့်မားခြင်း | မူလရွေးချယ်မှုကို စမ်းပါ → ခြွင်းချက်ဖြစ်လျှင် အစားထိုးအမည်လွှဲကို သုံးပါ |
| Streaming Pipeline | စောစီးစွာ တုံ့ပြန်ချက် | UX တိုးတက်မှု | အဆင့်တစ်ခုစီကို stream လုပ်ပြီး နောက်ဆုံးပြင်ဆင်မှုအတွက် ထည့်သွင်းမှုကို buffer လုပ်ရန် |
| Vector Intent Embeddings | ပိုမိုနက်ရှိုင်းသော လမ်းကြောင်းရွေးချယ်မှု | ရည်ရွယ်ချက်တိကျမှု ပိုမြင့်ခြင်း | prompt ကို embedding ပြုလုပ်၊ cluster ခွဲပြီး centroid ကို စွမ်းဆောင်ရည်နှင့် ချိတ်ဆက်ရန် |
| Trace ထုတ်ယူခြင်း | စစ်ဆေးအတည်ပြုနိုင်သော လုပ်ဆောင်မှုကွင်းဆက် | လိုက်နာမှု/အစီရင်ခံခြင်း | JSON လိုင်းများ ထုတ်ပေးရန်: အဆင့်၊ ရည်ရွယ်ချက်၊ မော်ဒယ်၊ latency_ms, တိုကင်များ |
| ကုန်ကျစရိတ် သရုပ်ဖော်ခြင်း | Cloud မတိုင်မီ ခန့်မှန်းချက် | ဘတ်ဂျက်စီမံကိန်းရေးဆွဲခြင်း | ခန့်မှန်းကုန်ကျစရိတ် သတ်မှတ်ရန်/မော်ဒယ်တစ်ခုစီအလိုက် တိုကင်ကုန်ကျစရိတ်နှင့် လုပ်ငန်းတာဝန်တစ်ခုစီအလိုက် စုစုပေါင်း |
| အဆုံးအဖြတ်တိကျသော မုဒ် | ပြန်လည်ထုတ်လုပ်နိုင်မှုကို ပြန်လည်ထုတ်လုပ်နိုင်ခြင်း | တည်ငြိမ်သော စံနှုန်းတိုင်းတာမှု | Env: `temperature=0`, သတ်မှတ်ထားသော အဆင့်အရေအတွက် |

#### Trace ဖွဲ့စည်းပုံ နမူနာ

```python
trace.append({
  "step": idx,
  "intent": intent,
  "alias": alias,
  "latency_ms": round((end-start)*1000,2),
  "tokens": getattr(usage,'total_tokens',None)
})
```

#### လိုက်လျောညီထွေ အဆင့်မြှင့်တင်မှု အကြမ်းဖျဉ်း

```python
if len(prompt) > 280 or 'compliance' in prompt.lower():
    # escalate to larger reasoning model if available
    alias = 'gpt-oss-20b'
```

#### Model Catalog ကို အလုပ်လုပ်နေစဉ် ပြန်တင်ခြင်း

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
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->