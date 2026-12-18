# പരിസ്ഥിതി കോൺഫിഗറേഷൻ ഗൈഡ്

## അവലോകനം

Workshop സാമ്പിളുകൾ കോൺഫിഗറേഷനായി പരിസ്ഥിതി വേരിയബിളുകൾ ഉപയോഗിക്കുന്നു; അവ കേന്ദ്രീകരിച്ചിരിക്കുന്നത് `.env` റിപ്പോസിറ്ററിയുടെ റൂട്ട് ഡയറക്ടറിയിലുള്ള ഫയലിലാണ്. കോഡ് മാറ്റാതെ തന്നെ ക്രമീകരണങ്ങൾ എളുപ്പത്തിൽ ഇഷ്ടാനുസൃതമാക്കാൻ ഇത് സഹായിക്കുന്നു.

## ദ്രുതാരംഭം

### 1. മുൻവ്യവസ്ഥകൾ പരിശോധിക്കുക

```bash
# Check Foundry Local is installed
foundry --version

# Check service is running
foundry server status

# Load a model
foundry run qwen3-0.6b
```

### 2. പരിസ്ഥിതി കോൺഫിഗർ ചെയ്യുക

ഫയൽ `.env` ഉചിതമായ സ്ഥിരസ്ഥിതി മൂല്യങ്ങൾ ഉപയോഗിച്ച് ഇതിനകം കോൺഫിഗർ ചെയ്തിട്ടുണ്ട്. മിക്ക ഉപയോക്താക്കൾക്കും ഒന്നും മാറ്റേണ്ടതില്ല.

**ഐച്ഛികം**: ക്രമീകരണങ്ങൾ പരിശോധിച്ച് ഇഷ്ടാനുസൃതമാക്കുക:
```bash
# Edit .env file
notepad .env  # Windows
nano .env     # macOS/Linux
```

### 3. കോൺഫിഗറേഷൻ പ്രയോഗിക്കുക

**Python സ്ക്രിപ്റ്റുകൾക്ക്:**
```bash
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
# Environment variables automatically loaded
```

**നോട്ട്ബുക്കുകൾക്ക്:**
```python
# Restart kernel after .env changes
# Variables are loaded when cells execute
```

## പരിസ്ഥിതി വേരിയബിളുകളുടെ റഫറൻസ്

### പ്രധാന കോൺഫിഗറേഷൻ

| വേരിയബിൾ | സ്ഥിരസ്ഥിതി | വിവരണം |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | `qwen3-0.6b` | സാമ്പിളുകൾക്കുള്ള സ്ഥിരസ്ഥിതി മോഡൽ |
| `FOUNDRY_LOCAL_ENDPOINT` | (ശൂന്യം) | നിലവിലുള്ള OpenAI-യുമായി പൊരുത്തപ്പെടുന്ന സേവനവുമായി ബന്ധിപ്പിക്കുക |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | ഐച്ഛിക പ്രാദേശിക SDK വെബ് സേവന ബൈൻഡ് URL |
| `PYTHONPATH` | Workshop പാതകൾ | Python മൊഡ്യൂൾ തിരയൽ പാത |

**എപ്പോൾ സജ്ജീകരിക്കണം FOUNDRY_LOCAL_ENDPOINT:**
- വിദൂര Foundry Local ഇൻസ്റ്റൻസ്
- ലൂപ്പ്ബാക്ക് അല്ലാത്ത ഹോസ്റ്റുകൾക്ക് HTTPS ഉപയോഗിക്കുക; localhost-ലോ ലൂപ്പ്ബാക്ക് IP-യിലോ മാത്രമേ HTTP അനുവദിക്കൂ.

**ഉദാഹരണം:**
```bash
# Local custom bind port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Remote instance
FOUNDRY_LOCAL_ENDPOINT=https://192.168.1.50:<port>/v1
```

### സെഷൻ-നിർദ്ദിഷ്ട വേരിയബിളുകൾ

