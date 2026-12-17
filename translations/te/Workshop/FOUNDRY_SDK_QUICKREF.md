# Foundry Local SDK - త్వరిత సూచిక

ఉదాహరణలు Foundry Local Python SDK 2.5.0ను లక్ష్యంగా చేసుకున్నాయి. ఉత్పత్తి GAలో ఉంది, కానీ PyPI
ఈ Python ప్యాకేజీని Alphaగా వర్గీకరిస్తుంది; Foundry Local CLI Previewలో ఉంది.

## ఇన్‌స్టాలేషన్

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

## సర్వీస్ నిర్వహణ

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

## ప్రాథమిక ఉపయోగ నమూనా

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

## స్ట్రీమింగ్ స్పందన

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

## వర్క్‌షాప్ యుటిల్స్ (సరళీకృతం)

```python
from workshop_utils import chat_once

# క్యాచింగ్ మరియు రీట్రైతో ఒకే కాల్
text, usage = chat_once(
    'phi-4-mini',
    messages=[{"role": "user", "content": "What is AI?"}],
    max_tokens=100,
    temperature=0.7
)

print(text)
print(f"Tokens used: {usage.total_tokens}")
```

## పర్యావరణ వేరియబుల్స్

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

## సాధారణ మోడల్ అలియాసులు

| మారుపేరు | పరిమాణం | ఉత్తమ వినియోగం |
|-------|------|----------|
| `qwen3-0.6b` | 0.6B | చిన్న CPU సామర్థ్యమున్న చాట్ |
| `phi-4-mini` | ~4B | సాధారణ వినియోగం, సారాంశీకరణ |
| `phi-3.5-mini` | ~3.5B | కోడ్, పునర్వ్యవస్థీకరణ |
| `qwen2.5-0.5b` | ~0.5B | వేగవంతమైన వర్గీకరణ |
| `qwen2.5-coder-0.5b` | ~0.5B | కోడ్ జనరేషన్ |
| `qwen3-1.7b` | 1.7B | సృజనాత్మక రచన |

## లోపాల నిర్వహణ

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

## సమస్య పరిష్కారం

### కనెక్షన్ లోపం
```bash
# Check service
foundry server status

# Restart
foundry server stop
foundry server start

# Test endpoint
curl http://localhost:<port>/v1/models
```

### మోడల్ కనుగొనబడలేదు
```bash
# List available
foundry model list

# Download if needed
foundry model download qwen3-0.6b
```

### దిగుమతి లోపం
```bash
# Reinstall SDK
pip uninstall foundry-local-sdk
pip install foundry-local-sdk==2.5.0
```

## అధునాతన: బహుళ మోడల్స్

```python
from workshop_utils import get_client

# బహుళ మోడల్స్‌ను ప్రారంభించండి
models = ['phi-4-mini', 'qwen2.5-0.5b', 'phi-3.5-mini']

clients = {}
for alias in models:
    manager, client, model_id = get_client(alias)
    clients[alias] = (client, model_id)

# వేర్వేరు మోడల్స్‌ను ఉపయోగించండి
for alias, (client, model_id) in clients.items():
    response = client.chat.completions.create(
        model=model_id,
        messages=[{"role": "user", "content": "Hello"}],
        max_tokens=50
    )
    print(f"{alias}: {response.choices[0].message.content}")
```

## పనితీరు సూచనలు

1. **క్యాష్ క్లయింట్లు**: `FoundryLocalManager` ఉదాహరణలను పునఃఉపయోగించండి
2. **బ్యాచ్ అభ్యర్థనలు**: అనేక ప్రాంప్ట్‌లను వరుసగా ప్రాసెస్ చేయండి
3. **max_tokens సర్దుబాటు**: తక్కువ = వేగవంతమైన స్పందనలు
4. **మోడల్స్‌ను ముందుగా లోడ్ చేయండి**: ఉత్పత్తి ఉపయోగానికి ముందు డౌన్‌లోడ్ చేయండి
5. **వినియోగాన్ని పర్యవేక్షించండి**: `SHOW_USAGE=1` తో టోకెన్లను ట్రాక్ చేయండి

## వనరులు

- **GitHub**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Discord**: https://aka.ms/foundry-local-discord
- **Issues**: https://github.com/microsoft/Foundry-Local/issues

---

**త్వరిత ప్రారంభం:**
```bash
# Install everything
winget install Microsoft.FoundryLocal
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"

# Test in Python
python -c "from foundry_local_sdk import Configuration, FoundryLocalManager; from openai import OpenAI; web=Configuration.WebService(urls='http://127.0.0.1:0'); FoundryLocalManager.initialize(Configuration(app_name='workshop', web=web)); m=FoundryLocalManager.instance; model=m.catalog.get_model('qwen3-0.6b'); model.download(); model.load(); m.start_web_service(); c=OpenAI(base_url=m.urls[0]+'/v1', api_key='none'); r=c.chat.completions.create(model=model.id, messages=[{'role':'user','content':'Hi'}]); print(r.choices[0].message.content)"
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->