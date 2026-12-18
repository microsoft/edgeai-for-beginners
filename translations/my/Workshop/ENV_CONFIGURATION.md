# ပတ်ဝန်းကျင်ဆက်တင်များ လမ်းညွှန်

## ခြုံငုံသုံးသပ်ချက်

Workshop နမူနာများသည် ဖွဲ့စည်းပုံသတ်မှတ်ရန် ပတ်ဝန်းကျင်ကိန်းရှင်များကို အသုံးပြုပြီး၊ ၎င်းတို့ကို `.env` repository ၏ အမြစ်လမ်းကြောင်းရှိ ဖိုင်တွင် ဗဟိုပြုထားသည်။ ၎င်းကြောင့် ကုဒ်ကို မပြင်ဆင်ဘဲ လွယ်ကူစွာ စိတ်ကြိုက်ပြင်ဆင်နိုင်သည်။

## အမြန်စတင်ရန်

### ၁။ ကြိုတင်လိုအပ်ချက်များကို စစ်ဆေးပါ

```bash
# Check Foundry Local is installed
foundry --version

# Check service is running
foundry server status

# Load a model
foundry run qwen3-0.6b
```

### ၂။ ပတ်ဝန်းကျင်ကို ဖွဲ့စည်းသတ်မှတ်ပါ

ဖိုင် `.env` တွင် သင့်လျော်သော မူလဆက်တင်များကို ကြိုတင်ဖွဲ့စည်းသတ်မှတ်ထားပြီးဖြစ်သည်။ အသုံးပြုသူအများစုသည် မည်သည့်အရာမျှ ပြောင်းလဲရန် မလိုအပ်ပါ။

**ရွေးချယ်နိုင်သည်**: ဆက်တင်များကို ပြန်လည်သုံးသပ်ပြီး စိတ်ကြိုက်ပြင်ဆင်ပါ-
```bash
# Edit .env file
notepad .env  # Windows
nano .env     # macOS/Linux
```

### ၃။ ဖွဲ့စည်းသတ်မှတ်မှုကို အသုံးချပါ

**Python Script များအတွက်:**
```bash
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
# Environment variables automatically loaded
```

**Notebook များအတွက်:**
```python
# Restart kernel after .env changes
# Variables are loaded when cells execute
```

## ပတ်ဝန်းကျင်ကိန်းရှင်များ အကိုးအကား

### အဓိက ဖွဲ့စည်းသတ်မှတ်မှု

| ကိန်းရှင် | မူလတန်ဖိုး | ဖော်ပြချက် |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | `qwen3-0.6b` | နမူနာများအတွက် မူလမော်ဒယ် |
| `FOUNDRY_LOCAL_ENDPOINT` | (ဗလာ) | ရှိပြီးသား OpenAI နှင့် ကိုက်ညီသော ဝန်ဆောင်မှုသို့ ချိတ်ဆက်ပါ |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | ရွေးချယ်နိုင်သော ဒေသတွင်း SDK ဝဘ်ဝန်ဆောင်မှု ချိတ်ဆက်လိပ်စာ |
| `PYTHONPATH` | Workshop လမ်းကြောင်းများ | Python မော်ဂျူးရှာဖွေရေး လမ်းကြောင်း |

**သတ်မှတ်ရန် အချိန် FOUNDRY_LOCAL_ENDPOINT:**
- အဝေးရှိ Foundry Local instance
- loopback မဟုတ်သော host များအတွက် HTTPS ကို အသုံးပြုပါ။ HTTP ကို localhost သို့မဟုတ် loopback IP အတွက်သာ လက်ခံသည်။

**ဥပမာ:**
```bash
# Local custom bind port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Remote instance
FOUNDRY_LOCAL_ENDPOINT=https://192.168.1.50:<port>/v1
```

### စက်ရှင်အလိုက် ကိန်းရှင်များ

#### စက်ရှင် 02: RAG ပိုက်လိုင်း
| ကိန်းရှင် | မူလတန်ဖိုး | ရည်ရွယ်ချက် |
|----------|---------|---------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | Embedding မော်ဒယ် |
| `RAG_QUESTION` | ကြိုတင်ဖွဲ့စည်းသတ်မှတ်ထားသည် | စမ်းသပ်မေးခွန်း |

