# ورکشاپ کے لیے فوری آغاز کی رہنما

## ضروریات

### 1. Foundry Local انسٹال کریں

سرکاری تنصیب گائیڈ پر عمل کریں:
https://github.com/microsoft/Foundry-Local

```bash
# Start Foundry Local service
foundry server start

# Load a small CPU-capable model
foundry run qwen3-0.6b

# Verify service is running
foundry server status
```

### 2. Python کے انحصارات انسٹال کریں

Workshop ڈائریکٹری سے:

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

## ورکشاپ کے نمونے چلانا

### سیشن 01: بنیادی چیٹ

```bash
cd Workshop/samples
python -m session01.chat_bootstrap "What are the benefits of local AI?"
```

**ماحولیاتی متغیرات:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
```

### سیشن 02: RAG پائپ لائن

```bash
cd Workshop/samples
python -m session02.rag_pipeline
```

**ماحولیاتی متغیرات:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set RAG_QUESTION="Why use RAG with local inference?"
set EMBED_MODEL=sentence-transformers/all-MiniLM-L6-v2
```

### سیشن 02: RAG کی جانچ (Ragas)

```bash
cd Workshop/samples
python -m session02.rag_eval_ragas
```

**نوٹ**: اضافی انحصارات درکار ہیں، جنہیں بذریعہ انسٹال کیا جاتا ہے `requirements.txt`

### سیشن 03: کارکردگی کا موازنہ

```bash
cd Workshop/samples
python -m session03.benchmark_oss_models
```

**ماحولیاتی متغیرات:**
```bash
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=5
set BENCH_PROMPT="Explain RAG briefly"
set BENCH_STREAM=1
```

**آؤٹ پٹ**: تاخیر، تھرو پٹ، اور پہلے ٹوکن کے میٹرکس پر مشتمل JSON

### سیشن 04: ماڈلز کا موازنہ

```bash
cd Workshop/samples
python -m session04.model_compare
```

**ماحولیاتی متغیرات:**
```bash
set SLM_ALIAS=qwen3-0.6b
set LLM_ALIAS=qwen2.5-7b
set COMPARE_PROMPT="List 5 benefits of local AI inference"
```

### سیشن 05: ملٹی ایجنٹ آرکیسٹریشن

```bash
cd Workshop/samples
python -m session05.agents_orchestrator
```

**ماحولیاتی متغیرات:**
```bash
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=qwen3-0.6b
set AGENT_QUESTION="Explain why edge AI matters for compliance"
```

### سیشن 06: ماڈل راؤٹر

```bash
cd Workshop/samples
python -m session06.models_router
```

**راؤٹنگ کی منطق کو جانچتا ہے** متعدد مقاصد کے ساتھ (کوڈ، خلاصہ، درجہ بندی)

### سیشن 06: پائپ لائن

```bash
python -m session06.models_pipeline
```

**پیچیدہ، متعدد مراحل والی پائپ لائن** منصوبہ بندی، عمل درآمد، اور بہتری کے ساتھ

## اسکرپٹس

### بینچ مارک رپورٹ برآمد کریں

```bash
cd Workshop/scripts
python export_benchmark_markdown.py \
    --models "qwen3-0.6b,qwen2.5-0.5b" \
    --prompt "Explain RAG briefly" \
    --rounds 3 \
    --output benchmark_report.md
```

**آؤٹ پٹ**: Markdown جدول + JSON میٹرکس

### Markdown CLI پیٹرنز کی جانچ

```bash
python lint_markdown_cli.py --verbose
```

**مقصد**: دستاویزات میں فرسودہ CLI پیٹرنز کا پتا لگائیں

## جانچ

### اسموک ٹیسٹس

```bash
cd Workshop
python -m tests.smoke
```

**جانچتا ہے**: اہم نمونوں کی بنیادی فعالیت

## مسائل کا حل

### سروس چل نہیں رہی

```bash
# Check status
foundry server status

# Start if not running
foundry server start

# Load a model
foundry run phi-4-mini
```

