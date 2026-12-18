# पर्यावरण कॉन्फ़िगरेशन मार्गदर्शिका

## अवलोकन

Workshop के नमूने कॉन्फ़िगरेशन के लिए पर्यावरण चरों का उपयोग करते हैं, जिन्हें `.env` रिपॉज़िटरी के रूट में मौजूद फ़ाइल में केंद्रीकृत किया गया है। इससे कोड में बदलाव किए बिना आसानी से अनुकूलन किया जा सकता है।

## त्वरित शुरुआत

### 1. पूर्वापेक्षाएँ जाँचें

```bash
# Check Foundry Local is installed
foundry --version

# Check service is running
foundry server status

# Load a model
foundry run qwen3-0.6b
```

### 2. पर्यावरण कॉन्फ़िगर करें

यह `.env` फ़ाइल पहले से ही उचित डिफ़ॉल्ट मानों के साथ कॉन्फ़िगर है। अधिकांश उपयोगकर्ताओं को कुछ भी बदलने की ज़रूरत नहीं होगी।

**वैकल्पिक**: सेटिंग की समीक्षा करें और उन्हें अनुकूलित करें:
```bash
# Edit .env file
notepad .env  # Windows
nano .env     # macOS/Linux
```

### 3. कॉन्फ़िगरेशन लागू करें

**Python स्क्रिप्ट के लिए:**
```bash
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
# Environment variables automatically loaded
```

**नोटबुक के लिए:**
```python
# Restart kernel after .env changes
# Variables are loaded when cells execute
```

## पर्यावरण चरों का संदर्भ

### मुख्य कॉन्फ़िगरेशन

| चर | डिफ़ॉल्ट | विवरण |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | `qwen3-0.6b` | नमूनों के लिए डिफ़ॉल्ट मॉडल |
| `FOUNDRY_LOCAL_ENDPOINT` | (खाली) | किसी मौजूदा OpenAI-संगत सेवा से कनेक्ट करें |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | स्थानीय SDK वेब-सेवा का बाइंड URL वैकल्पिक है |
| `PYTHONPATH` | Workshop पथ | Python मॉड्यूल खोज पथ |

**इसे कब सेट करें FOUNDRY_LOCAL_ENDPOINT:**
- दूरस्थ Foundry Local इंस्टेंस
- लूपबैक नहीं करने वाले होस्ट के लिए HTTPS का उपयोग करें; HTTP केवल localhost या लूपबैक IP के लिए स्वीकार्य है।

**उदाहरण:**
```bash
# Local custom bind port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Remote instance
FOUNDRY_LOCAL_ENDPOINT=https://192.168.1.50:<port>/v1
```

### सत्र-विशिष्ट चर

#### सत्र 02: RAG पाइपलाइन
| चर | डिफ़ॉल्ट | उद्देश्य |
|----------|---------|---------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | एम्बेडिंग मॉडल |
| `RAG_QUESTION` | पहले से कॉन्फ़िगर किया गया | परीक्षण प्रश्न |

#### सत्र 03: बेंचमार्किंग
| चर | डिफ़ॉल्ट | उद्देश्य |
|----------|---------|---------|
| `BENCH_MODELS` | `qwen3-0.6b,qwen2.5-0.5b` | बेंचमार्क किए जाने वाले मॉडल |
| `BENCH_ROUNDS` | `3` | प्रति मॉडल पुनरावृत्तियाँ |
| `BENCH_PROMPT` | पहले से कॉन्फ़िगर किया गया | परीक्षण प्रॉम्प्ट |
| `BENCH_STREAM` | `0` | पहले टोकन की विलंबता मापें |

#### सत्र 04: मॉडल तुलना
| चर | डिफ़ॉल्ट | उद्देश्य |
|----------|---------|---------|
| `SLM_ALIAS` | `qwen3-0.6b` | छोटा भाषा मॉडल |
| `LLM_ALIAS` | `qwen2.5-7b` | बड़ा भाषा मॉडल |
| `COMPARE_PROMPT` | पहले से कॉन्फ़िगर किया गया | तुलना प्रॉम्प्ट |
| `COMPARE_RETRIES` | `2` | पुनः प्रयासों की संख्या |

#### सत्र 05: बहु-एजेंट ऑर्केस्ट्रेशन
| चर | डिफ़ॉल्ट | उद्देश्य |
|----------|---------|---------|
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | शोधकर्ता एजेंट मॉडल |
| `AGENT_MODEL_EDITOR` | `qwen3-0.6b` | संपादक एजेंट मॉडल |
| `AGENT_QUESTION` | पहले से कॉन्फ़िगर किया गया | परीक्षण प्रश्न |

### विश्वसनीयता कॉन्फ़िगरेशन

| चर | डिफ़ॉल्ट | उद्देश्य |
|----------|---------|---------|
| `SHOW_USAGE` | `1` | टोकन उपयोग प्रिंट करें |
| `RETRY_ON_FAIL` | `1` | पुनः प्रयास तर्क सक्षम करें |
| `RETRY_BACKOFF` | `1.0` | पुनः प्रयास के बीच विलंब (सेकंड) |

## सामान्य कॉन्फ़िगरेशन

