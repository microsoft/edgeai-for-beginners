# מפגש 5: בניית סוכנים מבוססי בינה מלאכותית במהירות עם Foundry Local

## תקציר

תכננו ותזמרו סוכני בינה מלאכותית מרובי תפקידים באמצעות סביבת הריצה של Foundry Local, בעלת השהיה נמוכה ושומרת על פרטיות. תגדירו תפקידי סוכנים, אסטרטגיות זיכרון, דפוסי הפעלת כלים וגרפי ביצוע. המפגש מציג דפוסי שלד שאפשר להרחיב באמצעות Chainlit או LangGraph. פרויקט ההתחלה מרחיב את דוגמת ארכיטקטורת הסוכנים הקיימת ומוסיף התמדה של זיכרון ונקודות לחיבור הערכה.

## יעדי למידה

- **הגדרת תפקידים**: הנחיות מערכת וגבולות יכולת
- **מימוש זיכרון**: לטווח קצר (של השיחה), לטווח ארוך (וקטורי / קובצי), ופנקסי טיוטה זמניים
- **בניית שלדי תהליכי עבודה**: שלבים סדרתיים, מסתעפים ומקביליים של סוכנים
- **שילוב כלים**: דפוס קל משקל לקריאה לפונקציות ככלים
- **הערכה**: ניקוד בסיסי של עקבות ותוצאות, מונחה מחוון

## דרישות קדם

- השלמת מפגשים 1–4
- Python עם `foundry-local-sdk`, `openai`, אופציונלי `chainlit`
- מודלים מקומיים פועלים (לפחות `qwen3-0.6b`)

### קטע הגדרה לסביבה חוצת פלטפורמות

Windows:
```powershell
py -m venv .venv
 .\.venv\Scripts\Activate.ps1
pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

macOS:
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

אם מריצים סוכנים מ-macOS מול שירות מארח מרוחק ב-Windows:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## מהלך ההדגמה (30 דקות)

### 1. הגדרת תפקידי סוכנים וזיכרון (7 דקות)

יצירת `samples/05-agents/agents_core.py`:

```python
#!/usr/bin/env python3
"""Minimal multi-agent scaffolding using Foundry Local (OpenAI-compatible)."""
from openai import OpenAI
from dataclasses import dataclass, field
from typing import List, Dict, Any, Callable
import time, json

client = OpenAI(base_url="http://localhost:<port>/v1", api_key="not-needed")

@dataclass
class AgentMessage:
    role: str
    content: str
    meta: Dict[str, Any] = field(default_factory=dict)

@dataclass
class Agent:
    name: str
    system_prompt: str
    tools: Dict[str, Callable] = field(default_factory=dict)
    memory: List[AgentMessage] = field(default_factory=list)

    def remember(self, role: str, content: str, **meta):
        self.memory.append(AgentMessage(role=role, content=content, meta=meta))

    def context(self, window:int=8):
        recent = self.memory[-window:]
        msgs = [ {"role": "system", "content": self.system_prompt}]
        msgs += [ {"role": m.role, "content": m.content} for m in recent ]
        return msgs

    def act(self, user_input: str, model: str = "qwen3-0.6b", temperature: float=0.4):
        self.remember("user", user_input)
        resp = client.chat.completions.create(
            model=model,
            messages=self.context() + [{"role": "user", "content": user_input}],
            temperature=temperature,
            max_tokens=400
        )
        answer = resp.choices[0].message.content
        self.remember("assistant", answer, model=model)
        return answer

researcher = Agent(
    name="Researcher",
    system_prompt="You gather factual, structured insights concisely."
)
writer = Agent(
    name="Writer",
    system_prompt="You rewrite content for clarity and engagement while preserving facts."
)

def demo():
    q = "Explain why edge inference matters for privacy and latency."
    r = researcher.act(q)
    print("Researcher ->", r[:200], "...\n")
    w = writer.act(f"Rewrite more user-friendly: {r}")
    print("Writer ->", w[:200], "...")

if __name__ == "__main__":
    demo()
```

### 2. דפוס בניית שלד באמצעות CLI (3 דקות)

```powershell
python samples/05-agents/agents_core.py
```

### 3. הוספת הפעלת כלים (7 דקות)

הרחבה באמצעות `samples/05-agents/tools.py`:

```python
from datetime import datetime
import math, json

