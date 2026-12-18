# מודול 08: התנסות מעשית עם Microsoft Foundry Local — ערכת כלים מלאה למפתחים

## סקירה כללית

[Microsoft Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) מייצג את הדור הבא של פיתוח בינה מלאכותית בקצה, ומספק למפתחים כלים רבי־עוצמה לבנייה, לפריסה ולהרחבה של יישומי בינה מלאכותית באופן מקומי, תוך שמירה על שילוב חלק עם Azure AI Foundry. מודול זה מספק סקירה מקיפה של Foundry Local, מהתקנה ועד פיתוח מתקדם של סוכנים.

**טכנולוגיות מרכזיות:**
- CLI ו-SDK של Microsoft Foundry Local
- שילוב עם Azure AI Foundry
- הסקת מודל במכשיר
- שמירה במטמון ואופטימיזציה של מודלים מקומיים
- ארכיטקטורות מבוססות סוכנים

## יעדי למידה

עם השלמת המודול תוכלו:

- **לשלוט ב-Foundry Local**: להתקין, להגדיר ולבצע אופטימיזציה לפיתוח ב-Windows 11
- **לפרוס מגוון מודלים**: להריץ מודלים של phi, qwen, deepseek ו-GPT באופן מקומי באמצעות פקודות CLI
- **לבנות פתרונות מוכנים לייצור**: ליצור יישומי בינה מלאכותית באמצעות הנדסת פרומפטים מתקדמת ושילוב נתונים
- **לנצל את מערכת הקוד הפתוח**: לשלב מודלים של Hugging Face ותרומות מהקהילה
- **לפתח סוכני בינה מלאכותית**: לבנות סוכנים חכמים עם יכולות עיגון ותזמור
- **להטמיע דפוסים ארגוניים**: ליצור פתרונות בינה מלאכותית מודולריים וניתנים להרחבה לפריסה בסביבת ייצור

## מבנה המפגשים

### [1: תחילת העבודה עם Foundry Local](./01.FoundryLocalSetup.md)
**מיקוד**: התקנה, הגדרת CLI, פריסת מודלים ואופטימיזציה של חומרה

**נושאים מרכזיים**: התקנה מלאה • פקודות CLI • שמירת מודלים במטמון • האצת חומרה • פריסה של מספר מודלים

