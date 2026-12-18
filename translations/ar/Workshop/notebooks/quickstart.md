# دفاتر ورشة العمل - دليل البدء السريع

## جدول المحتويات

- [المتطلبات الأساسية](#prerequisites)
- [الإعداد الأولي](#initial-setup)
- [الجلسة 04: مقارنة النماذج](#session-04-model-comparison)
- [الجلسة 05: منسّق متعدد الوكلاء](#session-05-multi-agent-orchestrator)
- [الجلسة 06: توجيه النماذج المستند إلى النية](#session-06-intent-based-model-routing)
- [متغيرات البيئة](#environment-variables)
- [الأوامر الشائعة](#common-commands)

---

## المتطلبات الأساسية

### 1. تثبيت Foundry Local

**Windows:**
```bash
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**التحقق من التثبيت:**
```bash
foundry --version
```

### 2. تثبيت تبعيات Python

```bash
cd Workshop
pip install -r requirements.txt
```

أو ثبّتها كلًّا على حدة:
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0" numpy requests
```

---

## الإعداد الأولي

### بدء تشغيل خدمة Foundry Local

**مطلوب قبل تشغيل أي دفتر ملاحظات:**

```bash
# Start the service
foundry server start

# Verify it's running
foundry server status
```

المخرجات المتوقعة:
```
✅ Service started successfully
Endpoint: http://localhost:<port>
```

### تنزيل النماذج وتحميلها

تستخدم دفاتر الملاحظات هذه النماذج افتراضيًا:

```bash
# Download models (first time only - may take several minutes)
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini
foundry model download qwen2.5-0.5b

# Load models into memory
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

### التحقق من الإعداد

```bash
# List loaded models
foundry model list

# Check service health
curl http://localhost:<port>/v1/models
```

---

## الجلسة 04: مقارنة النماذج

### الغرض
مقارنة الأداء بين نماذج اللغة الصغيرة (SLM) ونماذج اللغة الكبيرة (LLM).

### الإعداد السريع

```bash
# Start service (if not already running)
foundry server start

# Load required models
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

### تشغيل دفتر الملاحظات

1. **افتح** `session04_model_compare.ipynb` في VS Code أو Jupyter
2. **أعد تشغيل النواة** (النواة ← إعادة تشغيل النواة)
3. **شغّل كل الخلايا** بالترتيب

### الإعدادات الرئيسية

**النماذج الافتراضية:**
- **SLM:** `phi-4-mini` (~ذاكرة RAM بسعة 4GB، أسرع)
- **LLM:** `qwen2.5-1.5b` (~ذاكرة بسعة 3GB، محسّن للاستخدام مع الذاكرة)

**متغيرات البيئة (اختياري):**
```python
import os
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'
```

### المخرجات المتوقعة

```
================================================================================
COMPARISON SUMMARY
================================================================================
Alias                Latency(s)      Tokens     Route
--------------------------------------------------------------------------------
phi-4-mini           1.234           150        chat.completions
qwen2.5-1.5b           2.456           180        chat.completions
================================================================================

💡 SLM is 1.99x faster than LLM for this prompt
```

### التخصيص

**استخدام نماذج مختلفة:**
```python
os.environ['SLM_ALIAS'] = 'phi-3.5-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
```

**موجّه مخصص:**
```python
os.environ['COMPARE_PROMPT'] = 'Explain quantum computing in simple terms'
```

### قائمة التحقق

- [ ] تعرض الخلية 12 النماذج الصحيحة (phi-4-mini, qwen2.5-1.5b)
- [ ] تعرض الخلية 12 نقطة النهاية الصحيحة (المنفذ <port>)
- [ ] يجتاز فحص التشخيص في الخلية 16 (✅ الخدمة قيد التشغيل)
- [ ] يجتاز فحص ما قبل التشغيل في الخلية 20 (كلا النموذجين يعملان)
- [ ] تكتمل المقارنة في الخلية 22 مع قيم زمن الاستجابة
- [ ] يعرض التحقق في الخلية 24 🎉 اجتازت جميع الفحوصات!

### الوقت التقديري
- **التشغيل الأول:** 5-10 دقائق (بما في ذلك تنزيل النماذج)
- **عمليات التشغيل اللاحقة:** 1-2 دقيقة

---

## الجلسة 05: منسّق متعدد الوكلاء

### الغرض
عرض التعاون بين عدة وكلاء باستخدام Foundry Local SDK، حيث يعمل الوكلاء معًا لإنتاج مخرجات محسّنة.

### الإعداد السريع

```bash
# Start service
foundry server start

# Load models
foundry run phi-4-mini  # Primary model
foundry run qwen2.5-7b  # Optional: higher quality editor
```

### تشغيل دفتر الملاحظات

1. **افتح** `session05_agents_orchestrator.ipynb`
2. **أعد تشغيل النواة**
3. **شغّل كل الخلايا** بالترتيب

### الإعدادات الرئيسية

**الإعداد الافتراضي (النموذج نفسه لكلا الوكيلين):**
```python
PRIMARY_ALIAS = 'phi-4-mini'
EDITOR_ALIAS = 'phi-4-mini'  # Uses same model
```

**الإعداد المتقدم (نماذج مختلفة):**
```python
import os
os.environ['AGENT_MODEL_PRIMARY'] = 'phi-4-mini'     # Fast for research
os.environ['AGENT_MODEL_EDITOR'] = 'qwen2.5-7b'      # High quality for editing
```

### البنية

```
User Question
    ↓
Researcher Agent (phi-4-mini)
  → Gathers bullet points
    ↓
Editor Agent (phi-4-mini or qwen2.5-7b)
  → Refines into executive summary
    ↓
Final Output
```

### المخرجات المتوقعة

```
================================================================================
[Pipeline] Question: Explain why edge AI matters for compliance.
================================================================================

[Stage 1: Research]
Output: • Edge AI processes data locally, reducing transmission...

[Stage 2: Editorial Refinement]
Output: Executive Summary: Edge AI enhances compliance by keeping data...

[FINAL OUTPUT]
Executive Summary: Edge AI enhances compliance by keeping sensitive data
on-premises and reduces latency through local processing.

[METADATA]
Models used: {'researcher': 'phi-4-mini', 'editor': 'phi-4-mini'}
```

### التوسعات

**إضافة مزيد من الوكلاء:**
```python
critic = Agent(
    name='Critic',
    system='Review content for accuracy',
    client=client,
    model_id=model_id
)
```

**الاختبار على دفعات:**
```python
test_questions = [
    "What are benefits of local AI?",
    "How does RAG improve accuracy?",
]

for q in test_questions:
    result = pipeline(q, verbose=False)
    print(result['final'])
```

### الوقت التقديري
- **التشغيل الأول:** 3-5 دقائق
- **عمليات التشغيل اللاحقة:** 1-2 دقيقة لكل سؤال

---

## الجلسة 06: توجيه النماذج المستند إلى النية

### الغرض
توجيه المطالبات بذكاء إلى نماذج متخصصة استنادًا إلى النية المكتشفة.

### الإعداد السريع

```bash
# Start service
foundry server start

# Load all routing models (CPU variants recommended)
foundry run qwen3-0.6b
foundry run phi-4-mini
foundry run phi-3.5-mini
```

**ملاحظة:** تستخدم الجلسة 06 نماذج CPU افتراضيًا لتحقيق أقصى توافق.

### تشغيل دفتر الملاحظات

1. **افتح** `session06_models_router.ipynb`
2. **أعد تشغيل النواة**
3. **شغّل كل الخلايا** بالترتيب

### الإعدادات الرئيسية

**الكتالوج الافتراضي (نماذج CPU):**
```python
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

**بديل (نماذج GPU):**
```python
# Uncomment GPU catalog in Cell #6 if you have sufficient VRAM (8GB+)
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

### اكتشاف النية

يستخدم موجّه النماذج أنماط regex لاكتشاف النية:

| النية | أمثلة على الأنماط | النموذج الموجّه إليه |
|--------|-----------------|-----------|
| `code` | "refactor", "implement function" | phi-3.5-mini |
| `classification` | "categorize", "classify this" | qwen2.5-0.5b |
| `summarize` | "summarize", "tl;dr" | qwen3-0.6b |
| `general` | كل ما عدا ذلك | qwen3-0.6b |

### المخرجات المتوقعة

```
✓ Using CPU-optimized models (default configuration)
  Models: qwen3-0.6b, qwen2.5-0.5b, phi-3.5-mini

Routing prompts to specialized models...
============================================================

Prompt: Refactor this Python function for readability
  Intent: code           | Model: phi-3.5-mini
  Output: Here's a refactored version...
  Tokens: 156

Prompt: Categorize this email as urgent or normal
  Intent: classification | Model: qwen2.5-0.5b
  Output: Category: Normal
  Tokens: 45

✓ Success! All prompts routed correctly.
```

### التخصيص

**إضافة نية مخصصة:**
```python
import re

# Add to RULES
RULES.append((re.compile('translate|翻译', re.I), 'translation'))

# Add capability to catalog
CATALOG['qwen3-0.6b']['capabilities'].append('translation')
```

**تمكين تتبّع الرموز:**
```python
import os
os.environ['SHOW_USAGE'] = '1'
```

### التبديل إلى نماذج GPU

إذا كانت لديك ذاكرة VRAM بسعة 8GB أو أكثر:

1. في **الخلية #6**, علّق على كتالوج CPU
2. أزل التعليق عن كتالوج GPU
3. حمّل نماذج GPU:
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-0.5b
   foundry run phi-3.5-mini
   ```
4. أعد تشغيل النواة وأعِد تشغيل دفتر الملاحظات

### الوقت التقديري
- **التشغيل الأول:** 5-10 دقائق (تحميل النموذج)
- **عمليات التشغيل اللاحقة:** 30-60 ثانية لكل اختبار

---

## متغيرات البيئة

### الإعداد العام

عيّنها قبل بدء Jupyter/VS Code:

**Windows (موجّه الأوامر):**
```cmd
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
set SHOW_USAGE=1
set RETRY_ON_FAIL=1
```

**Windows (PowerShell):**
```powershell
$env:FOUNDRY_LOCAL_ENDPOINT="http://localhost:<port>/v1"
$env:SHOW_USAGE="1"
$env:RETRY_ON_FAIL="1"
```

**macOS/Linux:**
```bash
export FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
export SHOW_USAGE=1
export RETRY_ON_FAIL=1
```

### الإعداد داخل دفتر الملاحظات

عيّنها في بداية أي دفتر ملاحظات:

```python
import os

# Foundry Local configuration
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'

# Model selection
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'

# Agent models
os.environ['AGENT_MODEL_PRIMARY'] = 'phi-4-mini'
os.environ['AGENT_MODEL_EDITOR'] = 'qwen2.5-7b'

# Debugging
os.environ['SHOW_USAGE'] = '1'       # Show token usage
os.environ['RETRY_ON_FAIL'] = '1'    # Enable retries
os.environ['RETRY_BACKOFF'] = '2.0'  # Retry delay
```

---

## الأوامر الشائعة

### إدارة الخدمة

```bash
# Start service
foundry server start

# Check status
foundry server status

# Stop service
foundry server stop

# View logs
foundry server logs
```

### إدارة النماذج

```bash
# List all available models in catalog
foundry model list

# List loaded models
foundry model list

# Download a model
foundry model download phi-4-mini

# Load a model
foundry run phi-4-mini

# Unload a model
foundry model unload phi-4-mini

# Remove a model
foundry cache remove phi-4-mini

# Get model info
foundry model info phi-4-mini
```

### اختبار نقاط النهاية

```bash
# Check service health
curl http://localhost:<port>/health

# List available models via API
curl http://localhost:<port>/v1/models

# Test model completion
# Use the exact variant ID returned by /v1/models, not the catalog alias.
curl http://localhost:<port>/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "qwen3-0.6b-generic-cpu:4",
    "messages": [{"role":"user","content":"Hello"}],
    "max_tokens": 50
  }'
```

### أوامر التشخيص

```bash
# Check everything
foundry --version
foundry server status
foundry model list
foundry device info

# GPU status (NVIDIA)
nvidia-smi

# NPU status (Qualcomm)
foundry device info
```

---

## أفضل الممارسات

### قبل بدء أي دفتر ملاحظات

1. **تحقق من أن الخدمة قيد التشغيل:**
   ```bash
   foundry server status
   ```

2. **تحقق من تحميل النماذج:**
   ```bash
   foundry model list
   ```

3. **أعد تشغيل نواة دفتر الملاحظات** إذا كنت تعيد التشغيل

4. **امسح جميع المخرجات** لبدء تشغيل نظيف

### إدارة الموارد

1. **استخدم نماذج CPU افتراضيًا** لضمان التوافق
2. **انتقل إلى نماذج GPU** فقط إذا كانت لديك ذاكرة VRAM بسعة 8GB أو أكثر
3. **أغلق تطبيقات GPU الأخرى** قبل التشغيل
4. **أبقِ الخدمة قيد التشغيل** بين جلسات دفاتر الملاحظات
5. **راقب استخدام الموارد** باستخدام مدير المهام / nvidia-smi

### استكشاف الأخطاء وإصلاحها

1. **تحقق دائمًا من الخدمة أولًا** قبل تصحيح أخطاء التعليمات البرمجية
2. **أعد تشغيل النواة** إذا ظهرت إعدادات قديمة
3. **أعِد تشغيل خلايا التشخيص** بعد أي تغييرات
4. **تحقق من أسماء النماذج** وتأكد من مطابقتها للنماذج المحمّلة
5. **تحقق من منفذ نقطة النهاية** وتأكد من مطابقته لحالة الخدمة

---

## مرجع سريع: أسماء النماذج المستعارة

### النماذج الشائعة

| الاسم المستعار | الحجم | الأنسب لـ | RAM/VRAM | المتغيرات |
|-------|------|----------|----------|----------|
| `phi-4-mini` | ~4B | المحادثات العامة والتلخيص | 4-6GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `phi-3.5-mini` | ~3.5B | إنشاء التعليمات البرمجية وإعادة هيكلتها | 3-5GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `qwen2.5-1.5b` | ~3B | المهام العامة، بكفاءة | 3-4GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-1.5b` | ~1.5B | سريع، واستهلاكه للموارد منخفض | 2-3GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-0.5b` | ~0.5B | التصنيف، والحد الأدنى من الموارد | 1-2GB | `-cpu`, `-cuda-gpu` |

### تسمية المتغيرات

- **الاسم الأساسي** (مثلًا، `phi-4-mini`): يختار تلقائيًا أفضل متغير لجهازك
- **`-cpu`**: محسّن لـCPU، ويعمل في كل البيئات
- **`-cuda-gpu`**: محسّن لوحدات معالجة الرسومات NVIDIA، ويتطلب ذاكرة VRAM بسعة 8GB أو أكثر
- **`-npu`**: محسّن لوحدات NPU من Qualcomm، ويتطلب برامج تشغيل NPU

**التوصية:** استخدم الأسماء الأساسية (من دون لاحقة) ودع Foundry Local يختار تلقائيًا أفضل متغير.

---

## مؤشرات النجاح

أنت جاهز عندما ترى:

✅ `foundry server status` تعرض الحالة «قيد التشغيل»
✅ `foundry model list` تعرض النماذج المطلوبة
✅ يمكن الوصول إلى الخدمة عبر نقطة النهاية الصحيحة
✅ يعيد فحص السلامة الرمز 200 OK
✅ تجتاز خلايا التشخيص في دفتر الملاحظات الفحوصات
✅ لا توجد أخطاء اتصال في المخرجات

---

## الحصول على المساعدة

### التوثيق
- **المستودع الرئيسي**: https://github.com/microsoft/Foundry-Local
- **حزمة Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **مرجع CLI**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **استكشاف الأخطاء وإصلاحها**: راجع `troubleshooting.md` في هذا الدليل

### مشكلات GitHub
- https://github.com/microsoft/Foundry-Local/issues
- https://github.com/microsoft/edgeai-for-beginners/issues

---

**آخر تحديث:** 8 أكتوبر 2025
**الإصدار:** دفاتر ورشة العمل 2.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->