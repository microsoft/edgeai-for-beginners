# AGENTS.md

> **מדריך למפתחים לתרומה ל-EdgeAI for Beginners**
> 
> מסמך זה מספק מידע מקיף למפתחים, לסוכני AI ולתורמים שעובדים עם המאגר. הוא עוסק בהגדרה, בתהליכי העבודה לפיתוח, בבדיקות ובשיטות עבודה מומלצות.
> 
> **עודכן לאחרונה**: 12 בדצמבר 2026 | **גרסת המסמך**: 3.1

## תוכן העניינים

- [סקירת הפרויקט](#project-overview)
- [מבנה המאגר](#repository-structure)
- [דרישות מקדימות](#prerequisites)
- [פקודות הגדרה](#setup-commands)
- [תהליך העבודה לפיתוח](#development-workflow)
- [הוראות בדיקה](#testing-instructions)
- [הנחיות לסגנון קוד](#code-style-guidelines)
- [הנחיות לבקשות משיכה](#pull-request-guidelines)
- [מערכת התרגום](#translation-system)
- [שילוב Foundry Local](#foundry-local-integration)
- [בנייה ופריסה](#build-and-deployment)
- [בעיות נפוצות ופתרון בעיות](#common-issues-and-troubleshooting)
- [משאבים נוספים](#additional-resources)
- [הערות ספציפיות לפרויקט](#project-specific-notes)
- [קבלת עזרה](#getting-help)

## סקירת הפרויקט

EdgeAI for Beginners הוא מאגר לימודי מקיף המלמד פיתוח Edge AI באמצעות מודלי שפה קטנים (SLM). הקורס מכסה את יסודות EdgeAI, פריסת מודלים, טכניקות אופטימיזציה ומימושים מוכנים לייצור באמצעות Microsoft Foundry Local ומגוון מסגרות AI.

**טכנולוגיות מרכזיות:**
- Python 3.8+ לדוגמאות כלליות; Python 3.11+ לדוגמאות של Foundry Local SDK
- .NET C# (AI/דוגמאות ML)
- JavaScript/Node.js עם Electron (ליישומי שולחן עבודה)
- Microsoft Foundry Local SDK
- Microsoft Windows ML 
- ערכת הכלים AI Toolkit של VSCode
- OpenAI SDK
- מסגרות AI: LangChain, Semantic Kernel, Chainlit
- אופטימיזציה של מודלים: Llama.cpp, Microsoft Olive, OpenVINO, Apple MLX

**סוג המאגר:** מאגר תוכן לימודי הכולל 8 מודולים ו-10 יישומים לדוגמה מקיפים

**ארכיטקטורה:** מסלול למידה הכולל כמה מודולים ודוגמאות מעשיות המדגימות דפוסי פריסה של AI בקצה

## מבנה המאגר

```
edgeai-for-beginners/
├── introduction.md          # Course introduction and overview
├── Module01-07/            # Core educational modules (Markdown)
├── Module08/               # Foundry Local toolkit with 10 samples
│   ├── samples/01-06/     # Foundation samples (Python)
│   ├── samples/07/        # API client (Python)
│   ├── samples/08/        # Windows 11 chat app (Electron)
│   └── samples/09-10/     # Advanced multi-agent systems (Python)
├── Workshop/               # Hands-on workshop materials
│   ├── samples/           # Workshop Python samples with utilities
│   │   ├── session01/     # Chat bootstrap samples
│   │   ├── session02-06/  # Progressive workshop sessions
│   │   └── util/          # Workshop utility modules
│   ├── notebooks/         # Jupyter notebook tutorials
│   └── scripts/           # Validation and testing tools
├── translations/          # Multi-language translations (50+ languages)
├── translated_images/     # Localized images
└── imgs/                  # Course images and assets
```

## דרישות מקדימות

### כלים נדרשים

- **Python 3.11+** - עבור דוגמאות Foundry Local SDK 2.5.0; לדוגמאות אחרות עשויות להיות דרישות משלהן
- **Node.js 16+** - עבור יישום הדוגמה של Electron
- **Git** - לניהול גרסאות
- **Microsoft Foundry Local** - להפעלת מודלי AI באופן מקומי

### כלים מומלצים

- **Visual Studio Code** - עם ההרחבות Python, Jupyter ו-Pylance
- **Windows Terminal** - לחוויית שורת פקודה טובה יותר (למשתמשי Windows)
- **Docker** - לפיתוח במכולות (אופציונלי)

### דרישות מערכת

- **זיכרון RAM**: מינימום 8GB; מומלץ 16GB ומעלה לתרחישים הכוללים כמה מודלים
- **אחסון**: לפחות 10GB של מקום פנוי עבור מודלים ותלויות
- **מערכת הפעלה**: Windows 10/11, macOS 11+ או Linux (Ubuntu 20.04+)
- **חומרה**: מעבד עם תמיכה ב-AVX2; GPU (CUDA, Qualcomm NPU) אופציונלי, אך מומלץ

### ידע מקדים נדרש

- הבנה בסיסית בתכנות Python
- היכרות עם ממשקי שורת הפקודה
- הבנה של מושגי AI/ML (לצורך פיתוח דוגמאות)
- תהליכי עבודה עם Git ותהליכי בקשות משיכה

## פקודות הגדרה

### הגדרת המאגר

```bash
# Clone the repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners

# No build step required - this is primarily an educational content repository
```

### הגדרת דוגמאות Python (דוגמאות Module08 ו-Workshop)

```bash
# Create and activate virtual environment
python -m venv .venv
# On Windows
.venv\Scripts\activate
# On macOS/Linux
source .venv/bin/activate

# Install Foundry Local SDK and dependencies
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"

# Install additional dependencies for Module08 samples
cd Module08
pip install -r requirements.txt

# Install Workshop dependencies
cd ../Workshop
pip install -r requirements.txt
```

### הגדרת דוגמאות Node.js (דוגמה 08 - אפליקציית צ'אט ל-Windows)

```bash
cd Module08/samples/08
npm install

# Start in development mode
npm run dev

# Build for production
npm run build

# Create installer
npm run dist
```

### הגדרת Foundry Local

נדרשת התקנה של Foundry Local כדי להפעיל את הדוגמאות. הורידו והתקינו אותו מהמאגר הרשמי:

**התקנה:**
- **Windows**: `winget install Microsoft.FoundryLocal`
- **macOS**: `brew tap microsoft/foundrylocal && brew install foundrylocal`
- **ידנית**: הורידו מ- [דף הגרסאות](https://github.com/microsoft/Foundry-Local/releases)

**התחלה מהירה:**
```bash
# Run a small model in the current Foundry Local catalog
foundry run qwen3-0.6b

# List available models
foundry model list

# Check service status
foundry server status
```

**הערה**: Foundry Local בוחר אוטומטית את וריאנט המודל המתאים ביותר לחומרה שלכם (GPU עם CUDA, Qualcomm NPU או CPU).

### סטטוס זמינות כללית והנחיות API

- Microsoft הכריזה על זמינות כללית של Foundry Local, אך אל תניחו שלכל SDK או כלי יש אותו מחזור חיים. נכון ל-2026-12-13, חבילת Python העדכנית ביותר, `foundry-local-sdk` 2.5.0, מסווגת כ-Alpha ב-PyPI; גם החבילה הקודמת 1.2.4 מסווגת כ-Alpha. השתמשו בחבילה המקובעת 2.5.0 עבור הדוגמאות האלה, אך תארו את ה-API שלה ל-Python כ-Alpha עד שמטא-נתוני החבילה הרשמיים יציינו גרסת GA.
- ממשק שורת הפקודה של Foundry Local מוגדר כ-Preview ב-Microsoft Learn. הגרסה העדכנית ביותר של ה-CLI היא `cli-preview-0.14.0`; תארו הוראות CLI כ-Preview, ולא כ-GA.
- בדוגמאות הענן של Azure בקורס נעשה שימוש ב-API התואם ל-OpenAI של Microsoft Foundry Models v1, הזמין באופן כללי. הגדירו את כתובת הבסיס ל- `<resource-endpoint>/openai/v1/`; אל תוסיפו פרמטר מתוארך מסוג `api-version` . הקורס אינו משתמש כרגע ב- `azure-ai-projects`, ולכן אל תוסיפו אותה כתלות שאינה בשימוש.
- הגרסה המינימלית של לקוח OpenAI ל-Python בסביבות הקורס היא `3.68.0`. הקפידו על התאמה של הגרסה המינימלית הזו בין קובצי הדרישות לתאי ההתקנה במחברות.

מקורות רשמיים לסטטוס:

- [הכרזת הזמינות הכללית של Foundry Local](https://devblogs.microsoft.com/foundry/foundry-local-ga/)
- [Foundry Local Python SDK ב-PyPI](https://pypi.org/project/foundry-local-sdk/)
- [הפניה ל-Foundry Local CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
- [מחזור החיים של Microsoft Foundry Models v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [OpenAI Python SDK ב-PyPI](https://pypi.org/project/openai/)

## תהליך העבודה לפיתוח

### פיתוח תוכן

המאגר הזה מכיל בעיקר תוכן חינוכי ב- **Markdown**. בעת ביצוע שינויים:

1. ערכו את קובצי `.md` בתיקיות המודולים המתאימות
2. פעלו לפי דפוסי העיצוב הקיימים
3. ודאו שדוגמאות הקוד מדויקות ונבדקו
4. עדכנו את התוכן המתורגם המתאים במידת הצורך (או הניחו לאוטומציה לטפל בכך)

### פיתוח יישומים לדוגמה

עבור דוגמאות Python של Module08 (דוגמאות 01-07, 09-10):
```bash
cd Module08
python samples/01/chat_quickstart.py "Test message"
```

עבור דוגמאות Python של Workshop:
```bash
cd Workshop/samples/session01
python chat_bootstrap.py "Test message"
```

עבור דוגמת Electron (דוגמה 08):
```bash
cd Module08/samples/08
npm run dev  # Development with hot reload
```

### בדיקת יישומים לדוגמה

לדוגמאות Python אין בדיקות אוטומטיות, אך אפשר לאמת אותן באמצעות הפעלה:
```bash
# Test basic chat functionality
python samples/01/chat_quickstart.py "Hello"

# Test with specific model
set MODEL=phi-4-mini
python samples/02/openai_sdk_client.py
```

לדוגמת Electron יש תשתית בדיקות:
```bash
cd Module08/samples/08
npm test           # Run unit tests
npm run test:e2e   # Run end-to-end tests
npm run lint       # Check code style
```

## הוראות בדיקה

### אימות תוכן

המאגר משתמש בתהליכי עבודה אוטומטיים לתרגום. אין צורך בבדיקות ידניות לתרגומים.

**אימות ידני לשינויים בתוכן:**
1. בדקו את תצוגת Markdown המוצגת בתצוגה מקדימה של `.md` קבצים
2. ודאו שכל הקישורים מובילים ליעדים תקינים
3. בדקו קטעי קוד המופיעים בתיעוד
4. ודאו שהתמונות נטענות כראוי

### בדיקת יישומים לדוגמה

**Module08/דוגמאות/08 (אפליקציית Electron) כוללת בדיקות מקיפות:**
```bash
cd Module08/samples/08

# Run all tests
npm test

# Run unit tests only
npm test -- --testPathPattern=unit

# Run integration tests
npm run test:integration

# Run E2E tests
npm run test:e2e

# Check test coverage
npm test -- --coverage
```

**יש לבדוק ידנית את דוגמאות Python:**
```bash
# Module08 samples
python samples/01/chat_quickstart.py "Test prompt"
python samples/04/chainlit_rag.py
python samples/09/multi_agent_system.py

# Workshop samples
cd Workshop/samples/session01
python chat_bootstrap.py "Test prompt"

# Use Workshop validation tools
cd Workshop/scripts
python validate_samples.py  # Validate syntax and imports
python test_samples.py      # Run smoke tests
```

## הנחיות לסגנון קוד

### תוכן Markdown

- השתמשו בהיררכיית כותרות עקבית (# עבור כותרת, ## עבור מקטעים ראשיים, ### עבור תת-מקטעים)
- כללו בלוקי קוד עם ציון שפת תכנות: ```python, ```bash, ```javascript
- הקפידו על עיצוב עקבי עם הקיים בטבלאות, ברשימות ובטקסט מודגש
- שמרו על שורות קריאות (שאפו ל- ~80-100 תווים, אך אין זו דרישה נוקשה)
- השתמשו בקישורים יחסיים להפניות פנימיות

### סגנון קוד Python

- פעלו לפי מוסכמות PEP 8
- השתמשו ברמזי טיפוסים במקומות המתאימים
- כללו docstrings עבור פונקציות ומחלקות
- השתמשו בשמות משמעותיים למשתנים
- שמרו על פונקציות ממוקדות ותמציתיות

### JavaScript/סגנון קוד Node.js

```bash
# Electron sample follows ESLint configuration
cd Module08/samples/08
npm run lint        # Check for style issues
npm run lint:fix    # Auto-fix style issues
npm run format      # Format with Prettier
```

**מוסכמות מרכזיות:**
- תצורת ESLint כלולה בדוגמה 08
- השתמשו ב-Prettier לעיצוב קוד
- השתמשו בתחביר מודרני של ES6 ומעלה
- פעלו לפי הדפוסים הקיימים בבסיס הקוד

## הנחיות לבקשות משיכה

### תהליך התרומה

1. **צרו fork למאגר** וצורו ממנו ענף חדש על בסיס `main`
2. **בצעו את השינויים** בהתאם להנחיות סגנון הקוד
3. **בדקו ביסודיות** לפי הוראות הבדיקה שלעיל
4. **בצעו commit עם הודעות ברורות** לפי פורמט Conventional Commits
5. **דחפו את השינויים ל-fork שלכם** וצרו בקשת משיכה
6. **השיבו למשוב** מהמתחזקים במהלך הסקירה

### מוסכמות למתן שמות לענפים

- `feature/<module>-<description>` - עבור תכונות או תוכן חדשים
- `fix/<module>-<description>` - עבור תיקוני באגים
- `docs/<description>` - עבור שיפורים בתיעוד
- `refactor/<description>` - עבור ארגון מחדש של קוד

### פורמט הודעות commit

פעלו לפי [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(<scope>): <description>

[optional body]

[optional footer]
```

**דוגמאות:**
```
feat(Module08): add intent-based routing notebook
docs(AGENTS): update Foundry Local setup instructions
fix(samples/08): resolve Electron build issue
```

### פורמט כותרת
```
[ModuleXX] Brief description of change
```
או
```
[Module08/samples/XX] Description for sample changes
```

### כללי התנהגות

כל התורמים חייבים לפעול לפי [כללי ההתנהגות של Microsoft למקורות פתוחים](https://opensource.microsoft.com/codeofconduct/). אנא עיינו ב- [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) לפני התרומה.

### לפני שליחת התרומה

**לשינויים בתוכן:**
- הציגו בתצוגה מקדימה את כל קובצי Markdown ששונו
- ודאו שהקישורים והתמונות פועלים
- בדקו שגיאות כתיב ודקדוק

**לשינויים בקוד לדוגמה (Module08/דוגמאות/08):**
```bash
npm run lint
npm test
```

**לשינויים בדוגמאות Python:**
- בדקו שהדוגמה פועלת בהצלחה
- ודאו שטיפול השגיאות פועל
- בדקו תאימות ל-Foundry Local

### תהליך הסקירה

- שינויים בתוכן חינוכי נסקרים מבחינת דיוק ובהירות
- דוגמאות קוד נבדקות מבחינת תפקוד
- עדכוני תרגום מטופלים אוטומטית באמצעות GitHub Actions

## מערכת התרגום

**חשוב:** המאגר הזה משתמש בתרגום אוטומטי באמצעות GitHub Actions.

- התרגומים נמצאים בתיקיית `/translations/` הספרייה (יותר מ-50 שפות)
- אוטומטי באמצעות תהליך העבודה `co-op-translator.yml` workflow
- **אין לערוך ידנית את קובצי התרגום** - הם יוחלפו
- ערכו רק את קובצי המקור באנגלית בתיקיות הבסיס והמודולים
- התרגומים נוצרים אוטומטית בעת דחיפה לענף `main` ענף

## שילוב Foundry Local

רוב הדוגמאות של Module08 דורשות ש-Foundry Local יפעל.

### התקנה והגדרה

**התקינו את Foundry Local:**
```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**התקינו את Python SDK:**
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### הפעלת Foundry Local
```bash
# Start the runtime and run a small model from the current catalog
foundry run qwen3-0.6b

# Check service status
foundry server status

# List available models
foundry model list
```

### שימוש ב-SDK (Python)
```python
from foundry_local_sdk import (
    ChatSession,
    Configuration,
    FoundryLocalManager,
    MessageItem,
    Request,
    TextItem,
)

FoundryLocalManager.initialize(Configuration(app_name="EdgeAIForBeginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen3-0.6b")
if model is None:
    raise RuntimeError("The qwen3-0.6b alias is not available in this catalog.")
model.download()
model.load()

with ChatSession(model) as session:
    with Request().add_item(MessageItem.user("Hello!")) as request:
        with session.process_request(request) as response:
            for item in response:
                if isinstance(item, TextItem):
                    print(item.text)

model.unload()
manager.close()
```

### אימות הפעולה של Foundry Local
```bash
# Service status and endpoint
foundry server status

# List loaded models (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models

# Note: Port is displayed when running 'foundry server status'
```

### משתני סביבה עבור דוגמאות

רוב הדוגמאות משתמשות במשתני הסביבה הבאים:
```bash
# Foundry Local configuration
# Model alias used by the local samples
set MODEL=qwen3-0.6b
# The in-process SDK does not require an API key. HTTP samples may use a
# placeholder key when they explicitly start the optional local web service.
set API_KEY=none

# Optional HTTP endpoint (only for samples using the web service).
# Replace PORT with the port reported by the running service.
set BASE_URL=http://localhost:PORT

# Microsoft Foundry project clients use this endpoint with Microsoft Entra ID.
set FOUNDRY_PROJECT_ENDPOINT=https://your-resource.services.ai.azure.com/api/projects/your-project

# OpenAI-compatible Microsoft Foundry endpoints accept a key or bearer token.
set AZURE_INFERENCE_CREDENTIAL=your-key-or-token
```

**הערה**: Foundry Local SDK 2.5.0 מפעיל הסקה בתוך התהליך כברירת מחדל. דוגמאות המשתמשות ב-HTTP תואם OpenAI חייבות להפעיל במפורש את שירות האינטרנט האופציונלי ולהשתמש בכתובת ה-URL שעליה הוא מדווח. כינויים בקטלוג והווריאנטים הזמינים תלויים בחומרה ועשויים להשתנות עם הזמן. חבילת Python מסווגת כ-Alpha; ה-CLI מוגדר כ-Preview.

## בנייה ופריסה

### פריסת תוכן

המאגר הזה הוא בעיקר תיעוד — אין צורך בתהליך בנייה עבור התוכן.

### בניית יישומים לדוגמה

**יישום Electron (Module08/דוגמאות/08):**
```bash
cd Module08/samples/08

# Development build
npm run dev

# Production build
npm run build

# Create Windows installer
npm run dist

# Create portable executable
npm run pack
```

**דוגמאות Python:**
אין צורך בתהליך בנייה — מפעילים את הדוגמאות ישירות באמצעות מפרש Python.

## בעיות נפוצות ופתרון בעיות

> **טיפ**: בדקו את [בעיות ב-GitHub](https://github.com/microsoft/edgeai-for-beginners/issues) כדי למצוא בעיות ידועות ופתרונות.

### בעיות קריטיות (חוסם)

#### Foundry Local אינו פועל
**בעיה:** הדוגמאות נכשלות עם שגיאות חיבור

**פתרון:**
```bash
# Check if service is running
foundry server status

# Start service with a model
foundry run qwen3-0.6b

# Or explicitly start service
foundry server start

# List loaded models
foundry model list

# Verify via REST API (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models
```

### בעיות נפוצות (בינוני)

#### בעיות בסביבה וירטואלית של Python
**בעיה:** שגיאות בייבוא מודולים

**פתרון:**
```bash
# Ensure virtual environment is activated
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

#### בעיות בבניית Electron
**בעיה:** כשל בהפעלת npm install או בבנייה

**פתרון:**
```bash
cd Module08/samples/08
# Clean install
npm run clean
rm -rf node_modules package-lock.json
npm install
```

### בעיות בתהליך העבודה (קל)

#### התנגשויות בתהליך התרגום
**בעיה:** בקשת המשיכה של התרגום מתנגשת עם השינויים שלכם

**פתרון:**
- ערכו רק את קובצי המקור באנגלית
- הניחו לתהליך העבודה האוטומטי של התרגום לטפל בתרגומים
- במקרה של התנגשויות, מזגו את `main` לענף שלכם לאחר מיזוג התרגומים

#### כשלים בהורדת מודלים
**בעיה:** Foundry Local נכשל בהורדת מודלים

**פתרון:**
```bash
# Check internet connectivity
# Clear model cache and retry
foundry cache remove <model-alias>
foundry run <model-alias>

# Check available disk space (models can be 2-16GB)
# Verify firewall settings allow downloads
```

## משאבים נוספים

### מסלולי למידה
- **מסלול למתחילים:** מודולים 01-02 (7-9 שעות)
- **מסלול ביניים:** מודולים 03-04 (9-11 שעות)
- **מסלול מתקדם:** מודולים 05-07 (12-15 שעות)
- **מסלול למומחים:** מודול 08 (8-10 שעות)
- **סדנה מעשית:** חומרי הסדנה (6-8 שעות)

### תוכן מרכזי לפי מודול
- **Module01:** יסודות EdgeAI ומקרי בוחן מהעולם האמיתי
- **Module02:** מודל שפה קטן (SLM) משפחות וארכיטקטורות
- **Module03:** אסטרטגיות פריסה מקומית ובענן
- **Module04:** אופטימיזציה של מודלים באמצעות מסגרות עבודה מרובות (Llama.cpp, Microsoft Olive, OpenVINO, Qualcomm QNN, Apple MLX)
- **Module05:** SLMOps - תפעול בסביבת ייצור
- **Module06:** סוכני AI וקריאות לפונקציות
- **Module07:** מימושים ייחודיים לפלטפורמות
- **Module08:** ערכת הכלים Foundry Local עם 10 דוגמאות מקיפות

### תלויות חיצוניות
- [Microsoft Foundry Local](https://github.com/microsoft/Foundry-Local) - סביבת הרצה מקומית למודלי AI עם API תואם OpenAI
  - [תיעוד](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
  - [SDK ל-Python 2.5.0](https://github.com/microsoft/Foundry-Local/blob/releases/rel-2.5.0/sdk_v2/python/README.md)
  - [SDK ל-JavaScript](https://github.com/microsoft/Foundry-Local/tree/main/sdk/javascript)
- [Llama.cpp](https://github.com/ggml-org/llama.cpp) - מסגרת עבודה לאופטימיזציה
- [Microsoft Olive](https://microsoft.github.io/Olive/) - ערכת כלים לאופטימיזציה של מודלים
- [OpenVINO](https://docs.openvino.ai/) - ערכת הכלים של Intel לאופטימיזציה

## הערות ייחודיות לפרויקט

### יישומי דוגמה של Module08

המאגר כולל 10 יישומי דוגמה מקיפים:

1. **01-REST Chat Quickstart** - שילוב בסיסי של OpenAI SDK
2. **02-OpenAI SDK Integration** - תכונות מתקדמות של SDK
3. **03-Model Discovery & Benchmarking** - כלים להשוואת מודלים
4. **04-Chainlit RAG Application** - יצירה מועצמת באחזור
5. **05-Multi-Agent Orchestration** - תיאום בסיסי בין סוכנים
6. **06-Models-as-Tools Router** - ניתוב מודלים חכם
7. **07-Direct API Client** - שילוב API ברמה נמוכה
8. **08-Windows 11 Chat App** - יישום שולחני מקורי של Electron
9. **09-Advanced Multi-Agent System** - תזמור מורכב של סוכנים
10. **10-Foundry Tools Framework** - LangChain/שילוב עם Semantic Kernel

### יישומי דוגמה של הסדנה

הסדנה כוללת 6 מפגשים מדורגים עם מימושים מעשיים:

1. **מפגש 01** - אתחול צ'אט עם שילוב Foundry Local
2. **מפגש 02** - צינור RAG והערכה באמצעות RAGAS
3. **מפגש 03** - השוואת ביצועים של מודלים בקוד פתוח
4. **מפגש 04** - השוואה ובחירה של מודלים
5. **מפגש 05** - מערכות לתזמור של סוכנים מרובים
6. **מפגש 06** - ניתוב מודלים וניהול צינורות עיבוד

כל דוגמה מדגימה היבטים שונים של פיתוח AI בקצה באמצעות Foundry Local.

### שיקולי ביצועים

- מודלי SLM מותאמים לפריסה בקצה (2–16GB RAM)
- הסקה מקומית מספקת זמני תגובה של 50–500ms
- טכניקות קוונטיזציה משיגות הפחתה של 75% בגודל תוך שמירה על 85% מהביצועים
- יכולות שיחה בזמן אמת באמצעות מודלים מקומיים

### אבטחה ופרטיות

- כל העיבוד מתבצע באופן מקומי — נתונים אינם נשלחים לענן
- מתאים ליישומים הרגישים לפרטיות (בתחומי הבריאות והפיננסים)
- עומד בדרישות לריבונות נתונים
- Foundry Local פועל כולו בחומרה מקומית

## קבלת עזרה

### תיעוד

- **ה-README הראשי**: [README.md](README.md) - סקירה כללית של המאגר ומסלולי למידה
- **מדריך לימוד**: [STUDY_GUIDE.md](STUDY_GUIDE.md) - משאבי למידה ולוח זמנים
- **תמיכה**: [SUPPORT.md](SUPPORT.md) - כיצד לקבל עזרה
- **אבטחה**: [SECURITY.md](SECURITY.md) - דיווח על בעיות אבטחה

### תמיכה מהקהילה

- **בעיות ב-GitHub**: [דיווח על באגים או בקשת תכונות](https://github.com/microsoft/edgeai-for-beginners/issues)
- **דיונים ב-GitHub**: [שאילת שאלות ושיתוף רעיונות](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **בעיות ב-Foundry Local**: [בעיות טכניות ב-Foundry Local](https://github.com/microsoft/Foundry-Local/issues)

### יצירת קשר

- **מתחזקים**: ראו את [CODEOWNERS](https://github.com/microsoft/edgeai-for-beginners/blob/main/.github/CODEOWNERS)
- **בעיות אבטחה**: פעלו לפי נוהל הגילוי האחראי שבקובץ [SECURITY.md](SECURITY.md)
- **תמיכה של Microsoft**: לקבלת תמיכה לארגונים, פנו לשירות הלקוחות של Microsoft

### משאבים נוספים

- **Microsoft Learn**: [מסלולי למידה בתחום הבינה המלאכותית ולמידת מכונה](https://learn.microsoft.com/training/browse/?products=ai-services)
- **תיעוד Foundry Local**: [תיעוד רשמי](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
- **דוגמאות מהקהילה**: בדקו את [דיונים ב-GitHub](https://github.com/microsoft/edgeai-for-beginners/discussions) כדי למצוא תרומות מהקהילה

---

**זהו מאגר לימודי המתמקד בהוראת פיתוח AI בקצה. דפוס התרומה העיקרי הוא שיפור התוכן הלימודי והוספת/ושיפור יישומי דוגמה המדגימים מושגים של AI בקצה.**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->