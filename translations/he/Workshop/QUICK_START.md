# מדריך התחלה מהירה לסדנה

## דרישות קדם

### 1. התקנת Foundry Local

פעלו לפי מדריך ההתקנה הרשמי:
https://github.com/microsoft/Foundry-Local

```bash
# Start Foundry Local service
foundry server start

# Load a small CPU-capable model
foundry run qwen3-0.6b

# Verify service is running
foundry server status
```

### 2. התקנת תלויות Python

מתוך ספריית Workshop:

```bash
# Create virtual environment (recommended)
python -m venv .venv

# Activate virtual environment
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# Install requirements
pip install -r requirements.txt
```

## הרצת דוגמאות הסדנה

### מפגש 01: צ'אט בסיסי

```bash
cd Workshop/samples
python -m session01.chat_bootstrap "What are the benefits of local AI?"
```

**משתני סביבה:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
```

### מפגש 02: צינור RAG

```bash
cd Workshop/samples
python -m session02.rag_pipeline
```

**משתני סביבה:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set RAG_QUESTION="Why use RAG with local inference?"
set EMBED_MODEL=sentence-transformers/all-MiniLM-L6-v2
```

### מפגש 02: הערכת RAG (Ragas)

```bash
cd Workshop/samples
python -m session02.rag_eval_ragas
```

**הערה**: נדרשת התקנה של תלויות נוספות באמצעות `requirements.txt`

### מפגש 03: השוואת ביצועים

```bash
cd Workshop/samples
python -m session03.benchmark_oss_models
```

**משתני סביבה:**
```bash
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=5
set BENCH_PROMPT="Explain RAG briefly"
set BENCH_STREAM=1
```

**פלט**: JSON עם מדדי השהיה, תפוקה וזמן עד לאסימון הראשון

### מפגש 04: השוואת מודלים

```bash
cd Workshop/samples
python -m session04.model_compare
```

**משתני סביבה:**
```bash
set SLM_ALIAS=qwen3-0.6b
set LLM_ALIAS=qwen2.5-7b
set COMPARE_PROMPT="List 5 benefits of local AI inference"
```

### מפגש 05: תזמור של כמה סוכנים

```bash
cd Workshop/samples
python -m session05.agents_orchestrator
```

**משתני סביבה:**
```bash
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=qwen3-0.6b
set AGENT_QUESTION="Explain why edge AI matters for compliance"
```

### מפגש 06: נתב מודלים

```bash
cd Workshop/samples
python -m session06.models_router
```

**בדיקת לוגיקת הניתוב** עם כמה כוונות (קוד, סיכום, סיווג)

### מפגש 06: צינור עיבוד

```bash
python -m session06.models_pipeline
```

**צינור עיבוד מורכב ורב-שלבי** עם תכנון, ביצוע ועידון

## סקריפטים

### ייצוא דוח השוואת ביצועים

```bash
cd Workshop/scripts
python export_benchmark_markdown.py \
    --models "qwen3-0.6b,qwen2.5-0.5b" \
    --prompt "Explain RAG briefly" \
    --rounds 3 \
    --output benchmark_report.md
```

**פלט**: טבלת Markdown + מדדי JSON

### תבניות CLI לבדיקת תקינות של Markdown

```bash
python lint_markdown_cli.py --verbose
```

**מטרה**: זיהוי תבניות CLI שהוצאו משימוש בתיעוד

## בדיקות

### בדיקות עשן

```bash
cd Workshop
python -m tests.smoke
```

**בדיקת**: הפונקציונליות הבסיסית של דוגמאות מרכזיות

## פתרון בעיות

### השירות אינו פועל

```bash
# Check status
foundry server status

# Start if not running
foundry server start

# Load a model
foundry run phi-4-mini
```

### שגיאות בייבוא מודולים

```bash
# Ensure virtual environment is activated
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# Reinstall dependencies
pip install -r requirements.txt
```

### שגיאות חיבור

```bash
# Check endpoint
foundry server status

# Set explicit endpoint if needed
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>
```

### המודל לא נמצא

```bash
# List available models
foundry model list

# Download and run a model
foundry run phi-4-mini
```

## הפניה למשתני סביבה

### תצורה מרכזית
| משתנה | ברירת מחדל | תיאור |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | משתנה | כינוי המודל שבו יש להשתמש |
| `FOUNDRY_LOCAL_ENDPOINT` | (ריק) | התחברות לשירות קיים התואם ל-OpenAI |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | כתובת URL אופציונלית לקשירת שירות SDK מקומי |
| `SHOW_USAGE` | `0` | הצגת נתונים סטטיסטיים על שימוש באסימונים |
| `RETRY_ON_FAIL` | `1` | הפעלת לוגיקת ניסיונות חוזרים |
| `RETRY_BACKOFF` | `1.0` | השהיה ראשונית לפני ניסיון חוזר (שניות) |

### ייחודי למפגש
| משתנה | ברירת מחדל | תיאור |
|----------|---------|-------------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | מודל הטמעה |
| `RAG_QUESTION` | ראו דוגמה | שאלת בדיקת RAG |
| `BENCH_MODELS` | משתנה | מודלים מופרדים בפסיקים |
| `BENCH_ROUNDS` | `3` | מספר איטרציות של השוואת ביצועים |
| `BENCH_PROMPT` | ראו דוגמה | הנחיה להשוואת ביצועים |
| `BENCH_STREAM` | `0` | מדידת זמן ההשהיה עד לאסימון הראשון |
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | מודל הסוכן הראשי |
| `AGENT_MODEL_EDITOR` | ראשי | מודל סוכן העריכה |
| `SLM_ALIAS` | `qwen3-0.6b` | מודל שפה קטן |
| `LLM_ALIAS` | `qwen2.5-7b` | מודל שפה גדול |
| `COMPARE_PROMPT` | ראו דוגמה | הנחיה להשוואה |

## מודלים מומלצים

### פיתוח ובדיקות
- **qwen3-0.6b** - נקודת התחלה קטנה המתאימה למעבד CPU
- **phi-4-mini** - איזון בין איכות למהירות
- **qwen2.5-0.5b** - מהיר מאוד לסיווג
- **qwen3-1.7b** - אפשרות גדולה יותר של Qwen 3

### תרחישי ייצור
- **phi-4-mini** - לשימוש כללי
- **qwen2.5-coder-0.5b** - יצירת קוד
- **qwen2.5-7b** - תשובות באיכות גבוהה

## תיעוד ה-SDK

- **Foundry Local**: https://github.com/microsoft/Foundry-Local
- **SDK של Python**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python

## קבלת עזרה

1. בדקו את מצב השירות: `foundry server status`
2. הצגת יומנים: בדקו את יומני השירות של Foundry Local
3. בדקו את תיעוד ה-SDK: https://github.com/microsoft/Foundry-Local
4. עיינו בקוד הדוגמה: לכל הדוגמאות יש מחרוזות תיעוד מפורטות

## השלבים הבאים

1. השלימו את כל מפגשי הסדנה לפי הסדר
2. התנסו במודלים שונים
3. שנו את הדוגמאות בהתאם למקרי השימוש שלכם

---

**עודכן לאחרונה**: 2025-01-08  
**גרסת הסדנה**: העדכנית ביותר  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->