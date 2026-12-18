# دليل البدء السريع لورشة العمل

## المتطلبات الأساسية

### 1. تثبيت Foundry Local

اتبع دليل التثبيت الرسمي:
https://github.com/microsoft/Foundry-Local

```bash
# Start Foundry Local service
foundry server start

# Load a small CPU-capable model
foundry run qwen3-0.6b

# Verify service is running
foundry server status
```

### 2. تثبيت تبعيات Python

من مجلد ورشة العمل:

```bash
# Create virtual environment (recommended)
python -m venv .venv

# Activate virtual environment
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# Install requirements
pip install -r requirements.txt
```

## تشغيل عينات ورشة العمل

### الجلسة 01: محادثة أساسية

```bash
cd Workshop/samples
python -m session01.chat_bootstrap "What are the benefits of local AI?"
```

**متغيرات البيئة:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
```

### الجلسة 02: مسار RAG

```bash
cd Workshop/samples
python -m session02.rag_pipeline
```

**متغيرات البيئة:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set RAG_QUESTION="Why use RAG with local inference?"
set EMBED_MODEL=sentence-transformers/all-MiniLM-L6-v2
```

### الجلسة 02: تقييم RAG (Ragas)

```bash
cd Workshop/samples
python -m session02.rag_eval_ragas
```

**ملاحظة**: يتطلب تثبيت تبعيات إضافية باستخدام `requirements.txt`

### الجلسة 03: قياس الأداء

```bash
cd Workshop/samples
python -m session03.benchmark_oss_models
```

**متغيرات البيئة:**
```bash
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=5
set BENCH_PROMPT="Explain RAG briefly"
set BENCH_STREAM=1
```

**المخرجات**: JSON يتضمن مقاييس زمن الاستجابة ومعدل النقل وزمن ظهور الرمز المميز الأول

### الجلسة 04: مقارنة النماذج

```bash
cd Workshop/samples
python -m session04.model_compare
```

**متغيرات البيئة:**
```bash
set SLM_ALIAS=qwen3-0.6b
set LLM_ALIAS=qwen2.5-7b
set COMPARE_PROMPT="List 5 benefits of local AI inference"
```

### الجلسة 05: تنسيق عمل الوكلاء المتعددين

```bash
cd Workshop/samples
python -m session05.agents_orchestrator
```

**متغيرات البيئة:**
```bash
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=qwen3-0.6b
set AGENT_QUESTION="Explain why edge AI matters for compliance"
```

### الجلسة 06: موجّه النماذج

```bash
cd Workshop/samples
python -m session06.models_router
```

**اختبار منطق التوجيه** مع نوايا متعددة (البرمجة، التلخيص، التصنيف)

### الجلسة 06: مسار العمل

```bash
python -m session06.models_pipeline
```

**مسار عمل معقد متعدد الخطوات** يتضمن التخطيط والتنفيذ والتحسين

## البرامج النصية

### تصدير تقرير قياس الأداء

```bash
cd Workshop/scripts
python export_benchmark_markdown.py \
    --models "qwen3-0.6b,qwen2.5-0.5b" \
    --prompt "Explain RAG briefly" \
    --rounds 3 \
    --output benchmark_report.md
```

**المخرجات**: جدول Markdown ومقاييس JSON

### أنماط واجهة سطر الأوامر لفحص Markdown

```bash
python lint_markdown_cli.py --verbose
```

**الغرض**: اكتشاف أنماط واجهة سطر الأوامر المتوقفة في الوثائق

## الاختبار

### اختبارات التحقق السريع

```bash
cd Workshop
python -m tests.smoke
```

**الاختبارات**: الوظائف الأساسية للعينات الرئيسية

## استكشاف الأخطاء وإصلاحها

### الخدمة لا تعمل

```bash
# Check status
foundry server status

# Start if not running
foundry server start

# Load a model
foundry run phi-4-mini
```

### أخطاء استيراد الوحدات

```bash
# Ensure virtual environment is activated
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# Reinstall dependencies
pip install -r requirements.txt
```

### أخطاء الاتصال

```bash
# Check endpoint
foundry server status

# Set explicit endpoint if needed
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>
```

### النموذج غير موجود

```bash
# List available models
foundry model list

# Download and run a model
foundry run phi-4-mini
```

## مرجع متغيرات البيئة

### الإعدادات الأساسية
| المتغير | القيمة الافتراضية | الوصف |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | تختلف | اسم مستعار للنموذج المراد استخدامه |
| `FOUNDRY_LOCAL_ENDPOINT` | (فارغ) | الاتصال بخدمة متوافقة مع OpenAI موجودة |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | عنوان ربط اختياري لخدمة SDK محلية |
| `SHOW_USAGE` | `0` | عرض إحصاءات استخدام الرموز المميزة |
| `RETRY_ON_FAIL` | `1` | تفعيل منطق إعادة المحاولة |
| `RETRY_BACKOFF` | `1.0` | التأخير الأولي لإعادة المحاولة (ثوانٍ) |

### خاص بكل جلسة
| المتغير | القيمة الافتراضية | الوصف |
|----------|---------|-------------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | نموذج التضمين |
| `RAG_QUESTION` | راجع العينة | سؤال اختبار RAG |
| `BENCH_MODELS` | تختلف | نماذج مفصولة بفواصل |
| `BENCH_ROUNDS` | `3` | تكرارات قياس الأداء |
| `BENCH_PROMPT` | راجع العينة | موجه قياس الأداء |
| `BENCH_STREAM` | `0` | قياس زمن الاستجابة حتى الرمز المميز الأول |
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | نموذج الوكيل الأساسي |
| `AGENT_MODEL_EDITOR` | أساسي | نموذج وكيل التحرير |
| `SLM_ALIAS` | `qwen3-0.6b` | نموذج لغوي صغير |
| `LLM_ALIAS` | `qwen2.5-7b` | نموذج لغوي كبير |
| `COMPARE_PROMPT` | راجع العينة | موجه المقارنة |

## النماذج الموصى بها

### التطوير والاختبار
- **qwen3-0.6b** - نقطة بداية صغيرة مناسبة لوحدة المعالجة المركزية
- **phi-4-mini** - توازن بين الجودة والسرعة
- **qwen2.5-0.5b** - سريع جدًا للتصنيف
- **qwen3-1.7b** - خيار أكبر من Qwen 3

### سيناريوهات الإنتاج
- **phi-4-mini** - متعدد الأغراض
- **qwen2.5-coder-0.5b** - إنشاء التعليمات البرمجية
- **qwen2.5-7b** - استجابات عالية الجودة

## وثائق SDK

- **Foundry Local**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python

## الحصول على المساعدة

1. تحقق من حالة الخدمة: `foundry server status`
2. عرض السجلات: تحقق من سجلات خدمة Foundry Local
3. تحقق من وثائق SDK: https://github.com/microsoft/Foundry-Local
4. راجع التعليمات البرمجية للعينة: تحتوي جميع العينات على سلاسل توثيق مفصلة

## الخطوات التالية

1. أكمل جميع جلسات ورشة العمل بالترتيب
2. جرّب نماذج مختلفة
3. عدّل العينات لتناسب حالات الاستخدام الخاصة بك

---

**آخر تحديث**: 2025-01-08  
**إصدار ورشة العمل**: الأحدث  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->