def tool_time(_:str)->str:
    return f"Current UTC time: {datetime.utcnow().isoformat()}"

def tool_estimate_tokens(text:str)->str:
    approx = len(text.split()) * 1.35
    return f"Estimated tokens ~ {int(approx)}"

TOOLS = {
    "get_time": tool_time,
    "estimate_tokens": tool_estimate_tokens
}
```

שינוי `agents_core.py` כדי לאפשר תחביר פשוט של כלים: המשתמש כותב `#tool:get_time` והסוכן מרחיב את פלט הכלי ומשלב אותו בהקשר לפני היצירה.

### 4. תהליך עבודה מתוזמר (6 דקות)

יצירת `samples/05-agents/orchestrator.py`:

```python
from agents_core import researcher, writer, Agent
from tools import TOOLS
from openai import OpenAI

client = OpenAI(base_url="http://localhost:<port>/v1", api_key="not-needed")

def inject_tools(agent: Agent, user_input: str) -> str:
    if user_input.startswith('#tool:'):
        name = user_input.split(':',1)[1].strip()
        if name in TOOLS:
            out = TOOLS[name](../../../Workshop/"")
            agent.remember("tool", out, tool=name)
            return f"Tool[{name}] => {out}"
    return None

def pipeline(question: str):
    tool_note = inject_tools(researcher, '#tool:get_time')
    r = researcher.act(question)
    w = writer.act(f"Improve readability:\n{r}\nAdd a friendly summary line.")
    return {"raw": r, "refined": w, "tool": tool_note}

if __name__ == '__main__':
    result = pipeline("List three concrete benefits of local SLM inference for regulated industries.")
    for k,v in result.items():
        print(f"== {k.upper()} ==\n{v}\n")
```

### 5. פרויקט התחלה: הרחבה `05-agent-architecture` (7 דקות)

הוסיפו:
1. שכבת זיכרון מתמיד (למשל, הוספה של שיחות לקובץ JSON Lines)
2. מחוון הערכה פשוט: עובדתיות / בהירות / מצייני מקום לסגנון
3. ממשק קצה אופציונלי ב-Chainlit (שתי לשוניות: שיחה ועקבות)
4. מכונת מצבים בסגנון LangGraph, באופן אופציונלי (אם מוסיפים תלות) להחלטות הסתעפות

## רשימת בדיקה לאימות

```powershell
foundry run qwen3-0.6b
python samples/05-agents/orchestrator.py
```

צפו לפלט של צינור עיבוד מובנה, עם הערה על הזרקת כלי.

## סקירה של אסטרטגיות זיכרון

| שכבה | מטרה | דוגמה |
|-------|---------|---------|
| לטווח קצר | רציפות הדיאלוג | N ההודעות האחרונות |
| אפיזודי | היזכרות במפגש | JSON לכל מפגש |
| סמנטי | אחזור לטווח ארוך | מאגר וקטורי של תקצירים |
| פנקס טיוטה | שלבי חשיבה | שרשרת מחשבה משובצת (פרטי) |

## נקודות חיבור להערכה (מושגי)

```python
evaluation = {
  "factuality": None,  # manual or heuristic
  "clarity": None,
  "style": None,
  "latency_sec": generation_time,
  "model": model_used
}
```

## פתרון בעיות

| בעיה | סיבה | פתרון |
|-------|------|------------|
| תשובות חוזרות | חלון ההקשר גדול מדי/קטן | כוונו את פרמטר חלון הזיכרון |
| הכלי לא הופעל | תחביר שגוי | השתמשו בפורמט `#tool:tool_name` של |
| תזמור איטי | כמה מודלים קרים | הנחיות חימום לפני ההרצה |

## מקורות

- ערכת הפיתוח של Foundry Local: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- LangGraph (מושג אופציונלי): https://github.com/langchain-ai/langgraph
- Chainlit: https://docs.chainlit.io

---

**משך המפגש**: 30 דקות  
**רמת קושי**: מתקדם

## תרחיש לדוגמה ומיפוי לסדנה

