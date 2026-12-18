# ورکشاپ نوٹ بکس - خرابیوں کا سراغ لگانے کی رہنما

## فہرستِ مضامین

- [عام مسائل اور ان کے حل](#common-issues-and-solutions)
- [سیشن 04 کے مخصوص مسائل](#session-04-specific-issues)
- [سیشن 05 کے مخصوص مسائل](#session-05-specific-issues)
- [سیشن 06 کے مخصوص مسائل](#session-06-specific-issues)
- [ہارڈویئر سے متعلق مخصوص مسائل](#hardware-specific-issues)
- [تشخیصی کمانڈز](#diagnostic-commands)
- [مدد حاصل کریں](#getting-help)

---

## عام مسائل اور ان کے حل

### 🔴 CUDA میموری ختم ہو گئی

**خرابی کا پیغام:**
```
CUDA failure 2: out of memory
```

**بنیادی وجہ:** ماڈل لوڈ کرنے کے لیے GPU میں کافی VRAM نہیں ہے۔

**حل:**

#### اختیار 1: CPU ویریئنٹس استعمال کریں (تجویز کردہ)
```python
# In your notebook, update the CATALOG to use CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

#### اختیار 2: GPU پر چھوٹے ماڈلز استعمال کریں
```python
# Use only the smallest model
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['general','code','summarize','classification'],'priority':1},
}
```

#### اختیار 3: GPU میموری خالی کریں
```bash
# Close other GPU-intensive applications
# Check GPU memory usage
nvidia-smi

# Restart Foundry Local service
foundry server stop
foundry server start
```

#### اختیار 4: GPU میموری بڑھائیں (اگر ممکن ہو)
- براؤزر ٹیبز، ویڈیو ایڈیٹرز یا GPU استعمال کرنے والی دوسری ایپس بند کریں
- Windows کے بصری اثرات کم کریں
- اگر آپ کے پاس مربوط اور مخصوص GPU دونوں ہیں تو مخصوص GPU استعمال کریں

---

### 🔴 APIConnectionError: کنکشن کی خرابی

**خرابی کا پیغام:**
```
APIConnectionError: Connection error
[Retry 1/2] Setup failed for 'phi-4-mini': APIConnectionError: Connection error.
```

**بنیادی وجہ:** Foundry Local سروس چل نہیں رہی یا اس تک رسائی ممکن نہیں۔

**حل:**

#### مرحلہ 1: سروس کی حالت دیکھیں
```bash
foundry server status
```

#### مرحلہ 2: اگر سروس رکی ہوئی ہو تو اسے شروع کریں
```bash
foundry server start
```

#### مرحلہ 3: اینڈ پوائنٹ کی تصدیق کریں
```bash
# Check what port the service is using
foundry server status

# Test with curl (adjust port if different)
curl http://localhost:<port>/health
curl http://localhost:<port>/health
```

#### مرحلہ 4: مطلوبہ ماڈلز لوڈ کریں
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### مرحلہ 5: نوٹ بک کرنل دوبارہ شروع کریں
سروس شروع کرنے اور ماڈلز لوڈ کرنے کے بعد، نوٹ بک کرنل دوبارہ شروع کریں اور تمام سیلز دوبارہ چلائیں۔

---

### 🔴 کیٹلاگ میں ماڈل نہیں ملا

**خرابی کا پیغام:**
```
ValueError: Model phi-3.5-mini not found in the catalog.
[ERROR] Model 'phi-4-mini' not found in the catalog
```

**بنیادی وجہ:** ماڈل ڈاؤن لوڈ یا Foundry Local میں لوڈ نہیں کیا گیا۔

**حل:**

#### اختیار 1: ماڈلز ڈاؤن لوڈ اور لوڈ کریں
```bash
# List available models
foundry model list

# Download the model if not present
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the model into memory
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### اختیار 2: خودکار انتخاب کا موڈ استعمال کریں
اپنے CATALOG کو اپ ڈیٹ کرکے بنیادی ماڈل کے نام استعمال کریں (بغیر `-cpu` سفکس کے):

```python
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

Foundry Local SDK خودکار طور پر بہترین ویریئنٹ منتخب کرے گا (CPU، GPU یا NPU) آپ کے ہارڈویئر کے لیے۔

---

### 🔴 HttpResponseError: 500 - ماڈل لوڈ کرنے میں ناکامی

**خرابی کا پیغام:**
```
HttpResponseError: 500 - Failed loading model
```

**بنیادی وجہ:** ماڈل کی فائل خراب ہے یا ہارڈویئر کے ساتھ مطابقت نہیں رکھتی۔

**حل:**

#### ماڈل دوبارہ ڈاؤن لوڈ کریں
```bash
# Remove corrupted model
foundry cache remove phi-3.5-mini

# Download fresh copy
foundry model download phi-3.5-mini
```

#### مختلف ویریئنٹ استعمال کریں
```bash
# Try CPU variant instead
foundry run phi-3.5-mini
```

---

### 🔴 ImportError: کوئی ماڈیول نہیں ملا

**خرابی کا پیغام:**
```
ModuleNotFoundError: No module named 'foundry_local_sdk'
```

**بنیادی وجہ:** foundry-local-sdk پیکیج انسٹال نہیں ہے۔

**حل:**

```bash
# Install SDK
pip install foundry-local-sdk==2.5.0

# Verify installation
pip show foundry-local-sdk
python -c "from foundry_local_sdk import Configuration, FoundryLocalManager; print('SDK OK')"
```

---

### � پہلی درخواست سست ہے

**علامت:** پہلی تکمیل میں 30 سیکنڈ سے زیادہ لگتے ہیں، بعد کی درخواستیں تیز ہوتی ہیں۔

**بنیادی وجہ:** یہ معمول کی بات ہے—پہلی درخواست پر سروس ماڈل کو میموری میں لوڈ کر رہی ہوتی ہے۔

**حل:**

#### ماڈلز پہلے سے لوڈ کریں
```bash
# Download models you'll use before running notebooks
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the models you need
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

#### سروس چلتی رہنے دیں
```bash
# Start service manually and leave it running
foundry server start
```

---

## سیشن 04 کے مخصوص مسائل

### غلط پورٹ کنفیگریشن

**مسئلہ:** نوٹ بک پرانا یا غلط اینڈ پوائنٹ استعمال کر رہی ہے۔

**حل:**

1. دیکھیں کہ Foundry Local کون سا اینڈ پوائنٹ استعمال کر رہا ہے:
```bash
foundry server status
# Use the URL shown in the status output.
```

2. نوٹ بک کے سیل 10 کو اپ ڈیٹ کریں:
```python
ENDPOINT = os.getenv('FOUNDRY_LOCAL_ENDPOINT', 'http://localhost:<port>/v1')
# Replace <port> with your actual port
```

3. کرنل دوبارہ شروع کریں اور سیلز 6، 8، 10، 12، 16، 20، 22 دوبارہ چلائیں

---

### غلط ماڈل کا انتخاب

**مسئلہ:** نوٹ بک میں qwen2.5-1.5b کے بجائے gpt-oss-20b یا qwen2.5-7b دکھائی دے رہا ہے

**حل:**

1. نوٹ بک کرنل دوبارہ شروع کریں (اس سے متغیرات کی پرانی حالت صاف ہو جاتی ہے)
2. سیل 10 دوبارہ چلائیں (ماڈل کے عرفی نام سیٹ کریں)
3. سیل 12 دوبارہ چلائیں (کنفیگریشن دکھائیں)
4. **تصدیق کریں:** سیل 12 میں یہ دکھائی دینا چاہیے `LLM Model: qwen2.5-1.5b`

---

### تشخیصی سیل ناکام ہو رہا ہے

**مسئلہ:** سیل 16 میں یہ دکھائی دیتا ہے: "❌ Foundry Local سروس نہیں ملی!"

**حل:**

1. تصدیق کریں کہ سروس چل رہی ہے:
```bash
foundry server status
```

2. اینڈ پوائنٹ کو دستی طور پر آزمائیں:
```bash
curl http://localhost:<port>/v1/models
```

3. اگر curl کام کرتا ہے لیکن نوٹ بک نہیں:
   - نوٹ بک کرنل دوبارہ شروع کریں
   - سیلز ترتیب سے دوبارہ چلائیں: 6، 8، 10، 12، 14، 16

4. اگر curl ناکام ہو:
   - سروس شروع کریں: `foundry server start`
   - ماڈلز لوڈ کریں: `foundry run phi-4-mini` اور `foundry run qwen2.5-1.5b`

---

### ابتدائی جانچ ناکام ہو رہی ہے

**مسئلہ:** تشخیصی جانچ کامیاب ہونے کے باوجود سیل 20 میں کنکشن کی خرابیاں دکھائی دیتی ہیں

**حل:**

1. تصدیق کریں کہ ماڈلز لوڈ ہیں:
```bash
foundry model list
# Should show phi-4-mini and qwen2.5-1.5b
```

2. اگر ماڈلز موجود نہیں:
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

3. ماڈلز لوڈ ہونے کے بعد سیل 20 دوبارہ چلائیں

---

### موازنہ None قدروں کے ساتھ ناکام ہو رہا ہے

**مسئلہ:** سیل 22 مکمل ہو جاتا ہے لیکن تاخیر None دکھاتا ہے

**حل:**

1. پہلے تصدیق کریں کہ ابتدائی جانچ کامیاب ہوئی ہے (سیل 20)
2. سیل 22 دوبارہ چلائیں—پہلی درخواست پر ماڈلز کو تیار ہونے میں وقت لگ سکتا ہے
3. تصدیق کریں کہ دونوں ماڈلز لوڈ ہیں: `foundry model list`

---

## سیشن 05 کے مخصوص مسائل

### ایجنٹ غلط ماڈل استعمال کر رہا ہے

**مسئلہ:** ایجنٹ متوقع ماڈل استعمال نہیں کر رہا

**حل:**

کنفیگریشن کی تصدیق کریں:
```python
# Check which models are assigned
print(f"Researcher: {researcher.model_id}")
print(f"Editor: {editor.model_id}")
```

اگر ماڈلز غلط ہوں تو کرنل دوبارہ شروع کریں۔

---

### میموری کے سیاق و سباق کی حد سے تجاوز

**مسئلہ:** وقت کے ساتھ ایجنٹ کے جوابات کا معیار گرتا جا رہا ہے

**حل:** یہ پہلے ہی خودکار طور پر سنبھالا جاتا ہے—ایجنٹس میموری میں صرف آخری 6 پیغامات رکھتے ہیں۔

---

## سیشن 06 کے مخصوص مسائل

### CPU اور GPU ماڈل میں الجھن

**مسئلہ:** ڈیفالٹ کنفیگریشن استعمال کرتے ہوئے CUDA کی خرابیاں آ رہی ہیں

**حل:** اب ڈیفالٹ کنفیگریشن CPU ماڈلز استعمال کرتی ہے۔ اگر CUDA کی خرابیاں نظر آئیں:

1. تصدیق کریں کہ آپ ڈیفالٹ CPU کیٹلاگ استعمال کر رہے ہیں:
```python
# Cell should show CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

2. کرنل دوبارہ شروع کریں اور تمام سیلز دوبارہ چلائیں

---

### ارادے کی شناخت کام نہیں کر رہی

**مسئلہ:** پرامپٹس غلط ماڈلز کو بھیجے جا رہے ہیں

**حل:**

ارادے کی شناخت آزمائیں:
```python
# Run the intent detection test cell
for prompt in test_prompts:
    intent = detect_intent(prompt)
    print(f"{prompt[:50]}... → {intent}")
```

اگر پیٹرنز میں تبدیلی درکار ہو تو RULES اپ ڈیٹ کریں۔

---

## ہارڈویئر سے متعلق مخصوص مسائل

### NVIDIA GPU

**GPU کی حالت دیکھیں:**
```bash
nvidia-smi
```

**عام مسائل:**
- **ڈرائیور پرانا ہے**: NVIDIA ڈرائیورز اپ ڈیٹ کریں
- **CUDA ورژن میں مطابقت نہیں**: Foundry Local دوبارہ انسٹال کریں
- **GPU میموری بکھری ہوئی ہے**: سسٹم دوبارہ شروع کریں

### Qualcomm NPU

**NPU کی حالت دیکھیں:**
```bash
foundry device info
```

**عام مسائل:**
- **NPU ڈرائیورز انسٹال نہیں ہیں**: Qualcomm NPU ڈرائیورز انسٹال کریں
- **NPU ویریئنٹ دستیاب نہیں**: CPU ویریئنٹ استعمال کریں
- **Windows کا ورژن بہت پرانا ہے**: تازہ ترین Windows 11 پر اپ ڈیٹ کریں

### صرف CPU والے سسٹم

**تجویز کردہ ماڈلز:**
```python
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','general'],'priority':2},
}
```

**کارکردگی بہتر بنانے کے طریقے:**
- سب سے چھوٹے ماڈلز استعمال کریں
- کم کریں max_tokens
- پہلی درخواست کے لیے زیادہ وقت دیں

---

## تشخیصی کمانڈز

### ہر چیز کی جانچ کریں
```bash
# Service status
foundry server status

# List models
foundry model list

# Device info
foundry device info

# Version info
foundry --version

# Health check
curl http://localhost:<port>/health
```

### Python میں
```python
# Check SDK import
try:
    from foundry_local_sdk import Configuration, FoundryLocalManager
    print('✓ SDK imported')
except ImportError as e:
    print(f'✗ SDK import failed: {e}')

# Check service connectivity
from openai import OpenAI

try:
    client = OpenAI(base_url='http://localhost:<port>/v1', api_key='test')
    models = client.models.list()
    print(f'✓ Service reachable, {len(list(models.data))} models available')
except Exception as e:
    print(f'✗ Service not reachable: {e}')
```

---

## مدد حاصل کریں

### 1. لاگز دیکھیں
```bash
# Windows
foundry server logs

# Or check Windows Event Viewer
# Application Logs -> Microsoft-FoundryLocal
```

### 2. GitHub پر مسائل
- موجودہ مسائل تلاش کریں: https://github.com/microsoft/Foundry-Local/issues
- نیا مسئلہ درج کرتے وقت یہ شامل کریں:
  - خرابی کا پیغام (مکمل متن)
  - آؤٹ پٹ `foundry server status`
  - آؤٹ پٹ `foundry --version`
  - GPU/NPU کی معلومات (nvidia-smi وغیرہ)
  - دوبارہ پیش کرنے کے مراحل

### 3. دستاویزات
- **مرکزی ریپوزٹری**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **CLI حوالہ**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **خرابیوں کا سراغ لگانا**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-troubleshooting.md

---

## فوری حل کی فہرست

جب مسائل پیش آئیں تو یہ طریقے ترتیب سے آزمائیں:

- [ ] تصدیق کریں کہ سروس چل رہی ہے: `foundry server status`
- [ ] سروس دوبارہ شروع کریں: `foundry server stop && foundry server start`
- [ ] تصدیق کریں کہ ماڈل موجود ہے: `foundry model list | grep phi-4-mini`
- [ ] مطلوبہ ماڈلز لوڈ کریں: `foundry run phi-4-mini`
- [ ] GPU میموری دیکھیں: `nvidia-smi` (اگر NVIDIA ہو)
- [ ] CPU کے قابل بنیادی عرف مثلاً `qwen3-0.6b`استعمال کریں؛ کیٹلاگ کو ویریئنٹ منتخب کرنے دیں
- [ ] نوٹ بک کرنل دوبارہ شروع کریں
- [ ] نوٹ بک کے آؤٹ پٹس صاف کریں اور تمام سیلز دوبارہ چلائیں
- [ ] SDK دوبارہ انسٹال کریں: `pip install --upgrade --force-reinstall foundry-local-sdk==2.5.0`
- [ ] سسٹم دوبارہ شروع کریں (آخری چارہ)

---

## بچاؤ کے طریقے

### بہترین طریقۂ کار

1. **ہمیشہ پہلے سروس چیک کریں:**
   ```bash
   foundry server status
   ```

2. **ڈیفالٹ طور پر CPU ویریئنٹس استعمال کریں:**
   ```python
   CATALOG = {
       'qwen3-0.6b': {...},
       'qwen2.5-0.5b': {...},
   }
   ```

3. **نوٹ بکس چلانے سے پہلے ماڈلز لوڈ کریں:**
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-1.5b
   ```

4. **سروس چلتی رہنے دیں:**
   - سروس بند نہ کریں/اور نہ ہی بلا ضرورت شروع کریں
   - سیشنز کے درمیان اسے پس منظر میں چلنے دیں

5. **وسائل کی نگرانی کریں:**
   - چلانے سے پہلے GPU میموری چیک کریں
   - غیر ضروری GPU ایپلیکیشنز بند کریں
   - Task Manager استعمال کریں / nvidia-smi

6. **باقاعدگی سے اپ ڈیٹ کریں:**
   ```bash
   winget upgrade Microsoft.FoundryLocal
   pip install --upgrade foundry-local-sdk==2.5.0
   ```

---

**آخری بار اپ ڈیٹ کیا گیا:** 8 اکتوبر، 2025

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->