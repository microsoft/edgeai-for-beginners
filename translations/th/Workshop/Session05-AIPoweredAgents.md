# เซสชัน 5: สร้างเอเจนต์ที่ขับเคลื่อนด้วย AI ได้อย่างรวดเร็วด้วย Foundry Local

## บทคัดย่อ

ออกแบบและประสานการทำงานของเอเจนต์ AI หลายบทบาท โดยใช้รันไทม์ที่มีความหน่วงต่ำและช่วยรักษาความเป็นส่วนตัวของ Foundry Local คุณจะกำหนดบทบาทของเอเจนต์ กลยุทธ์หน่วยความจำ รูปแบบการเรียกใช้เครื่องมือ และกราฟการทำงาน เซสชันนี้จะแนะนำรูปแบบการวางโครงสร้างที่คุณสามารถต่อยอดด้วย Chainlit หรือ LangGraph ได้ โปรเจกต์เริ่มต้นต่อยอดจากตัวอย่างสถาปัตยกรรมเอเจนต์ที่มีอยู่ โดยเพิ่มการบันทึกหน่วยความจำอย่างถาวรและฮุกสำหรับการประเมินผล

## วัตถุประสงค์การเรียนรู้

- **กำหนดบทบาท**: พรอมป์ต์ระบบและขอบเขตความสามารถ
- **นำหน่วยความจำไปใช้**: ระยะสั้น (การสนทนา)ระยะยาว (เวกเตอร์ / ไฟล์)และพื้นที่ร่างชั่วคราว
- **วางโครงสร้างเวิร์กโฟลว์**: ขั้นตอนของเอเจนต์แบบลำดับ แตกแขนง และทำงานขนาน
- **ผสานรวมเครื่องมือ**: รูปแบบการเรียกใช้เครื่องมือฟังก์ชันแบบเบา
- **ประเมินผล**: การติดตามพื้นฐานและการให้คะแนนผลลัพธ์ตามเกณฑ์ประเมิน

## ข้อกำหนดเบื้องต้น

- เรียนเซสชัน 1–4 จบแล้ว
- Python พร้อม `foundry-local-sdk`, `openai`ไม่บังคับ `chainlit`
- มีโมเดลในเครื่องที่กำลังทำงาน (อย่างน้อย `qwen3-0.6b`)

### ตัวอย่างการตั้งค่าสภาพแวดล้อมข้ามแพลตฟอร์ม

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

หากเรียกใช้เอเจนต์จาก macOS โดยเชื่อมต่อกับบริการโฮสต์ระยะไกลบน Windows:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## ลำดับการสาธิต (30 นาที)

### 1. กำหนดบทบาทและหน่วยความจำของเอเจนต์ (7 นาที)

สร้าง `samples/05-agents/agents_core.py`:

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

### 2. รูปแบบการวางโครงสร้างด้วย CLI (3 นาที)

```powershell
python samples/05-agents/agents_core.py
```

### 3. เพิ่มการเรียกใช้เครื่องมือ (7 นาที)

ต่อยอดด้วย `samples/05-agents/tools.py`:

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

แก้ไข `agents_core.py` เพื่อรองรับไวยากรณ์เครื่องมือแบบง่าย: ผู้ใช้พิมพ์ `#tool:get_time` แล้วเอเจนต์จะขยายผลลัพธ์จากเครื่องมือให้เป็นบริบทก่อนสร้างคำตอบ

### 4. เวิร์กโฟลว์ที่ประสานการทำงาน (6 นาที)

สร้าง `samples/05-agents/orchestrator.py`:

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

### 5. โปรเจกต์เริ่มต้น: ต่อยอด `05-agent-architecture` (7 นาที)

เพิ่ม:
1. ชั้นหน่วยความจำถาวร (เช่น ต่อท้ายบทสนทนาในรูปแบบ JSON lines)
2. เกณฑ์ประเมินอย่างง่าย: ความถูกต้องตามข้อเท็จจริง / ความชัดเจน / ตัวแทนข้อความสำหรับรูปแบบการเขียน
3. ส่วนหน้า Chainlit (ไม่บังคับ) (สองแท็บ: บทสนทนาและร่องรอยการทำงาน)
4. เครื่องสถานะแบบ LangGraph (ไม่บังคับ) (หากเพิ่ม dependency) สำหรับการตัดสินใจเพื่อแตกแขนง

