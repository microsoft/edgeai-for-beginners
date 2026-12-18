# পরিবেশ কনফিগারেশন নির্দেশিকা

## সংক্ষিপ্ত বিবরণ

Workshop-এর নমুনাগুলো কনফিগারেশনের জন্য পরিবেশ ভেরিয়েবল ব্যবহার করে, যেগুলো কেন্দ্রীভূত করা হয়েছে `.env` রিপোজিটরির রুটে থাকা ফাইলে। কোড পরিবর্তন না করেই সহজে কাস্টমাইজ করা যায়।

## দ্রুত শুরু

### ১. পূর্বশর্ত যাচাই করুন

```bash
# Check Foundry Local is installed
foundry --version

# Check service is running
foundry server status

# Load a model
foundry run qwen3-0.6b
```

### ২. পরিবেশ কনফিগার করুন

ফাইলটি `.env` ইতিমধ্যেই উপযুক্ত ডিফল্ট মান দিয়ে কনফিগার করা আছে। বেশিরভাগ ব্যবহারকারীর কিছু পরিবর্তন করার প্রয়োজন হবে না।

**ঐচ্ছিক**: সেটিংস পর্যালোচনা ও কাস্টমাইজ করুন:
```bash
# Edit .env file
notepad .env  # Windows
nano .env     # macOS/Linux
```

### ৩. কনফিগারেশন প্রয়োগ করুন

**Python স্ক্রিপ্টের জন্য:**
```bash
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
# Environment variables automatically loaded
```

**নোটবুকের জন্য:**
```python
# Restart kernel after .env changes
# Variables are loaded when cells execute
```

## পরিবেশ ভেরিয়েবলের তথ্যসূত্র

### মূল কনফিগারেশন

| ভেরিয়েবল | ডিফল্ট | বিবরণ |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | `qwen3-0.6b` | নমুনাগুলোর জন্য ডিফল্ট মডেল |
| `FOUNDRY_LOCAL_ENDPOINT` | (খালি) | বিদ্যমান OpenAI-সামঞ্জস্যপূর্ণ পরিষেবায় সংযোগ করুন |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | ঐচ্ছিক স্থানীয় SDK ওয়েব-পরিষেবা বাইন্ড URL |
| `PYTHONPATH` | Workshop-এর পাথ | Python মডিউল অনুসন্ধানের পাথ |

**কখন সেট করবেন FOUNDRY_LOCAL_ENDPOINT:**
- দূরবর্তী Foundry Local ইনস্ট্যান্স
- লুপব্যাক নয় এমন হোস্টের জন্য HTTPS ব্যবহার করুন; HTTP কেবল localhost অথবা লুপব্যাক IP-এর ক্ষেত্রে গ্রহণযোগ্য।

**উদাহরণ:**
```bash
# Local custom bind port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Remote instance
FOUNDRY_LOCAL_ENDPOINT=https://192.168.1.50:<port>/v1
```

### সেশন-নির্দিষ্ট ভেরিয়েবল

#### সেশন ০২: RAG পাইপলাইন
| ভেরিয়েবল | ডিফল্ট | উদ্দেশ্য |
|----------|---------|---------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | এম্বেডিং মডেল |
| `RAG_QUESTION` | পূর্ব-কনফিগার করা | পরীক্ষার প্রশ্ন |

#### সেশন ০৩: বেঞ্চমার্কিং
| ভেরিয়েবল | ডিফল্ট | উদ্দেশ্য |
|----------|---------|---------|
| `BENCH_MODELS` | `qwen3-0.6b,qwen2.5-0.5b` | বেঞ্চমার্ক করার মডেল |
| `BENCH_ROUNDS` | `3` | প্রতি মডেলে পুনরাবৃত্তির সংখ্যা |
| `BENCH_PROMPT` | পূর্ব-কনফিগার করা | পরীক্ষার প্রম্পট |
| `BENCH_STREAM` | `0` | প্রথম টোকেনের ল্যাটেন্সি পরিমাপ করুন |

