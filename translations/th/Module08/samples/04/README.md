# ตัวอย่างที่ 04: แอปแชตสำหรับใช้งานจริงด้วย Chainlit

ตัวอย่างที่ครอบคลุมนี้สาธิตแนวทางต่าง ๆ ในการสร้างแอปแชตพร้อมใช้งานจริงโดยใช้ Microsoft Foundry Local พร้อมอินเทอร์เฟซเว็บสมัยใหม่ การตอบกลับแบบสตรีม และเทคโนโลยีเบราว์เซอร์ล้ำสมัย

## สิ่งที่มีให้

- **🚀 แอปแชต Chainlit** (`app.py`): แอปแชตพร้อมใช้งานจริงที่รองรับการสตรีม
- **🌐 เดโม WebGPU** (`webgpu-demo/`): การอนุมาน AI บนเบราว์เซอร์พร้อมการเร่งความเร็วด้วยฮาร์ดแวร์
- **🎨 การผสานรวม Open WebUI** (`open-webui-guide.md`): อินเทอร์เฟซระดับมืออาชีพที่คล้าย ChatGPT
- **📚 สมุดบันทึกเพื่อการเรียนรู้** (`chainlit_app.ipynb`): สื่อการเรียนรู้แบบอินเทอร์แอกทีฟ

## เริ่มต้นอย่างรวดเร็ว

### 1. แอปแชต Chainlit

```cmd
# Navigate to Module08 directory
cd Module08

# Start your model
foundry run phi-4-mini

# Run Chainlit app (using port 8080 to avoid conflicts)
chainlit run samples\04\app.py -w --port 8080
```

เปิดที่: `http://localhost:8080`

### 2. เดโม WebGPU บนเบราว์เซอร์

```cmd
# Navigate to WebGPU demo
cd Module08\samples\04\webgpu-demo

# Serve the demo
python -m http.server 5173
```

เปิดที่: `http://localhost:5173`

### 3. การตั้งค่า Open WebUI

```cmd
# Run Open WebUI with Docker
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

เปิดที่: `http://localhost:3000`

## รูปแบบสถาปัตยกรรม

### ตารางช่วยตัดสินใจระหว่างใช้งานในเครื่องกับคลาวด์

| สถานการณ์ | คำแนะนำ | เหตุผล |
|----------|----------------|--------|
| **ข้อมูลที่ต้องคำนึงถึงความเป็นส่วนตัว** | 🏠 ในเครื่อง (Foundry) | ข้อมูลไม่ออกจากอุปกรณ์ |
| **การให้เหตุผลที่ซับซ้อน** | ☁️ คลาวด์ (Azure OpenAI) | เข้าถึงโมเดลขนาดใหญ่กว่า |
| **แชตแบบเรียลไทม์** | 🏠 ในเครื่อง (Foundry) | ความหน่วงต่ำกว่า ตอบกลับเร็วกว่า |
| **การวิเคราะห์เอกสาร** | 🔄 แบบไฮบริด | ใช้ในเครื่องเพื่อดึงข้อมูล และใช้คลาวด์เพื่อวิเคราะห์ |
| **การสร้างโค้ด** | 🏠 ในเครื่อง (Foundry) | ความเป็นส่วนตัว + โมเดลเฉพาะทาง |
| **งานวิจัย** | ☁️ คลาวด์ (Azure OpenAI) | ต้องใช้ฐานความรู้ที่ครอบคลุม |

### การเปรียบเทียบเทคโนโลยี

| เทคโนโลยี | กรณีการใช้งาน | ข้อดี | ข้อเสีย |
|------------|----------|------|------|
| **Chainlit** | นักพัฒนา Python, การทำต้นแบบอย่างรวดเร็ว | ตั้งค่าง่าย รองรับการสตรีม | ใช้ได้เฉพาะ Python |
| **WebGPU** | ความเป็นส่วนตัวสูงสุด, การใช้งานแบบออฟไลน์ | ทำงานในเบราว์เซอร์โดยตรง ไม่ต้องใช้เซิร์ฟเวอร์ | ขนาดโมเดลจำกัด |
| **Open WebUI** | การติดตั้งใช้งานจริง, ทีม | UI ระดับมืออาชีพ, การจัดการผู้ใช้ | ต้องใช้ Docker |

## ข้อกำหนดเบื้องต้น

