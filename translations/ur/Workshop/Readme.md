# ابتدائی افراد کے لیے EdgeAI - ورکشاپ

> **پیداوار کے لیے تیار Edge AI ایپلی کیشنز بنانے کا عملی تعلیمی راستہ**
>
> Microsoft Foundry Local کے ساتھ مقامی AI کی تعیناتی میں مہارت حاصل کریں؛ پہلی چیٹ تکمیل سے لے کر متعدد ایجنٹس کی آرکیسٹریشن تک، 6 مرحلہ وار نشستوں میں۔

---

## 🎯 تعارف

خوش آمدید **ابتدائی افراد کے لیے EdgeAI ورکشاپ** میں — ذہین ایپلی کیشنز بنانے کے لیے آپ کی عملی رہنما، جو مکمل طور پر مقامی ہارڈویئر پر چلتی ہیں۔ یہ ورکشاپ Microsoft Foundry Local اور چھوٹے زبان کے ماڈلز (SLMs).

### یہ ورکشاپ کیوں؟

**Edge AI کا انقلاب آ چکا ہے**

دنیا بھر کی تنظیمیں تین اہم وجوہات کی بنا پر کلاؤڈ پر منحصر AI سے ایج کمپیوٹنگ کی طرف منتقل ہو رہی ہیں:

1. **رازداری اور ضابطوں کی پابندی** — حساس ڈیٹا کو کلاؤڈ پر بھیجے بغیر مقامی طور پر پراسیس کریں (HIPAA، GDPR، مالی ضابطے)
2. **کارکردگی** — نیٹ ورک کی تاخیر ختم کریں (مقامی طور پر 50-500ms، جبکہ کلاؤڈ کے آنے جانے میں 500-2000ms)
3. **اخراجات پر قابو** — فی ٹوکن API اخراجات ختم کریں اور کلاؤڈ کے اخراجات کے بغیر وسعت دیں

**لیکن Edge AI مختلف ہے**

AI کو مقامی طور پر چلانے کے لیے نئی مہارتیں درکار ہیں:
- وسائل کی پابندیوں کے مطابق ماڈل کا انتخاب اور اصلاح
- مقامی سروس کا انتظام اور ہارڈویئر ایکسلریشن
- چھوٹے ماڈلز کے لیے پرامپٹ انجینئرنگ
- ایج ڈیوائسز کے لیے پیداوار میں تعیناتی کے طریقے

**یہ ورکشاپ یہ مہارتیں فراہم کرتی ہے**

چھ نشستوں میں آپ ایک بنیادی مقامی چیٹ نمونے سے آگے بڑھ کر ماڈلز کا موازنہ، بازیافت، اور متعدد ایجنٹس کے طریقے سیکھیں گے۔ اپنے سیٹ اپ اور دستیاب وقت کے مطابق اختیاری مشقیں منتخب کریں۔

---

## 📚 تعلیمی مقاصد

اس ورکشاپ کو مکمل کرنے کے بعد، آپ یہ کر سکیں گے:

### بنیادی صلاحیتیں
1. **مقامی AI سروسز تعینات اور منظم کریں**
   - Microsoft Foundry Local انسٹال اور ترتیب دیں
   - ایج تعیناتی کے لیے موزوں ماڈلز منتخب کریں
   - ماڈل کے لائف سائیکل کا انتظام کریں (ڈاؤن لوڈ، لوڈ، کیش)
   - وسائل کے استعمال کی نگرانی کریں اور کارکردگی بہتر بنائیں

2. **AI سے تقویت یافتہ ایپلی کیشنز بنائیں**
   - مقامی طور پر OpenAI سے مطابقت رکھنے والی چیٹ تکمیلات نافذ کریں
   - چھوٹے زبان کے ماڈلز کے لیے مؤثر پرامپٹس تیار کریں
   - بہتر UX کے لیے اسٹریم ہونے والے جوابات سنبھالیں
   - مقامی ماڈلز کو موجودہ ایپلی کیشنز میں ضم کریں

3. **RAG (بازیافت سے تقویت یافتہ تخلیق) سسٹمز بنائیں**
   - ایمبیڈنگز کے ذریعے معنوی تلاش بنائیں
   - LLM کے جوابات کو مخصوص شعبے کے علم سے مربوط کریں
   - صنعت کے معیاری پیمانوں سے RAG کے معیار کا جائزہ لیں
   - نمونے سے پیداوار تک وسعت دیں

4. **ماڈل کی کارکردگی بہتر بنائیں**
   - اپنے استعمال کے لیے متعدد ماڈلز کی کارکردگی جانچیں
   - تاخیر، تھروپٹ، اور پہلے ٹوکن کے وقت کی پیمائش کریں
   - رفتار کی بنیاد پر بہترین ماڈلز منتخب کریں/معیار کے سمجھوتوں
   - حقیقی حالات میں SLM اور LLM کے سمجھوتوں کا موازنہ کریں

