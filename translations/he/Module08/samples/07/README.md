# Foundry Local כדוגמת API

דוגמה זו משתמשת ב-SDK של Foundry Local v2 ל-Python כדי לטעון מודלים מהקטלוג ולהפעיל את שירות ה-HTTP האופציונלי שלו, ולאחר מכן מציגה דפוסי שילוב ישיר באמצעות HTTP.

## סקירה כללית

בהתבסס על הדפוסים הרשמיים של Foundry Local מבית Microsoft, דוגמה זו מספקת:
- שילוב ישיר עם REST API באמצעות FoundryLocalManager
- מימוש מותאם אישית של לקוח HTTP
- ניהול מודלים וניטור תקינות
- טיפול בתגובות זורמות ולא זורמות
- טיפול בשגיאות ולוגיקת ניסיונות חוזרים המוכנים לשימוש בייצור

## דרישות מוקדמות

1. **התקנת Foundry Local**
   ```powershell
   # Install from GitHub releases
   winget install Microsoft.FoundryLocal
   ```

2. **תלויות Python**
   ```bash
   pip install foundry-local-sdk==2.5.0 requests aiohttp
   ```
   יש להשתמש ב-Python 3.11–3.13 עם דרישות Module08 המשותפות.

## ארכיטקטורה

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Your App      │───▶│  REST API Client │───▶│  Foundry Local  │
│                 │    │                  │    │   Service       │
│ - Custom Logic  │    │ - HTTP Requests  │    │ - Model Loading │
│ - Business Rules│    │ - Authentication │    │ - Inference     │
│ - Data Pipeline │    │ - Error Handling │    │ - Health Check  │
└─────────────────┘    └──────────────────┘    └─────────────────┘
```

## תכונות עיקריות

### 1. **שילוב ישיר באמצעות HTTP**
- קריאות REST API בלבד, ללא תלות ב-SDK
- אימות וכותרות מותאמים אישית
- שליטה מלאה בבקשות/ובטיפול בתגובות

### 2. **ניהול מודלים**
- טעינה ופריקה דינמיות של מודלים
- ניטור תקינות ובדיקות מצב
- איסוף מדדי ביצועים

### 3. **דפוסים לשימוש בייצור**
- מנגנוני ניסיונות חוזרים עם השהיה מעריכית
- מפסק למניעת תקלות
- רישום וניטור מקיפים

### 4. **טיפול גמיש בתגובות**
- תגובות זורמות ליישומים בזמן אמת
- עיבוד באצווה לתרחישים הדורשים תפוקה גבוהה
- ניתוח ואימות מותאמים אישית של תגובות

## דוגמאות שימוש

### שילוב API בסיסי
```python
from api_client import CompletionRequest, FoundryAPIClient, ResponseStatus

async with FoundryAPIClient(model_alias="qwen3-0.6b") as client:
    response = await client.complete(
        CompletionRequest(prompt="Explain quantum computing", max_tokens=500)
    )
    if response.status != ResponseStatus.SUCCESS:
        raise RuntimeError(response.error_message)
    print(response.content)
```

### שילוב של תגובות זורמות
```python
# Stream responses for real-time applications
async with FoundryAPIClient(model_alias="qwen3-0.6b") as client:
    async for chunk in client.stream_complete(
        CompletionRequest(prompt="Write a story about AI", stream=True)
    ):
        if chunk.status != ResponseStatus.SUCCESS:
            raise RuntimeError(chunk.error_message)
        print(chunk.content, end="", flush=True)
```

### ניטור תקינות
```python
# Check service health
health = await client.health_check()
print(f"Service Status: {health.status}")
print(f"Active Models: {health.loaded_models}")
print(f"Memory Usage: {health.memory_usage}")
```

## מבנה הקבצים

```
07/
├── README.md              # This documentation
├── requirements.txt       # Python dependencies
├── api_client.py         # Core API client implementation
├── health_monitor.py     # Health checking and monitoring
├── examples/
│   ├── basic_usage.py    # Simple API integration example
│   ├── streaming.py      # Streaming response example
│   ├── batch_processing.py # Batch processing example
│   └── production.py     # Production-ready implementation
└── tests/
    ├── test_api_client.py    # Unit tests for API client
    └── test_integration.py   # Integration tests
