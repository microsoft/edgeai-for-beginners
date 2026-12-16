# راهنمای یکپارچه‌سازی Open WebUI و Foundry Local

این راهنما نشان می‌دهد چگونه Open WebUI را به Microsoft Foundry Local متصل کنید تا با مدل‌های هوش مصنوعی محلی خود، رابطی حرفه‌ای و مشابه ChatGPT داشته باشید.

## نمای کلی

Open WebUI رابط گفت‌وگوی مدرن و کاربرپسندی ارائه می‌دهد که می‌تواند به هر API سازگار با OpenAI متصل شود. با اتصال آن به Foundry Local، امکانات زیر را خواهید داشت:

- **رابط کاربری حرفه‌ای**: رابطی شبیه ChatGPT با طراحی مدرن
- **حریم خصوصی محلی**: تمام پردازش‌ها روی دستگاه شما انجام می‌شوند
- **تعویض مدل**: تعویض آسان میان مدل‌های محلی مختلف
- **تاریخچهٔ گفت‌وگو**: تاریخچه و بافت گفت‌وگو به‌صورت پایدار ذخیره می‌شوند
- **بارگذاری فایل**: قابلیت تحلیل اسناد و پردازش فایل
- **پرسوناهای سفارشی**: سفارشی‌سازی دستورهای سیستمی و نقش‌ها

## پیش‌نیازها

### نرم‌افزارهای موردنیاز

```cmd
# Verify Foundry Local installation
foundry --version

# Verify Docker installation
docker --version

# Start Foundry Local service
foundry server start
```

### بارگذاری یک مدل

```cmd
# List available models
foundry model ls

# Load your preferred model
foundry run qwen3-0.6b

# Verify model is running
foundry model ls
```

## راه‌اندازی سریع (پیشنهادی)

### مرحلهٔ ۱: اجرای Open WebUI با Docker

```cmd
# Pull the latest Open WebUI image
docker pull ghcr.io/open-webui/open-webui:main

# Run Open WebUI connected to Foundry Local
docker run -d \
  --name open-webui \
  -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  -v open-webui-data:/app/backend/data \
  ghcr.io/open-webui/open-webui:main
```

**Windows PowerShell:**
```powershell
docker run -d `
  --name open-webui `
  -p 3000:8080 `
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 `
  -e OPENAI_API_KEY=foundry-local-key `
  -v open-webui-data:/app/backend/data `
  ghcr.io/open-webui/open-webui:main
```

### مرحلهٔ ۲: راه‌اندازی اولیه

1. **مرورگر را باز کنید**: به این نشانی بروید `http://localhost:3000`
2. **ایجاد حساب کاربری**: کاربر مدیر را راه‌اندازی کنید (نخستین کاربر، مدیر می‌شود)
3. **اتصال را بررسی کنید**: مدل‌ها باید به‌طور خودکار در فهرست کشویی ظاهر شوند

### مرحلهٔ ۳: آزمایش اتصال

1. مدل خود را از فهرست کشویی انتخاب کنید (برای مثال، «qwen3-0.6b»)
2. یک پیام آزمایشی بنویسید: «سلام! می‌توانید خودتان را معرفی کنید؟»
3. باید پاسخی جریانی از مدل محلی خود ببینید

## پیکربندی پیشرفته

### متغیرهای محیطی

| متغیر | کاربرد | پیش‌فرض | مثال |
|----------|---------|---------|----------|
| `OPENAI_API_BASE_URL` | نقطهٔ پایانی Foundry Local | - | `http://host.docker.internal:<port>/v1` |
| `OPENAI_API_KEY` | کلید API (الزامی است، اما به‌صورت محلی استفاده نمی‌شود) | - | `foundry-local-key` |
| `WEBUI_SECRET_KEY` | کلید رمزگذاری نشست | به‌طور خودکار ایجاد می‌شود | `your-secret-key` |
| `ENABLE_SIGNUP` | اجازهٔ ثبت‌نام کاربران جدید | `True` | `False` |

### پیکربندی دستی (جایگزین)

اگر متغیرهای محیطی کار نکردند، به‌صورت دستی پیکربندی کنید:

1. **تنظیمات را باز کنید**: روی Settings کلیک کنید (نماد چرخ‌دنده)
2. **به Connections بروید**: Settings → Connections → OpenAI
3. **جزئیات API را تنظیم کنید**:
   - نشانی پایهٔ API: `http://host.docker.internal:<port>/v1`
   - کلید API: `foundry-local-key` (هر مقداری کار می‌کند)
4. **ذخیره و آزمایش**: روی «Save» کلیک کنید، سپس با یک مدل آزمایش کنید

### ذخیره‌سازی پایدار داده‌ها

برای ماندگار کردن گفت‌وگوها و تنظیمات:

```cmd
# Windows - Create data directory
mkdir %USERPROFILE%\openwebui-data

# Run with persistent storage
docker run -d \
  --name open-webui \
  -p 3000:8080 \
  -v "%USERPROFILE%\openwebui-data:/app/backend/data" \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## عیب‌یابی

### مشکلات اتصال

**مشکل**: "اتصال رد شد" یا مدل‌ها بارگیری نمی‌شوند

**راه‌حل‌ها**:
```cmd
# 1. Verify Foundry Local is running
foundry server status
foundry model ls

# 2. Test API endpoint directly
curl http://localhost:<port>/v1/models

# 3. Check Docker container logs
docker logs open-webui

# 4. Restart Open WebUI container
docker restart open-webui
```

### مدل نمایش داده نمی‌شود

**مشکل**: در Open WebUI هیچ مدلی در فهرست کشویی نمایش داده نمی‌شود

**مراحل اشکال‌زدایی**:
```cmd
# Check if model is loaded in Foundry Local
foundry model ls

# Test API response
curl -X GET http://localhost:<port>/v1/models \
  -H "Content-Type: application/json"

# Use the endpoint and port shown by `foundry server status`.
```

**رفع مشکل**: مطمئن شوید مدل به‌درستی بارگذاری شده است:
```cmd
# Restart the local server and load the model again
foundry server stop
foundry server start
foundry run qwen3-0.6b

# Wait for model to fully load, then refresh Open WebUI
```

### مشکلات شبکهٔ Docker

**مشکل**: `host.docker.internal` قابل resolve شدن نیست

**راه‌حل در Windows**:
```cmd
# Use localhost alternative (may need admin privileges)
docker run -d \
  --name open-webui \
  -p 3000:8080 \
  --add-host=host.docker.internal:host-gateway \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

**جایگزین**: نشانی IP دستگاه خود را پیدا کنید:
```cmd
ipconfig | findstr IPv4
# Use your actual IP instead of host.docker.internal
# Example: http://<host>:<port>/v1; use the endpoint shown by `foundry server status`.
```

### مشکلات کارایی

**پاسخ‌گویی کند**:
1. بررسی کنید که مدل از شتاب‌دهی GPU استفاده می‌کند: `foundry model ls`
2. از کافی بودن منابع سیستم مطمئن شوید (حافظهٔ RAM/حافظهٔ GPU)
3. برای آزمایش، استفاده از مدل کوچک‌تری را در نظر بگیرید

**مشکلات حافظه**:
```cmd
# Check Docker container memory usage
docker stats open-webui

# Restart Docker if needed
docker restart open-webui
```

## راهنمای استفاده

### گفت‌وگوی پایه

1. **انتخاب مدل**: از فهرست کشویی انتخاب کنید (مدل‌های Foundry Local را نشان می‌دهد)
2. **نوشتن پیام**: از کادر ورودی متن در پایین استفاده کنید
3. **ارسال**: Enter را فشار دهید یا روی دکمهٔ Send کلیک کنید
4. **مشاهدهٔ پاسخ**: پاسخ جریانی را به‌صورت زنده ببینید

### قابلیت‌های پیشرفته

**بارگذاری فایل**:
1. روی نماد گیرهٔ کاغذ کلیک کنید
2. سند را بارگذاری کنید (PDF، TXT و غیره)
3. دربارهٔ محتوای سند سؤال بپرسید
4. مدل سند را تحلیل می‌کند و بر اساس آن پاسخ می‌دهد