#### စက်ရှင် 03: စွမ်းဆောင်ရည်တိုင်းတာခြင်း
| ကိန်းရှင် | မူလတန်ဖိုး | ရည်ရွယ်ချက် |
|----------|---------|---------|
| `BENCH_MODELS` | `qwen3-0.6b,qwen2.5-0.5b` | စွမ်းဆောင်ရည်တိုင်းတာမည့် မော်ဒယ်များ |
| `BENCH_ROUNDS` | `3` | မော်ဒယ်တစ်ခုလျှင် အကြိမ်ရေ |
| `BENCH_PROMPT` | ကြိုတင်ဖွဲ့စည်းသတ်မှတ်ထားသည် | စမ်းသပ်ရန် prompt |
| `BENCH_STREAM` | `0` | ပထမ token ရောက်ရှိချိန်ကို တိုင်းတာပါ |

#### စက်ရှင် 04: မော်ဒယ်နှိုင်းယှဉ်ခြင်း
| ကိန်းရှင် | မူလတန်ဖိုး | ရည်ရွယ်ချက် |
|----------|---------|---------|
| `SLM_ALIAS` | `qwen3-0.6b` | ဘာသာစကားမော်ဒယ် အသေးစား |
| `LLM_ALIAS` | `qwen2.5-7b` | ဘာသာစကားမော်ဒယ် အကြီးစား |
| `COMPARE_PROMPT` | ကြိုတင်ဖွဲ့စည်းသတ်မှတ်ထားသည် | နှိုင်းယှဉ်ရန် prompt |
| `COMPARE_RETRIES` | `2` | ပြန်လည်ကြိုးစားမှု အကြိမ်ရေ |

#### စက်ရှင် 05: ကိုယ်စားလှယ်များစွာကို စီမံညှိနှိုင်းခြင်း
| ကိန်းရှင် | မူလတန်ဖိုး | ရည်ရွယ်ချက် |
|----------|---------|---------|
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | သုတေသီ ကိုယ်စားလှယ် မော်ဒယ် |
| `AGENT_MODEL_EDITOR` | `qwen3-0.6b` | တည်းဖြတ်သူ ကိုယ်စားလှယ် မော်ဒယ် |
| `AGENT_QUESTION` | ကြိုတင်ဖွဲ့စည်းသတ်မှတ်ထားသည် | စမ်းသပ်မေးခွန်း |

### ယုံကြည်စိတ်ချရမှု ဖွဲ့စည်းသတ်မှတ်မှု

| ကိန်းရှင် | မူလတန်ဖိုး | ရည်ရွယ်ချက် |
|----------|---------|---------|
| `SHOW_USAGE` | `1` | တိုကင်အသုံးပြုမှုကို ပရင့်ထုတ်ပါ |
| `RETRY_ON_FAIL` | `1` | ပြန်လည်ကြိုးစားမှု ယုတ္တိကို ဖွင့်ပါ |
| `RETRY_BACKOFF` | `1.0` | ပြန်လည်ကြိုးစားမှုကြား နှောင့်နှေးချိန် (စက္ကန့်) |

## အသုံးများသော ဖွဲ့စည်းသတ်မှတ်မှုများ

### ဖွံ့ဖြိုးရေး တပ်ဆင်မှု (အမြန်စမ်းသပ်ပြင်ဆင်ခြင်း)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen3-0.6b
BENCH_MODELS=qwen3-0.6b
SHOW_USAGE=1
```

### ထုတ်လုပ်ရေး တပ်ဆင်မှု (အရည်အသွေးကို ဦးစားပေးခြင်း)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen2.5-7b
AGENT_MODEL_PRIMARY=phi-4-mini
AGENT_MODEL_EDITOR=qwen2.5-7b
SHOW_USAGE=0
```

### စွမ်းဆောင်ရည်တိုင်းတာရန် တပ်ဆင်မှု
```bash
BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b,qwen2.5-7b
BENCH_ROUNDS=5
BENCH_STREAM=1
```

### ကိုယ်စားလှယ်များစွာအတွက် အထူးပြုသတ်မှတ်မှု
```bash
AGENT_MODEL_PRIMARY=qwen3-0.6b        # Small default model
AGENT_MODEL_EDITOR=qwen2.5-7b         # Quality for editing
```

### အဝေးမှ ဖွံ့ဖြိုးရေး
```bash
FOUNDRY_LOCAL_ENDPOINT=https://dev-server.local:<port>/v1
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
```

## အကြံပြုထားသော မော်ဒယ်များ

### အသုံးပြုမှုအလိုက်

**အထွေထွေသုံး:**
- `phi-4-mini` - အရည်အသွေးနှင့် မြန်နှုန်းကို မျှတစွာ ပေးစွမ်းသည်

