# نمونهٔ Foundry Local به‌عنوان API

این نمونه از SDK پایتون Foundry Local v2 برای بارگذاری مدل‌های کاتالوگ و راه‌اندازی سرویس HTTP اختیاری آن استفاده می‌کند و سپس الگوهای یکپارچه‌سازی مستقیم HTTP را نشان می‌دهد.

## نمای کلی

این نمونه بر پایهٔ الگوهای رسمی Microsoft برای Foundry Local، موارد زیر را ارائه می‌کند:
- یکپارچه‌سازی مستقیم با REST API از طریق FoundryLocalManager
- پیاده‌سازی کلاینت HTTP سفارشی
- مدیریت مدل و پایش سلامت
- مدیریت پاسخ‌های جریانی و غیرجریانی
- مدیریت خطا و منطق تلاش مجدد آمادهٔ تولید

## پیش‌نیازها

1. **نصب Foundry Local**
   ```powershell
   # Install from GitHub releases
   winget install Microsoft.FoundryLocal
   ```

2. **وابستگی‌های Python**
   ```bash
   pip install foundry-local-sdk==2.5.0 requests aiohttp
   ```
   از Python 3.11–3.13 به‌همراه وابستگی‌های مشترک Module08 استفاده کنید.

## معماری

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Your App      │───▶│  REST API Client │───▶│  Foundry Local  │
│                 │    │                  │    │   Service       │
│ - Custom Logic  │    │ - HTTP Requests  │    │ - Model Loading │
│ - Business Rules│    │ - Authentication │    │ - Inference     │
│ - Data Pipeline │    │ - Error Handling │    │ - Health Check  │
└─────────────────┘    └──────────────────┘    └─────────────────┘
```

## ویژگی‌های کلیدی

### 1. **یکپارچه‌سازی مستقیم HTTP**
- فراخوانی‌های خالص REST API بدون وابستگی به SDK
- احراز هویت و سربرگ‌های سفارشی
- کنترل کامل بر/مدیریت پاسخ

### 2. **مدیریت مدل**
- بارگذاری و باربرداری پویای مدل‌ها
- پایش سلامت و بررسی وضعیت
- گردآوری معیارهای عملکرد

### 3. **الگوهای آمادهٔ تولید**
- سازوکارهای تلاش مجدد با تأخیر تصاعدی
- قطع‌کنندهٔ مدار برای تحمل خطا
- ثبت گزارش و پایش جامع

### 4. **مدیریت انعطاف‌پذیر پاسخ**
- پاسخ‌های جریانی برای برنامه‌های بلادرنگ
- پردازش دسته‌ای برای سناریوهای با توان عملیاتی بالا
- تجزیه و اعتبارسنجی سفارشی پاسخ

## نمونه‌های استفاده

### یکپارچه‌سازی پایهٔ API
```python
from api_client import CompletionRequest, FoundryAPIClient, ResponseStatus

async with FoundryAPIClient(model_alias="qwen3-0.6b") as client:
    response = await client.complete(
        CompletionRequest(prompt="Explain quantum computing", max_tokens=500)
    )
    if response.status != ResponseStatus.SUCCESS:
        raise RuntimeError(response.error_message)
    print(response.content)
```

### یکپارچه‌سازی جریانی
```python
# Stream responses for real-time applications
async with FoundryAPIClient(model_alias="qwen3-0.6b") as client:
    async for chunk in client.stream_complete(
        CompletionRequest(prompt="Write a story about AI", stream=True)
    ):
        if chunk.status != ResponseStatus.SUCCESS:
            raise RuntimeError(chunk.error_message)
        print(chunk.content, end="", flush=True)
```

### پایش سلامت
```python
# Check service health
health = await client.health_check()
print(f"Service Status: {health.status}")
print(f"Active Models: {health.loaded_models}")
print(f"Memory Usage: {health.memory_usage}")
```

## ساختار فایل

```
07/
├── README.md              # This documentation
├── requirements.txt       # Python dependencies
├── api_client.py         # Core API client implementation
├── health_monitor.py     # Health checking and monitoring
├── examples/
│   ├── basic_usage.py    # Simple API integration example
│   ├── streaming.py      # Streaming response example
│   ├── batch_processing.py # Batch processing example
│   └── production.py     # Production-ready implementation
└── tests/
    ├── test_api_client.py    # Unit tests for API client
    └── test_integration.py   # Integration tests
