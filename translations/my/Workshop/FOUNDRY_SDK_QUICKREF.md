# Foundry Local SDK - အမြန်ကိုးကားချက်

ဥပမာများသည် Foundry Local Python SDK 2.5.0 ကို ရည်ညွှန်းထားသည်။ ထုတ်ကုန်သည် GA ဖြစ်သော်လည်း PyPI
က ဤ Python package ကို Alpha အဖြစ် သတ်မှတ်ထားပြီး၊ Foundry Local CLI သည် Preview အဆင့်ဖြစ်သည်။

## တပ်ဆင်ခြင်း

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

## ဝန်ဆောင်မှု စီမံခန့်ခွဲခြင်း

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

## အခြေခံအသုံးပြုပုံ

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

## စီးဆင်းမှုတုံ့ပြန်ချက်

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

## Workshop Utils (ရိုးရှင်းထားသော)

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

## ပတ်ဝန်းကျင် ကိန်းရှင်များ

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

## အသုံးများသော မော်ဒယ် အမည်ပြောင်များ

| အမည်ပြောင် | အရွယ်အစား | အသင့်တော်ဆုံး အသုံးပြုမှု |
|-------|------|----------|
| `qwen3-0.6b` | 0.6B | CPU ပေါ်တွင် အသုံးပြုနိုင်သော ချက်တင်အသေးစား |
| `phi-4-mini` | ~4B | အထွေထွေ၊ အကျဉ်းချုပ်ရေးခြင်း |
| `phi-3.5-mini` | ~3.5B | ကုဒ်၊ ပြန်လည်ပြင်ဆင်ခြင်း |
| `qwen2.5-0.5b` | ~0.5B | မြန်ဆန်သော အမျိုးအစားခွဲခြားခြင်း |
| `qwen2.5-coder-0.5b` | ~0.5B | ကုဒ်ထုတ်လုပ်ခြင်း |
| `qwen3-1.7b` | 1.7B | ဖန်တီးမှုဆန်သော စာရေးသားမှု |

## အမှားများကို ကိုင်တွယ်ဖြေရှင်းခြင်း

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

## ပြဿနာဖြေရှင်းခြင်း

### ချိတ်ဆက်မှု အမှား
```bash
# Check service
foundry server status

# Restart
foundry server stop
foundry server start

# Test endpoint
curl http://localhost:<port>/v1/models
```

### မော်ဒယ်ကို ရှာမတွေ့ပါ
```bash
# List available
foundry model list

# Download if needed
foundry model download qwen3-0.6b
```

### Import အမှား
```bash
# Reinstall SDK
pip uninstall foundry-local-sdk
pip install foundry-local-sdk==2.5.0
```

## အဆင့်မြင့်: မော်ဒယ်များစွာ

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

## စွမ်းဆောင်ရည်ဆိုင်ရာ အကြံပြုချက်များ

1. **Client များကို Cache လုပ်ပါ**: ပြန်လည်အသုံးပြုပါ `FoundryLocalManager` instances များ
2. **Batch တောင်းဆိုမှုများ**: Prompt အများအပြားကို အစဉ်လိုက် လုပ်ဆောင်ပါ
3. **ချိန်ညှိပါ max_tokens**: တန်ဖိုးနည်းလေ တုံ့ပြန်မှု ပိုမြန်လေ
4. **မော်ဒယ်များကို ကြိုတင်တင်ပါ**: ထုတ်လုပ်မှုတွင် အသုံးမပြုမီ ဒေါင်းလုဒ်လုပ်ပါ
5. **အသုံးပြုမှုကို စောင့်ကြည့်ပါ**: တိုကင်များကို ခြေရာခံရန် `SHOW_USAGE=1`

## အရင်းအမြစ်များ

- **GitHub**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Discord**: https://aka.ms/foundry-local-discord
- **ပြဿနာများ**: https://github.com/microsoft/Foundry-Local/issues

---

**အမြန်စတင်ရန်:**
```bash
# Install everything
winget install Microsoft.FoundryLocal
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"

# Test in Python
python -c "from foundry_local_sdk import Configuration, FoundryLocalManager; from openai import OpenAI; web=Configuration.WebService(urls='http://127.0.0.1:0'); FoundryLocalManager.initialize(Configuration(app_name='workshop', web=web)); m=FoundryLocalManager.instance; model=m.catalog.get_model('qwen3-0.6b'); model.download(); model.load(); m.start_web_service(); c=OpenAI(base_url=m.urls[0]+'/v1', api_key='none'); r=c.chat.completions.create(model=model.id, messages=[{'role':'user','content':'Hi'}]); print(r.choices[0].message.content)"
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->