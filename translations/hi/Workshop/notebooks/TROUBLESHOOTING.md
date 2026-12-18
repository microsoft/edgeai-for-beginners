# वर्कशॉप नोटबुक - समस्या निवारण मार्गदर्शिका

## विषय-सूची

- [सामान्य समस्याएँ और समाधान](#common-issues-and-solutions)
- [सत्र 04 की विशिष्ट समस्याएँ](#session-04-specific-issues)
- [सत्र 05 की विशिष्ट समस्याएँ](#session-05-specific-issues)
- [सत्र 06 की विशिष्ट समस्याएँ](#session-06-specific-issues)
- [हार्डवेयर-विशिष्ट समस्याएँ](#hardware-specific-issues)
- [नैदानिक कमांड](#diagnostic-commands)
- [सहायता प्राप्त करना](#getting-help)

---

## सामान्य समस्याएँ और समाधान

### 🔴 CUDA मेमोरी समाप्त

**त्रुटि संदेश:**
```
CUDA failure 2: out of memory
```

**मूल कारण:** मॉडल लोड करने के लिए GPU में पर्याप्त VRAM नहीं है।

**समाधान:**

#### विकल्प 1: CPU वेरिएंट का उपयोग करें (अनुशंसित)
```python
# In your notebook, update the CATALOG to use CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

#### विकल्प 2: GPU पर छोटे मॉडल का उपयोग करें
```python
# Use only the smallest model
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['general','code','summarize','classification'],'priority':1},
}
```

#### विकल्प 3: GPU मेमोरी खाली करें
```bash
# Close other GPU-intensive applications
# Check GPU memory usage
nvidia-smi

# Restart Foundry Local service
foundry server stop
foundry server start
```

#### विकल्प 4: GPU मेमोरी बढ़ाएँ (यदि संभव हो)
- ब्राउज़र टैब, वीडियो एडिटर या अन्य GPU ऐप बंद करें
- Windows के विज़ुअल प्रभाव कम करें
- यदि आपके पास एकीकृत और समर्पित GPU दोनों हैं, तो समर्पित GPU का उपयोग करें

---

### 🔴 APIConnectionError: कनेक्शन त्रुटि

**त्रुटि संदेश:**
```
APIConnectionError: Connection error
[Retry 1/2] Setup failed for 'phi-4-mini': APIConnectionError: Connection error.
```

**मूल कारण:** Foundry Local सेवा चल नहीं रही है या उस तक पहुँचा नहीं जा सकता।

**समाधान:**

#### चरण 1: सेवा की स्थिति जाँचें
```bash
foundry server status
```

#### चरण 2: सेवा रुकी हुई हो, तो उसे शुरू करें
```bash
foundry server start
```

#### चरण 3: एंडपॉइंट की पुष्टि करें
```bash
# Check what port the service is using
foundry server status

# Test with curl (adjust port if different)
curl http://localhost:<port>/health
curl http://localhost:<port>/health
```

#### चरण 4: आवश्यक मॉडल लोड करें
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### चरण 5: नोटबुक कर्नेल पुनः प्रारंभ करें
सेवा शुरू करने और मॉडल लोड करने के बाद, नोटबुक कर्नेल पुनः प्रारंभ करें और सभी सेल फिर से चलाएँ।

---

### 🔴 कैटलॉग में मॉडल नहीं मिला

**त्रुटि संदेश:**
```
ValueError: Model phi-3.5-mini not found in the catalog.
[ERROR] Model 'phi-4-mini' not found in the catalog
```

**मूल कारण:** मॉडल Foundry Local में डाउनलोड या लोड नहीं किया गया है।

**समाधान:**

#### विकल्प 1: मॉडल डाउनलोड करके लोड करें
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

#### विकल्प 2: ऑटो-चयन मोड का उपयोग करें
अपने CATALOG को आधार मॉडल नामों का उपयोग करने के लिए अपडेट करें (के बिना `-cpu` प्रत्यय):

```python
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

Foundry Local SDK अपने-आप सबसे उपयुक्त वेरिएंट चुनेगा (CPU, GPU या NPU) आपके हार्डवेयर के लिए।

---

### 🔴 HttpResponseError: 500 - मॉडल लोड करने में विफल

**त्रुटि संदेश:**
```
HttpResponseError: 500 - Failed loading model
```

**मूल कारण:** मॉडल फ़ाइल दूषित है या हार्डवेयर के साथ संगत नहीं है।

**समाधान:**

#### मॉडल फिर से डाउनलोड करें
```bash
# Remove corrupted model
foundry cache remove phi-3.5-mini

# Download fresh copy
foundry model download phi-3.5-mini
```

#### अलग वेरिएंट का उपयोग करें
```bash
# Try CPU variant instead
foundry run phi-3.5-mini
```

---

### 🔴 ImportError: कोई मॉड्यूल नहीं मिला

**त्रुटि संदेश:**
```
ModuleNotFoundError: No module named 'foundry_local_sdk'
```

**मूल कारण:** foundry-local-sdk पैकेज इंस्टॉल नहीं है।

**समाधान:**

```bash
# Install SDK
pip install foundry-local-sdk==2.5.0

# Verify installation
pip show foundry-local-sdk
python -c "from foundry_local_sdk import Configuration, FoundryLocalManager; print('SDK OK')"
```

---

### � पहला अनुरोध धीमा

**लक्षण:** पहला कम्प्लीशन 30+ सेकंड लेता है, जबकि बाद के अनुरोध तेज़ होते हैं।

**मूल कारण:** यह सामान्य व्यवहार है - पहले अनुरोध पर सेवा मॉडल को मेमोरी में लोड करती है।

**समाधान:**

#### मॉडल पहले से लोड करें
```bash
# Download models you'll use before running notebooks
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the models you need
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

#### सेवा चालू रखें
```bash
# Start service manually and leave it running
foundry server start
```

---

## सत्र 04 की विशिष्ट समस्याएँ

### गलत पोर्ट कॉन्फ़िगरेशन

**समस्या:** नोटबुक पुराना या गलत एंडपॉइंट इस्तेमाल कर रही है।

**समाधान:**

1. जाँचें कि Foundry Local कौन-सा एंडपॉइंट इस्तेमाल कर रहा है:
```bash
foundry server status
# Use the URL shown in the status output.
```

2. नोटबुक में सेल 10 अपडेट करें:
```python
ENDPOINT = os.getenv('FOUNDRY_LOCAL_ENDPOINT', 'http://localhost:<port>/v1')
# Replace <port> with your actual port
```

3. कर्नेल पुनः प्रारंभ करें और सेल 6, 8, 10, 12, 16, 20, 22 फिर से चलाएँ

---

### गलत मॉडल चयन

**समस्या:** नोटबुक में qwen2.5-1.5b के बजाय gpt-oss-20b या qwen2.5-7b दिख रहा है

**समाधान:**

1. नोटबुक कर्नेल पुनः प्रारंभ करें (इससे पुरानी वेरिएबल स्थिति साफ़ हो जाती है)
2. सेल 10 फिर से चलाएँ (मॉडल उपनाम सेट करें)
3. सेल 12 फिर से चलाएँ (कॉन्फ़िगरेशन प्रदर्शित करें)
4. **पुष्टि करें:** सेल 12 में यह दिखना चाहिए `LLM Model: qwen2.5-1.5b`

---

### नैदानिक सेल विफल होता है

**समस्या:** सेल 16 में "❌ Foundry Local सेवा नहीं मिली" दिखता है!"

**समाधान:**

1. पुष्टि करें कि सेवा चल रही है:
```bash
foundry server status
```

2. एंडपॉइंट को मैन्युअल रूप से जाँचें:
```bash
curl http://localhost:<port>/v1/models
```

3. यदि curl काम करता है, लेकिन नोटबुक नहीं:
   - नोटबुक कर्नेल पुनः प्रारंभ करें
   - सेल क्रम से फिर चलाएँ: 6, 8, 10, 12, 14, 16

4. यदि curl विफल होता है:
   - सेवा शुरू करें: `foundry server start`
   - मॉडल लोड करें: `foundry run phi-4-mini` और `foundry run qwen2.5-1.5b`

---

### प्री-फ़्लाइट जाँच विफल होती है

**समस्या:** नैदानिक जाँच सफल होने के बावजूद सेल 20 में कनेक्शन त्रुटियाँ दिखती हैं

**समाधान:**

1. जाँचें कि मॉडल लोड हैं:
```bash
foundry model list
# Should show phi-4-mini and qwen2.5-1.5b
```

2. यदि मॉडल मौजूद नहीं हैं:
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

3. मॉडल लोड होने के बाद सेल 20 फिर से चलाएँ

---

### तुलना में None मान आते हैं

**समस्या:** सेल 22 पूरा होता है, लेकिन विलंबता None दिखाता है

**समाधान:**

1. पहले पुष्टि करें कि प्री-फ़्लाइट जाँच सफल हुई थी (सेल 20)
2. सेल 22 फिर से चलाएँ - पहले अनुरोध पर मॉडल को वार्म अप होने की आवश्यकता हो सकती है
3. पुष्टि करें कि दोनों मॉडल लोड हैं: `foundry model list`

---

## सत्र 05 की विशिष्ट समस्याएँ

### एजेंट गलत मॉडल का उपयोग कर रहा है

**समस्या:** एजेंट अपेक्षित मॉडल का उपयोग नहीं कर रहा है

**समाधान:**

कॉन्फ़िगरेशन की पुष्टि करें:
```python
# Check which models are assigned
print(f"Researcher: {researcher.model_id}")
print(f"Editor: {editor.model_id}")
```

यदि मॉडल गलत हैं, तो कर्नेल पुनः प्रारंभ करें।

---

### मेमोरी संदर्भ ओवरफ़्लो

**समस्या:** समय के साथ एजेंट के जवाबों की गुणवत्ता घटती जाती है

**समाधान:** यह पहले से ही स्वचालित रूप से संभाला जाता है - एजेंट मेमोरी में केवल पिछले 6 संदेश रखते हैं।

---

## सत्र 06 की विशिष्ट समस्याएँ

### CPU बनाम GPU मॉडल का भ्रम

**समस्या:** डिफ़ॉल्ट कॉन्फ़िगरेशन का उपयोग करते समय CUDA त्रुटियाँ आ रही हैं

**समाधान:** अब डिफ़ॉल्ट कॉन्फ़िगरेशन CPU मॉडल का उपयोग करता है। यदि आपको CUDA त्रुटियाँ दिखें:

1. पुष्टि करें कि आप डिफ़ॉल्ट CPU कैटलॉग का उपयोग कर रहे हैं:
```python
# Cell should show CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

2. कर्नेल पुनः प्रारंभ करें और सभी सेल फिर से चलाएँ

---

### इरादे का पता लगाना काम नहीं कर रहा

**समस्या:** प्रॉम्प्ट गलत मॉडल को भेजे जा रहे हैं

**समाधान:**

इरादे का पता लगाने की जाँच करें:
```python
# Run the intent detection test cell
for prompt in test_prompts:
    intent = detect_intent(prompt)
    print(f"{prompt[:50]}... → {intent}")
```

यदि पैटर्न में बदलाव आवश्यक हो, तो RULES अपडेट करें।

---

## हार्डवेयर-विशिष्ट समस्याएँ

### NVIDIA GPU

**GPU की स्थिति जाँचें:**
```bash
nvidia-smi
```

**आम समस्याएँ:**
- **ड्राइवर पुराना है**: NVIDIA ड्राइवर अपडेट करें
- **CUDA संस्करण मेल नहीं खाता**: Foundry Local फिर से इंस्टॉल करें
- **GPU मेमोरी बिखरी हुई है**: सिस्टम पुनः प्रारंभ करें

### Qualcomm NPU

**NPU की स्थिति जाँचें:**
```bash
foundry device info
```

**आम समस्याएँ:**
- **NPU ड्राइवर इंस्टॉल नहीं हैं**: Qualcomm NPU ड्राइवर इंस्टॉल करें
- **NPU वेरिएंट उपलब्ध नहीं है**: CPU वेरिएंट का उपयोग करें
- **Windows संस्करण बहुत पुराना है**: नवीनतम Windows 11 पर अपडेट करें

### केवल CPU वाले सिस्टम

**अनुशंसित मॉडल:**
```python
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','general'],'priority':2},
}
```

**प्रदर्शन संबंधी सुझाव:**
- सबसे छोटे मॉडल का उपयोग करें
- कम करें max_tokens
- पहले अनुरोध के लिए अधिक समय दें

---

## नैदानिक कमांड

### सब कुछ जाँचें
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

### Python में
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

## सहायता प्राप्त करना

### 1. लॉग जाँचें
```bash
# Windows
foundry server logs

# Or check Windows Event Viewer
# Application Logs -> Microsoft-FoundryLocal
```

### 2. GitHub समस्याएँ
- मौजूदा समस्याएँ खोजें: https://github.com/microsoft/Foundry-Local/issues
- इन जानकारियों के साथ नई समस्या दर्ज करें:
  - त्रुटि संदेश (पूरा टेक्स्ट)
  - का आउटपुट `foundry server status`
  - का आउटपुट `foundry --version`
  - GPU/NPU जानकारी (nvidia-smi आदि।)
  - समस्या दोहराने के चरण

### 3. दस्तावेज़ीकरण
- **मुख्य रिपॉज़िटरी**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **CLI संदर्भ**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **समस्या निवारण**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-troubleshooting.md

---

## त्वरित समाधान की जाँच-सूची

जब कुछ गड़बड़ हो, तो ये उपाय क्रम से आज़माएँ:

- [ ] जाँचें कि सेवा चल रही है: `foundry server status`
- [ ] सेवा पुनः प्रारंभ करें: `foundry server stop && foundry server start`
- [ ] पुष्टि करें कि मॉडल मौजूद है: `foundry model list | grep phi-4-mini`
- [ ] आवश्यक मॉडल लोड करें: `foundry run phi-4-mini`
- [ ] GPU मेमोरी जाँचें: `nvidia-smi` (यदि NVIDIA हो)
- [ ] CPU-सक्षम आधार उपनाम का उपयोग करें, जैसे `qwen3-0.6b`; वेरिएंट चुनने का काम कैटलॉग पर छोड़ें
- [ ] नोटबुक कर्नेल पुनः प्रारंभ करें
- [ ] नोटबुक के आउटपुट साफ़ करें और सभी सेल फिर से चलाएँ
- [ ] SDK फिर से इंस्टॉल करें: `pip install --upgrade --force-reinstall foundry-local-sdk==2.5.0`
- [ ] सिस्टम रीबूट करें (अंतिम उपाय)

---

## रोकथाम के सुझाव

### सर्वोत्तम तरीके

1. **हमेशा पहले सेवा की जाँच करें:**
   ```bash
   foundry server status
   ```

2. **डिफ़ॉल्ट रूप से CPU वेरिएंट का उपयोग करें:**
   ```python
   CATALOG = {
       'qwen3-0.6b': {...},
       'qwen2.5-0.5b': {...},
   }
   ```

3. **नोटबुक चलाने से पहले मॉडल लोड करें:**
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-1.5b
   ```

4. **सेवा चालू रखें:**
   - सेवा बंद न करें/अनावश्यक रूप से सेवा शुरू न करें
   - सत्रों के बीच इसे पृष्ठभूमि में चलने दें

5. **संसाधनों पर नज़र रखें:**
   - चलाने से पहले GPU मेमोरी जाँचें
   - अनावश्यक GPU ऐप बंद करें
   - Task Manager का उपयोग करें / nvidia-smi

6. **नियमित रूप से अपडेट करें:**
   ```bash
   winget upgrade Microsoft.FoundryLocal
   pip install --upgrade foundry-local-sdk==2.5.0
   ```

---

**अंतिम अपडेट:** 8 अक्टूबर, 2025

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->