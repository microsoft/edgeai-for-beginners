# ماژول ۰۸: کار عملی با Microsoft Foundry Local؛ مجموعه‌ابزار کامل توسعه‌دهندگان

## نمای کلی

[Microsoft Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) نسل بعدی توسعهٔ هوش مصنوعی در لبه را ارائه می‌کند و ابزارهای قدرتمندی در اختیار توسعه‌دهندگان می‌گذارد تا برنامه‌های هوش مصنوعی را به‌صورت محلی بسازند، مستقر کنند و مقیاس‌پذیر سازند، و در عین حال یکپارچگی بی‌وقفه با Azure AI Foundry را حفظ کنند. این ماژول Foundry Local را از نصب تا توسعهٔ پیشرفتهٔ عامل‌ها به‌طور جامع پوشش می‌دهد.

**فناوری‌های کلیدی:**
- CLI و SDK مربوط به Microsoft Foundry Local
- یکپارچه‌سازی Azure AI Foundry
- استنتاج مدل روی دستگاه
- ذخیره‌سازی محلی مدل‌ها و بهینه‌سازی
- معماری‌های مبتنی بر عامل

## اهداف یادگیری

با تکمیل این ماژول، شما قادر خواهید بود:

- **تسلط بر Foundry Local**: نصب، پیکربندی و بهینه‌سازی برای توسعه در Windows 11
- **استقرار مدل‌های گوناگون**: اجرای محلی مدل‌های phi، qwen، deepseek و GPT با فرمان‌های CLI
- **ساخت راهکارهای آمادهٔ تولید**: ایجاد برنامه‌های هوش مصنوعی با مهندسی پیشرفتهٔ پرامپت و یکپارچه‌سازی داده
- **بهره‌گیری از زیست‌بوم متن‌باز**: یکپارچه‌سازی مدل‌های Hugging Face و مشارکت‌های جامعه
- **توسعهٔ عامل‌های هوش مصنوعی**: ساخت عامل‌های هوشمند با قابلیت‌های مبتنی‌سازی و هماهنگ‌سازی
- **پیاده‌سازی الگوهای سازمانی**: ایجاد راهکارهای هوش مصنوعی ماژولار و مقیاس‌پذیر برای استقرار در محیط تولید

## ساختار جلسه‌ها

### [۱: شروع کار با Foundry Local](./01.FoundryLocalSetup.md)
**تمرکز**: نصب، راه‌اندازی CLI، استقرار مدل و بهینه‌سازی سخت‌افزار

**موضوعات کلیدی**: نصب کامل • فرمان‌های CLI • ذخیره‌سازی مدل‌ها • شتاب‌دهی سخت‌افزاری • استقرار چندمدلی

**نمونه**: [شروع سریع گفت‌وگوی REST](./samples/01/README.md) • [یکپارچه‌سازی OpenAI SDK](./samples/02/README.md) • [کشف و محک‌زنی مدل‌ها](./samples/03/README.md)

**مدت**: ۲ تا ۳ ساعت | **سطح**: مبتدی

---

### [۲: ساخت راهکارهای هوش مصنوعی با Azure AI Foundry](./02.AzureAIFoundryIntegration.md)
**تمرکز**: مهندسی پیشرفتهٔ پرامپت، یکپارچه‌سازی داده و اتصال ابری

**موضوعات کلیدی**: مهندسی پرامپت • یکپارچه‌سازی داده • گردش‌کارهای Azure • بهینه‌سازی کارایی • پایش

**نمونه**: [برنامهٔ RAG با Chainlit](./samples/04/README.md)

**مدت**: ۲ تا ۳ ساعت | **سطح**: متوسط

---

### [۳: مدل‌های متن‌باز در Foundry Local](./03.OpenSourceModels.md)
**تمرکز**: یکپارچه‌سازی Hugging Face، راهبردهای BYOM و مدل‌های جامعه

**موضوعات کلیدی**: یکپارچه‌سازی Hugging Face • آوردن مدل خودتان • نکته‌های مجموعهٔ Model Mondays • مشارکت‌های جامعه • انتخاب مدل

