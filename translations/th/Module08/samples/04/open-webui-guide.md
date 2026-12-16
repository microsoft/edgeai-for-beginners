# คู่มือการผสานรวม Open WebUI กับ Foundry Local

คู่มือนี้จะแสดงวิธีเชื่อมต่อ Open WebUI กับ Microsoft Foundry Local เพื่อใช้อินเทอร์เฟซระดับมืออาชีพที่คล้าย ChatGPT ซึ่งขับเคลื่อนด้วยโมเดล AI ในเครื่องของคุณ

## ภาพรวม

Open WebUI มีอินเทอร์เฟซแชทที่ทันสมัยและใช้งานง่าย ซึ่งเชื่อมต่อกับ API ที่เข้ากันได้กับ OpenAI ได้ทุกตัว เมื่อต่อเข้ากับ Foundry Local คุณจะได้รับ:

- **UI ระดับมืออาชีพ**: อินเทอร์เฟซคล้าย ChatGPT พร้อมดีไซน์ทันสมัย
- **ความเป็นส่วนตัวในเครื่อง**: การประมวลผลทั้งหมดเกิดขึ้นบนอุปกรณ์ของคุณ
- **สลับโมเดล**: สลับระหว่างโมเดลในเครื่องต่าง ๆ ได้ง่าย
- **ประวัติการสนทนา**: ประวัติแชทและบริบทที่บันทึกไว้อย่างต่อเนื่อง
- **อัปโหลดไฟล์**: ความสามารถในการวิเคราะห์เอกสารและประมวลผลไฟล์
- **กำหนดบุคลิกเฉพาะ**: กำหนดพรอมต์ระบบและบทบาทได้ตามต้องการ

## ข้อกำหนดเบื้องต้น

### ซอฟต์แวร์ที่จำเป็น

```cmd
# Verify Foundry Local installation
foundry --version

# Verify Docker installation
docker --version

# Start Foundry Local service
foundry server start
```

### โหลดโมเดล

```cmd
# List available models
foundry model ls

# Load your preferred model
foundry run qwen3-0.6b

# Verify model is running
foundry model ls
```

## ตั้งค่าอย่างรวดเร็ว (แนะนำ)

### ขั้นตอนที่ 1: เรียกใช้ Open WebUI ด้วย Docker

```cmd
# Pull the latest Open WebUI image
docker pull ghcr.io/open-webui/open-webui:main

# Run Open WebUI connected to Foundry Local
docker run -d \
  --name open-webui \
  -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  -v open-webui-data:/app/backend/data \
  ghcr.io/open-webui/open-webui:main
```

**Windows PowerShell:**
```powershell
docker run -d `
  --name open-webui `
  -p 3000:8080 `
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 `
  -e OPENAI_API_KEY=foundry-local-key `
  -v open-webui-data:/app/backend/data `
  ghcr.io/open-webui/open-webui:main
```

### ขั้นตอนที่ 2: ตั้งค่าเริ่มต้น

1. **เปิดเบราว์เซอร์**: ไปที่ `http://localhost:3000`
2. **สร้างบัญชี**: ตั้งค่าผู้ใช้ผู้ดูแลระบบ (ผู้ใช้คนแรกจะเป็นผู้ดูแลระบบ)
3. **ตรวจสอบการเชื่อมต่อ**: โมเดลควรปรากฏในเมนูดรอปดาวน์โดยอัตโนมัติ

### ขั้นตอนที่ 3: ทดสอบการเชื่อมต่อ

1. เลือกโมเดลจากเมนูดรอปดาวน์ (เช่น "qwen3-0.6b")
2. พิมพ์ข้อความทดสอบ: "สวัสดี! คุณช่วยแนะนำตัวเองได้ไหม?"
3. คุณควรเห็นการตอบกลับแบบสตรีมจากโมเดลในเครื่อง

## การกำหนดค่าขั้นสูง

### ตัวแปรสภาพแวดล้อม

| ตัวแปร | วัตถุประสงค์ | ค่าเริ่มต้น | ตัวอย่าง |
|----------|---------|---------|----------|
| `OPENAI_API_BASE_URL` | ปลายทางของ Foundry Local | - | `http://host.docker.internal:<port>/v1` |
| `OPENAI_API_KEY` | คีย์ API (จำเป็น แต่ไม่ได้ใช้ในเครื่อง) | - | `foundry-local-key` |
| `WEBUI_SECRET_KEY` | คีย์เข้ารหัสเซสชัน | สร้างโดยอัตโนมัติ | `your-secret-key` |
| `ENABLE_SIGNUP` | อนุญาตให้ผู้ใช้ใหม่ลงทะเบียน | `True` | `False` |

