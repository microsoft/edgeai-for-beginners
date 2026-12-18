# सत्र 6: Foundry Local – टूल के रूप में मॉडल

## सारांश

स्थानीय AI ऑपरेटिंग लेयर के भीतर मॉडलों को संयोज्य टूल के रूप में उपयोग करें। यह सत्र दिखाता है कि कई विशिष्ट SLM/LLM कॉल को कैसे श्रृंखलाबद्ध करें, चुनिंदा रूप से कार्यों को कैसे रूट करें, और ऐप्लिकेशनों के लिए एकीकृत SDK इंटरफ़ेस कैसे उपलब्ध कराएँ। आप एक हल्का मॉडल राउटर + टास्क प्लानर बनाएँगे, उसे ऐप स्क्रिप्ट में एकीकृत करेंगे, और प्रोडक्शन वर्कलोड के लिए Azure AI Foundry तक विस्तार का मार्ग रूपरेखित करेंगे।

## सीखने के उद्देश्य

- **अवधारणा समझें** घोषित क्षमताओं वाले परमाण्विक टूल के रूप में मॉडल
- **रूट करें** इरादे के आधार पर अनुरोधों को / हीयूरिस्टिक स्कोरिंग
- **श्रृंखलाबद्ध करें** बहु-चरणीय कार्यों में आउटपुट (विभाजित करें → हल करें → परिष्कृत करें)
- **एकीकृत करें** डाउनस्ट्रीम ऐप्लिकेशनों के लिए एकीकृत क्लाइंट API
- **विस्तार करें** डिज़ाइन को क्लाउड तक (वही OpenAI-संगत अनुबंध)

## पूर्वापेक्षाएँ

- सत्र 1–5 पूरे किए हों
- कई स्थानीय मॉडल कैश किए हों (उदा., `phi-4-mini`, `qwen2.5-coder-0.5b`, `qwen2.5-0.5b`)

### क्रॉस-प्लेटफ़ॉर्म परिवेश स्निपेट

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

दूरस्थ/macOS से VM सेवा तक पहुँच:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## डेमो प्रवाह (30 मिनट)

### 1. टूल क्षमता की घोषणा (5 मिनट)

बनाएँ `samples/06-tools/models_catalog.py`:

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

### 2. इरादे का पता लगाना और रूटिंग (8 मिनट)

बनाएँ `samples/06-tools/router.py`:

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

### 3. बहु-चरणीय कार्य श्रृंखलाबद्ध करना (7 मिनट)

बनाएँ `samples/06-tools/pipeline.py`:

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

### 4. स्टार्टर प्रोजेक्ट: अनुकूलित करें `06-models-as-tools` (5 मिनट)

सुधार:
- स्ट्रीमिंग टोकन समर्थन जोड़ें (क्रमिक UI अपडेट)
- विश्वास स्कोरिंग जोड़ें: शब्दगत ओवरलैप या प्रॉम्प्ट रूब्रिक
- ट्रेस JSON निर्यात करें (इरादा → मॉडल → विलंबता → टोकन उपयोग)
- दोहराए गए उपचरणों के लिए कैश का पुनः उपयोग लागू करें

### 5. Azure तक विस्तार का मार्ग (5 मिनट)

| परत | स्थानीय (Foundry) | क्लाउड (Azure AI Foundry) | संक्रमण रणनीति |
|-------|-----------------|--------------------------|---------------------|
| रूटिंग | हीयूरिस्टिक Python | टिकाऊ माइक्रोसर्विस | कंटेनरीकृत करें और API तैनात करें |
| मॉडल | कैश किए गए SLM | प्रबंधित डिप्लॉयमेंट | स्थानीय नामों को डिप्लॉयमेंट ID से मैप करें |
| अवलोकनीयता | CLI आँकड़े/मैन्युअल | केंद्रीकृत लॉगिंग और मेट्रिक्स | संरचित ट्रेस इवेंट जोड़ें |
| सुरक्षा | केवल स्थानीय होस्ट | Azure प्रमाणीकरण / नेटवर्किंग | सीक्रेट के लिए की वॉल्ट शामिल करें |
| लागत | डिवाइस संसाधन | उपयोग-आधारित बिलिंग | बजट सुरक्षा उपाय जोड़ें |

