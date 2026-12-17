# पर्यावरण कॉन्फिगरेशन मार्गदर्शक

## आढावा

वर्कशॉप नमुन्यांमध्ये कॉन्फिगरेशनसाठी पर्यावरण चल वापरले जातात; ते रिपॉझिटरीच्या मूळ ठिकाणी असलेल्या `.env` फाइलमध्ये केंद्रीकृत आहेत. यामुळे कोडमध्ये बदल न करता सहज सानुकूलन करता येते.

## त्वरित सुरुवात

### १. पूर्वतयारी तपासा

```bash
# Check Foundry Local is installed
foundry --version

# Check service is running
foundry server status

# Load a model
foundry run qwen3-0.6b
```

### २. पर्यावरण कॉन्फिगर करा

ही `.env` फाइल आधीपासूनच योग्य डीफॉल्ट सेटिंग्जसह कॉन्फिगर केलेली आहे. बहुतांश वापरकर्त्यांना काहीही बदलण्याची गरज नाही.

**ऐच्छिक**: सेटिंग्ज तपासा आणि सानुकूलित करा:
```bash
# Edit .env file
notepad .env  # Windows
nano .env     # macOS/Linux
```

### ३. कॉन्फिगरेशन लागू करा

**Python स्क्रिप्टसाठी:**
```bash
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
# Environment variables automatically loaded
```

**नोटबुकसाठी:**
```python
# Restart kernel after .env changes
# Variables are loaded when cells execute
```

## पर्यावरण चल संदर्भ

### मुख्य कॉन्फिगरेशन

| चल | डीफॉल्ट | वर्णन |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | `qwen3-0.6b` | नमुन्यांसाठी डीफॉल्ट मॉडेल |
| `FOUNDRY_LOCAL_ENDPOINT` | (रिक्त) | विद्यमान OpenAI-सुसंगत सेवेशी कनेक्ट करा |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | ऐच्छिक स्थानिक SDK वेब-सेवा बाइंड URL |
| `PYTHONPATH` | वर्कशॉपचे मार्ग | Python मॉड्यूल शोध मार्ग |

**कधी सेट करावे FOUNDRY_LOCAL_ENDPOINT:**
- रिमोट Foundry Local इंस्टन्स
- लूपबॅक नसलेल्या होस्टसाठी HTTPS वापरा; HTTP फक्त localhost किंवा लूपबॅक IP साठी स्वीकारले जाते.

**उदाहरण:**
```bash
# Local custom bind port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Remote instance
FOUNDRY_LOCAL_ENDPOINT=https://192.168.1.50:<port>/v1
```

### सत्र-विशिष्ट चल

#### सत्र 02: RAG पाइपलाइन
| चल | डीफॉल्ट | उद्देश |
|----------|---------|---------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | एम्बेडिंग मॉडेल |
| `RAG_QUESTION` | आधीपासून कॉन्फिगर केलेले | चाचणी प्रश्न |

#### सत्र 03: बेंचमार्किंग
| चल | डीफॉल्ट | उद्देश |
|----------|---------|---------|
| `BENCH_MODELS` | `qwen3-0.6b,qwen2.5-0.5b` | बेंचमार्क करायची मॉडेल्स |
| `BENCH_ROUNDS` | `3` | प्रत्येक मॉडेलसाठी पुनरावृत्ती |
| `BENCH_PROMPT` | आधीपासून कॉन्फिगर केलेले | चाचणी प्रॉम्प्ट |
| `BENCH_STREAM` | `0` | पहिल्या टोकनचा विलंब मोजा |

#### सत्र 04: मॉडेल तुलना
| चल | डीफॉल्ट | उद्देश |
|----------|---------|---------|
| `SLM_ALIAS` | `qwen3-0.6b` | लहान भाषा मॉडेल |
| `LLM_ALIAS` | `qwen2.5-7b` | मोठे भाषा मॉडेल |
| `COMPARE_PROMPT` | आधीपासून कॉन्फिगर केलेले | तुलना प्रॉम्प्ट |
| `COMPARE_RETRIES` | `2` | पुन्हा प्रयत्नांची संख्या |

#### सत्र 05: बहु-एजंट ऑर्केस्ट्रेशन
| चल | डीफॉल्ट | उद्देश |
|----------|---------|---------|
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | संशोधक एजंटचे मॉडेल |
| `AGENT_MODEL_EDITOR` | `qwen3-0.6b` | संपादक एजंटचे मॉडेल |
| `AGENT_QUESTION` | आधीपासून कॉन्फिगर केलेले | चाचणी प्रश्न |

