# ಪರಿಸರ ಸಂರಚನೆ ಮಾರ್ಗದರ್ಶಿ

## ಅವಲೋಕನ

Workshop ಮಾದರಿಗಳು ಸಂರಚನೆಗಾಗಿ ಪರಿಸರ ವೇರಿಯಬಲ್‌ಗಳನ್ನು ಬಳಸುತ್ತವೆ; ಅವುಗಳನ್ನು ಇಲ್ಲಿ ಕೇಂದ್ರೀಕರಿಸಲಾಗಿದೆ `.env` ರೆಪೊಸಿಟರಿಯ ಮೂಲದಲ್ಲಿರುವ ಫೈಲ್‌ನಲ್ಲಿ. ಇದರಿಂದ ಕೋಡ್ ಬದಲಾಯಿಸದೆ ಸುಲಭವಾಗಿ ಕಸ್ಟಮೈಸ್ ಮಾಡಬಹುದು.

## ತ್ವರಿತ ಪ್ರಾರಂಭ

### 1. ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳನ್ನು ಪರಿಶೀಲಿಸಿ

```bash
# Check Foundry Local is installed
foundry --version

# Check service is running
foundry server status

# Load a model
foundry run qwen3-0.6b
```

### 2. ಪರಿಸರವನ್ನು ಸಂರಚಿಸಿ

ಈ `.env` ಫೈಲ್‌ನಲ್ಲಿ ಈಗಾಗಲೇ ಸೂಕ್ತ ಡೀಫಾಲ್ಟ್‌ಗಳನ್ನು ಸಂರಚಿಸಲಾಗಿದೆ. ಹೆಚ್ಚಿನ ಬಳಕೆದಾರರು ಯಾವುದನ್ನೂ ಬದಲಾಯಿಸುವ ಅಗತ್ಯವಿಲ್ಲ.

**ಐಚ್ಛಿಕ**: ಸೆಟ್ಟಿಂಗ್‌ಗಳನ್ನು ಪರಿಶೀಲಿಸಿ ಮತ್ತು ಕಸ್ಟಮೈಸ್ ಮಾಡಿ:
```bash
# Edit .env file
notepad .env  # Windows
nano .env     # macOS/Linux
```

### 3. ಸಂರಚನೆಯನ್ನು ಅನ್ವಯಿಸಿ

**Python ಸ್ಕ್ರಿಪ್ಟ್‌ಗಳಿಗಾಗಿ:**
```bash
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
# Environment variables automatically loaded
```

**ನೋಟ್‌ಬುಕ್‌ಗಳಿಗಾಗಿ:**
```python
# Restart kernel after .env changes
# Variables are loaded when cells execute
```

## ಪರಿಸರ ವೇರಿಯಬಲ್‌ಗಳ ಉಲ್ಲೇಖ

### ಪ್ರಮುಖ ಸಂರಚನೆ

| ವೇರಿಯಬಲ್ | ಡೀಫಾಲ್ಟ್ | ವಿವರಣೆ |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | `qwen3-0.6b` | ಮಾದರಿಗಳಿಗಾಗಿ ಡೀಫಾಲ್ಟ್ ಮಾದರಿ |
| `FOUNDRY_LOCAL_ENDPOINT` | (ಖಾಲಿ) | ಈಗಾಗಲೇ ಇರುವ OpenAI-ಹೊಂದಾಣಿಕೆಯ ಸೇವೆಗೆ ಸಂಪರ್ಕಿಸಿ |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | ಐಚ್ಛಿಕ ಸ್ಥಳೀಯ SDK ವೆಬ್-ಸೇವೆಯ ಬೈಂಡ್ URL |
| `PYTHONPATH` | Workshop ಮಾರ್ಗಗಳು | Python ಮಾಡ್ಯೂಲ್ ಹುಡುಕಾಟ ಮಾರ್ಗ |

**ಯಾವಾಗ ಹೊಂದಿಸಬೇಕು FOUNDRY_LOCAL_ENDPOINT:**
- ದೂರಸ್ಥ Foundry Local ಇನ್‌ಸ್ಟನ್ಸ್
- ಲೂಪ್‌ಬ್ಯಾಕ್ ಅಲ್ಲದ ಹೋಸ್ಟ್‌ಗಳಿಗೆ HTTPS ಬಳಸಿ; localhost ಅಥವಾ ಲೂಪ್‌ಬ್ಯಾಕ್ IP ವಿಳಾಸಕ್ಕೆ ಮಾತ್ರ HTTP ಸ್ವೀಕರಿಸಲಾಗುತ್ತದೆ.

**ಉದಾಹರಣೆ:**
```bash
# Local custom bind port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Remote instance
FOUNDRY_LOCAL_ENDPOINT=https://192.168.1.50:<port>/v1
```

