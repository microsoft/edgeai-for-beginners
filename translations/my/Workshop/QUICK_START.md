# Workshop အမြန်စတင်လမ်းညွှန်

## ကြိုတင်လိုအပ်ချက်များ

### ၁။ Foundry Local ကို ထည့်သွင်းပါ

တရားဝင် ထည့်သွင်းမှုလမ်းညွှန်ကို လိုက်နာပါ။
https://github.com/microsoft/Foundry-Local

```bash
# Start Foundry Local service
foundry server start

# Load a small CPU-capable model
foundry run qwen3-0.6b

# Verify service is running
foundry server status
```

### ၂။ Python မှီခိုမှုများကို ထည့်သွင်းပါ

Workshop လမ်းညွှန်ထဲမှ:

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

## Workshop နမူနာများကို လုပ်ဆောင်ခြင်း

### Session 01: အခြေခံ စကားပြော

```bash
cd Workshop/samples
python -m session01.chat_bootstrap "What are the benefits of local AI?"
```

**ပတ်ဝန်းကျင် ကိန်းရှင်များ:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
```

### Session 02: RAG လုပ်ငန်းစဉ်ပိုက်လိုင်း

```bash
cd Workshop/samples
python -m session02.rag_pipeline
```

**ပတ်ဝန်းကျင် ကိန်းရှင်များ:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set RAG_QUESTION="Why use RAG with local inference?"
set EMBED_MODEL=sentence-transformers/all-MiniLM-L6-v2
```

### Session 02: RAG အကဲဖြတ်ခြင်း (Ragas)

```bash
cd Workshop/samples
python -m session02.rag_eval_ragas
```

**မှတ်ချက်**: မှတစ်ဆင့် ထည့်သွင်းထားရန်လိုအပ်သော ထပ်ဆောင်းမှီခိုမှုများ လိုအပ်သည် `requirements.txt`

### Session 03: စွမ်းဆောင်ရည်တိုင်းတာခြင်း

```bash
cd Workshop/samples
python -m session03.benchmark_oss_models
```

**ပတ်ဝန်းကျင် ကိန်းရှင်များ:**
```bash
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=5
set BENCH_PROMPT="Explain RAG briefly"
set BENCH_STREAM=1
```

**အထွက်**: တုံ့ပြန်ချိန်၊ လုပ်ဆောင်နှုန်းနှင့် ပထမဆုံးတိုကင် မက်ထရစ်များပါဝင်သော JSON

### Session 04: မော်ဒယ်နှိုင်းယှဉ်ခြင်း

```bash
cd Workshop/samples
python -m session04.model_compare
```

**ပတ်ဝန်းကျင် ကိန်းရှင်များ:**
```bash
set SLM_ALIAS=qwen3-0.6b
set LLM_ALIAS=qwen2.5-7b
set COMPARE_PROMPT="List 5 benefits of local AI inference"
```

### Session 05: အေးဂျင့်များစွာကို စီမံညှိနှိုင်းခြင်း

```bash
cd Workshop/samples
python -m session05.agents_orchestrator
```

**ပတ်ဝန်းကျင် ကိန်းရှင်များ:**
```bash
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=qwen3-0.6b
set AGENT_QUESTION="Explain why edge AI matters for compliance"
```

### Session 06: မော်ဒယ် ရွေးချယ်ပို့ဆောင်ကိရိယာ

```bash
cd Workshop/samples
python -m session06.models_router
```

**ပို့ဆောင်ရွေးချယ်မှု ယုတ္တိကို စမ်းသပ်သည်** ရည်ရွယ်ချက်များစွာဖြင့် (ကုဒ်၊ အကျဉ်းချုပ်၊ အမျိုးအစားခွဲခြားခြင်း)

### Session 06: လုပ်ငန်းစဉ်ပိုက်လိုင်း

```bash
python -m session06.models_pipeline
```

**ရှုပ်ထွေးသော အဆင့်များစွာပါ လုပ်ငန်းစဉ်ပိုက်လိုင်း** အစီအစဉ်ရေးဆွဲခြင်း၊ လုပ်ဆောင်ခြင်းနှင့် ပြန်လည်ပြင်ဆင်ခြင်းတို့ပါဝင်သော

## စခရစ်များ

### စံနှုန်းတိုင်းတာမှု အစီရင်ခံစာ ထုတ်ယူရန်

```bash
cd Workshop/scripts
python export_benchmark_markdown.py \
    --models "qwen3-0.6b,qwen2.5-0.5b" \
    --prompt "Explain RAG briefly" \
    --rounds 3 \
    --output benchmark_report.md
```

**အထွက်**: Markdown ဇယား + JSON မက်ထရစ်များ

### Markdown CLI ပုံစံများကို စစ်ဆေးရန်

```bash
python lint_markdown_cli.py --verbose
```

**ရည်ရွယ်ချက်**: စာရွက်စာတမ်းများတွင် အသုံးမပြုရန် သတ်မှတ်ထားသော CLI ပုံစံများကို ရှာဖွေဖော်ထုတ်ရန်

## စမ်းသပ်ခြင်း

### အခြေခံ လုပ်ဆောင်မှု စမ်းသပ်ချက်များ

```bash
cd Workshop
python -m tests.smoke
```

**စမ်းသပ်ချက်များ**: အဓိက နမူနာများ၏ အခြေခံလုပ်ဆောင်ချက်များ

## ပြဿနာဖြေရှင်းခြင်း

### ဝန်ဆောင်မှု လုပ်ဆောင်မနေပါ

```bash
# Check status
foundry server status

# Start if not running
foundry server start

# Load a model
foundry run phi-4-mini
```

### မော်ဂျူး တင်သွင်းမှု အမှားများ

```bash
# Ensure virtual environment is activated
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# Reinstall dependencies
pip install -r requirements.txt
```

