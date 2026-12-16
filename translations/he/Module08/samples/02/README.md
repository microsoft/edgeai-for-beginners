# דוגמה 02: שילוב עם OpenAI SDK

מדגים שילוב מתקדם עם OpenAI Python SDK, עם תמיכה הן ב-Microsoft Foundry Local והן ב-Azure OpenAI, כולל תגובות בזרימה וטיפול הולם בשגיאות.

## סקירה כללית

הדוגמה מציגה:
- מעבר חלק בין Foundry Local ל-Azure OpenAI
- השלמות צ'אט בזרימה לשיפור חוויית המשתמש
- שימוש נכון ב-SDK של FoundryLocalManager
- טיפול robust בשגיאות ומנגנוני fallback
- תבניות קוד מוכנות לשימוש בסביבת ייצור

מסלול הענן של Azure משתמש ב-Microsoft Foundry Models v1 API, הזמין באופן כללי. הגדירו את
נקודת הקצה של המשאב ללא נתיב; הדוגמה מוסיפה `/openai/v1/` ואינה דורשת
הגדרה של `api-version` הגדרה.

## דרישות מוקדמות

- **Foundry Local**: מותקן (ה-SDK טוען את המודל שנבחר ויכול להפעיל את שירות ה-HTTP האופציונלי)
- **Python**: גרסאות 3.11–3.13 עם דרישות Module08 המשותפות ו-OpenAI SDK
- **Azure OpenAI**: נקודת קצה ומפתח API תקפים (להסקה בענן)

## התקנה

1. **הגדירו סביבת Python:**
   ```cmd
   cd Module08
   py -m venv .venv
   .venv\Scripts\activate
   ```

2. **התקינו את התלויות:**
   ```cmd
   pip install -r requirements.txt
   ```

3. **בחרו מודל מקומי (אופציונלי):** הגדירו `MODEL` לכינוי בקטלוג; ברירת המחדל היא `qwen3-0.6b`.

דוגמת הזרימה מציגה אזהרה כשהמודל אינו מחזיר טקסט גלוי או מגיע למגבלת
הפלט. תגובת HTTP מוצלחת לא תמיד פירושה שהתשובה הושלמה.
עם מודל Qwen3 של Foundry Local המוגדר כברירת מחדל, מדריך ההתחלה המהירה מוסיף את האפשרות המתועדת
`/no_think` ומשתמש בלפחות 512 אסימוני פלט כדי שיהיה די מקום
לטקסט גלוי בהדגמה הקצרה. ספקים אחרים וכינויי מודלים שומרים על ההגדרות הקיימות שלהם.

## תרחישי שימוש

### Foundry Local (ברירת מחדל)

**אפשרות 1: שימוש ב-FoundryLocalManager (מומלץ)**
```cmd
# Automatic service discovery and model management
set MODEL=qwen3-0.6b
python samples\02\sdk_quickstart.py
```

### Azure OpenAI

```cmd
# Azure OpenAI configuration
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\02\sdk_quickstart.py
```

## ארכיטקטורת הקוד

### תבנית מפעל הלקוחות

בדוגמה נעשה שימוש בתבנית מפעל כדי ליצור לקוחות מתאימים:

```python
def create_foundry_client():
    """Load a local model and create its OpenAI-compatible client."""
    alias = os.environ.get("MODEL", "qwen3-0.6b")
    FoundryLocalManager.initialize(Configuration(app_name="edgeai-sample-02"))
    manager = FoundryLocalManager.instance
    model = manager.catalog.get_model(alias)
    model.download()
    model.load()
    manager.start_web_service()
    client = OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="none")
    return client, model.id, manager, model

# After local use: client.close(); manager.stop_web_service(); model.unload(); manager.close()

def create_azure_client():
    """Create Azure OpenAI client."""
    client = OpenAI(
        base_url=f"{endpoint.rstrip('/')}/openai/v1/",
        api_key=api_key
    )
    return client, model
```

