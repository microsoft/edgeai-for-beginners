# ماڈیول 08: Microsoft Foundry Local کے ساتھ عملی کام — ڈویلپرز کے لیے مکمل ٹول کٹ

## جائزہ

[Microsoft Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) ایج AI ڈیولپمنٹ کی اگلی نسل کی نمائندگی کرتا ہے، جو ڈویلپرز کو طاقتور ٹولز فراہم کرتا ہے تاکہ وہ Azure AI Foundry کے ساتھ ہموار انضمام برقرار رکھتے ہوئے مقامی طور پر AI ایپلی کیشنز بنا، تعینات اور وسیع کر سکیں۔ یہ ماڈیول Foundry Local کی جامع معلومات فراہم کرتا ہے، تنصیب سے لے کر جدید ایجنٹ ڈیولپمنٹ تک۔

**اہم ٹیکنالوجیز:**
- Microsoft Foundry Local CLI اور SDK
- Azure AI Foundry انضمام
- آلہ پر ماڈل اِنفرنس
- مقامی ماڈل کیشنگ اور آپٹیمائزیشن
- ایجنٹ پر مبنی آرکیٹیکچرز

## سیکھنے کے مقاصد

اس ماڈیول کو مکمل کرنے کے بعد، آپ یہ کر سکیں گے:

- **Foundry Local پر عبور حاصل کریں**: Windows 11 ڈیولپمنٹ کے لیے تنصیب، ترتیب اور آپٹیمائزیشن کریں
- **متنوع ماڈلز تعینات کریں**: CLI کمانڈز کے ذریعے phi، qwen، deepseek اور GPT ماڈلز مقامی طور پر چلائیں
- **پروڈکشن حل بنائیں**: جدید پرامپٹ انجینئرنگ اور ڈیٹا انضمام کے ساتھ AI ایپلی کیشنز بنائیں
- **اوپن سورس ایکو سسٹم سے فائدہ اٹھائیں**: Hugging Face ماڈلز اور کمیونٹی کی شراکتیں مربوط کریں
- **AI ایجنٹس تیار کریں**: گراؤنڈنگ اور آرکیسٹریشن کی صلاحیتوں کے ساتھ ذہین ایجنٹس بنائیں
- **انٹرپرائز پیٹرنز نافذ کریں**: پروڈکشن میں تعیناتی کے لیے ماڈیولر اور قابلِ توسیع AI حل بنائیں

## سیشن کی ساخت

### [1: Foundry Local کے ساتھ آغاز](./01.FoundryLocalSetup.md)
**توجہ کا مرکز**: تنصیب، CLI کی ترتیب، ماڈل کی تعیناتی اور ہارڈویئر کی آپٹیمائزیشن

**اہم موضوعات**: مکمل تنصیب • CLI کمانڈز • ماڈل کیشنگ • ہارڈویئر ایکسلریشن • متعدد ماڈلز کی تعیناتی

**نمونہ**: [REST Chat Quickstart](./samples/01/README.md) • [OpenAI SDK انضمام](./samples/02/README.md) • [ماڈل کی دریافت اور بینچ مارکنگ](./samples/03/README.md)

**دورانیہ**: 2-3 گھنٹے | **سطح**: ابتدائی

---

### [2: Azure AI Foundry کے ساتھ AI حل بنائیں](./02.AzureAIFoundryIntegration.md)
**توجہ کا مرکز**: جدید پرامپٹ انجینئرنگ، ڈیٹا انضمام اور کلاؤڈ کنیکٹیویٹی

**اہم موضوعات**: پرامپٹ انجینئرنگ • ڈیٹا انضمام • Azure ورک فلو • کارکردگی کی آپٹیمائزیشن • نگرانی

**نمونہ**: [Chainlit RAG ایپلی کیشن](./samples/04/README.md)

**دورانیہ**: 2-3 گھنٹے | **سطح**: درمیانی

---

