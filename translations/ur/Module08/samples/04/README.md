# نمونہ 04: Chainlit کے ساتھ پروڈکشن چیٹ ایپلی کیشنز

یہ جامع نمونہ Microsoft Foundry Local استعمال کرتے ہوئے پروڈکشن کے لیے تیار چیٹ ایپلی کیشنز بنانے کے متعدد طریقے دکھاتا ہے، جن میں جدید ویب انٹرفیس، اسٹریم ہونے والے جوابات اور جدید ترین براؤزر ٹیکنالوجیز شامل ہیں۔

## اس میں کیا شامل ہے

- **🚀 Chainlit چیٹ ایپ** (`app.py`): اسٹریم ہونے والے جوابات کے ساتھ پروڈکشن کے لیے تیار چیٹ ایپلی کیشن
- **🌐 WebGPU ڈیمو** (`webgpu-demo/`): ہارڈویئر ایکسلریشن کے ساتھ براؤزر پر مبنی AI استنباط
- **🎨 Open WebUI انٹیگریشن** (`open-webui-guide.md`): ChatGPT جیسا پیشہ ورانہ انٹرفیس
- **📚 تعلیمی نوٹ بک** (`chainlit_app.ipynb`): انٹرایکٹو تعلیمی مواد

## فوری آغاز

### 1. Chainlit چیٹ ایپلی کیشن

```cmd
# Navigate to Module08 directory
cd Module08

# Start your model
foundry run phi-4-mini

# Run Chainlit app (using port 8080 to avoid conflicts)
chainlit run samples\04\app.py -w --port 8080
```

یہاں کھلتا ہے: `http://localhost:8080`

### 2. WebGPU براؤزر ڈیمو

```cmd
# Navigate to WebGPU demo
cd Module08\samples\04\webgpu-demo

# Serve the demo
python -m http.server 5173
```

یہاں کھلتا ہے: `http://localhost:5173`

### 3. Open WebUI سیٹ اپ

```cmd
# Run Open WebUI with Docker
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

یہاں کھلتا ہے: `http://localhost:3000`

## آرکیٹیکچر کے نمونے

### لوکل یا کلاؤڈ کے انتخاب کا فیصلہ جاتی جدول

| صورتحال | تجویز | وجہ |
|----------|----------------|--------|
| **رازداری سے حساس ڈیٹا** | 🏠 لوکل (Foundry) | ڈیٹا کبھی بھی ڈیوائس سے باہر نہیں جاتا |
| **پیچیدہ استدلال** | ☁️ کلاؤڈ (Azure OpenAI) | زیادہ بڑے ماڈلز تک رسائی |
| **حقیقی وقت کی چیٹ** | 🏠 لوکل (Foundry) | کم تاخیر، تیز تر جوابات |
| **دستاویزات کا تجزیہ** | 🔄 ہائبرڈ | استخراج کے لیے لوکل، تجزیے کے لیے کلاؤڈ |
| **کوڈ کی تیاری** | 🏠 لوکل (Foundry) | رازداری + مخصوص ماڈلز |
| **تحقیقی کام** | ☁️ کلاؤڈ (Azure OpenAI) | وسیع علمی ذخیرے کی ضرورت |

### ٹیکنالوجی کا موازنہ

| ٹیکنالوجی | استعمال کی صورت | فوائد | نقصانات |
|------------|----------|------|------|
| **Chainlit** | Python ڈویلپرز، تیز رفتار پروٹوٹائپنگ | آسان سیٹ اپ، اسٹریم کرنے کی معاونت | صرف Python |
| **WebGPU** | زیادہ سے زیادہ رازداری، آف لائن حالات | براؤزر میں مقامی، سرور کی ضرورت نہیں | محدود ماڈل سائز |
| **Open WebUI** | پروڈکشن تعیناتی، ٹیمیں | پیشہ ورانہ UI، صارفین کا انتظام | Docker درکار ہے |

## ضروریات

