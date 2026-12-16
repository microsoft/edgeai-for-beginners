# דוגמה 04: יישומי צ'אט לייצור עם Chainlit

דוגמה מקיפה המציגה כמה גישות לבניית יישומי צ'אט מוכנים לייצור באמצעות Microsoft Foundry Local, עם ממשקי אינטרנט מודרניים, תגובות בזרימה וטכנולוגיות דפדפן חדשניות.

## מה כלול

- **🚀 יישום צ'אט עם Chainlit** (`app.py`): יישום צ'אט מוכן לייצור עם תגובות בזרימה
- **🌐 הדגמת WebGPU** (`webgpu-demo/`): הסקת מסקנות מבוססת בינה מלאכותית בדפדפן עם האצת חומרה
- **🎨 שילוב עם Open WebUI** (`open-webui-guide.md`): ממשק מקצועי בסגנון ChatGPT
- **📚 מחברת לימודית** (`chainlit_app.ipynb`): חומרי למידה אינטראקטיביים

## התחלה מהירה

### 1. יישום צ'אט עם Chainlit

```cmd
# Navigate to Module08 directory
cd Module08

# Start your model
foundry run phi-4-mini

# Run Chainlit app (using port 8080 to avoid conflicts)
chainlit run samples\04\app.py -w --port 8080
```

נפתח בכתובת: `http://localhost:8080`

### 2. הדגמת WebGPU בדפדפן

```cmd
# Navigate to WebGPU demo
cd Module08\samples\04\webgpu-demo

# Serve the demo
python -m http.server 5173
```

נפתח בכתובת: `http://localhost:5173`

### 3. הגדרת Open WebUI

```cmd
# Run Open WebUI with Docker
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

נפתח בכתובת: `http://localhost:3000`

## תבניות ארכיטקטורה

### מטריצת החלטה: מקומי לעומת ענן

| תרחיש | המלצה | סיבה |
|----------|----------------|--------|
| **נתונים רגישים מבחינת פרטיות** | 🏠 מקומי (Foundry) | הנתונים לעולם אינם עוזבים את המכשיר |
| **הסקה מורכבת** | ☁️ ענן (Azure OpenAI) | גישה למודלים גדולים יותר |
| **צ'אט בזמן אמת** | 🏠 מקומי (Foundry) | השהיה נמוכה יותר ותגובות מהירות יותר |
| **ניתוח מסמכים** | 🔄 היברידי | מקומי לחילוץ, ענן לניתוח |
| **יצירת קוד** | 🏠 מקומי (Foundry) | פרטיות + מודלים ייעודיים |
| **משימות מחקר** | ☁️ ענן (Azure OpenAI) | נדרש בסיס ידע נרחב |

### השוואת טכנולוגיות

| טכנולוגיה | תרחיש שימוש | יתרונות | חסרונות |
|------------|----------|------|------|
| **Chainlit** | מפתחי Python, יצירת אבטיפוס מהירה | הגדרה פשוטה, תמיכה בתגובות בזרימה | Python בלבד |
| **WebGPU** | פרטיות מרבית, תרחישים לא מקוונים | מובנה בדפדפן, אין צורך בשרת | גודל מודל מוגבל |
| **Open WebUI** | פריסה לייצור, צוותים | ממשק מקצועי, ניהול משתמשים | נדרש Docker |

## דרישות מקדימות

