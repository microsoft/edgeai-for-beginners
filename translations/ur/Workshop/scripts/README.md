# ورکشاپ اسکرپٹس

اس ڈائریکٹری میں ورکشاپ کے مواد کا معیار اور یکسانیت برقرار رکھنے کے لیے استعمال ہونے والی خودکار کاری اور معاون اسکرپٹس موجود ہیں۔

## فہرستِ مضامین

| فائل | مقصد |
|------|---------|
| `lint_markdown_cli.py` | Markdown کوڈ فینسز میں فرسودہ Foundry Local CLI کمانڈ پیٹرنز کی جانچ کرتا ہے۔ |
| `export_benchmark_markdown.py` | متعدد ماڈلز کی تاخیر کا بینچ مارک چلاتا ہے اور Markdown + JSON رپورٹس تیار کرتا ہے۔ |

## 1. Markdown CLI پیٹرن لِنٹر

`lint_markdown_cli.py` تمام غیر ترجمہ شدہ `.md` فائلوں میں ممنوعہ Foundry Local CLI پیٹرنز تلاش کرتا ہے **فینس شدہ کوڈ بلاکس کے اندر** (``` ... ```)۔ تاریخی سیاق و سباق کے لیے وضاحتی نثر میں فرسودہ کمانڈز کا ذکر کیا جا سکتا ہے۔

### فرسودہ پیٹرنز (کوڈ فینسز کے اندر ممنوع)

لِنٹر فرسودہ CLI پیٹرنز کو روکتا ہے۔ اس کے بجائے جدید متبادل استعمال کریں۔

### مطلوبہ متبادلات
| فرسودہ | اس کے بجائے استعمال کریں |
|------------|-------------|
| `foundry model chat <a> "..."` | `foundry complete <a> "..."` |
| `foundry model list` | `foundry model list` |
| `foundry cache list` | `foundry cache list` |
| `foundry model stats` | بینچ مارک اسکرپٹ + سسٹم ٹولز (`Task Manager`, `nvidia-smi`) |
| `foundry model benchmark` | `samples/session03/benchmark_oss_models.py` |
| `foundry model list` | `foundry model list` |

### ایگزٹ کوڈز
| کوڈ | مطلب |
|------|---------|
| 0 | کوئی خلاف ورزی نہیں ملی |
| 1 | ایک یا زیادہ فرسودہ پیٹرنز ملے |

### مقامی طور پر چلانا
ریپوزٹری کی جڑ سے (تجویز کردہ):

Windows (PowerShell):
```powershell
python Workshop\scripts\lint_markdown_cli.py --verbose
```

macOS / Linux:
```bash
python Workshop/scripts/lint_markdown_cli.py --verbose
```

### پری کمیٹ ہُک (اختیاری)
```bash
echo "python Workshop/scripts/lint_markdown_cli.py" > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```
یہ ایسی کمیٹس کو روکتا ہے جن میں فرسودہ پیٹرنز شامل ہوں۔

### CI انضمام
ایک GitHub Action ورک فلو (`.github/workflows/markdown-cli-lint.yml`) ہر push اور pull request پر لِنٹر چلاتا ہے `main` اور `Reactor` برانچوں پر۔ ضم کرنے سے پہلے ناکام جابز کو درست کرنا ضروری ہے۔

### نئے فرسودہ پیٹرنز شامل کرنا
1. کھولیں `lint_markdown_cli.py`.
2. ایک tuple شامل کریں `(regex, suggestion)` فہرست میں `DEPRECATED` مناسب جگہوں پر raw string استعمال کریں اور `\b` لفظ کی حدود شامل کریں۔
3. پتہ لگانے کی تصدیق کے لیے لِنٹر مقامی طور پر چلائیں۔
4. کمیٹ اور push کریں؛ CI نئے اصول کو نافذ کرے گا۔

شامل کرنے کی مثال:
```python
DEPRECATED.append((r"\\bfoundry\\s+experimental\\s+foo\\b", "Remove experimental foo usage"))
```

