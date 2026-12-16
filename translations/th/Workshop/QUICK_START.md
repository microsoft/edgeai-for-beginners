# คู่มือเริ่มต้นใช้งานเวิร์กช็อปฉบับย่อ

## ข้อกำหนดเบื้องต้น

### 1. ติดตั้ง Foundry Local

ทำตามคู่มือการติดตั้งอย่างเป็นทางการ:
https://github.com/microsoft/Foundry-Local

```bash
# Start Foundry Local service
foundry server start

# Load a small CPU-capable model
foundry run qwen3-0.6b

# Verify service is running
foundry server status
```

### 2. ติดตั้ง Dependencies ของ Python

จากไดเรกทอรี Workshop:

```bash
# Create virtual environment (recommended)
python -m venv .venv

# Activate virtual environment
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# Install requirements
pip install -r requirements.txt
```

## เรียกใช้ตัวอย่างเวิร์กช็อป

### เซสชัน 01: แชตพื้นฐาน

```bash
cd Workshop/samples
python -m session01.chat_bootstrap "What are the benefits of local AI?"
```

**ตัวแปรสภาพแวดล้อม:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
```

### เซสชัน 02: ไปป์ไลน์ RAG

```bash
cd Workshop/samples
python -m session02.rag_pipeline
```

**ตัวแปรสภาพแวดล้อม:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set RAG_QUESTION="Why use RAG with local inference?"
set EMBED_MODEL=sentence-transformers/all-MiniLM-L6-v2
```

### เซสชัน 02: การประเมิน RAG (Ragas)

```bash
cd Workshop/samples
python -m session02.rag_eval_ragas
```

**หมายเหตุ**: ต้องติดตั้ง Dependencies เพิ่มเติมโดยใช้ `requirements.txt`

### เซสชัน 03: การเปรียบเทียบประสิทธิภาพ

```bash
cd Workshop/samples
python -m session03.benchmark_oss_models
```

**ตัวแปรสภาพแวดล้อม:**
```bash
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=5
set BENCH_PROMPT="Explain RAG briefly"
set BENCH_STREAM=1
```

**ผลลัพธ์**: JSON ที่มีเมตริกเวลาแฝง ปริมาณงาน และเวลาในการสร้างโทเค็นแรก

### เซสชัน 04: การเปรียบเทียบโมเดล

```bash
cd Workshop/samples
python -m session04.model_compare
```

**ตัวแปรสภาพแวดล้อม:**
```bash
set SLM_ALIAS=qwen3-0.6b
set LLM_ALIAS=qwen2.5-7b
set COMPARE_PROMPT="List 5 benefits of local AI inference"
```

### เซสชัน 05: การประสานงานแบบหลายเอเจนต์

```bash
cd Workshop/samples
python -m session05.agents_orchestrator
```

**ตัวแปรสภาพแวดล้อม:**
```bash
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=qwen3-0.6b
set AGENT_QUESTION="Explain why edge AI matters for compliance"
```

### เซสชัน 06: ตัวกำหนดเส้นทางโมเดล

```bash
cd Workshop/samples
python -m session06.models_router
```

**ทดสอบตรรกะการกำหนดเส้นทาง** ด้วยเจตนาหลายรูปแบบ (โค้ด สรุป จัดประเภท)

### เซสชัน 06: ไปป์ไลน์

```bash
python -m session06.models_pipeline
```

**ไปป์ไลน์หลายขั้นตอนที่ซับซ้อน** พร้อมการวางแผน การดำเนินการ และการปรับปรุง

## สคริปต์

### ส่งออกรายงานการเปรียบเทียบประสิทธิภาพ

```bash
cd Workshop/scripts
python export_benchmark_markdown.py \
    --models "qwen3-0.6b,qwen2.5-0.5b" \
    --prompt "Explain RAG briefly" \
    --rounds 3 \
    --output benchmark_report.md
```

**ผลลัพธ์**: ตาราง Markdown + เมตริก JSON

### รูปแบบ CLI สำหรับตรวจสอบ Markdown

```bash
python lint_markdown_cli.py --verbose
```

**วัตถุประสงค์**: ตรวจหารูปแบบ CLI ที่เลิกใช้แล้วในเอกสาร

## การทดสอบ

### การทดสอบเบื้องต้น

```bash
cd Workshop
python -m tests.smoke
```

**ทดสอบ**: ฟังก์ชันพื้นฐานของตัวอย่างสำคัญ

## การแก้ไขปัญหา

### บริการไม่ทำงาน