- **Foundry Local**: ติดตั้งและทำงานอยู่ ([ดาวน์โหลด](https://aka.ms/foundry-local-installer))
- **Python**: 3.11 ถึง 3.13 พร้อมสภาพแวดล้อมเสมือน
- **Chainlit**: 2.12.0 ติดตั้งจาก `Module08/requirements.txt`
- **โมเดล**: โมเดลในเครื่องที่เข้ากันได้ เช่น `qwen3-0.6b`
- **เบราว์เซอร์**: Chrome/Edge ที่รองรับ WebGPU สำหรับเดโม
- **Docker**: สำหรับ Open WebUI (ไม่บังคับ)

## การติดตั้งและตั้งค่า

### 1. การตั้งค่าสภาพแวดล้อม Python

```cmd
# Navigate to Module08 directory
cd Module08

# Create and activate virtual environment
py -m venv .venv
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. การตั้งค่า Foundry Local

```cmd
# Verify Foundry Local installation
foundry --version

# Start the service
foundry server start

# Load a model
foundry run phi-4-mini

# Verify model is running
foundry status
```

## แอปพลิเคชันตัวอย่าง

### แอปแชต Chainlit

**คุณสมบัติ:**
- 🚀 **การสตรีมแบบเรียลไทม์**: โทเค็นจะแสดงขึ้นขณะสร้าง
- 🛡️ **การจัดการข้อผิดพลาดที่มีประสิทธิภาพ**: ลดระดับการทำงานและกู้คืนได้อย่างราบรื่น
- 🎨 **UI สมัยใหม่**: อินเทอร์เฟซแชตระดับมืออาชีพพร้อมใช้งานทันที
- 🔧 **การกำหนดค่าที่ยืดหยุ่น**: ตัวแปรสภาพแวดล้อมและการตรวจหาอัตโนมัติ
- 📱 **การออกแบบที่ปรับตามหน้าจอ**: ใช้งานได้ทั้งบนคอมพิวเตอร์และอุปกรณ์เคลื่อนที่

**เริ่มต้นอย่างรวดเร็ว:**
```cmd
# Run with default settings (recommended)
chainlit run samples\04\app.py -w --port 8080

# Use specific model
set MODEL=qwen2.5-7b
chainlit run samples\04\app.py -w --port 8080

# Manual endpoint configuration
set BASE_URL=http://localhost:<port>
set API_KEY=your-api-key
chainlit run samples\04\app.py -w --port 8080
```

### เดโม WebGPU บนเบราว์เซอร์

**คุณสมบัติ:**
- 🌐 **AI ที่ทำงานในเบราว์เซอร์โดยตรง**: ไม่ต้องใช้เซิร์ฟเวอร์ ทำงานทั้งหมดในเบราว์เซอร์
- ⚡ **การเร่งความเร็วด้วย WebGPU**: เร่งความเร็วด้วยฮาร์ดแวร์เมื่อรองรับ
- 🔒 **ความเป็นส่วนตัวสูงสุด**: ข้อมูลจะไม่ออกจากอุปกรณ์ของคุณเลย
- 🎯 **ไม่ต้องติดตั้ง**: ใช้งานได้กับเบราว์เซอร์ที่เข้ากันได้ทุกตัว
- 🔄 **การสำรองการทำงานอย่างราบรื่น**: เปลี่ยนไปใช้ CPU หากไม่รองรับ WebGPU

**การเรียกใช้:**
```cmd
cd samples\04\webgpu-demo
python -m http.server 5173
# Open http://localhost:5173
```

### การผสานรวม Open WebUI

**คุณสมบัติ:**
- 🎨 **อินเทอร์เฟซคล้าย ChatGPT**: UI ระดับมืออาชีพที่คุ้นเคย
- 👥 **รองรับผู้ใช้หลายคน**: บัญชีผู้ใช้และประวัติการสนทนา
- 📁 **การประมวลผลไฟล์**: อัปโหลดและวิเคราะห์เอกสาร
- 🔄 **การสลับโมเดล**: สลับระหว่างโมเดลต่าง ๆ ได้ง่าย
- 🐳 **การติดตั้งใช้งานด้วย Docker**: การตั้งค่าแบบคอนเทนเนอร์พร้อมใช้งานจริง

**ตั้งค่าอย่างรวดเร็ว:**
```cmd
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## ข้อมูลอ้างอิงการกำหนดค่า

### ตัวแปรสภาพแวดล้อม

| ตัวแปร | คำอธิบาย | ค่าเริ่มต้น | ตัวอย่าง |
|----------|-------------|---------|----------|
| `MODEL` | ชื่อแทนโมเดลที่ต้องการใช้ | `phi-4-mini` | `qwen2.5-7b` |
| `BASE_URL` | ปลายทาง Foundry Local | ตรวจหาโดยอัตโนมัติ | `http://localhost:<port>` |
| `API_KEY` | คีย์ API (ไม่บังคับสำหรับการใช้งานในเครื่อง) | `""` | `your-api-key` |

## การแก้ไขปัญหา

### ปัญหาที่พบบ่อย

**แอปพลิเคชัน Chainlit:**

1. **บริการไม่พร้อมใช้งาน:**
   ```cmd
   # Check Foundry Local status
   foundry server status
   foundry status
   
   # Validate API endpoint; replace <port> with the value from `foundry server status`.
   curl http://localhost:<port>/v1/models
   ```

2. **พอร์ตขัดแย้งกัน:**
   ```cmd
   # Check what's using port 8080
   netstat -ano | findstr :8080
   
   # Use different port if needed
   chainlit run samples\04\app.py -w --port 3000
   ```

3. **ปัญหาสภาพแวดล้อม Python:**
   ```cmd
   # Verify correct interpreter in VS Code
   # Ctrl+Shift+P → Python: Select Interpreter
   # Choose: Module08/.venv/Scripts/python.exe
   
   # Reinstall dependencies
   pip install -r requirements.txt
   ```

**เดโม WebGPU:**

1. **ไม่รองรับ WebGPU:**
   - อัปเดตเป็น Chrome/Edge 113 ขึ้นไป
   - เปิดใช้ WebGPU: `chrome://flags/#enable-unsafe-webgpu`
   - ตรวจสอบสถานะ GPU: `chrome://gpu`
   - เดโมจะเปลี่ยนไปใช้ CPU โดยอัตโนมัติ

2. **ข้อผิดพลาดในการโหลดโมเดล:**
   - ตรวจสอบว่ามีการเชื่อมต่ออินเทอร์เน็ตสำหรับดาวน์โหลดโมเดล
   - ตรวจสอบข้อผิดพลาด CORS ในคอนโซลเบราว์เซอร์
   - ตรวจสอบว่าคุณเรียกใช้งานผ่าน HTTP (ไม่ใช่ file://)

**Open WebUI:**

1. **การเชื่อมต่อถูกปฏิเสธ:**
   ```cmd
   # Check Docker is running
   docker --version
   
   # Check container status
   docker ps | findstr open-webui
   
   # View container logs
   docker logs open-webui
   ```

2. **ไม่แสดงโมเดล:**
   ```cmd
   # Verify Foundry Local endpoint
   curl http://localhost:<port>/v1/models
   
   # Restart Open WebUI
   docker restart open-webui
   ```

### รายการตรวจสอบความถูกต้อง

```cmd
# ✅ 1. Foundry Local Setup
foundry --version                    # Should show version
foundry server status               # Should show "running"
foundry model list                   # Should show loaded models
curl http://localhost:<port>/v1/models  # Should return JSON

# ✅ 2. Python Environment  
python --version                     # Should be 3.10+
pip list | findstr chainlit         # Should show chainlit package
pip list | findstr openai           # Should show openai package

# ✅ 3. Application Testing
chainlit run samples\04\app.py -w --port 8080  # Should open browser
# Test WebGPU demo at localhost:5173
# Test Open WebUI at localhost:3000
```

## การใช้งานขั้นสูง

### การเพิ่มประสิทธิภาพ

**Chainlit:**
- ใช้การสตรีมเพื่อให้รู้สึกว่าทำงานได้เร็วขึ้น
- ใช้การรวมการเชื่อมต่อเพื่อรองรับการทำงานพร้อมกันจำนวนมาก
- แคชการตอบกลับของโมเดลสำหรับคำถามที่ถามซ้ำ
- ตรวจสอบการใช้หน่วยความจำเมื่อมีประวัติการสนทนาขนาดใหญ่

**WebGPU:**
- ใช้ WebGPU เพื่อความเป็นส่วนตัวและความเร็วสูงสุด
- ใช้การควอนไทซ์โมเดลเพื่อให้โมเดลมีขนาดเล็กลง
- ใช้ Web Workers สำหรับการประมวลผลเบื้องหลัง
- แคชโมเดลที่คอมไพล์แล้วไว้ในพื้นที่จัดเก็บของเบราว์เซอร์

**Open WebUI:**
- ใช้โวลุ่มแบบถาวรสำหรับประวัติการสนทนา
- กำหนดขีดจำกัดทรัพยากรสำหรับคอนเทนเนอร์ Docker
- วางกลยุทธ์สำรองข้อมูลผู้ใช้
- ตั้งค่าพร็อกซีย้อนกลับเพื่อจัดการ SSL

### รูปแบบการผสานรวม

**ไฮบริดในเครื่อง/คลาวด์:**
```python
# Route based on complexity and privacy requirements
async def intelligent_routing(prompt: str, metadata: dict):
    if metadata.get("contains_pii"):
        return await foundry_local_completion(prompt)  # Privacy-sensitive
    elif len(prompt.split()) > 200:
        return await azure_openai_completion(prompt)   # Complex reasoning
    else:
        return await foundry_local_completion(prompt)  # Default local
```

**ไปป์ไลน์หลายรูปแบบ:**
```python
# Combine different AI capabilities
async def analyze_document(file_path: str):
    # 1. OCR with WebGPU (browser-based)
    text = await webgpu_ocr(file_path)
    
    # 2. Analysis with Foundry Local (private)
    summary = await foundry_local_analyze(text)
    
    # 3. Enhancement with cloud (if needed)
    if summary.confidence < 0.8:
        summary = await azure_openai_enhance(summary)
    
    return summary
```

## การติดตั้งใช้งานจริง

### ข้อควรพิจารณาด้านความปลอดภัย

- **คีย์ API**: ใช้ตัวแปรสภาพแวดล้อม ห้ามเขียนค่าไว้ในโค้ดโดยตรง
- **เครือข่าย**: ใช้ HTTPS ในระบบใช้งานจริง และพิจารณาใช้ VPN สำหรับการเข้าถึงของทีม
- **การควบคุมการเข้าถึง**: ใช้การยืนยันตัวตนสำหรับ Open WebUI
- **ความเป็นส่วนตัวของข้อมูล**: ตรวจสอบว่าข้อมูลใดอยู่ในเครื่องและข้อมูลใดส่งไปยังคลาวด์
- **การอัปเดต**: อัปเดต Foundry Local และคอนเทนเนอร์ให้เป็นปัจจุบัน

### การตรวจติดตามและบำรุงรักษา

- **การตรวจสอบสถานะ**: ตรวจติดตามปลายทาง
- **การบันทึกล็อก**: รวบรวมล็อกจากทุกองค์ประกอบไว้ส่วนกลาง
- **เมตริก**: ติดตามเวลาตอบกลับ อัตราข้อผิดพลาด และการใช้ทรัพยากร
- **การสำรองข้อมูล**: สำรองข้อมูลการสนทนาและการกำหนดค่าเป็นประจำ

## ข้อมูลอ้างอิงและแหล่งข้อมูล

### เอกสารประกอบ
- [เอกสารประกอบ Chainlit](https://docs.chainlit.io/) - คู่มือเฟรมเวิร์กฉบับสมบูรณ์
- [เอกสารประกอบ Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) - เอกสารอย่างเป็นทางการจาก Microsoft
- [ONNX Runtime Web](https://onnxruntime.ai/docs/get-started/with-javascript/web.html) - การผสานรวม WebGPU
- [เอกสารประกอบ Open WebUI](https://docs.openwebui.com/) - การกำหนดค่าขั้นสูง

### ไฟล์ตัวอย่าง
- [`app.py`](../../../../../Module08/samples/04/app.py) - แอปพลิเคชัน Chainlit สำหรับใช้งานจริง
- [`chainlit_app.ipynb`](./chainlit_app.ipynb) - สมุดบันทึกเพื่อการเรียนรู้
- [`webgpu-demo/`](../../../../../Module08/samples/04/webgpu-demo) - การอนุมาน AI บนเบราว์เซอร์
- [`open-webui-guide.md`](./open-webui-guide.md) - การตั้งค่า Open WebUI ฉบับสมบูรณ์

### ตัวอย่างที่เกี่ยวข้อง
- [เอกสารประกอบเซสชัน 4](../../04.CuttingEdgeModels.md) - คู่มือเซสชันฉบับสมบูรณ์
- [ตัวอย่าง Foundry Local](https://github.com/microsoft/foundry-local/tree/main/samples) - ตัวอย่างอย่างเป็นทางการ

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->