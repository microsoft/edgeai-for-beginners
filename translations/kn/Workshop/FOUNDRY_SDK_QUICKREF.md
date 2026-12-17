# Foundry ಸ್ಥಳೀಯ SDK - ತ್ವರಿತ ಉಲ್ಲೇಖ

ಉದಾಹರಣೆಗಳು Foundry Local Python SDK 2.5.0 ಅನ್ನು ಗುರಿಯಾಗಿರಿಸಿಕೊಂಡಿವೆ. ಉತ್ಪನ್ನವು GA ಹಂತದಲ್ಲಿದೆ, ಆದರೆ PyPI
ಈ Python ಪ್ಯಾಕೇಜ್ ಅನ್ನು Alpha ಎಂದು ವರ್ಗೀಕರಿಸುತ್ತದೆ; Foundry Local CLI Preview ಹಂತದಲ್ಲಿದೆ.

## ಸ್ಥಾಪನೆ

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

## ಸೇವೆ ನಿರ್ವಹಣೆ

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

## ಮೂಲ ಬಳಕೆ ಮಾದರಿ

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

## ಸ್ಟ್ರೀಮಿಂಗ್ ಪ್ರತಿಕ್ರಿಯೆ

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

## ವರ್ಕ್‌ಶಾಪ್ ಉಪಕರಣಗಳು (ಸರಳೀಕೃತ)

```python
from workshop_utils import chat_once

# ಕ್ಯಾಶಿಂಗ್ ಮತ್ತು ಮರುಪ್ರಯತ್ನದೊಂದಿಗೆ ಏಕಕಾಲದ ಕರೆ
text, usage = chat_once(
    'phi-4-mini',
    messages=[{"role": "user", "content": "What is AI?"}],
    max_tokens=100,
    temperature=0.7
)

print(text)
print(f"Tokens used: {usage.total_tokens}")
```

## ಪರಿಸರ ಚರಗಳು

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

## ಸಾಮಾನ್ಯ ಮಾದರಿ ಪರ್ಯಾಯ ಹೆಸರುಗಳು

| ಅಲಿಯಾಸ್ | ಗಾತ್ರ | ಇದಕ್ಕೆ ಸೂಕ್ತ |
|-------|------|----------|
| `qwen3-0.6b` | 0.6B | ಕಡಿಮೆ ಸಾಮರ್ಥ್ಯದ CPUಯಲ್ಲಿಯೂ ಬಳಸಬಹುದಾದ ಚಾಟ್ |
| `phi-4-mini` | ~4B | ಸಾಮಾನ್ಯ ಬಳಕೆ, ಸಾರಾಂಶ ರಚನೆ |
| `phi-3.5-mini` | ~3.5B | ಕೋಡ್, ಮರುರಚನೆ |
| `qwen2.5-0.5b` | ~0.5B | ತ್ವರಿತ ವರ್ಗೀಕರಣ |
| `qwen2.5-coder-0.5b` | ~0.5B | ಕೋಡ್ ರಚನೆ |
| `qwen3-1.7b` | 1.7B | ಸೃಜನಾತ್ಮಕ ಬರವಣಿಗೆ |

## ದೋಷ ನಿರ್ವಹಣೆ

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

## ಸಮಸ್ಯೆ ಪರಿಹಾರ

### ಸಂಪರ್ಕ ದೋಷ
```bash
# Check service
foundry server status

# Restart
foundry server stop
foundry server start

# Test endpoint
curl http://localhost:<port>/v1/models
```

### ಮಾದರಿ ಕಂಡುಬಂದಿಲ್ಲ
```bash
# List available
foundry model list

# Download if needed
foundry model download qwen3-0.6b
```

### ಆಮದು ದೋಷ
```bash
# Reinstall SDK
pip uninstall foundry-local-sdk
pip install foundry-local-sdk==2.5.0
```

## ಉನ್ನತ: ಬಹು ಮಾದರಿಗಳು

```python
from workshop_utils import get_client

# ಹಲವಾರು ಮಾದರಿಗಳನ್ನು ಪ್ರಾರಂಭಿಸಿ
models = ['phi-4-mini', 'qwen2.5-0.5b', 'phi-3.5-mini']

clients = {}
for alias in models:
    manager, client, model_id = get_client(alias)
    clients[alias] = (client, model_id)

# ವಿಭಿನ್ನ ಮಾದರಿಗಳನ್ನು ಬಳಸಿ
for alias, (client, model_id) in clients.items():
    response = client.chat.completions.create(
        model=model_id,
        messages=[{"role": "user", "content": "Hello"}],
        max_tokens=50
    )
    print(f"{alias}: {response.choices[0].message.content}")
```

## ಕಾರ್ಯಕ್ಷಮತೆ ಸಲಹೆಗಳು

1. **ಕ್ಯಾಶೆ ಕ್ಲೈಂಟ್‌ಗಳು**: `FoundryLocalManager` ಉದಾಹರಣೆಗಳನ್ನು ಮರುಬಳಕೆ ಮಾಡಿ
2. **ಬ್ಯಾಚ್ ವಿನಂತಿಗಳು**: ಅನೇಕ ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ಕ್ರಮವಾಗಿ ಪ್ರಕ್ರಿಯೆ ಮಾಡಿ
3. **max_tokens ಹೊಂದಿಸಿ**: ಕಡಿಮೆ = ವೇಗವಾದ ಪ್ರತಿಕ್ರಿಯೆಗಳು
4. **ಮಾದರಿಗಳನ್ನು ಪೂರ್ವ-ಲೋಡ್ ಮಾಡಿ**: ಉತ್ಪಾದನಾ ಬಳಕೆಗೆ ಮುಂಚಿತವಾಗಿ ಡೌನ್‌ಲೋಡ್ ಮಾಡಿ
5. **ಬಳಕೆಯನ್ನು ಗಮನಿಸಿ**: `SHOW_USAGE=1` ಮೂಲಕ ಟೋಕನ್‌ಗಳನ್ನು ಟ್ರ್ಯಾಕ್ ಮಾಡಿ

## ಸಂಪನ್ಮೂಲಗಳು

- **GitHub**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Discord**: https://aka.ms/foundry-local-discord
- **Issues**: https://github.com/microsoft/Foundry-Local/issues

---

**ತ್ವರಿತ ಪ್ರಾರಂಭ:**
```bash
# Install everything
winget install Microsoft.FoundryLocal
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"

# Test in Python
python -c "from foundry_local_sdk import Configuration, FoundryLocalManager; from openai import OpenAI; web=Configuration.WebService(urls='http://127.0.0.1:0'); FoundryLocalManager.initialize(Configuration(app_name='workshop', web=web)); m=FoundryLocalManager.instance; model=m.catalog.get_model('qwen3-0.6b'); model.download(); model.load(); m.start_web_service(); c=OpenAI(base_url=m.urls[0]+'/v1', api_key='none'); r=c.chat.completions.create(model=model.id, messages=[{'role':'user','content':'Hi'}]); print(r.choices[0].message.content)"
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->