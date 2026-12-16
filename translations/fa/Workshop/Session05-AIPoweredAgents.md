# جلسه ۵: ساخت سریع عامل‌های مجهز به هوش مصنوعی با Foundry Local

## چکیده

عامل‌های هوش مصنوعی چندنقشی را با استفاده از محیط اجرای کم‌تأخیر و حافظ حریم خصوصی Foundry Local طراحی و هماهنگ کنید. نقش‌های عامل، راهبردهای حافظه، الگوهای فراخوانی ابزار و گراف‌های اجرا را تعریف خواهید کرد. در این جلسه الگوهای اسکلت‌بندی معرفی می‌شوند که می‌توانید با Chainlit یا LangGraph گسترش دهید. پروژه آغازین، نمونه معماری عامل موجود را با افزودن ماندگاری حافظه و نقاط اتصال ارزیابی گسترش می‌دهد.

## اهداف یادگیری

- **تعریف نقش‌ها**: پرامپت‌های سیستمی و مرزهای قابلیت‌ها
- **پیاده‌سازی حافظه**: کوتاه‌مدت (گفت‌وگو)، بلندمدت (برداری / فایلی)، دفترچه‌های موقت
- **اسکلت‌بندی گردش‌کارها**: گام‌های متوالی، شاخه‌ای و موازی عامل
- **یکپارچه‌سازی ابزارها**: الگوی سبک‌وزن فراخوانی ابزار تابعی
- **ارزیابی**: امتیازدهی پایه به نتیجه با ردیابی و معیارهای ارزیابی

## پیش‌نیازها

- جلسه‌های ۱ تا ۴ را گذرانده باشید
- Python با `foundry-local-sdk`, `openai`، اختیاری `chainlit`
- مدل‌های محلی در حال اجرا (حداقل `qwen3-0.6b`)

### قطعه‌کد محیط چندسکویی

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

اگر عامل‌ها را از macOS در برابر سرویس میزبان راه‌دور Windows اجرا می‌کنید:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## روند دموی نمایشی (۳۰ دقیقه)

### ۱. تعریف نقش‌های عامل و حافظه (۷ دقیقه)

ایجاد `samples/05-agents/agents_core.py`:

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

### ۲. الگوی اسکلت‌بندی CLI (۳ دقیقه)

```powershell
python samples/05-agents/agents_core.py
```

### ۳. افزودن فراخوانی ابزار (۷ دقیقه)

گسترش با `samples/05-agents/tools.py`:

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

تغییر `agents_core.py` برای پشتیبانی از نحو ساده ابزار: کاربر می‌نویسد `#tool:get_time` و عامل، خروجی ابزار را پیش از تولید به بافت اضافه می‌کند.

### ۴. گردش‌کار هماهنگ‌شده (۶ دقیقه)

ایجاد `samples/05-agents/orchestrator.py`:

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

### ۵. پروژه آغازین: گسترش `05-agent-architecture` (۷ دقیقه)

افزودن:
1. لایه حافظه پایدار (برای نمونه، ثبت الحاقی گفت‌وگوها به‌صورت JSON lines)
2. معیار ارزیابی ساده: صحت اطلاعات / وضوح / جای‌نگهدارهای سبک نگارش
3. رابط کاربری Chainlit اختیاری (دو زبانه: گفت‌وگو و ردیابی‌ها)
4. ماشین حالت به سبک LangGraph اختیاری (در صورت افزودن وابستگی) برای تصمیم‌گیری‌های شاخه‌ای

## فهرست بررسی اعتبارسنجی

```powershell
foundry run qwen3-0.6b
python samples/05-agents/orchestrator.py
```

انتظار می‌رود خروجی خط لوله ساختاریافته و یادداشت تزریق ابزار دریافت شود.

## مروری بر راهبردهای حافظه

| لایه | کاربرد | نمونه |
|-------|---------|---------|
| کوتاه‌مدت | تداوم گفت‌وگو | آخرین N پیام |
| رویدادی | بازیابی جلسه | JSON برای هر جلسه |
| معنایی | بازیابی بلندمدت | ذخیره‌گاه برداریِ خلاصه‌ها |
| دفترچه موقت | گام‌های استدلال | زنجیره فکری درون‌خطی (خصوصی) |

## نقاط اتصال ارزیابی (مفهومی)

```python
evaluation = {
  "factuality": None,  # manual or heuristic
  "clarity": None,
  "style": None,
  "latency_sec": generation_time,
  "model": model_used
}
```

## عیب‌یابی

| مشکل | علت | راهکار |
|-------|------|------------|
| پاسخ‌های تکراری | پنجره بافت بیش‌ازحد بزرگ است/کوچک | تنظیم پارامتر پنجره حافظه |
| ابزار فراخوانی نمی‌شود | نحو نادرست | از `#tool:tool_name` قالب استفاده کنید |
| هماهنگ‌سازی کند | چندین مدل سرد | پرامپت‌های گرم‌سازی پیش از اجرا |

## منابع

