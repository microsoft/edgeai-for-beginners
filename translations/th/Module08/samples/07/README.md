# ตัวอย่าง Foundry Local ในรูปแบบ API

ตัวอย่างนี้ใช้ Foundry Local v2 Python SDK เพื่อโหลดโมเดลจากแค็ตตาล็อกและเริ่มบริการ HTTP เสริม จากนั้นสาธิตรูปแบบการผสานรวม HTTP โดยตรง

## ภาพรวม

ตัวอย่างนี้อ้างอิงรูปแบบการใช้งาน Foundry Local อย่างเป็นทางการของ Microsoft และมีฟีเจอร์ดังนี้:
- การผสานรวม REST API โดยตรงกับ FoundryLocalManager
- การติดตั้งใช้งานไคลเอ็นต์ HTTP แบบกำหนดเอง
- การจัดการโมเดลและการตรวจสอบสถานะการทำงาน
- การจัดการการตอบกลับแบบสตรีมและแบบไม่สตรีม
- การจัดการข้อผิดพลาดและตรรกะการลองใหม่ที่พร้อมสำหรับใช้งานจริง

## ข้อกำหนดเบื้องต้น

1. **การติดตั้ง Foundry Local**
   ```powershell
   # Install from GitHub releases
   winget install Microsoft.FoundryLocal
   ```

2. **การพึ่งพาของ Python**
   ```bash
   pip install foundry-local-sdk==2.5.0 requests aiohttp
   ```
   ใช้ Python 3.11–3.13 ร่วมกับข้อกำหนดของ Module08

## สถาปัตยกรรม

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Your App      │───▶│  REST API Client │───▶│  Foundry Local  │
│                 │    │                  │    │   Service       │
│ - Custom Logic  │    │ - HTTP Requests  │    │ - Model Loading │
│ - Business Rules│    │ - Authentication │    │ - Inference     │
│ - Data Pipeline │    │ - Error Handling │    │ - Health Check  │
└─────────────────┘    └──────────────────┘    └─────────────────┘
```

## ฟีเจอร์หลัก

### 1. **การผสานรวม HTTP โดยตรง**
- เรียกใช้ REST API โดยตรงโดยไม่ต้องพึ่งพา SDK
- กำหนดการยืนยันตัวตนและส่วนหัวได้เอง
- ควบคุมการจัดการคำขอ/และการตอบกลับได้อย่างเต็มที่

### 2. **การจัดการโมเดล**
- โหลดและยกเลิกการโหลดโมเดลแบบไดนามิก
- ตรวจสอบสถานะการทำงานและสถานะต่าง ๆ
- รวบรวมเมตริกประสิทธิภาพ

### 3. **รูปแบบสำหรับใช้งานจริง**
- กลไกการลองใหม่โดยเพิ่มช่วงเวลารอแบบทวีคูณ
- เซอร์กิตเบรกเกอร์เพื่อทนต่อข้อผิดพลาด
- การบันทึกและการตรวจสอบติดตามอย่างครอบคลุม

### 4. **การจัดการการตอบกลับที่ยืดหยุ่น**
- การตอบกลับแบบสตรีมสำหรับแอปพลิเคชันแบบเรียลไทม์
- การประมวลผลแบบกลุ่มสำหรับสถานการณ์ที่ต้องรองรับปริมาณงานสูง
- การแยกวิเคราะห์และตรวจสอบการตอบกลับแบบกำหนดเอง

## ตัวอย่างการใช้งาน

### การผสานรวม API ขั้นพื้นฐาน
```python
from api_client import CompletionRequest, FoundryAPIClient, ResponseStatus

async with FoundryAPIClient(model_alias="qwen3-0.6b") as client:
    response = await client.complete(
        CompletionRequest(prompt="Explain quantum computing", max_tokens=500)
    )
    if response.status != ResponseStatus.SUCCESS:
        raise RuntimeError(response.error_message)
    print(response.content)
```

### การผสานรวมแบบสตรีม
```python
# Stream responses for real-time applications
async with FoundryAPIClient(model_alias="qwen3-0.6b") as client:
    async for chunk in client.stream_complete(
        CompletionRequest(prompt="Write a story about AI", stream=True)
    ):
        if chunk.status != ResponseStatus.SUCCESS:
            raise RuntimeError(chunk.error_message)
        print(chunk.content, end="", flush=True)
```

### การตรวจสอบสถานะการทำงาน
```python
# Check service health
health = await client.health_check()
print(f"Service Status: {health.status}")
print(f"Active Models: {health.loaded_models}")
print(f"Memory Usage: {health.memory_usage}")
```

## โครงสร้างไฟล์

```
07/
├── README.md              # This documentation
├── requirements.txt       # Python dependencies
├── api_client.py         # Core API client implementation
├── health_monitor.py     # Health checking and monitoring
├── examples/
│   ├── basic_usage.py    # Simple API integration example
│   ├── streaming.py      # Streaming response example
│   ├── batch_processing.py # Batch processing example
│   └── production.py     # Production-ready implementation
└── tests/
    ├── test_api_client.py    # Unit tests for API client
    └── test_integration.py   # Integration tests