#### সেশন ০৪: মডেল তুলনা
| ভেরিয়েবল | ডিফল্ট | উদ্দেশ্য |
|----------|---------|---------|
| `SLM_ALIAS` | `qwen3-0.6b` | ছোট ভাষা মডেল |
| `LLM_ALIAS` | `qwen2.5-7b` | বড় ভাষা মডেল |
| `COMPARE_PROMPT` | পূর্ব-কনফিগার করা | তুলনার প্রম্পট |
| `COMPARE_RETRIES` | `2` | পুনরায় চেষ্টার সংখ্যা |

#### সেশন ০৫: মাল্টি-এজেন্ট অর্কেস্ট্রেশন
| ভেরিয়েবল | ডিফল্ট | উদ্দেশ্য |
|----------|---------|---------|
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | গবেষক এজেন্টের মডেল |
| `AGENT_MODEL_EDITOR` | `qwen3-0.6b` | সম্পাদক এজেন্টের মডেল |
| `AGENT_QUESTION` | পূর্ব-কনফিগার করা | পরীক্ষার প্রশ্ন |

### নির্ভরযোগ্যতা কনফিগারেশন

| ভেরিয়েবল | ডিফল্ট | উদ্দেশ্য |
|----------|---------|---------|
| `SHOW_USAGE` | `1` | টোকেনের ব্যবহার প্রিন্ট করুন |
| `RETRY_ON_FAIL` | `1` | পুনঃচেষ্টার লজিক সক্রিয় করুন |
| `RETRY_BACKOFF` | `1.0` | পুনঃচেষ্টার বিরতি (সেকেন্ড) |

## সাধারণ কনফিগারেশন

### ডেভেলপমেন্ট সেটআপ (দ্রুত পুনরাবৃত্তি)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen3-0.6b
BENCH_MODELS=qwen3-0.6b
SHOW_USAGE=1
```

### প্রোডাকশন সেটআপ (গুণমানকে অগ্রাধিকার)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen2.5-7b
AGENT_MODEL_PRIMARY=phi-4-mini
AGENT_MODEL_EDITOR=qwen2.5-7b
SHOW_USAGE=0
```

### বেঞ্চমার্কিং সেটআপ
```bash
BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b,qwen2.5-7b
BENCH_ROUNDS=5
BENCH_STREAM=1
```

### মাল্টি-এজেন্ট বিশেষায়ন
```bash
AGENT_MODEL_PRIMARY=qwen3-0.6b        # Small default model
AGENT_MODEL_EDITOR=qwen2.5-7b         # Quality for editing
```

### দূরবর্তী ডেভেলপমেন্ট
```bash
FOUNDRY_LOCAL_ENDPOINT=https://dev-server.local:<port>/v1
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
```

## প্রস্তাবিত মডেল

### ব্যবহারের ক্ষেত্র অনুযায়ী

**সাধারণ কাজে ব্যবহারযোগ্য:**
- `phi-4-mini` - গুণমান ও গতির ভারসাম্যপূর্ণ সমন্বয়

**দ্রুত প্রতিক্রিয়া:**
- `qwen2.5-0.5b` - অত্যন্ত দ্রুত, শ্রেণিবিন্যাসের জন্য ভালো
- `phi-4-mini` - ভালো গুণমানসহ দ্রুত

**উচ্চ গুণমান:**
- `qwen2.5-7b` - সর্বোত্তম গুণমান, বেশি রিসোর্স ব্যবহার
- `phi-4-mini` - ভালো গুণমান, কম রিসোর্স ব্যবহার

**কোড তৈরি:**
- `qwen2.5-coder-0.5b` - কোডের জন্য বিশেষভাবে উপযোগী
- `phi-4-mini` - সাধারণ কাজে কোডিং

### রিসোর্সের প্রাপ্যতা অনুযায়ী

