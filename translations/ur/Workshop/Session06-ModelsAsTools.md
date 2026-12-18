# سیشن 6: Foundry Local – ماڈلز بطور ٹولز

## خلاصہ

ماڈلز کو مقامی AI آپریٹنگ لیئر کے اندر قابلِ ترکیب ٹولز کے طور پر استعمال کریں۔ اس سیشن میں دکھایا گیا ہے کہ متعدد مخصوص SLM/LLM کالز کو کیسے زنجیروار جوڑا جائے، کاموں کو منتخب طور پر کیسے بھیجا جائے، اور ایپلی کیشنز کو ایک یکساں SDK انٹرفیس کیسے فراہم کیا جائے۔ آپ ایک ہلکا پھلکا ماڈل راؤٹر + ٹاسک پلانر بنائیں گے، اسے ایپ اسکرپٹ میں شامل کریں گے، اور پروڈکشن ورک لوڈز کے لیے Azure AI Foundry تک توسیع کا راستہ بیان کریں گے۔

## سیکھنے کے مقاصد

- **تصور کریں** ماڈلز کو متعین صلاحیتوں کے حامل بنیادی ٹولز کے طور پر
- **روٹ کریں** ارادے کی بنیاد پر درخواستوں کو / ہیورسٹک اسکورنگ
- **زنجیروار جوڑیں** کثیر مرحلہ کاموں کے دوران نتائج کو (تقسیم کریں → حل کریں → بہتر بنائیں)
- **شامل کریں** بعد کی ایپلی کیشنز کے لیے ایک یکساں کلائنٹ API
- **توسیع کریں** ڈیزائن کو کلاؤڈ تک (وہی OpenAI-مطابق معاہدہ)

## پیشگی تقاضے

- سیشن 1–5 مکمل ہوں
- متعدد مقامی ماڈلز کیش میں موجود ہوں (مثلاً، `phi-4-mini`, `qwen2.5-coder-0.5b`, `qwen2.5-0.5b`)

### کثیر پلیٹ فارم ماحول کا ٹکڑا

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

ریموٹ/macOS سے VM سروس تک رسائی:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## ڈیمو کا بہاؤ (30 منٹ)

### 1. ٹول کی صلاحیت کا اعلان (5 منٹ)

بنائیں `samples/06-tools/models_catalog.py`:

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

### 2. ارادے کی شناخت اور روٹنگ (8 منٹ)

بنائیں `samples/06-tools/router.py`:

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

### 3. کثیر مرحلہ کام کی زنجیربندی (7 منٹ)

بنائیں `samples/06-tools/pipeline.py`:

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

### 4. ابتدائی پروجیکٹ: موافق بنائیں `06-models-as-tools` (5 منٹ)

بہتریاں:
- اسٹریمنگ ٹوکن کی معاونت شامل کریں (بتدریج UI اپ ڈیٹ)
- اعتماد کا اسکور شامل کریں: لغوی مماثلت یا پرامپٹ روبریک
- ٹریس JSON برآمد کریں (ارادہ → ماڈل → تاخیر → ٹوکن کا استعمال)
- بار بار آنے والے ذیلی مراحل کے لیے کیش کا دوبارہ استعمال نافذ کریں

### 5. Azure تک توسیع کا راستہ (5 منٹ)

| لیئر | مقامی (Foundry) | کلاؤڈ (Azure AI Foundry) | منتقلی کی حکمتِ عملی |
|-------|-----------------|--------------------------|---------------------|
| روٹنگ | ہیورسٹک Python | پائیدار مائیکرو سروس | کنٹینرائز کریں اور API تعینات کریں |
| ماڈلز | کیش شدہ SLMs | منظم تعیناتیاں | مقامی ناموں کو تعیناتی IDs سے جوڑیں |
| مشاہدہ پذیری | CLI کے اعدادوشمار/دستی | مرکزی لاگنگ اور میٹرکس | ساختہ ٹریس ایونٹس شامل کریں |
| سیکیورٹی | صرف مقامی ہوسٹ | Azure کی توثیق / نیٹ ورکنگ | رازوں کے لیے کی والٹ متعارف کرائیں |
| لاگت | ڈیوائس کے وسائل | استعمال پر مبنی بلنگ | بجٹ کی حفاظتی حدود شامل کریں |

