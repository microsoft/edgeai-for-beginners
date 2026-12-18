# Foundry Local SDK - விரைவு குறிப்புக் கையேடு

இந்த எடுத்துக்காட்டுகள் Foundry Local Python SDK 2.5.0-ஐ இலக்காகக் கொண்டவை. தயாரிப்பு GA நிலையில் உள்ளது, ஆனால் PyPI
இந்த Python தொகுப்பை Alpha என வகைப்படுத்துகிறது; Foundry Local CLI Preview நிலையில் உள்ளது.

## நிறுவல்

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

## சேவை மேலாண்மை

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

## அடிப்படைப் பயன்பாட்டு முறை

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

## ஸ்ட்ரீமிங் பதில்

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

## Workshop Utils (எளிமைப்படுத்தப்பட்டது)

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

## சூழல் மாறிகள்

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

## பொதுவான மாதிரி மாற்றுப்பெயர்கள்

| மாற்றுப்பெயர் | அளவு | மிகவும் ஏற்றது |
|-------|------|----------|
| `qwen3-0.6b` | 0.6B | CPU-இல் இயங்கக்கூடிய சிறிய அரட்டை மாதிரி |
| `phi-4-mini` | ~4B | பொதுப் பயன்பாடு, சுருக்கம் |
| `phi-3.5-mini` | ~3.5B | குறியீடு, மறுசீரமைப்பு |
| `qwen2.5-0.5b` | ~0.5B | வேகமான வகைப்படுத்தல் |
| `qwen2.5-coder-0.5b` | ~0.5B | குறியீடு உருவாக்கம் |
| `qwen3-1.7b` | 1.7B | படைப்பாற்றல் மிக்க எழுத்தாக்கம் |

## பிழைகளைக் கையாளுதல்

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

## பிழைத்திருத்தம்

### இணைப்புப் பிழை
```bash
# Check service
foundry server status

# Restart
foundry server stop
foundry server start

# Test endpoint
curl http://localhost:<port>/v1/models
```

### மாதிரி கிடைக்கவில்லை
```bash
# List available
foundry model list

# Download if needed
foundry model download qwen3-0.6b
```

### இறக்குமதிப் பிழை
```bash
# Reinstall SDK
pip uninstall foundry-local-sdk
pip install foundry-local-sdk==2.5.0
```

## மேம்பட்டது: பல மாதிரிகள்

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

## செயல்திறன் குறிப்புகள்

1. **கிளையண்டுகளை கேஷ் செய்யவும்**: மீண்டும் பயன்படுத்தவும் `FoundryLocalManager` நிகழ்வுகளை
2. **கோரிக்கைகளைத் தொகுப்பாக அனுப்பவும்**: பல prompt-களை வரிசையாகச் செயலாக்கவும்
3. **சரிசெய்யவும் max_tokens**: குறைந்த மதிப்பு = வேகமான பதில்கள்
4. **மாதிரிகளை முன்கூட்டியே ஏற்றவும்**: உற்பத்திப் பயன்பாட்டிற்கு முன் பதிவிறக்கவும்
5. **பயன்பாட்டைக் கண்காணிக்கவும்**: டோக்கன்களைக் கண்காணிக்க `SHOW_USAGE=1`

## வளங்கள்

- **GitHub**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Discord**: https://aka.ms/foundry-local-discord
- **சிக்கல்கள்**: https://github.com/microsoft/Foundry-Local/issues

---

**விரைவு தொடக்கம்:**
```bash
# Install everything
winget install Microsoft.FoundryLocal
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"

# Test in Python
python -c "from foundry_local_sdk import Configuration, FoundryLocalManager; from openai import OpenAI; web=Configuration.WebService(urls='http://127.0.0.1:0'); FoundryLocalManager.initialize(Configuration(app_name='workshop', web=web)); m=FoundryLocalManager.instance; model=m.catalog.get_model('qwen3-0.6b'); model.download(); model.load(); m.start_web_service(); c=OpenAI(base_url=m.urls[0]+'/v1', api_key='none'); r=c.chat.completions.create(model=model.id, messages=[{'role':'user','content':'Hi'}]); print(r.choices[0].message.content)"
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->