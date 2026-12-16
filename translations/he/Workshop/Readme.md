# EdgeAI למתחילים – סדנה

> **נתיב למידה מעשי לבניית יישומי Edge AI מוכנים לייצור**
>
> שלטו בפריסה מקומית של בינה מלאכותית באמצעות Microsoft Foundry Local, מהשלמת הצ'אט הראשונה ועד לתזמור של כמה סוכנים בשישה מפגשים מדורגים.

---

## 🎯 מבוא

ברוכים הבאים ל **סדנת EdgeAI למתחילים** — המדריך המעשי שלכם לבניית יישומים חכמים הפועלים כולם בחומרה מקומית. סדנה זו הופכת מושגים תאורטיים של Edge AI למיומנויות מעשיות באמצעות תרגילים מאתגרים בהדרגה עם Microsoft Foundry Local ומודלי שפה קטנים (SLMs).

### למה הסדנה הזו?

**מהפכת Edge AI כבר כאן**

ארגונים ברחבי העולם עוברים מבינה מלאכותית התלויה בענן למחשוב קצה, משלוש סיבות מרכזיות:

1. **פרטיות וציות לתקנות** — עבדו עם נתונים רגישים באופן מקומי, ללא העברתם לענן (HIPAA, GDPR ותקנות פיננסיות)
2. **ביצועים** — בטלו את השהיית הרשת (50–500 אלפיות השנייה באופן מקומי, לעומת 500–2000 אלפיות השנייה הלוך ושוב בענן)
3. **שליטה בעלויות** — בטלו את העלויות לכל אסימון והתרחבו ללא הוצאות ענן

**אבל Edge AI שונה**

הפעלת בינה מלאכותית באתר המקומי מחייבת מיומנויות חדשות:
- בחירת מודלים ואופטימיזציה שלהם בהתאם למגבלות המשאבים
- ניהול שירותים מקומיים והאצת חומרה
- הנדסת הנחיות עבור מודלים קטנים יותר
- דפוסי פריסה בסביבת ייצור למכשירי קצה

**הסדנה הזו מקנה את המיומנויות האלה**

במהלך שישה מפגשים ממוקדים תתקדמו מדוגמת צ'אט מקומית בסיסית להשוואת מודלים, אחזור ודפוסים של ריבוי סוכנים. בחרו תרגילים אופציונליים בהתאם לסביבת העבודה שלכם ולזמן הזמין.

---

## 📚 יעדי למידה

בסיום הסדנה תוכלו:

### יכולות מרכזיות
1. **לפרוס ולנהל שירותי בינה מלאכותית מקומיים**
   - להתקין ולהגדיר את Microsoft Foundry Local
   - לבחור מודלים מתאימים לפריסה בקצה
   - לנהל את מחזור החיים של המודל (הורדה, טעינה, שמירה במטמון)
   - לנטר את השימוש במשאבים ולמטב ביצועים

2. **לבנות יישומים מבוססי בינה מלאכותית**
   - לממש באופן מקומי השלמות צ'אט התואמות ל-OpenAI
   - לתכנן הנחיות יעילות עבור מודלי שפה קטנים
   - לטפל בתשובות זורמות לשיפור חוויית המשתמש
   - לשלב מודלים מקומיים ביישומים קיימים

3. **ליצור מערכות RAG (יצירה מועשרת באחזור) מערכות**
   - לבנות חיפוש סמנטי באמצעות הטמעות
   - לבסס את תשובות ה-LLM על ידע מתחום מסוים
   - להעריך את איכות RAG באמצעות מדדים מקובלים בתעשייה
   - להתרחב מאב־טיפוס לסביבת ייצור

4. **למטב ביצועי מודלים**
   - להשוות ביצועים של כמה מודלים עבור תרחיש השימוש שלכם
   - למדוד השהיה, תפוקה וזמן עד לאסימון הראשון
   - לבחור מודלים מיטביים על סמך מהירות/פשרות באיכות
   - להשוות בין היתרונות והחסרונות של SLM לעומת LLM בתרחישים מציאותיים

