# מדריך לשילוב Open WebUI עם Foundry Local

המדריך הזה מראה כיצד לחבר את Open WebUI ל-Microsoft Foundry Local כדי לקבל ממשק מקצועי בסגנון ChatGPT, המופעל באמצעות מודלי ה-AI המקומיים שלך.

## סקירה כללית

Open WebUI מספק ממשק צ'אט מודרני וידידותי למשתמש, שיכול להתחבר לכל API תואם OpenAI. בחיבור שלו ל-Foundry Local, תקבלו:

- **ממשק מקצועי**: ממשק בסגנון ChatGPT בעיצוב מודרני
- **פרטיות מקומית**: כל העיבוד מתבצע במכשיר שלך
- **החלפת מודלים**: מעבר קל בין מודלים מקומיים שונים
- **היסטוריית שיחות**: היסטוריית צ'אט והקשר מתמשכים
- **העלאת קבצים**: יכולות לניתוח מסמכים ולעיבוד קבצים
- **פרסונות מותאמות אישית**: התאמה אישית של הנחיות מערכת ותפקידים

## דרישות מקדימות

### תוכנות נדרשות

```cmd
# Verify Foundry Local installation
foundry --version

# Verify Docker installation
docker --version

# Start Foundry Local service
foundry server start
```

### טעינת מודל

```cmd
# List available models
foundry model ls

# Load your preferred model
foundry run qwen3-0.6b

# Verify model is running
foundry model ls
```

## התקנה מהירה (מומלץ)

### שלב 1: הפעלת Open WebUI באמצעות Docker

```cmd
# Pull the latest Open WebUI image
docker pull ghcr.io/open-webui/open-webui:main

# Run Open WebUI connected to Foundry Local
docker run -d \
  --name open-webui \
  -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  -v open-webui-data:/app/backend/data \
  ghcr.io/open-webui/open-webui:main
```

**Windows PowerShell:**
```powershell
docker run -d `
  --name open-webui `
  -p 3000:8080 `
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 `
  -e OPENAI_API_KEY=foundry-local-key `
  -v open-webui-data:/app/backend/data `
  ghcr.io/open-webui/open-webui:main
```

### שלב 2: הגדרה ראשונית

1. **פתיחת הדפדפן**: נווט אל `http://localhost:3000`
2. **יצירת חשבון**: הגדר חשבון משתמש מנהל (המשתמש הראשון הופך למנהל)
3. **אימות החיבור**: המודלים אמורים להופיע בתפריט הנפתח באופן אוטומטי

### שלב 3: בדיקת החיבור

1. בחר את המודל שלך מהתפריט הנפתח (למשל, "qwen3-0.6b")
2. הקלד הודעת בדיקה: "שלום! אפשר לקבל הצגה עצמית?"
3. אמורה להופיע תגובה זורמת מהמודל המקומי שלך

## הגדרות מתקדמות

### משתני סביבה

| משתנה | מטרה | ברירת מחדל | דוגמה |
|----------|---------|---------|----------|
| `OPENAI_API_BASE_URL` | נקודת קצה של Foundry Local | - | `http://host.docker.internal:<port>/v1` |
| `OPENAI_API_KEY` | מפתח API (נדרש, אך אינו בשימוש מקומי) | - | `foundry-local-key` |
| `WEBUI_SECRET_KEY` | מפתח הצפנה להפעלה | נוצר אוטומטית | `your-secret-key` |
| `ENABLE_SIGNUP` | אפשר רישום של משתמשים חדשים | `True` | `False` |

### הגדרה ידנית (חלופה)

אם משתני הסביבה אינם פועלים, בצע הגדרה ידנית:

1. **פתיחת ההגדרות**: לחץ על Settings (סמל גלגל השיניים)
2. **נווט אל Connections**: Settings → Connections → OpenAI
3. **הגדרת פרטי API**:
   - כתובת בסיס של API: `http://host.docker.internal:<port>/v1`
   - מפתח API: `foundry-local-key` (כל ערך מתאים)
4. **שמירה ובדיקה**: לחץ על "Save" ואז בדוק באמצעות מודל

### אחסון נתונים מתמשך

כדי לשמור שיחות והגדרות:

```cmd
# Windows - Create data directory
mkdir %USERPROFILE%\openwebui-data

# Run with persistent storage
docker run -d \
  --name open-webui \
  -p 3000:8080 \
  -v "%USERPROFILE%\openwebui-data:/app/backend/data" \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## פתרון בעיות

### בעיות בחיבור

**בעיה**: "החיבור נדחה" או שהמודלים אינם נטענים

**פתרונות**:
```cmd
# 1. Verify Foundry Local is running
foundry server status
foundry model ls

# 2. Test API endpoint directly
curl http://localhost:<port>/v1/models

# 3. Check Docker container logs
docker logs open-webui

# 4. Restart Open WebUI container
docker restart open-webui
```

### המודל אינו מופיע

**בעיה**: ב-Open WebUI לא מופיעים מודלים בתפריט הנפתח

**שלבי ניפוי שגיאות**:
```cmd
# Check if model is loaded in Foundry Local
foundry model ls

# Test API response
curl -X GET http://localhost:<port>/v1/models \
  -H "Content-Type: application/json"

# Use the endpoint and port shown by `foundry server status`.
```

**תיקון**: ודא שהמודל נטען כראוי:
```cmd
# Restart the local server and load the model again
foundry server stop
foundry server start
foundry run qwen3-0.6b