### การกำหนดค่าด้วยตนเอง (ทางเลือก)

หากใช้ตัวแปรสภาพแวดล้อมไม่ได้ ให้กำหนดค่าด้วยตนเอง:

1. **เปิดการตั้งค่า**: คลิกการตั้งค่า (ไอคอนรูปเฟือง)
2. **ไปที่การเชื่อมต่อ**: การตั้งค่า → การเชื่อมต่อ → OpenAI
3. **ตั้งค่ารายละเอียด API**:
   - URL ฐานของ API: `http://host.docker.internal:<port>/v1`
   - คีย์ API: `foundry-local-key` (ใช้ค่าใดก็ได้)
4. **บันทึกและทดสอบ**: คลิก "บันทึก" แล้วทดสอบด้วยโมเดล

### การจัดเก็บข้อมูลแบบถาวร

หากต้องการเก็บการสนทนาและการตั้งค่าไว้:

```cmd
# Windows - Create data directory
mkdir %USERPROFILE%\openwebui-data

# Run with persistent storage
docker run -d \
  --name open-webui \
  -p 3000:8080 \
  -v "%USERPROFILE%\openwebui-data:/app/backend/data" \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## การแก้ไขปัญหา

### ปัญหาการเชื่อมต่อ

**ปัญหา**: "การเชื่อมต่อถูกปฏิเสธ" หรือโหลดโมเดลไม่ได้

**วิธีแก้ไข**:
```cmd
# 1. Verify Foundry Local is running
foundry server status
foundry model ls

# 2. Test API endpoint directly
curl http://localhost:<port>/v1/models

# 3. Check Docker container logs
docker logs open-webui

# 4. Restart Open WebUI container
docker restart open-webui
```

### โมเดลไม่ปรากฏ

**ปัญหา**: Open WebUI ไม่มีโมเดลแสดงในเมนูดรอปดาวน์

**ขั้นตอนการแก้ไขข้อบกพร่อง**:
```cmd
# Check if model is loaded in Foundry Local
foundry model ls

# Test API response
curl -X GET http://localhost:<port>/v1/models \
  -H "Content-Type: application/json"

# Use the endpoint and port shown by `foundry server status`.
```

**วิธีแก้ไข**: ตรวจสอบว่าโหลดโมเดลเรียบร้อยแล้ว:
```cmd
# Restart the local server and load the model again
foundry server stop
foundry server start
foundry run qwen3-0.6b

# Wait for model to fully load, then refresh Open WebUI
```

### ปัญหาเครือข่าย Docker

**ปัญหา**: `host.docker.internal` ไม่สามารถแปลงชื่อเป็นที่อยู่ได้

**วิธีแก้ปัญหาบน Windows**:
```cmd
# Use localhost alternative (may need admin privileges)
docker run -d \
  --name open-webui \
  -p 3000:8080 \
  --add-host=host.docker.internal:host-gateway \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

**ทางเลือก**: ค้นหาที่อยู่ IP ของเครื่อง:
```cmd
ipconfig | findstr IPv4
# Use your actual IP instead of host.docker.internal
# Example: http://<host>:<port>/v1; use the endpoint shown by `foundry server status`.
```

### ปัญหาด้านประสิทธิภาพ

**การตอบกลับช้า**:
1. ตรวจสอบว่าโมเดลใช้การเร่งความเร็วด้วย GPU: `foundry model ls`
2. ตรวจสอบว่าทรัพยากรระบบเพียงพอ (RAM/หน่วยความจำ GPU)
3. ลองใช้โมเดลขนาดเล็กลงเพื่อทดสอบ

**ปัญหาหน่วยความจำ**:
```cmd
# Check Docker container memory usage
docker stats open-webui

# Restart Docker if needed
docker restart open-webui
```

## คู่มือการใช้งาน

### แชทพื้นฐาน

1. **เลือกโมเดล**: เลือกจากเมนูดรอปดาวน์ (แสดงโมเดลของ Foundry Local)
2. **พิมพ์ข้อความ**: ใช้ช่องป้อนข้อความด้านล่าง
3. **ส่ง**: กด Enter หรือคลิกปุ่มส่ง
4. **ดูการตอบกลับ**: ดูการตอบกลับแบบสตรีมได้แบบเรียลไทม์

### คุณสมบัติขั้นสูง

**อัปโหลดไฟล์**:
1. คลิกไอคอนคลิปหนีบกระดาษ
2. อัปโหลดเอกสาร (PDF, TXT และอื่น ๆ)
3. ถามคำถามเกี่ยวกับเนื้อหา
4. โมเดลจะวิเคราะห์และตอบโดยอ้างอิงจากเอกสาร

