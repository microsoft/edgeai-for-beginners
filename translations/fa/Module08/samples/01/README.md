# نمونهٔ ۰۱: گفت‌وگوی سریع با OpenAI SDK

نمونه‌ای ساده از گفت‌وگو که نحوهٔ استفاده از OpenAI SDK را با Microsoft Foundry Local برای استنتاج هوش مصنوعی محلی نشان می‌دهد.

## نمای کلی

این نمونه نحوهٔ انجام موارد زیر را نشان می‌دهد:
- استفاده از OpenAI Python SDK با Foundry Local
- مدیریت پیکربندی‌های Azure OpenAI و Foundry محلی
- پیاده‌سازی مدیریت خطا و راهبردهای جایگزین مناسب
- استفاده از FoundryLocalManager برای مدیریت سرویس

## پیش‌نیازها

- **Foundry Local**: نصب‌شده و در PATH در دسترس باشد
- **Python**: 3.11–3.13 (نیازمندی‌های مشترک Module08)
- **مدل**: یک نام مستعار مدل که در Foundry Local در دسترس باشد (پیش‌فرض: `qwen3-0.6b`)

## نصب

1. **راه‌اندازی محیط Python:**
   ```cmd
   cd Module08
   py -m venv .venv
   .venv\Scripts\activate
   ```

2. **نصب وابستگی‌ها:**
   ```cmd
   pip install -r requirements.txt
   ```

3. **انتخاب مدل (اختیاری):** تنظیم شود `MODEL` روی یک نام مستعار از فهرست Foundry Local. SDK آن را دانلود و بارگیری می‌کند.

## نحوهٔ استفاده

### Foundry Local (پیش‌فرض)

```cmd
# Using FoundryLocalManager (recommended)
python samples\01\chat_quickstart.py "Explain what Foundry Local is"

# Select another catalog alias
set MODEL=qwen2.5-0.5b
python samples\01\chat_quickstart.py "Write a welcome message"
```

### Azure OpenAI

مسیر ابری از API نسخهٔ v1 مدل‌های Microsoft Foundry که به‌طور عمومی در دسترس است، در نشانیِ
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`استفاده می‌کند؛ نیازی به تنظیم نسخهٔ API تاریخ‌دار نیست.

```cmd
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\01\chat_quickstart.py "Hello from Azure OpenAI"
```

## ویژگی‌های کد

### یکپارچه‌سازی FoundryLocalManager

این نمونه برای مدیریت صحیح سرویس از SDK رسمی Foundry Local استفاده می‌کند:

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

# Initialize Foundry Local
FoundryLocalManager.initialize(Configuration(app_name="edgeai-sample-01"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen3-0.6b")
model.download()
model.load()
manager.start_web_service()
client = OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="none")
# After use: client.close(); manager.stop_web_service(); model.unload(); manager.close()
```

### مدیریت خطا

این نمونه خطاهای بارگیری مدل و درخواست را گزارش می‌کند. اگر نقطهٔ پایانی و کلید Azure OpenAI پیکربندی شده باشند، همچنان می‌توان از Azure OpenAI استفاده کرد.

## متغیرهای محیطی

| متغیر | توضیحات | پیش‌فرض | الزامی |
|----------|-------------|---------|----------|
| `MODEL` | نام مستعار Foundry Local یا نام استقرار Azure | `qwen3-0.6b` | خیر |
| `AZURE_OPENAI_ENDPOINT` | نقطهٔ پایانی منبع Azure OpenAI، بدونِ `/openai/v1/` | - | برای Azure |
| `AZURE_OPENAI_API_KEY` | کلید API مربوط به Azure OpenAI | - | برای Azure |

## عیب‌یابی

### مشکلات رایج

1. **خطای واردکردن SDK:** نیازمندی‌های ثابت Module08 را نصب کنید.

2. **اتصال رد شد:**
   - مطمئن شوید نام مستعار انتخاب‌شده در فهرست موجود است و محیط زمان اجرای محلی نصب شده است.

3. **مدل پیدا نشد:**
   - فهرست مدل‌های موجود: `foundry model ls`
   - نام مستعار را با `manager.catalog.list_models()` بررسی کنید و دانلود را دوباره امتحان کنید.

### تأیید

```cmd
# The SDK starts the optional HTTP service and discovers its URL.
```

## منابع

- [مستندات Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [OpenAI Python SDK](https://github.com/openai/openai-python)
- [مخزن GitHub مربوط به Foundry Local](https://github.com/microsoft/Foundry-Local)
- [مرجع API سازگار با OpenAI](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->