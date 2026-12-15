# Daftari za Warsha - Mwongozo wa Kuanza Haraka

## Yaliyomo

- [Mahitaji ya Awali](#prerequisites)
- [Usanidi wa Awali](#initial-setup)
- [Kipindi cha 04: Ulinganisho wa Miundo](#session-04-model-comparison)
- [Kipindi cha 05: Mratibu wa Mawakala Wengi](#session-05-multi-agent-orchestrator)
- [Kipindi cha 06: Uelekezaji wa Miundo Kulingana na Dhamira](#session-06-intent-based-model-routing)
- [Vigeu vya Mazingira](#environment-variables)
- [Amri za Kawaida](#common-commands)

---

## Mahitaji ya Awali

### 1. Sakinisha Foundry Local

**Windows:**
```bash
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Thibitisha Usakinishaji:**
```bash
foundry --version
```

### 2. Sakinisha Mategemezi ya Python

```bash
cd Workshop
pip install -r requirements.txt
```

Au sakinisha kila kimoja kivyake:
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0" numpy requests
```

---

## Usanidi wa Awali

### Anzisha Huduma ya Foundry Local

**Inahitajika kabla ya kuendesha daftari lolote:**

```bash
# Start the service
foundry server start

# Verify it's running
foundry server status
```

Matokeo yanayotarajiwa:
```
✅ Service started successfully
Endpoint: http://localhost:<port>
```

### Pakua na Pakia Miundo

Daftari hutumia miundo hii kwa chaguomsingi:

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

### Thibitisha Usanidi

```bash
# List loaded models
foundry model list

# Check service health
curl http://localhost:<port>/v1/models
```

---

## Kipindi cha 04: Ulinganisho wa Miundo

### Madhumuni
Linganisha utendaji kati ya Miundo Midogo ya Lugha (SLM) na Miundo Mikubwa ya Lugha (LLM).

### Usanidi wa Haraka

```bash
# Start service (if not already running)
foundry server start

# Load required models
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

### Kuendesha Daftari

1. **Fungua** `session04_model_compare.ipynb` katika VS Code au Jupyter
2. **Anzisha upya kernel** (Kernel → Anzisha Upya Kernel)
3. **Endesha visanduku vyote** kwa mpangilio

### Usanidi Muhimu

**Miundo Chaguomsingi:**
- **SLM:** `phi-4-mini` (~RAM ya 4GB, kasi zaidi)
- **LLM:** `qwen2.5-1.5b` (~3GB RAM, imeboreshwa kwa matumizi ya kumbukumbu)

**Vigeu vya Mazingira (si lazima):**
```python
import os
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'
```

### Matokeo Yanayotarajiwa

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

### Kubinafsisha

**Tumia miundo tofauti:**
```python
os.environ['SLM_ALIAS'] = 'phi-3.5-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
```

**Kidokezo maalum:**
```python
os.environ['COMPARE_PROMPT'] = 'Explain quantum computing in simple terms'
```

### Orodha Hakiki ya Uthibitishaji

- [ ] Kisanduku cha 12 kinaonyesha miundo sahihi (phi-4-mini, qwen2.5-1.5b)
- [ ] Kisanduku cha 12 kinaonyesha endpoint sahihi (port <port>)
- [ ] Kisanduku cha uchunguzi cha 16 kimefaulu (✅ Huduma inafanya kazi)
- [ ] Ukaguzi wa awali wa kisanduku cha 20 umefaulu (miundo yote miwili iko sawa)
- [ ] Ulinganisho wa kisanduku cha 22 umekamilika na thamani za muda wa kusubiri
- [ ] Uthibitishaji wa kisanduku cha 24 unaonyesha 🎉 UKAGUZI WOTE UMEFAULU!

### Makadirio ya Muda
- **Uendeshaji wa kwanza:** dakika 5-10 (pamoja na upakuaji wa miundo)
- **Uendeshaji unaofuata:** dakika 1-2

---

## Kipindi cha 05: Mratibu wa Mawakala Wengi

### Madhumuni
Onyesha ushirikiano wa mawakala wengi kwa kutumia Foundry Local SDK - mawakala hushirikiana ili kutoa matokeo yaliyoboreshwa.

### Usanidi wa Haraka

```bash
# Start service
foundry server start

# Load models
foundry run phi-4-mini  # Primary model
foundry run qwen2.5-7b  # Optional: higher quality editor
```

### Kuendesha Daftari

1. **Fungua** `session05_agents_orchestrator.ipynb`
2. **Anzisha upya kernel**
3. **Endesha visanduku vyote** kwa mpangilio

### Usanidi Muhimu

**Usanidi Chaguomsingi (Muundo Uleule kwa Mawakala Wote Wawili):**
```python
PRIMARY_ALIAS = 'phi-4-mini'
EDITOR_ALIAS = 'phi-4-mini'  # Uses same model
```

**Usanidi wa Kina (Miundo Tofauti):**
```python
import os
os.environ['AGENT_MODEL_PRIMARY'] = 'phi-4-mini'     # Fast for research
os.environ['AGENT_MODEL_EDITOR'] = 'qwen2.5-7b'      # High quality for editing
```

### Usanifu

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

### Matokeo Yanayotarajiwa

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

### Viendelezi

**Ongeza mawakala zaidi:**
```python
critic = Agent(
    name='Critic',
    system='Review content for accuracy',
    client=client,
    model_id=model_id
)
```

**Upimaji wa kundi:**
```python
test_questions = [
    "What are benefits of local AI?",
    "How does RAG improve accuracy?",
]

for q in test_questions:
    result = pipeline(q, verbose=False)
    print(result['final'])
```

### Makadirio ya Muda
- **Uendeshaji wa kwanza:** dakika 3-5
- **Uendeshaji unaofuata:** dakika 1-2 kwa kila swali

---

## Kipindi cha 06: Uelekezaji wa Miundo Kulingana na Dhamira

### Madhumuni
Elekeza vidokezo kwa akili kwenye miundo maalum kulingana na dhamira iliyotambuliwa.

### Usanidi wa Haraka

```bash
# Start service
foundry server start

# Load all routing models (CPU variants recommended)
foundry run qwen3-0.6b
foundry run phi-4-mini
foundry run phi-3.5-mini
```

**Kumbuka:** Kipindi cha 06 hutumia miundo ya CPU kwa chaguomsingi ili kuhakikisha uoanifu wa hali ya juu.

### Kuendesha Daftari

1. **Fungua** `session06_models_router.ipynb`
2. **Anzisha upya kernel**
3. **Endesha visanduku vyote** kwa mpangilio

### Usanidi Muhimu

**Katalogi Chaguomsingi (Miundo ya CPU):**
```python
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

**Mbadala (Miundo ya GPU):**
```python
# Uncomment GPU catalog in Cell #6 if you have sufficient VRAM (8GB+)
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

### Utambuzi wa Dhamira

Kielekezaji hutumia mifumo ya regex kutambua dhamira:

| Dhamira | Mifano ya Miundo | Inaelekezwa Kwa |
|--------|-----------------|-----------|
| `code` | "refactor", "implement function" | phi-3.5-mini |
| `classification` | "categorize", "classify this" | qwen2.5-0.5b |
| `summarize` | "summarize", "tl;dr" | qwen3-0.6b |
| `general` | Kila kitu kingine | qwen3-0.6b |

### Matokeo Yanayotarajiwa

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

### Kubinafsisha

**Ongeza dhamira maalum:**
```python
import re

# Add to RULES
RULES.append((re.compile('translate|翻译', re.I), 'translation'))

# Add capability to catalog
CATALOG['qwen3-0.6b']['capabilities'].append('translation')
```

**Washa ufuatiliaji wa tokeni:**
```python
import os
os.environ['SHOW_USAGE'] = '1'
```

### Kubadilisha kwenda Miundo ya GPU

Ikiwa una VRAM ya 8GB au zaidi:

1. Katika **Kisanduku #6**, toa alama ya maoni kwenye katalogi ya CPU
2. Ondoa alama ya maoni kwenye katalogi ya GPU
3. Pakia miundo ya GPU:
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-0.5b
   foundry run phi-3.5-mini
   ```
4. Anzisha upya kernel na uendeshe tena daftari

### Makadirio ya Muda
- **Uendeshaji wa kwanza:** dakika 5-10 (upakiaji wa miundo)
- **Uendeshaji unaofuata:** sekunde 30-60 kwa kila jaribio

---

## Vigeu vya Mazingira

### Usanidi wa Jumla

Weka kabla ya kuanzisha Jupyter/VS Code:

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

### Usanidi Ndani ya Daftari

Weka mwanzoni mwa daftari lolote:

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

## Amri za Kawaida

### Usimamizi wa Huduma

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

### Usimamizi wa Miundo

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

### Kujaribu Endpoints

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

### Amri za Uchunguzi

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

## Mbinu Bora

### Kabla ya Kuanzisha Daftari Lolote

1. **Hakikisha huduma inafanya kazi:**
   ```bash
   foundry server status
   ```

2. **Thibitisha kuwa miundo imepakiwa:**
   ```bash
   foundry model list
   ```

3. **Anzisha upya kernel ya daftari** ikiwa unaendesha tena

4. **Futa matokeo yote** ili kuendesha kwa usafi

### Usimamizi wa Rasilimali

1. **Tumia miundo ya CPU kwa chaguomsingi** kwa ajili ya uoanifu
2. **Badilisha kwenda miundo ya GPU** ikiwa tu una VRAM ya 8GB au zaidi
3. **Funga programu nyingine za GPU** kabla ya kuendesha
4. **Acha huduma ikiendelea kufanya kazi** kati ya vipindi vya daftari
5. **Fuatilia matumizi ya rasilimali** kwa kutumia Task Manager / nvidia-smi

### Utatuzi wa Matatizo

1. **Kagua huduma kwanza kila wakati** kabla ya kutatua hitilafu za msimbo
2. **Anzisha upya kernel** ukiona usanidi wa zamani
3. **Endesha tena visanduku vya uchunguzi** baada ya mabadiliko yoyote
4. **Angalia majina ya miundo** yalingane na zilizopakiwa
5. **Thibitisha port ya endpoint** ilingane na hali ya huduma

---

## Rejeleo la Haraka: Majina Mbadala ya Miundo

### Miundo ya Kawaida

| Jina Mbadala | Ukubwa | Inafaa Zaidi Kwa | RAM/VRAM | Matoleo |
|-------|------|----------|----------|----------|
| `phi-4-mini` | ~4B | Mazungumzo ya jumla, ufupishaji | 4-6GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `phi-3.5-mini` | ~3.5B | Uzalishaji wa msimbo, urekebishaji wa msimbo | 3-5GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `qwen2.5-1.5b` | ~3B | Kazi za jumla, matumizi bora | 3-4GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-1.5b` | ~1.5B | Haraka, hutumia rasilimali chache | 2-3GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-0.5b` | ~0.5B | Uainishaji, matumizi madogo sana ya rasilimali | 1-2GB | `-cpu`, `-cuda-gpu` |

### Majina ya Matoleo

- **Jina la msingi** (kwa mfano, `phi-4-mini`): Huchagua toleo bora zaidi kwa maunzi yako kiotomatiki
- **`-cpu`**: Imeboreshwa kwa CPU, hufanya kazi kila mahali
- **`-cuda-gpu`**: Imeboreshwa kwa NVIDIA GPU, inahitaji VRAM ya 8GB au zaidi
- **`-npu`**: Imeboreshwa kwa Qualcomm NPU, inahitaji viendeshi vya NPU

**Pendekezo:** Tumia majina ya msingi (bila kiambishi tamati) na uiruhusu Foundry Local ichague kiotomatiki toleo bora zaidi.

---

## Viashiria vya Mafanikio

Uko tayari unapoona:

✅ `foundry server status` inaonyesha "running"
✅ `foundry model list` inaonyesha miundo unayohitaji
✅ Huduma inapatikana kwenye endpoint sahihi
✅ Ukaguzi wa afya unarudisha 200 OK
✅ Visanduku vya uchunguzi vya daftari vimefaulu
✅ Hakuna hitilafu za muunganisho kwenye matokeo

---

## Kupata Usaidizi

### Nyaraka
- **Hazina Kuu**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Marejeleo ya CLI**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **Utatuzi wa Matatizo**: Angalia `troubleshooting.md` katika saraka hii

### Masuala ya GitHub
- https://github.com/microsoft/Foundry-Local/issues
- https://github.com/microsoft/edgeai-for-beginners/issues

---

**Ilisasishwa Mara ya Mwisho:** Oktoba 8, 2025
**Toleo:** Daftari za Warsha 2.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->