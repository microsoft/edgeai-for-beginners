# العينة 02: التكامل مع OpenAI SDK

يوضح هذا التكامل المتقدم مع OpenAI Python SDK، مع دعم كلٍّ من Microsoft Foundry Local وAzure OpenAI، واستجابات البث ومعالجة الأخطاء على نحو سليم.

## نظرة عامة

تعرض هذه العينة ما يلي:
- التبديل بسلاسة بين Foundry Local وAzure OpenAI
- استكمالات المحادثة المتدفقة لتجربة مستخدم أفضل
- الاستخدام السليم لـ FoundryLocalManager SDK
- معالجة قوية للأخطاء وآليات احتياطية
- أنماط برمجية جاهزة للاستخدام في بيئات الإنتاج

يستخدم مسار Azure السحابي واجهة Microsoft Foundry Models v1 API المتاحة عمومًا. عيّن
نقطة نهاية المورد من دون مسار؛ إذ تُضيف العينة `/openai/v1/` ولا تُضيف
ولا تتطلب `api-version` إعدادًا.

## المتطلبات الأساسية

- **Foundry Local**: مثبّت (يحمّل SDK النموذج المحدد ويمكنه بدء خدمة HTTP الاختيارية)
- **Python**: الإصدارات 3.11–3.13 مع متطلبات Module08 المشتركة وOpenAI SDK
- **Azure OpenAI**: نقطة نهاية صالحة ومفتاح API (للاستدلال السحابي)

## التثبيت

1. **إعداد بيئة Python:**
   ```cmd
   cd Module08
   py -m venv .venv
   .venv\Scripts\activate
   ```

2. **تثبيت التبعيات:**
   ```cmd
   pip install -r requirements.txt
   ```

3. **اختيار نموذج محلي (اختياري):** اضبط `MODEL` على اسم مستعار في الكتالوج؛ والقيمة الافتراضية هي `qwen3-0.6b`.

يُصدر مثال البث تحذيرًا عندما لا يُرجع النموذج نصًا ظاهرًا أو يبلغ حدّ
الإخراج. ولا تعني استجابة HTTP الناجحة دائمًا أن الإجابة مكتملة.
باستخدام نموذج Qwen3 الافتراضي في Foundry Local، يضيف دليل البدء السريع الخيار الموثّق
`/no_think` ويستخدم 512 رمزًا على الأقل للإخراج لإتاحة مساحة كافية للعرض التوضيحي القصير
لنص ظاهر. وتحتفظ موفّرات أخرى وأسماء النماذج المستعارة بإعداداتها الحالية.

## سيناريوهات الاستخدام

### Foundry Local (افتراضي)

**الخيار 1: استخدام FoundryLocalManager (موصى به)**
```cmd
# Automatic service discovery and model management
set MODEL=qwen3-0.6b
python samples\02\sdk_quickstart.py
```

### Azure OpenAI

```cmd
# Azure OpenAI configuration
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\02\sdk_quickstart.py
```

## بنية التعليمات البرمجية

### نمط مصنع العملاء

تستخدم العينة نمط المصنع لإنشاء العملاء المناسبين:

```python
def create_foundry_client():
    """Load a local model and create its OpenAI-compatible client."""
    alias = os.environ.get("MODEL", "qwen3-0.6b")
    FoundryLocalManager.initialize(Configuration(app_name="edgeai-sample-02"))
    manager = FoundryLocalManager.instance
    model = manager.catalog.get_model(alias)
    model.download()
    model.load()
    manager.start_web_service()
    client = OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="none")
    return client, model.id, manager, model

# After local use: client.close(); manager.stop_web_service(); model.unload(); manager.close()

def create_azure_client():
    """Create Azure OpenAI client."""
    client = OpenAI(
        base_url=f"{endpoint.rstrip('/')}/openai/v1/",
        api_key=api_key
    )
    return client, model
```

### الاستجابات المتدفقة

