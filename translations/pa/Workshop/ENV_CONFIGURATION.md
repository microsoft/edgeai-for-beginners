# ਵਾਤਾਵਰਣ ਸੰਰਚਨਾ ਗਾਈਡ

## ਸੰਖੇਪ ਜਾਣਕਾਰੀ

Workshop ਨਮੂਨੇ ਸੰਰਚਨਾ ਲਈ ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ ਵਰਤਦੇ ਹਨ, ਜੋ ਕੇਂਦਰੀਕ੍ਰਿਤ ਹਨ `.env` ਰਿਪੋਜ਼ਟਰੀ ਦੇ ਮੂਲ ਵਿੱਚ ਮੌਜੂਦ ਫਾਈਲ ਵਿੱਚ। ਇਸ ਨਾਲ ਕੋਡ ਵਿੱਚ ਸੋਧ ਕੀਤੇ ਬਿਨਾਂ ਆਸਾਨੀ ਨਾਲ ਅਨੁਕੂਲਿਤ ਕੀਤਾ ਜਾ ਸਕਦਾ ਹੈ।

## ਤੁਰੰਤ ਸ਼ੁਰੂਆਤ

### 1. ਪੂਰਵ-ਲੋੜਾਂ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ

```bash
# Check Foundry Local is installed
foundry --version

# Check service is running
foundry server status

# Load a model
foundry run qwen3-0.6b
```

### 2. ਵਾਤਾਵਰਣ ਸੰਰਚਿਤ ਕਰੋ

ਇਹ `.env` ਫਾਈਲ ਪਹਿਲਾਂ ਹੀ ਢੁਕਵੇਂ ਡਿਫ਼ਾਲਟ ਮੁੱਲਾਂ ਨਾਲ ਸੰਰਚਿਤ ਹੈ। ਜ਼ਿਆਦਾਤਰ ਵਰਤੋਂਕਾਰਾਂ ਨੂੰ ਕੁਝ ਵੀ ਬਦਲਣ ਦੀ ਲੋੜ ਨਹੀਂ ਪਵੇਗੀ।

**ਵਿਕਲਪਿਕ**: ਸੈਟਿੰਗਾਂ ਦੀ ਸਮੀਖਿਆ ਕਰੋ ਅਤੇ ਅਨੁਕੂਲਿਤ ਕਰੋ:
```bash
# Edit .env file
notepad .env  # Windows
nano .env     # macOS/Linux
```

### 3. ਸੰਰਚਨਾ ਲਾਗੂ ਕਰੋ

**Python ਸਕ੍ਰਿਪਟਾਂ ਲਈ:**
```bash
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
# Environment variables automatically loaded
```

**ਨੋਟਬੁੱਕਾਂ ਲਈ:**
```python
# Restart kernel after .env changes
# Variables are loaded when cells execute
```

## ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲਾਂ ਦਾ ਹਵਾਲਾ

### ਮੁੱਖ ਸੰਰਚਨਾ

| ਵੇਰੀਏਬਲ | ਡਿਫ਼ਾਲਟ | ਵੇਰਵਾ |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | `qwen3-0.6b` | ਨਮੂਨਿਆਂ ਲਈ ਡਿਫ਼ਾਲਟ ਮਾਡਲ |
| `FOUNDRY_LOCAL_ENDPOINT` | (ਖਾਲੀ) | ਕਿਸੇ ਮੌਜੂਦਾ OpenAI-ਅਨੁਕੂਲ ਸੇਵਾ ਨਾਲ ਜੁੜੋ |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | ਵਿਕਲਪਿਕ ਸਥਾਨਕ SDK ਵੈੱਬ-ਸੇਵਾ ਬਾਈਂਡ URL |
| `PYTHONPATH` | Workshop ਦੇ ਪਾਥ | Python ਮੋਡੀਊਲ ਖੋਜ ਪਾਥ |

**ਕਦੋਂ ਸੈੱਟ ਕਰਨਾ ਹੈ FOUNDRY_LOCAL_ENDPOINT:**
- ਰਿਮੋਟ Foundry Local ਇੰਸਟੈਂਸ
- ਲੂਪਬੈਕ ਨਾ ਹੋਣ ਵਾਲੇ ਹੋਸਟਾਂ ਲਈ HTTPS ਵਰਤੋ; HTTP ਸਿਰਫ਼ localhost ਜਾਂ ਲੂਪਬੈਕ IP ਲਈ ਮਨਜ਼ੂਰ ਹੈ।

**ਉਦਾਹਰਨ:**
```bash
# Local custom bind port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Remote instance
FOUNDRY_LOCAL_ENDPOINT=https://192.168.1.50:<port>/v1
```

