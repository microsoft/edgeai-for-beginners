# அமர்வு 6: Foundry Local – கருவிகளாக மாதிரிகள்

## சுருக்கம்

உள்ளூர் AI இயக்க அடுக்குக்குள் மாதிரிகளை இணைக்கக்கூடிய கருவிகளாகப் பயன்படுத்துங்கள். பல சிறப்புப் பயன்பாட்டு SLM/LLM அழைப்புகளை எவ்வாறு சங்கிலியாக இணைப்பது, பணிகளைத் தேர்ந்தெடுத்து வழிமாற்றுவது, பயன்பாடுகளுக்கு ஒருங்கிணைந்த SDK இடைமுகத்தை எவ்வாறு வழங்குவது என்பதை இந்த அமர்வு காட்டுகிறது. இலகுரக மாதிரி வழிமாற்றி + பணி திட்டமிடியை உருவாக்கி, அதை பயன்பாட்டின் ஸ்கிரிப்டுடன் ஒருங்கிணைத்து, உற்பத்திப் பணிச்சுமைகளுக்காக Azure AI Foundry-க்கு அளவிடும் பாதையை வகுப்பீர்கள்.

## கற்றல் நோக்கங்கள்

- **கருத்தாக்கம் செய்யுங்கள்** அறிவிக்கப்பட்ட திறன்களைக் கொண்ட அணு அளவிலான கருவிகளாக மாதிரிகளை
- **வழிமாற்றுங்கள்** நோக்கத்தின் அடிப்படையில் கோரிக்கைகளை / ஹியூரிஸ்டிக் மதிப்பீட்டின் அடிப்படையில்
- **சங்கிலியாக இணைக்குங்கள்** பல-படி பணிகளின் வெளியீடுகளை (பிரித்தல் → தீர்த்தல் → செம்மைப்படுத்தல்)
- **ஒருங்கிணையுங்கள்** கீழ்நிலைப் பயன்பாடுகளுக்கான ஒருங்கிணைந்த கிளையன்ட் API-ஐ
- **அளவிடுங்கள்** வடிவமைப்பை மேகத்துக்கு (அதே OpenAI-உடன் இணக்கமான ஒப்பந்தம்)

## முன்தேவைகள்

- அமர்வுகள் 1–5 முடிக்கப்பட்டிருக்க வேண்டும்
- பல உள்ளூர் மாதிரிகள் தேக்ககப்படுத்தப்பட்டிருக்க வேண்டும் (எ.கா., `phi-4-mini`, `qwen2.5-coder-0.5b`, `qwen2.5-0.5b`)

### குறுக்குத் தளச் சூழல் துணுக்குகள்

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

தொலைநிலை/macOS இலிருந்து VM சேவை அணுகல்:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## செயல்விளக்கப் பாய்வு (30 நிமிடம்)

### 1. கருவித் திறன் அறிவிப்பு (5 நிமிடம்)

உருவாக்குங்கள் `samples/06-tools/models_catalog.py`:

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

### 2. நோக்கத்தைக் கண்டறிதலும் வழிமாற்றலும் (8 நிமிடம்)

உருவாக்குங்கள் `samples/06-tools/router.py`:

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

### 3. பல-படி பணி சங்கிலியாக்கம் (7 நிமிடம்)

உருவாக்குங்கள் `samples/06-tools/pipeline.py`:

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

### 4. தொடக்கத் திட்டம்: தழுவுங்கள் `06-models-as-tools` (5 நிமிடம்)

மேம்பாடுகள்:
- ஸ்ட்ரீமிங் டோக்கன் ஆதரவைச் சேர்க்கவும் (படிப்படியான UI புதுப்பிப்பு)
- நம்பகத்தன்மை மதிப்பீட்டைச் சேர்க்கவும்: சொல் ஒற்றுமை அல்லது prompt மதிப்பீட்டு அளவுகோல்
- trace JSON-ஐ ஏற்றுமதி செய்யவும் (நோக்கம் → மாதிரி → தாமதம் → டோக்கன் பயன்பாடு)
- மீண்டும் வரும் துணைப் படிகளுக்கு தேக்கக மறுபயன்பாட்டைச் செயல்படுத்தவும்

