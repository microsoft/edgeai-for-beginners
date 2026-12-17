# কর্মশালার দ্রুত শুরু নির্দেশিকা

## পূর্বশর্ত

### ১. Foundry Local ইনস্টল করুন

সরকারি ইনস্টলেশন নির্দেশিকা অনুসরণ করুন:
https://github.com/microsoft/Foundry-Local

```bash
# Start Foundry Local service
foundry server start

# Load a small CPU-capable model
foundry run qwen3-0.6b

# Verify service is running
foundry server status
```

### ২. Python নির্ভরতা ইনস্টল করুন

Workshop ডিরেক্টরি থেকে:

```bash
# Create virtual environment (recommended)
python -m venv .venv

# Activate virtual environment
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# Install requirements
pip install -r requirements.txt
```

## Workshop নমুনাগুলো চালানো

### সেশন ০১: প্রাথমিক চ্যাট

```bash
cd Workshop/samples
python -m session01.chat_bootstrap "What are the benefits of local AI?"
```

**এনভায়রনমেন্ট ভেরিয়েবল:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
```

### সেশন ০২: RAG পাইপলাইন

```bash
cd Workshop/samples
python -m session02.rag_pipeline
```

**এনভায়রনমেন্ট ভেরিয়েবল:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set RAG_QUESTION="Why use RAG with local inference?"
set EMBED_MODEL=sentence-transformers/all-MiniLM-L6-v2
```

### সেশন ০২: RAG মূল্যায়ন (Ragas)

```bash
cd Workshop/samples
python -m session02.rag_eval_ragas
```

**দ্রষ্টব্য**: নিম্নলিখিত কমান্ডের মাধ্যমে অতিরিক্ত নির্ভরতা ইনস্টল করতে হবে `requirements.txt`

### সেশন ০৩: বেঞ্চমার্কিং

```bash
cd Workshop/samples
python -m session03.benchmark_oss_models
```

**এনভায়রনমেন্ট ভেরিয়েবল:**
```bash
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=5
set BENCH_PROMPT="Explain RAG briefly"
set BENCH_STREAM=1
```

**আউটপুট**: লেটেন্সি, থ্রুপুট এবং প্রথম টোকেনের মেট্রিকসহ JSON

### সেশন ০৪: মডেল তুলনা

```bash
cd Workshop/samples
python -m session04.model_compare
```

**এনভায়রনমেন্ট ভেরিয়েবল:**
```bash
set SLM_ALIAS=qwen3-0.6b
set LLM_ALIAS=qwen2.5-7b
set COMPARE_PROMPT="List 5 benefits of local AI inference"
```

### সেশন ০৫: মাল্টি-এজেন্ট অর্কেস্ট্রেশন

```bash
cd Workshop/samples
python -m session05.agents_orchestrator
```

**এনভায়রনমেন্ট ভেরিয়েবল:**
```bash
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=qwen3-0.6b
set AGENT_QUESTION="Explain why edge AI matters for compliance"
```

### সেশন ০৬: মডেল রাউটার

```bash
cd Workshop/samples
python -m session06.models_router
```

**রাউটিং লজিক পরীক্ষা করে** একাধিক ইনটেন্টসহ (কোড, সংক্ষিপ্তসার, শ্রেণিবিন্যাস)

### সেশন ০৬: পাইপলাইন

```bash
python -m session06.models_pipeline
```

**জটিল বহু-ধাপের পাইপলাইন** পরিকল্পনা, সম্পাদন এবং পরিমার্জনসহ

## স্ক্রিপ্ট

### বেঞ্চমার্ক প্রতিবেদন রপ্তানি করুন

```bash
cd Workshop/scripts
python export_benchmark_markdown.py \
    --models "qwen3-0.6b,qwen2.5-0.5b" \
    --prompt "Explain RAG briefly" \
    --rounds 3 \
    --output benchmark_report.md
```

**আউটপুট**: Markdown টেবিল + JSON মেট্রিক

### Markdown CLI প্যাটার্ন লিন্ট করুন

```bash
python lint_markdown_cli.py --verbose
```

**উদ্দেশ্য**: নথিতে অবচিত CLI প্যাটার্ন শনাক্ত করা

## পরীক্ষা

### স্মোক টেস্ট

```bash
cd Workshop
python -m tests.smoke
```

**পরীক্ষা করে**: গুরুত্বপূর্ণ নমুনাগুলোর মৌলিক কার্যকারিতা

## সমস্যা সমাধান

### পরিষেবা চলছে না

```bash
# Check status
foundry server status

# Start if not running
foundry server start

# Load a model
foundry run phi-4-mini
```

