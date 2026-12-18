# เซสชัน 6: Foundry Local – โมเดลในฐานะเครื่องมือ

## บทคัดย่อ

ปฏิบัติต่อโมเดลเสมือนเครื่องมือที่นำมาประกอบใช้ร่วมกันได้ภายในเลเยอร์ปฏิบัติการ AI ในเครื่อง เซสชันนี้จะแสดงวิธีเชื่อมการเรียกใช้ SLM เฉพาะทางหลายตัว/และ LLM เข้าด้วยกัน เลือกส่งต่องานไปยังโมเดลตามความเหมาะสม และเปิดเผยอินเทอร์เฟซ SDK แบบรวมให้แอปพลิเคชันใช้งาน คุณจะสร้างตัวกำหนดเส้นทางโมเดลแบบเบา + ตัววางแผนงาน ผสานเข้ากับสคริปต์แอป และวางแนวทางการขยายไปยัง Azure AI Foundry สำหรับเวิร์กโหลดในระบบจริง

## วัตถุประสงค์การเรียนรู้

- **ทำความเข้าใจแนวคิด** โมเดลในฐานะเครื่องมือหน่วยย่อยที่มีการระบุความสามารถไว้
- **กำหนดเส้นทาง** คำขอตามเจตนา / การให้คะแนนตามฮิวริสติก
- **เชื่อมโยง** ผลลัพธ์ในงานหลายขั้นตอน (แยกย่อย → แก้ไข → ปรับปรุง)
- **ผสานรวม** API ไคลเอนต์แบบรวมสำหรับแอปพลิเคชันปลายทาง
- **ขยาย** การออกแบบไปยังคลาวด์ (สัญญาการใช้งานที่เข้ากันได้กับ OpenAI แบบเดียวกัน)

## ข้อกำหนดเบื้องต้น

- เรียนเซสชัน 1–5 จบแล้ว
- แคชโมเดลในเครื่องไว้หลายโมเดลแล้ว (เช่น `phi-4-mini`, `qwen2.5-coder-0.5b`, `qwen2.5-0.5b`)

### ตัวอย่างสภาพแวดล้อมข้ามแพลตฟอร์ม

Windows PowerShell:
```powershell
py -m venv .venv
 .\.venv\Scripts\Activate.ps1
pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

macOS / Linux:
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

ระยะไกล/การเข้าถึงบริการ VM จาก macOS:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## ลำดับการสาธิต (30 นาที)

### 1. การประกาศความสามารถของเครื่องมือ (5 นาที)

สร้าง `samples/06-tools/models_catalog.py`:

```python
CATALOG = {
  "phi-4-mini": {
    "capabilities": ["general", "reasoning", "summarize"],
    "priority": 2
  },
  "qwen2.5-coder-0.5b": {
    "capabilities": ["code", "refactor", "explain_code"],
    "priority": 1
  },
  "qwen2.5-0.5b": {
    "capabilities": ["fast", "classification", "lightweight"],
    "priority": 3
  }
}
```

### 2. การตรวจจับเจตนาและการกำหนดเส้นทาง (8 นาที)

สร้าง `samples/06-tools/router.py`:

```python
#!/usr/bin/env python3
"""Model-as-tool router using Foundry Local OpenAI-compatible endpoint."""
from openai import OpenAI
from models_catalog import CATALOG
import re

client = OpenAI(base_url="http://localhost:<port>/v1", api_key="not-needed")

INTENT_RULES = [
  (re.compile(r"code|function|refactor|bug|optimi", re.I), "code"),
  (re.compile(r"summari|abstract|tl;dr", re.I), "summarize"),
  (re.compile(r"classif|label|category", re.I), "classification"),
]

def detect_intent(prompt: str) -> str:
    for pat, intent in INTENT_RULES:
        if pat.search(prompt):
            return intent
    return "general"

def select_model(intent: str) -> str:
    # Score catalog: capability match first, then priority
    scored = []
    for name, meta in CATALOG.items():
        caps = meta["capabilities"]
        match = intent in caps
        scored.append((name, match, meta["priority"]))
    # Sort: match True first, then lowest priority value
    scored.sort(key=lambda t: (not t[1], t[2]))
    return scored[0][0]

