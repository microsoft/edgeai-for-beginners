# വർക്ക്‌ഷോപ്പ് നോട്ട്ബുക്കുകൾ - ദ്രുതാരംഭ ഗൈഡ്

## ഉള്ളടക്കപ്പട്ടിക

- [മുൻവ്യവസ്ഥകൾ](#prerequisites)
- [പ്രാരംഭ സജ്ജീകരണം](#initial-setup)
- [സെഷൻ 04: മോഡൽ താരതമ്യം](#session-04-model-comparison)
- [സെഷൻ 05: മൾട്ടി-ഏജന്റ് ഓർക്കസ്ട്രേറ്റർ](#session-05-multi-agent-orchestrator)
- [സെഷൻ 06: ഉദ്ദേശ്യാധിഷ്ഠിത മോഡൽ റൂട്ടിംഗ്](#session-06-intent-based-model-routing)
- [പരിസ്ഥിതി വേരിയബിളുകൾ](#environment-variables)
- [സാധാരണ കമാൻഡുകൾ](#common-commands)

---

## മുൻവ്യവസ്ഥകൾ

### 1. Foundry Local ഇൻസ്റ്റാൾ ചെയ്യുക

**Windows:**
```bash
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**ഇൻസ്റ്റാളേഷൻ പരിശോധിക്കുക:**
```bash
foundry --version
```

### 2. Python ആശ്രിത പാക്കേജുകൾ ഇൻസ്റ്റാൾ ചെയ്യുക

```bash
cd Workshop
pip install -r requirements.txt
```

അല്ലെങ്കിൽ ഓരോന്നായി ഇൻസ്റ്റാൾ ചെയ്യുക:
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0" numpy requests
```

---

## പ്രാരംഭ സജ്ജീകരണം

### Foundry Local സേവനം ആരംഭിക്കുക

**ഏതെങ്കിലും നോട്ട്ബുക്ക് പ്രവർത്തിപ്പിക്കുന്നതിന് മുമ്പ് ഇത് ആവശ്യമാണ്:**

```bash
# Start the service
foundry server start

# Verify it's running
foundry server status
```

പ്രതീക്ഷിക്കുന്ന ഔട്ട്പുട്ട്:
```
✅ Service started successfully
Endpoint: http://localhost:<port>
```

### മോഡലുകൾ ഡൗൺലോഡ് ചെയ്ത് ലോഡ് ചെയ്യുക

നോട്ട്ബുക്കുകൾ സ്ഥിരസ്ഥിതിയായി ഈ മോഡലുകൾ ഉപയോഗിക്കുന്നു:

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

### സജ്ജീകരണം പരിശോധിക്കുക

```bash
# List loaded models
foundry model list

# Check service health
curl http://localhost:<port>/v1/models
```

---

## സെഷൻ 04: മോഡൽ താരതമ്യം

### ലക്ഷ്യം
ചെറു ഭാഷാ മോഡലുകളുടെ (SLM) യും വലിയ ഭാഷാ മോഡലുകളുടെ (LLM).

### യും പ്രകടനം താരതമ്യം ചെയ്യുക

```bash
# Start service (if not already running)
foundry server start

# Load required models
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

### ദ്രുത സജ്ജീകരണം

1. **നോട്ട്ബുക്ക് പ്രവർത്തിപ്പിക്കൽ** `session04_model_compare.ipynb` VS Code അല്ലെങ്കിൽ Jupyter-ൽ തുറക്കുക
2. **കർണൽ പുനരാരംഭിക്കുക** (Kernel → Restart Kernel)
3. **എല്ലാ സെല്ലുകളും പ്രവർത്തിപ്പിക്കുക** ക്രമത്തിൽ

### പ്രധാന കോൺഫിഗറേഷൻ

**സ്ഥിരസ്ഥിതി മോഡലുകൾ:**
- **SLM:** `phi-4-mini` (~4GB RAM, വേഗതയേറിയത്)
- **LLM:** `qwen2.5-1.5b` (~3GB RAM, മെമ്മറി-ഒപ്റ്റിമൈസ് ചെയ്തത്)

**പരിസ്ഥിതി വേരിയബിളുകൾ (ഐച്ഛികം):**
```python
import os
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'
```

### പ്രതീക്ഷിക്കുന്ന ഔട്ട്പുട്ട്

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

### ഇഷ്ടാനുസൃതമാക്കൽ

**വ്യത്യസ്ത മോഡലുകൾ ഉപയോഗിക്കുക:**
```python
os.environ['SLM_ALIAS'] = 'phi-3.5-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
```

**ഇഷ്ടാനുസൃത പ്രോംപ്റ്റ്:**
```python
os.environ['COMPARE_PROMPT'] = 'Explain quantum computing in simple terms'
```

### പരിശോധനാ ചെക്ക്‌ലിസ്റ്റ്

- [ ] സെൽ 12 ശരിയായ മോഡലുകൾ കാണിക്കുന്നു (phi-4-mini, qwen2.5-1.5b)
- [ ] സെൽ 12 ശരിയായ എൻഡ്‌പോയിന്റ് കാണിക്കുന്നു (പോർട്ട് <port>)
- [ ] സെൽ 16-ലെ ഡയഗ്നോസ്റ്റിക് വിജയിക്കുന്നു (✅ സേവനം പ്രവർത്തിക്കുന്നു)
- [ ] സെൽ 20-ലെ പ്രീ-ഫ്ലൈറ്റ് പരിശോധന വിജയിക്കുന്നു (രണ്ട് മോഡലുകളും ശരിയാണ്)
- [ ] സെൽ 22-ലെ താരതമ്യം ലാറ്റൻസി മൂല്യങ്ങളോടെ പൂർത്തിയാകുന്നു
- [ ] സെൽ 24-ലെ പരിശോധന 🎉 എല്ലാ പരിശോധനകളും വിജയിച്ചു എന്ന് കാണിക്കുന്നു!

### സമയം കണക്കാക്കൽ
- **ആദ്യ പ്രവർത്തനം:** 5-10 മിനിറ്റ് (മോഡൽ ഡൗൺലോഡുകൾ ഉൾപ്പെടെ)
- **തുടർന്നുള്ള പ്രവർത്തനങ്ങൾ:** 1-2 മിനിറ്റ്

---

## സെഷൻ 05: മൾട്ടി-ഏജന്റ് ഓർക്കസ്ട്രേറ്റർ

### ലക്ഷ്യം
Foundry Local SDK ഉപയോഗിച്ച് മൾട്ടി-ഏജന്റ് സഹകരണം കാണിക്കുക - മെച്ചപ്പെടുത്തിയ ഔട്ട്പുട്ടുകൾ സൃഷ്ടിക്കാൻ ഏജന്റുകൾ ഒരുമിച്ച് പ്രവർത്തിക്കുന്നു.

### ദ്രുത സജ്ജീകരണം

```bash
# Start service
foundry server start

# Load models
foundry run phi-4-mini  # Primary model
foundry run qwen2.5-7b  # Optional: higher quality editor
```

### നോട്ട്ബുക്ക് പ്രവർത്തിപ്പിക്കൽ

1. **തുറക്കുക** `session05_agents_orchestrator.ipynb`
2. **കർണൽ പുനരാരംഭിക്കുക**
3. **എല്ലാ സെല്ലുകളും പ്രവർത്തിപ്പിക്കുക** ക്രമത്തിൽ

### പ്രധാന കോൺഫിഗറേഷൻ

**സ്ഥിരസ്ഥിതി സജ്ജീകരണം (രണ്ട് ഏജന്റുകൾക്കും ഒരേ മോഡൽ):**
```python
PRIMARY_ALIAS = 'phi-4-mini'
EDITOR_ALIAS = 'phi-4-mini'  # Uses same model
```

**വിപുലമായ സജ്ജീകരണം (വ്യത്യസ്ത മോഡലുകൾ):**
```python
import os
os.environ['AGENT_MODEL_PRIMARY'] = 'phi-4-mini'     # Fast for research
os.environ['AGENT_MODEL_EDITOR'] = 'qwen2.5-7b'      # High quality for editing
```

### ആർക്കിടെക്ചർ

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

### പ്രതീക്ഷിക്കുന്ന ഔട്ട്പുട്ട്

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

### വിപുലീകരണങ്ങൾ

**കൂടുതൽ ഏജന്റുകളെ ചേർക്കുക:**
```python
critic = Agent(
    name='Critic',
    system='Review content for accuracy',
    client=client,
    model_id=model_id
)
```

**ബാച്ച് പരിശോധന:**
```python
test_questions = [
    "What are benefits of local AI?",
    "How does RAG improve accuracy?",
]

for q in test_questions:
    result = pipeline(q, verbose=False)
    print(result['final'])
```

### സമയം കണക്കാക്കൽ
- **ആദ്യ പ്രവർത്തനം:** 3-5 മിനിറ്റ്
- **തുടർന്നുള്ള പ്രവർത്തനങ്ങൾ:** ഓരോ ചോദ്യത്തിനും 1-2 മിനിറ്റ്

---

## സെഷൻ 06: ഉദ്ദേശ്യാധിഷ്ഠിത മോഡൽ റൂട്ടിംഗ്

### ലക്ഷ്യം
കണ്ടെത്തിയ ഉദ്ദേശ്യത്തെ അടിസ്ഥാനമാക്കി പ്രോംപ്റ്റുകൾ പ്രത്യേക മോഡലുകളിലേക്ക് ബുദ്ധിപൂർവം റൂട്ട് ചെയ്യുക.

### ദ്രുത സജ്ജീകരണം

```bash
# Start service
foundry server start

# Load all routing models (CPU variants recommended)
foundry run qwen3-0.6b
foundry run phi-4-mini
foundry run phi-3.5-mini
```

**കുറിപ്പ്:** പരമാവധി അനുയോജ്യതയ്ക്കായി സെഷൻ 06 സ്ഥിരസ്ഥിതിയായി CPU മോഡലുകളാണ് ഉപയോഗിക്കുന്നത്.

### നോട്ട്ബുക്ക് പ്രവർത്തിപ്പിക്കൽ

1. **തുറക്കുക** `session06_models_router.ipynb`
2. **കർണൽ പുനരാരംഭിക്കുക**
3. **എല്ലാ സെല്ലുകളും പ്രവർത്തിപ്പിക്കുക** ക്രമത്തിൽ

### പ്രധാന കോൺഫിഗറേഷൻ

**സ്ഥിരസ്ഥിതി കാറ്റലോഗ് (CPU മോഡലുകൾ):**
```python
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

**പകരം ഉപയോഗിക്കാവുന്നത് (GPU മോഡലുകൾ):**
```python
# Uncomment GPU catalog in Cell #6 if you have sufficient VRAM (8GB+)
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

### ഉദ്ദേശ്യം കണ്ടെത്തൽ

ഉദ്ദേശ്യം കണ്ടെത്താൻ റൂട്ടർ regex പാറ്റേണുകൾ ഉപയോഗിക്കുന്നു:

| ഉദ്ദേശ്യം | പാറ്റേൺ ഉദാഹരണങ്ങൾ | റൂട്ട് ചെയ്യുന്നത് |
|--------|-----------------|-----------|
| `code` | "refactor", "implement function" | phi-3.5-mini |
| `classification` | "categorize", "classify this" | qwen2.5-0.5b |
| `summarize` | "summarize", "tl;dr" | qwen3-0.6b |
| `general` | മറ്റെല്ലാം | qwen3-0.6b |

### പ്രതീക്ഷിക്കുന്ന ഔട്ട്പുട്ട്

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

### ഇഷ്ടാനുസൃതമാക്കൽ

**ഇഷ്ടാനുസൃത ഉദ്ദേശ്യം ചേർക്കുക:**
```python
import re

# Add to RULES
RULES.append((re.compile('translate|翻译', re.I), 'translation'))

# Add capability to catalog
CATALOG['qwen3-0.6b']['capabilities'].append('translation')
```

**ടോക്കൺ ട്രാക്കിംഗ് പ്രവർത്തനക്ഷമമാക്കുക:**
```python
import os
os.environ['SHOW_USAGE'] = '1'
```

### GPU മോഡലുകളിലേക്ക് മാറുക

നിങ്ങൾക്ക് 8GB-യോ അതിലധികമോ VRAM ഉണ്ടെങ്കിൽ:

1. ഇതിൽ **സെൽ #6**, CPU കാറ്റലോഗ് കമന്റ് ചെയ്യുക
2. GPU കാറ്റലോഗിന്റെ കമന്റ് നീക്കുക
3. GPU മോഡലുകൾ ലോഡ് ചെയ്യുക:
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-0.5b
   foundry run phi-3.5-mini
   ```
4. കർണൽ പുനരാരംഭിച്ച് നോട്ട്ബുക്ക് വീണ്ടും പ്രവർത്തിപ്പിക്കുക

### സമയം കണക്കാക്കൽ
- **ആദ്യ പ്രവർത്തനം:** 5-10 മിനിറ്റ് (മോഡൽ ലോഡ് ചെയ്യൽ)
- **തുടർന്നുള്ള പ്രവർത്തനങ്ങൾ:** ഓരോ പരിശോധനയ്ക്കും 30-60 സെക്കൻഡ്

---

## പരിസ്ഥിതി വേരിയബിളുകൾ

### ആഗോള കോൺഫിഗറേഷൻ

Jupyter ആരംഭിക്കുന്നതിന് മുമ്പ് സജ്ജമാക്കുക/VS Code:

**Windows (കമാൻഡ് പ്രോംപ്റ്റ്):**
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

### നോട്ട്ബുക്കിനുള്ളിലെ കോൺഫിഗറേഷൻ

ഏതെങ്കിലും നോട്ട്ബുക്കിന്റെ തുടക്കത്തിൽ സജ്ജമാക്കുക:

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

## സാധാരണ കമാൻഡുകൾ

### സേവന നിയന്ത്രണം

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

### മോഡൽ നിയന്ത്രണം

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

### എൻഡ്‌പോയിന്റുകൾ പരിശോധിക്കൽ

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

### ഡയഗ്നോസ്റ്റിക് കമാൻഡുകൾ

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

## മികച്ച രീതികൾ

### ഏതെങ്കിലും നോട്ട്ബുക്ക് ആരംഭിക്കുന്നതിന് മുമ്പ്

1. **സേവനം പ്രവർത്തിക്കുന്നുണ്ടെന്ന് ഉറപ്പാക്കുക:**
   ```bash
   foundry server status
   ```

2. **മോഡലുകൾ ലോഡ് ചെയ്തിട്ടുണ്ടെന്ന് പരിശോധിക്കുക:**
   ```bash
   foundry model list
   ```

3. **നോട്ട്ബുക്ക് കർണൽ പുനരാരംഭിക്കുക** വീണ്ടും പ്രവർത്തിപ്പിക്കുകയാണെങ്കിൽ

4. **എല്ലാ ഔട്ട്പുട്ടുകളും മായ്ക്കുക** വൃത്തിയായ പ്രവർത്തനത്തിനായി

### വിഭവങ്ങളുടെ മാനേജ്മെന്റ്

1. **സ്ഥിരസ്ഥിതിയായി CPU മോഡലുകൾ ഉപയോഗിക്കുക** അനുയോജ്യതയ്ക്കായി
2. **GPU മോഡലുകളിലേക്ക് മാറുക** നിങ്ങൾക്ക് 8GB-യോ അതിലധികമോ VRAM ഉണ്ടെങ്കിൽ മാത്രം
3. **മറ്റ് GPU ആപ്ലിക്കേഷനുകൾ അടയ്ക്കുക** പ്രവർത്തിപ്പിക്കുന്നതിന് മുമ്പ്
4. **സേവനം പ്രവർത്തനക്ഷമമായി നിലനിർത്തുക** നോട്ട്ബുക്ക് സെഷനുകൾക്കിടയിൽ
5. **വിഭവ ഉപയോഗം നിരീക്ഷിക്കുക** Task Manager ഉപയോഗിച്ച് / nvidia-smi

### പ്രശ്നപരിഹാരം

1. **എപ്പോഴും ആദ്യം സേവനം പരിശോധിക്കുക** കോഡ് ഡീബഗ് ചെയ്യുന്നതിന് മുമ്പ്
2. **കർണൽ പുനരാരംഭിക്കുക** പഴയ കോൺഫിഗറേഷൻ കാണുന്നുവെങ്കിൽ
3. **ഡയഗ്നോസ്റ്റിക് സെല്ലുകൾ വീണ്ടും പ്രവർത്തിപ്പിക്കുക** എന്തെങ്കിലും മാറ്റങ്ങൾക്ക് ശേഷം
4. **മോഡൽ പേരുകൾ പരിശോധിക്കുക** ലോഡ് ചെയ്തവയുമായി പൊരുത്തപ്പെടുന്നുണ്ടെന്ന് ഉറപ്പാക്കുക
5. **എൻഡ്‌പോയിന്റ് പോർട്ട് പരിശോധിക്കുക** സേവന നിലയുമായി പൊരുത്തപ്പെടുന്നുണ്ടെന്ന് ഉറപ്പാക്കുക

---

## ദ്രുത റഫറൻസ്: മോഡൽ അപരനാമങ്ങൾ

### സാധാരണ മോഡലുകൾ

| അപരനാമം | വലുപ്പം | ഏറ്റവും അനുയോജ്യം | RAM/VRAM | വകഭേദങ്ങൾ |
|-------|------|----------|----------|----------|
| `phi-4-mini` | ~4B | പൊതുവായ ചാറ്റ്, സംഗ്രഹം | 4-6GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `phi-3.5-mini` | ~3.5B | കോഡ് സൃഷ്ടിക്കൽ, റീഫാക്ടറിംഗ് | 3-5GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `qwen2.5-1.5b` | ~3B | പൊതുവായ ജോലികൾ, കാര്യക്ഷമം | 3-4GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-1.5b` | ~1.5B | വേഗതയേറിയത്, കുറവ് വിഭവം ഉപയോഗിക്കുന്നത് | 2-3GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-0.5b` | ~0.5B | വർഗ്ഗീകരണം, കുറഞ്ഞ വിഭവ ഉപയോഗം | 1-2GB | `-cpu`, `-cuda-gpu` |

### വകഭേദങ്ങളുടെ പേരിടൽ

- **അടിസ്ഥാന പേര്** (ഉദാ., `phi-4-mini`): നിങ്ങളുടെ ഹാർഡ്‌വെയറിന് ഏറ്റവും അനുയോജ്യമായ വകഭേദം സ്വയമേവ തിരഞ്ഞെടുക്കുന്നു
- **`-cpu`**: CPU-യ്ക്ക് ഒപ്റ്റിമൈസ് ചെയ്തത്, എല്ലായിടത്തും പ്രവർത്തിക്കുന്നു
- **`-cuda-gpu`**: NVIDIA GPU-യ്ക്ക് ഒപ്റ്റിമൈസ് ചെയ്തത്, 8GB-യോ അതിലധികമോ VRAM ആവശ്യമാണ്
- **`-npu`**: Qualcomm NPU-യ്ക്ക് ഒപ്റ്റിമൈസ് ചെയ്തത്, NPU ഡ്രൈവറുകൾ ആവശ്യമാണ്

**ശുപാർശ:** അടിസ്ഥാന പേരുകൾ ഉപയോഗിക്കുക (പ്രത്യയം ഇല്ലാതെ) ഏറ്റവും അനുയോജ്യമായ വകഭേദം Foundry Local സ്വയം തിരഞ്ഞെടുക്കട്ടെ.

---

## വിജയ സൂചകങ്ങൾ

ഇവ കാണുമ്പോൾ നിങ്ങൾ തയ്യാറാണ്:

✅ `foundry server status` "running" എന്ന് കാണിക്കുന്നു
✅ `foundry model list` ആവശ്യമായ മോഡലുകൾ കാണിക്കുന്നു
✅ ശരിയായ എൻഡ്‌പോയിന്റിൽ സേവനം ലഭ്യമാണ്
✅ ഹെൽത്ത് ചെക്ക് 200 OK നൽകുന്നു
✅ നോട്ട്ബുക്കിലെ ഡയഗ്നോസ്റ്റിക് സെല്ലുകൾ വിജയിക്കുന്നു
✅ ഔട്ട്പുട്ടിൽ കണക്ഷൻ പിശകുകളില്ല

---

## സഹായം നേടുക

### ഡോക്യുമെന്റേഷൻ
- **പ്രധാന റിപ്പോസിറ്ററി**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **CLI റഫറൻസ്**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **പ്രശ്നപരിഹാരം**: കാണുക `troubleshooting.md` ഈ ഡയറക്ടറിയിൽ

### GitHub പ്രശ്നങ്ങൾ
- https://github.com/microsoft/Foundry-Local/issues
- https://github.com/microsoft/edgeai-for-beginners/issues

---

**അവസാനം പുതുക്കിയത്:** 2025 ഒക്ടോബർ 8
**പതിപ്പ്:** വർക്ക്‌ഷോപ്പ് നോട്ട്ബുക്കുകൾ 2.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->