**نمونه**: [هماهنگ‌سازی چندعاملی](./samples/05/README.md)

**مدت**: ۲ تا ۳ ساعت | **سطح**: متوسط

---

### [۴: بررسی مدل‌های پیشرفته](./04.CuttingEdgeModels.md)
**تمرکز**: مقایسهٔ LLMها با SLMها، پیاده‌سازی EdgeAI و نمایش‌های پیشرفته

**موضوعات کلیدی**: مقایسهٔ مدل‌ها • استنتاج در لبه در برابر ابر • Phi به‌همراه ONNX Runtime • برنامهٔ RAG با Chainlit • بهینه‌سازی WebGPU

**نمونه**: [مسیریاب مدل‌ها به‌عنوان ابزار](./samples/06/README.md)

**مدت**: ۳ تا ۴ ساعت | **سطح**: پیشرفته

---

### [۵: ساخت سریع عامل‌های مجهز به هوش مصنوعی](./05.AIPoweredAgents.md)
**تمرکز**: معماری عامل‌ها، پرامپت‌های سیستمی، مبتنی‌سازی و هماهنگ‌سازی

**موضوعات کلیدی**: الگوهای طراحی عامل • مهندسی پرامپت سیستمی • فنون مبتنی‌سازی • سامانه‌های چندعاملی • استقرار در محیط تولید

**نمونه**: [هماهنگ‌سازی چندعاملی](./samples/05/README.md) • [سامانهٔ چندعاملی پیشرفته](./samples/09/README.md)

**مدت**: ۳ تا ۴ ساعت | **سطح**: پیشرفته

---

### [۶: Foundry Local - مدل‌ها به‌عنوان ابزار](./06.ModelsAsTools.md)
**تمرکز**: راهکارهای هوش مصنوعی ماژولار، مقیاس‌دهی سازمانی و الگوهای محیط تولید

**موضوعات کلیدی**: مدل‌ها به‌عنوان ابزار • استقرار روی دستگاه • SDK/یکپارچه‌سازی API • معماری‌های سازمانی • راهبردهای مقیاس‌دهی

**نمونه**: [مسیریاب مدل‌ها به‌عنوان ابزار](./samples/06/README.md) • [چارچوب Foundry Tools](./samples/10/README.md)

**مدت**: ۳ تا ۴ ساعت | **سطح**: متخصص

---

### [۷: الگوهای یکپارچه‌سازی مستقیم API](./samples/07/README.md)
**تمرکز**: یکپارچه‌سازی مستقیم با REST API و بدون وابستگی به SDK برای بیشترین میزان کنترل

**موضوعات کلیدی**: پیاده‌سازی کلاینت HTTP • احراز هویت سفارشی • پایش سلامت مدل • پاسخ‌های جریانی • مدیریت خطا در محیط تولید

**نمونه**: [کلاینت مستقیم API](./samples/07/README.md)

**مدت**: ۲ تا ۳ ساعت | **سطح**: متوسط

---

### [۸: برنامهٔ گفت‌وگوی بومی Windows 11](./samples/08/README.md)
**تمرکز**: ساخت برنامه‌های گفت‌وگوی بومی و مدرن با یکپارچه‌سازی Foundry Local

**موضوعات کلیدی**: توسعه با Electron • سامانهٔ طراحی Fluent • یکپارچه‌سازی بومی Windows • پخش جریانی بلادرنگ • طراحی رابط گفت‌وگو

**نمونه**: [برنامهٔ گفت‌وگوی Windows 11](./samples/08/README.md)

**مدت**: ۳ تا ۴ ساعت | **سطح**: پیشرفته

---

### [۹: هماهنگ‌سازی پیشرفتهٔ چندعاملی](./samples/09/README.md)
**تمرکز**: هماهنگی پیچیدهٔ عامل‌ها، واگذاری وظایف تخصصی و گردش‌کارهای مشارکتی هوش مصنوعی

**موضوعات کلیدی**: هماهنگی هوشمند عامل‌ها • الگوهای فراخوانی تابع • ارتباط میان عامل‌ها • هماهنگ‌سازی گردش‌کار • سازوکارهای تضمین کیفیت

