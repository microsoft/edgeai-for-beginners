# ਵਰਕਸ਼ਾਪ ਨੋਟਬੁੱਕਾਂ - ਤੁਰੰਤ ਸ਼ੁਰੂਆਤ ਗਾਈਡ

## ਵਿਸ਼ਾ-ਸੂਚੀ

- [ਪੂਰਵ-ਲੋੜਾਂ](#prerequisites)
- [ਸ਼ੁਰੂਆਤੀ ਸੈੱਟਅੱਪ](#initial-setup)
- [ਸੈਸ਼ਨ 04: ਮਾਡਲਾਂ ਦੀ ਤੁਲਨਾ](#session-04-model-comparison)
- [ਸੈਸ਼ਨ 05: ਬਹੁ-ਏਜੰਟ ਆਰਕੇਸਟ੍ਰੇਟਰ](#session-05-multi-agent-orchestrator)
- [ਸੈਸ਼ਨ 06: ਇਰਾਦੇ-ਆਧਾਰਿਤ ਮਾਡਲ ਰੂਟਿੰਗ](#session-06-intent-based-model-routing)
- [ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ](#environment-variables)
- [ਆਮ ਕਮਾਂਡਾਂ](#common-commands)

---

## ਪੂਰਵ-ਲੋੜਾਂ

### 1. Foundry Local ਇੰਸਟਾਲ ਕਰੋ

**Windows:**
```bash
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**ਇੰਸਟਾਲੇਸ਼ਨ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ:**
```bash
foundry --version
```

### 2. Python ਨਿਰਭਰਤਾਵਾਂ ਇੰਸਟਾਲ ਕਰੋ

```bash
cd Workshop
pip install -r requirements.txt
```

ਜਾਂ ਹਰ ਇੱਕ ਨੂੰ ਵੱਖਰੇ ਤੌਰ 'ਤੇ ਇੰਸਟਾਲ ਕਰੋ:
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0" numpy requests
```

---

## ਸ਼ੁਰੂਆਤੀ ਸੈੱਟਅੱਪ

### Foundry Local ਸੇਵਾ ਸ਼ੁਰੂ ਕਰੋ

**ਕੋਈ ਵੀ ਨੋਟਬੁੱਕ ਚਲਾਉਣ ਤੋਂ ਪਹਿਲਾਂ ਲਾਜ਼ਮੀ:**

```bash
# Start the service
foundry server start

# Verify it's running
foundry server status
```

ਉਮੀਦਿਤ ਆਉਟਪੁੱਟ:
```
✅ Service started successfully
Endpoint: http://localhost:<port>
```

### ਮਾਡਲ ਡਾਊਨਲੋਡ ਕਰੋ ਅਤੇ ਲੋਡ ਕਰੋ

ਨੋਟਬੁੱਕਾਂ ਵਿੱਚ ਇਹ ਮਾਡਲ ਮੂਲ ਰੂਪ ਵਿੱਚ ਵਰਤੇ ਜਾਂਦੇ ਹਨ:

```bash
# Download models (first time only - may take several minutes)
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini
foundry model download qwen2.5-0.5b

# Load models into memory
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

### ਸੈੱਟਅੱਪ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ

```bash
# List loaded models
foundry model list

# Check service health
curl http://localhost:<port>/v1/models
```

---

## ਸੈਸ਼ਨ 04: ਮਾਡਲਾਂ ਦੀ ਤੁਲਨਾ

### ਉਦੇਸ਼
ਛੋਟੇ ਭਾਸ਼ਾ ਮਾਡਲਾਂ (SLM) ਅਤੇ ਵੱਡੇ ਭਾਸ਼ਾ ਮਾਡਲਾਂ (LLM).

### ਤੁਰੰਤ ਸੈੱਟਅੱਪ

```bash
# Start service (if not already running)
foundry server start

# Load required models
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

### ਨੋਟਬੁੱਕ ਚਲਾਉਣਾ

1. **ਖੋਲ੍ਹੋ** `session04_model_compare.ipynb` VS Code ਜਾਂ Jupyter ਵਿੱਚ
2. **ਕਰਨਲ ਮੁੜ ਚਾਲੂ ਕਰੋ** (ਕਰਨਲ → ਕਰਨਲ ਮੁੜ ਚਾਲੂ ਕਰੋ)
3. **ਸਾਰੇ ਸੈੱਲ ਚਲਾਓ** ਕ੍ਰਮਵਾਰ

### ਮੁੱਖ ਸੰਰਚਨਾ

**ਮੂਲ ਮਾਡਲ:**
- **SLM:** `phi-4-mini` (~4GB RAM, ਵੱਧ ਤੇਜ਼)
- **LLM:** `qwen2.5-1.5b` (~3GB RAM, ਮੈਮੋਰੀ ਲਈ ਅਨੁਕੂਲਿਤ)

**ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ (ਵਿਕਲਪਿਕ):**
```python
import os
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'
```

### ਉਮੀਦਿਤ ਆਉਟਪੁੱਟ

```
================================================================================
COMPARISON SUMMARY
================================================================================
Alias                Latency(s)      Tokens     Route
--------------------------------------------------------------------------------
phi-4-mini           1.234           150        chat.completions
qwen2.5-1.5b           2.456           180        chat.completions
================================================================================

💡 SLM is 1.99x faster than LLM for this prompt
```

### ਅਨੁਕੂਲਿਤ ਕਰਨਾ

**ਵੱਖਰੇ ਮਾਡਲ ਵਰਤੋ:**
```python
os.environ['SLM_ALIAS'] = 'phi-3.5-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
```

**ਕਸਟਮ ਪ੍ਰੌਂਪਟ:**
```python
os.environ['COMPARE_PROMPT'] = 'Explain quantum computing in simple terms'
```

### ਜਾਂਚ-ਸੂਚੀ

- [ ] ਸੈੱਲ 12 ਸਹੀ ਮਾਡਲ ਦਿਖਾਉਂਦਾ ਹੈ (phi-4-mini, qwen2.5-1.5b)
- [ ] ਸੈੱਲ 12 ਸਹੀ ਐਂਡਪੌਇੰਟ ਦਿਖਾਉਂਦਾ ਹੈ (ਪੋਰਟ <port>)
- [ ] ਸੈੱਲ 16 ਦੀ ਡਾਇਗਨੌਸਟਿਕ ਜਾਂਚ ਸਫਲ ਹੁੰਦੀ ਹੈ (✅ ਸੇਵਾ ਚੱਲ ਰਹੀ ਹੈ)
- [ ] ਸੈੱਲ 20 ਦੀ ਸ਼ੁਰੂਆਤੀ ਜਾਂਚ ਸਫਲ ਹੁੰਦੀ ਹੈ (ਦੋਵੇਂ ਮਾਡਲ ਠੀਕ ਹਨ)
- [ ] ਸੈੱਲ 22 ਦੀ ਤੁਲਨਾ ਲੇਟੈਂਸੀ ਮੁੱਲਾਂ ਸਮੇਤ ਪੂਰੀ ਹੁੰਦੀ ਹੈ
- [ ] ਸੈੱਲ 24 ਦੀ ਜਾਂਚ ਵਿੱਚ 🎉 ਸਾਰੀਆਂ ਜਾਂਚਾਂ ਸਫਲ ਦਿਖਾਈ ਦਿੰਦੀਆਂ ਹਨ!

### ਸਮੇਂ ਦਾ ਅੰਦਾਜ਼ਾ
- **ਪਹਿਲੀ ਵਾਰ ਚਲਾਉਣਾ:** 5-10 ਮਿੰਟ (ਮਾਡਲ ਡਾਊਨਲੋਡ ਕਰਨ ਸਮੇਤ)
- **ਇਸ ਤੋਂ ਬਾਅਦ ਦੇ ਰਨ:** 1-2 ਮਿੰਟ

---

## ਸੈਸ਼ਨ 05: ਬਹੁ-ਏਜੰਟ ਆਰਕੇਸਟ੍ਰੇਟਰ

### ਉਦੇਸ਼
Foundry Local SDK ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਬਹੁ-ਏਜੰਟ ਸਹਿਯੋਗ ਦਿਖਾਓ - ਏਜੰਟ ਮਿਲ ਕੇ ਹੋਰ ਨਿਖਰੇ ਹੋਏ ਨਤੀਜੇ ਤਿਆਰ ਕਰਦੇ ਹਨ।

### ਤੁਰੰਤ ਸੈੱਟਅੱਪ

```bash
# Start service
foundry server start

# Load models
foundry run phi-4-mini  # Primary model
foundry run qwen2.5-7b  # Optional: higher quality editor
```

### ਨੋਟਬੁੱਕ ਚਲਾਉਣਾ

1. **ਖੋਲ੍ਹੋ** `session05_agents_orchestrator.ipynb`
2. **ਕਰਨਲ ਮੁੜ ਚਾਲੂ ਕਰੋ**
3. **ਸਾਰੇ ਸੈੱਲ ਚਲਾਓ** ਕ੍ਰਮਵਾਰ

### ਮੁੱਖ ਸੰਰਚਨਾ

**ਮੂਲ ਸੈੱਟਅੱਪ (ਦੋਵੇਂ ਏਜੰਟਾਂ ਲਈ ਇੱਕੋ ਮਾਡਲ):**
```python
PRIMARY_ALIAS = 'phi-4-mini'
EDITOR_ALIAS = 'phi-4-mini'  # Uses same model
```

**ਉੱਨਤ ਸੈੱਟਅੱਪ (ਵੱਖਰੇ ਮਾਡਲ):**
```python
import os
os.environ['AGENT_MODEL_PRIMARY'] = 'phi-4-mini'     # Fast for research
os.environ['AGENT_MODEL_EDITOR'] = 'qwen2.5-7b'      # High quality for editing
```

### ਆਰਕੀਟੈਕਚਰ

```
User Question
    ↓
Researcher Agent (phi-4-mini)
  → Gathers bullet points
    ↓
Editor Agent (phi-4-mini or qwen2.5-7b)
  → Refines into executive summary
    ↓
Final Output
```

### ਉਮੀਦਿਤ ਆਉਟਪੁੱਟ

```
================================================================================
[Pipeline] Question: Explain why edge AI matters for compliance.
================================================================================

[Stage 1: Research]
Output: • Edge AI processes data locally, reducing transmission...

[Stage 2: Editorial Refinement]
Output: Executive Summary: Edge AI enhances compliance by keeping data...

[FINAL OUTPUT]
Executive Summary: Edge AI enhances compliance by keeping sensitive data
on-premises and reduces latency through local processing.

[METADATA]
Models used: {'researcher': 'phi-4-mini', 'editor': 'phi-4-mini'}
```

### ਵਿਸਤਾਰ

**ਹੋਰ ਏਜੰਟ ਸ਼ਾਮਲ ਕਰੋ:**
```python
critic = Agent(
    name='Critic',
    system='Review content for accuracy',
    client=client,
    model_id=model_id
)
```

**ਬੈਚ ਜਾਂਚ:**
```python
test_questions = [
    "What are benefits of local AI?",
    "How does RAG improve accuracy?",
]

for q in test_questions:
    result = pipeline(q, verbose=False)
    print(result['final'])
```

### ਸਮੇਂ ਦਾ ਅੰਦਾਜ਼ਾ
- **ਪਹਿਲੀ ਵਾਰ ਚਲਾਉਣਾ:** 3-5 ਮਿੰਟ
- **ਇਸ ਤੋਂ ਬਾਅਦ ਦੇ ਰਨ:** ਹਰ ਸਵਾਲ ਲਈ 1-2 ਮਿੰਟ

---

## ਸੈਸ਼ਨ 06: ਇਰਾਦੇ-ਆਧਾਰਿਤ ਮਾਡਲ ਰੂਟਿੰਗ

### ਉਦੇਸ਼
ਪਛਾਣੇ ਗਏ ਇਰਾਦੇ ਦੇ ਆਧਾਰ 'ਤੇ ਪ੍ਰੌਂਪਟਾਂ ਨੂੰ ਸਮਰਪਿਤ ਮਾਡਲਾਂ ਵੱਲ ਬੁੱਧੀਮਾਨੀ ਨਾਲ ਭੇਜੋ।

### ਤੁਰੰਤ ਸੈੱਟਅੱਪ

```bash
# Start service
foundry server start

# Load all routing models (CPU variants recommended)
foundry run qwen3-0.6b
foundry run phi-4-mini
foundry run phi-3.5-mini
```

**ਨੋਟ:** ਵੱਧ ਤੋਂ ਵੱਧ ਅਨੁਕੂਲਤਾ ਲਈ ਸੈਸ਼ਨ 06 ਵਿੱਚ ਮੂਲ ਰੂਪ ਵਿੱਚ CPU ਮਾਡਲ ਵਰਤੇ ਜਾਂਦੇ ਹਨ।

### ਨੋਟਬੁੱਕ ਚਲਾਉਣਾ

1. **ਖੋਲ੍ਹੋ** `session06_models_router.ipynb`
2. **ਕਰਨਲ ਮੁੜ ਚਾਲੂ ਕਰੋ**
3. **ਸਾਰੇ ਸੈੱਲ ਚਲਾਓ** ਕ੍ਰਮਵਾਰ

### ਮੁੱਖ ਸੰਰਚਨਾ

**ਮੂਲ ਕੈਟਾਲੌਗ (CPU ਮਾਡਲ):**
```python
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

**ਵਿਕਲਪ (GPU ਮਾਡਲ):**
```python
# Uncomment GPU catalog in Cell #6 if you have sufficient VRAM (8GB+)
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

### ਇਰਾਦੇ ਦੀ ਪਛਾਣ

ਰਾਊਟਰ ਇਰਾਦੇ ਦੀ ਪਛਾਣ ਕਰਨ ਲਈ regex ਪੈਟਰਨ ਵਰਤਦਾ ਹੈ:

| ਇਰਾਦਾ | ਪੈਟਰਨ ਦੀਆਂ ਉਦਾਹਰਨਾਂ | ਇਸ ਵੱਲ ਭੇਜਿਆ ਜਾਂਦਾ ਹੈ |
|--------|-----------------|-----------|
| `code` | "refactor", "implement function" | phi-3.5-mini |
| `classification` | "categorize", "classify this" | qwen2.5-0.5b |
| `summarize` | "summarize", "tl;dr" | qwen3-0.6b |
| `general` | ਬਾਕੀ ਸਭ ਕੁਝ | qwen3-0.6b |

### ਉਮੀਦਿਤ ਆਉਟਪੁੱਟ

```
✓ Using CPU-optimized models (default configuration)
  Models: qwen3-0.6b, qwen2.5-0.5b, phi-3.5-mini

Routing prompts to specialized models...
============================================================

Prompt: Refactor this Python function for readability
  Intent: code           | Model: phi-3.5-mini
  Output: Here's a refactored version...
  Tokens: 156

Prompt: Categorize this email as urgent or normal
  Intent: classification | Model: qwen2.5-0.5b
  Output: Category: Normal
  Tokens: 45

✓ Success! All prompts routed correctly.
```

### ਅਨੁਕੂਲਿਤ ਕਰਨਾ

**ਕਸਟਮ ਇਰਾਦਾ ਸ਼ਾਮਲ ਕਰੋ:**
```python
import re

# Add to RULES
RULES.append((re.compile('translate|翻译', re.I), 'translation'))

# Add capability to catalog
CATALOG['qwen3-0.6b']['capabilities'].append('translation')
```

**ਟੋਕਨ ਟ੍ਰੈਕਿੰਗ ਚਾਲੂ ਕਰੋ:**
```python
import os
os.environ['SHOW_USAGE'] = '1'
```

### GPU ਮਾਡਲਾਂ 'ਤੇ ਬਦਲਣਾ

ਜੇ ਤੁਹਾਡੇ ਕੋਲ 8GB+ VRAM ਹੈ:

1. ਵਿੱਚ **ਸੈੱਲ #6**, CPU ਕੈਟਾਲੌਗ ਨੂੰ ਟਿੱਪਣੀ ਕਰਕੇ ਬੰਦ ਕਰੋ
2. GPU ਕੈਟਾਲੌਗ ਦੀ ਟਿੱਪਣੀ ਹਟਾਓ
3. GPU ਮਾਡਲ ਲੋਡ ਕਰੋ:
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-0.5b
   foundry run phi-3.5-mini
   ```
4. ਕਰਨਲ ਮੁੜ ਚਾਲੂ ਕਰੋ ਅਤੇ ਨੋਟਬੁੱਕ ਫਿਰ ਚਲਾਓ

### ਸਮੇਂ ਦਾ ਅੰਦਾਜ਼ਾ
- **ਪਹਿਲੀ ਵਾਰ ਚਲਾਉਣਾ:** 5-10 ਮਿੰਟ (ਮਾਡਲ ਲੋਡ ਕਰਨ ਲਈ)
- **ਇਸ ਤੋਂ ਬਾਅਦ ਦੇ ਰਨ:** ਹਰ ਟੈਸਟ ਲਈ 30-60 ਸਕਿੰਟ

---

## ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ

### ਗਲੋਬਲ ਸੰਰਚਨਾ

Jupyter ਸ਼ੁਰੂ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਸੈੱਟ ਕਰੋ/VS Code:

**Windows (Command Prompt):**
```cmd
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
set SHOW_USAGE=1
set RETRY_ON_FAIL=1
```

**Windows (PowerShell):**
```powershell
$env:FOUNDRY_LOCAL_ENDPOINT="http://localhost:<port>/v1"
$env:SHOW_USAGE="1"
$env:RETRY_ON_FAIL="1"
```

**macOS/Linux:**
```bash
export FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
export SHOW_USAGE=1
export RETRY_ON_FAIL=1
```

### ਨੋਟਬੁੱਕ ਵਿੱਚ ਸੰਰਚਨਾ

ਕਿਸੇ ਵੀ ਨੋਟਬੁੱਕ ਦੇ ਸ਼ੁਰੂ ਵਿੱਚ ਸੈੱਟ ਕਰੋ:

```python
import os

# Foundry Local configuration
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'

# Model selection
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'

# Agent models
os.environ['AGENT_MODEL_PRIMARY'] = 'phi-4-mini'
os.environ['AGENT_MODEL_EDITOR'] = 'qwen2.5-7b'

# Debugging
os.environ['SHOW_USAGE'] = '1'       # Show token usage
os.environ['RETRY_ON_FAIL'] = '1'    # Enable retries
os.environ['RETRY_BACKOFF'] = '2.0'  # Retry delay
```

---

## ਆਮ ਕਮਾਂਡਾਂ

### ਸੇਵਾ ਪ੍ਰਬੰਧਨ

```bash
# Start service
foundry server start

# Check status
foundry server status

# Stop service
foundry server stop

# View logs
foundry server logs
```

### ਮਾਡਲ ਪ੍ਰਬੰਧਨ

```bash
# List all available models in catalog
foundry model list

# List loaded models
foundry model list

# Download a model
foundry model download phi-4-mini

# Load a model
foundry run phi-4-mini

# Unload a model
foundry model unload phi-4-mini

# Remove a model
foundry cache remove phi-4-mini

# Get model info
foundry model info phi-4-mini
```

### ਐਂਡਪੌਇੰਟਾਂ ਦੀ ਜਾਂਚ

```bash
# Check service health
curl http://localhost:<port>/health

# List available models via API
curl http://localhost:<port>/v1/models

# Test model completion
# Use the exact variant ID returned by /v1/models, not the catalog alias.
curl http://localhost:<port>/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "qwen3-0.6b-generic-cpu:4",
    "messages": [{"role":"user","content":"Hello"}],
    "max_tokens": 50
  }'
```

### ਡਾਇਗਨੌਸਟਿਕ ਕਮਾਂਡਾਂ

```bash
# Check everything
foundry --version
foundry server status
foundry model list
foundry device info

# GPU status (NVIDIA)
nvidia-smi

# NPU status (Qualcomm)
foundry device info
```

---

## ਸਭ ਤੋਂ ਵਧੀਆ ਤਰੀਕੇ

### ਕੋਈ ਵੀ ਨੋਟਬੁੱਕ ਸ਼ੁਰੂ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ

1. **ਜਾਂਚੋ ਕਿ ਸੇਵਾ ਚੱਲ ਰਹੀ ਹੈ:**
   ```bash
   foundry server status
   ```

2. **ਪੁਸ਼ਟੀ ਕਰੋ ਕਿ ਮਾਡਲ ਲੋਡ ਹੋ ਗਏ ਹਨ:**
   ```bash
   foundry model list
   ```

3. **ਨੋਟਬੁੱਕ ਕਰਨਲ ਮੁੜ ਚਾਲੂ ਕਰੋ** ਜੇ ਮੁੜ ਚਲਾ ਰਹੇ ਹੋ

4. **ਸਾਰੇ ਆਉਟਪੁੱਟ ਸਾਫ਼ ਕਰੋ** ਸਾਫ਼-ਸੁਥਰੇ ਰਨ ਲਈ

### ਸਰੋਤ ਪ੍ਰਬੰਧਨ

1. **ਮੂਲ ਰੂਪ ਵਿੱਚ CPU ਮਾਡਲ ਵਰਤੋ** ਅਨੁਕੂਲਤਾ ਲਈ
2. **GPU ਮਾਡਲਾਂ 'ਤੇ ਬਦਲੋ** ਸਿਰਫ਼ ਤਾਂ ਜੇ ਤੁਹਾਡੇ ਕੋਲ 8GB+ VRAM ਹੋਵੇ
3. **ਹੋਰ GPU ਐਪਲੀਕੇਸ਼ਨਾਂ ਬੰਦ ਕਰੋ** ਚਲਾਉਣ ਤੋਂ ਪਹਿਲਾਂ
4. **ਸੇਵਾ ਚਾਲੂ ਰੱਖੋ** ਨੋਟਬੁੱਕ ਸੈਸ਼ਨਾਂ ਦੇ ਵਿਚਕਾਰ
5. **ਸਰੋਤਾਂ ਦੀ ਵਰਤੋਂ 'ਤੇ ਨਜ਼ਰ ਰੱਖੋ** Task Manager ਨਾਲ / nvidia-smi

### ਸਮੱਸਿਆ-ਨਿਵਾਰਣ

1. **ਹਮੇਸ਼ਾ ਪਹਿਲਾਂ ਸੇਵਾ ਦੀ ਜਾਂਚ ਕਰੋ** ਕੋਡ ਦੀ ਸਮੱਸਿਆ ਲੱਭਣ ਤੋਂ ਪਹਿਲਾਂ
2. **ਕਰਨਲ ਮੁੜ ਚਾਲੂ ਕਰੋ** ਜੇ ਪੁਰਾਣੀ ਸੰਰਚਨਾ ਦਿਖਾਈ ਦੇਵੇ
3. **ਡਾਇਗਨੌਸਟਿਕ ਸੈੱਲ ਮੁੜ ਚਲਾਓ** ਕੋਈ ਵੀ ਤਬਦੀਲੀ ਕਰਨ ਤੋਂ ਬਾਅਦ
4. **ਮਾਡਲ ਦੇ ਨਾਂ ਜਾਂਚੋ** ਕਿ ਉਹ ਲੋਡ ਕੀਤੇ ਮਾਡਲਾਂ ਨਾਲ ਮੇਲ ਖਾਂਦੇ ਹਨ
5. **ਐਂਡਪੌਇੰਟ ਪੋਰਟ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ** ਕਿ ਇਹ ਸੇਵਾ ਦੀ ਸਥਿਤੀ ਨਾਲ ਮੇਲ ਖਾਂਦਾ ਹੈ

---

## ਤੁਰੰਤ ਹਵਾਲਾ: ਮਾਡਲ ਉਪਨਾਮ

### ਆਮ ਮਾਡਲ

| ਉਪਨਾਮ | ਆਕਾਰ | ਸਭ ਤੋਂ ਵਧੀਆ ਵਰਤੋਂ | RAM/VRAM | ਰੂਪਾਂਤਰ |
|-------|------|----------|----------|----------|
| `phi-4-mini` | ~4B | ਆਮ ਗੱਲਬਾਤ, ਸੰਖੇਪ | 4-6GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `phi-3.5-mini` | ~3.5B | ਕੋਡ ਬਣਾਉਣਾ, ਰੀਫੈਕਟਰਿੰਗ | 3-5GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `qwen2.5-1.5b` | ~3B | ਆਮ ਕੰਮ, ਕੁਸ਼ਲ | 3-4GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-1.5b` | ~1.5B | ਤੇਜ਼, ਘੱਟ ਸਰੋਤਾਂ ਦੀ ਵਰਤੋਂ | 2-3GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-0.5b` | ~0.5B | ਵਰਗੀਕਰਨ, ਘੱਟੋ-ਘੱਟ ਸਰੋਤਾਂ ਦੀ ਵਰਤੋਂ | 1-2GB | `-cpu`, `-cuda-gpu` |

### ਰੂਪਾਂਤਰਾਂ ਦੇ ਨਾਂ

- **ਮੂਲ ਨਾਂ** (ਜਿਵੇਂ, `phi-4-mini`): ਤੁਹਾਡੇ ਹਾਰਡਵੇਅਰ ਲਈ ਸਭ ਤੋਂ ਵਧੀਆ ਰੂਪਾਂਤਰ ਆਪਣੇ ਆਪ ਚੁਣਦਾ ਹੈ
- **`-cpu`**: CPU ਲਈ ਅਨੁਕੂਲਿਤ, ਹਰ ਥਾਂ ਕੰਮ ਕਰਦਾ ਹੈ
- **`-cuda-gpu`**: NVIDIA GPU ਲਈ ਅਨੁਕੂਲਿਤ, 8GB+ VRAM ਦੀ ਲੋੜ ਹੈ
- **`-npu`**: Qualcomm NPU ਲਈ ਅਨੁਕੂਲਿਤ, NPU ਡਰਾਈਵਰਾਂ ਦੀ ਲੋੜ ਹੈ

**ਸਿਫ਼ਾਰਸ਼:** ਮੂਲ ਨਾਂ ਵਰਤੋ (ਪਿਛੇਤਰ ਤੋਂ ਬਿਨਾਂ) ਅਤੇ Foundry Local ਨੂੰ ਆਪਣੇ ਆਪ ਸਭ ਤੋਂ ਵਧੀਆ ਰੂਪਾਂਤਰ ਚੁਣਨ ਦਿਓ।

---

## ਸਫਲਤਾ ਦੇ ਸੰਕੇਤ

ਤੁਸੀਂ ਤਿਆਰ ਹੋ ਜਦੋਂ ਤੁਹਾਨੂੰ ਇਹ ਦਿਖਾਈ ਦੇਵੇ:

✅ `foundry server status` "running" ਦਿਖਾਉਂਦਾ ਹੈ
✅ `foundry model list` ਤੁਹਾਡੇ ਲੋੜੀਂਦੇ ਮਾਡਲ ਦਿਖਾਉਂਦਾ ਹੈ
✅ ਸਹੀ ਐਂਡਪੌਇੰਟ 'ਤੇ ਸੇਵਾ ਪਹੁੰਚਯੋਗ ਹੈ
✅ ਹੈਲਥ ਜਾਂਚ 200 OK ਵਾਪਸ ਕਰਦੀ ਹੈ
✅ ਨੋਟਬੁੱਕ ਦੇ ਡਾਇਗਨੌਸਟਿਕ ਸੈੱਲ ਸਫਲ ਹੁੰਦੇ ਹਨ
✅ ਆਉਟਪੁੱਟ ਵਿੱਚ ਕਨੈਕਸ਼ਨ ਦੀਆਂ ਕੋਈ ਗਲਤੀਆਂ ਨਹੀਂ

---

## ਮਦਦ ਪ੍ਰਾਪਤ ਕਰੋ

### ਦਸਤਾਵੇਜ਼
- **ਮੁੱਖ ਰਿਪੋਜ਼ਟਰੀ**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **CLI ਹਵਾਲਾ**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **ਸਮੱਸਿਆ-ਨਿਵਾਰਣ**: ਵੇਖੋ `troubleshooting.md` ਇਸ ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ

### GitHub ਮੁੱਦੇ
- https://github.com/microsoft/Foundry-Local/issues
- https://github.com/microsoft/edgeai-for-beginners/issues

---

**ਆਖਰੀ ਅੱਪਡੇਟ:** 8 ਅਕਤੂਬਰ, 2025
**ਸੰਸਕਰਣ:** ਵਰਕਸ਼ਾਪ ਨੋਟਬੁੱਕਾਂ 2.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->