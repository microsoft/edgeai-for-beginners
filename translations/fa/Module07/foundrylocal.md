# فاندری لوکال در ویندوز و مک

این راهنما به شما کمک می‌کند Microsoft Foundry Local را در ویندوز و مک نصب، اجرا و یکپارچه‌سازی کنید. همهٔ مراحل و فرمان‌ها بر اساس مستندات Microsoft Learn اعتبارسنجی شده‌اند.

- شروع کنید: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- معماری: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- مرجع CLI: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- یکپارچه‌سازی SDKها: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- کامپایل مدل‌های HF (BYOM): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models
- هوش مصنوعی ویندوز: محلی در برابر ابری: https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers

## 1) نصب / ارتقا در ویندوز

- نصب:
```cmd
winget install Microsoft.FoundryLocal
```
- ارتقا:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```
- بررسی نسخه:
```cmd
foundry --version
```
     
**نصب / مک**

**MacOS**: 
یک ترمینال باز کنید و فرمان زیر را اجرا کنید:
```bash
   brew tap microsoft/foundrylocal
   brew install foundrylocal
```

## 2) مبانی CLI (سه دسته)

- مدل:
```cmd
foundry model --help
foundry model list
foundry run qwen3-0.6b
```
- سرویس:
```cmd
foundry server --help
foundry server status
foundry status
```
- حافظهٔ نهان:
```cmd
foundry cache --help
foundry cache list
```

یادداشت‌ها:
- سرویس یک REST API سازگار با OpenAI ارائه می‌دهد. درگاه نقطهٔ پایانی به‌صورت پویا تخصیص داده می‌شود؛ برای یافتن آن از `foundry server status` استفاده کنید.
- برای سهولت از SDKها استفاده کنید؛ در موارد پشتیبانی‌شده، آن‌ها به‌طور خودکار نقطهٔ پایانی را پیدا می‌کنند.
- برای Foundry Local v2.5.0 در ویندوز، نام مستعار `qwen3-0.6b` به شناسهٔ زیر نگاشت می‌شود `qwen3-0.6b-generic-cpu:4`. از نام مستعار در CLI و از شناسهٔ گونهٔ حل‌شده در درخواست‌های سازگار با OpenAI استفاده کنید. ورودی‌های کاتالوگ و گونه‌های قابل‌استفاده به دستگاه، سخت‌افزار و در دسترس بودن کاتالوگ بستگی دارند؛ این موارد را در `foundry model list` دستگاه مقصد بررسی کنید.
- مراجعه کنید به [یادداشت‌های انتشار Foundry Local v2.5.0](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0), [راهنماهای شروع سریع SDK نسخهٔ v2.5.0](https://github.com/microsoft/foundry-local/blob/releases/rel-2.5.0/README.md)، و [مرجع فعلی SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current).

## 3) یافتن نقطهٔ پایانی محلی (درگاه پویا)

Foundry Local هر بار که سرویس راه‌اندازی می‌شود، یک درگاه پویا اختصاص می‌دهد:
```cmd
foundry server status
```
مقدار گزارش‌شدهٔ `http://localhost:<PORT>` را به‌عنوان `base_url` همراه با مسیرهای سازگار با OpenAI استفاده کنید (برای مثال، `/v1/chat/completions`).

## 4) آزمایش سریع با SDK پایتون OpenAI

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
مراجع:
- یکپارچه‌سازی SDK: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

## 5) مدل خود را بیاورید (کامپایل با Olive)

اگر به مدلی نیاز دارید که در کاتالوگ نیست، آن را با استفاده از Olive برای Foundry Local به ONNX کامپایل کنید.

روند کلی (برای دیدن مراحل به مستندات مراجعه کنید):
```cmd
foundry cache cd models
foundry cache list
foundry run qwen3-0.6b
```
مستندات:
- کامپایل BYOM: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## 6) عیب‌یابی

- وضعیت سرویس و گزارش‌ها را بررسی کنید:
```cmd
foundry server status
foundry status
```
- حافظهٔ نهان را پاک کنید یا جابه‌جا کنید:
```cmd
foundry cache list
foundry cache remove <model>
foundry cache cd <path>
```
- به آخرین نسخهٔ پیش‌نمایش به‌روزرسانی کنید:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```

## 7) تجربهٔ توسعه‌دهندهٔ ویندوز مرتبط

- گزینه‌های هوش مصنوعی محلی در برابر ابری در ویندوز، از جمله Foundry Local و Windows ML:
  https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers
- جعبه‌ابزار هوش مصنوعی VS Code با Foundry Local (با استفاده از `foundry server status` نشانی URL نقطهٔ پایانی چت را دریافت کنید):
  https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture#key-components

[بعدی: توسعه‌دهندهٔ ویندوز](./windowdeveloper.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->