# نمونه 04: ساخت برنامه‌های گفت‌وگوی تولیدی با Chainlit

نمونه‌ای جامع که چندین رویکرد برای ساخت برنامه‌های گفت‌وگوی آمادهٔ تولید با استفاده از Microsoft Foundry Local را نشان می‌دهد؛ با رابط‌های وب مدرن، پاسخ‌های جریانی و فناوری‌های پیشرفتهٔ مرورگر.

## شامل چه مواردی است

- **🚀 برنامهٔ گفت‌وگوی Chainlit** (`app.py`): برنامهٔ گفت‌وگوی آمادهٔ تولید با پاسخ‌دهی جریانی
- **🌐 دموی WebGPU** (`webgpu-demo/`): استنتاج هوش مصنوعی در مرورگر با شتاب‌دهی سخت‌افزاری
- **🎨 یکپارچه‌سازی Open WebUI** (`open-webui-guide.md`): رابط حرفه‌ای شبیه ChatGPT
- **📚 دفترچهٔ آموزشی** (`chainlit_app.ipynb`): مطالب آموزشی تعاملی

## شروع سریع

### ۱. برنامهٔ گفت‌وگوی Chainlit

```cmd
# Navigate to Module08 directory
cd Module08

# Start your model
foundry run phi-4-mini

# Run Chainlit app (using port 8080 to avoid conflicts)
chainlit run samples\04\app.py -w --port 8080
```

در این نشانی باز می‌شود: `http://localhost:8080`

### ۲. دموی مرورگری WebGPU

```cmd
# Navigate to WebGPU demo
cd Module08\samples\04\webgpu-demo

# Serve the demo
python -m http.server 5173
```

در این نشانی باز می‌شود: `http://localhost:5173`

### ۳. راه‌اندازی Open WebUI

```cmd
# Run Open WebUI with Docker
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

در این نشانی باز می‌شود: `http://localhost:3000`

## الگوهای معماری

### ماتریس تصمیم‌گیری محلی در برابر ابری

| سناریو | پیشنهاد | دلیل |
|----------|----------------|--------|
| **داده‌های حساس از نظر حریم خصوصی** | 🏠 محلی (Foundry) | داده‌ها هرگز از دستگاه خارج نمی‌شوند |
| **استدلال پیچیده** | ☁️ ابری (Azure OpenAI) | دسترسی به مدل‌های بزرگ‌تر |
| **گفت‌وگوی بلادرنگ** | 🏠 محلی (Foundry) | تأخیر کمتر و پاسخ‌های سریع‌تر |
| **تحلیل اسناد** | 🔄 ترکیبی | محلی برای استخراج، ابری برای تحلیل |
| **تولید کد** | 🏠 محلی (Foundry) | حریم خصوصی و مدل‌های تخصصی |
| **کارهای پژوهشی** | ☁️ ابری (Azure OpenAI) | نیاز به پایگاه دانش گسترده |

### مقایسهٔ فناوری‌ها

| فناوری | مورد استفاده | مزایا | معایب |
|------------|----------|------|------|
| **Chainlit** | توسعه‌دهندگان Python، نمونه‌سازی سریع | راه‌اندازی آسان، پشتیبانی از پاسخ‌دهی جریانی | فقط Python |
| **WebGPU** | بیشترین حریم خصوصی، سناریوهای آفلاین | بومی مرورگر، بدون نیاز به سرور | اندازهٔ مدل محدود |
| **Open WebUI** | استقرار تولیدی، تیم‌ها | رابط حرفه‌ای، مدیریت کاربران | نیازمند Docker |

## پیش‌نیازها