### ਸੈਸ਼ਨ-ਵਿਸ਼ੇਸ਼ ਵੇਰੀਏਬਲ

#### ਸੈਸ਼ਨ 02: RAG ਪਾਈਪਲਾਈਨ
| ਵੇਰੀਏਬਲ | ਡਿਫ਼ਾਲਟ | ਉਦੇਸ਼ |
|----------|---------|---------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | ਐਂਬੈਡਿੰਗ ਮਾਡਲ |
| `RAG_QUESTION` | ਪਹਿਲਾਂ ਤੋਂ ਸੰਰਚਿਤ | ਜਾਂਚ ਸਵਾਲ |

#### ਸੈਸ਼ਨ 03: ਬੈਂਚਮਾਰਕਿੰਗ
| ਵੇਰੀਏਬਲ | ਡਿਫ਼ਾਲਟ | ਉਦੇਸ਼ |
|----------|---------|---------|
| `BENCH_MODELS` | `qwen3-0.6b,qwen2.5-0.5b` | ਬੈਂਚਮਾਰਕ ਕਰਨ ਲਈ ਮਾਡਲ |
| `BENCH_ROUNDS` | `3` | ਹਰੇਕ ਮਾਡਲ ਲਈ ਦੁਹਰਾਵਾਂ |
| `BENCH_PROMPT` | ਪਹਿਲਾਂ ਤੋਂ ਸੰਰਚਿਤ | ਜਾਂਚ ਪ੍ਰੌੰਪਟ |
| `BENCH_STREAM` | `0` | ਪਹਿਲੇ ਟੋਕਨ ਦੀ ਲੈਟੈਂਸੀ ਮਾਪੋ |

#### ਸੈਸ਼ਨ 04: ਮਾਡਲ ਤੁਲਨਾ
| ਵੇਰੀਏਬਲ | ਡਿਫ਼ਾਲਟ | ਉਦੇਸ਼ |
|----------|---------|---------|
| `SLM_ALIAS` | `qwen3-0.6b` | ਛੋਟਾ ਭਾਸ਼ਾ ਮਾਡਲ |
| `LLM_ALIAS` | `qwen2.5-7b` | ਵੱਡਾ ਭਾਸ਼ਾ ਮਾਡਲ |
| `COMPARE_PROMPT` | ਪਹਿਲਾਂ ਤੋਂ ਸੰਰਚਿਤ | ਤੁਲਨਾ ਪ੍ਰੌੰਪਟ |
| `COMPARE_RETRIES` | `2` | ਮੁੜ ਕੋਸ਼ਿਸ਼ਾਂ |

#### ਸੈਸ਼ਨ 05: ਬਹੁ-ਏਜੰਟ ਆਰਕੈਸਟ੍ਰੇਸ਼ਨ
| ਵੇਰੀਏਬਲ | ਡਿਫ਼ਾਲਟ | ਉਦੇਸ਼ |
|----------|---------|---------|
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | ਖੋਜਕਰਤਾ ਏਜੰਟ ਮਾਡਲ |
| `AGENT_MODEL_EDITOR` | `qwen3-0.6b` | ਸੰਪਾਦਕ ਏਜੰਟ ਮਾਡਲ |
| `AGENT_QUESTION` | ਪਹਿਲਾਂ ਤੋਂ ਸੰਰਚਿਤ | ਜਾਂਚ ਸਵਾਲ |

### ਭਰੋਸੇਯੋਗਤਾ ਸੰਰਚਨਾ

| ਵੇਰੀਏਬਲ | ਡਿਫ਼ਾਲਟ | ਉਦੇਸ਼ |
|----------|---------|---------|
| `SHOW_USAGE` | `1` | ਟੋਕਨ ਵਰਤੋਂ ਪ੍ਰਿੰਟ ਕਰੋ |
| `RETRY_ON_FAIL` | `1` | ਮੁੜ ਕੋਸ਼ਿਸ਼ ਤਰਕ ਚਾਲੂ ਕਰੋ |
| `RETRY_BACKOFF` | `1.0` | ਮੁੜ ਕੋਸ਼ਿਸ਼ ਦੇਰੀ (ਸਕਿੰਟ) |

## ਆਮ ਸੰਰਚਨਾਵਾਂ

### ਵਿਕਾਸ ਸੈਟਅੱਪ (ਤੇਜ਼ ਦੁਹਰਾਈ)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen3-0.6b
BENCH_MODELS=qwen3-0.6b
SHOW_USAGE=1
```

### ਉਤਪਾਦਨ ਸੈਟਅੱਪ (ਗੁਣਵੱਤਾ 'ਤੇ ਧਿਆਨ)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen2.5-7b
AGENT_MODEL_PRIMARY=phi-4-mini
AGENT_MODEL_EDITOR=qwen2.5-7b
SHOW_USAGE=0
```

