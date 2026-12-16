# راهنمای پیکربندی محیط

## نمای کلی

نمونه‌های Workshop برای پیکربندی از متغیرهای محیطی استفاده می‌کنند که در فایل `.env` در ریشهٔ مخزن متمرکز شده است. این کار امکان سفارشی‌سازی آسان را بدون تغییر کد فراهم می‌کند.

## شروع سریع

### ۱. پیش‌نیازها را بررسی کنید

```bash
# Check Foundry Local is installed
foundry --version

# Check service is running
foundry server status

# Load a model
foundry run qwen3-0.6b
```

### ۲. محیط را پیکربندی کنید

فایل `.env` از پیش با مقادیر پیش‌فرض مناسب پیکربندی شده است. بیشتر کاربران نیازی به تغییر چیزی ندارند.

**اختیاری**: تنظیمات را بررسی و سفارشی‌سازی کنید:
```bash
# Edit .env file
notepad .env  # Windows
nano .env     # macOS/Linux
```

### ۳. پیکربندی را اعمال کنید

**برای اسکریپت‌های Python:**
```bash
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
# Environment variables automatically loaded
```

**برای نوت‌بوک‌ها:**
```python
# Restart kernel after .env changes
# Variables are loaded when cells execute
```

## مرجع متغیرهای محیطی

### پیکربندی اصلی

| متغیر | پیش‌فرض | توضیحات |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | `qwen3-0.6b` | مدل پیش‌فرض برای نمونه‌ها |
| `FOUNDRY_LOCAL_ENDPOINT` | (خالی) | اتصال به یک سرویس سازگار با OpenAI موجود |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | نشانی اتصال وب‌سرویس SDK محلی (اختیاری) |
| `PYTHONPATH` | مسیرهای Workshop | مسیر جست‌وجوی ماژول‌های Python |

**چه زمانی تنظیم شود FOUNDRY_LOCAL_ENDPOINT:**
- نمونهٔ Foundry Local راه دور
- برای میزبان‌های غیر loopback از HTTPS استفاده کنید؛ HTTP فقط برای localhost یا یک IP از نوع loopback پذیرفته می‌شود.

**نمونه:**
```bash
# Local custom bind port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Remote instance
FOUNDRY_LOCAL_ENDPOINT=https://192.168.1.50:<port>/v1
```

### متغیرهای اختصاصی هر جلسه

#### جلسهٔ ۰۲: خط لولهٔ RAG
| متغیر | پیش‌فرض | کاربرد |
|----------|---------|---------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | مدل embedding |
| `RAG_QUESTION` | از پیش پیکربندی‌شده | پرسش آزمایشی |

#### جلسهٔ ۰۳: معیارسنجی
| متغیر | پیش‌فرض | کاربرد |
|----------|---------|---------|
| `BENCH_MODELS` | `qwen3-0.6b,qwen2.5-0.5b` | مدل‌هایی که باید معیارسنجی شوند |
| `BENCH_ROUNDS` | `3` | تعداد تکرار برای هر مدل |
| `BENCH_PROMPT` | از پیش پیکربندی‌شده | درخواست آزمایشی |
| `BENCH_STREAM` | `0` | اندازه‌گیری تأخیر تا نخستین توکن |

#### جلسهٔ ۰۴: مقایسهٔ مدل‌ها
| متغیر | پیش‌فرض | کاربرد |
|----------|---------|---------|
| `SLM_ALIAS` | `qwen3-0.6b` | مدل زبانی کوچک |
| `LLM_ALIAS` | `qwen2.5-7b` | مدل زبانی بزرگ |
| `COMPARE_PROMPT` | از پیش پیکربندی‌شده | درخواست مقایسه |
| `COMPARE_RETRIES` | `2` | تعداد تلاش مجدد |

#### جلسهٔ ۰۵: هماهنگ‌سازی چندعاملی
| متغیر | پیش‌فرض | کاربرد |
|----------|---------|---------|
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | مدل عامل پژوهشگر |
| `AGENT_MODEL_EDITOR` | `qwen3-0.6b` | مدل عامل ویراستار |
| `AGENT_QUESTION` | از پیش پیکربندی‌شده | پرسش آزمایشی |

### پیکربندی قابلیت اطمینان

| متغیر | پیش‌فرض | کاربرد |
|----------|---------|---------|
| `SHOW_USAGE` | `1` | چاپ میزان استفاده از توکن |
| `RETRY_ON_FAIL` | `1` | فعال‌سازی منطق تلاش مجدد |
| `RETRY_BACKOFF` | `1.0` | تأخیر تلاش مجدد (ثانیه) |

## پیکربندی‌های رایج

### راه‌اندازی توسعه (تکرار سریع)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen3-0.6b
BENCH_MODELS=qwen3-0.6b
SHOW_USAGE=1
```

### راه‌اندازی تولید (تمرکز بر کیفیت)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen2.5-7b
AGENT_MODEL_PRIMARY=phi-4-mini
AGENT_MODEL_EDITOR=qwen2.5-7b
SHOW_USAGE=0
```

