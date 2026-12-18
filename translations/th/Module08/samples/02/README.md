# ตัวอย่าง 02: การผสานรวม OpenAI SDK

สาธิตการผสานรวมขั้นสูงกับ OpenAI Python SDK รองรับทั้ง Microsoft Foundry Local และ Azure OpenAI พร้อมการตอบกลับแบบสตรีมและการจัดการข้อผิดพลาดอย่างเหมาะสม

## ภาพรวม

ตัวอย่างนี้แสดงให้เห็นถึง:
- การสลับระหว่าง Foundry Local และ Azure OpenAI ได้อย่างราบรื่น
- การสตรีมผลลัพธ์การสนทนาเพื่อประสบการณ์ผู้ใช้ที่ดียิ่งขึ้น
- การใช้ FoundryLocalManager SDK อย่างถูกต้อง
- การจัดการข้อผิดพลาดและกลไกสำรองที่มีประสิทธิภาพ
- รูปแบบโค้ดที่พร้อมใช้งานจริง

เส้นทาง Azure cloud ใช้ Microsoft Foundry Models v1 API รุ่น GA ตั้งค่า
ปลายทาง resource โดยไม่มีพาธ ตัวอย่างจะต่อท้าย `/openai/v1/` และไม่
จำเป็นต้องตั้งค่า `api-version` ไว้

## ข้อกำหนดเบื้องต้น

- **Foundry Local**: ติดตั้งแล้ว (SDK จะโหลดโมเดลที่เลือกและสามารถเริ่มบริการ HTTP ที่เลือกใช้ได้)
- **Python**: เวอร์ชัน 3.11–3.13 พร้อมข้อกำหนด Module08 ที่ใช้ร่วมกันและ OpenAI SDK
- **Azure OpenAI**: ปลายทางและคีย์ API ที่ถูกต้อง (สำหรับการอนุมานบน cloud)

## การติดตั้ง

1. **ตั้งค่าสภาพแวดล้อม Python:**
   ```cmd
   cd Module08
   py -m venv .venv
   .venv\Scripts\activate
   ```

2. **ติดตั้งการขึ้นต่อกัน:**
   ```cmd
   pip install -r requirements.txt
   ```

3. **เลือกโมเดลในเครื่อง (ไม่บังคับ):** ตั้งค่า `MODEL` เป็นนามแฝงในแค็ตตาล็อก โดยค่าเริ่มต้นคือ `qwen3-0.6b`.

ตัวอย่างการสตรีมจะแจ้งเตือนเมื่อโมเดลไม่ส่งข้อความที่มองเห็นได้ หรือทำงานจนถึงขีดจำกัด
ขีดจำกัดเอาต์พุต การได้รับการตอบกลับ HTTP ที่สำเร็จไม่ได้หมายความว่าคำตอบจะสมบูรณ์เสมอไป
เมื่อใช้โมเดล Qwen3 ของ Foundry Local ซึ่งเป็นค่าเริ่มต้น quickstart จะเพิ่ม
`/no_think` สวิตช์ที่ระบุไว้ และใช้โทเค็นเอาต์พุตอย่างน้อย 512 โทเค็น เพื่อให้การสาธิตสั้น ๆ มีพื้นที่เพียงพอ
สำหรับแสดงข้อความ ส่วนผู้ให้บริการและนามแฝงโมเดลอื่น ๆ จะคงการตั้งค่าเดิมไว้

## กรณีการใช้งาน

### Foundry Local (ค่าเริ่มต้น)

**ตัวเลือกที่ 1: ใช้ FoundryLocalManager (แนะนำ)**
```cmd
# Automatic service discovery and model management
set MODEL=qwen3-0.6b
python samples\02\sdk_quickstart.py
```

### Azure OpenAI

```cmd
# Azure OpenAI configuration
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\02\sdk_quickstart.py
```

## สถาปัตยกรรมโค้ด

### รูปแบบโรงงานสำหรับสร้างไคลเอ็นต์

ตัวอย่างนี้ใช้รูปแบบโรงงานเพื่อสร้างไคลเอ็นต์ที่เหมาะสม:

```python
def create_foundry_client():
    """Load a local model and create its OpenAI-compatible client."""
    alias = os.environ.get("MODEL", "qwen3-0.6b")
    FoundryLocalManager.initialize(Configuration(app_name="edgeai-sample-02"))
    manager = FoundryLocalManager.instance
    model = manager.catalog.get_model(alias)
    model.download()
    model.load()
    manager.start_web_service()
    client = OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="none")
    return client, model.id, manager, model

# After local use: client.close(); manager.stop_web_service(); model.unload(); manager.close()

def create_azure_client():
    """Create Azure OpenAI client."""
    client = OpenAI(
        base_url=f"{endpoint.rstrip('/')}/openai/v1/",
        api_key=api_key
    )
    return client, model
```

### การตอบกลับแบบสตรีม

ตัวอย่างนี้สาธิตการสตรีมเพื่อสร้างการตอบกลับแบบเรียลไทม์:

