# Workshop Notebooks - အမြန်စတင်လမ်းညွှန်

## မာတိကာ

- [ကြိုတင်လိုအပ်ချက်များ](#prerequisites)
- [ကနဦးသတ်မှတ်ပြင်ဆင်မှု](#initial-setup)
- [Session 04: မော်ဒယ်များ နှိုင်းယှဉ်ခြင်း](#session-04-model-comparison)
- [Session 05: Multi-Agent Orchestrator](#session-05-multi-agent-orchestrator)
- [Session 06: ရည်ရွယ်ချက်အခြေပြု မော်ဒယ်လမ်းကြောင်းရွေးချယ်ခြင်း](#session-06-intent-based-model-routing)
- [ပတ်ဝန်းကျင် ကိန်းရှင်များ](#environment-variables)
- [အသုံးများသော ညွှန်ကြားချက်များ](#common-commands)

---

## ကြိုတင်လိုအပ်ချက်များ

### 1. Foundry Local ကို ထည့်သွင်းပါ

**Windows:**
```bash
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**ထည့်သွင်းမှုကို အတည်ပြုပါ:**
```bash
foundry --version
```

### 2. Python မှီခိုမှုများကို ထည့်သွင်းပါ

```bash
cd Workshop
pip install -r requirements.txt
```

သို့မဟုတ် တစ်ခုချင်းစီ ထည့်သွင်းပါ:
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0" numpy requests
```

---

## ကနဦးသတ်မှတ်ပြင်ဆင်မှု

### Foundry Local ဝန်ဆောင်မှုကို စတင်ပါ

**မည်သည့် notebook ကိုမျှ မလုပ်ဆောင်မီ လိုအပ်သည်:**

```bash
# Start the service
foundry server start

# Verify it's running
foundry server status
```

မျှော်မှန်းထားသော ရလဒ်:
```
✅ Service started successfully
Endpoint: http://localhost:<port>
```

### မော်ဒယ်များကို ဒေါင်းလုဒ်လုပ်ပြီး ဖွင့်ပါ

Notebook များတွင် မူလအားဖြင့် ဤမော်ဒယ်များကို အသုံးပြုသည်:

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

### သတ်မှတ်ပြင်ဆင်မှုကို အတည်ပြုပါ

```bash
# List loaded models
foundry model list

# Check service health
curl http://localhost:<port>/v1/models
```

---

## Session 04: မော်ဒယ်များ နှိုင်းယှဉ်ခြင်း

### ရည်ရွယ်ချက်
သေးငယ်သော ဘာသာစကားမော်ဒယ်များ (SLM) နှင့် ကြီးမားသော ဘာသာစကားမော်ဒယ်များအကြား စွမ်းဆောင်ရည်ကို နှိုင်းယှဉ်ပါ (LLM).

### အမြန်သတ်မှတ်ပြင်ဆင်မှု

```bash
# Start service (if not already running)
foundry server start

# Load required models
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

### Notebook ကို လုပ်ဆောင်ခြင်း

1. **ဖွင့်ပါ** `session04_model_compare.ipynb` VS Code သို့မဟုတ် Jupyter တွင်
2. **Kernel ကို ပြန်စတင်ပါ** (Kernel → Kernel ကို ပြန်စတင်ပါ)
3. **ဆဲလ်အားလုံးကို လုပ်ဆောင်ပါ** အစဉ်လိုက်

### အဓိက သတ်မှတ်ချက်များ

**မူလမော်ဒယ်များ:**
- **SLM:** `phi-4-mini` (~RAM 4GB၊ ပိုမြန်သည်)
- **LLM:** `qwen2.5-1.5b` (~3GB၊ မှတ်ဉာဏ်အသုံးပြုမှုကို အကောင်းဆုံးဖြစ်အောင် ပြုလုပ်ထားသည်)

**ပတ်ဝန်းကျင် ကိန်းရှင်များ (ရွေးချယ်နိုင်သည်):**
```python
import os
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'
```

### မျှော်မှန်းထားသော ရလဒ်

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

### စိတ်ကြိုက်ပြင်ဆင်ခြင်း

**အခြားမော်ဒယ်များကို အသုံးပြုပါ:**
```python
os.environ['SLM_ALIAS'] = 'phi-3.5-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
```

**စိတ်ကြိုက် prompt:**
```python
os.environ['COMPARE_PROMPT'] = 'Explain quantum computing in simple terms'
```

### စစ်ဆေးအတည်ပြုရန် စာရင်း

- [ ] Cell 12 တွင် မှန်ကန်သော မော်ဒယ်များကို ပြသသည် (phi-4-mini, qwen2.5-1.5b)
- [ ] Cell 12 တွင် မှန်ကန်သော endpoint ကို ပြသသည် (port <port>)
- [ ] Cell 16 ၏ ရောဂါရှာဖွေစစ်ဆေးမှု အောင်မြင်သည် (✅ ဝန်ဆောင်မှု လုပ်ဆောင်နေသည်)
- [ ] Cell 20 ၏ ကြိုတင်စစ်ဆေးမှု အောင်မြင်သည် (မော်ဒယ်နှစ်ခုစလုံး အဆင်ပြေသည်)
- [ ] Cell 22 တွင် တုံ့ပြန်ချိန်တန်ဖိုးများနှင့်အတူ နှိုင်းယှဉ်မှု ပြီးဆုံးသည်
- [ ] Cell 24 ၏ အတည်ပြုချက်တွင် 🎉 စစ်ဆေးမှုအားလုံး အောင်မြင်ကြောင်း ပြသည်!

### ခန့်မှန်းကြာချိန်
- **ပထမဆုံးအကြိမ် လုပ်ဆောင်မှု:** 5-10 မိနစ် (မော်ဒယ်များ ဒေါင်းလုဒ်လုပ်ချိန် အပါအဝင်)
- **နောက်ပိုင်း လုပ်ဆောင်မှုများ:** 1-2 မိနစ်

---

## Session 05: Multi-Agent Orchestrator

### ရည်ရွယ်ချက်
Foundry Local SDK ကို အသုံးပြု၍ အေးဂျင့်များစွာ ပူးပေါင်းလုပ်ဆောင်ပုံကို ပြသသည် - အေးဂျင့်များသည် ပိုမိုကောင်းမွန်သော ရလဒ်များရရှိရန် အတူတကွ လုပ်ဆောင်သည်။

### အမြန်သတ်မှတ်ပြင်ဆင်မှု

```bash
# Start service
foundry server start

# Load models
foundry run phi-4-mini  # Primary model
foundry run qwen2.5-7b  # Optional: higher quality editor
```

### Notebook ကို လုပ်ဆောင်ခြင်း

1. **ဖွင့်ပါ** `session05_agents_orchestrator.ipynb`
2. **Kernel ကို ပြန်စတင်ပါ**
3. **ဆဲလ်အားလုံးကို လုပ်ဆောင်ပါ** အစဉ်လိုက်

### အဓိက သတ်မှတ်ချက်များ

**မူလသတ်မှတ်ပြင်ဆင်မှု (အေးဂျင့်နှစ်ခုစလုံးအတွက် မော်ဒယ်တစ်မျိုးတည်း):**
```python
PRIMARY_ALIAS = 'phi-4-mini'
EDITOR_ALIAS = 'phi-4-mini'  # Uses same model
```

**အဆင့်မြင့် သတ်မှတ်ပြင်ဆင်မှု (မော်ဒယ်အမျိုးမျိုး):**
```python
import os
os.environ['AGENT_MODEL_PRIMARY'] = 'phi-4-mini'     # Fast for research
os.environ['AGENT_MODEL_EDITOR'] = 'qwen2.5-7b'      # High quality for editing
```

### ဖွဲ့စည်းပုံ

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

### မျှော်မှန်းထားသော ရလဒ်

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

### ထပ်မံတိုးချဲ့မှုများ

**အေးဂျင့်များ ထပ်ထည့်ပါ:**
```python
critic = Agent(
    name='Critic',
    system='Review content for accuracy',
    client=client,
    model_id=model_id
)
```

**အစုလိုက် စမ်းသပ်ခြင်း:**
```python
test_questions = [
    "What are benefits of local AI?",
    "How does RAG improve accuracy?",
]

for q in test_questions:
    result = pipeline(q, verbose=False)
    print(result['final'])
```

### ခန့်မှန်းကြာချိန်
- **ပထမဆုံးအကြိမ် လုပ်ဆောင်မှု:** 3-5 မိနစ်
- **နောက်ပိုင်း လုပ်ဆောင်မှုများ:** မေးခွန်းတစ်ခုလျှင် 1-2 မိနစ်

---

## Session 06: ရည်ရွယ်ချက်အခြေပြု မော်ဒယ်လမ်းကြောင်းရွေးချယ်ခြင်း

### ရည်ရွယ်ချက်
သိရှိထားသော ရည်ရွယ်ချက်အပေါ် မူတည်၍ prompt များကို အထူးပြုမော်ဒယ်များထံ ဉာဏ်ရည်ထက်မြက်စွာ လမ်းကြောင်းရွေးချယ်ပေးပါသည်။

### အမြန်သတ်မှတ်ပြင်ဆင်မှု

```bash
# Start service
foundry server start

# Load all routing models (CPU variants recommended)
foundry run qwen3-0.6b
foundry run phi-4-mini
foundry run phi-3.5-mini
```

**မှတ်ချက်:** အများဆုံး ကိုက်ညီအသုံးပြုနိုင်စေရန် Session 06 တွင် CPU မော်ဒယ်များကို မူလအဖြစ် သတ်မှတ်ထားသည်။

### Notebook ကို လုပ်ဆောင်ခြင်း

1. **ဖွင့်ပါ** `session06_models_router.ipynb`
2. **Kernel ကို ပြန်စတင်ပါ**
3. **ဆဲလ်အားလုံးကို လုပ်ဆောင်ပါ** အစဉ်လိုက်

### အဓိက သတ်မှတ်ချက်များ

**မူလကတ်တလောက် (CPU မော်ဒယ်များ):**
```python
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

**အခြားရွေးချယ်စရာ (GPU မော်ဒယ်များ):**
```python
# Uncomment GPU catalog in Cell #6 if you have sufficient VRAM (8GB+)
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

### ရည်ရွယ်ချက် ရှာဖွေသိရှိခြင်း

လမ်းကြောင်းရွေးချယ်ကိရိယာသည် ရည်ရွယ်ချက်ကို ရှာဖွေရန် regex ပုံစံများကို အသုံးပြုသည်:

| ရည်ရွယ်ချက် | ပုံစံ ဥပမာများ | လမ်းကြောင်းပို့သည့်နေရာ |
|--------|-----------------|-----------|
| `code` | "refactor", "implement function" | phi-3.5-mini |
| `classification` | "categorize", "classify this" | qwen2.5-0.5b |
| `summarize` | "summarize", "tl;dr" | qwen3-0.6b |
| `general` | အခြားအားလုံး | qwen3-0.6b |

### မျှော်မှန်းထားသော ရလဒ်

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

### စိတ်ကြိုက်ပြင်ဆင်ခြင်း

**စိတ်ကြိုက်ရည်ရွယ်ချက် ထည့်ပါ:**
```python
import re

# Add to RULES
RULES.append((re.compile('translate|翻译', re.I), 'translation'))

# Add capability to catalog
CATALOG['qwen3-0.6b']['capabilities'].append('translation')
```

**တိုကင်ခြေရာခံခြင်းကို ဖွင့်ပါ:**
```python
import os
os.environ['SHOW_USAGE'] = '1'
```

### GPU မော်ဒယ်များသို့ ပြောင်းခြင်း

သင့်တွင် VRAM 8GB နှင့်အထက် ရှိပါက:

1. တွင် **Cell #6**, CPU ကတ်တလောက်ကို မှတ်ချက်အဖြစ် ပိတ်ထားပါ
2. GPU ကတ်တလောက်၏ မှတ်ချက်ကို ဖယ်ရှားပါ
3. GPU မော်ဒယ်များကို ဖွင့်ပါ:
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-0.5b
   foundry run phi-3.5-mini
   ```
4. Kernel ကို ပြန်စတင်ပြီး notebook ကို ပြန်လုပ်ဆောင်ပါ

### ခန့်မှန်းကြာချိန်
- **ပထမဆုံးအကြိမ် လုပ်ဆောင်မှု:** 5-10 မိနစ် (မော်ဒယ်ဖွင့်ချိန်)
- **နောက်ပိုင်း လုပ်ဆောင်မှုများ:** စမ်းသပ်မှုတစ်ခုလျှင် 30-60 စက္ကန့်

---

## ပတ်ဝန်းကျင် ကိန်းရှင်များ

### ကမ္ဘာလုံးဆိုင်ရာ သတ်မှတ်ချက်များ

Jupyter ကို မစတင်မီ သတ်မှတ်ပါ/VS Code:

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

### Notebook အတွင်း သတ်မှတ်ပြင်ဆင်ခြင်း

မည်သည့် notebook မဆို အစတွင် သတ်မှတ်ပါ:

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

## အသုံးများသော ညွှန်ကြားချက်များ

### ဝန်ဆောင်မှု စီမံခန့်ခွဲမှု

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

### မော်ဒယ် စီမံခန့်ခွဲမှု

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

### Endpoint များကို စမ်းသပ်ခြင်း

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

### ရောဂါရှာဖွေရေး ညွှန်ကြားချက်များ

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

## အကောင်းဆုံး လုပ်ဆောင်နည်းများ

### မည်သည့် Notebook ကိုမျှ မစတင်မီ

1. **ဝန်ဆောင်မှု လုပ်ဆောင်နေကြောင်း စစ်ဆေးပါ:**
   ```bash
   foundry server status
   ```

2. **မော်ဒယ်များ ဖွင့်ထားကြောင်း အတည်ပြုပါ:**
   ```bash
   foundry model list
   ```

3. **Notebook kernel ကို ပြန်စတင်ပါ** ပြန်လည်လုပ်ဆောင်ပါက

4. **ရလဒ်အားလုံးကို ရှင်းလင်းပါ** အစမှ စတင်လုပ်ဆောင်ရန်

### ရင်းမြစ်များကို စီမံခန့်ခွဲခြင်း

1. **မူလအားဖြင့် CPU မော်ဒယ်များကို အသုံးပြုပါ** ကိုက်ညီအသုံးပြုနိုင်ရန်
2. **GPU မော်ဒယ်များသို့ ပြောင်းပါ** VRAM 8GB နှင့်အထက် ရှိမှသာ
3. **အခြား GPU အက်ပ်များကို ပိတ်ပါ** မလုပ်ဆောင်မီ
4. **ဝန်ဆောင်မှုကို ဆက်လက်ဖွင့်ထားပါ** notebook အစည်းအဝေးများအကြား
5. **ရင်းမြစ်အသုံးပြုမှုကို စောင့်ကြည့်ပါ** Task Manager ဖြင့် / nvidia-smi

### ပြဿနာဖြေရှင်းခြင်း

1. **အမြဲတမ်း ဝန်ဆောင်မှုကို ဦးစွာစစ်ဆေးပါ** ကုဒ်ကို အမှားရှာဖွေခြင်းမပြုမီ
2. **Kernel ကို ပြန်စတင်ပါ** ဟောင်းနေသော သတ်မှတ်ချက်များကို တွေ့ပါက
3. **ရောဂါရှာဖွေရေးဆဲလ်များကို ပြန်လုပ်ဆောင်ပါ** ပြောင်းလဲမှုတစ်ခုခု ပြုလုပ်ပြီးနောက်
4. **မော်ဒယ်အမည်များကို စစ်ဆေးပါ** ဖွင့်ထားသော မော်ဒယ်နှင့် ကိုက်ညီပါစေ
5. **Endpoint port ကို အတည်ပြုပါ** ဝန်ဆောင်မှုအခြေအနေနှင့် ကိုက်ညီပါစေ

---

## အမြန်ကိုးကားရန်: မော်ဒယ်အမည်ပြောင်များ

### အသုံးများသော မော်ဒယ်များ

| အမည်ပြောင် | အရွယ်အစား | အကောင်းဆုံးအသုံးပြုရန် | RAM/VRAM | မျိုးကွဲများ |
|-------|------|----------|----------|----------|
| `phi-4-mini` | ~4B | ယေဘုယျ စကားပြောဆိုမှု၊ အကျဉ်းချုပ်ရေးခြင်း | 4-6GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `phi-3.5-mini` | ~3.5B | ကုဒ်ဖန်တီးခြင်း၊ ပြန်လည်ပြင်ဆင်ခြင်း | 3-5GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `qwen2.5-1.5b` | ~3B | ယေဘုယျလုပ်ငန်းများ၊ ထိရောက်မှုရှိ | 3-4GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-1.5b` | ~1.5B | မြန်ဆန်၊ ရင်းမြစ်အသုံးပြုမှုနည်း | 2-3GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-0.5b` | ~0.5B | အမျိုးအစားခွဲခြားခြင်း၊ ရင်းမြစ်အသုံးပြုမှု အနည်းဆုံး | 1-2GB | `-cpu`, `-cuda-gpu` |

### မျိုးကွဲအမည်ပေးခြင်း

- **အခြေခံအမည်** (ဥပမာ `phi-4-mini`): သင့်ဟာ့ဒ်ဝဲအတွက် အကောင်းဆုံးမျိုးကွဲကို အလိုအလျောက် ရွေးချယ်ပေးသည်
- **`-cpu`**: CPU အတွက် အကောင်းဆုံးဖြစ်အောင် ပြုလုပ်ထားပြီး နေရာတိုင်းတွင် အလုပ်လုပ်သည်
- **`-cuda-gpu`**: NVIDIA GPU အတွက် အကောင်းဆုံးဖြစ်အောင် ပြုလုပ်ထားပြီး VRAM 8GB နှင့်အထက် လိုအပ်သည်
- **`-npu`**: Qualcomm NPU အတွက် အကောင်းဆုံးဖြစ်အောင် ပြုလုပ်ထားပြီး NPU driver များ လိုအပ်သည်

**အကြံပြုချက်:** အခြေခံအမည်များကို အသုံးပြုပါ (နောက်ဆက်မပါဘဲ) အကောင်းဆုံးမျိုးကွဲကို Foundry Local က အလိုအလျောက် ရွေးချယ်ပေးစေရန်။

---

## အောင်မြင်ကြောင်း ညွှန်ပြချက်များ

အောက်ပါတို့ကို တွေ့ရပါက အသင့်ဖြစ်ပါပြီ:

✅ `foundry server status` "running" ဟု ပြသသည်
✅ `foundry model list` လိုအပ်သော မော်ဒယ်များကို ပြသသည်
✅ မှန်ကန်သော endpoint တွင် ဝန်ဆောင်မှုကို အသုံးပြုနိုင်သည်
✅ Health check က 200 OK ပြန်ပေးသည်
✅ Notebook ရောဂါရှာဖွေရေးဆဲလ်များ အောင်မြင်သည်
✅ ရလဒ်တွင် ချိတ်ဆက်မှု အမှားများ မရှိပါ

---

## အကူအညီ ရယူရန်

### စာရွက်စာတမ်းများ
- **အဓိက Repository**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **CLI ကိုးကားချက်**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **ပြဿနာဖြေရှင်းခြင်း**: ကြည့်ပါ `troubleshooting.md` ဤလမ်းညွှန်တွင်

### GitHub ပြဿနာများ
- https://github.com/microsoft/Foundry-Local/issues
- https://github.com/microsoft/edgeai-for-beginners/issues

---

**နောက်ဆုံး အပ်ဒိတ်:** 2025 ခုနှစ် အောက်တိုဘာ 8 ရက်
**ဗားရှင်း:** Workshop Notebooks 2.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->