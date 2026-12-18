# جلسه ۶: Foundry Local – مدل‌ها به‌عنوان ابزار

## چکیده

مدل‌ها را به‌عنوان ابزارهای ترکیب‌پذیر در لایهٔ عملیاتی هوش مصنوعی محلی به کار بگیرید. این جلسه نشان می‌دهد چگونه چند SLM تخصصی را به هم زنجیر کنید/، فراخوانی‌های LLM را به‌طور گزینشی مسیریابی کنید و یک سطح SDK یکپارچه در اختیار برنامه‌ها بگذارید. یک مسیریاب مدل و برنامه‌ریز وظایف سبک می‌سازید، آن را در اسکریپت برنامه ادغام می‌کنید و مسیر مقیاس‌پذیری به Azure AI Foundry برای بارهای کاری عملیاتی را ترسیم می‌کنید.

## اهداف یادگیری

- **مفهوم‌سازی** مدل‌ها به‌عنوان ابزارهای اتمی با قابلیت‌های اعلام‌شده
- **مسیریابی** درخواست‌ها بر اساس قصد / امتیازدهی اکتشافی
- **زنجیره‌سازی** خروجی‌ها در وظایف چندمرحله‌ای (تجزیه → حل → پالایش)
- **ادغام** یک API کلاینت یکپارچه برای برنامه‌های پایین‌دستی
- **مقیاس‌دادن** طراحی به فضای ابری (قرارداد سازگار با OpenAI یکسان)

## پیش‌نیازها

- جلسه‌های ۱ تا ۵ را تکمیل کرده باشید
- چندین مدل محلی در حافظهٔ پنهان ذخیره شده باشند (برای مثال، `phi-4-mini`, `qwen2.5-coder-0.5b`, `qwen2.5-0.5b`)

### قطعه‌کد محیط چندسکویی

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

راه دور/دسترسی به سرویس VM از macOS:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## روند دموی عملی (۳۰ دقیقه)

### ۱. تعریف قابلیت‌های ابزار (۵ دقیقه)

ایجاد `samples/06-tools/models_catalog.py`:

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

### ۲. تشخیص قصد و مسیریابی (۸ دقیقه)

ایجاد `samples/06-tools/router.py`:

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

### ۳. زنجیره‌سازی وظایف چندمرحله‌ای (۷ دقیقه)

ایجاد `samples/06-tools/pipeline.py`:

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

### ۴. پروژهٔ آغازین: سازگار کردن `06-models-as-tools` (۵ دقیقه)

بهبودها:
- پشتیبانی از توکن‌های جریانی را اضافه کنید (به‌روزرسانی تدریجی رابط کاربری)
- امتیازدهی اطمینان را اضافه کنید: هم‌پوشانی واژگانی یا معیار ارزیابی پرامپت
- JSON ردگیری را صادر کنید (قصد → مدل → تأخیر → میزان استفاده از توکن)
- استفادهٔ مجدد از حافظهٔ پنهان را برای زیرمرحله‌های تکراری پیاده‌سازی کنید

### ۵. مسیر مقیاس‌پذیری به Azure (۵ دقیقه)

| لایه | محلی (Foundry) | ابری (Azure AI Foundry) | راهبرد انتقال |
|-------|-----------------|--------------------------|---------------------|
| مسیریابی | پایتون اکتشافی | ریزخدمت پایدار | API را در کانتینر قرار دهید و مستقر کنید |
| مدل‌ها | SLMهای ذخیره‌شده در حافظهٔ پنهان | استقرارهای مدیریت‌شده | نام‌های محلی را به شناسه‌های استقرار نگاشت کنید |
| مشاهده‌پذیری | آمار CLI/دستی | ثبت گزارش و سنجه‌های متمرکز | رویدادهای ردگیری ساخت‌یافته اضافه کنید |
| امنیت | فقط میزبان محلی | احراز هویت Azure / شبکه‌سازی | برای اطلاعات محرمانه، خزانهٔ کلید معرفی کنید |
| هزینه | منابع دستگاه | صورتحساب مبتنی بر مصرف | محدودیت‌های بودجه اضافه کنید |