### विश्वसनीयता कॉन्फिगरेशन

| चल | डीफॉल्ट | उद्देश |
|----------|---------|---------|
| `SHOW_USAGE` | `1` | टोकनचा वापर प्रिंट करा |
| `RETRY_ON_FAIL` | `1` | पुन्हा प्रयत्न करण्याचे लॉजिक सक्षम करा |
| `RETRY_BACKOFF` | `1.0` | पुन्हा प्रयत्नांमधील विलंब (सेकंद) |

## सामान्य कॉन्फिगरेशन्स

### विकास सेटअप (जलद पुनरावृत्ती)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen3-0.6b
BENCH_MODELS=qwen3-0.6b
SHOW_USAGE=1
```

### उत्पादन सेटअप (गुणवत्तेला प्राधान्य)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen2.5-7b
AGENT_MODEL_PRIMARY=phi-4-mini
AGENT_MODEL_EDITOR=qwen2.5-7b
SHOW_USAGE=0
```

### बेंचमार्किंग सेटअप
```bash
BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b,qwen2.5-7b
BENCH_ROUNDS=5
BENCH_STREAM=1
```

### बहु-एजंट विशेषीकरण
```bash
AGENT_MODEL_PRIMARY=qwen3-0.6b        # Small default model
AGENT_MODEL_EDITOR=qwen2.5-7b         # Quality for editing
```

### रिमोट विकास
```bash
FOUNDRY_LOCAL_ENDPOINT=https://dev-server.local:<port>/v1
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
```

## शिफारस केलेली मॉडेल्स

### वापराच्या प्रकारानुसार

**सर्वसाधारण वापरासाठी:**
- `phi-4-mini` - गुणवत्ता आणि वेग यांचा समतोल

**जलद प्रतिसाद:**
- `qwen2.5-0.5b` - अतिशय जलद, वर्गीकरणासाठी उत्तम
- `phi-4-mini` - चांगल्या गुणवत्तेसह जलद

**उच्च गुणवत्ता:**
- `qwen2.5-7b` - सर्वोत्तम गुणवत्ता, अधिक संसाधनांचा वापर
- `phi-4-mini` - चांगली गुणवत्ता, कमी संसाधने

**कोड निर्मिती:**
- `qwen2.5-coder-0.5b` - कोडसाठी विशेषीकृत
- `phi-4-mini` - सर्वसाधारण वापरासाठी कोडिंग

### उपलब्ध संसाधनांनुसार

