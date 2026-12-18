# Mwongozo wa Kuanza Haraka wa Warsha

## Mahitaji ya Awali

### 1. Sakinisha Foundry Local

Fuata mwongozo rasmi wa usakinishaji:
https://github.com/microsoft/Foundry-Local

```bash
# Start Foundry Local service
foundry server start

# Load a small CPU-capable model
foundry run qwen3-0.6b

# Verify service is running
foundry server status
```

### 2. Sakinisha Vitegemezi vya Python

Kutoka kwenye saraka ya Workshop:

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

## Kuendesha Sampuli za Workshop

### Kipindi cha 01: Gumzo la Msingi

```bash
cd Workshop/samples
python -m session01.chat_bootstrap "What are the benefits of local AI?"
```

**Vigezo vya Mazingira:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
```

### Kipindi cha 02: Mchakato wa RAG

```bash
cd Workshop/samples
python -m session02.rag_pipeline
```

**Vigezo vya Mazingira:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set RAG_QUESTION="Why use RAG with local inference?"
set EMBED_MODEL=sentence-transformers/all-MiniLM-L6-v2
```

### Kipindi cha 02: Tathmini ya RAG (Ragas)

```bash
cd Workshop/samples
python -m session02.rag_eval_ragas
```

**Dokezo**: Inahitaji vitegemezi vya ziada vilivyosakinishwa kupitia `requirements.txt`

### Kipindi cha 03: Upimaji wa Utendaji

```bash
cd Workshop/samples
python -m session03.benchmark_oss_models
```

**Vigezo vya Mazingira:**
```bash
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=5
set BENCH_PROMPT="Explain RAG briefly"
set BENCH_STREAM=1
```

**Matokeo**: JSON yenye vipimo vya muda wa kusubiri, kasi ya uchakataji na muda hadi tokeni ya kwanza

### Kipindi cha 04: Ulinganishaji wa Miundo

```bash
cd Workshop/samples
python -m session04.model_compare
```

**Vigezo vya Mazingira:**
```bash
set SLM_ALIAS=qwen3-0.6b
set LLM_ALIAS=qwen2.5-7b
set COMPARE_PROMPT="List 5 benefits of local AI inference"
```

### Kipindi cha 05: Uratibu wa Mawakala Wengi

```bash
cd Workshop/samples
python -m session05.agents_orchestrator
```

**Vigezo vya Mazingira:**
```bash
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=qwen3-0.6b
set AGENT_QUESTION="Explain why edge AI matters for compliance"
```

### Kipindi cha 06: Kielekezaji cha Miundo

```bash
cd Workshop/samples
python -m session06.models_router
```

**Hujaribu mantiki ya uelekezaji** kwa nia nyingi (code, summarize, classification)

### Kipindi cha 06: Mchakato wa Hatua kwa Hatua

```bash
python -m session06.models_pipeline
```

**Mchakato changamano wa hatua nyingi** wenye upangaji, utekelezaji na uboreshaji

## Hati

### Hamisha Ripoti ya Upimaji wa Utendaji

```bash
cd Workshop/scripts
python export_benchmark_markdown.py \
    --models "qwen3-0.6b,qwen2.5-0.5b" \
    --prompt "Explain RAG briefly" \
    --rounds 3 \
    --output benchmark_report.md
```

**Matokeo**: Jedwali la Markdown + vipimo vya JSON

### Kagua Mifumo ya CLI ya Markdown

```bash
python lint_markdown_cli.py --verbose
```

**Madhumuni**: Hutambua mifumo ya CLI iliyoondolewa kwenye matumizi katika nyaraka

## Majaribio

### Majaribio ya Haraka

```bash
cd Workshop
python -m tests.smoke
```

**Hujaribu**: utendaji wa msingi wa sampuli muhimu

## Utatuzi wa Matatizo

### Huduma Haifanyi Kazi

```bash
# Check status
foundry server status

# Start if not running
foundry server start

# Load a model
foundry run phi-4-mini
```

