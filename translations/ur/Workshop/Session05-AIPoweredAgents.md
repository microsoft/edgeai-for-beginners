# سیشن 5: Foundry Local کے ساتھ AI سے چلنے والے ایجنٹس تیزی سے بنائیں

## خلاصہ

Foundry Local کے کم تاخیر والے، رازداری کے تحفظ کرنے والے رن ٹائم سے فائدہ اٹھاتے ہوئے متعدد کرداروں والے AI ایجنٹس ڈیزائن اور منظم کریں۔ آپ ایجنٹ کے کردار، میموری کی حکمتِ عملیاں، ٹول چلانے کے طریقے، اور عمل درآمد کے گراف متعین کریں گے۔ اس سیشن میں ایسے بنیادی ڈھانچے کے پیٹرنز متعارف کرائے جائیں گے جنہیں آپ Chainlit یا LangGraph کے ساتھ بڑھا سکتے ہیں۔ ابتدائی پروجیکٹ موجودہ ایجنٹ آرکیٹیکچر نمونے کو بڑھا کر میموری برقرار رکھنے اور جانچ کے ہُکس شامل کرتا ہے۔

## سیکھنے کے مقاصد

- **کردار متعین کریں**: سسٹم پرامپٹس اور صلاحیتوں کی حدود
- **میموری نافذ کریں**: قلیل مدتی (گفتگو)، طویل مدتی (ویکٹر / فائل)، عارضی اسکریچ پیڈز
- **ورک فلو کا بنیادی ڈھانچہ بنائیں**: ترتیبی، شاخ دار، اور متوازی ایجنٹ مراحل
- **ٹولز ضم کریں**: ہلکے پھلکے فنکشن ٹول کالنگ کا طریقہ
- **جانچ کریں**: بنیادی ٹریس اور روبریک کی بنیاد پر نتائج کی درجہ بندی

## ضروریات

- سیشن 1 تا 4 مکمل ہوں
- Python کے ساتھ `foundry-local-sdk`, `openai`، اختیاری طور پر `chainlit`
- مقامی ماڈلز چل رہے ہوں (کم از کم `qwen3-0.6b`)

### کراس پلیٹ فارم ماحول کا کوڈ ٹکڑا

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

اگر macOS سے ریموٹ Windows ہوسٹ سروس پر ایجنٹس چلائے جا رہے ہوں:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## ڈیمو کا خاکہ (30 منٹ)

### 1. ایجنٹ کے کردار اور میموری متعین کریں (7 منٹ)

بنائیں `samples/05-agents/agents_core.py`:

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

### 2. CLI کے ذریعے بنیادی ڈھانچہ بنانے کا طریقہ (3 منٹ)

```powershell
python samples/05-agents/agents_core.py
```

### 3. ٹول کالنگ شامل کریں (7 منٹ)

اس کے ساتھ توسیع کریں `samples/05-agents/tools.py`:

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

ترمیم کریں `agents_core.py` تاکہ سادہ ٹول نحو کی اجازت ہو: صارف لکھے `#tool:get_time` اور ایجنٹ تخلیق سے پہلے ٹول کے نتائج کو سیاق و سباق میں شامل کرے۔

### 4. مربوط ورک فلو (6 منٹ)

بنائیں `samples/05-agents/orchestrator.py`:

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

### 5. ابتدائی پروجیکٹ: توسیع کریں `05-agent-architecture` (7 منٹ)

شامل کریں:
1. مستقل میموری کی تہہ (مثلاً گفتگوؤں کو JSON لائنوں میں شامل کرتے جانا)
2. سادہ جانچ کا روبریک: حقائق کی درستگی / وضاحت / انداز کے لیے عارضی جگہیں
3. اختیاری Chainlit فرنٹ اینڈ (دو ٹیب: گفتگو اور ٹریسز)
4. اختیاری LangGraph طرز کی اسٹیٹ مشین (اگر انحصار شامل کر رہے ہوں) شاخ بندی کے فیصلوں کے لیے

## توثیق کی فہرست

```powershell
foundry run qwen3-0.6b
python samples/05-agents/orchestrator.py
```

نتیجے میں ٹول کے اندراج کے نوٹ کے ساتھ منظم پائپ لائن آؤٹ پٹ متوقع ہے۔

## میموری کی حکمتِ عملیوں کا جائزہ

| تہہ | مقصد | مثال |
|-------|---------|---------|
| قلیل مدتی | مکالمے کا تسلسل | آخری N پیغامات |
| اقساطی | سیشن کی یادداشت | ہر سیشن کے لیے JSON |
| معنوی | طویل مدتی بازیافت | خلاصوں کا ویکٹر اسٹور |
| اسکریچ پیڈ | استدلال کے مراحل | ان لائن سلسلۂ فکر (نجی) |

## جانچ کے ہُکس (تصوری)

```python
evaluation = {
  "factuality": None,  # manual or heuristic
  "clarity": None,
  "style": None,
  "latency_sec": generation_time,
  "model": model_used
}
```

## مسائل کا ازالہ

| مسئلہ | وجہ | حل |
|-------|------|------------|
| بار بار دہرائے گئے جوابات | سیاق و سباق کی ونڈو بہت بڑی ہے/چھوٹی | میموری ونڈو کا پیرامیٹر ایڈجسٹ کریں |
| ٹول نہیں چلایا گیا | غلط نحو | یہ فارمیٹ استعمال کریں `#tool:tool_name` فارمیٹ |
| آرکیسٹریشن سست ہے | متعدد ماڈلز ٹھنڈی حالت میں ہیں | پہلے سے گرم کرنے کے پرامپٹس چلائیں |

## حوالہ جات