**دستورهای سیستمی سفارشی**:
1. Settings → Personalization
2. یک دستور سیستمی سفارشی تنظیم کنید
3. شخصیت یکنواختی برای هوش مصنوعی ایجاد می‌کند/رفتار

**مدیریت گفت‌وگو**:
- **گفت‌وگوی جدید**: برای شروع گفت‌وگویی تازه، روی «+» کلیک کنید
- **تاریخچهٔ گفت‌وگو**: از نوار کناری به گفت‌وگوهای قبلی دسترسی پیدا کنید
- **خروجی گرفتن**: تاریخچهٔ گفت‌وگو را به‌صورت متن بارگیری کنید/JSON

**مقایسهٔ مدل‌ها**:
1. چند زبانهٔ مرورگر را با یک Open WebUI باز کنید
2. در هر زبانه مدل متفاوتی انتخاب کنید
3. پاسخ‌ها را به پرسش‌های یکسان مقایسه کنید

### الگوهای یکپارچه‌سازی

**گردش کار توسعه**:
```cmd
# Terminal 1: Start Foundry Local with development model
foundry run qwen3-0.6b

# Terminal 2: Start Open WebUI for testing
docker run --rm -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=dev-key \
  ghcr.io/open-webui/open-webui:main

# Terminal 3: Test API directly for debugging
curl -X POST http://localhost:<port>/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model":"qwen3-0.6b","messages":[{"role":"user","content":"test"}]}'
```

## استقرار در محیط عملیاتی

### راه‌اندازی امن

```cmd
# Generate secure secret key
openssl rand -base64 32

# Production deployment with security
docker run -d \
  --name open-webui-prod \
  -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-prod \
  -e WEBUI_SECRET_KEY=your-secure-key-here \
  -e ENABLE_SIGNUP=False \
  -v /path/to/secure/storage:/app/backend/data \
  --restart unless-stopped \
  ghcr.io/open-webui/open-webui:main
```

### راه‌اندازی چندکاربره

```cmd
# Allow controlled user registration
docker run -d \
  --name open-webui-team \
  -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-team \
  -e ENABLE_SIGNUP=True \
  -e WEBUI_SECRET_KEY=team-secret-key \
  -v team-data:/app/backend/data \
  ghcr.io/open-webui/open-webui:main
```

### پایش و ثبت گزارش

```cmd
# View real-time logs
docker logs -f open-webui

# Monitor container resources
docker stats open-webui

# Check container health
docker inspect open-webui | grep -i health
```

## پاک‌سازی

```cmd
# Stop Open WebUI
docker stop open-webui

# Remove container
docker rm open-webui

# Remove data volume (WARNING: deletes all chats)
docker volume rm open-webui-data

# Remove image
docker rmi ghcr.io/open-webui/open-webui:main
```

## مراحل بعدی

### ایده‌هایی برای بهبود

1. **مدل‌های سفارشی**: مدل‌های تنظیم‌دقیق‌شدهٔ خود را به Foundry Local اضافه کنید
2. **یکپارچه‌سازی API**: از طریق توابع Open WebUI به APIهای خارجی متصل شوید
3. **پردازش اسناد**: خطوط لولهٔ پیشرفتهٔ RAG راه‌اندازی کنید
4. **چندوجهی**: مدل‌های بینایی را برای تحلیل تصویر پیکربندی کنید

### ملاحظات مقیاس‌پذیری

- **توزیع بار**: چند نمونهٔ Foundry Local پشت یک پراکسی معکوس
- **مسیریابی مدل**: مدل‌های متفاوت برای کاربردهای متفاوت
- **مدیریت منابع**: بهینه‌سازی حافظهٔ GPU برای کاربران هم‌زمان
- **راهبرد پشتیبان‌گیری**: تهیهٔ منظم نسخهٔ پشتیبان از داده‌های گفت‌وگو و پیکربندی‌ها

## منابع

- [مستندات Open WebUI](https://docs.openwebui.com/)
- [مخزن GitHub مربوط به Open WebUI](https://github.com/open-webui/open-webui)
- [مستندات Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [راهنمای نصب Docker](https://docs.docker.com/get-docker/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->