#### സെഷൻ 02: RAG പൈപ്പ്‌ലൈൻ
| വേരിയബിൾ | സ്ഥിരസ്ഥിതി | ഉദ്ദേശ്യം |
|----------|---------|---------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | എംബെഡ്ഡിങ് മോഡൽ |
| `RAG_QUESTION` | മുൻകൂട്ടി ക്രമീകരിച്ചത് | പരീക്ഷണ ചോദ്യം |

#### സെഷൻ 03: ബെഞ്ച്മാർക്കിങ്
| വേരിയബിൾ | സ്ഥിരസ്ഥിതി | ഉദ്ദേശ്യം |
|----------|---------|---------|
| `BENCH_MODELS` | `qwen3-0.6b,qwen2.5-0.5b` | ബെഞ്ച്മാർക്ക് ചെയ്യേണ്ട മോഡലുകൾ |
| `BENCH_ROUNDS` | `3` | ഓരോ മോഡലിനുമുള്ള ആവർത്തനങ്ങൾ |
| `BENCH_PROMPT` | മുൻകൂട്ടി ക്രമീകരിച്ചത് | പരീക്ഷണ പ്രോംപ്റ്റ് |
| `BENCH_STREAM` | `0` | ആദ്യ ടോക്കണിലേക്കുള്ള ലാറ്റൻസി അളക്കുക |

#### സെഷൻ 04: മോഡൽ താരതമ്യം
| വേരിയബിൾ | സ്ഥിരസ്ഥിതി | ഉദ്ദേശ്യം |
|----------|---------|---------|
| `SLM_ALIAS` | `qwen3-0.6b` | ചെറിയ ഭാഷാ മോഡൽ |
| `LLM_ALIAS` | `qwen2.5-7b` | വലിയ ഭാഷാ മോഡൽ |
| `COMPARE_PROMPT` | മുൻകൂട്ടി ക്രമീകരിച്ചത് | താരതമ്യ പ്രോംപ്റ്റ് |
| `COMPARE_RETRIES` | `2` | വീണ്ടും ശ്രമിക്കാനുള്ള ശ്രമങ്ങൾ |

#### സെഷൻ 05: മൾട്ടി-ഏജന്റ് ഓർക്കസ്ട്രേഷൻ
| വേരിയബിൾ | സ്ഥിരസ്ഥിതി | ഉദ്ദേശ്യം |
|----------|---------|---------|
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | ഗവേഷക ഏജന്റ് മോഡൽ |
| `AGENT_MODEL_EDITOR` | `qwen3-0.6b` | എഡിറ്റർ ഏജന്റ് മോഡൽ |
| `AGENT_QUESTION` | മുൻകൂട്ടി ക്രമീകരിച്ചത് | പരീക്ഷണ ചോദ്യം |

### വിശ്വാസ്യതാ കോൺഫിഗറേഷൻ

| വേരിയബിൾ | സ്ഥിരസ്ഥിതി | ഉദ്ദേശ്യം |
|----------|---------|---------|
| `SHOW_USAGE` | `1` | ടോക്കൺ ഉപയോഗം പ്രിന്റ് ചെയ്യുക |
| `RETRY_ON_FAIL` | `1` | വീണ്ടും ശ്രമിക്കുന്നതിനുള്ള ലോജിക് പ്രവർത്തനക്ഷമമാക്കുക |
| `RETRY_BACKOFF` | `1.0` | വീണ്ടും ശ്രമിക്കുന്നതിനുള്ള ഇടവേള (സെക്കൻഡ്) |

## സാധാരണ കോൺഫിഗറേഷനുകൾ

### വികസന സജ്ജീകരണം (ദ്രുത ആവർത്തനം)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen3-0.6b
BENCH_MODELS=qwen3-0.6b
SHOW_USAGE=1
```

### പ്രൊഡക്ഷൻ സജ്ജീകരണം (ഗുണനിലവാരത്തിന് മുൻഗണന)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen2.5-7b
AGENT_MODEL_PRIMARY=phi-4-mini
AGENT_MODEL_EDITOR=qwen2.5-7b
SHOW_USAGE=0
```

