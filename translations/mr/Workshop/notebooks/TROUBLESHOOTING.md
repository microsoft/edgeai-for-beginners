# कार्यशाळेतील नोटबुक्स - समस्यानिवारण मार्गदर्शक

## अनुक्रमणिका

- [सामान्य समस्या आणि उपाय](#common-issues-and-solutions)
- [सत्र 04 मधील विशिष्ट समस्या](#session-04-specific-issues)
- [सत्र 05 मधील विशिष्ट समस्या](#session-05-specific-issues)
- [सत्र 06 मधील विशिष्ट समस्या](#session-06-specific-issues)
- [हार्डवेअर-विशिष्ट समस्या](#hardware-specific-issues)
- [निदान आदेश](#diagnostic-commands)
- [मदत मिळवा](#getting-help)

---

## सामान्य समस्या आणि उपाय

### 🔴 CUDA मेमरी संपली

**त्रुटी संदेश:**
```
CUDA failure 2: out of memory
```

**मूळ कारण:** मॉडेल लोड करण्यासाठी GPU मध्ये पुरेशी VRAM नाही.

**उपाय:**

#### पर्याय 1: CPU प्रकार वापरा (शिफारस केलेले)
```python
# In your notebook, update the CATALOG to use CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

#### पर्याय 2: GPU वर लहान मॉडेल्स वापरा
```python
# Use only the smallest model
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['general','code','summarize','classification'],'priority':1},
}
```

#### पर्याय 3: GPU मेमरी मोकळी करा
```bash
# Close other GPU-intensive applications
# Check GPU memory usage
nvidia-smi

# Restart Foundry Local service
foundry server stop
foundry server start
```

#### पर्याय 4: GPU मेमरी वाढवा (शक्य असल्यास)
- ब्राउझर टॅब, व्हिडिओ एडिटर किंवा इतर GPU अॅप्स बंद करा
- Windows चे दृश्य परिणाम कमी करा
- एकात्मिक आणि स्वतंत्र GPU दोन्ही असल्यास स्वतंत्र GPU वापरा

---

### 🔴 APIConnectionError: कनेक्शन त्रुटी

**त्रुटी संदेश:**
```
APIConnectionError: Connection error
[Retry 1/2] Setup failed for 'phi-4-mini': APIConnectionError: Connection error.
```

**मूळ कारण:** Foundry Local सेवा चालू नाही किंवा उपलब्ध नाही.

**उपाय:**

#### पायरी 1: सेवेची स्थिती तपासा
```bash
foundry server status
```

#### पायरी 2: सेवा बंद असल्यास सुरू करा
```bash
foundry server start
```

#### पायरी 3: एंडपॉइंटची पडताळणी करा
```bash
# Check what port the service is using
foundry server status

# Test with curl (adjust port if different)
curl http://localhost:<port>/health
curl http://localhost:<port>/health
```

#### पायरी 4: आवश्यक मॉडेल्स लोड करा
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### पायरी 5: नोटबुक कर्नल रीस्टार्ट करा
सेवा सुरू केल्यानंतर आणि मॉडेल्स लोड केल्यानंतर, नोटबुक कर्नल रीस्टार्ट करा आणि सर्व सेल पुन्हा चालवा.

---

### 🔴 कॅटलॉगमध्ये मॉडेल सापडले नाही

**त्रुटी संदेश:**
```
ValueError: Model phi-3.5-mini not found in the catalog.
[ERROR] Model 'phi-4-mini' not found in the catalog
```

**मूळ कारण:** मॉडेल डाउनलोड केलेले नाही किंवा Foundry Local मध्ये लोड केलेले नाही.

**उपाय:**

#### पर्याय 1: मॉडेल्स डाउनलोड करून लोड करा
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

#### पर्याय 2: स्वयंचलित निवड मोड वापरा
मूळ मॉडेल नावे वापरण्यासाठी तुमचे CATALOG अद्यतनित करा (विना `-cpu` प्रत्यय):

```python
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

Foundry Local SDK आपोआप सर्वोत्तम प्रकार निवडेल (CPU, GPU किंवा NPU) तुमच्या हार्डवेअरसाठी.

---

### 🔴 HttpResponseError: 500 - मॉडेल लोड करणे अयशस्वी

**त्रुटी संदेश:**
```
HttpResponseError: 500 - Failed loading model
```

**मूळ कारण:** मॉडेल फाइल खराब झाली आहे किंवा हार्डवेअरशी सुसंगत नाही.

**उपाय:**

#### मॉडेल पुन्हा डाउनलोड करा
```bash
# Remove corrupted model
foundry cache remove phi-3.5-mini

# Download fresh copy
foundry model download phi-3.5-mini
```

#### वेगळा प्रकार वापरा
```bash
# Try CPU variant instead
foundry run phi-3.5-mini
```

---

### 🔴 ImportError: मॉड्यूल सापडले नाही

**त्रुटी संदेश:**
```
ModuleNotFoundError: No module named 'foundry_local_sdk'
```

**मूळ कारण:** foundry-local-sdk पॅकेज स्थापित केलेले नाही.

**उपाय:**

```bash
# Install SDK
pip install foundry-local-sdk==2.5.0

# Verify installation
pip show foundry-local-sdk
python -c "from foundry_local_sdk import Configuration, FoundryLocalManager; print('SDK OK')"
```

---

### 🔴 पहिली विनंती संथ

**लक्षण:** पहिली विनंती पूर्ण होण्यास 30+ सेकंद लागतात; त्यानंतरच्या विनंत्या जलद असतात.

**मूळ कारण:** हे सामान्य आहे - पहिल्या विनंतीवर सेवा मॉडेल मेमरीमध्ये लोड करत असते.

**उपाय:**

#### मॉडेल्स आधीच लोड करा
```bash
# Download models you'll use before running notebooks
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the models you need
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

#### सेवा चालू ठेवा
```bash
# Start service manually and leave it running
foundry server start
```

---

## सत्र 04 मधील विशिष्ट समस्या

### चुकीचे पोर्ट कॉन्फिगरेशन

**समस्या:** नोटबुक कालबाह्य किंवा चुकीचा एंडपॉइंट वापरत आहे.

**उपाय:**

1. Foundry Local कोणता एंडपॉइंट वापरत आहे ते तपासा:
```bash
foundry server status
# Use the URL shown in the status output.
```

2. नोटबुकमधील Cell 10 अद्यतनित करा:
```python
ENDPOINT = os.getenv('FOUNDRY_LOCAL_ENDPOINT', 'http://localhost:<port>/v1')
# Replace <port> with your actual port
```

3. कर्नल रीस्टार्ट करा आणि सेल 6, 8, 10, 12, 16, 20, 22 पुन्हा चालवा

---

### चुकीचे मॉडेल निवडले

**समस्या:** नोटबुकमध्ये qwen2.5-1.5b ऐवजी gpt-oss-20b किंवा qwen2.5-7b दिसत आहे

**उपाय:**

1. नोटबुक कर्नल रीस्टार्ट करा (जुनी व्हेरिएबल स्थिती साफ होते)
2. Cell 10 पुन्हा चालवा (मॉडेल उपनावे सेट करा)
3. Cell 12 पुन्हा चालवा (कॉन्फिगरेशन दाखवा)
4. **पडताळा:** Cell 12 मध्ये हे दिसले पाहिजे `LLM Model: qwen2.5-1.5b`

---

### निदान सेल अयशस्वी

**समस्या:** Cell 16 मध्ये "❌ Foundry Local सेवा सापडली नाही असे दिसते!"

**उपाय:**

1. सेवा सुरू आहे याची खात्री करा:
```bash
foundry server status
```

2. एंडपॉइंटची स्वतः चाचणी करा:
```bash
curl http://localhost:<port>/v1/models
```

3. curl चालत असेल, पण नोटबुक चालत नसेल तर:
   - नोटबुक कर्नल रीस्टार्ट करा
   - सेल क्रमाने पुन्हा चालवा: 6, 8, 10, 12, 14, 16

4. curl अयशस्वी होत असेल तर:
   - सेवा सुरू करा: `foundry server start`
   - मॉडेल्स लोड करा: `foundry run phi-4-mini` आणि `foundry run qwen2.5-1.5b`

---

### पूर्वतयारी तपासणी अयशस्वी

**समस्या:** निदान यशस्वी झाले असले, तरी Cell 20 मध्ये कनेक्शन त्रुटी दिसतात

**उपाय:**

1. मॉडेल्स लोड झाले आहेत का ते तपासा:
```bash
foundry model list
# Should show phi-4-mini and qwen2.5-1.5b
```

2. मॉडेल्स नसल्यास:
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

3. मॉडेल्स लोड झाल्यावर Cell 20 पुन्हा चालवा

---

### तुलना करताना None मूल्ये दिसतात

**समस्या:** Cell 22 पूर्ण होते, पण विलंब None म्हणून दिसतो

**उपाय:**

1. आधी पूर्वतयारी तपासणी यशस्वी झाल्याची खात्री करा (Cell 20)
2. Cell 22 पुन्हा चालवा - पहिल्या विनंतीवर मॉडेल्सना वॉर्म-अपची गरज असू शकते
3. दोन्ही मॉडेल्स लोड झाले आहेत का ते तपासा: `foundry model list`

---

## सत्र 05 मधील विशिष्ट समस्या

### एजंट चुकीचे मॉडेल वापरत आहे

**समस्या:** एजंट अपेक्षित मॉडेल वापरत नाही

**उपाय:**

कॉन्फिगरेशनची पडताळणी करा:
```python
# Check which models are assigned
print(f"Researcher: {researcher.model_id}")
print(f"Editor: {editor.model_id}")
```

मॉडेल्स चुकीचे असल्यास कर्नल रीस्टार्ट करा.

---

### मेमरी संदर्भाची मर्यादा ओलांडली

**समस्या:** कालांतराने एजंटची उत्तरे खालावत जातात

**उपाय:** हे आधीच स्वयंचलितपणे हाताळले जाते - एजंट मेमरीमध्ये फक्त शेवटचे 6 संदेश ठेवतात.

---

## सत्र 06 मधील विशिष्ट समस्या

### CPU आणि GPU मॉडेलमधील गोंधळ

**समस्या:** डीफॉल्ट कॉन्फिगरेशन वापरताना CUDA त्रुटी येतात

**उपाय:** डीफॉल्ट कॉन्फिगरेशन आता CPU मॉडेल्स वापरते. CUDA त्रुटी दिसल्यास:

1. तुम्ही डीफॉल्ट CPU कॅटलॉग वापरत असल्याची खात्री करा:
```python
# Cell should show CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

2. कर्नल रीस्टार्ट करा आणि सर्व सेल पुन्हा चालवा

---

### उद्देश ओळखणे कार्य करत नाही

**समस्या:** प्रॉम्प्ट चुकीच्या मॉडेल्सकडे पाठवले जात आहेत

**उपाय:**

उद्देश ओळखण्याची चाचणी करा:
```python
# Run the intent detection test cell
for prompt in test_prompts:
    intent = detect_intent(prompt)
    print(f"{prompt[:50]}... → {intent}")
```

नमुन्यांमध्ये बदल आवश्यक असल्यास RULES अद्यतनित करा.

---

## हार्डवेअर-विशिष्ट समस्या

### NVIDIA GPU

**GPU स्थिती तपासा:**
```bash
nvidia-smi
```

**सामान्य समस्या:**
- **ड्रायव्हर कालबाह्य आहे**: NVIDIA ड्रायव्हर्स अद्यतनित करा
- **CUDA आवृत्ती जुळत नाही**: Foundry Local पुन्हा स्थापित करा
- **GPU मेमरीचे तुकडे झाले आहेत**: सिस्टम रीस्टार्ट करा

### Qualcomm NPU

**NPU स्थिती तपासा:**
```bash
foundry device info
```

**सामान्य समस्या:**
- **NPU ड्रायव्हर्स स्थापित केलेले नाहीत**: Qualcomm NPU ड्रायव्हर्स स्थापित करा
- **NPU प्रकार उपलब्ध नाही**: CPU प्रकार वापरा
- **Windows ची आवृत्ती खूप जुनी आहे**: नवीनतम Windows 11 वर अद्यतनित करा

### फक्त CPU असलेल्या सिस्टम्स

**शिफारस केलेली मॉडेल्स:**
```python
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','general'],'priority':2},
}
```

**कार्यक्षमता सुधारण्याच्या टिपा:**
- सर्वात लहान मॉडेल्स वापरा
- कमी करा max_tokens
- पहिल्या विनंतीसाठी अधिक वेळ द्या

---

## निदान आदेश

### सर्वकाही तपासा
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

### Python मध्ये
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

## मदत मिळवा

### 1. लॉग तपासा
```bash
# Windows
foundry server logs

# Or check Windows Event Viewer
# Application Logs -> Microsoft-FoundryLocal
```

### 2. GitHub वरील समस्या
- अस्तित्वात असलेल्या समस्या शोधा: https://github.com/microsoft/Foundry-Local/issues
- खालील माहितीसह नवीन समस्या नोंदवा:
  - त्रुटी संदेश (संपूर्ण मजकूर)
  - चे आउटपुट `foundry server status`
  - चे आउटपुट `foundry --version`
  - GPU/NPU ची माहिती (nvidia-smi इत्यादी.)
  - पुनरुत्पादनाच्या पायऱ्या

### 3. दस्तऐवजीकरण
- **मुख्य रिपॉझिटरी**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **CLI संदर्भ**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **समस्यानिवारण**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-troubleshooting.md

---

## जलद निराकरणांची तपासणीसूची

काही बिघडल्यास, हे क्रमाने करून पाहा:

- [ ] सेवा सुरू आहे का ते तपासा: `foundry server status`
- [ ] सेवा रीस्टार्ट करा: `foundry server stop && foundry server start`
- [ ] मॉडेल अस्तित्वात आहे का ते तपासा: `foundry model list | grep phi-4-mini`
- [ ] आवश्यक मॉडेल्स लोड करा: `foundry run phi-4-mini`
- [ ] GPU मेमरी तपासा: `nvidia-smi` (NVIDIA असल्यास)
- [ ] यासारखे CPU-सक्षम बेस उपनाव वापरा `qwen3-0.6b`; प्रकार निवडण्याचे काम कॅटलॉगवर सोडा
- [ ] नोटबुक कर्नल रीस्टार्ट करा
- [ ] नोटबुकचे आउटपुट साफ करा आणि सर्व सेल पुन्हा चालवा
- [ ] SDK पुन्हा स्थापित करा: `pip install --upgrade --force-reinstall foundry-local-sdk==2.5.0`
- [ ] सिस्टम रीबूट करा (शेवटचा उपाय)

---

## प्रतिबंधात्मक टिपा

### सर्वोत्तम पद्धती

1. **नेहमी आधी सेवा तपासा:**
   ```bash
   foundry server status
   ```

2. **डीफॉल्ट म्हणून CPU प्रकार वापरा:**
   ```python
   CATALOG = {
       'qwen3-0.6b': {...},
       'qwen2.5-0.5b': {...},
   }
   ```

3. **नोटबुक चालवण्यापूर्वी मॉडेल्स लोड करा:**
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-1.5b
   ```

4. **सेवा चालू ठेवा:**
   - अनावश्यकपणे सेवा बंद करू नका/आणि सुरू करू नका
   - सत्रांदरम्यान ती पार्श्वभूमीत चालू राहू द्या

5. **संसाधनांवर लक्ष ठेवा:**
   - चालवण्यापूर्वी GPU मेमरी तपासा
   - अनावश्यक GPU अॅप्लिकेशन्स बंद करा
   - Task Manager वापरा / nvidia-smi

6. **नियमितपणे अद्यतनित करा:**
   ```bash
   winget upgrade Microsoft.FoundryLocal
   pip install --upgrade foundry-local-sdk==2.5.0
   ```

---

**शेवटचे अद्यतन:** 8 ऑक्टोबर, 2025

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->