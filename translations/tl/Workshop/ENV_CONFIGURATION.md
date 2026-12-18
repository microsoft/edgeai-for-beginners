# Gabay sa Configuration ng Environment

## Pangkalahatang-ideya

Gumagamit ang mga sample ng Workshop ng mga variable ng environment para sa configuration, na pinagsama-sama sa `.env` file sa ugat ng repository. Nagbibigay ito ng madaling pag-customize nang hindi binabago ang code.

## Mabilisang Pagsisimula

### 1. Tiyaking Natugunan ang mga Kinakailangan

```bash
# Check Foundry Local is installed
foundry --version

# Check service is running
foundry server status

# Load a model
foundry run qwen3-0.6b
```

### 2. I-configure ang Environment

Ang `.env` file ay naka-configure na gamit ang mga angkop na default. Karamihan sa mga user ay hindi na kailangang magbago ng anuman.

**Opsyonal**: Suriin at i-customize ang mga setting:
```bash
# Edit .env file
notepad .env  # Windows
nano .env     # macOS/Linux
```

### 3. Ilapat ang Configuration

**Para sa mga Python script:**
```bash
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
# Environment variables automatically loaded
```

**Para sa mga notebook:**
```python
# Restart kernel after .env changes
# Variables are loaded when cells execute
```

## Sanggunian sa mga Variable ng Environment

### Pangunahing Configuration

| Variable | Default | Paglalarawan |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | `qwen3-0.6b` | Default na modelo para sa mga sample |
| `FOUNDRY_LOCAL_ENDPOINT` | (walang laman) | Kumonekta sa isang umiiral na serbisyong tugma sa OpenAI |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | Opsyonal na URL ng bind ng web service ng lokal na SDK |
| `PYTHONPATH` | Mga path ng Workshop | Path ng paghahanap ng mga Python module |

**Kailan ito itatakda FOUNDRY_LOCAL_ENDPOINT:**
- Remote na instance ng Foundry Local
- Gumamit ng HTTPS para sa mga host na hindi loopback; HTTP ay tinatanggap lamang para sa localhost o isang loopback IP.

**Halimbawa:**
```bash
# Local custom bind port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Remote instance
FOUNDRY_LOCAL_ENDPOINT=https://192.168.1.50:<port>/v1
```

### Mga Variable na Partikular sa Session

#### Session 02: RAG Pipeline
| Variable | Default | Layunin |
|----------|---------|---------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | Modelo ng embedding |
| `RAG_QUESTION` | Paunang na-configure | Tanong sa pagsubok |

#### Session 03: Pag-benchmark
| Variable | Default | Layunin |
|----------|---------|---------|
| `BENCH_MODELS` | `qwen3-0.6b,qwen2.5-0.5b` | Mga modelong ibe-benchmark |
| `BENCH_ROUNDS` | `3` | Mga pag-ulit sa bawat modelo |
| `BENCH_PROMPT` | Paunang na-configure | Prompt sa pagsubok |
| `BENCH_STREAM` | `0` | Sukatin ang latency bago ang unang token |

#### Session 04: Paghahambing ng mga Modelo
| Variable | Default | Layunin |
|----------|---------|---------|
| `SLM_ALIAS` | `qwen3-0.6b` | Maliit na language model |
| `LLM_ALIAS` | `qwen2.5-7b` | Malaking language model |
| `COMPARE_PROMPT` | Paunang na-configure | Prompt sa paghahambing |
| `COMPARE_RETRIES` | `2` | Mga pagsubok muli |

#### Session 05: Orekestrasyon ng Multi-Agent
| Variable | Default | Layunin |
|----------|---------|---------|
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | Modelo ng agent na mananaliksik |
| `AGENT_MODEL_EDITOR` | `qwen3-0.6b` | Modelo ng agent na editor |
| `AGENT_QUESTION` | Paunang na-configure | Tanong sa pagsubok |

### Configuration ng Reliability

| Variable | Default | Layunin |
|----------|---------|---------|
| `SHOW_USAGE` | `1` | I-print ang paggamit ng token |
| `RETRY_ON_FAIL` | `1` | Paganahin ang lohika ng muling pagsubok |
| `RETRY_BACKOFF` | `1.0` | Pagkaantala bago muling sumubok (segundo) |

## Mga Karaniwang Configuration

### Setup para sa Pag-develop (Mabilis na Pag-ulit)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen3-0.6b
BENCH_MODELS=qwen3-0.6b
SHOW_USAGE=1
```

### Setup para sa Produksyon (Nakatuon sa Kalidad)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen2.5-7b
AGENT_MODEL_PRIMARY=phi-4-mini
AGENT_MODEL_EDITOR=qwen2.5-7b
SHOW_USAGE=0
```

### Setup para sa Pag-benchmark
```bash
BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b,qwen2.5-7b
BENCH_ROUNDS=5
BENCH_STREAM=1
```

