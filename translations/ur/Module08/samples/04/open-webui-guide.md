# Open WebUI اور Foundry Local انضمام کی رہنما کتاب

یہ رہنما بتاتی ہے کہ مقامی AI ماڈلز سے چلنے والا پیشہ ورانہ ChatGPT جیسا انٹرفیس بنانے کے لیے Open WebUI کو Microsoft Foundry Local سے کیسے منسلک کیا جائے۔

## جائزہ

Open WebUI ایک جدید اور صارف دوست چیٹ انٹرفیس فراہم کرتا ہے جو کسی بھی OpenAI سے مطابقت رکھنے والی API سے منسلک ہو سکتا ہے۔ اسے Foundry Local سے منسلک کرنے پر آپ کو یہ سہولتیں ملتی ہیں:

- **پیشہ ورانہ انٹرفیس**: جدید ڈیزائن کے ساتھ ChatGPT جیسا انٹرفیس
- **مقامی رازداری**: تمام کارروائی آپ کے آلے پر ہوتی ہے
- **ماڈل تبدیل کرنا**: مختلف مقامی ماڈلز کے درمیان آسانی سے تبدیلی
- **گفتگو کی سرگزشت**: محفوظ چیٹ سرگزشت اور سیاق و سباق
- **فائلیں اپ لوڈ کرنا**: دستاویزات کے تجزیے اور فائلوں پر کارروائی کی سہولتیں
- **حسبِ ضرورت شخصیات**: سسٹم پرامپٹس اور کردار کی تخصیص

## ضروریات

### درکار سافٹ ویئر

```cmd
# Verify Foundry Local installation
foundry --version

# Verify Docker installation
docker --version

# Start Foundry Local service
foundry server start
```

### ماڈل لوڈ کریں

```cmd
# List available models
foundry model ls

# Load your preferred model
foundry run qwen3-0.6b

# Verify model is running
foundry model ls
```

## فوری سیٹ اپ (تجویز کردہ)

### مرحلہ 1: Docker کے ساتھ Open WebUI چلائیں

```cmd
# Pull the latest Open WebUI image
docker pull ghcr.io/open-webui/open-webui:main

# Run Open WebUI connected to Foundry Local
docker run -d \
  --name open-webui \
  -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  -v open-webui-data:/app/backend/data \
  ghcr.io/open-webui/open-webui:main
```

**Windows PowerShell:**
```powershell
docker run -d `
  --name open-webui `
  -p 3000:8080 `
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 `
  -e OPENAI_API_KEY=foundry-local-key `
  -v open-webui-data:/app/backend/data `
  ghcr.io/open-webui/open-webui:main
```

### مرحلہ 2: ابتدائی سیٹ اپ

1. **براؤزر کھولیں**: اس پتے پر جائیں `http://localhost:3000`
2. **اکاؤنٹ بنائیں**: ایڈمن صارف کا اکاؤنٹ ترتیب دیں (پہلا صارف ایڈمن بن جاتا ہے)
3. **کنکشن کی تصدیق کریں**: ماڈلز خود بخود ڈراپ ڈاؤن فہرست میں ظاہر ہونے چاہئیں

### مرحلہ 3: کنکشن کی جانچ کریں

1. ڈراپ ڈاؤن فہرست سے اپنا ماڈل منتخب کریں (مثلاً، "qwen3-0.6b")
2. آزمائشی پیغام لکھیں: "ہیلو! کیا آپ اپنا تعارف کرا سکتے ہیں؟"
3. آپ کو اپنے مقامی ماڈل کا جواب سلسلہ وار موصول ہوتا دکھائی دینا چاہیے

## اعلیٰ درجے کی ترتیب

### ماحولیاتی متغیرات

| متغیر | مقصد | طے شدہ قدر | مثال |
|----------|---------|---------|----------|
| `OPENAI_API_BASE_URL` | Foundry Local کا اینڈپوائنٹ | - | `http://host.docker.internal:<port>/v1` |
| `OPENAI_API_KEY` | API کلید (درکار ہے، لیکن مقامی طور پر استعمال نہیں ہوتی) | - | `foundry-local-key` |
| `WEBUI_SECRET_KEY` | سیشن کی خفیہ کاری کی کلید | خودکار طور پر تیار کردہ | `your-secret-key` |
| `ENABLE_SIGNUP` | نئے صارفین کی رجسٹریشن کی اجازت دیں | `True` | `False` |

