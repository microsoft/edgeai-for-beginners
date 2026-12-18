# الجلسة 6: Foundry Local – النماذج بوصفها أدوات

## الملخص

تعامل مع النماذج بوصفها أدوات قابلة للتركيب ضمن طبقة تشغيل ذكاء اصطناعي محلية. توضح هذه الجلسة كيفية تسلسل عدة نماذج SLM متخصصة/ومكالمات نماذج LLM، وتوجيه المهام انتقائيًا، وإتاحة واجهة SDK موحدة للتطبيقات. ستبني موجّهًا خفيفًا للنماذج ومخططًا للمهام، وتدمجهما في برنامج نصي لتطبيق، وتوضح مسار التوسع إلى Azure AI Foundry لأحمال العمل الإنتاجية.

## أهداف التعلّم

- **تصوّر** النماذج كأدوات أساسية ذات إمكانات معلنة
- **وجّه** الطلبات بناءً على النية / وتقييم استدلالي
- **سلسِل** المخرجات عبر المهام متعددة الخطوات (حلّل ← عالج ← نقّح)
- **ادمج** واجهة برمجية موحدة للعميل للتطبيقات اللاحقة
- **وسّع** التصميم إلى السحابة (مع الحفاظ على عقد متوافق مع OpenAI نفسه)

## المتطلبات الأساسية

- إكمال الجلسات 1–5
- تخزين عدة نماذج محلية مؤقتًا (مثلًا، `phi-4-mini`, `qwen2.5-coder-0.5b`, `qwen2.5-0.5b`)

### مقتطف بيئة متعدد المنصات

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

بعيد/الوصول إلى خدمة VM من macOS:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## تدفق العرض التوضيحي (30 دقيقة)

### 1. تعريف إمكانات الأدوات (5 دقائق)

أنشئ `samples/06-tools/models_catalog.py`:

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

### 2. اكتشاف النية والتوجيه (8 دقائق)

أنشئ `samples/06-tools/router.py`:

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

### 3. تسلسل المهام متعددة الخطوات (7 دقائق)

أنشئ `samples/06-tools/pipeline.py`:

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

### 4. مشروع تمهيدي: تكييف `06-models-as-tools` (5 دقائق)

تحسينات:
- أضف دعمًا لتدفق الرموز المميزة (لتحديث واجهة المستخدم تدريجيًا)
- أضف تقييمًا للثقة: تداخل معجمي أو معيار تقييم للموجّه
- صدّر JSON للتتبّع (النية ← النموذج ← زمن الاستجابة ← استخدام الرموز المميزة)
- نفّذ إعادة استخدام ذاكرة التخزين المؤقت للخطوات الفرعية المتكررة

### 5. مسار التوسع إلى Azure (5 دقائق)

| الطبقة | محلي (Foundry) | السحابة (Azure AI Foundry) | استراتيجية الانتقال |
|-------|-----------------|--------------------------|---------------------|
| التوجيه | استدلالي باستخدام Python | خدمة مصغّرة دائمة | حوّل إلى حاوية وانشر واجهة API |
| النماذج | نماذج SLM مخزّنة مؤقتًا | عمليات نشر مُدارة | اربط الأسماء المحلية بمعرّفات عمليات النشر |
| قابلية الرصد | إحصاءات CLI/يدوي | تسجيل ومقاييس مركزية | أضف أحداث تتبّع منظّمة |
| الأمان | المضيف المحلي فقط | مصادقة Azure / الشبكات | أضف مخزن مفاتيح للأسرار |
| التكلفة | موارد الجهاز | الفوترة حسب الاستهلاك | أضف ضوابط للميزانية |

## قائمة التحقق من التحقق

```powershell
foundry run phi-4-mini
foundry run qwen2.5-coder-0.5b
python samples/06-tools/router.py
python samples/06-tools/pipeline.py
```

توقّع اختيار النماذج استنادًا إلى النية والحصول على مخرجات نهائية منقّحة.

## استكشاف الأخطاء وإصلاحها

| المشكلة | السبب | الحل |
|---------|-------|-----|
| تُوجَّه جميع المهام إلى النموذج نفسه | قواعد ضعيفة | وسّع INTENT_RULES مجموعة regex |
| يتعطل مسار المعالجة في منتصف الخطوة | النموذج غير محمّل | شغّل `foundry run <model>` |
| تماسك المخرجات منخفض | لا توجد مرحلة تنقيح | أضف التلخيص/مرحلة تحقق |

## المراجع

- SDK الخاص بـ Foundry Local: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- وثائق Azure AI Foundry: https://learn.microsoft.com/azure/ai-foundry
- أنماط جودة الموجّهات: راجع الجلسة 2

---

**مدة الجلسة**: 30 دقيقة  
**مستوى الصعوبة**: خبير

## سيناريو نموذجي ومواءمة ورشة العمل

