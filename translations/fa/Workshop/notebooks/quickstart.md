# دفترچه‌های کارگاه - راهنمای شروع سریع

## فهرست مطالب

- [پیش‌نیازها](#prerequisites)
- [راه‌اندازی اولیه](#initial-setup)
- [جلسه ۰۴: مقایسه مدل‌ها](#session-04-model-comparison)
- [جلسه ۰۵: هماهنگ‌کننده چندعاملی](#session-05-multi-agent-orchestrator)
- [جلسه ۰۶: مسیریابی مدل مبتنی بر نیت](#session-06-intent-based-model-routing)
- [متغیرهای محیطی](#environment-variables)
- [دستورهای رایج](#common-commands)

---

## پیش‌نیازها

### ۱. نصب Foundry Local

**ویندوز:**
```bash
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**تأیید نصب:**
```bash
foundry --version
```

### ۲. نصب وابستگی‌های پایتون

```bash
cd Workshop
pip install -r requirements.txt
```

یا هرکدام را جداگانه نصب کنید:
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0" numpy requests
```

---

## راه‌اندازی اولیه

### راه‌اندازی سرویس Foundry Local

**پیش از اجرای هر دفترچه، لازم است:**

```bash
# Start the service
foundry server start

# Verify it's running
foundry server status
```

خروجی مورد انتظار:
```
✅ Service started successfully
Endpoint: http://localhost:<port>
```

### دریافت و بارگیری مدل‌ها

دفترچه‌ها به‌طور پیش‌فرض از این مدل‌ها استفاده می‌کنند:

```bash
# Download models (first time only - may take several minutes)
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini
foundry model download qwen2.5-0.5b

# Load models into memory
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

### تأیید راه‌اندازی

```bash
# List loaded models
foundry model list

# Check service health
curl http://localhost:<port>/v1/models
```

---

## جلسه ۰۴: مقایسه مدل‌ها

### هدف
مقایسه عملکرد مدل‌های زبانی کوچک (SLM) و مدل‌های زبانی بزرگ (LLM).

### راه‌اندازی سریع

```bash
# Start service (if not already running)
foundry server start

# Load required models
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

### اجرای دفترچه

1. **باز کنید** `session04_model_compare.ipynb` در VS Code یا Jupyter
2. **راه‌اندازی مجدد هسته** (Kernel → Restart Kernel)
3. **اجرای همه سلول‌ها** به‌ترتیب

### پیکربندی اصلی

**مدل‌های پیش‌فرض:**
- **SLM:** `phi-4-mini` (~۴ گیگابایت RAM، سریع‌تر)
- **LLM:** `qwen2.5-1.5b` (~۳ گیگابایت RAM، بهینه‌شده برای حافظه)

**متغیرهای محیطی (اختیاری):**
```python
import os
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'
```

### خروجی مورد انتظار

```
================================================================================
COMPARISON SUMMARY
================================================================================
Alias                Latency(s)      Tokens     Route
--------------------------------------------------------------------------------
phi-4-mini           1.234           150        chat.completions
qwen2.5-1.5b           2.456           180        chat.completions
================================================================================

💡 SLM is 1.99x faster than LLM for this prompt
```

### سفارشی‌سازی

**استفاده از مدل‌های دیگر:**
```python
os.environ['SLM_ALIAS'] = 'phi-3.5-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
```

**اعلان سفارشی:**
```python
os.environ['COMPARE_PROMPT'] = 'Explain quantum computing in simple terms'
```

### فهرست بررسی اعتبارسنجی

- [ ] سلول ۱۲ مدل‌های درست را نشان می‌دهد (phi-4-mini، qwen2.5-1.5b)
- [ ] سلول ۱۲ نقطه پایانی درست را نشان می‌دهد (درگاه <port>)
- [ ] آزمون تشخیصی سلول ۱۶ موفق است (✅ سرویس در حال اجراست)
- [ ] بررسی پیش از اجرا در سلول ۲۰ موفق است (هر دو مدل آماده‌اند)
- [ ] مقایسه سلول ۲۲ همراه با مقادیر تأخیر تکمیل می‌شود
- [ ] اعتبارسنجی سلول ۲۴ عبارت 🎉 همه بررسی‌ها موفق بودند را نشان می‌دهد!

### برآورد زمان
- **اجرای اول:** ۵ تا ۱۰ دقیقه (با احتساب دریافت مدل‌ها)
- **اجراهای بعدی:** ۱ تا ۲ دقیقه

---

## جلسه ۰۵: هماهنگ‌کننده چندعاملی

### هدف
نمایش همکاری چندعاملی با استفاده از Foundry Local SDK؛ عامل‌ها با هم کار می‌کنند تا خروجی‌های پالایش‌شده تولید کنند.

### راه‌اندازی سریع

```bash
# Start service
foundry server start

# Load models
foundry run phi-4-mini  # Primary model
foundry run qwen2.5-7b  # Optional: higher quality editor
```

### اجرای دفترچه

1. **باز کنید** `session05_agents_orchestrator.ipynb`
2. **راه‌اندازی مجدد هسته**
3. **اجرای همه سلول‌ها** به‌ترتیب

### پیکربندی اصلی

**راه‌اندازی پیش‌فرض (یک مدل برای هر دو عامل):**
```python
PRIMARY_ALIAS = 'phi-4-mini'
EDITOR_ALIAS = 'phi-4-mini'  # Uses same model
```

**راه‌اندازی پیشرفته (مدل‌های متفاوت):**
```python
import os
os.environ['AGENT_MODEL_PRIMARY'] = 'phi-4-mini'     # Fast for research
os.environ['AGENT_MODEL_EDITOR'] = 'qwen2.5-7b'      # High quality for editing
```

### معماری

```
User Question
    ↓
Researcher Agent (phi-4-mini)
  → Gathers bullet points
    ↓
Editor Agent (phi-4-mini or qwen2.5-7b)
  → Refines into executive summary
    ↓
Final Output
```

### خروجی مورد انتظار

```
================================================================================
[Pipeline] Question: Explain why edge AI matters for compliance.
================================================================================

[Stage 1: Research]
Output: • Edge AI processes data locally, reducing transmission...

[Stage 2: Editorial Refinement]
Output: Executive Summary: Edge AI enhances compliance by keeping data...

[FINAL OUTPUT]
Executive Summary: Edge AI enhances compliance by keeping sensitive data
on-premises and reduces latency through local processing.

[METADATA]
Models used: {'researcher': 'phi-4-mini', 'editor': 'phi-4-mini'}
```

### گسترش‌ها

**افزودن عامل‌های بیشتر:**
```python
critic = Agent(
    name='Critic',
    system='Review content for accuracy',
    client=client,
    model_id=model_id
)
```

**آزمایش دسته‌ای:**
```python
test_questions = [
    "What are benefits of local AI?",
    "How does RAG improve accuracy?",
]

for q in test_questions:
    result = pipeline(q, verbose=False)
    print(result['final'])
```

### برآورد زمان
- **اجرای اول:** ۳ تا ۵ دقیقه
- **اجراهای بعدی:** ۱ تا ۲ دقیقه برای هر پرسش

---

## جلسه ۰۶: مسیریابی مدل مبتنی بر نیت

### هدف
مسیریابی هوشمند اعلان‌ها به مدل‌های تخصصی بر اساس نیت تشخیص‌داده‌شده.

### راه‌اندازی سریع

```bash
# Start service
foundry server start

# Load all routing models (CPU variants recommended)
foundry run qwen3-0.6b
foundry run phi-4-mini
foundry run phi-3.5-mini
```

**توجه:** در جلسه ۰۶ به‌طور پیش‌فرض از مدل‌های CPU برای بیشترین سازگاری استفاده می‌شود.

### اجرای دفترچه

1. **باز کنید** `session06_models_router.ipynb`
2. **راه‌اندازی مجدد هسته**
3. **اجرای همه سلول‌ها** به‌ترتیب

### پیکربندی اصلی

**فهرست پیش‌فرض (مدل‌های CPU):**
```python
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

**جایگزین (مدل‌های GPU):**
```python
# Uncomment GPU catalog in Cell #6 if you have sufficient VRAM (8GB+)
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

### تشخیص نیت

مسیریاب از الگوهای regex برای تشخیص نیت استفاده می‌کند:

| نیت | نمونه‌های الگو | مسیریابی به |
|--------|-----------------|-----------|
| `code` | «بازآرایی»، «پیاده‌سازی تابع» | phi-3.5-mini |
| `classification` | «دسته‌بندی»، «این را طبقه‌بندی کن» | qwen2.5-0.5b |
| `summarize` | «خلاصه‌سازی»، «tl;dr» | qwen3-0.6b |
| `general` | هر مورد دیگر | qwen3-0.6b |

### خروجی مورد انتظار

```
✓ Using CPU-optimized models (default configuration)
  Models: qwen3-0.6b, qwen2.5-0.5b, phi-3.5-mini

Routing prompts to specialized models...
============================================================

Prompt: Refactor this Python function for readability
  Intent: code           | Model: phi-3.5-mini
  Output: Here's a refactored version...
  Tokens: 156

Prompt: Categorize this email as urgent or normal
  Intent: classification | Model: qwen2.5-0.5b
  Output: Category: Normal
  Tokens: 45

✓ Success! All prompts routed correctly.
```

### سفارشی‌سازی

**افزودن نیت سفارشی:**
```python
import re

# Add to RULES
RULES.append((re.compile('translate|翻译', re.I), 'translation'))

# Add capability to catalog
CATALOG['qwen3-0.6b']['capabilities'].append('translation')
```

**فعال‌کردن رهگیری توکن:**
```python
import os
os.environ['SHOW_USAGE'] = '1'
```

### تغییر به مدل‌های GPU

اگر ۸ گیگابایت یا بیشتر VRAM دارید:

1. در **سلول #6**, فهرست CPU را به‌صورت توضیح درآورید
2. توضیح فهرست GPU را بردارید
3. مدل‌های GPU را بارگیری کنید:
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-0.5b
   foundry run phi-3.5-mini
   ```
۴. هسته را راه‌اندازی مجدد کنید و دفترچه را دوباره اجرا کنید

### برآورد زمان
- **اجرای اول:** ۵ تا ۱۰ دقیقه (بارگیری مدل)
- **اجراهای بعدی:** ۳۰ تا ۶۰ ثانیه برای هر آزمون

---

## متغیرهای محیطی

### پیکربندی سراسری

پیش از راه‌اندازی Jupyter تنظیم کنید/VS Code:

**ویندوز (Command Prompt):**
```cmd
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
set SHOW_USAGE=1
set RETRY_ON_FAIL=1
```

**ویندوز (PowerShell):**
```powershell
$env:FOUNDRY_LOCAL_ENDPOINT="http://localhost:<port>/v1"
$env:SHOW_USAGE="1"
$env:RETRY_ON_FAIL="1"
```

**macOS/Linux:**
```bash
export FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
export SHOW_USAGE=1
export RETRY_ON_FAIL=1
```

### پیکربندی درون دفترچه

در آغاز هر دفترچه تنظیم کنید:

```python
import os

# Foundry Local configuration
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'

# Model selection
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'

# Agent models
os.environ['AGENT_MODEL_PRIMARY'] = 'phi-4-mini'
os.environ['AGENT_MODEL_EDITOR'] = 'qwen2.5-7b'

# Debugging
os.environ['SHOW_USAGE'] = '1'       # Show token usage
os.environ['RETRY_ON_FAIL'] = '1'    # Enable retries
os.environ['RETRY_BACKOFF'] = '2.0'  # Retry delay
```

---

## دستورهای رایج

### مدیریت سرویس

```bash
# Start service
foundry server start

# Check status
foundry server status

# Stop service
foundry server stop

# View logs
foundry server logs
```

### مدیریت مدل‌ها

```bash
# List all available models in catalog
foundry model list

# List loaded models
foundry model list

# Download a model
foundry model download phi-4-mini

# Load a model
foundry run phi-4-mini

# Unload a model
foundry model unload phi-4-mini

# Remove a model
foundry cache remove phi-4-mini

# Get model info
foundry model info phi-4-mini
```

### آزمایش نقاط پایانی

```bash
# Check service health
curl http://localhost:<port>/health

# List available models via API
curl http://localhost:<port>/v1/models

# Test model completion
# Use the exact variant ID returned by /v1/models, not the catalog alias.
curl http://localhost:<port>/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "qwen3-0.6b-generic-cpu:4",
    "messages": [{"role":"user","content":"Hello"}],
    "max_tokens": 50
  }'
```

### دستورهای تشخیصی

```bash
# Check everything
foundry --version
foundry server status
foundry model list
foundry device info

# GPU status (NVIDIA)
nvidia-smi

# NPU status (Qualcomm)
foundry device info
```

---

## بهترین روش‌ها

### پیش از شروع هر دفترچه

1. **بررسی کنید که سرویس در حال اجرا باشد:**
   ```bash
   foundry server status
   ```

2. **مطمئن شوید مدل‌ها بارگیری شده‌اند:**
   ```bash
   foundry model list
   ```

3. **هسته دفترچه را راه‌اندازی مجدد کنید** اگر اجرای دوباره انجام می‌دهید

4. **همه خروجی‌ها را پاک کنید** برای اجرای پاک و مرتب

### مدیریت منابع

1. **به‌طور پیش‌فرض از مدل‌های CPU استفاده کنید** برای سازگاری
2. **به مدل‌های GPU تغییر دهید** فقط درصورتی‌که ۸ گیگابایت یا بیشتر VRAM دارید
3. **برنامه‌های دیگر GPU را ببندید** پیش از اجرا
4. **سرویس را در حال اجرا نگه دارید** بین نشست‌های دفترچه
5. **میزان استفاده از منابع را زیر نظر بگیرید** با Task Manager / nvidia-smi

### عیب‌یابی

1. **همیشه ابتدا سرویس را بررسی کنید** پیش از اشکال‌زدایی کد
2. **هسته را راه‌اندازی مجدد کنید** اگر پیکربندی قدیمی می‌بینید
3. **سلول‌های تشخیصی را دوباره اجرا کنید** پس از هر تغییری
4. **نام مدل‌ها را بررسی کنید** تا با مدل‌های بارگیری‌شده مطابقت داشته باشند
5. **درگاه نقطه پایانی را بررسی کنید** تا با وضعیت سرویس مطابقت داشته باشد

---

## مرجع سریع: نام‌های مستعار مدل

### مدل‌های رایج

| نام مستعار | اندازه | کاربرد اصلی | RAM/VRAM | گونه‌ها |
|-------|------|----------|----------|----------|
| `phi-4-mini` | ~۴B | گفت‌وگوی عمومی، خلاصه‌سازی | ۴ تا ۶ گیگابایت | `-cpu`, `-cuda-gpu`, `-npu` |
| `phi-3.5-mini` | ~۳.۵B | تولید کد، بازآرایی | ۳ تا ۵ گیگابایت | `-cpu`, `-cuda-gpu`, `-npu` |
| `qwen2.5-1.5b` | ~۳B | کارهای عمومی، بهینه | ۳ تا ۴ گیگابایت | `-cpu`, `-cuda-gpu` |
| `qwen2.5-1.5b` | ~۱.۵B | سریع، کم‌مصرف | ۲ تا ۳ گیگابایت | `-cpu`, `-cuda-gpu` |
| `qwen2.5-0.5b` | ~۰.۵B | طبقه‌بندی، حداقل مصرف منابع | ۱ تا ۲ گیگابایت | `-cpu`, `-cuda-gpu` |

### نام‌گذاری گونه‌ها

- **نام پایه** (برای مثال، `phi-4-mini`): بهترین گونه را برای سخت‌افزار شما به‌طور خودکار انتخاب می‌کند
- **`-cpu`**: بهینه‌شده برای CPU، روی همه‌جا کار می‌کند
- **`-cuda-gpu`**: بهینه‌شده برای NVIDIA GPU، به ۸ گیگابایت یا بیشتر VRAM نیاز دارد
- **`-npu`**: بهینه‌شده برای Qualcomm NPU، به درایورهای NPU نیاز دارد

**پیشنهاد:** از نام‌های پایه استفاده کنید (بدون پسوند) و اجازه دهید Foundry Local بهترین گونه را به‌طور خودکار انتخاب کند.

---

## نشانه‌های موفقیت

وقتی این موارد را می‌بینید، آماده‌اید:

✅ `foundry server status` عبارت «running» را نشان می‌دهد
✅ `foundry model list` مدل‌های موردنیازتان را نشان می‌دهد
✅ سرویس در نقطه پایانی درست در دسترس است
✅ بررسی سلامت، 200 OK برمی‌گرداند
✅ سلول‌های تشخیصی دفترچه موفق می‌شوند
✅ در خروجی خطای اتصال وجود ندارد

---

## دریافت راهنمایی

### مستندات
- **مخزن اصلی**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **مرجع CLI**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **عیب‌یابی**: به `troubleshooting.md` در این پوشه مراجعه کنید

### مسائل GitHub
- https://github.com/microsoft/Foundry-Local/issues
- https://github.com/microsoft/edgeai-for-beginners/issues

---

**آخرین به‌روزرسانی:** ۸ اکتبر ۲۰۲۵
**نسخه:** دفترچه‌های کارگاه 2.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->