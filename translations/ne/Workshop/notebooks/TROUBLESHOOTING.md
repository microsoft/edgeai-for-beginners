# वर्कशप नोटबुकहरू - समस्या समाधान मार्गदर्शिका

## विषयसूची

- [सामान्य समस्याहरू र समाधानहरू](#common-issues-and-solutions)
- [सत्र ०४ का विशेष समस्याहरू](#session-04-specific-issues)
- [सत्र ०५ का विशेष समस्याहरू](#session-05-specific-issues)
- [सत्र ०६ का विशेष समस्याहरू](#session-06-specific-issues)
- [हार्डवेयर-विशेष समस्याहरू](#hardware-specific-issues)
- [निदान आदेशहरू](#diagnostic-commands)
- [सहायता प्राप्त गर्ने](#getting-help)

---

## सामान्य समस्याहरू र समाधानहरू

### 🔴 CUDA मेमोरी अपर्याप्त

**त्रुटि सन्देश:**
```
CUDA failure 2: out of memory
```

**मूल कारण:** मोडेल लोड गर्न GPU मा पर्याप्त VRAM छैन।

**समाधानहरू:**

#### विकल्प १: CPU भेरियन्टहरू प्रयोग गर्नुहोस् (सिफारिस गरिएको)
```python
# In your notebook, update the CATALOG to use CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

#### विकल्प २: GPU मा साना मोडेलहरू प्रयोग गर्नुहोस्
```python
# Use only the smallest model
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['general','code','summarize','classification'],'priority':1},
}
```

#### विकल्प ३: GPU मेमोरी खाली गर्नुहोस्
```bash
# Close other GPU-intensive applications
# Check GPU memory usage
nvidia-smi

# Restart Foundry Local service
foundry server stop
foundry server start
```

#### विकल्प ४: GPU मेमोरी बढाउनुहोस् (सम्भव भएमा)
- ब्राउजरका ट्याबहरू, भिडियो सम्पादकहरू वा GPU प्रयोग गर्ने अन्य एपहरू बन्द गर्नुहोस्
- Windows का दृश्य प्रभावहरू घटाउनुहोस्
- एकीकृत र समर्पित GPU दुवै भएमा समर्पित GPU प्रयोग गर्नुहोस्

---

### 🔴 APIConnectionError: जडान त्रुटि

**त्रुटि सन्देश:**
```
APIConnectionError: Connection error
[Retry 1/2] Setup failed for 'phi-4-mini': APIConnectionError: Connection error.
```

**मूल कारण:** Foundry Local सेवा चलिरहेको छैन वा पहुँचयोग्य छैन।

**समाधानहरू:**

#### चरण १: सेवाको स्थिति जाँच्नुहोस्
```bash
foundry server status
```

#### चरण २: रोकिएको भए सेवा सुरु गर्नुहोस्
```bash
foundry server start
```

#### चरण ३: Endpoint प्रमाणित गर्नुहोस्
```bash
# Check what port the service is using
foundry server status

# Test with curl (adjust port if different)
curl http://localhost:<port>/health
curl http://localhost:<port>/health
```

#### चरण ४: आवश्यक मोडेलहरू लोड गर्नुहोस्
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### चरण ५: नोटबुक कर्नेल पुनः सुरु गर्नुहोस्
सेवा सुरु गरी मोडेलहरू लोड गरेपछि, नोटबुक कर्नेल पुनः सुरु गरेर सबै सेलहरू फेरि चलाउनुहोस्।

---

### 🔴 Catalog मा मोडेल फेला परेन

**त्रुटि सन्देश:**
```
ValueError: Model phi-3.5-mini not found in the catalog.
[ERROR] Model 'phi-4-mini' not found in the catalog
```

**मूल कारण:** मोडेल Foundry Local मा डाउनलोड वा लोड गरिएको छैन।

**समाधानहरू:**

#### विकल्प १: मोडेलहरू डाउनलोड र लोड गर्नुहोस्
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

#### विकल्प २: स्वतः-चयन मोड प्रयोग गर्नुहोस्
आधार मोडेलका नामहरू प्रयोग गर्न आफ्नो CATALOG अद्यावधिक गर्नुहोस् (बिना `-cpu` प्रत्यय):

```python
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

Foundry Local SDK ले स्वचालित रूपमा सबैभन्दा उपयुक्त भेरियन्ट चयन गर्नेछ (CPU, GPU वा NPU) तपाईंको हार्डवेयरका लागि।

---

### 🔴 HttpResponseError: 500 - मोडेल लोड गर्न असफल

**त्रुटि सन्देश:**
```
HttpResponseError: 500 - Failed loading model
```

**मूल कारण:** मोडेल फाइल बिग्रिएको छ वा हार्डवेयरसँग मिल्दैन।

**समाधानहरू:**

#### मोडेल फेरि डाउनलोड गर्नुहोस्
```bash
# Remove corrupted model
foundry cache remove phi-3.5-mini

# Download fresh copy
foundry model download phi-3.5-mini
```

#### अर्को भेरियन्ट प्रयोग गर्नुहोस्
```bash
# Try CPU variant instead
foundry run phi-3.5-mini
```

---

### 🔴 ImportError: कुनै मोड्युल फेला परेन

**त्रुटि सन्देश:**
```
ModuleNotFoundError: No module named 'foundry_local_sdk'
```

**मूल कारण:** foundry-local-sdk प्याकेज स्थापना गरिएको छैन।

**समाधानहरू:**

```bash
# Install SDK
pip install foundry-local-sdk==2.5.0

# Verify installation
pip show foundry-local-sdk
python -c "from foundry_local_sdk import Configuration, FoundryLocalManager; print('SDK OK')"
```

---

### � पहिलो अनुरोध ढिलो

**लक्षण:** पहिलो completion मा ३० सेकेन्डभन्दा बढी लाग्छ, त्यसपछिका अनुरोधहरू छिटो हुन्छन्।

**मूल कारण:** यो सामान्य व्यवहार हो — पहिलो अनुरोधमा सेवाले मोडेललाई मेमोरीमा लोड गरिरहेको हुन्छ।

**समाधानहरू:**

#### मोडेलहरू पहिल्यै लोड गर्नुहोस्
```bash
# Download models you'll use before running notebooks
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the models you need
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

#### सेवा चलिरहन दिनुहोस्
```bash
# Start service manually and leave it running
foundry server start
```

---

## सत्र ०४ का विशेष समस्याहरू

### पोर्टको गलत कन्फिगरेसन

**समस्या:** नोटबुकले पुरानो वा गलत endpoint प्रयोग गरिरहेको छ।

**समाधान:**

1. Foundry Local ले कुन endpoint प्रयोग गरिरहेको छ जाँच्नुहोस्:
```bash
foundry server status
# Use the URL shown in the status output.
```

2. नोटबुकको Cell 10 अद्यावधिक गर्नुहोस्:
```python
ENDPOINT = os.getenv('FOUNDRY_LOCAL_ENDPOINT', 'http://localhost:<port>/v1')
# Replace <port> with your actual port
```

3. कर्नेल पुनः सुरु गरेर सेलहरू 6, 8, 10, 12, 16, 20, 22 फेरि चलाउनुहोस्

---

### गलत मोडेल चयन

**समस्या:** नोटबुकमा qwen2.5-1.5b को सट्टा gpt-oss-20b वा qwen2.5-7b देखिन्छ

**समाधान:**

1. नोटबुक कर्नेल पुनः सुरु गर्नुहोस् (यसले पुरानो भेरिएबलको अवस्था हटाउँछ)
2. Cell 10 फेरि चलाउनुहोस् (मोडेल उपनामहरू सेट गर्नुहोस्)
3. Cell 12 फेरि चलाउनुहोस् (कन्फिगरेसन देखाउनुहोस्)
4. **प्रमाणित गर्नुहोस्:** Cell 12 मा यो देखिनुपर्छ `LLM Model: qwen2.5-1.5b`

---

### निदान सेल असफल हुन्छ

**समस्या:** Cell 16 मा "❌ Foundry Local सेवा फेला परेन!"

**समाधान:**

1. सेवा चलिरहेको छ भनी प्रमाणित गर्नुहोस्:
```bash
foundry server status
```

2. Endpoint हातैले जाँच्नुहोस्:
```bash
curl http://localhost:<port>/v1/models
```

3. curl ले काम गर्छ तर नोटबुकले गर्दैन भने:
   - नोटबुक कर्नेल पुनः सुरु गर्नुहोस्
   - सेलहरू क्रमअनुसार फेरि चलाउनुहोस्: 6, 8, 10, 12, 14, 16

4. curl असफल भएमा:
   - सेवा सुरु गर्नुहोस्: `foundry server start`
   - मोडेलहरू लोड गर्नुहोस्: `foundry run phi-4-mini` र `foundry run qwen2.5-1.5b`

---

### पूर्व-जाँच असफल हुन्छ

**समस्या:** निदान सफल भए तापनि Cell 20 मा जडान त्रुटिहरू देखिन्छन्

**समाधान:**

1. मोडेलहरू लोड भएका छन् कि जाँच्नुहोस्:
```bash
foundry model list
# Should show phi-4-mini and qwen2.5-1.5b
```

2. मोडेलहरू नभएमा:
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

3. मोडेलहरू लोड भएपछि Cell 20 फेरि चलाउनुहोस्

---

### तुलना None मानका कारण असफल हुन्छ

**समस्या:** Cell 22 पूरा हुन्छ तर latency लाई None देखाउँछ

**समाधान:**

1. पहिले पूर्व-जाँच सफल भएको छ भनी सुनिश्चित गर्नुहोस् (Cell 20)
2. Cell 22 फेरि चलाउनुहोस् - पहिलो अनुरोधमा मोडेलहरूलाई तयार हुन समय लाग्न सक्छ
3. दुवै मोडेल लोड भएका छन् भनी प्रमाणित गर्नुहोस्: `foundry model list`

---

## सत्र ०५ का विशेष समस्याहरू

### एजेन्टले गलत मोडेल प्रयोग गर्छ

**समस्या:** एजेन्टले अपेक्षित मोडेल प्रयोग गरिरहेको छैन

**समाधान:**

कन्फिगरेसन प्रमाणित गर्नुहोस्:
```python
# Check which models are assigned
print(f"Researcher: {researcher.model_id}")
print(f"Editor: {editor.model_id}")
```

मोडेलहरू गलत भएमा कर्नेल पुनः सुरु गर्नुहोस्।

---

### मेमोरी सन्दर्भ भरिभराउ

**समस्या:** समयसँगै एजेन्टका प्रतिक्रियाहरूको गुणस्तर घट्दै जान्छ

**समाधान:** यो स्वचालित रूपमा व्यवस्थापन भइसकेको छ - एजेन्टहरूले मेमोरीमा पछिल्ला ६ सन्देश मात्र राख्छन्।

---

## सत्र ०६ का विशेष समस्याहरू

### CPU र GPU मोडелको भ्रम

**समस्या:** पूर्वनिर्धारित कन्फिगरेसन प्रयोग गर्दा CUDA त्रुटिहरू आउँछन्

**समाधान:** पूर्वनिर्धारित कन्फिगरेसनले अब CPU मोडेलहरू प्रयोग गर्छ। CUDA त्रुटि देखिएमा:

1. तपाईंले पूर्वनिर्धारित CPU catalog प्रयोग गरिरहनुभएको छ भनी प्रमाणित गर्नुहोस्:
```python
# Cell should show CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

2. कर्नेल पुनः सुरु गरेर सबै सेलहरू फेरि चलाउनुहोस्

---

### इरादा पहिचानले काम गर्दैन

**समस्या:** प्रम्प्टहरू गलत मोडेलतर्फ पठाइन्छन्

**समाधान:**

इरादा पहिचान जाँच्नुहोस्:
```python
# Run the intent detection test cell
for prompt in test_prompts:
    intent = detect_intent(prompt)
    print(f"{prompt[:50]}... → {intent}")
```

ढाँचाहरू समायोजन गर्नुपर्ने भए RULES अद्यावधिक गर्नुहोस्।

---

## हार्डवेयर-विशेष समस्याहरू

### NVIDIA GPU

**GPU स्थिति जाँच्नुहोस्:**
```bash
nvidia-smi
```

**सामान्य समस्याहरू:**
- **ड्राइभर पुरानो छ**: NVIDIA ड्राइभरहरू अद्यावधिक गर्नुहोस्
- **CUDA संस्करण मेल खाँदैन**: Foundry Local पुनः स्थापना गर्नुहोस्
- **GPU मेमोरी टुक्रिएको छ**: प्रणाली पुनः सुरु गर्नुहोस्

### Qualcomm NPU

**NPU स्थिति जाँच्नुहोस्:**
```bash
foundry device info
```

**सामान्य समस्याहरू:**
- **NPU ड्राइभरहरू स्थापना गरिएका छैनन्**: Qualcomm NPU ड्राइभरहरू स्थापना गर्नुहोस्
- **NPU भेरियन्ट उपलब्ध छैन**: CPU भेरियन्ट प्रयोग गर्नुहोस्
- **Windows संस्करण धेरै पुरानो छ**: पछिल्लो Windows 11 मा अद्यावधिक गर्नुहोस्

### CPU-मात्र प्रणालीहरू

**सिफारिस गरिएका मोडेलहरू:**
```python
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','general'],'priority':2},
}
```

**कार्यक्षमता सुधारका सुझावहरू:**
- सबैभन्दा साना मोडेलहरू प्रयोग गर्नुहोस्
- घटाउनुहोस् max_tokens
- पहिलो अनुरोधका लागि थप धैर्य गर्नुहोस्

---

## निदान आदेशहरू

### सबै कुरा जाँच्नुहोस्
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

### Python मा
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

## सहायता प्राप्त गर्ने

### १. लगहरू जाँच्नुहोस्
```bash
# Windows
foundry server logs

# Or check Windows Event Viewer
# Application Logs -> Microsoft-FoundryLocal
```

### २. GitHub Issues
- पहिलेदेखिका समस्याहरू खोज्नुहोस्: https://github.com/microsoft/Foundry-Local/issues
- यी विवरणसहित नयाँ issue सिर्जना गर्नुहोस्:
  - त्रुटि सन्देश (पूरा पाठ)
  - को आउटपुट `foundry server status`
  - को आउटपुट `foundry --version`
  - GPU/NPU को जानकारी (nvidia-smi आदि।)
  - पुनः उत्पादन गर्ने चरणहरू

### ३. दस्तावेजीकरण
- **मुख्य रिपोजिटरी**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **CLI सन्दर्भ**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **समस्या समाधान**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-troubleshooting.md

---

## छिटो समाधानहरूको जाँचसूची

समस्या आएमा, यी उपायहरू क्रमअनुसार प्रयास गर्नुहोस्:

- [ ] सेवा चलिरहेको छ कि जाँच्नुहोस्: `foundry server status`
- [ ] सेवा पुनः सुरु गर्नुहोस्: `foundry server stop && foundry server start`
- [ ] मोडेल उपलब्ध छ कि प्रमाणित गर्नुहोस्: `foundry model list | grep phi-4-mini`
- [ ] आवश्यक मोडेलहरू लोड गर्नुहोस्: `foundry run phi-4-mini`
- [ ] GPU मेमोरी जाँच्नुहोस्: `nvidia-smi` (NVIDIA भएमा)
- [ ] जस्तै CPU मा चल्न सक्ने आधार alias प्रयोग गर्नुहोस् `qwen3-0.6b`; भेरियन्ट catalog लाई चयन गर्न दिनुहोस्
- [ ] नोटबुक कर्नेल पुनः सुरु गर्नुहोस्
- [ ] नोटबुकका आउटपुटहरू खाली गरेर सबै सेलहरू फेरि चलाउनुहोस्
- [ ] SDK पुनः स्थापना गर्नुहोस्: `pip install --upgrade --force-reinstall foundry-local-sdk==2.5.0`
- [ ] प्रणाली पुनः बुट गर्नुहोस् (अन्तिम उपाय)

---

## रोकथामका सुझावहरू

### उत्तम अभ्यासहरू

1. **सधैँ पहिले सेवा जाँच्नुहोस्:**
   ```bash
   foundry server status
   ```

2. **पूर्वनिर्धारित रूपमा CPU भेरियन्टहरू प्रयोग गर्नुहोस्:**
   ```python
   CATALOG = {
       'qwen3-0.6b': {...},
       'qwen2.5-0.5b': {...},
   }
   ```

3. **नोटबुक चलाउनुअघि मोडेलहरू पहिल्यै लोड गर्नुहोस्:**
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-1.5b
   ```

4. **सेवा चलिरहन दिनुहोस्:**
   - रोक्ने/सेवा अनावश्यक रूपमा सुरु गर्ने
   - सत्रहरूका बीचमा यसलाई पृष्ठभूमिमा चल्न दिनुहोस्

5. **स्रोत-साधनहरू निगरानी गर्नुहोस्:**
   - चलाउनुअघि GPU मेमोरी जाँच्नुहोस्
   - अनावश्यक GPU एपहरू बन्द गर्नुहोस्
   - Task Manager प्रयोग गर्नुहोस् / nvidia-smi

6. **नियमित रूपमा अद्यावधिक गर्नुहोस्:**
   ```bash
   winget upgrade Microsoft.FoundryLocal
   pip install --upgrade foundry-local-sdk==2.5.0
   ```

---

**अन्तिम अद्यावधिक:** अक्टोबर ८, २०२५

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->