### دستی ترتیب (متبادل)

اگر ماحولیاتی متغیرات کام نہ کریں تو دستی طور پر ترتیب دیں:

1. **ترتیبات کھولیں**: ترتیبات پر کلک کریں (گیئر کا آئیکن)
2. **Connections پر جائیں**: Settings → Connections → OpenAI
3. **API کی تفصیلات درج کریں**:
   - API کا بنیادی URL: `http://host.docker.internal:<port>/v1`
   - API کلید: `foundry-local-key` (کوئی بھی قدر کام کرے گی)
4. **محفوظ کریں اور جانچیں**: "Save" پر کلک کریں، پھر کسی ماڈل کے ساتھ جانچیں

### مستقل ڈیٹا ذخیرہ

گفتگوؤں اور ترتیبات کو محفوظ رکھنے کے لیے:

```cmd
# Windows - Create data directory
mkdir %USERPROFILE%\openwebui-data

# Run with persistent storage
docker run -d \
  --name open-webui \
  -p 3000:8080 \
  -v "%USERPROFILE%\openwebui-data:/app/backend/data" \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## مسائل کا حل

### کنکشن کے مسائل

**مسئلہ**: "کنکشن مسترد ہو گیا" یا ماڈلز لوڈ نہیں ہو رہے

**حل**:
```cmd
# 1. Verify Foundry Local is running
foundry server status
foundry model ls

# 2. Test API endpoint directly
curl http://localhost:<port>/v1/models

# 3. Check Docker container logs
docker logs open-webui

# 4. Restart Open WebUI container
docker restart open-webui
```

### ماڈل ظاہر نہیں ہو رہا

**مسئلہ**: Open WebUI کی ڈراپ ڈاؤن فہرست میں کوئی ماڈل نظر نہیں آتا

**خرابیوں کی جانچ کے مراحل**:
```cmd
# Check if model is loaded in Foundry Local
foundry model ls

# Test API response
curl -X GET http://localhost:<port>/v1/models \
  -H "Content-Type: application/json"

# Use the endpoint and port shown by `foundry server status`.
```

**حل**: یقینی بنائیں کہ ماڈل درست طور پر لوڈ ہوا ہے:
```cmd
# Restart the local server and load the model again
foundry server stop
foundry server start
foundry run qwen3-0.6b

# Wait for model to fully load, then refresh Open WebUI
```

### Docker نیٹ ورک کے مسائل

**مسئلہ**: `host.docker.internal` نام کا پتا نہیں چل رہا

**Windows کا حل**:
```cmd
# Use localhost alternative (may need admin privileges)
docker run -d \
  --name open-webui \
  -p 3000:8080 \
  --add-host=host.docker.internal:host-gateway \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

**متبادل**: اپنے کمپیوٹر کا IP پتا معلوم کریں:
```cmd
ipconfig | findstr IPv4
# Use your actual IP instead of host.docker.internal
# Example: http://<host>:<port>/v1; use the endpoint shown by `foundry server status`.
```

### کارکردگی کے مسائل

**جوابات سست ہیں**:
1. دیکھیں کہ ماڈل GPU ایکسلریشن استعمال کر رہا ہے: `foundry model ls`
2. تصدیق کریں کہ سسٹم کے وسائل کافی ہیں (RAM/GPU میموری)
3. آزمائش کے لیے نسبتاً چھوٹا ماڈل استعمال کرنے پر غور کریں

**میموری کے مسائل**:
```cmd
# Check Docker container memory usage
docker stats open-webui

# Restart Docker if needed
docker restart open-webui
```

## استعمال کی رہنما کتاب

### بنیادی چیٹ

1. **ماڈل منتخب کریں**: ڈراپ ڈاؤن فہرست سے منتخب کریں (اس میں Foundry Local کے ماڈلز دکھائی دیتے ہیں)
2. **پیغام لکھیں**: نیچے موجود متنی خانے میں لکھیں
3. **بھیجیں**: Enter دبائیں یا Send بٹن پر کلک کریں
4. **جواب دیکھیں**: جواب کو حقیقی وقت میں سلسلہ وار آتے دیکھیں

### اعلیٰ درجے کی خصوصیات

**فائل اپ لوڈ**:
1. پیپر کلپ کے آئیکن پر کلک کریں
2. دستاویز اپ لوڈ کریں (PDF، TXT وغیرہ)
3. مواد کے بارے میں سوالات پوچھیں
4. ماڈل دستاویز کی بنیاد پر تجزیہ کرکے جواب دے گا

