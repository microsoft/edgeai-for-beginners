# वर्कशॉप नोटबुक्स - द्रुत प्रारंभ मार्गदर्शक

## अनुक्रमणिका

- [पूर्वतयारी](#prerequisites)
- [प्रारंभिक सेटअप](#initial-setup)
- [सत्र 04: मॉडेल्सची तुलना](#session-04-model-comparison)
- [सत्र 05: मल्टी-एजंट ऑर्केस्ट्रेटर](#session-05-multi-agent-orchestrator)
- [सत्र 06: इंटेंट-आधारित मॉडेल रूटिंग](#session-06-intent-based-model-routing)
- [पर्यावरण चल](#environment-variables)
- [सामान्य कमांड्स](#common-commands)

---

## पूर्वतयारी

### 1. Foundry Local इंस्टॉल करा

**Windows:**
```bash
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**इंस्टॉलेशनची पडताळणी करा:**
```bash
foundry --version
```

### 2. Python अवलंबित्वे इंस्टॉल करा

```bash
cd Workshop
pip install -r requirements.txt
```

किंवा स्वतंत्रपणे इंस्टॉल करा:
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0" numpy requests
```

---

## प्रारंभिक सेटअप

### Foundry Local सेवा सुरू करा

**कोणतेही नोटबुक चालवण्यापूर्वी आवश्यक:**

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

### मॉडेल्स डाउनलोड करा आणि लोड करा

नोटबुक्समध्ये ही मॉडेल्स डीफॉल्टने वापरली जातात:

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

### सेटअपची पडताळणी करा

```bash
# List loaded models
foundry model list

# Check service health
curl http://localhost:<port>/v1/models
```

---

## सत्र 04: मॉडेल्सची तुलना

### उद्देश
स्मॉल लँग्वेज मॉडेल्समधील कार्यक्षमतेची तुलना करा (SLM) आणि लार्ज लँग्वेज मॉडेल्समधील (LLM).

### द्रुत सेटअप

```bash
# Start service (if not already running)
foundry server start

# Load required models
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

### नोटबुक चालवणे

1. **उघडा** `session04_model_compare.ipynb` VS Code किंवा Jupyter मध्ये
2. **कर्नल रीस्टार्ट करा** (कर्नल → कर्नल रीस्टार्ट करा)
3. **सर्व सेल चालवा** क्रमाने

### मुख्य कॉन्फिगरेशन

**डीफॉल्ट मॉडेल्स:**
- **SLM:** `phi-4-mini` (~4GB RAM, अधिक वेगवान)
- **LLM:** `qwen2.5-1.5b` (~3GB RAM, मेमरीसाठी अनुकूलित)

**पर्यावरण चल (पर्यायी):**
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

### सानुकूलन

**वेगळी मॉडेल्स वापरा:**
```python
os.environ['SLM_ALIAS'] = 'phi-3.5-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
```

**सानुकूल प्रॉम्प्ट:**
```python
os.environ['COMPARE_PROMPT'] = 'Explain quantum computing in simple terms'
```

### पडताळणी तपासणीसूची

- [ ] सेल 12 मध्ये योग्य मॉडेल्स दिसतात (phi-4-mini, qwen2.5-1.5b)
- [ ] सेल 12 मध्ये योग्य एंडपॉइंट दिसतो (पोर्ट <port>)
- [ ] सेल 16 मधील निदान यशस्वी होते (✅ सेवा सुरू आहे)
- [ ] सेल 20 मधील पूर्वतपासणी यशस्वी होते (दोन्ही मॉडेल्स ठीक आहेत)
- [ ] सेल 22 मधील तुलना विलंब मूल्यांसह पूर्ण होते
- [ ] सेल 24 मधील पडताळणीमध्ये 🎉 सर्व तपासण्या यशस्वी झाल्याचे दिसते!

### अंदाजे वेळ
- **पहिल्या वेळी:** 5-10 मिनिटे (मॉडेल्स डाउनलोड करण्याच्या वेळेसह)
- **त्यानंतरच्या वेळी:** 1-2 मिनिटे

---

## सत्र 05: मल्टी-एजंट ऑर्केस्ट्रेटर

### उद्देश
Foundry Local SDK वापरून मल्टी-एजंट सहकार्याचे प्रात्यक्षिक - अधिक परिष्कृत आउटपुट तयार करण्यासाठी एजंट एकत्र काम करतात.

### द्रुत सेटअप

```bash
# Start service
foundry server start

# Load models
foundry run phi-4-mini  # Primary model
foundry run qwen2.5-7b  # Optional: higher quality editor
```

### नोटबुक चालवणे

1. **उघडा** `session05_agents_orchestrator.ipynb`
2. **कर्नल रीस्टार्ट करा**
3. **सर्व सेल चालवा** क्रमाने

### मुख्य कॉन्फिगरेशन

**डीफॉल्ट सेटअप (दोन्ही एजंट्ससाठी समान मॉडेल):**
```python
PRIMARY_ALIAS = 'phi-4-mini'
EDITOR_ALIAS = 'phi-4-mini'  # Uses same model
```

**प्रगत सेटअप (वेगवेगळी मॉडेल्स):**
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

**अधिक एजंट्स जोडा:**
```python
critic = Agent(
    name='Critic',
    system='Review content for accuracy',
    client=client,
    model_id=model_id
)
```

**बॅच चाचणी:**
```python
test_questions = [
    "What are benefits of local AI?",
    "How does RAG improve accuracy?",
]

for q in test_questions:
    result = pipeline(q, verbose=False)
    print(result['final'])
```

### अंदाजे वेळ
- **पहिल्या वेळी:** 3-5 मिनिटे
- **त्यानंतरच्या वेळी:** प्रति प्रश्न 1-2 मिनिटे

---

## सत्र 06: इंटेंट-आधारित मॉडेल रूटिंग

### उद्देश
ओळखलेल्या इंटेंटनुसार प्रॉम्प्ट्सना विशेषीकृत मॉडेल्सकडे हुशारीने रूट करा.

### द्रुत सेटअप

```bash
# Start service
foundry server start

# Load all routing models (CPU variants recommended)
foundry run qwen3-0.6b
foundry run phi-4-mini
foundry run phi-3.5-mini
```

**टीप:** कमाल सुसंगततेसाठी सत्र 06 मध्ये डीफॉल्टने CPU मॉडेल्स वापरली जातात.

### नोटबुक चालवणे

1. **उघडा** `session06_models_router.ipynb`
2. **कर्नल रीस्टार्ट करा**
3. **सर्व सेल चालवा** क्रमाने

### मुख्य कॉन्फिगरेशन

**डीफॉल्ट कॅटलॉग (CPU मॉडेल्स):**
```python
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

**पर्याय (GPU मॉडेल्स):**
```python
# Uncomment GPU catalog in Cell #6 if you have sufficient VRAM (8GB+)
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

### इंटेंट शोध

इंटेंट शोधण्यासाठी राउटर regex नमुने वापरतो:

| इंटेंट | नमुना उदाहरणे | रूट केलेले मॉडेल |
|--------|-----------------|-----------|
| `code` | "refactor", "implement function" | phi-3.5-mini |
| `classification` | "categorize", "classify this" | qwen2.5-0.5b |
| `summarize` | "summarize", "tl;dr" | qwen3-0.6b |
| `general` | इतर सर्व | qwen3-0.6b |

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

### सानुकूलन

**सानुकूल इंटेंट जोडा:**
```python
import re

# Add to RULES
RULES.append((re.compile('translate|翻译', re.I), 'translation'))

# Add capability to catalog
CATALOG['qwen3-0.6b']['capabilities'].append('translation')
```

**टोकन ट्रॅकिंग सक्षम करा:**
```python
import os
os.environ['SHOW_USAGE'] = '1'
```

### GPU मॉडेल्सवर स्विच करणे

तुमच्याकडे 8GB+ VRAM असल्यास:

1. मध्ये **सेल #6**, CPU कॅटलॉगवरील टिप्पणी काढा
2. GPU कॅटलॉगवरील टिप्पणी काढा
3. GPU मॉडेल्स लोड करा:
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-0.5b
   foundry run phi-3.5-mini
   ```
4. कर्नल रीस्टार्ट करा आणि नोटबुक पुन्हा चालवा

### अंदाजे वेळ
- **पहिल्या वेळी:** 5-10 मिनिटे (मॉडेल लोड होण्यासह)
- **त्यानंतरच्या वेळी:** प्रति चाचणी 30-60 सेकंद

---

## पर्यावरण चल

### जागतिक कॉन्फिगरेशन

Jupyter सुरू करण्यापूर्वी सेट करा/VS Code:

**Windows (कमांड प्रॉम्प्ट):**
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

### नोटबुकमधील कॉन्फिगरेशन

कोणत्याही नोटबुकच्या सुरुवातीला सेट करा:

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

## सामान्य कमांड्स

### सेवा व्यवस्थापन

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

### मॉडेल व्यवस्थापन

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

### एंडपॉइंट्सची चाचणी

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

### निदान कमांड्स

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

## सर्वोत्तम पद्धती

### कोणतेही नोटबुक सुरू करण्यापूर्वी

1. **सेवा सुरू आहे याची खात्री करा:**
   ```bash
   foundry server status
   ```

2. **मॉडेल्स लोड झाल्याची पडताळणी करा:**
   ```bash
   foundry model list
   ```

3. **नोटबुक कर्नल रीस्टार्ट करा** पुन्हा चालवत असल्यास

4. **सर्व आउटपुट पुसून टाका** स्वच्छ रनसाठी

### संसाधन व्यवस्थापन

1. **डीफॉल्टने CPU मॉडेल्स वापरा** सुसंगततेसाठी
2. **GPU मॉडेल्सवर स्विच करा** फक्त तुमच्याकडे 8GB+ VRAM असल्यास
3. **इतर GPU अनुप्रयोग बंद करा** चालवण्यापूर्वी
4. **सेवा सुरू ठेवा** नोटबुक सत्रांदरम्यान
5. **संसाधनांचा वापर निरीक्षणात ठेवा** Task Manager वापरून / nvidia-smi

### समस्या निवारण

1. **नेहमी आधी सेवा तपासा** कोडमधील दोष शोधण्यापूर्वी
2. **कर्नल रीस्टार्ट करा** जुनी कॉन्फिगरेशन दिसल्यास
3. **निदान सेल पुन्हा चालवा** कोणतेही बदल केल्यानंतर
4. **मॉडेलची नावे तपासा** लोड केलेल्या मॉडेल्सशी जुळतात याची खात्री करा
5. **एंडपॉइंट पोर्टची पडताळणी करा** ते सेवा स्थितीशी जुळते याची खात्री करा

---

## द्रुत संदर्भ: मॉडेल उपनावे

### सामान्य मॉडेल्स

| उपनाव | आकार | यासाठी सर्वोत्तम | RAM/VRAM | प्रकार |
|-------|------|----------|----------|----------|
| `phi-4-mini` | ~4B | सामान्य गप्पा, सारांश | 4-6GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `phi-3.5-mini` | ~3.5B | कोड निर्मिती, रिफॅक्टरिंग | 3-5GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `qwen2.5-1.5b` | ~3B | सामान्य कामे, कार्यक्षम | 3-4GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-1.5b` | ~1.5B | वेगवान, कमी संसाधने | 2-3GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-0.5b` | ~0.5B | वर्गीकरण, अत्यल्प संसाधने | 1-2GB | `-cpu`, `-cuda-gpu` |

### प्रकारांची नावे

- **मूळ नाव** (उदा., `phi-4-mini`): तुमच्या हार्डवेअरसाठी सर्वोत्तम प्रकार आपोआप निवडतो
- **`-cpu`**: CPU साठी अनुकूलित, सर्वत्र कार्य करते
- **`-cuda-gpu`**: NVIDIA GPU साठी अनुकूलित, 8GB+ VRAM आवश्यक
- **`-npu`**: Qualcomm NPU साठी अनुकूलित, NPU ड्रायव्हर्स आवश्यक

**शिफारस:** मूळ नावे वापरा (प्रत्ययाशिवाय) आणि Foundry Local ला सर्वोत्तम प्रकार आपोआप निवडू द्या.

---

## यशाची चिन्हे

खालील दिसल्यावर तुम्ही तयार आहात:

✅ `foundry server status` मध्ये "running" दिसते
✅ `foundry model list` तुमची आवश्यक मॉडेल्स दिसतात
✅ योग्य एंडपॉइंटवर सेवा उपलब्ध आहे
✅ हेल्थ चेकमध्ये 200 OK मिळते
✅ नोटबुकमधील निदान सेल यशस्वी होतात
✅ आउटपुटमध्ये कनेक्शन त्रुटी नाहीत

---

## मदत मिळवा

### दस्तऐवजीकरण
- **मुख्य रिपॉझिटरी**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **CLI संदर्भ**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **समस्या निवारण**: पहा `troubleshooting.md` या निर्देशिकेत

### GitHub समस्या
- https://github.com/microsoft/Foundry-Local/issues
- https://github.com/microsoft/edgeai-for-beginners/issues

---

**शेवटचे अद्यतन:** 8 ऑक्टोबर, 2025
**आवृत्ती:** वर्कशॉप नोटबुक्स 2.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->