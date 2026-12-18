# الجلسة 1: البدء باستخدام Foundry Local

## ملخص

تعلّم كيفية تثبيت نماذج الذكاء الاصطناعي الأولى وتكوينها وتشغيلها باستخدام Microsoft Foundry Local. تقدم هذه الجلسة العملية مقدمة خطوة بخطوة للاستدلال المحلي، بدءًا من التثبيت ووصولًا إلى إنشاء أول تطبيق دردشة باستخدام نماذج مثل Phi-4 وQwen وDeepSeek.

**حالة الإصدار:** Foundry Local منتج متاح عمومًا (GA)، لكن حزمة Python SDK الحالية
مصنفة على أنها Alpha في PyPI، كما أن CLI في مرحلة Preview. تستخدم هذه الورشة
حزمة SDK الحالية في أمثلتها؛ لذا تحقق من [حالة الحزمة](https://pypi.org/project/foundry-local-sdk/)
و [دورة حياة CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
قبل استخدام هذه الواجهات في بيئة الإنتاج.

## أهداف التعلّم

بحلول نهاية هذه الجلسة، ستتمكن من:

- **التثبيت والتهيئة**: إعداد Foundry Local مع التحقق المناسب من التثبيت
- **إتقان عمليات CLI**: استخدام Foundry Local CLI لإدارة النماذج ونشرها
- **تشغيل نموذجك الأول**: نشر نموذج ذكاء اصطناعي محلي والتفاعل معه بنجاح
- **إنشاء تطبيق دردشة**: إنشاء تطبيق دردشة أساسي باستخدام Foundry Local Python SDK
- **فهم الذكاء الاصطناعي المحلي**: استيعاب أساسيات الاستدلال المحلي وإدارة النماذج

## المتطلبات الأساسية

### متطلبات النظام

- **Windows**: Windows 11 (الإصدار 22H2 أو أحدث) أو **macOS**: macOS 11+ (دعم محدود)
- **ذاكرة RAM**: 8GB كحد أدنى، ويوصى بـ 16GB أو أكثر
- **مساحة التخزين**: مساحة خالية لا تقل عن 10GB للنماذج
- **Python**: الإصدار 3.11 أو أحدث مثبت
- **صلاحيات المسؤول**: امتيازات المسؤول لإجراء التثبيت

### بيئة التطوير

- Visual Studio Code مع إضافة Python (موصى به)
- الوصول إلى سطر الأوامر (PowerShell على Windows، وTerminal على macOS)
- Git لاستنساخ المستودعات (اختياري)

## مسار الورشة (30 دقيقة)

### الخطوة 1: تثبيت Foundry Local (5 دقائق)

#### التثبيت على Windows

ثبّت Foundry Local باستخدام مدير الحزم في Windows:

```powershell
# Install via winget (recommended)
winget install Microsoft.FoundryLocal
```

بديل: نزّل مباشرةً من [Microsoft Learn](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)

#### التثبيت على macOS (دعم محدود)

> [!NOTE]
> دعم macOS حاليًا في مرحلة المعاينة. راجع الوثائق الرسمية للاطلاع على أحدث معلومات التوفر.

إذا كان متاحًا، فثبّته باستخدام Homebrew:

```bash
# If Homebrew formula is available
brew update
brew install foundry-local

# Or manual download (check official docs for latest)
curl -L -o foundry-local.tar.gz "https://download.microsoft.com/foundry-local/latest/macos/foundry-local.tar.gz"
tar -xzf foundry-local.tar.gz
sudo ./install.sh
```

**بديل لمستخدمي macOS:**
- استخدم جهازًا افتراضيًا يعمل بنظام Windows 11 (Parallels/UTM) واتبع خطوات Windows
- شغّله عبر حاوية إن كانت متاحة واضبط إعداداتها `FOUNDRY_LOCAL_ENDPOINT`

### الخطوة 2: التحقق من التثبيت (3 دقائق)

بعد التثبيت، أعد تشغيل الطرفية وتحقق من عمل Foundry Local:

```powershell
# Check if Foundry Local is installed correctly
foundry --version

# View available commands
foundry --help
```

من المفترض أن يعرض الناتج معلومات الإصدار والأوامر المتاحة.

### الخطوة 3: إعداد بيئة Python (5 دقائق)

أنشئ بيئة Python مخصصة لهذه الورشة:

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

### الخطوة 4: تشغيل نموذجك الأول (7 دقائق)

والآن، لنشغّل أول نموذج ذكاء اصطناعي محليًا!

#### ابدأ باستخدام Phi-4 Mini (النموذج الأول الموصى به)

```powershell
# Download and start qwen3-0.6b (small CPU model)
foundry run qwen3-0.6b

# Test the model with a simple prompt
foundry complete qwen3-0.6b "Hello, introduce yourself in one sentence"
```

> [!TIP]
> ينزّل هذا الأمر النموذج (في المرة الأولى) ويبدأ تشغيل خدمة Foundry Local تلقائيًا.

#### تحقق مما هو قيد التشغيل

```powershell
# List available models (shows downloaded models)
foundry model list

# Check service status
foundry server status

# See what models are cached locally
foundry cache list
```

#### جرّب نماذج مختلفة

بعد تشغيل phi-4-mini، جرّب نماذج أخرى:

```powershell
# Larger model with better capabilities
foundry complete gpt-oss-20b "Explain edge AI in simple terms"

# Fast, efficient model
foundry complete qwen2.5-0.5b "What are the benefits of local AI inference?"
```

### الخطوة 5: إنشاء أول تطبيق دردشة (10 دقائق)

والآن، لننشئ تطبيق Python يستخدم النماذج التي بدأنا تشغيلها للتو.

#### إنشاء نص الدردشة

أنشئ ملفًا جديدًا باسم `my_first_chat.py` (أو استخدم العينة المتوفرة):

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
> **أمثلة ذات صلة**: لمزيد من الاستخدامات المتقدمة، راجع:
>
> - **عينة Python**: `Workshop/samples/session01/chat_bootstrap.py` - تتضمن استجابات متدفقة ومعالجة للأخطاء
> - **دفتر Jupyter**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - إصدار تفاعلي مع شروحات مفصلة

#### اختبر تطبيق الدردشة

```powershell
# The SDK initializes Foundry Local and loads the catalog model.
# Just run your chat application
python my_first_chat.py
```

بديل: استخدم العينات المتوفرة مباشرةً

```powershell
# Try the complete sample with streaming support
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
```

أو استكشف دفتر الملاحظات التفاعلي
افتح دفتر الورشة/notebooks/session01_chat_bootstrap.ipynb في VS Code

جرّب هذه المحادثات النموذجية:

- «ما هو Microsoft Foundry Local؟»
- «اذكر 3 فوائد لتشغيل نماذج الذكاء الاصطناعي محليًا»
- «ساعدني على فهم الذكاء الاصطناعي الطرفي»

## ما الذي أنجزته

تهانينا! لقد أتممت بنجاح ما يلي:

1. ✅ **ثبّت Foundry Local** وتحققت من عمله
2. ✅ **بدأت تشغيل أول نموذج ذكاء اصطناعي** (qwen3-0.6b) محليًا
3. ✅ **اختبرت نماذج مختلفة** عبر سطر الأوامر
4. ✅ **أنشأت تطبيق دردشة** يتصل بذكائك الاصطناعي المحلي
5. ✅ **جرّبت الاستدلال المحلي للذكاء الاصطناعي** من دون الاعتماد على الخدمات السحابية

## فهم ما حدث

### الاستدلال المحلي للذكاء الاصطناعي

- تعمل نماذج الذكاء الاصطناعي بالكامل على حاسوبك
- لا تُرسل أي بيانات إلى السحابة
- تُنشأ الاستجابات محليًا باستخدام وحدة المعالجة المركزية/ووحدة معالجة الرسومات
- مع الحفاظ على الخصوصية والأمان

### إدارة النماذج

- `foundry run` ينزّل النماذج ويبدأ تشغيلها
- **Foundry Local SDK 2.5.0** يهيّئ المدير وخدمة الويب الاختيارية ونموذج الفهرس
- تُخزّن النماذج مؤقتًا محليًا لاستخدامها مستقبلًا
- يمكن تنزيل عدة نماذج، لكن عادةً ما يعمل نموذج واحد في كل مرة
- تدير الخدمة دورة حياة النموذج تلقائيًا

### نهجا SDK وCLI

- **نهج CLI**: إدارة يدوية للنماذج باستخدام `foundry run <model>`
- **نهج SDK**: تهيئة `FoundryLocalManager` باستخدام `Configuration`ثم التنزيل/وتحميل نموذج من الفهرس
- **توصية**: استخدم SDK للتطبيقات، وCLI للاختبار والاستكشاف

## مرجع الأوامر الشائعة

### أوامر CLI الأساسية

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

### توصيات النماذج

- **qwen3-0.6b**: نموذج بداية صغير يدعم وحدة المعالجة المركزية
- **phi-4-mini**: نموذج أكبر للأغراض العامة
- **qwen2.5-0.5b**: أسرع استدلال مع استهلاك منخفض للذاكرة
- **gpt-oss-20b**: استجابات بجودة أعلى، ويتطلب موارد أكثر
- **qwen2.5-coder-0.5b**: محسّن للبرمجة ومهام كتابة التعليمات البرمجية

## استكشاف الأخطاء وإصلاحها

### «لم يتم العثور على أمر Foundry»

**الحل:**

```powershell
# Restart your terminal after installation
# Or manually add to PATH (Windows)
$env:PATH += ";C:\Program Files\Microsoft\FoundryLocal"
```

### «تعذّر تحميل النموذج»

**الحل:**

```powershell
# Check available system memory
foundry server status

# Try a smaller model first
foundry run qwen3-0.6b

# Check disk space for model downloads
# Models are stored in: %USERPROFILE%\.foundry\models (Windows)
```

### «تم رفض الاتصال على localhost»

**الحل:**

```powershell
# Check if service is running
foundry server status

# Start service if needed
foundry server start

# Use the URL and port shown by `foundry server status`.
```

## الخطوات التالية

### الإجراءات التالية مباشرةً

1. **جرّب** نماذج ومطالبات مختلفة
2. **عدّل** تطبيق الدردشة لتجربة نماذج مختلفة
3. **أنشئ** مطالباتك الخاصة واختبر الاستجابات
4. **استكشف** الجلسة 2: إنشاء تطبيقات RAG

### مسار التعلّم المتقدم

1. **الجلسة 2**: إنشاء حلول ذكاء اصطناعي باستخدام RAG (التوليد المعزّز بالاسترجاع)
2. **الجلسة 3**: مقارنة نماذج مختلفة مفتوحة المصدر
3. **الجلسة 4**: العمل مع أحدث النماذج
4. **الجلسة 5**: إنشاء أنظمة ذكاء اصطناعي متعددة الوكلاء

## متغيرات البيئة (اختياري)

للاستخدامات الأكثر تقدمًا، يمكنك تعيين متغيرات البيئة التالية:

| المتغير | الغرض | مثال |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | النموذج الافتراضي المراد استخدامه | `qwen3-0.6b` |
| `FOUNDRY_LOCAL_ENDPOINT` | تجاوز عنوان URL لنقطة النهاية | `http://localhost:<port>/v1` |

أنشئ ملف `.env` في دليل مشروعك:
```
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
```

استبدل `<port>` بالمنفذ الذي يعرضه `foundry server status`.

## مصادر إضافية

### الوثائق

- [مرجع Foundry Local Python SDK](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/reference/reference-sdk?pivots=programming-language-python)
- [دليل تثبيت Foundry Local](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)
- [فهرس النماذج](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/models)

### التعليمات البرمجية النموذجية

- **عينة Python للجلسة 01**: `Workshop/samples/session01/chat_bootstrap.py` - تطبيق دردشة متكامل مع استجابات متدفقة
- **دفتر الجلسة 01**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - درس تفاعلي
- [العينة 01 من الوحدة 08](../Module08/samples/01/README.md) - البدء السريع بدردشة REST
- [العينة 02 من الوحدة 08](../Module08/samples/02/README.md) - تكامل OpenAI SDK
- [العينة 03 من الوحدة 08](../Module08/samples/03/README.md) - اكتشاف النماذج وقياس الأداء

### المجتمع

- [مناقشات Foundry Local على GitHub](https://github.com/microsoft/Foundry-Local/discussions)
- [مجتمع Azure AI](https://techcommunity.microsoft.com/category/artificialintelligence)

---

**مدة الجلسة**: 30 دقيقة من التطبيق العملي + 15 دقيقة للأسئلة والأجوبة
**مستوى الصعوبة**: مبتدئ
**المتطلبات الأساسية**: Windows 11/macOS 11+، وPython 3.11+، وصلاحيات المسؤول

## سيناريو مثال الورشة

### سياق واقعي

**السيناريو**: يحتاج فريق تقنية المعلومات في مؤسسة إلى تقييم الاستدلال بالذكاء الاصطناعي على الجهاز لمعالجة ملاحظات الموظفين الحساسة دون إرسال البيانات إلى خدمات خارجية.

**هدفك**: أثبت أن نماذج الذكاء الاصطناعي المحلية قادرة على تقديم استجابات عالية الجودة بزمن استجابة أقل من ثانية، مع الحفاظ على خصوصية البيانات بالكامل.

### المطالبات التجريبية

استخدم هذه المطالبات للتحقق من إعدادك:

```json
[
    "List two benefits of local inference.",
    "Summarize why keeping data on device improves privacy.",
    "Give one trade-off when choosing a small model over a large model."
]
```

### معايير النجاح

- ✅ الحصول على استجابات لكل المطالبات في أقل من ثانيتين
- ✅ عدم مغادرة أي بيانات لجهازك المحلي
- ✅ أن تكون الاستجابات ملائمة ومفيدة
- ✅ أن يعمل تطبيق الدردشة بسلاسة

يضمن هذا التحقق أن إعداد Foundry Local لديك جاهز للورش المتقدمة في الجلسات 2 إلى 6.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->