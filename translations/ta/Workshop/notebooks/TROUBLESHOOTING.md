# பட்டறை நோட்டுப் புத்தகங்கள் - பிழைத்திருத்த வழிகாட்டி

## உள்ளடக்க அட்டவணை

- [பொதுவான சிக்கல்களும் தீர்வுகளும்](#common-issues-and-solutions)
- [அமர்வு 04 தொடர்பான சிக்கல்கள்](#session-04-specific-issues)
- [அமர்வு 05 தொடர்பான சிக்கல்கள்](#session-05-specific-issues)
- [அமர்வு 06 தொடர்பான சிக்கல்கள்](#session-06-specific-issues)
- [வன்பொருள் தொடர்பான சிக்கல்கள்](#hardware-specific-issues)
- [கண்டறிதல் கட்டளைகள்](#diagnostic-commands)
- [உதவி பெறுதல்](#getting-help)

---

## பொதுவான சிக்கல்களும் தீர்வுகளும்

### 🔴 CUDA நினைவகம் போதவில்லை

**பிழைச் செய்தி:**
```
CUDA failure 2: out of memory
```

**அடிப்படைக் காரணம்:** மாதிரியை ஏற்ற GPU-யில் போதுமான VRAM இல்லை.

**தீர்வுகள்:**

#### விருப்பம் 1: CPU வகைகளைப் பயன்படுத்தவும் (பரிந்துரைக்கப்படுகிறது)
```python
# In your notebook, update the CATALOG to use CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

#### விருப்பம் 2: GPU-யில் சிறிய மாதிரிகளைப் பயன்படுத்தவும்
```python
# Use only the smallest model
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['general','code','summarize','classification'],'priority':1},
}
```

#### விருப்பம் 3: GPU நினைவகத்தைத் துடைக்கவும்
```bash
# Close other GPU-intensive applications
# Check GPU memory usage
nvidia-smi

# Restart Foundry Local service
foundry server stop
foundry server start
```

#### விருப்பம் 4: GPU நினைவகத்தை அதிகரிக்கவும் (முடிந்தால்)
- உலாவித் தாவல்கள், வீடியோ திருத்திகள் அல்லது பிற GPU செயலிகளை மூடவும்
- Windows காட்சி விளைவுகளைக் குறைக்கவும்
- ஒருங்கிணைந்த மற்றும் தனித்த GPU இரண்டும் இருந்தால், தனித்த GPU-ஐப் பயன்படுத்தவும்

---

### 🔴 APIConnectionError: இணைப்புப் பிழை

**பிழைச் செய்தி:**
```
APIConnectionError: Connection error
[Retry 1/2] Setup failed for 'phi-4-mini': APIConnectionError: Connection error.
```

**அடிப்படைக் காரணம்:** Foundry Local சேவை இயங்கவில்லை அல்லது அணுக முடியவில்லை.

**தீர்வுகள்:**

#### படி 1: சேவை நிலையைச் சரிபார்க்கவும்
```bash
foundry server status
```

#### படி 2: நிறுத்தப்பட்டிருந்தால் சேவையைத் தொடங்கவும்
```bash
foundry server start
```

#### படி 3: Endpoint-ஐச் சரிபார்க்கவும்
```bash
# Check what port the service is using
foundry server status

# Test with curl (adjust port if different)
curl http://localhost:<port>/health
curl http://localhost:<port>/health
```

#### படி 4: தேவையான மாதிரிகளை ஏற்றவும்
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### படி 5: நோட்டுப் புத்தகக் கர்னலை மறுதொடக்கம் செய்யவும்
சேவையைத் தொடங்கி மாதிரிகளை ஏற்றிய பிறகு, நோட்டுப் புத்தகக் கர்னலை மறுதொடக்கம் செய்து அனைத்து செல்களையும் மீண்டும் இயக்கவும்.

---

### 🔴 பட்டியலில் மாதிரி இல்லை

**பிழைச் செய்தி:**
```
ValueError: Model phi-3.5-mini not found in the catalog.
[ERROR] Model 'phi-4-mini' not found in the catalog
```

**அடிப்படைக் காரணம்:** Foundry Local-இல் மாதிரி பதிவிறக்கம் செய்யப்படவில்லை அல்லது ஏற்றப்படவில்லை.

**தீர்வுகள்:**

#### விருப்பம் 1: மாதிரிகளைப் பதிவிறக்கி ஏற்றவும்
```bash
# List available models
foundry model list

# Download the model if not present
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the model into memory
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### விருப்பம் 2: தானியங்கித் தேர்வு முறையைப் பயன்படுத்தவும்
அடிப்படை மாதிரிப் பெயர்களைப் பயன்படுத்துமாறு உங்கள் CATALOG-ஐப் புதுப்பிக்கவும் (இல்லாமல் `-cpu` பின்னொட்டு):

```python
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

Foundry Local SDK தானாகவே சிறந்த வகையைத் தேர்ந்தெடுக்கும் (CPU, GPU அல்லது NPU) உங்கள் வன்பொருளுக்காக.

---

### 🔴 HttpResponseError: 500 - மாதிரியை ஏற்ற முடியவில்லை

**பிழைச் செய்தி:**
```
HttpResponseError: 500 - Failed loading model
```

**அடிப்படைக் காரணம்:** மாதிரிக் கோப்பு சிதைந்துள்ளது அல்லது வன்பொருளுடன் பொருந்தவில்லை.

**தீர்வுகள்:**

#### மாதிரியை மீண்டும் பதிவிறக்கவும்
```bash
# Remove corrupted model
foundry cache remove phi-3.5-mini

# Download fresh copy
foundry model download phi-3.5-mini
```

#### வேறு வகையைப் பயன்படுத்தவும்
```bash
# Try CPU variant instead
foundry run phi-3.5-mini
```

---

### 🔴 ImportError: தொகுதி எதுவும் இல்லை

**பிழைச் செய்தி:**
```
ModuleNotFoundError: No module named 'foundry_local_sdk'
```

**அடிப்படைக் காரணம்:** foundry-local-sdk தொகுப்பு நிறுவப்படவில்லை.

**தீர்வுகள்:**

```bash
# Install SDK
pip install foundry-local-sdk==2.5.0

# Verify installation
pip show foundry-local-sdk
python -c "from foundry_local_sdk import Configuration, FoundryLocalManager; print('SDK OK')"
```

---

### 🔴 முதல் கோரிக்கை மெதுவாக உள்ளது

**அறிகுறி:** முதல் நிறைவு 30+ வினாடிகள் எடுக்கும்; அடுத்தடுத்த கோரிக்கைகள் வேகமாக இருக்கும்.

**அடிப்படைக் காரணம்:** இது இயல்பானது - முதல் கோரிக்கையின்போது சேவை மாதிரியை நினைவகத்தில் ஏற்றுகிறது.

**தீர்வுகள்:**

#### மாதிரிகளை முன்கூட்டியே ஏற்றவும்
```bash
# Download models you'll use before running notebooks
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the models you need
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

#### சேவையை இயங்கவிடவும்
```bash
# Start service manually and leave it running
foundry server start
```

---

## அமர்வு 04 தொடர்பான சிக்கல்கள்

### தவறான போர்ட் அமைப்பு

**சிக்கல்:** நோட்டுப் புத்தகம் காலாவதியான அல்லது தவறான endpoint-ஐப் பயன்படுத்துகிறது.

**தீர்வு:**

1. Foundry Local எந்த endpoint-ஐப் பயன்படுத்துகிறது என்பதைச் சரிபார்க்கவும்:
```bash
foundry server status
# Use the URL shown in the status output.
```

2. நோட்டுப் புத்தகத்தில் செல் 10-ஐப் புதுப்பிக்கவும்:
```python
ENDPOINT = os.getenv('FOUNDRY_LOCAL_ENDPOINT', 'http://localhost:<port>/v1')
# Replace <port> with your actual port
```

3. கர்னலை மறுதொடக்கம் செய்து, 6, 8, 10, 12, 16, 20, 22 ஆகிய செல்களை மீண்டும் இயக்கவும்

---

### தவறான மாதிரித் தேர்வு

**சிக்கல்:** நோட்டுப் புத்தகம் qwen2.5-1.5b-க்குப் பதிலாக gpt-oss-20b அல்லது qwen2.5-7b-ஐக் காட்டுகிறது

**தீர்வு:**

1. நோட்டுப் புத்தகக் கர்னலை மறுதொடக்கம் செய்யவும் (இது பழைய மாறி நிலையை அழிக்கும்)
2. செல் 10-ஐ மீண்டும் இயக்கவும் (மாதிரி மாற்றுப் பெயர்களை அமைக்கவும்)
3. செல் 12-ஐ மீண்டும் இயக்கவும் (அமைப்பைக் காட்டவும்)
4. **சரிபார்க்கவும்:** செல் 12 இதைக் காட்ட வேண்டும் `LLM Model: qwen2.5-1.5b`

---

### கண்டறிதல் செல் தோல்வியடைகிறது

**சிக்கல்:** செல் 16-இல் "❌ Foundry Local சேவை காணப்படவில்லை!"

**தீர்வு:**

1. சேவை இயங்குகிறதா என்பதைச் சரிபார்க்கவும்:
```bash
foundry server status
```

2. Endpoint-ஐக் கைமுறையாகச் சோதிக்கவும்:
```bash
curl http://localhost:<port>/v1/models
```

3. curl வேலைசெய்தும் நோட்டுப் புத்தகம் வேலைசெய்யவில்லை என்றால்:
   - நோட்டுப் புத்தகக் கர்னலை மறுதொடக்கம் செய்யவும்
   - செல்களை வரிசையாக மீண்டும் இயக்கவும்: 6, 8, 10, 12, 14, 16

4. curl தோல்வியடைந்தால்:
   - சேவையைத் தொடங்கவும்: `foundry server start`
   - மாதிரிகளை ஏற்றவும்: `foundry run phi-4-mini` மற்றும் `foundry run qwen2.5-1.5b`

---

### முன்-சரிபார்ப்பு தோல்வியடைகிறது

**சிக்கல்:** கண்டறிதல் வெற்றியடைந்தபோதும் செல் 20 இணைப்புப் பிழைகளைக் காட்டுகிறது

**தீர்வு:**

1. மாதிரிகள் ஏற்றப்பட்டுள்ளனவா எனச் சரிபார்க்கவும்:
```bash
foundry model list
# Should show phi-4-mini and qwen2.5-1.5b
```

2. மாதிரிகள் காணவில்லை என்றால்:
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

3. மாதிரிகள் ஏற்றப்பட்ட பிறகு செல் 20-ஐ மீண்டும் இயக்கவும்

---

### ஒப்பீட்டில் None மதிப்புகள் வருகின்றன

**சிக்கல்:** செல் 22 முடிந்தாலும் தாமத நேரத்தை None எனக் காட்டுகிறது

**தீர்வு:**

1. முன்-சரிபார்ப்பு முதலில் வெற்றியடைந்துள்ளதா எனச் சரிபார்க்கவும் (செல் 20)
2. செல் 22-ஐ மீண்டும் இயக்கவும் - முதல் கோரிக்கையில் மாதிரிகள் செயல்நிலைக்கு வர வேண்டியிருக்கலாம்
3. இரண்டு மாதிரிகளும் ஏற்றப்பட்டுள்ளனவா எனச் சரிபார்க்கவும்: `foundry model list`

---

## அமர்வு 05 தொடர்பான சிக்கல்கள்

### Agent தவறான மாதிரியைப் பயன்படுத்துகிறது

**சிக்கல்:** Agent எதிர்பார்த்த மாதிரியைப் பயன்படுத்தவில்லை

**தீர்வு:**

அமைப்பைச் சரிபார்க்கவும்:
```python
# Check which models are assigned
print(f"Researcher: {researcher.model_id}")
print(f"Editor: {editor.model_id}")
```

மாதிரிகள் தவறாக இருந்தால் கர்னலை மறுதொடக்கம் செய்யவும்.

---

### நினைவகச் சூழல் நிரம்பிவழிதல்

**சிக்கல்:** காலப்போக்கில் Agent-இன் பதில்கள் தரம் குறைகின்றன

**தீர்வு:** இது ஏற்கனவே தானாகவே கையாளப்படுகிறது - agents நினைவகத்தில் கடைசி 6 செய்திகளை மட்டுமே வைத்திருக்கும்.

---

## அமர்வு 06 தொடர்பான சிக்கல்கள்

### CPU மற்றும் GPU மாதிரிகள் குறித்த குழப்பம்

**சிக்கல்:** இயல்புநிலை அமைப்பைப் பயன்படுத்தும்போது CUDA பிழைகள் ஏற்படுகின்றன

**தீர்வு:** இயல்புநிலை அமைப்பு இப்போது CPU மாதிரிகளைப் பயன்படுத்துகிறது. CUDA பிழைகள் தென்பட்டால்:

1. இயல்புநிலை CPU பட்டியலைப் பயன்படுத்துகிறீர்களா எனச் சரிபார்க்கவும்:
```python
# Cell should show CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

2. கர்னலை மறுதொடக்கம் செய்து அனைத்து செல்களையும் மீண்டும் இயக்கவும்

---

### நோக்கத்தைக் கண்டறிதல் செயல்படவில்லை

**சிக்கல்:** கட்டளைகள் தவறான மாதிரிகளுக்கு அனுப்பப்படுகின்றன

**தீர்வு:**

நோக்கத்தைக் கண்டறிவதைச் சோதிக்கவும்:
```python
# Run the intent detection test cell
for prompt in test_prompts:
    intent = detect_intent(prompt)
    print(f"{prompt[:50]}... → {intent}")
```

வடிவங்களைச் சரிசெய்ய வேண்டியிருந்தால் RULES-ஐப் புதுப்பிக்கவும்.

---

## வன்பொருள் தொடர்பான சிக்கல்கள்

### NVIDIA GPU

**GPU நிலையைச் சரிபார்க்கவும்:**
```bash
nvidia-smi
```

**பொதுவான சிக்கல்கள்:**
- **இயக்கி காலாவதியாகியுள்ளது**: NVIDIA இயக்கிகளைப் புதுப்பிக்கவும்
- **CUDA பதிப்பு பொருந்தவில்லை**: Foundry Local-ஐ மீண்டும் நிறுவவும்
- **GPU நினைவகம் துண்டுகளாகியுள்ளது**: கணினியை மறுதொடக்கம் செய்யவும்

### Qualcomm NPU

**NPU நிலையைச் சரிபார்க்கவும்:**
```bash
foundry device info
```

**பொதுவான சிக்கல்கள்:**
- **NPU இயக்கிகள் நிறுவப்படவில்லை**: Qualcomm NPU இயக்கிகளை நிறுவவும்
- **NPU வகை கிடைக்கவில்லை**: CPU வகையைப் பயன்படுத்தவும்
- **Windows பதிப்பு மிகவும் பழையது**: சமீபத்திய Windows 11-க்கு புதுப்பிக்கவும்

### CPU மட்டுமே உள்ள கணினிகள்

**பரிந்துரைக்கப்படும் மாதிரிகள்:**
```python
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','general'],'priority':2},
}
```

**செயல்திறன் குறிப்புகள்:**
- மிகச் சிறிய மாதிரிகளைப் பயன்படுத்தவும்
- குறைக்கவும் max_tokens
- முதல் கோரிக்கைக்கு அதிக நேரம் ஒதுக்கவும்

---

## கண்டறிதல் கட்டளைகள்

### அனைத்தையும் சரிபார்க்கவும்
```bash
# Service status
foundry server status

# List models
foundry model list

# Device info
foundry device info

# Version info
foundry --version

# Health check
curl http://localhost:<port>/health
```

### Python-இல்
```python
# Check SDK import
try:
    from foundry_local_sdk import Configuration, FoundryLocalManager
    print('✓ SDK imported')
except ImportError as e:
    print(f'✗ SDK import failed: {e}')

# Check service connectivity
from openai import OpenAI

try:
    client = OpenAI(base_url='http://localhost:<port>/v1', api_key='test')
    models = client.models.list()
    print(f'✓ Service reachable, {len(list(models.data))} models available')
except Exception as e:
    print(f'✗ Service not reachable: {e}')
```

---

## உதவி பெறுதல்

### 1. பதிவுகளைச் சரிபார்க்கவும்
```bash
# Windows
foundry server logs

# Or check Windows Event Viewer
# Application Logs -> Microsoft-FoundryLocal
```

### 2. GitHub சிக்கல்கள்
- ஏற்கனவே உள்ள சிக்கல்களைத் தேடவும்: https://github.com/microsoft/Foundry-Local/issues
- பின்வருவனவற்றுடன் புதிய சிக்கலை உருவாக்கவும்:
  - பிழைச் செய்தி (முழு உரை)
  - வெளியீடு `foundry server status`
  - வெளியீடு `foundry --version`
  - GPU/NPU தகவல் (nvidia-smi போன்றவை.)
  - மீண்டும் உருவாக்குவதற்கான படிகள்

### 3. ஆவணங்கள்
- **முதன்மைக் களஞ்சியம்**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **CLI வழிகாட்டி**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **பிழைத்திருத்தம்**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-troubleshooting.md

---

## விரைவான திருத்தங்களுக்கான சரிபார்ப்புப் பட்டியல்

சிக்கல்கள் ஏற்படும்போது, பின்வருவனவற்றை வரிசையாக முயற்சிக்கவும்:

- [ ] சேவை இயங்குகிறதா எனச் சரிபார்க்கவும்: `foundry server status`
- [ ] சேவையை மறுதொடக்கம் செய்யவும்: `foundry server stop && foundry server start`
- [ ] மாதிரி உள்ளதா எனச் சரிபார்க்கவும்: `foundry model list | grep phi-4-mini`
- [ ] தேவையான மாதிரிகளை ஏற்றவும்: `foundry run phi-4-mini`
- [ ] GPU நினைவகத்தைச் சரிபார்க்கவும்: `nvidia-smi` (NVIDIA என்றால்)
- [ ] போன்ற CPU-ஐப் பயன்படுத்தக்கூடிய அடிப்படை மாற்றுப்பெயரைப் பயன்படுத்தவும் `qwen3-0.6b`; வகையைப் பட்டியல் தேர்ந்தெடுக்கட்டும்
- [ ] நோட்டுப் புத்தகக் கர்னலை மறுதொடக்கம் செய்யவும்
- [ ] நோட்டுப் புத்தக வெளியீடுகளை அழித்து, அனைத்து செல்களையும் மீண்டும் இயக்கவும்
- [ ] SDK-ஐ மீண்டும் நிறுவவும்: `pip install --upgrade --force-reinstall foundry-local-sdk==2.5.0`
- [ ] கணினியை மறுதொடக்கம் செய்யவும் (கடைசி முயற்சியாக)

---

## தடுப்பு உதவிக்குறிப்புகள்

### சிறந்த நடைமுறைகள்

1. **எப்போதும் முதலில் சேவையைச் சரிபார்க்கவும்:**
   ```bash
   foundry server status
   ```

2. **இயல்பாக CPU வகைகளைப் பயன்படுத்தவும்:**
   ```python
   CATALOG = {
       'qwen3-0.6b': {...},
       'qwen2.5-0.5b': {...},
   }
   ```

3. **நோட்டுப் புத்தகங்களை இயக்குவதற்கு முன் மாதிரிகளை ஏற்றவும்:**
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-1.5b
   ```

4. **சேவையை இயங்கவிடவும்:**
   - நிறுத்த வேண்டாம்/தேவையின்றி சேவையைத் தொடங்கவும்
   - அமர்வுகளுக்கு இடையில் பின்னணியில் இயங்க விடவும்

5. **வளங்களைக் கண்காணிக்கவும்:**
   - இயக்குவதற்கு முன் GPU நினைவகத்தைச் சரிபார்க்கவும்
   - தேவையற்ற GPU செயலிகளை மூடவும்
   - Task Manager-ஐப் பயன்படுத்தவும் / nvidia-smi

6. **தொடர்ந்து புதுப்பிக்கவும்:**
   ```bash
   winget upgrade Microsoft.FoundryLocal
   pip install --upgrade foundry-local-sdk==2.5.0
   ```

---

**கடைசியாகப் புதுப்பிக்கப்பட்டது:** அக்டோபர் 8, 2025

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->