### ಸೆಷನ್-ನಿರ್ದಿಷ್ಟ ವೇರಿಯಬಲ್‌ಗಳು

#### ಸೆಷನ್ 02: RAG ಪೈಪ್‌ಲೈನ್
| ವೇರಿಯಬಲ್ | ಡೀಫಾಲ್ಟ್ | ಉದ್ದೇಶ |
|----------|---------|---------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | ಎಂಬೆಡ್ಡಿಂಗ್ ಮಾದರಿ |
| `RAG_QUESTION` | ಪೂರ್ವಸಂರಚಿತ | ಪರೀಕ್ಷಾ ಪ್ರಶ್ನೆ |

#### ಸೆಷನ್ 03: ಬೆಂಚ್‌ಮಾರ್ಕಿಂಗ್
| ವೇರಿಯಬಲ್ | ಡೀಫಾಲ್ಟ್ | ಉದ್ದೇಶ |
|----------|---------|---------|
| `BENCH_MODELS` | `qwen3-0.6b,qwen2.5-0.5b` | ಬೆಂಚ್‌ಮಾರ್ಕ್ ಮಾಡಬೇಕಾದ ಮಾದರಿಗಳು |
| `BENCH_ROUNDS` | `3` | ಪ್ರತಿ ಮಾದರಿಗೆ ಪುನರಾವರ್ತನೆಗಳು |
| `BENCH_PROMPT` | ಪೂರ್ವಸಂರಚಿತ | ಪರೀಕ್ಷಾ ಪ್ರಾಂಪ್ಟ್ |
| `BENCH_STREAM` | `0` | ಮೊದಲ ಟೋಕನ್‌ನ ವಿಳಂಬವನ್ನು ಅಳೆಯಿರಿ |

#### ಸೆಷನ್ 04: ಮಾದರಿ ಹೋಲಿಕೆ
| ವೇರಿಯಬಲ್ | ಡೀಫಾಲ್ಟ್ | ಉದ್ದೇಶ |
|----------|---------|---------|
| `SLM_ALIAS` | `qwen3-0.6b` | ಸಣ್ಣ ಭಾಷಾ ಮಾದರಿ |
| `LLM_ALIAS` | `qwen2.5-7b` | ದೊಡ್ಡ ಭಾಷಾ ಮಾದರಿ |
| `COMPARE_PROMPT` | ಪೂರ್ವಸಂರಚಿತ | ಹೋಲಿಕೆ ಪ್ರಾಂಪ್ಟ್ |
| `COMPARE_RETRIES` | `2` | ಮರುಪ್ರಯತ್ನಗಳ ಸಂಖ್ಯೆ |

#### ಸೆಷನ್ 05: ಬಹು-ಏಜೆಂಟ್ ಆರ್ಕೆಸ್ಟ್ರೇಶನ್
| ವೇರಿಯಬಲ್ | ಡೀಫಾಲ್ಟ್ | ಉದ್ದೇಶ |
|----------|---------|---------|
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | ಸಂಶೋಧಕ ಏಜೆಂಟ್ ಮಾದರಿ |
| `AGENT_MODEL_EDITOR` | `qwen3-0.6b` | ಸಂಪಾದಕ ಏಜೆಂಟ್ ಮಾದರಿ |
| `AGENT_QUESTION` | ಪೂರ್ವಸಂರಚಿತ | ಪರೀಕ್ಷಾ ಪ್ರಶ್ನೆ |

### ವಿಶ್ವಾಸಾರ್ಹತೆ ಸಂರಚನೆ

| ವೇರಿಯಬಲ್ | ಡೀಫಾಲ್ಟ್ | ಉದ್ದೇಶ |
|----------|---------|---------|
| `SHOW_USAGE` | `1` | ಟೋಕನ್ ಬಳಕೆಯನ್ನು ಮುದ್ರಿಸಿ |
| `RETRY_ON_FAIL` | `1` | ಮರುಪ್ರಯತ್ನ ತರ್ಕವನ್ನು ಸಕ್ರಿಯಗೊಳಿಸಿ |
| `RETRY_BACKOFF` | `1.0` | ಮರುಪ್ರಯತ್ನ ವಿಳಂಬ (ಸೆಕೆಂಡುಗಳು) |

## ಸಾಮಾನ್ಯ ಸಂರಚನೆಗಳು

### ಅಭಿವೃದ್ಧಿ ಸೆಟಪ್ (ತ್ವರಿತ ಪುನರಾವರ್ತನೆ)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen3-0.6b
BENCH_MODELS=qwen3-0.6b
SHOW_USAGE=1
```

### ಉತ್ಪಾದನಾ ಸೆಟಪ್ (ಗುಣಮಟ್ಟಕ್ಕೆ ಆದ್ಯತೆ)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen2.5-7b
AGENT_MODEL_PRIMARY=phi-4-mini
AGENT_MODEL_EDITOR=qwen2.5-7b
SHOW_USAGE=0
```