```

## یکپارچه‌سازی Microsoft Foundry Local

این نمونه از الگوی SDK پایتون Foundry Local v2.5.0 پیروی می‌کند:

1. **یکپارچه‌سازی با SDK**: راه‌اندازی می‌کند `Configuration` و از `FoundryLocalManager` تک‌نمونه
2. **نقاط پایانی REST**: فراخوانی مستقیم `/v1/chat/completions` و نقاط پایانی دیگر
3. **احراز هویت**: از مقدار کلید API سرویس محلی استفاده می‌کند `none`
4. **مدیریت مدل**: جست‌وجو در کاتالوگ، بارگیری، بارگذاری و باربرداری از طریق شناسه‌های مدل
5. **مدیریت خطا**: کدهای خطا و پاسخ‌های پیشنهادی Microsoft

## شروع کار

1. **نصب وابستگی‌ها**
   ```bash
   pip install -r requirements.txt
   ```

2. **اجرای نمونهٔ پایه**
   ```bash
   python examples/basic_usage.py
   ```

3. **آزمایش جریان‌سازی**
   ```bash
   python examples/streaming.py
   ```

4. **راه‌اندازی برای محیط تولید**
   ```bash
   python examples/production.py
   ```

## پیکربندی

متغیرهای محیطی برای سفارشی‌سازی:
- `FOUNDRY_MODEL`: مدل پیش‌فرض مورد استفاده (پیش‌فرض: "qwen3-0.6b")
- `FOUNDRY_TIMEOUT`: مهلت زمانی درخواست برحسب ثانیه (پیش‌فرض: 30)
- `FOUNDRY_RETRIES`: تعداد دفعات تلاش مجدد (پیش‌فرض: 3)
- `FOUNDRY_LOG_LEVEL`: سطح ثبت گزارش (پیش‌فرض: "INFO")

## بهترین شیوه‌ها

1. **مدیریت اتصال**: برای عملکرد بهتر، اتصال‌های HTTP را دوباره استفاده کنید
2. **مدیریت خطا**: منطق مناسب تلاش مجدد را با تأخیر تصاعدی پیاده‌سازی کنید
3. **پایش منابع**: مصرف حافظه و عملکرد مدل را ردیابی کنید
4. **امنیت**: حتی برای سرویس‌های محلی نیز از احراز هویت مناسب استفاده کنید
5. **آزمایش**: آزمایش‌های واحد و یکپارچه‌سازی را دربر بگیرید

## عیب‌یابی

### مشکلات رایج

**سرویس پاسخ نمی‌دهد**
```bash
# The sample starts the optional service and reads its URL from manager.urls.
```

**مشکلات بارگذاری مدل**
```bash
# Inspect aliases with manager.catalog.list_models(); the sample downloads the selected alias.
```

**خطاهای اتصال**
- بررسی کنید که نام مستعار مدل انتخاب‌شده در کاتالوگ SDK وجود داشته باشد
- تنظیمات فایروال را بررسی کنید
- از درست بودن سربرگ‌های احراز هویت اطمینان حاصل کنید

## بهینه‌سازی عملکرد

1. **تجمیع اتصال‌ها**: برای چندین درخواست از اشیای نشست استفاده کنید
2. **عملیات ناهمگام**: برای درخواست‌های هم‌زمان از asyncio بهره بگیرید
3. **ذخیره‌سازی در حافظهٔ نهان**: در صورت مناسب بودن، پاسخ‌های مدل را در حافظهٔ نهان ذخیره کنید
4. **پایش**: زمان پاسخ را ردیابی و مهلت‌های زمانی را تنظیم کنید

## دستاوردهای یادگیری

پس از تکمیل این نمونه، با موارد زیر آشنا خواهید شد:
- یکپارچه‌سازی مستقیم REST API با Foundry Local
- الگوهای پیاده‌سازی کلاینت HTTP سفارشی
- مدیریت و پایش خطا در سطح آمادهٔ تولید
- معماری سرویس Microsoft Foundry Local
- روش‌های بهینه‌سازی عملکرد برای سرویس‌های هوش مصنوعی محلی

## گام‌های بعدی

- نمونهٔ 08: برنامهٔ گفت‌وگو در Windows 11 را بررسی کنید
- نمونهٔ 09: ارکستراسیون چندعاملی را امتحان کنید
- نمونهٔ 10: یکپارچه‌سازی Foundry Local به‌عنوان ابزار را بیاموزید

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->