# מפגש 1: תחילת העבודה עם Foundry Local

## תקציר

למדו להתקין, להגדיר ולהפעיל את מודלי ה-AI הראשונים שלכם באמצעות Microsoft Foundry Local. מפגש מעשי זה מציג שלב אחר שלב את ההסקה המקומית, מהתקנה ועד לבניית יישום הצ'אט הראשון שלכם באמצעות מודלים כמו Phi-4,‏ Qwen ו-DeepSeek.

**מצב ההפצה:** Foundry Local הוא מוצר בזמינות כללית (GA), אך חבילת Python SDK הנוכחית
מסווגת כחבילת Alpha ב-PyPI, וה-CLI נמצא בתצוגה מקדימה. בסדנה זו
נעשה שימוש בחבילת ה-SDK הנוכחית בדוגמאות; בדקו את [מצב החבילה](https://pypi.org/project/foundry-local-sdk/)
ואת [מחזור החיים של ה-CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
לפני שתשתמשו בממשקים האלה בסביבת ייצור.

## מטרות הלמידה

בסוף המפגש הזה תוכלו:

- **התקנה והגדרה**: להגדיר את Foundry Local ולוודא שההתקנה בוצעה כראוי
- **שליטה בפעולות CLI**: להשתמש ב-CLI של Foundry Local לניהול מודלים ולפריסתם
- **הפעלת המודל הראשון**: לפרוס מודל AI מקומי וליצור איתו אינטראקציה בהצלחה
- **בניית יישום צ'אט**: ליצור יישום צ'אט בסיסי באמצעות Python SDK של Foundry Local
- **הבנת AI מקומי**: להבין את היסודות של הסקה מקומית וניהול מודלים

## דרישות מקדימות

### דרישות מערכת

- **Windows**: Windows 11 (גרסה 22H2 ואילך) או **macOS**: macOS 11 ואילך (תמיכה מוגבלת)
- **זיכרון RAM**: מינימום 8GB, מומלץ 16GB ומעלה
- **אחסון**: 10GB ומעלה של שטח פנוי עבור מודלים
- **Python**: גרסה 3.11 ואילך מותקנת
- **גישה למנהל מערכת**: הרשאות מנהל מערכת לצורך ההתקנה

### סביבת פיתוח

- Visual Studio Code עם התוסף של Python (מומלץ)
- גישה לשורת הפקודה (PowerShell ב-Windows,‏ Terminal ב-macOS)
- Git לשכפול מאגרים (אופציונלי)

## מהלך הסדנה (30 דקות)

### שלב 1: התקנת Foundry Local (5 דקות)

#### התקנה ב-Windows

התקינו את Foundry Local באמצעות מנהל החבילות של Windows:

```powershell
# Install via winget (recommended)
winget install Microsoft.FoundryLocal
```

חלופה: הורדה ישירה מ- [Microsoft Learn](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)

#### התקנה ב-macOS (תמיכה מוגבלת)

> [!NOTE]
> התמיכה ב-macOS נמצאת כרגע בתצוגה מקדימה. בדקו בתיעוד הרשמי את המידע העדכני ביותר לגבי הזמינות.

אם האפשרות זמינה, התקינו באמצעות Homebrew:

```bash
# If Homebrew formula is available
brew update
brew install foundry-local

# Or manual download (check official docs for latest)
curl -L -o foundry-local.tar.gz "https://download.microsoft.com/foundry-local/latest/macos/foundry-local.tar.gz"
tar -xzf foundry-local.tar.gz
sudo ./install.sh
```

**חלופה למשתמשי macOS:**
- השתמשו במכונה וירטואלית של Windows 11 (Parallels/UTM) ופעלו לפי השלבים עבור Windows
- הפעילו באמצעות קונטיינר, אם האפשרות זמינה, והגדירו אותו `FOUNDRY_LOCAL_ENDPOINT`

### שלב 2: אימות ההתקנה (3 דקות)

לאחר ההתקנה, הפעילו מחדש את הטרמינל ובדקו ש-Foundry Local פועל:

```powershell
# Check if Foundry Local is installed correctly
foundry --version

# View available commands
foundry --help
```

הפלט הצפוי אמור להציג פרטי גרסה ופקודות זמינות.

### שלב 3: הגדרת סביבת Python (5 דקות)

צרו סביבת Python ייעודית לסדנה זו:

**Windows:**
```powershell
# Create virtual environment
py -m venv .venv

# Activate environment
.\.venv\Scripts\Activate.ps1

# Upgrade pip and install dependencies
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

**macOS/Linux:**
```bash
# Create virtual environment
python3 -m venv .venv

# Activate environment
source .venv/bin/activate

# Upgrade pip and install dependencies
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### שלב 4: הפעלת המודל הראשון (7 דקות)

עכשיו נפעיל את מודל ה-AI המקומי הראשון שלנו!

#### התחילו עם Phi-4 Mini (המודל הראשון המומלץ)

```powershell
# Download and start qwen3-0.6b (small CPU model)
foundry run qwen3-0.6b

# Test the model with a simple prompt
foundry complete qwen3-0.6b "Hello, introduce yourself in one sentence"
```

> [!TIP]
> הפקודה הזו מורידה את המודל (בפעם הראשונה) ומפעילה את השירות של Foundry Local באופן אוטומטי.

#### בדיקת התהליכים הפעילים

```powershell
# List available models (shows downloaded models)
foundry model list

# Check service status
foundry server status

# See what models are cached locally
foundry cache list
```

#### נסו מודלים אחרים

לאחר ש-phi-4-mini פועל, נסו מודלים אחרים:

```powershell
# Larger model with better capabilities
foundry complete gpt-oss-20b "Explain edge AI in simple terms"

# Fast, efficient model
foundry complete qwen2.5-0.5b "What are the benefits of local AI inference?"
```

### שלב 5: בניית יישום הצ'אט הראשון שלכם (10 דקות)

עכשיו ניצור יישום Python שמשתמש במודלים שהפעלנו זה עתה.

#### יצירת סקריפט הצ'אט

צרו קובץ חדש בשם `my_first_chat.py` (או השתמשו בדוגמה שסופקה):

```python
#!/usr/bin/env python3
"""
My First Foundry Local Chat Application
Using the Foundry Local SDK 2.5.0 Python API
"""

import os
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

def main():
    # Get model alias from environment or use default
    alias = os.getenv("FOUNDRY_LOCAL_ALIAS", "qwen3-0.6b")

    try:
        # Configure and initialize the SDK singleton with its optional web service.
        config = Configuration(
            app_name="edgeai-for-beginners-workshop",
            web=Configuration.WebService(urls="http://127.0.0.1:0"),
        )
        FoundryLocalManager.initialize(config)
        manager = FoundryLocalManager.instance

        # Resolve, download, and load the requested catalog model.
        model = manager.catalog.get_model(alias)
        if model is None:
            raise ValueError(f"Model {alias!r} was not found in the catalog")
        model.download()
        model.load()
        model_id = model.id

        # Start the optional service before reading its bound endpoint.
        manager.start_web_service()
        endpoint = f"{manager.urls[0].rstrip('/')}/v1"
        client = OpenAI(base_url=endpoint, api_key="none")

        print("🤖 Welcome to your first local AI chat!")
        print(f"🤖 Using model: {alias} -> {model_id}")
        print(f"🌐 Endpoint: {endpoint}")
        print("�💡 Type 'quit' to exit\n")

    except Exception as e:
        print(f"❌ Failed to initialize Foundry Local: {e}")
        print("💡 Make sure Foundry Local is installed: foundry --version")
        return

    while True:
        # Get user input
        user_message = input("You: ").strip()

        if user_message.lower() in ['quit', 'exit', 'bye']:
            print("👋 Goodbye!")
            break

        if not user_message:
            continue

        try:
            # Send message to local AI model
            response = client.chat.completions.create(
                model=model_id,
                messages=[
                    {"role": "system", "content": "You are a helpful AI assistant running locally."},
                    {"role": "user", "content": user_message}
                ],
                max_tokens=200,
                temperature=0.7
            )

            # Display the response
            ai_response = response.choices[0].message.content
            print(f"🤖 AI: {ai_response}\n")

        except Exception as e:
            print(f"❌ Error: {e}")
            print("💡 Check service status: foundry server status\n")

if __name__ == "__main__":
    main()
```

> [!TIP]
> **דוגמאות קשורות**: למידע נוסף על שימוש מתקדם, ראו:
>
> - **דוגמת Python**: `Workshop/samples/session01/chat_bootstrap.py` - כוללת תשובות בזרימה וטיפול בשגיאות
> - **מחברת Jupyter**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - גרסה אינטראקטיבית עם הסברים מפורטים

#### בדיקת יישום הצ'אט

```powershell
# The SDK initializes Foundry Local and loads the catalog model.
# Just run your chat application
python my_first_chat.py
```

חלופה: השתמשו ישירות בדוגמאות שסופקו

```powershell
# Try the complete sample with streaming support
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
```

או עיינו במחברת האינטראקטיבית
פתחו את תיקיית הסדנה/notebooks/session01_chat_bootstrap.ipynb ב-VS Code

נסו את השיחות לדוגמה הבאות:

- "מהו Microsoft Foundry Local?"
- "ציין 3 יתרונות של הפעלת מודלי AI באופן מקומי"
- "עזור לי להבין AI בקצה"

## מה השגתם

כל הכבוד! הצלחתם:

1. ✅ **להתקין את Foundry Local** ולוודא שהוא פועל
2. ✅ **להפעיל את מודל ה-AI הראשון שלכם** (qwen3-0.6b) באופן מקומי
3. ✅ **לבדוק מודלים שונים** באמצעות שורת הפקודה
4. ✅ **לבנות יישום צ'אט** שמתחבר ל-AI המקומי שלכם
5. ✅ **להתנסות בהסקת AI מקומית** ללא תלות בענן

## הבנת מה קרה

### הסקת AI מקומית

- מודלי ה-AI שלכם פועלים במלואם במחשב שלכם
- נתונים לא נשלחים לענן
- התשובות נוצרות באופן מקומי באמצעות המעבד שלכם/המעבד הגרפי (GPU)
- הפרטיות והאבטחה נשמרות

### ניהול מודלים

- `foundry run` מוריד ומפעיל מודלים
- **Foundry Local SDK 2.5.0** מאתחל את המנהל, את שירות האינטרנט האופציונלי ואת מודל הקטלוג
- מודלים נשמרים במטמון מקומי לשימוש עתידי
- אפשר להוריד כמה מודלים, אך בדרך כלל רק אחד פועל בכל פעם
- השירות מנהל אוטומטית את מחזור החיים של המודל

### גישות SDK לעומת CLI

- **גישת CLI**: ניהול ידני של מודלים באמצעות `foundry run <model>`
- **גישת SDK**: אתחלו את `FoundryLocalManager` באמצעות `Configuration`, ואז הורידו את/וטענו מודל מהקטלוג
- **המלצה**: השתמשו ב-SDK ליישומים וב-CLI לבדיקה ולחקירה

## מדריך לפקודות נפוצות

### פקודות CLI חיוניות

```powershell
# Installation & Setup
foundry --version              # Check installation
foundry --help                 # View all commands

# Model Management
foundry model list             # List available models
foundry run <model>      # Download and start a model
foundry complete <model> "text"  # One-shot prompt
foundry cache list             # Show downloaded models

# Service Management
foundry server status         # Check if service is running
foundry server start          # Start the service manually
foundry server stop           # Stop the service
```

### המלצות למודלים

- **qwen3-0.6b**: מודל התחלתי קטן שמתאים להפעלה במעבד
- **phi-4-mini**: מודל גדול יותר לשימוש כללי
- **qwen2.5-0.5b**: ההסקה המהירה ביותר, עם שימוש מינימלי בזיכרון
- **gpt-oss-20b**: תשובות באיכות גבוהה יותר, דורש משאבים רבים יותר
- **qwen2.5-coder-0.5b**: מותאם למשימות תכנות וקוד

## פתרון בעיות

### "הפקודה Foundry לא נמצאה"

**פתרון:**

```powershell
# Restart your terminal after installation
# Or manually add to PATH (Windows)
$env:PATH += ";C:\Program Files\Microsoft\FoundryLocal"
```

### "טעינת המודל נכשלה"

**פתרון:**

```powershell
# Check available system memory
foundry server status

# Try a smaller model first
foundry run qwen3-0.6b

# Check disk space for model downloads
# Models are stored in: %USERPROFILE%\.foundry\models (Windows)
```

### "החיבור נדחה ב-localhost"

**פתרון:**

```powershell
# Check if service is running
foundry server status

# Start service if needed
foundry server start

# Use the URL and port shown by `foundry server status`.
```

## השלבים הבאים

### הצעדים הבאים המיידיים

1. **התנסו** במודלים ובהנחיות שונים
2. **שנו** את יישום הצ'אט שלכם כדי לנסות מודלים שונים
3. **צרו** הנחיות משלכם ובדקו את התשובות
4. **עיינו** במפגש 2: בניית יישומי RAG

### מסלול לימוד מתקדם

1. **מפגש 2**: בניית פתרונות AI באמצעות RAG (יצירה מועשרת באחזור (Retrieval-Augmented Generation))
2. **מפגש 3**: השוואה בין מודלים שונים בקוד פתוח
3. **מפגש 4**: עבודה עם מודלים חדשניים
4. **מפגש 5**: בניית מערכות AI מרובות סוכנים

## משתני סביבה (אופציונלי)

לשימוש מתקדם יותר, אפשר להגדיר את משתני הסביבה האלה:

| משתנה | מטרה | דוגמה |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | מודל ברירת המחדל לשימוש | `qwen3-0.6b` |
| `FOUNDRY_LOCAL_ENDPOINT` | עקיפת כתובת ה-URL של נקודת הקצה | `http://localhost:<port>/v1` |

צרו קובץ `.env` בתיקיית הפרויקט שלכם:
```
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
```

החליפו את `<port>` ביציאה המוצגת על ידי `foundry server status`.

## משאבים נוספים

### תיעוד

- [מדריך עזר ל-Foundry Local Python SDK](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/reference/reference-sdk?pivots=programming-language-python)
- [מדריך התקנה של Foundry Local](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)
- [קטלוג מודלים](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/models)

### קוד לדוגמה

- **דוגמת Python של Session01**: `Workshop/samples/session01/chat_bootstrap.py` - יישום צ'אט מלא עם תשובות בזרימה
- **מחברת של Session01**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - מדריך אינטראקטיבי
- [דוגמה 01 של Module08](../Module08/samples/01/README.md) - מדריך מהיר לצ'אט REST
- [דוגמה 02 של Module08](../Module08/samples/02/README.md) - שילוב עם OpenAI SDK
- [דוגמה 03 של Module08](../Module08/samples/03/README.md) - גילוי מודלים והשוואת ביצועים

### קהילה

- [דיונים ב-GitHub של Foundry Local](https://github.com/microsoft/Foundry-Local/discussions)
- [קהילת Azure AI](https://techcommunity.microsoft.com/category/artificialintelligence)

---

**משך המפגש**: 30 דקות של התנסות מעשית + 15 דקות לשאלות ותשובות
**רמת קושי**: מתחילים
**דרישות מקדימות**: Windows 11/macOS 11 ומעלה, Python 3.11 ומעלה, גישת מנהל מערכת

## תרחיש לדוגמה בסדנה

### הקשר מהעולם האמיתי

**תרחיש**: צוות IT ארגוני צריך להעריך הסקת AI במכשיר, כדי לעבד משוב רגיש של עובדים בלי לשלוח נתונים לשירותים חיצוניים.

**המטרה שלכם**: להדגים שמודלי AI מקומיים יכולים לספק תשובות איכותיות בזמן השהיה של פחות משנייה, תוך שמירה על פרטיות מלאה של הנתונים.

### הנחיות לבדיקה

השתמשו בהנחיות האלה כדי לוודא שההגדרה שלכם תקינה:

```json
[
    "List two benefits of local inference.",
    "Summarize why keeping data on device improves privacy.",
    "Give one trade-off when choosing a small model over a large model."
]
```

### קריטריונים להצלחה

- ✅ מתקבלות תשובות לכל ההנחיות בפחות משתי שניות
- ✅ שום נתון לא יוצא מהמחשב המקומי שלכם
- ✅ התשובות רלוונטיות ומועילות
- ✅ יישום הצ'אט שלכם פועל בצורה חלקה

בדיקה זו מוודאת שההגדרה של Foundry Local מוכנה לסדנאות המתקדמות במפגשים 2–6.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->