### 5. Azure-க்கு அளவிடும் பாதை (5 நிமிடம்)

| அடுக்கு | உள்ளூர் (Foundry) | மேகம் (Azure AI Foundry) | மாற்ற உத்தி |
|-------|-----------------|--------------------------|---------------------|
| வழிமாற்றல் | ஹியூரிஸ்டிக் Python | நிலைத்த மைக்ரோசேவை | கொள்கலனாக்கி API-ஐ வெளியிடவும் |
| மாதிரிகள் | தேக்ககப்படுத்தப்பட்ட SLM-கள் | நிர்வகிக்கப்படும் வரிசைப்படுத்தல்கள் | உள்ளூர் பெயர்களை வரிசைப்படுத்தல் ID-களுடன் பொருத்தவும் |
| கவனிப்புத்திறன் | CLI புள்ளிவிவரங்கள்/கைமுறை | மையப்படுத்தப்பட்ட பதிவேடுகள் மற்றும் அளவீடுகள் | கட்டமைக்கப்பட்ட trace நிகழ்வுகளைச் சேர்க்கவும் |
| பாதுகாப்பு | உள்ளூர் ஹோஸ்ட் மட்டும் | Azure அங்கீகாரம் / நெட்வொர்க்கிங் | ரகசியங்களுக்காக key vault-ஐ அறிமுகப்படுத்தவும் |
| செலவு | சாதன வளம் | பயன்பாட்டின் அடிப்படையிலான கட்டணம் | பட்ஜெட் பாதுகாப்பு வரம்புகளைச் சேர்க்கவும் |

## சரிபார்ப்புப் பட்டியல்

```powershell
foundry run phi-4-mini
foundry run qwen2.5-coder-0.5b
python samples/06-tools/router.py
python samples/06-tools/pipeline.py
```

நோக்கத்தின் அடிப்படையில் மாதிரித் தேர்வும் இறுதியாகச் செம்மைப்படுத்தப்பட்ட வெளியீடும் எதிர்பார்க்கப்படுகின்றன.

## பிழைத்திருத்தம்

| சிக்கல் | காரணம் | தீர்வு |
|---------|-------|-----|
| எல்லாப் பணிகளும் ஒரே மாதிரிக்கு வழிமாற்றப்படுகின்றன | பலவீனமான விதிகள் | மேம்படுத்தவும் INTENT_RULES regex தொகுப்பு |
| படிநடத்தை நடுவில் தோல்வியடைகிறது | மாதிரி ஏற்றப்படவில்லை | இயக்கவும் `foundry run <model>` |
| வெளியீட்டில் குறைந்த ஒத்திசைவு | செம்மைப்படுத்தும் கட்டம் இல்லை | சுருக்கத்தைச் சேர்க்கவும்/சரிபார்ப்புக் கட்டம் |

## மேற்கோள்கள்

- Foundry Local SDK: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- Azure AI Foundry ஆவணங்கள்: https://learn.microsoft.com/azure/ai-foundry
- Prompt தர வடிவங்கள்: அமர்வு 2-ஐப் பார்க்கவும்

---

**அமர்வு கால அளவு**: 30 நிமிடம்  
**சிரமநிலை**: நிபுணர்

## மாதிரி நிகழ்வும் பட்டறை வரைபடமும்

