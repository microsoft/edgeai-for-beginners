# دليل تكامل Open WebUI مع Foundry Local

يوضح هذا الدليل كيفية ربط Open WebUI بـ Microsoft Foundry Local للحصول على واجهة احترافية شبيهة بـ ChatGPT، تعمل بنماذج الذكاء الاصطناعي المحلية لديك.

## نظرة عامة

يوفر Open WebUI واجهة دردشة حديثة وسهلة الاستخدام، يمكنها الاتصال بأي واجهة API متوافقة مع OpenAI. وعند ربطها بـ Foundry Local، ستحصل على:

- **واجهة احترافية**: واجهة شبيهة بـ ChatGPT بتصميم حديث
- **خصوصية محلية**: تتم جميع عمليات المعالجة على جهازك
- **التبديل بين النماذج**: التبديل بسهولة بين نماذج محلية مختلفة
- **سجل المحادثات**: سجل محادثات وسياق محفوظان
- **تحميل الملفات**: إمكانات تحليل المستندات ومعالجة الملفات
- **شخصيات مخصصة**: مطالبات النظام وتخصيص الأدوار

## المتطلبات الأساسية

### البرامج المطلوبة

```cmd
# Verify Foundry Local installation
foundry --version

# Verify Docker installation
docker --version

# Start Foundry Local service
foundry server start
```

### تحميل نموذج

```cmd
# List available models
foundry model ls

# Load your preferred model
foundry run qwen3-0.6b

# Verify model is running
foundry model ls
```

## الإعداد السريع (موصى به)

### الخطوة 1: تشغيل Open WebUI باستخدام Docker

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

### الخطوة 2: الإعداد الأولي

1. **افتح المتصفح**: انتقل إلى `http://localhost:3000`
2. **إنشاء حساب**: إعداد مستخدم مسؤول (يصبح المستخدم الأول مسؤولًا)
3. **التحقق من الاتصال**: ينبغي أن تظهر النماذج تلقائيًا في القائمة المنسدلة

### الخطوة 3: اختبار الاتصال

1. اختر نموذجك من القائمة المنسدلة (مثلًا، «qwen3-0.6b»)
2. اكتب رسالة اختبار: «مرحبًا! هل يمكنك أن تعرّفنا بنفسك؟»
3. ينبغي أن ترى استجابة متدفقة من نموذجك المحلي

## الإعدادات المتقدمة

### متغيرات البيئة

| المتغير | الغرض | القيمة الافتراضية | مثال |
|----------|---------|---------|----------|
| `OPENAI_API_BASE_URL` | نقطة نهاية Foundry Local | - | `http://host.docker.internal:<port>/v1` |
| `OPENAI_API_KEY` | مفتاح API (مطلوب، لكنه لا يُستخدم محليًا) | - | `foundry-local-key` |
| `WEBUI_SECRET_KEY` | مفتاح تشفير الجلسة | يُنشأ تلقائيًا | `your-secret-key` |
| `ENABLE_SIGNUP` | السماح بتسجيل مستخدمين جدد | `True` | `False` |

### الإعداد اليدوي (بديل)

إذا لم تعمل متغيرات البيئة، فأجرِ الإعداد يدويًا:

1. **افتح الإعدادات**: انقر على الإعدادات (رمز الترس)
2. **انتقل إلى الاتصالات**: الإعدادات → الاتصالات → OpenAI
3. **ضبط تفاصيل API**:
   - عنوان URL الأساسي لـ API: `http://host.docker.internal:<port>/v1`
   - مفتاح API: `foundry-local-key` (يصلح أيٌّ من القيم)
4. **الحفظ والاختبار**: انقر على «حفظ»، ثم اختبر باستخدام نموذج

### تخزين البيانات الدائم

للاحتفاظ بالمحادثات والإعدادات:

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

## استكشاف الأخطاء وإصلاحها

### مشكلات الاتصال

**المشكلة**: "تم رفض الاتصال» أو لا تُحمَّل النماذج

**الحلول**:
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

### النموذج لا يظهر

**المشكلة**: لا يعرض Open WebUI أي نماذج في القائمة المنسدلة

**خطوات تصحيح الأخطاء**:
```cmd
# Check if model is loaded in Foundry Local
foundry model ls

# Test API response
curl -X GET http://localhost:<port>/v1/models \
  -H "Content-Type: application/json"

# Use the endpoint and port shown by `foundry server status`.
```

