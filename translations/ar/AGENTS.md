# AGENTS.md

> **دليل المطورين للمساهمة في EdgeAI for Beginners**
> 
> يقدم هذا المستند معلومات شاملة للمطورين ووكلاء الذكاء الاصطناعي والمساهمين الذين يعملون على هذا المستودع. ويغطي الإعداد وسير عمل التطوير والاختبار وأفضل الممارسات.
> 
> **آخر تحديث**: 12 ديسمبر 2026 | **إصدار المستند**: 3.1

## جدول المحتويات

- [نظرة عامة على المشروع](#project-overview)
- [بنية المستودع](#repository-structure)
- [المتطلبات الأساسية](#prerequisites)
- [أوامر الإعداد](#setup-commands)
- [سير عمل التطوير](#development-workflow)
- [تعليمات الاختبار](#testing-instructions)
- [إرشادات أسلوب كتابة التعليمات البرمجية](#code-style-guidelines)
- [إرشادات طلبات السحب](#pull-request-guidelines)
- [نظام الترجمة](#translation-system)
- [تكامل Foundry Local](#foundry-local-integration)
- [الإنشاء والنشر](#build-and-deployment)
- [المشكلات الشائعة واستكشاف الأخطاء وإصلاحها](#common-issues-and-troubleshooting)
- [مصادر إضافية](#additional-resources)
- [ملاحظات خاصة بالمشروع](#project-specific-notes)
- [الحصول على المساعدة](#getting-help)

## نظرة عامة على المشروع

EdgeAI for Beginners مستودع تعليمي شامل يعلّم تطوير الذكاء الاصطناعي الطرفي باستخدام نماذج اللغة الصغيرة (SLMs). تغطي الدورة أساسيات الذكاء الاصطناعي الطرفي، ونشر النماذج، وتقنيات التحسين، والتطبيقات الجاهزة للإنتاج باستخدام Microsoft Foundry Local وأطر عمل مختلفة للذكاء الاصطناعي.

**التقنيات الأساسية:**
- Python 3.8+ للعينات العامة؛ وPython 3.11+ لعينات Foundry Local SDK
- .NET C# (AI/عينات ML)
- JavaScript/Node.js مع Electron (لتطبيقات سطح المكتب)
- Microsoft Foundry Local SDK
- Microsoft Windows ML 
- VSCode AI Toolkit
- OpenAI SDK
- أطر عمل الذكاء الاصطناعي: LangChain وSemantic Kernel وChainlit
- تحسين النماذج: Llama.cpp وMicrosoft Olive وOpenVINO وApple MLX

**نوع المستودع:** مستودع محتوى تعليمي يضم 8 وحدات و10 تطبيقات نموذجية شاملة

**البنية:** مسار تعلّم متعدد الوحدات يتضمن عينات عملية توضح أنماط نشر الذكاء الاصطناعي الطرفي

## بنية المستودع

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

## المتطلبات الأساسية

### الأدوات المطلوبة

- **Python 3.11+** - لعينات Foundry Local SDK 2.5.0؛ قد تكون للأمثلة الأخرى متطلباتها الخاصة
- **Node.js 16+** - لتطبيق Electron النموذجي
- **Git** - للتحكم في الإصدارات
- **Microsoft Foundry Local** - لتشغيل نماذج الذكاء الاصطناعي محليًا

### الأدوات الموصى بها

- **Visual Studio Code** - مع إضافات Python وJupyter وPylance
- **Windows Terminal** - لتجربة أفضل في سطر الأوامر (لمستخدمي Windows)
- **Docker** - للتطوير باستخدام الحاويات (اختياري)

### متطلبات النظام

- **ذاكرة الوصول العشوائي**: 8GB كحد أدنى، ويوصى بـ 16GB أو أكثر في سيناريوهات استخدام نماذج متعددة
- **مساحة التخزين**: 10GB أو أكثر من المساحة الحرة للنماذج والتبعيات
- **نظام التشغيل**: Windows 10/11 أو macOS 11+ أو Linux (Ubuntu 20.04+)
- **الأجهزة**: وحدة معالجة مركزية تدعم AVX2؛ ووحدة معالجة رسومات (CUDA أو Qualcomm NPU) اختياري لكنه موصى به

### المعرفة المطلوبة مسبقًا

- فهم أساسي لبرمجة Python
- الإلمام بواجهات سطر الأوامر
- فهم مفاهيم الذكاء الاصطناعي/والتعلم الآلي (لتطوير العينات)
- سير عمل Git وإجراءات طلبات السحب

## أوامر الإعداد

### إعداد المستودع

```bash
# Clone the repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners

# No build step required - this is primarily an educational content repository
```

### إعداد عينات Python (عينات Module08 وWorkshop)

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

### إعداد عينات Node.js (العينة 08 - تطبيق الدردشة لـ Windows)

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

### إعداد Foundry Local

يلزم Foundry Local لتشغيل العينات. نزّله وثبّته من المستودع الرسمي:

**التثبيت:**
- **Windows**: `winget install Microsoft.FoundryLocal`
- **macOS**: `brew tap microsoft/foundrylocal && brew install foundrylocal`
- **يدوي**: نزّل من [صفحة الإصدارات](https://github.com/microsoft/Foundry-Local/releases)

**البدء السريع:**
```bash
# Run a small model in the current Foundry Local catalog
foundry run qwen3-0.6b

# List available models
foundry model list

# Check service status
foundry server status
```

**ملاحظة**: يحدد Foundry Local تلقائيًا أفضل إصدار للنموذج بما يناسب أجهزتك (وحدة معالجة رسومات CUDA أو Qualcomm NPU أو وحدة المعالجة المركزية).

### حالة التوفر العام وإرشادات واجهة API

- أعلنت Microsoft عن إتاحة Foundry Local بشكل عام، لكن لا تفترض أن دورة حياة كل SDK أو أداة متماثلة. اعتبارًا من 2026-12-13، أحدث حزمة Python `foundry-local-sdk` 2.5.0 مصنّفة على أنها Alpha في PyPI؛ كما أن الحزمة الأقدم 1.2.4 مصنّفة أيضًا على أنها Alpha. استخدم الحزمة المثبّتة بالإصدار 2.5.0 لهذه العينات، لكن صف واجهة Python API بأنها Alpha إلى أن تشير بيانات الحزمة الرسمية إلى إصدار متاح بشكل عام.
- واجهة سطر الأوامر Foundry Local في مرحلة المعاينة وفقًا لـ Microsoft Learn. أحدث إصدار من CLI هو `cli-preview-0.14.0`؛ لذا صف تعليمات CLI بأنها في مرحلة المعاينة، لا بأنها متاحة بشكل عام.
- تستخدم أمثلة Azure السحابية في الدورة واجهة Microsoft Foundry Models v1 المتوافقة مع OpenAI والمتاحة بشكل عام. عيّن عنوان URL الأساسي إلى `<resource-endpoint>/openai/v1/`؛ ولا تضف معلمة مؤرخة `api-version` إذ لا تستخدم الدورة حاليًا `azure-ai-projects`، لذا لا تضفه كتبعية غير مستخدمة.
- الحد الأدنى لإصدار عميل OpenAI لـ Python في بيئات الدورة هو `3.68.0`. حافظ على اتساق هذا الحد الأدنى في جميع ملفات المتطلبات وخلايا تثبيت دفاتر الملاحظات.

مراجع الحالة الرسمية:

- [إعلان الإتاحة العامة لـ Foundry Local](https://devblogs.microsoft.com/foundry/foundry-local-ga/)
- [Foundry Local Python SDK على PyPI](https://pypi.org/project/foundry-local-sdk/)
- [مرجع Foundry Local CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
- [دورة حياة واجهة Microsoft Foundry Models v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [OpenAI Python SDK على PyPI](https://pypi.org/project/openai/)

## سير عمل التطوير

### تطوير المحتوى

يحتوي هذا المستودع أساسًا على **محتوى تعليمي بتنسيق Markdown**. عند إجراء تغييرات:

1. حرّر ملفات `.md` في أدلة الوحدات المناسبة
2. اتبع أنماط التنسيق الحالية
3. تأكد من دقة أمثلة التعليمات البرمجية واختبارها
4. حدّث المحتوى المترجم المقابل عند الحاجة (أو اترك الأمر للأتمتة)

### تطوير التطبيقات النموذجية

لعينات Python في Module08 (العينات 01-07 و09-10):
```bash
cd Module08
python samples/01/chat_quickstart.py "Test message"
```

لعينات Python في Workshop:
```bash
cd Workshop/samples/session01
python chat_bootstrap.py "Test message"
```

لعينة Electron (العينة 08):
```bash
cd Module08/samples/08
npm run dev  # Development with hot reload
```

### اختبار التطبيقات النموذجية

لا تتضمن عينات Python اختبارات آلية، لكن يمكن التحقق منها بتشغيلها:
```bash
# Test basic chat functionality
python samples/01/chat_quickstart.py "Hello"

# Test with specific model
set MODEL=phi-4-mini
python samples/02/openai_sdk_client.py
```

تتضمن عينة Electron بنية تحتية للاختبار:
```bash
cd Module08/samples/08
npm test           # Run unit tests
npm run test:e2e   # Run end-to-end tests
npm run lint       # Check code style
```

## تعليمات الاختبار

### التحقق من صحة المحتوى

يستخدم المستودع مسارات عمل آلية للترجمة. لا يلزم إجراء اختبار يدوي للترجمات.

**التحقق اليدوي من تغييرات المحتوى:**
1. راجع عرض Markdown بمعاينة `.md` الملفات
2. تحقق من أن جميع الروابط تشير إلى أهداف صالحة
3. اختبر أي مقتطفات تعليمات برمجية مضمنة في الوثائق
4. تحقق من تحميل الصور على نحو صحيح

### اختبار التطبيقات النموذجية

**عينات/Module08/08 (تطبيق Electron) يتضمن اختبارات شاملة:**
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

**ينبغي اختبار عينات Python يدويًا:**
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

## إرشادات أسلوب كتابة التعليمات البرمجية

### محتوى Markdown

- استخدم تسلسلاً هرميًا متسقًا للعناوين (# للعنوان، ## للأقسام الرئيسية، ### للأقسام الفرعية)
- أدرج كتل التعليمات البرمجية مع محددات اللغة: ```python, ```bash و ```javascript
- اتبع التنسيق الحالي للجداول والقوائم والتأكيد
- اجعل الأسطر سهلة القراءة (استهدف ~80-100 حرف، لكن دون التقيد الصارم بذلك)
- استخدم روابط نسبية للإشارات الداخلية

### أسلوب كتابة تعليمات Python البرمجية

- اتبع اصطلاحات PEP 8
- استخدم تلميحات الأنواع حيثما كان ذلك مناسبًا
- أدرج سلاسل توثيق للدوال والفئات
- استخدم أسماء متغيرات معبّرة
- اجعل الدوال محددة الغرض وموجزة

### JavaScript/أسلوب كتابة تعليمات Node.js البرمجية

```bash
# Electron sample follows ESLint configuration
cd Module08/samples/08
npm run lint        # Check for style issues
npm run lint:fix    # Auto-fix style issues
npm run format      # Format with Prettier
```

**الاصطلاحات الأساسية:**
- تكوين ESLint متوفر في العينة 08
- استخدم Prettier لتنسيق التعليمات البرمجية
- استخدم صياغة ES6+ الحديثة
- اتبع الأنماط الحالية في قاعدة التعليمات البرمجية

## إرشادات طلبات السحب

### سير عمل المساهمة

1. **أنشئ تفرعًا للمستودع** وأنشئ فرعًا جديدًا انطلاقًا من `main`
2. **أجرِ تغييراتك** باتباع إرشادات أسلوب كتابة التعليمات البرمجية
3. **اختبرها بدقة** وفقًا لتعليمات الاختبار أعلاه
4. **أرسل التغييرات برسائل واضحة** باتباع تنسيق Conventional Commits
5. **ادفع التغييرات إلى تفرعك** وأنشئ طلب سحب
6. **استجب للملاحظات** الواردة من القائمين على الصيانة أثناء المراجعة

### اصطلاح تسمية الفروع

- `feature/<module>-<description>` - للميزات أو المحتوى الجديد
- `fix/<module>-<description>` - لإصلاح الأخطاء
- `docs/<description>` - لتحسينات الوثائق
- `refactor/<description>` - لإعادة هيكلة التعليمات البرمجية

### تنسيق رسائل الإيداع

اتبع [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(<scope>): <description>

[optional body]

[optional footer]
```

**أمثلة:**
```
feat(Module08): add intent-based routing notebook
docs(AGENTS): update Foundry Local setup instructions
fix(samples/08): resolve Electron build issue
```

### تنسيق العنوان
```
[ModuleXX] Brief description of change
```
أو
```
[Module08/samples/XX] Description for sample changes
```

### مدونة قواعد السلوك

يجب على جميع المساهمين الالتزام بـ [مدونة قواعد السلوك للمصدر المفتوح من Microsoft](https://opensource.microsoft.com/codeofconduct/). يُرجى مراجعة [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) قبل المساهمة.

### قبل الإرسال

**لتغييرات المحتوى:**
- عاين جميع ملفات Markdown المعدّلة
- تحقق من عمل الروابط والصور
- تحقق من الأخطاء الإملائية والنحوية

**لتغييرات التعليمات البرمجية للعينات (عينات/Module08/08):**
```bash
npm run lint
npm test
```

**لتغييرات عينات Python:**
- اختبر تشغيل العينة بنجاح
- تحقق من عمل معالجة الأخطاء
- تحقق من التوافق مع Foundry Local

### عملية المراجعة

- تُراجع تغييرات المحتوى التعليمي للتحقق من دقتها ووضوحها
- تُختبر العينات البرمجية للتحقق من وظائفها
- تُعالج تحديثات الترجمة تلقائيًا بواسطة GitHub Actions

## نظام الترجمة

**مهم:** يستخدم هذا المستودع الترجمة الآلية عبر GitHub Actions.

- توجد الترجمات في دليل `/translations/` الترجمات (أكثر من 50 لغة)
- تتم آليًا عبر مسار العمل `co-op-translator.yml` سير العمل
- **لا تحرّر ملفات الترجمة يدويًا** - فستُستبدل
- حرّر فقط ملفات المصدر الإنجليزية في الدليل الجذر وأدلة الوحدات
- تُنشأ الترجمات تلقائيًا عند الدفع إلى الفرع `main` الفرع

## تكامل Foundry Local

تتطلب معظم عينات Module08 تشغيل Microsoft Foundry Local.

### التثبيت والإعداد

**ثبّت Foundry Local:**
```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**ثبّت Python SDK:**
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### بدء تشغيل Foundry Local
```bash
# Start the runtime and run a small model from the current catalog
foundry run qwen3-0.6b

# Check service status
foundry server status

# List available models
foundry model list
```

### استخدام SDK (Python)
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

### التحقق من Foundry Local
```bash
# Service status and endpoint
foundry server status

# List loaded models (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models

# Note: Port is displayed when running 'foundry server status'
```

### متغيرات البيئة للعينات

تستخدم معظم العينات متغيرات البيئة التالية:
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

**ملاحظة**: يشغّل Foundry Local SDK 2.5.0 الاستدلال ضمن العملية افتراضيًا. يجب على العينات التي تستخدم HTTP المتوافق مع OpenAI بدء خدمة الويب الاختيارية صراحةً واستخدام عنوان URL الذي تعرضه. تعتمد الأسماء البديلة في الكتالوج والإصدارات المتاحة على الأجهزة وقد تتغير بمرور الوقت. حزمة Python مصنّفة Alpha؛ أما CLI ففي مرحلة المعاينة.

## الإنشاء والنشر

### نشر المحتوى

هذا المستودع عبارة أساسًا عن وثائق، لذا لا يلزم إجراء عملية إنشاء للمحتوى.

### إنشاء التطبيقات النموذجية

**تطبيق Electron (عينات/Module08/08):**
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

**عينات Python:**
لا توجد عملية إنشاء؛ تُشغّل العينات مباشرةً باستخدام مفسر Python.

## المشكلات الشائعة واستكشاف الأخطاء وإصلاحها

> **تلميح**: راجع [مشكلات GitHub](https://github.com/microsoft/edgeai-for-beginners/issues) للاطلاع على المشكلات والحلول المعروفة.

### المشكلات الحرجة (مانعة)

#### Foundry Local غير قيد التشغيل
**المشكلة:** تفشل العينات بسبب أخطاء في الاتصال

**الحل:**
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

### المشكلات الشائعة (متوسطة)

#### مشكلات البيئة الافتراضية لـ Python
**المشكلة:** أخطاء استيراد الوحدات

**الحل:**
```bash
# Ensure virtual environment is activated
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

#### مشكلات إنشاء Electron
**المشكلة:** إخفاقات npm install أو الإنشاء

**الحل:**
```bash
cd Module08/samples/08
# Clean install
npm run clean
rm -rf node_modules package-lock.json
npm install
```

### مشكلات سير العمل (طفيفة)

#### تعارضات مسار عمل الترجمة
**المشكلة:** يتعارض طلب سحب الترجمة مع تغييراتك

**الحل:**
- حرّر ملفات المصدر الإنجليزية فقط
- اترك لمسار عمل الترجمة الآلي مهمة معالجة الترجمات
- إذا حدثت تعارضات، فادمج `main` في فرعك بعد دمج الترجمات

#### إخفاقات تنزيل النماذج
**المشكلة:** يتعذر على Foundry Local تنزيل النماذج

**الحل:**
```bash
# Check internet connectivity
# Clear model cache and retry
foundry cache remove <model-alias>
foundry run <model-alias>

# Check available disk space (models can be 2-16GB)
# Verify firewall settings allow downloads
```

## مصادر إضافية

### مسارات التعلّم
- **مسار المبتدئين:** الوحدتان 01-02 (7-9 ساعات)
- **مسار المستوى المتوسط:** الوحدتان 03-04 (9-11 ساعة)
- **مسار المتقدمين:** الوحدات 05-07 (12-15 ساعة)
- **مسار الخبراء:** الوحدة 08 (8-10 ساعات)
- **ورشة تطبيقية:** مواد ورشة العمل (6-8 ساعات)

### محتوى الوحدات الأساسية
- **Module01:** أساسيات الذكاء الاصطناعي الطرفي ودراسات حالة واقعية
- **Module02:** نماذج اللغة الصغيرة (SLM) والعائلات والبنى
- **Module03:** استراتيجيات النشر المحلي والسحابي
- **Module04:** تحسين النماذج باستخدام أطر عمل متعددة (Llama.cpp، Microsoft Olive، OpenVINO، Qualcomm QNN، Apple MLX)
- **Module05:** عمليات SLMOps - التشغيل في بيئة الإنتاج
- **Module06:** وكلاء الذكاء الاصطناعي واستدعاء الدوال
- **Module07:** التنفيذات الخاصة بالمنصات
- **Module08:** مجموعة أدوات Foundry Local مع 10 نماذج شاملة

### التبعيات الخارجية
- [Microsoft Foundry Local](https://github.com/microsoft/Foundry-Local) - بيئة تشغيل نماذج ذكاء اصطناعي محلية بواجهة برمجة تطبيقات متوافقة مع OpenAI
  - [التوثيق](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
  - [حزمة Python SDK 2.5.0](https://github.com/microsoft/Foundry-Local/blob/releases/rel-2.5.0/sdk_v2/python/README.md)
  - [حزمة JavaScript SDK](https://github.com/microsoft/Foundry-Local/tree/main/sdk/javascript)
- [Llama.cpp](https://github.com/ggml-org/llama.cpp) - إطار عمل للتحسين
- [Microsoft Olive](https://microsoft.github.io/Olive/) - مجموعة أدوات لتحسين النماذج
- [OpenVINO](https://docs.openvino.ai/) - مجموعة أدوات التحسين من Intel

## ملاحظات خاصة بالمشروع

### تطبيقات النماذج في Module08

يتضمن المستودع 10 تطبيقات نموذجية شاملة:

1. **01-REST Chat Quickstart** - تكامل أساسي مع OpenAI SDK
2. **02-OpenAI SDK Integration** - ميزات متقدمة لحزمة SDK
3. **03-Model Discovery & Benchmarking** - أدوات مقارنة النماذج
4. **04-Chainlit RAG Application** - التوليد المعزز بالاسترجاع
5. **05-Multi-Agent Orchestration** - تنسيق أساسي للوكلاء
6. **06-Models-as-Tools Router** - توجيه ذكي للنماذج
7. **07-Direct API Client** - تكامل منخفض المستوى مع واجهة برمجة التطبيقات
8. **08-Windows 11 Chat App** - تطبيق سطح مكتب أصلي باستخدام Electron
9. **09-Advanced Multi-Agent System** - تنسيق معقد للوكلاء
10. **10-Foundry Tools Framework** - LangChain/التكامل مع Semantic Kernel

### تطبيقات نماذج ورشة العمل

تتضمن ورشة العمل 6 جلسات متدرجة مع تطبيقات عملية:

1. **الجلسة 01** - إعداد الدردشة الأولي مع تكامل Foundry Local
2. **الجلسة 02** - مسار RAG وتقييمه باستخدام RAGAS
3. **الجلسة 03** - قياس أداء النماذج مفتوحة المصدر
4. **الجلسة 04** - مقارنة النماذج واختيارها
5. **الجلسة 05** - أنظمة تنسيق الوكلاء المتعددين
6. **الجلسة 06** - توجيه النماذج وإدارة مسارات المعالجة

يوضح كل نموذج جوانب مختلفة من تطوير الذكاء الاصطناعي الطرفي باستخدام Foundry Local.

### اعتبارات الأداء

- تُحسَّن نماذج SLM للنشر على الأجهزة الطرفية (ذاكرة وصول عشوائي بسعة 2–16 غيغابايت)
- يوفر الاستدلال المحلي أوقات استجابة تتراوح بين 50 و500 مللي ثانية
- تُحقق تقنيات التكميم خفضًا في الحجم بنسبة 75% مع الاحتفاظ بنسبة 85% من الأداء
- إمكانات محادثة فورية باستخدام النماذج المحلية

### الأمان والخصوصية

- تتم جميع عمليات المعالجة محليًا - ولا تُرسل أي بيانات إلى السحابة
- مناسب للتطبيقات الحساسة للخصوصية (الرعاية الصحية، والتمويل)
- يلبي متطلبات سيادة البيانات
- يعمل Foundry Local بالكامل على الأجهزة المحلية

## الحصول على المساعدة

### التوثيق

- **ملف README الرئيسي**: [README.md](README.md) - نظرة عامة على المستودع ومسارات التعلم
- **دليل الدراسة**: [STUDY_GUIDE.md](STUDY_GUIDE.md) - موارد التعلم والجدول الزمني
- **الدعم**: [SUPPORT.md](SUPPORT.md) - كيفية الحصول على المساعدة
- **الأمان**: [SECURITY.md](SECURITY.md) - الإبلاغ عن مشكلات الأمان

### دعم المجتمع

- **مشكلات GitHub**: [الإبلاغ عن الأخطاء أو طلب ميزات](https://github.com/microsoft/edgeai-for-beginners/issues)
- **مناقشات GitHub**: [طرح الأسئلة ومشاركة الأفكار](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **مشكلات Foundry Local**: [المشكلات التقنية المتعلقة بـ Foundry Local](https://github.com/microsoft/Foundry-Local/issues)

### جهات الاتصال

- **المشرفون**: راجع [CODEOWNERS](https://github.com/microsoft/edgeai-for-beginners/blob/main/.github/CODEOWNERS)
- **مشكلات الأمان**: اتبع إجراءات الإفصاح المسؤول الواردة في [SECURITY.md](SECURITY.md)
- **دعم Microsoft**: للحصول على دعم المؤسسات، تواصل مع خدمة عملاء Microsoft

### موارد إضافية

- **Microsoft Learn**: [مسارات تعلم الذكاء الاصطناعي وتعلم الآلة](https://learn.microsoft.com/training/browse/?products=ai-services)
- **وثائق Foundry Local**: [الوثائق الرسمية](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
- **نماذج المجتمع**: راجع [مناقشات GitHub](https://github.com/microsoft/edgeai-for-beginners/discussions) للاطلاع على مساهمات المجتمع

---

**هذا مستودع تعليمي يركز على تدريس تطوير الذكاء الاصطناعي الطرفي. ويتمثل نمط المساهمة الأساسي في تحسين المحتوى التعليمي وإضافة/وتعزيز تطبيقات النماذج التي تعرض مفاهيم الذكاء الاصطناعي الطرفي.**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->