| பட்டறை ஸ்கிரிப்டுகள் / குறிப்பேடுகள் | நிகழ்வு | நோக்கம் | தரவுத்தொகுப்பு / பட்டியல் மூலம் |
|------------------------------|----------|-----------|---------------------------|
| `samples/session06/models_router.py` / `notebooks/session06_models_router.ipynb` | கலந்த நோக்கமுள்ள prompt-களைக் கையாளும் உருவாக்குநர் உதவியாளர் (மறுசீரமைத்தல், சுருக்குதல், வகைப்படுத்துதல்) | ஹியூரிஸ்டிக் நோக்கம் → டோக்கன் பயன்பாட்டுடன் மாதிரி மாற்றுப்பெயர் வழிமாற்றல் | உட்பொதிக்கப்பட்ட `CATALOG` + regex `RULES` |
| `samples/session06/models_pipeline.py` / `notebooks/session06_models_pipeline.ipynb` | சிக்கலான குறியீட்டு உதவிப் பணிக்கான பல-படி திட்டமிடலும் செம்மைப்படுத்தலும் | பிரித்தல் → சிறப்புப் பணிநிறைவேற்றம் → சுருக்கச் செம்மைப்படுத்தல் படி | அதே `CATALOG`; திட்ட வெளியீட்டிலிருந்து பெறப்பட்ட படிகள் |

### நிகழ்வு விவரிப்பு
ஒரு பொறியியல் உற்பத்தித்திறன் கருவி பலவகைப் பணிகளைப் பெறுகிறது: குறியீட்டை மறுசீரமைத்தல், கட்டமைப்புக் குறிப்புகளைச் சுருக்குதல், கருத்துகளை வகைப்படுத்துதல். தாமதத்தையும் வளப் பயன்பாட்டையும் குறைக்க, சிறிய பொது மாதிரி திட்டமிட்டு சுருக்குகிறது; குறியீட்டுக்கெனச் சிறப்பாக்கப்பட்ட மாதிரி மறுசீரமைப்பைக் கையாளுகிறது; இலகுரக வகைப்படுத்தல் திறனுள்ள மாதிரி கருத்துகளுக்கு வகைப்படுத்தலை வழங்குகிறது. பைப்லைன் ஸ்கிரிப்ட் சங்கிலியாக்கம் + செம்மைப்படுத்தலைக் காட்டுகிறது; வழிமாற்றி ஸ்கிரிப்ட் தகவமைவான ஒற்றை-prompt வழிமாற்றலைத் தனியே கையாளுகிறது.

### பட்டியல் கண்ணோட்டம்
```python
CATALOG = {
    "phi-4-mini": {"capabilities": ["general", "summarize"], "priority": 2},
    "qwen2.5-coder-0.5b": {"capabilities": ["code", "refactor"], "priority": 1},
    "qwen2.5-0.5b": {"capabilities": ["classification", "fast"], "priority": 3}
}
```

### சோதனை prompt-களுக்கான எடுத்துக்காட்டுகள்
```json
[
    "Refactor this Python function for readability",
    "Summarize the importance of small language models",
    "Classify this feedback: The UI is slow but pretty",
    "Generate a refactored version of a slow Python loop and summarize performance gains."
]
```

### Trace விரிவாக்கம் (விருப்பத்தேர்வு)
ஒவ்வொரு படிக்கும் trace JSON வரிகளைச் சேர்க்கவும் `models_pipeline.py`:
```python
trace.append({
    "step": step_idx,
    "intent": intent,
    "alias": alias,
    "latency_ms": round((end-start)*1000,2),
    "tokens": getattr(usage,'total_tokens',None)
})
```

### உயர்நிலைக்கு மாற்றும் ஹியூரிஸ்டிக் (யோசனை)
திட்டத்தில் "optimize", "security" போன்ற முக்கியச்சொற்கள் இருந்தாலோ, படியின் நீளம் > 280 எழுத்துகள் → பெரிய மாதிரிக்கு உயர்நிலைக்கு மாற்றவும் (எ.கா., `gpt-oss-20b`) அந்தப் படிக்கு மட்டும்.

### விருப்ப மேம்பாடுகள்

