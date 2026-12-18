# الجلسة 5: نموذج لتنسيق متعدد الوكلاء

يعرض هذا النموذج نمط المنسق مع المتخصصين باستخدام نقطة نهاية متوافقة مع OpenAI في Foundry Local.

## التشغيل (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python -m samples.05.agents.coordinator
```

تنزّل حزمة SDK النموذج الافتراضي وتحمله `qwen3-0.6b` ، ثم تبدأ خدمتها الاختيارية عبر HTTP.

## استكشاف الأخطاء وإصلاحها
- إذا أشار VS Code إلى أن `import specialists` غير محلول في `coordinator.py`، فتأكد من تشغيله كوحدة نمطية ومن أن المفسّر يشير إلى `Module08/.venv`:
	- التشغيل: `python -m samples.05.agents.coordinator`
	- تحديد المفسّر: `Module08/.venv/Scripts/python.exe` (Ctrl+Shift+P → Python: Select Interpreter)

## المراجع
- Foundry Local (تعرّف على): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- نظرة عامة على Azure AI Agents: https://learn.microsoft.com/azure/ai-services/agents/overview
- نموذج استدعاء الدوال (Foundry Local): https://github.com/microsoft/Foundry-Local/tree/main/samples/python/functioncalling

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->