**حسبِ ضرورت سسٹم پرامپٹس**:
1. Settings → Personalization
2. حسبِ ضرورت سسٹم پرامپٹ مقرر کریں
3. AI کی مستقل شخصیت بناتا ہے/رویّہ

**گفتگو کا انتظام**:
- **نئی چیٹ**: نئی گفتگو شروع کرنے کے لیے "+" پر کلک کریں
- **چیٹ کی سرگزشت**: سائیڈبار سے پچھلی گفتگوؤں تک رسائی حاصل کریں
- **برآمد کریں**: چیٹ کی سرگزشت متن کی صورت میں ڈاؤن لوڈ کریں/JSON

**ماڈلز کا موازنہ**:
1. ایک ہی Open WebUI کو براؤزر کے متعدد ٹیبز میں کھولیں
2. ہر ٹیب میں مختلف ماڈلز منتخب کریں
3. ایک جیسے پرامپٹس کے جوابات کا موازنہ کریں

### انضمام کے طریقے

**ترقیاتی ورک فلو**:
```cmd
# Terminal 1: Start Foundry Local with development model
foundry run qwen3-0.6b

# Terminal 2: Start Open WebUI for testing
docker run --rm -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=dev-key \
  ghcr.io/open-webui/open-webui:main

# Terminal 3: Test API directly for debugging
curl -X POST http://localhost:<port>/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model":"qwen3-0.6b","messages":[{"role":"user","content":"test"}]}'
```

## پروڈکشن میں تعیناتی

### محفوظ سیٹ اپ

```cmd
# Generate secure secret key
openssl rand -base64 32

# Production deployment with security
docker run -d \
  --name open-webui-prod \
  -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-prod \
  -e WEBUI_SECRET_KEY=your-secure-key-here \
  -e ENABLE_SIGNUP=False \
  -v /path/to/secure/storage:/app/backend/data \
  --restart unless-stopped \
  ghcr.io/open-webui/open-webui:main
```

### متعدد صارفین کا سیٹ اپ

```cmd
# Allow controlled user registration
docker run -d \
  --name open-webui-team \
  -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-team \
  -e ENABLE_SIGNUP=True \
  -e WEBUI_SECRET_KEY=team-secret-key \
  -v team-data:/app/backend/data \
  ghcr.io/open-webui/open-webui:main
```

### نگرانی اور لاگنگ

```cmd
# View real-time logs
docker logs -f open-webui

# Monitor container resources
docker stats open-webui

# Check container health
docker inspect open-webui | grep -i health
```

## صفائی

```cmd
# Stop Open WebUI
docker stop open-webui

# Remove container
docker rm open-webui

# Remove data volume (WARNING: deletes all chats)
docker volume rm open-webui-data

# Remove image
docker rmi ghcr.io/open-webui/open-webui:main
```

## اگلے اقدامات

### بہتری کے لیے تجاویز

1. **حسبِ ضرورت ماڈلز**: اپنے فائن ٹیون کیے ہوئے ماڈلز Foundry Local میں شامل کریں
2. **API انضمام**: Open WebUI فنکشنز کے ذریعے بیرونی APIs سے منسلک ہوں
3. **دستاویزات پر کارروائی**: اعلیٰ درجے کی RAG پائپ لائنز ترتیب دیں
4. **متعدد اقسام کا مواد**: تصاویر کے تجزیے کے لیے ویژن ماڈلز ترتیب دیں

### وسعت دینے سے متعلق امور

- **لوڈ بیلنسنگ**: ریورس پراکسی کے پیچھے Foundry Local کی متعدد انسٹینسز
- **ماڈل کی روٹنگ**: مختلف استعمالات کے لیے مختلف ماڈلز
- **وسائل کا انتظام**: بیک وقت صارفین کے لیے GPU میموری کی بہتری
- **بیک اپ کی حکمتِ عملی**: گفتگو کے ڈیٹا اور ترتیبات کا باقاعدہ بیک اپ

## حوالہ جات

- [Open WebUI کی دستاویزات](https://docs.openwebui.com/)
- [Open WebUI کا GitHub ذخیرہ](https://github.com/open-webui/open-webui)
- [Foundry Local کی دستاویزات](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [Docker کی تنصیب کی رہنما](https://docs.docker.com/get-docker/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->