| பகுதி | மேம்பாடு | மதிப்பு | குறிப்பு |
|------|-------------|-------|------|
| தேக்ககப்படுத்தல் | மேலாளர் + கிளையன்ட் பொருட்களை மீண்டும் பயன்படுத்தவும் | குறைந்த தாமதம், குறைந்த மேலதிகச் செலவு | பயன்படுத்தவும் `workshop_utils.get_client` |
| பயன்பாட்டு அளவீடுகள் | டோக்கன்களையும் ஒவ்வொரு படிக்கான தாமதத்தையும் பதிவு செய்யவும் | செயல்திறன் விவரப்படுத்தலும் மேம்படுத்தலும் | வழிமாற்றப்பட்ட ஒவ்வொரு அழைப்பின் நேரத்தையும் கணக்கிட்டு trace பட்டியலில் சேமிக்கவும் |
| தகவமைவு வழிமாற்றல் | நம்பகத்தன்மை / செலவைக் கருத்தில் கொண்டு | தரம்-செலவு இடையிலான சிறந்த சமநிலை | மதிப்பீட்டைச் சேர்க்கவும்: prompt-இல் > N எழுத்துகள் இருந்தாலோ அல்லது regex பொருத்தங்கள் துறையைக் காட்டினாலோ → பெரிய மாதிரிக்கு உயர்நிலைக்கு மாற்றவும் |
| மாறும் திறன் பதிவேடு | பட்டியலைச் சூடாக மீளேற்றவும் | மறுதொடக்கம் அல்லது மறுவெளியீடு தேவையில்லை | ஏற்றவும் `catalog.json` இயக்கநேரத்தில்; கோப்பு நேரமுத்திரையைக் கண்காணிக்கவும் |
| மாற்று வழிமுறை | தோல்விகளின்போது உறுதித்தன்மை | அதிகக் கிடைப்புத்தன்மை | முதன்மையை முயற்சிக்கவும் → விதிவிலக்கு ஏற்பட்டால் மாற்றுப்பெயருக்கு மாறவும் |
| ஸ்ட்ரீமிங் பைப்லைன் | முன்கூட்டிய பின்னூட்டம் | UX மேம்பாடு | ஒவ்வொரு படியையும் ஸ்ட்ரீம் செய்து, இறுதிச் செம்மைப்படுத்தல் உள்ளீட்டை இடையகப்படுத்தவும் |
| வெக்டர் நோக்க உட்பொதிவுகள் | மேலும் நுட்பமான வழிமாற்றல் | அதிக நோக்கத் துல்லியம் | prompt-ஐ உட்பொதித்து, குழுவாக்கி, மையப்புள்ளியைத் திறனுடன் பொருத்தவும் |
| Trace ஏற்றுமதி | தணிக்கை செய்யக்கூடிய சங்கிலி | இணக்கநிலை/அறிக்கையிடல் | JSON வரிகளை வெளியிடவும்: படி, நோக்கம், மாதிரி, latency_ms, டோக்கன்கள் |
| செலவு உருவகப்படுத்தல் | மேகத்துக்கு முன் மதிப்பீடு | பட்ஜெட் திட்டமிடல் | கற்பனைச் செலவை ஒதுக்கவும்/ஒவ்வொரு மாதிரிக்குமான டோக்கன்; பணிக்கான மொத்தம் |
| தீர்மானிக்கப்பட்ட முறை | மீண்டும் உருவாக்கக்கூடிய தன்மை | நிலையான தரப்படுத்தல் | சூழல்: `temperature=0`, நிலையான படி எண்ணிக்கை |

#### Trace கட்டமைப்பு எடுத்துக்காட்டு

```python
trace.append({
  "step": idx,
  "intent": intent,
  "alias": alias,
  "latency_ms": round((end-start)*1000,2),
  "tokens": getattr(usage,'total_tokens',None)
})
```

#### தகவமைவு உயர்நிலைக்கு மாற்றும் வரைவு

```python
if len(prompt) > 280 or 'compliance' in prompt.lower():
    # escalate to larger reasoning model if available
    alias = 'gpt-oss-20b'
```

#### மாதிரிப் பட்டியல் சூடாக மீளேற்றம்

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
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->