- **Foundry Local**: نصب‌شده و در حال اجرا ([بارگیری](https://aka.ms/foundry-local-installer))
- **Python**: نسخهٔ 3.11 تا 3.13 همراه با محیط مجازی
- **Chainlit**: نسخهٔ 2.12.0، نصب‌شده از `Module08/requirements.txt`
- **مدل**: یک مدل محلی سازگار، مانند `qwen3-0.6b`
- **مرورگر**: Chrome/Edge با پشتیبانی WebGPU برای دموها
- **Docker**: برای Open WebUI (اختیاری)

## نصب و راه‌اندازی

### ۱. راه‌اندازی محیط Python

```cmd
# Navigate to Module08 directory
cd Module08

# Create and activate virtual environment
py -m venv .venv
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### ۲. راه‌اندازی Foundry Local

```cmd
# Verify Foundry Local installation
foundry --version

# Start the service
foundry server start

# Load a model
foundry run phi-4-mini

# Verify model is running
foundry status
```

## برنامه‌های نمونه

### برنامهٔ گفت‌وگوی Chainlit

**ویژگی‌ها:**
- 🚀 **پاسخ‌دهی جریانی بلادرنگ**: توکن‌ها هم‌زمان با تولید شدن نمایش داده می‌شوند
- 🛡️ **مدیریت خطای قدرتمند**: کاهش تدریجی عملکرد و بازیابی به‌شکلی مناسب
- 🎨 **رابط کاربری مدرن**: رابط گفت‌وگوی حرفه‌ای و آمادهٔ استفاده
- 🔧 **پیکربندی انعطاف‌پذیر**: متغیرهای محیطی و تشخیص خودکار
- 📱 **طراحی واکنش‌گرا**: روی دستگاه‌های رومیزی و تلفن همراه کار می‌کند

**شروع سریع:**
```cmd
# Run with default settings (recommended)
chainlit run samples\04\app.py -w --port 8080

# Use specific model
set MODEL=qwen2.5-7b
chainlit run samples\04\app.py -w --port 8080

# Manual endpoint configuration
set BASE_URL=http://localhost:<port>
set API_KEY=your-api-key
chainlit run samples\04\app.py -w --port 8080
```

### دموی مرورگری WebGPU

**ویژگی‌ها:**
- 🌐 **هوش مصنوعی بومی مرورگر**: بدون نیاز به سرور؛ کاملاً در مرورگر اجرا می‌شود
- ⚡ **شتاب‌دهی WebGPU**: شتاب‌دهی سخت‌افزاری در صورت امکان
- 🔒 **بیشترین حریم خصوصی**: هیچ داده‌ای هرگز از دستگاه شما خارج نمی‌شود
- 🎯 **بدون نیاز به نصب**: در هر مرورگر سازگار کار می‌کند
- 🔄 **بازگشت مناسب**: اگر WebGPU در دسترس نباشد، به CPU بازمی‌گردد

**اجرا:**
```cmd
cd samples\04\webgpu-demo
python -m http.server 5173
# Open http://localhost:5173
```

### یکپارچه‌سازی Open WebUI

**ویژگی‌ها:**
- 🎨 **رابطی شبیه ChatGPT**: رابط حرفه‌ای و آشنا
- 👥 **پشتیبانی از چند کاربر**: حساب‌های کاربری و سابقهٔ گفت‌وگوها
- 📁 **پردازش فایل**: بارگذاری و تحلیل اسناد
- 🔄 **تعویض مدل**: تعویض آسان میان مدل‌های مختلف
- 🐳 **استقرار Docker**: راه‌اندازی کانتینری آمادهٔ تولید

**راه‌اندازی سریع:**
```cmd
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## مرجع پیکربندی

### متغیرهای محیطی

| متغیر | توضیحات | پیش‌فرض | نمونه |
|----------|-------------|---------|----------|
| `MODEL` | نام مستعار مدل مورد استفاده | `phi-4-mini` | `qwen2.5-7b` |
| `BASE_URL` | نقطهٔ پایانی Foundry Local | تشخیص خودکار | `http://localhost:<port>` |
| `API_KEY` | کلید API (برای استفادهٔ محلی اختیاری است) | `""` | `your-api-key` |

## عیب‌یابی

### مشکلات رایج

**برنامهٔ Chainlit:**

1. **سرویس در دسترس نیست:**
   ```cmd
   # Check Foundry Local status
   foundry server status
   foundry status
   
   # Validate API endpoint; replace <port> with the value from `foundry server status`.
   curl http://localhost:<port>/v1/models
   ```

2. **تداخل درگاه‌ها:**
   ```cmd
   # Check what's using port 8080
   netstat -ano | findstr :8080
   
   # Use different port if needed
   chainlit run samples\04\app.py -w --port 3000
   ```

3. **مشکلات محیط Python:**
   ```cmd
   # Verify correct interpreter in VS Code
   # Ctrl+Shift+P → Python: Select Interpreter
   # Choose: Module08/.venv/Scripts/python.exe
   
   # Reinstall dependencies
   pip install -r requirements.txt
   ```

**دموی WebGPU:**

1. **WebGPU پشتیبانی نمی‌شود:**
   - به‌روزرسانی به Chrome/Edge 113 یا بالاتر
   - فعال‌سازی WebGPU: `chrome://flags/#enable-unsafe-webgpu`
   - بررسی وضعیت GPU: `chrome://gpu`
   - دِمو به‌طور خودکار به CPU بازمی‌گردد

2. **خطاهای بارگذاری مدل:**
   - برای بارگیری مدل، از اتصال اینترنت اطمینان حاصل کنید
   - برای خطاهای CORS، کنسول مرورگر را بررسی کنید
   - مطمئن شوید که از طریق HTTP ارائه می‌کنید (نه file://)

**Open WebUI:**

1. **اتصال رد شد:**
   ```cmd
   # Check Docker is running
   docker --version
   
   # Check container status
   docker ps | findstr open-webui
   
   # View container logs
   docker logs open-webui
   ```

2. **مدل‌ها نمایش داده نمی‌شوند:**
   ```cmd
   # Verify Foundry Local endpoint
   curl http://localhost:<port>/v1/models
   
   # Restart Open WebUI
   docker restart open-webui
   ```

### فهرست بررسی اعتبارسنجی

```cmd
# ✅ 1. Foundry Local Setup
foundry --version                    # Should show version
foundry server status               # Should show "running"
foundry model list                   # Should show loaded models
curl http://localhost:<port>/v1/models  # Should return JSON

# ✅ 2. Python Environment  
python --version                     # Should be 3.10+
pip list | findstr chainlit         # Should show chainlit package
pip list | findstr openai           # Should show openai package

# ✅ 3. Application Testing
chainlit run samples\04\app.py -w --port 8080  # Should open browser
# Test WebGPU demo at localhost:5173
# Test Open WebUI at localhost:3000
```

## استفادهٔ پیشرفته

### بهینه‌سازی عملکرد

**Chainlit:**
- برای بهبود عملکرد ادراک‌شده از پاسخ‌دهی جریانی استفاده کنید
- برای هم‌زمانی بالا، تجمیع اتصال‌ها را پیاده‌سازی کنید
- پاسخ‌های مدل را برای پرس‌وجوهای تکراری در حافظهٔ پنهان نگه دارید
- میزان استفاده از حافظه را در سابقه‌های گفت‌وگوی طولانی پایش کنید

**WebGPU:**
- برای بیشترین حریم خصوصی و سرعت از WebGPU استفاده کنید
- برای مدل‌های کوچک‌تر، کوانتیزه‌سازی مدل را پیاده‌سازی کنید
- برای پردازش پس‌زمینه از Web Workers استفاده کنید
- مدل‌های کامپایل‌شده را در فضای ذخیره‌سازی مرورگر نگه دارید

**Open WebUI:**
- برای سابقهٔ گفت‌وگو از حجم‌های پایدار استفاده کنید
- محدودیت منابع را برای کانتینر Docker پیکربندی کنید
- راهبردهای پشتیبان‌گیری از داده‌های کاربران را پیاده‌سازی کنید
- برای پایان‌دهی SSL، پراکسی معکوس راه‌اندازی کنید

### الگوهای یکپارچه‌سازی

**ترکیبی محلی/ابری:**
```python
# Route based on complexity and privacy requirements
async def intelligent_routing(prompt: str, metadata: dict):
    if metadata.get("contains_pii"):
        return await foundry_local_completion(prompt)  # Privacy-sensitive
    elif len(prompt.split()) > 200:
        return await azure_openai_completion(prompt)   # Complex reasoning
    else:
        return await foundry_local_completion(prompt)  # Default local
```

**خط لولهٔ چندوجهی:**
```python
# Combine different AI capabilities
async def analyze_document(file_path: str):
    # 1. OCR with WebGPU (browser-based)
    text = await webgpu_ocr(file_path)
    
    # 2. Analysis with Foundry Local (private)
    summary = await foundry_local_analyze(text)
    
    # 3. Enhancement with cloud (if needed)
    if summary.confidence < 0.8:
        summary = await azure_openai_enhance(summary)
    
    return summary
```

## استقرار تولیدی

### ملاحظات امنیتی

- **کلیدهای API**: از متغیرهای محیطی استفاده کنید و هرگز مقدار را در کد ثابت نکنید
- **شبکه**: در محیط تولید از HTTPS استفاده کنید و برای دسترسی تیمی، VPN را در نظر بگیرید
- **کنترل دسترسی**: احراز هویت را برای Open WebUI پیاده‌سازی کنید
- **حریم خصوصی داده‌ها**: بررسی کنید چه داده‌هایی محلی می‌مانند و چه داده‌هایی به فضای ابری می‌روند
- **به‌روزرسانی‌ها**: Foundry Local و کانتینرها را به‌روز نگه دارید

### پایش و نگه‌داری

- **بررسی‌های سلامت**: پایش نقطه‌های پایانی را پیاده‌سازی کنید
- **ثبت گزارش**: گزارش‌های همهٔ مؤلفه‌ها را متمرکز کنید
- **معیارها**: زمان پاسخ، نرخ خطا و میزان استفاده از منابع را ردیابی کنید
- **پشتیبان‌گیری**: از داده‌های گفت‌وگو و پیکربندی‌ها به‌طور منظم نسخهٔ پشتیبان تهیه کنید

## مراجع و منابع

### مستندات
- [مستندات Chainlit](https://docs.chainlit.io/) - راهنمای کامل چارچوب
- [مستندات Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) - مستندات رسمی Microsoft
- [ONNX Runtime Web](https://onnxruntime.ai/docs/get-started/with-javascript/web.html) - یکپارچه‌سازی WebGPU
- [مستندات Open WebUI](https://docs.openwebui.com/) - پیکربندی پیشرفته

### فایل‌های نمونه
- [`app.py`](../../../../../Module08/samples/04/app.py) - برنامهٔ تولیدی Chainlit
- [`chainlit_app.ipynb`](./chainlit_app.ipynb) - دفترچهٔ آموزشی
- [`webgpu-demo/`](../../../../../Module08/samples/04/webgpu-demo) - استنتاج هوش مصنوعی مبتنی بر مرورگر
- [`open-webui-guide.md`](./open-webui-guide.md) - راه‌اندازی کامل Open WebUI

### نمونه‌های مرتبط
- [مستندات جلسهٔ 4](../../04.CuttingEdgeModels.md) - راهنمای کامل جلسه
- [نمونه‌های Foundry Local](https://github.com/microsoft/foundry-local/tree/main/samples) - نمونه‌های رسمی

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->