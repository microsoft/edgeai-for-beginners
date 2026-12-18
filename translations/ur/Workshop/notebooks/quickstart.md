# ورکشاپ نوٹ بکس — فوری آغاز کی رہنما کتاب

## فہرستِ مضامین

- [ضروریات](#prerequisites)
- [ابتدائی سیٹ اپ](#initial-setup)
- [سیشن 04: ماڈلز کا موازنہ](#session-04-model-comparison)
- [سیشن 05: ملٹی ایجنٹ آرکیسٹریٹر](#session-05-multi-agent-orchestrator)
- [سیشن 06: ارادے کی بنیاد پر ماڈل روٹنگ](#session-06-intent-based-model-routing)
- [ماحولیاتی متغیرات](#environment-variables)
- [عام کمانڈز](#common-commands)

---

## ضروریات

### 1. Foundry Local انسٹال کریں

**Windows:**
```bash
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**انسٹالیشن کی تصدیق کریں:**
```bash
foundry --version
```

### 2. Python کی انحصاریاں انسٹال کریں

```bash
cd Workshop
pip install -r requirements.txt
```

یا ہر ایک کو الگ الگ انسٹال کریں:
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0" numpy requests
```

---

## ابتدائی سیٹ اپ

### Foundry Local سروس شروع کریں

**کوئی بھی نوٹ بک چلانے سے پہلے یہ ضروری ہے:**

```bash
# Start the service
foundry server start

# Verify it's running
foundry server status
```

متوقع آؤٹ پٹ:
```
✅ Service started successfully
Endpoint: http://localhost:<port>
```

### ماڈلز ڈاؤن لوڈ اور لوڈ کریں

نوٹ بکس میں طے شدہ طور پر یہ ماڈلز استعمال ہوتے ہیں:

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

### سیٹ اپ کی تصدیق کریں

```bash
# List loaded models
foundry model list

# Check service health
curl http://localhost:<port>/v1/models
```

---

## سیشن 04: ماڈلز کا موازنہ

### مقصد
چھوٹے زبان کے ماڈلز (SLM) اور بڑے زبان کے ماڈلز (LLM).

### فوری سیٹ اپ

```bash
# Start service (if not already running)
foundry server start

# Load required models
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

### نوٹ بک چلانا

1. **کھولیں** `session04_model_compare.ipynb` VS Code یا Jupyter میں
2. **کرنل دوبارہ شروع کریں** (Kernel → Restart Kernel)
3. **تمام سیلز چلائیں** ترتیب سے

### اہم کنفیگریشن

**طے شدہ ماڈلز:**
- **SLM:** `phi-4-mini` (~4GB RAM، زیادہ تیز)
- **LLM:** `qwen2.5-1.5b` (~3GB RAM، میموری کے لیے بہتر بنایا گیا)

**ماحولیاتی متغیرات (اختیاری):**
```python
import os
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'
```

### متوقع آؤٹ پٹ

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

### حسبِ ضرورت تبدیلی

**مختلف ماڈلز استعمال کریں:**
```python
os.environ['SLM_ALIAS'] = 'phi-3.5-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
```

**حسبِ ضرورت پرامپٹ:**
```python
os.environ['COMPARE_PROMPT'] = 'Explain quantum computing in simple terms'
```

### توثیق کی فہرست

- [ ] سیل 12 میں درست ماڈلز دکھائی دیں (phi-4-mini، qwen2.5-1.5b)
- [ ] سیل 12 میں درست اینڈپوائنٹ دکھائی دے (پورٹ <port>)
- [ ] سیل 16 کی تشخیصی جانچ کامیاب ہو (✅ سروس چل رہی ہے)
- [ ] سیل 20 کی ابتدائی جانچ کامیاب ہو (دونوں ماڈلز ٹھیک ہیں)
- [ ] سیل 22 کا موازنہ تاخیر کی قدروں کے ساتھ مکمل ہو
- [ ] سیل 24 کی توثیق میں 🎉 تمام جانچیں کامیاب دکھائی دیں!

### وقت کا اندازہ
- **پہلی بار چلانے پر:** 5–10 منٹ (ماڈلز ڈاؤن لوڈ کرنے سمیت)
- **بعد کے اجرا:** 1–2 منٹ

---

## سیشن 05: ملٹی ایجنٹ آرکیسٹریٹر

### مقصد
Foundry Local SDK کے ذریعے ملٹی ایجنٹ تعاون کا مظاہرہ — ایجنٹ مل کر بہتر نتائج تیار کرتے ہیں۔

### فوری سیٹ اپ

```bash
# Start service
foundry server start

# Load models
foundry run phi-4-mini  # Primary model
foundry run qwen2.5-7b  # Optional: higher quality editor
```

### نوٹ بک چلانا

1. **کھولیں** `session05_agents_orchestrator.ipynb`
2. **کرنل دوبارہ شروع کریں**
3. **تمام سیلز چلائیں** ترتیب سے

### اہم کنفیگریشن

**طے شدہ سیٹ اپ (دونوں ایجنٹس کے لیے ایک ہی ماڈل):**
```python
PRIMARY_ALIAS = 'phi-4-mini'
EDITOR_ALIAS = 'phi-4-mini'  # Uses same model
```

**اعلیٰ درجے کا سیٹ اپ (مختلف ماڈلز):**
```python
import os
os.environ['AGENT_MODEL_PRIMARY'] = 'phi-4-mini'     # Fast for research
os.environ['AGENT_MODEL_EDITOR'] = 'qwen2.5-7b'      # High quality for editing
```

### آرکیٹیکچر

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

### متوقع آؤٹ پٹ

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

### توسیعات

**مزید ایجنٹس شامل کریں:**
```python
critic = Agent(
    name='Critic',
    system='Review content for accuracy',
    client=client,
    model_id=model_id
)
```

**بیچ ٹیسٹنگ:**
```python
test_questions = [
    "What are benefits of local AI?",
    "How does RAG improve accuracy?",
]

for q in test_questions:
    result = pipeline(q, verbose=False)
    print(result['final'])
```

### وقت کا اندازہ
- **پہلی بار چلانے پر:** 3–5 منٹ
- **بعد کے اجرا:** ہر سوال کے لیے 1–2 منٹ

---

## سیشن 06: ارادے کی بنیاد پر ماڈل روٹنگ

### مقصد
شناخت شدہ ارادے کی بنیاد پر پرامپٹس کو ذہانت سے مخصوص ماڈلز کی طرف بھیجیں۔

### فوری سیٹ اپ

```bash
# Start service
foundry server start

# Load all routing models (CPU variants recommended)
foundry run qwen3-0.6b
foundry run phi-4-mini
foundry run phi-3.5-mini
```

**نوٹ:** زیادہ سے زیادہ مطابقت کے لیے سیشن 06 میں طے شدہ طور پر CPU ماڈلز استعمال ہوتے ہیں۔

### نوٹ بک چلانا

1. **کھولیں** `session06_models_router.ipynb`
2. **کرنل دوبارہ شروع کریں**
3. **تمام سیلز چلائیں** ترتیب سے

### اہم کنفیگریشن

**طے شدہ کیٹلاگ (CPU ماڈلز):**
```python
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

**متبادل (GPU ماڈلز):**
```python
# Uncomment GPU catalog in Cell #6 if you have sufficient VRAM (8GB+)
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

### ارادے کی شناخت

روٹر ارادے کی شناخت کے لیے regex پیٹرنز استعمال کرتا ہے:

| ارادہ | پیٹرن کی مثالیں | روٹ کیا جائے گا |
|--------|-----------------|-----------|
| `code` | "refactor"، "implement function" | phi-3.5-mini |
| `classification` | "categorize"، "classify this" | qwen2.5-0.5b |
| `summarize` | "summarize"، "tl;dr" | qwen3-0.6b |
| `general` | باقی تمام | qwen3-0.6b |

### متوقع آؤٹ پٹ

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

### حسبِ ضرورت تبدیلی

**حسبِ ضرورت ارادہ شامل کریں:**
```python
import re

# Add to RULES
RULES.append((re.compile('translate|翻译', re.I), 'translation'))

# Add capability to catalog
CATALOG['qwen3-0.6b']['capabilities'].append('translation')
```

**ٹوکن ٹریکنگ فعال کریں:**
```python
import os
os.environ['SHOW_USAGE'] = '1'
```

### GPU ماڈلز پر منتقل ہونا

اگر آپ کے پاس 8GB یا اس سے زیادہ VRAM ہے:

1. میں **سیل #6**, CPU کیٹلاگ کو تبصرہ بنا دیں
2. GPU کیٹلاگ سے تبصرہ ہٹائیں
3. GPU ماڈلز لوڈ کریں:
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-0.5b
   foundry run phi-3.5-mini
   ```
4. کرنل دوبارہ شروع کریں اور نوٹ بک پھر چلائیں

### وقت کا اندازہ
- **پہلی بار چلانے پر:** 5–10 منٹ (ماڈل لوڈ ہونے میں)
- **بعد کے اجرا:** ہر ٹیسٹ کے لیے 30–60 سیکنڈ

---

## ماحولیاتی متغیرات

### عالمی کنفیگریشن

Jupyter شروع کرنے سے پہلے سیٹ کریں/VS Code:

**Windows (کمانڈ پرامپٹ):**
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

### نوٹ بک کے اندر کنفیگریشن

کسی بھی نوٹ بک کے آغاز میں سیٹ کریں:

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

## عام کمانڈز

### سروس کا انتظام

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

### ماڈلز کا انتظام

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

### اینڈپوائنٹس کی جانچ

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

### تشخیصی کمانڈز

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

## بہترین طریقے

### کوئی بھی نوٹ بک شروع کرنے سے پہلے

1. **یقینی بنائیں کہ سروس چل رہی ہے:**
   ```bash
   foundry server status
   ```

2. **تصدیق کریں کہ ماڈلز لوڈ ہو چکے ہیں:**
   ```bash
   foundry model list
   ```

3. **نوٹ بک کا کرنل دوبارہ شروع کریں** اگر دوبارہ چلا رہے ہوں

4. **تمام آؤٹ پٹس صاف کریں** صاف اجرا کے لیے

### وسائل کا انتظام

1. **طے شدہ طور پر CPU ماڈلز استعمال کریں** مطابقت کے لیے
2. **GPU ماڈلز پر منتقل ہوں** صرف اس صورت میں جب آپ کے پاس 8GB یا اس سے زیادہ VRAM ہو
3. **GPU استعمال کرنے والی دوسری ایپس بند کریں** چلانے سے پہلے
4. **سروس چلتی رہنے دیں** نوٹ بک کے سیشنز کے درمیان
5. **وسائل کے استعمال پر نظر رکھیں** Task Manager کے ذریعے / nvidia-smi

### مسائل کا ازالہ

1. **ہمیشہ پہلے سروس چیک کریں** کوڈ کی خرابی تلاش کرنے سے پہلے
2. **کرنل دوبارہ شروع کریں** اگر پرانی کنفیگریشن نظر آئے
3. **تشخیصی سیلز دوبارہ چلائیں** کسی بھی تبدیلی کے بعد
4. **ماڈل کے نام چیک کریں** کہ وہ لوڈ کیے گئے ماڈلز سے مطابقت رکھتے ہوں
5. **اینڈپوائنٹ پورٹ کی تصدیق کریں** کہ وہ سروس کی حالت سے مطابقت رکھتا ہو

---

## فوری حوالہ: ماڈل کے عرفی نام

### عام ماڈلز

| عرفی نام | سائز | بہترین استعمال | RAM/VRAM | متغیرات |
|-------|------|----------|----------|----------|
| `phi-4-mini` | ~4B | عمومی گفتگو، خلاصہ نویسی | 4–6GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `phi-3.5-mini` | ~3.5B | کوڈ کی تیاری، ریفیکٹرنگ | 3–5GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `qwen2.5-1.5b` | ~3B | عمومی کام، مؤثر | 3–4GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-1.5b` | ~1.5B | تیز، کم وسائل استعمال کرتا ہے | 2–3GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-0.5b` | ~0.5B | درجہ بندی، کم سے کم وسائل | 1–2GB | `-cpu`, `-cuda-gpu` |

### متغیر کے نام رکھنے کا طریقہ

- **بنیادی نام** (مثلاً `phi-4-mini`): آپ کے ہارڈویئر کے لیے بہترین متغیر خود منتخب کرتا ہے
- **`-cpu`**: CPU کے لیے بہتر بنایا گیا، ہر جگہ کام کرتا ہے
- **`-cuda-gpu`**: NVIDIA GPU کے لیے بہتر بنایا گیا، 8GB یا اس سے زیادہ VRAM درکار ہے
- **`-npu`**: Qualcomm NPU کے لیے بہتر بنایا گیا، NPU ڈرائیورز درکار ہیں

**تجویز:** بنیادی نام استعمال کریں (لاحقے کے بغیر) اور Foundry Local کو بہترین متغیر خود منتخب کرنے دیں۔

---

## کامیابی کے اشارے

آپ تیار ہیں، جب آپ کو یہ نظر آئے:

✅ `foundry server status` میں "running" دکھائی دے
✅ `foundry model list` آپ کے مطلوبہ ماڈلز دکھائی دیں
✅ سروس درست اینڈپوائنٹ پر دستیاب ہو
✅ صحت کی جانچ 200 OK واپس کرے
✅ نوٹ بک کی تشخیصی سیلز کامیاب ہوں
✅ آؤٹ پٹ میں کنکشن کی کوئی خرابی نہ ہو

---

## مدد حاصل کریں

### دستاویزات
- **مرکزی ریپوزٹری**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **CLI حوالہ**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **مسائل کا ازالہ**: دیکھیں `troubleshooting.md` اس ڈائریکٹری میں

### GitHub کے مسائل
- https://github.com/microsoft/Foundry-Local/issues
- https://github.com/microsoft/edgeai-for-beginners/issues

---

**آخری تازہ کاری:** 8 اکتوبر، 2025
**ورژن:** Workshop Notebooks 2.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->