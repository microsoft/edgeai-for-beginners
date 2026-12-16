# ماحولیاتی تشکیل کی رہنما

## جائزہ

ورکشاپ کے نمونے تشکیل کے لیے ماحولیاتی متغیرات استعمال کرتے ہیں، جو مرکزی طور پر `.env` فائل میں موجود ہوتے ہیں۔ اس سے کوڈ میں ترمیم کیے بغیر آسانی سے حسبِ ضرورت تبدیلیاں کی جا سکتی ہیں۔

## فوری آغاز

### 1. ضروریات کی تصدیق کریں

```bash
# Check Foundry Local is installed
foundry --version

# Check service is running
foundry server status

# Load a model
foundry run qwen3-0.6b
```

### 2. ماحول تشکیل دیں

یہ `.env` فائل پہلے ہی موزوں طے شدہ ترتیبات کے ساتھ تشکیل دی گئی ہے۔ زیادہ تر صارفین کو کسی چیز میں تبدیلی کرنے کی ضرورت نہیں ہوگی۔

**اختیاری**: ترتیبات کا جائزہ لیں اور انہیں حسبِ ضرورت بنائیں:
```bash
# Edit .env file
notepad .env  # Windows
nano .env     # macOS/Linux
```

### 3. تشکیل لاگو کریں

**Python اسکرپٹس کے لیے:**
```bash
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
# Environment variables automatically loaded
```

**نوٹ بکس کے لیے:**
```python
# Restart kernel after .env changes
# Variables are loaded when cells execute
```

## ماحولیاتی متغیرات کا حوالہ

### بنیادی تشکیل

| متغیر | طے شدہ قدر | تفصیل |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | `qwen3-0.6b` | نمونوں کے لیے طے شدہ ماڈل |
| `FOUNDRY_LOCAL_ENDPOINT` | (خالی) | کسی موجودہ OpenAI سے مطابقت رکھنے والی سروس سے جڑیں |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | مقامی SDK ویب سروس کے بائنڈ URL کی اختیاری ترتیب |
| `PYTHONPATH` | ورکشاپ کے راستے | Python ماڈیول کی تلاش کا راستہ |

**کب ترتیب دیں FOUNDRY_LOCAL_ENDPOINT:**
- ریموٹ Foundry Local انسٹینس
- لوپ بیک کے علاوہ میزبانوں کے لیے HTTPS استعمال کریں؛ HTTP صرف localhost یا لوپ بیک IP کے لیے قابلِ قبول ہے۔

**مثال:**
```bash
# Local custom bind port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Remote instance
FOUNDRY_LOCAL_ENDPOINT=https://192.168.1.50:<port>/v1
```

### سیشن کے لحاظ سے مخصوص متغیرات

#### سیشن 02: RAG پائپ لائن
| متغیر | طے شدہ قدر | مقصد |
|----------|---------|---------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | ایمبیڈنگ ماڈل |
| `RAG_QUESTION` | پہلے سے تشکیل شدہ | آزمائشی سوال |

#### سیشن 03: بینچ مارکنگ
| متغیر | طے شدہ قدر | مقصد |
|----------|---------|---------|
| `BENCH_MODELS` | `qwen3-0.6b,qwen2.5-0.5b` | بینچ مارک کیے جانے والے ماڈلز |
| `BENCH_ROUNDS` | `3` | ہر ماڈل کے لیے تکرار کی تعداد |
| `BENCH_PROMPT` | پہلے سے تشکیل شدہ | آزمائشی پرامپٹ |
| `BENCH_STREAM` | `0` | پہلے ٹوکن کی تاخیر ناپیں |

#### سیشن 04: ماڈل کا موازنہ
| متغیر | طے شدہ قدر | مقصد |
|----------|---------|---------|
| `SLM_ALIAS` | `qwen3-0.6b` | چھوٹا لینگویج ماڈل |
| `LLM_ALIAS` | `qwen2.5-7b` | بڑا لینگویج ماڈل |
| `COMPARE_PROMPT` | پہلے سے تشکیل شدہ | موازنہ پرامپٹ |
| `COMPARE_RETRIES` | `2` | دوبارہ کوششوں کی تعداد |

#### سیشن 05: کثیر ایجنٹ آرکیسٹریشن
| متغیر | طے شدہ قدر | مقصد |
|----------|---------|---------|
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | محقق ایجنٹ ماڈل |
| `AGENT_MODEL_EDITOR` | `qwen3-0.6b` | مدون ایجنٹ ماڈل |
| `AGENT_QUESTION` | پہلے سے تشکیل شدہ | آزمائشی سوال |

### قابلِ اعتماد تشکیل

| متغیر | طے شدہ قدر | مقصد |
|----------|---------|---------|
| `SHOW_USAGE` | `1` | ٹوکن کے استعمال کی تفصیل دکھائیں |
| `RETRY_ON_FAIL` | `1` | دوبارہ کوشش کی منطق فعال کریں |
| `RETRY_BACKOFF` | `1.0` | دوبارہ کوشش کے درمیان وقفہ (سیکنڈ) |

## عام تشکیلات

### ترقیاتی سیٹ اپ (تیز تکرار)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen3-0.6b
BENCH_MODELS=qwen3-0.6b
SHOW_USAGE=1
```

### پروڈکشن سیٹ اپ (معیار پر توجہ)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen2.5-7b
AGENT_MODEL_PRIMARY=phi-4-mini
AGENT_MODEL_EDITOR=qwen2.5-7b
SHOW_USAGE=0
```