| תסריט הסדנה | תרחיש | יעד | הנחיה לדוגמה |
|-----------------|----------|-----------|----------------|
| `samples/session05/agents_orchestrator.py` / `notebooks/session05_agents_orchestrator.ipynb` | בוט מחקר ידע שמפיק תקצירים מותאמים להנהלה | צינור עיבוד של שני סוכנים (מחקר → ליטוש עריכתי) עם מודלים נפרדים כאפשרות | הסבירו מדוע הסקה בקצה חשובה לציות לדרישות. |
| (מורחב) `tools.py` מושג | הוספת כלים לאומדן זמן ואסימונים | הדגמת דפוס קל משקל להפעלת כלים | #כלי:get_time |

### תיאור התרחיש
צוות תיעוד הציות זקוק לתקצירים פנימיים מהירים, המבוססים על ידע מקומי, מבלי לשלוח טיוטות לשירותי ענן. סוכן מחקר אוסף נקודות תמציתיות ועובדתיות; סוכן עריכה מנסח אותן מחדש בבהירות המותאמת להנהלה. ניתן להקצות כינויים נפרדים למודלים כדי למטב את ההשהיה (SLM מהיר) לעומת ליטוש סגנוני (מודל גדול יותר רק כשצריך).

### סביבת עבודה לדוגמה מרובת מודלים
```powershell
cd Workshop/samples
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=gpt-oss-20b
python -m session05.agents_orchestrator
```

### מבנה העקבות (אופציונלי)
```json
{
    "step": 1,
    "agent": "Researcher",
    "latency_ms": 412.3,
    "tokens_in": 22,
    "tokens_out": 168,
    "model": "qwen3-0.6b"
}
```

שמרו כל שלב בקובץ JSONL לצורך ניקוד מאוחר יותר לפי המחוון.

### שיפורים אופציונליים

| נושא | שיפור | תועלת | מתווה מימוש |
|-------|------------|---------|-----------------------|
| תפקידים מרובי מודלים | מודלים נפרדים לכל סוכן (`AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR`) | התמחות ומהירות | בחרו כינויים במשתני סביבה, וקראו ל `chat_once` עם כינוי לכל תפקיד |
| עקבות מובְנים | עקבת JSON לכל פעולה(כלי, קלט, השהיה, אסימונים) | ניפוי שגיאות והערכה | הוסיפו מילון לרשימה; כתבו `.jsonl` בסוף |
| התמדת זיכרון | הקשר דיאלוג שניתן לטעון מחדש | רציפות בין מפגשים | שפכו `Agent.memory` אל `sessions/<ts>.json` |
| רישום כלים | גילוי כלים דינמי | יכולת הרחבה | תחזקו `TOOLS` מילון ובדקו שמות באופן אינטרוספקטיבי/תיאור |
| ניסיון חוזר והשהיה מדורגת | שרשראות ארוכות ועמידות | צמצום כשלים זמניים | עטפו `act` באמצעות try/ו-except עם השהיה מדורגת מעריכית |
| ניקוד לפי מחוון | תוויות איכותניות אוטומטיות | מעקב אחר שיפורים | מעבר שני שמבקש מהמודל: "דרג את הבהירות מ-1 עד 5" |
| זיכרון וקטורי | היזכרות סמנטית | הקשר עשיר לטווח ארוך | הטמיעו תקצירים ואחזרו את k העליונים להודעת המערכת |
| תשובות בזרימה | תגובה נתפסת מהירה יותר | שיפור חוויית המשתמש | השתמשו בזרימה כשהיא תהיה זמינה, ושלחו אסימונים חלקיים |
| בדיקות דטרמיניסטיות | בקרת נסיגה | אינטגרציה רציפה יציבה | הריצו עם `temperature=0`, זרעי הנחיה קבועים |
| הסתעפות מקבילית | חקירה מהירה יותר | תפוקה | השתמשו ב `concurrent.futures` לשלבי סוכן בלתי תלויים |

#### דוגמה לרשומת עקבה

```python
trace.append({
    "agent": agent.name,
    "input": prompt,
    "output_tokens": getattr(usage,'completion_tokens',None),
    "latency_ms": round((end-start)*1000,2),
    "tools_used": list(tool_calls)
})
```

#### הנחיית הערכה פשוטה

```python
score_prompt = f"Rate clarity (1-5) ONLY as a number for this answer:\n{answer}"
rating, _ = chat_once(PRIMARY_ALIAS, messages=[{"role":"user","content":score_prompt}], max_tokens=4, temperature=0)
```

שמרו (`answer`, `rating`) זוגות כדי לבנות גרף איכות היסטורי.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->