# Foundry Local ב-Windows וב-Mac

המדריך הזה יעזור לכם להתקין, להפעיל ולשלב את Microsoft Foundry Local ב-Windows וב-Mac. כל השלבים והפקודות אומתו מול התיעוד של Microsoft Learn.

- תחילת העבודה: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- ארכיטקטורה: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- הפניה ל-CLI: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- שילוב ערכות SDK: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- הידור מודלי HF (הביאו מודל משלכם): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models
- Windows AI: מקומי לעומת ענן: https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers

## 1) התקנה / שדרוג ב-Windows

- התקנה:
```cmd
winget install Microsoft.FoundryLocal
```
- שדרוג:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```
- בדיקת גרסה:
```cmd
foundry --version
```
     
**התקנה / Mac**

**macOS**: 
פתחו מסוף והפעילו את הפקודה הבאה:
```bash
   brew tap microsoft/foundrylocal
   brew install foundrylocal
```

## 2) יסודות ה-CLI (שלוש קטגוריות)

- מודל:
```cmd
foundry model --help
foundry model list
foundry run qwen3-0.6b
```
- שירות:
```cmd
foundry server --help
foundry server status
foundry status
```
- מטמון:
```cmd
foundry cache --help
foundry cache list
```

הערות:
- השירות חושף REST API שתואם ל-OpenAI. היציאה של נקודת הקצה מוקצית באופן דינמי; השתמשו ב- `foundry server status` כדי לגלות אותה.
- השתמשו בערכות ה-SDK לנוחות; במקומות שבהם הדבר נתמך, הן מאתרות את נקודת הקצה באופן אוטומטי.
- ב-Windows Foundry Local v2.5.0, הכינוי small-chat `qwen3-0.6b` מתורגם ל- `qwen3-0.6b-generic-cpu:4`. השתמשו בכינוי עם ה-CLI ובמזהה הווריאנט שנפתר בבקשות תואמות OpenAI. ערכי הקטלוג והווריאנטים הזמינים לשימוש תלויים במכשיר, בחומרה ובזמינות הקטלוג; בדקו את `foundry model list` במחשב היעד.
- ראו את [הערות המהדורה של Foundry Local v2.5.0](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0), [מדריכי התחלה מהירה של ערכות ה-SDK עבור v2.5.0](https://github.com/microsoft/foundry-local/blob/releases/rel-2.5.0/README.md), וכן את [ההפניה העדכנית של ערכת ה-SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current).

## 3) איתור נקודת הקצה המקומית (יציאה דינמית)

Foundry Local מקצה יציאה דינמית בכל פעם שהשירות מופעל:
```cmd
foundry server status
```
השתמשו בערך שדווח עבור `http://localhost:<PORT>` בתור ה- `base_url` עם נתיבים תואמי OpenAI (לדוגמה, `/v1/chat/completions`).

## 4) בדיקה מהירה באמצעות ערכת ה-SDK של OpenAI ל-Python

```cmd
set BASE_URL=http://localhost:PORT
python - <<PY
from openai import OpenAI
client = OpenAI(base_url="%BASE_URL%/v1", api_key="")
resp = client.chat.completions.create(
    model="qwen3-0.6b-generic-cpu:4",
    messages=[{"role":"user","content":"Say hello from Foundry Local."}],
    max_tokens=64,
)
print(resp.choices[0].message.content)
PY
```
מקורות:
- שילוב ערכות SDK: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

## 5) הביאו מודל משלכם (הידור באמצעות Olive)

אם אתם זקוקים למודל שאינו בקטלוג, הידרו אותו ל-ONNX עבור Foundry Local באמצעות Olive.

תהליך כללי (עיינו בתיעוד לשלבים):
```cmd
foundry cache cd models
foundry cache list
foundry run qwen3-0.6b
```
תיעוד:
- הידור מודל משלכם: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## 6) פתרון בעיות

- בדקו את מצב השירות ואת היומנים:
```cmd
foundry server status
foundry status
```
- נקו או העבירו את המטמון:
```cmd
foundry cache list
foundry cache remove <model>
foundry cache cd <path>
```
- עדכנו לגרסת התצוגה המקדימה העדכנית ביותר:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```

## 7) חוויית המפתחים ב-Windows — נושאים קשורים

- אפשרויות לבינה מלאכותית מקומית לעומת ענן ב-Windows, כולל Foundry Local ו-Windows ML:
  https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers
- ערכת הכלים לבינה מלאכותית של VS Code עם Foundry Local (השתמשו ב- `foundry server status` כדי לקבל את כתובת ה-URL של נקודת הקצה לשיחה):
  https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture#key-components

[הבא: מפתחי Windows](./windowdeveloper.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->