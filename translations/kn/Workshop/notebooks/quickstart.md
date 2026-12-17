# ಕಾರ್ಯಾಗಾರದ ನೋಟ್‌ಬುಕ್‌ಗಳು - ತ್ವರಿತ ಪ್ರಾರಂಭ ಮಾರ್ಗದರ್ಶಿ

## ವಿಷಯ ಸೂಚಿ

- [ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು](#prerequisites)
- [ಆರಂಭಿಕ ಸೆಟಪ್](#initial-setup)
- [ಅಧಿವೇಶನ 04: ಮಾದರಿಗಳ ಹೋಲಿಕೆ](#session-04-model-comparison)
- [ಅಧಿವೇಶನ 05: ಬಹು-ಏಜೆಂಟ್ ಆರ್ಕೆಸ್ಟ್ರೇಟರ್](#session-05-multi-agent-orchestrator)
- [ಅಧಿವೇಶನ 06: ಉದ್ದೇಶ-ಆಧಾರಿತ ಮಾದರಿ ರೂಟಿಂಗ್](#session-06-intent-based-model-routing)
- [ಪರಿಸರ ಚರಗಳು](#environment-variables)
- [ಸಾಮಾನ್ಯ ಆಜ್ಞೆಗಳು](#common-commands)

---

## ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು

### 1. Foundry Local ಸ್ಥಾಪಿಸಿ

**Windows:**
```bash
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**ಸ್ಥಾಪನೆಯನ್ನು ಪರಿಶೀಲಿಸಿ:**
```bash
foundry --version
```

### 2. Python ಅವಲಂಬನೆಗಳನ್ನು ಸ್ಥಾಪಿಸಿ

```bash
cd Workshop
pip install -r requirements.txt
```

ಅಥವಾ ಪ್ರತ್ಯೇಕವಾಗಿ ಸ್ಥಾಪಿಸಿ:
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0" numpy requests
```

---

## ಆರಂಭಿಕ ಸೆಟಪ್

### Foundry Local ಸೇವೆಯನ್ನು ಪ್ರಾರಂಭಿಸಿ

**ಯಾವುದೇ ನೋಟ್‌ಬುಕ್ ಚಲಾಯಿಸುವ ಮೊದಲು ಅಗತ್ಯವಿದೆ:**

```bash
# Start the service
foundry server start

# Verify it's running
foundry server status
```

ನಿರೀಕ್ಷಿತ ಔಟ್‌ಪುಟ್:
```
✅ Service started successfully
Endpoint: http://localhost:<port>
```

### ಮಾದರಿಗಳನ್ನು ಡೌನ್‌ಲೋಡ್ ಮಾಡಿ ಮತ್ತು ಲೋಡ್ ಮಾಡಿ

ನೋಟ್‌ಬುಕ್‌ಗಳು ಪೂರ್ವನಿಯೋಜಿತವಾಗಿ ಈ ಮಾದರಿಗಳನ್ನು ಬಳಸುತ್ತವೆ:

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

### ಸೆಟಪ್ ಪರಿಶೀಲಿಸಿ

```bash
# List loaded models
foundry model list

# Check service health
curl http://localhost:<port>/v1/models
```

---

## ಅಧಿವೇಶನ 04: ಮಾದರಿಗಳ ಹೋಲಿಕೆ

### ಉದ್ದೇಶ
ಸಣ್ಣ ಭಾಷಾ ಮಾದರಿಗಳ ನಡುವಿನ ಕಾರ್ಯಕ್ಷಮತೆಯನ್ನು ಹೋಲಿಸಿ (SLM) ಮತ್ತು ದೊಡ್ಡ ಭಾಷಾ ಮಾದರಿಗಳ (LLM).

### ತ್ವರಿತ ಸೆಟಪ್

```bash
# Start service (if not already running)
foundry server start

# Load required models
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

### ನೋಟ್‌ಬುಕ್ ಚಲಾಯಿಸುವುದು

1. **ತೆರೆಯಿರಿ** `session04_model_compare.ipynb` VS Code ಅಥವಾ Jupyter ನಲ್ಲಿ
2. **ಕರ್ನಲ್ ಮರುಪ್ರಾರಂಭಿಸಿ** (Kernel → Restart Kernel)
3. **ಎಲ್ಲಾ ಸೆಲ್‌ಗಳನ್ನು ಚಲಾಯಿಸಿ** ಕ್ರಮವಾಗಿ

### ಪ್ರಮುಖ ಸಂರಚನೆ

**ಪೂರ್ವನಿಯೋಜಿತ ಮಾದರಿಗಳು:**
- **SLM:** `phi-4-mini` (~4GB RAM, ಹೆಚ್ಚು ವೇಗ)
- **LLM:** `qwen2.5-1.5b` (~3GB RAM, ಮೆಮೊರಿ-ಆಪ್ಟಿಮೈಸ್ ಮಾಡಲಾಗಿದೆ)

**ಪರಿಸರ ಚರಗಳು (ಐಚ್ಛಿಕ):**
```python
import os
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'
```

### ನಿರೀಕ್ಷಿತ ಔಟ್‌ಪುಟ್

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

### ಗ್ರಾಹಕೀಯಗೊಳಿಸುವಿಕೆ

**ಬೇರೆ ಮಾದರಿಗಳನ್ನು ಬಳಸಿ:**
```python
os.environ['SLM_ALIAS'] = 'phi-3.5-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
```

**ಕಸ್ಟಮ್ ಪ್ರಾಂಪ್ಟ್:**
```python
os.environ['COMPARE_PROMPT'] = 'Explain quantum computing in simple terms'
```

### ಪರಿಶೀಲನಾ ಪಟ್ಟಿ

- [ ] ಸೆಲ್ 12 ಸರಿಯಾದ ಮಾದರಿಗಳನ್ನು ತೋರಿಸುತ್ತದೆ (phi-4-mini, qwen2.5-1.5b)
- [ ] ಸೆಲ್ 12 ಸರಿಯಾದ ಎಂಡ್‌ಪಾಯಿಂಟ್ ತೋರಿಸುತ್ತದೆ (ಪೋರ್ಟ್ <port>)
- [ ] ಸೆಲ್ 16 ರೋಗನಿರ್ಣಯ ಯಶಸ್ವಿಯಾಗಿದೆ (✅ ಸೇವೆ ಚಾಲನೆಯಲ್ಲಿದೆ)
- [ ] ಸೆಲ್ 20 ರ ಪೂರ್ವಪರಿಶೀಲನೆ ಯಶಸ್ವಿಯಾಗಿದೆ (ಎರಡೂ ಮಾದರಿಗಳು ಸರಿಯಾಗಿವೆ)
- [ ] ಸೆಲ್ 22 ಹೋಲಿಕೆಯನ್ನು ಲೇಟೆನ್ಸಿ ಮೌಲ್ಯಗಳೊಂದಿಗೆ ಪೂರ್ಣಗೊಳಿಸುತ್ತದೆ
- [ ] ಸೆಲ್ 24 ಪರಿಶೀಲನೆಯಲ್ಲಿ 🎉 ಎಲ್ಲಾ ತಪಾಸಣೆಗಳು ಯಶಸ್ವಿಯಾಗಿವೆ ಎಂದು ತೋರಿಸುತ್ತದೆ!

### ಅಂದಾಜು ಸಮಯ
- **ಮೊದಲ ಬಾರಿ ಚಲಾಯಿಸುವಾಗ:** 5-10 ನಿಮಿಷಗಳು (ಮಾದರಿಗಳ ಡೌನ್‌ಲೋಡ್ ಸೇರಿ)
- **ನಂತರದ ಚಲಾವಣೆಗಳು:** 1-2 ನಿಮಿಷಗಳು

---

## ಅಧಿವೇಶನ 05: ಬಹು-ಏಜೆಂಟ್ ಆರ್ಕೆಸ್ಟ್ರೇಟರ್

### ಉದ್ದೇಶ
Foundry Local SDK ಬಳಸಿ ಬಹು-ಏಜೆಂಟ್ ಸಹಕಾರವನ್ನು ಪ್ರದರ್ಶಿಸಿ - ಪರಿಷ್ಕೃತ ಫಲಿತಾಂಶಗಳನ್ನು ಸೃಷ್ಟಿಸಲು ಏಜೆಂಟ್‌ಗಳು ಒಟ್ಟಾಗಿ ಕೆಲಸ ಮಾಡುತ್ತವೆ.

### ತ್ವರಿತ ಸೆಟಪ್

```bash
# Start service
foundry server start

# Load models
foundry run phi-4-mini  # Primary model
foundry run qwen2.5-7b  # Optional: higher quality editor
```

### ನೋಟ್‌ಬುಕ್ ಚಲಾಯಿಸುವುದು

1. **ತೆರೆಯಿರಿ** `session05_agents_orchestrator.ipynb`
2. **ಕರ್ನಲ್ ಮರುಪ್ರಾರಂಭಿಸಿ**
3. **ಎಲ್ಲಾ ಸೆಲ್‌ಗಳನ್ನು ಚಲಾಯಿಸಿ** ಕ್ರಮವಾಗಿ

### ಪ್ರಮುಖ ಸಂರಚನೆ

**ಪೂರ್ವನಿಯೋಜಿತ ಸೆಟಪ್ (ಎರಡೂ ಏಜೆಂಟ್‌ಗಳಿಗೆ ಒಂದೇ ಮಾದರಿ):**
```python
PRIMARY_ALIAS = 'phi-4-mini'
EDITOR_ALIAS = 'phi-4-mini'  # Uses same model
```

**ಸುಧಾರಿತ ಸೆಟಪ್ (ಬೇರೆ ಮಾದರಿಗಳು):**
```python
import os
os.environ['AGENT_MODEL_PRIMARY'] = 'phi-4-mini'     # Fast for research
os.environ['AGENT_MODEL_EDITOR'] = 'qwen2.5-7b'      # High quality for editing
```

### ಆರ್ಕಿಟೆಕ್ಚರ್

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

### ನಿರೀಕ್ಷಿತ ಔಟ್‌ಪುಟ್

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

### ವಿಸ್ತರಣೆಗಳು

**ಹೆಚ್ಚಿನ ಏಜೆಂಟ್‌ಗಳನ್ನು ಸೇರಿಸಿ:**
```python
critic = Agent(
    name='Critic',
    system='Review content for accuracy',
    client=client,
    model_id=model_id
)
```

**ಬ್ಯಾಚ್ ಪರೀಕ್ಷೆ:**
```python
test_questions = [
    "What are benefits of local AI?",
    "How does RAG improve accuracy?",
]

for q in test_questions:
    result = pipeline(q, verbose=False)
    print(result['final'])
```

### ಅಂದಾಜು ಸಮಯ
- **ಮೊದಲ ಬಾರಿ ಚಲಾಯಿಸುವಾಗ:** 3-5 ನಿಮಿಷಗಳು
- **ನಂತರದ ಚಲಾವಣೆಗಳು:** ಪ್ರತಿ ಪ್ರಶ್ನೆಗೆ 1-2 ನಿಮಿಷಗಳು

---

## ಅಧಿವೇಶನ 06: ಉದ್ದೇಶ-ಆಧಾರಿತ ಮಾದರಿ ರೂಟಿಂಗ್

### ಉದ್ದೇಶ
ಗುರುತಿಸಲಾದ ಉದ್ದೇಶದ ಆಧಾರದ ಮೇಲೆ ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ವಿಶೇಷ ಮಾದರಿಗಳಿಗೆ ಬುದ್ಧಿವಂತಿಕೆಯಿಂದ ರೂಟ್ ಮಾಡಿ.

### ತ್ವರಿತ ಸೆಟಪ್

```bash
# Start service
foundry server start

# Load all routing models (CPU variants recommended)
foundry run qwen3-0.6b
foundry run phi-4-mini
foundry run phi-3.5-mini
```

**ಗಮನಿಸಿ:** ಗರಿಷ್ಠ ಹೊಂದಾಣಿಕೆಗಾಗಿ ಅಧಿವೇಶನ 06 ಪೂರ್ವನಿಯೋಜಿತವಾಗಿ CPU ಮಾದರಿಗಳನ್ನು ಬಳಸುತ್ತದೆ.

### ನೋಟ್‌ಬುಕ್ ಚಲಾಯಿಸುವುದು

1. **ತೆರೆಯಿರಿ** `session06_models_router.ipynb`
2. **ಕರ್ನಲ್ ಮರುಪ್ರಾರಂಭಿಸಿ**
3. **ಎಲ್ಲಾ ಸೆಲ್‌ಗಳನ್ನು ಚಲಾಯಿಸಿ** ಕ್ರಮವಾಗಿ

### ಪ್ರಮುಖ ಸಂರಚನೆ

**ಪೂರ್ವನಿಯೋಜಿತ ಕ್ಯಾಟಲಾಗ್ (CPU ಮಾದರಿಗಳು):**
```python
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

**ಪರ್ಯಾಯ (GPU ಮಾದರಿಗಳು):**
```python
# Uncomment GPU catalog in Cell #6 if you have sufficient VRAM (8GB+)
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

### ಉದ್ದೇಶ ಪತ್ತೆ

ಉದ್ದೇಶವನ್ನು ಪತ್ತೆಹಚ್ಚಲು ರೂಟರ್ regex ಮಾದರಿಗಳನ್ನು ಬಳಸುತ್ತದೆ:

| ಉದ್ದೇಶ | ಮಾದರಿ ಉದಾಹರಣೆಗಳು | ರೂಟ್ ಮಾಡಿದ ಮಾದರಿ |
|--------|-----------------|-----------|
| `code` | "refactor", "implement function" | phi-3.5-mini |
| `classification` | "categorize", "classify this" | qwen2.5-0.5b |
| `summarize` | "summarize", "tl;dr" | qwen3-0.6b |
| `general` | ಉಳಿದ ಎಲ್ಲವೂ | qwen3-0.6b |

### ನಿರೀಕ್ಷಿತ ಔಟ್‌ಪುಟ್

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

### ಗ್ರಾಹಕೀಯಗೊಳಿಸುವಿಕೆ

**ಕಸ್ಟಮ್ ಉದ್ದೇಶ ಸೇರಿಸಿ:**
```python
import re

# Add to RULES
RULES.append((re.compile('translate|翻译', re.I), 'translation'))

# Add capability to catalog
CATALOG['qwen3-0.6b']['capabilities'].append('translation')
```

**ಟೋಕನ್ ಟ್ರ್ಯಾಕಿಂಗ್ ಸಕ್ರಿಯಗೊಳಿಸಿ:**
```python
import os
os.environ['SHOW_USAGE'] = '1'
```

### GPU ಮಾದರಿಗಳಿಗೆ ಬದಲಾಯಿಸುವುದು

ನಿಮ್ಮಲ್ಲಿ 8GB+ VRAM ಇದ್ದರೆ:

1. ನಲ್ಲಿ **ಸೆಲ್ #6**, CPU ಕ್ಯಾಟಲಾಗ್‌ನ ಕಾಮೆಂಟ್ ಗುರುತನ್ನು ತೆಗೆದುಹಾಕಿ
2. GPU ಕ್ಯಾಟಲಾಗ್‌ನ ಕಾಮೆಂಟ್ ಗುರುತನ್ನು ಸೇರಿಸಿ
3. GPU ಮಾದರಿಗಳನ್ನು ಲೋಡ್ ಮಾಡಿ:
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-0.5b
   foundry run phi-3.5-mini
   ```
4. ಕರ್ನಲ್ ಮರುಪ್ರಾರಂಭಿಸಿ ಮತ್ತು ನೋಟ್‌ಬುಕ್ ಅನ್ನು ಮತ್ತೆ ಚಲಾಯಿಸಿ

### ಅಂದಾಜು ಸಮಯ
- **ಮೊದಲ ಬಾರಿ ಚಲಾಯಿಸುವಾಗ:** 5-10 ನಿಮಿಷಗಳು (ಮಾದರಿ ಲೋಡ್ ಆಗುವುದು)
- **ನಂತರದ ಚಲಾವಣೆಗಳು:** ಪ್ರತಿ ಪರೀಕ್ಷೆಗೆ 30-60 ಸೆಕೆಂಡುಗಳು

---

## ಪರಿಸರ ಚರಗಳು

### ಜಾಗತಿಕ ಸಂರಚನೆ

Jupyter ಪ್ರಾರಂಭಿಸುವ ಮೊದಲು ಹೊಂದಿಸಿ/VS Code:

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

### ನೋಟ್‌ಬುಕ್‌ನಲ್ಲಿನ ಸಂರಚನೆ

ಯಾವುದೇ ನೋಟ್‌ಬುಕ್‌ನ ಆರಂಭದಲ್ಲಿ ಹೊಂದಿಸಿ:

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

## ಸಾಮಾನ್ಯ ಆಜ್ಞೆಗಳು

### ಸೇವೆಯ ನಿರ್ವಹಣೆ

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

### ಮಾದರಿ ನಿರ್ವಹಣೆ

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

### ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗಳ ಪರೀಕ್ಷೆ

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

### ರೋಗನಿರ್ಣಯ ಆಜ್ಞೆಗಳು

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

## ಉತ್ತಮ ಅಭ್ಯಾಸಗಳು

### ಯಾವುದೇ ನೋಟ್‌ಬುಕ್ ಪ್ರಾರಂಭಿಸುವ ಮೊದಲು

1. **ಸೇವೆ ಚಾಲನೆಯಲ್ಲಿದೆಯೇ ಎಂದು ಪರಿಶೀಲಿಸಿ:**
   ```bash
   foundry server status
   ```

2. **ಮಾದರಿಗಳು ಲೋಡ್ ಆಗಿವೆಯೇ ಎಂದು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಿ:**
   ```bash
   foundry model list
   ```

3. **ನೋಟ್‌ಬುಕ್ ಕರ್ನಲ್ ಮರುಪ್ರಾರಂಭಿಸಿ** ಮತ್ತೆ ಚಲಾಯಿಸುತ್ತಿದ್ದರೆ

4. **ಎಲ್ಲಾ ಔಟ್‌ಪುಟ್‌ಗಳನ್ನು ತೆರವುಗೊಳಿಸಿ** ಸ್ವಚ್ಛವಾಗಿ ಚಲಾಯಿಸಲು

### ಸಂಪನ್ಮೂಲ ನಿರ್ವಹಣೆ

1. **ಪೂರ್ವನಿಯೋಜಿತವಾಗಿ CPU ಮಾದರಿಗಳನ್ನು ಬಳಸಿ** ಹೊಂದಾಣಿಕೆಗಾಗಿ
2. **GPU ಮಾದರಿಗಳಿಗೆ ಬದಲಾಯಿಸಿ** ನಿಮ್ಮಲ್ಲಿ 8GB+ VRAM ಇದ್ದರೆ ಮಾತ್ರ
3. **ಇತರ GPU ಅಪ್ಲಿಕೇಶನ್‌ಗಳನ್ನು ಮುಚ್ಚಿ** ಚಲಾಯಿಸುವ ಮೊದಲು
4. **ಸೇವೆಯನ್ನು ಚಾಲನೆಯಲ್ಲಿಯೇ ಇರಿಸಿ** ನೋಟ್‌ಬುಕ್ ಅಧಿವೇಶನಗಳ ನಡುವೆ
5. **ಸಂಪನ್ಮೂಲ ಬಳಕೆಯನ್ನು ಮೇಲ್ವಿಚಾರಣೆ ಮಾಡಿ** Task Manager ಬಳಸಿ / nvidia-smi

### ಸಮಸ್ಯೆ ನಿವಾರಣೆ

1. **ಯಾವಾಗಲೂ ಮೊದಲು ಸೇವೆಯನ್ನು ಪರಿಶೀಲಿಸಿ** ಕೋಡ್‌ನ ಸಮಸ್ಯೆಗಳನ್ನು ನಿವಾರಿಸುವ ಮೊದಲು
2. **ಕರ್ನಲ್ ಮರುಪ್ರಾರಂಭಿಸಿ** ಹಳೆಯ ಸಂರಚನೆ ಕಂಡುಬಂದರೆ
3. **ರೋಗನಿರ್ಣಯ ಸೆಲ್‌ಗಳನ್ನು ಮತ್ತೆ ಚಲಾಯಿಸಿ** ಯಾವುದೇ ಬದಲಾವಣೆಗಳ ನಂತರ
4. **ಮಾದರಿ ಹೆಸರುಗಳನ್ನು ಪರಿಶೀಲಿಸಿ** ಲೋಡ್ ಆಗಿರುವ ಮಾದರಿಗಳಿಗೆ ಹೊಂದಿಕೆಯಾಗುತ್ತವೆಯೇ ಎಂದು
5. **ಎಂಡ್‌ಪಾಯಿಂಟ್ ಪೋರ್ಟ್ ಪರಿಶೀಲಿಸಿ** ಸೇವೆಯ ಸ್ಥಿತಿಗೆ ಹೊಂದಿಕೆಯಾಗುತ್ತದೆಯೇ ಎಂದು

---

## ತ್ವರಿತ ಉಲ್ಲೇಖ: ಮಾದರಿ ಅಲಿಯಾಸ್‌ಗಳು

### ಸಾಮಾನ್ಯ ಮಾದರಿಗಳು

| ಅಲಿಯಾಸ್ | ಗಾತ್ರ | ಅತ್ಯುತ್ತಮ ಬಳಕೆ | RAM/VRAM | ರೂಪಾಂತರಗಳು |
|-------|------|----------|----------|----------|
| `phi-4-mini` | ~4B | ಸಾಮಾನ್ಯ ಚಾಟ್, ಸಾರಾಂಶಗೊಳಿಸುವಿಕೆ | 4-6GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `phi-3.5-mini` | ~3.5B | ಕೋಡ್ ಉತ್ಪಾದನೆ, ಮರುರಚನೆ | 3-5GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `qwen2.5-1.5b` | ~3B | ಸಾಮಾನ್ಯ ಕಾರ್ಯಗಳು, ಪರಿಣಾಮಕಾರಿ | 3-4GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-1.5b` | ~1.5B | ವೇಗವಾದ, ಕಡಿಮೆ ಸಂಪನ್ಮೂಲ ಬಳಕೆ | 2-3GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-0.5b` | ~0.5B | ವರ್ಗೀಕರಣ, ಕನಿಷ್ಠ ಸಂಪನ್ಮೂಲ ಬಳಕೆ | 1-2GB | `-cpu`, `-cuda-gpu` |

### ರೂಪಾಂತರಗಳ ಹೆಸರಿಡುವಿಕೆ

- **ಮೂಲ ಹೆಸರು** (ಉದಾ., `phi-4-mini`): ನಿಮ್ಮ ಹಾರ್ಡ್‌ವೇರ್‌ಗೆ ಸೂಕ್ತವಾದ ರೂಪಾಂತರವನ್ನು ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಆಯ್ಕೆಮಾಡುತ್ತದೆ
- **`-cpu`**: CPU ಗಾಗಿ ಆಪ್ಟಿಮೈಸ್ ಮಾಡಲಾಗಿದೆ, ಎಲ್ಲೆಡೆ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ
- **`-cuda-gpu`**: NVIDIA GPU ಗಾಗಿ ಆಪ್ಟಿಮೈಸ್ ಮಾಡಲಾಗಿದೆ, 8GB+ VRAM ಅಗತ್ಯವಿದೆ
- **`-npu`**: Qualcomm NPU ಗಾಗಿ ಆಪ್ಟಿಮೈಸ್ ಮಾಡಲಾಗಿದೆ, NPU ಡ್ರೈವರ್‌ಗಳು ಅಗತ್ಯವಿದೆ

**ಶಿಫಾರಸು:** ಮೂಲ ಹೆಸರುಗಳನ್ನು ಬಳಸಿ (ಪ್ರತ್ಯಯವಿಲ್ಲದೆ) ಅತ್ಯುತ್ತಮ ರೂಪಾಂತರವನ್ನು Foundry Local ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಆಯ್ಕೆಮಾಡಲು ಬಿಡಿ.

---

## ಯಶಸ್ಸಿನ ಸೂಚಕಗಳು

ಈ ಕೆಳಗಿನವುಗಳನ್ನು ಕಂಡಾಗ ನೀವು ಸಿದ್ಧರಾಗಿರುತ್ತೀರಿ:

✅ `foundry server status` "running" ಎಂದು ತೋರಿಸುತ್ತದೆ
✅ `foundry model list` ನಿಮಗೆ ಅಗತ್ಯವಿರುವ ಮಾದರಿಗಳನ್ನು ತೋರಿಸುತ್ತದೆ
✅ ಸರಿಯಾದ ಎಂಡ್‌ಪಾಯಿಂಟ್‌ನಲ್ಲಿ ಸೇವೆಯನ್ನು ಪ್ರವೇಶಿಸಬಹುದು
✅ ಆರೋಗ್ಯ ಪರಿಶೀಲನೆಯು 200 OK ಎಂದು ಹಿಂತಿರುಗಿಸುತ್ತದೆ
✅ ನೋಟ್‌ಬುಕ್‌ನ ರೋಗನಿರ್ಣಯ ಸೆಲ್‌ಗಳು ಯಶಸ್ವಿಯಾಗುತ್ತವೆ
✅ ಔಟ್‌ಪುಟ್‌ನಲ್ಲಿ ಸಂಪರ್ಕ ದೋಷಗಳಿಲ್ಲ

---

## ಸಹಾಯ ಪಡೆಯಿರಿ

### ದಸ್ತಾವೇಜುಗಳು
- **ಮುಖ್ಯ ರೆಪೊಸಿಟರಿ**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **CLI ಉಲ್ಲೇಖ**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **ಸಮಸ್ಯೆ ನಿವಾರಣೆ**: ನೋಡಿ `troubleshooting.md` ಈ ಡೈರೆಕ್ಟರಿಯಲ್ಲಿ

### GitHub ಸಮಸ್ಯೆಗಳು
- https://github.com/microsoft/Foundry-Local/issues
- https://github.com/microsoft/edgeai-for-beginners/issues

---

**ಕೊನೆಯದಾಗಿ ನವೀಕರಿಸಿದ್ದು:** ಅಕ್ಟೋಬರ್ 8, 2025
**ಆವೃತ್ತಿ:** ಕಾರ್ಯಾಗಾರದ ನೋಟ್‌ಬುಕ್‌ಗಳು 2.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->