# דוגמאות סדנה – כרטיס עיון מהיר

**עודכן לאחרונה**: 8 באוקטובר 2025

---

## 🚀 התחלה מהירה

```bash
# 1. Ensure Foundry Local is running
foundry server status
foundry run qwen3-0.6b

# 2. Install dependencies
pip install -r Workshop/requirements.txt

# 3. Run a sample
cd Workshop/samples
python -m session01.chat_bootstrap "What is edge AI?"
```

---

## 📂 סקירת הדוגמאות

| מפגש | דוגמה | מטרה | זמן |
|---------|--------|---------|------|
| 01 | `chat_bootstrap.py` | צ'אט בסיסי + הזרמה | ~30 שניות |
| 02 | `rag_pipeline.py` | RAG עם הטמעות | ~45 שניות |
| 02 | `rag_eval_ragas.py` | הערכת RAG | ~60 שניות |
| 03 | `benchmark_oss_models.py` | השוואת ביצועים בין מודלים | ~2 דקות |
| 04 | `model_compare.py` | SLM לעומת LLM | ~45 שניות |
| 05 | `agents_orchestrator.py` | מערכת מרובת סוכנים | ~60 שניות |
| 06 | `models_router.py` | ניתוב לפי כוונה | ~45 שניות |
| 06 | `models_pipeline.py` | צינור עבודה רב-שלבי | ~60 שניות |

---

## 🛠️ משתני סביבה

### חיוניים
```bash
# Choose model
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b

# Connect to an existing service (optional)
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1

# Or bind the local SDK service to a custom port
set FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Show token usage
set SHOW_USAGE=1
```

### ייחודיים למפגש
```bash
# Session 02: RAG
set RAG_QUESTION="What is local inference?"
set EMBED_MODEL=sentence-transformers/all-MiniLM-L6-v2

# Session 03: Benchmarking
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=3
set BENCH_STREAM=1

# Session 04: Comparison
set SLM_ALIAS=qwen3-0.6b
set LLM_ALIAS=qwen2.5-7b

# Session 05: Agents
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_QUESTION="Why use edge AI?"

# Session 06: Pipeline
set PIPELINE_TASK="Your task here"
```

---

## ✅ אימות ובדיקות

```bash
# Validate syntax and imports
python scripts/validate_samples.py

# Validate specific session
python scripts/validate_samples.py --session 01

# Run smoke tests
python scripts/test_samples.py --quick

# Verbose testing
python scripts/test_samples.py --verbose
```

---

## 🐛 פתרון בעיות

### שגיאת חיבור
```bash
# Check Foundry Local
foundry server status

# Start if needed
foundry server start
foundry run qwen3-0.6b
```

### שגיאת ייבוא
```bash
# Install missing dependencies
pip install sentence-transformers ragas==0.4.4 datasets

# Or install all
pip install -r Workshop/requirements.txt
```

### המודל לא נמצא
```bash
# List available models
foundry model list

# Download model
foundry model download qwen3-0.6b
```

### ביצועים איטיים
```bash
# Use smaller model
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b

# Reduce benchmark rounds
set BENCH_ROUNDS=1
```

---

## 📖 תבניות נפוצות

### צ'אט בסיסי
```python
from workshop_utils import chat_once

text, usage = chat_once(
    'phi-4-mini',
    messages=[{"role": "user", "content": "Hello"}],
    max_tokens=100,
    temperature=0.7
)
```

### קבלת לקוח
```python
from workshop_utils import get_client

manager, client, model_id = get_client(
    alias='phi-4-mini',
    endpoint=None  # Auto-detect
)
```

### טיפול בשגיאות
```python
try:
    manager, client, model_id = get_client(alias)
except Exception as e:
    print(f"[ERROR] Failed: {e}")
    print("[INFO] Check: foundry server status")
    sys.exit(1)
```

### הזרמה
```python
stream = client.chat.completions.create(
    model=model_id,
    messages=messages,
    stream=True
)

for chunk in stream:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
```

---

## 📊 בחירת מודל

| מודל | גודל | מתאים במיוחד ל | מהירות |
|-------|------|----------|-------|
| `qwen2.5-0.5b` | 0.5B | סיווג מהיר | ⚡⚡⚡ |
| `qwen2.5-coder-0.5b` | 0.5B | יצירת קוד מהירה | ⚡⚡⚡ |
| `qwen3-1.7b` | 1.7B | כתיבה יצירתית | ⚡⚡ |
| `phi-3.5-mini` | 3.5B | קוד, ארגון מחדש | ⚡⚡ |
| `qwen3-0.6b` | 0.6B | שימוש כללי, סיכום | ⚡⚡⚡ |
| `phi-4-mini` | 4B | שימוש כללי, סיכום | ⚡⚡ |
| `qwen2.5-7b` | 7B | הסקה מורכבת | ⚡ |

---

## 🔗 משאבים

- **תיעוד ה-SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **עיון מהיר**: `Workshop/FOUNDRY_SDK_QUICKREF.md`

---

## 💡 טיפים

1. **שמור לקוחות במטמון**: `workshop_utils` שומר אותם במטמון עבורך
2. **השתמש במודלים קטנים יותר**: התחל עם `qwen3-0.6b` לצורכי בדיקה
3. **הפעל סטטיסטיקות שימוש**: הגדר `SHOW_USAGE=1` כדי לעקוב אחר אסימונים
4. **עיבוד באצווה**: עבד כמה הנחיות ברצף
5. **הקטן את max_tokens**: מפחית את זמן ההשהיה לקבלת תגובות מהירות

---

## 🎯 תהליכי עבודה לדוגמה

### בדוק הכול
```bash
python scripts/validate_samples.py
python scripts/test_samples.py --quick
```

### השווה ביצועים בין מודלים
```bash
cd samples
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=3
python -m session03.benchmark_oss_models
```

### צינור עבודה של RAG
```bash
cd samples
set RAG_QUESTION="What is RAG?"
python -m session02.rag_pipeline
```

### מערכת מרובת סוכנים
```bash
cd samples
set AGENT_QUESTION="Why edge AI for healthcare?"
python -m session05.agents_orchestrator
```

---

**עזרה מהירה**: הפעל כל דוגמה באמצעות `--help` מתוך ספריית `samples` או עיין במחרוזת התיעוד:
```bash
python -c "import session01.chat_bootstrap; help(session01.chat_bootstrap)"
```

---

**כל הדוגמאות עודכנו באוקטובר 2025 בהתאם לשיטות העבודה המומלצות של Foundry Local SDK ✨** ✨

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->