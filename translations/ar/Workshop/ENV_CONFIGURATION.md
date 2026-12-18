# دليل تكوين البيئة

## نظرة عامة

تستخدم عينات Workshop متغيرات البيئة للتكوين، وتُجمع إعداداتها في `.env` الملف الموجود في جذر المستودع. وهذا يتيح تخصيصها بسهولة دون تعديل الشيفرة.

## البدء السريع

### 1. التحقق من المتطلبات الأساسية

```bash
# Check Foundry Local is installed
foundry --version

# Check service is running
foundry server status

# Load a model
foundry run qwen3-0.6b
```

### 2. تكوين البيئة

إن ملف `.env` مُعدّ مسبقًا بقيم افتراضية مناسبة. لن يحتاج معظم المستخدمين إلى تغيير أي شيء.

**اختياري**: راجع الإعدادات وخصّصها:
```bash
# Edit .env file
notepad .env  # Windows
nano .env     # macOS/Linux
```

### 3. تطبيق التكوين

**لبرامج Python النصية:**
```bash
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
# Environment variables automatically loaded
```

**لدفاتر الملاحظات:**
```python
# Restart kernel after .env changes
# Variables are loaded when cells execute
```

## مرجع متغيرات البيئة

### التكوين الأساسي

| المتغير | القيمة الافتراضية | الوصف |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | `qwen3-0.6b` | النموذج الافتراضي للعينات |
| `FOUNDRY_LOCAL_ENDPOINT` | (فارغ) | الاتصال بخدمة متوافقة مع OpenAI موجودة |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | عنوان URL اختياري لربط خدمة الويب الخاصة بـ SDK المحلي |
| `PYTHONPATH` | مسارات Workshop | مسار البحث عن وحدات Python |

**متى يجب تعيينه FOUNDRY_LOCAL_ENDPOINT:**
- مثيل Foundry Local بعيد
- استخدم HTTPS للمضيفين غير المحليين؛ ولا يُقبل HTTP إلا مع localhost أو عنوان IP للاتصال الحلقي.

**مثال:**
```bash
# Local custom bind port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Remote instance
FOUNDRY_LOCAL_ENDPOINT=https://192.168.1.50:<port>/v1
```

### متغيرات خاصة بالجلسات

#### الجلسة 02: مسار RAG
| المتغير | القيمة الافتراضية | الغرض |
|----------|---------|---------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | نموذج التضمين |
| `RAG_QUESTION` | مُعدّ مسبقًا | سؤال الاختبار |

#### الجلسة 03: قياس الأداء
| المتغير | القيمة الافتراضية | الغرض |
|----------|---------|---------|
| `BENCH_MODELS` | `qwen3-0.6b,qwen2.5-0.5b` | النماذج المطلوب قياس أدائها |
| `BENCH_ROUNDS` | `3` | عدد التكرارات لكل نموذج |
| `BENCH_PROMPT` | مُعدّ مسبقًا | مطالبة الاختبار |
| `BENCH_STREAM` | `0` | قياس زمن الاستجابة حتى الرمز الأول |

#### الجلسة 04: مقارنة النماذج
| المتغير | القيمة الافتراضية | الغرض |
|----------|---------|---------|
| `SLM_ALIAS` | `qwen3-0.6b` | نموذج لغوي صغير |
| `LLM_ALIAS` | `qwen2.5-7b` | نموذج لغوي كبير |
| `COMPARE_PROMPT` | مُعدّ مسبقًا | مطالبة المقارنة |
| `COMPARE_RETRIES` | `2` | محاولات إعادة المحاولة |

#### الجلسة 05: تنسيق الوكلاء المتعددين
| المتغير | القيمة الافتراضية | الغرض |
|----------|---------|---------|
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | نموذج وكيل البحث |
| `AGENT_MODEL_EDITOR` | `qwen3-0.6b` | نموذج وكيل التحرير |
| `AGENT_QUESTION` | مُعدّ مسبقًا | سؤال الاختبار |

### تكوين الموثوقية

| المتغير | القيمة الافتراضية | الغرض |
|----------|---------|---------|
| `SHOW_USAGE` | `1` | طباعة استخدام الرموز |
| `RETRY_ON_FAIL` | `1` | تمكين منطق إعادة المحاولة |
| `RETRY_BACKOFF` | `1.0` | التأخير بين المحاولات (ثوانٍ) |

