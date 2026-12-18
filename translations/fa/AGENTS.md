# AGENTS.md

> **راهنمای توسعه‌دهندگان برای مشارکت در EdgeAI for Beginners**
> 
> این سند اطلاعات جامعی برای توسعه‌دهندگان، عامل‌های هوش مصنوعی و مشارکت‌کنندگانی ارائه می‌دهد که با این مخزن کار می‌کنند. این اطلاعات شامل راه‌اندازی، گردش‌کارهای توسعه، آزمایش و بهترین روش‌هاست.
> 
> **آخرین به‌روزرسانی**: ۱۲ دسامبر ۲۰۲۶ | **نسخه سند**: 3.1

## فهرست مطالب

- [نمای کلی پروژه](#project-overview)
- [ساختار مخزن](#repository-structure)
- [پیش‌نیازها](#prerequisites)
- [دستورهای راه‌اندازی](#setup-commands)
- [گردش‌کار توسعه](#development-workflow)
- [دستورالعمل‌های آزمایش](#testing-instructions)
- [راهنمای سبک کدنویسی](#code-style-guidelines)
- [راهنمای درخواست ادغام](#pull-request-guidelines)
- [سامانه ترجمه](#translation-system)
- [یکپارچه‌سازی Foundry Local](#foundry-local-integration)
- [ساخت و استقرار](#build-and-deployment)
- [مسائل رایج و عیب‌یابی](#common-issues-and-troubleshooting)
- [منابع بیشتر](#additional-resources)
- [یادداشت‌های ویژه پروژه](#project-specific-notes)
- [دریافت راهنمایی](#getting-help)

## نمای کلی پروژه

EdgeAI for Beginners مخزنی آموزشی و جامع است که توسعه هوش مصنوعی لبه‌ای با مدل‌های زبانی کوچک را آموزش می‌دهد (SLMها). این دوره مبانی EdgeAI، استقرار مدل، روش‌های بهینه‌سازی و پیاده‌سازی‌های آماده برای محیط تولید را با استفاده از Microsoft Foundry Local و چارچوب‌های مختلف هوش مصنوعی پوشش می‌دهد.

**فناوری‌های کلیدی:**
- Python 3.8+ برای نمونه‌های عمومی؛ Python 3.11+ برای نمونه‌های Foundry Local SDK
- .NET C# (هوش مصنوعی/نمونه‌های ML)
- JavaScript/Node.js با Electron (برای برنامه‌های دسکتاپ)
- Microsoft Foundry Local SDK
- Microsoft Windows ML 
- VSCode AI Toolkit
- OpenAI SDK
- چارچوب‌های هوش مصنوعی: LangChain، Semantic Kernel، Chainlit
- بهینه‌سازی مدل: Llama.cpp، Microsoft Olive، OpenVINO، Apple MLX

**نوع مخزن:** مخزن محتوای آموزشی با ۸ ماژول و ۱۰ برنامه نمونه جامع

**معماری:** مسیر یادگیری چندماژوله با نمونه‌های عملی که الگوهای استقرار هوش مصنوعی لبه‌ای را نشان می‌دهند

## ساختار مخزن

```
edgeai-for-beginners/
├── introduction.md          # Course introduction and overview
├── Module01-07/            # Core educational modules (Markdown)
├── Module08/               # Foundry Local toolkit with 10 samples
│   ├── samples/01-06/     # Foundation samples (Python)
│   ├── samples/07/        # API client (Python)
│   ├── samples/08/        # Windows 11 chat app (Electron)
│   └── samples/09-10/     # Advanced multi-agent systems (Python)
├── Workshop/               # Hands-on workshop materials
│   ├── samples/           # Workshop Python samples with utilities
│   │   ├── session01/     # Chat bootstrap samples
│   │   ├── session02-06/  # Progressive workshop sessions
│   │   └── util/          # Workshop utility modules
│   ├── notebooks/         # Jupyter notebook tutorials
│   └── scripts/           # Validation and testing tools
├── translations/          # Multi-language translations (50+ languages)
├── translated_images/     # Localized images
└── imgs/                  # Course images and assets
```

## پیش‌نیازها

### ابزارهای موردنیاز

- **Python 3.11+** - برای نمونه‌های Foundry Local SDK 2.5.0؛ مثال‌های دیگر ممکن است پیش‌نیازهای خاص خود را داشته باشند
- **Node.js 16+** - برای برنامه نمونه Electron
- **Git** - برای کنترل نسخه
- **Microsoft Foundry Local** - برای اجرای محلی مدل‌های هوش مصنوعی

### ابزارهای پیشنهادی

- **Visual Studio Code** - به‌همراه افزونه‌های Python، Jupyter و Pylance
- **Windows Terminal** - برای تجربه بهتر کار با خط فرمان (کاربران Windows)
- **Docker** - برای توسعه مبتنی بر کانتینر (اختیاری)

### نیازمندی‌های سیستم

- **RAM**: حداقل 8GB؛ برای سناریوهای چندمدلی، 16GB یا بیشتر توصیه می‌شود
- **فضای ذخیره‌سازی**: بیش از 10GB فضای خالی برای مدل‌ها و وابستگی‌ها
- **سیستم‌عامل**: Windows 10/11، macOS 11+ یا Linux (Ubuntu 20.04+)
- **سخت‌افزار**: CPU با پشتیبانی از AVX2؛ GPU (CUDA، Qualcomm NPU) اختیاری، اما توصیه‌شده

### پیش‌نیازهای دانشی

- آشنایی مقدماتی با برنامه‌نویسی Python
- آشنایی با رابط‌های خط فرمان
- آشنایی با مفاهیم هوش مصنوعی/ML (برای توسعه نمونه‌ها)
- گردش‌کارهای Git و فرایندهای درخواست ادغام

## دستورهای راه‌اندازی

### راه‌اندازی مخزن

```bash
# Clone the repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners

# No build step required - this is primarily an educational content repository
```

### راه‌اندازی نمونه‌های Python (نمونه‌های Module08 و Workshop)

```bash
# Create and activate virtual environment
python -m venv .venv
# On Windows
.venv\Scripts\activate
# On macOS/Linux
source .venv/bin/activate

# Install Foundry Local SDK and dependencies
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"

# Install additional dependencies for Module08 samples
cd Module08
pip install -r requirements.txt

# Install Workshop dependencies
cd ../Workshop
pip install -r requirements.txt
```

### راه‌اندازی نمونه‌های Node.js (نمونه 08 - برنامه گفت‌وگوی Windows)

```bash
cd Module08/samples/08
npm install

# Start in development mode
npm run dev

# Build for production
npm run build

# Create installer
npm run dist
```

### راه‌اندازی Foundry Local

برای اجرای نمونه‌ها به Foundry Local نیاز است. آن را از مخزن رسمی دریافت و نصب کنید:

**نصب:**
- **Windows**: `winget install Microsoft.FoundryLocal`
- **macOS**: `brew tap microsoft/foundrylocal && brew install foundrylocal`
- **دستی**: دریافت از [صفحه انتشارها](https://github.com/microsoft/Foundry-Local/releases)

**شروع سریع:**
```bash
# Run a small model in the current Foundry Local catalog
foundry run qwen3-0.6b

# List available models
foundry model list

# Check service status
foundry server status
```

**یادداشت**: Foundry Local به‌طور خودکار بهترین گونه مدل را برای سخت‌افزار شما انتخاب می‌کند (GPU با CUDA، Qualcomm NPU یا CPU).

### وضعیت GA و راهنمای API

- Microsoft اعلام کرد Foundry Local به‌طور عمومی در دسترس است، اما نباید فرض کنید همه SDKها یا ابزارها چرخه عمر یکسانی دارند. در تاریخ 2026-12-13، جدیدترین بسته Python، `foundry-local-sdk` 2.5.0، در PyPI با وضعیت Alpha طبقه‌بندی شده است؛ بسته قدیمی‌تر 1.2.4 نیز Alpha طبقه‌بندی شده است. برای این نمونه‌ها از بسته تثبیت‌شده 2.5.0 استفاده کنید، اما API آن برای Python را تا زمانی که فراداده رسمی بسته نسخه‌ای با وضعیت GA را مشخص کند، Alpha توصیف کنید.
- رابط خط فرمان Foundry Local در Microsoft Learn در وضعیت Preview است. آخرین نسخه رابط خط فرمان `cli-preview-0.14.0`است؛ دستورالعمل‌های CLI را Preview توصیف کنید، نه GA.
- مثال‌های ابری Azure این دوره از API سازگار با OpenAI نسخه v1 سرویس Microsoft Foundry Models که به‌طور عمومی در دسترس است استفاده می‌کنند. نشانی پایه را روی `<resource-endpoint>/openai/v1/`تنظیم کنید؛ پارامتر تاریخ‌دار `api-version` را اضافه نکنید. این دوره در حال حاضر از `azure-ai-projects`استفاده نمی‌کند؛ بنابراین آن را به‌عنوان وابستگیِ بدون استفاده اضافه نکنید.
- حداقل نسخه کلاینت OpenAI برای Python در محیط‌های دوره `3.68.0`است. این حداقل نسخه را در فایل‌های requirements و سلول‌های نصب نوت‌بوک هماهنگ نگه دارید.

مراجع رسمی وضعیت:

- [اعلامیه GA برای Foundry Local](https://devblogs.microsoft.com/foundry/foundry-local-ga/)
- [Foundry Local Python SDK در PyPI](https://pypi.org/project/foundry-local-sdk/)
- [مرجع CLI برای Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
- [چرخه عمر API نسخه v1 سرویس Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [OpenAI Python SDK در PyPI](https://pypi.org/project/openai/)

## گردش‌کار توسعه

### توسعه محتوا

این مخزن عمدتاً شامل محتوای **آموزشی Markdown**. است. هنگام ایجاد تغییر:

1. فایل‌های `.md` مربوط به پوشه‌های ماژول مناسب را ویرایش کنید
2. از الگوهای قالب‌بندی موجود پیروی کنید
3. از دقیق و آزمایش‌شده بودن نمونه‌های کد اطمینان حاصل کنید
4. در صورت لزوم، محتوای ترجمه‌شده متناظر را به‌روزرسانی کنید (یا اجازه دهید خودکارسازی این کار را انجام دهد)

### توسعه برنامه نمونه

برای نمونه‌های Python در Module08 (نمونه‌های 01 تا 07 و 09 تا 10):
```bash
cd Module08
python samples/01/chat_quickstart.py "Test message"
```

برای نمونه‌های Python در Workshop:
```bash
cd Workshop/samples/session01
python chat_bootstrap.py "Test message"
```

برای نمونه Electron (نمونه 08):
```bash
cd Module08/samples/08
npm run dev  # Development with hot reload
```

### آزمایش برنامه‌های نمونه

نمونه‌های Python آزمون خودکاری ندارند، اما می‌توانید با اجرای آن‌ها اعتبارسنجی‌شان کنید:
```bash
# Test basic chat functionality
python samples/01/chat_quickstart.py "Hello"

# Test with specific model
set MODEL=phi-4-mini
python samples/02/openai_sdk_client.py
```

نمونه Electron زیرساخت آزمایش دارد:
```bash
cd Module08/samples/08
npm test           # Run unit tests
npm run test:e2e   # Run end-to-end tests
npm run lint       # Check code style
```

## دستورالعمل‌های آزمایش

### اعتبارسنجی محتوا

این مخزن از گردش‌کارهای خودکار ترجمه استفاده می‌کند. برای ترجمه‌ها نیازی به آزمایش دستی نیست.

**اعتبارسنجی دستی برای تغییرات محتوا:**
1. با پیش‌نمایش، نحوه نمایش Markdown را بررسی کنید `.md` فایل‌ها
2. مطمئن شوید همه پیوندها به مقصدهای معتبر اشاره می‌کنند
3. هر قطعه کدی را که در مستندات آمده است آزمایش کنید
4. بررسی کنید که تصاویر به‌درستی بارگذاری می‌شوند

### آزمایش برنامه نمونه

**نمونه‌های/Module08/08 (برنامه Electron) دارای مجموعه آزمون جامع است:**
```bash
cd Module08/samples/08

# Run all tests
npm test

# Run unit tests only
npm test -- --testPathPattern=unit

# Run integration tests
npm run test:integration

# Run E2E tests
npm run test:e2e

# Check test coverage
npm test -- --coverage
```

**نمونه‌های Python باید به‌صورت دستی آزمایش شوند:**
```bash
# Module08 samples
python samples/01/chat_quickstart.py "Test prompt"
python samples/04/chainlit_rag.py
python samples/09/multi_agent_system.py

# Workshop samples
cd Workshop/samples/session01
python chat_bootstrap.py "Test prompt"

# Use Workshop validation tools
cd Workshop/scripts
python validate_samples.py  # Validate syntax and imports
python test_samples.py      # Run smoke tests
```

## راهنمای سبک کدنویسی

### محتوای Markdown

- از سلسله‌مراتب یکسان برای عنوان‌ها استفاده کنید (# برای عنوان، ## برای بخش‌های اصلی، ### برای زیربخش‌ها)
- بلوک‌های کد را همراه با مشخص‌کننده زبان درج کنید: ```python, ```bash، ```javascript
- قالب‌بندی موجود برای جدول‌ها، فهرست‌ها و تأکیدها را رعایت کنید
- خطوط را خوانا نگه دارید (هدف‌گذاری کنید روی ~۸۰ تا ۱۰۰ نویسه، اما این مقدار الزامی نیست)
- برای ارجاع‌های داخلی از پیوندهای نسبی استفاده کنید

### سبک کدنویسی Python

- از قراردادهای PEP 8 پیروی کنید
- در صورت لزوم از type hint استفاده کنید
- برای توابع و کلاس‌ها docstring بنویسید
- از نام‌های معنادار برای متغیرها استفاده کنید
- توابع را متمرکز و مختصر نگه دارید

### سبک کدنویسی/JavaScript و Node.js

```bash
# Electron sample follows ESLint configuration
cd Module08/samples/08
npm run lint        # Check for style issues
npm run lint:fix    # Auto-fix style issues
npm run format      # Format with Prettier
```

**قراردادهای کلیدی:**
- پیکربندی ESLint در نمونه 08 ارائه شده است
- برای قالب‌بندی کد از Prettier استفاده کنید
- از دستور زبان مدرن ES6+ استفاده کنید
- از الگوهای موجود در کدبیس پیروی کنید

## راهنمای درخواست ادغام

### گردش‌کار مشارکت

1. **از مخزن فورک بگیرید** و یک شاخه جدید از `main`
2. **تغییرات خود را اعمال کنید** و از راهنمای سبک کدنویسی پیروی کنید
3. **به‌طور کامل آزمایش کنید** و از دستورالعمل‌های آزمایش بالا پیروی کنید
4. **با پیام‌های روشن commit کنید** و از قالب Conventional Commits پیروی کنید
5. **تغییرات را به فورک خود push کنید** و یک درخواست ادغام ایجاد کنید
6. **به بازخوردها پاسخ دهید** که نگه‌دارندگان هنگام بازبینی ارائه می‌کنند

### قرارداد نام‌گذاری شاخه‌ها

- `feature/<module>-<description>` - برای قابلیت‌ها یا محتوای جدید
- `fix/<module>-<description>` - برای رفع اشکال
- `docs/<description>` - برای بهبود مستندات
- `refactor/<description>` - برای بازآرایی کد

### قالب پیام commit

از [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(<scope>): <description>

[optional body]

[optional footer]
```

**پیروی کنید. نمونه‌ها:**
```
feat(Module08): add intent-based routing notebook
docs(AGENTS): update Foundry Local setup instructions
fix(samples/08): resolve Electron build issue
```

### قالب عنوان
```
[ModuleXX] Brief description of change
```
یا
```
[Module08/samples/XX] Description for sample changes
```

### آیین‌نامه رفتاری

همه مشارکت‌کنندگان باید از [آیین‌نامه رفتاری متن‌باز Microsoft](https://opensource.microsoft.com/codeofconduct/)پیروی کنند. لطفاً [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) را پیش از مشارکت مطالعه کنید.

### پیش از ارسال

**برای تغییرات محتوا:**
- پیش‌نمایش همه فایل‌های Markdown تغییریافته
- عملکرد پیوندها و تصاویر را بررسی کنید
- غلط‌های املایی و خطاهای دستوری را بررسی کنید

**برای تغییرات کد نمونه (نمونه‌های/Module08/08):**
```bash
npm run lint
npm test
```

**برای تغییرات نمونه‌های Python:**
- با موفقیت اجرا شدن نمونه را آزمایش کنید
- عملکرد مدیریت خطا را بررسی کنید
- سازگاری با Foundry Local را بررسی کنید

### فرایند بازبینی

- تغییرات محتوای آموزشی از نظر دقت و وضوح بازبینی می‌شوند
- عملکرد نمونه‌های کد آزمایش می‌شود
- به‌روزرسانی‌های ترجمه به‌طور خودکار توسط GitHub Actions انجام می‌شوند

## سامانه ترجمه

**مهم:** این مخزن از ترجمه خودکار با GitHub Actions استفاده می‌کند.

- ترجمه‌ها در پوشه `/translations/` قرار دارند (به بیش از ۵۰ زبان)
- به‌طور خودکار از طریق گردش‌کار `co-op-translator.yml` انجام می‌شوند
- **فایل‌های ترجمه را به‌صورت دستی ویرایش نکنید** - این فایل‌ها بازنویسی خواهند شد
- فقط فایل‌های منبع انگلیسی را در پوشه اصلی و پوشه‌های ماژول ویرایش کنید
- ترجمه‌ها هنگام push به شاخه `main` به‌طور خودکار تولید می‌شوند

## یکپارچه‌سازی Foundry Local

برای اجرای بیشتر نمونه‌های Module08 باید Microsoft Foundry Local در حال اجرا باشد.

### نصب و راه‌اندازی

**نصب Foundry Local:**
```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**نصب Python SDK:**
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### راه‌اندازی Foundry Local
```bash
# Start the runtime and run a small model from the current catalog
foundry run qwen3-0.6b

# Check service status
foundry server status

# List available models
foundry model list
```

### استفاده از SDK (Python)
```python
from foundry_local_sdk import (
    ChatSession,
    Configuration,
    FoundryLocalManager,
    MessageItem,
    Request,
    TextItem,
)

FoundryLocalManager.initialize(Configuration(app_name="EdgeAIForBeginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen3-0.6b")
if model is None:
    raise RuntimeError("The qwen3-0.6b alias is not available in this catalog.")
model.download()
model.load()

with ChatSession(model) as session:
    with Request().add_item(MessageItem.user("Hello!")) as request:
        with session.process_request(request) as response:
            for item in response:
                if isinstance(item, TextItem):
                    print(item.text)

model.unload()
manager.close()
```

### تأیید اجرای Foundry Local
```bash
# Service status and endpoint
foundry server status

# List loaded models (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models

# Note: Port is displayed when running 'foundry server status'
```

### متغیرهای محیطی برای نمونه‌ها

بیشتر نمونه‌ها از این متغیرهای محیطی استفاده می‌کنند:
```bash
# Foundry Local configuration
# Model alias used by the local samples
set MODEL=qwen3-0.6b
# The in-process SDK does not require an API key. HTTP samples may use a
# placeholder key when they explicitly start the optional local web service.
set API_KEY=none

# Optional HTTP endpoint (only for samples using the web service).
# Replace PORT with the port reported by the running service.
set BASE_URL=http://localhost:PORT

# Microsoft Foundry project clients use this endpoint with Microsoft Entra ID.
set FOUNDRY_PROJECT_ENDPOINT=https://your-resource.services.ai.azure.com/api/projects/your-project

# OpenAI-compatible Microsoft Foundry endpoints accept a key or bearer token.
set AZURE_INFERENCE_CREDENTIAL=your-key-or-token
```

**یادداشت**: Foundry Local SDK 2.5.0 به‌طور پیش‌فرض استنتاج را در همان فرایند اجرا می‌کند. نمونه‌هایی که از HTTP سازگار با OpenAI استفاده می‌کنند باید سرویس وب اختیاری را صریحاً راه‌اندازی و از نشانی گزارش‌شده آن استفاده کنند. نام‌های مستعار کاتالوگ و گونه‌های دردسترس به سخت‌افزار وابسته‌اند و ممکن است با گذشت زمان تغییر کنند. بسته Python در رده Alpha طبقه‌بندی شده است؛ CLI در وضعیت Preview است.

## ساخت و استقرار

### استقرار محتوا

این مخزن در درجه نخست مستندات است؛ برای محتوا نیازی به فرایند ساخت نیست.

### ساخت برنامه نمونه

**برنامه Electron (نمونه‌های/Module08/08):**
```bash
cd Module08/samples/08

# Development build
npm run dev

# Production build
npm run build

# Create Windows installer
npm run dist

# Create portable executable
npm run pack
```

**نمونه‌های Python:**
فرایند ساختی وجود ندارد؛ نمونه‌ها مستقیماً با مفسر Python اجرا می‌شوند.

## مسائل رایج و عیب‌یابی

> **نکته**: برای مشکلات و راه‌حل‌های شناخته‌شده، [مسائل GitHub](https://github.com/microsoft/edgeai-for-beginners/issues) را بررسی کنید.

### مسائل بحرانی (مسدودکننده)

#### Foundry Local در حال اجرا نیست
**مسئله:** نمونه‌ها با خطای اتصال مواجه می‌شوند

**راه‌حل:**
```bash
# Check if service is running
foundry server status

# Start service with a model
foundry run qwen3-0.6b

# Or explicitly start service
foundry server start

# List loaded models
foundry model list

# Verify via REST API (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models
```

### مسائل رایج (متوسط)

#### مشکلات محیط مجازی Python
**مسئله:** خطاهای واردکردن ماژول

**راه‌حل:**
```bash
# Ensure virtual environment is activated
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

#### مشکلات ساخت Electron
**مسئله:** خطاهای npm install یا ساخت

**راه‌حل:**
```bash
cd Module08/samples/08
# Clean install
npm run clean
rm -rf node_modules package-lock.json
npm install
```

### مشکلات گردش‌کار (جزئی)

#### تعارض در گردش‌کار ترجمه
**مسئله:** درخواست ادغام ترجمه با تغییرات شما تعارض دارد

**راه‌حل:**
- فقط فایل‌های منبع انگلیسی را ویرایش کنید
- بگذارید گردش‌کار خودکار ترجمه‌ها را مدیریت کند
- در صورت بروز تعارض، پس از ادغام ترجمه‌ها، `main` را در شاخه خود ادغام کنید

#### خطا در بارگیری مدل
**مسئله:** Foundry Local نمی‌تواند مدل‌ها را بارگیری کند

**راه‌حل:**
```bash
# Check internet connectivity
# Clear model cache and retry
foundry cache remove <model-alias>
foundry run <model-alias>

# Check available disk space (models can be 2-16GB)
# Verify firewall settings allow downloads
```

## منابع بیشتر

### مسیرهای یادگیری
- **مسیر مبتدی:** ماژول‌های 01 تا 02 (۷ تا ۹ ساعت)
- **مسیر متوسط:** ماژول‌های 03 تا 04 (۹ تا ۱۱ ساعت)
- **مسیر پیشرفته:** ماژول‌های 05 تا 07 (۱۲ تا ۱۵ ساعت)
- **مسیر تخصصی:** ماژول 08 (۸ تا ۱۰ ساعت)
- **کارگاه عملی:** محتوای کارگاه (۶ تا ۸ ساعت)

### محتوای کلیدی ماژول‌ها
- **Module01:** مبانی EdgeAI و نمونه‌های موردی دنیای واقعی
- **Module02:** مدل زبانی کوچک (SLM) خانواده‌ها و معماری‌ها
- **Module03:** راهبردهای استقرار محلی و ابری
- **Module04:** بهینه‌سازی مدل با چندین چارچوب (Llama.cpp، Microsoft Olive، OpenVINO، Qualcomm QNN، Apple MLX)
- **Module05:** عملیات SLMOps در محیط عملیاتی
- **Module06:** عامل‌های هوش مصنوعی و فراخوانی تابع
- **Module07:** پیاده‌سازی‌های ویژهٔ پلتفرم
- **Module08:** مجموعه‌ابزار Foundry Local با ۱۰ نمونهٔ جامع

### وابستگی‌های خارجی
- [Microsoft Foundry Local](https://github.com/microsoft/Foundry-Local) - محیط اجرای مدل هوش مصنوعی محلی با API سازگار با OpenAI
  - [مستندات](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
  - [کیت توسعهٔ نرم‌افزار Python نسخهٔ 2.5.0](https://github.com/microsoft/Foundry-Local/blob/releases/rel-2.5.0/sdk_v2/python/README.md)
  - [کیت توسعهٔ نرم‌افزار JavaScript](https://github.com/microsoft/Foundry-Local/tree/main/sdk/javascript)
- [Llama.cpp](https://github.com/ggml-org/llama.cpp) - چارچوب بهینه‌سازی
- [Microsoft Olive](https://microsoft.github.io/Olive/) - مجموعه‌ابزار بهینه‌سازی مدل
- [OpenVINO](https://docs.openvino.ai/) - مجموعه‌ابزار بهینه‌سازی Intel

## یادداشت‌های ویژهٔ پروژه

### برنامه‌های نمونهٔ Module08

مخزن شامل ۱۰ برنامهٔ نمونهٔ جامع است:

1. **01-آغاز سریع گفت‌وگوی REST** - یکپارچه‌سازی پایه با OpenAI SDK
2. **02-یکپارچه‌سازی OpenAI SDK** - قابلیت‌های پیشرفتهٔ SDK
3. **03-کشف و محک‌زنی مدل‌ها** - ابزارهای مقایسهٔ مدل
4. **04-برنامهٔ RAG با Chainlit** - تولید تقویت‌شده با بازیابی
5. **05-هماهنگ‌سازی چندعاملی** - هماهنگی پایهٔ عامل‌ها
6. **06-مسیریاب مدل‌ها به‌عنوان ابزار** - مسیریابی هوشمند مدل
7. **07-کارخواه مستقیم API** - یکپارچه‌سازی سطح پایین API
8. **08-برنامهٔ گفت‌وگو برای Windows 11** - برنامهٔ دسکتاپ بومی Electron
9. **09-سامانهٔ پیشرفتهٔ چندعاملی** - هماهنگ‌سازی پیچیدهٔ عامل‌ها
10. **10-چارچوب Foundry Tools** - LangChain/یکپارچه‌سازی Semantic Kernel

### برنامه‌های نمونهٔ کارگاه

کارگاه شامل ۶ جلسهٔ مرحله‌ای با پیاده‌سازی‌های عملی است:

1. **جلسهٔ ۰۱** - راه‌اندازی گفت‌وگو با یکپارچه‌سازی Foundry Local
2. **جلسهٔ ۰۲** - خط لولهٔ RAG و ارزیابی با RAGAS
3. **جلسهٔ ۰۳** - محک‌زنی مدل‌های متن‌باز
4. **جلسهٔ ۰۴** - مقایسه و انتخاب مدل
5. **جلسهٔ ۰۵** - سامانه‌های هماهنگ‌سازی چندعاملی
6. **جلسهٔ ۰۶** - مسیریابی مدل و مدیریت خط لوله

هر نمونه جنبه‌های مختلف توسعهٔ هوش مصنوعی لبه‌ای با Foundry Local را نشان می‌دهد.

### ملاحظات عملکرد

- مدل‌های کوچک زبانی (SLM) برای استقرار لبه‌ای بهینه شده‌اند (۲ تا ۱۶ گیگابایت RAM)
- استنتاج محلی زمان پاسخ ۵۰ تا ۵۰۰ میلی‌ثانیه‌ای فراهم می‌کند
- تکنیک‌های کوانتیزه‌سازی، با حفظ ۸۵٪ عملکرد، اندازه را ۷۵٪ کاهش می‌دهند
- قابلیت‌های گفت‌وگوی بلادرنگ با مدل‌های محلی

### امنیت و حریم خصوصی

- تمام پردازش‌ها به‌صورت محلی انجام می‌شوند؛ هیچ داده‌ای به فضای ابری ارسال نمی‌شود
- مناسب برای برنامه‌های حساس به حریم خصوصی (بهداشت و درمان، امور مالی)
- الزامات حاکمیت داده را برآورده می‌کند
- Foundry Local کاملاً روی سخت‌افزار محلی اجرا می‌شود

## دریافت راهنمایی

### مستندات

- **README اصلی**: [README.md](README.md) - نمای کلی مخزن و مسیرهای یادگیری
- **راهنمای مطالعه**: [STUDY_GUIDE.md](STUDY_GUIDE.md) - منابع یادگیری و زمان‌بندی
- **پشتیبانی**: [SUPPORT.md](SUPPORT.md) - نحوهٔ دریافت راهنمایی
- **امنیت**: [SECURITY.md](SECURITY.md) - گزارش مشکلات امنیتی

### پشتیبانی انجمن

- **مسائل GitHub**: [گزارش اشکال یا درخواست قابلیت](https://github.com/microsoft/edgeai-for-beginners/issues)
- **گفت‌وگوهای GitHub**: [پرسیدن سؤال و به‌اشتراک‌گذاری ایده‌ها](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **مسائل Foundry Local**: [مشکلات فنی مربوط به Foundry Local](https://github.com/microsoft/Foundry-Local/issues)

### تماس

- **نگه‌دارندگان**: مشاهدهٔ [CODEOWNERS](https://github.com/microsoft/edgeai-for-beginners/blob/main/.github/CODEOWNERS)
- **مشکلات امنیتی**: از فرایند افشای مسئولانه در [SECURITY.md](SECURITY.md)
- **پشتیبانی Microsoft**: برای پشتیبانی سازمانی، با خدمات مشتریان Microsoft تماس بگیرید

### منابع تکمیلی

- **Microsoft Learn**: [مسیرهای یادگیری هوش مصنوعی و یادگیری ماشین](https://learn.microsoft.com/training/browse/?products=ai-services)
- **مستندات Foundry Local**: [مستندات رسمی](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
- **نمونه‌های انجمن**: بررسی کنید [گفت‌وگوهای GitHub](https://github.com/microsoft/edgeai-for-beginners/discussions) برای مشارکت‌های انجمن

---

**این مخزن آموزشی بر یادگیری توسعهٔ هوش مصنوعی لبه‌ای تمرکز دارد. الگوی اصلی مشارکت، بهبود محتوای آموزشی و افزودن/و بهبود برنامه‌های نمونه‌ای است که مفاهیم هوش مصنوعی لبه‌ای را نشان می‌دهند.**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->