**कमी संसाधने (< 8GB RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-0.5b
SLM_ALIAS=qwen2.5-0.5b
LLM_ALIAS=phi-4-mini
```

**मध्यम संसाधने (8-16GB RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=phi-4-mini
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-7b
```

**अधिक संसाधने (16GB+ RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-7b
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-14b
```

## प्रगत कॉन्फिगरेशन

### सानुकूल एंडपॉइंट्स

```bash
# Connect to an existing service
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>

# Remote staging service
FOUNDRY_LOCAL_ENDPOINT=https://staging.internal:<port>/v1

# Remote production service
FOUNDRY_LOCAL_ENDPOINT=https://prod.internal:<port>/v1

# To change the local SDK service's listening address instead:
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>
```

### तापमान आणि सॅम्पलिंग (कोडमध्ये ओव्हरराइड करा)

```python
# In your scripts/notebooks
os.environ['TEMPERATURE'] = '0.7'
os.environ['TOP_P'] = '0.9'
```

### Azure OpenAI हायब्रिड सेटअप

```bash
# Use local for development
FOUNDRY_LOCAL_ALIAS=phi-4-mini

# Configure Azure for production fallback
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
AZURE_OPENAI_API_KEY=your-key-here
```

Azure क्लाउड नमुन्यांमध्ये सर्वसाधारण उपलब्धतेतील Foundry Models v1 API वापरला जातो, जो येथे उपलब्ध आहे
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; कोणतीही दिनांकित `api-version` सेटिंग आवश्यक नाही.
पहा [v1 API जीवनचक्र](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

## समस्यानिवारण

### पर्यावरण चल लोड झाले नाहीत

**लक्षणे:**
- स्क्रिप्टमध्ये चुकीची मॉडेल्स वापरली जातात
- कनेक्शन त्रुटी
- चल ओळखले जात नाहीत

**उपाय:**
```bash
# 1. Verify .env exists in repository root
ls -la .env  # macOS/Linux
dir .env     # Windows

# 2. Check file is not .env.txt (Windows)
# Ensure no hidden extension

# 3. For notebooks: Restart kernel
# Kernel > Restart

# 4. For scripts: Check working directory
pwd  # Should be in Workshop or repository root
```

### सेवा कनेक्शन समस्या

**लक्षणे:**
- "कनेक्शन नाकारले" अशा त्रुटी
- "सेवा उपलब्ध नाही"
- कालबाह्यतेच्या त्रुटी

**उपाय:**
```bash
# 1. Check service status
foundry server status

# 2. Start if not running
foundry server start

# 3. Verify endpoint
# Check port in status output
foundry server status | grep "Port"

# 4. Update .env if needed
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>
```

### मॉडेल सापडले नाही

**लक्षणे:**
- "मॉडेल सापडले नाही" अशा त्रुटी
- "अलियास ओळखला गेला नाही"

**उपाय:**
```bash
# 1. List available models
foundry model list

# 2. Load required model
foundry run phi-4-mini

# 3. Update .env with available model
FOUNDRY_LOCAL_ALIAS=<available-model>
```

### इम्पोर्ट त्रुटी

**लक्षणे:**
- "मॉड्यूल सापडले नाही" अशा त्रुटी

**उपाय:**

```bash
# 1. Activate virtual environment
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# 2. Install dependencies
pip install -r requirements.txt
```

## कॉन्फिगरेशनची चाचणी

### पर्यावरण लोडिंगची पडताळणी करा

```python
# test_env.py
import os
from dotenv import load_dotenv

load_dotenv()

print("Core Configuration:")
print(f"  FOUNDRY_LOCAL_ALIAS: {os.getenv('FOUNDRY_LOCAL_ALIAS')}")
print(f"  FOUNDRY_LOCAL_ENDPOINT: {os.getenv('FOUNDRY_LOCAL_ENDPOINT') or 'auto'}")

print("\nSession 04:")
print(f"  SLM_ALIAS: {os.getenv('SLM_ALIAS')}")
print(f"  LLM_ALIAS: {os.getenv('LLM_ALIAS')}")

print("\nSession 05:")
print(f"  AGENT_MODEL_PRIMARY: {os.getenv('AGENT_MODEL_PRIMARY')}")
print(f"  AGENT_MODEL_EDITOR: {os.getenv('AGENT_MODEL_EDITOR')}")
```

### Foundry Local कनेक्शनची चाचणी करा

```python
# test_connection.py
import os
from foundry_local_sdk import Configuration, FoundryLocalManager

alias = os.getenv('FOUNDRY_LOCAL_ALIAS', 'qwen3-0.6b')
endpoint = os.getenv('FOUNDRY_LOCAL_BIND_URL', 'http://127.0.0.1:0').rstrip('/')
if endpoint.endswith('/v1'):
    endpoint = endpoint[:-3]

try:
    config = Configuration(
        app_name="edgeai-for-beginners-workshop",
        web=Configuration.WebService(urls=endpoint),
    )
    FoundryLocalManager.initialize(config)
    manager = FoundryLocalManager.instance
    model = manager.catalog.get_model(alias)
    if model is None:
        raise ValueError(f"Model {alias!r} was not found in the catalog")
    model.download()
    model.load()
    manager.start_web_service()
    print(f"✓ Connected to {manager.urls[0]}/v1")
    print(f"✓ Model: {model.id}")
except Exception as e:
    print(f"✗ Connection failed: {e}")
```

## सुरक्षा सर्वोत्तम पद्धती

### १. गुपिते कधीही कमिट करू नका

```bash
# .gitignore should include:
.env
.env.local
*.key
```

### २. स्वतंत्र .env फाइल्स वापरा

```bash
.env              # Default configuration
.env.local        # Local overrides (gitignored)
.env.production   # Production config (secure storage)
```

### ३. API कीज बदला

```bash
# For Azure OpenAI or other cloud services
# Regularly rotate keys and update .env
```

### ४. पर्यावरणानुसार कॉन्फिगरेशन वापरा

```bash
# Connect to an existing development service
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1

# Or bind the local SDK web service to a custom port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Production (use secrets management)
FOUNDRY_LOCAL_ENDPOINT=${PROD_FOUNDRY_ENDPOINT}
```

## SDK दस्तऐवजीकरण

- **मुख्य रिपॉझिटरी**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **API दस्तऐवजीकरण**: नवीनतम माहितीसाठी SDK रिपॉझिटरी तपासा

## अतिरिक्त संसाधने

- `QUICK_START.md` - सुरुवातीसाठी मार्गदर्शक
- `Workshop/samples/*/README.md` - नमुन्यांनुसार मार्गदर्शक

---

**शेवटचे अद्यतन**: 2025-01-08  
**आवृत्ती**: 2.0  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->