### Hitilafu za Kuingiza Moduli

```bash
# Ensure virtual environment is activated
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# Reinstall dependencies
pip install -r requirements.txt
```

### Hitilafu za Muunganisho

```bash
# Check endpoint
foundry server status

# Set explicit endpoint if needed
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>
```

### Muundo Haujapatikana

```bash
# List available models
foundry model list

# Download and run a model
foundry run phi-4-mini
```

## Marejeleo ya Vigezo vya Mazingira

### Usanidi Mkuu
| Kigezo | Chaguomsingi | Maelezo |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | Hutofautiana | Jina mbadala la modeli ya kutumia |
| `FOUNDRY_LOCAL_ENDPOINT` | (tupu) | Unganisha kwenye huduma iliyopo inayooana na OpenAI |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | URL ya hiari ya kufungamanisha huduma ya SDK ya ndani |
| `SHOW_USAGE` | `0` | Onyesha takwimu za matumizi ya tokeni |
| `RETRY_ON_FAIL` | `1` | Washa mantiki ya kujaribu tena |
| `RETRY_BACKOFF` | `1.0` | Muda wa awali wa kusubiri kabla ya kujaribu tena (sekunde) |

### Maalum kwa Kila Kipindi
| Kigezo | Chaguomsingi | Maelezo |
|----------|---------|-------------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | Muundo wa upachikaji |
| `RAG_QUESTION` | Angalia sampuli | Swali la jaribio la RAG |
| `BENCH_MODELS` | Hutofautiana | Miundo iliyotenganishwa kwa koma |
| `BENCH_ROUNDS` | `3` | Marudio ya upimaji wa utendaji |
| `BENCH_PROMPT` | Angalia sampuli | Kidokezo cha upimaji wa utendaji |
| `BENCH_STREAM` | `0` | Pima muda wa kusubiri hadi tokeni ya kwanza |
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | Muundo wa wakala mkuu |
| `AGENT_MODEL_EDITOR` | Mkuu | Muundo wa wakala wa kuhariri |
| `SLM_ALIAS` | `qwen3-0.6b` | Muundo mdogo wa lugha |
| `LLM_ALIAS` | `qwen2.5-7b` | Muundo mkubwa wa lugha |
| `COMPARE_PROMPT` | Angalia sampuli | Kidokezo cha ulinganishaji |

## Miundo Inayopendekezwa

### Uendelezaji na Majaribio
- **qwen3-0.6b** - Chaguo dogo la kuanzia linaloweza kutumia CPU
- **phi-4-mini** - Uwiano mzuri wa ubora na kasi
- **qwen2.5-0.5b** - Haraka sana kwa uainishaji
- **qwen3-1.7b** - Chaguo kubwa zaidi la Qwen 3

### Matukio ya Matumizi ya Uzalishaji
- **phi-4-mini** - Matumizi ya jumla
- **qwen2.5-coder-0.5b** - Uzalishaji wa msimbo
- **qwen2.5-7b** - Majibu ya ubora wa juu

## Nyaraka za SDK

- **Foundry Local**: https://github.com/microsoft/Foundry-Local
- **SDK ya Python**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python

## Pata Usaidizi

1. Angalia hali ya huduma: `foundry server status`
2. Tazama kumbukumbu: Angalia kumbukumbu za huduma ya Foundry Local
3. Angalia nyaraka za SDK: https://github.com/microsoft/Foundry-Local
4. Kagua msimbo wa sampuli: Sampuli zote zina nyaraka za maelezo ya kina ndani ya msimbo

## Hatua Zinazofuata

1. Kamilisha vipindi vyote vya warsha kwa mpangilio
2. Jaribu miundo tofauti
3. Rekebisha sampuli kwa matumizi yako

---

**Ilisasishwa Mwisho**: 2025-01-08  
**Toleo la Warsha**: Hivi karibuni  
**SDK**: SDK ya Python ya Foundry Local 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->