# वातावरण कन्फिगरेसन मार्गदर्शिका

## अवलोकन

वर्कशपका नमुनाहरूले कन्फिगरेसनका लागि वातावरण चरहरू प्रयोग गर्छन्, जुन केन्द्रीकृत रूपमा `.env` रिपोजिटरीको मूलमा रहेको फाइलमा राखिएका छन्। यसले कोड परिवर्तन नगरी सजिलै अनुकूलन गर्न दिन्छ।

## छिटो सुरु गर्नुहोस्

### १. पूर्वापेक्षाहरू जाँच्नुहोस्

```bash
# Check Foundry Local is installed
foundry --version

# Check service is running
foundry server status

# Load a model
foundry run qwen3-0.6b
```

### २. वातावरण कन्फिगर गर्नुहोस्

यो `.env` फाइलमा उपयुक्त पूर्वनिर्धारित मानहरू पहिले नै कन्फिगर गरिएका छन्। धेरैजसो प्रयोगकर्ताले केही परिवर्तन गर्नुपर्दैन।

**वैकल्पिक**: सेटिङहरू जाँच्नुहोस् र अनुकूलित गर्नुहोस्:
```bash
# Edit .env file
notepad .env  # Windows
nano .env     # macOS/Linux
```

### ३. कन्फिगरेसन लागू गर्नुहोस्

**Python स्क्रिप्टहरूका लागि:**
```bash
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
# Environment variables automatically loaded
```

**नोटबुकहरूका लागि:**
```python
# Restart kernel after .env changes
# Variables are loaded when cells execute
```

## वातावरण चरहरूको सन्दर्भ

### मुख्य कन्फिगरेसन

| चर | पूर्वनिर्धारित मान | विवरण |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | `qwen3-0.6b` | नमुनाहरूका लागि पूर्वनिर्धारित मोडेल |
| `FOUNDRY_LOCAL_ENDPOINT` | (खाली) | पहिल्यै चलिरहेको OpenAI-सँग मिल्दो सेवामा जडान गर्नुहोस् |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | वैकल्पिक स्थानीय SDK वेब-सेवा बाइन्ड URL |
| `PYTHONPATH` | वर्कशपका पथहरू | Python मोड्युल खोज्ने पथ |

**कहिले सेट गर्ने FOUNDRY_LOCAL_ENDPOINT:**
- टाढाको Foundry Local इन्स्ट्यान्स
- लूपब्याक नभएका होस्टहरूका लागि HTTPS प्रयोग गर्नुहोस्; HTTP केवल localhost वा लूपब्याक IP का लागि स्वीकार्य छ।

**उदाहरण:**
```bash
# Local custom bind port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Remote instance
FOUNDRY_LOCAL_ENDPOINT=https://192.168.1.50:<port>/v1
```

### सत्र-विशिष्ट चरहरू

#### सत्र ०२: RAG पाइपलाइन
| चर | पूर्वनिर्धारित मान | उद्देश्य |
|----------|---------|---------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | इम्बेडिङ मोडेल |
| `RAG_QUESTION` | पूर्वकन्फिगर गरिएको | परीक्षण प्रश्न |

#### सत्र ०३: बेन्चमार्किङ
| चर | पूर्वनिर्धारित मान | उद्देश्य |
|----------|---------|---------|
| `BENCH_MODELS` | `qwen3-0.6b,qwen2.5-0.5b` | बेन्चमार्क गरिने मोडेलहरू |
| `BENCH_ROUNDS` | `3` | प्रति मोडेल पुनरावृत्तिहरू |
| `BENCH_PROMPT` | पूर्वकन्फिगर गरिएको | परीक्षण प्रम्प्ट |
| `BENCH_STREAM` | `0` | पहिलो टोकनको विलम्बता मापन गर्नुहोस् |

#### सत्र ०४: मोडेल तुलना
| चर | पूर्वनिर्धारित मान | उद्देश्य |
|----------|---------|---------|
| `SLM_ALIAS` | `qwen3-0.6b` | सानो भाषा मोडेल |
| `LLM_ALIAS` | `qwen2.5-7b` | ठूलो भाषा मोडेल |
| `COMPARE_PROMPT` | पूर्वकन्फिगर गरिएको | तुलना प्रम्प्ट |
| `COMPARE_RETRIES` | `2` | पुनःप्रयासका प्रयासहरू |

#### सत्र ०५: बहु-एजेन्ट समन्वय
| चर | पूर्वनिर्धारित मान | उद्देश्य |
|----------|---------|---------|
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | अनुसन्धानकर्ता एजेन्ट मोडेल |
| `AGENT_MODEL_EDITOR` | `qwen3-0.6b` | सम्पादक एजेन्ट मोडेल |
| `AGENT_QUESTION` | पूर्वकन्फिगर गरिएको | परीक्षण प्रश्न |

### विश्वसनीयता कन्फिगरेसन

| चर | पूर्वनिर्धारित मान | उद्देश्य |
|----------|---------|---------|
| `SHOW_USAGE` | `1` | टोकन प्रयोग प्रिन्ट गर्नुहोस् |
| `RETRY_ON_FAIL` | `1` | पुनःप्रयास तर्क सक्षम गर्नुहोस् |
| `RETRY_BACKOFF` | `1.0` | पुनःप्रयास विलम्ब (सेकेन्ड) |

## सामान्य कन्फिगरेसनहरू

### विकास सेटअप (छिटो पुनरावृत्ति)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen3-0.6b
BENCH_MODELS=qwen3-0.6b
SHOW_USAGE=1
```

### उत्पादन सेटअप (गुणस्तरमा जोड)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen2.5-7b
AGENT_MODEL_PRIMARY=phi-4-mini
AGENT_MODEL_EDITOR=qwen2.5-7b
SHOW_USAGE=0
```