### ماڈیول درآمد کرنے میں خرابی

```bash
# Ensure virtual environment is activated
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# Reinstall dependencies
pip install -r requirements.txt
```

### کنکشن کی خرابیاں

```bash
# Check endpoint
foundry server status

# Set explicit endpoint if needed
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>
```

### ماڈل نہیں ملا

```bash
# List available models
foundry model list

# Download and run a model
foundry run phi-4-mini
```

## ماحولیاتی متغیرات کا حوالہ

### بنیادی تشکیل
| متغیر | طے شدہ قدر | تفصیل |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | مختلف | استعمال کرنے کے لیے ماڈل کا عرف |
| `FOUNDRY_LOCAL_ENDPOINT` | (خالی) | موجودہ OpenAI سے مطابقت رکھنے والی سروس سے جڑیں |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | اختیاری مقامی SDK سروس کا bind URL |
| `SHOW_USAGE` | `0` | ٹوکن کے استعمال کے اعدادوشمار دکھائیں |
| `RETRY_ON_FAIL` | `1` | دوبارہ کوشش کرنے کی منطق فعال کریں |
| `RETRY_BACKOFF` | `1.0` | ابتدائی دوبارہ کوشش کا وقفہ (سیکنڈ) |

### سیشن کے لحاظ سے
| متغیر | طے شدہ قدر | تفصیل |
|----------|---------|-------------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | ایمبیڈنگ ماڈل |
| `RAG_QUESTION` | نمونہ دیکھیں | RAG ٹیسٹ کا سوال |
| `BENCH_MODELS` | مختلف | کوما سے الگ کیے گئے ماڈلز |
| `BENCH_ROUNDS` | `3` | بینچ مارک کی تکراریں |
| `BENCH_PROMPT` | نمونہ دیکھیں | بینچ مارک پرامپٹ |
| `BENCH_STREAM` | `0` | پہلے ٹوکن کی تاخیر ناپیں |
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | بنیادی ایجنٹ ماڈل |
| `AGENT_MODEL_EDITOR` | بنیادی | ایڈیٹر ایجنٹ ماڈل |
| `SLM_ALIAS` | `qwen3-0.6b` | چھوٹا زبان کا ماڈل |
| `LLM_ALIAS` | `qwen2.5-7b` | بڑا زبان کا ماڈل |
| `COMPARE_PROMPT` | نمونہ دیکھیں | موازنے کا پرامپٹ |

## تجویز کردہ ماڈلز

### ترقی اور جانچ
- **qwen3-0.6b** - CPU پر چلنے کے قابل چھوٹا ابتدائی انتخاب
- **phi-4-mini** - معیار اور رفتار میں متوازن
- **qwen2.5-0.5b** - درجہ بندی کے لیے بہت تیز
- **qwen3-1.7b** - Qwen 3 کا بڑا متبادل

### پروڈکشن کے منظرنامے
- **phi-4-mini** - عمومی استعمال کے لیے
- **qwen2.5-coder-0.5b** - کوڈ تیار کرنے کے لیے
- **qwen2.5-7b** - اعلیٰ معیار کے جوابات

## SDK دستاویزات

- **Foundry Local**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python

## مدد حاصل کریں

1. سروس کی حالت دیکھیں: `foundry server status`
2. لاگز دیکھیں: Foundry Local سروس کے لاگز دیکھیں
3. SDK دستاویزات دیکھیں: https://github.com/microsoft/Foundry-Local
4. نمونے کا کوڈ دیکھیں: تمام نمونوں میں تفصیلی docstrings موجود ہیں

## اگلے مراحل

1. ورکشاپ کے تمام سیشن ترتیب سے مکمل کریں
2. مختلف ماڈلز کے ساتھ تجربہ کریں
3. اپنے استعمال کے معاملات کے مطابق نمونوں میں ترمیم کریں

---

**آخری بار تازہ کاری**: 2025-01-08  
**ورکشاپ کا ورژن**: تازہ ترین  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->