# சூழல் உள்ளமைவு வழிகாட்டி

## கண்ணோட்டம்

Workshop மாதிரிகள் உள்ளமைவுக்கு சூழல் மாறிகளைப் பயன்படுத்துகின்றன; அவை மையப்படுத்தப்பட்டுள்ள இடம் `.env` களஞ்சியத்தின் ரூட் கோப்பகத்தில் உள்ள கோப்பு. குறியீட்டை மாற்றாமல் அமைப்புகளை எளிதாகத் தனிப்பயனாக்க இது உதவுகிறது.

## விரைவு தொடக்கம்

### 1. முன்தேவைகளைச் சரிபார்க்கவும்

```bash
# Check Foundry Local is installed
foundry --version

# Check service is running
foundry server status

# Load a model
foundry run qwen3-0.6b
```

### 2. சூழலை உள்ளமைக்கவும்

அந்த `.env` கோப்பு ஏற்கெனவே பொருத்தமான இயல்புநிலை அமைப்புகளுடன் உள்ளமைக்கப்பட்டுள்ளது. பெரும்பாலான பயனர்கள் எதையும் மாற்றத் தேவையில்லை.

**விருப்பத்தேர்வு**: அமைப்புகளை மதிப்பாய்வு செய்து தனிப்பயனாக்கவும்:
```bash
# Edit .env file
notepad .env  # Windows
nano .env     # macOS/Linux
```

### 3. உள்ளமைவைப் பயன்படுத்தவும்

**Python ஸ்கிரிப்டுகளுக்கு:**
```bash
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
# Environment variables automatically loaded
```

**நோட்புக்குகளுக்கு:**
```python
# Restart kernel after .env changes
# Variables are loaded when cells execute
```

## சூழல் மாறிகள் குறிப்பு

### முதன்மை உள்ளமைவு

| மாறி | இயல்புநிலை | விளக்கம் |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | `qwen3-0.6b` | மாதிரிகளுக்கான இயல்புநிலை மாதிரி |
| `FOUNDRY_LOCAL_ENDPOINT` | (காலி) | ஏற்கெனவே உள்ள OpenAI-இணக்கமான சேவையுடன் இணைக்கவும் |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | விருப்பத்தேர்வான உள்ளூர் SDK வலைச்சேவை பிணைப்பு URL |
| `PYTHONPATH` | Workshop பாதைகள் | Python தொகுதி தேடல் பாதை |

**அமைக்க வேண்டிய சூழல்கள் FOUNDRY_LOCAL_ENDPOINT:**
- தொலைநிலை Foundry Local நிகழ்வு
- லூப்பேக் அல்லாத ஹோஸ்ட்களுக்கு HTTPS பயன்படுத்தவும்; HTTP என்பது localhost அல்லது லூப்பேக் IP-க்கு மட்டுமே ஏற்கப்படும்.

**எடுத்துக்காட்டு:**
```bash
# Local custom bind port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Remote instance
FOUNDRY_LOCAL_ENDPOINT=https://192.168.1.50:<port>/v1
```

### அமர்வு சார்ந்த மாறிகள்

#### அமர்வு 02: RAG பைப்லைன்
| மாறி | இயல்புநிலை | நோக்கம் |
|----------|---------|---------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | உட்பொதிவு மாதிரி |
| `RAG_QUESTION` | முன்பே உள்ளமைக்கப்பட்டது | சோதனைக் கேள்வி |

#### அமர்வு 03: தரப்படுத்தல்
| மாறி | இயல்புநிலை | நோக்கம் |
|----------|---------|---------|
| `BENCH_MODELS` | `qwen3-0.6b,qwen2.5-0.5b` | தரப்படுத்த வேண்டிய மாதிரிகள் |
| `BENCH_ROUNDS` | `3` | ஒவ்வொரு மாதிரிக்குமான மறு செய்கைகள் |
| `BENCH_PROMPT` | முன்பே உள்ளமைக்கப்பட்டது | சோதனைத் தூண்டல் |
| `BENCH_STREAM` | `0` | முதல் டோக்கனுக்கான தாமதத்தை அளவிடவும் |