## सत्यापन चेकलिस्ट

```powershell
foundry run phi-4-mini
foundry run qwen2.5-coder-0.5b
python samples/06-tools/router.py
python samples/06-tools/pipeline.py
```

इरादे-आधारित मॉडल चयन और अंतिम परिष्कृत आउटपुट अपेक्षित है।

## समस्या निवारण

| समस्या | कारण | समाधान |
|---------|-------|-----|
| सभी कार्य एक ही मॉडल को रूट हो रहे हैं | कमज़ोर नियम | समृद्ध करें INTENT_RULES regex सेट |
| पाइपलाइन बीच चरण में विफल होती है | मॉडल लोड नहीं है | चलाएँ `foundry run <model>` |
| आउटपुट में कम सामंजस्य | परिष्करण चरण नहीं है | सारांश और/सत्यापन चरण जोड़ें |

## संदर्भ

- Foundry Local SDK: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- Azure AI Foundry दस्तावेज़: https://learn.microsoft.com/azure/ai-foundry
- प्रॉम्प्ट गुणवत्ता पैटर्न: सत्र 2 देखें

---

**सत्र की अवधि**: 30 मिनट  
**कठिनाई**: विशेषज्ञ

## नमूना परिदृश्य और वर्कशॉप मैपिंग

| वर्कशॉप स्क्रिप्ट / नोटबुक | परिदृश्य | उद्देश्य | डेटासेट / कैटलॉग स्रोत |
|------------------------------|----------|-----------|---------------------------|
| `samples/session06/models_router.py` / `notebooks/session06_models_router.ipynb` | मिश्रित इरादे वाले प्रॉम्प्ट संभालने वाला डेवलपर सहायक (रीफ़ैक्टर, सारांश, वर्गीकरण) | हीयूरिस्टिक इरादा → मॉडल उपनाम रूटिंग और टोकन उपयोग | इनलाइन `CATALOG` + regex `RULES` |
| `samples/session06/models_pipeline.py` / `notebooks/session06_models_pipeline.ipynb` | जटिल कोडिंग सहायता कार्य के लिए बहु-चरणीय योजना और परिष्करण | विभाजन → विशिष्ट निष्पादन → सारांश परिष्करण चरण | वही `CATALOG`; चरण योजना आउटपुट से निकाले गए |

### परिदृश्य का वर्णन
एक इंजीनियरिंग उत्पादकता टूल को अलग-अलग तरह के कार्य मिलते हैं: कोड रीफ़ैक्टर करना, आर्किटेक्चर संबंधी नोट्स का सारांश बनाना, और फ़ीडबैक का वर्गीकरण करना। विलंबता और संसाधन उपयोग कम करने के लिए, एक छोटा सामान्य मॉडल योजना बनाता और सारांश देता है, कोड-विशिष्ट मॉडल रीफ़ैक्टरिंग संभालता है, और हल्का वर्गीकरण-सक्षम मॉडल फ़ीडबैक को लेबल करता है। पाइपलाइन स्क्रिप्ट श्रृंखलाबद्ध करने + परिष्करण का प्रदर्शन करती है; राउटर स्क्रिप्ट अनुकूलनीय एकल-प्रॉम्प्ट रूटिंग को अलग से दिखाती है।

### कैटलॉग स्नैपशॉट
```python
CATALOG = {
    "phi-4-mini": {"capabilities": ["general", "summarize"], "priority": 2},
    "qwen2.5-coder-0.5b": {"capabilities": ["code", "refactor"], "priority": 1},
    "qwen2.5-0.5b": {"capabilities": ["classification", "fast"], "priority": 3}
}
```

### परीक्षण प्रॉम्प्ट के उदाहरण
```json
[
    "Refactor this Python function for readability",
    "Summarize the importance of small language models",
    "Classify this feedback: The UI is slow but pretty",
    "Generate a refactored version of a slow Python loop and summarize performance gains."
]
```