### बेन्चमार्किङ सेटअप
```bash
BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b,qwen2.5-7b
BENCH_ROUNDS=5
BENCH_STREAM=1
```

### बहु-एजेन्ट विशेषज्ञता
```bash
AGENT_MODEL_PRIMARY=qwen3-0.6b        # Small default model
AGENT_MODEL_EDITOR=qwen2.5-7b         # Quality for editing
```

### टाढाबाट विकास
```bash
FOUNDRY_LOCAL_ENDPOINT=https://dev-server.local:<port>/v1
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
```

## सिफारिस गरिएका मोडेलहरू

### प्रयोगअनुसार

**सामान्य प्रयोजन:**
- `phi-4-mini` - गुणस्तर र गतिबीच सन्तुलन

**छिटो प्रतिक्रिया:**
- `qwen2.5-0.5b` - अति छिटो, वर्गीकरणका लागि राम्रो
- `phi-4-mini` - राम्रो गुणस्तरसहित छिटो

**उच्च गुणस्तर:**
- `qwen2.5-7b` - उत्कृष्ट गुणस्तर, तर बढी स्रोत खपत
- `phi-4-mini` - राम्रो गुणस्तर, कम स्रोत खपत

**कोड सिर्जना:**
- `qwen2.5-coder-0.5b` - कोडका लागि विशेष रूपमा बनाइएको
- `phi-4-mini` - सामान्य प्रयोजनको कोडिङ

### उपलब्ध स्रोतअनुसार

**कम स्रोत (< ८GB RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-0.5b
SLM_ALIAS=qwen2.5-0.5b
LLM_ALIAS=phi-4-mini
```

**मध्यम स्रोत (८–१६GB RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=phi-4-mini
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-7b
```

**उच्च स्रोत (१६GB+ RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-7b
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-14b
```

## उन्नत कन्फिगरेसन

### अनुकूलित एन्डपोइन्टहरू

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

### तापक्रम र नमुना छनोट (कोडमा ओभरराइड गर्नुहोस्)

```python
# In your scripts/notebooks
os.environ['TEMPERATURE'] = '0.7'
os.environ['TOP_P'] = '0.9'
```

### Azure OpenAI हाइब्रिड सेटअप

```bash
# Use local for development
FOUNDRY_LOCAL_ALIAS=phi-4-mini

# Configure Azure for production fallback
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
AZURE_OPENAI_API_KEY=your-key-here
```

Azure क्लाउडका नमुनाहरूले सामान्य रूपमा उपलब्ध Foundry Models v1 API प्रयोग गर्छन्, जुन यहाँ उपलब्ध छ
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; मिति-युक्त `api-version` सेटिङ आवश्यक छैन।
हेर्नुहोस् [v1 API जीवनचक्र](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

## समस्या निवारण

### वातावरण चरहरू लोड भएनन्

**लक्षणहरू:**
- स्क्रिप्टहरूले गलत मोडेल प्रयोग गर्छन्
- जडानसम्बन्धी त्रुटिहरू
- चरहरू पहिचान भएनन्

**समाधानहरू:**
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

### सेवा जडानसम्बन्धी समस्याहरू

**लक्षणहरू:**
- "जडान अस्वीकार गरियो" त्रुटिहरू
- "सेवा उपलब्ध छैन"
- समयसीमा नाघ्ने त्रुटिहरू

**समाधानहरू:**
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

### मोडेल फेला परेन

**लक्षणहरू:**
- "मोडेल फेला परेन" त्रुटिहरू
- "उपनाम पहिचान भएन"

**समाधानहरू:**
```bash
# 1. List available models
foundry model list

# 2. Load required model
foundry run phi-4-mini

# 3. Update .env with available model
FOUNDRY_LOCAL_ALIAS=<available-model>
```

### आयातसम्बन्धी त्रुटिहरू

**लक्षणहरू:**
- "मोड्युल फेला परेन" त्रुटिहरू

**समाधानहरू:**

```bash
# 1. Activate virtual environment
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# 2. Install dependencies
pip install -r requirements.txt
```

## कन्फिगरेसन परीक्षण

### वातावरण लोड भएको पुष्टि गर्नुहोस्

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

### Foundry Local जडान परीक्षण गर्नुहोस्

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

## सुरक्षासम्बन्धी उत्तम अभ्यासहरू

### १. गोप्य जानकारी कहिल्यै कमिट नगर्नुहोस्

```bash
# .gitignore should include:
.env
.env.local
*.key
```

### २. छुट्टाछुट्टै .env फाइलहरू प्रयोग गर्नुहोस्

```bash
.env              # Default configuration
.env.local        # Local overrides (gitignored)
.env.production   # Production config (secure storage)
```

### ३. API कीहरू परिवर्तन गर्नुहोस्

```bash
# For Azure OpenAI or other cloud services
# Regularly rotate keys and update .env
```

### ४. वातावरणअनुसारको कन्फिगरेसन प्रयोग गर्नुहोस्

```bash
# Connect to an existing development service
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1

# Or bind the local SDK web service to a custom port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Production (use secrets management)
FOUNDRY_LOCAL_ENDPOINT=${PROD_FOUNDRY_ENDPOINT}
```

## SDK कागजातहरू

- **मुख्य रिपोजिटरी**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **API कागजातहरू**: नवीनतम जानकारीका लागि SDK रिपोजिटरी हेर्नुहोस्

## थप स्रोतहरू

- `QUICK_START.md` - सुरु गर्ने मार्गदर्शिका
- `Workshop/samples/*/README.md` - नमुनाअनुसारका मार्गदर्शिकाहरू

---

**अन्तिम अद्यावधिक**: 2025-01-08  
**संस्करण**: 2.0  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->