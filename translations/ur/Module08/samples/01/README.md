# نمونہ 01: OpenAI SDK کے ذریعے فوری چیٹ

ایک سادہ چیٹ کی مثال، جو دکھاتی ہے کہ مقامی AI انفرنس کے لیے Microsoft Foundry Local کے ساتھ OpenAI SDK کیسے استعمال کریں۔

## جائزہ

یہ نمونہ دکھاتا ہے کہ آپ کیسے:
- Foundry Local کے ساتھ OpenAI Python SDK استعمال کریں
- Azure OpenAI اور مقامی Foundry دونوں کی کنفیگریشنز کو ہینڈل کریں
- مناسب خرابی ہینڈلنگ اور متبادل حکمتِ عملی نافذ کریں
- سروس کے انتظام کے لیے FoundryLocalManager استعمال کریں

## ضروری شرائط

- **Foundry Local**: انسٹال ہو اور PATH پر دستیاب ہو
- **Python**: 3.11–3.13 (مشترکہ Module08 کی ضروریات)
- **ماڈل**: Foundry Local میں دستیاب ماڈل کا عرف (طے شدہ: `qwen3-0.6b`)

## انسٹالیشن

1. **Python ماحول ترتیب دیں:**
   ```cmd
   cd Module08
   py -m venv .venv
   .venv\Scripts\activate
   ```

2. **انحصارات انسٹال کریں:**
   ```cmd
   pip install -r requirements.txt
   ```

3. **ماڈل منتخب کریں (اختیاری):** اسے `MODEL` Foundry Local کیٹلاگ کے کسی عرف پر مقرر کریں۔ SDK اسے ڈاؤن لوڈ اور لوڈ کرتا ہے۔

## استعمال

### Foundry Local (طے شدہ)

```cmd
# Using FoundryLocalManager (recommended)
python samples\01\chat_quickstart.py "Explain what Foundry Local is"

# Select another catalog alias
set MODEL=qwen2.5-0.5b
python samples\01\chat_quickstart.py "Write a welcome message"
```

### Azure OpenAI

کلاؤڈ والا راستہ عموماً دستیاب Microsoft Foundry Models v1 API استعمال کرتا ہے، جو یہاں دستیاب ہے
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`؛ تاریخ کے ساتھ API ورژن کی ترتیب درکار نہیں ہے۔

```cmd
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\01\chat_quickstart.py "Hello from Azure OpenAI"
```

## کوڈ کی خصوصیات

### FoundryLocalManager کا انضمام

مناسب سروس مینجمنٹ کے لیے یہ نمونہ باضابطہ Foundry Local SDK استعمال کرتا ہے:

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

### خرابیوں کی ہینڈلنگ

یہ نمونہ ماڈل لوڈ کرنے اور درخواست سے متعلق خرابیوں کی اطلاع دیتا ہے۔ اگر Azure OpenAI کا اینڈ پوائنٹ اور کلید کنفیگر ہوں تو Azure OpenAI دستیاب رہتا ہے۔

## ماحولیاتی متغیرات

| متغیر | تفصیل | طے شدہ | ضروری |
|----------|-------------|---------|----------|
| `MODEL` | Foundry Local عرف یا Azure تعیناتی کا نام | `qwen3-0.6b` | نہیں |
| `AZURE_OPENAI_ENDPOINT` | Azure OpenAI ریسورس اینڈ پوائنٹ، اس کے بغیر `/openai/v1/` | - | Azure کے لیے |
| `AZURE_OPENAI_API_KEY` | Azure OpenAI API کلید | - | Azure کے لیے |

## خرابیوں کا ازالہ

### عام مسائل

1. **SDK امپورٹ کی خرابی:** مقررہ Module08 ضروریات انسٹال کریں۔

2. **کنکشن مسترد ہوا:**
   - تصدیق کریں کہ منتخب کردہ کیٹلاگ عرف دستیاب ہے اور مقامی رن ٹائم انسٹال ہے۔

3. **ماڈل نہیں ملا:**
   - دستیاب ماڈلز کی فہرست دیکھیں: `foundry model ls`
   - عرف کی پڑتال کریں `manager.catalog.list_models()` اور ڈاؤن لوڈ دوبارہ آزمائیں۔

### تصدیق

```cmd
# The SDK starts the optional HTTP service and discovers its URL.
```

## حوالہ جات

- [Foundry Local دستاویزات](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [OpenAI Python SDK](https://github.com/openai/openai-python)
- [Foundry Local GitHub](https://github.com/microsoft/Foundry-Local)
- [OpenAI سے مطابقت رکھنے والا API حوالہ](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->