### ബെഞ്ച്മാർക്കിങ് സജ്ജീകരണം
```bash
BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b,qwen2.5-7b
BENCH_ROUNDS=5
BENCH_STREAM=1
```

### മൾട്ടി-ഏജന്റ് സ്പെഷ്യലൈസേഷൻ
```bash
AGENT_MODEL_PRIMARY=qwen3-0.6b        # Small default model
AGENT_MODEL_EDITOR=qwen2.5-7b         # Quality for editing
```

### വിദൂര വികസനം
```bash
FOUNDRY_LOCAL_ENDPOINT=https://dev-server.local:<port>/v1
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
```

## ശുപാർശ ചെയ്യുന്ന മോഡലുകൾ

### ഉപയോഗ സാഹചര്യങ്ങൾ അനുസരിച്ച്

**പൊതുവായ ഉപയോഗം:**
- `phi-4-mini` - ഗുണനിലവാരവും വേഗതയും തമ്മിലുള്ള സന്തുലിതാവസ്ഥ

**വേഗത്തിലുള്ള പ്രതികരണങ്ങൾ:**
- `qwen2.5-0.5b` - വളരെ വേഗതയുള്ളത്; വർഗ്ഗീകരണത്തിന് അനുയോജ്യം
- `phi-4-mini` - നല്ല ഗുണനിലവാരത്തോടെ വേഗതയുള്ളത്

**ഉയർന്ന ഗുണനിലവാരം:**
- `qwen2.5-7b` - മികച്ച ഗുണനിലവാരം; കൂടുതൽ വിഭവങ്ങൾ ആവശ്യമാണ്
- `phi-4-mini` - നല്ല ഗുണനിലവാരം; കുറഞ്ഞ വിഭവങ്ങൾ ആവശ്യമാണ്

**കോഡ് സൃഷ്ടിക്കൽ:**
- `qwen2.5-coder-0.5b` - കോഡിനായി പ്രത്യേകം രൂപകൽപ്പന ചെയ്തത്
- `phi-4-mini` - പൊതുവായ ആവശ്യങ്ങൾക്കുള്ള കോഡിങ്

### വിഭവങ്ങളുടെ ലഭ്യത അനുസരിച്ച്

