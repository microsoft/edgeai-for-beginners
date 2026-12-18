# Gabay sa Mabilisang Pagsisimula ng Workshop

## Mga Kinakailangan

### 1. I-install ang Foundry Local

Sundin ang opisyal na gabay sa pag-install:
https://github.com/microsoft/Foundry-Local

```bash
# Start Foundry Local service
foundry server start

# Load a small CPU-capable model
foundry run qwen3-0.6b

# Verify service is running
foundry server status
```

### 2. I-install ang mga Dependency ng Python

Mula sa direktoryo ng Workshop:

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

## Pagpapatakbo ng mga Sample ng Workshop

### Sesyon 01: Pangunahing Chat

```bash
cd Workshop/samples
python -m session01.chat_bootstrap "What are the benefits of local AI?"
```

**Mga Variable ng Kapaligiran:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
```

### Sesyon 02: Pipeline ng RAG

```bash
cd Workshop/samples
python -m session02.rag_pipeline
```

**Mga Variable ng Kapaligiran:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set RAG_QUESTION="Why use RAG with local inference?"
set EMBED_MODEL=sentence-transformers/all-MiniLM-L6-v2
```

### Sesyon 02: Pagsusuri ng RAG (Ragas)

```bash
cd Workshop/samples
python -m session02.rag_eval_ragas
```

**Paalala**: Nangangailangan ng mga karagdagang dependency na ini-install gamit ang `requirements.txt`

### Sesyon 03: Pagsusukat ng Benchmark

```bash
cd Workshop/samples
python -m session03.benchmark_oss_models
```

**Mga Variable ng Kapaligiran:**
```bash
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=5
set BENCH_PROMPT="Explain RAG briefly"
set BENCH_STREAM=1
```

**Output**: JSON na may mga sukatan ng latency, throughput, at unang token

### Sesyon 04: Paghahambing ng mga Modelo

```bash
cd Workshop/samples
python -m session04.model_compare
```

**Mga Variable ng Kapaligiran:**
```bash
set SLM_ALIAS=qwen3-0.6b
set LLM_ALIAS=qwen2.5-7b
set COMPARE_PROMPT="List 5 benefits of local AI inference"
```

### Sesyon 05: Orkestra ng Maramihang Agent

```bash
cd Workshop/samples
python -m session05.agents_orchestrator
```

**Mga Variable ng Kapaligiran:**
```bash
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=qwen3-0.6b
set AGENT_QUESTION="Explain why edge AI matters for compliance"
```

### Sesyon 06: Router ng Modelo

```bash
cd Workshop/samples
python -m session06.models_router
```

**Sinusubok ang lohika ng pagruruta** gamit ang maraming intensiyon (code, pagbubuod, pag-uuri)

### Sesyon 06: Pipeline

```bash
python -m session06.models_pipeline
```

**Masalimuot na pipeline na may maraming hakbang** na may pagpaplano, pagpapatupad, at pagpipino

## Mga Script

### I-export ang Ulat ng Benchmark

```bash
cd Workshop/scripts
python export_benchmark_markdown.py \
    --models "qwen3-0.6b,qwen2.5-0.5b" \
    --prompt "Explain RAG briefly" \
    --rounds 3 \
    --output benchmark_report.md
```

**Output**: Talahanayan sa Markdown + mga sukatan sa JSON

### Mga Pattern ng CLI para sa Lint ng Markdown

```bash
python lint_markdown_cli.py --verbose
```

**Layunin**: Tukuyin ang mga hindi na ginagamit na pattern ng CLI sa dokumentasyon

## Pagsubok

### Mga Smoke Test

```bash
cd Workshop
python -m tests.smoke
```

**Mga Pagsubok**: Pangunahing paggana ng mahahalagang sample

## Pag-troubleshoot

### Hindi Tumatakbo ang Serbisyo

```bash
# Check status
foundry server status

# Start if not running
foundry server start

# Load a model
foundry run phi-4-mini
```

### Mga Error sa Pag-import ng Module

```bash
# Ensure virtual environment is activated
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# Reinstall dependencies
pip install -r requirements.txt
```

### Mga Error sa Koneksyon

```bash
# Check endpoint
foundry server status

# Set explicit endpoint if needed
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>
```

### Hindi Nahanap ang Modelo

```bash
# List available models
foundry model list

# Download and run a model
foundry run phi-4-mini
```

## Sanggunian ng mga Variable ng Kapaligiran

### Pangunahing Configuration
| Variable | Default | Paglalarawan |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | Nag-iiba-iba | Alias ng modelong gagamitin |
| `FOUNDRY_LOCAL_ENDPOINT` | (walang laman) | Kumonekta sa umiiral nang serbisyong tugma sa OpenAI |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | Opsyonal na URL ng bind ng lokal na serbisyo ng SDK |
| `SHOW_USAGE` | `0` | Ipakita ang mga istatistika ng paggamit ng token |
| `RETRY_ON_FAIL` | `1` | Paganahin ang lohika ng muling pagsubok |
| `RETRY_BACKOFF` | `1.0` | Paunang pagkaantala bago muling sumubok (segundo) |

### Partikular sa Sesyon
| Variable | Default | Paglalarawan |
|----------|---------|-------------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | Modelo ng embedding |
| `RAG_QUESTION` | Tingnan ang sample | Tanong sa pagsubok ng RAG |
| `BENCH_MODELS` | Nag-iiba-iba | Mga modelong pinaghihiwalay ng kuwit |
| `BENCH_ROUNDS` | `3` | Mga pag-ulit ng benchmark |
| `BENCH_PROMPT` | Tingnan ang sample | Prompt ng benchmark |
| `BENCH_STREAM` | `0` | Sukatin ang latency ng unang token |
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | Pangunahing modelo ng agent |
| `AGENT_MODEL_EDITOR` | Pangunahin | Modelo ng agent na Editor |
| `SLM_ALIAS` | `qwen3-0.6b` | Maliit na modelo ng wika |
| `LLM_ALIAS` | `qwen2.5-7b` | Malaking modelo ng wika |
| `COMPARE_PROMPT` | Tingnan ang sample | Prompt para sa paghahambing |

## Mga Inirerekomendang Modelo

### Pag-develop at Pagsubok
- **qwen3-0.6b** - Panimulang opsyon na kayang patakbuhin sa CPU
- **phi-4-mini** - Balanseng kalidad at bilis
- **qwen2.5-0.5b** - Napakabilis para sa pag-uuri
- **qwen3-1.7b** - Mas malaking opsyon ng Qwen 3

### Mga Sitwasyon sa Produksyon
- **phi-4-mini** - Pangkalahatang gamit
- **qwen2.5-coder-0.5b** - Pagbuo ng code
- **qwen2.5-7b** - Mga de-kalidad na tugon

## Dokumentasyon ng SDK

- **Foundry Local**: https://github.com/microsoft/Foundry-Local
- **SDK ng Python**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python

## Humingi ng Tulong

1. Tingnan ang status ng serbisyo: `foundry server status`
2. Tingnan ang mga log: Suriin ang mga log ng serbisyo ng Foundry Local
3. Tingnan ang dokumentasyon ng SDK: https://github.com/microsoft/Foundry-Local
4. Suriin ang sample code: May detalyadong docstring ang lahat ng sample

## Mga Susunod na Hakbang

1. Kumpletuhin nang sunod-sunod ang lahat ng sesyon ng workshop
2. Mag-eksperimento gamit ang iba't ibang modelo
3. Baguhin ang mga sample para sa sarili mong mga gamit

---

**Huling Na-update**: 2025-01-08  
**Bersyon ng Workshop**: Pinakabago  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->