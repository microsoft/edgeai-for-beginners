# Foundry Local SDK - ឯកសារយោងរហ័ស

ឧទាហរណ៍ទាំងនេះត្រូវបានបង្កើតឡើងសម្រាប់ Foundry Local Python SDK 2.5.0។ ផលិតផលនេះបានចេញផ្សាយជាទូទៅ (GA) ប៉ុន្តែ PyPI
ចាត់ថ្នាក់កញ្ចប់ Python នេះថាជា Alpha; Foundry Local CLI គឺជា Preview។

## ការដំឡើង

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

## ការគ្រប់គ្រងសេវាកម្ម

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

## លំនាំការប្រើប្រាស់មូលដ្ឋាន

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

## ការឆ្លើយតបស្ទ្រីម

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

## ឧបករណ៍កម្មវិធីរោងចក្រ (បានសម្រួល)

```python
from workshop_utils import chat_once

# ហៅតែមួយជាមួយការផ្ទុកក្នុងមេម៉ូរី និងការព្យាយាមម្ដងទៀត
text, usage = chat_once(
    'phi-4-mini',
    messages=[{"role": "user", "content": "What is AI?"}],
    max_tokens=100,
    temperature=0.7
)

print(text)
print(f"Tokens used: {usage.total_tokens}")
```

## អថេរសហគ្រាស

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

## ឈ្មោះរួមគំរូទូទៅ

| ឈ្មោះកាត់ | ទំហំ | សាកសមបំផុតសម្រាប់ |
|-------|------|----------|
| `qwen3-0.6b` | 0.6B | ការជជែកតូចដែលអាចដំណើរការលើ CPU |
| `phi-4-mini` | ~4B | ការប្រើប្រាស់ទូទៅ ការសង្ខេប |
| `phi-3.5-mini` | ~3.5B | កូដ ការរៀបចំកូដឡើងវិញ |
| `qwen2.5-0.5b` | ~0.5B | ការចាត់ថ្នាក់រហ័ស |
| `qwen2.5-coder-0.5b` | ~0.5B | ការបង្កើតកូដ |
| `qwen3-1.7b` | 1.7B | ការសរសេរបែបច្នៃប្រឌិត |

## ការដោះស្រាយកំហុស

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

## ការដោះស្រាយបញ្ហា

### កំហុសការតភ្ជាប់
```bash
# Check service
foundry server status

# Restart
foundry server stop
foundry server start

# Test endpoint
curl http://localhost:<port>/v1/models
```

### មិនរកឃើញគំរូ
```bash
# List available
foundry model list

# Download if needed
foundry model download qwen3-0.6b
```

### កំហុសនាំចូល
```bash
# Reinstall SDK
pip uninstall foundry-local-sdk
pip install foundry-local-sdk==2.5.0
```

## ជំហានខ្ពស់៖ គំរូច្រើន

```python
from workshop_utils import get_client

# កំណត់ម៉ូដែលច្រើនមុខ
models = ['phi-4-mini', 'qwen2.5-0.5b', 'phi-3.5-mini']

clients = {}
for alias in models:
    manager, client, model_id = get_client(alias)
    clients[alias] = (client, model_id)

# ប្រើម៉ូដែលផ្សេងៗ
for alias, (client, model_id) in clients.items():
    response = client.chat.completions.create(
        model=model_id,
        messages=[{"role": "user", "content": "Hello"}],
        max_tokens=50
    )
    print(f"{alias}: {response.choices[0].message.content}")
```

## គន្លឹះបង្កើតប្រសិទ្ធិភាព

1. **ផ្ទុកទុកអតិថិជន**: ប្រើម៉ូឌែល `FoundryLocalManager` ម្តងហើយប្រើឡើងវិញ
2. **បញ្ចូលការស្នើសុំជាច្រើនជាក្រុម**: ឆ្លើយតបសំណូមពរជាច្រើនជាដំណាក់កាល
3. **កំណត់ max_tokens**: តម្លៃទាប=ឆ្លើយតបរហ័ស
4. **ផ្ទុកគំរូរួចមុន**: ទាញយកមុនប្រើប្រាស់ក្នុងផលិតកម្ម
5. **តាមដានការប្រើប្រាស់**: តាមដានតុកិនជាមួយ `SHOW_USAGE=1`

## ធនធាន

- **GitHub**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Discord**: https://aka.ms/foundry-local-discord
- **បញ្ហា**: https://github.com/microsoft/Foundry-Local/issues

---

**ចាប់ផ្ដើមរហ័ស៖**
```bash
# Install everything
winget install Microsoft.FoundryLocal
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"

# Test in Python
python -c "from foundry_local_sdk import Configuration, FoundryLocalManager; from openai import OpenAI; web=Configuration.WebService(urls='http://127.0.0.1:0'); FoundryLocalManager.initialize(Configuration(app_name='workshop', web=web)); m=FoundryLocalManager.instance; model=m.catalog.get_model('qwen3-0.6b'); model.download(); model.load(); m.start_web_service(); c=OpenAI(base_url=m.urls[0]+'/v1', api_key='none'); r=c.chat.completions.create(model=model.id, messages=[{'role':'user','content':'Hi'}]); print(r.choices[0].message.content)"
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->