### Espesyalisasyon ng Multi-Agent
```bash
AGENT_MODEL_PRIMARY=qwen3-0.6b        # Small default model
AGENT_MODEL_EDITOR=qwen2.5-7b         # Quality for editing
```

### Remote na Pag-develop
```bash
FOUNDRY_LOCAL_ENDPOINT=https://dev-server.local:<port>/v1
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
```

## Mga Inirerekomendang Modelo

### Ayon sa Gamit

**Pangkalahatang Gamit:**
- `phi-4-mini` - Balanse ang kalidad at bilis

**Mabilis na mga Tugon:**
- `qwen2.5-0.5b` - Napakabilis, mahusay para sa klasipikasyon
- `phi-4-mini` - Mabilis at mahusay ang kalidad

**Mataas na Kalidad:**
- `qwen2.5-7b` - Pinakamahusay ang kalidad, ngunit mas mataas ang paggamit ng mga resource
- `phi-4-mini` - Maganda ang kalidad at mas kaunti ang kinakailangang resource

**Pagbuo ng Code:**
- `qwen2.5-coder-0.5b` - Espesyalisado para sa code
- `phi-4-mini` - Pangkalahatang gamit sa pag-code

### Ayon sa Availability ng Resource

**Kaunting Resource (< 8GB RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-0.5b
SLM_ALIAS=qwen2.5-0.5b
LLM_ALIAS=phi-4-mini
```

**Katamtamang Resource (8-16GB RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=phi-4-mini
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-7b
```

**Maraming Resource (16GB+ RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-7b
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-14b
```

## Advanced na Configuration

### Mga Custom na Endpoint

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

### Temperature at Sampling (I-override sa Code)

```python
# In your scripts/notebooks
os.environ['TEMPERATURE'] = '0.7'
os.environ['TOP_P'] = '0.9'
```

### Hybrid na Setup ng Azure OpenAI

```bash
# Use local for development
FOUNDRY_LOCAL_ALIAS=phi-4-mini

# Configure Azure for production fallback
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
AZURE_OPENAI_API_KEY=your-key-here
```

Gumagamit ang mga sample sa Azure cloud ng karaniwang available na Foundry Models v1 API sa
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; walang may-petsang `api-version` setting na kailangang itakda.
Tingnan ang [siklo ng buhay ng v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

## Pag-troubleshoot

### Hindi Na-load ang mga Variable ng Environment

**Mga Sintomas:**
- Maling mga modelo ang ginagamit ng mga script
- Mga error sa koneksyon
- Hindi nakikilala ang mga variable

**Mga Solusyon:**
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

### Mga Isyu sa Koneksyon ng Serbisyo

**Mga Sintomas:**
- Mga error na “Tinanggihan ang koneksyon”
- “Hindi available ang serbisyo”
- Mga error sa timeout

**Mga Solusyon:**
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

### Hindi Nahanap ang Modelo

**Mga Sintomas:**
- Mga error na “Hindi nahanap ang modelo”
- “Hindi nakilala ang alias”

**Mga Solusyon:**
```bash
# 1. List available models
foundry model list

# 2. Load required model
foundry run phi-4-mini

# 3. Update .env with available model
FOUNDRY_LOCAL_ALIAS=<available-model>
```

### Mga Error sa Import

**Mga Sintomas:**
- Mga error na “Hindi nahanap ang module”

**Mga Solusyon:**

```bash
# 1. Activate virtual environment
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# 2. Install dependencies
pip install -r requirements.txt
```

## Pagsubok sa Configuration

### Tiyaking Na-load ang Environment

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

### Subukan ang Koneksyon sa Foundry Local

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

## Mga Pinakamahusay na Kasanayan sa Seguridad

### 1. Huwag Kailanman Mag-commit ng mga Lihim

```bash
# .gitignore should include:
.env
.env.local
*.key
```

### 2. Gumamit ng Magkakahiwalay na .env File

```bash
.env              # Default configuration
.env.local        # Local overrides (gitignored)
.env.production   # Production config (secure storage)
```

### 3. Palitan ang mga API Key

```bash
# For Azure OpenAI or other cloud services
# Regularly rotate keys and update .env
```

### 4. Gumamit ng Configuration na Partikular sa Environment

```bash
# Connect to an existing development service
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1

# Or bind the local SDK web service to a custom port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Production (use secrets management)
FOUNDRY_LOCAL_ENDPOINT=${PROD_FOUNDRY_ENDPOINT}
```

## Dokumentasyon ng SDK

- **Pangunahing Repository**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Dokumentasyon ng API**: Tingnan ang repository ng SDK para sa pinakabago

## Mga Karagdagang Mapagkukunan

- `QUICK_START.md` - Gabay sa pagsisimula
- `Workshop/samples/*/README.md` - Mga gabay na partikular sa sample

---

**Huling Na-update**: 2025-01-08  
**Bersyon**: 2.0  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->