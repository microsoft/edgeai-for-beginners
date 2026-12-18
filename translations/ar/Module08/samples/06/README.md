# الجلسة 6: نموذج تجريبي: النماذج كأدوات

ينفّذ هذا النموذج التجريبي موجّهًا بسيطًا وسجلًا للأدوات، يختار نموذجًا استنادًا إلى مطالبة المستخدم ويستدعي نقطة النهاية المتوافقة مع OpenAI في Foundry Local.

## الملفات
- `router.py`: سجل بسيط وتوجيه استدلالي؛ اكتشاف نقطة النهاية وفحص سلامتها.

## التشغيل (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python samples\06\router.py "Explain how local-first AI improves privacy in two sentences."
```

## ملاحظات
- يحمّل الموجّه كل نموذج مُعدّ في الكتالوج، ويحدّد معرّف نسخته، ويشغّل خدمة الويب الاختيارية لمجموعة SDK، ويوجّه الطلبات باستخدام تلك المعرّفات.
- يمكن الإعداد عبر متغيرات البيئة:
```cmd
REM Override models per tool
set GENERAL_MODEL=qwen3-0.6b
set REASONING_MODEL=phi-3.5-mini
set CODE_MODEL=qwen2.5-0.5b
REM Or provide a full JSON registry
set TOOL_REGISTRY={"general":{"model":"qwen3-0.6b"},"reasoning":{"model":"phi-3.5-mini"},"code":{"model":"qwen2.5-0.5b"}}
```

## مراجع
- Foundry Local (تعرّف على): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- التكامل مع مجموعات SDK للاستدلال: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->