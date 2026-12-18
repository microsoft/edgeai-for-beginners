# Foundry Local بطور API نمونہ

یہ نمونہ Foundry Local v2 Python SDK استعمال کرتے ہوئے کیٹلاگ ماڈلز لوڈ کرتا اور اس کی اختیاری HTTP سروس شروع کرتا ہے، پھر براہِ راست HTTP انٹیگریشن کے طریقے دکھاتا ہے۔

## جائزہ

Microsoft کے سرکاری Foundry Local طریقوں کی بنیاد پر، یہ نمونہ فراہم کرتا ہے:
- FoundryLocalManager کے ساتھ براہِ راست REST API انٹیگریشن
- حسبِ ضرورت HTTP کلائنٹ کا نفاذ
- ماڈل مینجمنٹ اور صحت کی نگرانی
- اسٹریمنگ اور غیر اسٹریمنگ جوابات کا انتظام
- پروڈکشن کے لیے تیار خرابیوں کا انتظام اور دوبارہ کوشش کی منطق

## ضروری شرائط

1. **Foundry Local کی تنصیب**
   ```powershell
   # Install from GitHub releases
   winget install Microsoft.FoundryLocal
   ```

2. **Python کے انحصارات**
   ```bash
   pip install foundry-local-sdk==2.5.0 requests aiohttp
   ```
   مشترکہ Module08 ضروریات کے ساتھ Python 3.11–3.13 استعمال کریں۔

## آرکیٹیکچر

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Your App      │───▶│  REST API Client │───▶│  Foundry Local  │
│                 │    │                  │    │   Service       │
│ - Custom Logic  │    │ - HTTP Requests  │    │ - Model Loading │
│ - Business Rules│    │ - Authentication │    │ - Inference     │
│ - Data Pipeline │    │ - Error Handling │    │ - Health Check  │
└─────────────────┘    └──────────────────┘    └─────────────────┘
```

## اہم خصوصیات

### 1. **براہِ راست HTTP انٹیگریشن**
- SDK کے انحصارات کے بغیر خالص REST API کالز
- حسبِ ضرورت توثیق اور ہیڈرز
- درخواست پر مکمل اختیار/جواب کے انتظام پر

### 2. **ماڈل مینجمنٹ**
- ماڈلز کو متحرک طور پر لوڈ اور اَن لوڈ کرنا
- صحت کی نگرانی اور اسٹیٹس کی جانچ
- کارکردگی کے پیمانوں کا جمع کرنا

### 3. **پروڈکشن کے طریقے**
- ایکسپونینشل بیک آف کے ساتھ دوبارہ کوشش کے طریقے
- خرابیوں کو برداشت کرنے کے لیے سرکٹ بریکر
- جامع لاگنگ اور نگرانی

### 4. **جوابات کا لچکدار انتظام**
- حقیقی وقت کی ایپلی کیشنز کے لیے اسٹریمنگ جوابات
- زیادہ تھروپٹ والے حالات کے لیے بیچ پراسیسنگ
- حسبِ ضرورت جواب کی تجزیہ کاری اور توثیق

## استعمال کی مثالیں

### بنیادی API انٹیگریشن
```python
from api_client import CompletionRequest, FoundryAPIClient, ResponseStatus

async with FoundryAPIClient(model_alias="qwen3-0.6b") as client:
    response = await client.complete(
        CompletionRequest(prompt="Explain quantum computing", max_tokens=500)
    )
    if response.status != ResponseStatus.SUCCESS:
        raise RuntimeError(response.error_message)
    print(response.content)
```

### اسٹریمنگ انٹیگریشن
```python
# Stream responses for real-time applications
async with FoundryAPIClient(model_alias="qwen3-0.6b") as client:
    async for chunk in client.stream_complete(
        CompletionRequest(prompt="Write a story about AI", stream=True)
    ):
        if chunk.status != ResponseStatus.SUCCESS:
            raise RuntimeError(chunk.error_message)
        print(chunk.content, end="", flush=True)
```

### صحت کی نگرانی
```python
# Check service health
health = await client.health_check()
print(f"Service Status: {health.status}")
print(f"Active Models: {health.loaded_models}")
print(f"Memory Usage: {health.memory_usage}")
```

## فائلوں کی ساخت

```
07/
├── README.md              # This documentation
├── requirements.txt       # Python dependencies
├── api_client.py         # Core API client implementation
├── health_monitor.py     # Health checking and monitoring
├── examples/
│   ├── basic_usage.py    # Simple API integration example
│   ├── streaming.py      # Streaming response example
│   ├── batch_processing.py # Batch processing example
│   └── production.py     # Production-ready implementation
└── tests/
    ├── test_api_client.py    # Unit tests for API client
    └── test_integration.py   # Integration tests