### विकास सेटअप (तेज़ पुनरावृत्ति)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen3-0.6b
BENCH_MODELS=qwen3-0.6b
SHOW_USAGE=1
```

### प्रोडक्शन सेटअप (गुणवत्ता पर केंद्रित)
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

### बहु-एजेंट विशेषज्ञता
```bash
AGENT_MODEL_PRIMARY=qwen3-0.6b        # Small default model
AGENT_MODEL_EDITOR=qwen2.5-7b         # Quality for editing
```

### दूरस्थ विकास
```bash
FOUNDRY_LOCAL_ENDPOINT=https://dev-server.local:<port>/v1
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
```

## अनुशंसित मॉडल

### उपयोग के अनुसार

**सामान्य प्रयोजन:**
- `phi-4-mini` - गुणवत्ता और गति का संतुलित मेल

**तेज़ प्रतिक्रियाएँ:**
- `qwen2.5-0.5b` - बहुत तेज़, वर्गीकरण के लिए अच्छा
- `phi-4-mini` - अच्छी गुणवत्ता के साथ तेज़

**उच्च गुणवत्ता:**
- `qwen2.5-7b` - सर्वोत्तम गुणवत्ता, लेकिन अधिक संसाधनों का उपयोग
- `phi-4-mini` - अच्छी गुणवत्ता, कम संसाधन

**कोड जनरेशन:**
- `qwen2.5-coder-0.5b` - कोड के लिए विशेषीकृत
- `phi-4-mini` - सामान्य प्रयोजन के कोडिंग कार्यों के लिए

### उपलब्ध संसाधनों के अनुसार

**कम संसाधन (< 8GB RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-0.5b
SLM_ALIAS=qwen2.5-0.5b
LLM_ALIAS=phi-4-mini
```

**मध्यम संसाधन (8-16GB RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=phi-4-mini
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-7b
```

**अधिक संसाधन (16GB+ RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-7b
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-14b
```

## उन्नत कॉन्फ़िगरेशन

### कस्टम एंडपॉइंट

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

### तापमान और सैंपलिंग (कोड में ओवरराइड करें)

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

Azure क्लाउड के नमूने आम तौर पर उपलब्ध Foundry Models v1 API का उपयोग करते हैं, जो यहाँ
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`पर उपलब्ध है; किसी दिनांकित `api-version` सेटिंग की आवश्यकता नहीं है।
देखें [v1 API जीवनचक्र](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

## समस्या निवारण

### पर्यावरण चर लोड नहीं हुए

**लक्षण:**
- स्क्रिप्ट गलत मॉडल का उपयोग करती हैं
- कनेक्शन त्रुटियाँ
- चरों की पहचान नहीं हुई

**समाधान:**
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

### सेवा कनेक्शन संबंधी समस्याएँ

**लक्षण:**
- "कनेक्शन अस्वीकृत" त्रुटियाँ
- "सेवा उपलब्ध नहीं है"
- टाइमआउट त्रुटियाँ

**समाधान:**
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

### मॉडल नहीं मिला

**लक्षण:**
- "मॉडल नहीं मिला" त्रुटियाँ
- "उपनाम की पहचान नहीं हुई"

**समाधान:**
```bash
# 1. List available models
foundry model list

# 2. Load required model
foundry run phi-4-mini

# 3. Update .env with available model
FOUNDRY_LOCAL_ALIAS=<available-model>
```

### इंपोर्ट त्रुटियाँ

**लक्षण:**
- "मॉड्यूल नहीं मिला" त्रुटियाँ

**समाधान:**

```bash
# 1. Activate virtual environment
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# 2. Install dependencies
pip install -r requirements.txt
```

## कॉन्फ़िगरेशन का परीक्षण

### पर्यावरण लोडिंग की पुष्टि करें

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

### Foundry Local कनेक्शन का परीक्षण करें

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

## सुरक्षा के सर्वोत्तम तरीके

### 1. सीक्रेट कभी कमिट न करें

```bash
# .gitignore should include:
.env
.env.local
*.key
```

### 2. अलग-अलग .env फ़ाइलों का उपयोग करें

```bash
.env              # Default configuration
.env.local        # Local overrides (gitignored)
.env.production   # Production config (secure storage)
```

### 3. API कुंजियों को बदलते रहें

```bash
# For Azure OpenAI or other cloud services
# Regularly rotate keys and update .env
```

### 4. पर्यावरण-विशिष्ट कॉन्फ़िगरेशन का उपयोग करें

```bash
# Connect to an existing development service
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1

# Or bind the local SDK web service to a custom port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Production (use secrets management)
FOUNDRY_LOCAL_ENDPOINT=${PROD_FOUNDRY_ENDPOINT}
```

## SDK दस्तावेज़

- **मुख्य रिपॉज़िटरी**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **API दस्तावेज़**: नवीनतम जानकारी के लिए SDK रिपॉज़िटरी देखें

## अतिरिक्त संसाधन

- `QUICK_START.md` - शुरुआत करने की मार्गदर्शिका
- `Workshop/samples/*/README.md` - नमूना-विशिष्ट मार्गदर्शिकाएँ

---

**अंतिम अपडेट**: 2025-01-08  
**संस्करण**: 2.0  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->