### راه‌اندازی معیارسنجی
```bash
BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b,qwen2.5-7b
BENCH_ROUNDS=5
BENCH_STREAM=1
```

### تخصص‌گرایی چندعاملی
```bash
AGENT_MODEL_PRIMARY=qwen3-0.6b        # Small default model
AGENT_MODEL_EDITOR=qwen2.5-7b         # Quality for editing
```

### توسعهٔ راه دور
```bash
FOUNDRY_LOCAL_ENDPOINT=https://dev-server.local:<port>/v1
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
```

## مدل‌های پیشنهادی

### بر اساس مورد استفاده

**کاربرد عمومی:**
- `phi-4-mini` - کیفیت و سرعت متعادل

**پاسخ‌های سریع:**
- `qwen2.5-0.5b` - بسیار سریع، مناسب برای دسته‌بندی
- `phi-4-mini` - سریع با کیفیت خوب

**کیفیت بالا:**
- `qwen2.5-7b` - بهترین کیفیت، با مصرف منابع بیشتر
- `phi-4-mini` - کیفیت خوب، با مصرف منابع کمتر

**تولید کد:**
- `qwen2.5-coder-0.5b` - تخصصی برای کدنویسی
- `phi-4-mini` - کدنویسی با کاربرد عمومی

### بر اساس منابع در دسترس

**منابع محدود (< ۸ گیگابایت RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-0.5b
SLM_ALIAS=qwen2.5-0.5b
LLM_ALIAS=phi-4-mini
```

**منابع متوسط (۸ تا ۱۶ گیگابایت RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=phi-4-mini
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-7b
```

**منابع زیاد (۱۶ گیگابایت RAM یا بیشتر):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-7b
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-14b
```

## پیکربندی پیشرفته

### نقاط پایانی سفارشی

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

### دما و نمونه‌گیری (بازنویسی در کد)

```python
# In your scripts/notebooks
os.environ['TEMPERATURE'] = '0.7'
os.environ['TOP_P'] = '0.9'
```

### راه‌اندازی ترکیبی Azure OpenAI

```bash
# Use local for development
FOUNDRY_LOCAL_ALIAS=phi-4-mini

# Configure Azure for production fallback
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
AZURE_OPENAI_API_KEY=your-key-here
```

نمونه‌های ابری Azure از API نسخهٔ ۱ مدل‌های Foundry که به‌طور عمومی در دسترس است، استفاده می‌کنند؛
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`؛ نیازی به تنظیم `api-version` تاریخ‌دار نیست.
به [چرخهٔ عمر API نسخهٔ ۱](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

## عیب‌یابی

### متغیرهای محیطی بارگذاری نشده‌اند

**علائم:**
- اسکریپت‌ها از مدل‌های نادرست استفاده می‌کنند
- خطاهای اتصال
- متغیرها شناسایی نمی‌شوند

**راه‌حل‌ها:**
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

### مشکلات اتصال سرویس

**علائم:**
- خطاهای «اتصال رد شد»
- «سرویس در دسترس نیست»
- خطاهای مهلت زمانی

**راه‌حل‌ها:**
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

### مدل پیدا نشد

**علائم:**
- خطاهای «مدل پیدا نشد»
- «نام مستعار شناسایی نشد»

**راه‌حل‌ها:**
```bash
# 1. List available models
foundry model list

# 2. Load required model
foundry run phi-4-mini

# 3. Update .env with available model
FOUNDRY_LOCAL_ALIAS=<available-model>
```

### خطاهای import

**علائم:**
- خطاهای «ماژول پیدا نشد»

**راه‌حل‌ها:**

```bash
# 1. Activate virtual environment
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# 2. Install dependencies
pip install -r requirements.txt
```

## آزمایش پیکربندی

### بررسی بارگذاری محیط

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

### آزمایش اتصال Foundry Local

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

## بهترین شیوه‌های امنیتی

### ۱. هرگز اسرار را ثبت نکنید

```bash
# .gitignore should include:
.env
.env.local
*.key
```

### ۲. از فایل‌های .env جداگانه استفاده کنید

```bash
.env              # Default configuration
.env.local        # Local overrides (gitignored)
.env.production   # Production config (secure storage)
```

### ۳. کلیدهای API را تعویض کنید

```bash
# For Azure OpenAI or other cloud services
# Regularly rotate keys and update .env
```

### ۴. از پیکربندی مختص هر محیط استفاده کنید

```bash
# Connect to an existing development service
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1

# Or bind the local SDK web service to a custom port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Production (use secrets management)
FOUNDRY_LOCAL_ENDPOINT=${PROD_FOUNDRY_ENDPOINT}
```

## مستندات SDK

- **مخزن اصلی**: https://github.com/microsoft/Foundry-Local
- **SDK پایتون**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **مستندات API**: برای دریافت آخرین اطلاعات، مخزن SDK را بررسی کنید

## منابع بیشتر

- `QUICK_START.md` - راهنمای شروع به کار
- `Workshop/samples/*/README.md` - راهنماهای ویژهٔ هر نمونه

---

**آخرین به‌روزرسانی**: 2025-01-08  
**نسخه**: 2.0  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->