# מחברות הסדנה - מדריך התחלה מהירה

## תוכן העניינים

- [דרישות מוקדמות](#prerequisites)
- [הגדרה ראשונית](#initial-setup)
- [מפגש 04: השוואת מודלים](#session-04-model-comparison)
- [מפגש 05: מתזמר מרובה סוכנים](#session-05-multi-agent-orchestrator)
- [מפגש 06: ניתוב מודלים מבוסס כוונה](#session-06-intent-based-model-routing)
- [משתני סביבה](#environment-variables)
- [פקודות נפוצות](#common-commands)

---

## דרישות מוקדמות

### 1. התקנת Foundry Local

**Windows:**
```bash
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
```

### 2. התקנת התלויות של Python

```bash
cd Workshop
pip install -r requirements.txt
```

או התקינו כל אחת בנפרד:
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0" numpy requests
```

---

## הגדרה ראשונית

### הפעלת השירות Foundry Local

**נדרש לפני הפעלת מחברת כלשהי:**

```bash
# Start the service
foundry server start

# Verify it's running
foundry server status
```

פלט צפוי:
```
✅ Service started successfully
Endpoint: http://localhost:<port>
```

### הורדה וטעינה של מודלים

המחברות משתמשות במודלים האלה כברירת מחדל:

```bash
# Download models (first time only - may take several minutes)
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini
foundry model download qwen2.5-0.5b

# Load models into memory
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

### אימות ההגדרה

```bash
# List loaded models
foundry model list

# Check service health
curl http://localhost:<port>/v1/models
```

---

## מפגש 04: השוואת מודלים

### מטרה
השוואת ביצועים בין מודלי שפה קטנים (SLM) לבין מודלי שפה גדולים (LLM).

### הגדרה מהירה

```bash
# Start service (if not already running)
foundry server start

# Load required models
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

### הפעלת המחברת

1. **פתחו** `session04_model_compare.ipynb` ב-VS Code או ב-Jupyter
2. **הפעילו מחדש את הליבה** (Kernel → Restart Kernel)
3. **הפעילו את כל התאים** לפי הסדר

### הגדרות עיקריות

**מודלים המוגדרים כברירת מחדל:**
- **SLM:** `phi-4-mini` (~4GB RAM, מהיר יותר)
- **LLM:** `qwen2.5-1.5b` (~3GB RAM, מותאם לשימוש בזיכרון)

**משתני סביבה (אופציונלי):**
```python
import os
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'
```

### פלט צפוי

```
================================================================================
COMPARISON SUMMARY
================================================================================
Alias                Latency(s)      Tokens     Route
--------------------------------------------------------------------------------
phi-4-mini           1.234           150        chat.completions
qwen2.5-1.5b           2.456           180        chat.completions
================================================================================

💡 SLM is 1.99x faster than LLM for this prompt
```

### התאמה אישית

**שימוש במודלים אחרים:**
```python
os.environ['SLM_ALIAS'] = 'phi-3.5-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
```

**הנחיה מותאמת אישית:**
```python
os.environ['COMPARE_PROMPT'] = 'Explain quantum computing in simple terms'
```

### רשימת בדיקה לאימות

- [ ] תא 12 מציג את המודלים הנכונים (phi-4-mini, qwen2.5-1.5b)
- [ ] תא 12 מציג את נקודת הקצה הנכונה (יציאה <port>)
- [ ] בדיקת האבחון בתא 16 עוברת בהצלחה (✅ השירות פועל)
- [ ] בדיקת ההכנה בתא 20 עוברת בהצלחה (שני המודלים תקינים)
- [ ] ההשוואה בתא 22 מסתיימת עם ערכי השהיה
- [ ] האימות בתא 24 מציג 🎉 כל הבדיקות עברו בהצלחה!

### הערכת זמן
- **בהרצה הראשונה:** 5-10 דקות (כולל הורדת המודלים)
- **בהרצות הבאות:** 1-2 דקות

---

## מפגש 05: מתזמר מרובה סוכנים

### מטרה
הדגמת שיתוף פעולה בין כמה סוכנים באמצעות Foundry Local SDK - הסוכנים עובדים יחד כדי להפיק תוצאות משופרות.

### הגדרה מהירה

```bash
# Start service
foundry server start

# Load models
foundry run phi-4-mini  # Primary model
foundry run qwen2.5-7b  # Optional: higher quality editor
```

### הפעלת המחברת

1. **פתחו** `session05_agents_orchestrator.ipynb`
2. **הפעילו מחדש את הליבה**
3. **הפעילו את כל התאים** לפי הסדר

### הגדרות עיקריות

**הגדרה כברירת מחדל (אותו מודל לשני הסוכנים):**
```python
PRIMARY_ALIAS = 'phi-4-mini'
EDITOR_ALIAS = 'phi-4-mini'  # Uses same model
```

**הגדרה מתקדמת (מודלים שונים):**
```python
import os
os.environ['AGENT_MODEL_PRIMARY'] = 'phi-4-mini'     # Fast for research
os.environ['AGENT_MODEL_EDITOR'] = 'qwen2.5-7b'      # High quality for editing
```

### ארכיטקטורה

```
User Question
    ↓
Researcher Agent (phi-4-mini)
  → Gathers bullet points
    ↓
Editor Agent (phi-4-mini or qwen2.5-7b)
  → Refines into executive summary
    ↓
Final Output
```

### פלט צפוי

```
================================================================================
[Pipeline] Question: Explain why edge AI matters for compliance.
================================================================================

[Stage 1: Research]
Output: • Edge AI processes data locally, reducing transmission...

[Stage 2: Editorial Refinement]
Output: Executive Summary: Edge AI enhances compliance by keeping data...

[FINAL OUTPUT]
Executive Summary: Edge AI enhances compliance by keeping sensitive data
on-premises and reduces latency through local processing.

[METADATA]
Models used: {'researcher': 'phi-4-mini', 'editor': 'phi-4-mini'}
```

### הרחבות

**הוספת סוכנים נוספים:**
```python
critic = Agent(
    name='Critic',
    system='Review content for accuracy',
    client=client,
    model_id=model_id
)
```

**בדיקות באצווה:**
```python
test_questions = [
    "What are benefits of local AI?",
    "How does RAG improve accuracy?",
]

for q in test_questions:
    result = pipeline(q, verbose=False)
    print(result['final'])
```

### הערכת זמן
- **בהרצה הראשונה:** 3-5 דקות
- **בהרצות הבאות:** 1-2 דקות לכל שאלה

---

## מפגש 06: ניתוב מודלים מבוסס כוונה

### מטרה
ניתוב מושכל של הנחיות למודלים ייעודיים על סמך הכוונה שזוהתה.

### הגדרה מהירה

```bash
# Start service
foundry server start

# Load all routing models (CPU variants recommended)
foundry run qwen3-0.6b
foundry run phi-4-mini
foundry run phi-3.5-mini
```

**הערה:** מפגש 06 משתמש כברירת מחדל במודלים למעבד, לתאימות מרבית.

### הפעלת המחברת

1. **פתחו** `session06_models_router.ipynb`
2. **הפעילו מחדש את הליבה**
3. **הפעילו את כל התאים** לפי הסדר

### הגדרות עיקריות

**קטלוג ברירת מחדל (מודלים למעבד):**
```python
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

**חלופה (מודלים למעבד הגרפי):**
```python
# Uncomment GPU catalog in Cell #6 if you have sufficient VRAM (8GB+)
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

### זיהוי כוונה

הנתב משתמש בתבניות regex כדי לזהות כוונה:

| כוונה | דוגמאות לתבניות | ניתוב אל |
|--------|-----------------|-----------|
| `code` | "refactor", "implement function" | phi-3.5-mini |
| `classification` | "categorize", "classify this" | qwen2.5-0.5b |
| `summarize` | "summarize", "tl;dr" | qwen3-0.6b |
| `general` | כל דבר אחר | qwen3-0.6b |

### פלט צפוי

```
✓ Using CPU-optimized models (default configuration)
  Models: qwen3-0.6b, qwen2.5-0.5b, phi-3.5-mini

Routing prompts to specialized models...
============================================================

Prompt: Refactor this Python function for readability
  Intent: code           | Model: phi-3.5-mini
  Output: Here's a refactored version...
  Tokens: 156

Prompt: Categorize this email as urgent or normal
  Intent: classification | Model: qwen2.5-0.5b
  Output: Category: Normal
  Tokens: 45

✓ Success! All prompts routed correctly.
```

### התאמה אישית

**הוספת כוונה מותאמת אישית:**
```python
import re

# Add to RULES
RULES.append((re.compile('translate|翻译', re.I), 'translation'))

# Add capability to catalog
CATALOG['qwen3-0.6b']['capabilities'].append('translation')
```

**הפעלת מעקב אחר אסימונים:**
```python
import os
os.environ['SHOW_USAGE'] = '1'
```

### מעבר למודלים למעבד הגרפי

אם יש לכם 8GB+ VRAM:

1. בתא **תא #6**, העירו את ההערה בשורת קטלוג המעבד
2. בטלו את ההערה בשורת קטלוג המעבד הגרפי
3. טענו את מודלי המעבד הגרפי:
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-0.5b
   foundry run phi-3.5-mini
   ```
4. הפעילו מחדש את הליבה והפעילו שוב את המחברת

### הערכת זמן
- **בהרצה הראשונה:** 5-10 דקות (טעינת המודלים)
- **בהרצות הבאות:** 30-60 שניות לכל בדיקה

---

## משתני סביבה

### הגדרה כללית

הגדירו לפני הפעלת Jupyter/ב-VS Code:

**Windows (שורת הפקודה):**
```cmd
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
set SHOW_USAGE=1
set RETRY_ON_FAIL=1
```

**Windows (PowerShell):**
```powershell
$env:FOUNDRY_LOCAL_ENDPOINT="http://localhost:<port>/v1"
$env:SHOW_USAGE="1"
$env:RETRY_ON_FAIL="1"
```

**macOS/Linux:**
```bash
export FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
export SHOW_USAGE=1
export RETRY_ON_FAIL=1
```

### הגדרה מתוך המחברת

הגדירו בתחילת כל מחברת:

```python
import os

# Foundry Local configuration
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'

# Model selection
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'

# Agent models
os.environ['AGENT_MODEL_PRIMARY'] = 'phi-4-mini'
os.environ['AGENT_MODEL_EDITOR'] = 'qwen2.5-7b'

# Debugging
os.environ['SHOW_USAGE'] = '1'       # Show token usage
os.environ['RETRY_ON_FAIL'] = '1'    # Enable retries
os.environ['RETRY_BACKOFF'] = '2.0'  # Retry delay
```

---

## פקודות נפוצות

### ניהול השירות

```bash
# Start service
foundry server start

# Check status
foundry server status

# Stop service
foundry server stop

# View logs
foundry server logs
```

### ניהול מודלים

```bash
# List all available models in catalog
foundry model list

# List loaded models
foundry model list

# Download a model
foundry model download phi-4-mini

# Load a model
foundry run phi-4-mini

# Unload a model
foundry model unload phi-4-mini

# Remove a model
foundry cache remove phi-4-mini

# Get model info
foundry model info phi-4-mini
```

### בדיקת נקודות קצה

```bash
# Check service health
curl http://localhost:<port>/health

# List available models via API
curl http://localhost:<port>/v1/models

# Test model completion
# Use the exact variant ID returned by /v1/models, not the catalog alias.
curl http://localhost:<port>/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "qwen3-0.6b-generic-cpu:4",
    "messages": [{"role":"user","content":"Hello"}],
    "max_tokens": 50
  }'
```

### פקודות אבחון

```bash
# Check everything
foundry --version
foundry server status
foundry model list
foundry device info

# GPU status (NVIDIA)
nvidia-smi

# NPU status (Qualcomm)
foundry device info
```

---

## שיטות עבודה מומלצות

### לפני הפעלת מחברת כלשהי

1. **בדקו שהשירות פועל:**
   ```bash
   foundry server status
   ```

2. **ודאו שהמודלים נטענו:**
   ```bash
   foundry model list
   ```

3. **הפעילו מחדש את ליבת המחברת** אם מפעילים שוב

4. **נקו את כל הפלטים** להרצה נקייה

### ניהול משאבים

1. **השתמשו כברירת מחדל במודלים למעבד** לתאימות
2. **עברו למודלים למעבד הגרפי** רק אם יש לכם 8GB+ VRAM
3. **סגרו יישומים אחרים המשתמשים במעבד הגרפי** לפני ההפעלה
4. **השאירו את השירות פועל** בין הפעלות של מחברות
5. **עקבו אחר השימוש במשאבים** באמצעות מנהל המשימות / nvidia-smi

### פתרון בעיות

1. **בדקו תמיד תחילה את השירות** לפני איתור תקלות בקוד
2. **הפעילו מחדש את הליבה** אם מופיעה תצורה ישנה
3. **הפעילו שוב את תאי האבחון** לאחר כל שינוי
4. **בדקו ששמות המודלים** תואמים למודלים שנטענו
5. **ודאו את היציאה של נקודת הקצה** ושהיא תואמת למצב השירות

---

## עיון מהיר: כינויים של מודלים

### מודלים נפוצים

| כינוי | גודל | מתאים במיוחד ל | RAM/VRAM | גרסאות |
|-------|------|----------|----------|----------|
| `phi-4-mini` | ~4B | שיחה כללית, סיכום | 4-6GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `phi-3.5-mini` | ~3.5B | יצירת קוד, ארגון מחדש של קוד | 3-5GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `qwen2.5-1.5b` | ~3B | משימות כלליות, יעיל | 3-4GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-1.5b` | ~1.5B | מהיר, דורש מעט משאבים | 2-3GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-0.5b` | ~0.5B | סיווג, דרישות משאבים מזעריות | 1-2GB | `-cpu`, `-cuda-gpu` |

### שמות הגרסאות

- **שם בסיס** (לדוגמה, `phi-4-mini`): בחירה אוטומטית של הגרסה המתאימה ביותר לחומרה שלכם
- **`-cpu`**: מותאם למעבד, פועל בכל מקום
- **`-cuda-gpu`**: מותאם למעבדי NVIDIA, נדרש 8GB+ VRAM
- **`-npu`**: מותאם למאיץ NPU של Qualcomm, נדרשים מנהלי התקנים של NPU

**המלצה:** השתמשו בשמות הבסיס (ללא סיומת) והניחו ל-Foundry Local לבחור אוטומטית את הגרסה המתאימה ביותר.

---

## סימנים להצלחה

הכול מוכן כשרואים:

✅ `foundry server status` מציג "running"
✅ `foundry model list` מציג את המודלים הנדרשים
✅ השירות נגיש בנקודת הקצה הנכונה
✅ בדיקת התקינות מחזירה 200 OK
✅ תאי האבחון במחברת עוברים בהצלחה
✅ אין שגיאות חיבור בפלט

---

## קבלת עזרה

### תיעוד
- **המאגר הראשי**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **מדריך CLI**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **פתרון בעיות**: עיינו ב `troubleshooting.md` שנמצא בספרייה זו

### בעיות ב-GitHub
- https://github.com/microsoft/Foundry-Local/issues
- https://github.com/microsoft/edgeai-for-beginners/issues

---

**עודכן לאחרונה:** 8 באוקטובר 2025
**גרסה:** מחברות הסדנה 2.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->