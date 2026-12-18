# نمونه ۰۲: یکپارچه‌سازی OpenAI SDK

یکپارچه‌سازی پیشرفته با OpenAI Python SDK را نشان می‌دهد و از Microsoft Foundry Local و Azure OpenAI، پاسخ‌های جریانی و مدیریت درست خطا پشتیبانی می‌کند.

## نمای کلی

این نمونه موارد زیر را نشان می‌دهد:
- جابه‌جایی یکپارچه بین Foundry Local و Azure OpenAI
- تکمیل‌های گفت‌وگوی جریانی برای تجربه کاربری بهتر
- استفادهٔ صحیح از SDK ‏FoundryLocalManager
- مدیریت خطای مقاوم و سازوکارهای بازگشت به حالت جایگزین
- الگوهای کدنویسی آمادهٔ محیط عملیاتی

مسیر ابری Azure از API ‏Microsoft Foundry Models v1، نسخهٔ GA، استفاده می‌کند. مقدار
نقطهٔ پایانی منبع را بدون مسیر تنظیم کنید؛ نمونه آن را اضافه می‌کند `/openai/v1/` و به
نیازی ندارد `api-version` برای تنظیم.

## پیش‌نیازها

- **Foundry Local**: نصب‌شده (SDK مدل انتخاب‌شده را بارگیری می‌کند و می‌تواند سرویس HTTP اختیاری را راه‌اندازی کند)
- **Python**: نسخه‌های 3.11 تا 3.13 به‌همراه پیش‌نیازهای مشترک Module08 و OpenAI SDK
- **Azure OpenAI**: نقطهٔ پایانی و کلید API معتبر (برای استنتاج ابری)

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

3. **انتخاب یک مدل محلی (اختیاری):** تنظیم کنید `MODEL` روی یک نام مستعار از کاتالوگ؛ مقدار پیش‌فرض `qwen3-0.6b`.

نمونهٔ جریانی زمانی هشدار می‌دهد که مدل متن قابل‌مشاهده‌ای برنگرداند یا به حد
خروجی خود برسد. پاسخ موفق HTTP همیشه به معنی کامل بودن پاسخ نیست.
برای مدل پیش‌فرض Qwen3 در Foundry Local، راهنمای شروع سریع، گزینهٔ مستندشدهٔ
`/no_think` را اضافه می‌کند و از دست‌کم ۵۱۲ توکن خروجی استفاده می‌کند تا نمونهٔ کوتاه فرصت کافی داشته باشد
تا متن قابل‌مشاهده تولید کند. ارائه‌دهندگان دیگر و نام‌های مستعار مدل، تنظیمات فعلی خود را حفظ می‌کنند.

## سناریوهای استفاده

### Foundry Local (پیش‌فرض)

**گزینهٔ ۱: استفاده از FoundryLocalManager (پیشنهادی)**
```cmd
# Automatic service discovery and model management
set MODEL=qwen3-0.6b
python samples\02\sdk_quickstart.py
```

### Azure OpenAI

```cmd
# Azure OpenAI configuration
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\02\sdk_quickstart.py
```

## معماری کد

### الگوی کارخانهٔ کلاینت

این نمونه برای ایجاد کلاینت‌های مناسب از الگوی کارخانه استفاده می‌کند:

```python
def create_foundry_client():
    """Load a local model and create its OpenAI-compatible client."""
    alias = os.environ.get("MODEL", "qwen3-0.6b")
    FoundryLocalManager.initialize(Configuration(app_name="edgeai-sample-02"))
    manager = FoundryLocalManager.instance
    model = manager.catalog.get_model(alias)
    model.download()
    model.load()
    manager.start_web_service()
    client = OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="none")
    return client, model.id, manager, model

# After local use: client.close(); manager.stop_web_service(); model.unload(); manager.close()

def create_azure_client():
    """Create Azure OpenAI client."""
    client = OpenAI(
        base_url=f"{endpoint.rstrip('/')}/openai/v1/",
        api_key=api_key
    )
    return client, model
```

### پاسخ‌های جریانی