# Wait for model to fully load, then refresh Open WebUI
```

### בעיות ברשת Docker

**בעיה**: `host.docker.internal` אינו נפתר

**פתרון ל-Windows**:
```cmd
# Use localhost alternative (may need admin privileges)
docker run -d \
  --name open-webui \
  -p 3000:8080 \
  --add-host=host.docker.internal:host-gateway \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

**חלופה**: מצא את כתובת ה-IP של המחשב שלך:
```cmd
ipconfig | findstr IPv4
# Use your actual IP instead of host.docker.internal
# Example: http://<host>:<port>/v1; use the endpoint shown by `foundry server status`.
```

### בעיות ביצועים

**תגובות איטיות**:
1. בדוק שהמודל משתמש בהאצת GPU: `foundry model ls`
2. ודא שיש מספיק משאבי מערכת (זיכרון RAM/זיכרון GPU)
3. שקול להשתמש במודל קטן יותר לצורך בדיקה

**בעיות זיכרון**:
```cmd
# Check Docker container memory usage
docker stats open-webui

# Restart Docker if needed
docker restart open-webui
```

## מדריך שימוש

### צ'אט בסיסי

1. **בחירת מודל**: בחר מתוך התפריט הנפתח (מציג מודלים של Foundry Local)
2. **הקלדת הודעה**: השתמש בשדה הטקסט שבתחתית
3. **שליחה**: הקש Enter או לחץ על לחצן Send
4. **הצגת התגובה**: צפה בתגובה זורמת בזמן אמת

### תכונות מתקדמות

**העלאת קובץ**:
1. לחץ על סמל מהדק הנייר
2. העלה מסמך (PDF, TXT וכדומה)
3. שאל שאלות על התוכן
4. המודל ינתח את המסמך וישיב על סמך תוכנו

**הנחיות מערכת מותאמות אישית**:
1. Settings → Personalization
2. הגדר הנחיית מערכת מותאמת אישית
3. יוצר אישיות עקבית של ה-AI/והתנהגות

**ניהול שיחות**:
- **צ'אט חדש**: לחץ על "+" כדי להתחיל שיחה חדשה
- **היסטוריית צ'אט**: גש לשיחות קודמות בסרגל הצד
- **ייצוא**: הורד את היסטוריית הצ'אט כטקסט/JSON

**השוואת מודלים**:
1. פתח כמה כרטיסיות בדפדפן עם אותו Open WebUI
2. בחר מודלים שונים בכל כרטיסייה
3. השווה את התגובות לאותן הנחיות

### דפוסי שילוב

**תהליך עבודה לפיתוח**:
```cmd
# Terminal 1: Start Foundry Local with development model
foundry run qwen3-0.6b

# Terminal 2: Start Open WebUI for testing
docker run --rm -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=dev-key \
  ghcr.io/open-webui/open-webui:main

# Terminal 3: Test API directly for debugging
curl -X POST http://localhost:<port>/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model":"qwen3-0.6b","messages":[{"role":"user","content":"test"}]}'
```

## פריסה בסביבת ייצור

### הגדרה מאובטחת

```cmd
# Generate secure secret key
openssl rand -base64 32

# Production deployment with security
docker run -d \
  --name open-webui-prod \
  -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-prod \
  -e WEBUI_SECRET_KEY=your-secure-key-here \
  -e ENABLE_SIGNUP=False \
  -v /path/to/secure/storage:/app/backend/data \
  --restart unless-stopped \
  ghcr.io/open-webui/open-webui:main
```

### הגדרה למספר משתמשים

```cmd
# Allow controlled user registration
docker run -d \
  --name open-webui-team \
  -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-team \
  -e ENABLE_SIGNUP=True \
  -e WEBUI_SECRET_KEY=team-secret-key \
  -v team-data:/app/backend/data \
  ghcr.io/open-webui/open-webui:main
```

### ניטור ורישום ליומן

```cmd
# View real-time logs
docker logs -f open-webui

# Monitor container resources
docker stats open-webui

# Check container health
docker inspect open-webui | grep -i health
```

## ניקוי

```cmd
# Stop Open WebUI
docker stop open-webui

# Remove container
docker rm open-webui

# Remove data volume (WARNING: deletes all chats)
docker volume rm open-webui-data

# Remove image
docker rmi ghcr.io/open-webui/open-webui:main
```

## השלבים הבאים

### רעיונות לשיפורים

1. **מודלים מותאמים אישית**: הוסף ל-Foundry Local מודלים משלך שעברו כוונון עדין
2. **שילוב API**: התחבר לממשקי API חיצוניים באמצעות הפונקציות של Open WebUI
3. **עיבוד מסמכים**: הגדר צינורות RAG מתקדמים
4. **רב-מודליות**: הגדר מודלי ראייה לניתוח תמונות

### שיקולי הרחבה

- **איזון עומסים**: כמה מופעים של Foundry Local מאחורי פרוקסי הפוך
- **ניתוב מודלים**: מודלים שונים למקרי שימוש שונים
- **ניהול משאבים**: מיטוב זיכרון GPU למשתמשים מקבילים
- **אסטרטגיית גיבוי**: גיבוי קבוע של נתוני שיחות ושל הגדרות

## מקורות

- [התיעוד של Open WebUI](https://docs.openwebui.com/)
- [מאגר GitHub של Open WebUI](https://github.com/open-webui/open-webui)
- [התיעוד של Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [מדריך התקנת Docker](https://docs.docker.com/get-docker/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->