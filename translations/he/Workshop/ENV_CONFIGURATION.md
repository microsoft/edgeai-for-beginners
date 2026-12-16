# מדריך להגדרת הסביבה

## סקירה כללית

דוגמאות Workshop משתמשות במשתני סביבה לצורך הגדרה, המרוכזים בקובץ `.env` שנמצא בשורש המאגר. כך אפשר להתאים בקלות את ההגדרות בלי לשנות את הקוד.

## התחלה מהירה

### 1. אימות התנאים המוקדמים

```bash
# Check Foundry Local is installed
foundry --version

# Check service is running
foundry server status

# Load a model
foundry run qwen3-0.6b
```

### 2. הגדרת הסביבה

קובץ `.env` כבר מוגדר עם ערכי ברירת מחדל סבירים. רוב המשתמשים לא יצטרכו לשנות דבר.

**אופציונלי**: בדקו והתאימו אישית את ההגדרות:
```bash
# Edit .env file
notepad .env  # Windows
nano .env     # macOS/Linux
```

### 3. החלת ההגדרות

**עבור סקריפטים של Python:**
```bash
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
# Environment variables automatically loaded
```

**עבור מחברות:**
```python
# Restart kernel after .env changes
# Variables are loaded when cells execute
```

## מדריך למשתני סביבה

### הגדרות ליבה

| משתנה | ברירת מחדל | תיאור |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | `qwen3-0.6b` | מודל ברירת המחדל לדוגמאות |
| `FOUNDRY_LOCAL_ENDPOINT` | (ריק) | התחברות לשירות קיים התואם ל-OpenAI |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | כתובת URL אופציונלית לקשירה של שירות האינטרנט המקומי של SDK |
| `PYTHONPATH` | נתיבי Workshop | נתיב חיפוש מודולים של Python |

**מתי להגדיר FOUNDRY_LOCAL_ENDPOINT:**
- מופע מרוחק של Foundry Local
- השתמשו ב-HTTPS עבור מארחים שאינם כתובת loopback; ‏HTTP מתקבל רק עבור localhost או כתובת IP של loopback.

**דוגמה:**
```bash
# Local custom bind port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Remote instance
FOUNDRY_LOCAL_ENDPOINT=https://192.168.1.50:<port>/v1
```

### משתנים ייחודיים למפגש

#### מפגש 02: צינור RAG
| משתנה | ברירת מחדל | מטרה |
|----------|---------|---------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | מודל הטמעה |
| `RAG_QUESTION` | מוגדר מראש | שאלת בדיקה |

#### מפגש 03: השוואת ביצועים
| משתנה | ברירת מחדל | מטרה |
|----------|---------|---------|
| `BENCH_MODELS` | `qwen3-0.6b,qwen2.5-0.5b` | מודלים להשוואת ביצועים |
| `BENCH_ROUNDS` | `3` | מספר איטרציות לכל מודל |
| `BENCH_PROMPT` | מוגדר מראש | הנחיית בדיקה |
| `BENCH_STREAM` | `0` | מדידת זמן האחזור עד לאסימון הראשון |

#### מפגש 04: השוואת מודלים
| משתנה | ברירת מחדל | מטרה |
|----------|---------|---------|
| `SLM_ALIAS` | `qwen3-0.6b` | מודל שפה קטן |
| `LLM_ALIAS` | `qwen2.5-7b` | מודל שפה גדול |
| `COMPARE_PROMPT` | מוגדר מראש | הנחיית השוואה |
| `COMPARE_RETRIES` | `2` | ניסיונות חוזרים |

#### מפגש 05: תזמור של ריבוי סוכנים
| משתנה | ברירת מחדל | מטרה |
|----------|---------|---------|
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | מודל סוכן המחקר |
| `AGENT_MODEL_EDITOR` | `qwen3-0.6b` | מודל סוכן העריכה |
| `AGENT_QUESTION` | מוגדר מראש | שאלת בדיקה |

### הגדרות אמינות

