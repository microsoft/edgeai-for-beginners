# نمونہ 02: OpenAI SDK انٹیگریشن

OpenAI Python SDK کے ساتھ جدید انٹیگریشن کا مظاہرہ، جو اسٹریمنگ جوابات اور مناسب ایرر ہینڈلنگ کے ساتھ Microsoft Foundry Local اور Azure OpenAI دونوں کو سپورٹ کرتا ہے۔

## جائزہ

اس نمونے میں یہ خصوصیات دکھائی گئی ہیں:
- Foundry Local اور Azure OpenAI کے درمیان آسانی سے سوئچ کرنا
- بہتر صارف تجربے کے لیے چیٹ کی تکمیلات کو اسٹریمنگ کے ذریعے فراہم کرنا
- FoundryLocalManager SDK کا درست استعمال
- مضبوط ایرر ہینڈلنگ اور متبادل طریقۂ کار
- پروڈکشن کے لیے تیار کوڈ کے نمونے

Azure کلاؤڈ پاتھ، GA Microsoft Foundry Models v1 API استعمال کرتا ہے۔
ریسورس اینڈپوائنٹ میں کوئی پاتھ شامل نہ کریں؛ نمونہ خود اسے شامل کرتا ہے `/openai/v1/` اور
کسی `api-version` سیٹنگ کی ضرورت نہیں ہوتی۔

## ضروری شرائط

- **Foundry Local**: انسٹال شدہ (SDK منتخب کردہ ماڈل لوڈ کرتا ہے اور اختیاری HTTP سروس شروع کر سکتا ہے)
- **Python**: مشترکہ Module08 ضروریات اور OpenAI SDK کے ساتھ 3.11–3.13
- **Azure OpenAI**: درست اینڈپوائنٹ اور API کلید (کلاؤڈ انفرنس کے لیے)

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

3. **مقامی ماڈل منتخب کریں (اختیاری):** اسے `MODEL` کیٹلاگ عرف پر سیٹ کریں؛ ڈیفالٹ یہ ہے `qwen3-0.6b`.

اسٹریمنگ کی مثال اس وقت تنبیہ کرتی ہے جب ماڈل کوئی نظر آنے والا متن واپس نہ کرے یا اپنی
آؤٹ پٹ حد تک پہنچ جائے۔ کامیاب HTTP جواب کا ہمیشہ یہ مطلب نہیں ہوتا کہ جواب مکمل ہے۔
ڈیفالٹ Foundry Local Qwen3 ماڈل کے ساتھ، فوری آغاز میں دستاویزی
`/no_think` سوئچ شامل کیا جاتا ہے اور کم از کم 512 آؤٹ پٹ ٹوکن استعمال کیے جاتے ہیں تاکہ مختصر ڈیمو میں کافی گنجائش ہو
نظر آنے والے متن کے لیے۔ دوسرے فراہم کنندگان اور ماڈل عرف اپنی موجودہ سیٹنگز برقرار رکھتے ہیں۔

## استعمال کے منظرنامے

### Foundry Local (ڈیفالٹ)

**اختیار 1: FoundryLocalManager استعمال کرنا (تجویز کردہ)**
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

## کوڈ کا ڈھانچہ

### کلائنٹ فیکٹری پیٹرن

نمونہ مناسب کلائنٹس بنانے کے لیے فیکٹری پیٹرن استعمال کرتا ہے:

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

### اسٹریمنگ جوابات

نمونے میں حقیقی وقت میں جواب تیار کرنے کے لیے اسٹریمنگ دکھائی گئی ہے:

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

## ماحولیاتی متغیرات

### Foundry Local کی ترتیب

| متغیر | تفصیل | ڈیفالٹ | درکار |
|----------|-------------|---------|----------|
| `MODEL` | Foundry Local عرف یا Azure تعیناتی کا نام | `qwen3-0.6b` | نہیں |

### Azure OpenAI کی ترتیب

| متغیر | تفصیل | ڈیفالٹ | درکار |
|----------|-------------|---------|----------|
| `AZURE_OPENAI_ENDPOINT` | Azure OpenAI ریسورس اینڈپوائنٹ | - | ہاں |
| `AZURE_OPENAI_API_KEY` | Azure OpenAI API کلید | - | ہاں |
| `MODEL` | Azure تعیناتی کا نام | `your-deployment-name` | ہاں |

## جدید خصوصیات

### سروس کی خودکار دریافت

نمونہ ماحولیاتی متغیرات کی بنیاد پر خود بخود مناسب سروس کا پتا لگاتا ہے:

1. **Azure موڈ**: اگر `AZURE_OPENAI_ENDPOINT` اور `AZURE_OPENAI_API_KEY` سیٹ ہوں
2. **Foundry Local**: Azure اسناد کی ترتیب نہ ہونے پر ڈیفالٹ کے طور پر استعمال ہوتا ہے

### ایرر ہینڈلنگ

- مسائل کی تشخیص کے لیے واضح ایرر پیغامات
- مسائل کی تشخیص کے لیے واضح ایرر پیغامات
- نیٹ ورک کے مسائل کے لیے مناسب استثنا ہینڈلنگ
- ضروری ماحولیاتی متغیرات کی توثیق

## کارکردگی کے پہلو

### مقامی بمقابلہ کلاؤڈ کے فوائد و نقصانات

**Foundry Local کے فوائد:**
- ✅ کوئی API لاگت نہیں
- ✅ ڈیٹا کی رازداری (کوئی ڈیٹا آلے سے باہر نہیں جاتا)
- ✅ سپورٹ کردہ ماڈلز کے لیے کم تاخیر
- ✅ آف لائن کام کرتا ہے

**Azure OpenAI کے فوائد:**
- ✅ جدید ترین بڑے ماڈلز تک رسائی
- ✅ زیادہ تھروپٹ
- ✅ مقامی کمپیوٹنگ وسائل کی ضرورت نہیں
- ✅ انٹرپرائز درجے کا SLA

## مسائل کا حل

### عام مسائل

1. **SDK امپورٹ کی خرابی:**
   ```cmd
   pip install foundry-local-sdk
   ```

2. **Azure کی توثیق کی خرابیاں:**
   ```cmd
   # Verify your endpoint format
   echo %AZURE_OPENAI_ENDPOINT%
   # Should be: https://your-resource.openai.azure.com
   ```

3. **ماڈل دستیاب نہیں:**
   ```cmd
   # For Azure OpenAI
   # Check your deployment name in Azure Portal
   ```

### صحت کی جانچ

```cmd
# Foundry Local starts its optional HTTP service through the Python SDK.

# Azure OpenAI
curl -H "api-key: %AZURE_OPENAI_API_KEY%" "%AZURE_OPENAI_ENDPOINT%/openai/v1/models"
```

## اگلے اقدامات

- **نمونہ 03**: ماڈل کی دریافت اور بینچ مارکنگ
- **نمونہ 04**: Chainlit RAG ایپلیکیشن بنانا
- **نمونہ 05**: ملٹی ایجنٹ آرکیسٹریشن
- **نمونہ 06**: ماڈلز بطور ٹولز کی روٹنگ

## حوالہ جات

- [Azure OpenAI کی دستاویزات](https://learn.microsoft.com/azure/ai-services/openai/)
- [Microsoft Foundry Models v1 API کا لائف سائیکل](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [Foundry Local SDK کا حوالہ](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [OpenAI Python SDK کی دستاویزات](https://github.com/openai/openai-python)
- [اسٹریمنگ تکمیلات کی رہنمائی](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->