# ওয়ার্কশপের নমুনা—দ্রুত রেফারেন্স কার্ড

**সর্বশেষ হালনাগাদ**: ৮ অক্টোবর, ২০২৫

---

## 🚀 দ্রুত শুরু

```bash
# 1. Ensure Foundry Local is running
foundry server status
foundry run qwen3-0.6b

# 2. Install dependencies
pip install -r Workshop/requirements.txt

# 3. Run a sample
cd Workshop/samples
python -m session01.chat_bootstrap "What is edge AI?"
```

---

## 📂 নমুনার সংক্ষিপ্ত বিবরণ

| সেশন | নমুনা | উদ্দেশ্য | সময় |
|---------|--------|---------|------|
| 01 | `chat_bootstrap.py` | মৌলিক চ্যাট + স্ট্রিমিং | ~৩০ সেকেন্ড |
| 02 | `rag_pipeline.py` | এম্বেডিংসহ RAG | ~৪৫ সেকেন্ড |
| 02 | `rag_eval_ragas.py` | RAG মূল্যায়ন | ~৬০ সেকেন্ড |
| 03 | `benchmark_oss_models.py` | মডেল বেঞ্চমার্কিং | ~২ মিনিট |
| 04 | `model_compare.py` | SLM বনাম LLM | ~৪৫ সেকেন্ড |
| 05 | `agents_orchestrator.py` | মাল্টি-এজেন্ট সিস্টেম | ~৬০ সেকেন্ড |
| 06 | `models_router.py` | ইনটেন্ট রাউটিং | ~৪৫ সেকেন্ড |
| 06 | `models_pipeline.py` | মাল্টি-স্টেপ পাইপলাইন | ~৬০ সেকেন্ড |

---

## 🛠️ পরিবেশ ভেরিয়েবল

### অপরিহার্য
```bash
# Choose model
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b

# Connect to an existing service (optional)
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1

# Or bind the local SDK service to a custom port
set FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Show token usage
set SHOW_USAGE=1
```

### সেশন-নির্দিষ্ট
```bash
# Session 02: RAG
set RAG_QUESTION="What is local inference?"
set EMBED_MODEL=sentence-transformers/all-MiniLM-L6-v2

# Session 03: Benchmarking
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=3
set BENCH_STREAM=1

# Session 04: Comparison
set SLM_ALIAS=qwen3-0.6b
set LLM_ALIAS=qwen2.5-7b

# Session 05: Agents
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_QUESTION="Why use edge AI?"

# Session 06: Pipeline
set PIPELINE_TASK="Your task here"
```

---

## ✅ যাচাই ও পরীক্ষা

```bash
# Validate syntax and imports
python scripts/validate_samples.py

# Validate specific session
python scripts/validate_samples.py --session 01

# Run smoke tests
python scripts/test_samples.py --quick

# Verbose testing
python scripts/test_samples.py --verbose
```

---

## 🐛 সমস্যা সমাধান

### সংযোগ ত্রুটি
```bash
# Check Foundry Local
foundry server status

# Start if needed
foundry server start
foundry run qwen3-0.6b
```

### ইমপোর্ট ত্রুটি
```bash
# Install missing dependencies
pip install sentence-transformers ragas==0.4.4 datasets

# Or install all
pip install -r Workshop/requirements.txt
```

### মডেল পাওয়া যায়নি
```bash
# List available models
foundry model list

# Download model
foundry model download qwen3-0.6b
```

### ধীর পারফরম্যান্স
```bash
# Use smaller model
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b

# Reduce benchmark rounds
set BENCH_ROUNDS=1
```

---

## 📖 সাধারণ প্যাটার্ন

### মৌলিক চ্যাট
```python
from workshop_utils import chat_once

text, usage = chat_once(
    'phi-4-mini',
    messages=[{"role": "user", "content": "Hello"}],
    max_tokens=100,
    temperature=0.7
)
```

### ক্লায়েন্ট সংগ্রহ
```python
from workshop_utils import get_client

manager, client, model_id = get_client(
    alias='phi-4-mini',
    endpoint=None  # Auto-detect
)
```

### ত্রুটি সামলানো
```python
try:
    manager, client, model_id = get_client(alias)
except Exception as e:
    print(f"[ERROR] Failed: {e}")
    print("[INFO] Check: foundry server status")
    sys.exit(1)
```

### স্ট্রিমিং
```python
stream = client.chat.completions.create(
    model=model_id,
    messages=messages,
    stream=True
)

for chunk in stream:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
```

---

## 📊 মডেল নির্বাচন

| মডেল | আকার | সবচেয়ে উপযোগী | গতি |
|-------|------|----------|-------|
| `qwen2.5-0.5b` | ০.৫B | দ্রুত শ্রেণিবিন্যাস | ⚡⚡⚡ |
| `qwen2.5-coder-0.5b` | ০.৫B | দ্রুত কোড তৈরি | ⚡⚡⚡ |
| `qwen3-1.7b` | ১.৭B | সৃজনশীল লেখা | ⚡⚡ |
| `phi-3.5-mini` | ৩.৫B | কোড, রিফ্যাক্টরিং | ⚡⚡ |
| `qwen3-0.6b` | ০.৬B | সাধারণ কাজ, সারসংক্ষেপ | ⚡⚡⚡ |
| `phi-4-mini` | ৪B | সাধারণ কাজ, সারসংক্ষেপ | ⚡⚡ |
| `qwen2.5-7b` | ৭B | জটিল যুক্তি-বিশ্লেষণ | ⚡ |

---

## 🔗 রিসোর্স

- **SDK ডকুমেন্টেশন**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **দ্রুত রেফারেন্স**: `Workshop/FOUNDRY_SDK_QUICKREF.md`

---

## 💡 পরামর্শ

1. **ক্লায়েন্ট ক্যাশ করুন**: `workshop_utils` আপনার জন্য ক্যাশ করে
2. **ছোট মডেল ব্যবহার করুন**: শুরু করুন `qwen3-0.6b` পরীক্ষার জন্য
3. **ব্যবহারের পরিসংখ্যান চালু করুন**: সেট করুন `SHOW_USAGE=1` টোকেনের হিসাব রাখতে
4. **ব্যাচ প্রসেসিং**: একাধিক প্রম্পট ধারাবাহিকভাবে প্রসেস করুন
5. **কম max_tokens**: দ্রুত প্রতিক্রিয়ার ক্ষেত্রে ল্যাটেন্সি কমায়

---

## 🎯 নমুনা ওয়ার্কফ্লো

### সবকিছু পরীক্ষা করুন
```bash
python scripts/validate_samples.py
python scripts/test_samples.py --quick
```

### মডেলগুলোর বেঞ্চমার্ক করুন
```bash
cd samples
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=3
python -m session03.benchmark_oss_models
```

### RAG পাইপলাইন
```bash
cd samples
set RAG_QUESTION="What is RAG?"
python -m session02.rag_pipeline
```

### মাল্টি-এজেন্ট সিস্টেম
```bash
cd samples
set AGENT_QUESTION="Why edge AI for healthcare?"
python -m session05.agents_orchestrator
```

---

**দ্রুত সহায়তা**: যেকোনো নমুনা চালান `--help` ডিরেক্টরি থেকে `samples` অথবা ডকস্ট্রিং দেখুন:
```bash
python -c "import session01.chat_bootstrap; help(session01.chat_bootstrap)"
```

---

**Foundry Local SDK-এর সেরা অনুশীলন অনুযায়ী ২০২৫ সালের অক্টোবর মাসে সব নমুনা হালনাগাদ করা হয়েছে ✨** ✨

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->