| משתנה | ברירת מחדל | מטרה |
|----------|---------|---------|
| `SHOW_USAGE` | `1` | הדפסת השימוש באסימונים |
| `RETRY_ON_FAIL` | `1` | הפעלת לוגיקת ניסיונות חוזרים |
| `RETRY_BACKOFF` | `1.0` | השהיה בין ניסיונות חוזרים (שניות) |

## הגדרות נפוצות

### הגדרת פיתוח (איטרציה מהירה)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen3-0.6b
BENCH_MODELS=qwen3-0.6b
SHOW_USAGE=1
```

### הגדרת ייצור (דגש על איכות)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen2.5-7b
AGENT_MODEL_PRIMARY=phi-4-mini
AGENT_MODEL_EDITOR=qwen2.5-7b
SHOW_USAGE=0
```

### הגדרה להשוואת ביצועים
```bash
BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b,qwen2.5-7b
BENCH_ROUNDS=5
BENCH_STREAM=1
```

### התמחות של ריבוי סוכנים
```bash
AGENT_MODEL_PRIMARY=qwen3-0.6b        # Small default model
AGENT_MODEL_EDITOR=qwen2.5-7b         # Quality for editing
```

### פיתוח מרוחק
```bash
FOUNDRY_LOCAL_ENDPOINT=https://dev-server.local:<port>/v1
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
```

## מודלים מומלצים

### לפי תרחיש שימוש

**מטרה כללית:**
- `phi-4-mini` - איזון בין איכות למהירות

**תגובות מהירות:**
- `qwen2.5-0.5b` - מהיר מאוד, מתאים לסיווג
- `phi-4-mini` - מהיר ובעל איכות טובה

**איכות גבוהה:**
- `qwen2.5-7b` - האיכות הטובה ביותר, אך דורש יותר משאבים
- `phi-4-mini` - איכות טובה וצריכת משאבים נמוכה יותר

**יצירת קוד:**
- `qwen2.5-coder-0.5b` - מותאם במיוחד לקוד
- `phi-4-mini` - קידוד למטרות כלליות

### לפי זמינות משאבים

