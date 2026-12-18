# دفاتر ورشة العمل - دليل استكشاف الأخطاء وإصلاحها

## جدول المحتويات

- [المشكلات الشائعة وحلولها](#common-issues-and-solutions)
- [مشكلات خاصة بالجلسة 04](#session-04-specific-issues)
- [مشكلات خاصة بالجلسة 05](#session-05-specific-issues)
- [مشكلات خاصة بالجلسة 06](#session-06-specific-issues)
- [مشكلات خاصة بالأجهزة](#hardware-specific-issues)
- [أوامر التشخيص](#diagnostic-commands)
- [الحصول على المساعدة](#getting-help)

---

## المشكلات الشائعة وحلولها

### 🔴 نفاد ذاكرة CUDA

**رسالة الخطأ:**
```
CUDA failure 2: out of memory
```

**السبب الجذري:** لا تحتوي وحدة معالجة الرسومات على ذاكرة VRAM كافية لتحميل النموذج.

**الحلول:**

#### الخيار 1: استخدام إصدارات CPU (موصى به)
```python
# In your notebook, update the CATALOG to use CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

#### الخيار 2: استخدام نماذج أصغر على GPU
```python
# Use only the smallest model
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['general','code','summarize','classification'],'priority':1},
}
```

#### الخيار 3: إخلاء ذاكرة GPU
```bash
# Close other GPU-intensive applications
# Check GPU memory usage
nvidia-smi

# Restart Foundry Local service
foundry server stop
foundry server start
```

#### الخيار 4: زيادة ذاكرة GPU (إن أمكن)
- أغلق علامات تبويب المتصفح ومحررات الفيديو أو تطبيقات GPU الأخرى
- قلّل التأثيرات المرئية في Windows
- استخدم GPU مخصصًا إذا كان لديك GPU مدمج وآخر مخصص

---

### 🔴 APIConnectionError: خطأ في الاتصال

**رسالة الخطأ:**
```
APIConnectionError: Connection error
[Retry 1/2] Setup failed for 'phi-4-mini': APIConnectionError: Connection error.
```

**السبب الجذري:** خدمة Foundry Local لا تعمل أو يتعذّر الوصول إليها.

**الحلول:**

#### الخطوة 1: التحقق من حالة الخدمة
```bash
foundry server status
```

#### الخطوة 2: بدء الخدمة إذا كانت متوقفة
```bash
foundry server start
```

#### الخطوة 3: التحقق من نقطة النهاية
```bash
# Check what port the service is using
foundry server status

# Test with curl (adjust port if different)
curl http://localhost:<port>/health
curl http://localhost:<port>/health
```

#### الخطوة 4: تحميل النماذج المطلوبة
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### الخطوة 5: إعادة تشغيل نواة دفتر الملاحظات
بعد بدء الخدمة وتحميل النماذج، أعد تشغيل نواة دفتر الملاحظات وأعِد تشغيل جميع الخلايا.

---

### 🔴 النموذج غير موجود في الفهرس

**رسالة الخطأ:**
```
ValueError: Model phi-3.5-mini not found in the catalog.
[ERROR] Model 'phi-4-mini' not found in the catalog
```

**السبب الجذري:** لم يُنزّل النموذج أو لم يُحمّل في Foundry Local.

**الحلول:**

#### الخيار 1: تنزيل النماذج وتحميلها
```bash
# List available models
foundry model list

# Download the model if not present
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the model into memory
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### الخيار 2: استخدام وضع الاختيار التلقائي
حدّث CATALOG لاستخدام أسماء النماذج الأساسية (من دون `-cpu` لاحقة):

```python
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

ستختار Foundry Local SDK تلقائيًا أفضل إصدار متاح (CPU أو GPU أو NPU) لأجهزتك.

---

### 🔴 HttpResponseError: 500 - فشل تحميل النموذج

**رسالة الخطأ:**
```
HttpResponseError: 500 - Failed loading model
```

**السبب الجذري:** ملف النموذج تالف أو غير متوافق مع الجهاز.

**الحلول:**

#### أعِد تنزيل النموذج
```bash
# Remove corrupted model
foundry cache remove phi-3.5-mini

# Download fresh copy
foundry model download phi-3.5-mini
```

#### استخدم إصدارًا مختلفًا
```bash
# Try CPU variant instead
foundry run phi-3.5-mini
```

---

### 🔴 ImportError: لا توجد وحدة

**رسالة الخطأ:**
```
ModuleNotFoundError: No module named 'foundry_local_sdk'
```

**السبب الجذري:** حزمة foundry-local-sdk غير مثبّتة.

**الحلول:**

```bash
# Install SDK
pip install foundry-local-sdk==2.5.0

# Verify installation
pip show foundry-local-sdk
python -c "from foundry_local_sdk import Configuration, FoundryLocalManager; print('SDK OK')"
```

---

### 🔴 بطء الطلب الأول

**العَرَض:** يستغرق الإكمال الأول أكثر من 30 ثانية، بينما تكون الطلبات اللاحقة سريعة.

**السبب الجذري:** هذا سلوك طبيعي؛ إذ تحمّل الخدمة النموذج إلى الذاكرة عند الطلب الأول.

**الحلول:**

#### حمّل النماذج مسبقًا
```bash
# Download models you'll use before running notebooks
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the models you need
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

#### أبقِ الخدمة قيد التشغيل
```bash
# Start service manually and leave it running
foundry server start
```

---

## مشكلات خاصة بالجلسة 04

### إعداد المنفذ غير صحيح

**المشكلة:** يستخدم دفتر الملاحظات نقطة نهاية قديمة أو غير صحيحة.

**الحل:**

1. تحقّق من نقطة النهاية التي يستخدمها Foundry Local:
```bash
foundry server status
# Use the URL shown in the status output.
```

2. حدّث الخلية 10 في دفتر الملاحظات:
```python
ENDPOINT = os.getenv('FOUNDRY_LOCAL_ENDPOINT', 'http://localhost:<port>/v1')
# Replace <port> with your actual port
```

3. أعد تشغيل النواة وأعِد تشغيل الخلايا 6 و8 و10 و12 و16 و20 و22

---

### اختيار نموذج غير صحيح

**المشكلة:** يعرض دفتر الملاحظات gpt-oss-20b أو qwen2.5-7b بدلًا من qwen2.5-1.5b

**الحل:**

1. أعِد تشغيل نواة دفتر الملاحظات (يمحو حالة المتغيرات القديمة)
2. أعِد تشغيل الخلية 10 (اضبط أسماء النموذج المستعارة)
3. أعِد تشغيل الخلية 12 (اعرض الإعدادات)
4. **تحقّق من أن:** الخلية 12 تعرض `LLM Model: qwen2.5-1.5b`

---

### فشل خلية التشخيص

**المشكلة:** تعرض الخلية 16 «❌ لم يتم العثور على خدمة Foundry Local!"

**الحل:**

1. تحقّق من أن الخدمة قيد التشغيل:
```bash
foundry server status
```

2. اختبر نقطة النهاية يدويًا:
```bash
curl http://localhost:<port>/v1/models
```

3. إذا نجح curl لكن لم ينجح دفتر الملاحظات:
   - أعِد تشغيل نواة دفتر الملاحظات
   - أعِد تشغيل الخلايا بالترتيب: 6 و8 و10 و12 و14 و16

4. إذا فشل curl:
   - ابدأ الخدمة: `foundry server start`
   - حمّل النماذج: `foundry run phi-4-mini` و `foundry run qwen2.5-1.5b`

---

### فشل فحص ما قبل التشغيل

**المشكلة:** تعرض الخلية 20 أخطاء اتصال رغم اجتياز التشخيص

**الحل:**

1. تحقّق من تحميل النماذج:
```bash
foundry model list
# Should show phi-4-mini and qwen2.5-1.5b
```

2. إذا كانت النماذج مفقودة:
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

3. أعِد تشغيل الخلية 20 بعد تحميل النماذج

---

### فشلت المقارنة مع قيم None

**المشكلة:** تكتمل الخلية 22 لكنها تعرض زمن الاستجابة على أنه None

**الحل:**

1. تحقّق أولًا من اجتياز فحص ما قبل التشغيل (الخلية 20)
2. أعِد تشغيل الخلية 22؛ فقد تحتاج النماذج إلى الإحماء عند الطلب الأول
3. تحقّق من تحميل كلا النموذجين: `foundry model list`

---

## مشكلات خاصة بالجلسة 05

### الوكيل يستخدم نموذجًا غير صحيح

**المشكلة:** الوكيل لا يستخدم النموذج المتوقع

**الحل:**

تحقّق من الإعدادات:
```python
# Check which models are assigned
print(f"Researcher: {researcher.model_id}")
print(f"Editor: {editor.model_id}")
```

أعِد تشغيل النواة إذا كانت النماذج غير صحيحة.

---

### تجاوز سعة سياق الذاكرة

**المشكلة:** تتدهور استجابات الوكيل بمرور الوقت

**الحل:** تتم معالجة ذلك تلقائيًا؛ إذ يحتفظ الوكلاء بآخر 6 رسائل فقط في الذاكرة.

---

## مشكلات خاصة بالجلسة 06

### الالتباس بين نماذج CPU وGPU

**المشكلة:** ظهور أخطاء CUDA عند استخدام الإعداد الافتراضي

**الحل:** يستخدم الإعداد الافتراضي الآن نماذج CPU. إذا ظهرت أخطاء CUDA:

1. تحقّق من استخدام فهرس CPU الافتراضي:
```python
# Cell should show CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

2. أعِد تشغيل النواة وأعِد تشغيل جميع الخلايا

---

### اكتشاف النوايا لا يعمل

**المشكلة:** توجيه المطالبات إلى نماذج غير صحيحة

**الحل:**

اختبر اكتشاف النوايا:
```python
# Run the intent detection test cell
for prompt in test_prompts:
    intent = detect_intent(prompt)
    print(f"{prompt[:50]}... → {intent}")
```

حدّث RULES إذا احتاجت الأنماط إلى تعديل.

---

## مشكلات خاصة بالأجهزة

### وحدة معالجة رسومات NVIDIA

**التحقق من حالة GPU:**
```bash
nvidia-smi
```

**المشكلات الشائعة:**
- **برنامج التشغيل قديم**: حدّث برامج تشغيل NVIDIA
- **عدم تطابق إصدار CUDA**: أعِد تثبيت Foundry Local
- **ذاكرة GPU مجزأة**: أعِد تشغيل النظام

### وحدة NPU من Qualcomm

**التحقق من حالة NPU:**
```bash
foundry device info
```

**المشكلات الشائعة:**
- **برامج تشغيل NPU غير مثبّتة**: ثبّت برامج تشغيل NPU من Qualcomm
- **إصدار NPU غير متاح**: استخدم إصدار CPU
- **إصدار Windows قديم جدًا**: حدّث إلى أحدث إصدار من Windows 11

### أنظمة CPU فقط

**النماذج الموصى بها:**
```python
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','general'],'priority':2},
}
```

**نصائح لتحسين الأداء:**
- استخدم أصغر النماذج
- قلّل max_tokens
- تحلَّ بمزيد من الصبر عند الطلب الأول

---

## أوامر التشخيص

### التحقق من كل شيء
```bash
# Service status
foundry server status

# List models
foundry model list

# Device info
foundry device info

# Version info
foundry --version

# Health check
curl http://localhost:<port>/health
```

### في Python
```python
# Check SDK import
try:
    from foundry_local_sdk import Configuration, FoundryLocalManager
    print('✓ SDK imported')
except ImportError as e:
    print(f'✗ SDK import failed: {e}')

# Check service connectivity
from openai import OpenAI

try:
    client = OpenAI(base_url='http://localhost:<port>/v1', api_key='test')
    models = client.models.list()
    print(f'✓ Service reachable, {len(list(models.data))} models available')
except Exception as e:
    print(f'✗ Service not reachable: {e}')
```

---

## الحصول على المساعدة

### 1. التحقق من السجلات
```bash
# Windows
foundry server logs

# Or check Windows Event Viewer
# Application Logs -> Microsoft-FoundryLocal
```

### 2. مشكلات GitHub
- ابحث في المشكلات الحالية: https://github.com/microsoft/Foundry-Local/issues
- أنشئ مشكلة جديدة تتضمن:
  - رسالة الخطأ (النص الكامل)
  - مخرجات `foundry server status`
  - مخرجات `foundry --version`
  - GPU/معلومات NPU (nvidia-smi وما إلى ذلك.)
  - خطوات إعادة إظهار المشكلة

### 3. الوثائق
- **المستودع الرئيسي**: https://github.com/microsoft/Foundry-Local
- **حزمة Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **مرجع CLI**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **استكشاف الأخطاء وإصلاحها**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-troubleshooting.md

---

## قائمة التحقق للإصلاحات السريعة

عند حدوث مشكلة، جرّب الخطوات التالية بالترتيب:

- [ ] تحقّق من أن الخدمة قيد التشغيل: `foundry server status`
- [ ] أعِد تشغيل الخدمة: `foundry server stop && foundry server start`
- [ ] تحقّق من وجود النموذج: `foundry model list | grep phi-4-mini`
- [ ] حمّل النماذج المطلوبة: `foundry run phi-4-mini`
- [ ] تحقّق من ذاكرة GPU: `nvidia-smi` (إذا كنت تستخدم NVIDIA)
- [ ] استخدم اسمًا مستعارًا أساسيًا يدعم CPU مثل `qwen3-0.6b`؛ ودع الفهرس يختار الإصدار المناسب
- [ ] أعِد تشغيل نواة دفتر الملاحظات
- [ ] امسح مخرجات دفتر الملاحظات وأعِد تشغيل جميع الخلايا
- [ ] أعِد تثبيت SDK: `pip install --upgrade --force-reinstall foundry-local-sdk==2.5.0`
- [ ] أعِد تشغيل النظام (كحل أخير)

---

## نصائح للوقاية

### أفضل الممارسات

1. **تحقّق دائمًا من الخدمة أولًا:**
   ```bash
   foundry server status
   ```

2. **استخدم إصدارات CPU افتراضيًا:**
   ```python
   CATALOG = {
       'qwen3-0.6b': {...},
       'qwen2.5-0.5b': {...},
   }
   ```

3. **حمّل النماذج مسبقًا قبل تشغيل دفاتر الملاحظات:**
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-1.5b
   ```

4. **أبقِ الخدمة قيد التشغيل:**
   - لا توقف/الخدمة أو تبدأ تشغيلها دون داعٍ
   - اتركها تعمل في الخلفية بين الجلسات

5. **راقب الموارد:**
   - تحقّق من ذاكرة GPU قبل التشغيل
   - أغلق تطبيقات GPU غير الضرورية
   - استخدم إدارة المهام / nvidia-smi

6. **حدّث بانتظام:**
   ```bash
   winget upgrade Microsoft.FoundryLocal
   pip install --upgrade foundry-local-sdk==2.5.0
   ```

---

**آخر تحديث:** 8 أكتوبر 2025

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->