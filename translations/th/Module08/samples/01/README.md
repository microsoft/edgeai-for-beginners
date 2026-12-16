# ตัวอย่าง 01: แชตด่วนผ่าน OpenAI SDK

ตัวอย่างแชตอย่างง่ายที่สาธิตการใช้ OpenAI SDK ร่วมกับ Microsoft Foundry Local เพื่ออนุมานผลด้วย AI ในเครื่อง

## ภาพรวม

ตัวอย่างนี้แสดงวิธี:
- ใช้ OpenAI Python SDK กับ Foundry Local
- จัดการการกำหนดค่าทั้ง Azure OpenAI และ Foundry ในเครื่อง
- ใช้การจัดการข้อผิดพลาดและกลยุทธ์สำรองอย่างเหมาะสม
- ใช้ FoundryLocalManager เพื่อจัดการบริการ

## ข้อกำหนดเบื้องต้น

- **Foundry Local**: ติดตั้งแล้วและเรียกใช้ได้จาก PATH
- **Python**: 3.11–3.13 (ข้อกำหนดของ shared Module08)
- **โมเดล**: นามแฝงโมเดลที่พร้อมใช้งานใน Foundry Local (ค่าเริ่มต้น: `qwen3-0.6b`)

## การติดตั้ง

1. **ตั้งค่าสภาพแวดล้อม Python:**
   ```cmd
   cd Module08
   py -m venv .venv
   .venv\Scripts\activate
   ```

2. **ติดตั้งการพึ่งพา:**
   ```cmd
   pip install -r requirements.txt
   ```

3. **เลือกโมเดล (ไม่บังคับ):** กำหนด `MODEL` เป็นนามแฝงในแค็ตตาล็อก Foundry Local SDK จะดาวน์โหลดและโหลดโมเดลดังกล่าว

## การใช้งาน

### Foundry Local (ค่าเริ่มต้น)

```cmd
# Using FoundryLocalManager (recommended)
python samples\01\chat_quickstart.py "Explain what Foundry Local is"

# Select another catalog alias
set MODEL=qwen2.5-0.5b
python samples\01\chat_quickstart.py "Write a welcome message"
```

### Azure OpenAI

เส้นทางคลาวด์ใช้ API Microsoft Foundry Models v1 ที่พร้อมใช้งานทั่วไป ที่
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; ไม่จำเป็นต้องตั้งค่าเวอร์ชัน API ที่ระบุวันที่

```cmd
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\01\chat_quickstart.py "Hello from Azure OpenAI"
```

## คุณสมบัติของโค้ด

### การผสานรวม FoundryLocalManager

ตัวอย่างนี้ใช้ SDK อย่างเป็นทางการของ Foundry Local เพื่อจัดการบริการอย่างเหมาะสม:

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

# Initialize Foundry Local
FoundryLocalManager.initialize(Configuration(app_name="edgeai-sample-01"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen3-0.6b")
model.download()
model.load()
manager.start_web_service()
client = OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="none")
# After use: client.close(); manager.stop_web_service(); model.unload(); manager.close()
```

### การจัดการข้อผิดพลาด

ตัวอย่างนี้รายงานข้อผิดพลาดในการโหลดโมเดลและคำขอ โดยยังใช้ Azure OpenAI ได้เมื่อกำหนดค่าเอนด์พอยต์และคีย์ไว้

## ตัวแปรสภาพแวดล้อม

| ตัวแปร | คำอธิบาย | ค่าเริ่มต้น | จำเป็น |
|----------|-------------|---------|----------|
| `MODEL` | นามแฝง Foundry Local หรือชื่อการติดตั้งใช้งาน Azure | `qwen3-0.6b` | ไม่ |
| `AZURE_OPENAI_ENDPOINT` | เอนด์พอยต์ทรัพยากร Azure OpenAI โดยไม่รวม `/openai/v1/` | - | สำหรับ Azure |
| `AZURE_OPENAI_API_KEY` | คีย์ API ของ Azure OpenAI | - | สำหรับ Azure |

## การแก้ไขปัญหา

### ปัญหาที่พบบ่อย

1. **ข้อผิดพลาดในการนำเข้า SDK:** ติดตั้งข้อกำหนด Module08 เวอร์ชันที่ตรึงไว้

2. **การเชื่อมต่อถูกปฏิเสธ:**
   - ตรวจสอบว่านามแฝงในแค็ตตาล็อกที่เลือกพร้อมใช้งานและติดตั้งรันไทม์ในเครื่องแล้ว

3. **ไม่พบโมเดล:**
   - แสดงรายการโมเดลที่พร้อมใช้งาน: `foundry model ls`
   - ตรวจสอบนามแฝงด้วย `manager.catalog.list_models()` แล้วลองดาวน์โหลดอีกครั้ง

### การตรวจสอบ

```cmd
# The SDK starts the optional HTTP service and discovers its URL.
```

## เอกสารอ้างอิง

- [เอกสารประกอบ Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [OpenAI Python SDK](https://github.com/openai/openai-python)
- [GitHub ของ Foundry Local](https://github.com/microsoft/Foundry-Local)
- [ข้อมูลอ้างอิง API ที่เข้ากันได้กับ OpenAI](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->