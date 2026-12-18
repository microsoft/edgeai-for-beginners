# מחברות סדנה - מדריך לפתרון בעיות

## תוכן העניינים

- [בעיות נפוצות ופתרונות](#common-issues-and-solutions)
- [בעיות ייחודיות למפגש 04](#session-04-specific-issues)
- [בעיות ייחודיות למפגש 05](#session-05-specific-issues)
- [בעיות ייחודיות למפגש 06](#session-06-specific-issues)
- [בעיות ייחודיות לחומרה](#hardware-specific-issues)
- [פקודות אבחון](#diagnostic-commands)
- [קבלת עזרה](#getting-help)

---

## בעיות נפוצות ופתרונות

### 🔴 אין מספיק זיכרון ב-CUDA

**הודעת שגיאה:**
```
CUDA failure 2: out of memory
```

**סיבת השורש:** אין ל-GPU מספיק זיכרון VRAM כדי לטעון את המודל.

**פתרונות:**

#### אפשרות 1: שימוש בווריאנטים למעבד (מומלץ)
```python
# In your notebook, update the CATALOG to use CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

#### אפשרות 2: שימוש במודלים קטנים יותר ב-GPU
```python
# Use only the smallest model
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['general','code','summarize','classification'],'priority':1},
}
```

#### אפשרות 3: ניקוי זיכרון ה-GPU
```bash
# Close other GPU-intensive applications
# Check GPU memory usage
nvidia-smi

# Restart Foundry Local service
foundry server stop
foundry server start
```

#### אפשרות 4: הגדלת זיכרון ה-GPU (אם אפשר)
- סגרו כרטיסיות דפדפן, עורכי וידאו או יישומים אחרים המשתמשים ב-GPU
- צמצמו את האפקטים החזותיים של Windows
- השתמשו ב-GPU ייעודי אם יש לכם GPU משולב וגם ייעודי

---

### 🔴 APIConnectionError: שגיאת חיבור

**הודעת שגיאה:**
```
APIConnectionError: Connection error
[Retry 1/2] Setup failed for 'phi-4-mini': APIConnectionError: Connection error.
```

**סיבת השורש:** שירות Foundry Local אינו פועל או שאינו נגיש.

**פתרונות:**

#### שלב 1: בדיקת מצב השירות
```bash
foundry server status
```

#### שלב 2: הפעלת השירות אם הוא עצור
```bash
foundry server start
```

#### שלב 3: אימות נקודת הקצה
```bash
# Check what port the service is using
foundry server status

# Test with curl (adjust port if different)
curl http://localhost:<port>/health
curl http://localhost:<port>/health
```

#### שלב 4: טעינת המודלים הנדרשים
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### שלב 5: הפעלה מחדש של ליבת המחברת
לאחר הפעלת השירות וטעינת המודלים, הפעילו מחדש את ליבת המחברת והריצו שוב את כל התאים.

---

### 🔴 המודל לא נמצא בקטלוג

**הודעת שגיאה:**
```
ValueError: Model phi-3.5-mini not found in the catalog.
[ERROR] Model 'phi-4-mini' not found in the catalog
```

**סיבת השורש:** המודל לא הורד או נטען ב-Foundry Local.

**פתרונות:**

#### אפשרות 1: הורדה וטעינה של מודלים
```bash
# List available models
foundry model list

# Download the model if not present
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the model into memory
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### אפשרות 2: שימוש במצב בחירה אוטומטית
עדכנו את CATALOG כך שישתמש בשמות של מודלי הבסיס (ללא `-cpu` סיומת):

```python
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

ה-SDK של Foundry Local יבחר אוטומטית את הווריאנט המתאים ביותר (מעבד, GPU או NPU) עבור החומרה שלכם.

---

### 🔴 HttpResponseError: 500 - טעינת המודל נכשלה

**הודעת שגיאה:**
```
HttpResponseError: 500 - Failed loading model
```

**סיבת השורש:** קובץ המודל פגום או אינו תואם לחומרה.

**פתרונות:**

#### הורידו את המודל מחדש
```bash
# Remove corrupted model
foundry cache remove phi-3.5-mini

# Download fresh copy
foundry model download phi-3.5-mini
```

#### השתמשו בווריאנט אחר
```bash
# Try CPU variant instead
foundry run phi-3.5-mini
```

---

### 🔴 ImportError: לא נמצא מודול

**הודעת שגיאה:**
```
ModuleNotFoundError: No module named 'foundry_local_sdk'
```

**סיבת השורש:** החבילה foundry-local-sdk אינה מותקנת.

**פתרונות:**

```bash
# Install SDK
pip install foundry-local-sdk==2.5.0

# Verify installation
pip show foundry-local-sdk
python -c "from foundry_local_sdk import Configuration, FoundryLocalManager; print('SDK OK')"
```

---

### 🔴 הבקשה הראשונה איטית

**תסמין:** ההשלמה הראשונה אורכת יותר מ-30 שניות, והבקשות הבאות מהירות.

**סיבת השורש:** זוהי התנהגות רגילה — השירות טוען את המודל לזיכרון בעת הבקשה הראשונה.

**פתרונות:**

#### טעינה מראש של מודלים
```bash
# Download models you'll use before running notebooks
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the models you need
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

#### השאירו את השירות פועל
```bash
# Start service manually and leave it running
foundry server start
```

---

## בעיות ייחודיות למפגש 04

### הגדרת יציאה שגויה

**בעיה:** המחברת משתמשת בנקודת קצה מיושנת או שגויה.

**פתרון:**

1. בדקו באיזו נקודת קצה משתמש Foundry Local:
```bash
foundry server status
# Use the URL shown in the status output.
```

2. עדכנו את תא 10 במחברת:
```python
ENDPOINT = os.getenv('FOUNDRY_LOCAL_ENDPOINT', 'http://localhost:<port>/v1')
# Replace <port> with your actual port
```

3. הפעילו מחדש את הליבה והריצו שוב את התאים 6, 8, 10, 12, 16, 20, 22

---

### בחירת מודל שגויה

**בעיה:** במחברת מופיע gpt-oss-20b או qwen2.5-7b במקום qwen2.5-1.5b

**פתרון:**

1. הפעילו מחדש את ליבת המחברת (פעולה זו מנקה את מצב המשתנים הישן)
2. הריצו שוב את תא 10 (הגדירו כינויים למודלים)
3. הריצו שוב את תא 12 (הציגו את ההגדרות)
4. **אמתו:** בתא 12 אמור להופיע `LLM Model: qwen2.5-1.5b`

---

### תא האבחון נכשל

**בעיה:** בתא 16 מופיע "❌ שירות Foundry Local לא נמצא!"

**פתרון:**

1. ודאו שהשירות פועל:
```bash
foundry server status
```

2. בדקו את נקודת הקצה באופן ידני:
```bash
curl http://localhost:<port>/v1/models
```

3. אם curl פועל אבל המחברת לא:
   - הפעילו מחדש את ליבת המחברת
   - הריצו את התאים לפי הסדר: 6, 8, 10, 12, 14, 16

4. אם curl נכשל:
   - הפעילו את השירות: `foundry server start`
   - טענו את המודלים: `foundry run phi-4-mini` וגם `foundry run qwen2.5-1.5b`

---

### בדיקת טרום-הפעלה נכשלת

**בעיה:** בתא 20 מופיעות שגיאות חיבור אף שהאבחון הצליח

**פתרון:**

1. בדקו שהמודלים נטענו:
```bash
foundry model list
# Should show phi-4-mini and qwen2.5-1.5b
```

2. אם חסרים מודלים:
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

3. הריצו שוב את תא 20 לאחר טעינת המודלים

---

### ההשוואה נכשלת עם ערכי None

**בעיה:** תא 22 מסתיים, אבל זמן ההשהיה מופיע כ-None

**פתרון:**

1. ודאו שבדיקת טרום-ההפעלה הצליחה תחילה (תא 20)
2. הריצו שוב את תא 22 — ייתכן שהמודלים צריכים להתחמם בבקשה הראשונה
3. ודאו ששני המודלים נטענו: `foundry model list`

---

## בעיות ייחודיות למפגש 05

### הסוכן משתמש במודל שגוי

**בעיה:** הסוכן אינו משתמש במודל הצפוי

**פתרון:**

אמתו את ההגדרות:
```python
# Check which models are assigned
print(f"Researcher: {researcher.model_id}")
print(f"Editor: {editor.model_id}")
```

הפעילו מחדש את הליבה אם המודלים אינם נכונים.

---

### חריגה ממגבלת הקשר הזיכרון

**בעיה:** תגובות הסוכן מתדרדרות עם הזמן

**פתרון:** הדבר כבר מטופל אוטומטית — הסוכנים שומרים בזיכרון רק את 6 ההודעות האחרונות.

---

## בעיות ייחודיות למפגש 06

### בלבול בין מודלים למעבד ול-GPU

**בעיה:** מתקבלות שגיאות CUDA בעת שימוש בהגדרות ברירת המחדל

**פתרון:** כעת, הגדרות ברירת המחדל משתמשות במודלים למעבד. אם מופיעות שגיאות CUDA:

1. ודאו שאתם משתמשים בקטלוג ברירת המחדל למעבד:
```python
# Cell should show CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

2. הפעילו מחדש את הליבה והריצו שוב את כל התאים

---

### זיהוי כוונות אינו פועל

**בעיה:** הנחיות מנותבות למודלים שגויים

**פתרון:**

בדקו את זיהוי הכוונות:
```python
# Run the intent detection test cell
for prompt in test_prompts:
    intent = detect_intent(prompt)
    print(f"{prompt[:50]}... → {intent}")
```

עדכנו את RULES אם יש צורך להתאים את התבניות.

---

## בעיות ייחודיות לחומרה

### GPU של NVIDIA

**בדיקת מצב ה-GPU:**
```bash
nvidia-smi
```

**בעיות נפוצות:**
- **מנהל ההתקן מיושן**: עדכנו את מנהלי ההתקן של NVIDIA
- **אי-התאמה בגרסת CUDA**: התקינו מחדש את Foundry Local
- **זיכרון ה-GPU מקוטע**: הפעילו מחדש את המערכת

### NPU של Qualcomm

**בדיקת מצב ה-NPU:**
```bash
foundry device info
```

**בעיות נפוצות:**
- **מנהלי התקן של NPU אינם מותקנים**: התקינו את מנהלי ההתקן של Qualcomm NPU
- **הווריאנט ל-NPU אינו זמין**: השתמשו בווריאנט למעבד
- **גרסת Windows ישנה מדי**: עדכנו לגרסה העדכנית ביותר של Windows 11

### מערכות עם מעבד בלבד

**מודלים מומלצים:**
```python
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','general'],'priority':2},
}
```

**טיפים לשיפור הביצועים:**
- השתמשו במודלים הקטנים ביותר
- הפחיתו את max_tokens
- הקדישו יותר סבלנות לבקשה הראשונה

---

## פקודות אבחון

### בדיקת הכול
```bash
# Service status
foundry server status

# List models
foundry model list

# Device info
foundry device info

# Version info
foundry --version

# Health check
curl http://localhost:<port>/health
```

### ב-Python
```python
# Check SDK import
try:
    from foundry_local_sdk import Configuration, FoundryLocalManager
    print('✓ SDK imported')
except ImportError as e:
    print(f'✗ SDK import failed: {e}')

# Check service connectivity
from openai import OpenAI

try:
    client = OpenAI(base_url='http://localhost:<port>/v1', api_key='test')
    models = client.models.list()
    print(f'✓ Service reachable, {len(list(models.data))} models available')
except Exception as e:
    print(f'✗ Service not reachable: {e}')
```

---

## קבלת עזרה

### 1. בדיקת יומנים
```bash
# Windows
foundry server logs

# Or check Windows Event Viewer
# Application Logs -> Microsoft-FoundryLocal
```

### 2. בעיות ב-GitHub
- חפשו בעיות קיימות: https://github.com/microsoft/Foundry-Local/issues
- צרו בעיה חדשה עם:
  - הודעת השגיאה (הטקסט המלא)
  - הפלט של `foundry server status`
  - הפלט של `foundry --version`
  - פרטי GPU/פרטי NPU (וכדומה)
  - השלבים לשחזור הבעיה

### 3. תיעוד
- **המאגר הראשי**: https://github.com/microsoft/Foundry-Local
- **SDK של Python**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **עיון ב-CLI**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **פתרון בעיות**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-troubleshooting.md

---

## רשימת בדיקות לתיקונים מהירים

כשמשהו משתבש, נסו את הפעולות הבאות לפי הסדר:

- [ ] בדקו שהשירות פועל: `foundry server status`
- [ ] הפעילו מחדש את השירות: `foundry server stop && foundry server start`
- [ ] ודאו שהמודל קיים: `foundry model list | grep phi-4-mini`
- [ ] טענו את המודלים הנדרשים: `foundry run phi-4-mini`
- [ ] בדקו את זיכרון ה-GPU: `nvidia-smi` (אם מדובר ב-NVIDIA)
- [ ] השתמשו בכינוי בסיס שתומך במעבד, כגון `qwen3-0.6b`; אפשרו לקטלוג לבחור את הווריאנט
- [ ] הפעילו מחדש את ליבת המחברת
- [ ] נקו את פלטי המחברת והריצו שוב את כל התאים
- [ ] התקינו מחדש את ה-SDK: `pip install --upgrade --force-reinstall foundry-local-sdk==2.5.0`
- [ ] הפעילו מחדש את המערכת (מוצא אחרון)

---

## טיפים למניעה

### שיטות עבודה מומלצות

1. **בדקו תמיד תחילה את השירות:**
   ```bash
   foundry server status
   ```

2. **השתמשו בווריאנטים למעבד כברירת מחדל:**
   ```python
   CATALOG = {
       'qwen3-0.6b': {...},
       'qwen2.5-0.5b': {...},
   }
   ```

3. **טענו מודלים מראש לפני הרצת מחברות:**
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-1.5b
   ```

4. **השאירו את השירות פועל:**
   - אל תעצרו את השירות ואל/תפעילו אותו מחדש ללא צורך
   - השאירו אותו פועל ברקע בין מפגשים

5. **עקבו אחר המשאבים:**
   - בדקו את זיכרון ה-GPU לפני ההרצה
   - סגרו יישומים מיותרים המשתמשים ב-GPU
   - השתמשו במנהל המשימות / nvidia-smi

6. **עדכנו באופן קבוע:**
   ```bash
   winget upgrade Microsoft.FoundryLocal
   pip install --upgrade foundry-local-sdk==2.5.0
   ```

---

**עודכן לאחרונה:** 8 באוקטובר 2025

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->