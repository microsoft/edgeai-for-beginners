# คู่มือการกำหนดค่าสภาพแวดล้อม

## ภาพรวม

ตัวอย่างใน Workshop ใช้ตัวแปรสภาพแวดล้อมสำหรับการกำหนดค่า โดยรวมศูนย์ไว้ใน `.env` ไฟล์ที่รากของ repository วิธีนี้ช่วยให้ปรับแต่งได้ง่ายโดยไม่ต้องแก้ไขโค้ด

## เริ่มต้นอย่างรวดเร็ว

### 1. ตรวจสอบข้อกำหนดเบื้องต้น

```bash
# Check Foundry Local is installed
foundry --version

# Check service is running
foundry server status

# Load a model
foundry run qwen3-0.6b
```

### 2. กำหนดค่าสภาพแวดล้อม

ไฟล์ `.env` ได้รับการกำหนดค่าพร้อมค่าเริ่มต้นที่เหมาะสมแล้ว ผู้ใช้ส่วนใหญ่ไม่จำเป็นต้องเปลี่ยนแปลงอะไร

**ไม่บังคับ**: ตรวจสอบและปรับแต่งการตั้งค่า:
```bash
# Edit .env file
notepad .env  # Windows
nano .env     # macOS/Linux
```

### 3. ใช้การกำหนดค่า

**สำหรับสคริปต์ Python:**
```bash
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
# Environment variables automatically loaded
```

**สำหรับ Notebook:**
```python
# Restart kernel after .env changes
# Variables are loaded when cells execute
```

## ข้อมูลอ้างอิงตัวแปรสภาพแวดล้อม

### การกำหนดค่าหลัก

| ตัวแปร | ค่าเริ่มต้น | คำอธิบาย |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | `qwen3-0.6b` | โมเดลเริ่มต้นสำหรับตัวอย่าง |
| `FOUNDRY_LOCAL_ENDPOINT` | (ว่าง) | เชื่อมต่อกับบริการที่เข้ากันได้กับ OpenAI ที่มีอยู่ |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | URL สำหรับผูกเว็บเซอร์วิสของ SDK ภายในเครื่อง (ไม่บังคับ) |
| `PYTHONPATH` | เส้นทางของ Workshop | เส้นทางค้นหาโมดูล Python |

**ควรกำหนด FOUNDRY_LOCAL_ENDPOINT เมื่อใด FOUNDRY_LOCAL_ENDPOINT:**
- อินสแตนซ์ Foundry Local ระยะไกล
- ใช้ HTTPS สำหรับโฮสต์ที่ไม่ใช่ loopback; อนุญาตให้ใช้ HTTP เฉพาะกับ localhost หรือ IP แบบ loopback เท่านั้น

**ตัวอย่าง:**
```bash
# Local custom bind port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Remote instance
FOUNDRY_LOCAL_ENDPOINT=https://192.168.1.50:<port>/v1
```

### ตัวแปรเฉพาะเซสชัน

#### เซสชัน 02: ไปป์ไลน์ RAG
| ตัวแปร | ค่าเริ่มต้น | วัตถุประสงค์ |
|----------|---------|---------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | โมเดลการฝังเวกเตอร์ |
| `RAG_QUESTION` | กำหนดค่าไว้ล่วงหน้า | คำถามทดสอบ |

#### เซสชัน 03: การเปรียบเทียบประสิทธิภาพ
| ตัวแปร | ค่าเริ่มต้น | วัตถุประสงค์ |
|----------|---------|---------|
| `BENCH_MODELS` | `qwen3-0.6b,qwen2.5-0.5b` | โมเดลที่จะเปรียบเทียบประสิทธิภาพ |
| `BENCH_ROUNDS` | `3` | จำนวนรอบต่อโมเดล |
| `BENCH_PROMPT` | กำหนดค่าไว้ล่วงหน้า | พรอมป์ต์ทดสอบ |
| `BENCH_STREAM` | `0` | วัดเวลาแฝงก่อนโทเค็นแรก |

#### เซสชัน 04: การเปรียบเทียบโมเดล
| ตัวแปร | ค่าเริ่มต้น | วัตถุประสงค์ |
|----------|---------|---------|
| `SLM_ALIAS` | `qwen3-0.6b` | โมเดลภาษาขนาดเล็ก |
| `LLM_ALIAS` | `qwen2.5-7b` | โมเดลภาษาขนาดใหญ่ |
| `COMPARE_PROMPT` | กำหนดค่าไว้ล่วงหน้า | พรอมป์ต์สำหรับเปรียบเทียบ |
| `COMPARE_RETRIES` | `2` | จำนวนครั้งที่ลองใหม่ |

#### เซสชัน 05: การประสานงานหลายเอเจนต์
| ตัวแปร | ค่าเริ่มต้น | วัตถุประสงค์ |
|----------|---------|---------|
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | โมเดลของเอเจนต์นักวิจัย |
| `AGENT_MODEL_EDITOR` | `qwen3-0.6b` | โมเดลของเอเจนต์บรรณาธิการ |
| `AGENT_QUESTION` | กำหนดค่าไว้ล่วงหน้า | คำถามทดสอบ |