### ಬೆಂಚ್‌ಮಾರ್ಕಿಂಗ್ ಸೆಟಪ್
```bash
BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b,qwen2.5-7b
BENCH_ROUNDS=5
BENCH_STREAM=1
```

### ಬಹು-ಏಜೆಂಟ್ ವಿಶೇಷೀಕರಣ
```bash
AGENT_MODEL_PRIMARY=qwen3-0.6b        # Small default model
AGENT_MODEL_EDITOR=qwen2.5-7b         # Quality for editing
```

### ದೂರಸ್ಥ ಅಭಿವೃದ್ಧಿ
```bash
FOUNDRY_LOCAL_ENDPOINT=https://dev-server.local:<port>/v1
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
```

## ಶಿಫಾರಸು ಮಾಡಲಾದ ಮಾದರಿಗಳು

### ಬಳಕೆಯ ಉದ್ದೇಶದ ಪ್ರಕಾರ

**ಸಾಮಾನ್ಯ ಬಳಕೆ:**
- `phi-4-mini` - ಗುಣಮಟ್ಟ ಮತ್ತು ವೇಗದ ಸಮತೋಲನ

**ತ್ವರಿತ ಪ್ರತಿಕ್ರಿಯೆಗಳು:**
- `qwen2.5-0.5b` - ಅತ್ಯಂತ ವೇಗ; ವರ್ಗೀಕರಣಕ್ಕೆ ಉತ್ತಮ
- `phi-4-mini` - ಉತ್ತಮ ಗುಣಮಟ್ಟದೊಂದಿಗೆ ವೇಗವಾದದ್ದು

**ಉನ್ನತ ಗುಣಮಟ್ಟ:**
- `qwen2.5-7b` - ಅತ್ಯುತ್ತಮ ಗುಣಮಟ್ಟ; ಹೆಚ್ಚಿನ ಸಂಪನ್ಮೂಲ ಬಳಕೆ
- `phi-4-mini` - ಕಡಿಮೆ ಸಂಪನ್ಮೂಲ ಬಳಕೆಯೊಂದಿಗೆ ಉತ್ತಮ ಗುಣಮಟ್ಟ

**ಕೋಡ್ ರಚನೆ:**
- `qwen2.5-coder-0.5b` - ಕೋಡ್‌ಗಾಗಿ ವಿಶೇಷವಾಗಿ ರೂಪಿಸಲಾಗಿದೆ
- `phi-4-mini` - ಸಾಮಾನ್ಯ ಉದ್ದೇಶದ ಕೋಡಿಂಗ್

### ಲಭ್ಯವಿರುವ ಸಂಪನ್ಮೂಲಗಳ ಪ್ರಕಾರ