## รายการตรวจสอบการตรวจสอบความถูกต้อง

```powershell
foundry run qwen3-0.6b
python samples/05-agents/orchestrator.py
```

คาดว่าจะได้ผลลัพธ์ของไปป์ไลน์ที่มีโครงสร้าง พร้อมหมายเหตุเกี่ยวกับการแทรกเครื่องมือ

## ภาพรวมกลยุทธ์หน่วยความจำ

| ชั้น | วัตถุประสงค์ | ตัวอย่าง |
|-------|---------|---------|
| ระยะสั้น | ความต่อเนื่องของบทสนทนา | ข้อความ N รายการล่าสุด |
| เป็นตอน | เรียกคืนเซสชัน | JSON แยกตามเซสชัน |
| เชิงความหมาย | การค้นคืนระยะยาว | คลังเวกเตอร์ของสรุป |
| พื้นที่ร่างชั่วคราว | ขั้นตอนการให้เหตุผล | chain-of-thought ในบรรทัด (เป็นส่วนตัว) |

## ฮุกสำหรับการประเมินผล (เชิงแนวคิด)

```python
evaluation = {
  "factuality": None,  # manual or heuristic
  "clarity": None,
  "style": None,
  "latency_sec": generation_time,
  "model": model_used
}
```

## การแก้ไขปัญหา

| ปัญหา | สาเหตุ | วิธีแก้ไข |
|-------|------|------------|
| คำตอบซ้ำซาก | บริบทใหญ่เกินไป/เล็ก | ปรับค่าพารามิเตอร์ขนาดหน้าต่างหน่วยความจำ |
| ไม่มีการเรียกใช้เครื่องมือ | ไวยากรณ์ไม่ถูกต้อง | ใช้รูปแบบ `#tool:tool_name` นี้ |
| การประสานงานช้า | มีหลายโมเดลที่ยังไม่อุ่นเครื่อง | ส่งพรอมป์ต์อุ่นเครื่องล่วงหน้า |

## เอกสารอ้างอิง

- Foundry Local SDK: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- LangGraph (แนวคิดเพิ่มเติม (ไม่บังคับ)): https://github.com/langchain-ai/langgraph
- Chainlit: https://docs.chainlit.io

---

**ระยะเวลาเซสชัน**: 30 นาที  
**ระดับความยาก**: ขั้นสูง

## สถานการณ์ตัวอย่างและการเชื่อมโยงกับเวิร์กช็อป

| สคริปต์เวิร์กช็อป | สถานการณ์ | วัตถุประสงค์ | ตัวอย่างพรอมป์ต์ |
|-----------------|----------|-----------|----------------|
| `samples/session05/agents_orchestrator.py` / `notebooks/session05_agents_orchestrator.ipynb` | บอตค้นคว้าความรู้ที่จัดทำสรุปอ่านง่ายสำหรับผู้บริหาร | ไปป์ไลน์สองเอเจนต์ (ค้นคว้า → ปรับเกลาสำนวนเชิงบรรณาธิการ) โดยเลือกใช้โมเดลที่แตกต่างกันได้ (ไม่บังคับ) | อธิบายว่าเหตุใดการอนุมานที่เอดจ์จึงสำคัญต่อการปฏิบัติตามข้อกำหนด |
| (เพิ่มเติม) `tools.py` แนวคิด | เพิ่มเครื่องมือประมาณเวลาและจำนวนโทเค็น | สาธิตรูปแบบการเรียกใช้เครื่องมือแบบเบา | #เครื่องมือ:get_time |

### เรื่องราวของสถานการณ์
ทีมเอกสารด้านการปฏิบัติตามข้อกำหนดต้องการบรีฟภายในอย่างรวดเร็ว โดยอ้างอิงจากความรู้ในเครื่องและไม่ส่งฉบับร่างไปยังบริการคลาวด์ เอเจนต์นักวิจัยรวบรวมข้อเท็จจริงแบบสั้นกระชับ ส่วนเอเจนต์บรรณาธิการปรับถ้อยคำให้ชัดเจนสำหรับผู้บริหาร สามารถกำหนดชื่อแทนโมเดลที่แตกต่างกันเพื่อปรับความหน่วงให้เหมาะสม (SLM ที่รวดเร็ว) เทียบกับการปรับสำนวนให้ดีขึ้น (ใช้โมเดลขนาดใหญ่ขึ้นเมื่อจำเป็นเท่านั้น).

