# سیشن 6 کا نمونہ: ٹولز کے طور پر ماڈلز

یہ نمونہ ایک کم سے کم روٹر اور ٹول رجسٹری نافذ کرتا ہے، جو صارف کے پرامپٹ کی بنیاد پر ایک ماڈل منتخب کرتا ہے اور Foundry Local کے OpenAI-compatible endpoint کو کال کرتا ہے۔

## فائلیں
- `router.py`: سادہ رجسٹری اور ہیورسٹک روٹنگ؛ endpoint کی دریافت اور صحت کی جانچ۔

## چلائیں (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python samples\06\router.py "Explain how local-first AI improves privacy in two sentences."
```

## نوٹس
- روٹر ہر تشکیل شدہ کیٹلاگ ماڈل لوڈ کرتا ہے، اس کی variant ID کا تعین کرتا ہے، اختیاری SDK ویب سروس شروع کرتا ہے، اور انہی IDs کا استعمال کرتے ہوئے درخواستوں کو روٹ کرتا ہے۔
- ماحولیاتی متغیرات کے ذریعے ترتیب دیں:
```cmd
REM Override models per tool
set GENERAL_MODEL=qwen3-0.6b
set REASONING_MODEL=phi-3.5-mini
set CODE_MODEL=qwen2.5-0.5b
REM Or provide a full JSON registry
set TOOL_REGISTRY={"general":{"model":"qwen3-0.6b"},"reasoning":{"model":"phi-3.5-mini"},"code":{"model":"qwen2.5-0.5b"}}
```

## حوالہ جات
- Foundry Local (سیکھیں): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- inference SDKs کے ساتھ انضمام کریں: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->