# סקריפטים לסדנה

ספרייה זו מכילה סקריפטים לאוטומציה ולתמיכה, המשמשים לשמירה על איכות ועקביות בחומרי הסדנה.

## תוכן העניינים

| קובץ | מטרה |
|------|---------|
| `lint_markdown_cli.py` | בודק תקינות של גדרות קוד ב-Markdown כדי לחסום תבניות של פקודות Foundry Local CLI שהוצאו משימוש. |
| `export_benchmark_markdown.py` | מריץ בדיקת ביצועי השהיה מרובת מודלים ומפיק דוחות Markdown ו-JSON. |

## 1. בודק תבניות CLI ב-Markdown

`lint_markdown_cli.py` סורק את כל הקבצים שאינם `.md` קובצי תרגום, לאיתור תבניות Foundry Local CLI אסורות **בתוך בלוקי קוד תחומים** (``` ... ```). טקסט הסברי עדיין יכול להזכיר פקודות שהוצאו משימוש לצורך הקשר היסטורי.

### תבניות שהוצאו משימוש (נחסמות בתוך גדרות קוד)

הבודק חוסם תבניות CLI שהוצאו משימוש. השתמשו בחלופות מודרניות במקום זאת.

### החלופות הנדרשות
| הוצא משימוש | השתמשו במקום זאת |
|------------|-------------|
| `foundry model chat <a> "..."` | `foundry complete <a> "..."` |
| `foundry model list` | `foundry model list` |
| `foundry cache list` | `foundry cache list` |
| `foundry model stats` | סקריפט הבנצ'מרק + כלי מערכת (`Task Manager`, `nvidia-smi`) |
| `foundry model benchmark` | `samples/session03/benchmark_oss_models.py` |
| `foundry model list` | `foundry model list` |

### קודי יציאה
| קוד | משמעות |
|------|---------|
| 0 | לא זוהו הפרות |
| 1 | נמצאו תבנית אחת או יותר שהוצאו משימוש |

### הרצה מקומית
משורש המאגר (מומלץ):

Windows (PowerShell):
```powershell
python Workshop\scripts\lint_markdown_cli.py --verbose
```

macOS / Linux:
```bash
python Workshop/scripts/lint_markdown_cli.py --verbose
```

### וו קדם-ביצוע (Pre-Commit Hook) (אופציונלי)
```bash
echo "python Workshop/scripts/lint_markdown_cli.py" > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```
פעולה זו חוסמת ביצוע של קומיטים שמכניסים תבניות שהוצאו משימוש.

### שילוב ב-CI
תהליך עבודה של GitHub Action (`.github/workflows/markdown-cli-lint.yml`) מריץ את הבודק בכל דחיפה ובכל בקשת משיכה אל `main` וגם אל `Reactor` הענפים. יש לתקן כשלים במשימות לפני המיזוג.

### הוספת תבניות חדשות שהוצאו משימוש
1. פתח את `lint_markdown_cli.py`.
2. הוסף בסוף tuple `(regex, suggestion)` לרשימה `DEPRECATED` השתמש במחרוזת גולמית וכלול `\b` גבולות מילים היכן שמתאים.
3. הרץ את הבודק מקומית כדי לוודא שהוא מזהה את התבנית.
4. בצע קומיט ודחיפה; CI יאכוף את הכלל החדש.

דוגמה להוספה:
```python
DEPRECATED.append((r"\\bfoundry\\s+experimental\\s+foo\\b", "Remove experimental foo usage"))
```

### התרת אזכורים הסבריים
מכיוון שהאכיפה חלה רק על בלוקי קוד תחומים, אפשר לתאר בבטחה פקודות שהוצאו משימוש בטקסט הסברי. אם *חייבים* להציג אותן בתוך גדר כדי להמחיש את הניגוד, הוסיפו בלוק תחום **ללא** שלושה סימני backtick (למשל, באמצעות הזחה או ציטוט) או נסחו מחדש בצורת פסאודו.

### דילוג על קבצים מסוימים (מתקדם)
אם צריך, עטפו דוגמאות ישנות בקובץ נפרד מחוץ למאגר, או שנו את הסיומת שלהן בזמן העבודה. דילוגים מכוונים עבור עותקים מתורגמים מתבצעים אוטומטית (נתיבים המכילים `translations`).

### פתרון בעיות
| בעיה | סיבה | פתרון |
|-------|-------|-----------|
| הבודק מסמן שורה שעדכנת | ביטוי רגולרי רחב מדי | צמצם את התבנית באמצעות גבול מילה נוסף (`\b`) או עוגנים |
| CI נכשל אבל ההרצה המקומית עוברת | גרסת Python שונה או שינויים שלא בוצע להם קומיט | הרץ שוב מקומית, ודא שעץ העבודה נקי ובדוק את גרסת Python בתהליך העבודה (3.11) |
| צריך לעקוף זמנית | תיקון חם לשעת חירום | החל את התיקון מיד לאחר מכן; שקול להשתמש בענף זמני ולפתוח PR למעקב (הימנע מהוספת מתגי עקיפה) |

