# الوحدة 08: تطبيق عملي على Microsoft Foundry Local - مجموعة أدوات المطورين الكاملة

## نظرة عامة

[Microsoft Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) يمثل الجيل التالي من تطوير الذكاء الاصطناعي الطرفي، إذ يزوّد المطورين بأدوات قوية لإنشاء تطبيقات الذكاء الاصطناعي ونشرها وتوسيع نطاقها محليًا، مع الحفاظ على تكامل سلس مع Azure AI Foundry. تغطي هذه الوحدة Foundry Local تغطية شاملة، بدءًا من التثبيت ووصولًا إلى تطوير الوكلاء المتقدم.

**التقنيات الرئيسية:**
- واجهة سطر الأوامر ومجموعة تطوير البرامج لـ Microsoft Foundry Local
- التكامل مع Azure AI Foundry
- استدلال النماذج على الجهاز
- التخزين المؤقت للنماذج المحلية وتحسينها
- بنى قائمة على الوكلاء

## أهداف التعلّم

بعد إكمال هذه الوحدة، ستتمكن من:

- **إتقان Foundry Local**: تثبيته وتكوينه وتحسينه لتطوير Windows 11
- **نشر نماذج متنوعة**: تشغيل نماذج phi وqwen وdeepseek وGPT محليًا باستخدام أوامر CLI
- **إنشاء حلول إنتاجية**: إنشاء تطبيقات ذكاء اصطناعي باستخدام هندسة المطالبات المتقدمة وتكامل البيانات
- **الاستفادة من منظومة المصدر المفتوح**: دمج نماذج Hugging Face ومساهمات المجتمع
- **تطوير وكلاء الذكاء الاصطناعي**: إنشاء وكلاء أذكياء بإمكانات التأصيل والتنسيق
- **تطبيق الأنماط المؤسسية**: إنشاء حلول ذكاء اصطناعي معيارية وقابلة للتوسع للنشر في بيئات الإنتاج

## هيكل الجلسات

### [1: البدء باستخدام Foundry Local](./01.FoundryLocalSetup.md)
**التركيز**: التثبيت، وإعداد CLI، ونشر النماذج، وتحسين الأجهزة

**الموضوعات الرئيسية**: التثبيت الكامل • أوامر CLI • التخزين المؤقت للنماذج • تسريع الأجهزة • نشر نماذج متعددة

**العينة**: [البدء السريع لـ REST Chat](./samples/01/README.md) • [تكامل OpenAI SDK](./samples/02/README.md) • [استكشاف النماذج وقياس الأداء](./samples/03/README.md)

**المدة**: ساعتان إلى 3 ساعات | **المستوى**: مبتدئ

---

### [2: إنشاء حلول الذكاء الاصطناعي باستخدام Azure AI Foundry](./02.AzureAIFoundryIntegration.md)
**التركيز**: هندسة المطالبات المتقدمة، وتكامل البيانات، والاتصال بالسحابة

**الموضوعات الرئيسية**: هندسة المطالبات • تكامل البيانات • سير عمل Azure • تحسين الأداء • المراقبة

**العينة**: [تطبيق RAG باستخدام Chainlit](./samples/04/README.md)

**المدة**: ساعتان إلى 3 ساعات | **المستوى**: متوسط

---

### [3: نماذج المصدر المفتوح في Foundry Local](./03.OpenSourceModels.md)
**التركيز**: تكامل Hugging Face، واستراتيجيات BYOM، ونماذج المجتمع

**الموضوعات الرئيسية**: تكامل Hugging Face • إحضار نموذجك الخاص • رؤى Model Mondays • مساهمات المجتمع • اختيار النماذج

**العينة**: [تنسيق متعدد الوكلاء](./samples/05/README.md)

**المدة**: ساعتان إلى 3 ساعات | **المستوى**: متوسط

---

### [4: استكشاف أحدث النماذج](./04.CuttingEdgeModels.md)
**التركيز**: نماذج LLM مقابل SLM، وتنفيذ EdgeAI، وعروض توضيحية متقدمة

**الموضوعات الرئيسية**: مقارنة النماذج • الاستدلال على الحافة مقابل السحابة • Phi + ONNX Runtime • تطبيق RAG باستخدام Chainlit • تحسين WebGPU

**العينة**: [موجّه النماذج كأدوات](./samples/06/README.md)

