# דוגמה 01: צ'אט מהיר באמצעות OpenAI SDK

דוגמת צ'אט פשוטה המדגימה כיצד להשתמש ב-OpenAI SDK עם Microsoft Foundry Local להסקת מסקנות באמצעות AI מקומי.

## סקירה כללית

הדוגמה הזו מראה כיצד:
- להשתמש ב-OpenAI Python SDK עם Foundry Local
- לטפל הן בתצורות של Azure OpenAI והן בתצורות מקומיות של Foundry
- לממש טיפול נאות בשגיאות ואסטרטגיות חלופיות
- להשתמש ב-FoundryLocalManager לניהול השירות

## דרישות מוקדמות

- **Foundry Local**: מותקן וזמין ב-PATH
- **Python**: 3.11–3.13 (הדרישות המשותפות של Module08)
- **מודל**: כינוי של מודל שזמין ב-Foundry Local (ברירת מחדל: `qwen3-0.6b`)

## התקנה

1. **הגדרת סביבת Python:**
   ```cmd
   cd Module08
   py -m venv .venv
   .venv\Scripts\activate
   ```

2. **התקנת תלויות:**
   ```cmd
   pip install -r requirements.txt
   ```

3. **בחירת מודל (אופציונלי):** הגדר `MODEL` לכינוי בקטלוג של Foundry Local. ה-SDK מוריד וטוען אותו.

## שימוש

### Foundry Local (ברירת מחדל)

```cmd
# Using FoundryLocalManager (recommended)
python samples\01\chat_quickstart.py "Explain what Foundry Local is"

# Select another catalog alias
set MODEL=qwen2.5-0.5b
python samples\01\chat_quickstart.py "Write a welcome message"
```

### Azure OpenAI

הנתיב בענן משתמש ב-API v1 של Microsoft Foundry Models, שזמין באופן כללי, בכתובת
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; אין צורך בהגדרת גרסת API מתוארכת.

```cmd
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\01\chat_quickstart.py "Hello from Azure OpenAI"
```

## תכונות הקוד

### שילוב עם FoundryLocalManager

הדוגמה משתמשת ב-SDK הרשמי של Foundry Local לניהול תקין של השירות:

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

# Initialize Foundry Local
FoundryLocalManager.initialize(Configuration(app_name="edgeai-sample-01"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen3-0.6b")
model.download()
model.load()
manager.start_web_service()
client = OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="none")
# After use: client.close(); manager.stop_web_service(); model.unload(); manager.close()
```

### טיפול בשגיאות

הדוגמה מדווחת על שגיאות בטעינת מודלים ובבקשות. Azure OpenAI נשאר זמין כאשר נקודת הקצה והמפתח שלו מוגדרים.

## משתני סביבה

| משתנה | תיאור | ברירת מחדל | נדרש |
|----------|-------------|---------|----------|
| `MODEL` | כינוי של Foundry Local או שם פריסה של Azure | `qwen3-0.6b` | לא |
| `AZURE_OPENAI_ENDPOINT` | נקודת הקצה של משאב Azure OpenAI, ללא `/openai/v1/` | - | עבור Azure |
| `AZURE_OPENAI_API_KEY` | מפתח API של Azure OpenAI | - | עבור Azure |

## פתרון בעיות

### בעיות נפוצות

1. **שגיאת ייבוא של SDK:** התקינו את דרישות Module08 שנקבעו.

2. **החיבור נדחה:**
   - ודאו שכינוי הקטלוג שנבחר זמין ושהסביבה המקומית מותקנת.

3. **המודל לא נמצא:**
   - הציגו את המודלים הזמינים: `foundry model ls`
   - בדקו את הכינוי באמצעות `manager.catalog.list_models()` ונסו שוב להוריד.

### אימות

```cmd
# The SDK starts the optional HTTP service and discovers its URL.
```

## מקורות מידע

- [תיעוד Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [OpenAI Python SDK](https://github.com/openai/openai-python)
- [מאגר GitHub של Foundry Local](https://github.com/microsoft/Foundry-Local)
- [מדריך עזר ל-API התואם ל-OpenAI](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->