| نصوص ورشة العمل / دفاتر الملاحظات | السيناريو | الهدف | مجموعة البيانات / مصدر الفهرس |
|------------------------------|----------|-----------|---------------------------|
| `samples/session06/models_router.py` / `notebooks/session06_models_router.ipynb` | مساعد مطوّر يتعامل مع موجّهات ذات نيات مختلفة (إعادة هيكلة، تلخيص، تصنيف) | توجيه استدلالي للنية ← اسم مستعار للنموذج مع استخدام الرموز المميزة | مضمّن `CATALOG` + regex `RULES` |
| `samples/session06/models_pipeline.py` / `notebooks/session06_models_pipeline.ipynb` | التخطيط متعدد الخطوات والتنقيح لمهمة معقدة للمساعدة في البرمجة | تحليل ← تنفيذ متخصص ← خطوة تنقيح بالتلخيص | نفسه `CATALOG`؛ تُستمد الخطوات من مخرجات الخطة |

### سرد السيناريو
تتلقى أداة لزيادة إنتاجية الهندسة مهام متنوعة: إعادة هيكلة التعليمات البرمجية، وتلخيص الملاحظات المعمارية، وتصنيف الملاحظات. ولتقليل زمن الاستجابة واستهلاك الموارد، يخطط نموذج عام صغير ويلخّص، ويتولى نموذج متخصص في البرمجة إعادة الهيكلة، ويصنّف نموذج خفيف قادر على التصنيف الملاحظات. يوضح البرنامج النصي لمسار المعالجة التسلسل والتنقيح؛ ويعزل البرنامج النصي للموجّه التوجيه التكيفي للموجّه الواحد.

### لقطة للفهرس
```python
CATALOG = {
    "phi-4-mini": {"capabilities": ["general", "summarize"], "priority": 2},
    "qwen2.5-coder-0.5b": {"capabilities": ["code", "refactor"], "priority": 1},
    "qwen2.5-0.5b": {"capabilities": ["classification", "fast"], "priority": 3}
}
```

### موجّهات اختبار نموذجية
```json
[
    "Refactor this Python function for readability",
    "Summarize the importance of small language models",
    "Classify this feedback: The UI is slow but pretty",
    "Generate a refactored version of a slow Python loop and summarize performance gains."
]
```

### امتداد التتبّع (اختياري)
أضف أسطر JSON للتتبّع لكل خطوة من أجل `models_pipeline.py`:
```python
trace.append({
    "step": step_idx,
    "intent": intent,
    "alias": alias,
    "latency_ms": round((end-start)*1000,2),
    "tokens": getattr(usage,'total_tokens',None)
})
```

### استدلال التصعيد (فكرة)
إذا احتوت الخطة على كلمات مفتاحية مثل «optimize» أو «security»، أو تجاوز طول الخطوة > 280 حرفًا ← صعّد إلى نموذج أكبر (مثلًا، `gpt-oss-20b`) لهذه الخطوة فقط.

### تحسينات اختيارية

| المجال | التحسين | القيمة | تلميح |
|------|-------------|-------|------|
| التخزين المؤقت | أعِد استخدام كائنات المدير والعميل | زمن استجابة أقل وأعباء إضافية أقل | استخدم `workshop_utils.get_client` |
| مقاييس الاستخدام | التقط عدد الرموز المميزة وزمن الاستجابة لكل خطوة | التوصيف والتحسين | قِس زمن كل استدعاء موجّه؛ وخزّنه في قائمة التتبّع |
| التوجيه التكيفي | الثقة / مراعاة التكلفة | موازنة أفضل بين الجودة والتكلفة | أضف تقييمًا: إذا احتوى الموجّه على > عدد N من الأحرف أو طابق regex المجال ← صعّد إلى نموذج أكبر |
| سجل الإمكانات الديناميكي | أعِد تحميل الفهرس دون إيقاف الخدمة | دون إعادة تشغيل أو إعادة نشر | حمّل `catalog.json` وقت التشغيل؛ وراقب الطابع الزمني للملف |
| استراتيجية الرجوع الاحتياطي | الصلابة في مواجهة الأعطال | توفّر أعلى | جرّب الأساسي ← وعند حدوث استثناء، استخدم اسمًا مستعارًا احتياطيًا |
| مسار معالجة متدفق | تغذية راجعة مبكرة | تحسين تجربة المستخدم | مرّر كل خطوة وخزّن مؤقتًا مدخل التنقيح النهائي |
| تضمينات نية المتجهات | توجيه أدق | دقة أعلى في تحديد النية | ضمّن الموجّه، واجمعه في عناقيد واربط مركز العنقود ← بالإمكانات |
| تصدير التتبّع | سلسلة قابلة للتدقيق | الامتثال/إعداد التقارير | أصدر أسطر JSON: الخطوة، والنية، والنموذج، و latency_ms، والرموز المميزة |
| محاكاة التكلفة | تقدير ما قبل الانتقال إلى السحابة | تخطيط الميزانية | حدّد تكلفة افتراضية لكل/رمز مميز حسب النموذج، واجمعها لكل مهمة |
| الوضع الحتمي | قابلية إعادة الإنتاج | قياس أداء مستقر | البيئة: `temperature=0`، وعدد خطوات ثابت |

#### مثال على بنية التتبّع

```python
trace.append({
  "step": idx,
  "intent": intent,
  "alias": alias,
  "latency_ms": round((end-start)*1000,2),
  "tokens": getattr(usage,'total_tokens',None)
})
```

#### مخطط التصعيد التكيفي

```python
if len(prompt) > 280 or 'compliance' in prompt.lower():
    # escalate to larger reasoning model if available
    alias = 'gpt-oss-20b'
```

#### إعادة تحميل فهرس النماذج دون إيقاف الخدمة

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
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->