### การกำหนดค่าความน่าเชื่อถือ

| ตัวแปร | ค่าเริ่มต้น | วัตถุประสงค์ |
|----------|---------|---------|
| `SHOW_USAGE` | `1` | พิมพ์การใช้โทเค็น |
| `RETRY_ON_FAIL` | `1` | เปิดใช้ตรรกะการลองใหม่ |
| `RETRY_BACKOFF` | `1.0` | ระยะเวลาหน่วงก่อนลองใหม่ (วินาที) |

## การกำหนดค่าทั่วไป

### การตั้งค่าสำหรับการพัฒนา (วนปรับแก้ได้รวดเร็ว)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen3-0.6b
BENCH_MODELS=qwen3-0.6b
SHOW_USAGE=1
```

### การตั้งค่าสำหรับใช้งานจริง (เน้นคุณภาพ)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen2.5-7b
AGENT_MODEL_PRIMARY=phi-4-mini
AGENT_MODEL_EDITOR=qwen2.5-7b
SHOW_USAGE=0
```

### การตั้งค่าสำหรับเปรียบเทียบประสิทธิภาพ
```bash
BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b,qwen2.5-7b
BENCH_ROUNDS=5
BENCH_STREAM=1
```

### การกำหนดบทบาทเฉพาะทางให้เอเจนต์หลายตัว
```bash
AGENT_MODEL_PRIMARY=qwen3-0.6b        # Small default model
AGENT_MODEL_EDITOR=qwen2.5-7b         # Quality for editing
```

### การพัฒนาจากระยะไกล
```bash
FOUNDRY_LOCAL_ENDPOINT=https://dev-server.local:<port>/v1
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
```

## โมเดลที่แนะนำ

### ตามกรณีใช้งาน

**การใช้งานทั่วไป:**
- `phi-4-mini` - สมดุลระหว่างคุณภาพและความเร็ว

**การตอบสนองรวดเร็ว:**
- `qwen2.5-0.5b` - รวดเร็วมาก เหมาะสำหรับการจัดประเภท
- `phi-4-mini` - รวดเร็วและมีคุณภาพดี

**คุณภาพสูง:**
- `qwen2.5-7b` - คุณภาพดีที่สุด แต่ใช้ทรัพยากรมากกว่า
- `phi-4-mini` - คุณภาพดีและใช้ทรัพยากรน้อยกว่า

**การสร้างโค้ด:**
- `qwen2.5-coder-0.5b` - ออกแบบมาเฉพาะสำหรับโค้ด
- `phi-4-mini` - ใช้เขียนโค้ดได้ทั่วไป

### ตามทรัพยากรที่มี

**ทรัพยากรน้อย (< RAM 8GB):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-0.5b
SLM_ALIAS=qwen2.5-0.5b
LLM_ALIAS=phi-4-mini
```

**ทรัพยากรปานกลาง (RAM 8-16GB):**
```bash
FOUNDRY_LOCAL_ALIAS=phi-4-mini
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-7b
```

**ทรัพยากรมาก (RAM 16GB ขึ้นไป):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-7b
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-14b
```

## การกำหนดค่าขั้นสูง

### ปลายทางที่กำหนดเอง

```bash
# Connect to an existing service
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>

# Remote staging service
FOUNDRY_LOCAL_ENDPOINT=https://staging.internal:<port>/v1

# Remote production service
FOUNDRY_LOCAL_ENDPOINT=https://prod.internal:<port>/v1

# To change the local SDK service's listening address instead:
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>
```

### Temperature และการสุ่มตัวอย่าง (กำหนดค่าแทนในโค้ด)

```python
# In your scripts/notebooks
os.environ['TEMPERATURE'] = '0.7'
os.environ['TOP_P'] = '0.9'
```

### การตั้งค่าแบบผสม Azure OpenAI

```bash
# Use local for development
FOUNDRY_LOCAL_ALIAS=phi-4-mini

# Configure Azure for production fallback
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
AZURE_OPENAI_API_KEY=your-key-here
```