## توثیق کی فہرست

```powershell
foundry run phi-4-mini
foundry run qwen2.5-coder-0.5b
python samples/06-tools/router.py
python samples/06-tools/pipeline.py
```

توقع ہے کہ ارادے کی بنیاد پر ماڈل منتخب ہوگا اور آخری نتیجے کو بہتر بنایا جائے گا۔

## مسائل کا ازالہ

| مسئلہ | وجہ | حل |
|---------|-------|-----|
| تمام کام ایک ہی ماڈل کو بھیجے جاتے ہیں | کمزور قواعد | بہتر بنائیں INTENT_RULES regex سیٹ |
| پائپ لائن درمیان میں ناکام ہو جاتی ہے | ماڈل لوڈ نہیں ہے | چلائیں `foundry run <model>` |
| نتیجے میں کم ربط | بہتری کا مرحلہ موجود نہیں | خلاصہ سازی شامل کریں/توثیقی مرحلہ |

## حوالہ جات

- Foundry Local SDK: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- Azure AI Foundry دستاویزات: https://learn.microsoft.com/azure/ai-foundry
- پرامپٹ کے معیار کے نمونے: سیشن 2 دیکھیں

---

**سیشن کا دورانیہ**: 30 منٹ  
**مشکل کی سطح**: ماہر

## نمونہ منظرنامہ اور ورکشاپ کی مطابقت

| ورکشاپ اسکرپٹس / نوٹ بکس | منظرنامہ | مقصد | ڈیٹاسیٹ / کیٹلاگ کا ماخذ |
|------------------------------|----------|-----------|---------------------------|
| `samples/session06/models_router.py` / `notebooks/session06_models_router.ipynb` | مخلوط ارادے والے پرامپٹس سنبھالنے والا ڈویلپر معاون (ریفیکٹر، خلاصہ بنائیں، درجہ بندی کریں) | ہیورسٹک ارادہ → ماڈل عرف کی روٹنگ، ٹوکن کے استعمال سمیت | ان لائن `CATALOG` + regex `RULES` |
| `samples/session06/models_pipeline.py` / `notebooks/session06_models_pipeline.ipynb` | پیچیدہ کوڈنگ معاونتی کام کے لیے کثیر مرحلہ منصوبہ بندی اور اصلاح | تقسیم → مخصوص عمل درآمد → خلاصہ سازی اور اصلاح کا مرحلہ | وہی `CATALOG`؛ مراحل منصوبے کے نتیجے سے اخذ کیے گئے |

### منظرنامے کی کہانی
انجینئرنگ کی پیداواریت کا ایک ٹول مختلف نوعیت کے کام وصول کرتا ہے: کوڈ کو ریفیکٹر کرنا، آرکیٹیکچرل نوٹس کا خلاصہ بنانا، اور فیڈبیک کی درجہ بندی کرنا۔ تاخیر اور وسائل کے استعمال کو کم سے کم کرنے کے لیے، ایک چھوٹا عمومی ماڈل منصوبہ بندی اور خلاصہ سازی کرتا ہے، کوڈ کے لیے مخصوص ماڈل ریفیکٹرنگ سنبھالتا ہے، اور درجہ بندی کی صلاحیت رکھنے والا ہلکا پھلکا ماڈل فیڈبیک کو لیبل کرتا ہے۔ پائپ لائن اسکرپٹ زنجیربندی + اصلاح کا مظاہرہ کرتا ہے؛ راؤٹر اسکرپٹ موافق سنگل پرامپٹ روٹنگ کو الگ رکھتا ہے۔

### کیٹلاگ کا جائزہ
```python
CATALOG = {
    "phi-4-mini": {"capabilities": ["general", "summarize"], "priority": 2},
    "qwen2.5-coder-0.5b": {"capabilities": ["code", "refactor"], "priority": 1},
    "qwen2.5-0.5b": {"capabilities": ["classification", "fast"], "priority": 3}
}
```