### মডিউল ইমপোর্ট ত্রুটি

```bash
# Ensure virtual environment is activated
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# Reinstall dependencies
pip install -r requirements.txt
```

### সংযোগ ত্রুটি

```bash
# Check endpoint
foundry server status

# Set explicit endpoint if needed
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>
```

### মডেল খুঁজে পাওয়া যায়নি

```bash
# List available models
foundry model list

# Download and run a model
foundry run phi-4-mini
```

## এনভায়রনমেন্ট ভেরিয়েবল নির্দেশিকা

### মূল কনফিগারেশন
| ভেরিয়েবল | ডিফল্ট | বিবরণ |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | পরিবর্তনশীল | যে মডেল অ্যালিয়াস ব্যবহার করতে হবে |
| `FOUNDRY_LOCAL_ENDPOINT` | (খালি) | বিদ্যমান OpenAI-সামঞ্জস্যপূর্ণ পরিষেবার সঙ্গে সংযোগ করুন |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | ঐচ্ছিক স্থানীয় SDK পরিষেবা বাইন্ড URL |
| `SHOW_USAGE` | `0` | টোকেন ব্যবহারের পরিসংখ্যান দেখান |
| `RETRY_ON_FAIL` | `1` | পুনঃচেষ্টার লজিক সক্রিয় করুন |
| `RETRY_BACKOFF` | `1.0` | পুনঃচেষ্টার প্রাথমিক বিলম্ব (সেকেন্ড) |

### সেশনভিত্তিক
| ভেরিয়েবল | ডিফল্ট | বিবরণ |
|----------|---------|-------------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | এমবেডিং মডেল |
| `RAG_QUESTION` | নমুনা দেখুন | RAG পরীক্ষার প্রশ্ন |
| `BENCH_MODELS` | পরিবর্তনশীল | কমা দিয়ে পৃথক করা মডেল |
| `BENCH_ROUNDS` | `3` | বেঞ্চমার্ক পুনরাবৃত্তির সংখ্যা |
| `BENCH_PROMPT` | নমুনা দেখুন | বেঞ্চমার্ক প্রম্পট |
| `BENCH_STREAM` | `0` | প্রথম টোকেনের লেটেন্সি পরিমাপ করুন |
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | প্রধান এজেন্ট মডেল |
| `AGENT_MODEL_EDITOR` | প্রধান | এডিটর এজেন্ট মডেল |
| `SLM_ALIAS` | `qwen3-0.6b` | ছোট ভাষা মডেল |
| `LLM_ALIAS` | `qwen2.5-7b` | বড় ভাষা মডেল |
| `COMPARE_PROMPT` | নমুনা দেখুন | তুলনার প্রম্পট |

## প্রস্তাবিত মডেল

### উন্নয়ন ও পরীক্ষা
- **qwen3-0.6b** - CPU-তে চালানোর উপযোগী ছোট আকারের প্রাথমিক বিকল্প
- **phi-4-mini** - মান ও গতির ভারসাম্যপূর্ণ সমন্বয়
- **qwen2.5-0.5b** - শ্রেণিবিন্যাসের জন্য অত্যন্ত দ্রুত
- **qwen3-1.7b** - Qwen 3-এর আরও বড় বিকল্প

### প্রোডাকশন পরিস্থিতি
- **phi-4-mini** - সাধারণ কাজে ব্যবহারযোগ্য
- **qwen2.5-coder-0.5b** - কোড তৈরি
- **qwen2.5-7b** - উচ্চমানের উত্তর

## SDK ডকুমেন্টেশন

- **Foundry Local**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python

## সহায়তা নিন

1. পরিষেবার অবস্থা পরীক্ষা করুন: `foundry server status`
2. লগ দেখুন: Foundry Local পরিষেবার লগ পরীক্ষা করুন
3. SDK ডকুমেন্টেশন দেখুন: https://github.com/microsoft/Foundry-Local
4. নমুনা কোড পর্যালোচনা করুন: সব নমুনায় বিস্তারিত ডকস্ট্রিং রয়েছে

## পরবর্তী পদক্ষেপ

1. কর্মশালার সব সেশন ক্রমানুসারে সম্পন্ন করুন
2. বিভিন্ন মডেল নিয়ে পরীক্ষা করুন
3. নিজের ব্যবহারের ক্ষেত্রে অনুযায়ী নমুনাগুলো পরিবর্তন করুন

---

**সর্বশেষ হালনাগাদ**: 2025-01-08  
**কর্মশালার সংস্করণ**: সর্বশেষ  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->