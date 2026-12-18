# Workshop နမူနာများ - အမြန်ကိုးကားကတ်

**နောက်ဆုံးအပ်ဒိတ်**: ၂၀၂၅ ခုနှစ်၊ အောက်တိုဘာ ၈ ရက်

---

## 🚀 အမြန်စတင်ရန်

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

## 📂 နမူနာများအကျဉ်းချုပ်

| အစီအစဉ် | နမူနာ | ရည်ရွယ်ချက် | ကြာချိန် |
|---------|--------|---------|------|
| 01 | `chat_bootstrap.py` | အခြေခံ chat နှင့် streaming | ~စက္ကန့် ၃၀ |
| 02 | `rag_pipeline.py` | embeddings ဖြင့် RAG | ~စက္ကန့် ၄၅ |
| 02 | `rag_eval_ragas.py` | RAG အကဲဖြတ်ခြင်း | ~စက္ကန့် ၆၀ |
| 03 | `benchmark_oss_models.py` | မော်ဒယ် စွမ်းဆောင်ရည် နှိုင်းယှဉ်စမ်းသပ်ခြင်း | ~၂ မိနစ် |
| 04 | `model_compare.py` | SLM နှင့် LLM | ~စက္ကန့် ၄၅ |
| 05 | `agents_orchestrator.py` | အေးဂျင့်များစွာပါစနစ် | ~စက္ကန့် ၆၀ |
| 06 | `models_router.py` | ရည်ရွယ်ချက် လမ်းကြောင်းရွေးချယ်ခြင်း | ~စက္ကန့် ၄၅ |
| 06 | `models_pipeline.py` | အဆင့်များစွာပါ ပိုက်လိုင်း | ~စက္ကန့် ၆၀ |

---

## 🛠️ ပတ်ဝန်းကျင် ကိန်းရှင်များ

### မရှိမဖြစ်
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

### အစီအစဉ်အလိုက်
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

## ✅ အတည်ပြုခြင်းနှင့် စမ်းသပ်ခြင်း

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

## 🐛 ပြဿနာဖြေရှင်းခြင်း

### ချိတ်ဆက်မှု အမှား
```bash
# Check Foundry Local
foundry server status

# Start if needed
foundry server start
foundry run qwen3-0.6b
```

### တင်သွင်းမှု အမှား
```bash
# Install missing dependencies
pip install sentence-transformers ragas==0.4.4 datasets

# Or install all
pip install -r Workshop/requirements.txt
```

### မော်ဒယ်ကို ရှာမတွေ့ပါ
```bash
# List available models
foundry model list

# Download model
foundry model download qwen3-0.6b
```

### စွမ်းဆောင်ရည် နှေးကွေးခြင်း
```bash
# Use smaller model
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b

# Reduce benchmark rounds
set BENCH_ROUNDS=1
```

---

## 📖 အသုံးများသော ပုံစံများ

### အခြေခံ Chat
```python
from workshop_utils import chat_once

text, usage = chat_once(
    'phi-4-mini',
    messages=[{"role": "user", "content": "Hello"}],
    max_tokens=100,
    temperature=0.7
)
```

### Client ရယူရန်
```python
from workshop_utils import get_client

manager, client, model_id = get_client(
    alias='phi-4-mini',
    endpoint=None  # Auto-detect
)
```

### အမှား ကိုင်တွယ်ခြင်း
```python
try:
    manager, client, model_id = get_client(alias)
except Exception as e:
    print(f"[ERROR] Failed: {e}")
    print("[INFO] Check: foundry server status")
    sys.exit(1)
```

### Streaming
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

## 📊 မော်ဒယ် ရွေးချယ်ခြင်း

| မော်ဒယ် | အရွယ်အစား | အသင့်တော်ဆုံး အသုံးပြုမှု | မြန်နှုန်း |
|-------|------|----------|-------|
| `qwen2.5-0.5b` | 0.5B | လျင်မြန်သော အမျိုးအစားခွဲခြားခြင်း | ⚡⚡⚡ |
| `qwen2.5-coder-0.5b` | 0.5B | အမြန် code ရေးသားခြင်း | ⚡⚡⚡ |
| `qwen3-1.7b` | 1.7B | ဖန်တီးမှုဆန်သော စာရေးသားခြင်း | ⚡⚡ |
| `phi-3.5-mini` | 3.5B | Code၊ ပြန်လည်ပြုပြင်ခြင်း | ⚡⚡ |
| `qwen3-0.6b` | 0.6B | အထွေထွေ၊ အနှစ်ချုပ် | ⚡⚡⚡ |
| `phi-4-mini` | 4B | အထွေထွေ၊ အနှစ်ချုပ် | ⚡⚡ |
| `qwen2.5-7b` | 7B | ရှုပ်ထွေးသော ကျိုးကြောင်းဆင်ခြင်မှု | ⚡ |

---

## 🔗 အရင်းအမြစ်များ

- **SDK စာရွက်စာတမ်းများ**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **အမြန်ကိုးကား**: `Workshop/FOUNDRY_SDK_QUICKREF.md`

---

## 💡 အကြံပြုချက်များ

1. **Client များကို cache လုပ်ပါ**: `workshop_utils` သင့်အတွက် cache လုပ်ပေးသည်
2. **သေးငယ်သော မော်ဒယ်များကို အသုံးပြုပါ**: စတင်အသုံးပြုပါ `qwen3-0.6b` စမ်းသပ်ရန်
3. **အသုံးပြုမှု စာရင်းအင်းများကို ဖွင့်ပါ**: သတ်မှတ်ပါ `SHOW_USAGE=1` token များကို ခြေရာခံရန်
4. **Batch processing**: prompt အများအပြားကို အစဉ်လိုက် လုပ်ဆောင်ပါ
5. **လျှော့ချပါ max_tokens**: အမြန်တုံ့ပြန်မှုများအတွက် latency ကို လျှော့ချပေးသည်

---

## 🎯 နမူနာ လုပ်ငန်းစဉ်များ

### အရာအားလုံးကို စမ်းသပ်ပါ
```bash
python scripts/validate_samples.py
python scripts/test_samples.py --quick
```

### မော်ဒယ်များကို နှိုင်းယှဉ်စမ်းသပ်ပါ
```bash
cd samples
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=3
python -m session03.benchmark_oss_models
```

### RAG ပိုက်လိုင်း
```bash
cd samples
set RAG_QUESTION="What is RAG?"
python -m session02.rag_pipeline
```

### အေးဂျင့်များစွာပါစနစ်
```bash
cd samples
set AGENT_QUESTION="Why edge AI for healthcare?"
python -m session05.agents_orchestrator
```

---

**အမြန်အကူအညီ**: မည်သည့်နမူနာကိုမဆို လုပ်ဆောင်ရန် `--help` မှ `samples` လမ်းညွှန်ကိုလည်း စစ်ဆေးနိုင်သည်။
```bash
python -c "import session01.chat_bootstrap; help(session01.chat_bootstrap)"
```

---

**နမူနာအားလုံးကို Foundry Local SDK အတွက် အကောင်းဆုံးကျင့်ထုံးများနှင့်အညီ ၂၀၂၅ ခုနှစ် အောက်တိုဘာလတွင် အပ်ဒိတ်လုပ်ထားသည် ✨** ✨

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->