### مثالی ٹیسٹ پرامپٹس
```json
[
    "Refactor this Python function for readability",
    "Summarize the importance of small language models",
    "Classify this feedback: The UI is slow but pretty",
    "Generate a refactored version of a slow Python loop and summarize performance gains."
]
```

### ٹریس کی توسیع (اختیاری)
ہر مرحلے کے لیے ٹریس JSON لائنیں شامل کریں `models_pipeline.py`:
```python
trace.append({
    "step": step_idx,
    "intent": intent,
    "alias": alias,
    "latency_ms": round((end-start)*1000,2),
    "tokens": getattr(usage,'total_tokens',None)
})
```

### اضافے کا ہیورسٹک (خیال)
اگر منصوبے میں "optimize"، "security" جیسے کلیدی الفاظ ہوں، یا مرحلے کی لمبائی > 280 حروف → بڑے ماڈل کی طرف بھیجیں (مثلاً، `gpt-oss-20b`) صرف اسی مرحلے کے لیے۔

### اختیاری بہتریاں

| علاقہ | بہتری | قدر | اشارہ |
|------|-------------|-------|------|
| کیشنگ | مینیجر + کلائنٹ آبجیکٹس دوبارہ استعمال کریں | کم تاخیر، کم اضافی خرچ | استعمال کریں `workshop_utils.get_client` |
| استعمال کے میٹرکس | ٹوکنز اور ہر مرحلے کی تاخیر ریکارڈ کریں | پروفائلنگ اور اصلاح | ہر روٹ کی گئی کال کا وقت لیں؛ ٹریس فہرست میں محفوظ کریں |
| موافق روٹنگ | اعتماد / لاگت سے باخبر | معیار اور لاگت میں بہتر توازن | اسکورنگ شامل کریں: اگر پرامپٹ > N حروف کا ہو یا regex ڈومین سے میل کھائے → بڑے ماڈل کی طرف بھیجیں |
| متحرک صلاحیتوں کی رجسٹری | کیٹلاگ کو ہاٹ ری لوڈ کریں | دوبارہ شروع کیے بغیر دوبارہ تعیناتی | لوڈ کریں `catalog.json` رن ٹائم پر؛ فائل کے ٹائم اسٹیمپ کی نگرانی کریں |
| فال بیک حکمتِ عملی | ناکامیوں کے دوران مضبوطی | زیادہ دستیابی | بنیادی آزمائیں → استثنا آنے پر فال بیک عرف استعمال کریں |
| اسٹریمنگ پائپ لائن | ابتدائی فیڈبیک | UX میں بہتری | ہر مرحلے کو اسٹریم کریں اور آخری اصلاح کے اِن پٹ کو بفر کریں |
| ویکٹر ارادے کے ایمبیڈنگز | زیادہ باریک روٹنگ | ارادے کی زیادہ درستگی | پرامپٹ کو ایمبیڈ کریں، کلسٹر بنائیں اور سینٹروئیڈ کو صلاحیت سے جوڑیں |
| ٹریس برآمد | قابلِ آڈٹ زنجیر | تعمیل/رپورٹنگ | JSON لائنیں جاری کریں: مرحلہ، ارادہ، ماڈل، latency_ms، ٹوکنز |
| لاگت کا تخمینہ | کلاؤڈ سے پہلے تخمینہ | بجٹ کی منصوبہ بندی | فرضی لاگت مقرر کریں/ہر ماڈل کے لیے فی ٹوکن اور فی کام مجموعی لاگت |
| متعین موڈ | دوبارہ پیدا کیے جانے کے قابل نتائج | مستحکم بینچ مارکنگ | ماحول: `temperature=0`، مراحل کی مقررہ تعداد |

#### ٹریس کی ساخت کی مثال

```python
trace.append({
  "step": idx,
  "intent": intent,
  "alias": alias,
  "latency_ms": round((end-start)*1000,2),
  "tokens": getattr(usage,'total_tokens',None)
})
```

#### موافق اضافے کا خاکہ

```python
if len(prompt) > 280 or 'compliance' in prompt.lower():
    # escalate to larger reasoning model if available
    alias = 'gpt-oss-20b'
```

#### ماڈل کیٹلاگ ہاٹ ری لوڈ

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
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->