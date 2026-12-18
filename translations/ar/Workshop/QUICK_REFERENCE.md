# بطاقة مرجعية سريعة لعينات ورشة العمل

**آخر تحديث**: 8 أكتوبر 2025

---

## 🚀 البدء السريع

```bash
# 1. Ensure Foundry Local is running
foundry server status
foundry run qwen3-0.6b

# 2. Install dependencies
pip install -r Workshop/requirements.txt

# 3. Run a sample
cd Workshop/samples
python -m session01.chat_bootstrap "What is edge AI?"
```

---

## 📂 نظرة عامة على العينات

| الجلسة | العينة | الغرض | الوقت |
|---------|--------|---------|------|
| 01 | `chat_bootstrap.py` | محادثة أساسية مع البث | ~30 ثانية |
| 02 | `rag_pipeline.py` | RAG باستخدام التضمينات | ~45 ثانية |
| 02 | `rag_eval_ragas.py` | تقييم RAG | ~60 ثانية |
| 03 | `benchmark_oss_models.py` | قياس أداء النماذج | ~دقيقتان |
| 04 | `model_compare.py` | SLM مقابل LLM | ~45 ثانية |
| 05 | `agents_orchestrator.py` | نظام متعدد الوكلاء | ~60 ثانية |
| 06 | `models_router.py` | توجيه النوايا | ~45 ثانية |
| 06 | `models_pipeline.py` | مسار عمل متعدد الخطوات | ~60 ثانية |

---

## 🛠️ متغيرات البيئة

### أساسية
```bash
# Choose model
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b

# Connect to an existing service (optional)
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1

# Or bind the local SDK service to a custom port
set FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Show token usage
set SHOW_USAGE=1
```

### خاصة بكل جلسة
```bash
# Session 02: RAG
set RAG_QUESTION="What is local inference?"
set EMBED_MODEL=sentence-transformers/all-MiniLM-L6-v2

# Session 03: Benchmarking
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=3
set BENCH_STREAM=1

# Session 04: Comparison
set SLM_ALIAS=qwen3-0.6b
set LLM_ALIAS=qwen2.5-7b

# Session 05: Agents
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_QUESTION="Why use edge AI?"

# Session 06: Pipeline
set PIPELINE_TASK="Your task here"
```

---

## ✅ التحقق والاختبار

```bash
# Validate syntax and imports
python scripts/validate_samples.py

# Validate specific session
python scripts/validate_samples.py --session 01

# Run smoke tests
python scripts/test_samples.py --quick

# Verbose testing
python scripts/test_samples.py --verbose
```

---

## 🐛 استكشاف الأخطاء وإصلاحها

### خطأ في الاتصال
```bash
# Check Foundry Local
foundry server status

# Start if needed
foundry server start
foundry run qwen3-0.6b
```

### خطأ في الاستيراد
```bash
# Install missing dependencies
pip install sentence-transformers ragas==0.4.4 datasets

# Or install all
pip install -r Workshop/requirements.txt
```

### النموذج غير موجود
```bash
# List available models
foundry model list

# Download model
foundry model download qwen3-0.6b
```

### بطء الأداء
```bash
# Use smaller model
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b

# Reduce benchmark rounds
set BENCH_ROUNDS=1
```

---

## 📖 أنماط شائعة

### محادثة أساسية
```python
from workshop_utils import chat_once

text, usage = chat_once(
    'phi-4-mini',
    messages=[{"role": "user", "content": "Hello"}],
    max_tokens=100,
    temperature=0.7
)
```

### الحصول على العميل
```python
from workshop_utils import get_client

manager, client, model_id = get_client(
    alias='phi-4-mini',
    endpoint=None  # Auto-detect
)
```

### معالجة الأخطاء
```python
try:
    manager, client, model_id = get_client(alias)
except Exception as e:
    print(f"[ERROR] Failed: {e}")
    print("[INFO] Check: foundry server status")
    sys.exit(1)
```

### البث
```python
stream = client.chat.completions.create(
    model=model_id,
    messages=messages,
    stream=True
)

for chunk in stream:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
```

---

## 📊 اختيار النموذج

| النموذج | الحجم | الأنسب لـ | السرعة |
|-------|------|----------|-------|
| `qwen2.5-0.5b` | 0.5B | تصنيف سريع | ⚡⚡⚡ |
| `qwen2.5-coder-0.5b` | 0.5B | إنشاء التعليمات البرمجية بسرعة | ⚡⚡⚡ |
| `qwen3-1.7b` | 1.7B | الكتابة الإبداعية | ⚡⚡ |
| `phi-3.5-mini` | 3.5B | البرمجة وإعادة الهيكلة | ⚡⚡ |
| `qwen3-0.6b` | 0.6B | الاستخدام العام والتلخيص | ⚡⚡⚡ |
| `phi-4-mini` | 4B | الاستخدام العام والتلخيص | ⚡⚡ |
| `qwen2.5-7b` | 7B | الاستدلال المعقد | ⚡ |

---

## 🔗 الموارد

- **وثائق SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **مرجع سريع**: `Workshop/FOUNDRY_SDK_QUICKREF.md`

---

## 💡 نصائح

1. **خزّن العملاء مؤقتًا**: `workshop_utils` يتولى التخزين المؤقت نيابةً عنك
2. **استخدم نماذج أصغر**: ابدأ بـ `qwen3-0.6b` للاختبار
3. **فعّل إحصاءات الاستخدام**: اضبط `SHOW_USAGE=1` لتتبّع الرموز
4. **المعالجة الدفعية**: عالج مطالبات متعددة بالتتابع
5. **خفّض max_tokens**: يقلّل زمن الاستجابة للاستجابات السريعة

---

## 🎯 مسارات عمل العينات

### اختبر كل شيء
```bash
python scripts/validate_samples.py
python scripts/test_samples.py --quick
```

### قِس أداء النماذج
```bash
cd samples
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=3
python -m session03.benchmark_oss_models
```

### مسار RAG
```bash
cd samples
set RAG_QUESTION="What is RAG?"
python -m session02.rag_pipeline
```

### نظام متعدد الوكلاء
```bash
cd samples
set AGENT_QUESTION="Why edge AI for healthcare?"
python -m session05.agents_orchestrator
```

---

**مساعدة سريعة**: شغّل أي عينة باستخدام `--help` من `samples` الدليل أو تحقّق من سلسلة التوثيق (docstring):
```bash
python -c "import session01.chat_bootstrap; help(session01.chat_bootstrap)"
```

---

**حُدّثت جميع العينات في أكتوبر 2025 وفق أفضل ممارسات Foundry Local SDK** ✨

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->