```bash
# Check status
foundry server status

# Start if not running
foundry server start

# Load a model
foundry run phi-4-mini
```

### ข้อผิดพลาดในการนำเข้าโมดูล

```bash
# Ensure virtual environment is activated
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# Reinstall dependencies
pip install -r requirements.txt
```

### ข้อผิดพลาดในการเชื่อมต่อ

```bash
# Check endpoint
foundry server status

# Set explicit endpoint if needed
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>
```

### ไม่พบโมเดล

```bash
# List available models
foundry model list

# Download and run a model
foundry run phi-4-mini
```

## ข้อมูลอ้างอิงตัวแปรสภาพแวดล้อม

### การกำหนดค่าหลัก
| ตัวแปร | ค่าเริ่มต้น | คำอธิบาย |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | แตกต่างกัน | ชื่อแทนของโมเดลที่จะใช้ |
| `FOUNDRY_LOCAL_ENDPOINT` | (ว่างเปล่า) | เชื่อมต่อกับบริการที่มีอยู่ซึ่งเข้ากันได้กับ OpenAI |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | URL สำหรับผูกบริการ SDK ในเครื่อง (ไม่บังคับ) |
| `SHOW_USAGE` | `0` | แสดงสถิติการใช้โทเค็น |
| `RETRY_ON_FAIL` | `1` | เปิดใช้ตรรกะการลองใหม่ |
| `RETRY_BACKOFF` | `1.0` | ระยะเวลาหน่วงเริ่มต้นก่อนลองใหม่ (วินาที) |

### เฉพาะเซสชัน
| ตัวแปร | ค่าเริ่มต้น | คำอธิบาย |
|----------|---------|-------------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | โมเดล Embedding |
| `RAG_QUESTION` | ดูตัวอย่าง | คำถามทดสอบ RAG |
| `BENCH_MODELS` | แตกต่างกัน | รายชื่อโมเดลคั่นด้วยจุลภาค |
| `BENCH_ROUNDS` | `3` | จำนวนรอบการเปรียบเทียบประสิทธิภาพ |
| `BENCH_PROMPT` | ดูตัวอย่าง | พรอมป์ต์สำหรับการเปรียบเทียบประสิทธิภาพ |
| `BENCH_STREAM` | `0` | วัดเวลาแฝงจนถึงโทเค็นแรก |
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | โมเดลเอเจนต์หลัก |
| `AGENT_MODEL_EDITOR` | หลัก | โมเดลเอเจนต์สำหรับแก้ไข |
| `SLM_ALIAS` | `qwen3-0.6b` | โมเดลภาษาขนาดเล็ก |
| `LLM_ALIAS` | `qwen2.5-7b` | โมเดลภาษาขนาดใหญ่ |
| `COMPARE_PROMPT` | ดูตัวอย่าง | พรอมป์ต์สำหรับการเปรียบเทียบ |

## โมเดลที่แนะนำ

### การพัฒนาและการทดสอบ
- **qwen3-0.6b** - จุดเริ่มต้นที่ใช้ CPU ได้และมีขนาดเล็ก
- **phi-4-mini** - สมดุลทั้งคุณภาพและความเร็ว
- **qwen2.5-0.5b** - จัดประเภทได้รวดเร็วมาก
- **qwen3-1.7b** - ตัวเลือก Qwen 3 ที่มีขนาดใหญ่ขึ้น

### สถานการณ์การใช้งานจริง
- **phi-4-mini** - ใช้งานได้ทั่วไป
- **qwen2.5-coder-0.5b** - การสร้างโค้ด
- **qwen2.5-7b** - คำตอบคุณภาพสูง

## เอกสารประกอบ SDK

- **Foundry Local**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python

## ขอความช่วยเหลือ

1. ตรวจสอบสถานะบริการ: `foundry server status`
2. ดูบันทึก: ตรวจสอบบันทึกของบริการ Foundry Local
3. ตรวจสอบเอกสาร SDK: https://github.com/microsoft/Foundry-Local
4. ตรวจสอบโค้ดตัวอย่าง: ตัวอย่างทั้งหมดมี docstring โดยละเอียด

## ขั้นตอนถัดไป

1. ทำเซสชันเวิร์กช็อปทั้งหมดตามลำดับให้ครบ
2. ทดลองใช้โมเดลต่างๆ
3. ปรับเปลี่ยนตัวอย่างให้เหมาะกับกรณีการใช้งานของคุณ

---

**อัปเดตล่าสุด**: 2025-01-08  
**เวอร์ชันเวิร์กช็อป**: ล่าสุด  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->