def run(prompt: str):
    intent = detect_intent(prompt)
    model = select_model(intent)
    messages = [{"role": "user", "content": prompt}]
    max_tokens = 400
    if "qwen3" in model.casefold():
        # Ask Qwen3 for a direct answer and leave room for visible text.
        messages[0]["content"] += "\n/no_think"
        max_tokens = max(max_tokens, 512)

    resp = client.chat.completions.create(
        model=model,
        messages=messages,
        max_tokens=max_tokens,
        temperature=0.5
    )
    choice = resp.choices[0]
    output = choice.message.content or ""
    if choice.finish_reason == "length":
        print("[WARN] The response may be incomplete because it reached its output limit.")
    elif not output.strip():
        print("[WARN] The model returned no visible answer.")
    return {"intent": intent, "model": model, "output": output}

if __name__ == "__main__":
    tests = [
        "Refactor this Python function for readability",
        "Summarize the importance of local AI governance",
        "Classify this feedback: 'The UI is slow and confusing'"
    ]
    for t in tests:
        r = run(t)
        print(f"Prompt: {t}\nModel: {r['model']} (intent={r['intent']})\nOutput: {r['output'][:160]}...\n")
```

### 3. การเชื่อมโยงงานหลายขั้นตอน (7 นาที)

สร้าง `samples/06-tools/pipeline.py`:

```python
#!/usr/bin/env python3
"""Multi-step pipeline: plan -> solve -> refine using specialized models."""
from openai import OpenAI
from router import detect_intent, select_model

client = OpenAI(base_url="http://localhost:<port>/v1", api_key="not-needed")

def chat(model, content, temp=0.4):
    r = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": content}],
        max_tokens=350,
        temperature=temp
    )
    return r.choices[0].message.content

def pipeline(task: str):
    plan_model = select_model("general")
    plan = chat(plan_model, f"Break the task into 3 ordered steps. Task: {task}")
    steps = [s for s in plan.split('\n') if s.strip()][:3]
    outputs = []
    for step in steps:
        intent = detect_intent(step)
        model = select_model(intent)
        out = chat(model, step)
        outputs.append((step, model, out))
    refine_model = select_model("summarize")
    combined = '\n'.join(o[2] for o in outputs)
    refined = chat(refine_model, f"Condense results into a cohesive answer:\n{combined}")
    return {"plan": plan, "steps": outputs, "final": refined}

if __name__ == '__main__':
    result = pipeline("Generate a refactored version of a slow Python loop and summarize performance gains.")
    print("PLAN:\n", result['plan'])
    print("FINAL:\n", result['final'][:400])
