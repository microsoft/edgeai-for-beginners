# वर्कशॉप नोटबुक - त्वरित प्रारंभ मार्गदर्शिका

## विषय-सूची

- [पूर्वापेक्षाएँ](#prerequisites)
- [प्रारंभिक सेटअप](#initial-setup)
- [सत्र 04: मॉडल तुलना](#session-04-model-comparison)
- [सत्र 05: मल्टी-एजेंट ऑर्केस्ट्रेटर](#session-05-multi-agent-orchestrator)
- [सत्र 06: इंटेंट-आधारित मॉडल रूटिंग](#session-06-intent-based-model-routing)
- [पर्यावरण चर](#environment-variables)
- [सामान्य कमांड](#common-commands)

---

## पूर्वापेक्षाएँ

### 1. Foundry Local इंस्टॉल करें

**Windows:**
```bash
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**इंस्टॉलेशन सत्यापित करें:**
```bash
foundry --version
```

### 2. Python डिपेंडेंसी इंस्टॉल करें

```bash
cd Workshop
pip install -r requirements.txt
```

या इन्हें अलग-अलग इंस्टॉल करें:
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0" numpy requests
```

---

## प्रारंभिक सेटअप

### Foundry Local सेवा शुरू करें

**किसी भी नोटबुक को चलाने से पहले यह आवश्यक है:**

```bash
# Start the service
foundry server start

# Verify it's running
foundry server status
```

अपेक्षित आउटपुट:
```
✅ Service started successfully
Endpoint: http://localhost:<port>
```

### मॉडल डाउनलोड करें और लोड करें

नोटबुक में डिफ़ॉल्ट रूप से ये मॉडल इस्तेमाल होते हैं:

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

### सेटअप सत्यापित करें

```bash
# List loaded models
foundry model list

# Check service health
curl http://localhost:<port>/v1/models
```

---

## सत्र 04: मॉडल तुलना

### उद्देश्य
छोटे भाषा मॉडलों (SLM) और बड़े भाषा मॉडलों (LLM).

### त्वरित सेटअप

```bash
# Start service (if not already running)
foundry server start

# Load required models
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

### नोटबुक चलाना

1. **खोलें** `session04_model_compare.ipynb` VS Code या Jupyter में
2. **कर्नेल रीस्टार्ट करें** (Kernel → Restart Kernel)
3. **सभी सेल चलाएँ** क्रम से

### मुख्य कॉन्फ़िगरेशन

**डिफ़ॉल्ट मॉडल:**
- **SLM:** `phi-4-mini` (~4GB RAM, तेज़)
- **LLM:** `qwen2.5-1.5b` (~3GB RAM, मेमोरी के लिए अनुकूलित)

**पर्यावरण चर (वैकल्पिक):**
```python
import os
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'
```

### अपेक्षित आउटपुट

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

### अनुकूलन

**अलग-अलग मॉडल इस्तेमाल करें:**
```python
os.environ['SLM_ALIAS'] = 'phi-3.5-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
```

**कस्टम प्रॉम्प्ट:**
```python
os.environ['COMPARE_PROMPT'] = 'Explain quantum computing in simple terms'
```

### सत्यापन चेकलिस्ट

- [ ] सेल 12 में सही मॉडल दिखते हैं (phi-4-mini, qwen2.5-1.5b)
- [ ] सेल 12 में सही एंडपॉइंट दिखता है (पोर्ट <port>)
- [ ] सेल 16 की डायग्नोस्टिक जाँच सफल होती है (✅ सेवा चल रही है)
- [ ] सेल 20 की प्री-फ़्लाइट जाँच सफल होती है (दोनों मॉडल ठीक हैं)
- [ ] सेल 22 की तुलना लेटेंसी मानों के साथ पूरी होती है
- [ ] सेल 24 का सत्यापन दिखाता है 🎉 सभी जाँचें सफल रहीं!

### समय का अनुमान
- **पहली बार चलाने पर:** 5-10 मिनट (मॉडल डाउनलोड करने सहित)
- **बाद के रन:** 1-2 मिनट

---

## सत्र 05: मल्टी-एजेंट ऑर्केस्ट्रेटर

### उद्देश्य
Foundry Local SDK का उपयोग करके मल्टी-एजेंट सहयोग दिखाएँ - एजेंट मिलकर बेहतर आउटपुट तैयार करते हैं।

### त्वरित सेटअप

```bash
# Start service
foundry server start

# Load models
foundry run phi-4-mini  # Primary model
foundry run qwen2.5-7b  # Optional: higher quality editor
```

### नोटबुक चलाना

1. **खोलें** `session05_agents_orchestrator.ipynb`
2. **कर्नेल रीस्टार्ट करें**
3. **सभी सेल चलाएँ** क्रम से

### मुख्य कॉन्फ़िगरेशन

**डिफ़ॉल्ट सेटअप (दोनों एजेंटों के लिए एक ही मॉडल):**
```python
PRIMARY_ALIAS = 'phi-4-mini'
EDITOR_ALIAS = 'phi-4-mini'  # Uses same model
```

**उन्नत सेटअप (अलग-अलग मॉडल):**
```python
import os
os.environ['AGENT_MODEL_PRIMARY'] = 'phi-4-mini'     # Fast for research
os.environ['AGENT_MODEL_EDITOR'] = 'qwen2.5-7b'      # High quality for editing
```

### आर्किटेक्चर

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

### अपेक्षित आउटपुट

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

### विस्तार

**और एजेंट जोड़ें:**
```python
critic = Agent(
    name='Critic',
    system='Review content for accuracy',
    client=client,
    model_id=model_id
)
```

**बैच परीक्षण:**
```python
test_questions = [
    "What are benefits of local AI?",
    "How does RAG improve accuracy?",
]

for q in test_questions:
    result = pipeline(q, verbose=False)
    print(result['final'])
```

### समय का अनुमान
- **पहली बार चलाने पर:** 3-5 मिनट
- **बाद के रन:** प्रति प्रश्न 1-2 मिनट

---

## सत्र 06: इंटेंट-आधारित मॉडल रूटिंग

### उद्देश्य
पहचाने गए इंटेंट के आधार पर प्रॉम्प्ट को विशेषज्ञ मॉडल तक बुद्धिमानी से रूट करें।

### त्वरित सेटअप

```bash
# Start service
foundry server start

# Load all routing models (CPU variants recommended)
foundry run qwen3-0.6b
foundry run phi-4-mini
foundry run phi-3.5-mini
```

**ध्यान दें:** अधिकतम अनुकूलता के लिए सत्र 06 में डिफ़ॉल्ट रूप से CPU मॉडल इस्तेमाल होते हैं।

### नोटबुक चलाना

1. **खोलें** `session06_models_router.ipynb`
2. **कर्नेल रीस्टार्ट करें**
3. **सभी सेल चलाएँ** क्रम से

### मुख्य कॉन्फ़िगरेशन

**डिफ़ॉल्ट कैटलॉग (CPU मॉडल):**
```python
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

**विकल्प (GPU मॉडल):**
```python
# Uncomment GPU catalog in Cell #6 if you have sufficient VRAM (8GB+)
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

### इंटेंट पहचान

राउटर इंटेंट पहचानने के लिए regex पैटर्न इस्तेमाल करता है:

| इंटेंट | पैटर्न के उदाहरण | रूट किया जाता है |
|--------|-----------------|-----------|
| `code` | "refactor", "implement function" | phi-3.5-mini |
| `classification` | "categorize", "classify this" | qwen2.5-0.5b |
| `summarize` | "summarize", "tl;dr" | qwen3-0.6b |
| `general` | अन्य सभी | qwen3-0.6b |

### अपेक्षित आउटपुट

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

### अनुकूलन

**कस्टम इंटेंट जोड़ें:**
```python
import re

# Add to RULES
RULES.append((re.compile('translate|翻译', re.I), 'translation'))

# Add capability to catalog
CATALOG['qwen3-0.6b']['capabilities'].append('translation')
```

**टोकन ट्रैकिंग सक्षम करें:**
```python
import os
os.environ['SHOW_USAGE'] = '1'
```

### GPU मॉडल पर स्विच करना

यदि आपके पास 8GB+ VRAM है:

1. में **सेल #6**, CPU कैटलॉग को टिप्पणी करके निष्क्रिय करें
2. GPU कैटलॉग से टिप्पणी हटाएँ
3. GPU मॉडल लोड करें:
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-0.5b
   foundry run phi-3.5-mini
   ```
4. कर्नेल रीस्टार्ट करें और नोटबुक दोबारा चलाएँ

### समय का अनुमान
- **पहली बार चलाने पर:** 5-10 मिनट (मॉडल लोड होने में)
- **बाद के रन:** प्रति परीक्षण 30-60 सेकंड

---

## पर्यावरण चर

### वैश्विक कॉन्फ़िगरेशन

Jupyter शुरू करने से पहले सेट करें/VS Code:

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

### नोटबुक के भीतर कॉन्फ़िगरेशन

किसी भी नोटबुक की शुरुआत में सेट करें:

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

## सामान्य कमांड

### सेवा प्रबंधन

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

### मॉडल प्रबंधन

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

### एंडपॉइंट का परीक्षण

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

### डायग्नोस्टिक कमांड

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

## सर्वोत्तम प्रक्रियाएँ

### कोई भी नोटबुक शुरू करने से पहले

1. **जाँचें कि सेवा चल रही है:**
   ```bash
   foundry server status
   ```

2. **सत्यापित करें कि मॉडल लोड हैं:**
   ```bash
   foundry model list
   ```

3. **नोटबुक कर्नेल रीस्टार्ट करें** दोबारा चलाने पर

4. **सभी आउटपुट साफ़ करें** एक साफ़ रन के लिए

### संसाधन प्रबंधन

1. **डिफ़ॉल्ट रूप से CPU मॉडल इस्तेमाल करें** अनुकूलता के लिए
2. **GPU मॉडल पर स्विच करें** केवल तभी जब आपके पास 8GB+ VRAM हो
3. **अन्य GPU एप्लिकेशन बंद करें** चलाने से पहले
4. **सेवा चालू रखें** नोटबुक सत्रों के बीच
5. **संसाधनों के उपयोग पर नज़र रखें** Task Manager से / nvidia-smi

### समस्या निवारण

1. **हमेशा पहले सेवा की जाँच करें** कोड डीबग करने से पहले
2. **कर्नेल रीस्टार्ट करें** यदि पुराना कॉन्फ़िगरेशन दिखाई दे
3. **डायग्नोस्टिक सेल दोबारा चलाएँ** किसी भी बदलाव के बाद
4. **मॉडल के नाम जाँचें** कि वे लोड किए गए मॉडल से मेल खाते हों
5. **एंडपॉइंट पोर्ट सत्यापित करें** कि वह सेवा की स्थिति से मेल खाता हो

---

## त्वरित संदर्भ: मॉडल उपनाम

### सामान्य मॉडल

| उपनाम | आकार | सर्वोत्तम उपयोग | RAM/VRAM | वेरिएंट |
|-------|------|----------|----------|----------|
| `phi-4-mini` | ~4B | सामान्य चैट, सारांश | 4-6GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `phi-3.5-mini` | ~3.5B | कोड जनरेशन, रीफ़ैक्टरिंग | 3-5GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `qwen2.5-1.5b` | ~3B | सामान्य कार्य, कुशल | 3-4GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-1.5b` | ~1.5B | तेज़, कम संसाधन | 2-3GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-0.5b` | ~0.5B | वर्गीकरण, न्यूनतम संसाधन | 1-2GB | `-cpu`, `-cuda-gpu` |

### वेरिएंट के नाम

- **आधार नाम** (उदाहरण के लिए, `phi-4-mini`): आपके हार्डवेयर के लिए सबसे अच्छा वेरिएंट अपने-आप चुनता है
- **`-cpu`**: CPU के लिए अनुकूलित, हर जगह काम करता है
- **`-cuda-gpu`**: NVIDIA GPU के लिए अनुकूलित, 8GB+ VRAM आवश्यक
- **`-npu`**: Qualcomm NPU के लिए अनुकूलित, NPU ड्राइवर आवश्यक

**सुझाव:** आधार नाम इस्तेमाल करें (प्रत्यय के बिना) और Foundry Local को अपने-आप सबसे अच्छा वेरिएंट चुनने दें।

---

## सफलता के संकेत

आप तैयार हैं, जब आपको ये दिखाई दें:

✅ `foundry server status` "running" दिखाता है
✅ `foundry model list` आपके आवश्यक मॉडल दिखाता है
✅ सेवा सही एंडपॉइंट पर उपलब्ध है
✅ हेल्थ चेक 200 OK लौटाता है
✅ नोटबुक की डायग्नोस्टिक जाँचें सफल होती हैं
✅ आउटपुट में कनेक्शन संबंधी कोई त्रुटि नहीं

---

## सहायता प्राप्त करें

### दस्तावेज़
- **मुख्य रिपॉज़िटरी**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **CLI संदर्भ**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **समस्या निवारण**: देखें `troubleshooting.md` इस डायरेक्टरी में

### GitHub समस्याएँ
- https://github.com/microsoft/Foundry-Local/issues
- https://github.com/microsoft/edgeai-for-beginners/issues

---

**अंतिम अपडेट:** 8 अक्टूबर, 2025
**संस्करण:** वर्कशॉप नोटबुक 2.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->