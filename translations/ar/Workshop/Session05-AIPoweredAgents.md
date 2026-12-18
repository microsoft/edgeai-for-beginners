# الجلسة 5: إنشاء وكلاء مدعومين بالذكاء الاصطناعي بسرعة باستخدام Foundry Local

## الملخص

صمّم وكلاء ذكاء اصطناعي متعددي الأدوار ونظّمهم بالاستفادة من بيئة التشغيل منخفضة الكمون والحافظة للخصوصية في Foundry Local. ستحدد أدوار الوكلاء واستراتيجيات الذاكرة وأنماط استدعاء الأدوات ورسوم التنفيذ. تقدم الجلسة أنماطًا أولية يمكنك توسيعها باستخدام Chainlit أو LangGraph. يوسّع المشروع التمهيدي عينة بنية الوكلاء الحالية بإضافة استمرار الذاكرة وخطافات التقييم.

## أهداف التعلّم

- **تحديد الأدوار**: مطالبات النظام وحدود القدرات
- **تنفيذ الذاكرة**: قصيرة الأمد (المحادثة)، وطويلة الأمد (متجهية / ملف)، ومسودات مؤقتة
- **إنشاء سير العمل الأولي**: خطوات وكلاء متتابعة ومتفرعة ومتوازية
- **دمج الأدوات**: نمط خفيف الوزن لاستدعاء الأدوات البرمجية
- **التقييم**: تتبّع أساسي مع تقييم النتائج وفق معايير محددة

## المتطلبات الأساسية

- إكمال الجلسات من 1 إلى 4
- Python مع `foundry-local-sdk`, `openai`، واختياريًا `chainlit`
- نماذج محلية قيد التشغيل (واحد على الأقل `qwen3-0.6b`)

### مقتطف بيئة متعدد المنصات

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

إذا كنت تشغّل الوكلاء من macOS باستخدام خدمة مضيف Windows بعيدة:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## مسار العرض التوضيحي (30 دقيقة)

### 1. تحديد أدوار الوكلاء والذاكرة (7 دقائق)

أنشئ `samples/05-agents/agents_core.py`:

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

### 2. نمط إنشاء الهيكل باستخدام CLI (3 دقائق)

```powershell
python samples/05-agents/agents_core.py
```

### 3. إضافة استدعاء الأدوات (7 دقائق)

وسّع باستخدام `samples/05-agents/tools.py`:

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

عدّل `agents_core.py` للسماح بصياغة بسيطة للأدوات: يكتب المستخدم `#tool:get_time` ويُدرج الوكيل مخرجات الأداة في السياق قبل التوليد.

### 4. سير عمل منسّق (6 دقائق)

أنشئ `samples/05-agents/orchestrator.py`:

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

### 5. المشروع التمهيدي: توسيع `05-agent-architecture` (7 دقائق)

أضف:
1. طبقة ذاكرة دائمة (مثل إلحاق المحادثات بصيغة JSON lines)
2. معايير تقييم بسيطة: الدقة الواقعية / الوضوح / عناصر نائبة للأسلوب
3. واجهة أمامية اختيارية باستخدام Chainlit (علامتا تبويب: المحادثة والتتبّعات)
4. آلة حالات بأسلوب LangGraph اختيارية (عند إضافة اعتماد) لقرارات التفرّع

## قائمة التحقق من الصحة

```powershell
foundry run qwen3-0.6b
python samples/05-agents/orchestrator.py
```

توقّع مخرجات خط أنابيب منظّمة تتضمن ملاحظة حول إدراج الأداة.

## نظرة عامة على استراتيجيات الذاكرة

| الطبقة | الغرض | مثال |
|-------|---------|---------|
| قصيرة الأمد | استمرارية الحوار | آخر N رسائل |
| حلقية | استرجاع الجلسة | JSON لكل جلسة |
| دلالية | استرجاع طويل الأمد | مخزن متجهات للملخصات |
| مسودة | خطوات الاستدلال | سلسلة تفكير مضمّنة (خاص) |

## خطافات التقييم (تصوري)

```python
evaluation = {
  "factuality": None,  # manual or heuristic
  "clarity": None,
  "style": None,
  "latency_sec": generation_time,
  "model": model_used
}
```

## استكشاف الأخطاء وإصلاحها

| المشكلة | السبب | الحل |
|-------|------|------------|
| إجابات متكررة | نافذة السياق كبيرة جدًا/صغيرة | اضبط معلمة نافذة الذاكرة |
| لم تُستدعَ الأداة | صياغة غير صحيحة | استخدم تنسيق `#tool:tool_name` ‏ |
| تنسيق بطيء | نماذج متعددة باردة | شغّل مطالبات الإحماء مسبقًا |

## المراجع

