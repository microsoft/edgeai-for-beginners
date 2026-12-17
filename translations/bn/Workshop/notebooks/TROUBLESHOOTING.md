# ওয়ার্কশপ নোটবুক—সমস্যা সমাধান নির্দেশিকা

## সূচিপত্র

- [সাধারণ সমস্যা ও সমাধান](#common-issues-and-solutions)
- [সেশন ০৪-সংক্রান্ত নির্দিষ্ট সমস্যা](#session-04-specific-issues)
- [সেশন ০৫-সংক্রান্ত নির্দিষ্ট সমস্যা](#session-05-specific-issues)
- [সেশন ০৬-সংক্রান্ত নির্দিষ্ট সমস্যা](#session-06-specific-issues)
- [হার্ডওয়্যার-নির্দিষ্ট সমস্যা](#hardware-specific-issues)
- [ডায়াগনস্টিক কমান্ড](#diagnostic-commands)
- [সহায়তা নিন](#getting-help)

---

## সাধারণ সমস্যা ও সমাধান

### 🔴 CUDA মেমোরি শেষ

**ত্রুটি বার্তা:**
```
CUDA failure 2: out of memory
```

**মূল কারণ:** মডেল লোড করার জন্য GPU-তে পর্যাপ্ত VRAM নেই।

**সমাধান:**

#### বিকল্প ১: CPU ভ্যারিয়েন্ট ব্যবহার করুন (প্রস্তাবিত)
```python
# In your notebook, update the CATALOG to use CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

#### বিকল্প ২: GPU-তে ছোট মডেল ব্যবহার করুন
```python
# Use only the smallest model
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['general','code','summarize','classification'],'priority':1},
}
```

#### বিকল্প ৩: GPU মেমোরি খালি করুন
```bash
# Close other GPU-intensive applications
# Check GPU memory usage
nvidia-smi

# Restart Foundry Local service
foundry server stop
foundry server start
```

#### বিকল্প ৪: GPU মেমোরি বাড়ান (সম্ভব হলে)
- ব্রাউজারের ট্যাব, ভিডিও এডিটর বা অন্য GPU অ্যাপ বন্ধ করুন
- Windows-এর ভিজ্যুয়াল ইফেক্ট কমান
- ইন্টিগ্রেটেড ও ডেডিকেটেড GPU—দুটিই থাকলে ডেডিকেটেড GPU ব্যবহার করুন

---

### 🔴 APIConnectionError: সংযোগ ত্রুটি

**ত্রুটি বার্তা:**
```
APIConnectionError: Connection error
[Retry 1/2] Setup failed for 'phi-4-mini': APIConnectionError: Connection error.
```

**মূল কারণ:** Foundry Local পরিষেবা চালু নেই বা এতে প্রবেশ করা যাচ্ছে না।

**সমাধান:**

#### ধাপ ১: পরিষেবার অবস্থা পরীক্ষা করুন
```bash
foundry server status
```

#### ধাপ ২: বন্ধ থাকলে পরিষেবা চালু করুন
```bash
foundry server start
```

#### ধাপ ৩: এন্ডপয়েন্ট যাচাই করুন
```bash
# Check what port the service is using
foundry server status

# Test with curl (adjust port if different)
curl http://localhost:<port>/health
curl http://localhost:<port>/health
```

#### ধাপ ৪: প্রয়োজনীয় মডেল লোড করুন
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### ধাপ ৫: নোটবুক কার্নেল পুনরায় চালু করুন
পরিষেবা চালু করে মডেল লোড করার পর নোটবুক কার্নেল পুনরায় চালু করুন এবং সব সেল আবার চালান।

---

### 🔴 ক্যাটালগে মডেল পাওয়া যায়নি

**ত্রুটি বার্তা:**
```
ValueError: Model phi-3.5-mini not found in the catalog.
[ERROR] Model 'phi-4-mini' not found in the catalog
```

**মূল কারণ:** মডেলটি Foundry Local-এ ডাউনলোড বা লোড করা হয়নি।

**সমাধান:**

#### বিকল্প ১: মডেল ডাউনলোড করে লোড করুন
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

#### বিকল্প ২: স্বয়ংক্রিয় নির্বাচন মোড ব্যবহার করুন
আপনার CATALOG-এ বেস মডেলের নাম ব্যবহার করুন (ছাড়া `-cpu` সাফিক্স):

```python
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

Foundry Local SDK স্বয়ংক্রিয়ভাবে সেরা ভ্যারিয়েন্টটি নির্বাচন করবে (CPU, GPU বা NPU) আপনার হার্ডওয়্যারের জন্য।

---

### 🔴 HttpResponseError: 500 - মডেল লোড করা ব্যর্থ হয়েছে

**ত্রুটি বার্তা:**
```
HttpResponseError: 500 - Failed loading model
```

**মূল কারণ:** মডেল ফাইলটি নষ্ট বা হার্ডওয়্যারের সঙ্গে অসামঞ্জস্যপূর্ণ।

**সমাধান:**

#### মডেলটি আবার ডাউনলোড করুন
```bash
# Remove corrupted model
foundry cache remove phi-3.5-mini

# Download fresh copy
foundry model download phi-3.5-mini
```

#### অন্য ভ্যারিয়েন্ট ব্যবহার করুন
```bash
# Try CPU variant instead
foundry run phi-3.5-mini
```

---

### 🔴 ImportError: কোনো মডিউল পাওয়া যায়নি

**ত্রুটি বার্তা:**
```
ModuleNotFoundError: No module named 'foundry_local_sdk'
```

**মূল কারণ:** foundry-local-sdk প্যাকেজ ইনস্টল করা নেই।

**সমাধান:**

```bash
# Install SDK
pip install foundry-local-sdk==2.5.0

# Verify installation
pip show foundry-local-sdk
python -c "from foundry_local_sdk import Configuration, FoundryLocalManager; print('SDK OK')"
```

---

### � প্রথম অনুরোধ ধীর

**লক্ষণ:** প্রথমবার সম্পূর্ণ হতে ৩০ সেকেন্ডের বেশি লাগে, পরবর্তী অনুরোধগুলো দ্রুত হয়।

**মূল কারণ:** এটি স্বাভাবিক আচরণ—প্রথম অনুরোধে পরিষেবাটি মডেলকে মেমোরিতে লোড করে।

**সমাধান:**

#### মডেল আগে থেকে লোড করুন
```bash
# Download models you'll use before running notebooks
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the models you need
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

#### পরিষেবা চালু রাখুন
```bash
# Start service manually and leave it running
foundry server start
```

---

## সেশন ০৪-সংক্রান্ত নির্দিষ্ট সমস্যা

### ভুল পোর্ট কনফিগারেশন

**সমস্যা:** নোটবুকে পুরোনো বা ভুল এন্ডপয়েন্ট ব্যবহার করা হচ্ছে।

**সমাধান:**

1. Foundry Local কোন এন্ডপয়েন্ট ব্যবহার করছে তা পরীক্ষা করুন:
```bash
foundry server status
# Use the URL shown in the status output.
```

2. নোটবুকের সেল 10 আপডেট করুন:
```python
ENDPOINT = os.getenv('FOUNDRY_LOCAL_ENDPOINT', 'http://localhost:<port>/v1')
# Replace <port> with your actual port
```

3. কার্নেল পুনরায় চালু করুন এবং 6, 8, 10, 12, 16, 20, 22 সেলগুলো আবার চালান

---

### ভুল মডেল নির্বাচন

**সমস্যা:** নোটবুকে qwen2.5-1.5b-এর বদলে gpt-oss-20b বা qwen2.5-7b দেখাচ্ছে

**সমাধান:**

1. নোটবুক কার্নেল পুনরায় চালু করুন (এতে পুরোনো ভেরিয়েবল অবস্থা মুছে যায়)
2. সেল 10 আবার চালান (মডেলের অ্যালিয়াস সেট করুন)
3. সেল 12 আবার চালান (কনফিগারেশন দেখুন)
4. **যাচাই করুন:** সেল 12-এ এটি দেখানোর কথা `LLM Model: qwen2.5-1.5b`

---

### ডায়াগনস্টিক সেল ব্যর্থ হয়

**সমস্যা:** সেল 16-এ দেখায় "❌ Foundry Local পরিষেবা পাওয়া যায়নি!"

**সমাধান:**

1. পরিষেবা চালু আছে কি না যাচাই করুন:
```bash
foundry server status
```

2. এন্ডপয়েন্টটি হাতে পরীক্ষা করুন:
```bash
curl http://localhost:<port>/v1/models
```

3. curl কাজ করলেও নোটবুক কাজ না করলে:
   - নোটবুক কার্নেল পুনরায় চালু করুন
   - সেলগুলো ক্রমানুসারে আবার চালান: 6, 8, 10, 12, 14, 16

4. curl ব্যর্থ হলে:
   - পরিষেবা চালু করুন: `foundry server start`
   - মডেল লোড করুন: `foundry run phi-4-mini` এবং `foundry run qwen2.5-1.5b`

---

### প্রাথমিক যাচাই ব্যর্থ হয়

**সমস্যা:** ডায়াগনস্টিক পরীক্ষা সফল হলেও সেল 20-এ সংযোগের ত্রুটি দেখা যায়

**সমাধান:**

1. মডেলগুলো লোড হয়েছে কি না পরীক্ষা করুন:
```bash
foundry model list
# Should show phi-4-mini and qwen2.5-1.5b
```

2. মডেল অনুপস্থিত থাকলে:
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

3. মডেল লোড হওয়ার পর সেল 20 আবার চালান

---

### তুলনা None মানসহ ব্যর্থ হয়

**সমস্যা:** সেল 22 সম্পন্ন হয়, কিন্তু লেটেন্সি None দেখায়

**সমাধান:**

1. আগে প্রাথমিক যাচাই সফল হয়েছে কি না পরীক্ষা করুন (সেল 20)
2. সেল 22 আবার চালান—প্রথম অনুরোধে মডেলগুলোকে প্রস্তুত হতে হতে পারে
3. দুটি মডেলই লোড হয়েছে কি না যাচাই করুন: `foundry model list`

---

## সেশন ০৫-সংক্রান্ত নির্দিষ্ট সমস্যা

### এজেন্ট ভুল মডেল ব্যবহার করছে

**সমস্যা:** এজেন্ট প্রত্যাশিত মডেল ব্যবহার করছে না

**সমাধান:**

কনফিগারেশন যাচাই করুন:
```python
# Check which models are assigned
print(f"Researcher: {researcher.model_id}")
print(f"Editor: {editor.model_id}")
```

মডেলগুলো ভুল হলে কার্নেল পুনরায় চালু করুন।

---

### মেমোরি কনটেক্সট উপচে পড়া

**সমস্যা:** সময়ের সঙ্গে এজেন্টের উত্তর খারাপ হচ্ছে

**সমাধান:** এটি ইতিমধ্যেই স্বয়ংক্রিয়ভাবে সামলানো হয়—এজেন্টরা মেমোরিতে কেবল সর্বশেষ ৬টি বার্তা রাখে।

---

## সেশন ০৬-সংক্রান্ত নির্দিষ্ট সমস্যা

### CPU ও GPU মডেল নিয়ে বিভ্রান্তি

**সমস্যা:** ডিফল্ট কনফিগারেশন ব্যবহার করার সময় CUDA ত্রুটি দেখা যাচ্ছে

**সমাধান:** ডিফল্ট কনফিগারেশনে এখন CPU মডেল ব্যবহার করা হয়। CUDA ত্রুটি দেখলে:

1. ডিফল্ট CPU ক্যাটালগ ব্যবহার করছেন কি না যাচাই করুন:
```python
# Cell should show CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

2. কার্নেল পুনরায় চালু করুন এবং সব সেল আবার চালান

---

### ইনটেন্ট শনাক্তকরণ কাজ করছে না

**সমস্যা:** প্রম্পট ভুল মডেলে পাঠানো হচ্ছে

**সমাধান:**

ইনটেন্ট শনাক্তকরণ পরীক্ষা করুন:
```python
# Run the intent detection test cell
for prompt in test_prompts:
    intent = detect_intent(prompt)
    print(f"{prompt[:50]}... → {intent}")
```

প্যাটার্ন সমন্বয় করা দরকার হলে RULES আপডেট করুন।

---

## হার্ডওয়্যার-নির্দিষ্ট সমস্যা

### NVIDIA GPU

**GPU-এর অবস্থা পরীক্ষা করুন:**
```bash
nvidia-smi
```

**সাধারণ সমস্যা:**
- **ড্রাইভার পুরোনো**: NVIDIA ড্রাইভার আপডেট করুন
- **CUDA সংস্করণে অমিল**: Foundry Local পুনরায় ইনস্টল করুন
- **GPU মেমোরি খণ্ডিত**: সিস্টেম পুনরায় চালু করুন

### Qualcomm NPU

**NPU-এর অবস্থা পরীক্ষা করুন:**
```bash
foundry device info
```

**সাধারণ সমস্যা:**
- **NPU ড্রাইভার ইনস্টল করা নেই**: Qualcomm NPU ড্রাইভার ইনস্টল করুন
- **NPU ভ্যারিয়েন্ট উপলভ্য নয়**: CPU ভ্যারিয়েন্ট ব্যবহার করুন
- **Windows-এর সংস্করণ অনেক পুরোনো**: সর্বশেষ Windows 11-এ আপডেট করুন

### শুধু CPU-যুক্ত সিস্টেম

**প্রস্তাবিত মডেল:**
```python
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','general'],'priority':2},
}
```

**কর্মক্ষমতা বাড়ানোর পরামর্শ:**
- সবচেয়ে ছোট মডেল ব্যবহার করুন
- কমান max_tokens
- প্রথম অনুরোধের জন্য আরও অপেক্ষা করুন

---

## ডায়াগনস্টিক কমান্ড

### সবকিছু পরীক্ষা করুন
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

### Python-এ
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

## সহায়তা নিন

### ১. লগ পরীক্ষা করুন
```bash
# Windows
foundry server logs

# Or check Windows Event Viewer
# Application Logs -> Microsoft-FoundryLocal
```

### ২. GitHub-এ সমস্যা জানান
- আগে থেকে থাকা সমস্যা খুঁজুন: https://github.com/microsoft/Foundry-Local/issues
- নতুন সমস্যা জানাতে যা যোগ করবেন:
  - ত্রুটি বার্তা (সম্পূর্ণ লেখা)
  - এর আউটপুট `foundry server status`
  - এর আউটপুট `foundry --version`
  - GPU/NPU-সংক্রান্ত তথ্য (nvidia-smi ইত্যাদি।)
  - পুনরুৎপাদনের ধাপ

### ৩. ডকুমেন্টেশন
- **মূল রিপোজিটরি**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **CLI রেফারেন্স**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **সমস্যা সমাধান**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-troubleshooting.md

---

## দ্রুত সমাধানের তালিকা

সমস্যা হলে এগুলো একে একে চেষ্টা করুন:

- [ ] পরিষেবা চালু আছে কি না পরীক্ষা করুন: `foundry server status`
- [ ] পরিষেবা পুনরায় চালু করুন: `foundry server stop && foundry server start`
- [ ] মডেলটি আছে কি না যাচাই করুন: `foundry model list | grep phi-4-mini`
- [ ] প্রয়োজনীয় মডেল লোড করুন: `foundry run phi-4-mini`
- [ ] GPU মেমোরি পরীক্ষা করুন: `nvidia-smi` (NVIDIA হলে)
- [ ] এ ধরনের CPU-সক্ষম বেস অ্যালিয়াস ব্যবহার করুন `qwen3-0.6b`; ক্যাটালগকে ভ্যারিয়েন্ট নির্বাচন করতে দিন
- [ ] নোটবুক কার্নেল পুনরায় চালু করুন
- [ ] নোটবুকের আউটপুট মুছে সব সেল আবার চালান
- [ ] SDK পুনরায় ইনস্টল করুন: `pip install --upgrade --force-reinstall foundry-local-sdk==2.5.0`
- [ ] সিস্টেম রিবুট করুন (শেষ উপায়)

---

## প্রতিরোধের পরামর্শ

### সেরা অনুশীলন

1. **সবার আগে পরিষেবা পরীক্ষা করুন:**
   ```bash
   foundry server status
   ```

2. **ডিফল্ট হিসেবে CPU ভ্যারিয়েন্ট ব্যবহার করুন:**
   ```python
   CATALOG = {
       'qwen3-0.6b': {...},
       'qwen2.5-0.5b': {...},
   }
   ```

3. **নোটবুক চালানোর আগে মডেল লোড করুন:**
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-1.5b
   ```

4. **পরিষেবা চালু রাখুন:**
   - বন্ধ করবেন না/অকারণে পরিষেবা চালু করবেন না
   - সেশনগুলোর মাঝখানে এটি ব্যাকগ্রাউন্ডে চলতে দিন

5. **রিসোর্সের ব্যবহার পর্যবেক্ষণ করুন:**
   - চালানোর আগে GPU মেমোরি পরীক্ষা করুন
   - অপ্রয়োজনীয় GPU অ্যাপ্লিকেশন বন্ধ করুন
   - Task Manager ব্যবহার করুন / nvidia-smi

6. **নিয়মিত আপডেট করুন:**
   ```bash
   winget upgrade Microsoft.FoundryLocal
   pip install --upgrade foundry-local-sdk==2.5.0
   ```

---

**সর্বশেষ হালনাগাদ:** ৮ অক্টোবর, ২০২৫

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->