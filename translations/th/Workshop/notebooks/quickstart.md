# สมุดบันทึกเวิร์กช็อป - คู่มือเริ่มต้นฉบับย่อ

## สารบัญ

- [ข้อกำหนดเบื้องต้น](#prerequisites)
- [การตั้งค่าเริ่มต้น](#initial-setup)
- [เซสชัน 04: การเปรียบเทียบโมเดล](#session-04-model-comparison)
- [เซสชัน 05: ตัวประสานงานหลายเอเจนต์](#session-05-multi-agent-orchestrator)
- [เซสชัน 06: การกำหนดเส้นทางโมเดลตามเจตนา](#session-06-intent-based-model-routing)
- [ตัวแปรสภาพแวดล้อม](#environment-variables)
- [คำสั่งที่ใช้บ่อย](#common-commands)

---

## ข้อกำหนดเบื้องต้น

### 1. ติดตั้ง Foundry Local

**Windows:**
```bash
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**ตรวจสอบการติดตั้ง:**
```bash
foundry --version
```

### 2. ติดตั้งไลบรารี Python ที่จำเป็น

```bash
cd Workshop
pip install -r requirements.txt
```

หรือติดตั้งแยกทีละรายการ:
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0" numpy requests
```

---

## การตั้งค่าเริ่มต้น

### เริ่มบริการ Foundry Local

**จำเป็นต้องทำก่อนเรียกใช้สมุดบันทึกใดๆ:**

```bash
# Start the service
foundry server start

# Verify it's running
foundry server status
```

ผลลัพธ์ที่คาดหวัง:
```
✅ Service started successfully
Endpoint: http://localhost:<port>
```

### ดาวน์โหลดและโหลดโมเดล

สมุดบันทึกใช้โมเดลเหล่านี้เป็นค่าเริ่มต้น:

```bash
# Download models (first time only - may take several minutes)
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini
foundry model download qwen2.5-0.5b

# Load models into memory
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

### ตรวจสอบการตั้งค่า

```bash
# List loaded models
foundry model list

# Check service health
curl http://localhost:<port>/v1/models
```

---

## เซสชัน 04: การเปรียบเทียบโมเดล

### วัตถุประสงค์
เปรียบเทียบประสิทธิภาพระหว่างโมเดลภาษาขนาดเล็ก (SLM) และโมเดลภาษาขนาดใหญ่ (LLM).

### การตั้งค่าอย่างรวดเร็ว

```bash
# Start service (if not already running)
foundry server start

# Load required models
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

### การเรียกใช้สมุดบันทึก

1. **เปิด** `session04_model_compare.ipynb` ใน VS Code หรือ Jupyter
2. **เริ่มเคอร์เนลใหม่** (เคอร์เนล → เริ่มเคอร์เนลใหม่)
3. **เรียกใช้ทุกเซลล์** ตามลำดับ

### การกำหนดค่าหลัก

**โมเดลเริ่มต้น:**
- **SLM:** `phi-4-mini` (~RAM 4GB, ทำงานเร็วกว่า)
- **LLM:** `qwen2.5-1.5b` (~RAM 3GB, ปรับให้ใช้หน่วยความจำอย่างมีประสิทธิภาพ)

**ตัวแปรสภาพแวดล้อม (ไม่บังคับ):**
```python
import os
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'
```

### ผลลัพธ์ที่คาดหวัง

```
================================================================================
COMPARISON SUMMARY
================================================================================
Alias                Latency(s)      Tokens     Route
--------------------------------------------------------------------------------
phi-4-mini           1.234           150        chat.completions
qwen2.5-1.5b           2.456           180        chat.completions
================================================================================

💡 SLM is 1.99x faster than LLM for this prompt
```

### การปรับแต่ง

**ใช้โมเดลอื่น:**
```python
os.environ['SLM_ALIAS'] = 'phi-3.5-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
```

**พรอมป์ต์แบบกำหนดเอง:**
```python
os.environ['COMPARE_PROMPT'] = 'Explain quantum computing in simple terms'
```

### รายการตรวจสอบการตรวจสอบความถูกต้อง

- [ ] เซลล์ 12 แสดงโมเดลที่ถูกต้อง (phi-4-mini, qwen2.5-1.5b)
- [ ] เซลล์ 12 แสดงปลายทางที่ถูกต้อง (พอร์ต <port>)
- [ ] การตรวจวินิจฉัยในเซลล์ 16 ผ่าน (✅ บริการกำลังทำงาน)
- [ ] การตรวจสอบก่อนเริ่มในเซลล์ 20 ผ่าน (โมเดลทั้งสองพร้อมใช้งาน)
- [ ] การเปรียบเทียบในเซลล์ 22 เสร็จสมบูรณ์พร้อมค่าเวลาแฝง
- [ ] การตรวจสอบในเซลล์ 24 แสดง 🎉 การตรวจสอบทั้งหมดผ่าน!

### ระยะเวลาโดยประมาณ
- **การเรียกใช้ครั้งแรก:** 5-10 นาที (รวมเวลาดาวน์โหลดโมเดล)
- **การเรียกใช้ครั้งถัดไป:** 1-2 นาที

---

## เซสชัน 05: ตัวประสานงานหลายเอเจนต์

### วัตถุประสงค์
สาธิตการทำงานร่วมกันของหลายเอเจนต์โดยใช้ Foundry Local SDK — เอเจนต์ทำงานร่วมกันเพื่อสร้างผลลัพธ์ที่ปรับปรุงให้ดียิ่งขึ้น

### การตั้งค่าอย่างรวดเร็ว

```bash
# Start service
foundry server start

# Load models
foundry run phi-4-mini  # Primary model
foundry run qwen2.5-7b  # Optional: higher quality editor
```

### การเรียกใช้สมุดบันทึก

1. **เปิด** `session05_agents_orchestrator.ipynb`
2. **เริ่มเคอร์เนลใหม่**
3. **เรียกใช้ทุกเซลล์** ตามลำดับ

### การกำหนดค่าหลัก

**การตั้งค่าเริ่มต้น (ใช้โมเดลเดียวกันกับเอเจนต์ทั้งสอง):**
```python
PRIMARY_ALIAS = 'phi-4-mini'
EDITOR_ALIAS = 'phi-4-mini'  # Uses same model
```

**การตั้งค่าขั้นสูง (ใช้โมเดลต่างกัน):**
```python
import os
os.environ['AGENT_MODEL_PRIMARY'] = 'phi-4-mini'     # Fast for research
os.environ['AGENT_MODEL_EDITOR'] = 'qwen2.5-7b'      # High quality for editing
```

### สถาปัตยกรรม

```
User Question
    ↓
Researcher Agent (phi-4-mini)
  → Gathers bullet points
    ↓
Editor Agent (phi-4-mini or qwen2.5-7b)
  → Refines into executive summary
    ↓
Final Output
```

### ผลลัพธ์ที่คาดหวัง

```
================================================================================
[Pipeline] Question: Explain why edge AI matters for compliance.
================================================================================

[Stage 1: Research]
Output: • Edge AI processes data locally, reducing transmission...

[Stage 2: Editorial Refinement]
Output: Executive Summary: Edge AI enhances compliance by keeping data...

[FINAL OUTPUT]
Executive Summary: Edge AI enhances compliance by keeping sensitive data
on-premises and reduces latency through local processing.

[METADATA]
Models used: {'researcher': 'phi-4-mini', 'editor': 'phi-4-mini'}
```

### ส่วนขยาย

**เพิ่มเอเจนต์เพิ่มเติม:**
```python
critic = Agent(
    name='Critic',
    system='Review content for accuracy',
    client=client,
    model_id=model_id
)
```

**ทดสอบแบบกลุ่ม:**
```python
test_questions = [
    "What are benefits of local AI?",
    "How does RAG improve accuracy?",
]

for q in test_questions:
    result = pipeline(q, verbose=False)
    print(result['final'])
```

### ระยะเวลาโดยประมาณ
- **การเรียกใช้ครั้งแรก:** 3-5 นาที
- **การเรียกใช้ครั้งถัดไป:** 1-2 นาทีต่อคำถาม

---

## เซสชัน 06: การกำหนดเส้นทางโมเดลตามเจตนา

### วัตถุประสงค์
กำหนดเส้นทางพรอมป์ต์ไปยังโมเดลเฉพาะทางอย่างชาญฉลาดตามเจตนาที่ตรวจพบ

### การตั้งค่าอย่างรวดเร็ว

```bash
# Start service
foundry server start

# Load all routing models (CPU variants recommended)
foundry run qwen3-0.6b
foundry run phi-4-mini
foundry run phi-3.5-mini
```

**หมายเหตุ:** เซสชัน 06 ใช้โมเดล CPU เป็นค่าเริ่มต้นเพื่อให้เข้ากันได้สูงสุด

### การเรียกใช้สมุดบันทึก

1. **เปิด** `session06_models_router.ipynb`
2. **เริ่มเคอร์เนลใหม่**
3. **เรียกใช้ทุกเซลล์** ตามลำดับ

### การกำหนดค่าหลัก

**แค็ตตาล็อกเริ่มต้น (โมเดล CPU):**
```python
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

**ทางเลือก (โมเดล GPU):**
```python
# Uncomment GPU catalog in Cell #6 if you have sufficient VRAM (8GB+)
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

### การตรวจจับเจตนา

เราเตอร์ใช้รูปแบบ regex เพื่อตรวจจับเจตนา:

| เจตนา | ตัวอย่างรูปแบบ | กำหนดเส้นทางไปยัง |
|--------|-----------------|-----------|
| `code` | "refactor", "implement function" | phi-3.5-mini |
| `classification` | "categorize", "classify this" | qwen2.5-0.5b |
| `summarize` | "summarize", "tl;dr" | qwen3-0.6b |
| `general` | กรณีอื่นๆ ทั้งหมด | qwen3-0.6b |

### ผลลัพธ์ที่คาดหวัง

```
✓ Using CPU-optimized models (default configuration)
  Models: qwen3-0.6b, qwen2.5-0.5b, phi-3.5-mini

Routing prompts to specialized models...
============================================================

Prompt: Refactor this Python function for readability
  Intent: code           | Model: phi-3.5-mini
  Output: Here's a refactored version...
  Tokens: 156

Prompt: Categorize this email as urgent or normal
  Intent: classification | Model: qwen2.5-0.5b
  Output: Category: Normal
  Tokens: 45

✓ Success! All prompts routed correctly.
```

### การปรับแต่ง

**เพิ่มเจตนาแบบกำหนดเอง:**
```python
import re

# Add to RULES
RULES.append((re.compile('translate|翻译', re.I), 'translation'))

# Add capability to catalog
CATALOG['qwen3-0.6b']['capabilities'].append('translation')
```

**เปิดใช้การติดตามโทเค็น:**
```python
import os
os.environ['SHOW_USAGE'] = '1'
```

### เปลี่ยนไปใช้โมเดล GPU

หากคุณมี VRAM 8GB ขึ้นไป:

1. ใน **เซลล์ #6**, ใส่หมายเหตุปิดใช้งานแค็ตตาล็อก CPU
2. ยกเลิกหมายเหตุปิดใช้งานแค็ตตาล็อก GPU
3. โหลดโมเดล GPU:
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-0.5b
   foundry run phi-3.5-mini
   ```
4. เริ่มเคอร์เนลใหม่และเรียกใช้สมุดบันทึกอีกครั้ง

### ระยะเวลาโดยประมาณ
- **การเรียกใช้ครั้งแรก:** 5-10 นาที (การโหลดโมเดล)
- **การเรียกใช้ครั้งถัดไป:** 30-60 วินาทีต่อการทดสอบ

---

## ตัวแปรสภาพแวดล้อม

### การกำหนดค่าส่วนกลาง

ตั้งค่าก่อนเริ่ม Jupyter/VS Code:

**Windows (Command Prompt):**
```cmd
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
set SHOW_USAGE=1
set RETRY_ON_FAIL=1
```

**Windows (PowerShell):**
```powershell
$env:FOUNDRY_LOCAL_ENDPOINT="http://localhost:<port>/v1"
$env:SHOW_USAGE="1"
$env:RETRY_ON_FAIL="1"
```

**macOS/Linux:**
```bash
export FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
export SHOW_USAGE=1
export RETRY_ON_FAIL=1
```

### การกำหนดค่าในสมุดบันทึก

ตั้งค่าตอนเริ่มต้นของสมุดบันทึกใดก็ได้:

```python
import os

# Foundry Local configuration
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'

# Model selection
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'

# Agent models
os.environ['AGENT_MODEL_PRIMARY'] = 'phi-4-mini'
os.environ['AGENT_MODEL_EDITOR'] = 'qwen2.5-7b'

# Debugging
os.environ['SHOW_USAGE'] = '1'       # Show token usage
os.environ['RETRY_ON_FAIL'] = '1'    # Enable retries
os.environ['RETRY_BACKOFF'] = '2.0'  # Retry delay
```

---

## คำสั่งที่ใช้บ่อย

### การจัดการบริการ

```bash
# Start service
foundry server start

# Check status
foundry server status

# Stop service
foundry server stop

# View logs
foundry server logs
```

### การจัดการโมเดล

```bash
# List all available models in catalog
foundry model list

# List loaded models
foundry model list

# Download a model
foundry model download phi-4-mini

# Load a model
foundry run phi-4-mini

# Unload a model
foundry model unload phi-4-mini

# Remove a model
foundry cache remove phi-4-mini

# Get model info
foundry model info phi-4-mini
```

### การทดสอบปลายทาง

```bash
# Check service health
curl http://localhost:<port>/health

# List available models via API
curl http://localhost:<port>/v1/models

# Test model completion
# Use the exact variant ID returned by /v1/models, not the catalog alias.
curl http://localhost:<port>/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "qwen3-0.6b-generic-cpu:4",
    "messages": [{"role":"user","content":"Hello"}],
    "max_tokens": 50
  }'
```

### คำสั่งวินิจฉัย

```bash
# Check everything
foundry --version
foundry server status
foundry model list
foundry device info

# GPU status (NVIDIA)
nvidia-smi

# NPU status (Qualcomm)
foundry device info
```

---

## แนวทางปฏิบัติที่ดีที่สุด

### ก่อนเริ่มสมุดบันทึกใดๆ

1. **ตรวจสอบว่าบริการกำลังทำงาน:**
   ```bash
   foundry server status
   ```

2. **ตรวจสอบว่าโหลดโมเดลแล้ว:**
   ```bash
   foundry model list
   ```

3. **เริ่มเคอร์เนลสมุดบันทึกใหม่** หากเรียกใช้อีกครั้ง

4. **ล้างผลลัพธ์ทั้งหมด** เพื่อเริ่มการเรียกใช้ใหม่อย่างสะอาด

### การจัดการทรัพยากร

1. **ใช้โมเดล CPU เป็นค่าเริ่มต้น** เพื่อให้เข้ากันได้
2. **เปลี่ยนไปใช้โมเดล GPU** เฉพาะเมื่อคุณมี VRAM 8GB ขึ้นไป
3. **ปิดแอปพลิเคชัน GPU อื่นๆ** ก่อนเรียกใช้
4. **เปิดบริการไว้** ระหว่างเซสชันสมุดบันทึก
5. **ติดตามการใช้ทรัพยากร** ด้วย Task Manager / nvidia-smi

### การแก้ไขปัญหา

1. **ตรวจสอบบริการเป็นอันดับแรกเสมอ** ก่อนตรวจแก้ข้อผิดพลาดของโค้ด
2. **เริ่มเคอร์เนลใหม่** หากพบการกำหนดค่าที่ค้างจากเดิม
3. **เรียกใช้เซลล์วินิจฉัยอีกครั้ง** หลังจากเปลี่ยนแปลงใดๆ
4. **ตรวจสอบชื่อโมเดล** ให้ตรงกับโมเดลที่โหลดไว้
5. **ตรวจสอบพอร์ตปลายทาง** ให้ตรงกับสถานะบริการ

---

## ข้อมูลอ้างอิงฉบับย่อ: นามแฝงโมเดล

### โมเดลที่ใช้บ่อย

| นามแฝง | ขนาด | เหมาะสำหรับ | RAM/VRAM | รุ่นย่อย |
|-------|------|----------|----------|----------|
| `phi-4-mini` | ~4B | แชตทั่วไป, การสรุปความ | 4-6GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `phi-3.5-mini` | ~3.5B | การสร้างโค้ด, การปรับโครงสร้างโค้ด | 3-5GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `qwen2.5-1.5b` | ~3B | งานทั่วไป, มีประสิทธิภาพ | 3-4GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-1.5b` | ~1.5B | รวดเร็ว, ใช้ทรัพยากรน้อย | 2-3GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-0.5b` | ~0.5B | การจัดประเภท, ใช้ทรัพยากรน้อยมาก | 1-2GB | `-cpu`, `-cuda-gpu` |

### การตั้งชื่อรุ่นย่อย

- **ชื่อพื้นฐาน** (เช่น `phi-4-mini`): เลือกรุ่นย่อยที่เหมาะสมที่สุดกับฮาร์ดแวร์ของคุณโดยอัตโนมัติ
- **`-cpu`**: ปรับให้เหมาะกับ CPU ใช้งานได้ทุกที่
- **`-cuda-gpu`**: ปรับให้เหมาะกับ NVIDIA GPU ต้องใช้ VRAM 8GB ขึ้นไป
- **`-npu`**: ปรับให้เหมาะกับ Qualcomm NPU ต้องใช้ไดรเวอร์ NPU

**คำแนะนำ:** ใช้ชื่อพื้นฐาน (โดยไม่มีส่วนต่อท้าย) แล้วให้ Foundry Local เลือกรุ่นย่อยที่เหมาะสมที่สุดโดยอัตโนมัติ

---

## ตัวบ่งชี้ความสำเร็จ

คุณพร้อมใช้งานเมื่อเห็นสิ่งต่อไปนี้:

✅ `foundry server status` แสดงสถานะ "running"
✅ `foundry model list` แสดงโมเดลที่คุณต้องการ
✅ บริการเข้าถึงได้ที่ปลายทางที่ถูกต้อง
✅ การตรวจสอบสถานะตอบกลับ 200 OK
✅ เซลล์วินิจฉัยของสมุดบันทึกผ่าน
✅ ไม่มีข้อผิดพลาดในการเชื่อมต่อในผลลัพธ์

---

## ขอความช่วยเหลือ

### เอกสารประกอบ
- **ที่เก็บหลัก**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **ข้อมูลอ้างอิง CLI**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **การแก้ไขปัญหา**: ดู `troubleshooting.md` ในไดเรกทอรีนี้

### ปัญหาใน GitHub
- https://github.com/microsoft/Foundry-Local/issues
- https://github.com/microsoft/edgeai-for-beginners/issues

---

**อัปเดตล่าสุด:** 8 ตุลาคม 2025
**เวอร์ชัน:** สมุดบันทึกเวิร์กช็อป 2.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->