- کیت توسعه نرم‌افزاری Foundry Local: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- LangGraph (مفهومی اختیاری): https://github.com/langchain-ai/langgraph
- Chainlit: https://docs.chainlit.io

---

**مدت جلسه**: ۳۰ دقیقه  
**درجه دشواری**: پیشرفته

## سناریوی نمونه و تطبیق کارگاه

| متن کارگاه | سناریو | هدف | نمونه پرامپت |
|-----------------|----------|-----------|----------------|
| `samples/session05/agents_orchestrator.py` / `notebooks/session05_agents_orchestrator.ipynb` | ربات پژوهش دانش که خلاصه‌هایی مناسب مدیران تهیه می‌کند | خط لوله دو عاملی (پژوهش ← پرداخت ویرایشی) با مدل‌های متمایز اختیاری | توضیح دهید چرا استنتاج لبه‌ای برای انطباق با مقررات اهمیت دارد. |
| (گسترش‌یافته) `tools.py` مفهوم | افزودن ابزارهای برآورد زمان و توکن | نمایش الگوی سبک‌وزن فراخوانی ابزار | #ابزار:get_time |

### روایت سناریو
تیم مستندسازی انطباق به خلاصه‌های داخلی سریعی نیاز دارد که از دانش محلی تهیه شوند، بی‌آنکه پیش‌نویس‌ها به سرویس‌های ابری فرستاده شوند. عامل پژوهشگر نکته‌های واقعی و موجز را گردآوری می‌کند؛ عامل ویراستار متن را برای وضوح بیشتر مدیران بازنویسی می‌کند. می‌توان نام‌های مستعار متمایز مدل را برای بهینه‌سازی تأخیر اختصاص داد (SLM سریع) در برابر پالایش سبکی (مدل بزرگ‌تر فقط در صورت نیاز).

### نمونه محیط چندمدلی
```powershell
cd Workshop/samples
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=gpt-oss-20b
python -m session05.agents_orchestrator
```

### ساختار ردیابی (اختیاری)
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

هر گام را برای امتیازدهی بعدی بر اساس معیارها در یک فایل JSONL ذخیره کنید.

### بهبودهای اختیاری

| تم | بهبود | مزیت | طرح کلی پیاده‌سازی |
|-------|------------|---------|-----------------------|
| نقش‌های چندمدلی | مدل‌های متمایز برای هر عامل (`AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR`) | تخصص‌گرایی و سرعت | انتخاب نام مستعار از متغیرهای محیطی، فراخوانی `chat_once` با نام مستعار مختص هر نقش |
| ردیابی‌های ساختاریافته | ردیابی JSON از هر کنش(ابزار، ورودی، تأخیر، توکن‌ها) | اشکال‌زدایی و ارزیابی | افزودن دیکشنری به فهرست؛ نوشتن `.jsonl` در پایان |
| ماندگاری حافظه | بافت گفت‌وگوی قابل بارگذاری مجدد | تداوم جلسه | تخلیه محتوا `Agent.memory` به `sessions/<ts>.json` |
| ثبت ابزارها | کشف پویای ابزارها | گسترش‌پذیری | نگهداری `TOOLS` دیکشنری و وارسی نام‌ها/توضیحات |
| تلاش مجدد و مکث تصاعدی | زنجیره‌های طولانیِ مقاوم | کاهش خطاهای گذرا | پیچیدن `act` با try/except به‌همراه مکث تصاعدی |
| امتیازدهی بر اساس معیارها | برچسب‌های کیفی خودکار | پیگیری بهبودها | مرحله ثانویه با این پرامپت به مدل: «وضوح را از ۱ تا ۵ ارزیابی کن» |
| حافظه برداری | بازیابی معنایی | بافت غنی بلندمدت | جاسازی خلاصه‌ها و بازیابی top-k در پیام سیستمی |
| پاسخ‌های جریانی | پاسخ‌دهی سریع‌تر از دید کاربر | بهبود تجربه کاربری | پس از فراهم‌شدن امکانش، از استریمینگ استفاده کنید و توکن‌های جزئی را تخلیه کنید |
| آزمون‌های قطعی | کنترل پسرفت | یکپارچه‌سازی مداوم پایدار | اجرا با `temperature=0`، بذرهای ثابت پرامپت |
| شاخه‌بندی موازی | کاوش سریع‌تر | توان عملیاتی | استفاده از `concurrent.futures` برای گام‌های مستقل عامل‌ها |

#### نمونه رکورد ردیابی

```python
trace.append({
    "agent": agent.name,
    "input": prompt,
    "output_tokens": getattr(usage,'completion_tokens',None),
    "latency_ms": round((end-start)*1000,2),
    "tools_used": list(tool_calls)
})
```

#### پرامپت ارزیابی ساده

```python
score_prompt = f"Rate clarity (1-5) ONLY as a number for this answer:\n{answer}"
rating, _ = chat_once(PRIMARY_ALIAS, messages=[{"role":"user","content":score_prompt}], max_tokens=4, temperature=0)
```

ذخیره‌سازی (`answer`, `rating`) جفت‌ها برای ساخت نمودار تاریخی کیفیت.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->