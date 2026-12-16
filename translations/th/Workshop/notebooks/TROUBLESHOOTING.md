# สมุดบันทึกเวิร์กช็อป - คู่มือแก้ไขปัญหา

## สารบัญ

- [ปัญหาทั่วไปและวิธีแก้ไข](#common-issues-and-solutions)
- [ปัญหาเฉพาะของเซสชัน 04](#session-04-specific-issues)
- [ปัญหาเฉพาะของเซสชัน 05](#session-05-specific-issues)
- [ปัญหาเฉพาะของเซสชัน 06](#session-06-specific-issues)
- [ปัญหาเฉพาะด้านฮาร์ดแวร์](#hardware-specific-issues)
- [คำสั่งวินิจฉัย](#diagnostic-commands)
- [ขอความช่วยเหลือ](#getting-help)

---

## ปัญหาทั่วไปและวิธีแก้ไข

### 🔴 หน่วยความจำ CUDA ไม่เพียงพอ

**ข้อความแสดงข้อผิดพลาด:**
```
CUDA failure 2: out of memory
```

**สาเหตุหลัก:** GPU มี VRAM ไม่เพียงพอสำหรับโหลดโมเดล

**วิธีแก้ไข:**

#### ตัวเลือกที่ 1: ใช้เวอร์ชันสำหรับ CPU (แนะนำ)
```python
# In your notebook, update the CATALOG to use CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

#### ตัวเลือกที่ 2: ใช้โมเดลขนาดเล็กลงบน GPU
```python
# Use only the smallest model
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['general','code','summarize','classification'],'priority':1},
}
```

#### ตัวเลือกที่ 3: ล้างหน่วยความจำ GPU
```bash
# Close other GPU-intensive applications
# Check GPU memory usage
nvidia-smi

# Restart Foundry Local service
foundry server stop
foundry server start
```

#### ตัวเลือกที่ 4: เพิ่มหน่วยความจำ GPU (หากทำได้)
- ปิดแท็บเบราว์เซอร์ โปรแกรมตัดต่อวิดีโอ หรือแอปอื่น ๆ ที่ใช้ GPU
- ลดเอฟเฟ็กต์ภาพของ Windows
- ใช้ GPU แยก หากมีทั้ง GPU ในตัวและ GPU แยก

---

### 🔴 APIConnectionError: เกิดข้อผิดพลาดในการเชื่อมต่อ

**ข้อความแสดงข้อผิดพลาด:**
```
APIConnectionError: Connection error
[Retry 1/2] Setup failed for 'phi-4-mini': APIConnectionError: Connection error.
```

**สาเหตุหลัก:** บริการ Foundry Local ไม่ได้ทำงานหรือไม่สามารถเข้าถึงได้

**วิธีแก้ไข:**

#### ขั้นตอนที่ 1: ตรวจสอบสถานะบริการ
```bash
foundry server status
```

#### ขั้นตอนที่ 2: เริ่มบริการหากหยุดทำงาน
```bash
foundry server start
```

#### ขั้นตอนที่ 3: ตรวจสอบ Endpoint
```bash
# Check what port the service is using
foundry server status

# Test with curl (adjust port if different)
curl http://localhost:<port>/health
curl http://localhost:<port>/health
```

#### ขั้นตอนที่ 4: โหลดโมเดลที่จำเป็น
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### ขั้นตอนที่ 5: เริ่ม Kernel ของ Notebook ใหม่
หลังจากเริ่มบริการและโหลดโมเดลแล้ว ให้เริ่ม Kernel ของ Notebook ใหม่และเรียกใช้เซลล์ทั้งหมดอีกครั้ง

---

### 🔴 ไม่พบโมเดลในแค็ตตาล็อก

**ข้อความแสดงข้อผิดพลาด:**
```
ValueError: Model phi-3.5-mini not found in the catalog.
[ERROR] Model 'phi-4-mini' not found in the catalog
```

**สาเหตุหลัก:** ยังไม่ได้ดาวน์โหลดหรือโหลดโมเดลใน Foundry Local

**วิธีแก้ไข:**

#### ตัวเลือกที่ 1: ดาวน์โหลดและโหลดโมเดล
```bash
# List available models
foundry model list

# Download the model if not present
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the model into memory
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### ตัวเลือกที่ 2: ใช้โหมดเลือกอัตโนมัติ
อัปเดต CATALOG ให้ใช้ชื่อโมเดลพื้นฐาน (โดยไม่มี `-cpu` คำต่อท้าย):

```python
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

Foundry Local SDK จะเลือกเวอร์ชันที่เหมาะสมที่สุดโดยอัตโนมัติ (CPU, GPU หรือ NPU) สำหรับฮาร์ดแวร์ของคุณ

---

### 🔴 HttpResponseError: 500 - โหลดโมเดลไม่สำเร็จ

**ข้อความแสดงข้อผิดพลาด:**
```
HttpResponseError: 500 - Failed loading model
```

**สาเหตุหลัก:** ไฟล์โมเดลเสียหายหรือไม่เข้ากันกับฮาร์ดแวร์

**วิธีแก้ไข:**

#### ดาวน์โหลดโมเดลอีกครั้ง
```bash
# Remove corrupted model
foundry cache remove phi-3.5-mini

# Download fresh copy
foundry model download phi-3.5-mini
```

#### ใช้เวอร์ชันอื่น
```bash
# Try CPU variant instead
foundry run phi-3.5-mini
```

---

### 🔴 ImportError: ไม่พบโมดูล

**ข้อความแสดงข้อผิดพลาด:**
```
ModuleNotFoundError: No module named 'foundry_local_sdk'
```

**สาเหตุหลัก:** ยังไม่ได้ติดตั้งแพ็กเกจ foundry-local-sdk

**วิธีแก้ไข:**

```bash
# Install SDK
pip install foundry-local-sdk==2.5.0

# Verify installation
pip show foundry-local-sdk
python -c "from foundry_local_sdk import Configuration, FoundryLocalManager; print('SDK OK')"
```

---

### � คำขอแรกทำงานช้า

**อาการ:** การสร้างผลลัพธ์ครั้งแรกใช้เวลา 30 วินาทีขึ้นไป แต่คำขอถัดไปทำงานเร็ว

**สาเหตุหลัก:** นี่เป็นพฤติกรรมปกติ บริการกำลังโหลดโมเดลเข้าสู่หน่วยความจำเมื่อได้รับคำขอครั้งแรก

**วิธีแก้ไข:**

#### โหลดโมเดลล่วงหน้า
```bash
# Download models you'll use before running notebooks
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the models you need
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

#### เปิดบริการทิ้งไว้
```bash
# Start service manually and leave it running
foundry server start
```

---

## ปัญหาเฉพาะของเซสชัน 04

### กำหนดค่าพอร์ตไม่ถูกต้อง

**ปัญหา:** Notebook ใช้ Endpoint ที่ล้าสมัยหรือไม่ถูกต้อง

**วิธีแก้ไข:**

1. ตรวจสอบว่า Foundry Local ใช้ Endpoint ใด:
```bash
foundry server status
# Use the URL shown in the status output.
```

2. อัปเดตเซลล์ 10 ใน Notebook:
```python
ENDPOINT = os.getenv('FOUNDRY_LOCAL_ENDPOINT', 'http://localhost:<port>/v1')
# Replace <port> with your actual port
```

3. เริ่ม Kernel ใหม่ แล้วเรียกใช้เซลล์ 6, 8, 10, 12, 16, 20, 22 อีกครั้ง

---

### เลือกโมเดลไม่ถูกต้อง

**ปัญหา:** Notebook แสดง gpt-oss-20b หรือ qwen2.5-7b แทน qwen2.5-1.5b

**วิธีแก้ไข:**

1. เริ่ม Kernel ของ Notebook ใหม่ (ล้างสถานะตัวแปรเดิม)
2. เรียกใช้เซลล์ 10 อีกครั้ง (ตั้งชื่อแทนโมเดล)
3. เรียกใช้เซลล์ 12 อีกครั้ง (แสดงการกำหนดค่า)
4. **ตรวจสอบ:** เซลล์ 12 ควรแสดง `LLM Model: qwen2.5-1.5b`

---

### เซลล์วินิจฉัยทำงานไม่สำเร็จ

**ปัญหา:** เซลล์ 16 แสดงข้อความ "❌ ไม่พบบริการ Foundry Local!"

**วิธีแก้ไข:**

1. ตรวจสอบว่าบริการกำลังทำงาน:
```bash
foundry server status
```

2. ทดสอบ Endpoint ด้วยตนเอง:
```bash
curl http://localhost:<port>/v1/models
```

3. หาก curl ใช้งานได้ แต่ Notebook ใช้ไม่ได้:
   - เริ่ม Kernel ของ Notebook ใหม่
   - เรียกใช้เซลล์ตามลำดับอีกครั้ง: 6, 8, 10, 12, 14, 16

4. หาก curl ใช้งานไม่ได้:
   - เริ่มบริการ: `foundry server start`
   - โหลดโมเดล: `foundry run phi-4-mini` และ `foundry run qwen2.5-1.5b`

---

### การตรวจสอบก่อนเริ่มทำงานไม่สำเร็จ

**ปัญหา:** เซลล์ 20 แสดงข้อผิดพลาดในการเชื่อมต่อ แม้ว่าการวินิจฉัยจะผ่าน

**วิธีแก้ไข:**

1. ตรวจสอบว่าโหลดโมเดลแล้ว:
```bash
foundry model list
# Should show phi-4-mini and qwen2.5-1.5b
```

2. หากไม่มีโมเดล:
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

3. เรียกใช้เซลล์ 20 อีกครั้งหลังจากโหลดโมเดลแล้ว

---

### การเปรียบเทียบล้มเหลวโดยมีค่า None

**ปัญหา:** เซลล์ 22 ทำงานเสร็จ แต่แสดงค่าความหน่วงเป็น None

**วิธีแก้ไข:**

1. ตรวจสอบว่าการตรวจสอบก่อนเริ่มทำงานผ่านแล้ว (เซลล์ 20)
2. เรียกใช้เซลล์ 22 อีกครั้ง โมเดลอาจต้องวอร์มเครื่องเมื่อได้รับคำขอครั้งแรก
3. ตรวจสอบว่าโหลดโมเดลทั้งสองแล้ว: `foundry model list`

---

## ปัญหาเฉพาะของเซสชัน 05

### Agent ใช้โมเดลผิด

**ปัญหา:** Agent ไม่ได้ใช้โมเดลที่คาดไว้

**วิธีแก้ไข:**

ตรวจสอบการกำหนดค่า:
```python
# Check which models are assigned
print(f"Researcher: {researcher.model_id}")
print(f"Editor: {editor.model_id}")
```

หากโมเดลไม่ถูกต้อง ให้เริ่ม Kernel ใหม่

---

### บริบทหน่วยความจำล้น

**ปัญหา:** การตอบกลับของ Agent แย่ลงเมื่อเวลาผ่านไป

**วิธีแก้ไข:** จัดการให้อัตโนมัติแล้ว โดย Agent จะเก็บไว้ในหน่วยความจำเฉพาะ 6 ข้อความล่าสุด

---

## ปัญหาเฉพาะของเซสชัน 06

### สับสนระหว่างโมเดล CPU กับ GPU

**ปัญหา:** เกิดข้อผิดพลาด CUDA เมื่อใช้การกำหนดค่าเริ่มต้น

**วิธีแก้ไข:** ขณะนี้การกำหนดค่าเริ่มต้นใช้โมเดล CPU หากพบข้อผิดพลาด CUDA:

1. ตรวจสอบว่าคุณใช้แค็ตตาล็อก CPU เริ่มต้น:
```python
# Cell should show CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

2. เริ่ม Kernel ใหม่และเรียกใช้เซลล์ทั้งหมดอีกครั้ง

---

### การตรวจจับเจตนาไม่ทำงาน

**ปัญหา:** พรอมต์ถูกส่งไปยังโมเดลผิด

**วิธีแก้ไข:**

ทดสอบการตรวจจับเจตนา:
```python
# Run the intent detection test cell
for prompt in test_prompts:
    intent = detect_intent(prompt)
    print(f"{prompt[:50]}... → {intent}")
```

อัปเดต RULES หากจำเป็นต้องปรับรูปแบบ

---

## ปัญหาเฉพาะด้านฮาร์ดแวร์

### GPU NVIDIA

**ตรวจสอบสถานะ GPU:**
```bash
nvidia-smi
```

**ปัญหาทั่วไป:**
- **ไดรเวอร์ล้าสมัย**: อัปเดตไดรเวอร์ NVIDIA
- **เวอร์ชัน CUDA ไม่ตรงกัน**: ติดตั้ง Foundry Local ใหม่
- **หน่วยความจำ GPU กระจัดกระจาย**: รีสตาร์ตระบบ

### NPU ของ Qualcomm

**ตรวจสอบสถานะ NPU:**
```bash
foundry device info
```

**ปัญหาทั่วไป:**
- **ไม่ได้ติดตั้งไดรเวอร์ NPU**: ติดตั้งไดรเวอร์ NPU ของ Qualcomm
- **ไม่มีเวอร์ชัน NPU ให้ใช้**: ใช้เวอร์ชัน CPU
- **Windows เวอร์ชันเก่าเกินไป**: อัปเดตเป็น Windows 11 เวอร์ชันล่าสุด

### ระบบที่ใช้ CPU เท่านั้น

**โมเดลที่แนะนำ:**
```python
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','general'],'priority':2},
}
```

**เคล็ดลับด้านประสิทธิภาพ:**
- ใช้โมเดลที่เล็กที่สุด
- ลด max_tokens
- เผื่อเวลาให้คำขอแรกทำงานนานขึ้น

---

## คำสั่งวินิจฉัย

### ตรวจสอบทุกอย่าง
```bash
# Service status
foundry server status

# List models
foundry model list

# Device info
foundry device info

# Version info
foundry --version

# Health check
curl http://localhost:<port>/health
```

### ใน Python
```python
# Check SDK import
try:
    from foundry_local_sdk import Configuration, FoundryLocalManager
    print('✓ SDK imported')
except ImportError as e:
    print(f'✗ SDK import failed: {e}')

# Check service connectivity
from openai import OpenAI

try:
    client = OpenAI(base_url='http://localhost:<port>/v1', api_key='test')
    models = client.models.list()
    print(f'✓ Service reachable, {len(list(models.data))} models available')
except Exception as e:
    print(f'✗ Service not reachable: {e}')
```

---

## ขอความช่วยเหลือ

### 1. ตรวจสอบบันทึก
```bash
# Windows
foundry server logs

# Or check Windows Event Viewer
# Application Logs -> Microsoft-FoundryLocal
```

### 2. ปัญหาใน GitHub
- ค้นหาปัญหาที่มีอยู่: https://github.com/microsoft/Foundry-Local/issues
- สร้างปัญหาใหม่พร้อมข้อมูลต่อไปนี้:
  - ข้อความแสดงข้อผิดพลาด (ข้อความฉบับเต็ม)
  - ผลลัพธ์ของ `foundry server status`
  - ผลลัพธ์ของ `foundry --version`
  - GPU/ข้อมูล NPU (nvidia-smi และอื่น ๆ)
  - ขั้นตอนสำหรับทำให้เกิดปัญหาซ้ำ

### 3. เอกสารประกอบ
- **ที่เก็บหลัก**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **เอกสารอ้างอิง CLI**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **การแก้ไขปัญหา**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-troubleshooting.md

---

## รายการตรวจสอบการแก้ไขด่วน

เมื่อเกิดปัญหา ให้ลองทำตามลำดับนี้:

- [ ] ตรวจสอบว่าบริการกำลังทำงาน: `foundry server status`
- [ ] เริ่มบริการใหม่: `foundry server stop && foundry server start`
- [ ] ตรวจสอบว่ามีโมเดลอยู่: `foundry model list | grep phi-4-mini`
- [ ] โหลดโมเดลที่จำเป็น: `foundry run phi-4-mini`
- [ ] ตรวจสอบหน่วยความจำ GPU: `nvidia-smi` (หากใช้ NVIDIA)
- [ ] ใช้ชื่อแทนพื้นฐานที่รองรับ CPU เช่น `qwen3-0.6b`; ให้แค็ตตาล็อกเลือกเวอร์ชันให้
- [ ] เริ่ม Kernel ของ Notebook ใหม่
- [ ] ล้างเอาต์พุตของ Notebook แล้วเรียกใช้เซลล์ทั้งหมดอีกครั้ง
- [ ] ติดตั้ง SDK ใหม่: `pip install --upgrade --force-reinstall foundry-local-sdk==2.5.0`
- [ ] รีบูตระบบ (ทางเลือกสุดท้าย)

---

## เคล็ดลับการป้องกันปัญหา

### แนวทางปฏิบัติที่ดีที่สุด

1. **ตรวจสอบบริการก่อนเสมอ:**
   ```bash
   foundry server status
   ```

2. **ใช้เวอร์ชัน CPU เป็นค่าเริ่มต้น:**
   ```python
   CATALOG = {
       'qwen3-0.6b': {...},
       'qwen2.5-0.5b': {...},
   }
   ```

3. **โหลดโมเดลล่วงหน้าก่อนเรียกใช้ Notebook:**
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-1.5b
   ```

4. **เปิดบริการทิ้งไว้:**
   - อย่าหยุด/แล้วเริ่มบริการใหม่โดยไม่จำเป็น
   - ปล่อยให้บริการทำงานเบื้องหลังระหว่างเซสชัน

5. **ตรวจสอบการใช้ทรัพยากร:**
   - ตรวจสอบหน่วยความจำ GPU ก่อนเริ่มทำงาน
   - ปิดแอปพลิเคชันที่ใช้ GPU ซึ่งไม่จำเป็น
   - ใช้ตัวจัดการงาน / nvidia-smi

6. **อัปเดตเป็นประจำ:**
   ```bash
   winget upgrade Microsoft.FoundryLocal
   pip install --upgrade foundry-local-sdk==2.5.0
   ```

---

**อัปเดตล่าสุด:** 8 ตุลาคม 2025

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->