#### அமர்வு 04: மாதிரி ஒப்பீடு
| மாறி | இயல்புநிலை | நோக்கம் |
|----------|---------|---------|
| `SLM_ALIAS` | `qwen3-0.6b` | சிறிய மொழி மாதிரி |
| `LLM_ALIAS` | `qwen2.5-7b` | பெரிய மொழி மாதிரி |
| `COMPARE_PROMPT` | முன்பே உள்ளமைக்கப்பட்டது | ஒப்பீட்டுத் தூண்டல் |
| `COMPARE_RETRIES` | `2` | மறுமுயற்சிகள் |

#### அமர்வு 05: பல முகவர் ஒருங்கிணைப்பு
| மாறி | இயல்புநிலை | நோக்கம் |
|----------|---------|---------|
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | ஆராய்ச்சியாளர் முகவர் மாதிரி |
| `AGENT_MODEL_EDITOR` | `qwen3-0.6b` | ஆசிரியர் முகவர் மாதிரி |
| `AGENT_QUESTION` | முன்பே உள்ளமைக்கப்பட்டது | சோதனைக் கேள்வி |

### நம்பகத்தன்மை உள்ளமைவு

| மாறி | இயல்புநிலை | நோக்கம் |
|----------|---------|---------|
| `SHOW_USAGE` | `1` | டோக்கன் பயன்பாட்டை அச்சிடவும் |
| `RETRY_ON_FAIL` | `1` | மறுமுயற்சி தர்க்கத்தை இயக்கவும் |
| `RETRY_BACKOFF` | `1.0` | மறுமுயற்சிகளுக்கு இடையிலான தாமதம் (விநாடிகள்) |

## பொதுவான உள்ளமைவுகள்

### மேம்பாட்டு அமைப்பு (விரைவான மறு செய்கை)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen3-0.6b
BENCH_MODELS=qwen3-0.6b
SHOW_USAGE=1
```

### உற்பத்தி அமைப்பு (தரத்தில் கவனம்)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen2.5-7b
AGENT_MODEL_PRIMARY=phi-4-mini
AGENT_MODEL_EDITOR=qwen2.5-7b
SHOW_USAGE=0
```

### தரப்படுத்தல் அமைப்பு
```bash
BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b,qwen2.5-7b
BENCH_ROUNDS=5
BENCH_STREAM=1
```

### பல முகவர் சிறப்பாக்கம்
```bash
AGENT_MODEL_PRIMARY=qwen3-0.6b        # Small default model
AGENT_MODEL_EDITOR=qwen2.5-7b         # Quality for editing
```

### தொலைநிலை மேம்பாடு
```bash
FOUNDRY_LOCAL_ENDPOINT=https://dev-server.local:<port>/v1
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
```

## பரிந்துரைக்கப்படும் மாதிரிகள்

### பயன்பாட்டு நோக்கத்தின் அடிப்படையில்

**பொதுப் பயன்பாடு:**
- `phi-4-mini` - தரமும் வேகமும் சமநிலையுடன்

**விரைவான பதில்கள்:**
- `qwen2.5-0.5b` - மிக விரைவானது; வகைப்படுத்தலுக்கு ஏற்றது
- `phi-4-mini` - நல்ல தரத்துடன் விரைவானது

**உயர் தரம்:**
- `qwen2.5-7b` - மிகச் சிறந்த தரம்; அதிக வளப் பயன்பாடு
- `phi-4-mini` - நல்ல தரம்; குறைந்த வளப் பயன்பாடு

**குறியீடு உருவாக்கம்:**
- `qwen2.5-coder-0.5b` - குறியீட்டுக்காகச் சிறப்பாக்கப்பட்டது
- `phi-4-mini` - பொதுப் பயன்பாட்டுக் குறியீட்டாக்கம்

### கிடைக்கும் வளங்களின் அடிப்படையில்