### ਬੈਂਚਮਾਰਕਿੰਗ ਸੈਟਅੱਪ
```bash
BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b,qwen2.5-7b
BENCH_ROUNDS=5
BENCH_STREAM=1
```

### ਬਹੁ-ਏਜੰਟ ਵਿਸ਼ੇਸ਼ੀਕਰਨ
```bash
AGENT_MODEL_PRIMARY=qwen3-0.6b        # Small default model
AGENT_MODEL_EDITOR=qwen2.5-7b         # Quality for editing
```

### ਰਿਮੋਟ ਵਿਕਾਸ
```bash
FOUNDRY_LOCAL_ENDPOINT=https://dev-server.local:<port>/v1
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
```

## ਸਿਫ਼ਾਰਸ਼ ਕੀਤੇ ਮਾਡਲ

### ਵਰਤੋਂ ਦੇ ਮਾਮਲੇ ਅਨੁਸਾਰ

**ਆਮ ਵਰਤੋਂ ਲਈ:**
- `phi-4-mini` - ਗੁਣਵੱਤਾ ਅਤੇ ਗਤੀ ਵਿਚਕਾਰ ਸੰਤੁਲਨ

**ਤੇਜ਼ ਜਵਾਬ:**
- `qwen2.5-0.5b` - ਬਹੁਤ ਤੇਜ਼, ਵਰਗੀਕਰਨ ਲਈ ਵਧੀਆ
- `phi-4-mini` - ਵਧੀਆ ਗੁਣਵੱਤਾ ਨਾਲ ਤੇਜ਼

**ਉੱਚ ਗੁਣਵੱਤਾ:**
- `qwen2.5-7b` - ਸਭ ਤੋਂ ਵਧੀਆ ਗੁਣਵੱਤਾ, ਪਰ ਵੱਧ ਸਰੋਤਾਂ ਦੀ ਵਰਤੋਂ
- `phi-4-mini` - ਘੱਟ ਸਰੋਤਾਂ ਨਾਲ ਚੰਗੀ ਗੁਣਵੱਤਾ

**ਕੋਡ ਬਣਾਉਣਾ:**
- `qwen2.5-coder-0.5b` - ਕੋਡ ਲਈ ਵਿਸ਼ੇਸ਼ ਤੌਰ 'ਤੇ ਤਿਆਰ
- `phi-4-mini` - ਆਮ ਉਦੇਸ਼ਾਂ ਲਈ ਕੋਡਿੰਗ

### ਉਪਲਬਧ ਸਰੋਤਾਂ ਅਨੁਸਾਰ

