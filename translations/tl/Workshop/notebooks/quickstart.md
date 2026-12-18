# Mga Notebook ng Workshop - Gabay sa Mabilisang Pagsisimula

## Talaan ng mga Nilalaman

- [Mga Kinakailangan](#prerequisites)
- [Paunang Pag-setup](#initial-setup)
- [Sesyon 04: Paghahambing ng mga Modelo](#session-04-model-comparison)
- [Sesyon 05: Orkestrador na Multi-Agent](#session-05-multi-agent-orchestrator)
- [Sesyon 06: Pagruruta ng Modelo Batay sa Layunin](#session-06-intent-based-model-routing)
- [Mga Variable ng Kapaligiran](#environment-variables)
- [Mga Karaniwang Command](#common-commands)

---

## Mga Kinakailangan

### 1. I-install ang Foundry Local

**Windows:**
```bash
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Tiyakin ang Pagkaka-install:**
```bash
foundry --version
```

### 2. I-install ang mga Dependency ng Python

```bash
cd Workshop
pip install -r requirements.txt
```

O kaya, isa-isang i-install:
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0" numpy requests
```

---

## Paunang Pag-setup

### Simulan ang Serbisyo ng Foundry Local

**Kinakailangan bago patakbuhin ang anumang notebook:**

```bash
# Start the service
foundry server start

# Verify it's running
foundry server status
```

Inaasahang output:
```
✅ Service started successfully
Endpoint: http://localhost:<port>
```

### I-download at I-load ang mga Modelo

Ginagamit ng mga notebook ang mga modelong ito bilang default:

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

### Tiyakin ang Pag-setup

```bash
# List loaded models
foundry model list

# Check service health
curl http://localhost:<port>/v1/models
```

---

## Sesyon 04: Paghahambing ng mga Modelo

### Layunin
Paghambingin ang performance ng mga Small Language Model (SLM) at Large Language Model (LLM).

### Mabilisang Pag-setup

```bash
# Start service (if not already running)
foundry server start

# Load required models
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

### Pagpapatakbo ng Notebook

1. **Buksan** `session04_model_compare.ipynb` sa VS Code o Jupyter
2. **I-restart ang kernel** (Kernel → I-restart ang Kernel)
3. **Patakbuhin ang lahat ng cell** ayon sa pagkakasunod-sunod

### Mahahalagang Configuration

**Mga Default na Modelo:**
- **SLM:** `phi-4-mini` (~4GB RAM, mas mabilis)
- **LLM:** `qwen2.5-1.5b` (~3GB RAM, naka-optimize para sa memorya)

**Mga Variable ng Kapaligiran (opsyonal):**
```python
import os
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'
```

### Inaasahang Output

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

### Pagpapasadya

**Gumamit ng ibang mga modelo:**
```python
os.environ['SLM_ALIAS'] = 'phi-3.5-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
```

**Pasadyang prompt:**
```python
os.environ['COMPARE_PROMPT'] = 'Explain quantum computing in simple terms'
```

### Checklist ng Pagpapatunay

- [ ] Ipinapakita ng Cell 12 ang mga tamang modelo (phi-4-mini, qwen2.5-1.5b)
- [ ] Ipinapakita ng Cell 12 ang tamang endpoint (port <port>)
- [ ] Pumapasa ang diagnostic sa Cell 16 (✅ Gumagana ang serbisyo)
- [ ] Pumapasa ang pre-flight check sa Cell 20 (maayos ang parehong modelo)
- [ ] Nakukumpleto ang paghahambing sa Cell 22 at ipinapakita ang mga latency value
- [ ] Ipinapakita ng validation sa Cell 24 na 🎉 NAPASA ANG LAHAT NG PAGSUSURI!

### Tinatayang Oras
- **Unang pagtakbo:** 5-10 minuto (kasama ang pag-download ng mga modelo)
- **Mga susunod na pagtakbo:** 1-2 minuto

---

## Sesyon 05: Orkestrador na Multi-Agent

### Layunin
Ipakita ang pagtutulungan ng maraming agent gamit ang Foundry Local SDK - nagtutulungan ang mga agent upang makabuo ng mas pinong output.

### Mabilisang Pag-setup

```bash
# Start service
foundry server start

# Load models
foundry run phi-4-mini  # Primary model
foundry run qwen2.5-7b  # Optional: higher quality editor
```

### Pagpapatakbo ng Notebook

1. **Buksan** `session05_agents_orchestrator.ipynb`
2. **I-restart ang kernel**
3. **Patakbuhin ang lahat ng cell** ayon sa pagkakasunod-sunod

### Mahahalagang Configuration

**Default na Pag-setup (Parehong Modelo para sa Parehong Agent):**
```python
PRIMARY_ALIAS = 'phi-4-mini'
EDITOR_ALIAS = 'phi-4-mini'  # Uses same model
```

**Advanced na Pag-setup (Magkakaibang Modelo):**
```python
import os
os.environ['AGENT_MODEL_PRIMARY'] = 'phi-4-mini'     # Fast for research
os.environ['AGENT_MODEL_EDITOR'] = 'qwen2.5-7b'      # High quality for editing
```

### Arkitektura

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

### Inaasahang Output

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

### Mga Pagpapalawig

**Magdagdag ng higit pang agent:**
```python
critic = Agent(
    name='Critic',
    system='Review content for accuracy',
    client=client,
    model_id=model_id
)
```

**Pagsubok nang maramihan:**
```python
test_questions = [
    "What are benefits of local AI?",
    "How does RAG improve accuracy?",
]

for q in test_questions:
    result = pipeline(q, verbose=False)
    print(result['final'])
```

### Tinatayang Oras
- **Unang pagtakbo:** 3-5 minuto
- **Mga susunod na pagtakbo:** 1-2 minuto bawat tanong

---

## Sesyon 06: Pagruruta ng Modelo Batay sa Layunin

### Layunin
Matalinong iruta ang mga prompt sa mga espesyalisadong modelo batay sa natukoy na layunin.

### Mabilisang Pag-setup

```bash
# Start service
foundry server start

# Load all routing models (CPU variants recommended)
foundry run qwen3-0.6b
foundry run phi-4-mini
foundry run phi-3.5-mini
```

**Paalala:** CPU model ang ginagamit bilang default sa Sesyon 06 para sa pinakamalawak na compatibility.

### Pagpapatakbo ng Notebook

1. **Buksan** `session06_models_router.ipynb`
2. **I-restart ang kernel**
3. **Patakbuhin ang lahat ng cell** ayon sa pagkakasunod-sunod

### Mahahalagang Configuration

**Default na Catalog (Mga CPU Model):**
```python
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

**Alternatibo (Mga GPU Model):**
```python
# Uncomment GPU catalog in Cell #6 if you have sufficient VRAM (8GB+)
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

### Pagtukoy ng Layunin

Gumagamit ang router ng mga regex pattern upang tukuyin ang layunin:

| Layunin | Mga Halimbawa ng Pattern | Iruruta sa |
|--------|-----------------|-----------|
| `code` | "refactor", "implement function" | phi-3.5-mini |
| `classification` | "categorize", "classify this" | qwen2.5-0.5b |
| `summarize` | "summarize", "tl;dr" | qwen3-0.6b |
| `general` | Lahat ng iba pa | qwen3-0.6b |

### Inaasahang Output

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

### Pagpapasadya

**Magdagdag ng pasadyang layunin:**
```python
import re

# Add to RULES
RULES.append((re.compile('translate|翻译', re.I), 'translation'))

# Add capability to catalog
CATALOG['qwen3-0.6b']['capabilities'].append('translation')
```

**Paganahin ang pagsubaybay sa token:**
```python
import os
os.environ['SHOW_USAGE'] = '1'
```

### Paglipat sa mga GPU Model

Kung mayroon kang 8GB+ VRAM:

1. Sa **Cell #6**, i-comment out ang CPU catalog
2. Alisin sa pagkaka-comment ang GPU catalog
3. I-load ang mga GPU model:
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-0.5b
   foundry run phi-3.5-mini
   ```
4. I-restart ang kernel at patakbuhin muli ang notebook

### Tinatayang Oras
- **Unang pagtakbo:** 5-10 minuto (pag-load ng modelo)
- **Mga susunod na pagtakbo:** 30-60 segundo bawat pagsubok

---

## Mga Variable ng Kapaligiran

### Pandaigdigang Configuration

Itakda bago simulan ang Jupyter/VS Code:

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

### Configuration sa Loob ng Notebook

Itakda sa simula ng anumang notebook:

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

## Mga Karaniwang Command

### Pamamahala ng Serbisyo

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

### Pamamahala ng Modelo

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

### Pagsubok sa mga Endpoint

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

### Mga Diagnostic Command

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

## Mga Pinakamahusay na Kasanayan

### Bago Simulan ang Anumang Notebook

1. **Tiyaking gumagana ang serbisyo:**
   ```bash
   foundry server status
   ```

2. **Tiyaking naka-load ang mga modelo:**
   ```bash
   foundry model list
   ```

3. **I-restart ang kernel ng notebook** kung patatakbuhin muli

4. **I-clear ang lahat ng output** para sa malinis na pagtakbo

### Pamamahala ng mga Resource

1. **Gumamit ng mga CPU model bilang default** para sa compatibility
2. **Lumipat sa mga GPU model** kung mayroon ka lamang na 8GB+ VRAM
3. **Isara ang iba pang GPU application** bago patakbuhin
4. **Panatilihing tumatakbo ang serbisyo** sa pagitan ng mga sesyon ng notebook
5. **Subaybayan ang paggamit ng mga resource** gamit ang Task Manager / nvidia-smi

### Pag-troubleshoot

1. **Laging suriin muna ang serbisyo** bago mag-debug ng code
2. **I-restart ang kernel** kung makakita ka ng lumang configuration
3. **Patakbuhing muli ang mga diagnostic cell** pagkatapos ng anumang pagbabago
4. **Suriin ang mga pangalan ng modelo** tiyaking tumutugma sa mga naka-load
5. **Tiyakin ang port ng endpoint** tiyaking tumutugma sa status ng serbisyo

---

## Mabilisang Sanggunian: Mga Alias ng Modelo

### Mga Karaniwang Modelo

| Alias | Laki | Pinakamainam Para sa | RAM/VRAM | Mga Variant |
|-------|------|----------|----------|----------|
| `phi-4-mini` | ~4B | Pangkalahatang chat, pagbubuod | 4-6GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `phi-3.5-mini` | ~3.5B | Pagbuo ng code, pagrerepaktor | 3-5GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `qwen2.5-1.5b` | ~3B | Mga pangkalahatang gawain, episyente | 3-4GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-1.5b` | ~1.5B | Mabilis, kaunting resource ang kailangan | 2-3GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-0.5b` | ~0.5B | Pag-uuri, napakakaunting resource ang kailangan | 1-2GB | `-cpu`, `-cuda-gpu` |

### Pagpapangalan ng Variant

- **Pangunahing pangalan** (hal., `phi-4-mini`): Awtomatikong pinipili ang pinakamainam na variant para sa hardware mo
- **`-cpu`**: Naka-optimize para sa CPU, gumagana saanman
- **`-cuda-gpu`**: Naka-optimize para sa NVIDIA GPU, nangangailangan ng 8GB+ VRAM
- **`-npu`**: Naka-optimize para sa Qualcomm NPU, nangangailangan ng mga NPU driver

**Rekomendasyon:** Gumamit ng mga pangunahing pangalan (nang walang suffix) at hayaang awtomatikong piliin ng Foundry Local ang pinakamainam na variant.

---

## Mga Palatandaan ng Tagumpay

Handa ka na kapag nakita mo ang mga sumusunod:

✅ `foundry server status` ay nagpapakita ng "running"
✅ `foundry model list` ay nagpapakita ng mga kinakailangang modelo
✅ Maa-access ang serbisyo sa tamang endpoint
✅ Nagbabalik ng 200 OK ang health check
✅ Pumapasa ang mga diagnostic cell ng notebook
✅ Walang error sa koneksyon sa output

---

## Paghingi ng Tulong

### Dokumentasyon
- **Pangunahing Repository**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Sanggunian sa CLI**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **Pag-troubleshoot**: Tingnan ang `troubleshooting.md` sa direktoryong ito

### Mga Isyu sa GitHub
- https://github.com/microsoft/Foundry-Local/issues
- https://github.com/microsoft/edgeai-for-beginners/issues

---

**Huling Na-update:** Oktubre 8, 2025
**Bersyon:** Mga Notebook ng Workshop 2.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->