# เซสชัน 1: เริ่มต้นใช้งาน Foundry Local

## บทคัดย่อ

เรียนรู้การติดตั้ง กำหนดค่า และเรียกใช้โมเดล AI แรกของคุณโดยใช้ Microsoft Foundry Local เซสชันลงมือปฏิบัตินี้จะแนะนำการอนุมานบนเครื่องทีละขั้นตอน ตั้งแต่การติดตั้งไปจนถึงการสร้างแอปแชตแรกของคุณโดยใช้โมเดลต่าง ๆ เช่น Phi-4, Qwen และ DeepSeek

**สถานะการเผยแพร่:** Foundry Local เป็นผลิตภัณฑ์ GA แต่แพ็กเกจ Python SDK ปัจจุบัน
ถูกจัดประเภทเป็น Alpha บน PyPI และ CLI อยู่ในสถานะ Preview เวิร์กช็อปนี้
ใช้แพ็กเกจ SDK ปัจจุบันสำหรับตัวอย่าง โปรดตรวจสอบ [สถานะแพ็กเกจ](https://pypi.org/project/foundry-local-sdk/)
และ [วงจรการใช้งาน CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
ก่อนใช้อินเทอร์เฟซเหล่านั้นในสภาพแวดล้อมการใช้งานจริง

## วัตถุประสงค์การเรียนรู้

เมื่อจบเซสชันนี้ คุณจะสามารถ:

- **ติดตั้งและกำหนดค่า**: ตั้งค่า Foundry Local พร้อมตรวจสอบการติดตั้งอย่างถูกต้อง
- **เชี่ยวชาญการใช้งาน CLI**: ใช้ CLI ของ Foundry Local เพื่อจัดการและปรับใช้โมเดล
- **เรียกใช้โมเดลแรกของคุณ**: ปรับใช้และโต้ตอบกับโมเดล AI ในเครื่องได้สำเร็จ
- **สร้างแอปแชต**: สร้างแอปแชตพื้นฐานโดยใช้ Foundry Local Python SDK
- **ทำความเข้าใจ AI ในเครื่อง**: เข้าใจพื้นฐานของการอนุมานในเครื่องและการจัดการโมเดล

## ข้อกำหนดเบื้องต้น

### ข้อกำหนดของระบบ

- **Windows**: Windows 11 (22H2 ขึ้นไป) หรือ **macOS**: macOS 11 ขึ้นไป (รองรับอย่างจำกัด)
- **RAM**: ขั้นต่ำ 8GB แนะนำ 16GB ขึ้นไป
- **พื้นที่จัดเก็บ**: พื้นที่ว่างอย่างน้อย 10GB สำหรับโมเดล
- **Python**: ติดตั้งเวอร์ชัน 3.11 ขึ้นไป
- **สิทธิ์ผู้ดูแลระบบ**: ต้องมีสิทธิ์ผู้ดูแลระบบสำหรับการติดตั้ง

### สภาพแวดล้อมการพัฒนา

- Visual Studio Code พร้อมส่วนขยาย Python (แนะนำ)
- การเข้าถึงบรรทัดคำสั่ง (PowerShell บน Windows, Terminal บน macOS)
- Git สำหรับโคลนที่เก็บข้อมูล (ไม่บังคับ)

## ลำดับเวิร์กช็อป (30 นาที)

### ขั้นตอนที่ 1: ติดตั้ง Foundry Local (5 นาที)

#### การติดตั้งบน Windows

ติดตั้ง Foundry Local โดยใช้ตัวจัดการแพ็กเกจของ Windows:

```powershell
# Install via winget (recommended)
winget install Microsoft.FoundryLocal
```

ทางเลือก: ดาวน์โหลดโดยตรงจาก [Microsoft Learn](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)

#### การติดตั้งบน macOS (การรองรับอย่างจำกัด)

> [!NOTE]
> ขณะนี้การรองรับ macOS อยู่ในสถานะ Preview โปรดตรวจสอบเอกสารอย่างเป็นทางการเพื่อดูข้อมูลล่าสุดเกี่ยวกับความพร้อมใช้งาน

หากพร้อมใช้งาน ให้ติดตั้งโดยใช้ Homebrew:

```bash
# If Homebrew formula is available
brew update
brew install foundry-local

# Or manual download (check official docs for latest)
curl -L -o foundry-local.tar.gz "https://download.microsoft.com/foundry-local/latest/macos/foundry-local.tar.gz"
tar -xzf foundry-local.tar.gz
sudo ./install.sh
```

**ทางเลือกสำหรับผู้ใช้ macOS:**
- ใช้ VM ที่ติดตั้ง Windows 11 (Parallels/UTM) แล้วทำตามขั้นตอนของ Windows
- เรียกใช้ผ่านคอนเทนเนอร์หากพร้อมใช้งานและกำหนดค่า `FOUNDRY_LOCAL_ENDPOINT`

### ขั้นตอนที่ 2: ตรวจสอบการติดตั้ง (3 นาที)

หลังการติดตั้ง ให้เริ่มเทอร์มินัลใหม่และตรวจสอบว่า Foundry Local ทำงานอยู่:

```powershell
# Check if Foundry Local is installed correctly
foundry --version

# View available commands
foundry --help
```

ผลลัพธ์ที่คาดหวังควรแสดงข้อมูลเวอร์ชันและคำสั่งที่พร้อมใช้งาน

### ขั้นตอนที่ 3: ตั้งค่าสภาพแวดล้อม Python (5 นาที)

สร้างสภาพแวดล้อม Python แยกสำหรับเวิร์กช็อปนี้:

**Windows:**
```powershell
# Create virtual environment
py -m venv .venv

# Activate environment
.\.venv\Scripts\Activate.ps1

# Upgrade pip and install dependencies
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

**macOS/Linux:**
```bash
# Create virtual environment
python3 -m venv .venv

# Activate environment
source .venv/bin/activate

# Upgrade pip and install dependencies
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### ขั้นตอนที่ 4: เรียกใช้โมเดลแรกของคุณ (7 นาที)

ตอนนี้มาเรียกใช้โมเดล AI แรกของเราในเครื่องกัน!

#### เริ่มต้นด้วย Phi-4 Mini (โมเดลแรกที่แนะนำ)

```powershell
# Download and start qwen3-0.6b (small CPU model)
foundry run qwen3-0.6b

# Test the model with a simple prompt
foundry complete qwen3-0.6b "Hello, introduce yourself in one sentence"
```

> [!TIP]
> คำสั่งนี้จะดาวน์โหลดโมเดล (ในครั้งแรก) และเริ่มบริการ Foundry Local โดยอัตโนมัติ

#### ตรวจสอบสิ่งที่กำลังทำงาน

```powershell
# List available models (shows downloaded models)
foundry model list

# Check service status
foundry server status

# See what models are cached locally
foundry cache list
```

#### ลองใช้โมเดลอื่น

เมื่อ phi-4-mini ทำงานแล้ว ให้ลองใช้โมเดลอื่น ๆ:

```powershell
# Larger model with better capabilities
foundry complete gpt-oss-20b "Explain edge AI in simple terms"

# Fast, efficient model
foundry complete qwen2.5-0.5b "What are the benefits of local AI inference?"
```

### ขั้นตอนที่ 5: สร้างแอปแชตแรกของคุณ (10 นาที)

ตอนนี้มาสร้างแอปพลิเคชัน Python ที่ใช้โมเดลที่เราเพิ่งเริ่มใช้งานกัน

#### สร้างสคริปต์แชต

สร้างไฟล์ใหม่ชื่อ `my_first_chat.py` (หรือใช้ตัวอย่างที่เตรียมไว้):

```python
#!/usr/bin/env python3
"""
My First Foundry Local Chat Application
Using the Foundry Local SDK 2.5.0 Python API
"""

import os
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

def main():
    # Get model alias from environment or use default
    alias = os.getenv("FOUNDRY_LOCAL_ALIAS", "qwen3-0.6b")

    try:
        # Configure and initialize the SDK singleton with its optional web service.
        config = Configuration(
            app_name="edgeai-for-beginners-workshop",
            web=Configuration.WebService(urls="http://127.0.0.1:0"),
        )
        FoundryLocalManager.initialize(config)
        manager = FoundryLocalManager.instance

        # Resolve, download, and load the requested catalog model.
        model = manager.catalog.get_model(alias)
        if model is None:
            raise ValueError(f"Model {alias!r} was not found in the catalog")
        model.download()
        model.load()
        model_id = model.id

        # Start the optional service before reading its bound endpoint.
        manager.start_web_service()
        endpoint = f"{manager.urls[0].rstrip('/')}/v1"
        client = OpenAI(base_url=endpoint, api_key="none")

        print("🤖 Welcome to your first local AI chat!")
        print(f"🤖 Using model: {alias} -> {model_id}")
        print(f"🌐 Endpoint: {endpoint}")
        print("�💡 Type 'quit' to exit\n")

    except Exception as e:
        print(f"❌ Failed to initialize Foundry Local: {e}")
        print("💡 Make sure Foundry Local is installed: foundry --version")
        return

    while True:
        # Get user input
        user_message = input("You: ").strip()

        if user_message.lower() in ['quit', 'exit', 'bye']:
            print("👋 Goodbye!")
            break

        if not user_message:
            continue

        try:
            # Send message to local AI model
            response = client.chat.completions.create(
                model=model_id,
                messages=[
                    {"role": "system", "content": "You are a helpful AI assistant running locally."},
                    {"role": "user", "content": user_message}
                ],
                max_tokens=200,
                temperature=0.7
            )

            # Display the response
            ai_response = response.choices[0].message.content
            print(f"🤖 AI: {ai_response}\n")

        except Exception as e:
            print(f"❌ Error: {e}")
            print("💡 Check service status: foundry server status\n")

if __name__ == "__main__":
    main()
```

> [!TIP]
> **ตัวอย่างที่เกี่ยวข้อง**: ดูการใช้งานขั้นสูงเพิ่มเติมได้ที่:
>
> - **ตัวอย่าง Python**: `Workshop/samples/session01/chat_bootstrap.py` - มีการตอบกลับแบบสตรีมและการจัดการข้อผิดพลาด
> - **Jupyter Notebook**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - เวอร์ชันแบบโต้ตอบพร้อมคำอธิบายโดยละเอียด

#### ทดสอบแอปแชตของคุณ

```powershell
# The SDK initializes Foundry Local and loads the catalog model.
# Just run your chat application
python my_first_chat.py
```

ทางเลือก: ใช้ตัวอย่างที่เตรียมไว้ได้โดยตรง

```powershell
# Try the complete sample with streaming support
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
```

หรือสำรวจ Notebook แบบโต้ตอบ
เปิดเวิร์กช็อป/notebooks/session01_chat_bootstrap.ipynb ใน VS Code

ลองใช้บทสนทนาตัวอย่างเหล่านี้:

- "Microsoft Foundry Local คืออะไร?"
- "บอกประโยชน์ 3 ข้อของการเรียกใช้โมเดล AI ในเครื่อง"
- "ช่วยอธิบาย edge AI ให้ฉันเข้าใจหน่อย"

## สิ่งที่คุณทำสำเร็จ

ยินดีด้วย! คุณทำสิ่งต่อไปนี้สำเร็จแล้ว:

1. ✅ **ติดตั้ง Foundry Local** และตรวจสอบแล้วว่าทำงานได้
2. ✅ **เริ่มใช้โมเดล AI แรกของคุณ** (qwen3-0.6b) ในเครื่อง
3. ✅ **ทดสอบโมเดลต่าง ๆ** ผ่านบรรทัดคำสั่ง
4. ✅ **สร้างแอปแชต** ที่เชื่อมต่อกับ AI ในเครื่องของคุณ
5. ✅ **ทดลองการอนุมาน AI ในเครื่อง** โดยไม่ต้องพึ่งพาบริการคลาวด์

## ทำความเข้าใจสิ่งที่เกิดขึ้น

### การอนุมาน AI ในเครื่อง

- โมเดล AI ของคุณทำงานทั้งหมดบนคอมพิวเตอร์ของคุณ
- ไม่มีการส่งข้อมูลไปยังคลาวด์
- ระบบสร้างคำตอบในเครื่องโดยใช้ CPU/GPU
- รักษาความเป็นส่วนตัวและความปลอดภัย

### การจัดการโมเดล

- `foundry run` ดาวน์โหลดและเริ่มใช้โมเดล
- **Foundry Local SDK 2.5.0** เริ่มต้นตัวจัดการ บริการเว็บ (ไม่บังคับ) และโมเดลจากแค็ตตาล็อก
- ระบบแคชโมเดลไว้ในเครื่องเพื่อใช้ในอนาคต
- ดาวน์โหลดโมเดลได้หลายโมเดล แต่โดยทั่วไปจะเรียกใช้ครั้งละหนึ่งโมเดล
- บริการจะจัดการวงจรการใช้งานโมเดลโดยอัตโนมัติ

### แนวทางการใช้ SDK เทียบกับ CLI

- **แนวทาง CLI**: จัดการโมเดลด้วยตนเองโดยใช้ `foundry run <model>`
- **แนวทาง SDK**: เริ่มต้นใช้งาน `FoundryLocalManager` ด้วย `Configuration`แล้วดาวน์โหลด/และโหลดโมเดลจากแค็ตตาล็อก
- **คำแนะนำ**: ใช้ SDK สำหรับแอปพลิเคชัน และใช้ CLI สำหรับการทดสอบและสำรวจ

## รายการคำสั่งที่ใช้บ่อย

### คำสั่ง CLI ที่จำเป็น

```powershell
# Installation & Setup
foundry --version              # Check installation
foundry --help                 # View all commands

# Model Management
foundry model list             # List available models
foundry run <model>      # Download and start a model
foundry complete <model> "text"  # One-shot prompt
foundry cache list             # Show downloaded models

# Service Management
foundry server status         # Check if service is running
foundry server start          # Start the service manually
foundry server stop           # Stop the service
```

### คำแนะนำโมเดล

- **qwen3-0.6b**: โมเดลเริ่มต้นขนาดเล็กที่ทำงานบน CPU ได้
- **phi-4-mini**: โมเดลอเนกประสงค์ขนาดใหญ่กว่า
- **qwen2.5-0.5b**: การอนุมานเร็วที่สุด ใช้หน่วยความจำน้อยที่สุด
- **gpt-oss-20b**: คำตอบมีคุณภาพสูงกว่า แต่ต้องใช้ทรัพยากรมากขึ้น
- **qwen2.5-coder-0.5b**: ปรับให้เหมาะกับงานเขียนโปรแกรมและโค้ด

## การแก้ไขปัญหา

### "ไม่พบคำสั่ง Foundry"

**วิธีแก้ไข:**

```powershell
# Restart your terminal after installation
# Or manually add to PATH (Windows)
$env:PATH += ";C:\Program Files\Microsoft\FoundryLocal"
```

### "โหลดโมเดลไม่สำเร็จ"

**วิธีแก้ไข:**

```powershell
# Check available system memory
foundry server status

# Try a smaller model first
foundry run qwen3-0.6b

# Check disk space for model downloads
# Models are stored in: %USERPROFILE%\.foundry\models (Windows)
```

### "การเชื่อมต่อถูกปฏิเสธบน localhost"

**วิธีแก้ไข:**

```powershell
# Check if service is running
foundry server status

# Start service if needed
foundry server start

# Use the URL and port shown by `foundry server status`.
```

## ขั้นตอนถัดไป

### สิ่งที่ควรทำต่อทันที

1. **ทดลอง** ใช้โมเดลและพรอมป์ต์ที่แตกต่างกัน
2. **ปรับเปลี่ยน** แอปแชตของคุณเพื่อลองใช้โมเดลอื่น
3. **สร้าง** พรอมป์ต์ของคุณเองและทดสอบคำตอบ
4. **สำรวจ** เซสชัน 2: การสร้างแอปพลิเคชัน RAG

### เส้นทางการเรียนรู้ขั้นสูง

1. **เซสชัน 2**: สร้างโซลูชัน AI ด้วย RAG (การสร้างแบบเสริมด้วยการดึงข้อมูล)
2. **เซสชัน 3**: เปรียบเทียบโมเดลโอเพนซอร์สต่าง ๆ
3. **เซสชัน 4**: ทำงานกับโมเดลล้ำสมัย
4. **เซสชัน 5**: สร้างระบบ AI แบบหลายเอเจนต์

## ตัวแปรสภาพแวดล้อม (ไม่บังคับ)

หากต้องการใช้งานขั้นสูงขึ้น คุณสามารถตั้งค่าตัวแปรสภาพแวดล้อมเหล่านี้:

| ตัวแปร | วัตถุประสงค์ | ตัวอย่าง |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | โมเดลเริ่มต้นที่จะใช้ | `qwen3-0.6b` |
| `FOUNDRY_LOCAL_ENDPOINT` | แทนที่ URL ของปลายทาง | `http://localhost:<port>/v1` |

สร้างไฟล์ `.env` ในไดเรกทอรีโปรเจกต์ของคุณ:
```
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
```

แทนที่ `<port>` ด้วยพอร์ตที่แสดงโดย `foundry server status`.

## แหล่งข้อมูลเพิ่มเติม

### เอกสารประกอบ

- [ข้อมูลอ้างอิง Foundry Local Python SDK](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/reference/reference-sdk?pivots=programming-language-python)
- [คู่มือการติดตั้ง Foundry Local](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)
- [แค็ตตาล็อกโมเดล](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/models)

### โค้ดตัวอย่าง

- **ตัวอย่าง Python ของ Session01**: `Workshop/samples/session01/chat_bootstrap.py` - แอปแชตฉบับสมบูรณ์พร้อมการตอบกลับแบบสตรีม
- **Notebook ของ Session01**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - บทช่วยสอนแบบโต้ตอบ
- [ตัวอย่าง Module08 หมายเลข 01](../Module08/samples/01/README.md) - คู่มือเริ่มต้นใช้งาน REST Chat
- [ตัวอย่าง Module08 หมายเลข 02](../Module08/samples/02/README.md) - การผสานรวม OpenAI SDK
- [ตัวอย่าง Module08 หมายเลข 03](../Module08/samples/03/README.md) - การค้นหาและเปรียบเทียบประสิทธิภาพโมเดล

### ชุมชน

- [การพูดคุยใน GitHub ของ Foundry Local](https://github.com/microsoft/Foundry-Local/discussions)
- [ชุมชน Azure AI](https://techcommunity.microsoft.com/category/artificialintelligence)

---

**ระยะเวลาของเซสชัน**: ลงมือปฏิบัติ 30 นาที + ถามตอบ 15 นาที
**ระดับความยาก**: ระดับเริ่มต้น
**ข้อกำหนดเบื้องต้น**: Windows 11/macOS 11 ขึ้นไป, Python 3.11 ขึ้นไป, สิทธิ์ผู้ดูแลระบบ

## สถานการณ์ตัวอย่างของเวิร์กช็อป

### บริบทในโลกจริง

**สถานการณ์**: ทีม IT ขององค์กรต้องการประเมินการอนุมาน AI บนอุปกรณ์สำหรับประมวลผลความคิดเห็นที่ละเอียดอ่อนของพนักงาน โดยไม่ส่งข้อมูลไปยังบริการภายนอก

**เป้าหมายของคุณ**: แสดงให้เห็นว่าโมเดล AI ในเครื่องสามารถให้คำตอบที่มีคุณภาพและมีเวลาแฝงต่ำกว่าหนึ่งวินาที พร้อมรักษาความเป็นส่วนตัวของข้อมูลอย่างสมบูรณ์

### พรอมป์ต์สำหรับทดสอบ

ใช้พรอมป์ต์เหล่านี้เพื่อตรวจสอบการตั้งค่าของคุณ:

```json
[
    "List two benefits of local inference.",
    "Summarize why keeping data on device improves privacy.",
    "Give one trade-off when choosing a small model over a large model."
]
```

### เกณฑ์ความสำเร็จ

- ✅ พรอมป์ต์ทั้งหมดได้รับคำตอบภายใน 2 วินาที
- ✅ ไม่มีข้อมูลออกจากเครื่องของคุณ
- ✅ คำตอบเกี่ยวข้องและเป็นประโยชน์
- ✅ แอปแชตของคุณทำงานได้อย่างราบรื่น

การตรวจสอบนี้ช่วยให้มั่นใจว่าการตั้งค่า Foundry Local ของคุณพร้อมสำหรับเวิร์กช็อปขั้นสูงในเซสชัน 2-6

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->