**المدة**: 3 إلى 4 ساعات | **المستوى**: متقدم

---

### [5: إنشاء وكلاء مدعومين بالذكاء الاصطناعي بسرعة](./05.AIPoweredAgents.md)
**التركيز**: بنى الوكلاء، ومطالبات النظام، والتأصيل، والتنسيق

**الموضوعات الرئيسية**: أنماط تصميم الوكلاء • هندسة مطالبات النظام • تقنيات التأصيل • أنظمة متعددة الوكلاء • النشر في بيئات الإنتاج

**العينة**: [تنسيق متعدد الوكلاء](./samples/05/README.md) • [نظام متقدم متعدد الوكلاء](./samples/09/README.md)

**المدة**: 3 إلى 4 ساعات | **المستوى**: متقدم

---

### [6: Foundry Local - النماذج كأدوات](./06.ModelsAsTools.md)
**التركيز**: حلول ذكاء اصطناعي معيارية، وتوسّع مؤسسي، وأنماط الإنتاج

**الموضوعات الرئيسية**: النماذج كأدوات • النشر على الجهاز • SDK/تكامل API • البنى المؤسسية • استراتيجيات التوسع

**العينة**: [موجّه النماذج كأدوات](./samples/06/README.md) • [إطار عمل Foundry Tools](./samples/10/README.md)

**المدة**: 3 إلى 4 ساعات | **المستوى**: خبير

---

### [7: أنماط التكامل المباشر مع API](./samples/07/README.md)
**التركيز**: تكامل خالص مع REST API دون الاعتماد على SDK للتحكم الكامل

**الموضوعات الرئيسية**: تنفيذ عميل HTTP • مصادقة مخصصة • مراقبة صحة النموذج • استجابات متدفقة • معالجة أخطاء الإنتاج

**العينة**: [عميل API مباشر](./samples/07/README.md)

**المدة**: ساعتان إلى 3 ساعات | **المستوى**: متوسط

---

### [8: تطبيق دردشة أصلي لـ Windows 11](./samples/08/README.md)
**التركيز**: إنشاء تطبيقات دردشة أصلية حديثة مع تكامل Foundry Local

**الموضوعات الرئيسية**: تطوير Electron • Fluent Design System • تكامل Windows الأصلي • تدفق في الوقت الفعلي • تصميم واجهة الدردشة

**العينة**: [تطبيق دردشة Windows 11](./samples/08/README.md)

**المدة**: 3 إلى 4 ساعات | **المستوى**: متقدم

---

### [9: تنسيق متقدم متعدد الوكلاء](./samples/09/README.md)
**التركيز**: تنسيق متطور للوكلاء، وتفويض المهام المتخصصة، وسير عمل تعاوني للذكاء الاصطناعي

**الموضوعات الرئيسية**: التنسيق الذكي للوكلاء • أنماط استدعاء الدوال • التواصل بين الوكلاء • تنسيق سير العمل • آليات ضمان الجودة

**العينة**: [نظام متقدم متعدد الوكلاء](./samples/09/README.md)

**المدة**: 4 إلى 5 ساعات | **المستوى**: خبير

---

### [10: Foundry Local كإطار عمل للأدوات](./samples/10/README.md)
**التركيز**: بنية تركز على الأدوات لدمج Foundry Local في التطبيقات والأطر الموجودة

**الموضوعات الرئيسية**: تكامل LangChain • دوال Semantic Kernel • أطر عمل REST API • أدوات CLI • تكامل Jupyter • أنماط النشر الإنتاجي

**العينة**: [إطار عمل Foundry Tools](./samples/10/README.md)

**المدة**: 4 إلى 5 ساعات | **المستوى**: خبير

## المتطلبات الأساسية

يعيّن Foundry Local منفذًا ديناميكيًا افتراضيًا. تبدأ عينات Python التي تستخدم v2
SDK خدمة HTTP الاختيارية وتقرأ عنوان URL الخاص بها من `manager.urls`؛ وقد يحتاج العملاء الخارجيون
إلى المنفذ الظاهر في `foundry server status`.