### ချိတ်ဆက်မှု အမှားများ

```bash
# Check endpoint
foundry server status

# Set explicit endpoint if needed
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>
```

### မော်ဒယ်ကို ရှာမတွေ့ပါ

```bash
# List available models
foundry model list

# Download and run a model
foundry run phi-4-mini
```

## ပတ်ဝန်းကျင် ကိန်းရှင်များ ရည်ညွှန်းချက်

### အဓိက ဖွဲ့စည်းသတ်မှတ်မှု
| ကိန်းရှင် | မူလတန်ဖိုး | ဖော်ပြချက် |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | ကွဲပြားနိုင်သည် | အသုံးပြုမည့် မော်ဒယ် အမည်ဝှက် |
| `FOUNDRY_LOCAL_ENDPOINT` | (ဗလာ) | ရှိပြီးသား OpenAI နှင့် ကိုက်ညီသော ဝန်ဆောင်မှုတစ်ခုသို့ ချိတ်ဆက်ရန် |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | ရွေးချယ်နိုင်သော ဒေသတွင်း SDK ဝန်ဆောင်မှု ချိတ်ဆက်လိပ်စာ |
| `SHOW_USAGE` | `0` | တိုကင် အသုံးပြုမှု စာရင်းအင်းများကို ပြသရန် |
| `RETRY_ON_FAIL` | `1` | ပြန်လည်ကြိုးစားမှု ယုတ္တိကို ဖွင့်ရန် |
| `RETRY_BACKOFF` | `1.0` | ပြန်လည်ကြိုးစားမှုအတွက် ကနဦး စောင့်ဆိုင်းချိန် (စက္ကန့်) |

### Session အလိုက်
| ကိန်းရှင် | မူလတန်ဖိုး | ဖော်ပြချက် |
|----------|---------|-------------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | မြှုပ်သွင်းမှု မော်ဒယ် |
| `RAG_QUESTION` | နမူနာကို ကြည့်ပါ | RAG စမ်းသပ်မေးခွန်း |
| `BENCH_MODELS` | ကွဲပြားနိုင်သည် | ကော်မာဖြင့် ခွဲထားသော မော်ဒယ်များ |
| `BENCH_ROUNDS` | `3` | စံနှုန်းတိုင်းတာမှု ထပ်ခါတလဲလဲ လုပ်ဆောင်မှုများ |
| `BENCH_PROMPT` | နမူနာကို ကြည့်ပါ | စံနှုန်းတိုင်းတာမှု အမှာစာ |
| `BENCH_STREAM` | `0` | ပထမဆုံးတိုကင် ရောက်ရှိချိန်ကို တိုင်းတာရန် |
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | အဓိက အေးဂျင့် မော်ဒယ် |
| `AGENT_MODEL_EDITOR` | အဓိက | တည်းဖြတ်သူ အေးဂျင့် မော်ဒယ် |
| `SLM_ALIAS` | `qwen3-0.6b` | သေးငယ်သော ဘာသာစကား မော်ဒယ် |
| `LLM_ALIAS` | `qwen2.5-7b` | ကြီးမားသော ဘာသာစကား မော်ဒယ် |
| `COMPARE_PROMPT` | နမူနာကို ကြည့်ပါ | နှိုင်းယှဉ်မှု အမှာစာ |

## အကြံပြုထားသော မော်ဒယ်များ

### ဖွံ့ဖြိုးရေးနှင့် စမ်းသပ်ခြင်း
- **qwen3-0.6b** - CPU ဖြင့် လုပ်ဆောင်နိုင်သည့် အရွယ်အစားသေးသော စတင်အသုံးပြုရန် ရွေးချယ်မှု
- **phi-4-mini** - အရည်အသွေးနှင့် မြန်နှုန်း မျှတမှုရှိသည်
- **qwen2.5-0.5b** - အမျိုးအစားခွဲခြားရာတွင် အလွန်မြန်သည်
- **qwen3-1.7b** - ပိုကြီးသော Qwen 3 ရွေးချယ်မှု

### ထုတ်လုပ်ရေး အခြေအနေများ
- **phi-4-mini** - အထွေထွေသုံး
- **qwen2.5-coder-0.5b** - ကုဒ်ထုတ်လုပ်ခြင်း
- **qwen2.5-7b** - အရည်အသွေးမြင့် တုံ့ပြန်မှုများ

## SDK စာရွက်စာတမ်းများ

- **Foundry Local**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python

## အကူအညီ ရယူရန်

1. ဝန်ဆောင်မှု အခြေအနေကို စစ်ဆေးပါ: `foundry server status`
2. မှတ်တမ်းများကို ကြည့်ပါ: Foundry Local ဝန်ဆောင်မှု မှတ်တမ်းများကို စစ်ဆေးပါ
3. SDK စာရွက်စာတမ်းများကို စစ်ဆေးပါ: https://github.com/microsoft/Foundry-Local
4. နမူနာကုဒ်ကို ပြန်လည်သုံးသပ်ပါ: နမူနာအားလုံးတွင် အသေးစိတ် docstring များ ပါရှိသည်

## နောက်တစ်ဆင့်များ

1. Workshop အစီအစဉ်များအားလုံးကို အစဉ်လိုက် ပြီးမြောက်အောင် လုပ်ဆောင်ပါ
2. မတူညီသော မော်ဒယ်များဖြင့် စမ်းသပ်ကြည့်ပါ
3. သင့်အသုံးပြုမှုအခြေအနေများအတွက် နမူနာများကို ပြင်ဆင်ပါ

---

**နောက်ဆုံး ပြင်ဆင်သည့်ရက်စွဲ**: 2025-01-08  
**Workshop ဗားရှင်း**: နောက်ဆုံးထွက်  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->