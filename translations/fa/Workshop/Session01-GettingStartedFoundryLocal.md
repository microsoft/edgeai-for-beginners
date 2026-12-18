# جلسه ۱: شروع کار با Foundry Local

## چکیده

یاد بگیرید چگونه نخستین مدل‌های هوش مصنوعی خود را با Microsoft Foundry Local نصب، پیکربندی و اجرا کنید. این جلسه عملی، از نصب تا ساخت نخستین برنامه گفت‌وگوی شما با استفاده از مدل‌هایی مانند Phi-4، Qwen و DeepSeek، مقدمه‌ای گام‌به‌گام برای استنتاج محلی ارائه می‌دهد.

**وضعیت انتشار:** Foundry Local محصولی با انتشار عمومی (GA) است، اما بسته فعلی Python SDK
در PyPI در دستهٔ آلفا قرار دارد و CLI نیز پیش‌نمایش است. این کارگاه
برای نمونه‌های خود از بستهٔ فعلی SDK استفاده می‌کند؛ پیش از استفاده از این رابط‌ها در محیط عملیاتی، [وضعیت بسته](https://pypi.org/project/foundry-local-sdk/)
و [چرخهٔ عمر CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
را بررسی کنید.

## اهداف یادگیری

در پایان این جلسه، شما خواهید توانست:

- **نصب و پیکربندی**: راه‌اندازی Foundry Local همراه با تأیید درست نصب
- **تسلط بر عملیات CLI**: استفاده از CLI ‏Foundry Local برای مدیریت و استقرار مدل‌ها
- **اجرای نخستین مدل**: استقرار موفق و تعامل با یک مدل هوش مصنوعی محلی
- **ساخت برنامهٔ گفت‌وگو**: ساخت یک برنامهٔ گفت‌وگوی ساده با استفاده از Python SDK ‏Foundry Local
- **درک هوش مصنوعی محلی**: درک مبانی استنتاج محلی و مدیریت مدل

## پیش‌نیازها

### نیازمندی‌های سیستم

- **Windows**: Windows 11 (نسخهٔ 22H2 یا جدیدتر) یا **macOS**: macOS 11 یا جدیدتر (پشتیبانی محدود)
- **حافظهٔ RAM**: حداقل ۸ گیگابایت، ۱۶ گیگابایت یا بیشتر توصیه می‌شود
- **فضای ذخیره‌سازی**: بیش از ۱۰ گیگابایت فضای خالی برای مدل‌ها
- **Python**: نسخهٔ 3.11 یا جدیدتر نصب‌شده
- **دسترسی مدیر**: برای نصب، دسترسی مدیر سیستم لازم است

### محیط توسعه

- Visual Studio Code همراه با افزونهٔ Python (توصیه می‌شود)
- دسترسی به خط فرمان (PowerShell در Windows و Terminal در macOS)
- Git برای کلون‌کردن مخزن‌ها (اختیاری)

## روند کارگاه (۳۰ دقیقه)

### مرحلهٔ ۱: نصب Foundry Local (۵ دقیقه)

#### نصب در Windows

با استفاده از مدیر بستهٔ Windows، ‏Foundry Local را نصب کنید:

```powershell
# Install via winget (recommended)
winget install Microsoft.FoundryLocal
```

روش جایگزین: دریافت مستقیم از [Microsoft Learn](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)

#### نصب در macOS (پشتیبانی محدود)

> [!NOTE]
> پشتیبانی macOS در حال حاضر در مرحلهٔ پیش‌نمایش است. برای اطلاع از آخرین وضعیت دسترس‌پذیری، مستندات رسمی را بررسی کنید.

در صورت دسترس‌بودن، با Homebrew نصب کنید:

```bash
# If Homebrew formula is available
brew update
brew install foundry-local

# Or manual download (check official docs for latest)
curl -L -o foundry-local.tar.gz "https://download.microsoft.com/foundry-local/latest/macos/foundry-local.tar.gz"
tar -xzf foundry-local.tar.gz
sudo ./install.sh
```

**روش جایگزین برای کاربران macOS:**
- از ماشین مجازی Windows 11 استفاده کنید (Parallels/UTM) و مراحل Windows را دنبال کنید
- در صورت دسترس‌بودن، از طریق کانتینر اجرا و پیکربندی کنید `FOUNDRY_LOCAL_ENDPOINT`

### مرحلهٔ ۲: تأیید نصب (۳ دقیقه)

پس از نصب، ترمینال خود را دوباره راه‌اندازی کنید و از کارکرد Foundry Local مطمئن شوید:

```powershell
# Check if Foundry Local is installed correctly
foundry --version

# View available commands
foundry --help
```

خروجی مورد انتظار باید اطلاعات نسخه و فرمان‌های موجود را نشان دهد.

### مرحلهٔ ۳: راه‌اندازی محیط Python (۵ دقیقه)

برای این کارگاه یک محیط اختصاصی Python ایجاد کنید:

**Windows:**
```powershell
# Create virtual environment
py -m venv .venv

# Activate environment
.\.venv\Scripts\Activate.ps1

# Upgrade pip and install dependencies
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

**macOS/Linux:**
```bash
# Create virtual environment
python3 -m venv .venv

# Activate environment
source .venv/bin/activate

# Upgrade pip and install dependencies
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### مرحلهٔ ۴: اجرای نخستین مدل (۷ دقیقه)

حالا نخستین مدل هوش مصنوعی خود را به‌صورت محلی اجرا کنیم!

#### با Phi-4 Mini شروع کنید (نخستین مدل پیشنهادی)

```powershell
# Download and start qwen3-0.6b (small CPU model)
foundry run qwen3-0.6b

# Test the model with a simple prompt
foundry complete qwen3-0.6b "Hello, introduce yourself in one sentence"
```

> [!TIP]
> این فرمان مدل را بارگیری می‌کند (در نخستین اجرا) و سرویس Foundry Local را به‌طور خودکار راه‌اندازی می‌کند.

#### بررسی موارد در حال اجرا

```powershell
# List available models (shows downloaded models)
foundry model list

# Check service status
foundry server status

# See what models are cached locally
foundry cache list
```

#### مدل‌های دیگر را امتحان کنید

پس از آنکه phi-4-mini کار کرد، مدل‌های دیگری را نیز امتحان کنید:

```powershell
# Larger model with better capabilities
foundry complete gpt-oss-20b "Explain edge AI in simple terms"

# Fast, efficient model
foundry complete qwen2.5-0.5b "What are the benefits of local AI inference?"
```

### مرحلهٔ ۵: ساخت نخستین برنامهٔ گفت‌وگو (۱۰ دقیقه)

حالا یک برنامهٔ Python می‌سازیم که از مدل‌هایی استفاده کند که همین حالا اجرا کردیم.

#### ساخت اسکریپت گفت‌وگو

فایلی جدید با نام زیر ایجاد کنید `my_first_chat.py` (یا از نمونهٔ ارائه‌شده استفاده کنید):

```python
#!/usr/bin/env python3
"""
My First Foundry Local Chat Application
Using the Foundry Local SDK 2.5.0 Python API
"""

import os
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

def main():
    # Get model alias from environment or use default
    alias = os.getenv("FOUNDRY_LOCAL_ALIAS", "qwen3-0.6b")

    try:
        # Configure and initialize the SDK singleton with its optional web service.
        config = Configuration(
            app_name="edgeai-for-beginners-workshop",
            web=Configuration.WebService(urls="http://127.0.0.1:0"),
        )
        FoundryLocalManager.initialize(config)
        manager = FoundryLocalManager.instance

        # Resolve, download, and load the requested catalog model.
        model = manager.catalog.get_model(alias)
        if model is None:
            raise ValueError(f"Model {alias!r} was not found in the catalog")
        model.download()
        model.load()
        model_id = model.id

        # Start the optional service before reading its bound endpoint.
        manager.start_web_service()
        endpoint = f"{manager.urls[0].rstrip('/')}/v1"
        client = OpenAI(base_url=endpoint, api_key="none")

        print("🤖 Welcome to your first local AI chat!")
        print(f"🤖 Using model: {alias} -> {model_id}")
        print(f"🌐 Endpoint: {endpoint}")
        print("�💡 Type 'quit' to exit\n")

    except Exception as e:
        print(f"❌ Failed to initialize Foundry Local: {e}")
        print("💡 Make sure Foundry Local is installed: foundry --version")
        return

    while True:
        # Get user input
        user_message = input("You: ").strip()

        if user_message.lower() in ['quit', 'exit', 'bye']:
            print("👋 Goodbye!")
            break

        if not user_message:
            continue

        try:
            # Send message to local AI model
            response = client.chat.completions.create(
                model=model_id,
                messages=[
                    {"role": "system", "content": "You are a helpful AI assistant running locally."},
                    {"role": "user", "content": user_message}
                ],
                max_tokens=200,
                temperature=0.7
            )

            # Display the response
            ai_response = response.choices[0].message.content
            print(f"🤖 AI: {ai_response}\n")

        except Exception as e:
            print(f"❌ Error: {e}")
            print("💡 Check service status: foundry server status\n")

if __name__ == "__main__":
    main()
```

> [!TIP]
> **نمونه‌های مرتبط**: برای استفاده‌های پیشرفته‌تر، به این موارد مراجعه کنید:
>
> - **نمونهٔ Python**: `Workshop/samples/session01/chat_bootstrap.py` - شامل پاسخ‌های جریانی و مدیریت خطا
> - **دفترچهٔ Jupyter**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - نسخهٔ تعاملی همراه با توضیحات مفصل

#### آزمایش برنامهٔ گفت‌وگو

```powershell
# The SDK initializes Foundry Local and loads the catalog model.
# Just run your chat application
python my_first_chat.py
```

روش جایگزین: مستقیماً از نمونه‌های ارائه‌شده استفاده کنید

```powershell
# Try the complete sample with streaming support
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
```

یا دفترچهٔ تعاملی را بررسی کنید
دفترچه‌های کارگاه را باز کنید/notebooks/session01_chat_bootstrap.ipynb در VS Code

این گفت‌وگوهای نمونه را امتحان کنید:

- «Microsoft Foundry Local چیست؟»
- «سه مزیت اجرای محلی مدل‌های هوش مصنوعی را فهرست کن»
- «کمکم کن هوش مصنوعی لبه‌ای را درک کنم»

## آنچه انجام دادید

تبریک! شما با موفقیت:

1. ✅ **Foundry Local را نصب کردید** و از کارکرد آن مطمئن شدید
2. ✅ **نخستین مدل هوش مصنوعی خود را اجرا کردید** (qwen3-0.6b) به‌صورت محلی
3. ✅ **مدل‌های مختلف را آزمایش کردید** از طریق خط فرمان
4. ✅ **یک برنامهٔ گفت‌وگو ساختید** که به هوش مصنوعی محلی شما متصل می‌شود
5. ✅ **استنتاج هوش مصنوعی محلی را تجربه کردید** بدون وابستگی به فضای ابری

## درک اتفاقات

### استنتاج هوش مصنوعی محلی

- مدل‌های هوش مصنوعی شما کاملاً روی رایانهٔ خودتان اجرا می‌شوند
- هیچ داده‌ای به فضای ابری فرستاده نمی‌شود
- پاسخ‌ها به‌صورت محلی و با استفاده از CPU شما تولید می‌شوند/GPU
- حریم خصوصی و امنیت حفظ می‌شوند

### مدیریت مدل

- `foundry run` مدل‌ها را بارگیری و اجرا می‌کند
- **Foundry Local SDK 2.5.0** مدیر، سرویس وب اختیاری و مدل فهرست را راه‌اندازی می‌کند
- مدل‌ها برای استفاده‌های بعدی به‌صورت محلی ذخیره می‌شوند
- می‌توان چندین مدل را بارگیری کرد، اما معمولاً در هر زمان فقط یکی اجرا می‌شود
- سرویس به‌طور خودکار چرخهٔ عمر مدل را مدیریت می‌کند

### روش‌های SDK در برابر CLI

- **روش CLI**: مدیریت دستی مدل با استفاده از `foundry run <model>`
- **روش SDK**: راه‌اندازی `FoundryLocalManager` با `Configuration`، سپس بارگیری/و بارگذاری یک مدل از فهرست
- **پیشنهاد**: برای برنامه‌ها از SDK و برای آزمایش و بررسی از CLI استفاده کنید

## مرجع فرمان‌های رایج

### فرمان‌های ضروری CLI

```powershell
# Installation & Setup
foundry --version              # Check installation
foundry --help                 # View all commands

# Model Management
foundry model list             # List available models
foundry run <model>      # Download and start a model
foundry complete <model> "text"  # One-shot prompt
foundry cache list             # Show downloaded models

# Service Management
foundry server status         # Check if service is running
foundry server start          # Start the service manually
foundry server stop           # Stop the service
```

### مدل‌های پیشنهادی

- **qwen3-0.6b**: مدل آغازین کوچک با قابلیت اجرا روی CPU
- **phi-4-mini**: مدل بزرگ‌تر با کاربرد عمومی
- **qwen2.5-0.5b**: سریع‌ترین استنتاج، با کمترین میزان استفاده از حافظه
- **gpt-oss-20b**: پاسخ‌های باکیفیت‌تر؛ به منابع بیشتری نیاز دارد
- **qwen2.5-coder-0.5b**: بهینه‌شده برای برنامه‌نویسی و وظایف کدنویسی

## عیب‌یابی

### «فرمان Foundry پیدا نشد»

**راه‌حل:**

```powershell
# Restart your terminal after installation
# Or manually add to PATH (Windows)
$env:PATH += ";C:\Program Files\Microsoft\FoundryLocal"
```

### «بارگیری مدل ناموفق بود»

**راه‌حل:**

```powershell
# Check available system memory
foundry server status

# Try a smaller model first
foundry run qwen3-0.6b

# Check disk space for model downloads
# Models are stored in: %USERPROFILE%\.foundry\models (Windows)
```

### «اتصال به localhost رد شد»

**راه‌حل:**

```powershell
# Check if service is running
foundry server status

# Start service if needed
foundry server start

# Use the URL and port shown by `foundry server status`.
```

## مراحل بعدی

### اقدام‌های بعدی فوری

1. **آزمایش کنید** مدل‌ها و اعلان‌های مختلف را
2. **تغییر دهید** برنامهٔ گفت‌وگوی خود را تا مدل‌های مختلف را امتحان کنید
3. **ایجاد کنید** اعلان‌های خودتان را و پاسخ‌ها را آزمایش کنید
4. **بررسی کنید** جلسهٔ ۲: ساخت برنامه‌های RAG

### مسیر یادگیری پیشرفته

1. **جلسهٔ ۲**: ساخت راهکارهای هوش مصنوعی با RAG (تولید افزوده‌شده با بازیابی (Retrieval-Augmented Generation))
2. **جلسهٔ ۳**: مقایسهٔ مدل‌های متن‌باز گوناگون
3. **جلسهٔ ۴**: کار با مدل‌های پیشرفته و روز
4. **جلسهٔ ۵**: ساخت سامانه‌های هوش مصنوعی چندعاملی

## متغیرهای محیطی (اختیاری)

برای استفاده‌های پیشرفته‌تر، می‌توانید متغیرهای محیطی زیر را تنظیم کنید:

| متغیر | کاربرد | نمونه |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | مدل پیش‌فرض مورد استفاده | `qwen3-0.6b` |
| `FOUNDRY_LOCAL_ENDPOINT` | بازنویسی نشانی نقطهٔ پایانی | `http://localhost:<port>/v1` |

یک فایل `.env` در پوشهٔ پروژهٔ خود ایجاد کنید:
```
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
```

جایگزین کنید `<port>` با درگاهی که توسط `foundry server status`.

## منابع بیشتر

### مستندات

- [مرجع Foundry Local Python SDK](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/reference/reference-sdk?pivots=programming-language-python)
- [راهنمای نصب Foundry Local](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)
- [فهرست مدل‌ها](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/models)

### کد نمونه

- **نمونهٔ Python جلسهٔ ۰۱**: `Workshop/samples/session01/chat_bootstrap.py` - برنامهٔ کامل گفت‌وگو همراه با پاسخ‌دهی جریانی
- **دفترچهٔ جلسهٔ ۰۱**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - آموزش تعاملی
- [نمونهٔ ۰۱ ماژول ۰۸](../Module08/samples/01/README.md) - راه‌اندازی سریع گفت‌وگوی REST
- [نمونهٔ ۰۲ ماژول ۰۸](../Module08/samples/02/README.md) - یکپارچه‌سازی OpenAI SDK
- [نمونهٔ ۰۳ ماژول ۰۸](../Module08/samples/03/README.md) - کشف و ارزیابی عملکرد مدل‌ها

### انجمن

- [گفت‌وگوهای GitHub دربارهٔ Foundry Local](https://github.com/microsoft/Foundry-Local/discussions)
- [انجمن Azure AI](https://techcommunity.microsoft.com/category/artificialintelligence)

---

**مدت جلسه**: ۳۰ دقیقه کار عملی + ۱۵ دقیقه پرسش‌وپاسخ
**سطح دشواری**: مبتدی
**پیش‌نیازها**: Windows 11/macOS 11 یا جدیدتر، Python 3.11 یا جدیدتر، دسترسی مدیر

## سناریوی نمونهٔ کارگاه

### زمینهٔ دنیای واقعی

**سناریو**: یک تیم فناوری اطلاعات سازمانی باید استنتاج هوش مصنوعی روی دستگاه را برای پردازش بازخوردهای حساس کارکنان ارزیابی کند، بدون آنکه داده‌ها به سرویس‌های بیرونی فرستاده شوند.

**هدف شما**: نشان دهید که مدل‌های هوش مصنوعی محلی می‌توانند پاسخ‌های باکیفیتی با تأخیر کمتر از یک ثانیه ارائه دهند و در عین حال حریم خصوصی کامل داده‌ها را حفظ کنند.

### اعلان‌های آزمایشی

برای اعتبارسنجی راه‌اندازی خود از این اعلان‌ها استفاده کنید:

```json
[
    "List two benefits of local inference.",
    "Summarize why keeping data on device improves privacy.",
    "Give one trade-off when choosing a small model over a large model."
]
```

### معیارهای موفقیت

- ✅ همهٔ اعلان‌ها در کمتر از ۲ ثانیه پاسخ می‌گیرند
- ✅ هیچ داده‌ای از دستگاه محلی شما خارج نمی‌شود
- ✅ پاسخ‌ها مرتبط و مفید هستند
- ✅ برنامهٔ گفت‌وگوی شما روان کار می‌کند

این اعتبارسنجی اطمینان می‌دهد که راه‌اندازی Foundry Local شما برای کارگاه‌های پیشرفتهٔ جلسات ۲ تا ۶ آماده است.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->