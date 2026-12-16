# ورکشاپ کے نمونے - فوری حوالہ کارڈ

**آخری تازہ کاری**: 8 اکتوبر، 2025

---

## 🚀 فوری آغاز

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

## 📂 نمونوں کا جائزہ

| سیشن | نمونہ | مقصد | وقت |
|---------|--------|---------|------|
| 01 | `chat_bootstrap.py` | بنیادی چیٹ + اسٹریمِنگ | ~30 سیکنڈ |
| 02 | `rag_pipeline.py` | ایمبیڈنگز کے ساتھ RAG | ~45 سیکنڈ |
| 02 | `rag_eval_ragas.py` | RAG کی جانچ | ~60 سیکنڈ |
| 03 | `benchmark_oss_models.py` | ماڈلز کی کارکردگی کا تقابل | ~2 منٹ |
| 04 | `model_compare.py` | SLM بمقابلہ LLM | ~45 سیکنڈ |
| 05 | `agents_orchestrator.py` | ملٹی ایجنٹ سسٹم | ~60 سیکنڈ |
| 06 | `models_router.py` | ارادے کی روٹنگ | ~45 سیکنڈ |
| 06 | `models_pipeline.py` | کثیر مرحلہ پائپ لائن | ~60 سیکنڈ |

---

## 🛠️ ماحول کے متغیرات

### ضروری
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

### سیشن کے لحاظ سے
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

## ✅ توثیق اور جانچ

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

## 🐛 مسائل کا حل

### کنکشن کی خرابی
```bash
# Check Foundry Local
foundry server status

# Start if needed
foundry server start
foundry run qwen3-0.6b
```

### امپورٹ کی خرابی
```bash
# Install missing dependencies
pip install sentence-transformers ragas==0.4.4 datasets

# Or install all
pip install -r Workshop/requirements.txt
```

### ماڈل نہیں ملا
```bash
# List available models
foundry model list

# Download model
foundry model download qwen3-0.6b
```

### سست کارکردگی
```bash
# Use smaller model
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b

# Reduce benchmark rounds
set BENCH_ROUNDS=1
```

---

## 📖 عام طریقے

### بنیادی چیٹ
```python
from workshop_utils import chat_once

text, usage = chat_once(
    'phi-4-mini',
    messages=[{"role": "user", "content": "Hello"}],
    max_tokens=100,
    temperature=0.7
)
```

### کلائنٹ حاصل کریں
```python
from workshop_utils import get_client

manager, client, model_id = get_client(
    alias='phi-4-mini',
    endpoint=None  # Auto-detect
)
```

### خرابیوں سے نمٹنا
```python
try:
    manager, client, model_id = get_client(alias)
except Exception as e:
    print(f"[ERROR] Failed: {e}")
    print("[INFO] Check: foundry server status")
    sys.exit(1)
```

### اسٹریمِنگ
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

## 📊 ماڈل کا انتخاب

| ماڈل | سائز | بہترین استعمال | رفتار |
|-------|------|----------|-------|
| `qwen2.5-0.5b` | 0.5B | تیز درجہ بندی | ⚡⚡⚡ |
| `qwen2.5-coder-0.5b` | 0.5B | فوری کوڈ سازی | ⚡⚡⚡ |
| `qwen3-1.7b` | 1.7B | تخلیقی تحریر | ⚡⚡ |
| `phi-3.5-mini` | 3.5B | کوڈ، ریفیکٹرنگ | ⚡⚡ |
| `qwen3-0.6b` | 0.6B | عمومی استعمال، خلاصہ | ⚡⚡⚡ |
| `phi-4-mini` | 4B | عمومی استعمال، خلاصہ | ⚡⚡ |
| `qwen2.5-7b` | 7B | پیچیدہ استدلال | ⚡ |

---

## 🔗 وسائل

- **SDK کی دستاویزات**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **فوری حوالہ**: `Workshop/FOUNDRY_SDK_QUICKREF.md`

---

## 💡 تجاویز

1. **کلائنٹس کو کیش کریں**: `workshop_utils` آپ کے لیے کیش کرتا ہے
2. **چھوٹے ماڈلز استعمال کریں**: اس سے آغاز کریں `qwen3-0.6b` جانچ کے لیے
3. **استعمال کے اعدادوشمار فعال کریں**: متعین کریں `SHOW_USAGE=1` ٹوکنز کا سراغ رکھنے کے لیے
4. **بیچ پروسیسنگ**: متعدد پرامپٹس کو یکے بعد دیگرے پروسیس کریں
5. **کم کریں max_tokens**: فوری جوابات کے لیے تاخیر کم کرتا ہے

---

## 🎯 نمونہ ورک فلو

### ہر چیز کی جانچ کریں
```bash
python scripts/validate_samples.py
python scripts/test_samples.py --quick
```

### ماڈلز کی کارکردگی کا تقابل کریں
```bash
cd samples
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=3
python -m session03.benchmark_oss_models
```

### RAG پائپ لائن
```bash
cd samples
set RAG_QUESTION="What is RAG?"
python -m session02.rag_pipeline
```

### ملٹی ایجنٹ سسٹم
```bash
cd samples
set AGENT_QUESTION="Why edge AI for healthcare?"
python -m session05.agents_orchestrator
```

---

**فوری مدد**: کوئی بھی نمونہ اس کے ساتھ چلائیں `--help` سے `samples` ڈائریکٹری یا docstring دیکھیں:
```bash
python -c "import session01.chat_bootstrap; help(session01.chat_bootstrap)"
```

---

**تمام نمونے اکتوبر 2025 میں Foundry Local SDK کے بہترین طریقوں کے مطابق تازہ کیے گئے** ✨

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->