### תגובות בזרימה

הדוגמה מציגה שימוש בזרימה ליצירת תגובות בזמן אמת:

```python
stream = client.chat.completions.create(
    model=model,
    messages=[{"role": "user", "content": prompt}],
    stream=True
)

for chunk in stream:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
```

## משתני סביבה

### הגדרות Foundry Local

| משתנה | תיאור | ברירת מחדל | נדרש |
|----------|-------------|---------|----------|
| `MODEL` | כינוי Foundry Local או שם פריסה של Azure | `qwen3-0.6b` | לא |

### הגדרות Azure OpenAI

| משתנה | תיאור | ברירת מחדל | נדרש |
|----------|-------------|---------|----------|
| `AZURE_OPENAI_ENDPOINT` | נקודת הקצה של משאב Azure OpenAI | - | כן |
| `AZURE_OPENAI_API_KEY` | מפתח API של Azure OpenAI | - | כן |
| `MODEL` | שם פריסה של Azure | `your-deployment-name` | כן |

## תכונות מתקדמות

### גילוי שירות אוטומטי

הדוגמה מזהה אוטומטית את השירות המתאים על סמך משתני הסביבה:

1. **מצב Azure**: אם `AZURE_OPENAI_ENDPOINT` ו- `AZURE_OPENAI_API_KEY` מוגדרים
2. **Foundry Local**: משמש כברירת מחדל כאשר לא הוגדרו פרטי הכניסה של Azure

### טיפול בשגיאות

- הודעות שגיאה ברורות לצורך פתרון בעיות
- הודעות שגיאה ברורות לצורך פתרון בעיות
- טיפול הולם בחריגות עקב בעיות רשת
- אימות משתני הסביבה הנדרשים

## שיקולי ביצועים

### ההבדלים בין מקומי לענן

**יתרונות Foundry Local:**
- ✅ ללא עלויות API
- ✅ פרטיות נתונים (שום נתון אינו יוצא מהמכשיר)
- ✅ השהיה נמוכה במודלים הנתמכים
- ✅ פועל ללא חיבור לאינטרנט

**יתרונות Azure OpenAI:**
- ✅ גישה למודלים הגדולים העדכניים ביותר
- ✅ תפוקה גבוהה יותר
- ✅ אין צורך במשאבי מחשוב מקומיים
- ✅ הסכם רמת שירות (SLA) ברמה ארגונית

## פתרון בעיות

### בעיות נפוצות

1. **שגיאת ייבוא של SDK:**
   ```cmd
   pip install foundry-local-sdk
   ```

2. **שגיאות אימות של Azure:**
   ```cmd
   # Verify your endpoint format
   echo %AZURE_OPENAI_ENDPOINT%
   # Should be: https://your-resource.openai.azure.com
   ```

3. **המודל אינו זמין:**
   ```cmd
   # For Azure OpenAI
   # Check your deployment name in Azure Portal
   ```

### בדיקות תקינות

```cmd
# Foundry Local starts its optional HTTP service through the Python SDK.

# Azure OpenAI
curl -H "api-key: %AZURE_OPENAI_API_KEY%" "%AZURE_OPENAI_ENDPOINT%/openai/v1/models"
```

## השלבים הבאים

- **דוגמה 03**: גילוי מודלים וביצוע השוואת ביצועים
- **דוגמה 04**: בניית יישום RAG עם Chainlit
- **דוגמה 05**: תזמור של ריבוי סוכנים
- **דוגמה 06**: ניתוב מודלים ככלים

## מקורות עזר

- [תיעוד Azure OpenAI](https://learn.microsoft.com/azure/ai-services/openai/)
- [מחזור החיים של Microsoft Foundry Models v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [הפניה ל-SDK של Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [תיעוד OpenAI Python SDK](https://github.com/openai/openai-python)
- [מדריך להשלמות בזרימה](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->