```

## שילוב עם Microsoft Foundry Local

דוגמה זו פועלת לפי דפוס ה-SDK של Foundry Local v2.5.0 ל-Python:

1. **שילוב עם SDK**: מאתחל `Configuration` ומשתמש ב- `FoundryLocalManager` יחיד
2. **נקודות קצה של REST**: קריאות ישירות אל `/v1/chat/completions` ואל נקודות קצה אחרות
3. **אימות**: משתמש בערך של מפתח ה-API של השירות המקומי `none`
4. **ניהול מודלים**: חיפוש בקטלוג, הורדה, טעינה ופריקה באמצעות ידיות למודלים
5. **טיפול בשגיאות**: קודי שגיאה ותגובות המומלצים על ידי Microsoft

## תחילת העבודה

1. **התקנת התלויות**
   ```bash
   pip install -r requirements.txt
   ```

2. **הרצת דוגמה בסיסית**
   ```bash
   python examples/basic_usage.py
   ```

3. **התנסות בתגובות זורמות**
   ```bash
   python examples/streaming.py
   ```

4. **הגדרת סביבת ייצור**
   ```bash
   python examples/production.py
   ```

## תצורה

משתני סביבה להתאמה אישית:
- `FOUNDRY_MODEL`: מודל ברירת המחדל לשימוש (ברירת מחדל: "qwen3-0.6b")
- `FOUNDRY_TIMEOUT`: זמן קצוב לבקשה, בשניות (ברירת מחדל: 30)
- `FOUNDRY_RETRIES`: מספר ניסיונות החזרה (ברירת מחדל: 3)
- `FOUNDRY_LOG_LEVEL`: רמת הרישום (ברירת מחדל: "INFO")

## שיטות מומלצות

1. **ניהול חיבורים**: שימוש חוזר בחיבורי HTTP לשיפור הביצועים
2. **טיפול בשגיאות**: מימוש לוגיקה מתאימה לניסיונות חוזרים עם השהיה מעריכית
3. **ניטור משאבים**: מעקב אחר השימוש של המודל בזיכרון ואחר ביצועיו
4. **אבטחה**: שימוש באימות מתאים גם בשירותים מקומיים
5. **בדיקות**: הכללת בדיקות יחידה ובדיקות אינטגרציה

## פתרון בעיות

### בעיות נפוצות

**השירות אינו מגיב**
```bash
# The sample starts the optional service and reads its URL from manager.urls.
```

**בעיות בטעינת מודלים**
```bash
# Inspect aliases with manager.catalog.list_models(); the sample downloads the selected alias.
```

**שגיאות חיבור**
- יש לוודא שהכינוי של המודל שנבחר קיים בקטלוג ה-SDK
- יש לבדוק את הגדרות חומת האש
- יש לוודא שכותרות האימות מוגדרות כראוי

## מיטוב ביצועים

1. **איגום חיבורים**: שימוש באובייקטים של הפעלה עבור בקשות מרובות
2. **פעולות אסינכרוניות**: ניצול asyncio לבקשות מקבילות
3. **שמירה במטמון**: שמירת תגובות של מודלים במטמון במקרים המתאימים
4. **ניטור**: מעקב אחר זמני תגובה והתאמת מגבלות הזמן

## תוצאות הלמידה

לאחר השלמת הדוגמה הזו, תבינו:
- שילוב ישיר עם REST API באמצעות Foundry Local
- דפוסים למימוש לקוח HTTP מותאם אישית
- טיפול בשגיאות וניטור המוכנים לשימוש בייצור
- ארכיטקטורת השירות Microsoft Foundry Local
- טכניקות למיטוב ביצועים של שירותי AI מקומיים

## השלבים הבאים

- עיינו בדוגמה 08: יישום צ'אט עבור Windows 11
- נסו את דוגמה 09: תזמור מרובה סוכנים
- למדו את דוגמה 10: שילוב Foundry Local ככלים

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->