### הנימוק
שמירה על תיעוד התואם ל- *ממשק ה-CLI היציב* העדכני מונעת חיכוכים בסדנה, מונעת בלבול בקרב הלומדים ומרכזת את מדידת הביצועים באמצעות סקריפטים מתוחזקים ב-Python במקום תת-פקודות CLI המשתנות עם הזמן.

---
מתוחזק כחלק ממערך כלי האיכות של הסדנה. לשיפורים (למשל, הצעות לתיקון אוטומטי או יצירת דוח HTML), פתחו issue או הגישו PR.

## 2. סקריפט לאימות דוגמאות

`validate_samples.py` מאמת את כל קובצי הדוגמאות ב-Python מבחינת תחביר, ייבואים ועמידה בשיטות העבודה המומלצות.

### שימוש
```bash
# Validate all samples
python scripts/validate_samples.py

# Validate specific session
python scripts/validate_samples.py --session 01

# Verbose mode (includes best practice warnings)
python scripts/validate_samples.py --verbose

# Summary only
python scripts/validate_samples.py --summary
```

### מה נבדק
- ✅ תקינות תחביר Python
- ✅ הייבואים הנדרשים קיימים
- ✅ מימוש טיפול בשגיאות (מצב מפורט)
- ✅ שימוש ברמזי טיפוסים (מצב מפורט)
- ✅ תיעוד פונקציות (מצב מפורט)
- ✅ קישורים להפניות ל-SDK (מצב מפורט)

### משתני סביבה
- `SKIP_IMPORT_CHECK=1` - דילוג על אימות ייבואים
- `SKIP_SYNTAX_CHECK=1` - דילוג על אימות תחביר

### קודי יציאה
- `0` - כל הדוגמאות עברו אימות
- `1` - דוגמה אחת או יותר נכשלו

## 3. מריץ בדיקות לדוגמאות

`test_samples.py` מריץ בדיקות עשן על כל הדוגמאות כדי לוודא שהן פועלות ללא שגיאות.

### שימוש
```bash
# Test all samples
python scripts/test_samples.py

# Test specific session
python scripts/test_samples.py --session 01

# Quick mode (shorter timeouts)
python scripts/test_samples.py --quick

# Verbose mode (show output)
python scripts/test_samples.py --verbose
```

### דרישות מוקדמות
- שירות Foundry Local פועל: `foundry server start`
- מודלים טעונים: `foundry run phi-4-mini`
- תלויות מותקנות: `pip install -r requirements.txt`

### מה נבדק
- ✅ ניתן להריץ את הדוגמה ללא שגיאות בזמן ריצה
- ✅ הפלט הנדרש נוצר
- ✅ טיפול הולם בכשלים
- ✅ ביצועים (זמן ביצוע)

### משתני סביבה
- `FOUNDRY_LOCAL_ALIAS=phi-4-mini` - המודל שישמש לבדיקה
- `TEST_TIMEOUT=30` - מגבלת הזמן לכל דוגמה, בשניות

### כשלים צפויים
בדיקות מסוימות עשויות להיכשל אם תלויות אופציונליות אינן מותקנות (למשל, `ragas`, `sentence-transformers`). התקינו באמצעות:
```bash
pip install sentence-transformers ragas==0.4.4 datasets
```

### קודי יציאה
- `0` - כל הבדיקות עברו
- `1` - בדיקה אחת או יותר נכשלו

## 4. מייצא Markdown של בנצ'מרק

סקריפט: `export_benchmark_markdown.py`

יוצר טבלת ביצועים שניתנת לשחזור עבור קבוצת מודלים.

### שימוש
```powershell
python Workshop\scripts\export_benchmark_markdown.py --models "qwen2.5-0.5b" --prompt "Explain retrieval augmented generation briefly." --rounds 3 --output benchmark_report.md
```

### פלטים
| קובץ | תיאור |
|------|-------------|
| `benchmark_report.md` | טבלת Markdown (ממוצע, p95, טוקנים/שניות, ואופציונלית גם זמן עד לטוקן הראשון) |
| `benchmark_report.json` | מערך מדדים גולמיים להשוואת הבדלים ולמעקב אחר היסטוריה |

### אפשרויות
| דגל | תיאור | ברירת מחדל |
|------|-------------|---------|
| `--models` | כינויים של מודלים, מופרדים בפסיקים | (נדרש) |
| `--prompt` | ההנחיה שבה נעשה שימוש בכל סבב | (נדרש) |
| `--rounds` | סבבים לכל מודל | 3 |
| `--output` | קובץ פלט Markdown | `benchmark_report.md` |
| `--json` | קובץ פלט JSON | `benchmark_report.json` |
| `--fail-on-empty` | יציאה עם קוד שאינו אפס אם כל הבנצ'מרקים נכשלים | כבוי |

משתנה הסביבה `BENCH_STREAM=1` מוסיף מדידת זמן השהיה עד לטוקן הראשון.

### הערות
- נעזר מחדש ב- `workshop_utils` לצורך אתחול מודל ואחסון במטמון עקביים.
- אם הסקריפט מופעל מספריית עבודה אחרת, הוא מנסה נתיבים חלופיים כדי לאתר את `workshop_utils`.
- להשוואת GPU: הרץ פעם אחת, הפעל האצה דרך תצורת ה-CLI, הרץ שוב והשווה בין קובצי JSON.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->