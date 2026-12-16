# سیشن 5 کی مثال: متعدد ایجنٹس کی آرکیسٹریشن

یہ مثال Foundry Local کے OpenAI سے مطابقت رکھنے والے اینڈ پوائنٹ کا استعمال کرتے ہوئے ایک کوآرڈینیٹر اور ماہرین کے پیٹرن کو دکھاتی ہے۔

## چلائیں (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python -m samples.05.agents.coordinator
```

SDK پہلے سے طے شدہ `qwen3-0.6b` ماڈل ڈاؤن لوڈ اور لوڈ کرتا ہے، پھر اپنی اختیاری HTTP سروس شروع کرتا ہے۔

## مسائل کا حل
- اگر VS Code، `import specialists` کو `coordinator.py`میں حل نہ ہونے کی نشاندہی کرے، تو یقینی بنائیں کہ آپ اسے ماڈیول کے طور پر چلاتے ہیں اور انٹرپریٹر `Module08/.venv`:
	- چلائیں: `python -m samples.05.agents.coordinator`
	- انٹرپریٹر منتخب کریں: `Module08/.venv/Scripts/python.exe` (Ctrl+Shift+P → Python: Select Interpreter)

## حوالہ جات
- Foundry Local (مزید جانیں): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Azure AI Agents کا تعارف: https://learn.microsoft.com/azure/ai-services/agents/overview
- فنکشن کالنگ کی مثال (Foundry Local): https://github.com/microsoft/Foundry-Local/tree/main/samples/python/functioncalling

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->