### [3: اوپن سورس ماڈلز اور Foundry Local](./03.OpenSourceModels.md)
**توجہ کا مرکز**: Hugging Face انضمام، BYOM حکمتِ عملیاں اور کمیونٹی ماڈلز

**اہم موضوعات**: HuggingFace انضمام • اپنا ماڈل لائیں • Model Mondays سے حاصل کردہ بصیرتیں • کمیونٹی کی شراکتیں • ماڈل کا انتخاب

**نمونہ**: [ملٹی ایجنٹ آرکیسٹریشن](./samples/05/README.md)

**دورانیہ**: 2-3 گھنٹے | **سطح**: درمیانی

---

### [4: جدید ترین ماڈلز دریافت کریں](./04.CuttingEdgeModels.md)
**توجہ کا مرکز**: LLMs بمقابلہ SLMs، EdgeAI کا نفاذ اور جدید ڈیموز

**اہم موضوعات**: ماڈلز کا موازنہ • ایج بمقابلہ کلاؤڈ اِنفرنس • Phi + ONNX Runtime • Chainlit RAG ایپ • WebGPU آپٹیمائزیشن

**نمونہ**: [Models-as-Tools روٹر](./samples/06/README.md)

**دورانیہ**: 3-4 گھنٹے | **سطح**: اعلیٰ

---

### [5: AI سے تقویت یافتہ ایجنٹس تیزی سے بنائیں](./05.AIPoweredAgents.md)
**توجہ کا مرکز**: ایجنٹ آرکیٹیکچرز، سسٹم پرامپٹس، گراؤنڈنگ اور آرکیسٹریشن

**اہم موضوعات**: ایجنٹ ڈیزائن پیٹرنز • سسٹم پرامپٹ انجینئرنگ • گراؤنڈنگ کی تکنیکیں • ملٹی ایجنٹ سسٹمز • پروڈکشن میں تعیناتی

**نمونہ**: [ملٹی ایجنٹ آرکیسٹریشن](./samples/05/README.md) • [جدید ملٹی ایجنٹ سسٹم](./samples/09/README.md)

**دورانیہ**: 3-4 گھنٹے | **سطح**: اعلیٰ

---

### [6: Foundry Local — ماڈلز بطور ٹولز](./06.ModelsAsTools.md)
**توجہ کا مرکز**: ماڈیولر AI حل، انٹرپرائز سطح پر توسیع اور پروڈکشن پیٹرنز

**اہم موضوعات**: ماڈلز بطور ٹولز • آلہ پر تعیناتی • SDK/API انضمام • انٹرپرائز آرکیٹیکچرز • توسیع کی حکمتِ عملیاں

**نمونہ**: [Models-as-Tools روٹر](./samples/06/README.md) • [Foundry Tools Framework](./samples/10/README.md)

**دورانیہ**: 3-4 گھنٹے | **سطح**: ماہر

---

### [7: براہِ راست API انضمام کے پیٹرنز](./samples/07/README.md)
**توجہ کا مرکز**: زیادہ سے زیادہ اختیار کے لیے SDK انحصار کے بغیر خالص REST API انضمام

**اہم موضوعات**: HTTP کلائنٹ کا نفاذ • حسبِ ضرورت تصدیق • ماڈل کی صحت کی نگرانی • اسٹریم ہونے والے جوابات • پروڈکشن میں خرابیوں سے نمٹنا

**نمونہ**: [براہِ راست API کلائنٹ](./samples/07/README.md)

**دورانیہ**: 2-3 گھنٹے | **سطح**: درمیانی

---

### [8: Windows 11 کی مقامی چیٹ ایپلی کیشن](./samples/08/README.md)
**توجہ کا مرکز**: Foundry Local انضمام کے ساتھ جدید مقامی چیٹ ایپلی کیشنز بنانا