**ਘੱਟ ਸਰੋਤ (< 8GB RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-0.5b
SLM_ALIAS=qwen2.5-0.5b
LLM_ALIAS=phi-4-mini
```

**ਦਰਮਿਆਨੇ ਸਰੋਤ (8-16GB RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=phi-4-mini
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-7b
```

**ਵੱਧ ਸਰੋਤ (16GB+ RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-7b
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-14b
```

## ਉੱਨਤ ਸੰਰਚਨਾ

### ਕਸਟਮ ਐਂਡਪੌਇੰਟ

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

### ਤਾਪਮਾਨ ਅਤੇ ਸੈਂਪਲਿੰਗ (ਕੋਡ ਵਿੱਚ ਓਵਰਰਾਈਡ ਕਰੋ)

```python
# In your scripts/notebooks
os.environ['TEMPERATURE'] = '0.7'
os.environ['TOP_P'] = '0.9'
```

### Azure OpenAI ਹਾਈਬ੍ਰਿਡ ਸੈਟਅੱਪ

```bash
# Use local for development
FOUNDRY_LOCAL_ALIAS=phi-4-mini

# Configure Azure for production fallback
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
AZURE_OPENAI_API_KEY=your-key-here
```

Azure ਕਲਾਉਡ ਨਮੂਨੇ ਆਮ ਤੌਰ 'ਤੇ ਉਪਲਬਧ Foundry Models v1 API ਦੀ ਵਰਤੋਂ ਕਰਦੇ ਹਨ
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; ਮਿਤੀ-ਵਿਸ਼ੇਸ਼ `api-version` ਸੈਟਿੰਗ ਦੀ ਲੋੜ ਨਹੀਂ ਹੈ।
ਦੇਖੋ [v1 API ਜੀਵਨ-ਚੱਕਰ](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

## ਸਮੱਸਿਆ-ਨਿਵਾਰਣ

### ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ ਲੋਡ ਨਹੀਂ ਹੋਏ

**ਲੱਛਣ:**
- ਸਕ੍ਰਿਪਟਾਂ ਗਲਤ ਮਾਡਲ ਵਰਤਦੀਆਂ ਹਨ
- ਕਨੈਕਸ਼ਨ ਗਲਤੀਆਂ
- ਵੇਰੀਏਬਲਾਂ ਦੀ ਪਛਾਣ ਨਹੀਂ ਹੋਈ

**ਹੱਲ:**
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

### ਸੇਵਾ ਕਨੈਕਸ਼ਨ ਦੀਆਂ ਸਮੱਸਿਆਵਾਂ

**ਲੱਛਣ:**
- "ਕਨੈਕਸ਼ਨ ਅਸਵੀਕਾਰ ਕੀਤਾ ਗਿਆ" ਗਲਤੀਆਂ
- "ਸੇਵਾ ਉਪਲਬਧ ਨਹੀਂ"
- ਸਮਾਂ-ਮਿਆਦ ਸਮਾਪਤੀ ਦੀਆਂ ਗਲਤੀਆਂ

**ਹੱਲ:**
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

### ਮਾਡਲ ਨਹੀਂ ਲੱਭਿਆ

**ਲੱਛਣ:**
- "ਮਾਡਲ ਨਹੀਂ ਲੱਭਿਆ" ਗਲਤੀਆਂ
- "ਉਪਨਾਮ ਦੀ ਪਛਾਣ ਨਹੀਂ ਹੋਈ"

**ਹੱਲ:**
```bash
# 1. List available models
foundry model list

# 2. Load required model
foundry run phi-4-mini

# 3. Update .env with available model
FOUNDRY_LOCAL_ALIAS=<available-model>
```

### ਇੰਪੋਰਟ ਗਲਤੀਆਂ

**ਲੱਛਣ:**
- "ਮੋਡੀਊਲ ਨਹੀਂ ਲੱਭਿਆ" ਗਲਤੀਆਂ

**ਹੱਲ:**

```bash
# 1. Activate virtual environment
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# 2. Install dependencies
pip install -r requirements.txt
```

## ਸੰਰਚਨਾ ਦੀ ਜਾਂਚ

### ਵਾਤਾਵਰਣ ਲੋਡ ਹੋਣ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ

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

### Foundry Local ਕਨੈਕਸ਼ਨ ਦੀ ਜਾਂਚ ਕਰੋ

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

## ਸੁਰੱਖਿਆ ਦੇ ਸਭ ਤੋਂ ਵਧੀਆ ਤਰੀਕੇ

### 1. ਰਾਜ਼ ਕਦੇ ਵੀ ਕਮਿਟ ਨਾ ਕਰੋ

```bash
# .gitignore should include:
.env
.env.local
*.key
```

### 2. ਵੱਖਰੀਆਂ .env ਫਾਈਲਾਂ ਵਰਤੋ

```bash
.env              # Default configuration
.env.local        # Local overrides (gitignored)
.env.production   # Production config (secure storage)
```

### 3. API ਕੁੰਜੀਆਂ ਬਦਲਦੇ ਰਹੋ

```bash
# For Azure OpenAI or other cloud services
# Regularly rotate keys and update .env
```

### 4. ਵਾਤਾਵਰਣ-ਵਿਸ਼ੇਸ਼ ਸੰਰਚਨਾ ਵਰਤੋ

```bash
# Connect to an existing development service
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1

# Or bind the local SDK web service to a custom port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Production (use secrets management)
FOUNDRY_LOCAL_ENDPOINT=${PROD_FOUNDRY_ENDPOINT}
```

## SDK ਦਸਤਾਵੇਜ਼

- **ਮੁੱਖ ਰਿਪੋਜ਼ਟਰੀ**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **API ਦਸਤਾਵੇਜ਼**: ਨਵੀਨਤਮ ਜਾਣਕਾਰੀ ਲਈ SDK ਰਿਪੋਜ਼ਟਰੀ ਵੇਖੋ

## ਵਾਧੂ ਸਰੋਤ

- `QUICK_START.md` - ਸ਼ੁਰੂਆਤ ਕਰਨ ਲਈ ਗਾਈਡ
- `Workshop/samples/*/README.md` - ਨਮੂਨਾ-ਵਿਸ਼ੇਸ਼ ਗਾਈਡਾਂ

---

**ਆਖਰੀ ਵਾਰ ਅੱਪਡੇਟ ਕੀਤਾ**: 2025-01-08  
**ਸੰਸਕਰਣ**: 2.0  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->