# వర్క్‌షాప్ నోట్‌బుక్‌లు - సమస్యల పరిష్కార మార్గదర్శిని

## విషయ సూచిక

- [సాధారణ సమస్యలు మరియు పరిష్కారాలు](#common-issues-and-solutions)
- [సెషన్ 04కి సంబంధించిన నిర్దిష్ట సమస్యలు](#session-04-specific-issues)
- [సెషన్ 05కి సంబంధించిన నిర్దిష్ట సమస్యలు](#session-05-specific-issues)
- [సెషన్ 06కి సంబంధించిన నిర్దిష్ట సమస్యలు](#session-06-specific-issues)
- [హార్డ్‌వేర్‌కు సంబంధించిన నిర్దిష్ట సమస్యలు](#hardware-specific-issues)
- [నిర్ధారణ ఆదేశాలు](#diagnostic-commands)
- [సహాయం పొందడం](#getting-help)

---

## సాధారణ సమస్యలు మరియు పరిష్కారాలు

### 🔴 CUDA మెమరీ సరిపోవడం లేదు

**దోష సందేశం:**
```
CUDA failure 2: out of memory
```

**మూల కారణం:** మోడల్‌ను లోడ్ చేయడానికి GPUలో తగినంత VRAM లేదు.

**పరిష్కారాలు:**

#### ఎంపిక 1: CPU వేరియంట్‌లను ఉపయోగించండి (సిఫార్సు చేయబడింది)
```python
# In your notebook, update the CATALOG to use CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

#### ఎంపిక 2: GPUలో చిన్న మోడళ్లను ఉపయోగించండి
```python
# Use only the smallest model
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['general','code','summarize','classification'],'priority':1},
}
```

#### ఎంపిక 3: GPU మెమరీని ఖాళీ చేయండి
```bash
# Close other GPU-intensive applications
# Check GPU memory usage
nvidia-smi

# Restart Foundry Local service
foundry server stop
foundry server start
```

#### ఎంపిక 4: GPU మెమరీని పెంచండి (వీలైతే)
- బ్రౌజర్ ట్యాబ్‌లు, వీడియో ఎడిటర్‌లు లేదా ఇతర GPU యాప్‌లను మూసివేయండి
- Windows దృశ్య ప్రభావాలను తగ్గించండి
- ఇంటిగ్రేటెడ్ మరియు డెడికేటెడ్ GPUలు రెండూ ఉంటే, డెడికేటెడ్ GPUని ఉపయోగించండి

---

### 🔴 APIConnectionError: కనెక్షన్ లోపం

**దోష సందేశం:**
```
APIConnectionError: Connection error
[Retry 1/2] Setup failed for 'phi-4-mini': APIConnectionError: Connection error.
```

**మూల కారణం:** Foundry Local సేవ నడవడం లేదు లేదా అందుబాటులో లేదు.

**పరిష్కారాలు:**

#### దశ 1: సేవ స్థితిని తనిఖీ చేయండి
```bash
foundry server status
```

#### దశ 2: ఆగి ఉంటే సేవను ప్రారంభించండి
```bash
foundry server start
```

#### దశ 3: ఎండ్‌పాయింట్‌ను ధృవీకరించండి
```bash
# Check what port the service is using
foundry server status

# Test with curl (adjust port if different)
curl http://localhost:<port>/health
curl http://localhost:<port>/health
```

#### దశ 4: అవసరమైన మోడళ్లను లోడ్ చేయండి
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### దశ 5: నోట్‌బుక్ కెర్నల్‌ను పునఃప్రారంభించండి
సేవను ప్రారంభించి మోడళ్లను లోడ్ చేసిన తర్వాత, నోట్‌బుక్ కెర్నల్‌ను పునఃప్రారంభించి అన్ని సెల్‌లను మళ్లీ అమలు చేయండి.

---

### 🔴 కేటలాగ్‌లో మోడల్ కనుగొనబడలేదు

**దోష సందేశం:**
```
ValueError: Model phi-3.5-mini not found in the catalog.
[ERROR] Model 'phi-4-mini' not found in the catalog
```

**మూల కారణం:** Foundry Localలో మోడల్ డౌన్‌లోడ్ కాలేదు లేదా లోడ్ కాలేదు.

**పరిష్కారాలు:**

#### ఎంపిక 1: మోడళ్లను డౌన్‌లోడ్ చేసి లోడ్ చేయండి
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

#### ఎంపిక 2: స్వయంచాలక ఎంపిక విధానాన్ని ఉపయోగించండి
బేస్ మోడల్ పేర్లను ఉపయోగించేలా మీ CATALOGని నవీకరించండి (లేకుండా `-cpu` సఫిక్స్):

```python
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

Foundry Local SDK ఉత్తమ వేరియంట్‌ను స్వయంచాలకంగా ఎంచుకుంటుంది (CPU, GPU లేదా NPU) మీ హార్డ్‌వేర్‌కు.

---

### 🔴 HttpResponseError: 500 - మోడల్ లోడ్ చేయడంలో విఫలమైంది

**దోష సందేశం:**
```
HttpResponseError: 500 - Failed loading model
```

**మూల కారణం:** మోడల్ ఫైల్ పాడై ఉండవచ్చు లేదా హార్డ్‌వేర్‌కు అనుకూలంగా లేకపోవచ్చు.

**పరిష్కారాలు:**

#### మోడల్‌ను మళ్లీ డౌన్‌లోడ్ చేయండి
```bash
# Remove corrupted model
foundry cache remove phi-3.5-mini

# Download fresh copy
foundry model download phi-3.5-mini
```

#### వేరే వేరియంట్‌ను ఉపయోగించండి
```bash
# Try CPU variant instead
foundry run phi-3.5-mini
```

---

### 🔴 ImportError: మాడ్యూల్ కనుగొనబడలేదు

**దోష సందేశం:**
```
ModuleNotFoundError: No module named 'foundry_local_sdk'
```

**మూల కారణం:** foundry-local-sdk ప్యాకేజీ ఇన్‌స్టాల్ కాలేదు.

**పరిష్కారాలు:**

```bash
# Install SDK
pip install foundry-local-sdk==2.5.0

# Verify installation
pip show foundry-local-sdk
python -c "from foundry_local_sdk import Configuration, FoundryLocalManager; print('SDK OK')"
```

---

### 🔴 మొదటి అభ్యర్థన నెమ్మదిగా ఉంది

**లక్షణం:** మొదటి కంప్లీషన్‌కు 30+ సెకన్లు పడుతుంది; తర్వాతి అభ్యర్థనలు వేగంగా ఉంటాయి.

**మూల కారణం:** ఇది సాధారణమే — మొదటి అభ్యర్థన వచ్చినప్పుడు సేవ మోడల్‌ను మెమరీలోకి లోడ్ చేస్తోంది.

**పరిష్కారాలు:**

#### మోడళ్లను ముందుగానే లోడ్ చేయండి
```bash
# Download models you'll use before running notebooks
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the models you need
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

#### సేవను నడుస్తూనే ఉంచండి
```bash
# Start service manually and leave it running
foundry server start
```

---

## సెషన్ 04కి సంబంధించిన నిర్దిష్ట సమస్యలు

### తప్పు పోర్ట్ కాన్ఫిగరేషన్

**సమస్య:** నోట్‌బుక్ పాత లేదా తప్పు ఎండ్‌పాయింట్‌ను ఉపయోగిస్తోంది.

**పరిష్కారం:**

1. Foundry Local ఏ ఎండ్‌పాయింట్‌ను ఉపయోగిస్తోందో తనిఖీ చేయండి:
```bash
foundry server status
# Use the URL shown in the status output.
```

2. నోట్‌బుక్‌లోని Cell 10ని నవీకరించండి:
```python
ENDPOINT = os.getenv('FOUNDRY_LOCAL_ENDPOINT', 'http://localhost:<port>/v1')
# Replace <port> with your actual port
```

3. కెర్నల్‌ను పునఃప్రారంభించి, 6, 8, 10, 12, 16, 20, 22 సెల్‌లను మళ్లీ అమలు చేయండి

---

### తప్పు మోడల్ ఎంపిక

**సమస్య:** నోట్‌బుక్‌లో qwen2.5-1.5bకు బదులుగా gpt-oss-20b లేదా qwen2.5-7b చూపిస్తోంది

**పరిష్కారం:**

1. నోట్‌బుక్ కెర్నల్‌ను పునఃప్రారంభించండి (ఇది పాత వేరియబుల్ స్థితిని తొలగిస్తుంది)
2. Cell 10ని మళ్లీ అమలు చేయండి (మోడల్ అలియాస్‌లను సెట్ చేయండి)
3. Cell 12ని మళ్లీ అమలు చేయండి (కాన్ఫిగరేషన్‌ను చూపించండి)
4. **ధృవీకరించండి:** Cell 12లో ఇది కనిపించాలి `LLM Model: qwen2.5-1.5b`

---

### నిర్ధారణ సెల్ విఫలమవుతోంది

**సమస్య:** Cell 16లో "❌ Foundry Local service not found!"

**పరిష్కారం:**

1. సేవ నడుస్తోందో లేదో ధృవీకరించండి:
```bash
foundry server status
```

2. ఎండ్‌పాయింట్‌ను మాన్యువల్‌గా పరీక్షించండి:
```bash
curl http://localhost:<port>/v1/models
```

3. curl పనిచేసినా నోట్‌బుక్ పనిచేయకపోతే:
   - నోట్‌బుక్ కెర్నల్‌ను పునఃప్రారంభించండి
   - సెల్‌లను క్రమంలో మళ్లీ అమలు చేయండి: 6, 8, 10, 12, 14, 16

4. curl విఫలమైతే:
   - సేవను ప్రారంభించండి: `foundry server start`
   - మోడళ్లను లోడ్ చేయండి: `foundry run phi-4-mini` మరియు `foundry run qwen2.5-1.5b`

---

### ముందస్తు తనిఖీ విఫలమవుతోంది

**సమస్య:** నిర్ధారణ విజయవంతమైనప్పటికీ Cell 20లో కనెక్షన్ లోపాలు కనిపిస్తున్నాయి

**పరిష్కారం:**

1. మోడళ్లు లోడ్ అయ్యాయో లేదో తనిఖీ చేయండి:
```bash
foundry model list
# Should show phi-4-mini and qwen2.5-1.5b
```

2. మోడళ్లు లేకపోతే:
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

3. మోడళ్లు లోడ్ అయిన తర్వాత Cell 20ని మళ్లీ అమలు చేయండి

---

### పోలిక None విలువలతో విఫలమవుతోంది

**సమస్య:** Cell 22 పూర్తవుతోంది, కానీ latency విలువగా None చూపిస్తోంది

**పరిష్కారం:**

1. ముందుగా ముందస్తు తనిఖీ విజయవంతమైందో నిర్ధారించండి (Cell 20)
2. Cell 22ని మళ్లీ అమలు చేయండి — మొదటి అభ్యర్థనలో మోడళ్లు సిద్ధం కావాల్సి ఉండవచ్చు
3. రెండు మోడళ్లూ లోడ్ అయ్యాయో ధృవీకరించండి: `foundry model list`

---

## సెషన్ 05కి సంబంధించిన నిర్దిష్ట సమస్యలు

### ఏజెంట్ తప్పు మోడల్‌ను ఉపయోగిస్తోంది

**సమస్య:** ఏజెంట్ ఆశించిన మోడల్‌ను ఉపయోగించడం లేదు

**పరిష్కారం:**

కాన్ఫిగరేషన్‌ను ధృవీకరించండి:
```python
# Check which models are assigned
print(f"Researcher: {researcher.model_id}")
print(f"Editor: {editor.model_id}")
```

మోడళ్లు తప్పుగా ఉంటే కెర్నల్‌ను పునఃప్రారంభించండి.

---

### మెమరీ సందర్భం నిండిపోవడం

**సమస్య:** కాలక్రమేణా ఏజెంట్ ప్రతిస్పందనల నాణ్యత తగ్గుతోంది

**పరిష్కారం:** ఇది ఇప్పటికే స్వయంచాలకంగా నిర్వహించబడుతుంది — ఏజెంట్లు మెమరీలో చివరి 6 సందేశాలను మాత్రమే ఉంచుకుంటారు.

---

## సెషన్ 06కి సంబంధించిన నిర్దిష్ట సమస్యలు

### CPU మరియు GPU మోడళ్లపై గందరగోళం

**సమస్య:** డిఫాల్ట్ కాన్ఫిగరేషన్‌ను ఉపయోగిస్తున్నప్పుడు CUDA లోపాలు వస్తున్నాయి

**పరిష్కారం:** డిఫాల్ట్ కాన్ఫిగరేషన్ ఇప్పుడు CPU మోడళ్లను ఉపయోగిస్తుంది. CUDA లోపాలు కనిపిస్తే:

1. మీరు డిఫాల్ట్ CPU కేటలాగ్‌ను ఉపయోగిస్తున్నారో ధృవీకరించండి:
```python
# Cell should show CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

2. కెర్నల్‌ను పునఃప్రారంభించి అన్ని సెల్‌లను మళ్లీ అమలు చేయండి

---

### ఇంటెంట్ గుర్తింపు పనిచేయడం లేదు

**సమస్య:** ప్రాంప్ట్‌లు తప్పు మోడళ్లకు పంపబడుతున్నాయి

**పరిష్కారం:**

ఇంటెంట్ గుర్తింపును పరీక్షించండి:
```python
# Run the intent detection test cell
for prompt in test_prompts:
    intent = detect_intent(prompt)
    print(f"{prompt[:50]}... → {intent}")
```

ప్యాటర్న్‌లను సర్దుబాటు చేయాల్సి ఉంటే RULESని నవీకరించండి.

---

## హార్డ్‌వేర్‌కు సంబంధించిన నిర్దిష్ట సమస్యలు

### NVIDIA GPU

**GPU స్థితిని తనిఖీ చేయండి:**
```bash
nvidia-smi
```

**సాధారణ సమస్యలు:**
- **డ్రైవర్ పాతది**: NVIDIA డ్రైవర్‌లను నవీకరించండి
- **CUDA వెర్షన్ సరిపోలడం లేదు**: Foundry Localను మళ్లీ ఇన్‌స్టాల్ చేయండి
- **GPU మెమరీ విభజితమైంది**: సిస్టమ్‌ను పునఃప్రారంభించండి

### Qualcomm NPU

**NPU స్థితిని తనిఖీ చేయండి:**
```bash
foundry device info
```

**సాధారణ సమస్యలు:**
- **NPU డ్రైవర్‌లు ఇన్‌స్టాల్ కాలేదు**: Qualcomm NPU డ్రైవర్‌లను ఇన్‌స్టాల్ చేయండి
- **NPU వేరియంట్ అందుబాటులో లేదు**: CPU వేరియంట్‌ను ఉపయోగించండి
- **Windows వెర్షన్ చాలా పాతది**: తాజా Windows 11కి నవీకరించండి

### CPU-మాత్రమే సిస్టమ్‌లు

**సిఫార్సు చేయబడిన మోడళ్లు:**
```python
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','general'],'priority':2},
}
```

**పనితీరు చిట్కాలు:**
- అత్యంత చిన్న మోడళ్లను ఉపయోగించండి
- తగ్గించండి max_tokens
- మొదటి అభ్యర్థన కోసం మరింత వేచి ఉండండి

---

## నిర్ధారణ ఆదేశాలు

### అన్నింటినీ తనిఖీ చేయండి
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

### Pythonలో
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

## సహాయం పొందడం

### 1. లాగ్‌లను తనిఖీ చేయండి
```bash
# Windows
foundry server logs

# Or check Windows Event Viewer
# Application Logs -> Microsoft-FoundryLocal
```

### 2. GitHub సమస్యలు
- ఇప్పటికే ఉన్న సమస్యలను వెతకండి: https://github.com/microsoft/Foundry-Local/issues
- క్రింది వివరాలతో కొత్త సమస్యను సృష్టించండి:
  - దోష సందేశం (పూర్తి వచనం)
  - దీని అవుట్‌పుట్ `foundry server status`
  - దీని అవుట్‌పుట్ `foundry --version`
  - GPU/NPU సమాచారం (nvidia-smi మొదలైనవి.)
  - మళ్లీ సమస్యను కలిగించే దశలు

### 3. డాక్యుమెంటేషన్
- **ప్రధాన రిపాజిటరీ**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **CLI సూచిక**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **సమస్యల పరిష్కారం**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-troubleshooting.md

---

## త్వరిత పరిష్కారాల తనిఖీ జాబితా

సమస్యలు ఎదురైతే, ఈ క్రమంలో ప్రయత్నించండి:

- [ ] సేవ నడుస్తోందో తనిఖీ చేయండి: `foundry server status`
- [ ] సేవను పునఃప్రారంభించండి: `foundry server stop && foundry server start`
- [ ] మోడల్ ఉందో ధృవీకరించండి: `foundry model list | grep phi-4-mini`
- [ ] అవసరమైన మోడళ్లను లోడ్ చేయండి: `foundry run phi-4-mini`
- [ ] GPU మెమరీని తనిఖీ చేయండి: `nvidia-smi` (NVIDIA అయితే)
- [ ] వంటి CPU-సామర్థ్యం గల బేస్ అలియాస్‌ను ఉపయోగించండి `qwen3-0.6b`; వేరియంట్‌ను కేటలాగ్ ఎంచుకోనివ్వండి
- [ ] నోట్‌బుక్ కెర్నల్‌ను పునఃప్రారంభించండి
- [ ] నోట్‌బుక్ అవుట్‌పుట్‌లను తొలగించి అన్ని సెల్‌లను మళ్లీ అమలు చేయండి
- [ ] SDKని మళ్లీ ఇన్‌స్టాల్ చేయండి: `pip install --upgrade --force-reinstall foundry-local-sdk==2.5.0`
- [ ] సిస్టమ్‌ను రీబూట్ చేయండి (చివరి ప్రయత్నంగా)

---

## నివారణ చిట్కాలు

### ఉత్తమ పద్ధతులు

1. **ఎల్లప్పుడూ ముందుగా సేవను తనిఖీ చేయండి:**
   ```bash
   foundry server status
   ```

2. **డిఫాల్ట్‌గా CPU వేరియంట్‌లను ఉపయోగించండి:**
   ```python
   CATALOG = {
       'qwen3-0.6b': {...},
       'qwen2.5-0.5b': {...},
   }
   ```

3. **నోట్‌బుక్‌లను అమలు చేయడానికి ముందు మోడళ్లను ముందుగానే లోడ్ చేయండి:**
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-1.5b
   ```

4. **సేవను నడుస్తూనే ఉంచండి:**
   - ఆపకండి/అనవసరంగా సేవను ప్రారంభించకండి
   - సెషన్‌ల మధ్య దాన్ని బ్యాక్‌గ్రౌండ్‌లో నడవనివ్వండి

5. **వనరులను పర్యవేక్షించండి:**
   - అమలు చేయడానికి ముందు GPU మెమరీని తనిఖీ చేయండి
   - అవసరం లేని GPU అప్లికేషన్‌లను మూసివేయండి
   - Task Managerని ఉపయోగించండి / nvidia-smi

6. **క్రమం తప్పకుండా నవీకరించండి:**
   ```bash
   winget upgrade Microsoft.FoundryLocal
   pip install --upgrade foundry-local-sdk==2.5.0
   ```

---

**చివరిగా నవీకరించిన తేదీ:** అక్టోబర్ 8, 2025

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->