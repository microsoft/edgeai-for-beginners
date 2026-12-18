# مرجع سریع Foundry Local SDK

این مثال‌ها برای Foundry Local Python SDK نسخهٔ 2.5.0 طراحی شده‌اند. محصول به‌صورت عمومی عرضه شده است، اما PyPI
این بستهٔ پایتون را در ردهٔ آلفا قرار می‌دهد؛ Foundry Local CLI در مرحلهٔ پیش‌نمایش است.

## نصب

```bash
# Install the pinned Python SDK
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"

# Install Foundry Local service
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew tap microsoft/foundrylocal
brew install foundrylocal
```

## مدیریت سرویس

```bash
# Start service
foundry server start

# Check status
foundry server status

# Stop service
foundry server stop

# List models
foundry model list

# Download model
foundry model download qwen3-0.6b

# Get model info
foundry model info qwen3-0.6b
```

## الگوی استفادهٔ پایه

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

alias = "qwen3-0.6b"
config = Configuration(
    app_name="edgeai-for-beginners-workshop",
    web=Configuration.WebService(urls="http://127.0.0.1:0"),
)
FoundryLocalManager.initialize(config)
manager = FoundryLocalManager.instance

# Download and load the catalog model.
model = manager.catalog.get_model(alias)
if model is None:
    raise ValueError(f"Model {alias!r} was not found in the catalog")
model.download()
model.load()
model_id = model.id

# Start the optional service before reading its bound endpoint.
manager.start_web_service()
client = OpenAI(base_url=f"{manager.urls[0].rstrip('/')}/v1", api_key="none")

# Chat completion
response = client.chat.completions.create(
    model=model_id,
    messages=[{"role": "user", "content": "Hello!"}]
)

print(response.choices[0].message.content)
```

## پاسخ جریانی

```python
stream = client.chat.completions.create(
    model=model_id,
    messages=[{"role": "user", "content": "Tell me a story"}],
    stream=True
)

for chunk in stream:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
```

## ابزارهای کارگاه (ساده‌شده)

```python
from workshop_utils import chat_once

# Single call with caching and retry
text, usage = chat_once(
    'phi-4-mini',
    messages=[{"role": "user", "content": "What is AI?"}],
    max_tokens=100,
    temperature=0.7
)

print(text)
print(f"Tokens used: {usage.total_tokens}")
```

## متغیرهای محیطی

```python
import os

# Show token usage
os.environ['SHOW_USAGE'] = '1'

# Enable retries
os.environ['RETRY_ON_FAIL'] = '1'

# Set retry delay
os.environ['RETRY_BACKOFF'] = '2.0'

# Connect to an existing local or remote service
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>'

# Optional: bind the SDK-managed local service to a custom address
os.environ['FOUNDRY_LOCAL_BIND_URL'] = 'http://127.0.0.1:<port>'
```

## نام‌های مستعار رایج مدل‌ها

| نام مستعار | اندازه | مناسب برای |
|-------|------|----------|
| `qwen3-0.6b` | ۰٫۶B | گفت‌وگوی کوچک با قابلیت اجرا روی CPU |
| `phi-4-mini` | ~۴B | کاربرد عمومی، خلاصه‌سازی |
| `phi-3.5-mini` | ~۳٫۵B | کدنویسی، بازآرایی |
| `qwen2.5-0.5b` | ~۰٫۵B | دسته‌بندی سریع |
| `qwen2.5-coder-0.5b` | ~۰٫۵B | تولید کد |
| `qwen3-1.7b` | ۱٫۷B | نویسندگی خلاقانه |

## مدیریت خطا

```python
from openai import OpenAIError

try:
    text, usage = chat_once('qwen3-0.6b', messages=[...])
except RuntimeError as e:
    print(f"Manager initialization failed: {e}")
    print("Check: foundry server status")
except OpenAIError as e:
    print(f"API call failed: {e}")
    print("Check: foundry model list")
except Exception as e:
    print(f"Unexpected error: {e}")
```

## عیب‌یابی

### خطای اتصال
```bash
# Check service
foundry server status

# Restart
foundry server stop
foundry server start

# Test endpoint
curl http://localhost:<port>/v1/models
```

### مدل پیدا نشد
```bash
# List available
foundry model list

# Download if needed
foundry model download qwen3-0.6b
```

### خطای درون‌ریزی
```bash
# Reinstall SDK
pip uninstall foundry-local-sdk
pip install foundry-local-sdk==2.5.0
```

## پیشرفته: چندین مدل

```python
from workshop_utils import get_client

# Initialize multiple models
models = ['phi-4-mini', 'qwen2.5-0.5b', 'phi-3.5-mini']

clients = {}
for alias in models:
    manager, client, model_id = get_client(alias)
    clients[alias] = (client, model_id)

# Use different models
for alias, (client, model_id) in clients.items():
    response = client.chat.completions.create(
        model=model_id,
        messages=[{"role": "user", "content": "Hello"}],
        max_tokens=50
    )
    print(f"{alias}: {response.choices[0].message.content}")
```

## نکات عملکرد

1. **ذخیره‌سازی مراجع در حافظهٔ نهان**: استفادهٔ مجدد از `FoundryLocalManager` نمونه‌ها
2. **درخواست‌های دسته‌ای**: پردازش چندین فرمان به‌ترتیب
3. **تنظیم max_tokens**: مقدار کمتر = پاسخ‌های سریع‌تر
4. **بارگذاری اولیهٔ مدل‌ها**: پیش از استفاده در محیط عملیاتی، دانلود کنید
5. **پایش میزان استفاده**: پیگیری توکن‌ها با `SHOW_USAGE=1`

## منابع

- **گیت‌هاب**: https://github.com/microsoft/Foundry-Local
- **SDK پایتون**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **دیسکورد**: https://aka.ms/foundry-local-discord
- **گزارش خطاها**: https://github.com/microsoft/Foundry-Local/issues

---

**شروع سریع:**
```bash
# Install everything
winget install Microsoft.FoundryLocal
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"

# Test in Python
python -c "from foundry_local_sdk import Configuration, FoundryLocalManager; from openai import OpenAI; web=Configuration.WebService(urls='http://127.0.0.1:0'); FoundryLocalManager.initialize(Configuration(app_name='workshop', web=web)); m=FoundryLocalManager.instance; model=m.catalog.get_model('qwen3-0.6b'); model.download(); model.load(); m.start_web_service(); c=OpenAI(base_url=m.urls[0]+'/v1', api_key='none'); r=c.chat.completions.create(model=model.id, messages=[{'role':'user','content':'Hi'}]); print(r.choices[0].message.content)"
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->