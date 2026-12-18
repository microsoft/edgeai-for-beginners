# نمونه جلسه ۵: ارکستراسیون چندعاملی

این نمونه الگوی هماهنگ‌کننده به‌علاوه متخصصان را با استفاده از نقطه پایانی سازگار با OpenAI در Foundry Local نشان می‌دهد.

## اجرا (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python -m samples.05.agents.coordinator
```

SDK مدل پیش‌فرض را دانلود و بارگیری می‌کند، `qwen3-0.6b` سپس سرویس HTTP اختیاری آن را راه‌اندازی می‌کند.

## عیب‌یابی
- اگر VS Code `import specialists` را حل‌نشده تشخیص می‌دهد در `coordinator.py`، مطمئن شوید که آن را به‌صورت یک ماژول اجرا می‌کنید و مفسر به `Module08/.venv`:
	- اجرا: `python -m samples.05.agents.coordinator`
	- انتخاب مفسر: `Module08/.venv/Scripts/python.exe` (Ctrl+Shift+P → Python: انتخاب مفسر)

## منابع
- Foundry Local (بیشتر بدانید): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- نمای کلی Azure AI Agents: https://learn.microsoft.com/azure/ai-services/agents/overview
- نمونه فراخوانی تابع (Foundry Local): https://github.com/microsoft/Foundry-Local/tree/main/samples/python/functioncalling

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->