**משאבים מועטים (< 8GB RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-0.5b
SLM_ALIAS=qwen2.5-0.5b
LLM_ALIAS=phi-4-mini
```

**משאבים בינוניים (8-16GB RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=phi-4-mini
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-7b
```

**משאבים רבים (16GB+ RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-7b
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-14b
```

## הגדרות מתקדמות

### נקודות קצה מותאמות אישית

```bash
# Connect to an existing service
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>

# Remote staging service
FOUNDRY_LOCAL_ENDPOINT=https://staging.internal:<port>/v1

# Remote production service
FOUNDRY_LOCAL_ENDPOINT=https://prod.internal:<port>/v1

# To change the local SDK service's listening address instead:
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>
```

### טמפרטורה ודגימה (דריסה בקוד)

```python
# In your scripts/notebooks
os.environ['TEMPERATURE'] = '0.7'
os.environ['TOP_P'] = '0.9'
```

### הגדרה היברידית של Azure OpenAI

```bash
# Use local for development
FOUNDRY_LOCAL_ALIAS=phi-4-mini

# Configure Azure for production fallback
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
AZURE_OPENAI_API_KEY=your-key-here
```

הדוגמאות בענן Azure משתמשות ב-API הזמין לכלל המשתמשים Foundry Models v1 בכתובת
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; אין צורך בהגדרה מתוארכת של `api-version` .
ראו את [מחזור החיים של API v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

## פתרון בעיות

### משתני הסביבה לא נטענו

**תסמינים:**
- הסקריפטים משתמשים במודלים שגויים
- שגיאות חיבור
- המשתנים אינם מזוהים

**פתרונות:**
```bash
# 1. Verify .env exists in repository root
ls -la .env  # macOS/Linux
dir .env     # Windows

# 2. Check file is not .env.txt (Windows)
# Ensure no hidden extension

# 3. For notebooks: Restart kernel
# Kernel > Restart

# 4. For scripts: Check working directory
pwd  # Should be in Workshop or repository root
```

### בעיות בחיבור לשירות

**תסמינים:**
- שגיאות "Connection refused"
- "השירות אינו זמין"
- שגיאות זמן קצוב

**פתרונות:**
```bash
# 1. Check service status
foundry server status

# 2. Start if not running
foundry server start

# 3. Verify endpoint
# Check port in status output
foundry server status | grep "Port"

# 4. Update .env if needed
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>
```

### המודל לא נמצא

**תסמינים:**
- שגיאות "Model not found"
- "הכינוי אינו מזוהה"

**פתרונות:**
```bash
# 1. List available models
foundry model list

# 2. Load required model
foundry run phi-4-mini

# 3. Update .env with available model
FOUNDRY_LOCAL_ALIAS=<available-model>
```

### שגיאות ייבוא

**תסמינים:**
- שגיאות "Module not found"

**פתרונות:**

```bash
# 1. Activate virtual environment
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# 2. Install dependencies
pip install -r requirements.txt
```

## בדיקת ההגדרות

### אימות טעינת הסביבה

```python
# test_env.py
import os
from dotenv import load_dotenv

load_dotenv()

print("Core Configuration:")
print(f"  FOUNDRY_LOCAL_ALIAS: {os.getenv('FOUNDRY_LOCAL_ALIAS')}")
print(f"  FOUNDRY_LOCAL_ENDPOINT: {os.getenv('FOUNDRY_LOCAL_ENDPOINT') or 'auto'}")

print("\nSession 04:")
print(f"  SLM_ALIAS: {os.getenv('SLM_ALIAS')}")
print(f"  LLM_ALIAS: {os.getenv('LLM_ALIAS')}")

print("\nSession 05:")
print(f"  AGENT_MODEL_PRIMARY: {os.getenv('AGENT_MODEL_PRIMARY')}")
print(f"  AGENT_MODEL_EDITOR: {os.getenv('AGENT_MODEL_EDITOR')}")
```

### בדיקת החיבור ל-Foundry Local

```python
# test_connection.py
import os
from foundry_local_sdk import Configuration, FoundryLocalManager

alias = os.getenv('FOUNDRY_LOCAL_ALIAS', 'qwen3-0.6b')
endpoint = os.getenv('FOUNDRY_LOCAL_BIND_URL', 'http://127.0.0.1:0').rstrip('/')
if endpoint.endswith('/v1'):
    endpoint = endpoint[:-3]

try:
    config = Configuration(
        app_name="edgeai-for-beginners-workshop",
        web=Configuration.WebService(urls=endpoint),
    )
    FoundryLocalManager.initialize(config)
    manager = FoundryLocalManager.instance
    model = manager.catalog.get_model(alias)
    if model is None:
        raise ValueError(f"Model {alias!r} was not found in the catalog")
    model.download()
    model.load()
    manager.start_web_service()
    print(f"✓ Connected to {manager.urls[0]}/v1")
    print(f"✓ Model: {model.id}")
except Exception as e:
    print(f"✗ Connection failed: {e}")
```

## שיטות עבודה מומלצות לאבטחה

### 1. לעולם אל תבצעו Commit של סודות

```bash
# .gitignore should include:
.env
.env.local
*.key
```

### 2. השתמשו בקובצי .env נפרדים

```bash
.env              # Default configuration
.env.local        # Local overrides (gitignored)
.env.production   # Production config (secure storage)
```

### 3. החליפו מפתחות API באופן מחזורי

```bash
# For Azure OpenAI or other cloud services
# Regularly rotate keys and update .env
```

### 4. השתמשו בהגדרות ייחודיות לסביבה

```bash
# Connect to an existing development service
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1

# Or bind the local SDK web service to a custom port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Production (use secrets management)
FOUNDRY_LOCAL_ENDPOINT=${PROD_FOUNDRY_ENDPOINT}
```

## תיעוד SDK

- **המאגר הראשי**: https://github.com/microsoft/Foundry-Local
- **ערכת הפיתוח של Python**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **תיעוד API**: בדקו במאגר SDK מהי הגרסה העדכנית

## משאבים נוספים

- `QUICK_START.md` - מדריך תחילת העבודה
- `Workshop/samples/*/README.md` - מדריכים ייחודיים לדוגמאות

---

**עודכן לאחרונה**: 2025-01-08  
**גרסה**: 2.0  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->