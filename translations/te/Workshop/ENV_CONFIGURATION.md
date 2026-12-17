# పర్యావరణ కాన్ఫిగరేషన్ మార్గదర్శిని

## సారాంశం

Workshop నమూనాలు కాన్ఫిగరేషన్ కోసం పర్యావరణ వేరియబుల్స్‌ను ఉపయోగిస్తాయి; అవి కేంద్రీకృతమై ఉన్నది `.env` రిపాజిటరీ రూట్‌లోని ఫైల్‌లో. కోడ్‌ను మార్చకుండానే సులభంగా అనుకూలీకరించడానికి ఇది వీలు కల్పిస్తుంది.

## త్వరిత ప్రారంభం

### 1. ముందస్తు అవసరాలను నిర్ధారించండి

```bash
# Check Foundry Local is installed
foundry --version

# Check service is running
foundry server status

# Load a model
foundry run qwen3-0.6b
```

### 2. పర్యావరణాన్ని కాన్ఫిగర్ చేయండి

ఈ `.env` ఫైల్‌లో ఇప్పటికే అనుకూలమైన డిఫాల్ట్‌లు కాన్ఫిగర్ చేయబడ్డాయి. చాలామంది వినియోగదారులు ఏదీ మార్చాల్సిన అవసరం ఉండదు.

**ఐచ్ఛికం**: సెట్టింగ్‌లను సమీక్షించి అనుకూలీకరించండి:
```bash
# Edit .env file
notepad .env  # Windows
nano .env     # macOS/Linux
```

### 3. కాన్ఫిగరేషన్‌ను వర్తింపజేయండి

**Python స్క్రిప్ట్‌ల కోసం:**
```bash
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
# Environment variables automatically loaded
```

**నోట్‌బుక్‌ల కోసం:**
```python
# Restart kernel after .env changes
# Variables are loaded when cells execute
```

## పర్యావరణ వేరియబుల్స్ సూచిక

### ప్రధాన కాన్ఫిగరేషన్

| వేరియబుల్ | డిఫాల్ట్ | వివరణ |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | `qwen3-0.6b` | నమూనాల కోసం డిఫాల్ట్ మోడల్ |
| `FOUNDRY_LOCAL_ENDPOINT` | (ఖాళీ) | ఇప్పటికే ఉన్న OpenAI-అనుకూల సేవకు కనెక్ట్ అవ్వండి |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | ఐచ్ఛిక స్థానిక SDK వెబ్-సేవ బైండ్ URL |
| `PYTHONPATH` | Workshop మార్గాలు | Python మాడ్యూల్ శోధన మార్గం |

**ఎప్పుడు సెట్ చేయాలి FOUNDRY_LOCAL_ENDPOINT:**
- రిమోట్ Foundry Local ఇన్‌స్టాన్స్
- లూప్‌బ్యాక్ కాని హోస్ట్‌ల కోసం HTTPS ఉపయోగించండి; localhost లేదా లూప్‌బ్యాక్ IP కోసం మాత్రమే HTTP అనుమతించబడుతుంది.

**ఉదాహరణ:**
```bash
# Local custom bind port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Remote instance
FOUNDRY_LOCAL_ENDPOINT=https://192.168.1.50:<port>/v1
```

### సెషన్-నిర్దిష్ట వేరియబుల్స్

#### సెషన్ 02: RAG పైప్‌లైన్
| వేరియబుల్ | డిఫాల్ట్ | ఉద్దేశ్యం |
|----------|---------|---------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | ఎంబెడ్డింగ్ మోడల్ |
| `RAG_QUESTION` | ముందే కాన్ఫిగర్ చేయబడింది | పరీక్ష ప్రశ్న |

#### సెషన్ 03: బెంచ్‌మార్కింగ్
| వేరియబుల్ | డిఫాల్ట్ | ఉద్దేశ్యం |
|----------|---------|---------|
| `BENCH_MODELS` | `qwen3-0.6b,qwen2.5-0.5b` | బెంచ్‌మార్క్ చేయాల్సిన మోడళ్లు |
| `BENCH_ROUNDS` | `3` | ప్రతి మోడల్‌కు పునరావృతాలు |
| `BENCH_PROMPT` | ముందే కాన్ఫిగర్ చేయబడింది | పరీక్ష ప్రాంప్ట్ |
| `BENCH_STREAM` | `0` | మొదటి టోకెన్ లేటెన్సీని కొలవండి |

