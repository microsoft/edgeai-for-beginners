# سیشن 1: Foundry Local کا آغاز

## خلاصہ

Microsoft Foundry Local کا استعمال کرتے ہوئے اپنے پہلے AI ماڈلز انسٹال کرنا، ترتیب دینا اور چلانا سیکھیں۔ یہ عملی سیشن مقامی اِنفرنس کا مرحلہ وار تعارف فراہم کرتا ہے، انسٹالیشن سے لے کر Phi-4، Qwen اور DeepSeek جیسے ماڈلز استعمال کرتے ہوئے اپنی پہلی چیٹ ایپلیکیشن بنانے تک۔

**ریلیز کی حیثیت:** Foundry Local ایک GA پروڈکٹ ہے، لیکن موجودہ Python SDK
پیکیج کو PyPI پر Alpha کے طور پر درجہ بند کیا گیا ہے اور CLI پیش منظر میں ہے۔ یہ ورکشاپ
اپنے نمونوں کے لیے موجودہ SDK پیکیج استعمال کرتی ہے؛ ان انٹرفیسز کو پروڈکشن میں استعمال کرنے سے پہلے [پیکیج کی حیثیت](https://pypi.org/project/foundry-local-sdk/)
اور [CLI کی لائف سائیکل](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
دیکھ لیں۔

## سیکھنے کے مقاصد

اس سیشن کے اختتام تک، آپ یہ کر سکیں گے:

- **انسٹال اور ترتیب دیں**: انسٹالیشن کی درست تصدیق کے ساتھ Foundry Local سیٹ اپ کریں
- **CLI آپریشنز میں مہارت حاصل کریں**: ماڈل مینجمنٹ اور تعیناتی کے لیے Foundry Local CLI استعمال کریں
- **اپنا پہلا ماڈل چلائیں**: مقامی AI ماڈل کامیابی سے تعینات کریں اور اس کے ساتھ تعامل کریں
- **چیٹ ایپ بنائیں**: Foundry Local Python SDK استعمال کرتے ہوئے ایک بنیادی چیٹ ایپلیکیشن بنائیں
- **مقامی AI کو سمجھیں**: مقامی اِنفرنس اور ماڈل مینجمنٹ کے بنیادی تصورات سمجھیں

## پیشگی تقاضے

### سسٹم کے تقاضے

- **Windows**: Windows 11 (22H2 یا اس کے بعد کا ورژن) یا **macOS**: macOS 11+ (محدود معاونت)
- **RAM**: کم از کم 8GB، 16GB+ تجویز کردہ
- **اسٹوریج**: ماڈلز کے لیے 10GB+ خالی جگہ
- **Python**: 3.11 یا اس کے بعد کا ورژن انسٹال ہو
- **ایڈمن رسائی**: انسٹالیشن کے لیے ایڈمنسٹریٹر کے اختیارات

### ترقیاتی ماحول

- Python ایکسٹینشن کے ساتھ Visual Studio Code (تجویز کردہ)
- کمانڈ لائن تک رسائی (Windows پر PowerShell، macOS پر Terminal)
- ریپوزٹریز کلون کرنے کے لیے Git (اختیاری)

## ورکشاپ کا دورانیہ (30 منٹ)

### مرحلہ 1: Foundry Local انسٹال کریں (5 منٹ)

#### Windows انسٹالیشن

Windows پیکیج مینیجر استعمال کرتے ہوئے Foundry Local انسٹال کریں:

```powershell
# Install via winget (recommended)
winget install Microsoft.FoundryLocal
```

متبادل: براہِ راست یہاں سے ڈاؤن لوڈ کریں [Microsoft Learn](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)

#### macOS انسٹالیشن (محدود معاونت)

> [!NOTE]
> macOS کی معاونت فی الحال پیش منظر میں ہے۔ تازہ ترین دستیابی کے لیے سرکاری دستاویزات دیکھیں۔

اگر دستیاب ہو تو Homebrew استعمال کرکے انسٹال کریں:

```bash
# If Homebrew formula is available
brew update
brew install foundry-local

# Or manual download (check official docs for latest)
curl -L -o foundry-local.tar.gz "https://download.microsoft.com/foundry-local/latest/macos/foundry-local.tar.gz"
tar -xzf foundry-local.tar.gz
sudo ./install.sh
```

**macOS صارفین کے لیے متبادل:**
- Windows 11 VM استعمال کریں (Parallels/UTM) اور Windows کے مراحل پر عمل کریں
- اگر دستیاب ہو تو کنٹینر کے ذریعے چلائیں اور اسے ترتیب دیں `FOUNDRY_LOCAL_ENDPOINT`

### مرحلہ 2: انسٹالیشن کی تصدیق کریں (3 منٹ)

انسٹالیشن کے بعد اپنا ٹرمینل دوبارہ شروع کریں اور تصدیق کریں کہ Foundry Local کام کر رہا ہے:

```powershell
# Check if Foundry Local is installed correctly
foundry --version

# View available commands
foundry --help
```

متوقع آؤٹ پٹ میں ورژن کی معلومات اور دستیاب کمانڈز دکھائی دینی چاہئیں۔

### مرحلہ 3: Python ماحول سیٹ اپ کریں (5 منٹ)

اس ورکشاپ کے لیے ایک مخصوص Python ماحول بنائیں:

**Windows:**
```powershell
# Create virtual environment
py -m venv .venv

# Activate environment
.\.venv\Scripts\Activate.ps1

# Upgrade pip and install dependencies
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

**macOS/Linux:**
```bash
# Create virtual environment
python3 -m venv .venv

# Activate environment
source .venv/bin/activate

# Upgrade pip and install dependencies
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### مرحلہ 4: اپنا پہلا ماڈل چلائیں (7 منٹ)

اب آئیے اپنا پہلا AI ماڈل مقامی طور پر چلاتے ہیں!

#### Phi-4 Mini سے شروع کریں (پہلے ماڈل کے طور پر تجویز کردہ)

```powershell
# Download and start qwen3-0.6b (small CPU model)
foundry run qwen3-0.6b

# Test the model with a simple prompt
foundry complete qwen3-0.6b "Hello, introduce yourself in one sentence"
```

> [!TIP]
> یہ کمانڈ ماڈل کو (پہلی بار) ڈاؤن لوڈ کرتی ہے اور Foundry Local سروس خودکار طور پر شروع کرتی ہے۔

#### دیکھیں کیا چل رہا ہے

```powershell
# List available models (shows downloaded models)
foundry model list

# Check service status
foundry server status

# See what models are cached locally
foundry cache list
```

#### مختلف ماڈلز آزمائیں

جب phi-4-mini کام کرنے لگے تو دوسرے ماڈلز آزمائیں:

```powershell
# Larger model with better capabilities
foundry complete gpt-oss-20b "Explain edge AI in simple terms"

# Fast, efficient model
foundry complete qwen2.5-0.5b "What are the benefits of local AI inference?"
```

### مرحلہ 5: اپنی پہلی چیٹ ایپلیکیشن بنائیں (10 منٹ)

اب آئیے ایک Python ایپلیکیشن بناتے ہیں جو ابھی شروع کیے گئے ماڈلز استعمال کرے۔

#### چیٹ اسکرپٹ بنائیں

ایک نئی فائل بنائیں جس کا نام ہو `my_first_chat.py` (یا فراہم کردہ نمونہ استعمال کریں):

```python
#!/usr/bin/env python3
"""
My First Foundry Local Chat Application
Using the Foundry Local SDK 2.5.0 Python API
"""

import os
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

def main():
    # Get model alias from environment or use default
    alias = os.getenv("FOUNDRY_LOCAL_ALIAS", "qwen3-0.6b")

    try:
        # Configure and initialize the SDK singleton with its optional web service.
        config = Configuration(
            app_name="edgeai-for-beginners-workshop",
            web=Configuration.WebService(urls="http://127.0.0.1:0"),
        )
        FoundryLocalManager.initialize(config)
        manager = FoundryLocalManager.instance

        # Resolve, download, and load the requested catalog model.
        model = manager.catalog.get_model(alias)
        if model is None:
            raise ValueError(f"Model {alias!r} was not found in the catalog")
        model.download()
        model.load()
        model_id = model.id

        # Start the optional service before reading its bound endpoint.
        manager.start_web_service()
        endpoint = f"{manager.urls[0].rstrip('/')}/v1"
        client = OpenAI(base_url=endpoint, api_key="none")

        print("🤖 Welcome to your first local AI chat!")
        print(f"🤖 Using model: {alias} -> {model_id}")
        print(f"🌐 Endpoint: {endpoint}")
        print("�💡 Type 'quit' to exit\n")

    except Exception as e:
        print(f"❌ Failed to initialize Foundry Local: {e}")
        print("💡 Make sure Foundry Local is installed: foundry --version")
        return

    while True:
        # Get user input
        user_message = input("You: ").strip()

        if user_message.lower() in ['quit', 'exit', 'bye']:
            print("👋 Goodbye!")
            break

        if not user_message:
            continue

        try:
            # Send message to local AI model
            response = client.chat.completions.create(
                model=model_id,
                messages=[
                    {"role": "system", "content": "You are a helpful AI assistant running locally."},
                    {"role": "user", "content": user_message}
                ],
                max_tokens=200,
                temperature=0.7
            )

            # Display the response
            ai_response = response.choices[0].message.content
            print(f"🤖 AI: {ai_response}\n")

        except Exception as e:
            print(f"❌ Error: {e}")
            print("💡 Check service status: foundry server status\n")

if __name__ == "__main__":
    main()
```

> [!TIP]
> **متعلقہ مثالیں**: مزید جدید استعمال کے لیے یہ دیکھیں:
>
> - **Python نمونہ**: `Workshop/samples/session01/chat_bootstrap.py` - اس میں اسٹریمنگ جوابات اور خرابیوں کا نظم شامل ہے
> - **Jupyter Notebook**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - تفصیلی وضاحتوں والا انٹرایکٹو ورژن

#### اپنی چیٹ ایپلیکیشن آزمائیں

```powershell
# The SDK initializes Foundry Local and loads the catalog model.
# Just run your chat application
python my_first_chat.py
```

متبادل: فراہم کردہ نمونے براہِ راست استعمال کریں

```powershell
# Try the complete sample with streaming support
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
```

یا انٹرایکٹو نوٹ بک دیکھیں
ورکشاپ/notebooks/session01_chat_bootstrap.ipynb کو VS Code میں کھولیں

یہ مثالی گفتگوئیں آزمائیں:

- "Microsoft Foundry Local کیا ہے؟"
- "AI ماڈلز مقامی طور پر چلانے کے 3 فائدے بتائیں"
- "ایج AI سمجھنے میں میری مدد کریں"

## آپ نے کیا حاصل کیا

مبارک ہو! آپ نے کامیابی سے:

1. ✅ **Foundry Local انسٹال کیا** اور تصدیق کی کہ یہ کام کر رہا ہے
2. ✅ **اپنا پہلا AI ماڈل شروع کیا** (qwen3-0.6b) مقامی طور پر
3. ✅ **مختلف ماڈلز آزمائے** کمانڈ لائن کے ذریعے
4. ✅ **چیٹ ایپلیکیشن بنائی** جو آپ کے مقامی AI سے منسلک ہوتی ہے
5. ✅ **مقامی AI اِنفرنس کا تجربہ کیا** کلاؤڈ پر انحصار کیے بغیر

## سمجھیں کہ کیا ہوا

### مقامی AI اِنفرنس

- آپ کے AI ماڈلز مکمل طور پر آپ کے کمپیوٹر پر چلتے ہیں
- کوئی ڈیٹا کلاؤڈ پر نہیں بھیجا جاتا
- جوابات آپ کے CPU/GPU
- کا استعمال کرتے ہوئے مقامی طور پر تیار ہوتے ہیں۔ رازداری اور سکیورٹی برقرار رہتی ہیں

### ماڈل مینجمنٹ

- `foundry run` ماڈلز ڈاؤن لوڈ اور شروع کرتی ہے
- **Foundry Local SDK 2.5.0** مینیجر، اختیاری ویب سروس اور کیٹلاگ ماڈل کو شروع کرتا ہے
- ماڈلز مستقبل میں استعمال کے لیے مقامی طور پر کیش کیے جاتے ہیں
- متعدد ماڈلز ڈاؤن لوڈ کیے جا سکتے ہیں، لیکن عموماً ایک وقت میں ایک ہی چلتا ہے
- سروس ماڈل کی لائف سائیکل کا خودکار انتظام کرتی ہے

### SDK اور CLI کے طریقے

- **CLI کا طریقہ**: دستی ماڈل مینجمنٹ بذریعہ `foundry run <model>`
- **SDK کا طریقہ**: ابتدا کریں `FoundryLocalManager` کے ساتھ `Configuration`، پھر ڈاؤن لوڈ کریں/کیٹلاگ ماڈل لوڈ کریں
- **سفارش**: ایپلیکیشنز کے لیے SDK اور جانچ اور کھوج کے لیے CLI استعمال کریں

## عام کمانڈز کا حوالہ

### ضروری CLI کمانڈز

```powershell
# Installation & Setup
foundry --version              # Check installation
foundry --help                 # View all commands

# Model Management
foundry model list             # List available models
foundry run <model>      # Download and start a model
foundry complete <model> "text"  # One-shot prompt
foundry cache list             # Show downloaded models

# Service Management
foundry server status         # Check if service is running
foundry server start          # Start the service manually
foundry server stop           # Stop the service
```

### ماڈل کی سفارشات

- **qwen3-0.6b**: CPU پر چلنے کے قابل چھوٹا ابتدائی ماڈل
- **phi-4-mini**: زیادہ بڑا عمومی مقصد کا ماڈل
- **qwen2.5-0.5b**: تیز ترین اِنفرنس، کم سے کم میموری استعمال
- **gpt-oss-20b**: بہتر معیار کے جوابات، زیادہ وسائل درکار
- **qwen2.5-coder-0.5b**: پروگرامنگ اور کوڈ کے کاموں کے لیے بہتر بنایا گیا

## مسائل کا حل

### "Foundry کمانڈ نہیں ملی"

**حل:**

```powershell
# Restart your terminal after installation
# Or manually add to PATH (Windows)
$env:PATH += ";C:\Program Files\Microsoft\FoundryLocal"
```

### "ماڈل لوڈ نہیں ہو سکا"

**حل:**

```powershell
# Check available system memory
foundry server status

# Try a smaller model first
foundry run qwen3-0.6b

# Check disk space for model downloads
# Models are stored in: %USERPROFILE%\.foundry\models (Windows)
```

### "localhost پر کنکشن مسترد ہوا"

**حل:**

```powershell
# Check if service is running
foundry server status

# Start service if needed
foundry server start

# Use the URL and port shown by `foundry server status`.
```

## اگلے اقدامات

### فوری اگلے اقدامات

1. **آزمائیں** مختلف ماڈلز اور پرامپٹس
2. **ترمیم کریں** مختلف ماڈلز آزمانے کے لیے اپنی چیٹ ایپلیکیشن میں
3. **بنائیں** اپنے پرامپٹس اور جوابات آزمائیں
4. **دیکھیں** سیشن 2: RAG ایپلیکیشنز بنانا

### اعلیٰ درجے کا سیکھنے کا راستہ

1. **سیشن 2**: RAG کے ساتھ AI حل بنائیں (Retrieval-Augmented Generation)
2. **سیشن 3**: مختلف اوپن سورس ماڈلز کا موازنہ کریں
3. **سیشن 4**: جدید ترین ماڈلز کے ساتھ کام کریں
4. **سیشن 5**: ملٹی ایجنٹ AI سسٹمز بنائیں

## ماحولیاتی متغیرات (اختیاری)

مزید جدید استعمال کے لیے، آپ یہ ماحولیاتی متغیرات سیٹ کر سکتے ہیں:

| متغیر | مقصد | مثال |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | استعمال کرنے کے لیے طے شدہ ماڈل | `qwen3-0.6b` |
| `FOUNDRY_LOCAL_ENDPOINT` | اینڈ پوائنٹ URL کو اووررائیڈ کریں | `http://localhost:<port>/v1` |

ایک `.env` فائل اپنے پروجیکٹ ڈائریکٹری میں بنائیں:
```
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
```

بدلیں `<port>` اس پورٹ سے جو `foundry server status`.

## اضافی وسائل

### دستاویزات

- [Foundry Local Python SDK کا حوالہ](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/reference/reference-sdk?pivots=programming-language-python)
- [Foundry Local انسٹالیشن گائیڈ](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)
- [ماڈل کیٹلاگ](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/models)

### نمونہ کوڈ

- **Session01 Python نمونہ**: `Workshop/samples/session01/chat_bootstrap.py` اسٹریمنگ کے ساتھ مکمل چیٹ ایپ
- **Session01 Notebook**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` انٹرایکٹو ٹیوٹوریل
- [Module08 Sample 01](../Module08/samples/01/README.md) REST چیٹ کی فوری شروعات
- [Module08 Sample 02](../Module08/samples/02/README.md) OpenAI SDK انٹیگریشن
- [Module08 Sample 03](../Module08/samples/03/README.md) ماڈل کی دریافت اور بینچ مارکنگ

### کمیونٹی

- [Foundry Local GitHub مباحثے](https://github.com/microsoft/Foundry-Local/discussions)
- [Azure AI کمیونٹی](https://techcommunity.microsoft.com/category/artificialintelligence)

---

**سیشن کا دورانیہ**: 30 منٹ عملی مشق + 15 منٹ سوال و جواب
**مشکل کی سطح**: ابتدائی
**پیشگی تقاضے**: Windows 11/macOS 11+، Python 3.11+، ایڈمن رسائی

## ورکشاپ کی مثالی صورتِ حال

### حقیقی دنیا کا تناظر

**صورتِ حال**: ایک انٹرپرائز IT ٹیم کو حساس ملازمین کے تاثرات پر کارروائی کے لیے آلے پر AI اِنفرنس کا جائزہ لینا ہے، اور اس دوران ڈیٹا بیرونی سروسز کو نہیں بھیجنا۔

**آپ کا مقصد**: یہ دکھائیں کہ مقامی AI ماڈلز مکمل ڈیٹا رازداری برقرار رکھتے ہوئے ایک سیکنڈ سے کم تاخیر میں معیاری جوابات دے سکتے ہیں۔

### آزمائشی پرامپٹس

اپنے سیٹ اپ کی توثیق کے لیے یہ پرامپٹس استعمال کریں:

```json
[
    "List two benefits of local inference.",
    "Summarize why keeping data on device improves privacy.",
    "Give one trade-off when choosing a small model over a large model."
]
```

### کامیابی کے معیار

- ✅ تمام پرامپٹس کے جوابات 2 سیکنڈ سے کم وقت میں ملیں
- ✅ کوئی ڈیٹا آپ کی مقامی مشین سے باہر نہ جائے
- ✅ جوابات متعلقہ اور مددگار ہوں
- ✅ آپ کی چیٹ ایپلیکیشن آسانی سے کام کرے

یہ توثیق یقینی بناتی ہے کہ آپ کا Foundry Local سیٹ اپ سیشن 2 تا 6 کی اعلیٰ درجے کی ورکشاپس کے لیے تیار ہے۔

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->