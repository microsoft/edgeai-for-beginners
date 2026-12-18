# نمونه‌های کارگاه - کارت مرجع سریع

**آخرین به‌روزرسانی**: ۸ اکتبر ۲۰۲۵

---

## 🚀 شروع سریع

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

## 📂 نمای کلی نمونه‌ها

| جلسه | نمونه | هدف | زمان |
|---------|--------|---------|------|
| 01 | `chat_bootstrap.py` | گفت‌وگوی پایه + پخش جریانی | ~۳۰ ثانیه |
| 02 | `rag_pipeline.py` | RAG با تعبیه‌ها | ~۴۵ ثانیه |
| 02 | `rag_eval_ragas.py` | ارزیابی RAG | ~۶۰ ثانیه |
| 03 | `benchmark_oss_models.py` | معیارسنجی مدل | ~۲ دقیقه |
| 04 | `model_compare.py` | SLM در برابر LLM | ~۴۵ ثانیه |
| 05 | `agents_orchestrator.py` | سامانهٔ چندعاملی | ~۶۰ ثانیه |
| 06 | `models_router.py` | مسیریابی قصد | ~۴۵ ثانیه |
| 06 | `models_pipeline.py` | خط لولهٔ چندمرحله‌ای | ~۶۰ ثانیه |

---

## 🛠️ متغیرهای محیطی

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

### ویژهٔ هر جلسه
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

## ✅ اعتبارسنجی و آزمایش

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

## 🐛 عیب‌یابی

### خطای اتصال
```bash
# Check Foundry Local
foundry server status

# Start if needed
foundry server start
foundry run qwen3-0.6b
```

### خطای درون‌ریزی
```bash
# Install missing dependencies
pip install sentence-transformers ragas==0.4.4 datasets

# Or install all
pip install -r Workshop/requirements.txt
```

### مدل پیدا نشد
```bash
# List available models
foundry model list

# Download model
foundry model download qwen3-0.6b
```

### عملکرد کند
```bash
# Use smaller model
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b

# Reduce benchmark rounds
set BENCH_ROUNDS=1
```

---

## 📖 الگوهای رایج

### گفت‌وگوی پایه
```python
from workshop_utils import chat_once

text, usage = chat_once(
    'phi-4-mini',
    messages=[{"role": "user", "content": "Hello"}],
    max_tokens=100,
    temperature=0.7
)
```

### دریافت کلاینت
```python
from workshop_utils import get_client

manager, client, model_id = get_client(
    alias='phi-4-mini',
    endpoint=None  # Auto-detect
)
```

### مدیریت خطا
```python
try:
    manager, client, model_id = get_client(alias)
except Exception as e:
    print(f"[ERROR] Failed: {e}")
    print("[INFO] Check: foundry server status")
    sys.exit(1)
```

### پخش جریانی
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

## 📊 انتخاب مدل

| مدل | اندازه | مناسب برای | سرعت |
|-------|------|----------|-------|
| `qwen2.5-0.5b` | ۰٫۵B | دسته‌بندی سریع | ⚡⚡⚡ |
| `qwen2.5-coder-0.5b` | ۰٫۵B | تولید سریع کد | ⚡⚡⚡ |
| `qwen3-1.7b` | ۱٫۷B | نوشتن خلاقانه | ⚡⚡ |
| `phi-3.5-mini` | ۳٫۵B | کدنویسی، بازآرایی | ⚡⚡ |
| `qwen3-0.6b` | ۰٫۶B | کاربرد عمومی، خلاصه‌سازی | ⚡⚡⚡ |
| `phi-4-mini` | ۴B | کاربرد عمومی، خلاصه‌سازی | ⚡⚡ |
| `qwen2.5-7b` | ۷B | استدلال پیچیده | ⚡ |

---

## 🔗 منابع

- **مستندات SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **مرجع سریع**: `Workshop/FOUNDRY_SDK_QUICKREF.md`

---

## 💡 نکته‌ها

1. **کلاینت‌ها را در حافظهٔ پنهان نگه دارید**: `workshop_utils` را برایتان در حافظهٔ پنهان نگه می‌دارد
2. **از مدل‌های کوچک‌تر استفاده کنید**: با این مدل شروع کنید `qwen3-0.6b` برای آزمایش
3. **آمار مصرف را فعال کنید**: تنظیم کنید `SHOW_USAGE=1` تا توکن‌ها را ردیابی کنید
4. **پردازش دسته‌ای**: چندین درخواست را به‌ترتیب پردازش کنید
5. **مقدار را کاهش دهید max_tokens**: برای پاسخ‌های سریع، تأخیر را کاهش می‌دهد

---

## 🎯 جریان‌های کاری نمونه

### همه‌چیز را آزمایش کنید
```bash
python scripts/validate_samples.py
python scripts/test_samples.py --quick
```

### مدل‌ها را معیارسنجی کنید
```bash
cd samples
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=3
python -m session03.benchmark_oss_models
```

### خط لولهٔ RAG
```bash
cd samples
set RAG_QUESTION="What is RAG?"
python -m session02.rag_pipeline
```

### سامانهٔ چندعاملی
```bash
cd samples
set AGENT_QUESTION="Why edge AI for healthcare?"
python -m session05.agents_orchestrator
```

---

**راهنمای سریع**: هر نمونه‌ای را با این دستور اجرا کنید `--help` از پوشهٔ `samples` یا توضیحات مستندات را بررسی کنید:
```bash
python -c "import session01.chat_bootstrap; help(session01.chat_bootstrap)"
```

---

**همهٔ نمونه‌ها در اکتبر ۲۰۲۵ با بهترین شیوه‌های Foundry Local SDK به‌روزرسانی شدند ✨** ✨

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->