#### సెషన్ 04: మోడల్ పోలిక
| వేరియబుల్ | డిఫాల్ట్ | ఉద్దేశ్యం |
|----------|---------|---------|
| `SLM_ALIAS` | `qwen3-0.6b` | చిన్న భాషా మోడల్ |
| `LLM_ALIAS` | `qwen2.5-7b` | పెద్ద భాషా మోడల్ |
| `COMPARE_PROMPT` | ముందే కాన్ఫిగర్ చేయబడింది | పోలిక ప్రాంప్ట్ |
| `COMPARE_RETRIES` | `2` | మళ్లీ ప్రయత్నించే ప్రయత్నాలు |

#### సెషన్ 05: బహుళ-ఏజెంట్ సమన్వయం
| వేరియబుల్ | డిఫాల్ట్ | ఉద్దేశ్యం |
|----------|---------|---------|
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | పరిశోధక ఏజెంట్ మోడల్ |
| `AGENT_MODEL_EDITOR` | `qwen3-0.6b` | సంపాదక ఏజెంట్ మోడల్ |
| `AGENT_QUESTION` | ముందే కాన్ఫిగర్ చేయబడింది | పరీక్ష ప్రశ్న |

### విశ్వసనీయత కాన్ఫిగరేషన్

| వేరియబుల్ | డిఫాల్ట్ | ఉద్దేశ్యం |
|----------|---------|---------|
| `SHOW_USAGE` | `1` | టోకెన్ వినియోగాన్ని ప్రింట్ చేయండి |
| `RETRY_ON_FAIL` | `1` | మళ్లీ ప్రయత్నించే లాజిక్‌ను ప్రారంభించండి |
| `RETRY_BACKOFF` | `1.0` | మళ్లీ ప్రయత్నించే విరామం (సెకన్లు) |

## సాధారణ కాన్ఫిగరేషన్‌లు

### అభివృద్ధి సెటప్ (వేగవంతమైన పునరావృతాలు)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen3-0.6b
BENCH_MODELS=qwen3-0.6b
SHOW_USAGE=1
```

### ప్రొడక్షన్ సెటప్ (నాణ్యతకు ప్రాధాన్యం)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen2.5-7b
AGENT_MODEL_PRIMARY=phi-4-mini
AGENT_MODEL_EDITOR=qwen2.5-7b
SHOW_USAGE=0
```

### బెంచ్‌మార్కింగ్ సెటప్
```bash
BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b,qwen2.5-7b
BENCH_ROUNDS=5
BENCH_STREAM=1
```

### బహుళ-ఏజెంట్ ప్రత్యేకీకరణ
```bash
AGENT_MODEL_PRIMARY=qwen3-0.6b        # Small default model
AGENT_MODEL_EDITOR=qwen2.5-7b         # Quality for editing
```

### రిమోట్ అభివృద్ధి
```bash
FOUNDRY_LOCAL_ENDPOINT=https://dev-server.local:<port>/v1
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
```

## సిఫార్సు చేయబడిన మోడళ్లు

### వినియోగ సందర్భం ఆధారంగా

**సాధారణ ప్రయోజనాల కోసం:**
- `phi-4-mini` - నాణ్యత మరియు వేగం మధ్య సమతుల్యత

**వేగవంతమైన ప్రతిస్పందనలు:**
- `qwen2.5-0.5b` - చాలా వేగంగా ఉంటుంది, వర్గీకరణకు అనుకూలం
- `phi-4-mini` - మంచి నాణ్యతతో వేగంగా ఉంటుంది

**అధిక నాణ్యత:**
- `qwen2.5-7b` - అత్యుత్తమ నాణ్యత, ఎక్కువ వనరుల వినియోగం
- `phi-4-mini` - మంచి నాణ్యత, తక్కువ వనరుల వినియోగం

**కోడ్ ఉత్పత్తి:**
- `qwen2.5-coder-0.5b` - కోడ్ కోసం ప్రత్యేకంగా రూపొందించబడింది
- `phi-4-mini` - సాధారణ ప్రయోజనాల కోడింగ్

### వనరుల లభ్యత ఆధారంగా

