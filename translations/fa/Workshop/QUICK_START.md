# راهنمای شروع سریع کارگاه

## پیش‌نیازها

### ۱. نصب Foundry Local

راهنمای رسمی نصب را دنبال کنید:
https://github.com/microsoft/Foundry-Local

```bash
# Start Foundry Local service
foundry server start

# Load a small CPU-capable model
foundry run qwen3-0.6b

# Verify service is running
foundry server status
```

### ۲. نصب وابستگی‌های Python

از پوشهٔ Workshop:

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

## اجرای نمونه‌های کارگاه

### جلسهٔ ۰۱: گفت‌وگوی پایه

```bash
cd Workshop/samples
python -m session01.chat_bootstrap "What are the benefits of local AI?"
```

**متغیرهای محیطی:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
```

### جلسهٔ ۰۲: خط لولهٔ RAG

```bash
cd Workshop/samples
python -m session02.rag_pipeline
```

**متغیرهای محیطی:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set RAG_QUESTION="Why use RAG with local inference?"
set EMBED_MODEL=sentence-transformers/all-MiniLM-L6-v2
```

### جلسهٔ ۰۲: ارزیابی RAG (Ragas)

```bash
cd Workshop/samples
python -m session02.rag_eval_ragas
```

**توجه**: برای این کار، وابستگی‌های اضافی باید از طریق نصب شوند `requirements.txt`

### جلسهٔ ۰۳: محک‌زنی

```bash
cd Workshop/samples
python -m session03.benchmark_oss_models
```

**متغیرهای محیطی:**
```bash
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=5
set BENCH_PROMPT="Explain RAG briefly"
set BENCH_STREAM=1
```

**خروجی**: JSON شامل معیارهای تأخیر، توان عملیاتی و زمان دریافت نخستین توکن

### جلسهٔ ۰۴: مقایسهٔ مدل‌ها

```bash
cd Workshop/samples
python -m session04.model_compare
```

**متغیرهای محیطی:**
```bash
set SLM_ALIAS=qwen3-0.6b
set LLM_ALIAS=qwen2.5-7b
set COMPARE_PROMPT="List 5 benefits of local AI inference"
```

### جلسهٔ ۰۵: ارکستراسیون چندعاملی

```bash
cd Workshop/samples
python -m session05.agents_orchestrator
```

**متغیرهای محیطی:**
```bash
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=qwen3-0.6b
set AGENT_QUESTION="Explain why edge AI matters for compliance"
```

### جلسهٔ ۰۶: مسیریاب مدل

```bash
cd Workshop/samples
python -m session06.models_router
```

**منطق مسیریابی را با چندین قصد آزمایش می‌کند** با چندین قصد (کد، خلاصه‌سازی، دسته‌بندی)

### جلسهٔ ۰۶: خط لوله

```bash
python -m session06.models_pipeline
```

**خط لولهٔ پیچیدهٔ چندمرحله‌ای** با برنامه‌ریزی، اجرا و پالایش

## اسکریپت‌ها

### خروجی گرفتن از گزارش محک‌زنی

```bash
cd Workshop/scripts
python export_benchmark_markdown.py \
    --models "qwen3-0.6b,qwen2.5-0.5b" \
    --prompt "Explain RAG briefly" \
    --rounds 3 \
    --output benchmark_report.md
```

**خروجی**: جدول Markdown و معیارهای JSON

### الگوهای CLI برای بررسی Markdown

```bash
python lint_markdown_cli.py --verbose
```

**هدف**: شناسایی الگوهای منسوخ CLI در مستندات

## آزمایش

### آزمون‌های اولیه

```bash
cd Workshop
python -m tests.smoke
```

**آزمایش‌ها**: کارکرد پایهٔ نمونه‌های کلیدی

## عیب‌یابی

### سرویس اجرا نمی‌شود

```bash
# Check status
foundry server status

# Start if not running
foundry server start

# Load a model
foundry run phi-4-mini
```

### خطاهای واردکردن ماژول

```bash
# Ensure virtual environment is activated
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# Reinstall dependencies
pip install -r requirements.txt
```

### خطاهای اتصال

```bash
# Check endpoint
foundry server status

# Set explicit endpoint if needed
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>
```

### مدل پیدا نشد

```bash
# List available models
foundry model list

# Download and run a model
foundry run phi-4-mini
```

## مرجع متغیرهای محیطی

### پیکربندی اصلی
| متغیر | پیش‌فرض | توضیحات |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | متغیر است | نام مستعار مدل برای استفاده |
| `FOUNDRY_LOCAL_ENDPOINT` | (خالی) | اتصال به یک سرویس سازگار با OpenAI موجود |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | نشانی اتصال اختیاری سرویس SDK محلی |
| `SHOW_USAGE` | `0` | نمایش آمار استفاده از توکن |
| `RETRY_ON_FAIL` | `1` | فعال‌سازی منطق تلاش مجدد |
| `RETRY_BACKOFF` | `1.0` | تأخیر اولیهٔ تلاش مجدد (ثانیه) |

### ویژهٔ هر جلسه
| متغیر | پیش‌فرض | توضیحات |
|----------|---------|-------------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | مدل تعبیه‌سازی |
| `RAG_QUESTION` | نمونه را ببینید | پرسش آزمون RAG |
| `BENCH_MODELS` | متغیر است | مدل‌های جداشده با ویرگول |
| `BENCH_ROUNDS` | `3` | تعداد تکرارهای محک‌زنی |
| `BENCH_PROMPT` | نمونه را ببینید | پرامپت محک‌زنی |
| `BENCH_STREAM` | `0` | اندازه‌گیری تأخیر تا نخستین توکن |
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | مدل عامل اصلی |
| `AGENT_MODEL_EDITOR` | اصلی | مدل عامل ویرایشگر |
| `SLM_ALIAS` | `qwen3-0.6b` | مدل زبانی کوچک |
| `LLM_ALIAS` | `qwen2.5-7b` | مدل زبانی بزرگ |
| `COMPARE_PROMPT` | نمونه را ببینید | پرامپت مقایسه |

## مدل‌های پیشنهادی

### توسعه و آزمایش
- **qwen3-0.6b** - گزینهٔ شروع کوچک با قابلیت اجرا روی CPU
- **phi-4-mini** - تعادل میان کیفیت و سرعت
- **qwen2.5-0.5b** - بسیار سریع برای دسته‌بندی
- **qwen3-1.7b** - گزینهٔ بزرگ‌تر از Qwen 3

### سناریوهای تولید
- **phi-4-mini** - کاربرد عمومی
- **qwen2.5-coder-0.5b** - تولید کد
- **qwen2.5-7b** - پاسخ‌های باکیفیت

## مستندات SDK

- **Foundry Local**: https://github.com/microsoft/Foundry-Local
- **SDK پایتون**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python

## دریافت راهنمایی

1. بررسی وضعیت سرویس: `foundry server status`
2. مشاهدهٔ گزارش‌ها: گزارش‌های سرویس Foundry Local را بررسی کنید
3. بررسی مستندات SDK: https://github.com/microsoft/Foundry-Local
4. بررسی کد نمونه: همهٔ نمونه‌ها دارای رشته‌های مستندات مشروح هستند

## مراحل بعدی

1. همهٔ جلسه‌های کارگاه را به‌ترتیب کامل کنید
2. مدل‌های مختلف را آزمایش کنید
3. نمونه‌ها را برای کاربردهای خود تغییر دهید

---

**آخرین به‌روزرسانی**: 2025-01-08  
**نسخهٔ کارگاه**: آخرین  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->