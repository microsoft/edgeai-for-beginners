# דוגמה מהמפגש 5: תזמור רב־סוכני

דוגמה זו מדגימה דפוס של מתאם ומומחים באמצעות נקודת הקצה התואמת ל-OpenAI של Foundry Local.

## הרצה (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python -m samples.05.agents.coordinator
```

ערכת ה-SDK מורידה וטוענת את `qwen3-0.6b` מודל ברירת המחדל, ולאחר מכן מפעילה את שירות ה-HTTP האופציונלי שלה.

## פתרון בעיות
- אם VS Code מסמן את `import specialists` כלא פתור בתוך `coordinator.py`, ודאו שאתם מריצים כמודול ושהמתורגמן מצביע אל `Module08/.venv`:
	- הרצה: `python -m samples.05.agents.coordinator`
	- בחירת מתורגמן: `Module08/.venv/Scripts/python.exe` (Ctrl+Shift+P → Python: Select Interpreter)

## הפניות
- Foundry Local (מידע נוסף): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- סקירה כללית של Azure AI Agents: https://learn.microsoft.com/azure/ai-services/agents/overview
- דוגמה לקריאה לפונקציות (Foundry Local): https://github.com/microsoft/Foundry-Local/tree/main/samples/python/functioncalling

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->