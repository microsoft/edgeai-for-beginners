# ওয়ার্কশপ নোটবুক - দ্রুত শুরু নির্দেশিকা

## সূচিপত্র

- [পূর্বশর্ত](#prerequisites)
- [প্রাথমিক সেটআপ](#initial-setup)
- [সেশন 04: মডেল তুলনা](#session-04-model-comparison)
- [সেশন 05: মাল্টি-এজেন্ট অর্কেস্ট্রেটর](#session-05-multi-agent-orchestrator)
- [সেশন 06: অভিপ্রায়-ভিত্তিক মডেল রাউটিং](#session-06-intent-based-model-routing)
- [পরিবেশ ভেরিয়েবল](#environment-variables)
- [সাধারণ কমান্ড](#common-commands)

---

## পূর্বশর্ত

### ১. Foundry Local ইনস্টল করুন

**Windows:**
```bash
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**ইনস্টলেশন যাচাই করুন:**
```bash
foundry --version
```

### ২. Python নির্ভরতা ইনস্টল করুন

```bash
cd Workshop
pip install -r requirements.txt
```

অথবা আলাদাভাবে ইনস্টল করুন:
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0" numpy requests
```

---

## প্রাথমিক সেটআপ

### Foundry Local পরিষেবা চালু করুন

**যেকোনো নোটবুক চালানোর আগে এটি আবশ্যক:**

```bash
# Start the service
foundry server start

# Verify it's running
foundry server status
```

প্রত্যাশিত আউটপুট:
```
✅ Service started successfully
Endpoint: http://localhost:<port>
```

### মডেল ডাউনলোড ও লোড করুন

নোটবুকগুলোতে ডিফল্টভাবে এই মডেলগুলো ব্যবহার করা হয়:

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

### সেটআপ যাচাই করুন

```bash
# List loaded models
foundry model list

# Check service health
curl http://localhost:<port>/v1/models
```

---

## সেশন 04: মডেল তুলনা

### উদ্দেশ্য
ছোট ভাষা মডেলগুলোর (SLM) এবং বৃহৎ ভাষা মডেলগুলোর (LLM).

### দ্রুত সেটআপ

```bash
# Start service (if not already running)
foundry server start

# Load required models
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

### নোটবুক চালানো

1. **খুলুন** `session04_model_compare.ipynb` VS Code বা Jupyter-এ
2. **কার্নেল পুনরায় চালু করুন** (Kernel → Restart Kernel)
3. **সব সেল চালান** ক্রম অনুসারে

### মূল কনফিগারেশন

**ডিফল্ট মডেল:**
- **SLM:** `phi-4-mini` (~4GB RAM, দ্রুততর)
- **LLM:** `qwen2.5-1.5b` (~3GB RAM, মেমরির জন্য অপ্টিমাইজ করা)

**পরিবেশ ভেরিয়েবল (ঐচ্ছিক):**
```python
import os
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'
```

### প্রত্যাশিত আউটপুট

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

### কাস্টমাইজেশন

**ভিন্ন মডেল ব্যবহার করুন:**
```python
os.environ['SLM_ALIAS'] = 'phi-3.5-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
```

**কাস্টম প্রম্পট:**
```python
os.environ['COMPARE_PROMPT'] = 'Explain quantum computing in simple terms'
```

### যাচাই-তালিকা

- [ ] সেল 12-এ সঠিক মডেল দেখায় (phi-4-mini, qwen2.5-1.5b)
- [ ] সেল 12-এ সঠিক এন্ডপয়েন্ট দেখায় (পোর্ট <port>)
- [ ] সেল 16-এর ডায়াগনস্টিক সফল হয় (✅ পরিষেবা চলছে)
- [ ] সেল 20-এর প্রি-ফ্লাইট পরীক্ষা সফল হয় (দুটি মডেলই ঠিক আছে)
- [ ] সেল 22-এ লেটেন্সির মানসহ তুলনা সম্পন্ন হয়
- [ ] সেল 24-এর যাচাইয়ে 🎉 সব পরীক্ষা সফল হয়েছে দেখায়!

### সময় অনুমান
- **প্রথমবার চালাতে:** 5-10 মিনিট (মডেল ডাউনলোডসহ)
- **পরবর্তীবার চালাতে:** 1-2 মিনিট

---

## সেশন 05: মাল্টি-এজেন্ট অর্কেস্ট্রেটর

### উদ্দেশ্য
Foundry Local SDK ব্যবহার করে মাল্টি-এজেন্ট সহযোগিতা প্রদর্শন করে—এজেন্টরা পরিমার্জিত ফলাফল তৈরি করতে একসঙ্গে কাজ করে।

### দ্রুত সেটআপ

```bash
# Start service
foundry server start

# Load models
foundry run phi-4-mini  # Primary model
foundry run qwen2.5-7b  # Optional: higher quality editor
```

### নোটবুক চালানো

1. **খুলুন** `session05_agents_orchestrator.ipynb`
2. **কার্নেল পুনরায় চালু করুন**
3. **সব সেল চালান** ক্রম অনুসারে

### মূল কনফিগারেশন

**ডিফল্ট সেটআপ (উভয় এজেন্টের জন্য একই মডেল):**
```python
PRIMARY_ALIAS = 'phi-4-mini'
EDITOR_ALIAS = 'phi-4-mini'  # Uses same model
```

**উন্নত সেটআপ (ভিন্ন মডেল):**
```python
import os
os.environ['AGENT_MODEL_PRIMARY'] = 'phi-4-mini'     # Fast for research
os.environ['AGENT_MODEL_EDITOR'] = 'qwen2.5-7b'      # High quality for editing
```

### আর্কিটেকচার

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

### প্রত্যাশিত আউটপুট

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

### সম্প্রসারণ

**আরও এজেন্ট যোগ করুন:**
```python
critic = Agent(
    name='Critic',
    system='Review content for accuracy',
    client=client,
    model_id=model_id
)
```

**ব্যাচ পরীক্ষা:**
```python
test_questions = [
    "What are benefits of local AI?",
    "How does RAG improve accuracy?",
]

for q in test_questions:
    result = pipeline(q, verbose=False)
    print(result['final'])
```

### সময় অনুমান
- **প্রথমবার চালাতে:** 3-5 মিনিট
- **পরবর্তীবার চালাতে:** প্রতি প্রশ্নে 1-2 মিনিট

---

## সেশন 06: অভিপ্রায়-ভিত্তিক মডেল রাউটিং

### উদ্দেশ্য
শনাক্ত করা অভিপ্রায়ের ভিত্তিতে প্রম্পটগুলোকে বুদ্ধিমত্তার সঙ্গে বিশেষায়িত মডেলে পাঠায়।

### দ্রুত সেটআপ

```bash
# Start service
foundry server start

# Load all routing models (CPU variants recommended)
foundry run qwen3-0.6b
foundry run phi-4-mini
foundry run phi-3.5-mini
```

**দ্রষ্টব্য:** সর্বোচ্চ সামঞ্জস্যের জন্য সেশন 06-এ ডিফল্টভাবে CPU মডেল ব্যবহার করা হয়।

### নোটবুক চালানো

1. **খুলুন** `session06_models_router.ipynb`
2. **কার্নেল পুনরায় চালু করুন**
3. **সব সেল চালান** ক্রম অনুসারে

### মূল কনফিগারেশন

**ডিফল্ট ক্যাটালগ (CPU মডেল):**
```python
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

**বিকল্প (GPU মডেল):**
```python
# Uncomment GPU catalog in Cell #6 if you have sufficient VRAM (8GB+)
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

### অভিপ্রায় শনাক্তকরণ

রাউটার অভিপ্রায় শনাক্ত করতে regex প্যাটার্ন ব্যবহার করে:

| অভিপ্রায় | প্যাটার্নের উদাহরণ | যে মডেলে পাঠানো হয় |
|--------|-----------------|-----------|
| `code` | "refactor", "implement function" | phi-3.5-mini |
| `classification` | "categorize", "classify this" | qwen2.5-0.5b |
| `summarize` | "summarize", "tl;dr" | qwen3-0.6b |
| `general` | অন্য সবকিছু | qwen3-0.6b |

### প্রত্যাশিত আউটপুট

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

### কাস্টমাইজেশন

**কাস্টম অভিপ্রায় যোগ করুন:**
```python
import re

# Add to RULES
RULES.append((re.compile('translate|翻译', re.I), 'translation'))

# Add capability to catalog
CATALOG['qwen3-0.6b']['capabilities'].append('translation')
```

**টোকেন ট্র্যাকিং চালু করুন:**
```python
import os
os.environ['SHOW_USAGE'] = '1'
```

### GPU মডেলে পরিবর্তন

আপনার কাছে 8GB বা তার বেশি VRAM থাকলে:

1. এ **সেল #6**, CPU ক্যাটালগটি কমেন্ট করে নিষ্ক্রিয় করুন
2. GPU ক্যাটালগটি আনকমেন্ট করুন
3. GPU মডেল লোড করুন:
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-0.5b
   foundry run phi-3.5-mini
   ```
৪. কার্নেল পুনরায় চালু করে নোটবুক আবার চালান

### সময় অনুমান
- **প্রথমবার চালাতে:** 5-10 মিনিট (মডেল লোড করা)
- **পরবর্তীবার চালাতে:** প্রতি পরীক্ষায় 30-60 সেকেন্ড

---

## পরিবেশ ভেরিয়েবল

### সার্বিক কনফিগারেশন

Jupyter চালু করার আগে সেট করুন/VS Code:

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

### নোটবুকের ভেতরের কনফিগারেশন

যেকোনো নোটবুকের শুরুতে সেট করুন:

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

## সাধারণ কমান্ড

### পরিষেবা ব্যবস্থাপনা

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

### মডেল ব্যবস্থাপনা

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

### এন্ডপয়েন্ট পরীক্ষা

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

### ডায়াগনস্টিক কমান্ড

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

## সেরা অনুশীলন

### যেকোনো নোটবুক শুরু করার আগে

1. **পরিষেবা চলছে কি না পরীক্ষা করুন:**
   ```bash
   foundry server status
   ```

2. **মডেলগুলো লোড হয়েছে কি না যাচাই করুন:**
   ```bash
   foundry model list
   ```

3. **নোটবুকের কার্নেল পুনরায় চালু করুন** আবার চালালে

4. **সব আউটপুট মুছে ফেলুন** পরিষ্কারভাবে চালানোর জন্য

### রিসোর্স ব্যবস্থাপনা

1. **ডিফল্টভাবে CPU মডেল ব্যবহার করুন** সামঞ্জস্যের জন্য
2. **GPU মডেলে পরিবর্তন করুন** শুধু আপনার কাছে 8GB বা তার বেশি VRAM থাকলেই
3. **অন্যান্য GPU অ্যাপ্লিকেশন বন্ধ করুন** চালানোর আগে
4. **পরিষেবা চালু রাখুন** নোটবুক সেশনগুলোর মধ্যে
5. **রিসোর্সের ব্যবহার পর্যবেক্ষণ করুন** Task Manager দিয়ে / nvidia-smi

### সমস্যা সমাধান

1. **সবার আগে পরিষেবাটি পরীক্ষা করুন** কোড ডিবাগ করার আগে
2. **কার্নেল পুনরায় চালু করুন** পুরোনো কনফিগারেশন দেখালে
3. **ডায়াগনস্টিক সেলগুলো আবার চালান** যেকোনো পরিবর্তনের পরে
4. **মডেলের নাম পরীক্ষা করুন** লোড করা মডেলের সঙ্গে মিলিয়ে
5. **এন্ডপয়েন্টের পোর্ট যাচাই করুন** পরিষেবার অবস্থার সঙ্গে মিলিয়ে

---

## দ্রুত তথ্যসূত্র: মডেলের অ্যালিয়াস

### সাধারণ মডেল

| অ্যালিয়াস | আকার | সেরা ব্যবহার | RAM/VRAM | ভ্যারিয়েন্ট |
|-------|------|----------|----------|----------|
| `phi-4-mini` | ~4B | সাধারণ কথোপকথন, সারসংক্ষেপ | 4-6GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `phi-3.5-mini` | ~3.5B | কোড তৈরি, রিফ্যাক্টরিং | 3-5GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `qwen2.5-1.5b` | ~3B | সাধারণ কাজ, দক্ষ | 3-4GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-1.5b` | ~1.5B | দ্রুত, কম রিসোর্স লাগে | 2-3GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-0.5b` | ~0.5B | শ্রেণিবিন্যাস, ন্যূনতম রিসোর্স লাগে | 1-2GB | `-cpu`, `-cuda-gpu` |

### ভ্যারিয়েন্টের নামকরণ

- **মূল নাম** (যেমন, `phi-4-mini`): আপনার হার্ডওয়্যারের জন্য সেরা ভ্যারিয়েন্টটি স্বয়ংক্রিয়ভাবে বেছে নেয়
- **`-cpu`**: CPU-তে অপ্টিমাইজ করা, সব জায়গায় কাজ করে
- **`-cuda-gpu`**: NVIDIA GPU-তে অপ্টিমাইজ করা, 8GB বা তার বেশি VRAM প্রয়োজন
- **`-npu`**: Qualcomm NPU-তে অপ্টিমাইজ করা, NPU ড্রাইভার প্রয়োজন

**সুপারিশ:** মূল নামগুলো ব্যবহার করুন (সাফিক্স ছাড়া) এবং Foundry Local-কে স্বয়ংক্রিয়ভাবে সেরা ভ্যারিয়েন্ট বেছে নিতে দিন।

---

## সফলতার নির্দেশক

নিচের বিষয়গুলো দেখলে বুঝবেন আপনি প্রস্তুত:

✅ `foundry server status` "running" দেখায়
✅ `foundry model list` আপনার প্রয়োজনীয় মডেলগুলো দেখায়
✅ সঠিক এন্ডপয়েন্টে পরিষেবা পৌঁছানো যায়
✅ হেলথ চেক 200 OK ফেরত দেয়
✅ নোটবুকের ডায়াগনস্টিক সেলগুলো সফল হয়
✅ আউটপুটে কোনো সংযোগ ত্রুটি নেই

---

## সাহায্য নিন

### নথিপত্র
- **মূল রিপোজিটরি**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **CLI রেফারেন্স**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **সমস্যা সমাধান**: দেখুন `troubleshooting.md` এই ডিরেক্টরিতে

### GitHub Issues
- https://github.com/microsoft/Foundry-Local/issues
- https://github.com/microsoft/edgeai-for-beginners/issues

---

**সর্বশেষ আপডেট:** ৮ অক্টোবর, ২০২৫
**সংস্করণ:** Workshop Notebooks 2.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->