5. **לתזמר מערכות מרובות סוכנים**
   - לתכנן סוכנים ייעודיים למשימות שונות
   - לממש זיכרון לסוכנים וניהול הקשר
   - לתאם בין סוכנים בתהליכי עבודה מורכבים
   - לנתב בקשות בחוכמה בין כמה מודלים

6. **לפרוס פתרונות מוכנים לייצור**
   - לממש טיפול בשגיאות ולוגיקת ניסיונות חוזרים
   - לנטר שימוש באסימונים ומשאבי מערכת
   - לבנות ארכיטקטורות ניתנות להרחבה עם דפוסי מודל ככלי
   - לתכנן מסלולי מעבר מקצה לסביבה היברידית (קצה + ענן)

---

## 🎓 תוצרי למידה

### מה תבנו

בסיום הסדנה תיצרו:

| מפגש | תוצר | מיומנויות שיודגמו |
|---------|-------------|---------------------|
| **1** | יישום צ'אט עם תשובות זורמות | הגדרת שירות, השלמות בסיסיות, חוויית משתמש של הזרמה |
| **2** | מערכת RAG עם הערכה | הטמעות, חיפוש סמנטי, מדדי איכות |
| **3** | חבילת השוואת ביצועים למספר מודלים | מדידת ביצועים, השוואת מודלים |
| **4** | משווה בין SLM ל-LLM | ניתוח פשרות, אסטרטגיות אופטימיזציה |
| **5** | מתזמר מרובה סוכנים | תכנון סוכנים, ניהול זיכרון, תיאום |
| **6** | מערכת ניתוב חכמה | זיהוי כוונות, בחירת מודל, יכולת הרחבה |

### מטריצת יכולות

| רמת מיומנות | מפגשים 1–2 | מפגשים 3–4 | מפגשים 5–6 |
|-------------|-------------|-------------|-------------|
| **מתחילים** | ✅ התקנה ויסודות | ⚠️ מאתגר | ❌ מתקדם מדי |
| **רמת ביניים** | ✅ חזרה מהירה | ✅ למידה מרכזית | ⚠️ יעדי העשרה |
| **מתקדמים** | ✅ מעבר מהיר | ✅ העמקה | ✅ דפוסים לסביבת ייצור |

### מיומנויות מוכנות לקריירה

**לאחר הסדנה תהיו מוכנים ל:**

✅ **בניית יישומים שמציבים את הפרטיות בראש סדר העדיפויות**
- יישומי בריאות המטפלים במידע רפואי מוגן/מידע אישי מזהה באופן מקומי
- שירותים פיננסיים הכפופים לדרישות ציות
- מערכות ממשלתיות הזקוקות לריבונות נתונים

✅ **אופטימיזציה לסביבות קצה**
- מכשירי IoT עם משאבים מוגבלים
- יישומים ניידים הפועלים תחילה במצב לא מקוון
- מערכות בזמן אמת עם השהיה נמוכה

✅ **תכנון ארכיטקטורות חכמות**
- מערכות מרובות סוכנים לתהליכי עבודה מורכבים
- פריסות היברידיות של קצה וענן
- תשתית בינה מלאכותית בעלת עלות מיטבית

✅ **הובלת יוזמות Edge AI**
- להעריך את היתכנות Edge AI בפרויקטים
- לבחור מודלים ומסגרות עבודה מתאימים
- לתכנן פתרונות בינה מלאכותית מקומיים וניתנים להרחבה

---

## 🗺️ מבנה הסדנה

### סקירת המפגשים (6 מפגשים × 30 דקות = 3 שעות)

| מפגש | נושא | מוקד | משך |
|---------|-------|-------|----------|
| **1** | תחילת העבודה עם Foundry Local | התקנה, אימות, השלמות ראשונות | 30 דקות |
| **2** | בניית פתרונות בינה מלאכותית עם RAG | הנדסת הנחיות, הטמעות, הערכה | 30 דקות |
| **3** | מודלים בקוד פתוח | גילוי מודלים, השוואת ביצועים, בחירה | 30 דקות |
| **4** | מודלים חדשניים | SLM לעומת LLM, אופטימיזציה, מסגרות עבודה | 30 דקות |
| **5** | סוכנים מבוססי בינה מלאכותית | תכנון סוכנים, תזמור, זיכרון | 30 דקות |
| **6** | מודלים ככלים | ניתוב, שרשור, אסטרטגיות הרחבה | 30 דקות |