**พรอมต์ระบบที่กำหนดเอง**:
1. การตั้งค่า → การปรับแต่งเฉพาะบุคคล
2. กำหนดพรอมต์ระบบที่กำหนดเอง
3. สร้างบุคลิกของ AI ที่สม่ำเสมอ/และพฤติกรรม

**การจัดการการสนทนา**:
- **แชทใหม่**: คลิก "+" เพื่อเริ่มการสนทนาใหม่
- **ประวัติแชท**: เข้าถึงการสนทนาก่อนหน้าจากแถบด้านข้าง
- **ส่งออก**: ดาวน์โหลดประวัติแชทเป็นข้อความ/JSON

**เปรียบเทียบโมเดล**:
1. เปิดแท็บเบราว์เซอร์หลายแท็บไปยัง Open WebUI เดียวกัน
2. เลือกโมเดลต่างกันในแต่ละแท็บ
3. เปรียบเทียบคำตอบจากพรอมต์เดียวกัน

### รูปแบบการผสานรวม

**เวิร์กโฟลว์การพัฒนา**:
```cmd
# Terminal 1: Start Foundry Local with development model
foundry run qwen3-0.6b

# Terminal 2: Start Open WebUI for testing
docker run --rm -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=dev-key \
  ghcr.io/open-webui/open-webui:main

# Terminal 3: Test API directly for debugging
curl -X POST http://localhost:<port>/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model":"qwen3-0.6b","messages":[{"role":"user","content":"test"}]}'
```

## การติดตั้งใช้งานจริง

### การตั้งค่าอย่างปลอดภัย

```cmd
# Generate secure secret key
openssl rand -base64 32

# Production deployment with security
docker run -d \
  --name open-webui-prod \
  -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-prod \
  -e WEBUI_SECRET_KEY=your-secure-key-here \
  -e ENABLE_SIGNUP=False \
  -v /path/to/secure/storage:/app/backend/data \
  --restart unless-stopped \
  ghcr.io/open-webui/open-webui:main
```

### การตั้งค่าสำหรับผู้ใช้หลายคน

```cmd
# Allow controlled user registration
docker run -d \
  --name open-webui-team \
  -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-team \
  -e ENABLE_SIGNUP=True \
  -e WEBUI_SECRET_KEY=team-secret-key \
  -v team-data:/app/backend/data \
  ghcr.io/open-webui/open-webui:main
```

### การติดตามและบันทึกข้อมูล

```cmd
# View real-time logs
docker logs -f open-webui

# Monitor container resources
docker stats open-webui

# Check container health
docker inspect open-webui | grep -i health
```

## การล้างข้อมูล

```cmd
# Stop Open WebUI
docker stop open-webui

# Remove container
docker rm open-webui

# Remove data volume (WARNING: deletes all chats)
docker volume rm open-webui-data

# Remove image
docker rmi ghcr.io/open-webui/open-webui:main
```

## ขั้นตอนถัดไป

### แนวคิดสำหรับการปรับปรุงเพิ่มเติม

1. **โมเดลที่กำหนดเอง**: เพิ่มโมเดลที่ปรับแต่งเพิ่มเติมของคุณเองไปยัง Foundry Local
2. **การผสานรวม API**: เชื่อมต่อกับ API ภายนอกผ่านฟังก์ชันของ Open WebUI
3. **การประมวลผลเอกสาร**: ตั้งค่าไปป์ไลน์ RAG ขั้นสูง
4. **หลายรูปแบบ**: กำหนดค่าโมเดลการมองเห็นสำหรับวิเคราะห์ภาพ

### ข้อควรพิจารณาในการปรับขนาด

- **การปรับสมดุลโหลด**: ใช้อินสแตนซ์ Foundry Local หลายตัวหลังพร็อกซีย้อนกลับ
- **การกำหนดเส้นทางโมเดล**: ใช้โมเดลต่างกันสำหรับกรณีใช้งานต่าง ๆ
- **การจัดการทรัพยากร**: ปรับการใช้หน่วยความจำ GPU ให้เหมาะสมสำหรับผู้ใช้พร้อมกัน
- **กลยุทธ์การสำรองข้อมูล**: สำรองข้อมูลการสนทนาและการกำหนดค่าเป็นประจำ

## เอกสารอ้างอิง

- [เอกสารประกอบ Open WebUI](https://docs.openwebui.com/)
- [คลัง GitHub ของ Open WebUI](https://github.com/open-webui/open-webui)
- [เอกสารประกอบ Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [คู่มือการติดตั้ง Docker](https://docs.docker.com/get-docker/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->