- **Foundry Local**: מותקן ופועל ([הורדה](https://aka.ms/foundry-local-installer))
- **Python**: 3.11 עד 3.13 עם סביבה וירטואלית
- **Chainlit**: 2.12.0, מותקן מתוך `Module08/requirements.txt`
- **מודל**: מודל מקומי תואם, כגון `qwen3-0.6b`
- **דפדפן**: Chrome/Edge עם תמיכה ב-WebGPU לצורך הדגמות
- **Docker**: עבור Open WebUI (אופציונלי)

## התקנה והגדרה

### 1. הגדרת סביבת Python

```cmd
# Navigate to Module08 directory
cd Module08

# Create and activate virtual environment
py -m venv .venv
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. הגדרת Foundry Local

```cmd
# Verify Foundry Local installation
foundry --version

# Start the service
foundry server start

# Load a model
foundry run phi-4-mini

# Verify model is running
foundry status
```

## יישומים לדוגמה

### יישום צ'אט עם Chainlit

**תכונות:**
- 🚀 **הזרמה בזמן אמת**: האסימונים מופיעים תוך כדי יצירתם
- 🛡️ **טיפול אמין בשגיאות**: התאוששות הדרגתית וחזרה לפעולה
- 🎨 **ממשק משתמש מודרני**: ממשק צ'אט מקצועי ומוכן לשימוש
- 🔧 **הגדרה גמישה**: משתני סביבה וזיהוי אוטומטי
- 📱 **עיצוב רספונסיבי**: פועל במחשבים שולחניים ובמכשירים ניידים

**התחלה מהירה:**
```cmd
# Run with default settings (recommended)
chainlit run samples\04\app.py -w --port 8080

# Use specific model
set MODEL=qwen2.5-7b
chainlit run samples\04\app.py -w --port 8080

# Manual endpoint configuration
set BASE_URL=http://localhost:<port>
set API_KEY=your-api-key
chainlit run samples\04\app.py -w --port 8080
```

### הדגמת WebGPU בדפדפן

**תכונות:**
- 🌐 **בינה מלאכותית מובנית בדפדפן**: אין צורך בשרת, פועל כולו בדפדפן
- ⚡ **האצת WebGPU**: האצת חומרה כשזמינה
- 🔒 **פרטיות מרבית**: שום נתון אינו עוזב את המכשיר שלך
- 🎯 **ללא התקנה**: פועל בכל דפדפן תואם
- 🔄 **מעבר חלק לחלופה**: עובר לשימוש במעבד אם WebGPU אינו זמין

**הפעלה:**
```cmd
cd samples\04\webgpu-demo
python -m http.server 5173
# Open http://localhost:5173
```

### שילוב עם Open WebUI

**תכונות:**
- 🎨 **ממשק בסגנון ChatGPT**: ממשק מקצועי ומוכר
- 👥 **תמיכה במספר משתמשים**: חשבונות משתמשים והיסטוריית שיחות
- 📁 **עיבוד קבצים**: העלאה וניתוח של מסמכים
- 🔄 **החלפת מודלים**: מעבר קל בין מודלים שונים
- 🐳 **פריסה באמצעות Docker**: הגדרה מבוססת מכלים, מוכנה לייצור

**הגדרה מהירה:**
```cmd
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## מדריך עזר להגדרות

### משתני סביבה

| משתנה | תיאור | ברירת מחדל | דוגמה |
|----------|-------------|---------|----------|
| `MODEL` | כינוי המודל שבו יש להשתמש | `phi-4-mini` | `qwen2.5-7b` |
| `BASE_URL` | נקודת הקצה של Foundry Local | זוהה אוטומטית | `http://localhost:<port>` |
| `API_KEY` | מפתח API (אופציונלי לשימוש מקומי) | `""` | `your-api-key` |

## פתרון בעיות

### בעיות נפוצות

**יישום Chainlit:**

1. **השירות אינו זמין:**
   ```cmd
   # Check Foundry Local status
   foundry server status
   foundry status
   
   # Validate API endpoint; replace <port> with the value from `foundry server status`.
   curl http://localhost:<port>/v1/models
   ```

2. **התנגשויות בין יציאות:**
   ```cmd
   # Check what's using port 8080
   netstat -ano | findstr :8080
   
   # Use different port if needed
   chainlit run samples\04\app.py -w --port 3000
   ```

3. **בעיות בסביבת Python:**
   ```cmd
   # Verify correct interpreter in VS Code
   # Ctrl+Shift+P → Python: Select Interpreter
   # Choose: Module08/.venv/Scripts/python.exe
   
   # Reinstall dependencies
   pip install -r requirements.txt
   ```

**הדגמת WebGPU:**

1. **אין תמיכה ב-WebGPU:**
   - עדכנו ל-Chrome/או ל-Edge 113 ומעלה
   - הפעילו את WebGPU: `chrome://flags/#enable-unsafe-webgpu`
   - בדקו את מצב ה-GPU: `chrome://gpu`
   - ההדגמה תעבור אוטומטית לשימוש במעבד

2. **שגיאות בטעינת המודל:**
   - ודאו שיש חיבור לאינטרנט להורדת המודל
   - בדקו אם יש שגיאות CORS במסוף הדפדפן
   - ודאו שהאתר מוגש באמצעות HTTP (ולא באמצעות file://)

**Open WebUI:**

1. **החיבור נדחה:**
   ```cmd
   # Check Docker is running
   docker --version
   
   # Check container status
   docker ps | findstr open-webui
   
   # View container logs
   docker logs open-webui
   ```

2. **המודלים אינם מופיעים:**
   ```cmd
   # Verify Foundry Local endpoint
   curl http://localhost:<port>/v1/models
   
   # Restart Open WebUI
   docker restart open-webui
   ```

### רשימת בדיקה לאימות

```cmd
# ✅ 1. Foundry Local Setup
foundry --version                    # Should show version
foundry server status               # Should show "running"
foundry model list                   # Should show loaded models
curl http://localhost:<port>/v1/models  # Should return JSON

# ✅ 2. Python Environment  
python --version                     # Should be 3.10+
pip list | findstr chainlit         # Should show chainlit package
pip list | findstr openai           # Should show openai package

# ✅ 3. Application Testing
chainlit run samples\04\app.py -w --port 8080  # Should open browser
# Test WebGPU demo at localhost:5173
# Test Open WebUI at localhost:3000
```

## שימוש מתקדם

### מיטוב ביצועים

**Chainlit:**
- השתמשו בהזרמה כדי לשפר את תחושת הביצועים
- הטמיעו איגום חיבורים לתמיכה בעומס מקבילי גבוה
- שמרו תגובות מודל במטמון עבור שאילתות חוזרות
- עקבו אחר השימוש בזיכרון עם היסטוריות שיחה ארוכות

**WebGPU:**
- השתמשו ב-WebGPU לפרטיות ולמהירות מרביות
- הטמיעו קוונטיזציה של מודלים כדי להקטין מודלים
- השתמשו ב-Web Workers לעיבוד ברקע
- שמרו מודלים שעברו הידור באחסון הדפדפן

**Open WebUI:**
- השתמשו באמצעי אחסון מתמידים להיסטוריית השיחות
- הגדירו מגבלות משאבים למכל Docker
- הטמיעו אסטרטגיות גיבוי לנתוני משתמשים
- הגדירו שרת proxy הפוך לסיום SSL

### תבניות שילוב

**מקומי היברידי/ענן:**
```python
# Route based on complexity and privacy requirements
async def intelligent_routing(prompt: str, metadata: dict):
    if metadata.get("contains_pii"):
        return await foundry_local_completion(prompt)  # Privacy-sensitive
    elif len(prompt.split()) > 200:
        return await azure_openai_completion(prompt)   # Complex reasoning
    else:
        return await foundry_local_completion(prompt)  # Default local
```

**צינור עיבוד רב-מודלי:**
```python
# Combine different AI capabilities
async def analyze_document(file_path: str):
    # 1. OCR with WebGPU (browser-based)
    text = await webgpu_ocr(file_path)
    
    # 2. Analysis with Foundry Local (private)
    summary = await foundry_local_analyze(text)
    
    # 3. Enhancement with cloud (if needed)
    if summary.confidence < 0.8:
        summary = await azure_openai_enhance(summary)
    
    return summary
```

## פריסה לייצור

### שיקולי אבטחה

- **מפתחות API**: השתמשו במשתני סביבה, לעולם אל תקודדו אותם ישירות
- **רשת**: השתמשו ב-HTTPS בסביבת ייצור ושקלו VPN לגישה של הצוות
- **בקרת גישה**: הטמיעו אימות משתמשים עבור Open WebUI
- **פרטיות נתונים**: בצעו ביקורת כדי לבדוק אילו נתונים נשארים מקומיים ואילו נשלחים לענן
- **עדכונים**: השאירו את Foundry Local ואת המכלים מעודכנים

### ניטור ותחזוקה

- **בדיקות תקינות**: הטמיעו ניטור של נקודות קצה
- **רישום ביומן**: רכזו יומנים מכל הרכיבים
- **מדדים**: עקבו אחר זמני תגובה, שיעורי שגיאות ושימוש במשאבים
- **גיבוי**: גיבוי קבוע של נתוני שיחות והגדרות

## הפניות ומשאבים

### תיעוד
- [תיעוד Chainlit](https://docs.chainlit.io/) - מדריך מלא למסגרת העבודה
- [תיעוד Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) - התיעוד הרשמי של Microsoft
- [ONNX Runtime Web](https://onnxruntime.ai/docs/get-started/with-javascript/web.html) - שילוב WebGPU
- [תיעוד Open WebUI](https://docs.openwebui.com/) - הגדרות מתקדמות

### קובצי דוגמה
- [`app.py`](../../../../../Module08/samples/04/app.py) - יישום Chainlit מוכן לייצור
- [`chainlit_app.ipynb`](./chainlit_app.ipynb) - מחברת לימודית
- [`webgpu-demo/`](../../../../../Module08/samples/04/webgpu-demo) - הסקת מסקנות מבוססת בינה מלאכותית בדפדפן
- [`open-webui-guide.md`](./open-webui-guide.md) - הגדרה מלאה של Open WebUI

### דוגמאות קשורות
- [תיעוד מפגש 4](../../04.CuttingEdgeModels.md) - מדריך מלא למפגש
- [דוגמאות של Foundry Local](https://github.com/microsoft/foundry-local/tree/main/samples) - דוגמאות רשמיות

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->