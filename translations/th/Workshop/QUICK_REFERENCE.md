# ตัวอย่างเวิร์กช็อป - บัตรอ้างอิงฉบับย่อ

**อัปเดตล่าสุด**: 8 ตุลาคม 2025

---

## 🚀 เริ่มต้นอย่างรวดเร็ว

```bash
# 1. Ensure Foundry Local is running
foundry server status
foundry run qwen3-0.6b

# 2. Install dependencies
pip install -r Workshop/requirements.txt

# 3. Run a sample
cd Workshop/samples
python -m session01.chat_bootstrap "What is edge AI?"
```

---

## 📂 ภาพรวมตัวอย่าง

| เซสชัน | ตัวอย่าง | วัตถุประสงค์ | เวลา |
|---------|--------|---------|------|
| 01 | `chat_bootstrap.py` | แชตพื้นฐาน + การสตรีม | ~30 วินาที |
| 02 | `rag_pipeline.py` | RAG พร้อม embeddings | ~45 วินาที |
| 02 | `rag_eval_ragas.py` | การประเมิน RAG | ~60 วินาที |
| 03 | `benchmark_oss_models.py` | การเปรียบเทียบประสิทธิภาพโมเดล | ~2 นาที |
| 04 | `model_compare.py` | SLM เทียบกับ LLM | ~45 วินาที |
| 05 | `agents_orchestrator.py` | ระบบหลายเอเจนต์ | ~60 วินาที |
| 06 | `models_router.py` | การกำหนดเส้นทางตามเจตนา | ~45 วินาที |
| 06 | `models_pipeline.py` | ไปป์ไลน์หลายขั้นตอน | ~60 วินาที |

---

## 🛠️ ตัวแปรสภาพแวดล้อม

### จำเป็น
```bash
# Choose model
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b

# Connect to an existing service (optional)
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1

# Or bind the local SDK service to a custom port
set FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Show token usage
set SHOW_USAGE=1
```

### เฉพาะเซสชัน
```bash
# Session 02: RAG
set RAG_QUESTION="What is local inference?"
set EMBED_MODEL=sentence-transformers/all-MiniLM-L6-v2

# Session 03: Benchmarking
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=3
set BENCH_STREAM=1

# Session 04: Comparison
set SLM_ALIAS=qwen3-0.6b
set LLM_ALIAS=qwen2.5-7b

# Session 05: Agents
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_QUESTION="Why use edge AI?"

# Session 06: Pipeline
set PIPELINE_TASK="Your task here"
```

---

## ✅ การตรวจสอบและทดสอบ

```bash
# Validate syntax and imports
python scripts/validate_samples.py

# Validate specific session
python scripts/validate_samples.py --session 01

# Run smoke tests
python scripts/test_samples.py --quick

# Verbose testing
python scripts/test_samples.py --verbose
```

---

## 🐛 การแก้ไขปัญหา

### ข้อผิดพลาดในการเชื่อมต่อ
```bash
# Check Foundry Local
foundry server status

# Start if needed
foundry server start
foundry run qwen3-0.6b
```

### ข้อผิดพลาดในการนำเข้า
```bash
# Install missing dependencies
pip install sentence-transformers ragas==0.4.4 datasets

# Or install all
pip install -r Workshop/requirements.txt
```

### ไม่พบโมเดล
```bash
# List available models
foundry model list

# Download model
foundry model download qwen3-0.6b
```

### ประสิทธิภาพช้า
```bash
# Use smaller model
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b

# Reduce benchmark rounds
set BENCH_ROUNDS=1
```

---

## 📖 รูปแบบที่ใช้บ่อย

### แชตพื้นฐาน
```python
from workshop_utils import chat_once

text, usage = chat_once(
    'phi-4-mini',
    messages=[{"role": "user", "content": "Hello"}],
    max_tokens=100,
    temperature=0.7
)
```

### รับไคลเอนต์
```python
from workshop_utils import get_client

manager, client, model_id = get_client(
    alias='phi-4-mini',
    endpoint=None  # Auto-detect
)
```

### การจัดการข้อผิดพลาด
```python
try:
    manager, client, model_id = get_client(alias)
except Exception as e:
    print(f"[ERROR] Failed: {e}")
    print("[INFO] Check: foundry server status")
    sys.exit(1)
```

### การสตรีม
```python
stream = client.chat.completions.create(
    model=model_id,
    messages=messages,
    stream=True
)

for chunk in stream:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
```

---

## 📊 การเลือกโมเดล

| โมเดล | ขนาด | เหมาะสำหรับ | ความเร็ว |
|-------|------|----------|-------|
| `qwen2.5-0.5b` | 0.5B | การจัดประเภทอย่างรวดเร็ว | ⚡⚡⚡ |
| `qwen2.5-coder-0.5b` | 0.5B | สร้างโค้ดอย่างรวดเร็ว | ⚡⚡⚡ |
| `qwen3-1.7b` | 1.7B | การเขียนเชิงสร้างสรรค์ | ⚡⚡ |
| `phi-3.5-mini` | 3.5B | โค้ด การรีแฟกเตอร์ | ⚡⚡ |
| `qwen3-0.6b` | 0.6B | งานทั่วไป การสรุป | ⚡⚡⚡ |
| `phi-4-mini` | 4B | งานทั่วไป การสรุป | ⚡⚡ |
| `qwen2.5-7b` | 7B | การให้เหตุผลที่ซับซ้อน | ⚡ |

---

## 🔗 แหล่งข้อมูล

- **เอกสาร SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **ข้อมูลอ้างอิงฉบับย่อ**: `Workshop/FOUNDRY_SDK_QUICKREF.md`

---

## 💡 เคล็ดลับ

1. **แคชไคลเอนต์**: `workshop_utils` แคชให้คุณ
2. **ใช้โมเดลขนาดเล็กลง**: เริ่มด้วย `qwen3-0.6b` สำหรับการทดสอบ
3. **เปิดใช้สถิติการใช้งาน**: ตั้งค่า `SHOW_USAGE=1` เพื่อติดตามโทเค็น
4. **การประมวลผลแบบกลุ่ม**: ประมวลผลพรอมป์ต์หลายรายการตามลำดับ
5. **ลด max_tokens**: ช่วยลดเวลาแฝงเพื่อให้ตอบกลับได้รวดเร็ว

---

## 🎯 เวิร์กโฟลว์ตัวอย่าง

### ทดสอบทุกอย่าง
```bash
python scripts/validate_samples.py
python scripts/test_samples.py --quick
```

### เปรียบเทียบประสิทธิภาพโมเดล
```bash
cd samples
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=3
python -m session03.benchmark_oss_models
```

### ไปป์ไลน์ RAG
```bash
cd samples
set RAG_QUESTION="What is RAG?"
python -m session02.rag_pipeline
```

### ระบบหลายเอเจนต์
```bash
cd samples
set AGENT_QUESTION="Why edge AI for healthcare?"
python -m session05.agents_orchestrator
```

---

**ขอความช่วยเหลือฉบับย่อ**: เรียกใช้ตัวอย่างใดก็ได้ด้วย `--help` จาก `samples` ไดเรกทอรี หรือดู docstring:
```bash
python -c "import session01.chat_bootstrap; help(session01.chat_bootstrap)"
```

---

**อัปเดตตัวอย่างทั้งหมดในเดือนตุลาคม 2025 ตามแนวทางปฏิบัติที่ดีที่สุดของ Foundry Local SDK** ✨

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->