5. **متعدد ایجنٹس کے نظام کی آرکیسٹریشن کریں**
   - مختلف کاموں کے لیے مخصوص ایجنٹس تیار کریں
   - ایجنٹ کی یادداشت اور سیاق و سباق کے انتظام کو نافذ کریں
   - پیچیدہ ورک فلو میں ایجنٹس کو مربوط کریں
   - متعدد ماڈلز کے درمیان درخواستوں کو ذہانت سے بھیجیں

6. **پیداوار کے لیے تیار حل تعینات کریں**
   - غلطی سنبھالنے اور دوبارہ کوشش کرنے کی منطق نافذ کریں
   - ٹوکن کے استعمال اور سسٹم وسائل کی نگرانی کریں
   - ماڈل بطور ٹول کے طریقوں سے قابلِ توسیع آرکیٹیکچر بنائیں
   - ایج سے ہائبرڈ منتقلی کے راستوں کی منصوبہ بندی کریں (ایج + کلاؤڈ)

---

## 🎓 تعلیمی نتائج

### آپ کیا بنائیں گے

اس ورکشاپ کے اختتام تک، آپ یہ بنا چکے ہوں گے:

| نشست | حاصل کردہ نتیجہ | مظاہرہ کردہ مہارتیں |
|---------|-------------|---------------------|
| **1** | اسٹریم کے ساتھ چیٹ ایپلی کیشن | سروس سیٹ اپ، بنیادی تکمیلات، اسٹریم پر مبنی UX |
| **2** | جانچ کے ساتھ RAG نظام | ایمبیڈنگز، معنوی تلاش، معیار کے پیمانے |
| **3** | متعدد ماڈلز کی بینچ مارکنگ کا مجموعہ | کارکردگی کی پیمائش، ماڈلز کا موازنہ |
| **4** | SLM بمقابلہ LLM موازنہ کار | سمجھوتوں کا تجزیہ، اصلاح کی حکمتِ عملیاں |
| **5** | متعدد ایجنٹس کا آرکیسٹریٹر | ایجنٹ ڈیزائن، یادداشت کا انتظام، ہم آہنگی |
| **6** | ذہین روٹنگ نظام | ارادے کی شناخت، ماڈل کا انتخاب، توسیع پذیری |

### صلاحیتوں کا میٹرکس

| مہارت کی سطح | نشست 1-2 | نشست 3-4 | نشست 5-6 |
|-------------|-------------|-------------|-------------|
| **ابتدائی** | ✅ سیٹ اپ اور بنیادی باتیں | ⚠️ مشکل | ❌ بہت اعلیٰ درجے کا |
| **درمیانی** | ✅ فوری دہرائی | ✅ بنیادی سیکھنے کا مرحلہ | ⚠️ اضافی چیلنج |
| **اعلیٰ** | ✅ آسانی سے مکمل کریں | ✅ مزید بہتری | ✅ پیداوار کے طریقے |

### کیریئر کے لیے تیار مہارتیں

**اس ورکشاپ کے بعد، آپ اس قابل ہوں گے کہ:**

✅ **رازداری کو اولین ترجیح دینے والی ایپلی کیشنز بنائیں**
- صحت کی ایسی ایپس جو PHI سنبھالتی ہیں/مقامی طور پر PII
- ضابطوں کے تقاضوں والی مالیاتی خدمات
- ڈیٹا کی خودمختاری کے تقاضوں والے سرکاری نظام

✅ **ایج ماحول کے لیے اصلاح کریں**
- محدود وسائل والے IoT آلات
- آف لائن کو ترجیح دینے والی موبائل ایپلی کیشنز
- کم تاخیر والے حقیقی وقت کے نظام

✅ **ذہین آرکیٹیکچر ڈیزائن کریں**
- پیچیدہ ورک فلو کے لیے متعدد ایجنٹس کے نظام
- ہائبرڈ ایج-کلاؤڈ تعیناتیاں
- لاگت کے لیے بہتر بنائے گئے AI بنیادی ڈھانچے

✅ **Edge AI اقدامات کی قیادت کریں**
- منصوبوں کے لیے Edge AI کی موزونیت کا جائزہ لیں
- موزوں ماڈلز اور فریم ورکس منتخب کریں
- قابلِ توسیع مقامی AI حلوں کا آرکیٹیکچر تیار کریں

---

## 🗺️ ورکشاپ کی ساخت

### نشستوں کا جائزہ (6 نشستیں × 30 منٹ = 3 گھنٹے)