ตัวอย่าง Azure cloud ใช้ API Foundry Models v1 ที่พร้อมใช้งานทั่วไป ณ
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; ไม่จำเป็นต้องกำหนดค่า `api-version` ที่ระบุวันที่
ดู [วงจรการใช้งาน API v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

## การแก้ไขปัญหา

### ไม่ได้โหลดตัวแปรสภาพแวดล้อม

**อาการ:**
- สคริปต์ใช้โมเดลไม่ถูกต้อง
- เกิดข้อผิดพลาดในการเชื่อมต่อ
- ระบบไม่รู้จักตัวแปร

**วิธีแก้ไข:**
```bash
# 1. Verify .env exists in repository root
ls -la .env  # macOS/Linux
dir .env     # Windows

# 2. Check file is not .env.txt (Windows)
# Ensure no hidden extension

# 3. For notebooks: Restart kernel
# Kernel > Restart

# 4. For scripts: Check working directory
pwd  # Should be in Workshop or repository root
```

### ปัญหาการเชื่อมต่อบริการ

**อาการ:**
- ข้อผิดพลาด “Connection refused”
- “Service not available”
- ข้อผิดพลาดหมดเวลา

**วิธีแก้ไข:**
```bash
# 1. Check service status
foundry server status

# 2. Start if not running
foundry server start

# 3. Verify endpoint
# Check port in status output
foundry server status | grep "Port"

# 4. Update .env if needed
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>
```

### ไม่พบโมเดล

**อาการ:**
- ข้อผิดพลาด “Model not found”
- ระบบไม่รู้จัก “Alias”

**วิธีแก้ไข:**
```bash
# 1. List available models
foundry model list

# 2. Load required model
foundry run phi-4-mini

# 3. Update .env with available model
FOUNDRY_LOCAL_ALIAS=<available-model>
```

### ข้อผิดพลาดในการนำเข้า

**อาการ:**
- ข้อผิดพลาด “Module not found”

**วิธีแก้ไข:**

```bash
# 1. Activate virtual environment
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# 2. Install dependencies
pip install -r requirements.txt
```

## การทดสอบการกำหนดค่า

### ตรวจสอบการโหลดสภาพแวดล้อม

```python
# test_env.py
import os
from dotenv import load_dotenv

load_dotenv()

print("Core Configuration:")
print(f"  FOUNDRY_LOCAL_ALIAS: {os.getenv('FOUNDRY_LOCAL_ALIAS')}")
print(f"  FOUNDRY_LOCAL_ENDPOINT: {os.getenv('FOUNDRY_LOCAL_ENDPOINT') or 'auto'}")

print("\nSession 04:")
print(f"  SLM_ALIAS: {os.getenv('SLM_ALIAS')}")
print(f"  LLM_ALIAS: {os.getenv('LLM_ALIAS')}")

print("\nSession 05:")
print(f"  AGENT_MODEL_PRIMARY: {os.getenv('AGENT_MODEL_PRIMARY')}")
print(f"  AGENT_MODEL_EDITOR: {os.getenv('AGENT_MODEL_EDITOR')}")
```

### ทดสอบการเชื่อมต่อ Foundry Local

```python
# test_connection.py
import os
from foundry_local_sdk import Configuration, FoundryLocalManager

alias = os.getenv('FOUNDRY_LOCAL_ALIAS', 'qwen3-0.6b')
endpoint = os.getenv('FOUNDRY_LOCAL_BIND_URL', 'http://127.0.0.1:0').rstrip('/')
if endpoint.endswith('/v1'):
    endpoint = endpoint[:-3]

try:
    config = Configuration(
        app_name="edgeai-for-beginners-workshop",
        web=Configuration.WebService(urls=endpoint),
    )
    FoundryLocalManager.initialize(config)
    manager = FoundryLocalManager.instance
    model = manager.catalog.get_model(alias)
    if model is None:
        raise ValueError(f"Model {alias!r} was not found in the catalog")
    model.download()
    model.load()
    manager.start_web_service()
    print(f"✓ Connected to {manager.urls[0]}/v1")
    print(f"✓ Model: {model.id}")
except Exception as e:
    print(f"✗ Connection failed: {e}")
```

## แนวทางปฏิบัติที่ดีด้านความปลอดภัย

### 1. อย่าคอมมิตข้อมูลลับเด็ดขาด

```bash
# .gitignore should include:
.env
.env.local
*.key
```

### 2. ใช้ไฟล์ .env แยกกัน

```bash
.env              # Default configuration
.env.local        # Local overrides (gitignored)
.env.production   # Production config (secure storage)
```

### 3. เปลี่ยน API key เป็นระยะ

```bash
# For Azure OpenAI or other cloud services
# Regularly rotate keys and update .env
```

### 4. ใช้การกำหนดค่าแยกตามสภาพแวดล้อม

```bash
# Connect to an existing development service
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1

# Or bind the local SDK web service to a custom port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Production (use secrets management)
FOUNDRY_LOCAL_ENDPOINT=${PROD_FOUNDRY_ENDPOINT}
```

## เอกสารประกอบ SDK

- **Repository หลัก**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **เอกสารประกอบ API**: ตรวจสอบ repository ของ SDK เพื่อดูข้อมูลล่าสุด

## แหล่งข้อมูลเพิ่มเติม

- `QUICK_START.md` - คู่มือเริ่มต้นใช้งาน
- `Workshop/samples/*/README.md` - คู่มือเฉพาะตัวอย่าง

---

**อัปเดตล่าสุด**: 2025-01-08  
**เวอร์ชัน**: 2.0  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->