```

### 4. โปรเจ็กต์เริ่มต้น: ปรับ `06-models-as-tools` (5 นาที)

การปรับปรุง:
- เพิ่มการรองรับโทเค็นแบบสตรีมมิง (อัปเดต UI แบบค่อยเป็นค่อยไป)
- เพิ่มการให้คะแนนความเชื่อมั่น: ความทับซ้อนทางคำศัพท์หรือเกณฑ์การให้คะแนนพรอมป์ต์
- ส่งออก JSON ของ trace (เจตนา → โมเดล → เวลาแฝง → การใช้โทเค็น)
- ใช้แคชซ้ำสำหรับขั้นตอนย่อยที่เกิดซ้ำ

### 5. แนวทางการขยายไปยัง Azure (5 นาที)

| เลเยอร์ | ในเครื่อง (Foundry) | คลาวด์ (Azure AI Foundry) | กลยุทธ์การเปลี่ยนผ่าน |
|-------|-----------------|--------------------------|---------------------|
| การกำหนดเส้นทาง | Python แบบฮิวริสติก | ไมโครเซอร์วิสที่ทำงานต่อเนื่อง | บรรจุลงคอนเทนเนอร์และปรับใช้ API |
| โมเดล | แคช SLM ไว้แล้ว | การปรับใช้ที่มีการจัดการ | จับคู่ชื่อในเครื่องกับ ID การปรับใช้ |
| การสังเกตการณ์ | สถิติ CLI/ด้วยตนเอง | การบันทึกและเมตริกแบบรวมศูนย์ | เพิ่มเหตุการณ์ trace แบบมีโครงสร้าง |
| ความปลอดภัย | เฉพาะโฮสต์ในเครื่อง | การยืนยันตัวตน Azure / เครือข่าย | ใช้ key vault สำหรับข้อมูลลับ |
| ค่าใช้จ่าย | ทรัพยากรของอุปกรณ์ | การเรียกเก็บเงินตามการใช้งาน | เพิ่มกลไกควบคุมงบประมาณ |

## รายการตรวจสอบการตรวจสอบความถูกต้อง

```powershell
foundry run phi-4-mini
foundry run qwen2.5-coder-0.5b
python samples/06-tools/router.py
python samples/06-tools/pipeline.py
```

คาดว่าจะมีการเลือกโมเดลตามเจตนาและผลลัพธ์สุดท้ายที่ผ่านการปรับปรุงแล้ว

## การแก้ไขปัญหา

| ปัญหา | สาเหตุ | วิธีแก้ไข |
|---------|-------|-----|
| ส่งงานทั้งหมดไปยังโมเดลเดียวกัน | กฎไม่รัดกุม | เพิ่มความครอบคลุมของ INTENT_RULES ชุด regex |
| ไปป์ไลน์ล้มเหลวกลางขั้นตอน | ไม่ได้โหลดโมเดลที่ต้องการ | เรียกใช้ `foundry run <model>` |
| ผลลัพธ์เชื่อมโยงกันไม่ดี | ไม่มีขั้นตอนปรับปรุง | เพิ่มการสรุป/ขั้นตอนตรวจสอบความถูกต้อง |

## เอกสารอ้างอิง

- Foundry Local SDK: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- เอกสาร Azure AI Foundry: https://learn.microsoft.com/azure/ai-foundry
- รูปแบบคุณภาพพรอมป์ต์: ดูเซสชัน 2

---

**ระยะเวลาเซสชัน**: 30 นาที  
**ระดับความยาก**: ผู้เชี่ยวชาญ

## ตัวอย่างสถานการณ์และการจับคู่กับเวิร์กช็อป

| สคริปต์เวิร์กช็อป / โน้ตบุ๊ก | สถานการณ์ | วัตถุประสงค์ | ชุดข้อมูล / แหล่งที่มาของแค็ตตาล็อก |
|------------------------------|----------|-----------|---------------------------|
| `samples/session06/models_router.py` / `notebooks/session06_models_router.ipynb` | ผู้ช่วยนักพัฒนาที่จัดการพรอมป์ต์ซึ่งมีเจตนาหลากหลาย (ปรับโครงสร้างโค้ด, สรุป, จัดประเภท) | การกำหนดเส้นทางตามเจตนาด้วยฮิวริสติก → ชื่อแทนโมเดล พร้อมการใช้โทเค็น | แบบอินไลน์ `CATALOG` + regex `RULES` |
| `samples/session06/models_pipeline.py` / `notebooks/session06_models_pipeline.ipynb` | การวางแผนหลายขั้นตอนและการปรับปรุงสำหรับงานช่วยเขียนโค้ดที่ซับซ้อน | แยกย่อย → ดำเนินการเฉพาะทาง → ขั้นตอนสรุปและปรับปรุง | เหมือนกัน `CATALOG`; ขั้นตอนที่ได้มาจากผลลัพธ์ของแผน |

### เรื่องราวสถานการณ์
เครื่องมือเพิ่มประสิทธิภาพการทำงานด้านวิศวกรรมได้รับงานหลากหลายประเภท เช่น ปรับโครงสร้างโค้ด สรุปบันทึกด้านสถาปัตยกรรม และจัดประเภทความคิดเห็น เพื่อลดเวลาแฝงและการใช้ทรัพยากร โมเดลทั่วไปขนาดเล็กจะวางแผนและสรุปผล โมเดลเฉพาะทางด้านโค้ดจะจัดการการปรับโครงสร้าง และโมเดลขนาดเบาที่รองรับการจัดประเภทจะใช้ติดป้ายกำกับความคิดเห็น สคริปต์ไปป์ไลน์สาธิตการเชื่อมโยงและการปรับปรุง ส่วนสคริปต์ตัวกำหนดเส้นทางจะแยกการกำหนดเส้นทางแบบปรับตามคำสั่งเดี่ยวออกมา

### ภาพรวมแค็ตตาล็อก
```python
CATALOG = {
    "phi-4-mini": {"capabilities": ["general", "summarize"], "priority": 2},
    "qwen2.5-coder-0.5b": {"capabilities": ["code", "refactor"], "priority": 1},
    "qwen2.5-0.5b": {"capabilities": ["classification", "fast"], "priority": 3}
}
```

### ตัวอย่างพรอมป์ต์ทดสอบ
```json
[
    "Refactor this Python function for readability",
    "Summarize the importance of small language models",
    "Classify this feedback: The UI is slow but pretty",
    "Generate a refactored version of a slow Python loop and summarize performance gains."
]
```

### ส่วนขยาย Trace (ไม่บังคับ)
เพิ่มบรรทัด JSON ของ trace สำหรับแต่ละขั้นตอนใน `models_pipeline.py`:
```python
trace.append({
    "step": step_idx,
    "intent": intent,
    "alias": alias,
    "latency_ms": round((end-start)*1000,2),
    "tokens": getattr(usage,'total_tokens',None)
})
```

### ฮิวริสติกการยกระดับ (แนวคิด)
หากแผนมีคำสำคัญอย่าง "optimize", "security" หรือความยาวของขั้นตอน > 280 ตัวอักษร → ยกระดับไปใช้โมเดลขนาดใหญ่ขึ้น (เช่น `gpt-oss-20b`) เฉพาะขั้นตอนนั้นเท่านั้น

### การปรับปรุงเพิ่มเติมที่ไม่บังคับ

| ด้าน | การปรับปรุง | คุณค่า | คำแนะนำ |
|------|-------------|-------|------|
| การแคช | ใช้ manager และ client objects ซ้ำ | ลดเวลาแฝงและค่าใช้จ่ายส่วนเกิน | ใช้ `workshop_utils.get_client` |
| เมตริกการใช้งาน | บันทึกโทเค็นและเวลาแฝงของแต่ละขั้นตอน | การทำโปรไฟล์และการปรับแต่งประสิทธิภาพ | จับเวลาการเรียกที่กำหนดเส้นทางแต่ละครั้ง แล้วเก็บในรายการ trace |
| การกำหนดเส้นทางแบบปรับตามสถานการณ์ | ความเชื่อมั่น / คำนึงถึงต้นทุน | สมดุลระหว่างคุณภาพกับต้นทุนได้ดีขึ้น | เพิ่มการให้คะแนน: หากพรอมป์ต์มี > N ตัวอักษร หรือ regex ตรงกับโดเมน → ยกระดับไปใช้โมเดลขนาดใหญ่ขึ้น |
| รีจิสทรีความสามารถแบบไดนามิก | โหลดแค็ตตาล็อกใหม่ขณะทำงาน | ไม่ต้องรีสตาร์ตและปรับใช้ใหม่ | โหลด `catalog.json` ขณะทำงาน; ตรวจสอบการประทับเวลาของไฟล์ |
| กลยุทธ์สำรอง | ความทนทานเมื่อเกิดข้อผิดพลาด | ความพร้อมใช้งานสูงขึ้น | ลองใช้ตัวหลัก → หากเกิดข้อยกเว้น ให้ใช้ชื่อแทนสำรอง |
| ไปป์ไลน์แบบสตรีมมิง | ได้รับผลตอบรับเร็ว | ปรับปรุง UX | สตรีมแต่ละขั้นตอนและบัฟเฟอร์อินพุตสำหรับการปรับปรุงขั้นสุดท้าย |
| การฝังเวกเตอร์เพื่อระบุเจตนา | กำหนดเส้นทางได้ละเอียดขึ้น | ความแม่นยำในการระบุเจตนาสูงขึ้น | ฝังพรอมป์ต์ จัดกลุ่ม และจับคู่เซนทรอยด์ → ความสามารถ |
| การส่งออก Trace | ติดตามสายงานได้ | การปฏิบัติตามข้อกำหนด/การรายงาน | สร้างบรรทัด JSON: ขั้นตอน, เจตนา, โมเดล, latency_ms, โทเค็น |
| การจำลองต้นทุน | ประมาณการก่อนขึ้นคลาวด์ | การวางแผนงบประมาณ | กำหนดต้นทุนสมมติ/โทเค็นต่อโมเดลและรวมยอดต่อหนึ่งงาน |
| โหมดกำหนดผลลัพธ์แน่นอน | ทำซ้ำได้อย่างสม่ำเสมอ | การเปรียบเทียบประสิทธิภาพที่คงที่ | สภาพแวดล้อม: `temperature=0`, จำนวนขั้นตอนคงที่ |

#### ตัวอย่างโครงสร้าง Trace

```python
trace.append({
  "step": idx,
  "intent": intent,
  "alias": alias,
  "latency_ms": round((end-start)*1000,2),
  "tokens": getattr(usage,'total_tokens',None)
})
```

#### ภาพร่างการยกระดับแบบปรับตามสถานการณ์

```python
if len(prompt) > 280 or 'compliance' in prompt.lower():
    # escalate to larger reasoning model if available
    alias = 'gpt-oss-20b'
```

#### การโหลดแค็ตตาล็อกโมเดลใหม่ขณะทำงาน

```python
import json, time, os
CATALOG_PATH = 'catalog.json'
last_mtime = 0
def get_catalog():
    global last_mtime, CATALOG
    m = os.path.getmtime(CATALOG_PATH)
    if m != last_mtime:
        CATALOG = json.load(open(CATALOG_PATH))
        last_mtime = m
    return CATALOG
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->