| نشست | موضوع | توجہ کا مرکز | دورانیہ |
|---------|-------|-------|----------|
| **1** | Foundry Local کے ساتھ آغاز | انسٹال کریں، توثیق کریں، پہلی تکمیلات | 30 منٹ |
| **2** | RAG کے ساتھ AI حل بنانا | پرامپٹ انجینئرنگ، ایمبیڈنگز، جائزہ | 30 منٹ |
| **3** | اوپن سورس ماڈلز | ماڈلز کی تلاش، بینچ مارکنگ، انتخاب | 30 منٹ |
| **4** | جدید ترین ماڈلز | SLM بمقابلہ LLM، اصلاح، فریم ورکس | 30 منٹ |
| **5** | AI سے تقویت یافتہ ایجنٹس | ایجنٹ ڈیزائن، آرکیسٹریشن، یادداشت | 30 منٹ |
| **6** | ٹولز کے طور پر ماڈلز | روٹنگ، سلسلہ بندی، توسیع کی حکمتِ عملیاں | 30 منٹ |

---

## 🚀 فوری آغاز

### پیشگی تقاضے

**سسٹم کے تقاضے:**
- **آپریٹنگ سسٹم**: Windows 10/11، macOS 11+، یا Linux (Ubuntu 20.04+)
- **RAM**: کم از کم 8GB، تجویز کردہ 16GB+
- **اسٹوریج**: ماڈلز کے لیے 10GB+ خالی جگہ
- **CPU**: AVX2 کی معاونت والا جدید پروسیسر
- **GPU** (اختیاری): ایکسلریشن کے لیے CUDA سے مطابقت رکھنے والا یا Qualcomm NPU