### متطلبات النظام
- **نظام التشغيل**: Windows 11 (الإصدار 22H2 أو أحدث)
- **الذاكرة**: ذاكرة RAM سعة 16GB (يوصى بسعة 32GB للنماذج الأكبر)
- **مساحة التخزين**: مساحة فارغة قدرها 50GB لتخزين النماذج مؤقتًا
- **الأجهزة**: يوصى بجهاز مزود بوحدة NPU (كمبيوتر Copilot+)، ووحدة GPU اختيارية
- **الشبكة**: اتصال إنترنت عالي السرعة لتنزيل النماذج لأول مرة

### بيئة التطوير
- Visual Studio Code مع ملحق AI Toolkit
- Python 3.11–3.13 وpip (متوافق مع ملف المتطلبات المشترك Module08)
- Git للتحكم في الإصدارات
- PowerShell أو موجه الأوامر
- Azure CLI (اختياري للتكامل السحابي)

### المتطلبات المعرفية
- فهم أساسي للذكاء الاصطناعي/ومفاهيم تعلم الآلة
- الإلمام بسطر الأوامر
- أساسيات برمجة Python
- مفاهيم REST API
- معرفة أساسية بالمطالبات واستدلال النماذج

## الجدول الزمني للوحدة

**إجمالي التقدير للأقسام**: من 28 إلى 38 ساعة عند جمع تقديرات الأقسام العشرة كلها. تعيد عدة أقسام استخدام العينات نفسها، لذا لا تمثل هذه الحصيلة الوقت اللازم لإكمال كل عينة فريدة مرة واحدة.

| الجلسة | مجال التركيز | العينات | الوقت | التعقيد |
|---------|------------|---------|------|------------|
|  1 | الإعداد والأساسيات | 01, 02, 03 | ساعتان إلى 3 ساعات | مبتدئ |
|  2 | حلول الذكاء الاصطناعي | 04 | ساعتان إلى 3 ساعات | متوسط |
|  3 | المصدر المفتوح | 05 | ساعتان إلى 3 ساعات | متوسط |
|  4 | النماذج المتقدمة | 06 | 3 إلى 4 ساعات | متقدم |
|  5 | وكلاء الذكاء الاصطناعي | 05, 09 | 3 إلى 4 ساعات | متقدم |
|  6 | أدوات المؤسسات | 06, 10 | 3 إلى 4 ساعات | خبير |
|  7 | التكامل المباشر مع API | 07 | ساعتان إلى 3 ساعات | متوسط |
|  8 | تطبيق دردشة Windows 11 | 08 | 3 إلى 4 ساعات | متقدم |
|  9 | متعدد الوكلاء المتقدم | 09 | 4 إلى 5 ساعات | خبير |
| 10 | إطار عمل الأدوات | 10 | 4 إلى 5 ساعات | خبير |

## الموارد الرئيسية