**တုံ့ပြန်မှု မြန်ဆန်ခြင်း:**
- `qwen2.5-0.5b` - အလွန်မြန်ဆန်ပြီး အမျိုးအစားခွဲခြားခြင်းအတွက် ကောင်းမွန်သည်
- `phi-4-mini` - အရည်အသွေးကောင်းမွန်ပြီး မြန်ဆန်သည်

**အရည်အသွေးမြင့်:**
- `qwen2.5-7b` - အရည်အသွေးအကောင်းဆုံးဖြစ်သော်လည်း အရင်းအမြစ် ပိုမိုအသုံးပြုသည်
- `phi-4-mini` - အရည်အသွေးကောင်းမွန်ပြီး အရင်းအမြစ်အသုံးပြုမှု နည်းသည်

**ကုဒ်ထုတ်လုပ်ခြင်း:**
- `qwen2.5-coder-0.5b` - ကုဒ်အတွက် အထူးပြုထားသည်
- `phi-4-mini` - အထွေထွေသုံး ကုဒ်ရေးသားခြင်း

### ရရှိနိုင်သော အရင်းအမြစ်အလိုက်

**အရင်းအမြစ်နည်း (< RAM 8GB):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-0.5b
SLM_ALIAS=qwen2.5-0.5b
LLM_ALIAS=phi-4-mini
```

**အရင်းအမြစ် အလယ်အလတ် (RAM 8-16GB):**
```bash
FOUNDRY_LOCAL_ALIAS=phi-4-mini
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-7b
```

**အရင်းအမြစ်များစွာ (RAM 16GB နှင့်အထက်):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-7b
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-14b
```

## အဆင့်မြင့် ဖွဲ့စည်းသတ်မှတ်မှု

### စိတ်ကြိုက် endpoint များ

```bash
# Connect to an existing service
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>

# Remote staging service
FOUNDRY_LOCAL_ENDPOINT=https://staging.internal:<port>/v1

# Remote production service
FOUNDRY_LOCAL_ENDPOINT=https://prod.internal:<port>/v1

# To change the local SDK service's listening address instead:
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>
```

### Temperature နှင့် sampling (ကုဒ်တွင် အစားထိုးသတ်မှတ်ပါ)

```python
# In your scripts/notebooks
os.environ['TEMPERATURE'] = '0.7'
os.environ['TOP_P'] = '0.9'
```

### Azure OpenAI ပေါင်းစပ်တပ်ဆင်မှု

```bash
# Use local for development
FOUNDRY_LOCAL_ALIAS=phi-4-mini

# Configure Azure for production fallback
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
AZURE_OPENAI_API_KEY=your-key-here
```

Azure cloud နမူနာများသည် ယေဘုယျအသုံးပြုနိုင်ပြီဖြစ်သော Foundry Models v1 API ကို အသုံးပြုပြီး
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`တွင် ရက်စွဲပါ `api-version` ဆက်တင် မလိုအပ်ပါ။
ကြည့်ရှုပါ- [v1 API ဘဝစက်ဝန်း](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

## ပြဿနာဖြေရှင်းခြင်း

### ပတ်ဝန်းကျင်ကိန်းရှင်များ မတင်ထားပါ

**လက္ခဏာများ:**
- Script များက မော်ဒယ်မှားကို အသုံးပြုနေသည်
- ချိတ်ဆက်မှု အမှားများ
- ကိန်းရှင်များကို အသိအမှတ်မပြုပါ

**ဖြေရှင်းနည်းများ:**
```bash
# 1. Verify .env exists in repository root
ls -la .env  # macOS/Linux
dir .env     # Windows

# 2. Check file is not .env.txt (Windows)
# Ensure no hidden extension

# 3. For notebooks: Restart kernel
# Kernel > Restart

# 4. For scripts: Check working directory
pwd  # Should be in Workshop or repository root
```

### ဝန်ဆောင်မှု ချိတ်ဆက်မှုပြဿနာများ

**လက္ခဏာများ:**
- "Connection refused" အမှားများ
- "Service not available"
- အချိန်ကုန်ဆုံး အမှားများ

**ဖြေရှင်းနည်းများ:**
```bash
# 1. Check service status
foundry server status

# 2. Start if not running
foundry server start

# 3. Verify endpoint
# Check port in status output
foundry server status | grep "Port"

# 4. Update .env if needed
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>
```

### မော်ဒယ်ကို ရှာမတွေ့ပါ

**လက္ခဏာများ:**
- "Model not found" အမှားများ
- "Alias not recognized"

**ဖြေရှင်းနည်းများ:**
```bash
# 1. List available models
foundry model list