## التكوينات الشائعة

### إعداد التطوير (تكرار سريع)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen3-0.6b
BENCH_MODELS=qwen3-0.6b
SHOW_USAGE=1
```

### إعداد الإنتاج (التركيز على الجودة)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen2.5-7b
AGENT_MODEL_PRIMARY=phi-4-mini
AGENT_MODEL_EDITOR=qwen2.5-7b
SHOW_USAGE=0
```

### إعداد قياس الأداء
```bash
BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b,qwen2.5-7b
BENCH_ROUNDS=5
BENCH_STREAM=1
```

### تخصيص أدوار الوكلاء المتعددين
```bash
AGENT_MODEL_PRIMARY=qwen3-0.6b        # Small default model
AGENT_MODEL_EDITOR=qwen2.5-7b         # Quality for editing
```

### التطوير عن بُعد
```bash
FOUNDRY_LOCAL_ENDPOINT=https://dev-server.local:<port>/v1
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
```

## النماذج الموصى بها

### حسب حالة الاستخدام

**متعدد الأغراض:**
- `phi-4-mini` - توازن بين الجودة والسرعة

**استجابات سريعة:**
- `qwen2.5-0.5b` - سريع جدًا، ومناسب للتصنيف
- `phi-4-mini` - سريع بجودة جيدة

**جودة عالية:**
- `qwen2.5-7b` - أفضل جودة، مع استهلاك أكبر للموارد
- `phi-4-mini` - جودة جيدة، مع موارد أقل

**توليد الشيفرة:**
- `qwen2.5-coder-0.5b` - متخصص في الشيفرة
- `phi-4-mini` - برمجة متعددة الأغراض

### حسب الموارد المتاحة

**موارد محدودة (< ذاكرة RAM بسعة 8GB):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-0.5b
SLM_ALIAS=qwen2.5-0.5b
LLM_ALIAS=phi-4-mini
```

**موارد متوسطة (ذاكرة RAM بسعة 8-16GB):**
```bash
FOUNDRY_LOCAL_ALIAS=phi-4-mini
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-7b
```

**موارد وفيرة (ذاكرة RAM بسعة 16GB أو أكثر):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-7b
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-14b
```

## التكوين المتقدم

### نقاط نهاية مخصصة

```bash
# Connect to an existing service
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>

# Remote staging service
FOUNDRY_LOCAL_ENDPOINT=https://staging.internal:<port>/v1

# Remote production service
FOUNDRY_LOCAL_ENDPOINT=https://prod.internal:<port>/v1

# To change the local SDK service's listening address instead:
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>
```

### درجة الحرارة وأخذ العينات (تجاوز الإعدادات في الشيفرة)

```python
# In your scripts/notebooks
os.environ['TEMPERATURE'] = '0.7'
os.environ['TOP_P'] = '0.9'
```

### إعداد Azure OpenAI الهجين

```bash
# Use local for development
FOUNDRY_LOCAL_ALIAS=phi-4-mini

# Configure Azure for production fallback
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
AZURE_OPENAI_API_KEY=your-key-here
```

تستخدم عينات سحابة Azure واجهة Foundry Models v1 API المتاحة عمومًا عبر
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`؛ ولا يلزم تعيين `api-version` كإعداد ذي تاريخ محدد.
اطّلع على [دورة حياة v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

## استكشاف الأخطاء وإصلاحها

### لم تُحمّل متغيرات البيئة

**الأعراض:**
- تستخدم البرامج النصية نماذج غير صحيحة
- أخطاء الاتصال
- لم يتم التعرف على المتغيرات

**الحلول:**
```bash
# 1. Verify .env exists in repository root
ls -la .env  # macOS/Linux
dir .env     # Windows

# 2. Check file is not .env.txt (Windows)
# Ensure no hidden extension

# 3. For notebooks: Restart kernel
# Kernel > Restart

