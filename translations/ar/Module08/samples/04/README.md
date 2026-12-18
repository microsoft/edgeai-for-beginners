# العينة 04: تطبيقات دردشة الإنتاج باستخدام Chainlit

عينة شاملة تعرض طرقًا متعددة لإنشاء تطبيقات دردشة جاهزة للإنتاج باستخدام Microsoft Foundry Local، مع واجهات ويب حديثة واستجابات متدفقة وتقنيات متطورة للمتصفح.

## ما تتضمنه العينة

- **🚀 تطبيق دردشة Chainlit** (`app.py`): تطبيق دردشة جاهز للإنتاج مع بث الاستجابات
- **🌐 عرض WebGPU التوضيحي** (`webgpu-demo/`): استدلال الذكاء الاصطناعي في المتصفح مع تسريع الأجهزة
- **🎨 تكامل Open WebUI** (`open-webui-guide.md`): واجهة احترافية شبيهة بـ ChatGPT
- **📚 دفتر ملاحظات تعليمي** (`chainlit_app.ipynb`): مواد تعليمية تفاعلية

## البدء السريع

### 1. تطبيق دردشة Chainlit

```cmd
# Navigate to Module08 directory
cd Module08

# Start your model
foundry run phi-4-mini

# Run Chainlit app (using port 8080 to avoid conflicts)
chainlit run samples\04\app.py -w --port 8080
```

يُفتح على: `http://localhost:8080`

### 2. عرض WebGPU التوضيحي في المتصفح

```cmd
# Navigate to WebGPU demo
cd Module08\samples\04\webgpu-demo

# Serve the demo
python -m http.server 5173
```

يُفتح على: `http://localhost:5173`

### 3. إعداد Open WebUI

```cmd
# Run Open WebUI with Docker
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

يُفتح على: `http://localhost:3000`

## أنماط البنية

### مصفوفة القرار: محلي أم سحابي

| السيناريو | التوصية | السبب |
|----------|----------------|--------|
| **البيانات الحساسة للخصوصية** | 🏠 محلي (Foundry) | لا تغادر البيانات الجهاز مطلقًا |
| **الاستدلال المعقد** | ☁️ سحابي (Azure OpenAI) | إمكانية الوصول إلى نماذج أكبر |
| **الدردشة الفورية** | 🏠 محلي (Foundry) | زمن استجابة أقل وإجابات أسرع |
| **تحليل المستندات** | 🔄 مختلط | محلي للاستخراج، وسحابي للتحليل |
| **إنشاء التعليمات البرمجية** | 🏠 محلي (Foundry) | الخصوصية + نماذج متخصصة |
| **مهام البحث** | ☁️ سحابي (Azure OpenAI) | الحاجة إلى قاعدة معرفة واسعة |

### مقارنة التقنيات

| التقنية | حالة الاستخدام | الإيجابيات | السلبيات |
|------------|----------|------|------|
| **Chainlit** | مطورو Python، وإنشاء النماذج الأولية بسرعة | إعداد سهل ودعم البث | يقتصر على Python |
| **WebGPU** | أقصى قدر من الخصوصية وسيناريوهات العمل دون اتصال | يعمل أصليًا في المتصفح ولا يحتاج إلى خادم | حجم النموذج محدود |
| **Open WebUI** | النشر الإنتاجي والفرق | واجهة احترافية وإدارة للمستخدمين | يتطلب Docker |

## المتطلبات الأساسية

