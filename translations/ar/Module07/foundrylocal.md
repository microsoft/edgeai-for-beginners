# Foundry Local على Windows وMac

يساعدك هذا الدليل على تثبيت Microsoft Foundry Local وتشغيله ودمجه على Windows وMac. جرى التحقق من جميع الخطوات والأوامر بالاستناد إلى مستندات Microsoft Learn.

- البدء: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- البنية: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- مرجع CLI: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- دمج SDKs: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- تجميع نماذج HF (إحضار نموذجك الخاص): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models
- ذكاء Windows الاصطناعي: محلي أم سحابي: https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers

## 1) التثبيت / الترقية على Windows

- التثبيت:
```cmd
winget install Microsoft.FoundryLocal
```
- الترقية:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```
- التحقق من الإصدار:
```cmd
foundry --version
```
     
**التثبيت / Mac**

**macOS**: 
افتح طرفية وشغّل الأمر التالي:
```bash
   brew tap microsoft/foundrylocal
   brew install foundrylocal
```

## 2) أساسيات CLI (ثلاث فئات)

- النموذج:
```cmd
foundry model --help
foundry model list
foundry run qwen3-0.6b
```
- الخدمة:
```cmd
foundry server --help
foundry server status
foundry status
```
- ذاكرة التخزين المؤقت:
```cmd
foundry cache --help
foundry cache list
```

ملاحظات:
- توفّر الخدمة واجهة REST API متوافقة مع OpenAI. يُخصَّص منفذ نقطة النهاية ديناميكيًا؛ استخدم `foundry server status` للتعرّف عليه.
- استخدم SDKs لتسهيل العمل؛ فهي تتولى تلقائيًا اكتشاف نقطة النهاية حيثما كان ذلك مدعومًا.
- في Foundry Local v2.5.0 على Windows، يُحلّ اسم النموذج المستعار small-chat `qwen3-0.6b` إلى `qwen3-0.6b-generic-cpu:4`. استخدم الاسم المستعار مع CLI ومعرّف المتغير الذي تم حله في الطلبات المتوافقة مع OpenAI. تعتمد إدخالات الكتالوج والمتغيرات القابلة للاستخدام على الجهاز والأجهزة وتوفّر الكتالوج؛ فتحقق من `foundry model list` على الجهاز المستهدف.
- راجع [ملاحظات إصدار Foundry Local v2.5.0](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0), [أدلة البدء السريع لـ SDK في v2.5.0](https://github.com/microsoft/foundry-local/blob/releases/rel-2.5.0/README.md)و [مرجع SDK الحالي](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current).

## 3) اكتشاف نقطة النهاية المحلية (منفذ ديناميكي)

يعيّن Foundry Local منفذًا ديناميكيًا في كل مرة تبدأ فيها الخدمة:
```cmd
foundry server status
```
استخدم القيمة المُبلّغ عنها `http://localhost:<PORT>` بوصفها `base_url` مع المسارات المتوافقة مع OpenAI (على سبيل المثال، `/v1/chat/completions`).

## 4) اختبار سريع عبر OpenAI Python SDK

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
المراجع:
- تكامل SDK: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

## 5) إحضار نموذجك الخاص (التجميع باستخدام Olive)

إذا كنت بحاجة إلى نموذج غير موجود في الكتالوج، فجمّعه إلى ONNX لاستخدامه مع Foundry Local باستخدام Olive.

تدفق العمل عالي المستوى (راجع الوثائق لمعرفة الخطوات):
```cmd
foundry cache cd models
foundry cache list
foundry run qwen3-0.6b
```
الوثائق:
- تجميع BYOM: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## 6) استكشاف الأخطاء وإصلاحها

- تحقق من حالة الخدمة والسجلات:
```cmd
foundry server status
foundry status
```
- امسح ذاكرة التخزين المؤقت أو انقلها:
```cmd
foundry cache list
foundry cache remove <model>
foundry cache cd <path>
```
- حدّث إلى أحدث إصدار معاينة:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```

## 7) مواضيع ذات صلة بتجربة مطوري Windows

- خيارات الذكاء الاصطناعي المحلي والسحابي على Windows، بما فيها Foundry Local وWindows ML:
  https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers
- مجموعة أدوات الذكاء الاصطناعي في VS Code مع Foundry Local (استخدم `foundry server status` للحصول على عنوان URL لنقطة نهاية الدردشة):
  https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture#key-components

[مطور Windows التالي](./windowdeveloper.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->