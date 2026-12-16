# نمونهٔ جلسهٔ ۶: مدل‌ها به‌عنوان ابزار

این نمونه یک مسیریاب + ثبت‌نام ابزار حداقلی را پیاده‌سازی می‌کند که بر اساس درخواست کاربر، یک مدل را انتخاب می‌کند و endpoint سازگار با OpenAI در Foundry Local را فراخوانی می‌کند.

## فایل‌ها
- `router.py`: ثبت‌نام ساده و مسیریابی ابتکاری؛ شناسایی endpoint + بررسی سلامت.

## اجرا (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python samples\06\router.py "Explain how local-first AI improves privacy in two sentences."
```

## یادداشت‌ها
- مسیریاب هر مدل پیکربندی‌شده در کاتالوگ را بارگیری می‌کند، شناسهٔ گونهٔ آن را پیدا می‌کند، سرویس وب اختیاری SDK را راه‌اندازی می‌کند و درخواست‌ها را با استفاده از آن شناسه‌ها مسیریابی می‌کند.
- پیکربندی از طریق متغیرهای محیطی:
```cmd
REM Override models per tool
set GENERAL_MODEL=qwen3-0.6b
set REASONING_MODEL=phi-3.5-mini
set CODE_MODEL=qwen2.5-0.5b
REM Or provide a full JSON registry
set TOOL_REGISTRY={"general":{"model":"qwen3-0.6b"},"reasoning":{"model":"phi-3.5-mini"},"code":{"model":"qwen2.5-0.5b"}}
```

## منابع
- Foundry Local (یادگیری): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- ادغام با SDKهای استنتاج: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->