**الوثائق الرسمية:**
- [مستودع GitHub الخاص بـ Microsoft Foundry Local](https://github.com/microsoft/Foundry-Local) - التعليمات البرمجية المصدرية والعينات الرسمية
- [وثائق Azure AI Foundry](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/) - دليل الإعداد والاستخدام الكامل
- [سلسلة Model Mondays](https://aka.ms/model-mondays) - أبرز النماذج والدروس التعليمية الأسبوعية

**المجتمع والدعم:**
- [نقاشات Foundry Local](https://github.com/microsoft/Foundry-Local/discussions) - أسئلة المجتمع وطلبات الميزات
- [مجتمع مطوري الذكاء الاصطناعي من Microsoft](https://techcommunity.microsoft.com/category/artificialintelligence) - أحدث الأخبار وأفضل الممارسات

## نواتج التعلّم

بعد إكمال هذه الوحدة، ستتمكن من:

### الإتقان التقني
- **النشر والإدارة**: لتثبيتات Foundry Local في بيئات التطوير والإنتاج
- **دمج النماذج**: العمل بسلاسة مع عائلات متنوعة من النماذج من Microsoft وHugging Face ومصادر المجتمع
- **إنشاء التطبيقات**: إنشاء تطبيقات ذكاء اصطناعي جاهزة للإنتاج بميزات وتحسينات متقدمة
- **تطوير الوكلاء**: تنفيذ وكلاء ذكاء اصطناعي متطورين مزودين بالتأصيل والاستدلال وتكامل الأدوات

### الفهم الاستراتيجي
- **قرارات البنية**: اتخاذ قرارات مدروسة بين النشر المحلي والنشر السحابي
- **تحسين الأداء**: تحسين أداء الاستدلال عبر تكوينات مختلفة للأجهزة
- **التوسع المؤسسي**: تصميم تطبيقات تتوسع من نماذج أولية محلية إلى عمليات نشر مؤسسية
- **الخصوصية والأمان**: تنفيذ حلول ذكاء اصطناعي تحافظ على الخصوصية باستخدام الاستدلال المحلي

### قدرات الابتكار
- **إنشاء النماذج الأولية بسرعة**: إنشاء مفاهيم تطبيقات الذكاء الاصطناعي واختبارها بسرعة عبر أنماط العينات العشرة
- **التكامل مع المجتمع**: الاستفادة من نماذج المصدر المفتوح والمساهمة في المنظومة
- **الأنماط المتقدمة**: تنفيذ أنماط ذكاء اصطناعي متطورة تشمل RAG والوكلاء وتكامل الأدوات
- **إتقان الأطر**: تكامل بمستوى الخبراء مع LangChain وSemantic Kernel وChainlit وElectron
- **النشر في بيئات الإنتاج**: نشر حلول ذكاء اصطناعي قابلة للتوسع، من النماذج الأولية المحلية إلى الأنظمة المؤسسية
- **تطوير جاهز للمستقبل**: إنشاء تطبيقات جاهزة لتقنيات الذكاء الاصطناعي وأنماطه الناشئة

## البدء

1. **إعداد البيئة**: تأكد من توفر Windows 11 والأجهزة الموصى بها (راجع المتطلبات الأساسية)
2. **تثبيت Foundry Local**: اتبع الجلسة 1 لإكمال التثبيت والتهيئة
3. **تشغيل العينة 01**: ابدأ بتكامل REST API أساسي للتحقق من الإعداد
4. **التدرج عبر العينات**: أكمل العينات من 01 إلى 10 لإتقان شامل

## مقاييس النجاح

تابع تقدمك عبر العينات العشر الشاملة:

### المستوى التأسيسي (العينات 01-03)
- [ ] تثبيت Foundry Local وتهيئته بنجاح
- [ ] إكمال تكامل REST API (العينة 01)
- [ ] تنفيذ التوافق مع OpenAI SDK (العينة 02)
- [ ] استكشاف النماذج وقياس أدائها (العينة 03)

### مستوى التطبيقات (العينات 04-06)
- [ ] نشر وتشغيل 4 عائلات مختلفة من النماذج على الأقل
- [ ] إنشاء تطبيق دردشة RAG عملي (العينة 04)
- [ ] إنشاء نظام لتنسيق عدة وكلاء (العينة 05)
- [ ] تنفيذ توجيه ذكي للنماذج (العينة 06)

### مستوى التكامل المتقدم (العينات 07-10)
- [ ] إنشاء عميل API جاهز للإنتاج (العينة 07)
- [ ] تطوير تطبيق دردشة أصلي لـ Windows 11 (العينة 08)
- [ ] تنفيذ نظام متقدم متعدد الوكلاء (العينة 09)
- [ ] إنشاء إطار عمل شامل للأدوات (العينة 10)

### مؤشرات الإتقان
- [ ] تشغيل العينات العشر كلها بنجاح دون أخطاء
- [ ] تخصيص 3 عينات على الأقل لحالات استخدام محددة
- [ ] نشر عينتين أو أكثر في بيئات تحاكي الإنتاج
- [ ] المساهمة بتحسينات أو إضافات إلى التعليمات البرمجية للعينات
- [ ] دمج أنماط Foundry Local في مشاريعك الشخصية/والمهنية

## دليل البدء السريع - العينات العشر كلها

### إعداد البيئة (مطلوب لجميع العينات)

```powershell
# 1. Clone and navigate to Module08
cd Module08

# 2. Create Python virtual environment
py -m venv .venv
.\.venv\Scripts\activate

# 3. Install base dependencies
pip install -r requirements.txt

# 4. Install Foundry Local (if not already installed)
winget install Microsoft.FoundryLocal

# 5. Verify Foundry Local and its catalog
foundry --version
foundry model ls
```

### عينات الأساسيات (01-06)

**العينة 01: البدء السريع لـ REST Chat**
```powershell
# The SDK downloads/loads its catalog model and starts the optional HTTP service.
python samples/01/chat_quickstart.py
```

**العينة 02: تكامل OpenAI SDK**
```powershell
# Run SDK demo
python samples/02/sdk_quickstart.py
```

**العينة 03: استكشاف النماذج وقياس الأداء**
```powershell
# Run comprehensive model testing
samples/03/list_and_bench.cmd

# Or run individual components
foundry model ls
foundry run qwen2.5-0.5b
python Workshop/samples/session03/benchmark_oss_models.py
```

**العينة 04: تطبيق RAG باستخدام Chainlit**
```powershell
# Start RAG chat application
chainlit run samples/04/app.py -w
# Opens browser at http://localhost:<port>
```

**العينة 05: تنسيق متعدد الوكلاء**
```powershell
# Run agent coordinator demo
python -m samples.05.agents.coordinator

# Run specific agent examples
python samples/05/examples/specialists_demo.py
```

**العينة 06: موجّه النماذج كأدوات**
```powershell
# Optional catalog alias overrides
set GENERAL_MODEL=qwen3-0.6b
set CODE_MODEL=qwen2.5-0.5b

# Run intelligent router
python samples/06/router.py "Analyze this Python code for performance issues"
```

### عينات التكامل المتقدم (07-10)

**العينة 07: عميل API مباشر**
```powershell
# Navigate to sample directory
cd samples/07

# Install additional dependencies
pip install -r requirements.txt

# Run basic API examples
python examples/basic_usage.py

# Try streaming responses
python examples/streaming.py

# Test production patterns
python examples/production.py
```

**العينة 08: تطبيق دردشة Windows 11**
```powershell
# Navigate to sample directory
cd samples/08

# Install Node.js dependencies
npm install

# Start Electron application
npm start

# Or build for production
npm run build
```

**العينة 09: نظام متقدم متعدد الوكلاء**
```powershell
# Navigate to sample directory
cd samples/09

# Install agent system dependencies
pip install -r requirements.txt

# Run basic coordination example
python examples/basic_coordination.py

# Try complex workflow
python examples/complex_workflow.py

# Interactive agent demo
python examples/interactive_demo.py
```

**العينة 10: إطار عمل Foundry Tools**
```powershell
# Navigate to sample directory
cd samples/10

# Install framework dependencies
pip install -r requirements.txt

# Run basic tools demo
python examples/basic_tools.py

# Start REST API server
python examples/rest_api_server.py
# API available at http://localhost:8080

# Try CLI application
python examples/cli_application.py --help

# Launch Jupyter notebook
jupyter notebook examples/jupyter_notebook.ipynb

# Test LangChain integration
python examples/langchain_demo.py
```

### استكشاف المشكلات الشائعة وإصلاحها

**أخطاء الاتصال بـ Foundry Local**
```powershell
# Check service status
foundry model ls

# Restart if needed
foundry restart

# Verify endpoint accessibility
curl http://localhost:<port>/v1/models
```

**مشكلات تحميل النماذج**
```powershell
# Inspect catalog aliases with `foundry model ls`; Python SDK samples download
# and load their selected models through their catalog model handles.
```

**مشكلات التبعيات**
```powershell
# Upgrade pip and reinstall
python -m pip install --upgrade pip
pip install -r requirements.txt --force-reinstall

# For Node.js samples
npm cache clean --force
npm install
```

## ملخص

يمثل هذا النموذج أحدث ما توصل إليه تطوير الذكاء الاصطناعي الطرفي، إذ يجمع بين أدوات Microsoft بمستوى المؤسسات ومرونة منظومة المصادر المفتوحة وابتكارها. ومن خلال إتقان Foundry Local عبر العينات العشر الشاملة، ستكون في طليعة تطوير تطبيقات الذكاء الاصطناعي.

**مسار تعلّم متكامل:**
- **الأساسيات** (العينات 01-03): تكامل واجهات API وإدارة النماذج
- **التطبيقات** (العينات 04-06): RAG والوكلاء والتوجيه الذكي 
- **متقدم** (العينات 07-10): أُطر عمل الإنتاج والتكامل المؤسسي

للتكامل مع Azure OpenAI (الجلسة 2)، راجع ملفات README الخاصة بالعينات لمعرفة متغيرات البيئة المطلوبة وإعدادات إصدار API.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->