```

## การผสานรวมกับ Microsoft Foundry Local

ตัวอย่างนี้ใช้รูปแบบการทำงานของ Foundry Local v2.5.0 Python SDK:

1. **การผสานรวม SDK**: เริ่มต้นใช้งาน `Configuration` และใช้ `FoundryLocalManager` แบบซิงเกิลตัน
2. **REST Endpoints**: เรียกใช้โดยตรงไปยัง `/v1/chat/completions` และเอนด์พอยต์อื่น ๆ
3. **การยืนยันตัวตน**: ใช้ค่าคีย์ API ของบริการภายในเครื่อง `none`
4. **การจัดการโมเดล**: ค้นหา ดาวน์โหลด โหลด และยกเลิกการโหลดโมเดลผ่านตัวจัดการโมเดล
5. **การจัดการข้อผิดพลาด**: รหัสข้อผิดพลาดและการตอบกลับที่ Microsoft แนะนำ

## เริ่มต้นใช้งาน

1. **ติดตั้งสิ่งที่ต้องพึ่งพา**
   ```bash
   pip install -r requirements.txt
   ```

2. **เรียกใช้ตัวอย่างขั้นพื้นฐาน**
   ```bash
   python examples/basic_usage.py
   ```

3. **ทดลองใช้การสตรีม**
   ```bash
   python examples/streaming.py
   ```

4. **ตั้งค่าสำหรับใช้งานจริง**
   ```bash
   python examples/production.py
   ```

## การกำหนดค่า

ตัวแปรสภาพแวดล้อมสำหรับการปรับแต่ง:
- `FOUNDRY_MODEL`: โมเดลเริ่มต้นที่จะใช้ (ค่าเริ่มต้น: "qwen3-0.6b")
- `FOUNDRY_TIMEOUT`: ระยะหมดเวลาของคำขอเป็นวินาที (ค่าเริ่มต้น: 30)
- `FOUNDRY_RETRIES`: จำนวนครั้งที่ลองใหม่ (ค่าเริ่มต้น: 3)
- `FOUNDRY_LOG_LEVEL`: ระดับการบันทึก (ค่าเริ่มต้น: "INFO")

## แนวทางปฏิบัติที่ดีที่สุด

1. **การจัดการการเชื่อมต่อ**: นำการเชื่อมต่อ HTTP กลับมาใช้ซ้ำเพื่อเพิ่มประสิทธิภาพ
2. **การจัดการข้อผิดพลาด**: ใช้ตรรกะการลองใหม่ที่เหมาะสม โดยเพิ่มช่วงเวลารอแบบทวีคูณ
3. **การตรวจสอบทรัพยากร**: ติดตามการใช้หน่วยความจำและประสิทธิภาพของโมเดล
4. **ความปลอดภัย**: ใช้การยืนยันตัวตนที่เหมาะสม แม้กับบริการภายในเครื่อง
5. **การทดสอบ**: รวมทั้งการทดสอบแบบยูนิตและแบบผสานรวม

## การแก้ไขปัญหา

### ปัญหาที่พบบ่อย

**บริการไม่ตอบสนอง**
```bash
# The sample starts the optional service and reads its URL from manager.urls.
```

**ปัญหาในการโหลดโมเดล**
```bash
# Inspect aliases with manager.catalog.list_models(); the sample downloads the selected alias.
```

**ข้อผิดพลาดในการเชื่อมต่อ**
- ตรวจสอบว่ามีนามแฝงของโมเดลที่เลือกอยู่ในแค็ตตาล็อกของ SDK
- ตรวจสอบการตั้งค่าไฟร์วอลล์
- ตรวจสอบให้แน่ใจว่าส่วนหัวการยืนยันตัวตนถูกต้อง

## การเพิ่มประสิทธิภาพ

1. **การใช้พูลการเชื่อมต่อ**: ใช้วัตถุเซสชันสำหรับคำขอหลายรายการ
2. **การดำเนินการแบบอะซิงโครนัส**: ใช้ asyncio เพื่อส่งคำขอพร้อมกัน
3. **การแคช**: แคชการตอบกลับของโมเดลเมื่อเหมาะสม
4. **การตรวจสอบติดตาม**: ติดตามเวลาตอบกลับและปรับระยะหมดเวลา

## ผลลัพธ์การเรียนรู้

เมื่อทำตัวอย่างนี้เสร็จแล้ว คุณจะเข้าใจเรื่องต่อไปนี้:
- การผสานรวม REST API โดยตรงกับ Foundry Local
- รูปแบบการติดตั้งใช้งานไคลเอ็นต์ HTTP แบบกำหนดเอง
- การจัดการข้อผิดพลาดและการตรวจสอบติดตามที่พร้อมสำหรับใช้งานจริง
- สถาปัตยกรรมบริการ Microsoft Foundry Local
- เทคนิคการเพิ่มประสิทธิภาพสำหรับบริการ AI ภายในเครื่อง

## ขั้นตอนถัดไป

- สำรวจตัวอย่างที่ 08: แอปพลิเคชันแชตบน Windows 11
- ทดลองตัวอย่างที่ 09: การประสานงานหลายเอเจนต์
- เรียนรู้ตัวอย่างที่ 10: การผสานรวม Foundry Local ในรูปแบบเครื่องมือ

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->