**తక్కువ వనరులు (< 8GB RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-0.5b
SLM_ALIAS=qwen2.5-0.5b
LLM_ALIAS=phi-4-mini
```

**మధ్యస్థ వనరులు (8-16GB RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=phi-4-mini
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-7b
```

**అధిక వనరులు (16GB+ RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-7b
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-14b
```

## అధునాతన కాన్ఫిగరేషన్

### అనుకూల ఎండ్‌పాయింట్లు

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

### ఉష్ణోగ్రత మరియు నమూనా ఎంపిక (కోడ్‌లో ఓవర్‌రైడ్ చేయండి)

```python
# In your scripts/notebooks
os.environ['TEMPERATURE'] = '0.7'
os.environ['TOP_P'] = '0.9'
```

### Azure OpenAI హైబ్రిడ్ సెటప్

```bash
# Use local for development
FOUNDRY_LOCAL_ALIAS=phi-4-mini

# Configure Azure for production fallback
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
AZURE_OPENAI_API_KEY=your-key-here
```

Azure క్లౌడ్ నమూనాలు సాధారణంగా అందుబాటులో ఉన్న Foundry Models v1 APIని ఉపయోగిస్తాయి; అది అందుబాటులో ఉంది
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; తేదీతో కూడిన `api-version` సెట్టింగ్ అవసరం లేదు.
చూడండి [v1 API జీవితచక్రం](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

## సమస్య పరిష్కారం

### పర్యావరణ వేరియబుల్స్ లోడ్ కాలేదు

**లక్షణాలు:**
- స్క్రిప్ట్‌లు తప్పు మోడళ్లను ఉపయోగిస్తున్నాయి
- కనెక్షన్ లోపాలు
- వేరియబుల్స్ గుర్తించబడలేదు

**పరిష్కారాలు:**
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

### సేవ కనెక్షన్ సమస్యలు

**లక్షణాలు:**
- "కనెక్షన్ నిరాకరించబడింది" అనే లోపాలు
- "సేవ అందుబాటులో లేదు"
- సమయ పరిమితి లోపాలు

**పరిష్కారాలు:**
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

### మోడల్ కనుగొనబడలేదు

**లక్షణాలు:**
- "మోడల్ కనుగొనబడలేదు" అనే లోపాలు
- "అలియాస్ గుర్తించబడలేదు"

**పరిష్కారాలు:**
```bash
# 1. List available models
foundry model list

# 2. Load required model
foundry run phi-4-mini

# 3. Update .env with available model
FOUNDRY_LOCAL_ALIAS=<available-model>
```

### ఇంపోర్ట్ లోపాలు

**లక్షణాలు:**
- "మాడ్యూల్ కనుగొనబడలేదు" అనే లోపాలు

**పరిష్కారాలు:**

```bash
# 1. Activate virtual environment
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# 2. Install dependencies
pip install -r requirements.txt
```

## కాన్ఫిగరేషన్‌ను పరీక్షించడం

### పర్యావరణ లోడింగ్‌ను నిర్ధారించండి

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

### Foundry Local కనెక్షన్‌ను పరీక్షించండి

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

## భద్రతకు సంబంధించిన ఉత్తమ పద్ధతులు

### 1. రహస్య సమాచారాన్ని ఎప్పుడూ కమిట్ చేయవద్దు

```bash
# .gitignore should include:
.env
.env.local
*.key
```

### 2. వేర్వేరు .env ఫైల్‌లను ఉపయోగించండి

```bash
.env              # Default configuration
.env.local        # Local overrides (gitignored)
.env.production   # Production config (secure storage)
```

### 3. API కీలను మార్చండి

```bash
# For Azure OpenAI or other cloud services
# Regularly rotate keys and update .env
```

### 4. పర్యావరణానికి అనుగుణమైన కాన్ఫిగరేషన్‌ను ఉపయోగించండి

```bash
# Connect to an existing development service
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1

# Or bind the local SDK web service to a custom port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Production (use secrets management)
FOUNDRY_LOCAL_ENDPOINT=${PROD_FOUNDRY_ENDPOINT}
```

## SDK డాక్యుమెంటేషన్

- **ప్రధాన రిపాజిటరీ**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **API డాక్యుమెంటేషన్**: తాజా సమాచారం కోసం SDK రిపాజిటరీని చూడండి

## అదనపు వనరులు

- `QUICK_START.md` - ప్రారంభ మార్గదర్శిని
- `Workshop/samples/*/README.md` - నమూనా-నిర్దిష్ట మార్గదర్శకాలు

---

**చివరిగా నవీకరించిన తేదీ**: 2025-01-08  
**వెర్షన్**: 2.0  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->