**ಕಡಿಮೆ ಸಂಪನ್ಮೂಲಗಳು (< 8GB RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-0.5b
SLM_ALIAS=qwen2.5-0.5b
LLM_ALIAS=phi-4-mini
```

**ಮಧ್ಯಮ ಸಂಪನ್ಮೂಲಗಳು (8-16GB RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=phi-4-mini
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-7b
```

**ಹೆಚ್ಚಿನ ಸಂಪನ್ಮೂಲಗಳು (16GB+ RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-7b
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-14b
```

## ಸುಧಾರಿತ ಸಂರಚನೆ

### ಕಸ್ಟಮ್ ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗಳು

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

### ತಾಪಮಾನ ಮತ್ತು ಮಾದರಿ ಆಯ್ಕೆ (ಕೋಡ್‌ನಲ್ಲಿ ಅತಿಕ್ರಮಿಸಿ)

```python
# In your scripts/notebooks
os.environ['TEMPERATURE'] = '0.7'
os.environ['TOP_P'] = '0.9'
```

### Azure OpenAI ಹೈಬ್ರಿಡ್ ಸೆಟಪ್

```bash
# Use local for development
FOUNDRY_LOCAL_ALIAS=phi-4-mini

# Configure Azure for production fallback
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
AZURE_OPENAI_API_KEY=your-key-here
```

Azure ಕ್ಲೌಡ್ ಮಾದರಿಗಳು ಸಾಮಾನ್ಯವಾಗಿ ಲಭ್ಯವಿರುವ Foundry Models v1 API ಅನ್ನು ಬಳಸುತ್ತವೆ; ಅದು ಇಲ್ಲಿದೆ
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; ದಿನಾಂಕವಿರುವ `api-version` ಸೆಟ್ಟಿಂಗ್ ಅಗತ್ಯವಿಲ್ಲ.
ಇದನ್ನು ನೋಡಿ [v1 API ಜೀವನಚಕ್ರ](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

## ದೋಷನಿವಾರಣೆ

### ಪರಿಸರ ವೇರಿಯಬಲ್‌ಗಳು ಲೋಡ್ ಆಗಿಲ್ಲ

**ಲಕ್ಷಣಗಳು:**
- ಸ್ಕ್ರಿಪ್ಟ್‌ಗಳು ತಪ್ಪಾದ ಮಾದರಿಗಳನ್ನು ಬಳಸುತ್ತಿವೆ
- ಸಂಪರ್ಕ ದೋಷಗಳು
- ವೇರಿಯಬಲ್‌ಗಳನ್ನು ಗುರುತಿಸಲಾಗುತ್ತಿಲ್ಲ

**ಪರಿಹಾರಗಳು:**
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

### ಸೇವೆಯ ಸಂಪರ್ಕ ಸಮಸ್ಯೆಗಳು

**ಲಕ್ಷಣಗಳು:**
- "ಸಂಪರ್ಕ ನಿರಾಕರಿಸಲಾಗಿದೆ" ದೋಷಗಳು
- "ಸೇವೆ ಲಭ್ಯವಿಲ್ಲ"
- ಸಮಯ ಮೀರಿದ ದೋಷಗಳು

**ಪರಿಹಾರಗಳು:**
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

### ಮಾದರಿ ಕಂಡುಬಂದಿಲ್ಲ

**ಲಕ್ಷಣಗಳು:**
- "ಮಾದರಿ ಕಂಡುಬಂದಿಲ್ಲ" ದೋಷಗಳು
- "ಅಲಿಯಾಸ್ ಗುರುತಿಸಲಾಗಿಲ್ಲ"

**ಪರಿಹಾರಗಳು:**
```bash
# 1. List available models
foundry model list

# 2. Load required model
foundry run phi-4-mini

# 3. Update .env with available model
FOUNDRY_LOCAL_ALIAS=<available-model>
```

### ಆಮದು ದೋಷಗಳು

**ಲಕ್ಷಣಗಳು:**
- "ಮಾಡ್ಯೂಲ್ ಕಂಡುಬಂದಿಲ್ಲ" ದೋಷಗಳು

**ಪರಿಹಾರಗಳು:**

```bash
# 1. Activate virtual environment
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# 2. Install dependencies
pip install -r requirements.txt
```

## ಸಂರಚನೆಯನ್ನು ಪರೀಕ್ಷಿಸುವುದು

### ಪರಿಸರ ಲೋಡ್ ಆಗಿರುವುದನ್ನು ಪರಿಶೀಲಿಸಿ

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

### Foundry Local ಸಂಪರ್ಕವನ್ನು ಪರೀಕ್ಷಿಸಿ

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

## ಭದ್ರತೆಯ ಅತ್ಯುತ್ತಮ ಅಭ್ಯಾಸಗಳು

### 1. ರಹಸ್ಯಗಳನ್ನು ಎಂದಿಗೂ ಕಮಿಟ್ ಮಾಡಬೇಡಿ

```bash
# .gitignore should include:
.env
.env.local
*.key
```

### 2. ಪ್ರತ್ಯೇಕ .env ಫೈಲ್‌ಗಳನ್ನು ಬಳಸಿ

```bash
.env              # Default configuration
.env.local        # Local overrides (gitignored)
.env.production   # Production config (secure storage)
```

### 3. API ಕೀಗಳನ್ನು ಬದಲಾಯಿಸಿ

```bash
# For Azure OpenAI or other cloud services
# Regularly rotate keys and update .env
```

### 4. ಪರಿಸರ-ನಿರ್ದಿಷ್ಟ ಸಂರಚನೆಯನ್ನು ಬಳಸಿ

```bash
# Connect to an existing development service
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1

# Or bind the local SDK web service to a custom port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Production (use secrets management)
FOUNDRY_LOCAL_ENDPOINT=${PROD_FOUNDRY_ENDPOINT}
```

## SDK ದಸ್ತಾವೇಜುಗಳು

- **ಮುಖ್ಯ ರೆಪೊಸಿಟರಿ**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **API ದಸ್ತಾವೇಜುಗಳು**: ಇತ್ತೀಚಿನ ಮಾಹಿತಿಗಾಗಿ SDK ರೆಪೊಸಿಟರಿಯನ್ನು ಪರಿಶೀಲಿಸಿ

## ಹೆಚ್ಚುವರಿ ಸಂಪನ್ಮೂಲಗಳು

- `QUICK_START.md` - ಪ್ರಾರಂಭಿಸುವ ಮಾರ್ಗದರ್ಶಿ
- `Workshop/samples/*/README.md` - ಮಾದರಿ-ನಿರ್ದಿಷ್ಟ ಮಾರ್ಗದರ್ಶಿಗಳು

---

**ಕೊನೆಯದಾಗಿ ನವೀಕರಿಸಿದ್ದು**: 2025-01-08  
**ಆವೃತ್ತಿ**: 2.0  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->