### ट्रेस विस्तार (वैकल्पिक)
इसके लिए प्रति-चरण ट्रेस JSON पंक्तियाँ जोड़ें `models_pipeline.py`:
```python
trace.append({
    "step": step_idx,
    "intent": intent,
    "alias": alias,
    "latency_ms": round((end-start)*1000,2),
    "tokens": getattr(usage,'total_tokens',None)
})
```

### एस्केलेशन हीयूरिस्टिक (विचार)
यदि योजना में "optimize", "security" जैसे कीवर्ड हों या चरण की लंबाई > 280 अक्षरों से अधिक हो → बड़े मॉडल पर एस्केलेट करें (उदा., `gpt-oss-20b`) केवल उस चरण के लिए।

### वैकल्पिक सुधार

| क्षेत्र | सुधार | मूल्य | संकेत |
|------|-------------|-------|------|
| कैशिंग | मैनेजर + क्लाइंट ऑब्जेक्ट का पुनः उपयोग करें | कम विलंबता, कम ओवरहेड | उपयोग करें `workshop_utils.get_client` |
| उपयोग मेट्रिक्स | टोकन और प्रति-चरण विलंबता रिकॉर्ड करें | प्रोफ़ाइलिंग और अनुकूलन | हर रूट किए गए कॉल का समय मापें; ट्रेस सूची में सहेजें |
| अनुकूली रूटिंग | विश्वास / लागत-जागरूक | गुणवत्ता और लागत के बीच बेहतर संतुलन | स्कोरिंग जोड़ें: यदि प्रॉम्प्ट में > N अक्षर हों या regex डोमेन से मेल खाए → बड़े मॉडल पर एस्केलेट करें |
| गतिशील क्षमता रजिस्ट्री | कैटलॉग को हॉट रीलोड करें | रीस्टार्ट या री-डिप्लॉय की आवश्यकता नहीं | लोड करें `catalog.json` रनटाइम पर; फ़ाइल टाइमस्टैम्प पर नज़र रखें |
| फ़ॉलबैक रणनीति | विफलताओं के दौरान मज़बूती | अधिक उपलब्धता | प्राथमिक को आज़माएँ → अपवाद होने पर फ़ॉलबैक उपनाम का उपयोग करें |
| स्ट्रीमिंग पाइपलाइन | शीघ्र फ़ीडबैक | UX में सुधार | हर चरण स्ट्रीम करें और अंतिम परिष्करण इनपुट को बफ़र करें |
| वेक्टर इरादा एम्बेडिंग | अधिक सूक्ष्म रूटिंग | इरादे की अधिक सटीकता | प्रॉम्प्ट एम्बेड करें, क्लस्टर करें और सेंट्रॉइड को क्षमता से मैप करें |
| ट्रेस निर्यात | ऑडिट योग्य श्रृंखला | अनुपालन/रिपोर्टिंग | JSON पंक्तियाँ उत्सर्जित करें: चरण, इरादा, मॉडल, latency_ms, टोकन |
| लागत सिमुलेशन | क्लाउड से पहले अनुमान | बजट योजना | काल्पनिक लागत निर्धारित करें/प्रति मॉडल टोकन और प्रति कार्य कुल लागत |
| नियतात्मक मोड | पुनरुत्पादन की संगतता | स्थिर बेंचमार्किंग | परिवेश: `temperature=0`, चरणों की निश्चित संख्या |

#### ट्रेस संरचना का उदाहरण

```python
trace.append({
  "step": idx,
  "intent": intent,
  "alias": alias,
  "latency_ms": round((end-start)*1000,2),
  "tokens": getattr(usage,'total_tokens',None)
})
```

#### अनुकूली एस्केलेशन का खाका

```python
if len(prompt) > 280 or 'compliance' in prompt.lower():
    # escalate to larger reasoning model if available
    alias = 'gpt-oss-20b'
```

#### मॉडल कैटलॉग हॉट रीलोड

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
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->