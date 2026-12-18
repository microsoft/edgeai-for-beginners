# Guide for Setting Up Environment

## Overview

Di Workshop samples dey use environment variables for configuration, and dem gather am for di `.env` file wey dey for di root of di repository. Dis one dey make customization easy without changing code.

## Quick Start

### 1. Check Say Prerequisites Dey Ready

```bash
# Check Foundry Local is installed
foundry --version

# Check service is running
foundry server status

# Load a model
foundry run qwen3-0.6b
```

### 2. Set Up Environment

Di `.env` file don already set up wit sensible default settings. Most users no go need change anything.

**Optional**: Check and customize settings:
```bash
# Edit .env file
notepad .env  # Windows
nano .env     # macOS/Linux
```

### 3. Apply Configuration

**For Python Scripts:**
```bash
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
# Environment variables automatically loaded
```

**For Notebooks:**
```python
# Restart kernel after .env changes
# Variables are loaded when cells execute
```

## Reference for Environment Variables

### Main Configuration

| Variable | Default | Description |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | `qwen3-0.6b` | Default model for samples |
| `FOUNDRY_LOCAL_ENDPOINT` | (empty) | Connect to service wey dey compatible wit OpenAI already |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | Optional local SDK web-service bind URL |
| `PYTHONPATH` | Workshop paths | Python module search path |

**When to set am FOUNDRY_LOCAL_ENDPOINT:**
- Remote Foundry Local instance
- Use HTTPS for hosts wey no dey loopback; HTTP na only for localhost or loopback IP.

**Example:**
```bash
# Local custom bind port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Remote instance
FOUNDRY_LOCAL_ENDPOINT=https://192.168.1.50:<port>/v1
```

### Variables for Each Session

#### Session 02: RAG Pipeline
| Variable | Default | Purpose |
|----------|---------|---------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | Embedding model |
| `RAG_QUESTION` | Don configure am already | Test question |

#### Session 03: Benchmarking
| Variable | Default | Purpose |
|----------|---------|---------|
| `BENCH_MODELS` | `qwen3-0.6b,qwen2.5-0.5b` | Models wey dem go benchmark |
| `BENCH_ROUNDS` | `3` | Number of iterations for each model |
| `BENCH_PROMPT` | Don configure am already | Test prompt |
| `BENCH_STREAM` | `0` | Measure latency before di first token |

#### Session 04: Model Comparison
| Variable | Default | Purpose |
|----------|---------|---------|
| `SLM_ALIAS` | `qwen3-0.6b` | Small language model |
| `LLM_ALIAS` | `qwen2.5-7b` | Big language model |
| `COMPARE_PROMPT` | Don configure am already | Prompt for comparison |
| `COMPARE_RETRIES` | `2` | Number of retry attempts |

#### Session 05: Multi-Agent Orchestration
| Variable | Default | Purpose |
|----------|---------|---------|
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | Researcher agent model |
| `AGENT_MODEL_EDITOR` | `qwen3-0.6b` | Editor agent model |
| `AGENT_QUESTION` | Don configure am already | Test question |

### Configuration for Reliability

| Variable | Default | Purpose |
|----------|---------|---------|
| `SHOW_USAGE` | `1` | Print token usage |
| `RETRY_ON_FAIL` | `1` | Turn on retry logic |
| `RETRY_BACKOFF` | `1.0` | Retry delay (seconds) |

## Common Configurations

### Development Setup (Fast Iteration)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen3-0.6b
BENCH_MODELS=qwen3-0.6b
SHOW_USAGE=1
```

### Production Setup (Focus on Quality)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen2.5-7b
AGENT_MODEL_PRIMARY=phi-4-mini
AGENT_MODEL_EDITOR=qwen2.5-7b
SHOW_USAGE=0
```

### Setup for Benchmarking
```bash
BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b,qwen2.5-7b
BENCH_ROUNDS=5
BENCH_STREAM=1
```

