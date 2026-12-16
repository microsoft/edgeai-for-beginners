# מפגש 6: Foundry Local – מודלים ככלים

## תקציר

התייחסו למודלים ככלים הניתנים להרכבה בתוך שכבת הפעלה מקומית של בינה מלאכותית. במפגש זה נראה כיצד לשרשר כמה מודלי SLM ייעודיים/וקריאות LLM, לנתב משימות באופן סלקטיבי ולחשוף למפתחים ממשק SDK אחיד. תבנו נתב מודלים קל משקל ומתכנן משימות, תשלבו אותם בסקריפט של יישום ותתוו את נתיב ההרחבה ל-Azure AI Foundry עבור עומסי עבודה בסביבת ייצור.

## יעדי למידה

- **הבינו את הרעיון של** מודלים ככלים אטומיים עם יכולות מוצהרות
- **נתבו** בקשות על סמך הכוונה / וניקוד היוריסטי
- **שרשרו** פלטים לאורך משימות מרובות שלבים (פירוק → פתרון → שיפור)
- **שלבו** ממשק API אחיד ליישומים במורד הזרם
- **הרחיבו** את התכנון לענן (אותו חוזה תואם OpenAI)

## דרישות מוקדמות

- השלמתם את מפגשים 1–5
- כמה מודלים מקומיים שמורים במטמון (לדוגמה, `phi-4-mini`, `qwen2.5-coder-0.5b`, `qwen2.5-0.5b`)

### קטע סביבתי חוצה פלטפורמות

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

מרוחק/גישה לשירות VM מ-macOS:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## מהלך ההדגמה (30 דקות)

### 1. הצהרת יכולות של כלים (5 דקות)

צרו `samples/06-tools/models_catalog.py`:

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

### 2. זיהוי כוונה וניתוב (8 דקות)

צרו `samples/06-tools/router.py`:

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

### 3. שרשור משימות מרובות שלבים (7 דקות)

צרו `samples/06-tools/pipeline.py`:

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

### 4. פרויקט התחלתי: התאימו את `06-models-as-tools` (5 דקות)

שיפורים:
- הוסיפו תמיכה בהזרמת אסימונים (עדכון הדרגתי של ממשק המשתמש)
- הוסיפו ניקוד ביטחון: חפיפה לקסיקלית או מחוון הנחיה
- ייצאו JSON של המעקב (כוונה → מודל → השהיה → שימוש באסימונים)
- הטמיעו שימוש חוזר במטמון עבור תתי־שלבים חוזרים

### 5. נתיב ההרחבה ל-Azure (5 דקות)

| שכבה | מקומי (Foundry) | ענן (Azure AI Foundry) | אסטרטגיית מעבר |
|-------|-----------------|--------------------------|---------------------|
| ניתוב | Python היוריסטי | מיקרו־שירות עמיד | ארזו בקונטיינר ופרסו API |
| מודלים | מודלי SLM שמורים במטמון | פריסות מנוהלות | מפו שמות מקומיים למזהי פריסה |
| יכולת תצפית | נתוני CLI/ידני | רישום ומדדים מרכזיים | הוסיפו אירועי מעקב מובְנים |
| אבטחה | מארח מקומי בלבד | אימות Azure / רשת | הוסיפו כספת מפתחות לסודות |
| עלות | משאבי המכשיר | חיוב לפי צריכה | הוסיפו אמצעי הגבלה לתקציב |

## רשימת בדיקה לאימות

```powershell
foundry run phi-4-mini
foundry run qwen2.5-coder-0.5b
python samples/06-tools/router.py
python samples/06-tools/pipeline.py
```

צפו לבחירת מודל על סמך הכוונה ולפלט סופי משופר.

## פתרון בעיות

| בעיה | סיבה | תיקון |
|---------|-------|-----|
| כל המשימות מנותבות לאותו מודל | כללים חלשים | העשירו את INTENT_RULES קבוצת ביטויי regex |
| הצינור נכשל באמצע שלב | לא נטען מודל נדרש | הריצו `foundry run <model>` |
| קוהרנטיות נמוכה של הפלט | אין שלב שיפור | הוסיפו סיכום/ושלב אימות |

## מקורות

- SDK של Foundry Local: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- מסמכי Azure AI Foundry: https://learn.microsoft.com/azure/ai-foundry
- דפוסי איכות להנחיות: ראו מפגש 2

---

**משך המפגש**: 30 דקות  
**רמת קושי**: מומחה

## תרחיש לדוגמה ומיפוי לסדנה

| סקריפטים של הסדנה / מחברות | תרחיש | מטרה | מערך נתונים / מקור הקטלוג |
|------------------------------|----------|-----------|---------------------------|
| `samples/session06/models_router.py` / `notebooks/session06_models_router.ipynb` | עוזר למפתחים המטפל בהנחיות בעלות כוונות מעורבות (ארגון מחדש, סיכום, סיווג) | ניתוב היוריסטי מכוונה לכינוי מודל, כולל שימוש באסימונים | משולב `CATALOG` + regex `RULES` |
| `samples/session06/models_pipeline.py` / `notebooks/session06_models_pipeline.ipynb` | תכנון מרובה שלבים ושיפור עבור משימת סיוע מורכבת בכתיבת קוד | פירוק → ביצוע ייעודי → שלב שיפור באמצעות סיכום | זהה `CATALOG`; השלבים נגזרים מפלט התוכנית |