**نمونه**: [سامانهٔ چندعاملی پیشرفته](./samples/09/README.md)

**مدت**: ۴ تا ۵ ساعت | **سطح**: متخصص

---

### [۱۰: Foundry Local به‌عنوان چارچوب ابزارها](./samples/10/README.md)
**تمرکز**: معماری ابزارمحور برای یکپارچه‌سازی Foundry Local در برنامه‌ها و چارچوب‌های موجود

**موضوعات کلیدی**: یکپارچه‌سازی LangChain • توابع Semantic Kernel • چارچوب‌های REST API • ابزارهای CLI • یکپارچه‌سازی Jupyter • الگوهای استقرار در محیط تولید

**نمونه**: [چارچوب Foundry Tools](./samples/10/README.md)

**مدت**: ۴ تا ۵ ساعت | **سطح**: متخصص

## پیش‌نیازها

Foundry Local به‌طور پیش‌فرض یک درگاه پویا اختصاص می‌دهد. نمونه‌های Python که از v2
SDK استفاده می‌کنند، سرویس HTTP اختیاری را راه‌اندازی کرده و نشانی اینترنتی آن را از `manager.urls`می‌خوانند؛ کلاینت‌های خارجی
ممکن است به درگاهی نیاز داشته باشند که در `foundry server status`.

### نیازمندی‌های سیستم
- **سیستم‌عامل**: Windows 11 (نسخهٔ 22H2 یا جدیدتر)
- **حافظه**: ۱۶ گیگابایت RAM (برای مدل‌های بزرگ‌تر، ۳۲ گیگابایت توصیه می‌شود)
- **فضای ذخیره‌سازی**: ۵۰ گیگابایت فضای خالی برای ذخیره‌سازی مدل‌ها
- **سخت‌افزار**: استفاده از دستگاه مجهز به NPU توصیه می‌شود (رایانهٔ Copilot+)، GPU اختیاری است
- **شبکه**: اینترنت پرسرعت برای دریافت اولیهٔ مدل‌ها

### محیط توسعه
- Visual Studio Code به‌همراه افزونهٔ AI Toolkit
- Python 3.11–3.13 و pip (سازگار با فایل requirements مشترک Module08)
- Git برای کنترل نسخه
- PowerShell یا Command Prompt
- Azure CLI (برای یکپارچه‌سازی ابری اختیاری است)

### پیش‌نیازهای دانشی
- درک مقدماتی از هوش مصنوعی/مفاهیم ML
- آشنایی با خط فرمان
- مبانی برنامه‌نویسی Python
- مفاهیم REST API
- دانش مقدماتی دربارهٔ پرامپت‌نویسی و استنتاج مدل

## زمان‌بندی ماژول

**برآورد کل زمان بخش‌ها**: با جمع‌کردن برآورد زمان هر ده بخش، ۲۸ تا ۳۸ ساعت می‌شود. چند بخش از نمونه‌های یکسان استفاده می‌کنند؛ بنابراین این مجموع نشان‌دهندهٔ زمان لازم برای تکمیل یک‌بارهٔ هر نمونهٔ منحصربه‌فرد نیست.

| جلسه | حوزهٔ تمرکز | نمونه‌ها | زمان | پیچیدگی |
|---------|------------|---------|------|------------|
|  1 | راه‌اندازی و مبانی | 01, 02, 03 | ۲ تا ۳ ساعت | مبتدی |
|  2 | راهکارهای هوش مصنوعی | 04 | ۲ تا ۳ ساعت | متوسط |
|  3 | متن‌باز | 05 | ۲ تا ۳ ساعت | متوسط |
|  4 | مدل‌های پیشرفته | 06 | ۳ تا ۴ ساعت | پیشرفته |
|  5 | عامل‌های هوش مصنوعی | 05, 09 | ۳ تا ۴ ساعت | پیشرفته |
|  6 | ابزارهای سازمانی | 06, 10 | ۳ تا ۴ ساعت | متخصص |
|  7 | یکپارچه‌سازی مستقیم API | 07 | ۲ تا ۳ ساعت | متوسط |
|  8 | برنامهٔ گفت‌وگوی Windows 11 | 08 | ۳ تا ۴ ساعت | پیشرفته |
|  9 | چندعاملی پیشرفته | 09 | ۴ تا ۵ ساعت | متخصص |
| 10 | چارچوب ابزارها | 10 | ۴ تا ۵ ساعت | متخصص |

