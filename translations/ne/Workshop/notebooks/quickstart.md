# कार्यशाला नोटबुकहरू - द्रुत सुरुवात मार्गदर्शिका

## विषयसूची

- [पूर्वापेक्षाहरू](#prerequisites)
- [प्रारम्भिक सेटअप](#initial-setup)
- [सत्र 04: मोडेलहरूको तुलना](#session-04-model-comparison)
- [सत्र 05: बहु-एजेन्ट संयोजक](#session-05-multi-agent-orchestrator)
- [सत्र 06: अभिप्रायमा आधारित मोडेल राउटिङ](#session-06-intent-based-model-routing)
- [वातावरणीय चरहरू](#environment-variables)
- [सामान्य आदेशहरू](#common-commands)

---

## पूर्वापेक्षाहरू

### 1. Foundry Local स्थापना गर्नुहोस्

**Windows:**
```bash
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**स्थापना प्रमाणीकरण गर्नुहोस्:**
```bash
foundry --version
```

### 2. Python निर्भरताहरू स्थापना गर्नुहोस्

```bash
cd Workshop
pip install -r requirements.txt
```

वा छुट्टाछुट्टै स्थापना गर्नुहोस्:
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0" numpy requests
```

---

## प्रारम्भिक सेटअप

### Foundry Local सेवा सुरु गर्नुहोस्

**कुनै पनि नोटबुक चलाउनुअघि आवश्यक:**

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

### मोडेलहरू डाउनलोड गरी लोड गर्नुहोस्

नोटबुकहरूले पूर्वनिर्धारित रूपमा यी मोडेलहरू प्रयोग गर्छन्:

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

### सेटअप प्रमाणीकरण गर्नुहोस्

```bash
# List loaded models
foundry model list

# Check service health
curl http://localhost:<port>/v1/models
```

---

## सत्र 04: मोडेलहरूको तुलना

### उद्देश्य
साना भाषा मोडेलहरू (SLM) र ठूला भाषा मोडेलहरू (LLM).

### द्रुत सेटअप

```bash
# Start service (if not already running)
foundry server start

# Load required models
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

### नोटबुक चलाउने तरिका

1. **खोल्नुहोस्** `session04_model_compare.ipynb` VS Code वा Jupyter मा
2. **कर्नेल पुनः सुरु गर्नुहोस्** (Kernel → Restart Kernel)
3. **सबै सेलहरू चलाउनुहोस्** क्रमअनुसार

### मुख्य कन्फिगरेसन

**पूर्वनिर्धारित मोडेलहरू:**
- **SLM:** `phi-4-mini` (~4GB RAM, छिटो)
- **LLM:** `qwen2.5-1.5b` (~3GB RAM, मेमोरीका लागि अनुकूलित)

**वातावरणीय चरहरू (वैकल्पिक):**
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

**फरक मोडेलहरू प्रयोग गर्नुहोस्:**
```python
os.environ['SLM_ALIAS'] = 'phi-3.5-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
```

**अनुकूलित प्रम्प्ट:**
```python
os.environ['COMPARE_PROMPT'] = 'Explain quantum computing in simple terms'
```

### प्रमाणीकरण जाँचसूची

- [ ] Cell 12 ले सही मोडेलहरू देखाउँछ (phi-4-mini, qwen2.5-1.5b)
- [ ] Cell 12 ले सही endpoint देखाउँछ (port <port>)
- [ ] Cell 16 को निदान सफल हुन्छ (✅ सेवा चलिरहेको छ)
- [ ] Cell 20 को प्रारम्भिक जाँच सफल हुन्छ (दुवै मोडेल ठीक छन्)
- [ ] Cell 22 को तुलना latency मानहरूसहित पूरा हुन्छ
- [ ] Cell 24 को प्रमाणीकरणमा 🎉 सबै जाँचहरू सफल भएको देखिन्छ!

### समय अनुमान
- **पहिलो पटक चलाउँदा:** 5-10 मिनेट (मोडेल डाउनलोड गर्ने समयसहित)
- **त्यसपछिका पटकहरू:** 1-2 मिनेट

---

## सत्र 05: बहु-एजेन्ट संयोजक

### उद्देश्य
Foundry Local SDK प्रयोग गरेर बहु-एजेन्ट सहकार्य प्रदर्शन गर्नुहोस्—एजेन्टहरूले मिलेर परिष्कृत आउटपुट तयार गर्छन्।

### द्रुत सेटअप

```bash
# Start service
foundry server start

# Load models
foundry run phi-4-mini  # Primary model
foundry run qwen2.5-7b  # Optional: higher quality editor
```

### नोटबुक चलाउने तरिका

1. **खोल्नुहोस्** `session05_agents_orchestrator.ipynb`
2. **कर्नेल पुनः सुरु गर्नुहोस्**
3. **सबै सेलहरू चलाउनुहोस्** क्रमअनुसार

### मुख्य कन्फिगरेसन

**पूर्वनिर्धारित सेटअप (दुवै एजेन्टका लागि एउटै मोडेल):**
```python
PRIMARY_ALIAS = 'phi-4-mini'
EDITOR_ALIAS = 'phi-4-mini'  # Uses same model
```

**उन्नत सेटअप (फरक मोडेलहरू):**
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

### विस्तारहरू

**थप एजेन्टहरू थप्नुहोस्:**
```python
critic = Agent(
    name='Critic',
    system='Review content for accuracy',
    client=client,
    model_id=model_id
)
```

**ब्याच परीक्षण:**
```python
test_questions = [
    "What are benefits of local AI?",
    "How does RAG improve accuracy?",
]

for q in test_questions:
    result = pipeline(q, verbose=False)
    print(result['final'])
```

### समय अनुमान
- **पहिलो पटक चलाउँदा:** 3-5 मिनेट
- **त्यसपछिका पटकहरू:** प्रति प्रश्न 1-2 मिनेट

---

## सत्र 06: अभिप्रायमा आधारित मोडेल राउटिङ

### उद्देश्य
पहिचान गरिएको अभिप्रायका आधारमा प्रम्प्टहरूलाई विशेषीकृत मोडेलहरूतर्फ बुद्धिमानीपूर्वक राउट गर्नुहोस्।

### द्रुत सेटअप

```bash
# Start service
foundry server start

# Load all routing models (CPU variants recommended)
foundry run qwen3-0.6b
foundry run phi-4-mini
foundry run phi-3.5-mini
```

**ध्यान दिनुहोस्:** अधिकतम अनुकूलताका लागि सत्र 06 मा पूर्वनिर्धारित रूपमा CPU मोडेलहरू प्रयोग हुन्छन्।

### नोटबुक चलाउने तरिका

1. **खोल्नुहोस्** `session06_models_router.ipynb`
2. **कर्नेल पुनः सुरु गर्नुहोस्**
3. **सबै सेलहरू चलाउनुहोस्** क्रमअनुसार

### मुख्य कन्फिगरेसन

**पूर्वनिर्धारित क्याटलग (CPU मोडेलहरू):**
```python
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

**वैकल्पिक (GPU मोडेलहरू):**
```python
# Uncomment GPU catalog in Cell #6 if you have sufficient VRAM (8GB+)
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

### अभिप्राय पत्ता लगाउने

राउटरले अभिप्राय पत्ता लगाउन regex ढाँचाहरू प्रयोग गर्छ:

| अभिप्राय | ढाँचाका उदाहरणहरू | राउट गरिने मोडेल |
|--------|-----------------|-----------|
| `code` | "refactor", "implement function" | phi-3.5-mini |
| `classification` | "categorize", "classify this" | qwen2.5-0.5b |
| `summarize` | "summarize", "tl;dr" | qwen3-0.6b |
| `general` | अन्य सबै | qwen3-0.6b |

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

**अनुकूलित अभिप्राय थप्नुहोस्:**
```python
import re

# Add to RULES
RULES.append((re.compile('translate|翻译', re.I), 'translation'))

# Add capability to catalog
CATALOG['qwen3-0.6b']['capabilities'].append('translation')
```

**टोकन ट्र्याकिङ सक्षम गर्नुहोस्:**
```python
import os
os.environ['SHOW_USAGE'] = '1'
```

### GPU मोडेलहरूमा स्विच गर्ने

यदि तपाईंसँग 8GB+ VRAM छ भने:

1. मा **Cell #6**, CPU क्याटलगलाई टिप्पणी बनाएर निष्क्रिय गर्नुहोस्
2. GPU क्याटलगको टिप्पणी हटाउनुहोस्
3. GPU मोडेलहरू लोड गर्नुहोस्:
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-0.5b
   foundry run phi-3.5-mini
   ```
4. कर्नेल पुनः सुरु गरेर नोटबुक फेरि चलाउनुहोस्

### समय अनुमान
- **पहिलो पटक चलाउँदा:** 5-10 मिनेट (मोडेल लोड गर्न)
- **त्यसपछिका पटकहरू:** प्रति परीक्षण 30-60 सेकेन्ड

---

## वातावरणीय चरहरू

### विश्वव्यापी कन्फिगरेसन

Jupyter सुरु गर्नुअघि सेट गर्नुहोस्/VS Code:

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

### नोटबुकभित्रको कन्फिगरेसन

कुनै पनि नोटबुकको सुरुमा सेट गर्नुहोस्:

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

## सामान्य आदेशहरू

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

### मोडेल व्यवस्थापन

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

### Endpoint परीक्षण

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

### निदान आदेशहरू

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

## उत्तम अभ्यासहरू

### कुनै पनि नोटबुक सुरु गर्नुअघि

1. **सेवा चलिरहेको छ कि जाँच गर्नुहोस्:**
   ```bash
   foundry server status
   ```

2. **मोडेलहरू लोड भएका छन् भनी प्रमाणीकरण गर्नुहोस्:**
   ```bash
   foundry model list
   ```

3. **नोटबुक कर्नेल पुनः सुरु गर्नुहोस्** फेरि चलाउँदा

4. **सबै आउटपुटहरू खाली गर्नुहोस्** सफा रूपमा चलाउन

### स्रोत व्यवस्थापन

1. **पूर्वनिर्धारित रूपमा CPU मोडेलहरू प्रयोग गर्नुहोस्** अनुकूलताका लागि
2. **GPU मोडेलहरूमा स्विच गर्नुहोस्** तपाईंसँग 8GB+ VRAM भएमा मात्र
3. **अन्य GPU अनुप्रयोगहरू बन्द गर्नुहोस्** चलाउनुअघि
4. **सेवा चलिरहने गरी राख्नुहोस्** नोटबुक सत्रहरूबीच
5. **स्रोतको प्रयोग निगरानी गर्नुहोस्** Task Manager प्रयोग गरेर / nvidia-smi

### समस्या निवारण

1. **सधैँ पहिले सेवा जाँच गर्नुहोस्** कोडमा समस्या खोज्नुअघि
2. **कर्नेल पुनः सुरु गर्नुहोस्** पुरानो कन्फिगरेसन देखिएमा
3. **निदान सेलहरू फेरि चलाउनुहोस्** कुनै पनि परिवर्तनपछि
4. **मोडेलका नामहरू जाँच गर्नुहोस्** लोड गरिएका मोडेलसँग मेल खान्छन् कि
5. **Endpoint पोर्ट प्रमाणीकरण गर्नुहोस्** सेवाको स्थितिसँग मेल खान्छ कि

---

## द्रुत सन्दर्भ: मोडेल उपनामहरू

### सामान्य मोडेलहरू

| उपनाम | आकार | सबैभन्दा उपयुक्त | RAM/VRAM | भेरियन्टहरू |
|-------|------|----------|----------|----------|
| `phi-4-mini` | ~4B | सामान्य च्याट, सारांश | 4-6GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `phi-3.5-mini` | ~3.5B | कोड निर्माण, रिफ्याक्टरिङ | 3-5GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `qwen2.5-1.5b` | ~3B | सामान्य कार्यहरू, दक्ष | 3-4GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-1.5b` | ~1.5B | छिटो, कम स्रोत खपत | 2-3GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-0.5b` | ~0.5B | वर्गीकरण, न्यूनतम स्रोत खपत | 1-2GB | `-cpu`, `-cuda-gpu` |

### भेरियन्टको नामकरण

- **आधार नाम** (जस्तै, `phi-4-mini`): तपाईँको हार्डवेयरका लागि सबैभन्दा उपयुक्त भेरियन्ट स्वतः चयन गर्छ
- **`-cpu`**: CPU का लागि अनुकूलित, सबै ठाउँमा काम गर्छ
- **`-cuda-gpu`**: NVIDIA GPU का लागि अनुकूलित, 8GB+ VRAM आवश्यक
- **`-npu`**: Qualcomm NPU का लागि अनुकूलित, NPU ड्राइभरहरू आवश्यक

**सिफारिस:** आधार नामहरू प्रयोग गर्नुहोस् (suffix बिना) र Foundry Local लाई सबैभन्दा उपयुक्त भेरियन्ट स्वतः चयन गर्न दिनुहोस्।

---

## सफलताका सङ्केतहरू

तपाईं तयार हुनुहुन्छ जब तपाईंले यी देख्नुहुन्छ:

✅ `foundry server status` ले "running" देखाउँछ
✅ `foundry model list` ले आवश्यक मोडेलहरू देखाउँछ
✅ सही endpoint मा सेवा पहुँचयोग्य छ
✅ स्वास्थ्य जाँचले 200 OK फर्काउँछ
✅ नोटबुकका निदान सेलहरू सफल हुन्छन्
✅ आउटपुटमा जडानसम्बन्धी कुनै त्रुटि छैन

---

## सहायता प्राप्त गर्नुहोस्

### कागजात
- **मुख्य रिपोजिटरी**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **CLI सन्दर्भ**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **समस्या निवारण**: हेर्नुहोस् `troubleshooting.md` यस डाइरेक्टरीमा

### GitHub समस्याहरू
- https://github.com/microsoft/Foundry-Local/issues
- https://github.com/microsoft/edgeai-for-beginners/issues

---

**अन्तिम अद्यावधिक:** अक्टोबर 8, 2025
**संस्करण:** कार्यशाला नोटबुकहरू 2.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->