## فهرست بررسی اعتبارسنجی

```powershell
foundry run phi-4-mini
foundry run qwen2.5-coder-0.5b
python samples/06-tools/router.py
python samples/06-tools/pipeline.py
```

انتظار می‌رود انتخاب مدل بر اساس قصد و خروجی نهایی پالایش‌شده را مشاهده کنید.

## عیب‌یابی

| مشکل | علت | راه‌حل |
|---------|-------|-----|
| همهٔ وظایف به یک مدل واحد مسیریابی می‌شوند | قواعد ضعیف | مجموعهٔ عبارت‌های منظم را غنی‌تر کنید INTENT_RULES مجموعهٔ regex |
| خط لوله در میانهٔ کار با شکست مواجه می‌شود | مدل بارگذاری نشده است | اجرا کنید `foundry run <model>` |
| انسجام پایین خروجی | مرحلهٔ پالایش وجود ندارد | مرحلهٔ خلاصه‌سازی را اضافه کنید/مرحلهٔ اعتبارسنجی |

## مراجع

- SDK مربوط به Foundry Local: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- مستندات Azure AI Foundry: https://learn.microsoft.com/azure/ai-foundry
- الگوهای کیفیت پرامپت: جلسهٔ ۲ را ببینید

---

**مدت جلسه**: ۳۰ دقیقه  
**سطح دشواری**: پیشرفته

## سناریوی نمونه و نگاشت کارگاه

| اسکریپت‌های کارگاه / دفترچه‌های یادداشت | سناریو | هدف | مجموعه‌داده / منبع فهرست |
|------------------------------|----------|-----------|---------------------------|
| `samples/session06/models_router.py` / `notebooks/session06_models_router.ipynb` | دستیار توسعه‌دهنده برای رسیدگی به پرامپت‌های دارای قصدهای ترکیبی (بازآرایی، خلاصه‌سازی، دسته‌بندی) | مسیریابی قصد اکتشافی → نام مستعار مدل با استفاده از توکن‌ها | درون‌خطی `CATALOG` + regex `RULES` |
| `samples/session06/models_pipeline.py` / `notebooks/session06_models_pipeline.ipynb` | برنامه‌ریزی چندمرحله‌ای و پالایش برای یک وظیفهٔ پیچیدهٔ کمک به کدنویسی | تجزیه → اجرای تخصصی → مرحلهٔ پالایشِ خلاصه‌سازی | همان `CATALOG`؛ گام‌ها از خروجی برنامه استخراج می‌شوند |

### شرح سناریو
یک ابزار بهره‌وری مهندسی وظایف ناهمگونی دریافت می‌کند: بازآرایی کد، خلاصه‌سازی یادداشت‌های معماری و دسته‌بندی بازخورد. برای به حداقل رساندن تأخیر و مصرف منابع، یک مدل عمومی کوچک برنامه‌ریزی و خلاصه‌سازی را انجام می‌دهد، مدلی تخصصی در کد بازآرایی را بر عهده می‌گیرد و مدلی سبک با قابلیت دسته‌بندی، بازخورد را برچسب‌گذاری می‌کند. اسکریپت خط لوله زنجیره‌سازی و پالایش را نمایش می‌دهد؛ اسکریپت مسیریاب، مسیریابی تطبیقیِ تک‌پرامپتی را مستقل می‌کند.

### نمای کلی فهرست
```python
CATALOG = {
    "phi-4-mini": {"capabilities": ["general", "summarize"], "priority": 2},
    "qwen2.5-coder-0.5b": {"capabilities": ["code", "refactor"], "priority": 1},
    "qwen2.5-0.5b": {"capabilities": ["classification", "fast"], "priority": 3}
}
```

### نمونهٔ پرامپت‌های آزمایشی
```json
[
    "Refactor this Python function for readability",
    "Summarize the importance of small language models",
    "Classify this feedback: The UI is slow but pretty",
    "Generate a refactored version of a slow Python loop and summarize performance gains."
]
```