## منابع کلیدی

**مستندات رسمی:**
- [مخزن GitHub مربوط به Microsoft Foundry Local](https://github.com/microsoft/Foundry-Local) - کد منبع و نمونه‌های رسمی
- [مستندات Azure AI Foundry](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/) - راهنمای کامل راه‌اندازی و استفاده
- [مجموعهٔ Model Mondays](https://aka.ms/model-mondays) - معرفی هفتگی مدل‌ها و آموزش‌ها

**جامعه و پشتیبانی:**
- [انجمن‌های Foundry Local](https://github.com/microsoft/Foundry-Local/discussions) - پرسش‌وپاسخ جامعه و درخواست قابلیت‌ها
- [جامعهٔ توسعه‌دهندگان هوش مصنوعی Microsoft](https://techcommunity.microsoft.com/category/artificialintelligence) - آخرین اخبار و بهترین روش‌ها

## دستاوردهای یادگیری

پس از تکمیل این ماژول، توانایی‌های زیر را خواهید داشت:

### تسلط فنی
- **استقرار و مدیریت**: نصب‌های Foundry Local در محیط‌های توسعه و تولید
- **یکپارچه‌سازی مدل‌ها**: کار یکپارچه با خانواده‌های متنوع مدل از Microsoft، Hugging Face و منابع جامعه
- **ساخت برنامه‌ها**: ایجاد برنامه‌های هوش مصنوعی آمادهٔ تولید با قابلیت‌ها و بهینه‌سازی‌های پیشرفته
- **توسعهٔ عامل‌ها**: پیاده‌سازی عامل‌های پیشرفتهٔ هوش مصنوعی با مبتنی‌سازی، استدلال و یکپارچه‌سازی ابزارها

### درک راهبردی
- **تصمیم‌گیری معماری**: انتخاب آگاهانه میان استقرار محلی و ابری
- **بهینه‌سازی کارایی**: بهینه‌سازی کارایی استنتاج در پیکربندی‌های سخت‌افزاری گوناگون
- **مقیاس‌دهی سازمانی**: طراحی برنامه‌هایی که از نمونه‌های اولیهٔ محلی تا استقرارهای سازمانی مقیاس‌پذیر باشند
- **حریم خصوصی و امنیت**: پیاده‌سازی راهکارهای هوش مصنوعی حافظ حریم خصوصی با استنتاج محلی

### توانمندی‌های نوآوری
- **نمونه‌سازی سریع**: ساخت و آزمایش سریع ایده‌های برنامه‌های هوش مصنوعی با استفاده از هر ۱۰ الگوی نمونه
- **یکپارچگی با جامعه**: بهره‌گیری از مدل‌های متن‌باز و مشارکت در زیست‌بوم
- **الگوهای پیشرفته**: پیاده‌سازی الگوهای پیشرفتهٔ هوش مصنوعی، از جمله RAG، عامل‌ها و یکپارچه‌سازی ابزارها
- **تسلط بر چارچوب‌ها**: یکپارچه‌سازی در سطح تخصصی با LangChain، Semantic Kernel، Chainlit و Electron
- **استقرار در محیط تولید**: استقرار راهکارهای هوش مصنوعی مقیاس‌پذیر، از نمونه‌های اولیهٔ محلی تا سامانه‌های سازمانی
- **توسعهٔ آماده برای آینده**: ساخت برنامه‌های آماده برای فناوری‌ها و الگوهای نوظهور هوش مصنوعی

## شروع کار

1. **راه‌اندازی محیط**: اطمینان از استفاده از Windows 11 و سخت‌افزار پیشنهادی (به پیش‌نیازها مراجعه کنید)
2. **نصب Foundry Local**: برای نصب و پیکربندی کامل، جلسهٔ ۱ را دنبال کنید
3. **اجرای نمونهٔ ۰۱**: برای بررسی راه‌اندازی، با یکپارچه‌سازی پایهٔ REST API شروع کنید
4. **پیشروی در نمونه‌ها**: برای تسلط جامع، نمونه‌های ۰۱ تا ۱۰ را تکمیل کنید

## معیارهای موفقیت

پیشرفت خود را در هر ۱۰ نمونهٔ جامع دنبال کنید:

### سطح پایه (نمونه‌های ۰۱ تا ۰۳)
- [ ] نصب و پیکربندی موفق Foundry Local
- [ ] تکمیل یکپارچه‌سازی REST API (نمونهٔ ۰۱)
- [ ] پیاده‌سازی سازگاری با OpenAI SDK (نمونهٔ ۰۲)
- [ ] انجام کشف و محک‌زنی مدل‌ها (نمونهٔ ۰۳)

### سطح برنامه‌سازی (نمونه‌های ۰۴ تا ۰۶)
- [ ] استقرار و اجرای دست‌کم ۴ خانوادهٔ مختلف مدل
- [ ] ساخت یک برنامهٔ گفت‌وگوی RAG کاربردی (نمونهٔ ۰۴)
- [ ] ایجاد سامانهٔ هماهنگ‌سازی چندعاملی (نمونهٔ ۰۵)
- [ ] پیاده‌سازی مسیریابی هوشمند مدل‌ها (نمونهٔ ۰۶)

### سطح یکپارچه‌سازی پیشرفته (نمونه‌های ۰۷ تا ۱۰)
- [ ] ساخت کلاینت API آمادهٔ تولید (نمونهٔ ۰۷)
- [ ] توسعهٔ برنامهٔ گفت‌وگوی بومی Windows 11 (نمونهٔ ۰۸)
- [ ] پیاده‌سازی سامانهٔ چندعاملی پیشرفته (نمونهٔ ۰۹)
- [ ] ایجاد چارچوب جامع ابزارها (نمونهٔ ۱۰)

### شاخص‌های تسلط
- [ ] اجرای موفق همهٔ ۱۰ نمونه بدون خطا
- [ ] سفارشی‌سازی دست‌کم ۳ نمونه برای موارد استفادهٔ مشخص
- [ ] استقرار دست‌کم ۲ نمونه در محیط‌هایی مشابه محیط تولید
- [ ] مشارکت در بهبود یا گسترش کد نمونه‌ها
- [ ] یکپارچه‌سازی الگوهای Foundry Local در پروژه‌های شخصی و/حرفه‌ای

## راهنمای شروع سریع - هر ۱۰ نمونه

### راه‌اندازی محیط (موردنیاز برای همهٔ نمونه‌ها)

```powershell
# 1. Clone and navigate to Module08
cd Module08

# 2. Create Python virtual environment
py -m venv .venv
.\.venv\Scripts\activate

# 3. Install base dependencies
pip install -r requirements.txt

# 4. Install Foundry Local (if not already installed)
winget install Microsoft.FoundryLocal

# 5. Verify Foundry Local and its catalog
foundry --version
foundry model ls
```

### نمونه‌های پایهٔ اصلی (01-06)

**نمونهٔ ۰۱: شروع سریع گفت‌وگوی REST**
```powershell
# The SDK downloads/loads its catalog model and starts the optional HTTP service.
python samples/01/chat_quickstart.py
```

**نمونهٔ ۰۲: یکپارچه‌سازی OpenAI SDK**
```powershell
# Run SDK demo
python samples/02/sdk_quickstart.py
```

**نمونهٔ ۰۳: کشف و محک‌زنی مدل‌ها**
```powershell
# Run comprehensive model testing
samples/03/list_and_bench.cmd

# Or run individual components
foundry model ls
foundry run qwen2.5-0.5b
python Workshop/samples/session03/benchmark_oss_models.py
```

**نمونهٔ ۰۴: برنامهٔ RAG با Chainlit**
```powershell
# Start RAG chat application
chainlit run samples/04/app.py -w
# Opens browser at http://localhost:<port>
```

**نمونهٔ ۰۵: هماهنگ‌سازی چندعاملی**
```powershell
# Run agent coordinator demo
python -m samples.05.agents.coordinator

# Run specific agent examples
python samples/05/examples/specialists_demo.py
```

**نمونهٔ ۰۶: مسیریاب مدل‌ها به‌عنوان ابزار**
```powershell
# Optional catalog alias overrides
set GENERAL_MODEL=qwen3-0.6b
set CODE_MODEL=qwen2.5-0.5b

# Run intelligent router
python samples/06/router.py "Analyze this Python code for performance issues"
```

### نمونه‌های یکپارچه‌سازی پیشرفته (07-10)

**نمونهٔ ۰۷: کلاینت مستقیم API**
```powershell
# Navigate to sample directory
cd samples/07

# Install additional dependencies
pip install -r requirements.txt

# Run basic API examples
python examples/basic_usage.py

# Try streaming responses
python examples/streaming.py

# Test production patterns
python examples/production.py
```

**نمونهٔ ۰۸: برنامهٔ گفت‌وگوی Windows 11**
```powershell
# Navigate to sample directory
cd samples/08

# Install Node.js dependencies
npm install

# Start Electron application
npm start

# Or build for production
npm run build
```

**نمونهٔ ۰۹: سامانهٔ چندعاملی پیشرفته**
```powershell
# Navigate to sample directory
cd samples/09

# Install agent system dependencies
pip install -r requirements.txt

# Run basic coordination example
python examples/basic_coordination.py

# Try complex workflow
python examples/complex_workflow.py

# Interactive agent demo
python examples/interactive_demo.py
```

**نمونه ۱۰: چارچوب Foundry Tools**
```powershell
# Navigate to sample directory
cd samples/10

# Install framework dependencies
pip install -r requirements.txt

# Run basic tools demo
python examples/basic_tools.py

# Start REST API server
python examples/rest_api_server.py
# API available at http://localhost:8080

# Try CLI application
python examples/cli_application.py --help

# Launch Jupyter notebook
jupyter notebook examples/jupyter_notebook.ipynb

# Test LangChain integration
python examples/langchain_demo.py
```

### عیب‌یابی مشکلات رایج

**خطاهای اتصال به Foundry Local**
```powershell
# Check service status
foundry model ls

# Restart if needed
foundry restart

# Verify endpoint accessibility
curl http://localhost:<port>/v1/models
```

**مشکلات بارگذاری مدل**
```powershell
# Inspect catalog aliases with `foundry model ls`; Python SDK samples download
# and load their selected models through their catalog model handles.
```

**مشکلات وابستگی‌ها**
```powershell
# Upgrade pip and reinstall
python -m pip install --upgrade pip
pip install -r requirements.txt --force-reinstall

# For Node.js samples
npm cache clean --force
npm install
```

## خلاصه

این ماژول نمایانگر پیشرفته‌ترین دستاوردهای توسعه هوش مصنوعی لبه‌ای است و ابزارهای سازمانی مایکروسافت را با انعطاف‌پذیری و نوآوری اکوسیستم متن‌باز ترکیب می‌کند. با تسلط بر Foundry Local از طریق هر ۱۰ نمونه جامع، در خط مقدم توسعه برنامه‌های هوش مصنوعی قرار خواهید گرفت.

**مسیر یادگیری کامل:**
- **مبانی** (نمونه‌های ۰۱ تا ۰۳): یکپارچه‌سازی API و مدیریت مدل
- **برنامه‌ها** (نمونه‌های ۰۴ تا ۰۶): RAG، عامل‌ها و مسیریابی هوشمند 
- **پیشرفته** (نمونه‌های ۰۷ تا ۱۰): چارچوب‌های تولید و یکپارچه‌سازی سازمانی

برای یکپارچه‌سازی با Azure OpenAI (جلسه ۲)، برای اطلاع از متغیرهای محیطی لازم و تنظیمات نسخه API، فایل‌های README هر نمونه را ببینید.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->