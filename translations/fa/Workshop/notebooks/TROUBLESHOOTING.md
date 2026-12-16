# دفترچه‌های کارگاه - راهنمای عیب‌یابی

## فهرست مطالب

- [مشکلات رایج و راه‌حل‌ها](#common-issues-and-solutions)
- [مشکلات ویژه جلسه ۰۴](#session-04-specific-issues)
- [مشکلات ویژه جلسه ۰۵](#session-05-specific-issues)
- [مشکلات ویژه جلسه ۰۶](#session-06-specific-issues)
- [مشکلات ویژه سخت‌افزار](#hardware-specific-issues)
- [دستورهای تشخیصی](#diagnostic-commands)
- [دریافت راهنمایی](#getting-help)

---

## مشکلات رایج و راه‌حل‌ها

### 🔴 کمبود حافظه CUDA

**پیام خطا:**
```
CUDA failure 2: out of memory
```

**علت اصلی:** حافظهٔ VRAM پردازندهٔ گرافیکی برای بارگیری مدل کافی نیست.

**راه‌حل‌ها:**

#### گزینهٔ ۱: استفاده از نسخه‌های CPU (پیشنهادی)
```python
# In your notebook, update the CATALOG to use CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

#### گزینهٔ ۲: استفاده از مدل‌های کوچک‌تر روی GPU
```python
# Use only the smallest model
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['general','code','summarize','classification'],'priority':1},
}
```

#### گزینهٔ ۳: پاک‌کردن حافظهٔ GPU
```bash
# Close other GPU-intensive applications
# Check GPU memory usage
nvidia-smi

# Restart Foundry Local service
foundry server stop
foundry server start
```

#### گزینهٔ ۴: افزایش حافظهٔ GPU (در صورت امکان)
- زبانه‌های مرورگر، ویرایشگرهای ویدئو یا برنامه‌های دیگرِ استفاده‌کننده از GPU را ببندید
- جلوه‌های بصری ویندوز را کاهش دهید
- اگر هم GPU یکپارچه و هم مجزا دارید، از GPU مجزا استفاده کنید

---

### 🔴 APIConnectionError: خطای اتصال

**پیام خطا:**
```
APIConnectionError: Connection error
[Retry 1/2] Setup failed for 'phi-4-mini': APIConnectionError: Connection error.
```

**علت اصلی:** سرویس Foundry Local اجرا نمی‌شود یا در دسترس نیست.

**راه‌حل‌ها:**

#### مرحلهٔ ۱: بررسی وضعیت سرویس
```bash
foundry server status
```

#### مرحلهٔ ۲: در صورت متوقف بودن، سرویس را اجرا کنید
```bash
foundry server start
```

#### مرحلهٔ ۳: تأیید نقطهٔ پایانی
```bash
# Check what port the service is using
foundry server status

# Test with curl (adjust port if different)
curl http://localhost:<port>/health
curl http://localhost:<port>/health
```

#### مرحلهٔ ۴: بارگیری مدل‌های لازم
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### مرحلهٔ ۵: راه‌اندازی مجدد هستهٔ دفترچه
پس از اجرای سرویس و بارگیری مدل‌ها، هستهٔ دفترچه را راه‌اندازی مجدد کنید و همهٔ سلول‌ها را دوباره اجرا کنید.

---

### 🔴 مدل در فهرست یافت نشد

**پیام خطا:**
```
ValueError: Model phi-3.5-mini not found in the catalog.
[ERROR] Model 'phi-4-mini' not found in the catalog
```

**علت اصلی:** مدل در Foundry Local بارگیری یا دانلود نشده است.

**راه‌حل‌ها:**

#### گزینهٔ ۱: دانلود و بارگیری مدل‌ها
```bash
# List available models
foundry model list

# Download the model if not present
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the model into memory
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### گزینهٔ ۲: استفاده از حالت انتخاب خودکار
CATALOG را به‌روزرسانی کنید تا از نام مدل‌های پایه استفاده کند (بدون `-cpu` پسوند):

```python
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

SDK مربوط به Foundry Local به‌طور خودکار بهترین گونه را انتخاب می‌کند (CPU، GPU یا NPU) برای سخت‌افزار شما.

---

### 🔴 HttpResponseError: 500 - بارگیری مدل ناموفق بود

**پیام خطا:**
```
HttpResponseError: 500 - Failed loading model
```

**علت اصلی:** فایل مدل خراب است یا با سخت‌افزار سازگاری ندارد.

**راه‌حل‌ها:**

#### مدل را دوباره دانلود کنید
```bash
# Remove corrupted model
foundry cache remove phi-3.5-mini

# Download fresh copy
foundry model download phi-3.5-mini
```

#### از گونهٔ دیگری استفاده کنید
```bash
# Try CPU variant instead
foundry run phi-3.5-mini
```

---

### 🔴 ImportError: ماژول یافت نشد

**پیام خطا:**
```
ModuleNotFoundError: No module named 'foundry_local_sdk'
```

**علت اصلی:** بستهٔ foundry-local-sdk نصب نشده است.

**راه‌حل‌ها:**

```bash
# Install SDK
pip install foundry-local-sdk==2.5.0

# Verify installation
pip show foundry-local-sdk
python -c "from foundry_local_sdk import Configuration, FoundryLocalManager; print('SDK OK')"
```

---

### � درخواست اول کند است

**نشانه:** اولین تکمیل بیش از ۳۰ ثانیه طول می‌کشد، اما درخواست‌های بعدی سریع هستند.

**علت اصلی:** این رفتار طبیعی است؛ سرویس هنگام نخستین درخواست، مدل را در حافظه بارگیری می‌کند.

**راه‌حل‌ها:**

#### مدل‌ها را از پیش بارگیری کنید
```bash
# Download models you'll use before running notebooks
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the models you need
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

#### سرویس را روشن نگه دارید
```bash
# Start service manually and leave it running
foundry server start
```

---

## مشکلات ویژه جلسه ۰۴

### پیکربندی نادرست پورت

**مشکل:** دفترچه از نقطهٔ پایانی قدیمی یا نادرستی استفاده می‌کند.

**راه‌حل:**

1. بررسی کنید Foundry Local از کدام نقطهٔ پایانی استفاده می‌کند:
```bash
foundry server status
# Use the URL shown in the status output.
```

2. سلول 10 دفترچه را به‌روزرسانی کنید:
```python
ENDPOINT = os.getenv('FOUNDRY_LOCAL_ENDPOINT', 'http://localhost:<port>/v1')
# Replace <port> with your actual port
```

3. هسته را راه‌اندازی مجدد کنید و سلول‌های 6، 8، 10، 12، 16، 20 و 22 را دوباره اجرا کنید

---

### انتخاب مدل نادرست

**مشکل:** دفترچه به‌جای qwen2.5-1.5b، مدل gpt-oss-20b یا qwen2.5-7b را نشان می‌دهد

**راه‌حل:**

1. هستهٔ دفترچه را راه‌اندازی مجدد کنید (وضعیت متغیرهای قدیمی را پاک می‌کند)
2. سلول 10 را دوباره اجرا کنید (نام‌های مستعار مدل را تنظیم کنید)
3. سلول 12 را دوباره اجرا کنید (پیکربندی را نمایش دهید)
4. **تأیید کنید:** سلول 12 باید این را نشان دهد `LLM Model: qwen2.5-1.5b`

---

### سلول تشخیصی ناموفق است

**مشکل:** سلول 16 پیام «❌ سرویس Foundry Local یافت نشد» را نشان می‌دهد!"

**راه‌حل:**

1. بررسی کنید سرویس در حال اجرا باشد:
```bash
foundry server status
```

2. نقطهٔ پایانی را دستی آزمایش کنید:
```bash
curl http://localhost:<port>/v1/models
```

3. اگر curl کار می‌کند اما دفترچه نه:
   - هستهٔ دفترچه را راه‌اندازی مجدد کنید
   - سلول‌ها را به‌ترتیب دوباره اجرا کنید: 6، 8، 10، 12، 14، 16

4. اگر curl کار نمی‌کند:
   - سرویس را اجرا کنید: `foundry server start`
   - مدل‌ها را بارگیری کنید: `foundry run phi-4-mini` و `foundry run qwen2.5-1.5b`

---

### بررسی پیش از اجرا ناموفق است

**مشکل:** سلول 20 با وجود موفقیت بررسی تشخیصی، خطاهای اتصال نشان می‌دهد

**راه‌حل:**

1. بررسی کنید مدل‌ها بارگیری شده باشند:
```bash
foundry model list
# Should show phi-4-mini and qwen2.5-1.5b
```

2. اگر مدل‌هایی بارگیری نشده‌اند:
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

3. پس از بارگیری مدل‌ها، سلول 20 را دوباره اجرا کنید

---

### مقایسه مقادیر None نشان می‌دهد

**مشکل:** سلول 22 اجرا می‌شود اما مقدار تأخیر را None نشان می‌دهد

**راه‌حل:**

1. ابتدا مطمئن شوید بررسی پیش از اجرا موفق بوده است (سلول 20)
2. سلول 22 را دوباره اجرا کنید؛ ممکن است مدل‌ها در نخستین درخواست نیاز به گرم‌شدن داشته باشند
3. بررسی کنید هر دو مدل بارگیری شده باشند: `foundry model list`

---

## مشکلات ویژه جلسه ۰۵

### عامل از مدل نادرست استفاده می‌کند

**مشکل:** عامل از مدل مورد انتظار استفاده نمی‌کند

**راه‌حل:**

پیکربندی را بررسی کنید:
```python
# Check which models are assigned
print(f"Researcher: {researcher.model_id}")
print(f"Editor: {editor.model_id}")
```

اگر مدل‌ها نادرست هستند، هسته را راه‌اندازی مجدد کنید.

---

### سرریز زمینهٔ حافظه

**مشکل:** پاسخ‌های عامل به‌مرور افت کیفیت پیدا می‌کنند

**راه‌حل:** این مورد از قبل خودکار مدیریت می‌شود؛ عامل‌ها فقط ۶ پیام آخر را در حافظه نگه می‌دارند.

---

## مشکلات ویژه جلسه ۰۶

### ابهام میان مدل CPU و GPU

**مشکل:** هنگام استفاده از پیکربندی پیش‌فرض، خطاهای CUDA رخ می‌دهد

**راه‌حل:** پیکربندی پیش‌فرض اکنون از مدل‌های CPU استفاده می‌کند. اگر خطاهای CUDA می‌بینید:

1. مطمئن شوید از فهرست پیش‌فرض CPU استفاده می‌کنید:
```python
# Cell should show CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

2. هسته را راه‌اندازی مجدد کنید و همهٔ سلول‌ها را دوباره اجرا کنید

---

### تشخیص قصد کار نمی‌کند

**مشکل:** درخواست‌ها به مدل‌های نادرست هدایت می‌شوند

**راه‌حل:**

تشخیص قصد را آزمایش کنید:
```python
# Run the intent detection test cell
for prompt in test_prompts:
    intent = detect_intent(prompt)
    print(f"{prompt[:50]}... → {intent}")
```

اگر لازم است الگوها را تنظیم کنید، RULES را به‌روزرسانی کنید.

---

## مشکلات ویژهٔ سخت‌افزار

### پردازندهٔ گرافیکی NVIDIA

**بررسی وضعیت GPU:**
```bash
nvidia-smi
```

**مشکلات رایج:**
- **درایور قدیمی است**: درایورهای NVIDIA را به‌روزرسانی کنید
- **ناسازگاری نسخهٔ CUDA**: Foundry Local را دوباره نصب کنید
- **حافظهٔ GPU تکه‌تکه شده است**: سیستم را راه‌اندازی مجدد کنید

### NPU کوالکام

**بررسی وضعیت NPU:**
```bash
foundry device info
```

**مشکلات رایج:**
- **درایورهای NPU نصب نشده‌اند**: درایورهای NPU کوالکام را نصب کنید
- **گونهٔ NPU در دسترس نیست**: از گونهٔ CPU استفاده کنید
- **نسخهٔ ویندوز بیش از حد قدیمی است**: به آخرین نسخهٔ Windows 11 به‌روزرسانی کنید

### سیستم‌های فقط-CPU

**مدل‌های پیشنهادی:**
```python
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','general'],'priority':2},
}
```

**نکته‌های بهبود عملکرد:**
- از کوچک‌ترین مدل‌ها استفاده کنید
- کاهش دهید max_tokens
- برای نخستین درخواست صبورتر باشید

---

## دستورهای تشخیصی

### بررسی همه‌چیز
```bash
# Service status
foundry server status

# List models
foundry model list

# Device info
foundry device info

# Version info
foundry --version

# Health check
curl http://localhost:<port>/health
```

### در پایتون
```python
# Check SDK import
try:
    from foundry_local_sdk import Configuration, FoundryLocalManager
    print('✓ SDK imported')
except ImportError as e:
    print(f'✗ SDK import failed: {e}')

# Check service connectivity
from openai import OpenAI

try:
    client = OpenAI(base_url='http://localhost:<port>/v1', api_key='test')
    models = client.models.list()
    print(f'✓ Service reachable, {len(list(models.data))} models available')
except Exception as e:
    print(f'✗ Service not reachable: {e}')
```

---

## دریافت راهنمایی

### ۱. بررسی گزارش‌ها
```bash
# Windows
foundry server logs

# Or check Windows Event Viewer
# Application Logs -> Microsoft-FoundryLocal
```

### ۲. مشکلات GitHub
- مشکلات موجود را جست‌وجو کنید: https://github.com/microsoft/Foundry-Local/issues
- با این اطلاعات مشکل جدیدی ثبت کنید:
  - پیام خطا (متن کامل)
  - خروجی `foundry server status`
  - خروجی `foundry --version`
  - اطلاعات GPU/NPU (مانند nvidia-smi و غیره)
  - مراحل بازتولید مشکل

### ۳. مستندات
- **مخزن اصلی**: https://github.com/microsoft/Foundry-Local
- **SDK پایتون**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **مرجع CLI**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **عیب‌یابی**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-troubleshooting.md

---

## فهرست بررسی راه‌حل‌های فوری

هنگام بروز مشکل، این موارد را به‌ترتیب امتحان کنید:

- [ ] بررسی کنید سرویس در حال اجرا باشد: `foundry server status`
- [ ] سرویس را راه‌اندازی مجدد کنید: `foundry server stop && foundry server start`
- [ ] مطمئن شوید مدل وجود دارد: `foundry model list | grep phi-4-mini`
- [ ] مدل‌های لازم را بارگیری کنید: `foundry run phi-4-mini`
- [ ] حافظهٔ GPU را بررسی کنید: `nvidia-smi` (اگر NVIDIA دارید)
- [ ] از نام مستعار پایه‌ای با قابلیت CPU مانند `qwen3-0.6b`استفاده کنید؛ بگذارید فهرست، گونه را انتخاب کند
- [ ] هستهٔ دفترچه را راه‌اندازی مجدد کنید
- [ ] خروجی‌های دفترچه را پاک کنید و همهٔ سلول‌ها را دوباره اجرا کنید
- [ ] SDK را دوباره نصب کنید: `pip install --upgrade --force-reinstall foundry-local-sdk==2.5.0`
- [ ] سیستم را راه‌اندازی مجدد کنید (به‌عنوان آخرین راه‌حل)

---

## نکته‌های پیشگیری

### بهترین روش‌ها

1. **همیشه ابتدا وضعیت سرویس را بررسی کنید:**
   ```bash
   foundry server status
   ```

2. **به‌طور پیش‌فرض از گونه‌های CPU استفاده کنید:**
   ```python
   CATALOG = {
       'qwen3-0.6b': {...},
       'qwen2.5-0.5b': {...},
   }
   ```

3. **پیش از اجرای دفترچه‌ها، مدل‌ها را بارگیری کنید:**
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-1.5b
   ```

4. **سرویس را روشن نگه دارید:**
   - بی‌دلیل سرویس را متوقف نکنید/یا راه‌اندازی
   - اجازه دهید سرویس بین جلسه‌ها در پس‌زمینه اجرا شود

5. **منابع را پایش کنید:**
   - پیش از اجرا، حافظهٔ GPU را بررسی کنید
   - برنامه‌های غیرضروریِ استفاده‌کننده از GPU را ببندید
   - از Task Manager استفاده کنید / nvidia-smi

6. **به‌طور منظم به‌روزرسانی کنید:**
   ```bash
   winget upgrade Microsoft.FoundryLocal
   pip install --upgrade foundry-local-sdk==2.5.0
   ```

---

**آخرین به‌روزرسانی:** ۸ اکتبر ۲۰۲۵

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->