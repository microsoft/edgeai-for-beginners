# Foundry Local SDK - झटपट संदर्भ

ही उदाहरणे Foundry Local Python SDK 2.5.0 साठी आहेत. हे उत्पादन सर्वसाधारण उपलब्धतेच्या (GA) टप्प्यात आहे, परंतु PyPI
या Python पॅकेजचे वर्गीकरण अल्फा म्हणून करते; Foundry Local CLI पूर्वावलोकन (Preview) टप्प्यात आहे.

## स्थापना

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

## सेवा व्यवस्थापन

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

## मूलभूत वापर पद्धत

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

## स्ट्रीमिंग प्रतिसाद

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

## Workshop Utils (सरलीकृत)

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

## पर्यावरण चल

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

## सामान्य मॉडेल उपनावे

| उपनाव | आकार | यासाठी सर्वोत्तम |
|-------|------|----------|
| `qwen3-0.6b` | 0.6B | CPU वर चालू शकणारा लहान चॅट मॉडेल |
| `phi-4-mini` | ~4B | सर्वसाधारण वापर, सारांशलेखन |
| `phi-3.5-mini` | ~3.5B | कोड, पुनर्रचना |
| `qwen2.5-0.5b` | ~0.5B | जलद वर्गीकरण |
| `qwen2.5-coder-0.5b` | ~0.5B | कोड निर्मिती |
| `qwen3-1.7b` | 1.7B | सर्जनशील लेखन |

## त्रुटी हाताळणी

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

## समस्या निवारण

### कनेक्शन त्रुटी
```bash
# Check service
foundry server status

# Restart
foundry server stop
foundry server start

# Test endpoint
curl http://localhost:<port>/v1/models
```

### मॉडेल सापडले नाही
```bash
# List available
foundry model list

# Download if needed
foundry model download qwen3-0.6b
```

### इम्पोर्ट त्रुटी
```bash
# Reinstall SDK
pip uninstall foundry-local-sdk
pip install foundry-local-sdk==2.5.0
```

## प्रगत: अनेक मॉडेल्स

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

## कार्यक्षमता सुधारण्यासाठी टिपा

1. **कॅश क्लायंट्स**: पुन्हा वापरा `FoundryLocalManager` इन्स्टन्सेस
2. **बॅच विनंत्या**: अनेक प्रॉम्प्ट्सवर क्रमाने प्रक्रिया करा
3. **समायोजित करा max_tokens**: कमी मूल्य = जलद प्रतिसाद
4. **मॉडेल्स आधीच लोड करा**: उत्पादनात वापरण्यापूर्वी डाउनलोड करा
5. **वापरावर लक्ष ठेवा**: याच्या मदतीने टोकन्सचा मागोवा घ्या `SHOW_USAGE=1`

## संसाधने

- **GitHub**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Discord**: https://aka.ms/foundry-local-discord
- **समस्या**: https://github.com/microsoft/Foundry-Local/issues

---

**झटपट सुरुवात:**
```bash
# Install everything
winget install Microsoft.FoundryLocal
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"

# Test in Python
python -c "from foundry_local_sdk import Configuration, FoundryLocalManager; from openai import OpenAI; web=Configuration.WebService(urls='http://127.0.0.1:0'); FoundryLocalManager.initialize(Configuration(app_name='workshop', web=web)); m=FoundryLocalManager.instance; model=m.catalog.get_model('qwen3-0.6b'); model.download(); model.load(); m.start_web_service(); c=OpenAI(base_url=m.urls[0]+'/v1', api_key='none'); r=c.chat.completions.create(model=model.id, messages=[{'role':'user','content':'Hi'}]); print(r.choices[0].message.content)"
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->