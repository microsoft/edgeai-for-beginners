# Windows اور Mac پر Foundry Local

یہ رہنما آپ کو Windows اور Mac پر Microsoft Foundry Local انسٹال کرنے، چلانے اور اس کے ساتھ انضمام کرنے میں مدد دیتا ہے۔ تمام مراحل اور کمانڈز کی Microsoft Learn دستاویزات کے مطابق توثیق کی گئی ہے۔

- شروع کریں: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- آرکیٹیکچر: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- CLI حوالہ: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- SDKs کے ساتھ انضمام: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- HF ماڈلز مرتب کریں (اپنا ماڈل لائیں): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models
- Windows AI: مقامی بمقابلہ کلاؤڈ: https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers

## 1) انسٹال کریں / Windows پر اپ گریڈ کریں

- انسٹال کریں:
```cmd
winget install Microsoft.FoundryLocal
```
- اپ گریڈ کریں:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```
- ورژن چیک کریں:
```cmd
foundry --version
```
     
**انسٹال کریں / Mac**

**macOS**: 
ٹرمینل کھولیں اور درج ذیل کمانڈ چلائیں:
```bash
   brew tap microsoft/foundrylocal
   brew install foundrylocal
```

## 2) CLI کی بنیادی باتیں (تین زمرے)

- ماڈل:
```cmd
foundry model --help
foundry model list
foundry run qwen3-0.6b
```
- سروس:
```cmd
foundry server --help
foundry server status
foundry status
```
- کیش:
```cmd
foundry cache --help
foundry cache list
```

نوٹس:
- سروس OpenAI کے ساتھ مطابقت رکھنے والا REST API فراہم کرتی ہے۔ اینڈپوائنٹ پورٹ متحرک طور پر مختص ہوتا ہے؛ اسے دریافت کرنے کے لیے `foundry server status` استعمال کریں۔
- سہولت کے لیے SDKs استعمال کریں؛ جہاں معاونت دستیاب ہو، وہ خودکار طور پر اینڈپوائنٹ دریافت کرتے ہیں۔
- Windows کے لیے Foundry Local v2.5.0 میں، small-chat عرف `qwen3-0.6b` میں تبدیل ہوتا ہے `qwen3-0.6b-generic-cpu:4`. CLI کے ساتھ عرف اور OpenAI کے ساتھ مطابقت رکھنے والی درخواستوں میں تبدیل شدہ variant ID استعمال کریں۔ کیٹلاگ کے اندراجات اور قابلِ استعمال variants کا انحصار ڈیوائس، ہارڈویئر اور کیٹلاگ کی دستیابی پر ہوتا ہے؛ ہدف مشین پر `foundry model list` دیکھیں۔
- ملاحظہ کریں [Foundry Local v2.5.0 کے ریلیز نوٹس](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0), [v2.5.0 SDK کی فوری رہنما کتابیں](https://github.com/microsoft/foundry-local/blob/releases/rel-2.5.0/README.md)، اور [SDK کا موجودہ حوالہ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current).

## 3) مقامی اینڈپوائنٹ دریافت کریں (متحرک پورٹ)

Foundry Local ہر بار سروس شروع ہونے پر ایک متحرک پورٹ مختص کرتا ہے:
```cmd
foundry server status
```
رپورٹ کردہ `http://localhost:<PORT>` کو اپنے `base_url` کے طور پر، OpenAI کے ساتھ مطابقت رکھنے والے راستوں کے ساتھ استعمال کریں (مثلاً، `/v1/chat/completions`).

## 4) OpenAI Python SDK کے ذریعے فوری آزمائش

```cmd
set BASE_URL=http://localhost:PORT
python - <<PY
from openai import OpenAI
client = OpenAI(base_url="%BASE_URL%/v1", api_key="")
resp = client.chat.completions.create(
    model="qwen3-0.6b-generic-cpu:4",
    messages=[{"role":"user","content":"Say hello from Foundry Local."}],
    max_tokens=64,
)
print(resp.choices[0].message.content)
PY
```
حوالہ جات:
- SDK انضمام: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

## 5) اپنا ماڈل لائیں (Olive کے ساتھ مرتب کریں)

اگر آپ کو ایسا ماڈل درکار ہے جو کیٹلاگ میں موجود نہیں، تو Olive استعمال کرتے ہوئے اسے Foundry Local کے لیے ONNX میں مرتب کریں۔

اعلیٰ سطحی طریقۂ کار (مراحل کے لیے دستاویزات دیکھیں):
```cmd
foundry cache cd models
foundry cache list
foundry run qwen3-0.6b
```
دستاویزات:
- اپنا ماڈل لانے کی تالیف: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## 6) مسائل کا ازالہ

- سروس کی حالت اور لاگز چیک کریں:
```cmd
foundry server status
foundry status
```
- کیش صاف کریں یا اسے منتقل کریں:
```cmd
foundry cache list
foundry cache remove <model>
foundry cache cd <path>
```
- تازہ ترین پیش نظارہ ورژن پر اپ ڈیٹ کریں:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```

## 7) Windows کے ڈویلپر تجربے سے متعلق

- Windows میں مقامی بمقابلہ کلاؤڈ AI کے انتخاب، بشمول Foundry Local اور Windows ML:
  https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers
- Foundry Local کے ساتھ VS Code AI Toolkit (استعمال کریں `foundry server status` چیٹ اینڈپوائنٹ URL حاصل کرنے کے لیے):
  https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture#key-components

[اگلا Windows ڈویلپر](./windowdeveloper.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->