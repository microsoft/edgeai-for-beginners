# דוגמה 6: מודלים ככלים

הדוגמה הזו מממשת נתב מינימלי + רישום כלים, שבוחר מודל על סמך הנחיית המשתמש וקורא לנקודת הקצה התואמת ל-OpenAI של Foundry Local.

## קבצים
- `router.py`: רישום פשוט וניתוב היוריסטי; גילוי נקודת קצה + בדיקת תקינות.

## הפעלה (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python samples\06\router.py "Explain how local-first AI improves privacy in two sentences."
```

## הערות
- הנתב טוען כל מודל בקטלוג שהוגדר, מאתר את מזהה הווריאנט שלו, מפעיל את שירות האינטרנט האופציונלי של SDK ומנתב בקשות באמצעות המזהים האלה.
- הגדרה באמצעות משתני סביבה:
```cmd
REM Override models per tool
set GENERAL_MODEL=qwen3-0.6b
set REASONING_MODEL=phi-3.5-mini
set CODE_MODEL=qwen2.5-0.5b
REM Or provide a full JSON registry
set TOOL_REGISTRY={"general":{"model":"qwen3-0.6b"},"reasoning":{"model":"phi-3.5-mini"},"code":{"model":"qwen2.5-0.5b"}}
```

## הפניות
- Foundry Local (למידה): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- שילוב עם ערכות SDK להסקה: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->