### وضاحتی تذکروں کی اجازت
چونکہ صرف فینس شدہ کوڈ بلاکس پر پابندی لاگو ہوتی ہے، اس لیے آپ بیانیہ متن میں فرسودہ کمانڈز کو بلا خطر بیان کر سکتے ہیں۔ اگر آپ *ضروری ہو* کہ تقابل کے لیے انہیں فینس کے اندر دکھائیں، تو ایسا فینس شدہ بلاک شامل کریں **بغیر** تین backticks کے (مثلاً، انڈینٹ یا اقتباس کے ذریعے) یا انہیں فرضی شکل میں لکھیں۔

### مخصوص فائلوں کو چھوڑنا (اعلیٰ درجے کا)
اگر ضرورت ہو تو، ڈرافٹ بناتے وقت پرانی مثالوں کو ریپوزٹری سے باہر کسی الگ فائل میں رکھیں یا مختلف ایکسٹینشن کے ساتھ نام دیں۔ ترجمہ شدہ نقول کے لیے دانستہ استثنا خودکار ہیں (ایسے paths جن میں `translations`).

### مسائل کا حل
| مسئلہ | وجہ | حل |
|-------|-------|-----------|
| لِنٹر آپ کی اپ ڈیٹ کردہ لائن کو نشان زد کرتا ہے | Regex بہت وسیع ہے | اضافی لفظی حد کے ساتھ پیٹرن کو محدود کریں (`\b`) یا anchors استعمال کریں |
| CI ناکام ہوتا ہے مگر مقامی طور پر کامیاب ہے | Python کا مختلف ورژن یا غیر کمیٹ شدہ تبدیلیاں | مقامی طور پر دوبارہ چلائیں، یقینی بنائیں کہ ورکنگ ٹری صاف ہے، اور ورک فلو کا Python ورژن دیکھیں (3.11) |
| عارضی طور پر بائی پاس کرنا ہے | ہنگامی ہاٹ فکس | فوراً درستگی لاگو کریں؛ عارضی برانچ استعمال کرنے اور بعد میں PR بھیجنے پر غور کریں (بائی پاس سوئچز شامل کرنے سے گریز کریں) |

### جواز
دستاویزات کو *موجودہ* مستحکم CLI سطح کے مطابق رکھنے سے ورکشاپ میں رکاوٹیں کم ہوتی ہیں، سیکھنے والوں کی الجھن سے بچا جاتا ہے، اور بدلتے رہنے والے CLI ذیلی کمانڈز کے بجائے برقرار رکھے گئے Python اسکرپٹس کے ذریعے کارکردگی کی پیمائش مرکزی حیثیت اختیار کرتی ہے۔

---
ورکشاپ کے معیار کے ٹول چین کے حصے کے طور پر برقرار رکھا جاتا ہے۔ بہتریوں کے لیے (مثلاً، خودکار اصلاح کی تجاویز یا HTML رپورٹ تیار کرنا)، کوئی مسئلہ کھولیں یا PR جمع کرائیں۔

## 2. نمونوں کی توثیق کا اسکرپٹ

`validate_samples.py` تمام Python نمونہ فائلوں میں نحو، imports، اور بہترین طریقوں کی پابندی کی توثیق کرتا ہے۔

### استعمال
```bash
# Validate all samples
python scripts/validate_samples.py

# Validate specific session
python scripts/validate_samples.py --session 01

# Verbose mode (includes best practice warnings)
python scripts/validate_samples.py --verbose

# Summary only
python scripts/validate_samples.py --summary
```

### یہ کیا جانچتا ہے
- ✅ Python نحو کی درستگی
- ✅ مطلوبہ imports موجود ہیں
- ✅ خرابی سے نمٹنے کا نفاذ (تفصیلی موڈ)
- ✅ Type hints کا استعمال (تفصیلی موڈ)
- ✅ فنکشن کی docstrings (تفصیلی موڈ)
- ✅ SDK کے حوالے کے لنکس (تفصیلی موڈ)

### ماحولیاتی متغیرات
- `SKIP_IMPORT_CHECK=1` - import کی توثیق چھوڑیں
- `SKIP_SYNTAX_CHECK=1` - نحو کی توثیق چھوڑیں

### ایگزٹ کوڈز
- `0` - تمام نمونوں کی توثیق کامیاب
- `1` - ایک یا زیادہ نمونوں کی توثیق ناکام

## 3. نمونوں کا ٹیسٹ رنر