**اہم موضوعات**: Electron ڈیولپمنٹ • Fluent Design System • مقامی Windows انضمام • حقیقی وقت میں اسٹریم کرنا • چیٹ انٹرفیس ڈیزائن

**نمونہ**: [Windows 11 چیٹ ایپلی کیشن](./samples/08/README.md)

**دورانیہ**: 3-4 گھنٹے | **سطح**: اعلیٰ

---

### [9: جدید ملٹی ایجنٹ آرکیسٹریشن](./samples/09/README.md)
**توجہ کا مرکز**: نفیس ایجنٹ کوآرڈینیشن، مخصوص کاموں کی تفویض اور باہمی تعاون پر مبنی AI ورک فلو

**اہم موضوعات**: ذہین ایجنٹ کوآرڈینیشن • فنکشن کالنگ پیٹرنز • ایجنٹس کے مابین رابطہ • ورک فلو آرکیسٹریشن • کوالٹی اشورنس کے طریقۂ کار

**نمونہ**: [جدید ملٹی ایجنٹ سسٹم](./samples/09/README.md)

**دورانیہ**: 4-5 گھنٹے | **سطح**: ماہر

---

### [10: Foundry Local بطور Tools Framework](./samples/10/README.md)
**توجہ کا مرکز**: موجودہ ایپلی کیشنز اور فریم ورکس میں Foundry Local کو مربوط کرنے کے لیے ٹول پر مبنی آرکیٹیکچر

**اہم موضوعات**: LangChain انضمام • Semantic Kernel فنکشنز • REST API فریم ورکس • CLI ٹولز • Jupyter انضمام • پروڈکشن تعیناتی کے پیٹرنز

**نمونہ**: [Foundry Tools Framework](./samples/10/README.md)

**دورانیہ**: 4-5 گھنٹے | **سطح**: ماہر

## پیشگی تقاضے

Foundry Local بطورِ طے شدہ ایک متحرک پورٹ مختص کرتا ہے۔ v2
استعمال کرنے والے Python نمونے اختیاری HTTP سروس شروع کرتے ہیں اور اس کا URL یہاں سے پڑھتے ہیں `manager.urls`؛ بیرونی
کلائنٹس کو شاید دکھائی گئی پورٹ درکار ہو `foundry server status`.

### سسٹم کے تقاضے
- **آپریٹنگ سسٹم**: Windows 11 (22H2 یا اس کے بعد کا ورژن)
- **میموری**: 16GB RAM (بڑے ماڈلز کے لیے 32GB تجویز کردہ)
- **اسٹوریج**: ماڈل کیشنگ کے لیے 50GB خالی جگہ
- **ہارڈویئر**: NPU فعال آلہ تجویز کردہ (Copilot+ PC)، GPU اختیاری
- **نیٹ ورک**: ماڈلز پہلی بار ڈاؤن لوڈ کرنے کے لیے تیز رفتار انٹرنیٹ

### ڈیولپمنٹ ماحول
- AI Toolkit ایکسٹینشن کے ساتھ Visual Studio Code
- Python 3.11–3.13 اور pip (مشترکہ Module08 تقاضوں کے ساتھ مطابقت رکھتا ہے)
- ورژن کنٹرول کے لیے Git
- PowerShell یا Command Prompt
- Azure CLI (کلاؤڈ انضمام کے لیے اختیاری)

### علم سے متعلق پیشگی تقاضے
- AI کی بنیادی سمجھ/ML کے تصورات
- کمانڈ لائن سے واقفیت
- Python پروگرامنگ کی بنیادی باتیں
- REST API کے تصورات
- پرامپٹنگ اور ماڈل اِنفرنس کا بنیادی علم

## ماڈیول کا دورانیہ

**تمام حصوں کا تخمینی مجموعی وقت**: دسوں حصوں کے تخمینے جمع کرنے پر 28-38 گھنٹے۔ کئی حصوں میں ایک جیسے نمونے استعمال ہوتے ہیں، اس لیے یہ مجموعہ ہر منفرد نمونے کو صرف ایک بار مکمل کرنے کے درکار وقت کی نمائندگی نہیں کرتا۔

