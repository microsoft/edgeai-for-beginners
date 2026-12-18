# Foundry Local SDK - ਤੁਰੰਤ ਸੰਦਰਭ

ਉਦਾਹਰਨਾਂ Foundry Local Python SDK 2.5.0 ਲਈ ਹਨ। ਉਤਪਾਦ GA ਹੈ, ਪਰ PyPI
ਇਸ Python ਪੈਕੇਜ ਨੂੰ Alpha ਵਜੋਂ ਵਰਗੀਕ੍ਰਿਤ ਕਰਦਾ ਹੈ; Foundry Local CLI Preview ਹੈ।

## ਇੰਸਟਾਲੇਸ਼ਨ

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

## ਸੇਵਾ ਪ੍ਰਬੰਧਨ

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

## ਮੂਲ ਵਰਤੋਂ ਪੈਟਰਨ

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

## ਸਟ੍ਰੀਮਿੰਗ ਜਵਾਬ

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

## ਵਰਕਸ਼ਾਪ ਯੂਟਿਲਿਟੀਜ਼ (ਸਰਲ ਕੀਤਾ ਹੋਇਆ)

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

## ਵਾਤਾਵਰਨ ਵੇਰੀਏਬਲ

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

## ਆਮ ਮਾਡਲ ਉਪਨਾਮ

| ਉਪਨਾਮ | ਆਕਾਰ | ਇਸ ਲਈ ਸਭ ਤੋਂ ਵਧੀਆ |
|-------|------|----------|
| `qwen3-0.6b` | 0.6B | CPU 'ਤੇ ਚੱਲ ਸਕਣ ਵਾਲੀ ਛੋਟੀ ਚੈਟ |
| `phi-4-mini` | ~4B | ਆਮ ਵਰਤੋਂ, ਸੰਖੇਪ |
| `phi-3.5-mini` | ~3.5B | ਕੋਡ, ਰੀਫੈਕਟਰਿੰਗ |
| `qwen2.5-0.5b` | ~0.5B | ਤੇਜ਼ ਵਰਗੀਕਰਨ |
| `qwen2.5-coder-0.5b` | ~0.5B | ਕੋਡ ਬਣਾਉਣਾ |
| `qwen3-1.7b` | 1.7B | ਰਚਨਾਤਮਕ ਲਿਖਤ |

## ਗਲਤੀ ਸੰਭਾਲ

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

## ਸਮੱਸਿਆ-ਨਿਪਟਾਰਾ

### ਕਨੈਕਸ਼ਨ ਗਲਤੀ
```bash
# Check service
foundry server status

# Restart
foundry server stop
foundry server start

# Test endpoint
curl http://localhost:<port>/v1/models
```

### ਮਾਡਲ ਨਹੀਂ ਮਿਲਿਆ
```bash
# List available
foundry model list

# Download if needed
foundry model download qwen3-0.6b
```

### ਇੰਪੋਰਟ ਗਲਤੀ
```bash
# Reinstall SDK
pip uninstall foundry-local-sdk
pip install foundry-local-sdk==2.5.0
```

## ਉੱਨਤ: ਕਈ ਮਾਡਲ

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

## ਕਾਰਗੁਜ਼ਾਰੀ ਸੁਝਾਅ

1. **ਕਲਾਇੰਟ ਕੈਸ਼ ਕਰੋ**: ਦੁਬਾਰਾ ਵਰਤੋ `FoundryLocalManager` ਇੰਸਟੈਂਸਾਂ
2. **ਬੈਚ ਬੇਨਤੀਆਂ**: ਕਈ ਪ੍ਰੋਂਪਟਾਂ ਨੂੰ ਲੜੀਵਾਰ ਪ੍ਰੋਸੈਸ ਕਰੋ
3. **ਬਦਲੋ max_tokens**: ਘੱਟ ਮੁੱਲ = ਤੇਜ਼ ਜਵਾਬ
4. **ਮਾਡਲ ਪਹਿਲਾਂ ਲੋਡ ਕਰੋ**: ਉਤਪਾਦਨ ਵਿੱਚ ਵਰਤੋਂ ਤੋਂ ਪਹਿਲਾਂ ਡਾਊਨਲੋਡ ਕਰੋ
5. **ਵਰਤੋਂ ਦੀ ਨਿਗਰਾਨੀ ਕਰੋ**: ਇਸ ਨਾਲ ਟੋਕਨਾਂ ਦੀ ਗਿਣਤੀ ਰੱਖੋ `SHOW_USAGE=1`

## ਸਰੋਤ

- **GitHub**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Discord**: https://aka.ms/foundry-local-discord
- **ਮਸਲੇ**: https://github.com/microsoft/Foundry-Local/issues

---

**ਤੁਰੰਤ ਸ਼ੁਰੂਆਤ:**
```bash
# Install everything
winget install Microsoft.FoundryLocal
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"

# Test in Python
python -c "from foundry_local_sdk import Configuration, FoundryLocalManager; from openai import OpenAI; web=Configuration.WebService(urls='http://127.0.0.1:0'); FoundryLocalManager.initialize(Configuration(app_name='workshop', web=web)); m=FoundryLocalManager.instance; model=m.catalog.get_model('qwen3-0.6b'); model.download(); model.load(); m.start_web_service(); c=OpenAI(base_url=m.urls[0]+'/v1', api_key='none'); r=c.chat.completions.create(model=model.id, messages=[{'role':'user','content':'Hi'}]); print(r.choices[0].message.content)"
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->