`test_samples.py` تمام نمونوں پر اسموک ٹیسٹ چلاتا ہے تاکہ تصدیق ہو کہ وہ غلطیوں کے بغیر چلتے ہیں۔

### استعمال
```bash
# Test all samples
python scripts/test_samples.py

# Test specific session
python scripts/test_samples.py --session 01

# Quick mode (shorter timeouts)
python scripts/test_samples.py --quick

# Verbose mode (show output)
python scripts/test_samples.py --verbose
```

### پیشگی تقاضے
- Foundry Local سروس چل رہی ہو: `foundry server start`
- ماڈلز لوڈ ہوں: `foundry run phi-4-mini`
- انحصار انسٹال ہوں: `pip install -r requirements.txt`

### یہ کیا ٹیسٹ کرتا ہے
- ✅ نمونہ رن ٹائم کی غلطیوں کے بغیر چل سکتا ہے
- ✅ مطلوبہ آؤٹ پٹ تیار ہوتا ہے
- ✅ ناکامی کی صورت میں خرابی سے مناسب طور پر نمٹا جاتا ہے
- ✅ کارکردگی (عمل درآمد کا وقت)

### ماحولیاتی متغیرات
- `FOUNDRY_LOCAL_ALIAS=phi-4-mini` - ٹیسٹنگ کے لیے استعمال ہونے والا ماڈل
- `TEST_TIMEOUT=30` - ہر نمونے کے لیے سیکنڈوں میں ٹائم آؤٹ

### متوقع ناکامیاں
اگر اختیاری انحصار انسٹال نہ ہوں تو کچھ ٹیسٹ ناکام ہو سکتے ہیں (مثلاً، `ragas`, `sentence-transformers`)۔ انسٹال کرنے کے لیے:
```bash
pip install sentence-transformers ragas==0.4.4 datasets
```

### ایگزٹ کوڈز
- `0` - تمام ٹیسٹ کامیاب
- `1` - ایک یا زیادہ ٹیسٹ ناکام

## 4. بینچ مارک Markdown ایکسپورٹر

اسکرپٹ: `export_benchmark_markdown.py`

ماڈلز کے ایک مجموعے کے لیے دوبارہ تیار کی جا سکنے والی کارکردگی کی جدول بناتا ہے۔

### استعمال
```powershell
python Workshop\scripts\export_benchmark_markdown.py --models "qwen2.5-0.5b" --prompt "Explain retrieval augmented generation briefly." --rounds 3 --output benchmark_report.md
```

### آؤٹ پٹس
| فائل | تفصیل |
|------|-------------|
| `benchmark_report.md` | Markdown جدول (avg، p95، tokens/sec، اختیاری first token) |
| `benchmark_report.json` | موازنہ اور سابقہ ریکارڈ کے لیے خام میٹرکس کی array |

### اختیارات
| فلیگ | تفصیل | طے شدہ |
|------|-------------|---------|
| `--models` | کاما سے الگ کیے گئے ماڈل aliases | (ضروری) |
| `--prompt` | ہر راؤنڈ میں استعمال ہونے والا پرامپٹ | (ضروری) |
| `--rounds` | ہر ماڈل کے لیے راؤنڈز | 3 |
| `--output` | Markdown آؤٹ پٹ فائل | `benchmark_report.md` |
| `--json` | JSON آؤٹ پٹ فائل | `benchmark_report.json` |
| `--fail-on-empty` | اگر تمام بینچ مارکس ناکام ہوں تو نان زیرو ایگزٹ | بند |

ماحولیاتی متغیر `BENCH_STREAM=1` first token کی تاخیر کی پیمائش شامل کرتا ہے۔

### نوٹس
- دوبارہ استعمال کرتا ہے `workshop_utils` تاکہ ماڈل کی یکساں تیاری اور کیشنگ ممکن ہو۔
- اگر کسی دوسری ورکنگ ڈائریکٹری سے چلایا جائے تو اسکرپٹ، تلاش کے لیے path کے متبادل طریقے استعمال کرتے ہوئے، ڈھونڈنے کی کوشش کرتا ہے `workshop_utils`.
- GPU کا موازنہ کرنے کے لیے: ایک بار چلائیں، CLI config کے ذریعے ایکسلریشن فعال کریں، دوبارہ چلائیں اور JSON کا موازنہ کریں۔

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->