### Specialization for Multi-Agent
```bash
AGENT_MODEL_PRIMARY=qwen3-0.6b        # Small default model
AGENT_MODEL_EDITOR=qwen2.5-7b         # Quality for editing
```

### Remote Development
```bash
FOUNDRY_LOCAL_ENDPOINT=https://dev-server.local:<port>/v1
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
```

## Models Wey We Recommend

### By Use Case

**General Purpose:**
- `phi-4-mini` - Quality and speed dey balanced

**Fast Responses:**
- `qwen2.5-0.5b` - E fast well, and e good for classification
- `phi-4-mini` - E fast and quality good

**High Quality:**
- `qwen2.5-7b` - Quality pass, but e use more resources
- `phi-4-mini` - Quality good, and e use less resources

**Code Generation:**
- `qwen2.5-coder-0.5b` - Dem specialize am for code
- `phi-4-mini` - General-purpose coding

### By Resources Wey Dey Available

**Low Resources (< 8GB RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-0.5b
SLM_ALIAS=qwen2.5-0.5b
LLM_ALIAS=phi-4-mini
```

**Medium Resources (8-16GB RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=phi-4-mini
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-7b
```

**High Resources (16GB+ RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-7b
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-14b
```

## Advanced Configuration

### Custom Endpoints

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

### Temperature & Sampling (Override am for Code)

```python
# In your scripts/notebooks
os.environ['TEMPERATURE'] = '0.7'
os.environ['TOP_P'] = '0.9'
```

### Azure OpenAI Hybrid Setup

```bash
# Use local for development
FOUNDRY_LOCAL_ALIAS=phi-4-mini

# Configure Azure for production fallback
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
AZURE_OPENAI_API_KEY=your-key-here
```

Di Azure cloud samples dey use di Foundry Models v1 API wey don generally become available for
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; no dated `api-version` setting dey needed.
See di [v1 API lifecycle](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

## Troubleshooting

### Environment Variables No Load

**Symptoms:**
- Scripts dey use wrong models
- Connection errors
- Dem no recognize variables

**Solutions:**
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

### Service Connection Issues

**Symptoms:**
- Errors wey talk say “Connection refused”
- “Service no dey available”
- Timeout errors

**Solutions:**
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

### Dem No Find Model

**Symptoms:**
- Errors wey talk say “Model not found”
- “Dem no recognize alias”

**Solutions:**
```bash
# 1. List available models
foundry model list

# 2. Load required model
foundry run phi-4-mini

# 3. Update .env with available model
FOUNDRY_LOCAL_ALIAS=<available-model>
```

### Import Errors

**Symptoms:**
- Errors wey talk say “Module not found”

**Solutions:**

```bash
# 1. Activate virtual environment
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# 2. Install dependencies
pip install -r requirements.txt
```

## Test Configuration

### Check Say Environment Load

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

### Test Foundry Local Connection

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

## Security Best Practices

### 1. No Ever Commit Secrets

```bash
# .gitignore should include:
.env
.env.local
*.key
```

### 2. Use Different .env Files

```bash
.env              # Default configuration
.env.local        # Local overrides (gitignored)
.env.production   # Production config (secure storage)
```

### 3. Change API Keys Regularly

```bash
# For Azure OpenAI or other cloud services
# Regularly rotate keys and update .env
```

### 4. Use Config Wey Match Each Environment

```bash
# Connect to an existing development service
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1

# Or bind the local SDK web service to a custom port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Production (use secrets management)
FOUNDRY_LOCAL_ENDPOINT=${PROD_FOUNDRY_ENDPOINT}
```

## SDK Documentation

- **Main Repository**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **API Documentation**: Check SDK repository for latest

## Other Resources

- `QUICK_START.md` - Guide to get started
- `Workshop/samples/*/README.md` - Guides for each sample

---

**Last Updated**: 2025-01-08  
**Version**: 2.0  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->