# 2. Load required model
foundry run phi-4-mini

# 3. Update .env with available model
FOUNDRY_LOCAL_ALIAS=<available-model>
```

### Import အမှားများ

**လက္ခဏာများ:**
- "Module not found" အမှားများ

**ဖြေရှင်းနည်းများ:**

```bash
# 1. Activate virtual environment
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# 2. Install dependencies
pip install -r requirements.txt
```

## ဖွဲ့စည်းသတ်မှတ်မှုကို စမ်းသပ်ခြင်း

### ပတ်ဝန်းကျင် တင်ထားမှုကို အတည်ပြုပါ

```python
# test_env.py
import os
from dotenv import load_dotenv

load_dotenv()

print("Core Configuration:")
print(f"  FOUNDRY_LOCAL_ALIAS: {os.getenv('FOUNDRY_LOCAL_ALIAS')}")
print(f"  FOUNDRY_LOCAL_ENDPOINT: {os.getenv('FOUNDRY_LOCAL_ENDPOINT') or 'auto'}")

print("\nSession 04:")
print(f"  SLM_ALIAS: {os.getenv('SLM_ALIAS')}")
print(f"  LLM_ALIAS: {os.getenv('LLM_ALIAS')}")

print("\nSession 05:")
print(f"  AGENT_MODEL_PRIMARY: {os.getenv('AGENT_MODEL_PRIMARY')}")
print(f"  AGENT_MODEL_EDITOR: {os.getenv('AGENT_MODEL_EDITOR')}")
```

### Foundry Local ချိတ်ဆက်မှုကို စမ်းသပ်ပါ

```python
# test_connection.py
import os
from foundry_local_sdk import Configuration, FoundryLocalManager

alias = os.getenv('FOUNDRY_LOCAL_ALIAS', 'qwen3-0.6b')
endpoint = os.getenv('FOUNDRY_LOCAL_BIND_URL', 'http://127.0.0.1:0').rstrip('/')
if endpoint.endswith('/v1'):
    endpoint = endpoint[:-3]

try:
    config = Configuration(
        app_name="edgeai-for-beginners-workshop",
        web=Configuration.WebService(urls=endpoint),
    )
    FoundryLocalManager.initialize(config)
    manager = FoundryLocalManager.instance
    model = manager.catalog.get_model(alias)
    if model is None:
        raise ValueError(f"Model {alias!r} was not found in the catalog")
    model.download()
    model.load()
    manager.start_web_service()
    print(f"✓ Connected to {manager.urls[0]}/v1")
    print(f"✓ Model: {model.id}")
except Exception as e:
    print(f"✗ Connection failed: {e}")
```

## လုံခြုံရေးဆိုင်ရာ အကောင်းဆုံးကျင့်ထုံးများ

### ၁။ လျှို့ဝှက်အချက်အလက်များကို Commit လုပ်ခြင်း ဘယ်တော့မှ မလုပ်ပါနှင့်

```bash
# .gitignore should include:
.env
.env.local
*.key
```

### ၂။ သီးခြား .env ဖိုင်များကို အသုံးပြုပါ

```bash
.env              # Default configuration
.env.local        # Local overrides (gitignored)
.env.production   # Production config (secure storage)
```

### ၃။ API Key များကို အလှည့်ကျ ပြောင်းလဲပါ

```bash
# For Azure OpenAI or other cloud services
# Regularly rotate keys and update .env
```

### ၄။ ပတ်ဝန်းကျင်အလိုက် ဖွဲ့စည်းသတ်မှတ်မှုကို အသုံးပြုပါ

```bash
# Connect to an existing development service
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1

# Or bind the local SDK web service to a custom port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Production (use secrets management)
FOUNDRY_LOCAL_ENDPOINT=${PROD_FOUNDRY_ENDPOINT}
```

## SDK စာရွက်စာတမ်းများ

- **အဓိက Repository**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **API စာရွက်စာတမ်းများ**: နောက်ဆုံးရအချက်အလက်များအတွက် SDK repository ကို စစ်ဆေးပါ

## နောက်ထပ် အရင်းအမြစ်များ

- `QUICK_START.md` - စတင်အသုံးပြုရန် လမ်းညွှန်
- `Workshop/samples/*/README.md` - နမူနာတစ်ခုချင်းစီအတွက် လမ်းညွှန်များ

---

**နောက်ဆုံးပြင်ဆင်သည့်ရက်**: 2025-01-08  
**ဗားရှင်း**: 2.0  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->