این نمونه، جریان‌دهی را برای تولید پاسخ در لحظه نشان می‌دهد:

```python
stream = client.chat.completions.create(
    model=model,
    messages=[{"role": "user", "content": prompt}],
    stream=True
)

for chunk in stream:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
```

## متغیرهای محیطی

### پیکربندی Foundry Local

| متغیر | توضیحات | پیش‌فرض | الزامی |
|----------|-------------|---------|----------|
| `MODEL` | نام مستعار Foundry Local یا نام استقرار Azure | `qwen3-0.6b` | خیر |

### پیکربندی Azure OpenAI

| متغیر | توضیحات | پیش‌فرض | الزامی |
|----------|-------------|---------|----------|
| `AZURE_OPENAI_ENDPOINT` | نقطهٔ پایانی منبع Azure OpenAI | - | بله |
| `AZURE_OPENAI_API_KEY` | کلید API ‏Azure OpenAI | - | بله |
| `MODEL` | نام استقرار Azure | `your-deployment-name` | بله |

## قابلیت‌های پیشرفته

### کشف خودکار سرویس

نمونه بر اساس متغیرهای محیطی، سرویس مناسب را به‌طور خودکار تشخیص می‌دهد:

1. **حالت Azure**: اگر `AZURE_OPENAI_ENDPOINT` و `AZURE_OPENAI_API_KEY` تنظیم شده باشند
2. **Foundry Local**: اگر اعتبارنامه‌های Azure پیکربندی نشده باشند، به‌طور پیش‌فرض استفاده می‌شود

### مدیریت خطا

- پیام‌های خطای روشن برای عیب‌یابی
- پیام‌های خطای روشن برای عیب‌یابی
- مدیریت صحیح استثناها برای مشکلات شبکه
- اعتبارسنجی متغیرهای محیطی الزامی

## ملاحظات عملکرد

### موازنه‌های محلی در برابر ابری

**مزایای Foundry Local:**
- ✅ بدون هزینهٔ API
- ✅ حریم خصوصی داده‌ها (هیچ داده‌ای از دستگاه خارج نمی‌شود)
- ✅ تأخیر کم برای مدل‌های پشتیبانی‌شده
- ✅ کارکرد آفلاین

**مزایای Azure OpenAI:**
- ✅ دسترسی به جدیدترین مدل‌های بزرگ
- ✅ توان عملیاتی بالاتر
- ✅ بدون نیاز به محاسبات محلی
- ✅ توافق‌نامهٔ سطح خدمات (SLA) در سطح سازمانی

## عیب‌یابی

### مشکلات رایج

1. **خطای واردکردن SDK:**
   ```cmd
   pip install foundry-local-sdk
   ```

2. **خطاهای احراز هویت Azure:**
   ```cmd
   # Verify your endpoint format
   echo %AZURE_OPENAI_ENDPOINT%
   # Should be: https://your-resource.openai.azure.com
   ```

3. **مدل در دسترس نیست:**
   ```cmd
   # For Azure OpenAI
   # Check your deployment name in Azure Portal
   ```

### بررسی‌های سلامت

```cmd
# Foundry Local starts its optional HTTP service through the Python SDK.

# Azure OpenAI
curl -H "api-key: %AZURE_OPENAI_API_KEY%" "%AZURE_OPENAI_ENDPOINT%/openai/v1/models"
```

## گام‌های بعدی

- **نمونهٔ ۰۳**: کشف و ارزیابی عملکرد مدل
- **نمونهٔ ۰۴**: ساخت برنامهٔ RAG با Chainlit
- **نمونهٔ ۰۵**: هماهنگ‌سازی چندعاملی
- **نمونهٔ ۰۶**: مسیریابی مدل‌ها به‌عنوان ابزار

## مراجع

- [مستندات Azure OpenAI](https://learn.microsoft.com/azure/ai-services/openai/)
- [چرخهٔ عمر API ‏Microsoft Foundry Models v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [مرجع SDK ‏Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [مستندات OpenAI Python SDK](https://github.com/openai/openai-python)
- [راهنمای تکمیل‌های جریانی](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->