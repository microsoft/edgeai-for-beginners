# వర్క్‌షాప్ నోట్‌బుక్‌లు - త్వరిత ప్రారంభ మార్గదర్శిని

## విషయ సూచిక

- [ముందస్తు అవసరాలు](#prerequisites)
- [ప్రారంభ సెటప్](#initial-setup)
- [సెషన్ 04: మోడల్‌ల పోలిక](#session-04-model-comparison)
- [సెషన్ 05: బహుళ-ఏజెంట్ ఆర్కెస్ట్రేటర్](#session-05-multi-agent-orchestrator)
- [సెషన్ 06: ఉద్దేశ్య-ఆధారిత మోడల్ రూటింగ్](#session-06-intent-based-model-routing)
- [పర్యావరణ వేరియబుల్స్](#environment-variables)
- [సాధారణ ఆదేశాలు](#common-commands)

---

## ముందస్తు అవసరాలు

### 1. Foundry Localను ఇన్‌స్టాల్ చేయండి

**Windows:**
```bash
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**ఇన్‌స్టాలేషన్‌ను ధృవీకరించండి:**
```bash
foundry --version
```

### 2. Python డిపెండెన్సీలను ఇన్‌స్టాల్ చేయండి

```bash
cd Workshop
pip install -r requirements.txt
```

లేదా ఒక్కొక్కటిగా ఇన్‌స్టాల్ చేయండి:
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0" numpy requests
```

---

## ప్రారంభ సెటప్

### Foundry Local సేవను ప్రారంభించండి

**ఏదైనా నోట్‌బుక్‌ను అమలు చేయడానికి ముందు తప్పనిసరి:**

```bash
# Start the service
foundry server start

# Verify it's running
foundry server status
```

ఆశించిన అవుట్‌పుట్:
```
✅ Service started successfully
Endpoint: http://localhost:<port>
```

### మోడల్‌లను డౌన్‌లోడ్ చేసి లోడ్ చేయండి

నోట్‌బుక్‌లు డిఫాల్ట్‌గా ఈ మోడల్‌లను ఉపయోగిస్తాయి:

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

### సెటప్‌ను ధృవీకరించండి

```bash
# List loaded models
foundry model list

# Check service health
curl http://localhost:<port>/v1/models
```

---

## సెషన్ 04: మోడల్‌ల పోలిక

### ఉద్దేశ్యం
చిన్న భాషా మోడల్‌ల పనితీరును పోల్చండి (SLM) మరియు పెద్ద భాషా మోడల్‌ల పనితీరును (LLM).

### త్వరిత సెటప్

```bash
# Start service (if not already running)
foundry server start

# Load required models
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

### నోట్‌బుక్‌ను అమలు చేయడం

1. **తెరవండి** `session04_model_compare.ipynb` VS Code లేదా Jupyterలో
2. **కెర్నల్‌ను పునఃప్రారంభించండి** (Kernel → Restart Kernel)
3. **అన్ని సెల్‌లను అమలు చేయండి** క్రమంగా

### ముఖ్యమైన కాన్ఫిగరేషన్

**డిఫాల్ట్ మోడల్‌లు:**
- **SLM:** `phi-4-mini` (~4GB RAM, వేగంగా)
- **LLM:** `qwen2.5-1.5b` (~3GB RAM, మెమరీకి అనుకూలీకరించబడింది)

**పర్యావరణ వేరియబుల్స్ (ఐచ్ఛికం):**
```python
import os
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'
```

### ఆశించిన అవుట్‌పుట్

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

### అనుకూలీకరణ

**వేరే మోడల్‌లను ఉపయోగించండి:**
```python
os.environ['SLM_ALIAS'] = 'phi-3.5-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
```

**అనుకూల ప్రాంప్ట్:**
```python
os.environ['COMPARE_PROMPT'] = 'Explain quantum computing in simple terms'
```

### ధృవీకరణ తనిఖీ జాబితా

- [ ] సెల్ 12లో సరైన మోడల్‌లు కనిపిస్తాయి (phi-4-mini, qwen2.5-1.5b)
- [ ] సెల్ 12లో సరైన ఎండ్‌పాయింట్ కనిపిస్తుంది (పోర్ట్ <port>)
- [ ] సెల్ 16 డయాగ్నస్టిక్ తనిఖీ విజయవంతమవుతుంది (✅ సేవ నడుస్తోంది)
- [ ] సెల్ 20 ప్రీ-ఫ్లైట్ తనిఖీ విజయవంతమవుతుంది (రెండు మోడల్‌లు సరిగ్గా ఉన్నాయి)
- [ ] సెల్ 22లో జాప్య విలువలతో పోలిక పూర్తవుతుంది
- [ ] సెల్ 24 ధృవీకరణలో 🎉 అన్ని తనిఖీలు విజయవంతమయ్యాయని కనిపిస్తుంది!

### సమయ అంచనా
- **మొదటి రన్:** 5-10 నిమిషాలు (మోడల్‌ల డౌన్‌లోడ్‌తో సహా)
- **తదుపరి రన్‌లు:** 1-2 నిమిషాలు

---

## సెషన్ 05: బహుళ-ఏజెంట్ ఆర్కెస్ట్రేటర్

### ఉద్దేశ్యం
Foundry Local SDKను ఉపయోగించి బహుళ ఏజెంట్‌ల సహకారాన్ని ప్రదర్శిస్తుంది - మెరుగుపరచిన అవుట్‌పుట్‌లను రూపొందించడానికి ఏజెంట్‌లు కలిసి పనిచేస్తాయి.

### త్వరిత సెటప్

```bash
# Start service
foundry server start

# Load models
foundry run phi-4-mini  # Primary model
foundry run qwen2.5-7b  # Optional: higher quality editor
```

### నోట్‌బుక్‌ను అమలు చేయడం

1. **తెరవండి** `session05_agents_orchestrator.ipynb`
2. **కెర్నల్‌ను పునఃప్రారంభించండి**
3. **అన్ని సెల్‌లను అమలు చేయండి** క్రమంగా

### ముఖ్యమైన కాన్ఫిగరేషన్

**డిఫాల్ట్ సెటప్ (రెండు ఏజెంట్‌లకు ఒకే మోడల్):**
```python
PRIMARY_ALIAS = 'phi-4-mini'
EDITOR_ALIAS = 'phi-4-mini'  # Uses same model
```

**అధునాతన సెటప్ (వేర్వేరు మోడల్‌లు):**
```python
import os
os.environ['AGENT_MODEL_PRIMARY'] = 'phi-4-mini'     # Fast for research
os.environ['AGENT_MODEL_EDITOR'] = 'qwen2.5-7b'      # High quality for editing
```

### ఆర్కిటెక్చర్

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

### ఆశించిన అవుట్‌పుట్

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

### విస్తరణలు

**మరిన్ని ఏజెంట్‌లను జోడించండి:**
```python
critic = Agent(
    name='Critic',
    system='Review content for accuracy',
    client=client,
    model_id=model_id
)
```

**బ్యాచ్ పరీక్ష:**
```python
test_questions = [
    "What are benefits of local AI?",
    "How does RAG improve accuracy?",
]

for q in test_questions:
    result = pipeline(q, verbose=False)
    print(result['final'])
```

### సమయ అంచనా
- **మొదటి రన్:** 3-5 నిమిషాలు
- **తదుపరి రన్‌లు:** ప్రతి ప్రశ్నకు 1-2 నిమిషాలు

---

## సెషన్ 06: ఉద్దేశ్య-ఆధారిత మోడల్ రూటింగ్

### ఉద్దేశ్యం
గుర్తించిన ఉద్దేశ్యం ఆధారంగా ప్రాంప్ట్‌లను ప్రత్యేక మోడల్‌లకు తెలివిగా మళ్లిస్తుంది.

### త్వరిత సెటప్

```bash
# Start service
foundry server start

# Load all routing models (CPU variants recommended)
foundry run qwen3-0.6b
foundry run phi-4-mini
foundry run phi-3.5-mini
```

**గమనిక:** గరిష్ట అనుకూలత కోసం సెషన్ 06లో డిఫాల్ట్‌గా CPU మోడల్‌లు ఉపయోగించబడతాయి.

### నోట్‌బుక్‌ను అమలు చేయడం

1. **తెరవండి** `session06_models_router.ipynb`
2. **కెర్నల్‌ను పునఃప్రారంభించండి**
3. **అన్ని సెల్‌లను అమలు చేయండి** క్రమంగా

### ముఖ్యమైన కాన్ఫిగరేషన్

**డిఫాల్ట్ కేటలాగ్ (CPU మోడల్‌లు):**
```python
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

**ప్రత్యామ్నాయం (GPU మోడల్‌లు):**
```python
# Uncomment GPU catalog in Cell #6 if you have sufficient VRAM (8GB+)
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

### ఉద్దేశ్య గుర్తింపు

ఉద్దేశ్యాన్ని గుర్తించడానికి రూటర్ రెజెక్స్ నమూనాలను ఉపయోగిస్తుంది:

| ఉద్దేశ్యం | నమూనా ఉదాహరణలు | దీనికి మళ్లించబడుతుంది |
|--------|-----------------|-----------|
| `code` | "refactor", "implement function" | phi-3.5-mini |
| `classification` | "categorize", "classify this" | qwen2.5-0.5b |
| `summarize` | "summarize", "tl;dr" | qwen3-0.6b |
| `general` | మిగతావన్నీ | qwen3-0.6b |

### ఆశించిన అవుట్‌పుట్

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

### అనుకూలీకరణ

**అనుకూల ఉద్దేశ్యాన్ని జోడించండి:**
```python
import re

# Add to RULES
RULES.append((re.compile('translate|翻译', re.I), 'translation'))

# Add capability to catalog
CATALOG['qwen3-0.6b']['capabilities'].append('translation')
```

**టోకెన్ ట్రాకింగ్‌ను ప్రారంభించండి:**
```python
import os
os.environ['SHOW_USAGE'] = '1'
```

### GPU మోడల్‌లకు మారడం

మీ వద్ద 8GB+ VRAM ఉంటే:

1. లో **సెల్ #6**, CPU కేటలాగ్‌ను వ్యాఖ్యగా మార్చండి
2. GPU కేటలాగ్ వ్యాఖ్యను తొలగించండి
3. GPU మోడల్‌లను లోడ్ చేయండి:
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-0.5b
   foundry run phi-3.5-mini
   ```
4. కెర్నల్‌ను పునఃప్రారంభించి నోట్‌బుక్‌ను మళ్లీ అమలు చేయండి

### సమయ అంచనా
- **మొదటి రన్:** 5-10 నిమిషాలు (మోడల్ లోడ్ కావడానికి)
- **తదుపరి రన్‌లు:** ప్రతి పరీక్షకు 30-60 సెకన్లు

---

## పర్యావరణ వేరియబుల్స్

### గ్లోబల్ కాన్ఫిగరేషన్

Jupyterను ప్రారంభించే ముందు సెట్ చేయండి/VS Code:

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

### నోట్‌బుక్‌లో కాన్ఫిగరేషన్

ఏదైనా నోట్‌బుక్ ప్రారంభంలో సెట్ చేయండి:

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

## సాధారణ ఆదేశాలు

### సేవ నిర్వహణ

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

### మోడల్ నిర్వహణ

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

### ఎండ్‌పాయింట్‌లను పరీక్షించడం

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

### డయాగ్నస్టిక్ ఆదేశాలు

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

## ఉత్తమ పద్ధతులు

### ఏదైనా నోట్‌బుక్ ప్రారంభించే ముందు

1. **సేవ నడుస్తోందో లేదో తనిఖీ చేయండి:**
   ```bash
   foundry server status
   ```

2. **మోడల్‌లు లోడ్ అయ్యాయో లేదో ధృవీకరించండి:**
   ```bash
   foundry model list
   ```

3. **నోట్‌బుక్ కెర్నల్‌ను పునఃప్రారంభించండి** మళ్లీ అమలు చేస్తుంటే

4. **అన్ని అవుట్‌పుట్‌లను క్లియర్ చేయండి** శుభ్రమైన రన్ కోసం

### వనరుల నిర్వహణ

1. **డిఫాల్ట్‌గా CPU మోడల్‌లను ఉపయోగించండి** అనుకూలత కోసం
2. **GPU మోడల్‌లకు మారండి** మీ వద్ద 8GB+ VRAM ఉంటే మాత్రమే
3. **ఇతర GPU అప్లికేషన్‌లను మూసివేయండి** అమలు చేయడానికి ముందు
4. **సేవను నడుస్తూనే ఉంచండి** నోట్‌బుక్ సెషన్‌ల మధ్య
5. **వనరుల వినియోగాన్ని పర్యవేక్షించండి** Task Managerతో / nvidia-smi

### లోపాల పరిష్కారం

1. **ఎల్లప్పుడూ ముందుగా సేవను తనిఖీ చేయండి** కోడ్‌లో లోపాలను వెతకడానికి ముందు
2. **కెర్నల్‌ను పునఃప్రారంభించండి** పాత కాన్ఫిగరేషన్ కనిపిస్తే
3. **డయాగ్నస్టిక్ సెల్‌లను మళ్లీ అమలు చేయండి** ఏవైనా మార్పుల తర్వాత
4. **మోడల్ పేర్లను తనిఖీ చేయండి** లోడ్ చేసిన మోడల్‌లతో సరిపోలాలి
5. **ఎండ్‌పాయింట్ పోర్ట్‌ను ధృవీకరించండి** సేవ స్థితితో సరిపోలాలి

---

## త్వరిత సూచన: మోడల్ అలియాస్‌లు

### సాధారణ మోడల్‌లు

| అలియాస్ | పరిమాణం | ఉత్తమంగా ఉపయోగపడేది | RAM/VRAM | వేరియంట్‌లు |
|-------|------|----------|----------|----------|
| `phi-4-mini` | ~4B | సాధారణ చాట్, సారాంశీకరణ | 4-6GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `phi-3.5-mini` | ~3.5B | కోడ్ రూపొందించడం, రీఫ్యాక్టరింగ్ | 3-5GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `qwen2.5-1.5b` | ~3B | సాధారణ పనులు, సమర్థవంతమైనది | 3-4GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-1.5b` | ~1.5B | వేగవంతమైనది, తక్కువ వనరులు | 2-3GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-0.5b` | ~0.5B | వర్గీకరణ, అతి తక్కువ వనరులు | 1-2GB | `-cpu`, `-cuda-gpu` |

### వేరియంట్ పేరు పెట్టడం

- **మూల పేరు** (ఉదా., `phi-4-mini`): మీ హార్డ్‌వేర్‌కు సరిపోయే ఉత్తమ వేరియంట్‌ను స్వయంచాలకంగా ఎంచుకుంటుంది
- **`-cpu`**: CPUకు అనుకూలీకరించబడింది, ప్రతిచోటా పనిచేస్తుంది
- **`-cuda-gpu`**: NVIDIA GPUకు అనుకూలీకరించబడింది, 8GB+ VRAM అవసరం
- **`-npu`**: Qualcomm NPUకు అనుకూలీకరించబడింది, NPU డ్రైవర్‌లు అవసరం

**సిఫార్సు:** మూల పేర్లను ఉపయోగించండి (సఫిక్స్ లేకుండా) ఉత్తమ వేరియంట్‌ను Foundry Local స్వయంచాలకంగా ఎంచుకోనివ్వండి.

---

## విజయ సూచికలు

మీకు ఇవి కనిపిస్తే, మీరు సిద్ధంగా ఉన్నట్టే:

✅ `foundry server status` "running" అని చూపిస్తుంది
✅ `foundry model list` మీకు అవసరమైన మోడల్‌లను చూపిస్తుంది
✅ సరైన ఎండ్‌పాయింట్‌లో సేవను చేరుకోవచ్చు
✅ హెల్త్ చెక్ 200 OKని అందిస్తుంది
✅ నోట్‌బుక్ డయాగ్నస్టిక్ సెల్‌లు విజయవంతమవుతాయి
✅ అవుట్‌పుట్‌లో కనెక్షన్ లోపాలు లేవు

---

## సహాయం పొందడం

### డాక్యుమెంటేషన్
- **ప్రధాన రిపాజిటరీ**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **CLI సూచన**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **లోపాల పరిష్కారం**: చూడండి `troubleshooting.md` ఈ డైరెక్టరీలో

### GitHub సమస్యలు
- https://github.com/microsoft/Foundry-Local/issues
- https://github.com/microsoft/edgeai-for-beginners/issues

---

**చివరిగా నవీకరించిన తేదీ:** అక్టోబర్ 8, 2025
**వెర్షన్:** వర్క్‌షాప్ నోట్‌బుక్‌లు 2.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->