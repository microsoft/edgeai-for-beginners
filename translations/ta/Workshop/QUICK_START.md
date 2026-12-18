# பட்டறை விரைவு தொடக்க வழிகாட்டி

## முன்நிபந்தனைகள்

### 1. Foundry Local-ஐ நிறுவவும்

அதிகாரப்பூர்வ நிறுவல் வழிகாட்டியைப் பின்பற்றவும்:
https://github.com/microsoft/Foundry-Local

```bash
# Start Foundry Local service
foundry server start

# Load a small CPU-capable model
foundry run qwen3-0.6b

# Verify service is running
foundry server status
```

### 2. Python சார்புநிலைகளை நிறுவவும்

Workshop கோப்பகத்திலிருந்து:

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

## பட்டறை மாதிரிகளை இயக்குதல்

### அமர்வு 01: அடிப்படை உரையாடல்

```bash
cd Workshop/samples
python -m session01.chat_bootstrap "What are the benefits of local AI?"
```

**சூழல் மாறிகள்:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
```

### அமர்வு 02: RAG பைப்லைன்

```bash
cd Workshop/samples
python -m session02.rag_pipeline
```

**சூழல் மாறிகள்:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set RAG_QUESTION="Why use RAG with local inference?"
set EMBED_MODEL=sentence-transformers/all-MiniLM-L6-v2
```

### அமர்வு 02: RAG மதிப்பீடு (Ragas)

```bash
cd Workshop/samples
python -m session02.rag_eval_ragas
```

**குறிப்பு**: இதன் மூலம் நிறுவப்படும் கூடுதல் சார்புநிலைகள் தேவை `requirements.txt`

### அமர்வு 03: செயல்திறன் அளவிடுதல்

```bash
cd Workshop/samples
python -m session03.benchmark_oss_models
```

**சூழல் மாறிகள்:**
```bash
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=5
set BENCH_PROMPT="Explain RAG briefly"
set BENCH_STREAM=1
```

**வெளியீடு**: தாமதம், செயல்திறன் மற்றும் முதல் டோக்கன் அளவீடுகளைக் கொண்ட JSON

### அமர்வு 04: மாதிரி ஒப்பீடு

```bash
cd Workshop/samples
python -m session04.model_compare
```

**சூழல் மாறிகள்:**
```bash
set SLM_ALIAS=qwen3-0.6b
set LLM_ALIAS=qwen2.5-7b
set COMPARE_PROMPT="List 5 benefits of local AI inference"
```

### அமர்வு 05: பல முகவர் ஒருங்கிணைப்பு

```bash
cd Workshop/samples
python -m session05.agents_orchestrator
```

**சூழல் மாறிகள்:**
```bash
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=qwen3-0.6b
set AGENT_QUESTION="Explain why edge AI matters for compliance"
```

### அமர்வு 06: மாதிரி திசைவி

```bash
cd Workshop/samples
python -m session06.models_router
```

**திசைவிடும் தர்க்கத்தைச் சோதிக்கிறது** பல நோக்கங்களுடன் (குறியீடு, சுருக்கம், வகைப்படுத்தல்)

### அமர்வு 06: பைப்லைன்

```bash
python -m session06.models_pipeline
```

**சிக்கலான பல-படி பைப்லைன்** திட்டமிடல், செயலாக்கம் மற்றும் செம்மைப்படுத்தலுடன்

## ஸ்கிரிப்டுகள்

### செயல்திறன் அறிக்கையை ஏற்றுமதி செய்

```bash
cd Workshop/scripts
python export_benchmark_markdown.py \
    --models "qwen3-0.6b,qwen2.5-0.5b" \
    --prompt "Explain RAG briefly" \
    --rounds 3 \
    --output benchmark_report.md
```

**வெளியீடு**: Markdown அட்டவணை + JSON அளவீடுகள்

### Markdown CLI வடிவங்களை லிண்ட் செய்

```bash
python lint_markdown_cli.py --verbose
```

**நோக்கம்**: ஆவணங்களில் காலாவதியான CLI வடிவங்களைக் கண்டறிதல்

## சோதனை

### அடிப்படைச் சோதனைகள்

```bash
cd Workshop
python -m tests.smoke
```

**சோதனைகள்**: முக்கிய மாதிரிகளின் அடிப்படைச் செயல்பாடு

## சிக்கல் தீர்த்தல்

### சேவை இயங்கவில்லை

```bash
# Check status
foundry server status

# Start if not running
foundry server start

# Load a model
foundry run phi-4-mini
```

### தொகுதி இறக்குமதிப் பிழைகள்

```bash
# Ensure virtual environment is activated
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# Reinstall dependencies
pip install -r requirements.txt
```