**الإصلاح**: تأكد من تحميل النموذج على نحو صحيح:
```cmd
# Restart the local server and load the model again
foundry server stop
foundry server start
foundry run qwen3-0.6b

# Wait for model to fully load, then refresh Open WebUI
```

### مشكلات شبكة Docker

**المشكلة**: `host.docker.internal` لا يُحلّ اسم المضيف

**حل Windows**:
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

**بديل**: اعثر على عنوان IP الخاص بجهازك:
```cmd
ipconfig | findstr IPv4
# Use your actual IP instead of host.docker.internal
# Example: http://<host>:<port>/v1; use the endpoint shown by `foundry server status`.
```

### مشكلات الأداء

**بطء الاستجابات**:
1. تحقق من أن النموذج يستخدم تسريع GPU: `foundry model ls`
2. تحقق من توفر موارد نظام كافية (ذاكرة RAM/ذاكرة GPU)
3. فكّر في استخدام نموذج أصغر للاختبار

**مشكلات الذاكرة**:
```cmd
# Check Docker container memory usage
docker stats open-webui

# Restart Docker if needed
docker restart open-webui
```

## دليل الاستخدام

### الدردشة الأساسية

1. **اختيار نموذج**: اختر من القائمة المنسدلة (تعرض نماذج Foundry Local)
2. **كتابة رسالة**: استخدم حقل إدخال النص في الأسفل
3. **إرسال**: اضغط على Enter أو انقر على زر الإرسال
4. **عرض الاستجابة**: شاهد الاستجابة المتدفقة في الوقت الفعلي

### الميزات المتقدمة

**تحميل ملف**:
1. انقر على رمز مشبك الورق
2. تحميل مستند (PDF وTXT وما إلى ذلك)
3. اطرح أسئلة حول المحتوى
4. سيحلل النموذج المستند ويجيب استنادًا إليه

**مطالبات نظام مخصصة**:
1. الإعدادات → التخصيص
2. تعيين مطالبة نظام مخصصة
3. إنشاء شخصية متسقة للذكاء الاصطناعي/والسلوك

**إدارة المحادثات**:
- **محادثة جديدة**: انقر على «+» لبدء محادثة جديدة
- **سجل المحادثات**: يمكنك الوصول إلى المحادثات السابقة من الشريط الجانبي
- **تصدير**: تنزيل سجل المحادثات كنص/JSON

**مقارنة النماذج**:
1. افتح عدة علامات تبويب في المتصفح لواجهة Open WebUI نفسها
2. اختر نماذج مختلفة في كل علامة تبويب
3. قارن الاستجابات للطلبات نفسها

### أنماط التكامل

**سير عمل التطوير**:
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

## النشر في بيئة الإنتاج

### إعداد آمن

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

### إعداد متعدد المستخدمين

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

### المراقبة وتسجيل السجلات

```cmd
# View real-time logs
docker logs -f open-webui

# Monitor container resources
docker stats open-webui

# Check container health
docker inspect open-webui | grep -i health
```

## التنظيف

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

## الخطوات التالية

### أفكار للتحسين

1. **نماذج مخصصة**: أضف نماذجك المضبوطة بدقة إلى Foundry Local
2. **تكامل API**: الاتصال بواجهات API خارجية عبر وظائف Open WebUI
3. **معالجة المستندات**: إعداد مسارات عمل RAG متقدمة
4. **متعدد الوسائط**: إعداد نماذج الرؤية لتحليل الصور

### اعتبارات التوسع

- **موازنة التحميل**: تشغيل عدة مثيلات من Foundry Local خلف وكيل عكسي
- **توجيه النماذج**: نماذج مختلفة لحالات استخدام مختلفة
- **إدارة الموارد**: تحسين ذاكرة GPU للمستخدمين المتزامنين
- **استراتيجية النسخ الاحتياطي**: نسخ احتياطي منتظم لبيانات المحادثات والإعدادات

## المراجع

- [وثائق Open WebUI](https://docs.openwebui.com/)
- [مستودع Open WebUI على GitHub](https://github.com/open-webui/open-webui)
- [وثائق Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [دليل تثبيت Docker](https://docs.docker.com/get-docker/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->