- مجموعة تطوير برامج Foundry Local: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- LangGraph (مفهوم اختياري): https://github.com/langchain-ai/langgraph
- Chainlit: https://docs.chainlit.io

---

**مدة الجلسة**: 30 دقيقة  
**مستوى الصعوبة**: متقدم

## سيناريو نموذجي ومواءمة الورشة

| نص الورشة | السيناريو | الهدف | مثال على المطالبة |
|-----------------|----------|-----------|----------------|
| `samples/session05/agents_orchestrator.py` / `notebooks/session05_agents_orchestrator.ipynb` | روبوت بحث معرفي يُنتج ملخصات ملائمة للمسؤولين التنفيذيين | خط أنابيب من وكيلين (بحث ← تنقيح تحريري) مع إمكانية استخدام نماذج متميزة | اشرح أهمية الاستدلال الطرفي للامتثال. |
| (موسّع) `tools.py` مفهوم | إضافة أدوات لتقدير الوقت والرموز | عرض نمط خفيف الوزن لاستدعاء الأدوات | #الأداة:get_time |

### سرد السيناريو
يحتاج فريق توثيق الامتثال إلى موجزات داخلية سريعة مستندة إلى المعرفة المحلية، من دون إرسال المسودات إلى الخدمات السحابية. يجمع وكيل البحث نقاطًا واقعية موجزة؛ ثم يعيد وكيل التحرير صياغتها لتكون واضحة للمسؤولين التنفيذيين. يمكن تعيين أسماء مستعارة متميزة للنماذج لتحسين زمن الاستجابة (نموذج لغوي صغير سريع) مقابل تنقيح أسلوبي (نموذج أكبر عند الحاجة فقط).

### مثال على بيئة متعددة النماذج
```powershell
cd Workshop/samples
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=gpt-oss-20b
python -m session05.agents_orchestrator
```

### بنية التتبّع (اختياري)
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

احفظ كل خطوة في ملف JSONL لتقييمها لاحقًا وفق المعايير.

### تحسينات اختيارية

| الموضوع | التحسين | الفائدة | مخطط التنفيذ |
|-------|------------|---------|-----------------------|
| أدوار متعددة النماذج | نماذج متميزة لكل وكيل (`AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR`) | التخصص والسرعة | حدّد الأسماء المستعارة في متغيرات البيئة، واستدعِ `chat_once` باستخدام اسم مستعار خاص بكل دور |
| تتبّعات منظّمة | تتبّع JSON لكل إجراء(الأداة، والمدخلات، وزمن الاستجابة، والرموز) | تصحيح الأخطاء والتقييم | ألحِق القاموس بقائمة؛ واكتبها `.jsonl` في النهاية |
| استمرار الذاكرة | سياق حوار قابل لإعادة التحميل | استمرارية الجلسة | أفرغ `Agent.memory` إلى `sessions/<ts>.json` |
| سجل الأدوات | اكتشاف الأدوات ديناميكيًا | قابلية التوسّع | احتفِظ بـ `TOOLS` قاموس واستطلع الأسماء/الأوصاف |
| إعادة المحاولة والتراجع التدريجي | سلاسل طويلة أكثر موثوقية | تقليل الإخفاقات العابرة | غلّف `act` باستخدام try/وexcept مع تراجع أسي |
| التقييم وفق المعايير | تسميات نوعية آلية | تتبّع التحسينات | مطالبة نموذج في مرحلة ثانوية: «قيّم الوضوح من 1 إلى 5» |
| ذاكرة متجهية | استرجاع دلالي | سياق طويل الأمد غني | ضمّن الملخصات واسترجع أعلى k منها ضمن رسالة النظام |
| ردود متدفقة | استجابة أسرع في نظر المستخدم | تحسين تجربة المستخدم | استخدم البث عند توفره وأرسل الرموز الجزئية فورًا |
| اختبارات حتمية | التحكم في التراجعات | تكامل مستمر مستقر | شغّل باستخدام `temperature=0`وبذور مطالبات ثابتة |
| التفرّع المتوازي | استكشاف أسرع | معدل الإنجاز | استخدم `concurrent.futures` لخطوات الوكلاء المستقلة |

#### مثال على سجل التتبّع

```python
trace.append({
    "agent": agent.name,
    "input": prompt,
    "output_tokens": getattr(usage,'completion_tokens',None),
    "latency_ms": round((end-start)*1000,2),
    "tools_used": list(tool_calls)
})
```

#### مطالبة تقييم بسيطة

```python
score_prompt = f"Rate clarity (1-5) ONLY as a number for this answer:\n{answer}"
rating, _ = chat_once(PRIMARY_ALIAS, messages=[{"role":"user","content":score_prompt}], max_tokens=4, temperature=0)
```

احفظ (`answer`, `rating`) الأزواج لإنشاء رسم بياني تاريخي للجودة.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->