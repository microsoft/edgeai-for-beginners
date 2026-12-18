# العينة 01: دردشة سريعة عبر OpenAI SDK

مثال بسيط على الدردشة يوضّح كيفية استخدام OpenAI SDK مع Microsoft Foundry Local للاستدلال المحلي بالذكاء الاصطناعي.

## نظرة عامة

يوضّح هذا المثال كيفية:
- استخدام OpenAI Python SDK مع Foundry Local
- التعامل مع كلٍ من Azure OpenAI وتكوينات Foundry المحلية
- تنفيذ معالجة مناسبة للأخطاء واستراتيجيات للرجوع إلى بدائل
- استخدام FoundryLocalManager لإدارة الخدمة

## المتطلبات الأساسية

- **Foundry Local**: مثبّت ومتاح عبر PATH
- **Python**: 3.11–3.13 (متطلبات Module08 المشتركة)
- **النموذج**: اسم مستعار لنموذج متاح في Foundry Local (الافتراضي: `qwen3-0.6b`)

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

3. **اختيار نموذج (اختياري):** اضبط `MODEL` على اسم مستعار من كتالوج Foundry Local. يتولى SDK تنزيله وتحميله.

## الاستخدام

### Foundry Local (افتراضي)

```cmd
# Using FoundryLocalManager (recommended)
python samples\01\chat_quickstart.py "Explain what Foundry Local is"

# Select another catalog alias
set MODEL=qwen2.5-0.5b
python samples\01\chat_quickstart.py "Write a welcome message"
```

### Azure OpenAI

يستخدم مسار السحابة واجهة API v1 لنماذج Microsoft Foundry المتاحة عمومًا على
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`؛ ولا حاجة إلى إعداد إصدار API مؤرّخ.

```cmd
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\01\chat_quickstart.py "Hello from Azure OpenAI"
```

## ميزات التعليمات البرمجية

### التكامل مع FoundryLocalManager

يستخدم المثال SDK الرسمي لـ Foundry Local لإدارة الخدمة على النحو الملائم:

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

# Initialize Foundry Local
FoundryLocalManager.initialize(Configuration(app_name="edgeai-sample-01"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen3-0.6b")
model.download()
model.load()
manager.start_web_service()
client = OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="none")
# After use: client.close(); manager.stop_web_service(); model.unload(); manager.close()
```

### معالجة الأخطاء

يعرض المثال أخطاء تحميل النموذج والطلبات. يظل Azure OpenAI متاحًا عند إعداد نقطة النهاية والمفتاح الخاصين به.

## متغيرات البيئة

| المتغير | الوصف | القيمة الافتراضية | مطلوب |
|----------|-------------|---------|----------|
| `MODEL` | الاسم المستعار لـ Foundry Local أو اسم نشر Azure | `qwen3-0.6b` | لا |
| `AZURE_OPENAI_ENDPOINT` | نقطة نهاية مورد Azure OpenAI، من دون `/openai/v1/` | - | لـ Azure |
| `AZURE_OPENAI_API_KEY` | مفتاح API لـ Azure OpenAI | - | لـ Azure |

## استكشاف الأخطاء وإصلاحها

### المشكلات الشائعة

1. **خطأ في استيراد SDK:** ثبّت متطلبات Module08 المحددة بالإصدارات.

2. **رفض الاتصال:**
   - تحقّق من توفر الاسم المستعار المحدد في الكتالوج ومن تثبيت وقت التشغيل المحلي.

3. **لم يُعثر على النموذج:**
   - اعرض النماذج المتاحة: `foundry model ls`
   - تحقّق من الاسم المستعار باستخدام `manager.catalog.list_models()` ثم أعد محاولة التنزيل.

### التحقق

```cmd
# The SDK starts the optional HTTP service and discovers its URL.
```

## المراجع

- [وثائق Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [OpenAI Python SDK](https://github.com/openai/openai-python)
- [مستودع Foundry Local على GitHub](https://github.com/microsoft/Foundry-Local)
- [مرجع واجهة API المتوافقة مع OpenAI](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->