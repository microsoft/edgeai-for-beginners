# عينة Foundry Local كواجهة API

تستخدم هذه العينة حزمة Python SDK للإصدار 2 من Foundry Local لتحميل نماذج الكتالوج وبدء خدمة HTTP الاختيارية، ثم تعرض أنماط التكامل المباشر عبر HTTP.

## نظرة عامة

استنادًا إلى أنماط Foundry Local الرسمية من Microsoft، توفر هذه العينة ما يلي:
- تكاملًا مباشرًا مع REST API باستخدام FoundryLocalManager
- تنفيذًا مخصصًا لعميل HTTP
- إدارة النماذج ومراقبة سلامة الخدمة
- التعامل مع الاستجابات المتدفقة وغير المتدفقة
- معالجة أخطاء ومنطق إعادة محاولة جاهزان للإنتاج

## المتطلبات الأساسية

1. **تثبيت Foundry Local**
   ```powershell
   # Install from GitHub releases
   winget install Microsoft.FoundryLocal
   ```

2. **تبعيات Python**
   ```bash
   pip install foundry-local-sdk==2.5.0 requests aiohttp
   ```
   استخدم Python من الإصدار 3.11 إلى 3.13 مع متطلبات Module08 المشتركة.

## البنية

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Your App      │───▶│  REST API Client │───▶│  Foundry Local  │
│                 │    │                  │    │   Service       │
│ - Custom Logic  │    │ - HTTP Requests  │    │ - Model Loading │
│ - Business Rules│    │ - Authentication │    │ - Inference     │
│ - Data Pipeline │    │ - Error Handling │    │ - Health Check  │
└─────────────────┘    └──────────────────┘    └─────────────────┘
```

## الميزات الرئيسية

### 1. **التكامل المباشر عبر HTTP**
- استدعاءات REST API خالصة دون تبعيات SDK
- مصادقة وترويسات مخصصة
- تحكم كامل في معالجة/الطلبات والاستجابات

### 2. **إدارة النماذج**
- تحميل النماذج وإلغاء تحميلها ديناميكيًا
- مراقبة سلامة الخدمة والتحقق من الحالة
- جمع مقاييس الأداء

### 3. **أنماط جاهزة للإنتاج**
- آليات إعادة المحاولة مع تراجع أسي
- قاطع دائرة لتحمل الأعطال
- تسجيل ومراقبة شاملان

### 4. **معالجة مرنة للاستجابات**
- استجابات متدفقة للتطبيقات في الوقت الفعلي
- معالجة دفعية للسيناريوهات ذات معدل النقل العالي
- تحليل الاستجابات والتحقق منها بصورة مخصصة

## أمثلة الاستخدام

### تكامل API أساسي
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

### تكامل البث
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

### مراقبة سلامة الخدمة
```python
# Check service health
health = await client.health_check()
print(f"Service Status: {health.status}")
print(f"Active Models: {health.loaded_models}")
print(f"Memory Usage: {health.memory_usage}")
```

## بنية الملفات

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

## التكامل مع Microsoft Foundry Local

تتبع هذه العينة نمط Python SDK للإصدار 2.5.0 من Foundry Local:

1. **تكامل SDK**: يهيّئ `Configuration` ويستخدم `FoundryLocalManager` المثيل الوحيد
2. **نقاط نهاية REST**: استدعاءات مباشرة إلى `/v1/chat/completions` ونقاط النهاية الأخرى
3. **المصادقة**: يستخدم قيمة مفتاح API الخاص بالخدمة المحلية `none`
4. **إدارة النماذج**: البحث في الكتالوج والتنزيل والتحميل وإلغاء التحميل عبر مقابض النماذج
5. **معالجة الأخطاء**: رموز الأخطاء والاستجابات التي توصي بها Microsoft

## بدء الاستخدام

1. **تثبيت التبعيات**
   ```bash
   pip install -r requirements.txt
   ```

2. **تشغيل المثال الأساسي**
   ```bash
   python examples/basic_usage.py
   ```

3. **تجربة البث**
   ```bash
   python examples/streaming.py
   ```

4. **إعداد الإنتاج**
   ```bash
   python examples/production.py
   ```

## الإعدادات

متغيرات البيئة للتخصيص:
- `FOUNDRY_MODEL`: النموذج الافتراضي المراد استخدامه (القيمة الافتراضية: "qwen3-0.6b")
- `FOUNDRY_TIMEOUT`: مهلة الطلب بالثواني (القيمة الافتراضية: 30)
- `FOUNDRY_RETRIES`: عدد محاولات إعادة المحاولة (القيمة الافتراضية: 3)
- `FOUNDRY_LOG_LEVEL`: مستوى التسجيل (القيمة الافتراضية: "INFO")

## أفضل الممارسات

1. **إدارة الاتصالات**: أعِد استخدام اتصالات HTTP لتحسين الأداء
2. **معالجة الأخطاء**: نفّذ منطقًا مناسبًا لإعادة المحاولة مع تراجع أسي
3. **مراقبة الموارد**: تابع استخدام ذاكرة النموذج وأداءه
4. **الأمان**: استخدم المصادقة المناسبة حتى مع الخدمات المحلية
5. **الاختبار**: ضمّن اختبارات الوحدات واختبارات التكامل

## استكشاف الأخطاء وإصلاحها

### المشكلات الشائعة

**الخدمة لا تستجيب**
```bash
# The sample starts the optional service and reads its URL from manager.urls.
```

**مشكلات تحميل النموذج**
```bash
# Inspect aliases with manager.catalog.list_models(); the sample downloads the selected alias.
```

**أخطاء الاتصال**
- تحقق من وجود الاسم المستعار للنموذج المحدد في كتالوج SDK
- تحقق من إعدادات جدار الحماية
- تأكد من صحة ترويسات المصادقة

## تحسين الأداء

1. **تجميع الاتصالات**: استخدم كائنات الجلسات لإجراء طلبات متعددة
2. **العمليات غير المتزامنة**: استفد من asyncio لإجراء طلبات متزامنة
3. **التخزين المؤقت**: خزّن استجابات النموذج مؤقتًا عند الاقتضاء
4. **المراقبة**: تابع أزمنة الاستجابة واضبط مهل الانتظار

## نواتج التعلم

بعد إكمال هذه العينة، ستفهم ما يلي:
- التكامل المباشر مع REST API باستخدام Foundry Local
- أنماط تنفيذ عميل HTTP مخصص
- معالجة الأخطاء والمراقبة الجاهزتان للإنتاج
- بنية خدمة Microsoft Foundry Local
- تقنيات تحسين أداء خدمات الذكاء الاصطناعي المحلية

## الخطوات التالية

- استكشف العينة 08: تطبيق دردشة Windows 11
- جرّب العينة 09: تنسيق الوكلاء المتعددين
- تعرّف على العينة 10: تكامل Foundry Local كأدوات

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->