- Foundry Local SDK: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- LangGraph (اختیاری تصور): https://github.com/langchain-ai/langgraph
- Chainlit: https://docs.chainlit.io

---

**سیشن کا دورانیہ**: 30 منٹ  
**مشکل کی سطح**: اعلیٰ

## نمونہ منظرنامہ اور ورکشاپ کی مطابقت

| ورکشاپ کا اسکرپٹ | منظرنامہ | مقصد | مثالی پرامپٹ |
|-----------------|----------|-----------|----------------|
| `samples/session05/agents_orchestrator.py` / `notebooks/session05_agents_orchestrator.ipynb` | علمی تحقیق کا بوٹ جو انتظامی سطح کے قارئین کے لیے موزوں خلاصے تیار کرتا ہے | دو ایجنٹوں کی پائپ لائن (تحقیق → اداریاتی نکھار) اختیاری طور پر الگ الگ ماڈلز کے ساتھ | وضاحت کریں کہ تعمیل کے لیے ایج انفرنس کیوں اہم ہے۔ |
| (توسیعی) `tools.py` تصور | وقت اور ٹوکن کے تخمینے کے ٹولز شامل کریں | ہلکے پھلکے ٹول کالنگ کے طریقے کا مظاہرہ کریں | #ٹول:get_time |

### منظرنامے کی روداد
تعمیل کی دستاویزات کی ٹیم کو مقامی معلومات سے اخذ کردہ فوری اندرونی خلاصوں کی ضرورت ہے، اور وہ مسودے کلاؤڈ سروسز کو نہیں بھیجنا چاہتی۔ ایک تحقیقی ایجنٹ مختصر، حقائق پر مبنی نکات جمع کرتا ہے؛ ایک تدوینی ایجنٹ انہیں انتظامی سطح کے قارئین کے لیے واضح انداز میں دوبارہ لکھتا ہے۔ تاخیر کو بہتر بنانے کے لیے مختلف ماڈل عرفی نام مقرر کیے جا سکتے ہیں (تیز SLM) بمقابلہ اسلوبیاتی نکھار (صرف ضرورت پڑنے پر بڑا ماڈل).

### کثیر ماڈل ماحول کی مثال
```powershell
cd Workshop/samples
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=gpt-oss-20b
python -m session05.agents_orchestrator
```

### ٹریس کی ساخت (اختیاری)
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

بعد میں روبریک کے ذریعے درجہ بندی کے لیے ہر مرحلے کو JSONL فائل میں محفوظ کریں۔

### اختیاری بہتریاں

| موضوع | بہتری | فائدہ | نفاذ کا خاکہ |
|-------|------------|---------|-----------------------|
| کثیر ماڈل کردار | ہر ایجنٹ کے لیے الگ ماڈلز (`AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR`) | تخصص اور رفتار | ماحول کے متغیرات سے عرف منتخب کریں، اور کال کریں `chat_once` ہر کردار کے لیے مخصوص عرف کے ساتھ |
| منظم ٹریسز | ہر عمل کا JSON ٹریس(tool,input,latency,tokens) | ڈیبگنگ اور جانچ | لغت کو فہرست میں شامل کریں؛ لکھیں `.jsonl` اختتام پر |
| میموری کا مستقل ذخیرہ | دوبارہ لوڈ کیا جا سکنے والا مکالمے کا سیاق و سباق | سیشن کا تسلسل | ڈمپ کریں `Agent.memory` میں `sessions/<ts>.json` |
| ٹول رجسٹری | متحرک ٹول دریافت | قابلِ توسیع ہونا | برقرار رکھیں `TOOLS` dict اور ناموں کا معائنہ کریں/desc |
| دوبارہ کوشش اور بیک آف | طویل سلسلوں میں مضبوطی | عارضی ناکامیوں میں کمی | لپیٹیں `act` کے ساتھ try/except اور تیزی سے بڑھتے ہوئے بیک آف کے ساتھ |
| روبریک کے ذریعے درجہ بندی | خودکار معیاری لیبل | بہتریوں کا سراغ رکھیں | ثانوی مرحلے میں ماڈل سے پوچھیں: وضاحت کو 1 سے 5 تک درجہ دیں |
| ویکٹر میموری | معنوی یادداشت | وسیع طویل مدتی سیاق و سباق | خلاصوں کو ایمبیڈ کریں، اور سسٹم پیغام میں top-k بازیافت کریں |
| اسٹریمنگ جوابات | جواب تیزی سے آتا محسوس ہونا | UX میں بہتری | دستیاب ہونے پر اسٹریمنگ استعمال کریں اور جزوی ٹوکنز فوراً دکھائیں |
| متعین نتائج والے ٹیسٹس | ریگریشن پر قابو | مستحکم CI | چلائیں `temperature=0`، مقررہ prompt seeds کے ساتھ |
| متوازی شاخ بندی | تیز تر کھوج | تھروپٹ | استعمال کریں `concurrent.futures` آزاد ایجنٹ مراحل کے لیے |

#### ٹریس ریکارڈ کی مثال

```python
trace.append({
    "agent": agent.name,
    "input": prompt,
    "output_tokens": getattr(usage,'completion_tokens',None),
    "latency_ms": round((end-start)*1000,2),
    "tools_used": list(tool_calls)
})
```

#### سادہ جانچ کا پرامپٹ

```python
score_prompt = f"Rate clarity (1-5) ONLY as a number for this answer:\n{answer}"
rating, _ = chat_once(PRIMARY_ALIAS, messages=[{"role":"user","content":score_prompt}], max_tokens=4, temperature=0)
```

محفوظ کریں (`answer`, `rating`) معیاری تاریخچہ بنانے کے لیے جوڑوں کو۔

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->