---

## 🚀 התחלה מהירה

### דרישות מקדימות

**דרישות מערכת:**
- **מערכת הפעלה**: Windows 10/11, macOS 11+ או Linux (Ubuntu 20.04+)
- **זיכרון RAM**: מינימום 8GB, מומלץ 16GB ומעלה
- **אחסון**: לפחות 10GB של שטח פנוי עבור מודלים
- **מעבד**: מעבד מודרני עם תמיכה ב-AVX2
- **מעבד גרפי** (אופציונלי): תואם CUDA או NPU של Qualcomm להאצה

**דרישות תוכנה:**
- **Python 3.11+** ([הורדה](https://www.python.org/downloads/))
- **Microsoft Foundry Local** ([מדריך התקנה](#1-install-foundry-local))
- **Git** ([הורדה](https://git-scm.com/downloads))
- **Visual Studio Code** (מומלץ) ([הורדה](https://code.visualstudio.com/))

### הגדרה ב-3 שלבים

#### 1. התקנת Foundry Local

**Windows:**
```powershell
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**אימות ההתקנה:**
```bash
foundry --version
foundry server status
```

**הפעילו את Foundry Local עבור הדוגמה הזו עם יציאה מפורשת**

```bash
# Choose a port for this example; Foundry Local may otherwise use a dynamic port.
foundry server start --port 58123

# Or use a different port
foundry server start --port 58000
```

**אימות תקינות הפעולה:**
```bash
# Check service status
foundry server status

# Test the endpoint
curl http://127.0.0.1:58123/v1/models
```
**חיפוש מודלים זמינים**
כדי לראות אילו מודלים זמינים במופע Foundry Local שלכם, אפשר לשלוח שאילתה לנקודת הקצה של המודלים:

```bash
# cmd/bash/powershell
foundry model list
```

שימוש בנקודת קצה אינטרנטית 

```bash
# Windows PowerShell
powershell -Command "Invoke-RestMethod -Uri 'http://127.0.0.1:58123/v1/models' -Method Get"

# Or using curl (if available)
curl http://127.0.0.1:58123/v1/models
```

#### 2. שכפול המאגר והתקנת התלויות

```bash
# Clone repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners/Workshop

# Create virtual environment
python -m venv .venv

# Activate virtual environment
# Windows:
.\.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

#### 3. הרצת הדוגמה הראשונה שלכם

```bash
# Start Foundry Local and load a model
foundry run phi-4-mini

# Run the chat bootstrap sample
cd samples
python -m session01.chat_bootstrap "What is edge AI?"
```

**✅ הצלחה!** אמורה להופיע תשובה זורמת בנושא Edge AI.

---

## 📦 משאבי הסדנה

### דוגמאות Python

דוגמאות מעשיות מדורגות המדגימות כל מושג:

| מפגש | דוגמה | תיאור | זמן ריצה |
|---------|--------|-------------|----------|
| 1 | [`chat_bootstrap.py`](../../../Workshop/samples/session01/chat_bootstrap.py) | צ'אט בסיסי וזורם | ~30 שניות |
| 2 | [`rag_pipeline.py`](../../../Workshop/samples/session02/rag_pipeline.py) | RAG עם הטמעות | ~45 שניות |
| 2 | [`rag_eval_ragas.py`](../../../Workshop/samples/session02/rag_eval_ragas.py) | הערכת איכות RAG | ~60 שניות |
| 3 | [`benchmark_oss_models.py`](../../../Workshop/samples/session03/benchmark_oss_models.py) | השוואת ביצועים בין מודלים | ~2–3 דקות |
| 4 | [`model_compare.py`](../../../Workshop/samples/session04/model_compare.py) | השוואה בין SLM ל-LLM | ~45 שניות |
| 5 | [`agents_orchestrator.py`](../../../Workshop/samples/session05/agents_orchestrator.py) | מערכת מרובת סוכנים | ~60 שניות |
| 6 | [`models_router.py`](../../../Workshop/samples/session06/models_router.py) | ניתוב מבוסס כוונה | ~45 שניות |
| 6 | [`models_pipeline.py`](../../../Workshop/samples/session06/models_pipeline.py) | צינור עיבוד רב־שלבי | ~60 שניות |

### מחברות Jupyter

חקירה אינטראקטיבית עם הסברים והמחשות חזותיות:

| מפגש | מחברת | תיאור | רמת קושי |
|---------|----------|-------------|------------|
| 1 | [`session01_chat_bootstrap.ipynb`](./notebooks/session01_chat_bootstrap.ipynb) | יסודות הצ'אט והזרמה | ⭐ מתחילים |
| 2 | [`session02_rag_pipeline.ipynb`](./notebooks/session02_rag_pipeline.ipynb) | בניית מערכת RAG | ⭐⭐ רמת ביניים |
| 2 | [`session02_rag_eval_ragas.ipynb`](./notebooks/session02_rag_eval_ragas.ipynb) | הערכת איכות RAG | ⭐⭐ רמת ביניים |
| 3 | [`session03_benchmark_oss_models.ipynb`](./notebooks/session03_benchmark_oss_models.ipynb) | השוואת ביצועי מודלים | ⭐⭐ רמת ביניים |
| 4 | [`session04_model_compare.ipynb`](./notebooks/session04_model_compare.ipynb) | השוואת מודלים | ⭐⭐ רמת ביניים |
| 5 | [`session05_agents_orchestrator.ipynb`](./notebooks/session05_agents_orchestrator.ipynb) | תזמור סוכנים | ⭐⭐⭐ מתקדמים |
| 6 | [`session06_models_router.ipynb`](./notebooks/session06_models_router.ipynb) | ניתוב לפי כוונה | ⭐⭐⭐ מתקדמים |
| 6 | [`session06_models_pipeline.ipynb`](./notebooks/session06_models_pipeline.ipynb) | תזמור צינור עיבוד | ⭐⭐⭐ מתקדמים |

### תיעוד

מדריכים ומסמכי עזר מקיפים:

| מסמך | תיאור | מתי להשתמש |
|----------|-------------|----------|
| [QUICK_START.md](./QUICK_START.md) | מדריך הגדרה מהיר | מתחילים מאפס |
| [QUICK_REFERENCE.md](./QUICK_REFERENCE.md) | דף עזר לפקודות ול-API | זקוקים לתשובות מהירות |
| [FOUNDRY_SDK_QUICKREF.md](./FOUNDRY_SDK_QUICKREF.md) | דפוסים ודוגמאות של SDK | כתיבת קוד |
| [ENV_CONFIGURATION.md](./ENV_CONFIGURATION.md) | מדריך למשתני סביבה | הגדרת דוגמאות |
| [notebooks/TROUBLESHOOTING.md](./notebooks/TROUBLESHOOTING.md) | בעיות נפוצות ופתרונות | איתור ותיקון בעיות |

---

## 🎓 המלצות למסלול למידה

### למתחילים (3–4 שעות)
1. ✅ מפגש 1: תחילת העבודה (התמקדו בהגדרה ובצ'אט בסיסי)
2. ✅ מפגש 2: יסודות RAG (דלגו על ההערכה בשלב הראשון)
3. ✅ מפגש 3: השוואת ביצועים בסיסית (שני מודלים בלבד)
4. ⏭️ דלגו לעת עתה על מפגשים 4–6
5. 🔄 חזרו למפגשים 4–6 לאחר בניית היישום הראשון

### למפתחים ברמת ביניים (3 שעות)
1. ⚡ מפגש 1: אימות מהיר של ההגדרה
2. ✅ מפגש 2: צינור RAG מלא עם הערכה
3. ✅ מפגש 3: חבילת השוואת ביצועים מלאה
4. ✅ מפגש 4: אופטימיזציה של מודלים
5. ✅ מפגשים 5–6: התמקדו בדפוסי ארכיטקטורה

### למתקדמים בתחום (2–3 שעות)
1. ⚡ מפגשים 1–3: חזרה מהירה ואימות
2. ✅ מפגש 4: העמקה באופטימיזציה
3. ✅ מפגש 5: ארכיטקטורה מרובת סוכנים
4. ✅ מפגש 6: דפוסים לסביבת ייצור והרחבה
5. 🚀 הרחבה: בנו לוגיקת ניתוב מותאמת אישית ופריסות היברידיות

---

## חבילת מפגשי הסדנה (מעבדות ממוקדות בנות 30 דקות)

אם אתם פועלים לפי מתכונת הסדנה המקוצרת בת ששת המפגשים, השתמשו במדריכים הייעודיים האלה (כל מדריך מתאים למודולי התיעוד המקיפים שלעיל ומשלים אותם):

| מפגש בסדנה | מדריך | מוקד מרכזי |
|------------------|-------|------------|
| 1 | [Session01-GettingStartedFoundryLocal](./Session01-GettingStartedFoundryLocal.md) | התקנה, אימות, הרצת phi ו-GPT-OSS-20B, האצה |
| 2 | [Session02-BuildAISolutionsRAG](./Session02-BuildAISolutionsRAG.md) | הנדסת הנחיות, דפוסי RAG, ביסוס על נתוני CSV ומסמכים, מעבר |
| 3 | [Session03-OpenSourceModels](./Session03-OpenSourceModels.md) | שילוב Hugging Face, השוואת ביצועים, בחירת מודלים |
| 4 | [Session04-CuttingEdgeModels](./Session04-CuttingEdgeModels.md) | SLM לעומת LLM, WebGPU, RAG עם Chainlit, האצת ONNX |
| 5 | [Session05-AIPoweredAgents](./Session05-AIPoweredAgents.md) | תפקידי סוכנים, זיכרון, כלים, תזמור |
| 6 | [Session06-ModelsAsTools](./Session06-ModelsAsTools.md) | ניתוב, שרשור, מסלול הרחבה ל-Azure |

כל קובץ מפגש כולל: תקציר, יעדי למידה, מהלך הדגמה בן 30 דקות, פרויקט התחלתי, רשימת בדיקה לאימות, פתרון בעיות והפניות ל־Foundry Local Python SDK הרשמי.

### סקריפטים לדוגמה

התקנת תלויות הסדנה (Windows):

```powershell
cd Workshop
py -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
```

macOS / Linux:

```bash
cd Workshop
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

אם מריצים את שירות Foundry Local במחשב או במכונה וירטואלית (Windows) אחרים מ־macOS, יש לייצא את נקודת הקצה:

```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

| מפגש | סקריפט(ים) | תיאור |
|---------|-----------|-------------|
| 1 | `samples/session01/chat_bootstrap.py` | אתחול השירות ושיחת סטרימינג |
| 2 | `samples/session02/rag_pipeline.py` | RAG מינימלי (הטמעות בזיכרון) |
|   | `samples/session02/rag_eval_ragas.py` | הערכת RAG באמצעות מדדי ragas |
| 3 | `samples/session03/benchmark_oss_models.py` | השוואת השהיה ותפוקה בין כמה מודלים |
| 4 | `samples/session04/model_compare.py` | השוואה בין SLM ל־LLM (השהיה ופלט לדוגמה) |
| 5 | `samples/session05/agents_orchestrator.py` | מחקר באמצעות שני סוכנים → צינור עריכה |
| 6 | `samples/session06/models_router.py` | הדגמת ניתוב מבוסס כוונה |
|   | `samples/session06/models_pipeline.py` | תוכנית מרובת שלבים/ביצוע/שרשרת עידון |

### משתני סביבה (משותפים לכל הדוגמאות)

| משתנה | מטרה | דוגמה |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | כינוי ברירת המחדל למודל יחיד עבור דוגמאות בסיסיות | `qwen3-0.6b` |
| `SLM_ALIAS` / `LLM_ALIAS` | מודל SLM מפורש לעומת מודל גדול יותר לצורך השוואה | `qwen3-0.6b` / `qwen2.5-7b` |
| `BENCH_MODELS` | רשימה מופרדת בפסיקים של כינויים להשוואה | `qwen2.5-0.5b,mistral-7b-v0.2` |
| `BENCH_ROUNDS` | מספר החזרות להשוואה לכל מודל | `3` |
| `BENCH_PROMPT` | הנחיה המשמשת להשוואה | `Explain retrieval augmented generation briefly.` |
| `EMBED_MODEL` | מודל הטמעה של sentence-transformers | `sentence-transformers/all-MiniLM-L6-v2` |
| `RAG_QUESTION` | עקיפת שאילתת הבדיקה לצינור RAG | `Why use RAG with local inference?` |
| `AGENT_QUESTION` | עקיפת השאילתה לצינור הסוכנים | `Explain why edge AI matters for compliance.` |
| `AGENT_MODEL_PRIMARY` | כינוי המודל של סוכן המחקר | `qwen3-0.6b` |
| `AGENT_MODEL_EDITOR` | כינוי המודל של סוכן העריכה (עשוי להיות שונה) | `gpt-oss-20b` |
| `SHOW_USAGE` | כאשר `1`, יודפס השימוש באסימונים לכל השלמה | `1` |
| `RETRY_ON_FAIL` | כאשר `1`, יתבצע ניסיון חוזר אחד במקרה של שגיאות צ'אט זמניות | `1` |
| `RETRY_BACKOFF` | מספר השניות להמתנה לפני ניסיון חוזר | `1.0` |

אם משתנה לא מוגדר, הסקריפטים משתמשים בערכי ברירת מחדל הגיוניים. בהדגמות של מודל יחיד בדרך כלל צריך רק להגדיר את `FOUNDRY_LOCAL_ALIAS`.

### מודול כלי עזר

כל הדוגמאות משתמשות כעת בעוזר משותף `samples/workshop_utils.py` שמספק:

* במטמון `FoundryLocalManager` ויצירת לקוח OpenAI
* `chat_once()` עוזר עם אפשרות לניסיון חוזר ולהדפסת שימוש
* דיווח פשוט על שימוש באסימונים (הפעלה באמצעות `SHOW_USAGE=1`)

כך מצטמצמת כפילות ומודגשות שיטות עבודה מומלצות לתזמור יעיל של מודלים מקומיים.

## שיפורים אופציונליים (חוצי מפגשים)

| נושא | שיפור | מפגשים | משתנה סביבה / מתג |
|-------|-------------|----------|--------------|
| דטרמיניזם | טמפרטורה קבועה וקבוצות הנחיות יציבות | 1–6 | הגדרה `temperature=0`, `top_p=1` |
| חשיפת השימוש באסימונים | עלות עקבית/הוראת יעילות | 1–6 | `SHOW_USAGE=1` |
| הצגת האסימון הראשון בסטרימינג | מדד השהיה נתפסת | 1,3,4,6 | `BENCH_STREAM=1` (השוואה) |
| עמידות בפני ניסיונות חוזרים | מטפל בהפעלה קרה זמנית | הכול | `RETRY_ON_FAIL=1` + `RETRY_BACKOFF` |
| סוכנים מרובי מודלים | התמחות תפקידים הטרוגנית | 5 | `AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR` |
| ניתוב אדפטיבי | היוריסטיקות של כוונה ועלות | 6 | הרחבת הנתב באמצעות לוגיקת הסלמה |
| זיכרון וקטורי | היזכרות סמנטית לטווח ארוך | 2,5,6 | שילוב FAISS/אינדקס הטמעות של Chroma |
| ייצוא מעקב | ביקורת והערכה | 2,5,6 | הוספת שורת JSON לכל שלב |
| מחווני איכות | מעקב איכותני | 3–6 | הנחיות ניקוד משניות |
| בדיקות עשן | אימות מהיר לפני הסדנה | הכול | `python Workshop/tests/smoke.py` |

### התחלה מהירה ודטרמיניסטית

```powershell
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
python Workshop\tests\smoke.py
```

צפו למספרי אסימונים יציבים בקלטים זהים שחוזרים על עצמם.

### הערכת RAG (מפגש 2)

השתמשו ב־ `rag_eval_ragas.py` לחישוב רלוונטיות התשובה, נאמנות ודיוק ההקשר על מערך נתונים סינתטי קטן:

```powershell
cd Workshop/samples
python -m session02.rag_eval_ragas
```

אפשר להרחיב באמצעות אספקת קובץ JSONL גדול יותר עם שאלות, הקשרים ותשובות אמת, ואז להמיר אותו ל־Hugging Face `Dataset`.

## נספח לדיוק פקודות CLI

הסדנה משתמשת בכוונה רק בפקודות CLI של Foundry Local / יציבות ומתועדות כעת.

### פקודות יציבות המוזכרות כאן

| קטגוריה | פקודה | מטרה |
|----------|---------|---------|
| ליבה | `foundry --version` | הצגת הגרסה המותקנת |
| שירות | `foundry server start` | הפעלת השירות המקומי (אם אינו מופעל אוטומטית) |
| שירות | `foundry server status` | הצגת מצב השירות |
| מודלים | `foundry model list` | הצגת הקטלוג / מודלים זמינים |
| מודלים | `foundry model download <alias>` | הורדת משקולות המודל למטמון |
| מודלים | `foundry run <alias>` | הרצת מודל; ה־CLI מוריד אותו אם יש צורך |
| מודלים | `foundry model unload <alias>` | פריקת מודל מהזיכרון |
| מודלים | `foundry complete <model> "<prompt>"` | שליחת הנחיה חד־פעמית |
| שירות | `foundry server stop` | עצירת שרת Foundry Local |
| מטמון | `foundry cache remove <alias>` | הסרת מודל מהמטמון |
| מטמון | `foundry cache list` | הצגת המודלים שבמטמון (שהורדו) מודלים |

### תבנית להנחיה חד־פעמית

במקום פקודת המשנה שהוצאה משימוש `model chat` השתמשו ב־:

```powershell
foundry complete <alias> "Your question here"
```

פעולה זו מריצה מחזור יחיד של הנחיה/ותגובה ואז יוצאת.

### דפוסים שהוסרו / דפוסים שיש להימנע מהם

| מיושן / לא מתועד | חלופה / הנחיות |
|---------------------------|------------------------|
| `foundry model chat <model> "..."` | `foundry complete <model> "..."` |
| `foundry model list --running` | השתמשו ב־ `foundry model list` |
| `foundry model list --cached` | השתמשו ב־ `foundry cache list` |
| `foundry model stats <model>` | השתמשו בסקריפט ההשוואה של Python ובכלי מערכת ההפעלה (מנהל המשימות / `nvidia-smi`) |
| `foundry model benchmark ...` | `samples/session03/benchmark_oss_models.py` |

### השוואת ביצועים וטלמטריה

- השהיה, p95, אסימונים/לשנייה: `samples/session03/benchmark_oss_models.py`
- השהיה עד לאסימון הראשון (בסטרימינג): הגדירו `BENCH_STREAM=1`
- שימוש במשאבים: צגי מערכת ההפעלה (מנהל המשימות, Activity Monitor, `nvidia-smi`).

כאשר פקודות טלמטריה חדשות של CLI יתייצבו במעלה הזרם, ניתן יהיה לשלב אותן בשינויים מזעריים בקובצי Markdown של המפגשים.

### בדיקת Lint אוטומטית

כלי lint אוטומטי מונע החזרה של דפוסי CLI שהוצאו משימוש בתוך בלוקי קוד מגודרים בקובצי Markdown:

סקריפט: `Workshop/scripts/lint_markdown_cli.py`

דפוסים שהוצאו משימוש נחסמים בתוך בלוקי קוד.

חלופות מומלצות:
| מיושן | חלופה |
|------------|-------------|
| `foundry model chat <a> "..."` | `foundry complete <a> "..."` |
| `model list --running` | `model list` |
| `model list --cached` | `cache list` |
| `model stats` | סקריפט השוואה וכלי מערכת |
| `model benchmark` | `samples/session03/benchmark_oss_models.py` |
| `model list --available` | `model list` |

הרצה מקומית:
```powershell
python Workshop\scripts\lint_markdown_cli.py --verbose
```

פעולת GitHub: `.github/workflows/markdown-cli-lint.yml` פועלת בכל דחיפה ובכל PR.

וו pre-commit אופציונלי:
```bash
echo "python Workshop/scripts/lint_markdown_cli.py" > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```

## טבלת מעבר מהיר מ־CLI ל־SDK

| משימה | פקודת CLI בשורה אחת | מקבילה ב־SDK (Python) מקבילה | הערות |
|------|---------------|-------------------------|-------|
| הרצת מודל פעם אחת (הנחיה) | `foundry complete qwen3-0.6b "Hello"` | אתחול `FoundryLocalManager` באמצעות `Configuration`, שימוש ב־ `manager.catalog.get_model("qwen3-0.6b")`, הורדה/וטעינה, קריאה ל־ `manager.start_web_service()`ואז שימוש ב־ `manager.urls[0] + "/v1"` | תבנית singleton של SDK 2.5.0 ושירות אינטרנט אופציונלי |
| הורדה (מטמון) מודל | `foundry model download qwen2.5-0.5b` | `model = manager.catalog.get_model("qwen2.5-0.5b"); model.download()` | פתרון המודל מתוך קטלוג ה־SDK |
| הצגת הקטלוג | `foundry model list` | `# use manager for each alias or maintain known list` | ה־CLI מרכז את הנתונים; ה־SDK משתמש כרגע באתחול נפרד לכל כינוי |
| הצגת מודלים שבמטמון | `foundry cache list` | השתמשו ב־Foundry Local CLI כדי לבדוק את המודלים שהורדו | SDK 2.5.0 מנהל מודלים דרך הקטלוג |
| קבלת כתובת URL של נקודת הקצה | (מרומז) | `manager.urls[0] + "/v1"` | דורש הגדרה של שירות האינטרנט האופציונלי |
| חימום מודל | `foundry run <alias>` ואז הנחיה ראשונה | `chat_once(alias, messages=[...])` (כלי עזר) | כלי העזר מטפלים בחימום ההשהיה הראשונית של הפעלה קרה |
| מדידת השהיה | `python -m session03.benchmark_oss_models` | `import benchmark_oss_models` (או סקריפט ייצוא חדש) | מומלץ להשתמש בסקריפט לקבלת מדדים עקביים |
| עצירה / פריקת מודל | `foundry model unload <alias>` | (לא זמין – יש להפעיל מחדש את השירות / תהליך) | בדרך כלל אין בכך צורך במהלך הסדנה |
| אחזור השימוש באסימונים | (הצגת הפלט) | `resp.usage.total_tokens` | זמין אם הקצה העורפי מחזיר אובייקט שימוש |

## ייצוא Markdown של השוואת ביצועים

השתמשו בסקריפט `Workshop/scripts/export_benchmark_markdown.py` להרצת השוואה חדשה (אותה לוגיקה כמו ב־ `samples/session03/benchmark_oss_models.py`) וליצירת טבלת Markdown המתאימה ל־GitHub לצד JSON גולמי.

### דוגמה

```powershell
python Workshop\scripts\export_benchmark_markdown.py --models "qwen2.5-0.5b,mistral-7b-v0.2" --prompt "Explain retrieval augmented generation briefly." --rounds 3 --output benchmark_report.md
```

קבצים שנוצרו:
| קובץ | תוכן |
|------|----------|
| `benchmark_report.md` | טבלת Markdown ורמזים לפרשנות |
| `benchmark_report.json` | מערך מדדים גולמיים (לשם השוואת הבדלים / מעקב אחר מגמות) |

הגדירו את `BENCH_STREAM=1` בסביבה כדי לכלול את ההשהיה עד לאסימון הראשון, אם היא נתמכת.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->