```

## Microsoft Foundry Local انٹیگریشن

یہ نمونہ Foundry Local v2.5.0 Python SDK کے طریقۂ کار پر عمل کرتا ہے:

1. **SDK انٹیگریشن**: ابتدا کرتا ہے `Configuration` اور استعمال کرتا ہے `FoundryLocalManager` سنگلٹن
2. **REST اینڈپوائنٹس**: براہِ راست کالز `/v1/chat/completions` اور دیگر اینڈپوائنٹس کو
3. **توثیق**: مقامی سروس کی API کلید کی قدر استعمال کرتا ہے `none`
4. **ماڈل مینجمنٹ**: ماڈل ہینڈلز کے ذریعے کیٹلاگ میں تلاش، ڈاؤن لوڈ، لوڈ اور اَن لوڈ
5. **خرابیوں کا انتظام**: Microsoft کی تجویز کردہ خرابی کے کوڈز اور جوابات

## شروع کریں

1. **انحصارات انسٹال کریں**
   ```bash
   pip install -r requirements.txt
   ```

2. **بنیادی مثال چلائیں**
   ```bash
   python examples/basic_usage.py
   ```

3. **اسٹریمنگ آزمائیں**
   ```bash
   python examples/streaming.py
   ```

4. **پروڈکشن سیٹ اپ**
   ```bash
   python examples/production.py
   ```

## ترتیب

حسبِ ضرورت بنانے کے لیے ماحول کے متغیرات:
- `FOUNDRY_MODEL`: استعمال کرنے کے لیے طے شدہ ماڈل (طے شدہ: "qwen3-0.6b")
- `FOUNDRY_TIMEOUT`: درخواست کا ٹائم آؤٹ، سیکنڈز میں (طے شدہ: 30)
- `FOUNDRY_RETRIES`: دوبارہ کوششوں کی تعداد (طے شدہ: 3)
- `FOUNDRY_LOG_LEVEL`: لاگنگ کی سطح (طے شدہ: "INFO")

## بہترین طریقے

1. **کنکشن مینجمنٹ**: بہتر کارکردگی کے لیے HTTP کنکشنز دوبارہ استعمال کریں
2. **خرابیوں کا انتظام**: ایکسپونینشل بیک آف کے ساتھ دوبارہ کوشش کی مناسب منطق نافذ کریں
3. **وسائل کی نگرانی**: ماڈل کے میموری استعمال اور کارکردگی پر نظر رکھیں
4. **سیکیورٹی**: مقامی سروسز کے لیے بھی مناسب توثیق استعمال کریں
5. **ٹیسٹنگ**: یونٹ اور انٹیگریشن، دونوں قسم کے ٹیسٹ شامل کریں

## مسائل کا ازالہ

### عام مسائل

**سروس جواب نہیں دے رہی**
```bash
# The sample starts the optional service and reads its URL from manager.urls.
```

**ماڈل لوڈ کرنے کے مسائل**
```bash
# Inspect aliases with manager.catalog.list_models(); the sample downloads the selected alias.
```

**کنکشن کی خرابیاں**
- جانچیں کہ منتخب کردہ ماڈل کا عرف SDK کیٹلاگ میں موجود ہے
- فائر وال کی ترتیبات چیک کریں
- یقینی بنائیں کہ توثیق کے ہیڈرز درست ہیں

## کارکردگی کی بہتری

1. **کنکشن پولنگ**: متعدد درخواستوں کے لیے سیشن آبجیکٹس استعمال کریں
2. **غیر ہم وقتی آپریشنز**: متوازی درخواستوں کے لیے asyncio سے فائدہ اٹھائیں
3. **کیشنگ**: جہاں مناسب ہو، ماڈل کے جوابات کیش کریں
4. **نگرانی**: جواب کے اوقات پر نظر رکھیں اور ٹائم آؤٹس کو حسبِ ضرورت ایڈجسٹ کریں

## سیکھنے کے نتائج

یہ نمونہ مکمل کرنے کے بعد، آپ سمجھ سکیں گے:
- Foundry Local کے ساتھ براہِ راست REST API انٹیگریشن
- حسبِ ضرورت HTTP کلائنٹ کے نفاذ کے طریقے
- پروڈکشن کے لیے تیار خرابیوں کا انتظام اور نگرانی
- Microsoft Foundry Local سروس کا آرکیٹیکچر
- مقامی AI سروسز کے لیے کارکردگی بہتر بنانے کی تکنیکیں

## اگلے اقدامات

- نمونہ 08 دریافت کریں: Windows 11 چیٹ ایپلی کیشن
- نمونہ 09 آزمائیں: ملٹی ایجنٹ آرکیسٹریشن
- نمونہ 10 سیکھیں: Foundry Local بطور Tools انٹیگریشن

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->