# AGENTS.md

> **คู่มือนักพัฒนาสำหรับการมีส่วนร่วมใน EdgeAI for Beginners**
> 
> เอกสารนี้ให้ข้อมูลอย่างครอบคลุมสำหรับนักพัฒนา เอเจนต์ AI และผู้มีส่วนร่วมที่ทำงานกับที่เก็บนี้ ครอบคลุมการตั้งค่า เวิร์กโฟลว์การพัฒนา การทดสอบ และแนวทางปฏิบัติที่ดีที่สุด
> 
> **อัปเดตล่าสุด**: 12 ธันวาคม 2026 | **เวอร์ชันเอกสาร**: 3.1

## สารบัญ

- [ภาพรวมโครงการ](#project-overview)
- [โครงสร้างที่เก็บ](#repository-structure)
- [ข้อกำหนดเบื้องต้น](#prerequisites)
- [คำสั่งตั้งค่า](#setup-commands)
- [เวิร์กโฟลว์การพัฒนา](#development-workflow)
- [คำแนะนำในการทดสอบ](#testing-instructions)
- [แนวทางรูปแบบโค้ด](#code-style-guidelines)
- [แนวทางการส่ง Pull Request](#pull-request-guidelines)
- [ระบบการแปล](#translation-system)
- [การผสานรวม Foundry Local](#foundry-local-integration)
- [การสร้างและการปรับใช้](#build-and-deployment)
- [ปัญหาที่พบบ่อยและการแก้ไขปัญหา](#common-issues-and-troubleshooting)
- [แหล่งข้อมูลเพิ่มเติม](#additional-resources)
- [หมายเหตุเฉพาะโครงการ](#project-specific-notes)
- [ขอความช่วยเหลือ](#getting-help)

## ภาพรวมโครงการ

EdgeAI for Beginners เป็นที่เก็บสื่อการเรียนรู้ที่ครอบคลุมการพัฒนา Edge AI ด้วย Small Language Models (SLM)หลักสูตรครอบคลุมพื้นฐาน EdgeAI การปรับใช้โมเดล เทคนิคการเพิ่มประสิทธิภาพ และการนำไปใช้งานจริงที่พร้อมสำหรับการใช้งานจริง โดยใช้ Microsoft Foundry Local และเฟรมเวิร์ก AI ต่างๆ

**เทคโนโลยีหลัก:**
- Python 3.8+ สำหรับตัวอย่างทั่วไป; Python 3.11+ สำหรับตัวอย่าง Foundry Local SDK
- .NET C# (AI/ตัวอย่าง ML)
- JavaScript/Node.js กับ Electron (สำหรับแอปพลิเคชันเดสก์ท็อป)
- Microsoft Foundry Local SDK
- Microsoft Windows ML 
- VSCode AI Toolkit
- OpenAI SDK
- เฟรมเวิร์ก AI: LangChain, Semantic Kernel, Chainlit
- การเพิ่มประสิทธิภาพโมเดล: Llama.cpp, Microsoft Olive, OpenVINO, Apple MLX

**ประเภทที่เก็บ:** ที่เก็บเนื้อหาการเรียนรู้ที่มี 8 โมดูลและแอปพลิเคชันตัวอย่างที่ครอบคลุม 10 รายการ

**สถาปัตยกรรม:** เส้นทางการเรียนรู้แบบหลายโมดูล พร้อมตัวอย่างภาคปฏิบัติที่สาธิตรูปแบบการปรับใช้ edge AI

## โครงสร้างที่เก็บ

```
edgeai-for-beginners/
├── introduction.md          # Course introduction and overview
├── Module01-07/            # Core educational modules (Markdown)
├── Module08/               # Foundry Local toolkit with 10 samples
│   ├── samples/01-06/     # Foundation samples (Python)
│   ├── samples/07/        # API client (Python)
│   ├── samples/08/        # Windows 11 chat app (Electron)
│   └── samples/09-10/     # Advanced multi-agent systems (Python)
├── Workshop/               # Hands-on workshop materials
│   ├── samples/           # Workshop Python samples with utilities
│   │   ├── session01/     # Chat bootstrap samples
│   │   ├── session02-06/  # Progressive workshop sessions
│   │   └── util/          # Workshop utility modules
│   ├── notebooks/         # Jupyter notebook tutorials
│   └── scripts/           # Validation and testing tools
├── translations/          # Multi-language translations (50+ languages)
├── translated_images/     # Localized images
└── imgs/                  # Course images and assets
```

## ข้อกำหนดเบื้องต้น

### เครื่องมือที่จำเป็น

- **Python 3.11+** - สำหรับตัวอย่าง Foundry Local SDK 2.5.0; ตัวอย่างอื่นอาจมีข้อกำหนดของตนเอง
- **Node.js 16+** - สำหรับแอปพลิเคชันตัวอย่าง Electron
- **Git** - สำหรับควบคุมเวอร์ชัน
- **Microsoft Foundry Local** - สำหรับเรียกใช้โมเดล AI ในเครื่อง

### เครื่องมือที่แนะนำ

- **Visual Studio Code** - พร้อมส่วนขยาย Python, Jupyter และ Pylance
- **Windows Terminal** - เพื่อประสบการณ์ใช้งานบรรทัดคำสั่งที่ดียิ่งขึ้น (ผู้ใช้ Windows)
- **Docker** - สำหรับการพัฒนาในคอนเทนเนอร์ (ไม่บังคับ)

### ข้อกำหนดของระบบ

- **RAM**: ขั้นต่ำ 8GB; แนะนำ 16GB ขึ้นไปสำหรับกรณีใช้งานหลายโมเดล
- **พื้นที่จัดเก็บ**: พื้นที่ว่าง 10GB ขึ้นไปสำหรับโมเดลและข้อกำหนดพึ่งพา
- **ระบบปฏิบัติการ**: Windows 10/11, macOS 11+ หรือ Linux (Ubuntu 20.04+)
- **ฮาร์ดแวร์**: CPU ที่รองรับ AVX2; GPU (CUDA, Qualcomm NPU) ไม่บังคับแต่แนะนำ

### ความรู้พื้นฐานที่จำเป็น

- ความเข้าใจพื้นฐานเกี่ยวกับการเขียนโปรแกรม Python
- คุ้นเคยกับอินเทอร์เฟซบรรทัดคำสั่ง
- ความเข้าใจเกี่ยวกับแนวคิด/AI/ML (สำหรับการพัฒนาตัวอย่าง)
- เวิร์กโฟลว์ Git และกระบวนการ Pull Request

## คำสั่งตั้งค่า

### ตั้งค่าที่เก็บ

```bash
# Clone the repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners

# No build step required - this is primarily an educational content repository
```

### ตั้งค่าตัวอย่าง Python (ตัวอย่าง Module08 และ Workshop)

```bash
# Create and activate virtual environment
python -m venv .venv
# On Windows
.venv\Scripts\activate
# On macOS/Linux
source .venv/bin/activate

# Install Foundry Local SDK and dependencies
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"

# Install additional dependencies for Module08 samples
cd Module08
pip install -r requirements.txt

# Install Workshop dependencies
cd ../Workshop
pip install -r requirements.txt
```

### ตั้งค่าตัวอย่าง Node.js (ตัวอย่าง 08 - แอปแชต Windows)

```bash
cd Module08/samples/08
npm install

# Start in development mode
npm run dev

# Build for production
npm run build

# Create installer
npm run dist
```

### ตั้งค่า Foundry Local

จำเป็นต้องใช้ Foundry Local เพื่อเรียกใช้ตัวอย่าง ดาวน์โหลดและติดตั้งจากที่เก็บอย่างเป็นทางการ:

**การติดตั้ง:**
- **Windows**: `winget install Microsoft.FoundryLocal`
- **macOS**: `brew tap microsoft/foundrylocal && brew install foundrylocal`
- **ด้วยตนเอง**: ดาวน์โหลดจาก [หน้ารุ่นเผยแพร่](https://github.com/microsoft/Foundry-Local/releases)

**เริ่มต้นใช้งานอย่างรวดเร็ว:**
```bash
# Run a small model in the current Foundry Local catalog
foundry run qwen3-0.6b

# List available models
foundry model list

# Check service status
foundry server status
```

**หมายเหตุ**: Foundry Local จะเลือกโมเดลรุ่นที่เหมาะสมที่สุดกับฮาร์ดแวร์ของคุณโดยอัตโนมัติ (CUDA GPU, Qualcomm NPU หรือ CPU).

### สถานะ GA และแนวทางการใช้ API

- Microsoft ประกาศว่า Foundry Local พร้อมใช้งานทั่วไปแล้ว แต่อย่าสมมติว่า SDK หรือเครื่องมือแต่ละรายการมีวงจรการใช้งานเหมือนกัน ณ วันที่ 2026-12-13 แพ็กเกจ Python เวอร์ชันล่าสุด `foundry-local-sdk` 2.5.0 ถูกจัดประเภทเป็น Alpha บน PyPI; แพ็กเกจเวอร์ชันก่อนหน้า 1.2.4 ก็ถูกจัดประเภทเป็น Alpha เช่นกัน ใช้แพ็กเกจเวอร์ชัน 2.5.0 ที่ระบุไว้สำหรับตัวอย่างเหล่านี้ แต่ให้อธิบาย Python API ว่าเป็น Alpha จนกว่า metadata อย่างเป็นทางการของแพ็กเกจจะระบุว่ามีรุ่น GA
- Foundry Local CLI เป็นรุ่น Preview ใน Microsoft Learn รุ่น CLI ล่าสุดคือ `cli-preview-0.14.0`; ให้อธิบายคำแนะนำเกี่ยวกับ CLI ว่าเป็น Preview ไม่ใช่ GA
- ตัวอย่าง Azure cloud ในหลักสูตรใช้ Microsoft Foundry Models v1 OpenAI-compatible API ซึ่งพร้อมใช้งานทั่วไปแล้ว ตั้งค่า base URL เป็น `<resource-endpoint>/openai/v1/`; อย่าเพิ่มพารามิเตอร์ `api-version` หลักสูตรนี้ยังไม่ได้ใช้ `azure-ai-projects`ดังนั้นอย่าเพิ่มสิ่งนี้เป็นข้อกำหนดพึ่งพาที่ไม่ได้ใช้งาน
- ขั้นต่ำของไคลเอ็นต์ OpenAI สำหรับ Python ในสภาพแวดล้อมของหลักสูตรคือ `3.68.0`ให้กำหนดขั้นต่ำนี้ให้ตรงกันในไฟล์ requirements และเซลล์ติดตั้งในโน้ตบุ๊ก

ข้อมูลอ้างอิงสถานะอย่างเป็นทางการ:

- [ประกาศ Foundry Local GA](https://devblogs.microsoft.com/foundry/foundry-local-ga/)
- [Foundry Local Python SDK บน PyPI](https://pypi.org/project/foundry-local-sdk/)
- [ข้อมูลอ้างอิง Foundry Local CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
- [วงจรการใช้งาน Microsoft Foundry Models v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [OpenAI Python SDK บน PyPI](https://pypi.org/project/openai/)

## เวิร์กโฟลว์การพัฒนา

### การพัฒนาเนื้อหา

ที่เก็บนี้ประกอบด้วยเนื้อหาการเรียนรู้เป็นหลักในรูปแบบ **เนื้อหาการเรียนรู้ Markdown**. เมื่อทำการเปลี่ยนแปลง:

1. แก้ไขไฟล์ `.md` ในไดเรกทอรีโมดูลที่เหมาะสม
2. ทำตามรูปแบบการจัดรูปแบบที่มีอยู่
3. ตรวจสอบให้แน่ใจว่าตัวอย่างโค้ดถูกต้องและผ่านการทดสอบ
4. อัปเดตเนื้อหาที่แปลแล้วซึ่งเกี่ยวข้อง หากจำเป็น (หรือปล่อยให้ระบบอัตโนมัติจัดการ)

### การพัฒนาแอปพลิเคชันตัวอย่าง

สำหรับตัวอย่าง Python ใน Module08 (ตัวอย่าง 01-07, 09-10):
```bash
cd Module08
python samples/01/chat_quickstart.py "Test message"
```

สำหรับตัวอย่าง Python ใน Workshop:
```bash
cd Workshop/samples/session01
python chat_bootstrap.py "Test message"
```

สำหรับตัวอย่าง Electron (ตัวอย่าง 08):
```bash
cd Module08/samples/08
npm run dev  # Development with hot reload
```

### การทดสอบแอปพลิเคชันตัวอย่าง

ตัวอย่าง Python ไม่มีการทดสอบอัตโนมัติ แต่ตรวจสอบความถูกต้องได้ด้วยการเรียกใช้:
```bash
# Test basic chat functionality
python samples/01/chat_quickstart.py "Hello"

# Test with specific model
set MODEL=phi-4-mini
python samples/02/openai_sdk_client.py
```

ตัวอย่าง Electron มีโครงสร้างพื้นฐานสำหรับการทดสอบ:
```bash
cd Module08/samples/08
npm test           # Run unit tests
npm run test:e2e   # Run end-to-end tests
npm run lint       # Check code style
```

## คำแนะนำในการทดสอบ

### การตรวจสอบความถูกต้องของเนื้อหา

ที่เก็บนี้ใช้เวิร์กโฟลว์การแปลอัตโนมัติ ไม่จำเป็นต้องทดสอบการแปลด้วยตนเอง

**การตรวจสอบเนื้อหาด้วยตนเอง:**
1. ตรวจสอบการแสดงผล Markdown โดยแสดงตัวอย่าง `.md` ไฟล์
2. ตรวจสอบว่าลิงก์ทั้งหมดชี้ไปยังปลายทางที่ถูกต้อง
3. ทดสอบโค้ดตัวอย่างที่รวมอยู่ในเอกสาร
4. ตรวจสอบว่ารูปภาพโหลดได้ถูกต้อง

### การทดสอบแอปพลิเคชันตัวอย่าง

**ตัวอย่าง/Module08/08 (แอป Electron) มีการทดสอบที่ครอบคลุม:**
```bash
cd Module08/samples/08

# Run all tests
npm test

# Run unit tests only
npm test -- --testPathPattern=unit

# Run integration tests
npm run test:integration

# Run E2E tests
npm run test:e2e

# Check test coverage
npm test -- --coverage
```

**ควรทดสอบตัวอย่าง Python ด้วยตนเอง:**
```bash
# Module08 samples
python samples/01/chat_quickstart.py "Test prompt"
python samples/04/chainlit_rag.py
python samples/09/multi_agent_system.py

# Workshop samples
cd Workshop/samples/session01
python chat_bootstrap.py "Test prompt"

# Use Workshop validation tools
cd Workshop/scripts
python validate_samples.py  # Validate syntax and imports
python test_samples.py      # Run smoke tests
```

## แนวทางรูปแบบโค้ด

### เนื้อหา Markdown

- ใช้ลำดับชั้นหัวข้อให้สม่ำเสมอ (# สำหรับชื่อเรื่อง, ## สำหรับส่วนหลัก, ### สำหรับส่วนย่อย)
- ระบุภาษาให้กับบล็อกโค้ด: ```python, ```bash, ```javascript
- ใช้รูปแบบเดิมสำหรับตาราง รายการ และการเน้นข้อความ
- จัดบรรทัดให้อ่านง่าย (ตั้งเป้าไว้ที่ ~80-100 ตัวอักษร แต่ไม่ใช่ข้อบังคับตายตัว)
- ใช้ลิงก์สัมพัทธ์สำหรับการอ้างอิงภายใน

### รูปแบบโค้ด Python

- ปฏิบัติตามข้อกำหนด PEP 8
- ใช้ type hint ตามความเหมาะสม
- ใส่ docstring ให้ฟังก์ชันและคลาส
- ใช้ชื่อตัวแปรที่สื่อความหมาย
- เขียนฟังก์ชันให้ทำหน้าที่เฉพาะและกระชับ

### JavaScript/รูปแบบโค้ด Node.js

```bash
# Electron sample follows ESLint configuration
cd Module08/samples/08
npm run lint        # Check for style issues
npm run lint:fix    # Auto-fix style issues
npm run format      # Format with Prettier
```

**แนวทางหลัก:**
- มีการกำหนดค่า ESLint ไว้ในตัวอย่าง 08
- ใช้ Prettier จัดรูปแบบโค้ด
- ใช้ไวยากรณ์ ES6+ สมัยใหม่
- ทำตามรูปแบบที่มีอยู่ในโค้ดเบส

## แนวทางการส่ง Pull Request

### เวิร์กโฟลว์การมีส่วนร่วม

1. **Fork ที่เก็บ** และสร้าง branch ใหม่จาก `main`
2. **ทำการเปลี่ยนแปลง** โดยปฏิบัติตามแนวทางรูปแบบโค้ด
3. **ทดสอบอย่างละเอียด** ตามคำแนะนำในการทดสอบด้านบน
4. **Commit ด้วยข้อความที่ชัดเจน** โดยใช้รูปแบบ conventional commits
5. **Push ไปยัง fork ของคุณ** แล้วสร้าง pull request
6. **ตอบกลับข้อเสนอแนะ** จากผู้ดูแลระหว่างการตรวจสอบ

### หลักเกณฑ์การตั้งชื่อ Branch

- `feature/<module>-<description>` - สำหรับฟีเจอร์หรือเนื้อหาใหม่
- `fix/<module>-<description>` - สำหรับการแก้ไขข้อบกพร่อง
- `docs/<description>` - สำหรับการปรับปรุงเอกสาร
- `refactor/<description>` - สำหรับการปรับโครงสร้างโค้ด

### รูปแบบข้อความ Commit

ปฏิบัติตาม [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(<scope>): <description>

[optional body]

[optional footer]
```

**ตัวอย่าง:**
```
feat(Module08): add intent-based routing notebook
docs(AGENTS): update Foundry Local setup instructions
fix(samples/08): resolve Electron build issue
```

### รูปแบบชื่อเรื่อง
```
[ModuleXX] Brief description of change
```
หรือ
```
[Module08/samples/XX] Description for sample changes
```

### จรรยาบรรณ

ผู้มีส่วนร่วมทุกคนต้องปฏิบัติตาม [จรรยาบรรณ Open Source ของ Microsoft](https://opensource.microsoft.com/codeofconduct/)โปรดอ่าน [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) ก่อนมีส่วนร่วม

### ก่อนส่ง

**สำหรับการเปลี่ยนแปลงเนื้อหา:**
- แสดงตัวอย่างไฟล์ Markdown ที่แก้ไขทั้งหมด
- ตรวจสอบว่าลิงก์และรูปภาพใช้งานได้
- ตรวจหาคำสะกดผิดและข้อผิดพลาดทางไวยากรณ์

**สำหรับการเปลี่ยนแปลงโค้ดตัวอย่าง (ตัวอย่าง/Module08/08):**
```bash
npm run lint
npm test
```

**สำหรับการเปลี่ยนแปลงตัวอย่าง Python:**
- ทดสอบว่าตัวอย่างเรียกใช้ได้สำเร็จ
- ตรวจสอบว่าการจัดการข้อผิดพลาดทำงานได้
- ตรวจสอบความเข้ากันได้กับ Foundry Local

### กระบวนการตรวจทาน

- ตรวจทานการเปลี่ยนแปลงเนื้อหาการเรียนรู้ในด้านความถูกต้องและความชัดเจน
- ทดสอบการทำงานของตัวอย่างโค้ด
- GitHub Actions จะจัดการการอัปเดตคำแปลโดยอัตโนมัติ

## ระบบการแปล

**สำคัญ:** ที่เก็บนี้ใช้การแปลอัตโนมัติผ่าน GitHub Actions

- คำแปลอยู่ในไดเรกทอรี `/translations/` directory (มากกว่า 50 ภาษา)
- ทำงานอัตโนมัติผ่านเวิร์กโฟลว์ `co-op-translator.yml` workflow
- **ห้ามแก้ไขไฟล์คำแปลด้วยตนเอง** - เพราะระบบจะเขียนทับ
- แก้ไขเฉพาะไฟล์ต้นฉบับภาษาอังกฤษในไดเรกทอรีรากและไดเรกทอรีโมดูล
- ระบบจะสร้างคำแปลโดยอัตโนมัติเมื่อ push ไปยัง branch `main` branch

## การผสานรวม Foundry Local

ตัวอย่าง Module08 ส่วนใหญ่ต้องเปิดใช้งาน Microsoft Foundry Local

### การติดตั้งและการตั้งค่า

**ติดตั้ง Foundry Local:**
```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**ติดตั้ง Python SDK:**
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### เริ่มใช้งาน Foundry Local
```bash
# Start the runtime and run a small model from the current catalog
foundry run qwen3-0.6b

# Check service status
foundry server status

# List available models
foundry model list
```

### การใช้ SDK (Python)
```python
from foundry_local_sdk import (
    ChatSession,
    Configuration,
    FoundryLocalManager,
    MessageItem,
    Request,
    TextItem,
)

FoundryLocalManager.initialize(Configuration(app_name="EdgeAIForBeginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen3-0.6b")
if model is None:
    raise RuntimeError("The qwen3-0.6b alias is not available in this catalog.")
model.download()
model.load()

with ChatSession(model) as session:
    with Request().add_item(MessageItem.user("Hello!")) as request:
        with session.process_request(request) as response:
            for item in response:
                if isinstance(item, TextItem):
                    print(item.text)

model.unload()
manager.close()
```

### ตรวจสอบ Foundry Local
```bash
# Service status and endpoint
foundry server status

# List loaded models (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models

# Note: Port is displayed when running 'foundry server status'
```

### ตัวแปรสภาพแวดล้อมสำหรับตัวอย่าง

ตัวอย่างส่วนใหญ่ใช้ตัวแปรสภาพแวดล้อมเหล่านี้:
```bash
# Foundry Local configuration
# Model alias used by the local samples
set MODEL=qwen3-0.6b
# The in-process SDK does not require an API key. HTTP samples may use a
# placeholder key when they explicitly start the optional local web service.
set API_KEY=none

# Optional HTTP endpoint (only for samples using the web service).
# Replace PORT with the port reported by the running service.
set BASE_URL=http://localhost:PORT

# Microsoft Foundry project clients use this endpoint with Microsoft Entra ID.
set FOUNDRY_PROJECT_ENDPOINT=https://your-resource.services.ai.azure.com/api/projects/your-project

# OpenAI-compatible Microsoft Foundry endpoints accept a key or bearer token.
set AZURE_INFERENCE_CREDENTIAL=your-key-or-token
```

**หมายเหตุ**: Foundry Local SDK 2.5.0 ทำการอนุมานภายในกระบวนการตามค่าเริ่มต้น ตัวอย่างที่ใช้ HTTP ซึ่งเข้ากันได้กับ OpenAI ต้องเริ่มบริการเว็บเสริมอย่างชัดเจนและใช้ URL ที่รายงานไว้ นามแฝงในแค็ตตาล็อกและรุ่นที่มีให้ใช้งานขึ้นอยู่กับฮาร์ดแวร์และอาจเปลี่ยนแปลงได้ตามเวลา แพ็กเกจ Python ถูกจัดประเภทเป็น Alpha; CLI เป็น Preview

## การสร้างและการปรับใช้

### การปรับใช้เนื้อหา

ที่เก็บนี้เป็นเอกสารเป็นหลัก จึงไม่จำเป็นต้องมีกระบวนการสร้างเนื้อหา

### การสร้างแอปพลิเคชันตัวอย่าง

**แอปพลิเคชัน Electron (ตัวอย่าง/Module08/08):**
```bash
cd Module08/samples/08

# Development build
npm run dev

# Production build
npm run build

# Create Windows installer
npm run dist

# Create portable executable
npm run pack
```

**ตัวอย่าง Python:**
ไม่มีกระบวนการสร้าง เรียกใช้ตัวอย่างได้โดยตรงด้วยตัวแปลภาษา Python

## ปัญหาที่พบบ่อยและการแก้ไขปัญหา

> **เคล็ดลับ**: ตรวจสอบ [GitHub Issues](https://github.com/microsoft/edgeai-for-beginners/issues) เพื่อดูปัญหาและวิธีแก้ไขที่ทราบแล้ว

### ปัญหาสำคัญ (ขัดขวางการทำงาน)

#### Foundry Local ไม่ได้ทำงาน
**ปัญหา:** ตัวอย่างทำงานล้มเหลวพร้อมข้อผิดพลาดในการเชื่อมต่อ

**วิธีแก้ไข:**
```bash
# Check if service is running
foundry server status

# Start service with a model
foundry run qwen3-0.6b

# Or explicitly start service
foundry server start

# List loaded models
foundry model list

# Verify via REST API (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models
```

### ปัญหาที่พบบ่อย (ปานกลาง)

#### ปัญหาสภาพแวดล้อมเสมือน Python
**ปัญหา:** ข้อผิดพลาดในการนำเข้าโมดูล

**วิธีแก้ไข:**
```bash
# Ensure virtual environment is activated
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

#### ปัญหาการสร้าง Electron
**ปัญหา:** การติดตั้ง npm หรือการสร้างล้มเหลว

**วิธีแก้ไข:**
```bash
cd Module08/samples/08
# Clean install
npm run clean
rm -rf node_modules package-lock.json
npm install
```

### ปัญหาเวิร์กโฟลว์ (เล็กน้อย)

#### ข้อขัดแย้งในเวิร์กโฟลว์การแปล
**ปัญหา:** Pull Request การแปลขัดแย้งกับการเปลี่ยนแปลงของคุณ

**วิธีแก้ไข:**
- แก้ไขเฉพาะไฟล์ต้นฉบับภาษาอังกฤษ
- ปล่อยให้เวิร์กโฟลว์การแปลอัตโนมัติจัดการคำแปล
- หากเกิดข้อขัดแย้ง ให้ผสาน `main` เข้า branch ของคุณหลังจากผสานคำแปลแล้ว

#### ดาวน์โหลดโมเดลไม่สำเร็จ
**ปัญหา:** Foundry Local ดาวน์โหลดโมเดลไม่สำเร็จ

**วิธีแก้ไข:**
```bash
# Check internet connectivity
# Clear model cache and retry
foundry cache remove <model-alias>
foundry run <model-alias>

# Check available disk space (models can be 2-16GB)
# Verify firewall settings allow downloads
```

## แหล่งข้อมูลเพิ่มเติม

### เส้นทางการเรียนรู้
- **เส้นทางระดับเริ่มต้น:** โมดูล 01-02 (7-9 ชั่วโมง)
- **เส้นทางระดับกลาง:** โมดูล 03-04 (9-11 ชั่วโมง)
- **เส้นทางระดับสูง:** โมดูล 05-07 (12-15 ชั่วโมง)
- **เส้นทางระดับผู้เชี่ยวชาญ:** Module 08 (8-10 ชั่วโมง)
- **เวิร์กช็อปภาคปฏิบัติ:** เอกสารประกอบ Workshop (6-8 ชั่วโมง)

### เนื้อหาสำคัญของโมดูล
- **Module01:** พื้นฐาน EdgeAI และกรณีศึกษาจากการใช้งานจริง
- **Module02:** Small Language Model (SLM) ตระกูลและสถาปัตยกรรม
- **Module03:** กลยุทธ์การปรับใช้ในเครื่องและบนคลาวด์
- **Module04:** การเพิ่มประสิทธิภาพโมเดลด้วยเฟรมเวิร์กหลายแบบ (Llama.cpp, Microsoft Olive, OpenVINO, Qualcomm QNN, Apple MLX)
- **Module05:** SLMOps - การดำเนินงานระบบจริง
- **Module06:** เอเจนต์ AI และการเรียกใช้ฟังก์ชัน
- **Module07:** การติดตั้งใช้งานเฉพาะแพลตฟอร์ม
- **Module08:** ชุดเครื่องมือ Foundry Local พร้อมตัวอย่างครบถ้วน 10 รายการ

### การพึ่งพาภายนอก
- [Microsoft Foundry Local](https://github.com/microsoft/Foundry-Local) - รันไทม์โมเดล AI ในเครื่องพร้อม API ที่เข้ากันได้กับ OpenAI
  - [เอกสารประกอบ](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
  - [Python SDK 2.5.0](https://github.com/microsoft/Foundry-Local/blob/releases/rel-2.5.0/sdk_v2/python/README.md)
  - [JavaScript SDK](https://github.com/microsoft/Foundry-Local/tree/main/sdk/javascript)
- [Llama.cpp](https://github.com/ggml-org/llama.cpp) - เฟรมเวิร์กการเพิ่มประสิทธิภาพ
- [Microsoft Olive](https://microsoft.github.io/Olive/) - ชุดเครื่องมือเพิ่มประสิทธิภาพโมเดล
- [OpenVINO](https://docs.openvino.ai/) - ชุดเครื่องมือเพิ่มประสิทธิภาพของ Intel

## หมายเหตุเฉพาะโครงการ

### แอปพลิเคชันตัวอย่าง Module08

ที่เก็บนี้มีแอปพลิเคชันตัวอย่างที่ครอบคลุม 10 รายการ:

1. **01-เริ่มต้นใช้งาน REST Chat** - การผสานรวม OpenAI SDK ขั้นพื้นฐาน
2. **02-การผสานรวม OpenAI SDK** - ฟีเจอร์ SDK ขั้นสูง
3. **03-การค้นหาโมเดลและการเปรียบเทียบประสิทธิภาพ** - เครื่องมือเปรียบเทียบโมเดล
4. **04-แอปพลิเคชัน RAG ด้วย Chainlit** - การสร้างแบบเสริมด้วยการดึงข้อมูล (RAG)
5. **05-การประสานงานหลายเอเจนต์** - การประสานงานเอเจนต์ขั้นพื้นฐาน
6. **06-เราเตอร์โมเดลในฐานะเครื่องมือ** - การกำหนดเส้นทางโมเดลอย่างชาญฉลาด
7. **07-ไคลเอ็นต์ API โดยตรง** - การผสานรวม API ระดับต่ำ
8. **08-แอปแชต Windows 11** - แอปพลิเคชันเดสก์ท็อป Electron แบบเนทีฟ
9. **09-ระบบหลายเอเจนต์ขั้นสูง** - การประสานงานเอเจนต์ที่ซับซ้อน
10. **10-เฟรมเวิร์ก Foundry Tools** - LangChain/การผสานรวม Semantic Kernel

### แอปพลิเคชันตัวอย่าง Workshop

Workshop ประกอบด้วย 6 เซสชันแบบต่อเนื่อง พร้อมการนำไปใช้จริง:

1. **เซสชัน 01** - เริ่มต้นระบบแชตพร้อมผสานรวม Foundry Local
2. **เซสชัน 02** - ไปป์ไลน์ RAG และการประเมินผลด้วย RAGAS
3. **เซสชัน 03** - การเปรียบเทียบประสิทธิภาพโมเดลโอเพนซอร์ส
4. **เซสชัน 04** - การเปรียบเทียบและเลือกโมเดล
5. **เซสชัน 05** - ระบบประสานงานหลายเอเจนต์
6. **เซสชัน 06** - การกำหนดเส้นทางโมเดลและการจัดการไปป์ไลน์

ตัวอย่างแต่ละรายการสาธิตแง่มุมต่างๆ ของการพัฒนา Edge AI ด้วย Foundry Local

### ข้อควรพิจารณาด้านประสิทธิภาพ

- SLM ได้รับการปรับให้เหมาะกับการติดตั้งใช้งานที่ขอบเครือข่าย (RAM 2-16GB)
- การอนุมานในเครื่องให้เวลาตอบสนอง 50-500ms
- เทคนิคการควอนไทซ์ช่วยลดขนาดได้ 75% โดยคงประสิทธิภาพไว้ 85%
- รองรับการสนทนาแบบเรียลไทม์ด้วยโมเดลในเครื่อง

### ความปลอดภัยและความเป็นส่วนตัว

- การประมวลผลทั้งหมดเกิดขึ้นในเครื่อง - ไม่มีการส่งข้อมูลไปยังคลาวด์
- เหมาะสำหรับแอปพลิเคชันที่ต้องคำนึงถึงความเป็นส่วนตัว (การดูแลสุขภาพ การเงิน)
- เป็นไปตามข้อกำหนดด้านอธิปไตยของข้อมูล
- Foundry Local ทำงานทั้งหมดบนฮาร์ดแวร์ในเครื่อง

## ขอความช่วยเหลือ

### เอกสารประกอบ

- **README หลัก**: [README.md](README.md) - ภาพรวมที่เก็บและเส้นทางการเรียนรู้
- **คู่มือการศึกษา**: [STUDY_GUIDE.md](STUDY_GUIDE.md) - แหล่งข้อมูลการเรียนรู้และกำหนดเวลา
- **การสนับสนุน**: [SUPPORT.md](SUPPORT.md) - วิธีขอความช่วยเหลือ
- **ความปลอดภัย**: [SECURITY.md](SECURITY.md) - การรายงานปัญหาด้านความปลอดภัย

### การสนับสนุนจากชุมชน

- **ปัญหาใน GitHub**: [รายงานข้อบกพร่องหรือขอฟีเจอร์](https://github.com/microsoft/edgeai-for-beginners/issues)
- **การสนทนาใน GitHub**: [ถามคำถามและแบ่งปันแนวคิด](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **ปัญหา Foundry Local**: [ปัญหาทางเทคนิคเกี่ยวกับ Foundry Local](https://github.com/microsoft/Foundry-Local/issues)

### ติดต่อ

- **ผู้ดูแล**: ดู [CODEOWNERS](https://github.com/microsoft/edgeai-for-beginners/blob/main/.github/CODEOWNERS)
- **ปัญหาด้านความปลอดภัย**: ปฏิบัติตามแนวทางการเปิดเผยข้อมูลอย่างรับผิดชอบใน [SECURITY.md](SECURITY.md)
- **ฝ่ายสนับสนุนของ Microsoft**: หากต้องการการสนับสนุนสำหรับองค์กร โปรดติดต่อฝ่ายบริการลูกค้าของ Microsoft

### แหล่งข้อมูลเพิ่มเติม

- **Microsoft Learn**: [เส้นทางการเรียนรู้ด้าน AI และแมชชีนเลิร์นนิง](https://learn.microsoft.com/training/browse/?products=ai-services)
- **เอกสาร Foundry Local**: [เอกสารอย่างเป็นทางการ](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
- **ตัวอย่างจากชุมชน**: ดูที่ [การสนทนาใน GitHub](https://github.com/microsoft/edgeai-for-beginners/discussions) สำหรับผลงานจากชุมชน

---

**ที่เก็บนี้จัดทำขึ้นเพื่อการศึกษา โดยมุ่งเน้นการสอนการพัฒนา Edge AI รูปแบบการมีส่วนร่วมหลักคือการปรับปรุงเนื้อหาด้านการศึกษาและเพิ่ม/การปรับปรุงแอปพลิเคชันตัวอย่างที่สาธิตแนวคิด Edge AI.**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->