- **Foundry Local**: مثبّت ويعمل ([تنزيل](https://aka.ms/foundry-local-installer))
- **Python**: من الإصدار 3.11 إلى 3.13 مع بيئة افتراضية
- **Chainlit**: الإصدار 2.12.0، يُثبّت من `Module08/requirements.txt`
- **النموذج**: نموذج محلي متوافق، مثل `qwen3-0.6b`
- **المتصفح**: Chrome/Edge مع دعم WebGPU للعروض التوضيحية
- **Docker**: لـ Open WebUI (اختياري)

## التثبيت والإعداد

### 1. إعداد بيئة Python

```cmd
# Navigate to Module08 directory
cd Module08

# Create and activate virtual environment
py -m venv .venv
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. إعداد Foundry Local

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

## تطبيقات العينة

### تطبيق دردشة Chainlit

**الميزات:**
- 🚀 **البث في الوقت الفعلي**: تظهر الرموز أثناء إنشائها
- 🛡️ **معالجة قوية للأخطاء**: تدهور سلس للأداء واستعادة التشغيل
- 🎨 **واجهة مستخدم حديثة**: واجهة دردشة احترافية جاهزة للاستخدام
- 🔧 **إعداد مرن**: متغيرات البيئة والاكتشاف التلقائي
- 📱 **تصميم متجاوب**: يعمل على أجهزة الكمبيوتر والهواتف المحمولة

**البدء السريع:**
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

### عرض WebGPU التوضيحي في المتصفح

**الميزات:**
- 🌐 **ذكاء اصطناعي يعمل أصليًا في المتصفح**: لا حاجة إلى خادم؛ يعمل بالكامل في المتصفح
- ⚡ **تسريع WebGPU**: تسريع الأجهزة عند توفره
- 🔒 **أقصى قدر من الخصوصية**: لا تغادر أي بيانات جهازك مطلقًا
- 🎯 **دون تثبيت**: يعمل في أي متصفح متوافق
- 🔄 **انتقال سلس إلى البديل**: يستخدم وحدة المعالجة المركزية إذا لم يتوفر WebGPU

**التشغيل:**
```cmd
cd samples\04\webgpu-demo
python -m http.server 5173
# Open http://localhost:5173
```

### تكامل Open WebUI

**الميزات:**
- 🎨 **واجهة شبيهة بـ ChatGPT**: واجهة احترافية ومألوفة
- 👥 **دعم عدة مستخدمين**: حسابات المستخدمين وسجل المحادثات
- 📁 **معالجة الملفات**: تحميل المستندات وتحليلها
- 🔄 **التبديل بين النماذج**: التبديل بسهولة بين النماذج المختلفة
- 🐳 **النشر باستخدام Docker**: إعداد معبأ في حاويات وجاهز للإنتاج

**الإعداد السريع:**
```cmd
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## مرجع الإعداد

### متغيرات البيئة

| المتغير | الوصف | القيمة الافتراضية | مثال |
|----------|-------------|---------|----------|
| `MODEL` | الاسم المستعار للنموذج المطلوب استخدامه | `phi-4-mini` | `qwen2.5-7b` |
| `BASE_URL` | نقطة نهاية Foundry Local | يُكتشف تلقائيًا | `http://localhost:<port>` |
| `API_KEY` | مفتاح API (اختياري للاستخدام المحلي) | `""` | `your-api-key` |

## استكشاف الأخطاء وإصلاحها

### المشكلات الشائعة

**تطبيق Chainlit:**

1. **الخدمة غير متاحة:**
   ```cmd
   # Check Foundry Local status
   foundry server status
   foundry status
   
   # Validate API endpoint; replace <port> with the value from `foundry server status`.
   curl http://localhost:<port>/v1/models
   ```

2. **تعارضات المنافذ:**
   ```cmd
   # Check what's using port 8080
   netstat -ano | findstr :8080
   
   # Use different port if needed
   chainlit run samples\04\app.py -w --port 3000
   ```

3. **مشكلات بيئة Python:**
   ```cmd
   # Verify correct interpreter in VS Code
   # Ctrl+Shift+P → Python: Select Interpreter
   # Choose: Module08/.venv/Scripts/python.exe
   
   # Reinstall dependencies
   pip install -r requirements.txt
   ```

**عرض WebGPU التوضيحي:**

1. **WebGPU غير مدعوم:**
   - حدّث Chrome/أو Edge 113+
   - فعّل WebGPU: `chrome://flags/#enable-unsafe-webgpu`
   - تحقق من حالة وحدة معالجة الرسومات: `chrome://gpu`
   - سينتقل العرض التوضيحي تلقائيًا إلى استخدام وحدة المعالجة المركزية

2. **أخطاء تحميل النموذج:**
   - تأكد من الاتصال بالإنترنت لتنزيل النموذج
   - تحقق من وحدة تحكم المتصفح بحثًا عن أخطاء CORS
   - تحقق من تقديم المحتوى عبر HTTP (وليس عبر file://)

**Open WebUI:**

1. **تم رفض الاتصال:**
   ```cmd
   # Check Docker is running
   docker --version
   
   # Check container status
   docker ps | findstr open-webui
   
   # View container logs
   docker logs open-webui
   ```

2. **النماذج لا تظهر:**
   ```cmd
   # Verify Foundry Local endpoint
   curl http://localhost:<port>/v1/models
   
   # Restart Open WebUI
   docker restart open-webui
   ```

### قائمة التحقق من الصحة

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

## الاستخدام المتقدم

### تحسين الأداء

**Chainlit:**
- استخدم البث لتحسين الأداء المُدرَك
- طبّق تجميع الاتصالات لدعم التزامن العالي
- خزّن استجابات النموذج مؤقتًا للاستعلامات المتكررة
- راقب استخدام الذاكرة مع سجلات المحادثات الطويلة

**WebGPU:**
- استخدم WebGPU لتحقيق أقصى قدر من الخصوصية والسرعة
- طبّق تكميم النماذج لتقليل حجمها
- استخدم Web Workers للمعالجة في الخلفية
- خزّن النماذج المجمّعة مؤقتًا في مساحة تخزين المتصفح

**Open WebUI:**
- استخدم وحدات تخزين دائمة للاحتفاظ بسجل المحادثات
- اضبط حدود الموارد لحاوية Docker
- طبّق استراتيجيات نسخ احتياطي لبيانات المستخدمين
- أعدّ وكيلًا عكسيًا لإنهاء اتصال SSL

### أنماط التكامل

**محلي مختلط/وسحابي:**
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

**مسار عمل متعدد الوسائط:**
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

## النشر الإنتاجي

### اعتبارات الأمان

- **مفاتيح API**: استخدم متغيرات البيئة، ولا تضع المفاتيح في التعليمات البرمجية مطلقًا
- **الشبكة**: استخدم HTTPS في بيئة الإنتاج، وفكّر في استخدام VPN للوصول الجماعي
- **التحكم في الوصول**: طبّق المصادقة في Open WebUI
- **خصوصية البيانات**: دقّق في البيانات التي تبقى محلية وتلك التي تُرسل إلى السحابة
- **التحديثات**: حافظ على تحديث Foundry Local والحاويات

### المراقبة والصيانة

- **فحوصات السلامة**: طبّق مراقبة نقاط النهاية
- **التسجيل**: اجمع السجلات من جميع المكونات في مكان مركزي
- **المقاييس**: تتبّع أوقات الاستجابة ومعدلات الأخطاء واستخدام الموارد
- **النسخ الاحتياطي**: أنشئ نسخًا احتياطية منتظمة لبيانات المحادثات والإعدادات

## المراجع والموارد

### الوثائق
- [وثائق Chainlit](https://docs.chainlit.io/) - دليل شامل لإطار العمل
- [وثائق Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) - وثائق Microsoft الرسمية
- [ONNX Runtime Web](https://onnxruntime.ai/docs/get-started/with-javascript/web.html) - تكامل WebGPU
- [وثائق Open WebUI](https://docs.openwebui.com/) - إعداد متقدم

### ملفات العينة
- [`app.py`](../../../../../Module08/samples/04/app.py) - تطبيق Chainlit جاهز للإنتاج
- [`chainlit_app.ipynb`](./chainlit_app.ipynb) - دفتر ملاحظات تعليمي
- [`webgpu-demo/`](../../../../../Module08/samples/04/webgpu-demo) - استدلال الذكاء الاصطناعي في المتصفح
- [`open-webui-guide.md`](./open-webui-guide.md) - إعداد Open WebUI كامل

### عينات ذات صلة
- [وثائق الجلسة 4](../../04.CuttingEdgeModels.md) - دليل الجلسة الكامل
- [عينات Foundry Local](https://github.com/microsoft/foundry-local/tree/main/samples) - العينات الرسمية

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->