| سیشن | توجہ کا شعبہ | نمونے | وقت | پیچیدگی |
|---------|------------|---------|------|------------|
|  1 | سیٹ اپ اور بنیادی باتیں | 01, 02, 03 | 2-3 گھنٹے | ابتدائی |
|  2 | AI حل | 04 | 2-3 گھنٹے | درمیانی |
|  3 | اوپن سورس | 05 | 2-3 گھنٹے | درمیانی |
|  4 | جدید ماڈلز | 06 | 3-4 گھنٹے | اعلیٰ |
|  5 | AI ایجنٹس | 05, 09 | 3-4 گھنٹے | اعلیٰ |
|  6 | انٹرپرائز ٹولز | 06, 10 | 3-4 گھنٹے | ماہر |
|  7 | براہِ راست API انضمام | 07 | 2-3 گھنٹے | درمیانی |
|  8 | Windows 11 چیٹ ایپ | 08 | 3-4 گھنٹے | اعلیٰ |
|  9 | جدید ملٹی ایجنٹ | 09 | 4-5 گھنٹے | ماہر |
| 10 | Tools Framework | 10 | 4-5 گھنٹے | ماہر |

## اہم وسائل

**سرکاری دستاویزات:**
- [Microsoft Foundry Local GitHub](https://github.com/microsoft/Foundry-Local) - سورس کوڈ اور سرکاری نمونے
- [Azure AI Foundry دستاویزات](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/) - سیٹ اپ اور استعمال کی مکمل رہنمائی
- [Model Mondays سیریز](https://aka.ms/model-mondays) - ہفتہ وار ماڈل جھلکیاں اور ٹیوٹوریلز

**کمیونٹی اور معاونت:**
- [Foundry Local مباحثے](https://github.com/microsoft/Foundry-Local/discussions) - کمیونٹی سوال و جواب اور فیچر کی درخواستیں
- [Microsoft AI Developer Community](https://techcommunity.microsoft.com/category/artificialintelligence) - تازہ ترین خبریں اور بہترین طریقۂ کار

## سیکھنے کے نتائج

اس ماڈیول کو مکمل کرنے کے بعد، آپ اس قابل ہوں گے کہ:

### تکنیکی مہارت
- **تعیناتی اور انتظام**: ڈیولپمنٹ اور پروڈکشن ماحول میں Foundry Local کی تنصیبات
- **ماڈلز مربوط کریں**: Microsoft، Hugging Face اور کمیونٹی ذرائع کے متنوع ماڈل خاندانوں کے ساتھ بآسانی کام کریں
- **ایپلی کیشنز بنائیں**: جدید خصوصیات اور آپٹیمائزیشنز کے ساتھ پروڈکشن کے لیے تیار AI ایپلی کیشنز بنائیں
- **ایجنٹس تیار کریں**: گراؤنڈنگ، استدلال اور ٹول انضمام کے ساتھ نفیس AI ایجنٹس نافذ کریں

### حکمتِ عملی کی سمجھ
- **آرکیٹیکچر کے فیصلے**: مقامی اور کلاؤڈ تعیناتی کے درمیان باخبر انتخاب کریں
- **کارکردگی کی آپٹیمائزیشن**: ہارڈویئر کی مختلف ترتیبات میں اِنفرنس کی کارکردگی بہتر بنائیں
- **انٹرپرائز سطح پر توسیع**: ایسی ایپلی کیشنز ڈیزائن کریں جو مقامی پروٹوٹائپس سے انٹرپرائز تعیناتیوں تک وسعت اختیار کر سکیں
- **رازداری اور سیکیورٹی**: مقامی اِنفرنس کے ساتھ رازداری کا تحفظ کرنے والے AI حل نافذ کریں

### جدت طرازی کی صلاحیتیں
- **تیز رفتار پروٹوٹائپنگ**: تمام 10 نمونہ پیٹرنز میں AI ایپلی کیشن کے تصورات تیزی سے بنائیں اور آزمائیں
- **کمیونٹی انضمام**: اوپن سورس ماڈلز سے فائدہ اٹھائیں اور ایکو سسٹم میں اپنا حصہ ڈالیں
- **جدید پیٹرنز**: RAG، ایجنٹس اور ٹول انضمام سمیت جدید ترین AI پیٹرنز نافذ کریں
- **فریم ورکس پر عبور**: LangChain، Semantic Kernel، Chainlit اور Electron کے ساتھ ماہر سطح کا انضمام
- **پروڈکشن میں تعیناتی**: مقامی پروٹوٹائپس سے انٹرپرائز سسٹمز تک قابلِ توسیع AI حل تعینات کریں
- **مستقبل کے لیے تیار ڈیولپمنٹ**: ابھرتی ہوئی AI ٹیکنالوجیز اور پیٹرنز کے لیے تیار ایپلی کیشنز بنائیں

## آغاز کریں

1. **ماحول کی تیاری**: تجویز کردہ ہارڈویئر کے ساتھ Windows 11 کی موجودگی یقینی بنائیں (پیشگی تقاضے دیکھیں)
2. **Foundry Local انسٹال کریں**: مکمل تنصیب اور ترتیب کے لیے سیشن 1 کی پیروی کریں
3. **نمونہ 01 چلائیں**: سیٹ اپ کی توثیق کے لیے بنیادی REST API انضمام سے آغاز کریں
4. **نمونوں کے ذریعے آگے بڑھیں**: جامع مہارت حاصل کرنے کے لیے نمونے 01-10 مکمل کریں

## کامیابی کے پیمانے

تمام 10 جامع نمونوں کے ذریعے اپنی پیش رفت پر نظر رکھیں:

### بنیادی سطح (نمونے 01-03)
- [ ] Foundry Local کامیابی سے انسٹال اور ترتیب دیں
- [ ] REST API انضمام مکمل کریں (نمونہ 01)
- [ ] OpenAI SDK کی مطابقت نافذ کریں (نمونہ 02)
- [ ] ماڈل کی دریافت اور بینچ مارکنگ انجام دیں (نمونہ 03)

### ایپلی کیشن کی سطح (نمونے 04-06)
- [ ] کم از کم 4 مختلف ماڈل خاندان تعینات کرکے چلائیں
- [ ] ایک فعال RAG چیٹ ایپلی کیشن بنائیں (نمونہ 04)
- [ ] ملٹی ایجنٹ آرکیسٹریشن سسٹم بنائیں (نمونہ 05)
- [ ] ذہین ماڈل روٹنگ نافذ کریں (نمونہ 06)

### جدید انضمام کی سطح (نمونے 07-10)
- [ ] پروڈکشن کے لیے تیار API کلائنٹ بنائیں (نمونہ 07)
- [ ] Windows 11 کی مقامی چیٹ ایپلی کیشن تیار کریں (نمونہ 08)
- [ ] جدید ملٹی ایجنٹ سسٹم نافذ کریں (نمونہ 09)
- [ ] جامع ٹولز فریم ورک بنائیں (نمونہ 10)

### مہارت کے اشاریے
- [ ] تمام 10 نمونے بغیر کسی خرابی کے کامیابی سے چلائیں
- [ ] مخصوص استعمال کے معاملات کے لیے کم از کم 3 نمونوں کو حسبِ ضرورت بنائیں
- [ ] 2 یا زیادہ نمونے پروڈکشن جیسے ماحول میں تعینات کریں
- [ ] نمونہ کوڈ میں بہتری یا توسیعات شامل کریں
- [ ] Foundry Local کے پیٹرنز کو اپنے ذاتی/اور پیشہ ورانہ پروجیکٹس میں مربوط کریں

## فوری آغاز کی رہنما کتاب — تمام 10 نمونے

### ماحول کی تیاری (تمام نمونوں کے لیے درکار)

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

### بنیادی فاؤنڈیشن کے نمونے (01-06)

**نمونہ 01: REST Chat Quickstart**
```powershell
# The SDK downloads/loads its catalog model and starts the optional HTTP service.
python samples/01/chat_quickstart.py
```

**نمونہ 02: OpenAI SDK انضمام**
```powershell
# Run SDK demo
python samples/02/sdk_quickstart.py
```

**نمونہ 03: ماڈل کی دریافت اور بینچ مارکنگ**
```powershell
# Run comprehensive model testing
samples/03/list_and_bench.cmd

# Or run individual components
foundry model ls
foundry run qwen2.5-0.5b
python Workshop/samples/session03/benchmark_oss_models.py
```

**نمونہ 04: Chainlit RAG ایپلی کیشن**
```powershell
# Start RAG chat application
chainlit run samples/04/app.py -w
# Opens browser at http://localhost:<port>
```

**نمونہ 05: ملٹی ایجنٹ آرکیسٹریشن**
```powershell
# Run agent coordinator demo
python -m samples.05.agents.coordinator

# Run specific agent examples
python samples/05/examples/specialists_demo.py
```

**نمونہ 06: Models-as-Tools روٹر**
```powershell
# Optional catalog alias overrides
set GENERAL_MODEL=qwen3-0.6b
set CODE_MODEL=qwen2.5-0.5b

# Run intelligent router
python samples/06/router.py "Analyze this Python code for performance issues"
```

### جدید انضمام کے نمونے (07-10)

**نمونہ 07: براہِ راست API کلائنٹ**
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

**نمونہ 08: Windows 11 چیٹ ایپلی کیشن**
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

**نمونہ 09: جدید ملٹی ایجنٹ سسٹم**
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

**نمونہ 10: Foundry Tools Framework**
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

### عام مسائل کا ازالہ

**Foundry Local کے کنکشن کی خرابیاں**
```powershell
# Check service status
foundry model ls

# Restart if needed
foundry restart

# Verify endpoint accessibility
curl http://localhost:<port>/v1/models
```

**ماڈل لوڈ کرنے کے مسائل**
```powershell
# Inspect catalog aliases with `foundry model ls`; Python SDK samples download
# and load their selected models through their catalog model handles.
```

**انحصارات کے مسائل**
```powershell
# Upgrade pip and reinstall
python -m pip install --upgrade pip
pip install -r requirements.txt --force-reinstall

# For Node.js samples
npm cache clean --force
npm install
```

## خلاصہ

یہ ماڈیول ایج اے آئی کی ترقی میں جدید ترین پیش رفت کی نمائندگی کرتا ہے، جو مائیکروسافٹ کے انٹرپرائز درجے کے ٹولز کو اوپن سورس ماحولیاتی نظام کی لچک اور جدت کے ساتھ یکجا کرتا ہے۔ تمام 10 جامع نمونوں کے ذریعے Foundry Local میں مہارت حاصل کرکے، آپ اے آئی ایپلیکیشن کی ترقی میں سب سے آگے ہوں گے۔

**مکمل تعلیمی راستہ:**
- **بنیاد** (نمونے 01-03): API انضمام اور ماڈل کا انتظام
- **ایپلیکیشنز** (نمونے 04-06): RAG، ایجنٹس اور ذہین روٹنگ 
- **اعلیٰ درجے کے** (نمونے 07-10): پروڈکشن فریم ورکس اور انٹرپرائز انضمام

Azure OpenAI انضمام کے لیے (سیشن 2)، مطلوبہ ماحولیاتی متغیرات اور API ورژن کی ترتیبات کے لیے ہر نمونے کی README فائلیں دیکھیں۔

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->