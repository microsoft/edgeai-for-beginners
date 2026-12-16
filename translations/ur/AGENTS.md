# AGENTS.md

> **EdgeAI for Beginners میں تعاون کے لیے ڈویلپرز کی رہنما کتاب**
> 
> یہ دستاویز اس ریپوزٹری کے ساتھ کام کرنے والے ڈویلپرز، AI ایجنٹس اور معاونین کے لیے جامع معلومات فراہم کرتی ہے۔ اس میں سیٹ اپ، ڈیولپمنٹ کے طریقۂ کار، ٹیسٹنگ اور بہترین طریقے شامل ہیں۔
> 
> **آخری بار تازہ کاری**: 12 دسمبر 2026 | **دستاویز کا ورژن**: 3.1

## فہرستِ مضامین

- [پروجیکٹ کا جائزہ](#project-overview)
- [ریپوزٹری کی ساخت](#repository-structure)
- [ضروری شرائط](#prerequisites)
- [سیٹ اپ کے کمانڈز](#setup-commands)
- [ڈیولپمنٹ کا طریقۂ کار](#development-workflow)
- [ٹیسٹنگ کی ہدایات](#testing-instructions)
- [کوڈ کے انداز کے رہنما اصول](#code-style-guidelines)
- [پل ریکوئسٹ کے رہنما اصول](#pull-request-guidelines)
- [ترجمے کا نظام](#translation-system)
- [Foundry Local کا انضمام](#foundry-local-integration)
- [بلڈ اور تعیناتی](#build-and-deployment)
- [عام مسائل اور ان کا حل](#common-issues-and-troubleshooting)
- [اضافی وسائل](#additional-resources)
- [پروجیکٹ کے لیے مخصوص نوٹس](#project-specific-notes)
- [مدد حاصل کریں](#getting-help)

## پروجیکٹ کا جائزہ

EdgeAI for Beginners ایک جامع تعلیمی ریپوزٹری ہے جو Small Language Models کے ساتھ Edge AI کی ڈیولپمنٹ سکھاتی ہے (SLMs)۔ اس کورس میں EdgeAI کے بنیادی تصورات، ماڈل کی تعیناتی، اصلاح کی تکنیکیں، اور Microsoft Foundry Local اور مختلف AI فریم ورکس کے استعمال سے پروڈکشن کے لیے تیار نفاذ شامل ہیں۔

**اہم ٹیکنالوجیز:**
- عمومی نمونوں کے لیے Python 3.8+؛ Foundry Local SDK کے نمونوں کے لیے Python 3.11+
- .NET C# (AI/ML کے نمونے)
- JavaScript/Electron کے ساتھ Node.js (ڈیسک ٹاپ ایپلی کیشنز کے لیے)
- Microsoft Foundry Local SDK
- Microsoft Windows ML 
- VSCode AI Toolkit
- OpenAI SDK
- AI فریم ورکس: LangChain، Semantic Kernel، Chainlit
- ماڈل کی اصلاح: Llama.cpp، Microsoft Olive، OpenVINO، Apple MLX

**ریپوزٹری کی قسم:** تعلیمی مواد کی ریپوزٹری، جس میں 8 ماڈیولز اور 10 جامع نمونہ ایپلی کیشنز شامل ہیں

**آرکیٹیکچر:** متعدد ماڈیولز پر مشتمل تعلیمی راستہ، جس میں Edge AI کی تعیناتی کے طریقوں کا مظاہرہ کرنے والے عملی نمونے شامل ہیں

## ریپوزٹری کی ساخت

```
edgeai-for-beginners/
├── introduction.md          # Course introduction and overview
├── Module01-07/            # Core educational modules (Markdown)
├── Module08/               # Foundry Local toolkit with 10 samples
│   ├── samples/01-06/     # Foundation samples (Python)
│   ├── samples/07/        # API client (Python)
│   ├── samples/08/        # Windows 11 chat app (Electron)
│   └── samples/09-10/     # Advanced multi-agent systems (Python)
├── Workshop/               # Hands-on workshop materials
│   ├── samples/           # Workshop Python samples with utilities
│   │   ├── session01/     # Chat bootstrap samples
│   │   ├── session02-06/  # Progressive workshop sessions
│   │   └── util/          # Workshop utility modules
│   ├── notebooks/         # Jupyter notebook tutorials
│   └── scripts/           # Validation and testing tools
├── translations/          # Multi-language translations (50+ languages)
├── translated_images/     # Localized images
└── imgs/                  # Course images and assets
```

## ضروری شرائط

### درکار ٹولز

- **Python 3.11+** - Foundry Local SDK 2.5.0 کے نمونوں کے لیے؛ دیگر مثالوں کی اپنی ضروریات ہو سکتی ہیں
- **Node.js 16+** - Electron نمونہ ایپلی کیشن کے لیے
- **Git** - ورژن کنٹرول کے لیے
- **Microsoft Foundry Local** - AI ماڈلز مقامی طور پر چلانے کے لیے

### تجویز کردہ ٹولز

- **Visual Studio Code** - Python، Jupyter اور Pylance ایکسٹینشنز کے ساتھ
- **Windows Terminal** - کمانڈ لائن استعمال کرنے کے بہتر تجربے کے لیے (Windows استعمال کرنے والوں کے لیے)
- **Docker** - کنٹینر میں ڈیولپمنٹ کے لیے (اختیاری)

### سسٹم کی ضروریات

- **RAM**: کم از کم 8GB؛ متعدد ماڈلز کے حالات کے لیے 16GB+ تجویز کیا جاتا ہے
- **اسٹوریج**: ماڈلز اور انحصاروں کے لیے 10GB+ خالی جگہ
- **OS**: Windows 10/11، macOS 11+، یا Linux (Ubuntu 20.04+)
- **ہارڈویئر**: AVX2 سپورٹ والا CPU؛ GPU (CUDA، Qualcomm NPU) اختیاری، لیکن تجویز کردہ

### علم سے متعلق ضروری شرائط

- Python پروگرامنگ کی بنیادی سمجھ
- کمانڈ لائن انٹرفیس سے واقفیت
- AI کے تصورات کی سمجھ/ML کے تصورات (نمونے تیار کرنے کے لیے)
- Git کے طریقۂ کار اور پل ریکوئسٹ کے مراحل

## سیٹ اپ کے کمانڈز

### ریپوزٹری کا سیٹ اپ

```bash
# Clone the repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners

# No build step required - this is primarily an educational content repository
```

### Python نمونوں کا سیٹ اپ (Module08 اور Workshop کے نمونے)

```bash
# Create and activate virtual environment
python -m venv .venv
# On Windows
.venv\Scripts\activate
# On macOS/Linux
source .venv/bin/activate

# Install Foundry Local SDK and dependencies
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"

# Install additional dependencies for Module08 samples
cd Module08
pip install -r requirements.txt

# Install Workshop dependencies
cd ../Workshop
pip install -r requirements.txt
```

### Node.js نمونوں کا سیٹ اپ (نمونہ 08 - Windows Chat App)

```bash
cd Module08/samples/08
npm install

# Start in development mode
npm run dev

# Build for production
npm run build

# Create installer
npm run dist
```

### Foundry Local کا سیٹ اپ

نمونے چلانے کے لیے Foundry Local درکار ہے۔ اسے سرکاری ریپوزٹری سے ڈاؤن لوڈ اور انسٹال کریں:

**انسٹالیشن:**
- **Windows**: `winget install Microsoft.FoundryLocal`
- **macOS**: `brew tap microsoft/foundrylocal && brew install foundrylocal`
- **دستی**: یہاں سے ڈاؤن لوڈ کریں [ریلیزز کا صفحہ](https://github.com/microsoft/Foundry-Local/releases)

**فوری آغاز:**
```bash
# Run a small model in the current Foundry Local catalog
foundry run qwen3-0.6b

# List available models
foundry model list

# Check service status
foundry server status
```

**نوٹ**: Foundry Local آپ کے ہارڈویئر کے لیے موزوں ترین ماڈل ویرینٹ خود منتخب کرتا ہے (CUDA GPU، Qualcomm NPU، یا CPU).

### GA کی حیثیت اور API سے متعلق رہنمائی

- Microsoft نے Foundry Local کو عام دستیابی کے لیے جاری کرنے کا اعلان کیا ہے، لیکن یہ نہ سمجھیں کہ ہر SDK یا ٹول کا لائف سائیکل بھی یکساں ہے۔ 2026-12-13 تک، تازہ ترین Python پیکیج `foundry-local-sdk` 2.5.0، PyPI پر Alpha کے طور پر درجہ بند ہے؛ اس سے پہلے کا 1.2.4 پیکیج بھی Alpha کے طور پر درجہ بند ہے۔ ان نمونوں کے لیے مخصوص 2.5.0 پیکیج استعمال کریں، لیکن اس کے Python API کو Alpha کہیں، جب تک کہ پیکیج کا سرکاری میٹا ڈیٹا GA ریلیز کی تصدیق نہ کرے۔
- Foundry Local CLI کو Microsoft Learn میں Preview کہا گیا ہے۔ CLI کی تازہ ترین ریلیز `cli-preview-0.14.0`ہے؛ CLI کی ہدایات کو Preview کہیں، GA نہیں۔
- کورس کی Azure کلاؤڈ مثالوں میں عام دستیابی والا Microsoft Foundry Models v1، OpenAI سے مطابقت رکھنے والا API استعمال ہوتا ہے۔ بنیادی URL کو `<resource-endpoint>/openai/v1/`پر سیٹ کریں؛ تاریخ والا `api-version` پیرامیٹر شامل نہ کریں۔ فی الحال کورس میں `azure-ai-projects`استعمال نہیں ہوتا، لہٰذا اسے غیر استعمال شدہ انحصار کے طور پر شامل نہ کریں۔
- کورس کے ماحول میں OpenAI Python کلائنٹ کا کم از کم ورژن `3.68.0`ہے۔ اس کم از کم ورژن کو requirements فائلوں اور نوٹ بک کے انسٹالیشن سیلز میں یکساں رکھیں۔

حیثیت کے حوالے سے سرکاری ماخذ:

- [Foundry Local کی GA کا اعلان](https://devblogs.microsoft.com/foundry/foundry-local-ga/)
- [PyPI پر Foundry Local Python SDK](https://pypi.org/project/foundry-local-sdk/)
- [Foundry Local CLI کا حوالہ](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
- [Microsoft Foundry Models v1 API کا لائف سائیکل](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [PyPI پر OpenAI Python SDK](https://pypi.org/project/openai/)

## ڈیولپمنٹ کا طریقۂ کار

### مواد کی ڈیولپمنٹ

اس ریپوزٹری میں بنیادی طور پر **Markdown پر مبنی تعلیمی مواد**. شامل ہے۔ تبدیلیاں کرتے وقت:

1. متعلقہ ماڈیول ڈائریکٹریز میں موجود `.md` فائلوں میں ترمیم کریں
2. موجودہ فارمیٹنگ کے انداز اپنائیں
3. یقینی بنائیں کہ کوڈ کی مثالیں درست اور آزمودہ ہوں
4. ضرورت پڑنے پر متعلقہ ترجمہ شدہ مواد بھی اپ ڈیٹ کریں (یا خودکاری کو یہ کام کرنے دیں)

### نمونہ ایپلی کیشن کی ڈیولپمنٹ

Module08 کے Python نمونوں کے لیے (نمونے 01-07، 09-10):
```bash
cd Module08
python samples/01/chat_quickstart.py "Test message"
```

Workshop کے Python نمونوں کے لیے:
```bash
cd Workshop/samples/session01
python chat_bootstrap.py "Test message"
```

Electron نمونے کے لیے (نمونہ 08):
```bash
cd Module08/samples/08
npm run dev  # Development with hot reload
```

### نمونہ ایپلی کیشنز کی ٹیسٹنگ

Python نمونوں کے خودکار ٹیسٹ نہیں ہیں، لیکن انہیں چلا کر جانچا جا سکتا ہے:
```bash
# Test basic chat functionality
python samples/01/chat_quickstart.py "Hello"

# Test with specific model
set MODEL=phi-4-mini
python samples/02/openai_sdk_client.py
```

Electron نمونے میں ٹیسٹ کا بنیادی ڈھانچہ موجود ہے:
```bash
cd Module08/samples/08
npm test           # Run unit tests
npm run test:e2e   # Run end-to-end tests
npm run lint       # Check code style
```

## ٹیسٹنگ کی ہدایات

### مواد کی توثیق

یہ ریپوزٹری ترجمے کے خودکار طریقۂ کار استعمال کرتی ہے۔ ترجموں کے لیے دستی ٹیسٹنگ درکار نہیں۔

**مواد میں تبدیلیوں کی دستی توثیق:**
1. پیش منظر میں دیکھ کر Markdown کی رینڈرنگ کا جائزہ لیں `.md` فائلیں
2. تصدیق کریں کہ تمام لنکس درست اہداف کی طرف جاتے ہیں
3. دستاویزات میں شامل کوڈ کے کسی بھی ٹکڑے کو آزمائیں
4. تصدیق کریں کہ تصاویر درست طور پر لوڈ ہوتی ہیں

### نمونہ ایپلی کیشنز کی ٹیسٹنگ

**Module08/کے نمونے/08 (Electron ایپ) کی جامع ٹیسٹنگ موجود ہے:**
```bash
cd Module08/samples/08

# Run all tests
npm test

# Run unit tests only
npm test -- --testPathPattern=unit

# Run integration tests
npm run test:integration

# Run E2E tests
npm run test:e2e

# Check test coverage
npm test -- --coverage
```

**Python نمونوں کو دستی طور پر ٹیسٹ کرنا چاہیے:**
```bash
# Module08 samples
python samples/01/chat_quickstart.py "Test prompt"
python samples/04/chainlit_rag.py
python samples/09/multi_agent_system.py

# Workshop samples
cd Workshop/samples/session01
python chat_bootstrap.py "Test prompt"

# Use Workshop validation tools
cd Workshop/scripts
python validate_samples.py  # Validate syntax and imports
python test_samples.py      # Run smoke tests
```

## کوڈ کے انداز کے رہنما اصول

### Markdown مواد

- عنوانات کی یکساں درجہ بندی استعمال کریں (# عنوان کے لیے، ## مرکزی حصوں کے لیے، ### ذیلی حصوں کے لیے)
- زبان کی وضاحت کرنے والے مارکرز کے ساتھ کوڈ بلاکس شامل کریں: ```python, ```bash، ```javascript
- ٹیبلز، فہرستوں اور نمایاں متن کے لیے موجودہ فارمیٹنگ اپنائیں
- لائنیں پڑھنے کے قابل رکھیں (کوشش کریں کہ ~80-100 حروف کی ہوں، لیکن یہ سخت شرط نہیں)
- اندرونی حوالوں کے لیے نسبتی لنکس استعمال کریں

### Python کوڈ کا انداز

- PEP 8 کے اصولوں پر عمل کریں
- جہاں مناسب ہو، ٹائپ ہِنٹس استعمال کریں
- فنکشنز اور کلاسز کے لیے ڈاک اسٹرنگز شامل کریں
- معنی خیز متغیر نام استعمال کریں
- فنکشنز کو مخصوص کام تک محدود اور مختصر رکھیں

### JavaScript/Node.js کوڈ کا انداز

```bash
# Electron sample follows ESLint configuration
cd Module08/samples/08
npm run lint        # Check for style issues
npm run lint:fix    # Auto-fix style issues
npm run format      # Format with Prettier
```

**اہم اصول:**
- نمونہ 08 میں ESLint کی ترتیب فراہم کی گئی ہے
- کوڈ کی فارمیٹنگ کے لیے Prettier
- جدید ES6+ نحو استعمال کریں
- کوڈ بیس میں موجودہ انداز اپنائیں

## پل ریکوئسٹ کے رہنما اصول

### تعاون کا طریقۂ کار

1. **ریپوزٹری کو فورک کریں** اور اس سے ایک نئی برانچ بنائیں `main`
2. **اپنی تبدیلیاں کریں** اور کوڈ کے انداز کے رہنما اصولوں پر عمل کریں
3. **اچھی طرح ٹیسٹ کریں** اور اوپر دی گئی ٹیسٹنگ ہدایات پر عمل کریں
4. **واضح پیغامات کے ساتھ کمٹ کریں** اور Conventional Commits فارمیٹ اپنائیں
5. **اپنے فورک میں پش کریں** اور پل ریکوئسٹ بنائیں
6. **جائزے کے دوران مینٹینرز کی رائے کا جواب دیں** اور ان کی تجاویز پر عمل کریں

### برانچ کے نام رکھنے کا طریقہ

- `feature/<module>-<description>` - نئی خصوصیات یا مواد کے لیے
- `fix/<module>-<description>` - بگ فکسز کے لیے
- `docs/<description>` - دستاویزات میں بہتری کے لیے
- `refactor/<description>` - کوڈ کی ریفیکٹرنگ کے لیے

### کمٹ پیغام کا فارمیٹ

اس پر عمل کریں: [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(<scope>): <description>

[optional body]

[optional footer]
```

**مثالیں:**
```
feat(Module08): add intent-based routing notebook
docs(AGENTS): update Foundry Local setup instructions
fix(samples/08): resolve Electron build issue
```

### عنوان کا فارمیٹ
```
[ModuleXX] Brief description of change
```
یا
```
[Module08/samples/XX] Description for sample changes
```

### ضابطۂ اخلاق

تمام معاونین کے لیے ضروری ہے کہ وہ [Microsoft Open Source ضابطۂ اخلاق](https://opensource.microsoft.com/codeofconduct/)پر عمل کریں۔ براہِ کرم تعاون کرنے سے پہلے [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) کا جائزہ لیں۔

### جمع کرانے سے پہلے

**مواد میں تبدیلیوں کے لیے:**
- ترمیم شدہ تمام Markdown فائلوں کا پیش منظر دیکھیں
- تصدیق کریں کہ لنکس اور تصاویر درست کام کرتے ہیں
- املا اور قواعد کی غلطیاں چیک کریں

**نمونہ کوڈ میں تبدیلیوں کے لیے (Module08/کے نمونے/08):**
```bash
npm run lint
npm test
```

**Python نمونوں میں تبدیلیوں کے لیے:**
- ٹیسٹ کریں کہ نمونہ کامیابی سے چلتا ہے
- تصدیق کریں کہ خرابیوں کا انتظام درست کام کرتا ہے
- Foundry Local کے ساتھ مطابقت چیک کریں

### جائزے کا عمل

- تعلیمی مواد کی درستگی اور وضاحت کے لیے جانچ کی جاتی ہے
- کوڈ کے نمونوں کی فعالیت جانچی جاتی ہے
- GitHub Actions ترجمے کی تازہ کاریوں کو خودکار طریقے سے سنبھالتا ہے

## ترجمے کا نظام

**اہم:** یہ ریپوزٹری GitHub Actions کے ذریعے خودکار ترجمہ استعمال کرتی ہے۔

- ترجمے `/translations/` ڈائریکٹری میں موجود ہیں (50+ زبانیں)
- اس ورک فلو کے ذریعے خودکار طور پر `co-op-translator.yml` چلائے جاتے ہیں
- **ترجمے کی فائلوں میں دستی ترمیم نہ کریں** - یہ فائلیں اووررائٹ ہو جائیں گی
- صرف روٹ اور ماڈیول ڈائریکٹریز میں موجود انگریزی ماخذ فائلوں میں ترمیم کریں
- ترجمے خودکار طور پر اس برانچ میں پش کرنے پر تیار ہوتے ہیں: `main` برانچ

## Foundry Local کا انضمام

Module08 کے زیادہ تر نمونوں کے لیے Microsoft Foundry Local کا چلنا ضروری ہے۔

### انسٹالیشن اور سیٹ اپ

**Foundry Local انسٹال کریں:**
```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Python SDK انسٹال کریں:**
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### Foundry Local شروع کرنا
```bash
# Start the runtime and run a small model from the current catalog
foundry run qwen3-0.6b

# Check service status
foundry server status

# List available models
foundry model list
```

### SDK کا استعمال (Python)
```python
from foundry_local_sdk import (
    ChatSession,
    Configuration,
    FoundryLocalManager,
    MessageItem,
    Request,
    TextItem,
)

FoundryLocalManager.initialize(Configuration(app_name="EdgeAIForBeginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen3-0.6b")
if model is None:
    raise RuntimeError("The qwen3-0.6b alias is not available in this catalog.")
model.download()
model.load()

with ChatSession(model) as session:
    with Request().add_item(MessageItem.user("Hello!")) as request:
        with session.process_request(request) as response:
            for item in response:
                if isinstance(item, TextItem):
                    print(item.text)

model.unload()
manager.close()
```

### Foundry Local کی تصدیق
```bash
# Service status and endpoint
foundry server status

# List loaded models (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models

# Note: Port is displayed when running 'foundry server status'
```

### نمونوں کے لیے ماحولیاتی متغیرات

زیادہ تر نمونے یہ ماحولیاتی متغیرات استعمال کرتے ہیں:
```bash
# Foundry Local configuration
# Model alias used by the local samples
set MODEL=qwen3-0.6b
# The in-process SDK does not require an API key. HTTP samples may use a
# placeholder key when they explicitly start the optional local web service.
set API_KEY=none

# Optional HTTP endpoint (only for samples using the web service).
# Replace PORT with the port reported by the running service.
set BASE_URL=http://localhost:PORT

# Microsoft Foundry project clients use this endpoint with Microsoft Entra ID.
set FOUNDRY_PROJECT_ENDPOINT=https://your-resource.services.ai.azure.com/api/projects/your-project

# OpenAI-compatible Microsoft Foundry endpoints accept a key or bearer token.
set AZURE_INFERENCE_CREDENTIAL=your-key-or-token
```

**نوٹ**: Foundry Local SDK 2.5.0 بطور ڈیفالٹ اسی عمل کے اندر انفرنس چلاتا ہے۔ OpenAI سے مطابقت رکھنے والا HTTP استعمال کرنے والے نمونوں کے لیے اختیاری ویب سروس کو واضح طور پر شروع کرنا اور اس کا بتایا ہوا URL استعمال کرنا ضروری ہے۔ کیٹلاگ کے عرفی نام اور دستیاب ویرینٹس ہارڈویئر کے مطابق ہوتے ہیں اور وقت کے ساتھ تبدیل ہو سکتے ہیں۔ Python پیکیج کو Alpha کے طور پر درجہ بند کیا گیا ہے؛ CLI، Preview ہے۔

## بلڈ اور تعیناتی

### مواد کی تعیناتی

یہ ریپوزٹری بنیادی طور پر دستاویزات پر مشتمل ہے؛ مواد کے لیے بلڈ کا کوئی عمل درکار نہیں۔

### نمونہ ایپلی کیشن کی بلڈنگ

**Electron ایپلی کیشن (Module08/کے نمونے/08):**
```bash
cd Module08/samples/08

# Development build
npm run dev

# Production build
npm run build

# Create Windows installer
npm run dist

# Create portable executable
npm run pack
```

**Python کے نمونے:**
بلڈ کا کوئی عمل نہیں؛ نمونے براہِ راست Python انٹرپریٹر سے چلائے جاتے ہیں۔

## عام مسائل اور ان کا حل

> **مشورہ**: دیکھیں [GitHub کے مسائل](https://github.com/microsoft/edgeai-for-beginners/issues) معلوم مسائل اور ان کے حل کے لیے۔

### اہم مسائل (کام روک دینے والے)

#### Foundry Local نہیں چل رہا
**مسئلہ:** نمونے کنکشن کی خرابیوں کے ساتھ ناکام ہو جاتے ہیں

**حل:**
```bash
# Check if service is running
foundry server status

# Start service with a model
foundry run qwen3-0.6b

# Or explicitly start service
foundry server start

# List loaded models
foundry model list

# Verify via REST API (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models
```

### عام مسائل (درمیانے)

#### Python ورچوئل ماحول کے مسائل
**مسئلہ:** ماڈیول درآمد کرنے میں خرابیاں

**حل:**
```bash
# Ensure virtual environment is activated
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

#### Electron کی بلڈ کے مسائل
**مسئلہ:** npm install یا بلڈ میں ناکامی

**حل:**
```bash
cd Module08/samples/08
# Clean install
npm run clean
rm -rf node_modules package-lock.json
npm install
```

### ورک فلو کے مسائل (معمولی)

#### ترجمے کے ورک فلو میں تضادات
**مسئلہ:** ترجمے کی PR آپ کی تبدیلیوں سے متصادم ہے

**حل:**
- صرف انگریزی ماخذ فائلوں میں ترمیم کریں
- ترجموں کا کام خودکار ترجمے کے ورک فلو پر چھوڑ دیں
- اگر تضاد پیدا ہو تو، ترجمے ضم ہونے کے بعد `main` اپنی برانچ میں ضم کریں

#### ماڈل ڈاؤن لوڈ کرنے میں ناکامی
**مسئلہ:** Foundry Local ماڈلز ڈاؤن لوڈ کرنے میں ناکام ہے

**حل:**
```bash
# Check internet connectivity
# Clear model cache and retry
foundry cache remove <model-alias>
foundry run <model-alias>

# Check available disk space (models can be 2-16GB)
# Verify firewall settings allow downloads
```

## اضافی وسائل

### سیکھنے کے راستے
- **ابتدائی راستہ:** ماڈیول 01-02 (7-9 گھنٹے)
- **درمیانی راستہ:** ماڈیول 03-04 (9-11 گھنٹے)
- **اعلیٰ راستہ:** ماڈیول 05-07 (12-15 گھنٹے)
- **ماہرین کا راستہ:** ماڈیول 08 (8-10 گھنٹے)
- **عملی ورکشاپ:** Workshop کا مواد (6-8 گھنٹے)

### ماڈیول کے اہم موضوعات
- **Module01:** EdgeAI کے بنیادی تصورات اور حقیقی دنیا کے مطالعات
- **Module02:** Small Language Model (SLM) فیملیز اور آرکیٹیکچرز
- **Module03:** مقامی اور کلاؤڈ تعیناتی کی حکمتِ عملیاں
- **Module04:** متعدد فریم ورکس کے ساتھ ماڈل کی اصلاح (Llama.cpp، Microsoft Olive، OpenVINO، Qualcomm QNN، Apple MLX)
- **Module05:** SLMOps - پروڈکشن آپریشنز
- **Module06:** AI ایجنٹس اور فنکشن کالنگ
- **Module07:** پلیٹ فارم کے لحاظ سے نفاذ
- **Module08:** 10 جامع نمونوں کے ساتھ Foundry Local ٹول کٹ

### بیرونی انحصارات
- [Microsoft Foundry Local](https://github.com/microsoft/Foundry-Local) - OpenAI سے مطابقت رکھنے والی API کے ساتھ مقامی AI ماڈل رن ٹائم
  - [دستاویزات](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
  - [Python SDK 2.5.0](https://github.com/microsoft/Foundry-Local/blob/releases/rel-2.5.0/sdk_v2/python/README.md)
  - [JavaScript SDK](https://github.com/microsoft/Foundry-Local/tree/main/sdk/javascript)
- [Llama.cpp](https://github.com/ggml-org/llama.cpp) - اصلاح کا فریم ورک
- [Microsoft Olive](https://microsoft.github.io/Olive/) - ماڈل کی اصلاح کے لیے ٹول کٹ
- [OpenVINO](https://docs.openvino.ai/) - Intel کی اصلاح کی ٹول کٹ

## پروجیکٹ سے متعلق نوٹس

### Module08 کی نمونہ ایپلیکیشنز

ریپوزٹری میں 10 جامع نمونہ ایپلیکیشنز شامل ہیں:

1. **01-REST Chat کا فوری آغاز** - OpenAI SDK کا بنیادی انضمام
2. **02-OpenAI SDK انضمام** - SDK کی جدید خصوصیات
3. **03-ماڈل کی دریافت اور بینچ مارکنگ** - ماڈلز کا موازنہ کرنے کے ٹولز
4. **04-Chainlit RAG ایپلیکیشن** - بازیافت سے تقویت یافتہ جنریشن
5. **05-ملٹی ایجنٹ آرکیسٹریشن** - ایجنٹس کے درمیان بنیادی ہم آہنگی
6. **06-ماڈلز بطور ٹولز راؤٹر** - ذہین ماڈل روٹنگ
7. **07-براہِ راست API کلائنٹ** - نچلی سطح کا API انضمام
8. **08-Windows 11 چیٹ ایپ** - مقامی Electron ڈیسک ٹاپ ایپلیکیشن
9. **09-جدید ملٹی ایجنٹ سسٹم** - پیچیدہ ایجنٹ آرکیسٹریشن
10. **10-Foundry Tools فریم ورک** - LangChain/Semantic Kernel انضمام

### ورکشاپ کی نمونہ ایپلیکیشنز

ورکشاپ میں عملی نفاذ کے ساتھ 6 بتدریج سیشن شامل ہیں:

1. **سیشن 01** - Foundry Local کے انضمام کے ساتھ چیٹ کا ابتدائی سیٹ اپ
2. **سیشن 02** - RAG پائپ لائن اور RAGAS کے ساتھ جانچ
3. **سیشن 03** - اوپن سورس ماڈلز کی بینچ مارکنگ
4. **سیشن 04** - ماڈلز کا موازنہ اور انتخاب
5. **سیشن 05** - ملٹی ایجنٹ آرکیسٹریشن سسٹمز
6. **سیشن 06** - ماڈل روٹنگ اور پائپ لائن کا انتظام

ہر نمونہ Foundry Local کے ساتھ ایج AI کی تیاری کے مختلف پہلوؤں کا مظاہرہ کرتا ہے۔

### کارکردگی سے متعلق نکات

- SLMs کو ایج پر تعیناتی کے لیے بہتر بنایا گیا ہے (2-16GB RAM)
- مقامی انفرنس سے 50-500ms میں جواب ملتا ہے
- کوانٹائزیشن کی تکنیکیں 85% کارکردگی برقرار رکھتے ہوئے سائز میں 75% کمی حاصل کرتی ہیں
- مقامی ماڈلز کے ساتھ حقیقی وقت میں گفتگو کی صلاحیتیں

### سیکیورٹی اور رازداری

- تمام پراسیسنگ مقامی طور پر ہوتی ہے - کوئی ڈیٹا کلاؤڈ پر نہیں بھیجا جاتا
- رازداری کے حوالے سے حساس ایپلیکیشنز کے لیے موزوں (صحت کی دیکھ بھال، مالیات)
- ڈیٹا کی خودمختاری کے تقاضے پورے کرتا ہے
- Foundry Local مکمل طور پر مقامی ہارڈویئر پر چلتا ہے

## مدد حاصل کریں

### دستاویزات

- **مرکزی README**: [README.md](README.md) - ریپوزٹری کا جائزہ اور سیکھنے کے راستے
- **مطالعے کی رہنما کتاب**: [STUDY_GUIDE.md](STUDY_GUIDE.md) - سیکھنے کے وسائل اور ٹائم لائن
- **معاونت**: [SUPPORT.md](SUPPORT.md) - مدد حاصل کرنے کا طریقہ
- **سیکیورٹی**: [SECURITY.md](SECURITY.md) - سیکیورٹی کے مسائل کی اطلاع دینا

### کمیونٹی کی معاونت

- **GitHub مسائل**: [بگز کی اطلاع دیں یا خصوصیات کی درخواست کریں](https://github.com/microsoft/edgeai-for-beginners/issues)
- **GitHub مباحثے**: [سوالات پوچھیں اور خیالات کا تبادلہ کریں](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **Foundry Local کے مسائل**: [Foundry Local کے تکنیکی مسائل](https://github.com/microsoft/Foundry-Local/issues)

### رابطہ

- **منتظمین**: دیکھیں [CODEOWNERS](https://github.com/microsoft/edgeai-for-beginners/blob/main/.github/CODEOWNERS)
- **سیکیورٹی کے مسائل**: میں ذمہ دارانہ انکشاف کے طریقۂ کار پر عمل کریں [SECURITY.md](SECURITY.md)
- **Microsoft معاونت**: انٹرپرائز معاونت کے لیے Microsoft کسٹمر سروس سے رابطہ کریں

### اضافی وسائل

- **Microsoft Learn**: [AI اور مشین لرننگ کے سیکھنے کے راستے](https://learn.microsoft.com/training/browse/?products=ai-services)
- **Foundry Local دستاویزات**: [سرکاری دستاویزات](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
- **کمیونٹی کے نمونے**: ملاحظہ کریں [GitHub مباحثے](https://github.com/microsoft/edgeai-for-beginners/discussions) کمیونٹی کی شراکتوں کے لیے

---

**یہ تعلیمی ریپوزٹری ایج AI کی تیاری سکھانے پر مرکوز ہے۔ بنیادی طور پر تعاون کا طریقہ تعلیمی مواد کو بہتر بنانا اور ایسے نمونے شامل کرنا ہے جو/ایج AI کے تصورات کا مظاہرہ کرنے والی نمونہ ایپلیکیشنز کو بہتر بنانا.**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->