**குறைந்த வளங்கள் (< 8GB RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-0.5b
SLM_ALIAS=qwen2.5-0.5b
LLM_ALIAS=phi-4-mini
```

**நடுத்தர வளங்கள் (8-16GB RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=phi-4-mini
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-7b
```

**அதிக வளங்கள் (16GB+ RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-7b
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-14b
```

## மேம்பட்ட உள்ளமைவு

### தனிப்பயன் முனைப்புள்ளிகள்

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

### வெப்பநிலை மற்றும் மாதிரி தேர்வு (குறியீட்டில் மேலிடுதல்)

```python
# In your scripts/notebooks
os.environ['TEMPERATURE'] = '0.7'
os.environ['TOP_P'] = '0.9'
```

### Azure OpenAI கலப்பின அமைப்பு

```bash
# Use local for development
FOUNDRY_LOCAL_ALIAS=phi-4-mini

# Configure Azure for production fallback
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
AZURE_OPENAI_API_KEY=your-key-here
```

Azure மேக மாதிரிகள், பொதுப் பயன்பாட்டுக்குக் கிடைக்கும் Foundry Models v1 API-ஐப் பயன்படுத்துகின்றன; அது
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; தேதியிட்ட `api-version` அமைப்பு தேவையில்லை.
பார்க்கவும்: [v1 API வாழ்க்கைச் சுழற்சி](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

## சரிசெய்தல்

### சூழல் மாறிகள் ஏற்றப்படவில்லை

**அறிகுறிகள்:**
- ஸ்கிரிப்டுகள் தவறான மாதிரிகளைப் பயன்படுத்துகின்றன
- இணைப்புப் பிழைகள்
- மாறிகள் அடையாளம் காணப்படவில்லை

**தீர்வுகள்:**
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

### சேவை இணைப்புச் சிக்கல்கள்

**அறிகுறிகள்:**
- "இணைப்பு மறுக்கப்பட்டது" என்ற பிழைகள்
- "சேவை கிடைக்கவில்லை"
- நேரம் முடிந்த பிழைகள்

**தீர்வுகள்:**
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

### மாதிரி கிடைக்கவில்லை

**அறிகுறிகள்:**
- "மாதிரி கிடைக்கவில்லை" என்ற பிழைகள்
- "மாற்றுப்பெயர் அடையாளம் காணப்படவில்லை"

**தீர்வுகள்:**
```bash
# 1. List available models
foundry model list

# 2. Load required model
foundry run phi-4-mini

# 3. Update .env with available model
FOUNDRY_LOCAL_ALIAS=<available-model>
```

### இறக்குமதிப் பிழைகள்

**அறிகுறிகள்:**
- "தொகுதி கிடைக்கவில்லை" என்ற பிழைகள்

**தீர்வுகள்:**

```bash
# 1. Activate virtual environment
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# 2. Install dependencies
pip install -r requirements.txt
```

## உள்ளமைவைச் சோதித்தல்

### சூழல் ஏற்றப்பட்டுள்ளதா எனச் சரிபார்க்கவும்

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

### Foundry Local இணைப்பைச் சோதிக்கவும்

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

## பாதுகாப்புக்கான சிறந்த நடைமுறைகள்

### 1. ரகசியத் தகவல்களை ஒருபோதும் கமிட் செய்ய வேண்டாம்

```bash
# .gitignore should include:
.env
.env.local
*.key
```

### 2. தனித்தனி .env கோப்புகளைப் பயன்படுத்தவும்

```bash
.env              # Default configuration
.env.local        # Local overrides (gitignored)
.env.production   # Production config (secure storage)
```

### 3. API விசைகளை மாற்றிப் புதுப்பிக்கவும்

```bash
# For Azure OpenAI or other cloud services
# Regularly rotate keys and update .env
```

### 4. சூழலுக்கேற்ற உள்ளமைவைப் பயன்படுத்தவும்

```bash
# Connect to an existing development service
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1

# Or bind the local SDK web service to a custom port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Production (use secrets management)
FOUNDRY_LOCAL_ENDPOINT=${PROD_FOUNDRY_ENDPOINT}
```

## SDK ஆவணங்கள்

- **முதன்மைக் களஞ்சியம்**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **API ஆவணங்கள்**: சமீபத்தியவற்றுக்கு SDK களஞ்சியத்தைப் பார்க்கவும்

## கூடுதல் வளங்கள்

- `QUICK_START.md` - தொடங்குவதற்கான வழிகாட்டி
- `Workshop/samples/*/README.md` - மாதிரி சார்ந்த வழிகாட்டிகள்

---

**கடைசியாகப் புதுப்பிக்கப்பட்டது**: 2025-01-08  
**பதிப்பு**: 2.0  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->