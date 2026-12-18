# Workshop Notebooks - ပြဿနာဖြေရှင်းခြင်း လမ်းညွှန်

## မာတိကာ

- [အဖြစ်များသော ပြဿနာများနှင့် ဖြေရှင်းနည်းများ](#common-issues-and-solutions)
- [Session 04 ဆိုင်ရာ ပြဿနာများ](#session-04-specific-issues)
- [Session 05 ဆိုင်ရာ ပြဿနာများ](#session-05-specific-issues)
- [Session 06 ဆိုင်ရာ ပြဿနာများ](#session-06-specific-issues)
- [ဟာ့ဒ်ဝဲဆိုင်ရာ ပြဿနာများ](#hardware-specific-issues)
- [စစ်ဆေးရှာဖွေရေး ကွန်မန်းများ](#diagnostic-commands)
- [အကူအညီ ရယူခြင်း](#getting-help)

---

## အဖြစ်များသော ပြဿနာများနှင့် ဖြေရှင်းနည်းများ

### 🔴 CUDA မမ်မိုရီ မလုံလောက်ခြင်း

**အမှားစာတို:**
```
CUDA failure 2: out of memory
```

**အရင်းခံအကြောင်းရင်း:** မော်ဒယ်ကို တင်ရန် GPU တွင် VRAM မလုံလောက်ပါ။

**ဖြေရှင်းနည်းများ:**

#### ရွေးချယ်စရာ ၁: CPU ဗားရှင်းများကို အသုံးပြုပါ (အကြံပြုထားသည်)
```python
# In your notebook, update the CATALOG to use CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

#### ရွေးချယ်စရာ ၂: GPU တွင် ပိုသေးငယ်သော မော်ဒယ်များကို အသုံးပြုပါ
```python
# Use only the smallest model
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['general','code','summarize','classification'],'priority':1},
}
```

#### ရွေးချယ်စရာ ၃: GPU မမ်မိုရီကို ရှင်းလင်းပါ
```bash
# Close other GPU-intensive applications
# Check GPU memory usage
nvidia-smi

# Restart Foundry Local service
foundry server stop
foundry server start
```

#### ရွေးချယ်စရာ ၄: GPU မမ်မိုရီကို တိုးမြှင့်ပါ (ဖြစ်နိုင်ပါက)
- ဘရောက်ဇာတက်ဘ်များ၊ ဗီဒီယိုတည်းဖြတ်ရေးဆော့ဖ်ဝဲများ သို့မဟုတ် အခြား GPU အက်ပ်များကို ပိတ်ပါ
- Windows ရုပ်ထွက်အကျိုးသက်ရောက်မှုများကို လျှော့ချပါ
- ပေါင်းစပ် GPU နှင့် သီးခြား GPU ရှိပါက သီးခြား GPU ကို အသုံးပြုပါ

---

### 🔴 APIConnectionError: ချိတ်ဆက်မှု အမှား

**အမှားစာတို:**
```
APIConnectionError: Connection error
[Retry 1/2] Setup failed for 'phi-4-mini': APIConnectionError: Connection error.
```

**အရင်းခံအကြောင်းရင်း:** Foundry Local ဝန်ဆောင်မှုသည် လုပ်ဆောင်နေခြင်း မရှိပါ သို့မဟုတ် ဝင်ရောက်အသုံးပြု၍ မရပါ။

**ဖြေရှင်းနည်းများ:**

#### အဆင့် ၁: ဝန်ဆောင်မှုအခြေအနေကို စစ်ဆေးပါ
```bash
foundry server status
```

#### အဆင့် ၂: ရပ်နေပါက ဝန်ဆောင်မှုကို စတင်ပါ
```bash
foundry server start
```

#### အဆင့် ၃: Endpoint ကို အတည်ပြုပါ
```bash
# Check what port the service is using
foundry server status

# Test with curl (adjust port if different)
curl http://localhost:<port>/health
curl http://localhost:<port>/health
```

#### အဆင့် ၄: လိုအပ်သော မော်ဒယ်များကို တင်ပါ
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### အဆင့် ၅: Notebook Kernel ကို ပြန်လည်စတင်ပါ
ဝန်ဆောင်မှုကို စတင်ပြီး မော်ဒယ်များကို တင်ပြီးနောက် notebook kernel ကို ပြန်လည်စတင်ကာ ဆဲလ်အားလုံးကို ပြန်လည်လုပ်ဆောင်ပါ။

---

### 🔴 Catalog တွင် မော်ဒယ်ကို ရှာမတွေ့ပါ

**အမှားစာတို:**
```
ValueError: Model phi-3.5-mini not found in the catalog.
[ERROR] Model 'phi-4-mini' not found in the catalog
```

**အရင်းခံအကြောင်းရင်း:** မော်ဒယ်ကို Foundry Local တွင် ဒေါင်းလုဒ်လုပ်ထားခြင်း သို့မဟုတ် တင်ထားခြင်း မရှိပါ။

**ဖြေရှင်းနည်းများ:**

#### ရွေးချယ်စရာ ၁: မော်ဒယ်များကို ဒေါင်းလုဒ်လုပ်ပြီး တင်ပါ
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

#### ရွေးချယ်စရာ ၂: အလိုအလျောက်ရွေးချယ်မှုမုဒ်ကို အသုံးပြုပါ
အခြေခံမော်ဒယ်အမည်များကို အသုံးပြုရန် သင်၏ CATALOG ကို အပ်ဒိတ်လုပ်ပါ (မပါဘဲ `-cpu` နောက်ဆက်):

```python
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

Foundry Local SDK သည် အကောင်းဆုံးဗားရှင်းကို အလိုအလျောက် ရွေးချယ်ပေးမည် (CPU၊ GPU သို့မဟုတ် NPU) သင့်ဟာ့ဒ်ဝဲအတွက်။

---

### 🔴 HttpResponseError: 500 - မော်ဒယ်တင်ရန် မအောင်မြင်ပါ

**အမှားစာတို:**
```
HttpResponseError: 500 - Failed loading model
```

**အရင်းခံအကြောင်းရင်း:** မော်ဒယ်ဖိုင် ပျက်စီးနေခြင်း သို့မဟုတ် ဟာ့ဒ်ဝဲနှင့် ကိုက်ညီမှု မရှိခြင်း။

**ဖြေရှင်းနည်းများ:**

#### မော်ဒယ်ကို ပြန်ဒေါင်းလုဒ်လုပ်ပါ
```bash
# Remove corrupted model
foundry cache remove phi-3.5-mini

# Download fresh copy
foundry model download phi-3.5-mini
```

#### အခြားဗားရှင်းကို အသုံးပြုပါ
```bash
# Try CPU variant instead
foundry run phi-3.5-mini
```

---

### 🔴 ImportError: မော်ဂျူး မတွေ့ပါ

**အမှားစာတို:**
```
ModuleNotFoundError: No module named 'foundry_local_sdk'
```

**အရင်းခံအကြောင်းရင်း:** foundry-local-sdk ပက်ကေ့ဂျ်ကို ထည့်သွင်းထားခြင်း မရှိပါ။

**ဖြေရှင်းနည်းများ:**

```bash
# Install SDK
pip install foundry-local-sdk==2.5.0

# Verify installation
pip show foundry-local-sdk
python -c "from foundry_local_sdk import Configuration, FoundryLocalManager; print('SDK OK')"
```

---

### 🔴 ပထမတောင်းဆိုမှု နှေးကွေးခြင်း

**လက္ခဏာ:** ပထမဆုံး completion လုပ်ဆောင်ရန် စက္ကန့် ၃၀ ကျော်ကြာသော်လည်း နောက်ပိုင်းတောင်းဆိုမှုများမှာ မြန်ဆန်သည်။

**အရင်းခံအကြောင်းရင်း:** ဤသည်မှာ ပုံမှန်ဖြစ်စဉ်ဖြစ်သည် — ပထမဆုံးတောင်းဆိုမှုတွင် ဝန်ဆောင်မှုက မော်ဒယ်ကို မမ်မိုရီထဲသို့ တင်နေခြင်းဖြစ်သည်။

**ဖြေရှင်းနည်းများ:**

#### မော်ဒယ်များကို ကြိုတင်တင်ပါ
```bash
# Download models you'll use before running notebooks
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the models you need
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

#### ဝန်ဆောင်မှုကို ဆက်လက်လည်ပတ်နေစေပါ
```bash
# Start service manually and leave it running
foundry server start
```

---

## Session 04 ဆိုင်ရာ ပြဿနာများ

### Port ပြင်ဆင်သတ်မှတ်မှု မှားယွင်းခြင်း

**ပြဿနာ:** Notebook သည် ခေတ်မမီတော့သော သို့မဟုတ် မမှန်ကန်သော endpoint ကို အသုံးပြုနေသည်။

**ဖြေရှင်းနည်း:**

1. Foundry Local အသုံးပြုနေသော endpoint ကို စစ်ဆေးပါ-
```bash
foundry server status
# Use the URL shown in the status output.
```

2. Notebook ရှိ Cell 10 ကို အပ်ဒိတ်လုပ်ပါ-
```python
ENDPOINT = os.getenv('FOUNDRY_LOCAL_ENDPOINT', 'http://localhost:<port>/v1')
# Replace <port> with your actual port
```

3. Kernel ကို ပြန်လည်စတင်ပြီး ဆဲလ် 6၊ 8၊ 10၊ 12၊ 16၊ 20၊ 22 တို့ကို ပြန်လည်လုပ်ဆောင်ပါ

---

### မော်ဒယ်ရွေးချယ်မှု မှားယွင်းခြင်း

**ပြဿနာ:** Notebook တွင် qwen2.5-1.5b အစား gpt-oss-20b သို့မဟုတ် qwen2.5-7b ကို ပြသနေသည်

**ဖြေရှင်းနည်း:**

1. Notebook kernel ကို ပြန်လည်စတင်ပါ (ယခင် variable အခြေအနေကို ရှင်းလင်းပေးသည်)
2. Cell 10 ကို ပြန်လည်လုပ်ဆောင်ပါ (မော်ဒယ်အမည်ပြောင်များကို သတ်မှတ်ပါ)
3. Cell 12 ကို ပြန်လည်လုပ်ဆောင်ပါ (ပြင်ဆင်သတ်မှတ်မှုကို ပြသပါ)
4. **အတည်ပြုပါ:** Cell 12 တွင် ပြသသင့်သည် `LLM Model: qwen2.5-1.5b`

---

### စစ်ဆေးရေးဆဲလ် မအောင်မြင်ခြင်း

**ပြဿနာ:** Cell 16 တွင် "❌ Foundry Local ဝန်ဆောင်မှုကို ရှာမတွေ့ပါ!"

**ဖြေရှင်းနည်း:**

1. ဝန်ဆောင်မှု လည်ပတ်နေကြောင်း အတည်ပြုပါ-
```bash
foundry server status
```

2. endpoint ကို ကိုယ်တိုင် စမ်းသပ်ပါ-
```bash
curl http://localhost:<port>/v1/models
```

3. curl အလုပ်လုပ်သော်လည်း notebook အလုပ်မလုပ်ပါက-
   - Notebook kernel ကို ပြန်လည်စတင်ပါ
   - ဆဲလ်များကို အစဉ်လိုက် ပြန်လည်လုပ်ဆောင်ပါ- 6၊ 8၊ 10၊ 12၊ 14၊ 16

4. curl မအောင်မြင်ပါက-
   - ဝန်ဆောင်မှုကို စတင်ပါ- `foundry server start`
   - မော်ဒယ်များကို တင်ပါ- `foundry run phi-4-mini` နှင့် `foundry run qwen2.5-1.5b`

---

### ကြိုတင်စစ်ဆေးမှု မအောင်မြင်ခြင်း

**ပြဿနာ:** စစ်ဆေးမှု အောင်မြင်သော်လည်း Cell 20 တွင် ချိတ်ဆက်မှု အမှားများ ပြနေသည်

**ဖြေရှင်းနည်း:**

1. မော်ဒယ်များ တင်ထားခြင်းရှိမရှိ စစ်ဆေးပါ-
```bash
foundry model list
# Should show phi-4-mini and qwen2.5-1.5b
```

2. မော်ဒယ်များ မရှိပါက-
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

3. မော်ဒယ်များ တင်ပြီးနောက် Cell 20 ကို ပြန်လည်လုပ်ဆောင်ပါ

---

### နှိုင်းယှဉ်မှုတွင် None တန်ဖိုးများ ပြသခြင်း

**ပြဿနာ:** Cell 22 ပြီးဆုံးသော်လည်း latency ကို None ဟု ပြသနေသည်

**ဖြေရှင်းနည်း:**

1. ကြိုတင်စစ်ဆေးမှုကို အရင်အောင်မြင်ထားကြောင်း စစ်ဆေးပါ (Cell 20)
2. Cell 22 ကို ပြန်လည်လုပ်ဆောင်ပါ — ပထမဆုံးတောင်းဆိုမှုတွင် မော်ဒယ်များကို အဆင်သင့်ဖြစ်အောင် လုပ်ဆောင်ရန် လိုအပ်နိုင်သည်
3. မော်ဒယ်နှစ်ခုစလုံး တင်ထားကြောင်း အတည်ပြုပါ- `foundry model list`

---

## Session 05 ဆိုင်ရာ ပြဿနာများ

### Agent က မော်ဒယ်မှား အသုံးပြုခြင်း

**ပြဿနာ:** Agent သည် မျှော်မှန်းထားသော မော်ဒယ်ကို အသုံးမပြုပါ

**ဖြေရှင်းနည်း:**

ပြင်ဆင်သတ်မှတ်မှုကို အတည်ပြုပါ-
```python
# Check which models are assigned
print(f"Researcher: {researcher.model_id}")
print(f"Editor: {editor.model_id}")
```

မော်ဒယ်များ မမှန်ပါက kernel ကို ပြန်လည်စတင်ပါ။

---

### မမ်မိုရီအတွင်း ဆက်စပ်အချက်အလက် ပြည့်လျှံခြင်း

**ပြဿနာ:** အချိန်ကြာလာသည်နှင့်အမျှ Agent ၏ တုံ့ပြန်မှုများ အရည်အသွေးကျဆင်းလာသည်

**ဖြေရှင်းနည်း:** အလိုအလျောက် ကိုင်တွယ်ပြီးဖြစ်သည် — Agent များသည် မမ်မိုရီထဲတွင် နောက်ဆုံးစာတို ၆ ခုကိုသာ ထိန်းသိမ်းထားသည်။

---

## Session 06 ဆိုင်ရာ ပြဿနာများ

### CPU နှင့် GPU မော်ဒယ် ရောထွေးခြင်း

**ပြဿနာ:** မူလပြင်ဆင်သတ်မှတ်မှုကို အသုံးပြုသောအခါ CUDA အမှားများ ရရှိနေသည်

**ဖြေရှင်းနည်း:** ယခု မူလပြင်ဆင်သတ်မှတ်မှုတွင် CPU မော်ဒယ်များကို အသုံးပြုထားသည်။ CUDA အမှားများ တွေ့ပါက-

1. မူလ CPU catalog ကို အသုံးပြုနေကြောင်း အတည်ပြုပါ-
```python
# Cell should show CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

2. Kernel ကို ပြန်လည်စတင်ပြီး ဆဲလ်အားလုံးကို ပြန်လည်လုပ်ဆောင်ပါ

---

### ရည်ရွယ်ချက်ကို သိရှိခြင်း အလုပ်မလုပ်ခြင်း

**ပြဿနာ:** Prompt များကို မော်ဒယ်မှားသို့ လမ်းကြောင်းပြောင်းပို့နေသည်

**ဖြေရှင်းနည်း:**

ရည်ရွယ်ချက်သိရှိမှုကို စမ်းသပ်ပါ-
```python
# Run the intent detection test cell
for prompt in test_prompts:
    intent = detect_intent(prompt)
    print(f"{prompt[:50]}... → {intent}")
```

ပုံစံများကို ချိန်ညှိရန် လိုအပ်ပါက RULES ကို အပ်ဒိတ်လုပ်ပါ။

---

## ဟာ့ဒ်ဝဲဆိုင်ရာ ပြဿနာများ

### NVIDIA GPU

**GPU အခြေအနေကို စစ်ဆေးပါ:**
```bash
nvidia-smi
```

**အဖြစ်များသော ပြဿနာများ:**
- **Driver ခေတ်မမီတော့ခြင်း**: NVIDIA driver များကို အပ်ဒိတ်လုပ်ပါ
- **CUDA ဗားရှင်း မကိုက်ညီခြင်း**: Foundry Local ကို ပြန်လည်ထည့်သွင်းပါ
- **GPU မမ်မိုရီ အပိုင်းပိုင်းကွဲနေခြင်း**: စနစ်ကို ပြန်လည်စတင်ပါ

### Qualcomm NPU

**NPU အခြေအနေကို စစ်ဆေးပါ:**
```bash
foundry device info
```

**အဖြစ်များသော ပြဿနာများ:**
- **NPU driver များ ထည့်သွင်းမထားခြင်း**: Qualcomm NPU driver များကို ထည့်သွင်းပါ
- **NPU ဗားရှင်း မရရှိနိုင်ခြင်း**: CPU ဗားရှင်းကို အသုံးပြုပါ
- **Windows ဗားရှင်း အလွန်ဟောင်းနေခြင်း**: နောက်ဆုံးထွက် Windows 11 သို့ အပ်ဒိတ်လုပ်ပါ

### CPU သာရှိသော စနစ်များ

**အကြံပြုထားသော မော်ဒယ်များ:**
```python
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','general'],'priority':2},
}
```

**စွမ်းဆောင်ရည်ဆိုင်ရာ အကြံပြုချက်များ:**
- အသေးငယ်ဆုံး မော်ဒယ်များကို အသုံးပြုပါ
- လျှော့ချပါ max_tokens
- ပထမဆုံးတောင်းဆိုမှုအတွက် စောင့်ဆိုင်းချိန် ပိုပေးပါ

---

## စစ်ဆေးရှာဖွေရေး ကွန်မန်းများ

### အရာအားလုံးကို စစ်ဆေးပါ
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

### Python တွင်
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

## အကူအညီ ရယူခြင်း

### ၁။ မှတ်တမ်းများကို စစ်ဆေးပါ
```bash
# Windows
foundry server logs

# Or check Windows Event Viewer
# Application Logs -> Microsoft-FoundryLocal
```

### ၂။ GitHub ပြဿနာများ
- ရှိပြီးသား ပြဿနာများကို ရှာဖွေပါ- https://github.com/microsoft/Foundry-Local/issues
- အောက်ပါတို့ပါဝင်သော ပြဿနာအသစ်တစ်ခု ဖန်တီးပါ-
  - အမှားစာတို (စာသားအပြည့်အစုံ)
  - ၏ ရလဒ် `foundry server status`
  - ၏ ရလဒ် `foundry --version`
  - GPU/NPU အချက်အလက် (nvidia-smi စသည်တို့။)
  - ပြန်လည်ဖြစ်ပေါ်စေရန် အဆင့်များ

### ၃။ စာရွက်စာတမ်းများ
- **ပင်မ Repository**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **CLI ကိုးကားလမ်းညွှန်**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **ပြဿနာဖြေရှင်းခြင်း**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-troubleshooting.md

---

## အမြန်ပြင်ဆင်ရန် စစ်ဆေးစာရင်း

အဆင်မပြေသည့်အခါ ဤအဆင့်များကို အစဉ်လိုက် စမ်းကြည့်ပါ-

- [ ] ဝန်ဆောင်မှု လည်ပတ်နေကြောင်း စစ်ဆေးပါ- `foundry server status`
- [ ] ဝန်ဆောင်မှုကို ပြန်လည်စတင်ပါ- `foundry server stop && foundry server start`
- [ ] မော်ဒယ် ရှိကြောင်း အတည်ပြုပါ- `foundry model list | grep phi-4-mini`
- [ ] လိုအပ်သော မော်ဒယ်များကို တင်ပါ- `foundry run phi-4-mini`
- [ ] GPU မမ်မိုရီကို စစ်ဆေးပါ- `nvidia-smi` (NVIDIA ဖြစ်ပါက)
- [ ] ဥပမာ CPU သုံးနိုင်သော အခြေခံအမည်ပြောင်တစ်ခုကို အသုံးပြုပါ `qwen3-0.6b`; catalog ကို ဗားရှင်းရွေးချယ်ခွင့်ပေးပါ
- [ ] Notebook kernel ကို ပြန်လည်စတင်ပါ
- [ ] Notebook ရလဒ်များကို ရှင်းလင်းပြီး ဆဲလ်အားလုံးကို ပြန်လည်လုပ်ဆောင်ပါ
- [ ] SDK ကို ပြန်လည်ထည့်သွင်းပါ- `pip install --upgrade --force-reinstall foundry-local-sdk==2.5.0`
- [ ] စနစ်ကို ပြန်လည်စတင်ပါ (နောက်ဆုံးနည်းလမ်းအဖြစ်)

---

## ကြိုတင်ကာကွယ်ရေး အကြံပြုချက်များ

### အကောင်းဆုံး လုပ်ဆောင်နည်းများ

1. **ဝန်ဆောင်မှုကို အရင်ဆုံး အမြဲစစ်ဆေးပါ:**
   ```bash
   foundry server status
   ```

2. **မူလသတ်မှတ်အဖြစ် CPU ဗားရှင်းများကို အသုံးပြုပါ:**
   ```python
   CATALOG = {
       'qwen3-0.6b': {...},
       'qwen2.5-0.5b': {...},
   }
   ```

3. **Notebook များကို မလုပ်ဆောင်မီ မော်ဒယ်များကို ကြိုတင်တင်ပါ:**
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-1.5b
   ```

4. **ဝန်ဆောင်မှုကို ဆက်လက်လည်ပတ်နေစေပါ:**
   - မလိုအပ်ဘဲ ဝန်ဆောင်မှုကို ရပ်ပြီး/ပြန်စခြင်း မလုပ်ပါနှင့်
   - စက်ရှင်များကြားတွင် နောက်ကွယ်၌ လည်ပတ်နေစေပါ

5. **ရင်းမြစ်များကို စောင့်ကြည့်ပါ:**
   - မလုပ်ဆောင်မီ GPU မမ်မိုရီကို စစ်ဆေးပါ
   - မလိုအပ်သော GPU အက်ပ်များကို ပိတ်ပါ
   - Task Manager ကို အသုံးပြုပါ / nvidia-smi

6. **ပုံမှန် အပ်ဒိတ်လုပ်ပါ:**
   ```bash
   winget upgrade Microsoft.FoundryLocal
   pip install --upgrade foundry-local-sdk==2.5.0
   ```

---

**နောက်ဆုံးအပ်ဒိတ်:** ၂၀၂၅ ခုနှစ် အောက်တိုဘာ ၈ ရက်

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->