- **Foundry Local**: انسٹال اور چل رہا ہو ([ڈاؤن لوڈ کریں](https://aka.ms/foundry-local-installer))
- **Python**: ورچوئل ماحول کے ساتھ 3.11 سے 3.13
- **Chainlit**: 2.12.0، یہاں سے انسٹال کریں `Module08/requirements.txt`
- **ماڈل**: ایک مطابقت پذیر لوکل ماڈل، مثلاً `qwen3-0.6b`
- **براؤزر**: Chrome/ڈیموز کے لیے WebGPU معاونت کے ساتھ Edge
- **Docker**: Open WebUI کے لیے (اختیاری)

## انسٹالیشن اور سیٹ اپ

### 1. Python ماحول کا سیٹ اپ

```cmd
# Navigate to Module08 directory
cd Module08

# Create and activate virtual environment
py -m venv .venv
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Foundry Local کا سیٹ اپ

```cmd
# Verify Foundry Local installation
foundry --version

# Start the service
foundry server start

# Load a model
foundry run phi-4-mini

# Verify model is running
foundry status
```

## نمونہ ایپلی کیشنز

### Chainlit چیٹ ایپلی کیشن

**خصوصیات:**
- 🚀 **حقیقی وقت میں اسٹریم کرنا**: ٹوکن بنتے ہی ظاہر ہوتے ہیں
- 🛡️ **مضبوط خرابی کا انتظام**: خرابی کی صورت میں خوش اسلوبی سے کام جاری رکھنا اور بحالی
- 🎨 **جدید UI**: باکس سے باہر پیشہ ورانہ چیٹ انٹرفیس
- 🔧 **لچکدار کنفیگریشن**: ماحولیاتی متغیرات اور خودکار شناخت
- 📱 **مختلف اسکرینوں کے لیے موزوں ڈیزائن**: ڈیسک ٹاپ اور موبائل ڈیوائسز پر کام کرتا ہے

**فوری آغاز:**
```cmd
# Run with default settings (recommended)
chainlit run samples\04\app.py -w --port 8080

# Use specific model
set MODEL=qwen2.5-7b
chainlit run samples\04\app.py -w --port 8080

# Manual endpoint configuration
set BASE_URL=http://localhost:<port>
set API_KEY=your-api-key
chainlit run samples\04\app.py -w --port 8080
```

### WebGPU براؤزر ڈیمو

**خصوصیات:**
- 🌐 **براؤزر میں مقامی AI**: سرور کی ضرورت نہیں، مکمل طور پر براؤزر میں چلتا ہے
- ⚡ **WebGPU ایکسلریشن**: دستیابی پر ہارڈویئر ایکسلریشن
- 🔒 **زیادہ سے زیادہ رازداری**: کوئی ڈیٹا کبھی بھی آپ کی ڈیوائس سے باہر نہیں جاتا
- 🎯 **انسٹالیشن کی ضرورت نہیں**: کسی بھی مطابقت پذیر براؤزر میں کام کرتا ہے
- 🔄 **متبادل پر منتقلی**: اگر WebGPU دستیاب نہ ہو تو CPU پر منتقل ہو جاتا ہے

**چلانا:**
```cmd
cd samples\04\webgpu-demo
python -m http.server 5173
# Open http://localhost:5173
```

### Open WebUI انٹیگریشن

**خصوصیات:**
- 🎨 **ChatGPT جیسا انٹرفیس**: پیشہ ورانہ، مانوس UI
- 👥 **متعدد صارفین کی معاونت**: صارف اکاؤنٹس اور گفتگو کی تاریخ
- 📁 **فائلوں کی پروسیسنگ**: دستاویزات اپ لوڈ اور ان کا تجزیہ کریں
- 🔄 **ماڈل تبدیل کرنا**: مختلف ماڈلز کے درمیان آسانی سے سوئچ کریں
- 🐳 **Docker پر تعیناتی**: پروڈکشن کے لیے تیار کنٹینر پر مبنی سیٹ اپ

**فوری سیٹ اپ:**
```cmd
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## کنفیگریشن کا حوالہ

### ماحولیاتی متغیرات

| متغیر | تفصیل | طے شدہ قدر | مثال |
|----------|-------------|---------|----------|
| `MODEL` | استعمال کرنے کے لیے ماڈل کا عرف | `phi-4-mini` | `qwen2.5-7b` |
| `BASE_URL` | Foundry Local کا اینڈپوائنٹ | خودکار طور پر شناخت کیا گیا | `http://localhost:<port>` |
| `API_KEY` | API کلید (لوکل استعمال کے لیے اختیاری) | `""` | `your-api-key` |

## مسائل کا ازالہ

### عام مسائل

**Chainlit ایپلی کیشن:**

1. **سروس دستیاب نہیں:**
   ```cmd
   # Check Foundry Local status
   foundry server status
   foundry status
   
   # Validate API endpoint; replace <port> with the value from `foundry server status`.
   curl http://localhost:<port>/v1/models
   ```

2. **پورٹ میں تصادم:**
   ```cmd
   # Check what's using port 8080
   netstat -ano | findstr :8080
   
   # Use different port if needed
   chainlit run samples\04\app.py -w --port 3000
   ```

3. **Python ماحول کے مسائل:**
   ```cmd
   # Verify correct interpreter in VS Code
   # Ctrl+Shift+P → Python: Select Interpreter
   # Choose: Module08/.venv/Scripts/python.exe
   
   # Reinstall dependencies
   pip install -r requirements.txt
   ```

**WebGPU ڈیمو:**

1. **WebGPU معاونت یافتہ نہیں:**
   - Chrome کو اپ ڈیٹ کریں/Edge 113+
   - WebGPU فعال کریں: `chrome://flags/#enable-unsafe-webgpu`
   - GPU کی حالت دیکھیں: `chrome://gpu`
   - ڈیمو خودکار طور پر CPU پر منتقل ہو جائے گا

2. **ماڈل لوڈ کرنے میں خرابیاں:**
   - ماڈل ڈاؤن لوڈ کرنے کے لیے انٹرنیٹ کنکشن یقینی بنائیں
   - CORS کی خرابیوں کے لیے براؤزر کنسول دیکھیں
   - تصدیق کریں کہ آپ HTTP کے ذریعے پیش کر رہے ہیں (file: نہیں//)

**Open WebUI:**

1. **کنکشن مسترد کر دیا گیا:**
   ```cmd
   # Check Docker is running
   docker --version
   
   # Check container status
   docker ps | findstr open-webui
   
   # View container logs
   docker logs open-webui
   ```

2. **ماڈلز ظاہر نہیں ہو رہے:**
   ```cmd
   # Verify Foundry Local endpoint
   curl http://localhost:<port>/v1/models
   
   # Restart Open WebUI
   docker restart open-webui
   ```

### تصدیق کی فہرست

```cmd
# ✅ 1. Foundry Local Setup
foundry --version                    # Should show version
foundry server status               # Should show "running"
foundry model list                   # Should show loaded models
curl http://localhost:<port>/v1/models  # Should return JSON

# ✅ 2. Python Environment  
python --version                     # Should be 3.10+
pip list | findstr chainlit         # Should show chainlit package
pip list | findstr openai           # Should show openai package

# ✅ 3. Application Testing
chainlit run samples\04\app.py -w --port 8080  # Should open browser
# Test WebGPU demo at localhost:5173
# Test Open WebUI at localhost:3000
```

## اعلیٰ درجے کا استعمال

### کارکردگی کی بہتری

**Chainlit:**
- محسوس ہونے والی کارکردگی بہتر بنانے کے لیے اسٹریم استعمال کریں
- زیادہ ہم وقتی کنکشنز کے لیے کنکشن پولنگ نافذ کریں
- بار بار کی جانے والی درخواستوں کے لیے ماڈل کے جوابات کیش کریں
- گفتگو کی بڑی تاریخ کے ساتھ میموری کے استعمال پر نظر رکھیں

**WebGPU:**
- زیادہ سے زیادہ رازداری اور رفتار کے لیے WebGPU استعمال کریں
- چھوٹے ماڈلز کے لیے ماڈل کوانٹائزیشن نافذ کریں
- پس منظر میں پروسیسنگ کے لیے Web Workers استعمال کریں
- مرتب شدہ ماڈلز کو براؤزر اسٹوریج میں کیش کریں

**Open WebUI:**
- گفتگو کی تاریخ کے لیے مستقل والیوم استعمال کریں
- Docker کنٹینر کے لیے وسائل کی حدود کنفیگر کریں
- صارف کے ڈیٹا کے لیے بیک اپ کی حکمتِ عملیاں نافذ کریں
- SSL ختم کرنے کے لیے ریورس پراکسی سیٹ اپ کریں

### انٹیگریشن کے نمونے

**ہائبرڈ لوکل/کلاؤڈ:**
```python
# Route based on complexity and privacy requirements
async def intelligent_routing(prompt: str, metadata: dict):
    if metadata.get("contains_pii"):
        return await foundry_local_completion(prompt)  # Privacy-sensitive
    elif len(prompt.split()) > 200:
        return await azure_openai_completion(prompt)   # Complex reasoning
    else:
        return await foundry_local_completion(prompt)  # Default local
```

**ملٹی موڈل پائپ لائن:**
```python
# Combine different AI capabilities
async def analyze_document(file_path: str):
    # 1. OCR with WebGPU (browser-based)
    text = await webgpu_ocr(file_path)
    
    # 2. Analysis with Foundry Local (private)
    summary = await foundry_local_analyze(text)
    
    # 3. Enhancement with cloud (if needed)
    if summary.confidence < 0.8:
        summary = await azure_openai_enhance(summary)
    
    return summary
```

## پروڈکشن تعیناتی

### سیکیورٹی سے متعلق امور

- **API کلیدیں**: ماحولیاتی متغیرات استعمال کریں، کبھی بھی کوڈ میں براہِ راست نہ لکھیں
- **نیٹ ورک**: پروڈکشن میں HTTPS استعمال کریں، ٹیم کی رسائی کے لیے VPN پر غور کریں
- **رسائی کا کنٹرول**: Open WebUI کے لیے توثیق نافذ کریں
- **ڈیٹا کی رازداری**: جانچیں کہ کون سا ڈیٹا لوکل رہتا ہے اور کون سا کلاؤڈ پر جاتا ہے
- **اپ ڈیٹس**: Foundry Local اور کنٹینرز کو اپ ڈیٹ رکھیں

### نگرانی اور دیکھ بھال

- **صحت کی جانچ**: اینڈپوائنٹ کی نگرانی نافذ کریں
- **لاگنگ**: تمام اجزا کے لاگز کو مرکزی طور پر جمع کریں
- **میٹرکس**: جوابی وقت، خرابیوں کی شرح اور وسائل کے استعمال کا سراغ رکھیں
- **بیک اپ**: گفتگو کے ڈیٹا اور کنفیگریشنز کا باقاعدہ بیک اپ

## حوالہ جات اور وسائل

### دستاویزات
- [Chainlit کی دستاویزات](https://docs.chainlit.io/) - فریم ورک کی مکمل رہنمائی
- [Foundry Local کی دستاویزات](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) - Microsoft کی سرکاری دستاویزات
- [ONNX Runtime Web](https://onnxruntime.ai/docs/get-started/with-javascript/web.html) - WebGPU انٹیگریشن
- [Open WebUI کی دستاویزات](https://docs.openwebui.com/) - اعلیٰ درجے کی کنفیگریشن

### نمونہ فائلیں
- [`app.py`](../../../../../Module08/samples/04/app.py) - پروڈکشن Chainlit ایپلی کیشن
- [`chainlit_app.ipynb`](./chainlit_app.ipynb) - تعلیمی نوٹ بک
- [`webgpu-demo/`](../../../../../Module08/samples/04/webgpu-demo) - براؤزر پر مبنی AI استنباط
- [`open-webui-guide.md`](./open-webui-guide.md) - Open WebUI کا مکمل سیٹ اپ

### متعلقہ نمونے
- [سیشن 4 کی دستاویزات](../../04.CuttingEdgeModels.md) - سیشن کی مکمل رہنمائی
- [Foundry Local کے نمونے](https://github.com/microsoft/foundry-local/tree/main/samples) - سرکاری نمونے

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->