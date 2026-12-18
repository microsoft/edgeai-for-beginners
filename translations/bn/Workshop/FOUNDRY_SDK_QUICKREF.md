# Foundry Local SDK - দ্রুত নির্দেশিকা

উদাহরণগুলো Foundry Local Python SDK 2.5.0-কে লক্ষ্য করে। পণ্যটি GA, তবে PyPI
এই Python প্যাকেজটিকে Alpha হিসেবে শ্রেণিবদ্ধ করে; Foundry Local CLI হলো Preview।

## ইনস্টলেশন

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

## পরিষেবা পরিচালনা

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

## মৌলিক ব্যবহারের ধরন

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

## স্ট্রিমিং প্রতিক্রিয়া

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

## কর্মশালার ইউটিলিটি (সরলীকৃত)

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

## পরিবেশ ভেরিয়েবল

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

## সাধারণ মডেল অ্যালিয়াস

| অ্যালিয়াস | আকার | যে কাজে উপযোগী |
|-------|------|----------|
| `qwen3-0.6b` | 0.6B | CPU-তে চালানো যায় এমন ছোট চ্যাট মডেল |
| `phi-4-mini` | ~4B | সাধারণ ব্যবহার, সারসংক্ষেপ |
| `phi-3.5-mini` | ~3.5B | কোড, রিফ্যাক্টরিং |
| `qwen2.5-0.5b` | ~0.5B | দ্রুত শ্রেণিবিন্যাস |
| `qwen2.5-coder-0.5b` | ~0.5B | কোড তৈরি |
| `qwen3-1.7b` | 1.7B | সৃজনশীল লেখা |

## ত্রুটি সামলানো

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

## সমস্যা সমাধান

### সংযোগ ত্রুটি
```bash
# Check service
foundry server status

# Restart
foundry server stop
foundry server start

# Test endpoint
curl http://localhost:<port>/v1/models
```

### মডেল খুঁজে পাওয়া যায়নি
```bash
# List available
foundry model list

# Download if needed
foundry model download qwen3-0.6b
```

### ইমপোর্ট ত্রুটি
```bash
# Reinstall SDK
pip uninstall foundry-local-sdk
pip install foundry-local-sdk==2.5.0
```

## উন্নত ব্যবহার: একাধিক মডেল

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

## কর্মক্ষমতা বাড়ানোর পরামর্শ

1. **ক্লায়েন্ট ক্যাশে করুন**: একই `FoundryLocalManager` ইনস্ট্যান্স পুনঃব্যবহার করুন
2. **ব্যাচ অনুরোধ**: একাধিক প্রম্পট ধারাবাহিকভাবে প্রক্রিয়া করুন
3. **সমন্বয় করুন max_tokens**: মান কম হলে প্রতিক্রিয়া দ্রুত আসে
4. **মডেল আগে থেকে লোড করুন**: প্রোডাকশনে ব্যবহারের আগে ডাউনলোড করুন
5. **ব্যবহার পর্যবেক্ষণ করুন**: টোকেনের হিসাব রাখুন `SHOW_USAGE=1`

## রিসোর্স

- **GitHub**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Discord**: https://aka.ms/foundry-local-discord
- **সমস্যা**: https://github.com/microsoft/Foundry-Local/issues

---

**দ্রুত শুরু:**
```bash
# Install everything
winget install Microsoft.FoundryLocal
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"

# Test in Python
python -c "from foundry_local_sdk import Configuration, FoundryLocalManager; from openai import OpenAI; web=Configuration.WebService(urls='http://127.0.0.1:0'); FoundryLocalManager.initialize(Configuration(app_name='workshop', web=web)); m=FoundryLocalManager.instance; model=m.catalog.get_model('qwen3-0.6b'); model.download(); model.load(); m.start_web_service(); c=OpenAI(base_url=m.urls[0]+'/v1', api_key='none'); r=c.chat.completions.create(model=model.id, messages=[{'role':'user','content':'Hi'}]); print(r.choices[0].message.content)"
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->