### گسترش ردگیری (اختیاری)
برای هر گام، خط‌های JSON ردگیری اضافه کنید `models_pipeline.py`:
```python
trace.append({
    "step": step_idx,
    "intent": intent,
    "alias": alias,
    "latency_ms": round((end-start)*1000,2),
    "tokens": getattr(usage,'total_tokens',None)
})
```

### قاعدهٔ ابتکاری تشدید (ایده)
اگر برنامه شامل کلیدواژه‌هایی مانند «optimize»، «security» یا طول گام باشد > ۲۸۰ نویسه → به مدل بزرگ‌تر ارتقا دهید (برای مثال، `gpt-oss-20b`) فقط برای همان گام.

### بهبودهای اختیاری

| حوزه | بهبود | ارزش | راهنما |
|------|-------------|-------|------|
| ذخیره‌سازی در حافظهٔ پنهان | از مدیر و اشیای کلاینت دوباره استفاده کنید | تأخیر کمتر، سربار کمتر | استفاده کنید از `workshop_utils.get_client` |
| سنجه‌های استفاده | توکن‌ها و تأخیر هر گام را ثبت کنید | پروفایل‌گیری و بهینه‌سازی | زمان هر فراخوانیِ مسیریابی‌شده را اندازه‌گیری کنید؛ آن را در فهرست ردگیری ذخیره کنید |
| مسیریابی تطبیقی | اطمینان / آگاه از هزینه | توازن بهتر میان کیفیت و هزینه | امتیازدهی اضافه کنید: اگر پرامپت > N نویسه دارد یا regex با دامنه مطابقت دارد → به مدل بزرگ‌تر ارتقا دهید |
| ثبت قابلیت‌های پویا | فهرست را به‌صورت زنده بارگذاری مجدد کنید | بدون راه‌اندازی مجدد یا استقرار مجدد | بارگذاری `catalog.json` در زمان اجرا؛ مهر زمانی فایل را زیر نظر بگیرید |
| راهبرد جایگزین | استحکام در برابر خرابی‌ها | دسترس‌پذیری بالاتر | مدل اصلی را امتحان کنید → در صورت بروز استثنا، به نام مستعار جایگزین بروید |
| خط لولهٔ جریانی | بازخورد زودهنگام | بهبود تجربهٔ کاربری | هر گام را جریانی کنید و ورودی نهاییِ پالایش را بافر کنید |
| تعبیه‌های قصد برداری | مسیریابی دقیق‌تر | دقت بالاتر در تشخیص قصد | پرامپت را تعبیه کنید، خوشه‌بندی کنید و مرکز خوشه را به قابلیت نگاشت کنید |
| صادر کردن ردگیری | زنجیرهٔ قابل حسابرسی | انطباق/گزارش‌دهی | خطوط JSON را منتشر کنید: گام، قصد، مدل، latency_ms، توکن‌ها |
| شبیه‌سازی هزینه | برآورد پیش از انتقال به ابر | برنامه‌ریزی بودجه | هزینهٔ فرضی اختصاص دهید/برای هر مدل بر اساس توکن و آن را برای هر وظیفه تجمیع کنید |
| حالت قطعی | تکرارپذیری | مقایسهٔ معیارهای پایدار | محیط: `temperature=0`، تعداد گام‌های ثابت |

#### نمونه‌ای از ساختار ردگیری

```python
trace.append({
  "step": idx,
  "intent": intent,
  "alias": alias,
  "latency_ms": round((end-start)*1000,2),
  "tokens": getattr(usage,'total_tokens',None)
})
```

#### طرح کلی تشدید تطبیقی

```python
if len(prompt) > 280 or 'compliance' in prompt.lower():
    # escalate to larger reasoning model if available
    alias = 'gpt-oss-20b'
```

#### بارگذاری مجدد زندهٔ فهرست مدل‌ها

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
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->