### ตัวอย่างสภาพแวดล้อมหลายโมเดล
```powershell
cd Workshop/samples
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=gpt-oss-20b
python -m session05.agents_orchestrator
```

### โครงสร้างร่องรอยการทำงาน (ไม่บังคับ)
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

บันทึกแต่ละขั้นตอนไว้ในไฟล์ JSONL เพื่อให้ให้คะแนนตามเกณฑ์ภายหลัง

### ส่วนเสริมที่ไม่บังคับ

| หัวข้อ | ส่วนเสริม | ประโยชน์ | แนวทางการนำไปใช้ |
|-------|------------|---------|-----------------------|
| บทบาทแบบหลายโมเดล | ใช้โมเดลที่แตกต่างกันในแต่ละเอเจนต์ (`AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR`) | ความเชี่ยวชาญเฉพาะด้านและความเร็ว | เลือกตัวแปรสภาพแวดล้อมของชื่อแทน แล้วเรียกใช้ `chat_once` โดยใช้ชื่อแทนเฉพาะบทบาท |
| ร่องรอยแบบมีโครงสร้าง | ร่องรอย JSON ของแต่ละการดำเนินการ(เครื่องมือ,อินพุต,เวลาแฝง,โทเค็น) | การดีบักและการประเมินผล | เพิ่ม dict ลงในรายการ แล้วเขียน `.jsonl` เมื่อจบ |
| การบันทึกหน่วยความจำอย่างถาวร | บริบทบทสนทนาที่โหลดกลับมาได้ | ความต่อเนื่องของเซสชัน | ดัมป์ `Agent.memory` ไปยัง `sessions/<ts>.json` |
| ทะเบียนเครื่องมือ | การค้นพบเครื่องมือแบบไดนามิก | ความสามารถในการขยาย | ดูแลรักษา `TOOLS` dict และตรวจสอบชื่อ/คำอธิบาย |
| การลองใหม่และการหน่วงเวลาแบบเพิ่มขึ้น | รองรับสายงานยาวได้อย่างทนทาน | ลดความล้มเหลวชั่วคราว | ครอบ `act` ด้วย try/และ except พร้อมการหน่วงเวลาแบบเอ็กซ์โพเนนเชียล |
| การให้คะแนนตามเกณฑ์ | ป้ายกำกับเชิงคุณภาพแบบอัตโนมัติ | ติดตามการปรับปรุง | พรอมป์ต์ให้โมเดลทำการประเมินรอบที่สอง: "ให้คะแนนความชัดเจน 1-5" |
| หน่วยความจำเวกเตอร์ | การเรียกคืนเชิงความหมาย | บริบทระยะยาวที่สมบูรณ์ยิ่งขึ้น | ฝังเวกเตอร์สรุป แล้วดึง top-k มาใส่ในข้อความระบบ |
| การตอบแบบสตรีม | รับรู้ว่าตอบสนองได้เร็วขึ้น | ปรับปรุง UX | ใช้การสตรีมเมื่อพร้อมใช้งาน และส่งโทเค็นบางส่วนออกมา |
| การทดสอบแบบกำหนดผลลัพธ์แน่นอน | ควบคุมการถดถอย | CI ที่เสถียร | เรียกใช้ด้วย `temperature=0`และค่า seed ของพรอมป์ต์ที่กำหนดไว้ |
| การแตกแขนงแบบขนาน | สำรวจได้เร็วขึ้น | ปริมาณงาน | ใช้ `concurrent.futures` สำหรับขั้นตอนของเอเจนต์ที่เป็นอิสระต่อกัน |

#### ตัวอย่างระเบียนร่องรอย

```python
trace.append({
    "agent": agent.name,
    "input": prompt,
    "output_tokens": getattr(usage,'completion_tokens',None),
    "latency_ms": round((end-start)*1000,2),
    "tools_used": list(tool_calls)
})
```

#### พรอมป์ต์ประเมินผลอย่างง่าย

```python
score_prompt = f"Rate clarity (1-5) ONLY as a number for this answer:\n{answer}"
rating, _ = chat_once(PRIMARY_ALIAS, messages=[{"role":"user","content":score_prompt}], max_tokens=4, temperature=0)
```

บันทึก (`answer`, `rating`) คู่ข้อมูลเพื่อสร้างกราฟคุณภาพย้อนหลัง

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->