**דוגמה**: [התחלה מהירה לצ'אט REST](./samples/01/README.md) • [שילוב עם OpenAI SDK](./samples/02/README.md) • [איתור מודלים וביצוע השוואת ביצועים](./samples/03/README.md)

**משך**: 2–3 שעות | **רמה**: מתחילים

---

### [2: בניית פתרונות בינה מלאכותית באמצעות Azure AI Foundry](./02.AzureAIFoundryIntegration.md)
**מיקוד**: הנדסת פרומפטים מתקדמת, שילוב נתונים וקישוריות לענן

**נושאים מרכזיים**: הנדסת פרומפטים • שילוב נתונים • תהליכי עבודה של Azure • אופטימיזציית ביצועים • ניטור

**דוגמה**: [יישום RAG עם Chainlit](./samples/04/README.md)

**משך**: 2–3 שעות | **רמה**: בינוניים

---

### [3: מודלים בקוד פתוח עם Foundry Local](./03.OpenSourceModels.md)
**מיקוד**: שילוב עם Hugging Face, אסטרטגיות BYOM ומודלים מהקהילה

**נושאים מרכזיים**: שילוב עם Hugging Face • הבאת מודל משלכם • תובנות מסדרת Model Mondays • תרומות מהקהילה • בחירת מודלים

**דוגמה**: [תזמור של סוכנים מרובים](./samples/05/README.md)

**משך**: 2–3 שעות | **רמה**: בינוניים

---

### [4: היכרות עם מודלים חדשניים](./04.CuttingEdgeModels.md)
**מיקוד**: LLMs לעומת SLMs, הטמעת EdgeAI והדגמות מתקדמות

**נושאים מרכזיים**: השוואת מודלים • הסקה בקצה לעומת בענן • Phi + ONNX Runtime • יישום RAG עם Chainlit • אופטימיזציה של WebGPU

**דוגמה**: [נתב מודלים ככלים](./samples/06/README.md)

**משך**: 3–4 שעות | **רמה**: מתקדמים

---

### [5: בניית סוכנים מבוססי בינה מלאכותית במהירות](./05.AIPoweredAgents.md)
**מיקוד**: ארכיטקטורות סוכנים, פרומפטים של מערכת, עיגון ותזמור

**נושאים מרכזיים**: דפוסי תכנון סוכנים • הנדסת פרומפטים של מערכת • טכניקות עיגון • מערכות מרובות סוכנים • פריסה בסביבת ייצור

**דוגמה**: [תזמור של סוכנים מרובים](./samples/05/README.md) • [מערכת מתקדמת מרובת סוכנים](./samples/09/README.md)

**משך**: 3–4 שעות | **רמה**: מתקדמים

---

### [6: Foundry Local — מודלים ככלים](./06.ModelsAsTools.md)
**מיקוד**: פתרונות בינה מלאכותית מודולריים, הרחבה ארגונית ודפוסים לסביבת ייצור

**נושאים מרכזיים**: מודלים ככלים • פריסה במכשיר • SDK/שילוב API • ארכיטקטורות ארגוניות • אסטרטגיות הרחבה

**דוגמה**: [נתב מודלים ככלים](./samples/06/README.md) • [מסגרת הכלים של Foundry](./samples/10/README.md)

**משך**: 3–4 שעות | **רמה**: מומחים

---

### [7: דפוסי שילוב ישיר של API](./samples/07/README.md)
**מיקוד**: שילוב REST API ישיר ללא תלות ב-SDK, לקבלת שליטה מרבית

**נושאים מרכזיים**: מימוש לקוח HTTP • אימות מותאם אישית • ניטור תקינות מודלים • תגובות בזרימה • טיפול בשגיאות בסביבת ייצור

**דוגמה**: [לקוח API ישיר](./samples/07/README.md)

**משך**: 2–3 שעות | **רמה**: בינוניים

---

### [8: יישום צ'אט מקורי ל-Windows 11](./samples/08/README.md)
**מיקוד**: בניית יישומי צ'אט מודרניים ומקוריים עם שילוב של Foundry Local

**נושאים מרכזיים**: פיתוח באמצעות Electron • מערכת העיצוב Fluent • שילוב מקורי ב-Windows • הזרמה בזמן אמת • תכנון ממשק צ'אט

**דוגמה**: [יישום צ'אט ל-Windows 11](./samples/08/README.md)

**משך**: 3–4 שעות | **רמה**: מתקדמים

---

### [9: תזמור מתקדם של סוכנים מרובים](./samples/09/README.md)
**מיקוד**: תיאום מתוחכם בין סוכנים, האצלת משימות ייעודיות ותהליכי עבודה שיתופיים של בינה מלאכותית

**נושאים מרכזיים**: תיאום סוכנים חכם • דפוסי קריאה לפונקציות • תקשורת בין סוכנים • תזמור תהליכי עבודה • מנגנוני אבטחת איכות

**דוגמה**: [מערכת מתקדמת מרובת סוכנים](./samples/09/README.md)

**משך**: 4–5 שעות | **רמה**: מומחים

---

### [10: Foundry Local כמסגרת כלים](./samples/10/README.md)
**מיקוד**: ארכיטקטורה המעמידה כלים בראש, לשילוב Foundry Local ביישומים ובמסגרות קיימים

**נושאים מרכזיים**: שילוב עם LangChain • פונקציות של Semantic Kernel • מסגרות REST API • כלי CLI • שילוב עם Jupyter • דפוסי פריסה בסביבת ייצור

**דוגמה**: [מסגרת הכלים של Foundry](./samples/10/README.md)

**משך**: 4–5 שעות | **רמה**: מומחים

## דרישות קדם

כברירת מחדל, Foundry Local מקצה יציאה דינמית. דוגמאות Python המשתמשות ב-
מתחילות את שירות ה-HTTP האופציונלי וקוראות את כתובת ה-URL שלו מתוך `manager.urls`; לקוחות חיצוניים
עשויים להזדקק ליציאה המוצגת על ידי `foundry server status`.

### דרישות מערכת
- **מערכת הפעלה**: Windows 11 (גרסה 22H2 ואילך)
- **זיכרון**: 16GB RAM (מומלץ 32GB עבור מודלים גדולים יותר)
- **אחסון**: 50GB של שטח פנוי לשמירת מודלים במטמון
- **חומרה**: מומלץ מכשיר המצויד ב-NPU (מחשב Copilot+); GPU אופציונלי
- **רשת**: חיבור אינטרנט מהיר להורדה הראשונית של מודלים

### סביבת פיתוח
- Visual Studio Code עם ההרחבה AI Toolkit
- Python 3.11–3.13 ו-pip (תואמים לדרישות המשותפות של Module08)
- Git לניהול גרסאות
- PowerShell או שורת הפקודה
- Azure CLI (אופציונלי לשילוב עם הענן)

### ידע מקדים
- הבנה בסיסית של בינה מלאכותית/מושגי ML
- היכרות עם שורת הפקודה
- יסודות תכנות ב-Python
- מושגי REST API
- ידע בסיסי בפרומפטים ובהסקת מודלים

## לוח זמנים של המודול

**הערכת משך כוללת של הסעיפים**: 28–38 שעות בחיבור הערכות המשך של כל עשרת הסעיפים. כמה סעיפים משתמשים מחדש באותן דוגמאות, ולכן הסכום הזה אינו מייצג את הזמן הנדרש להשלמת כל דוגמה ייחודית פעם אחת.

| מפגש | תחום מיקוד | דוגמאות | משך | מורכבות |
|---------|------------|---------|------|------------|
|  1 | התקנה ויסודות | 01, 02, 03 | 2–3 שעות | מתחילים |
|  2 | פתרונות בינה מלאכותית | 04 | 2–3 שעות | בינוניים |
|  3 | קוד פתוח | 05 | 2–3 שעות | בינוניים |
|  4 | מודלים מתקדמים | 06 | 3–4 שעות | מתקדמים |
|  5 | סוכני בינה מלאכותית | 05, 09 | 3–4 שעות | מתקדמים |
|  6 | כלים ארגוניים | 06, 10 | 3–4 שעות | מומחים |
|  7 | שילוב ישיר של API | 07 | 2–3 שעות | בינוניים |
|  8 | יישום צ'אט ל-Windows 11 | 08 | 3–4 שעות | מתקדמים |
|  9 | סוכנים מרובים מתקדמים | 09 | 4–5 שעות | מומחים |
| 10 | מסגרת כלים | 10 | 4–5 שעות | מומחים |

## משאבים מרכזיים

**תיעוד רשמי:**
- [GitHub של Microsoft Foundry Local](https://github.com/microsoft/Foundry-Local) - קוד מקור ודוגמאות רשמיות
- [תיעוד Azure AI Foundry](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/) - מדריך מלא להתקנה ולשימוש
- [סדרת Model Mondays](https://aka.ms/model-mondays) - סקירות שבועיות של מודלים והדרכות

**קהילה ותמיכה:**
- [דיונים על Foundry Local](https://github.com/microsoft/Foundry-Local/discussions) - שאלות ותשובות מהקהילה ובקשות להוספת תכונות
- [קהילת מפתחי הבינה המלאכותית של Microsoft](https://techcommunity.microsoft.com/category/artificialintelligence) - החדשות האחרונות והשיטות המומלצות

## תוצרי למידה

עם השלמת המודול, תהיו מצוידים ביכולת:

### שליטה טכנית
- **לפרוס ולנהל**: התקנות של Foundry Local בסביבות פיתוח וייצור
- **לשלב מודלים**: לעבוד בצורה חלקה עם מגוון משפחות מודלים של Microsoft, Hugging Face והקהילה
- **לבנות יישומים**: ליצור יישומי בינה מלאכותית מוכנים לייצור עם תכונות מתקדמות ואופטימיזציות
- **לפתח סוכנים**: להטמיע סוכני בינה מלאכותית מתוחכמים עם עיגון, הסקה ושילוב כלים

### הבנה אסטרטגית
- **החלטות ארכיטקטוניות**: לבחור באופן מושכל בין פריסה מקומית לפריסה בענן
- **אופטימיזציית ביצועים**: לבצע אופטימיזציה לביצועי ההסקה בתצורות חומרה שונות
- **הרחבה ארגונית**: לתכנן יישומים שניתנים להרחבה מאבות־טיפוס מקומיים ועד לפריסות ארגוניות
- **פרטיות ואבטחה**: להטמיע פתרונות בינה מלאכותית השומרים על פרטיות באמצעות הסקה מקומית

### יכולות חדשנות
- **יצירת אב־טיפוס מהירה**: לבנות ולבדוק במהירות רעיונות ליישומי בינה מלאכותית בכל עשרת דפוסי הדוגמאות
- **שילוב בקהילה**: לנצל מודלים בקוד פתוח ולתרום למערכת האקולוגית
- **דפוסים מתקדמים**: להטמיע דפוסים חדשניים של בינה מלאכותית, כולל RAG, סוכנים ושילוב כלים
- **שליטה במסגרות עבודה**: שילוב ברמת מומחה עם LangChain, Semantic Kernel, Chainlit ו-Electron
- **פריסה בסביבת ייצור**: לפרוס פתרונות בינה מלאכותית ניתנים להרחבה, מאבות־טיפוס מקומיים ועד למערכות ארגוניות
- **פיתוח מוכן לעתיד**: לבנות יישומים המוכנים לטכנולוגיות ולדפוסים מתפתחים בתחום הבינה המלאכותית

## תחילת העבודה

1. **הגדרת הסביבה**: לוודא שברשותכם Windows 11 וחומרה מומלצת (ראו את דרישות הקדם)
2. **התקנת Foundry Local**: לעקוב אחר מפגש 1 לקבלת הוראות מלאות להתקנה ולהגדרה
3. **להריץ את דוגמה 01**: להתחיל בשילוב בסיסי של REST API כדי לוודא שההגדרה תקינה
4. **להתקדם בין הדוגמאות**: להשלים את הדוגמאות 01–10 לשליטה מקיפה

## מדדי הצלחה

עקבו אחר ההתקדמות שלכם בכל עשר הדוגמאות המקיפות:

### רמת יסודות (דוגמאות 01–03)
- [ ] להתקין ולהגדיר בהצלחה את Foundry Local
- [ ] להשלים שילוב של REST API (דוגמה 01)
- [ ] להטמיע תאימות ל-OpenAI SDK (דוגמה 02)
- [ ] לאתר מודלים ולבצע השוואת ביצועים (דוגמה 03)

### רמת יישומים (דוגמאות 04–06)
- [ ] לפרוס ולהריץ לפחות ארבע משפחות מודלים שונות
- [ ] לבנות יישום צ'אט RAG פעיל (דוגמה 04)
- [ ] ליצור מערכת לתזמור סוכנים מרובים (דוגמה 05)
- [ ] להטמיע ניתוב חכם של מודלים (דוגמה 06)

### רמת שילוב מתקדמת (דוגמאות 07–10)
- [ ] לבנות לקוח API מוכן לייצור (דוגמה 07)
- [ ] לפתח יישום צ'אט מקורי ל-Windows 11 (דוגמה 08)
- [ ] להטמיע מערכת מתקדמת מרובת סוכנים (דוגמה 09)
- [ ] ליצור מסגרת כלים מקיפה (דוגמה 10)

### מדדי שליטה
- [ ] להריץ בהצלחה את כל עשר הדוגמאות ללא שגיאות
- [ ] להתאים אישית לפחות שלוש דוגמאות לצרכים ייעודיים
- [ ] לפרוס לפחות שתי דוגמאות בסביבות הדומות לסביבת ייצור
- [ ] לתרום שיפורים או הרחבות לקוד הדוגמאות
- [ ] לשלב דפוסים של Foundry Local בפרויקטים אישיים/ומקצועיים

## מדריך התחלה מהירה — כל עשר הדוגמאות

### הגדרת הסביבה (נדרש עבור כל הדוגמאות)

```powershell
# 1. Clone and navigate to Module08
cd Module08

# 2. Create Python virtual environment
py -m venv .venv
.\.venv\Scripts\activate

# 3. Install base dependencies
pip install -r requirements.txt

# 4. Install Foundry Local (if not already installed)
winget install Microsoft.FoundryLocal

# 5. Verify Foundry Local and its catalog
foundry --version
foundry model ls
```

### דוגמאות יסוד מרכזיות (01-06)

**דוגמה 01: התחלה מהירה לצ'אט REST**
```powershell
# The SDK downloads/loads its catalog model and starts the optional HTTP service.
python samples/01/chat_quickstart.py
```

**דוגמה 02: שילוב עם OpenAI SDK**
```powershell
# Run SDK demo
python samples/02/sdk_quickstart.py
```

**דוגמה 03: איתור מודלים והשוואת ביצועים**
```powershell
# Run comprehensive model testing
samples/03/list_and_bench.cmd

# Or run individual components
foundry model ls
foundry run qwen2.5-0.5b
python Workshop/samples/session03/benchmark_oss_models.py
```

**דוגמה 04: יישום RAG עם Chainlit**
```powershell
# Start RAG chat application
chainlit run samples/04/app.py -w
# Opens browser at http://localhost:<port>
```

**דוגמה 05: תזמור של סוכנים מרובים**
```powershell
# Run agent coordinator demo
python -m samples.05.agents.coordinator

# Run specific agent examples
python samples/05/examples/specialists_demo.py
```

**דוגמה 06: נתב מודלים ככלים**
```powershell
# Optional catalog alias overrides
set GENERAL_MODEL=qwen3-0.6b
set CODE_MODEL=qwen2.5-0.5b

# Run intelligent router
python samples/06/router.py "Analyze this Python code for performance issues"
```

### דוגמאות שילוב מתקדמות (07-10)

**דוגמה 07: לקוח API ישיר**
```powershell
# Navigate to sample directory
cd samples/07

# Install additional dependencies
pip install -r requirements.txt

# Run basic API examples
python examples/basic_usage.py

# Try streaming responses
python examples/streaming.py

# Test production patterns
python examples/production.py
```

**דוגמה 08: יישום צ'אט ל-Windows 11**
```powershell
# Navigate to sample directory
cd samples/08

# Install Node.js dependencies
npm install

# Start Electron application
npm start

# Or build for production
npm run build
```

**דוגמה 09: מערכת מתקדמת מרובת סוכנים**
```powershell
# Navigate to sample directory
cd samples/09

# Install agent system dependencies
pip install -r requirements.txt

# Run basic coordination example
python examples/basic_coordination.py

# Try complex workflow
python examples/complex_workflow.py

# Interactive agent demo
python examples/interactive_demo.py
```

**דוגמה 10: מסגרת Foundry Tools**
```powershell
# Navigate to sample directory
cd samples/10

# Install framework dependencies
pip install -r requirements.txt

# Run basic tools demo
python examples/basic_tools.py

# Start REST API server
python examples/rest_api_server.py
# API available at http://localhost:8080

# Try CLI application
python examples/cli_application.py --help

# Launch Jupyter notebook
jupyter notebook examples/jupyter_notebook.ipynb

# Test LangChain integration
python examples/langchain_demo.py
```

### פתרון בעיות נפוצות

**שגיאות חיבור ל-Foundry Local**
```powershell
# Check service status
foundry model ls

# Restart if needed
foundry restart

# Verify endpoint accessibility
curl http://localhost:<port>/v1/models
```

**בעיות בטעינת מודלים**
```powershell
# Inspect catalog aliases with `foundry model ls`; Python SDK samples download
# and load their selected models through their catalog model handles.
```

**בעיות תלות**
```powershell
# Upgrade pip and reinstall
python -m pip install --upgrade pip
pip install -r requirements.txt --force-reinstall

# For Node.js samples
npm cache clean --force
npm install
```

## סיכום

מודול זה מייצג את חזית הפיתוח של בינה מלאכותית בקצה, ומשלב בין הכלים של Microsoft ברמה ארגונית לבין הגמישות והחדשנות של המערכת האקולוגית בקוד פתוח. לאחר שתשלימו את כל 10 הדוגמאות המקיפות ותשלימו את הלמידה של Foundry Local, תהיו בחזית פיתוח יישומי הבינה המלאכותית.

**מסלול למידה מלא:**
- **יסודות** (דוגמאות 01–03): שילוב API וניהול מודלים
- **יישומים** (דוגמאות 04–06): RAG, סוכנים וניתוב חכם 
- **מתקדם** (דוגמאות 07–10): מסגרות ייצור ושילוב ארגוני

לשילוב עם Azure OpenAI (מפגש 2), עיינו בקובצי README של הדוגמאות הרלוונטיות לקבלת מידע על משתני הסביבה הנדרשים והגדרות גרסת ה-API.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->