```python
stream = client.chat.completions.create(
    model=model,
    messages=[{"role": "user", "content": prompt}],
    stream=True
)

for chunk in stream:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
```

## ตัวแปรสภาพแวดล้อม

### การกำหนดค่า Foundry Local

| ตัวแปร | คำอธิบาย | ค่าเริ่มต้น | จำเป็น |
|----------|-------------|---------|----------|
| `MODEL` | นามแฝง Foundry Local หรือชื่อการปรับใช้ Azure | `qwen3-0.6b` | ไม่ |

### การกำหนดค่า Azure OpenAI

| ตัวแปร | คำอธิบาย | ค่าเริ่มต้น | จำเป็น |
|----------|-------------|---------|----------|
| `AZURE_OPENAI_ENDPOINT` | ปลายทาง resource ของ Azure OpenAI | - | ใช่ |
| `AZURE_OPENAI_API_KEY` | คีย์ API ของ Azure OpenAI | - | ใช่ |
| `MODEL` | ชื่อการปรับใช้ Azure | `your-deployment-name` | ใช่ |

## คุณสมบัติขั้นสูง

### การค้นหาบริการอัตโนมัติ

ตัวอย่างจะตรวจหาบริการที่เหมาะสมโดยอัตโนมัติตามตัวแปรสภาพแวดล้อม:

1. **โหมด Azure**: หาก `AZURE_OPENAI_ENDPOINT` และ `AZURE_OPENAI_API_KEY` ได้รับการตั้งค่า
2. **Foundry Local**: จะใช้เป็นค่าเริ่มต้นเมื่อไม่ได้กำหนดค่าข้อมูลรับรอง Azure

### การจัดการข้อผิดพลาด

- ข้อความแสดงข้อผิดพลาดที่ชัดเจนเพื่อช่วยแก้ไขปัญหา
- ข้อความแสดงข้อผิดพลาดที่ชัดเจนเพื่อช่วยแก้ไขปัญหา
- การจัดการข้อยกเว้นสำหรับปัญหาเครือข่ายอย่างเหมาะสม
- การตรวจสอบตัวแปรสภาพแวดล้อมที่จำเป็น

## ข้อควรพิจารณาด้านประสิทธิภาพ

### ข้อแลกเปลี่ยนระหว่างการใช้งานในเครื่องกับ cloud

**ข้อดีของ Foundry Local:**
- ✅ ไม่มีค่าใช้จ่าย API
- ✅ ความเป็นส่วนตัวของข้อมูล (ไม่มีข้อมูลออกจากอุปกรณ์)
- ✅ เวลาแฝงต่ำสำหรับโมเดลที่รองรับ
- ✅ ใช้งานแบบออฟไลน์ได้

**ข้อดีของ Azure OpenAI:**
- ✅ เข้าถึงโมเดลขนาดใหญ่รุ่นล่าสุด
- ✅ ปริมาณงานที่รองรับสูงกว่า
- ✅ ไม่ต้องใช้ทรัพยากรประมวลผลในเครื่อง
- ✅ SLA ระดับองค์กร

## การแก้ไขปัญหา

### ปัญหาที่พบบ่อย

1. **ข้อผิดพลาดในการนำเข้า SDK:**
   ```cmd
   pip install foundry-local-sdk
   ```

2. **ข้อผิดพลาดในการตรวจสอบสิทธิ์ Azure:**
   ```cmd
   # Verify your endpoint format
   echo %AZURE_OPENAI_ENDPOINT%
   # Should be: https://your-resource.openai.azure.com
   ```

3. **ไม่มีโมเดล:**
   ```cmd
   # For Azure OpenAI
   # Check your deployment name in Azure Portal
   ```

### การตรวจสอบสถานะการทำงาน

```cmd
# Foundry Local starts its optional HTTP service through the Python SDK.

# Azure OpenAI
curl -H "api-key: %AZURE_OPENAI_API_KEY%" "%AZURE_OPENAI_ENDPOINT%/openai/v1/models"
```

## ขั้นตอนถัดไป

- **ตัวอย่าง 03**: การค้นหาโมเดลและการเปรียบเทียบประสิทธิภาพ
- **ตัวอย่าง 04**: การสร้างแอปพลิเคชัน RAG ด้วย Chainlit
- **ตัวอย่าง 05**: การประสานงานหลายเอเจนต์
- **ตัวอย่าง 06**: การกำหนดเส้นทางโมเดลในรูปแบบเครื่องมือ

## เอกสารอ้างอิง

- [เอกสารประกอบ Azure OpenAI](https://learn.microsoft.com/azure/ai-services/openai/)
- [วงจรการใช้งาน Microsoft Foundry Models v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [เอกสารอ้างอิง Foundry Local SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [เอกสารประกอบ OpenAI Python SDK](https://github.com/openai/openai-python)
- [คู่มือการสตรีมผลลัพธ์การทำงาน](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->