# SDK ya Foundry Local — Mwongozo wa Marejeleo ya Haraka

Mifano inalenga Foundry Local Python SDK 2.5.0. Bidhaa iko katika toleo la jumla (GA), lakini PyPI
inakiainisha kifurushi hiki cha Python kuwa Alpha; Foundry Local CLI iko katika Preview.

## Usakinishaji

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

## Usimamizi wa Huduma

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

## Muundo wa Msingi wa Matumizi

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

## Jibu la Mtiririko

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

## Vifaa vya Warsha (Kilichorahisishwa)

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

## Vigeu vya Mazingira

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

## Majina ya Kawaida ya Miundo

| Jina la utani | Ukubwa | Inafaa zaidi kwa |
|-------|------|----------|
| `qwen3-0.6b` | 0.6B | Gumzo dogo linaloweza kutumia CPU |
| `phi-4-mini` | ~4B | Matumizi ya jumla, ufupishaji |
| `phi-3.5-mini` | ~3.5B | Msimbo, urekebishaji upya |
| `qwen2.5-0.5b` | ~0.5B | Uainishaji wa haraka |
| `qwen2.5-coder-0.5b` | ~0.5B | Uzalishaji wa msimbo |
| `qwen3-1.7b` | 1.7B | Uandishi bunifu |

## Kushughulikia Makosa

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

## Utatuzi wa Matatizo

### Hitilafu ya Muunganisho
```bash
# Check service
foundry server status

# Restart
foundry server stop
foundry server start

# Test endpoint
curl http://localhost:<port>/v1/models
```

### Muundo Haujapatikana
```bash
# List available
foundry model list

# Download if needed
foundry model download qwen3-0.6b
```

### Hitilafu ya Uingizaji
```bash
# Reinstall SDK
pip uninstall foundry-local-sdk
pip install foundry-local-sdk==2.5.0
```

## Mahiri: Miundo Nyingi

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

## Vidokezo vya Utendaji

1. **Hifadhi Wateja Kwenye Akiba**: Tumia tena `FoundryLocalManager` instansi
2. **Maombi ya Kundi**: Chakata vidokezo vingi mfululizo
3. **Rekebisha max_tokens**: Thamani ya chini = majibu ya haraka zaidi
4. **Pakia Miundo Mapema**: Pakua kabla ya matumizi ya uzalishaji
5. **Fuatilia Matumizi**: Fuatilia tokeni kwa kutumia `SHOW_USAGE=1`

## Rasilimali

- **GitHub**: https://github.com/microsoft/Foundry-Local
- **SDK ya Python**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Discord**: https://aka.ms/foundry-local-discord
- **Masuala**: https://github.com/microsoft/Foundry-Local/issues

---

**Anza Haraka:**
```bash
# Install everything
winget install Microsoft.FoundryLocal
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"

# Test in Python
python -c "from foundry_local_sdk import Configuration, FoundryLocalManager; from openai import OpenAI; web=Configuration.WebService(urls='http://127.0.0.1:0'); FoundryLocalManager.initialize(Configuration(app_name='workshop', web=web)); m=FoundryLocalManager.instance; model=m.catalog.get_model('qwen3-0.6b'); model.download(); model.load(); m.start_web_service(); c=OpenAI(base_url=m.urls[0]+'/v1', api_key='none'); r=c.chat.completions.create(model=model.id, messages=[{'role':'user','content':'Hi'}]); print(r.choices[0].message.content)"
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->