**কম রিসোর্স (< ৮GB RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-0.5b
SLM_ALIAS=qwen2.5-0.5b
LLM_ALIAS=phi-4-mini
```

**মাঝারি রিসোর্স (৮-১৬GB RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=phi-4-mini
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-7b
```

**বেশি রিসোর্স (১৬GB+ RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-7b
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-14b
```

## উন্নত কনফিগারেশন

### কাস্টম এন্ডপয়েন্ট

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

### টেম্পারেচার ও স্যাম্পলিং (কোডে ওভাররাইড করুন)

```python
# In your scripts/notebooks
os.environ['TEMPERATURE'] = '0.7'
os.environ['TOP_P'] = '0.9'
```

### Azure OpenAI হাইব্রিড সেটআপ

```bash
# Use local for development
FOUNDRY_LOCAL_ALIAS=phi-4-mini

# Configure Azure for production fallback
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
AZURE_OPENAI_API_KEY=your-key-here
```

Azure ক্লাউডের নমুনাগুলো সাধারণভাবে উপলভ্য Foundry Models v1 API ব্যবহার করে, যা পাওয়া যায়
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; তারিখ-নির্দিষ্ট কোনো সেটিং প্রয়োজন নেই। `api-version` ।
দেখুন [v1 API-এর জীবনচক্র](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

## সমস্যা সমাধান

### পরিবেশ ভেরিয়েবল লোড হয়নি

**লক্ষণ:**
- স্ক্রিপ্টে ভুল মডেল ব্যবহৃত হচ্ছে
- সংযোগজনিত ত্রুটি
- ভেরিয়েবল শনাক্ত করা যাচ্ছে না

**সমাধান:**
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

### পরিষেবা সংযোগে সমস্যা

**লক্ষণ:**
- "Connection refused" ত্রুটি
- "Service not available"
- টাইমআউট ত্রুটি

**সমাধান:**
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

### মডেল খুঁজে পাওয়া যায়নি

**লক্ষণ:**
- "Model not found" ত্রুটি
- "Alias not recognized"

**সমাধান:**
```bash
# 1. List available models
foundry model list

# 2. Load required model
foundry run phi-4-mini

# 3. Update .env with available model
FOUNDRY_LOCAL_ALIAS=<available-model>
```

### ইমপোর্টে ত্রুটি

**লক্ষণ:**
- "Module not found" ত্রুটি

**সমাধান:**

```bash
# 1. Activate virtual environment
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# 2. Install dependencies
pip install -r requirements.txt
```

## কনফিগারেশন পরীক্ষা

### পরিবেশ লোড হয়েছে কি না যাচাই করুন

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

### Foundry Local সংযোগ পরীক্ষা করুন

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

## নিরাপত্তার সর্বোত্তম চর্চা

### ১. গোপন তথ্য কখনো কমিট করবেন না

```bash
# .gitignore should include:
.env
.env.local
*.key
```

### ২. আলাদা .env ফাইল ব্যবহার করুন

```bash
.env              # Default configuration
.env.local        # Local overrides (gitignored)
.env.production   # Production config (secure storage)
```

### ৩. API কী পরিবর্তন করুন

```bash
# For Azure OpenAI or other cloud services
# Regularly rotate keys and update .env
```

### ৪. পরিবেশভিত্তিক কনফিগারেশন ব্যবহার করুন

```bash
# Connect to an existing development service
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1

# Or bind the local SDK web service to a custom port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Production (use secrets management)
FOUNDRY_LOCAL_ENDPOINT=${PROD_FOUNDRY_ENDPOINT}
```

## SDK ডকুমেন্টেশন

- **প্রধান রিপোজিটরি**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **API ডকুমেন্টেশন**: সর্বশেষ তথ্যের জন্য SDK রিপোজিটরি দেখুন

## অতিরিক্ত রিসোর্স

- `QUICK_START.md` - শুরু করার নির্দেশিকা
- `Workshop/samples/*/README.md` - নমুনাভিত্তিক নির্দেশিকা

---

**সর্বশেষ হালনাগাদ**: 2025-01-08  
**সংস্করণ**: 2.0  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->