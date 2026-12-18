# Foundry Local SDK - ക്വിക്ക് റഫറൻസ്

ഉദാഹരണങ്ങൾ Foundry Local Python SDK 2.5.0-നെ ലക്ഷ്യമിടുന്നു. ഉൽപ്പന്നം GA ആണ്, എന്നാൽ PyPI ഈ Python പാക്കേജിനെ Alpha ആയി
വർഗ്ഗീകരിക്കുന്നു; Foundry Local CLI Preview ആണ്.

## ഇൻസ്റ്റലേഷൻ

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

## സർവീസ് മാനേജ്മെന്റ്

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

## അടിസ്ഥാന ഉപയോഗ പാറ്റേൺ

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

## സ്ട്രീമിംഗ് പ്രതികരണം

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

## വർക്‌ഷോപ്പ് ഉപകരണങ്ങൾ (സരളീകരിച്ചത്)

```python
from workshop_utils import chat_once

# കാഷിംഗ് மற்றும் റിട്രൈയുമായി ഒറ്റ കോൾ
text, usage = chat_once(
    'phi-4-mini',
    messages=[{"role": "user", "content": "What is AI?"}],
    max_tokens=100,
    temperature=0.7
)

print(text)
print(f"Tokens used: {usage.total_tokens}")
```

## പരിസ്ഥിതി വേരിയബിളുകൾ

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

## സാധാരണ മോഡൽ അലിയാസുകൾ

| അപരനാമം | വലുപ്പം | ഏറ്റവും അനുയോജ്യം |
|-------|------|----------|
| `qwen3-0.6b` | 0.6B | CPU-യിൽ പ്രവർത്തിക്കാവുന്ന ചെറിയ ചാറ്റ് |
| `phi-4-mini` | ~4B | പൊതുവായ ഉപയോഗം, സംഗ്രഹീകരണം |
| `phi-3.5-mini` | ~3.5B | കോഡ്, പുനഃസംഘടന |
| `qwen2.5-0.5b` | ~0.5B | വേഗത്തിലുള്ള വർഗ്ഗീകരണം |
| `qwen2.5-coder-0.5b` | ~0.5B | കോഡ് സൃഷ്ടിക്കൽ |
| `qwen3-1.7b` | 1.7B | സൃഷ്ടിപരമായ എഴുത്ത് |

## പിശക് കൈകാര്യം ചെയ്യൽ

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

## പ്രശ്നപരിഹാരം

### കണക്ഷൻ പിശക്
```bash
# Check service
foundry server status

# Restart
foundry server stop
foundry server start

# Test endpoint
curl http://localhost:<port>/v1/models
```

### മോഡൽ കണ്ടെത്തിയില്ല
```bash
# List available
foundry model list

# Download if needed
foundry model download qwen3-0.6b
```

### ഇറക്കുമതി പിശക്
```bash
# Reinstall SDK
pip uninstall foundry-local-sdk
pip install foundry-local-sdk==2.5.0
```

## ഉയർന്ന തലത്തിൽ: ബഹുമുഖ മോഡലുകൾ

```python
from workshop_utils import get_client

# പല മോഡലുകളും ആരംഭിക്കുക
models = ['phi-4-mini', 'qwen2.5-0.5b', 'phi-3.5-mini']

clients = {}
for alias in models:
    manager, client, model_id = get_client(alias)
    clients[alias] = (client, model_id)

# വ്യത്യസ്ത മോഡലുകൾ ഉപയോഗിക്കുക
for alias, (client, model_id) in clients.items():
    response = client.chat.completions.create(
        model=model_id,
        messages=[{"role": "user", "content": "Hello"}],
        max_tokens=50
    )
    print(f"{alias}: {response.choices[0].message.content}")
```

## പ്രകടന ടിപ്പുകൾ

1. **കാഷെ ക്ലയന്റുകൾ**: `FoundryLocalManager` ഉദാഹരണങ്ങൾ പുനരുപയോഗിക്കുക
2. **ബാച്ച് അഭ്യർത്ഥനകൾ**: ഒന്നിലധികം പ്രോംപ്റ്റുകൾ ക്രമമായി പ്രോസസ്സ് ചെയ്യുക
3. **max_tokens ക്രമീകരിക്കുക**: കുറവായാൽ വേഗത്തിലുള്ള പ്രതികരണങ്ങൾ
4. **മോഡലുകൾ മുൻകൂട്ടി ലോഡ് ചെയ്യുക**: ഉത്പാദന ഉപയോഗത്തിന് മുമ്പ് ഡൗൺലോഡ് ചെയ്യുക
5. **ഉപയോഗം നിരീക്ഷിക്കുക**: `SHOW_USAGE=1` ഉപയോഗിച്ച് ടോക്കണുകൾ ട്രാക്ക് ചെയ്യുക

## വിഭവങ്ങൾ

- **GitHub**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Discord**: https://aka.ms/foundry-local-discord
- **Issues**: https://github.com/microsoft/Foundry-Local/issues

---

**ക്വിക്ക് സ്റ്റാർട്ട്:**
```bash
# Install everything
winget install Microsoft.FoundryLocal
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"

# Test in Python
python -c "from foundry_local_sdk import Configuration, FoundryLocalManager; from openai import OpenAI; web=Configuration.WebService(urls='http://127.0.0.1:0'); FoundryLocalManager.initialize(Configuration(app_name='workshop', web=web)); m=FoundryLocalManager.instance; model=m.catalog.get_model('qwen3-0.6b'); model.download(); model.load(); m.start_web_service(); c=OpenAI(base_url=m.urls[0]+'/v1', api_key='none'); r=c.chat.completions.create(model=model.id, messages=[{'role':'user','content':'Hi'}]); print(r.choices[0].message.content)"
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->