### תיאור התרחיש
כלי לשיפור הפרודוקטיביות ההנדסית מקבל משימות מגוונות: ארגון מחדש של קוד, סיכום הערות ארכיטקטורה וסיווג משוב. כדי לצמצם את ההשהיה ואת השימוש במשאבים, מודל כללי קטן מתכנן ומסכם, מודל המתמחה בקוד מטפל בארגון מחדש, ומודל קל משקל בעל יכולות סיווג מתייג את המשוב. סקריפט הצינור מדגים שרשור ושיפור; סקריפט הנתב מפריד את הניתוב ההסתגלותי של הנחיות בודדות.

### תמונת מצב של הקטלוג
```python
CATALOG = {
    "phi-4-mini": {"capabilities": ["general", "summarize"], "priority": 2},
    "qwen2.5-coder-0.5b": {"capabilities": ["code", "refactor"], "priority": 1},
    "qwen2.5-0.5b": {"capabilities": ["classification", "fast"], "priority": 3}
}
```

### הנחיות בדיקה לדוגמה
```json
[
    "Refactor this Python function for readability",
    "Summarize the importance of small language models",
    "Classify this feedback: The UI is slow but pretty",
    "Generate a refactored version of a slow Python loop and summarize performance gains."
]
```

### הרחבת המעקב (אופציונלי)
הוסיפו שורות JSON למעקב לכל שלב עבור `models_pipeline.py`:
```python
trace.append({
    "step": step_idx,
    "intent": intent,
    "alias": alias,
    "latency_ms": round((end-start)*1000,2),
    "tokens": getattr(usage,'total_tokens',None)
})
```

### היוריסטיקת הסלמה (רעיון)
אם התוכנית מכילה מילות מפתח כמו "optimize", "security", או אורך שלב > 280 תווים → העבירו למודל גדול יותר (לדוגמה, `gpt-oss-20b`) עבור השלב הזה בלבד.

### שיפורים אופציונליים

| תחום | שיפור | ערך | רמז |
|------|-------------|-------|------|
| שמירה במטמון | שימוש חוזר במנהל ובאובייקטים של לקוח | השהיה נמוכה יותר, פחות תקורה | השתמשו ב- `workshop_utils.get_client` |
| מדדי שימוש | לכידת אסימונים והשהיה לכל שלב | אפיון ביצועים ואופטימיזציה | מדדו את הזמן של כל קריאה מנותבת; שמרו ברשימת המעקב |
| ניתוב הסתגלותי | ביטחון / מודע לעלות | איזון איכות–עלות טוב יותר | הוסיפו ניקוד: אם ההנחיה > באורך N תווים או תואמת לתחום באמצעות regex → העבירו למודל גדול יותר |
| רישום יכולות דינמי | טעינה חמה מחדש של הקטלוג | ללא הפעלה מחדש או פריסה מחדש | טענו `catalog.json` בזמן ריצה; עקבו אחר חותמת הזמן של הקובץ |
| אסטרטגיית חלופה | עמידות בפני כשלים | זמינות גבוהה יותר | נסו את הראשי → במקרה של חריגה, עברו לכינוי חלופי |
| צינור הזרמה | משוב מוקדם | שיפור חוויית המשתמש | הזרימו כל שלב ואגרו את הקלט לשלב השיפור הסופי |
| הטמעות וקטוריות של כוונה | ניתוב מדויק יותר | דיוק גבוה יותר בזיהוי הכוונה | הטמיעו את ההנחיה, קבצו ומפו את המרכז → ליכולת |
| ייצוא מעקב | שרשרת הניתנת לביקורת | ציות/דיווח | הפיקו שורות JSON: שלב, כוונה, מודל, latency_ms, אסימונים |
| הדמיית עלויות | הערכה לפני מעבר לענן | תכנון תקציב | הקצו עלות משוערת/לאסימון עבור כל מודל וחשבו את הסכום לכל משימה |
| מצב דטרמיניסטי | יכולת שחזור של הרצות | השוואת ביצועים יציבה | סביבה: `temperature=0`, מספר שלבים קבוע |

#### דוגמה למבנה מעקב

```python
trace.append({
  "step": idx,
  "intent": intent,
  "alias": alias,
  "latency_ms": round((end-start)*1000,2),
  "tokens": getattr(usage,'total_tokens',None)
})
```

#### תרשים הסלמה הסתגלותית

```python
if len(prompt) > 280 or 'compliance' in prompt.lower():
    # escalate to larger reasoning model if available
    alias = 'gpt-oss-20b'
```

#### טעינה חמה מחדש של קטלוג המודלים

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
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->