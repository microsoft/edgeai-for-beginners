# பட்டறை நோட்புக்குகள் - விரைவு தொடக்க வழிகாட்டி

## உள்ளடக்க அட்டவணை

- [முன்தேவைகள்](#prerequisites)
- [ஆரம்ப அமைப்பு](#initial-setup)
- [அமர்வு 04: மாதிரிகள் ஒப்பீடு](#session-04-model-comparison)
- [அமர்வு 05: பல முகவர் ஒருங்கிணைப்பாளர்](#session-05-multi-agent-orchestrator)
- [அமர்வு 06: நோக்கத்தின் அடிப்படையிலான மாதிரி வழிமாற்றம்](#session-06-intent-based-model-routing)
- [சூழல் மாறிகள்](#environment-variables)
- [பொதுவான கட்டளைகள்](#common-commands)

---

## முன்தேவைகள்

### 1. Foundry Local-ஐ நிறுவுதல்

**Windows:**
```bash
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**நிறுவலைச் சரிபார்த்தல்:**
```bash
foundry --version
```

### 2. Python சார்புகளை நிறுவுதல்

```bash
cd Workshop
pip install -r requirements.txt
```

அல்லது ஒவ்வொன்றாக நிறுவவும்:
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0" numpy requests
```

---

## ஆரம்ப அமைப்பு

### Foundry Local சேவையைத் தொடங்குதல்

**எந்த நோட்புக்கையும் இயக்குவதற்கு முன் அவசியம்:**

```bash
# Start the service
foundry server start

# Verify it's running
foundry server status
```

எதிர்பார்க்கப்படும் வெளியீடு:
```
✅ Service started successfully
Endpoint: http://localhost:<port>
```

### மாதிரிகளைப் பதிவிறக்கி ஏற்றுதல்

நோட்புக்குகள் இயல்பாக இந்த மாதிரிகளைப் பயன்படுத்துகின்றன:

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

### அமைப்பைச் சரிபார்த்தல்

```bash
# List loaded models
foundry model list

# Check service health
curl http://localhost:<port>/v1/models
```

---

## அமர்வு 04: மாதிரிகள் ஒப்பீடு

### நோக்கம்
சிறிய மொழி மாதிரிகளின் (SLM) செயல்திறனை பெரிய மொழி மாதிரிகளின் (LLM).

### விரைவு அமைப்பு

```bash
# Start service (if not already running)
foundry server start

# Load required models
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

### நோட்புக்கை இயக்குதல்

1. **திறக்கவும்** `session04_model_compare.ipynb` VS Code அல்லது Jupyter-இல்
2. **கர்னலை மறுதொடக்கம் செய்யவும்** (கர்னல் → கர்னலை மறுதொடக்கம் செய்)
3. **அனைத்து கலங்களையும் இயக்கவும்** வரிசையாக

### முக்கிய உள்ளமைவு

**இயல்புநிலை மாதிரிகள்:**
- **SLM:** `phi-4-mini` (~4GB RAM, அதிக வேகம்)
- **LLM:** `qwen2.5-1.5b` (~3GB RAM, நினைவகப் பயன்பாட்டிற்கு உகந்தது)

**சூழல் மாறிகள் (விருப்பத்தேர்வு):**
```python
import os
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'
```

### எதிர்பார்க்கப்படும் வெளியீடு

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

### தனிப்பயனாக்கம்

**வேறு மாதிரிகளைப் பயன்படுத்துதல்:**
```python
os.environ['SLM_ALIAS'] = 'phi-3.5-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
```

**தனிப்பயன் அறிவுறுத்தல்:**
```python
os.environ['COMPARE_PROMPT'] = 'Explain quantum computing in simple terms'
```

### சரிபார்ப்புப் பட்டியல்

- [ ] கலம் 12 சரியான மாதிரிகளைக் காட்டுகிறது (phi-4-mini, qwen2.5-1.5b)
- [ ] கலம் 12 சரியான இறுதிப்புள்ளியைக் காட்டுகிறது (போர்ட் <port>)
- [ ] கலம் 16 கண்டறிதல் சோதனையில் தேர்ச்சி பெறுகிறது (✅ சேவை இயங்குகிறது)
- [ ] கலம் 20 முன்-இயக்கச் சரிபார்ப்பில் தேர்ச்சி பெறுகிறது (இரண்டு மாதிரிகளும் சரி)
- [ ] கலம் 22 தாமத மதிப்புகளுடன் ஒப்பீட்டை நிறைவு செய்கிறது
- [ ] கலம் 24 சரிபார்ப்பில் 🎉 அனைத்து சோதனைகளிலும் தேர்ச்சி எனக் காட்டுகிறது!

### நேர மதிப்பீடு
- **முதல் இயக்கம்:** 5-10 நிமிடங்கள் (மாதிரிப் பதிவிறக்கங்கள் உட்பட)
- **அடுத்தடுத்த இயக்கங்கள்:** 1-2 நிமிடங்கள்

---

## அமர்வு 05: பல முகவர் ஒருங்கிணைப்பாளர்

### நோக்கம்
Foundry Local SDK-ஐப் பயன்படுத்தி பல முகவர்கள் இணைந்து செயல்படுவதை விளக்குகிறது - செம்மைப்படுத்தப்பட்ட வெளியீடுகளை உருவாக்க முகவர்கள் ஒன்றிணைந்து செயல்படுகின்றனர்.

### விரைவு அமைப்பு

```bash
# Start service
foundry server start

# Load models
foundry run phi-4-mini  # Primary model
foundry run qwen2.5-7b  # Optional: higher quality editor
```

### நோட்புக்கை இயக்குதல்

1. **திறக்கவும்** `session05_agents_orchestrator.ipynb`
2. **கர்னலை மறுதொடக்கம் செய்யவும்**
3. **அனைத்து கலங்களையும் இயக்கவும்** வரிசையாக

### முக்கிய உள்ளமைவு

**இயல்புநிலை அமைப்பு (இரு முகவர்களுக்கும் ஒரே மாதிரி):**
```python
PRIMARY_ALIAS = 'phi-4-mini'
EDITOR_ALIAS = 'phi-4-mini'  # Uses same model
```

**மேம்பட்ட அமைப்பு (வெவ்வேறு மாதிரிகள்):**
```python
import os
os.environ['AGENT_MODEL_PRIMARY'] = 'phi-4-mini'     # Fast for research
os.environ['AGENT_MODEL_EDITOR'] = 'qwen2.5-7b'      # High quality for editing
```

### கட்டமைப்பு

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

### எதிர்பார்க்கப்படும் வெளியீடு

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

### விரிவாக்கங்கள்

**மேலும் முகவர்களைச் சேர்த்தல்:**
```python
critic = Agent(
    name='Critic',
    system='Review content for accuracy',
    client=client,
    model_id=model_id
)
```

**தொகுதிச் சோதனை:**
```python
test_questions = [
    "What are benefits of local AI?",
    "How does RAG improve accuracy?",
]

for q in test_questions:
    result = pipeline(q, verbose=False)
    print(result['final'])
```

### நேர மதிப்பீடு
- **முதல் இயக்கம்:** 3-5 நிமிடங்கள்
- **அடுத்தடுத்த இயக்கங்கள்:** ஒவ்வொரு கேள்விக்கும் 1-2 நிமிடங்கள்

---

## அமர்வு 06: நோக்கத்தின் அடிப்படையிலான மாதிரி வழிமாற்றம்

### நோக்கம்
கண்டறியப்பட்ட நோக்கத்தின் அடிப்படையில், அறிவுறுத்தல்களைச் சிறப்பு மாதிரிகளுக்கு புத்திசாலித்தனமாக வழிமாற்றவும்.

### விரைவு அமைப்பு

```bash
# Start service
foundry server start

# Load all routing models (CPU variants recommended)
foundry run qwen3-0.6b
foundry run phi-4-mini
foundry run phi-3.5-mini
```

**குறிப்பு:** அதிகபட்ச இணக்கத்தன்மைக்காக அமர்வு 06 இயல்பாக CPU மாதிரிகளைப் பயன்படுத்துகிறது.

### நோட்புக்கை இயக்குதல்

1. **திறக்கவும்** `session06_models_router.ipynb`
2. **கர்னலை மறுதொடக்கம் செய்யவும்**
3. **அனைத்து கலங்களையும் இயக்கவும்** வரிசையாக

### முக்கிய உள்ளமைவு

**இயல்புநிலை பட்டியல் (CPU மாதிரிகள்):**
```python
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

**மாற்று (GPU மாதிரிகள்):**
```python
# Uncomment GPU catalog in Cell #6 if you have sufficient VRAM (8GB+)
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

### நோக்கத்தைக் கண்டறிதல்

நோக்கத்தைக் கண்டறிய வழிமாற்றி regex வடிவங்களைப் பயன்படுத்துகிறது:

| நோக்கம் | வடிவ எடுத்துக்காட்டுகள் | வழிமாற்றப்படும் மாதிரி |
|--------|-----------------|-----------|
| `code` | "refactor", "implement function" | phi-3.5-mini |
| `classification` | "categorize", "classify this" | qwen2.5-0.5b |
| `summarize` | "summarize", "tl;dr" | qwen3-0.6b |
| `general` | மற்ற அனைத்தும் | qwen3-0.6b |

### எதிர்பார்க்கப்படும் வெளியீடு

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

### தனிப்பயனாக்கம்

**தனிப்பயன் நோக்கத்தைச் சேர்த்தல்:**
```python
import re

# Add to RULES
RULES.append((re.compile('translate|翻译', re.I), 'translation'))

# Add capability to catalog
CATALOG['qwen3-0.6b']['capabilities'].append('translation')
```

**டோக்கன் கண்காணிப்பை இயக்குதல்:**
```python
import os
os.environ['SHOW_USAGE'] = '1'
```

### GPU மாதிரிகளுக்கு மாறுதல்

உங்களிடம் 8GB+ VRAM இருந்தால்:

1. இல் **கலம் #6**, CPU பட்டியலைக் கருத்துரையாக மாற்றவும்
2. GPU பட்டியலின் கருத்துரையை நீக்கவும்
3. GPU மாதிரிகளை ஏற்றவும்:
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-0.5b
   foundry run phi-3.5-mini
   ```
4. கர்னலை மறுதொடக்கம் செய்து நோட்புக்கை மீண்டும் இயக்கவும்

### நேர மதிப்பீடு
- **முதல் இயக்கம்:** 5-10 நிமிடங்கள் (மாதிரி ஏற்றுதல்)
- **அடுத்தடுத்த இயக்கங்கள்:** ஒவ்வொரு சோதனைக்கும் 30-60 வினாடிகள்

---

## சூழல் மாறிகள்

### பொது உள்ளமைவு

Jupyter-ஐத் தொடங்குவதற்கு முன் அமைக்கவும்/VS Code:

**Windows (கட்டளை வரியில்):**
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

### நோட்புக்கிலுள்ள உள்ளமைவு

எந்த நோட்புக்கின் தொடக்கத்திலும் அமைக்கவும்:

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

## பொதுவான கட்டளைகள்

### சேவை மேலாண்மை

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

### மாதிரி மேலாண்மை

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

### இறுதிப்புள்ளிகளைச் சோதித்தல்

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

### கண்டறிதல் கட்டளைகள்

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

## சிறந்த நடைமுறைகள்

### எந்த நோட்புக்கையும் தொடங்குவதற்கு முன்

1. **சேவை இயங்குகிறதா எனச் சரிபார்க்கவும்:**
   ```bash
   foundry server status
   ```

2. **மாதிரிகள் ஏற்றப்பட்டுள்ளனவா எனச் சரிபார்க்கவும்:**
   ```bash
   foundry model list
   ```

3. **நோட்புக் கர்னலை மறுதொடக்கம் செய்யவும்** மீண்டும் இயக்கினால்

4. **அனைத்து வெளியீடுகளையும் அழிக்கவும்** தூய்மையான இயக்கத்திற்காக

### வள மேலாண்மை

1. **இயல்பாக CPU மாதிரிகளைப் பயன்படுத்தவும்** இணக்கத்தன்மைக்காக
2. **GPU மாதிரிகளுக்கு மாறவும்** உங்களிடம் 8GB+ VRAM இருந்தால் மட்டுமே
3. **பிற GPU பயன்பாடுகளை மூடவும்** இயக்குவதற்கு முன்
4. **சேவையை இயங்கும் நிலையில் வைத்திருக்கவும்** நோட்புக் அமர்வுகளுக்கு இடையில்
5. **வளப் பயன்பாட்டைக் கண்காணிக்கவும்** Task Manager மூலம் / nvidia-smi

### சிக்கல் தீர்த்தல்

1. **எப்போதும் முதலில் சேவையைச் சரிபார்க்கவும்** குறியீட்டில் பிழைத் தேடுவதற்கு முன்
2. **கர்னலை மறுதொடக்கம் செய்யவும்** பழைய உள்ளமைவு தெரிந்தால்
3. **கண்டறிதல் கலங்களை மீண்டும் இயக்கவும்** ஏதேனும் மாற்றங்களுக்குப் பிறகு
4. **மாதிரிப் பெயர்கள்** ஏற்றப்பட்டவற்றுடன் பொருந்துகின்றனவா எனச் சரிபார்க்கவும்
5. **இறுதிப்புள்ளி போர்ட்டைச் சரிபார்க்கவும்** சேவை நிலைக்கு அது பொருந்துகிறதா என உறுதிப்படுத்தவும்

---

## விரைவு குறிப்பு: மாதிரி மாற்றுப்பெயர்கள்

### பொதுவான மாதிரிகள்

| மாற்றுப்பெயர் | அளவு | சிறந்த பயன்பாடு | RAM/VRAM | வகைகள் |
|-------|------|----------|----------|----------|
| `phi-4-mini` | ~4B | பொதுவான உரையாடல், சுருக்கம் | 4-6GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `phi-3.5-mini` | ~3.5B | குறியீடு உருவாக்கம், மறுசீரமைப்பு | 3-5GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `qwen2.5-1.5b` | ~3B | பொதுப் பணிகள், திறமையானது | 3-4GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-1.5b` | ~1.5B | வேகமானது, குறைந்த வளப் பயன்பாடு | 2-3GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-0.5b` | ~0.5B | வகைப்படுத்தல், மிகக் குறைந்த வளப் பயன்பாடு | 1-2GB | `-cpu`, `-cuda-gpu` |

### வகைப் பெயரிடல்

- **அடிப்படைப் பெயர்** (எ.கா., `phi-4-mini`): உங்கள் வன்பொருளுக்கு ஏற்ற சிறந்த வகையைத் தானாகத் தேர்ந்தெடுக்கும்
- **`-cpu`**: CPU-க்கு உகந்தது, எல்லா இடங்களிலும் செயல்படும்
- **`-cuda-gpu`**: NVIDIA GPU-க்கு உகந்தது, 8GB+ VRAM தேவை
- **`-npu`**: Qualcomm NPU-க்கு உகந்தது, NPU இயக்கிகள் தேவை

**பரிந்துரை:** அடிப்படைப் பெயர்களைப் பயன்படுத்தவும் (பின்னொட்டு இல்லாமல்) சிறந்த வகையை Foundry Local தானாகத் தேர்ந்தெடுக்க அனுமதிக்கவும்.

---

## வெற்றிக்கான அறிகுறிகள்

பின்வருவனவற்றைக் கண்டால், நீங்கள் தயாராக உள்ளீர்கள்:

✅ `foundry server status` "இயங்குகிறது" எனக் காட்டுகிறது
✅ `foundry model list` உங்களுக்குத் தேவையான மாதிரிகளைக் காட்டுகிறது
✅ சரியான இறுதிப்புள்ளியில் சேவையை அணுக முடிகிறது
✅ நிலைச் சோதனை 200 OK எனத் திருப்புகிறது
✅ நோட்புக் கண்டறிதல் கலங்கள் தேர்ச்சி பெறுகின்றன
✅ வெளியீட்டில் இணைப்புப் பிழைகள் இல்லை

---

## உதவி பெறுதல்

### ஆவணங்கள்
- **முதன்மைக் களஞ்சியம்**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **CLI குறிப்பு**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **சிக்கல் தீர்த்தல்**: பார்க்கவும் `troubleshooting.md` இந்த அடைவில்

### GitHub சிக்கல்கள்
- https://github.com/microsoft/Foundry-Local/issues
- https://github.com/microsoft/edgeai-for-beginners/issues

---

**கடைசியாகப் புதுப்பிக்கப்பட்டது:** அக்டோபர் 8, 2025
**பதிப்பு:** Workshop Notebooks 2.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->