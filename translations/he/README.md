# EdgeAI למתחילים 


![תמונת שער הקורס](../../translated_images/he/cover.eb18d1b9605d754b.webp)

[![תורמי GitHub](https://img.shields.io/github/contributors/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/graphs/contributors)
[![בעיות GitHub](https://img.shields.io/github/issues/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/issues)
[![בקשות משיכה ב-GitHub](https://img.shields.io/github/issues-pr/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/pulls)
[![בקשות משיכה מתקבלות בברכה](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)

[![מזלגות GitHub](https://img.shields.io/github/forks/microsoft/edgeai-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/edgeai-for-beginners/fork)


[![Discord של Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

בצעו את השלבים הבאים כדי להתחיל להשתמש במשאבים האלה:

1. **צרו מזלג של המאגר**: לחצו על [![מזלגות GitHub](https://img.shields.io/github/forks/microsoft/edgeai-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/edgeai-for-beginners/fork)
2. **שכפלו את המאגר**:   `git clone https://github.com/microsoft/edgeai-for-beginners.git`
3. [**הצטרפו לשרת Discord של Azure AI Foundry ופגשו מומחים ומפתחים אחרים**](https://discord.com/invite/ByRwuEEgH4)


### 🌐 תמיכה בריבוי שפות

#### תרגומים המתוחזקים באמצעות [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[ערבית](../ar/README.md) | [בנגלית](../bn/README.md) | [בולגרית](../bg/README.md) | [בורמזית (מיאנמר)](../my/README.md) | [סינית (מפושטת)](../zh-CN/README.md) | [סינית (מסורתית, הונג קונג)](../zh-HK/README.md) | [סינית (מסורתית, מקאו)](../zh-MO/README.md) | [סינית (מסורתית, טייוואן)](../zh-TW/README.md) | [קרואטית](../hr/README.md) | [צ'כית](../cs/README.md) | [דנית](../da/README.md) | [הולנדית](../nl/README.md) | [אסטונית](../et/README.md) | [פינית](../fi/README.md) | [צרפתית](../fr/README.md) | [גרמנית](../de/README.md) | [יוונית](../el/README.md) | [עברית](./README.md) | [הינדית](../hi/README.md) | [הונגרית](../hu/README.md) | [אינדונזית](../id/README.md) | [איטלקית](../it/README.md) | [יפנית](../ja/README.md) | [קנאדה](../kn/README.md) | [חמרית](../km/README.md) | [קוריאנית](../ko/README.md) | [ליטאית](../lt/README.md) | [מלאית](../ms/README.md) | [מלאיאלאם](../ml/README.md) | [מראטהית](../mr/README.md) | [נפאלית](../ne/README.md) | [פידג'ין ניגרי](../pcm/README.md) | [נורווגית](../no/README.md) | [פרסית (פארסי)](../fa/README.md) | [פולנית](../pl/README.md) | [פורטוגזית (ברזיל)](../pt-BR/README.md) | [פורטוגזית (פורטוגל)](../pt-PT/README.md) | [פנג'אבית (גורמוקהי)](../pa/README.md) | [רומנית](../ro/README.md) | [רוסית](../ru/README.md) | [סרבית (קירילית)](../sr/README.md) | [סלובקית](../sk/README.md) | [סלובנית](../sl/README.md) | [ספרדית](../es/README.md) | [סוואהילית](../sw/README.md) | [שוודית](../sv/README.md) | [טגלוג (פיליפינית)](../tl/README.md) | [טמילית](../ta/README.md) | [טלוגו](../te/README.md) | [תאית](../th/README.md) | [טורקית](../tr/README.md) | [אוקראינית](../uk/README.md) | [אורדו](../ur/README.md) | [וייטנאמית](../vi/README.md)

> **מעדיפים לשכפל את המאגר באופן מקומי??**
>
> המאגר הזה כולל תרגומים ליותר מ-50 שפות, דבר שמגדיל משמעותית את גודל ההורדה. כדי לשכפל את המאגר ללא התרגומים, השתמשו ב-sparse checkout:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/edgeai-for-beginners.git
> cd edgeai-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/edgeai-for-beginners.git
> cd edgeai-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> כך תקבלו את כל הדרוש להשלמת הקורס, בהורדה מהירה בהרבה.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

**אם תרצו לתמוך בשפות תרגום נוספות, הן מופיעות [כאן](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md)**
## מבוא

ברוכים הבאים ל- **EdgeAI למתחילים** – המסע המקיף שלכם אל העולם המשתנה של בינה מלאכותית בקצה. הקורס הזה מגשר בין היכולות העוצמתיות של AI לבין פריסה מעשית בעולם האמיתי במכשירי קצה, ומאפשר לכם לרתום את הפוטנציאל של AI ישירות במקום שבו הנתונים נוצרים ונדרשות החלטות.

### מה תלמדו

הקורס יוביל אתכם מהמושגים הבסיסיים ועד למימושים המוכנים לסביבת ייצור, ויכסה את הנושאים הבאים:
- **מודלי שפה קטנים (SLMs)** הממוטבים לפריסה בקצה
- **מיטוב המותאם לחומרה** במגוון פלטפורמות
- **הסקה בזמן אמת** עם יכולות לשמירה על הפרטיות
- **פריסה בסביבת ייצור** אסטרטגיות ליישומים ארגוניים

### למה EdgeAI חשוב

בינה מלאכותית בקצה מייצגת שינוי גישה הנותן מענה לאתגרים מודרניים מרכזיים:
- **פרטיות ואבטחה**: עיבוד נתונים רגישים באופן מקומי, ללא חשיפתם לענן
- **ביצועים בזמן אמת**: ביטול השהיית הרשת ביישומים הרגישים לזמן
- **יעילות בעלויות**: צמצום עלויות רוחב הפס ומחשוב הענן
- **פעילות עמידה**: שמירה על תפקוד גם בעת השבתות רשת
- **עמידה בדרישות רגולטוריות**: עמידה בדרישות לריבונות נתונים

### בינה מלאכותית בקצה

בינה מלאכותית בקצה מתייחסת להרצה מקומית של אלגוריתמים של AI ומודלי שפה על חומרה, בקרבת המקום שבו הנתונים נוצרים, ללא הסתמכות על משאבי ענן לצורך הסקה. היא מפחיתה השהיה, משפרת את הפרטיות ומאפשרת קבלת החלטות בזמן אמת.

### עקרונות מרכזיים:
- **הסקה במכשיר**: מודלי AI פועלים במכשירי קצה (טלפונים, נתבים, מיקרו-בקרים ומחשבים תעשייתיים)
- **יכולת עבודה במצב לא מקוון**: פונקציונליות ללא חיבור אינטרנט קבוע
- **השהיה נמוכה**: תגובות מיידיות המתאימות למערכות בזמן אמת
- **ריבונות נתונים**: שמירת נתונים רגישים באופן מקומי, לשיפור האבטחה והעמידה בדרישות

### מודלי שפה קטנים (SLMs)

SLMs כמו Phi-4, Mistral-7B ו-Gemma הם גרסאות ממוטבות של LLMs גדולים יותר — שאומנו או זוקקו עבור:
- **טביעת זיכרון מצומצמת**: שימוש יעיל בזיכרון המוגבל של מכשירי קצה
- **דרישות חישוב נמוכות יותר**: מיטוב לביצועים של CPU ו-GPU בקצה
- **זמני הפעלה מהירים יותר**: אתחול מהיר ליישומים תגובתיים

הם מאפשרים יכולות NLP מתקדמות תוך עמידה במגבלות של:
- **מערכות משובצות**: מכשירי IoT ובקרים תעשייתיים
- **מכשירים ניידים**: טלפונים חכמים וטאבלטים עם יכולות עבודה לא מקוונת
- **מכשירי IoT**: חיישנים ומכשירים חכמים בעלי משאבים מוגבלים
- **שרתי קצה**: יחידות עיבוד מקומיות עם משאבי GPU מוגבלים
- **מחשבים אישיים**: תרחישי פריסה במחשבים שולחניים וניידים

## מודולי הקורס וניווט

| מודול | נושא | תחום מיקוד | תוכן מרכזי | רמה | משך |
|--------|-------|------------|-------------|--------|----------|
| [📖 00 ](./introduction.md) | [מבוא ל-EdgeAI](./introduction.md) | יסודות והקשר | סקירה כללית של EdgeAI • יישומים בתעשייה • מבוא ל-SLM • מטרות הלמידה | מתחילים | 1–2 שעות |
| [📚 01](../../Module01) | [יסודות EdgeAI](./Module01/README.md) | השוואה בין AI בענן ל-AI בקצה | יסודות EdgeAI • מקרי בוחן מהעולם האמיתי • מדריך למימוש • פריסה בקצה | מתחילים | 3–4 שעות |
| [🧠 02](../../Module02) | [יסודות מודלי SLM](./Module02/README.md) | משפחות מודלים וארכיטקטורה | משפחת Phi • משפחת Qwen • משפחת Gemma • BitNET • μModel • Phi-Silica | מתחילים | 4–5 שעות |
| [🚀 03](../../Module03) | [תרגול פריסת SLM](./Module03/README.md) | פריסה מקומית ובענן | למידה מתקדמת • סביבה מקומית • פריסה בענן | ביניים | 4–5 שעות |
| [⚙️ 04](../../Module04) | [ערכת כלים למיטוב מודלים](./Module04/README.md) | מיטוב חוצה פלטפורמות | מבוא • Llama.cpp • Microsoft Olive • OpenVINO • Apple MLX • סינתזת תהליכי עבודה | ביניים | 5–6 שעות |
| [🔧 05](../../Module05) | [SLMOps בסביבת ייצור](./Module05/README.md) | תפעול בסביבת ייצור | מבוא ל-SLMOps • זיקוק מודלים • כוונון עדין • פריסה בסביבת ייצור | מתקדמים | 5–6 שעות |
| [🤖 06](../../Module06) | [סוכני AI וקריאות לפונקציות](./Module06/README.md) | מסגרות עבודה לסוכנים ו-MCP | מבוא לסוכנים • קריאות לפונקציות • פרוטוקול הקשר מודל | מתקדמים | 4–5 שעות |
| [💻 07](../../Module07) | [מימוש בפלטפורמות](./Module07/README.md) | דוגמאות חוצות פלטפורמות | ערכת כלים ל-AI • Foundry Local • פיתוח ב-Windows | מתקדמים | 3–4 שעות |
| [🏭 08](../../Module08) | [ערכת הכלים Foundry Local](./Module08/README.md) | דוגמאות מוכנות לסביבת ייצור | יישומים לדוגמה (ראו פרטים בהמשך) | מומחים | משתנה; ראו הערכות בסעיף |

### 🏭 **מודול 08: יישומים לדוגמה**

- [01: התחלה מהירה עם REST Chat](./Module08/samples/01/README.md)
- [02: שילוב OpenAI SDK](./Module08/samples/02/README.md)
- [03: גילוי מודלים והשוואת ביצועים](./Module08/samples/03/README.md)
- [04: יישום RAG עם Chainlit](./Module08/samples/04/README.md)
- [05: תזמור של כמה סוכנים](./Module08/samples/05/README.md)
- [06: נתב מודלים ככלים](./Module08/samples/06/README.md)
- [07: לקוח API ישיר](./Module08/samples/07/README.md)
- [08: יישום צ'אט ל-Windows 11](./Module08/samples/08/README.md)
- [09: מערכת מתקדמת מרובת סוכנים](./Module08/samples/09/README.md)
- [10: מסגרת Foundry Tools](./Module08/samples/10/README.md)

### 🎓 **סדנה: מסלול למידה מעשי**

חומרי סדנה מעשיים ומקיפים הכוללים מימושים מוכנים לסביבת ייצור:

- **[מדריך הסדנה](./Workshop/Readme.md)** - יעדי למידה מלאים, תוצאות וניווט במשאבים
- **דוגמאות Python** (6 מפגשים) - מעודכן בשיטות עבודה מומלצות, טיפול בשגיאות ותיעוד מקיף
- **מחברות Jupyter** (8 אינטראקטיביות) - מדריכים שלב אחר שלב עם מדדי ביצועים וניטור ביצועים
- **מדריכי מפגשים** - מדריכי Markdown מפורטים לכל מפגש בסדנה
- **כלי אימות** - סקריפטים לאימות איכות הקוד ולהרצת בדיקות עשן

**מה תבנו:**
- יישומי צ'אט AI מקומיים עם תמיכה בהזרמת נתונים
- צינורות RAG עם הערכת איכות (RAGAS)
- כלים להשוואה ולהערכת ביצועים של כמה מודלים
- מערכות לתזמור של כמה סוכנים
- ניתוב מודלים חכם עם בחירה מבוססת משימות

### 🎙️ **סדנה לסוכנים: התנסות מעשית – אולפן הפודקאסטים של AI**

בנו מאפס צינור הפקה לפודקאסטים המבוסס על AI! בסדנה המעמיקה הזו תלמדו ליצור מערכת שלמה מרובת סוכנים, ההופכת רעיונות לפרקי פודקאסט מקצועיים.

**[🎬 התחילו את סדנת אולפן הפודקאסטים של AI](./WorkshopForAgentic/README.md)**

**המשימה שלכם**: השיקו את "Future Bytes" — פודקאסט טכנולוגי המופעל כולו באמצעות סוכני AI שתבנו בעצמכם. ללא תלות בענן וללא עלויות API — הכול פועל מקומית במחשב שלכם.

**מה מייחד את הסדנה:**
- **🤖 תזמור אמיתי של כמה סוכנים** - בנו סוכני AI ייעודיים שיבצעו מחקר, כתיבה והפקת שמע
- **🎯 צינור הפקה מלא** - מבחירת הנושא ועד להפקת קובץ השמע הסופי של הפודקאסט
- **💻 פריסה מקומית מלאה** - שימוש ב-Ollama ובמודלים מקומיים (Qwen-3-8B) לשמירה מלאה על הפרטיות והשליטה
- **🎤 שילוב המרת טקסט לדיבור** - הופכים תסריטים לשיחות טבעיות עם כמה דוברים
- **✋ תהליכי עבודה עם מעורבות אנושית** - שלבי אישור מבטיחים איכות תוך שמירה על אוטומציה

**מסע למידה בשלוש מערכות:**

| מערכה | מיקוד | מיומנויות מרכזיות | משך |
|-----|-------|------------|----------|
| **[מערכה 1: פוגשים את עוזרי הבינה המלאכותית שלכם](./WorkshopForAgentic/md/01.BuildAIAgentWithSLM.md)** | בונים את סוכן הבינה המלאכותית הראשון שלכם | שילוב כלים • חיפוש באינטרנט • פתרון בעיות • חשיבה מבוססת סוכנים | 2–3 שעות |
| **[מערכה 2: מרכיבים את צוות ההפקה שלכם](./WorkshopForAgentic/md/02.AIAgentOrchestrationAndWorkflows.md)** | מתזמרים כמה סוכנים | תיאום צוות • תהליכי אישור • ממשק DevUI • פיקוח אנושי | 3–4 שעות |
| **[מערכה 3: מפיחים חיים בפודקאסט שלכם](./WorkshopForAgentic/md/03.Multi-SpeakerPodcastGenerationWithVibeVoice.md)** | יוצרים אודיו לפודקאסט | המרת טקסט לדיבור • סינתזה של כמה דוברים • אודיו ארוך • אוטומציה מלאה | 2–3 שעות |

**טכנולוגיות בשימוש:**
- **Microsoft Agent Framework** - תזמור ותיאום של כמה סוכנים
- **Ollama** - סביבת הרצה מקומית למודלים של בינה מלאכותית (אין צורך בענן)
- **Qwen-3-8B** - מודל שפה בקוד פתוח, המותאם למשימות מבוססות סוכנים
- **ממשקי API להמרת טקסט לדיבור** - סינתזה של קולות טבעיים ליצירת פודקאסטים

**תמיכה בחומרה:**
- ✅ **מצב מעבד (CPU)** - פועל בכל מחשב מודרני (מומלץ זיכרון RAM של 8GB ומעלה)
- 🚀 **האצת GPU** - הסקה מהירה משמעותית עם כרטיסי NVIDIA/וכרטיסי AMD
- ⚡ **תמיכה ב-NPU** - האצה באמצעות יחידת עיבוד עצבית מהדור הבא

**מתאים במיוחד עבור:**
- מפתחים הלומדים על מערכות בינה מלאכותית מרובות סוכנים
- כל מי שמתעניין באוטומציה של בינה מלאכותית ובתהליכי עבודה
- יוצרי תוכן שבוחנים הפקה בסיוע בינה מלאכותית
- סטודנטים הלומדים דפוסי תזמור מעשיים של בינה מלאכותית

**התחילו לבנות**: [🎙️ סדנת סטודיו הפודקאסטים של הבינה המלאכותית →](./WorkshopForAgentic/README.md)

### 📊 **סיכום מסלול הלמידה**
- **מסלול למתחילים**: מודולים 01–02, העוסקים ביסודות Edge AI ובמשפחות של מודלי SLM
- **מסלול ביניים**: מודולים 03–04, העוסקים בפריסה מקומית ובענן ובאופטימיזציה של מודלים
- **מסלול למתקדמים**: מודולים 05–07, העוסקים ב-SLMOps, בסוכני בינה מלאכותית ובהטמעת פלטפורמות
- **מסלול למומחים**: מודול 08, ובו עשר דוגמאות של Foundry Local

## מה תבנו

### 🎯 יכולות ליבה
- **ארכיטקטורת Edge AI**: תכנון מערכות בינה מלאכותית מקומיות תחילה, עם שילוב ענן
- **אופטימיזציה של מודלים**: כימות ודחיסה של מודלים לפריסה בקצה, ולאחר מכן מדידת האיכות והביצועים במכשיר היעד
- **פריסה במספר פלטפורמות**: מערכות Windows, מכשירים ניידים, מערכות משובצות ומערכות היברידיות של ענן וקצה
- **תפעול בסביבת ייצור**: ניטור, הרחבה ותחזוקה של בינה מלאכותית בקצה בסביבת ייצור

### 🏗️ פרויקטים מעשיים
- **אפליקציות צ'אט של Foundry Local**: אפליקציה מקורית ל-Windows 11 עם אפשרות להחליף מודלים
- **מערכות מרובות סוכנים**: מתאם עם סוכנים מומחים לתהליכי עבודה מורכבים  
- **אפליקציות RAG**: עיבוד מסמכים מקומי עם חיפוש וקטורי
- **נתבי מודלים**: בחירה חכמה בין מודלים על סמך ניתוח המשימה
- **מסגרות API**: לקוחות מוכנים לסביבת ייצור, עם הזרמת נתונים וניטור תקינות
- **כלים חוצי פלטפורמות**: LangChain/דפוסי שילוב של Semantic Kernel

### 🏢 יישומים בתעשייה
**ייצור** • **בריאות** • **כלי רכב אוטונומיים** • **ערים חכמות** • **אפליקציות למכשירים ניידים**

## התחלה מהירה

**מסלול למידה מומלץ** (הזמן תלוי במודולים, בדוגמאות ובתרגילים שתבחרו):

0. **📖 מבוא** ([Introduction.md](./introduction.md)): יסודות EdgeAI + הקשר תעשייתי + מסגרת למידה
1. **📚 יסודות** (מודולים 01–02): מושגי EdgeAI + משפחות של מודלי SLM
2. **⚙אופטימיזציה** (מודולים 03–04): פריסה + מסגרות לכימות  
3. **🚀 סביבת ייצור** (מודולים 05–06): SLMOps + סוכני בינה מלאכותית + קריאה לפונקציות
4. **💻 הטמעה** (מודולים 07–08): דוגמאות לפלטפורמה + ערכת הכלים Foundry Local

כל מודול כולל תיאוריה, תרגילים מעשיים ודוגמאות קוד המוכנות לסביבת ייצור.

## השפעה על הקריירה

**תפקידים טכניים**: ארכיטקט פתרונות EdgeAI • מהנדס למידת מכונה (בקצה) • מפתח בינה מלאכותית ל-IoT • מפתח בינה מלאכותית למכשירים ניידים

**מגזרים בתעשייה**: תעשייה 4.0 • טכנולוגיות בריאות • מערכות אוטונומיות • טכנולוגיה פיננסית • מוצרי אלקטרוניקה לצרכן

**פרויקטים לתיק עבודות**: מערכות מרובות סוכנים • אפליקציות RAG לסביבת ייצור • פריסה חוצת פלטפורמות • אופטימיזציה של ביצועים

## מבנה המאגר

```
edgeai-for-beginners/
├── 📖 introduction.md  # Foundation: EdgeAI Overview & Learning Framework
├── 📚 Module01-04/     # Fundamentals → SLMs → Deployment → Optimization  
├── 🔧 Module05-06/     # SLMOps → AI Agents → Function Calling
├── 💻 Module07/        # Platform Samples (VS Code, Windows, Jetson, Mobile)
├── 🏭 Module08/        # Foundry Local Toolkit + 10 Comprehensive Samples
│   ├── samples/01-06/  # Foundation: REST, SDK, RAG, Agents, Routing
│   └── samples/07-10/  # Advanced: API Client, Windows App, Enterprise Agents, Tools
├── 🌐 translations/    # Multi-language support (50+ languages)
└── 📋 STUDY_GUIDE.md   # Structured learning paths & time allocation
```

## עיקרי הקורס

✅ **למידה הדרגתית**: תיאוריה → תרגול → פריסה בסביבת ייצור  
✅ **מקרי בוחן אמיתיים**: Microsoft, Japan Airlines, הטמעות בארגונים  
✅ **דוגמאות מעשיות**: 10 דוגמאות של Foundry Local, שישה מפגשי Python בסדנה ושמונה מחברות
✅ **דגש על ביצועים**: מדידת איכות המודל, זמן ההשהיה וניצול המשאבים במכשיר היעד שלכם
✅ **ריבוי פלטפורמות**: Windows, מכשירים ניידים, מערכות משובצות, מערכות היברידיות של ענן וקצה  
✅ **מוכן לסביבת ייצור**: ניטור, הרחבה, אבטחה ומסגרות תאימות

📖 **[מדריך לימוד זמין](STUDY_GUIDE.md)**: מסלולי למידה מובנים וכלים להערכה עצמית; בחרו פעילויות בהתאם לזמן העומד לרשותכם.

---

**EdgeAI מייצגת את עתיד הפריסה של בינה מלאכותית**: מקומית תחילה, שומרת על הפרטיות ויעילה. שלטו במיומנויות האלה כדי לבנות את הדור הבא של אפליקציות חכמות.

## קורסים נוספים

הצוות שלנו מפיק קורסים נוספים! מוזמנים לבדוק:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j למתחילים](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js למתחילים](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain למתחילים](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / סוכנים
[![AZD למתחילים](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI למתחילים](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP למתחילים](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![סוכני בינה מלאכותית למתחילים](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### סדרת בינה מלאכותית יוצרת
[![בינה מלאכותית יוצרת למתחילים](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![בינה מלאכותית יוצרת (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![בינה מלאכותית יוצרת (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![בינה מלאכותית יוצרת (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### למידת ליבה
[![למידת מכונה למתחילים](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![מדעי הנתונים למתחילים](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![בינה מלאכותית למתחילים](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![אבטחת סייבר למתחילים](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![פיתוח אתרים למתחילים](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT למתחילים](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![פיתוח XR למתחילים](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### סדרת Copilot
[![Copilot לתכנות בזוג עם בינה מלאכותית](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot ל-C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![הרפתקת Copilot](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

## קבלת עזרה

אם נתקעתם או יש לכם שאלות לגבי בניית אפליקציות בינה מלאכותית, הצטרפו אל:

[![שרת Discord של Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

אם יש לכם משוב על המוצר או נתקלתם בשגיאות במהלך הבנייה, בקרו ב:

[![פורום המפתחים של Microsoft Foundry](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->