**سافٹ ویئر کے تقاضے:**
- **Python 3.11+** ([ڈاؤن لوڈ](https://www.python.org/downloads/))
- **Microsoft Foundry Local** ([انسٹالیشن گائیڈ](#1-install-foundry-local))
- **Git** ([ڈاؤن لوڈ](https://git-scm.com/downloads))
- **Visual Studio Code** (تجویز کردہ) ([ڈاؤن لوڈ](https://code.visualstudio.com/))

### 3 مراحل میں سیٹ اپ

#### 1. Foundry Local انسٹال کریں

**Windows:**
```powershell
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**انسٹالیشن کی توثیق کریں:**
```bash
foundry --version
foundry server status
```

**اس مثال کے لیے واضح پورٹ کے ساتھ Foundry Local شروع کریں**

```bash
# Choose a port for this example; Foundry Local may otherwise use a dynamic port.
foundry server start --port 58123

# Or use a different port
foundry server start --port 58000
```

**تصدیق کریں کہ یہ کام کر رہا ہے:**
```bash
# Check service status
foundry server status

# Test the endpoint
curl http://127.0.0.1:58123/v1/models
```
**دستیاب ماڈلز تلاش کرنا**
یہ دیکھنے کے لیے کہ آپ کے Foundry Local انسٹینس میں کون سے ماڈلز دستیاب ہیں، آپ ماڈلز کے اینڈپوائنٹ سے استفسار کر سکتے ہیں:

```bash
# cmd/bash/powershell
foundry model list
```

ویب اینڈپوائنٹ کا استعمال 

```bash
# Windows PowerShell
powershell -Command "Invoke-RestMethod -Uri 'http://127.0.0.1:58123/v1/models' -Method Get"

# Or using curl (if available)
curl http://127.0.0.1:58123/v1/models
```

#### 2. ریپوزٹری کلون کریں اور انحصارات انسٹال کریں

```bash
# Clone repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners/Workshop

# Create virtual environment
python -m venv .venv

# Activate virtual environment
# Windows:
.\.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

#### 3. اپنا پہلا نمونہ چلائیں

```bash
# Start Foundry Local and load a model
foundry run phi-4-mini

# Run the chat bootstrap sample
cd samples
python -m session01.chat_bootstrap "What is edge AI?"
```

**✅ کامیابی!** آپ کو Edge AI کے بارے میں اسٹریم ہونے والا جواب نظر آنا چاہیے۔

---

## 📦 ورکشاپ کے وسائل

### Python کے نمونے

مرحلہ وار عملی مثالیں، جو ہر تصور کا مظاہرہ کرتی ہیں:

| نشست | نمونہ | تفصیل | چلانے کا وقت |
|---------|--------|-------------|----------|
| 1 | [`chat_bootstrap.py`](../../../Workshop/samples/session01/chat_bootstrap.py) | بنیادی اور اسٹریم چیٹ | ~30s |
| 2 | [`rag_pipeline.py`](../../../Workshop/samples/session02/rag_pipeline.py) | ایمبیڈنگز کے ساتھ RAG | ~45s |
| 2 | [`rag_eval_ragas.py`](../../../Workshop/samples/session02/rag_eval_ragas.py) | RAG کے معیار کا جائزہ | ~60s |
| 3 | [`benchmark_oss_models.py`](../../../Workshop/samples/session03/benchmark_oss_models.py) | متعدد ماڈلز کی بینچ مارکنگ | ~2-3m |
| 4 | [`model_compare.py`](../../../Workshop/samples/session04/model_compare.py) | SLM بمقابلہ LLM موازنہ | ~45s |
| 5 | [`agents_orchestrator.py`](../../../Workshop/samples/session05/agents_orchestrator.py) | متعدد ایجنٹس کا نظام | ~60s |
| 6 | [`models_router.py`](../../../Workshop/samples/session06/models_router.py) | ارادے پر مبنی روٹنگ | ~45s |
| 6 | [`models_pipeline.py`](../../../Workshop/samples/session06/models_pipeline.py) | کثیر مرحلہ پائپ لائن | ~60s |

### Jupyter نوٹ بکس

وضاحتوں اور تصوراتی خاکوں کے ساتھ انٹرایکٹو کھوج:

| نشست | نوٹ بک | تفصیل | مشکل کی سطح |
|---------|----------|-------------|------------|
| 1 | [`session01_chat_bootstrap.ipynb`](./notebooks/session01_chat_bootstrap.ipynb) | چیٹ کی بنیادی باتیں اور اسٹریم | ⭐ ابتدائی |
| 2 | [`session02_rag_pipeline.ipynb`](./notebooks/session02_rag_pipeline.ipynb) | RAG نظام بنائیں | ⭐⭐ درمیانی |
| 2 | [`session02_rag_eval_ragas.ipynb`](./notebooks/session02_rag_eval_ragas.ipynb) | RAG کے معیار کا جائزہ لیں | ⭐⭐ درمیانی |
| 3 | [`session03_benchmark_oss_models.ipynb`](./notebooks/session03_benchmark_oss_models.ipynb) | ماڈلز کی بینچ مارکنگ | ⭐⭐ درمیانی |
| 4 | [`session04_model_compare.ipynb`](./notebooks/session04_model_compare.ipynb) | ماڈلز کا موازنہ | ⭐⭐ درمیانی |
| 5 | [`session05_agents_orchestrator.ipynb`](./notebooks/session05_agents_orchestrator.ipynb) | ایجنٹس کی آرکیسٹریشن | ⭐⭐⭐ اعلیٰ |
| 6 | [`session06_models_router.ipynb`](./notebooks/session06_models_router.ipynb) | ارادے کی روٹنگ | ⭐⭐⭐ اعلیٰ |
| 6 | [`session06_models_pipeline.ipynb`](./notebooks/session06_models_pipeline.ipynb) | پائپ لائن کی آرکیسٹریشن | ⭐⭐⭐ اعلیٰ |

### دستاویزات

جامع رہنما اور حوالہ جاتی مواد:

| دستاویز | تفصیل | استعمال کا وقت |
|----------|-------------|----------|
| [QUICK_START.md](./QUICK_START.md) | تیز رفتار سیٹ اپ گائیڈ | شروع سے آغاز کرتے وقت |
| [QUICK_REFERENCE.md](./QUICK_REFERENCE.md) | کمانڈ اور API کی فوری حوالہ فہرست | فوری جواب درکار ہو |
| [FOUNDRY_SDK_QUICKREF.md](./FOUNDRY_SDK_QUICKREF.md) | SDK کے طریقے اور مثالیں | کوڈ لکھتے وقت |
| [ENV_CONFIGURATION.md](./ENV_CONFIGURATION.md) | ماحولیاتی متغیرات کی رہنما دستاویز | نمونے ترتیب دیتے وقت |
| [نوٹ بکس/TROUBLESHOOTING.md](./notebooks/TROUBLESHOOTING.md) | عام مسائل اور حل | مسائل کی ڈیبگنگ |

---

## 🎓 تعلیمی راستے کی سفارشات

### ابتدائی افراد کے لیے (3-4 گھنٹے)
1. ✅ نشست 1: آغاز (سیٹ اپ اور بنیادی چیٹ پر توجہ دیں)
2. ✅ نشست 2: RAG کی بنیادی باتیں (ابتدا میں جائزے کو چھوڑ دیں)
3. ✅ نشست 3: سادہ بینچ مارکنگ (صرف 2 ماڈلز)
4. ⏭️ فی الحال نشستیں 4-6 چھوڑ دیں
5. 🔄 پہلی ایپلی کیشن بنانے کے بعد نشستوں 4-6 پر واپس آئیں

### درمیانی درجے کے ڈویلپرز کے لیے (3 گھنٹے)
1. ⚡ نشست 1: فوری سیٹ اپ کی توثیق
2. ✅ نشست 2: جائزے سمیت مکمل RAG پائپ لائن
3. ✅ نشست 3: مکمل بینچ مارکنگ مجموعہ
4. ✅ نشست 4: ماڈل کی اصلاح
5. ✅ نشستیں 5-6: آرکیٹیکچر کے طریقوں پر توجہ دیں

### اعلیٰ درجے کے ماہرین کے لیے (2-3 گھنٹے)
1. ⚡ نشستیں 1-3: فوری جائزہ اور توثیق
2. ✅ نشست 4: اصلاح کا گہرائی سے مطالعہ
3. ✅ نشست 5: متعدد ایجنٹس کا آرکیٹیکچر
4. ✅ نشست 6: پیداوار کے طریقے اور توسیع
5. 🚀 مزید آگے بڑھیں: حسبِ ضرورت روٹنگ منطق اور ہائبرڈ تعیناتیاں بنائیں

---

## ورکشاپ نشستوں کا پیک (30 منٹ کی مرکوز لیبز)

اگر آپ مختصر 6 نشستوں والی ورکشاپ کے فارمیٹ پر عمل کر رہے ہیں تو یہ مخصوص رہنما استعمال کریں (ہر رہنما اوپر دی گئی وسیع ماڈیول دستاویزات کے مطابق ہے اور ان کی تکمیل کرتا ہے):

| ورکشاپ نشست | رہنما | بنیادی توجہ |
|------------------|-------|------------|
| 1 | [Session01-GettingStartedFoundryLocal](./Session01-GettingStartedFoundryLocal.md) | انسٹال، توثیق، phi اور GPT-OSS-20B چلائیں، ایکسلریشن |
| 2 | [Session02-BuildAISolutionsRAG](./Session02-BuildAISolutionsRAG.md) | پرامپٹ انجینئرنگ، RAG کے طریقے، CSV اور دستاویزات سے بنیاد فراہم کرنا، منتقلی |
| 3 | [Session03-OpenSourceModels](./Session03-OpenSourceModels.md) | Hugging Face انضمام، بینچ مارکنگ، ماڈل کا انتخاب |
| 4 | [Session04-CuttingEdgeModels](./Session04-CuttingEdgeModels.md) | SLM بمقابلہ LLM، WebGPU، Chainlit RAG، ONNX ایکسلریشن |
| 5 | [Session05-AIPoweredAgents](./Session05-AIPoweredAgents.md) | ایجنٹ کے کردار، یادداشت، ٹولز، آرکیسٹریشن |
| 6 | [Session06-ModelsAsTools](./Session06-ModelsAsTools.md) | روٹنگ، سلسلہ بندی، Azure تک توسیع کا راستہ |

ہر سیشن فائل میں یہ شامل ہیں: خلاصہ، سیکھنے کے مقاصد، 30 منٹ کا ڈیمو فلو، اسٹارٹر پروجیکٹ، توثیق کی چیک لسٹ، مسائل کا ازالہ، اور سرکاری Foundry Local Python SDK کے حوالے۔

### نمونہ اسکرپٹس

ورکشاپ کے انحصارات انسٹال کریں (Windows):

```powershell
cd Workshop
py -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
```

macOS / Linux:

```bash
cd Workshop
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

مختلف (Windows) macOS سے مشین یا VM پر Foundry Local سروس چلانے کی صورت میں، اینڈ پوائنٹ ایکسپورٹ کریں:

```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

| سیشن | اسکرپٹ(س) | تفصیل |
|---------|-----------|-------------|
| 1 | `samples/session01/chat_bootstrap.py` | سروس کا آغاز اور اسٹریم ہونے والی چیٹ |
| 2 | `samples/session02/rag_pipeline.py` | کم سے کم RAG (میموری میں موجود ایمبیڈنگز) |
|   | `samples/session02/rag_eval_ragas.py` | ragas میٹرکس کے ساتھ RAG کی جانچ |
| 3 | `samples/session03/benchmark_oss_models.py` | متعدد ماڈلز کی تاخیر اور تھروپٹ کی پیمائش |
| 4 | `samples/session04/model_compare.py` | SLM بمقابلہ LLM موازنہ (تاخیر اور نمونہ آؤٹ پٹ) |
| 5 | `samples/session05/agents_orchestrator.py` | دو ایجنٹس کی تحقیق → ادارتی پائپ لائن |
| 6 | `samples/session06/models_router.py` | ارادے کی بنیاد پر روٹنگ کا ڈیمو |
|   | `samples/session06/models_pipeline.py` | کثیر مرحلہ منصوبہ/عمل درآمد/بہتری کی زنجیر |

### ماحولیاتی متغیرات (نمونوں میں مشترک)

| متغیر | مقصد | مثال |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | بنیادی نمونوں کے لیے طے شدہ واحد ماڈل کا عرف | `qwen3-0.6b` |
| `SLM_ALIAS` / `LLM_ALIAS` | موازنے کے لیے واضح SLM بمقابلہ بڑا ماڈل | `qwen3-0.6b` / `qwen2.5-7b` |
| `BENCH_MODELS` | پیمائش کے لیے عرفات کی کوما سے جدا فہرست | `qwen2.5-0.5b,mistral-7b-v0.2` |
| `BENCH_ROUNDS` | ہر ماڈل کے لیے پیمائش کی تکراروں کی تعداد | `3` |
| `BENCH_PROMPT` | پیمائش میں استعمال ہونے والا پرامپٹ | `Explain retrieval augmented generation briefly.` |
| `EMBED_MODEL` | Sentence-transformers ایمبیڈنگ ماڈل | `sentence-transformers/all-MiniLM-L6-v2` |
| `RAG_QUESTION` | RAG پائپ لائن کے لیے ٹیسٹ سوال کو اووررائڈ کریں | `Why use RAG with local inference?` |
| `AGENT_QUESTION` | ایجنٹس پائپ لائن کے سوال کو اووررائڈ کریں | `Explain why edge AI matters for compliance.` |
| `AGENT_MODEL_PRIMARY` | تحقیقی ایجنٹ کے لیے ماڈل کا عرف | `qwen3-0.6b` |
| `AGENT_MODEL_EDITOR` | ایڈیٹر ایجنٹ کے لیے ماڈل کا عرف (مختلف ہو سکتا ہے) | `gpt-oss-20b` |
| `SHOW_USAGE` | جب `1`، تو ہر تکمیل کے لیے ٹوکن کا استعمال دکھاتا ہے | `1` |
| `RETRY_ON_FAIL` | جب `1`، تو چیٹ کی عارضی خرابیوں پر ایک بار دوبارہ کوشش کرتا ہے | `1` |
| `RETRY_BACKOFF` | دوبارہ کوشش سے پہلے انتظار کے سیکنڈ | `1.0` |

اگر کوئی متغیر متعین نہ ہو، تو اسکرپٹس مناسب طے شدہ اقدار استعمال کرتی ہیں۔ واحد ماڈل کے ڈیمو کے لیے عموماً آپ کو صرف `FOUNDRY_LOCAL_ALIAS`.

### یوٹیلٹی ماڈیول

اب تمام نمونے ایک مددگار فنکشن استعمال کرتے ہیں `samples/workshop_utils.py` جو یہ سہولتیں فراہم کرتا ہے:

* کیش شدہ `FoundryLocalManager` + OpenAI کلائنٹ کی تخلیق
* `chat_once()` اختیاری دوبارہ کوشش اور استعمال کی پرنٹنگ والا مددگار فنکشن
* ٹوکن کے استعمال کی سادہ رپورٹنگ (فعال کرنے کے لیے `SHOW_USAGE=1`)

اس سے دہرایا گیا کوڈ کم ہوتا ہے اور مقامی ماڈلز کو مؤثر طریقے سے منظم کرنے کے بہترین طریقے نمایاں ہوتے ہیں۔

## اختیاری بہتریاں (سیشنز میں مشترک)

| موضوع | بہتری | سیشنز | ماحولیاتی متغیر / آن/آف |
|-------|-------------|----------|--------------|
| یکسانیت | مقررہ درجۂ حرارت + مستحکم پرامپٹ سیٹس | 1–6 | متعین کریں `temperature=0`, `top_p=1` |
| ٹوکن کے استعمال کی وضاحت | یکساں لاگت/کارکردگی کی تعلیم | 1–6 | `SHOW_USAGE=1` |
| پہلا ٹوکن اسٹریم کرنا | محسوس شدہ تاخیر کا پیمانہ | 1,3,4,6 | `BENCH_STREAM=1` (پیمائش) |
| دوبارہ کوشش کی مضبوطی | عارضی کولڈ اسٹارٹ کو سنبھالتا ہے | تمام | `RETRY_ON_FAIL=1` + `RETRY_BACKOFF` |
| کثیر ماڈلی ایجنٹس | کرداروں کی متنوع تخصص | 5 | `AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR` |
| موافقت پذیر روٹنگ | ارادے اور لاگت کے اصول | 6 | روٹر میں درجہ بندی کے ذریعے آگے بڑھانے کی منطق شامل کریں |
| ویکٹر میموری | طویل مدتی معنوی یادداشت | 2,5,6 | FAISS کو مربوط کریں/Chroma ایمبیڈنگ انڈیکس |
| ٹریس ایکسپورٹ | آڈٹ اور جانچ | 2,5,6 | ہر مرحلے پر JSON سطریں شامل کریں |
| معیار کے پیمانے | معیاری نوعیت کی نگرانی | 3–6 | ثانوی اسکورنگ پرامپٹس |
| اسموک ٹیسٹس | ورکشاپ سے پہلے فوری توثیق | تمام | `python Workshop/tests/smoke.py` |

### یکساں فوری آغاز

```powershell
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
python Workshop\tests\smoke.py
```

ایک جیسے ان پٹس بار بار دینے پر ٹوکن کی تعداد مستحکم رہنے کی توقع رکھیں۔

### RAG کی جانچ (سیشن 2)

استعمال کریں `rag_eval_ragas.py` ایک چھوٹے مصنوعی ڈیٹاسیٹ پر جواب کی مطابقت، وفاداری، اور سیاق و سباق کی درستگی معلوم کرنے کے لیے:

```powershell
cd Workshop/samples
python -m session02.rag_eval_ragas
```

سوالات، سیاق و سباق، اور درست جوابات کی بڑی JSONL فائل فراہم کرکے، پھر اسے Hugging Face `Dataset`.

## CLI کمانڈز کی درستگی کا ضمیمہ

ورکشاپ میں دانستہ طور پر صرف فی الحال دستاویزی شکل میں موجود / مستحکم Foundry Local CLI کمانڈز استعمال کی گئی ہیں۔

### حوالہ کردہ مستحکم کمانڈز

| زمرہ | کمانڈ | مقصد |
|----------|---------|---------|
| بنیادی | `foundry --version` | انسٹال شدہ ورژن دکھائیں |
| سروس | `foundry server start` | مقامی سروس شروع کریں (اگر خودکار طور پر شروع نہ ہو) |
| سروس | `foundry server status` | سروس کی حالت دکھائیں |
| ماڈلز | `foundry model list` | کیٹلاگ کی فہرست دکھائیں / دستیاب ماڈلز |
| ماڈلز | `foundry model download <alias>` | ماڈل کے وزن کیش میں ڈاؤن لوڈ کریں |
| ماڈلز | `foundry run <alias>` | ماڈل چلائیں؛ ضرورت پڑنے پر CLI اسے ڈاؤن لوڈ کرے گا |
| ماڈلز | `foundry model unload <alias>` | ماڈل کو میموری سے اَن لوڈ کریں |
| ماڈلز | `foundry complete <model> "<prompt>"` | ایک ہی پرامپٹ بھیجیں |
| سروس | `foundry server stop` | Foundry Local سرور بند کریں |
| کیش | `foundry cache remove <alias>` | کیش شدہ ماڈل ہٹائیں |
| کیش | `foundry cache list` | کیش شدہ ماڈلز کی فہرست دکھائیں (ڈاؤن لوڈ کیے گئے) ماڈلز |

### ایک ہی بار کے پرامپٹ کا طریقہ

متروک `model chat` ذیلی کمانڈ کے بجائے، یہ استعمال کریں:

```powershell
foundry complete <alias> "Your question here"
```

یہ ایک واحد پرامپٹ/جواب کا دور چلا کر پھر باہر نکلتا ہے۔

### ہٹائے گئے / جن طریقوں سے گریز کرنا ہے

| متروک / غیر دستاویزی | متبادل / رہنمائی |
|---------------------------|------------------------|
| `foundry model chat <model> "..."` | `foundry complete <model> "..."` |
| `foundry model list --running` | سادہ استعمال کریں `foundry model list` |
| `foundry model list --cached` | استعمال کریں `foundry cache list` |
| `foundry model stats <model>` | پیمائش کا Python اسکرپٹ + آپریٹنگ سسٹم کے ٹولز استعمال کریں (ٹاسک مینیجر / `nvidia-smi`) |
| `foundry model benchmark ...` | `samples/session03/benchmark_oss_models.py` |

### پیمائش اور ٹیلی میٹری

- تاخیر، p95، ٹوکن/سیکنڈ: `samples/session03/benchmark_oss_models.py`
- پہلے ٹوکن تک تاخیر (اسٹریمنگ): متعین کریں `BENCH_STREAM=1`
- وسائل کا استعمال: آپریٹنگ سسٹم کے مانیٹر (ٹاسک مینیجر، ایکٹیویٹی مانیٹر، `nvidia-smi`).

جیسے جیسے نئی CLI ٹیلی میٹری کمانڈز اپ اسٹریم میں مستحکم ہوں گی، انہیں سیشن کی Markdown فائلوں میں معمولی ترامیم کے ساتھ شامل کیا جا سکتا ہے۔

### خودکار لنٹ گارڈ

ایک خودکار لِنٹر، Markdown فائلوں کے کوڈ بلاکس کے اندر متروک CLI طریقوں کو دوبارہ شامل ہونے سے روکتا ہے:

اسکرپٹ: `Workshop/scripts/lint_markdown_cli.py`

کوڈ فینسز کے اندر متروک طریقوں پر پابندی ہے۔

تجویز کردہ متبادل:
| متروک | متبادل |
|------------|-------------|
| `foundry model chat <a> "..."` | `foundry complete <a> "..."` |
| `model list --running` | `model list` |
| `model list --cached` | `cache list` |
| `model stats` | پیمائش کا اسکرپٹ + سسٹم ٹولز |
| `model benchmark` | `samples/session03/benchmark_oss_models.py` |
| `model list --available` | `model list` |

مقامی طور پر چلائیں:
```powershell
python Workshop\scripts\lint_markdown_cli.py --verbose
```

GitHub ایکشن: `.github/workflows/markdown-cli-lint.yml` ہر push اور PR پر چلتا ہے۔

اختیاری pre-commit hook:
```bash
echo "python Workshop/scripts/lint_markdown_cli.py" > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```

## CLI سے SDK کی طرف منتقلی کا فوری جدول

| کام | CLI کی ایک سطری کمانڈ | SDK (Python) مساوی | نوٹس |
|------|---------------|-------------------------|-------|
| ایک بار ماڈل چلائیں (پرامپٹ) | `foundry complete qwen3-0.6b "Hello"` | ابتدا کریں `FoundryLocalManager` کے ساتھ `Configuration`، استعمال کریں `manager.catalog.get_model("qwen3-0.6b")`، ڈاؤن لوڈ کریں/اسے لوڈ کریں، چلائیں `manager.start_web_service()`، پھر استعمال کریں `manager.urls[0] + "/v1"` | SDK 2.5.0 کا سنگلٹن اور اختیاری ویب سروس کا طریقہ |
| ڈاؤن لوڈ کریں (کیش) ماڈل | `foundry model download qwen2.5-0.5b` | `model = manager.catalog.get_model("qwen2.5-0.5b"); model.download()` | SDK کیٹلاگ سے ماڈل تلاش کریں |
| کیٹلاگ کی فہرست دکھائیں | `foundry model list` | `# use manager for each alias or maintain known list` | CLI مجموعی فہرست دیتا ہے؛ SDK فی الحال ہر عرف کو الگ شروع کرتا ہے |
| کیش شدہ ماڈلز کی فہرست دکھائیں | `foundry cache list` | ڈاؤن لوڈ کیے گئے ماڈلز دیکھنے کے لیے Foundry Local CLI استعمال کریں | SDK 2.5.0 ماڈلز کا انتظام کیٹلاگ کے ذریعے کرتا ہے |
| اینڈ پوائنٹ URL حاصل کریں | (ضمنی) | `manager.urls[0] + "/v1"` | اختیاری ویب سروس کو ترتیب دینا ضروری ہے |
| ماڈل کو گرم کریں | `foundry run <alias>` پھر پہلا پرامپٹ | `chat_once(alias, messages=[...])` (یوٹیلٹی) | یوٹیلٹیز ابتدائی کولڈ لیٹنسی کو کم کرنے کے لیے وارم اَپ کرتی ہیں |
| تاخیر کی پیمائش کریں | `python -m session03.benchmark_oss_models` | `import benchmark_oss_models` (یا نیا ایکسپورٹر اسکرپٹ) | یکساں میٹرکس کے لیے اسکرپٹ کو ترجیح دیں |
| روکیں / ماڈل اَن لوڈ کریں | `foundry model unload <alias>` | (دستیاب نہیں — سروس کا / عمل دوبارہ شروع کریں) | عموماً ورکشاپ کے طریقۂ کار میں اس کی ضرورت نہیں ہوتی |
| ٹوکن کا استعمال حاصل کریں | (آؤٹ پٹ دیکھیں) | `resp.usage.total_tokens` | اگر بیک اینڈ استعمال کا آبجیکٹ واپس کرے تو یہ فراہم کیا جاتا ہے |

## پیمائش کو Markdown میں ایکسپورٹ کریں

اسکرپٹ استعمال کریں `Workshop/scripts/export_benchmark_markdown.py` نئی پیمائش چلانے کے لیے (اسی منطق کے ساتھ جیسے `samples/session03/benchmark_oss_models.py`) اور GitHub کے لیے موزوں Markdown جدول کے ساتھ خام JSON بھی تیار کریں۔

### مثال

```powershell
python Workshop\scripts\export_benchmark_markdown.py --models "qwen2.5-0.5b,mistral-7b-v0.2" --prompt "Explain retrieval augmented generation briefly." --rounds 3 --output benchmark_report.md
```

تیار کردہ فائلیں:
| فائل | مواد |
|------|----------|
| `benchmark_report.md` | Markdown جدول + تشریح کے اشارے |
| `benchmark_report.json` | خام میٹرکس کی صف (فرق معلوم کرنے کے لیے / رجحان کی نگرانی) |

متعین کریں `BENCH_STREAM=1` ماحول میں، تاکہ معاونت موجود ہونے کی صورت میں پہلے ٹوکن تک کی تاخیر شامل ہو۔

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->