**കുറഞ്ഞ വിഭവങ്ങൾ (< 8GB RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-0.5b
SLM_ALIAS=qwen2.5-0.5b
LLM_ALIAS=phi-4-mini
```

**ഇടത്തരം വിഭവങ്ങൾ (8-16GB RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=phi-4-mini
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-7b
```

**കൂടുതൽ വിഭവങ്ങൾ (16GB+ RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-7b
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-14b
```

## വിപുലമായ കോൺഫിഗറേഷൻ

### ഇഷ്ടാനുസൃത എൻഡ്‌പോയിന്റുകൾ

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

### താപനിലയും സാമ്പിളിങ് ക്രമീകരണങ്ങളും (കോഡിൽ അസാധുവാക്കുക)

```python
# In your scripts/notebooks
os.environ['TEMPERATURE'] = '0.7'
os.environ['TOP_P'] = '0.9'
```

### Azure OpenAI ഹൈബ്രിഡ് സജ്ജീകരണം

```bash
# Use local for development
FOUNDRY_LOCAL_ALIAS=phi-4-mini

# Configure Azure for production fallback
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
AZURE_OPENAI_API_KEY=your-key-here
```

Azure ക്ലൗഡ് സാമ്പിളുകൾ പൊതുവായി ലഭ്യമായ Foundry Models v1 API ആണ് ഉപയോഗിക്കുന്നത്
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; തീയതി ചേർത്ത `api-version` ക്രമീകരണം ആവശ്യമില്ല.
കാണുക: [v1 API ലൈഫ് സൈക്കിൾ](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

## പ്രശ്നപരിഹാരം

### പരിസ്ഥിതി വേരിയബിളുകൾ ലോഡ് ചെയ്തിട്ടില്ല

**ലക്ഷണങ്ങൾ:**
- സ്ക്രിപ്റ്റുകൾ തെറ്റായ മോഡലുകൾ ഉപയോഗിക്കുന്നു
- കണക്ഷൻ പിശകുകൾ
- വേരിയബിളുകൾ തിരിച്ചറിയുന്നില്ല

**പരിഹാരങ്ങൾ:**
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

### സേവന കണക്ഷൻ പ്രശ്നങ്ങൾ

**ലക്ഷണങ്ങൾ:**
- "കണക്ഷൻ നിരസിച്ചു" എന്ന പിശകുകൾ
- "സേവനം ലഭ്യമല്ല"
- സമയപരിധി കഴിഞ്ഞ പിശകുകൾ

**പരിഹാരങ്ങൾ:**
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

### മോഡൽ കണ്ടെത്തിയില്ല

**ലക്ഷണങ്ങൾ:**
- "മോഡൽ കണ്ടെത്തിയില്ല" എന്ന പിശകുകൾ
- "അലിയാസ് തിരിച്ചറിഞ്ഞില്ല"

**പരിഹാരങ്ങൾ:**
```bash
# 1. List available models
foundry model list

# 2. Load required model
foundry run phi-4-mini

# 3. Update .env with available model
FOUNDRY_LOCAL_ALIAS=<available-model>
```

### ഇംപോർട്ട് പിശകുകൾ

**ലക്ഷണങ്ങൾ:**
- "മൊഡ്യൂൾ കണ്ടെത്തിയില്ല" എന്ന പിശകുകൾ

**പരിഹാരങ്ങൾ:**

```bash
# 1. Activate virtual environment
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# 2. Install dependencies
pip install -r requirements.txt
```

## കോൺഫിഗറേഷൻ പരീക്ഷിക്കൽ

### പരിസ്ഥിതി ലോഡ് ചെയ്യുന്നത് പരിശോധിക്കുക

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

### Foundry Local കണക്ഷൻ പരിശോധിക്കുക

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

## സുരക്ഷാ മികച്ച രീതികൾ

### 1. രഹസ്യ വിവരങ്ങൾ ഒരിക്കലും കമ്മിറ്റ് ചെയ്യരുത്

```bash
# .gitignore should include:
.env
.env.local
*.key
```

### 2. വേർതിരിച്ച .env ഫയലുകൾ ഉപയോഗിക്കുക

```bash
.env              # Default configuration
.env.local        # Local overrides (gitignored)
.env.production   # Production config (secure storage)
```

### 3. API കീകൾ പുതുക്കുക

```bash
# For Azure OpenAI or other cloud services
# Regularly rotate keys and update .env
```

### 4. പരിസ്ഥിതി-നിർദ്ദിഷ്ട കോൺഫിഗറേഷൻ ഉപയോഗിക്കുക

```bash
# Connect to an existing development service
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1

# Or bind the local SDK web service to a custom port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Production (use secrets management)
FOUNDRY_LOCAL_ENDPOINT=${PROD_FOUNDRY_ENDPOINT}
```

## SDK ഡോക്യുമെന്റേഷൻ

- **പ്രധാന റിപ്പോസിറ്ററി**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **API ഡോക്യുമെന്റേഷൻ**: ഏറ്റവും പുതിയ വിവരങ്ങൾക്ക് SDK റിപ്പോസിറ്ററി പരിശോധിക്കുക

## കൂടുതൽ വിഭവങ്ങൾ

- `QUICK_START.md` - തുടക്കം കുറിക്കുന്നതിനുള്ള ഗൈഡ്
- `Workshop/samples/*/README.md` - സാമ്പിൾ-നിർദ്ദിഷ്ട ഗൈഡുകൾ

---

**അവസാനം പുതുക്കിയത്**: 2025-01-08  
**പതിപ്പ്**: 2.0  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->