# 4. For scripts: Check working directory
pwd  # Should be in Workshop or repository root
```

### مشكلات الاتصال بالخدمة

**الأعراض:**
- أخطاء «رفض الاتصال»
- «الخدمة غير متاحة»
- أخطاء انتهاء المهلة

**الحلول:**
```bash
# 1. Check service status
foundry server status

# 2. Start if not running
foundry server start

# 3. Verify endpoint
# Check port in status output
foundry server status | grep "Port"

# 4. Update .env if needed
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>
```

### النموذج غير موجود

**الأعراض:**
- أخطاء «النموذج غير موجود»
- «لم يتم التعرف على الاسم المستعار»

**الحلول:**
```bash
# 1. List available models
foundry model list

# 2. Load required model
foundry run phi-4-mini

# 3. Update .env with available model
FOUNDRY_LOCAL_ALIAS=<available-model>
```

### أخطاء الاستيراد

**الأعراض:**
- أخطاء «الوحدة غير موجودة»

**الحلول:**

```bash
# 1. Activate virtual environment
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# 2. Install dependencies
pip install -r requirements.txt
```

## اختبار التكوين

### التحقق من تحميل البيئة

```python
# test_env.py
import os
from dotenv import load_dotenv

load_dotenv()

print("Core Configuration:")
print(f"  FOUNDRY_LOCAL_ALIAS: {os.getenv('FOUNDRY_LOCAL_ALIAS')}")
print(f"  FOUNDRY_LOCAL_ENDPOINT: {os.getenv('FOUNDRY_LOCAL_ENDPOINT') or 'auto'}")

print("\nSession 04:")
print(f"  SLM_ALIAS: {os.getenv('SLM_ALIAS')}")
print(f"  LLM_ALIAS: {os.getenv('LLM_ALIAS')}")

print("\nSession 05:")
print(f"  AGENT_MODEL_PRIMARY: {os.getenv('AGENT_MODEL_PRIMARY')}")
print(f"  AGENT_MODEL_EDITOR: {os.getenv('AGENT_MODEL_EDITOR')}")
```

### اختبار الاتصال بـ Foundry Local

```python
# test_connection.py
import os
from foundry_local_sdk import Configuration, FoundryLocalManager

alias = os.getenv('FOUNDRY_LOCAL_ALIAS', 'qwen3-0.6b')
endpoint = os.getenv('FOUNDRY_LOCAL_BIND_URL', 'http://127.0.0.1:0').rstrip('/')
if endpoint.endswith('/v1'):
    endpoint = endpoint[:-3]

try:
    config = Configuration(
        app_name="edgeai-for-beginners-workshop",
        web=Configuration.WebService(urls=endpoint),
    )
    FoundryLocalManager.initialize(config)
    manager = FoundryLocalManager.instance
    model = manager.catalog.get_model(alias)
    if model is None:
        raise ValueError(f"Model {alias!r} was not found in the catalog")
    model.download()
    model.load()
    manager.start_web_service()
    print(f"✓ Connected to {manager.urls[0]}/v1")
    print(f"✓ Model: {model.id}")
except Exception as e:
    print(f"✗ Connection failed: {e}")
```

## أفضل ممارسات الأمان

### 1. لا تُضمّن الأسرار أبدًا في المستودع

```bash
# .gitignore should include:
.env
.env.local
*.key
```

### 2. استخدم ملفات .env منفصلة

```bash
.env              # Default configuration
.env.local        # Local overrides (gitignored)
.env.production   # Production config (secure storage)
```

### 3. أَعد تدوير مفاتيح API

```bash
# For Azure OpenAI or other cloud services
# Regularly rotate keys and update .env
```

### 4. استخدم تكوينًا خاصًا بكل بيئة

```bash
# Connect to an existing development service
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1

# Or bind the local SDK web service to a custom port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Production (use secrets management)
FOUNDRY_LOCAL_ENDPOINT=${PROD_FOUNDRY_ENDPOINT}
```

## وثائق SDK

- **المستودع الرئيسي**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **وثائق API**: راجع مستودع SDK للاطلاع على أحدث المعلومات

## موارد إضافية

- `QUICK_START.md` - دليل البدء
- `Workshop/samples/*/README.md` - أدلة خاصة بالعينات

---

**آخر تحديث**: 2025-01-08  
**الإصدار**: 2.0  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->