### இணைப்புப் பிழைகள்

```bash
# Check endpoint
foundry server status

# Set explicit endpoint if needed
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>
```

### மாதிரி கிடைக்கவில்லை

```bash
# List available models
foundry model list

# Download and run a model
foundry run phi-4-mini
```

## சூழல் மாறி குறிப்புகள்

### முக்கிய உள்ளமைவு
| மாறி | இயல்புநிலை | விளக்கம் |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | மாறுபடும் | பயன்படுத்த வேண்டிய மாதிரிப் பெயர் |
| `FOUNDRY_LOCAL_ENDPOINT` | (காலி) | ஏற்கெனவே உள்ள OpenAI-இணக்கமான சேவையுடன் இணைக்கவும் |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | விருப்பத்தேர்வான உள்ளூர் SDK சேவை பிணைப்பு URL |
| `SHOW_USAGE` | `0` | டோக்கன் பயன்பாட்டு புள்ளிவிவரங்களைக் காட்டு |
| `RETRY_ON_FAIL` | `1` | மீண்டும் முயற்சிக்கும் தர்க்கத்தை இயக்கு |
| `RETRY_BACKOFF` | `1.0` | ஆரம்ப மீள்முயற்சி தாமதம் (விநாடிகள்) |

### அமர்வு சார்ந்தவை
| மாறி | இயல்புநிலை | விளக்கம் |
|----------|---------|-------------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | உட்பொதிவு மாதிரி |
| `RAG_QUESTION` | மாதிரியைப் பார்க்கவும் | RAG சோதனைக் கேள்வி |
| `BENCH_MODELS` | மாறுபடும் | காற்புள்ளியால் பிரிக்கப்பட்ட மாதிரிகள் |
| `BENCH_ROUNDS` | `3` | செயல்திறன் அளவீட்டு மறுமுறைகள் |
| `BENCH_PROMPT` | மாதிரியைப் பார்க்கவும் | செயல்திறன் அளவீட்டுக் கட்டளை |
| `BENCH_STREAM` | `0` | முதல் டோக்கன் தாமதத்தை அளவிடு |
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | முதன்மை முகவர் மாதிரி |
| `AGENT_MODEL_EDITOR` | முதன்மை | திருத்தி முகவர் மாதிரி |
| `SLM_ALIAS` | `qwen3-0.6b` | சிறிய மொழி மாதிரி |
| `LLM_ALIAS` | `qwen2.5-7b` | பெரிய மொழி மாதிரி |
| `COMPARE_PROMPT` | மாதிரியைப் பார்க்கவும் | ஒப்பீட்டுக் கட்டளை |

## பரிந்துரைக்கப்படும் மாதிரிகள்

### உருவாக்கம் மற்றும் சோதனை
- **qwen3-0.6b** - CPU-வில் இயங்கக்கூடிய சிறிய தொடக்கத் தேர்வு
- **phi-4-mini** - தரம் மற்றும் வேகத்தின் சமநிலை
- **qwen2.5-0.5b** - வகைப்படுத்தலுக்கு மிகவும் விரைவானது
- **qwen3-1.7b** - பெரிய Qwen 3 விருப்பம்

### உற்பத்திச் சூழல்கள்
- **phi-4-mini** - பொதுப் பயன்பாட்டிற்கு
- **qwen2.5-coder-0.5b** - குறியீடு உருவாக்கம்
- **qwen2.5-7b** - உயர்தரமான பதில்கள்

## SDK ஆவணங்கள்

- **Foundry Local**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python

## உதவி பெறுதல்

1. சேவை நிலையைச் சரிபார்க்கவும்: `foundry server status`
2. பதிவுகளைக் காண்க: Foundry Local சேவைப் பதிவுகளைச் சரிபார்க்கவும்
3. SDK ஆவணங்களைச் சரிபார்க்கவும்: https://github.com/microsoft/Foundry-Local
4. மாதிரிக் குறியீட்டை மதிப்பாய்வு செய்யவும்: அனைத்து மாதிரிகளிலும் விரிவான docstring-கள் உள்ளன

## அடுத்த படிகள்

1. பட்டறை அமர்வுகள் அனைத்தையும் வரிசையாக முடிக்கவும்
2. வெவ்வேறு மாதிரிகளுடன் பரிசோதனை செய்யவும்
3. உங்கள் பயன்பாட்டு நிகழ்வுகளுக்கு ஏற்ப மாதிரிகளை மாற்றியமைக்கவும்

---

**கடைசியாகப் புதுப்பிக்கப்பட்டது**: 2025-01-08  
**பட்டறை பதிப்பு**: சமீபத்தியது  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->