تعرض العينة البث لإنشاء الاستجابات في الوقت الفعلي:

```python
stream = client.chat.completions.create(
    model=model,
    messages=[{"role": "user", "content": prompt}],
    stream=True
)

for chunk in stream:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
```

## متغيرات البيئة

### إعداد Foundry Local

| المتغير | الوصف | القيمة الافتراضية | مطلوب |
|----------|-------------|---------|----------|
| `MODEL` | الاسم المستعار لـ Foundry Local أو اسم نشر Azure | `qwen3-0.6b` | لا |

### إعداد Azure OpenAI

| المتغير | الوصف | القيمة الافتراضية | مطلوب |
|----------|-------------|---------|----------|
| `AZURE_OPENAI_ENDPOINT` | نقطة نهاية مورد Azure OpenAI | - | نعم |
| `AZURE_OPENAI_API_KEY` | مفتاح Azure OpenAI API | - | نعم |
| `MODEL` | اسم نشر Azure | `your-deployment-name` | نعم |

## الميزات المتقدمة

### الاكتشاف التلقائي للخدمات

تكتشف العينة الخدمة المناسبة تلقائيًا استنادًا إلى متغيرات البيئة:

1. **وضع Azure**: إذا `AZURE_OPENAI_ENDPOINT` و `AZURE_OPENAI_API_KEY` مُعيّنان
2. **Foundry Local**: يُستخدم افتراضيًا عند عدم إعداد بيانات اعتماد Azure

### معالجة الأخطاء

- رسائل خطأ واضحة لاستكشاف المشكلات وإصلاحها
- رسائل خطأ واضحة لاستكشاف المشكلات وإصلاحها
- معالجة الاستثناءات المتعلقة بمشكلات الشبكة على نحو سليم
- التحقق من متغيرات البيئة المطلوبة

## اعتبارات الأداء

### المفاضلة بين المحلي والسحابي

**مزايا Foundry Local:**
- ✅ لا تكاليف لواجهات API
- ✅ خصوصية البيانات (لا تغادر أي بيانات الجهاز)
- ✅ زمن استجابة منخفض للنماذج المدعومة
- ✅ يعمل دون اتصال بالإنترنت

**مزايا Azure OpenAI:**
- ✅ الوصول إلى أحدث النماذج الكبيرة
- ✅ معدل نقل أعلى
- ✅ لا حاجة إلى موارد حوسبة محلية
- ✅ اتفاقية مستوى خدمة بمستوى المؤسسات

## استكشاف الأخطاء وإصلاحها

### المشكلات الشائعة

1. **خطأ في استيراد SDK:**
   ```cmd
   pip install foundry-local-sdk
   ```

2. **أخطاء المصادقة في Azure:**
   ```cmd
   # Verify your endpoint format
   echo %AZURE_OPENAI_ENDPOINT%
   # Should be: https://your-resource.openai.azure.com
   ```

3. **النموذج غير متاح:**
   ```cmd
   # For Azure OpenAI
   # Check your deployment name in Azure Portal
   ```

### فحوصات السلامة

```cmd
# Foundry Local starts its optional HTTP service through the Python SDK.

# Azure OpenAI
curl -H "api-key: %AZURE_OPENAI_API_KEY%" "%AZURE_OPENAI_ENDPOINT%/openai/v1/models"
```

## الخطوات التالية

- **العينة 03**: اكتشاف النماذج وقياس الأداء
- **العينة 04**: إنشاء تطبيق RAG باستخدام Chainlit
- **العينة 05**: تنسيق عمل وكلاء متعددين
- **العينة 06**: توجيه النماذج بوصفها أدوات

## المراجع

- [وثائق Azure OpenAI](https://learn.microsoft.com/azure/ai-services/openai/)
- [دورة حياة واجهة Microsoft Foundry Models v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [مرجع Foundry Local SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [وثائق OpenAI Python SDK](https://github.com/openai/openai-python)
- [دليل الاستكمالات المتدفقة](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->