### بینچ مارکنگ سیٹ اپ
```bash
BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b,qwen2.5-7b
BENCH_ROUNDS=5
BENCH_STREAM=1
```

### کثیر ایجنٹ تخصص
```bash
AGENT_MODEL_PRIMARY=qwen3-0.6b        # Small default model
AGENT_MODEL_EDITOR=qwen2.5-7b         # Quality for editing
```

### ریموٹ ترقی
```bash
FOUNDRY_LOCAL_ENDPOINT=https://dev-server.local:<port>/v1
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
```

## تجویز کردہ ماڈلز

### استعمال کے لحاظ سے

**عمومی مقصد:**
- `phi-4-mini` - معیار اور رفتار میں متوازن

**تیز ردِعمل:**
- `qwen2.5-0.5b` - نہایت تیز، درجہ بندی کے لیے موزوں
- `phi-4-mini` - اچھے معیار کے ساتھ تیز

**اعلیٰ معیار:**
- `qwen2.5-7b` - بہترین معیار، وسائل کا زیادہ استعمال
- `phi-4-mini` - اچھا معیار، وسائل کا کم استعمال

**کوڈ کی تیاری:**
- `qwen2.5-coder-0.5b` - کوڈ کے لیے مخصوص
- `phi-4-mini` - عمومی مقصد کی کوڈنگ

### دستیاب وسائل کے لحاظ سے

**کم وسائل (< 8GB RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-0.5b
SLM_ALIAS=qwen2.5-0.5b
LLM_ALIAS=phi-4-mini
```

**درمیانے وسائل (8-16GB RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=phi-4-mini
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-7b
```

**زیادہ وسائل (16GB+ RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-7b
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-14b
```

## اعلیٰ درجے کی تشکیل

### حسبِ ضرورت اینڈ پوائنٹس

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

### درجۂ حرارت اور سیمپلنگ (کوڈ میں اوور رائیڈ کریں)

```python
# In your scripts/notebooks
os.environ['TEMPERATURE'] = '0.7'
os.environ['TOP_P'] = '0.9'
```

### Azure OpenAI ہائبرڈ سیٹ اپ

```bash
# Use local for development
FOUNDRY_LOCAL_ALIAS=phi-4-mini

# Configure Azure for production fallback
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
AZURE_OPENAI_API_KEY=your-key-here
```

Azure کلاؤڈ کے نمونے عموماً دستیاب Foundry Models v1 API استعمال کرتے ہیں، جو
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`پر دستیاب ہے؛ تاریخ کے ساتھ `api-version` ترتیب دینے کی ضرورت نہیں ہے۔
ملاحظہ کریں [v1 API کا لائف سائیکل](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

## مسائل کا حل

### ماحولیاتی متغیرات لوڈ نہیں ہوئے

**علامات:**
- اسکرپٹس غلط ماڈلز استعمال کرتی ہیں
- کنکشن کی خرابیاں
- متغیرات کی شناخت نہیں ہو رہی

**حل:**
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

### سروس کنکشن کے مسائل

**علامات:**
- "کنکشن مسترد کر دیا گیا" کی خرابیاں
- "سروس دستیاب نہیں"
- ٹائم آؤٹ کی خرابیاں

**حل:**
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

### ماڈل نہیں ملا

**علامات:**
- "ماڈل نہیں ملا" کی خرابیاں
- "عرف کی شناخت نہیں ہوئی"

**حل:**
```bash
# 1. List available models
foundry model list

# 2. Load required model
foundry run phi-4-mini

# 3. Update .env with available model
FOUNDRY_LOCAL_ALIAS=<available-model>
```

### امپورٹ کی خرابیاں

**علامات:**
- "ماڈیول نہیں ملا" کی خرابیاں

**حل:**

```bash
# 1. Activate virtual environment
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# 2. Install dependencies
pip install -r requirements.txt
```

## تشکیل کی جانچ

### ماحولیاتی متغیرات کی لوڈنگ کی تصدیق کریں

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

### Foundry Local کنکشن کی جانچ کریں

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

## سیکیورٹی کے بہترین طریقے

### 1. رازوں کو کبھی بھی کمٹ نہ کریں

```bash
# .gitignore should include:
.env
.env.local
*.key
```

### 2. الگ .env فائلیں استعمال کریں

```bash
.env              # Default configuration
.env.local        # Local overrides (gitignored)
.env.production   # Production config (secure storage)
```

### 3. API کیز تبدیل کرتے رہیں

```bash
# For Azure OpenAI or other cloud services
# Regularly rotate keys and update .env
```

### 4. ماحول کے لحاظ سے مخصوص تشکیل استعمال کریں

```bash
# Connect to an existing development service
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1

# Or bind the local SDK web service to a custom port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Production (use secrets management)
FOUNDRY_LOCAL_ENDPOINT=${PROD_FOUNDRY_ENDPOINT}
```

## SDK کی دستاویزات

- **مرکزی ریپوزٹری**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **API دستاویزات**: تازہ ترین معلومات کے لیے SDK ریپوزٹری دیکھیں

## اضافی وسائل

- `QUICK_START.md` - آغاز کی رہنما
- `Workshop/samples/*/README.md` - نمونے کے لحاظ سے مخصوص رہنما

---

**آخری تازہ کاری**: 2025-01-08  
**ورژن**: 2.0  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->