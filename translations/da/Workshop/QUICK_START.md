# Hurtigstartguide til workshoppen

## Forudsætninger

### 1. Installer Foundry Local

Følg den officielle installationsvejledning:
https://github.com/microsoft/Foundry-Local

```bash
# Start Foundry Local service
foundry server start

# Load a small CPU-capable model
foundry run qwen3-0.6b

# Verify service is running
foundry server status
```

### 2. Installer Python-afhængigheder

Fra Workshop-mappen:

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

## Kørsel af workshopeksempler

### Session 01: Grundlæggende chat

```bash
cd Workshop/samples
python -m session01.chat_bootstrap "What are the benefits of local AI?"
```

**Miljøvariabler:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
```

### Session 02: RAG-pipeline

```bash
cd Workshop/samples
python -m session02.rag_pipeline
```

**Miljøvariabler:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set RAG_QUESTION="Why use RAG with local inference?"
set EMBED_MODEL=sentence-transformers/all-MiniLM-L6-v2
```

### Session 02: RAG-evaluering (Ragas)

```bash
cd Workshop/samples
python -m session02.rag_eval_ragas
```

**Bemærk**: Kræver, at yderligere afhængigheder installeres via `requirements.txt`

### Session 03: Benchmarking

```bash
cd Workshop/samples
python -m session03.benchmark_oss_models
```

**Miljøvariabler:**
```bash
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=5
set BENCH_PROMPT="Explain RAG briefly"
set BENCH_STREAM=1
```

**Output**: JSON med målinger af latenstid, gennemløbshastighed og tid til første token

### Session 04: Sammenligning af modeller

```bash
cd Workshop/samples
python -m session04.model_compare
```

**Miljøvariabler:**
```bash
set SLM_ALIAS=qwen3-0.6b
set LLM_ALIAS=qwen2.5-7b
set COMPARE_PROMPT="List 5 benefits of local AI inference"
```

### Session 05: Orkestrering af flere agenter

```bash
cd Workshop/samples
python -m session05.agents_orchestrator
```

**Miljøvariabler:**
```bash
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=qwen3-0.6b
set AGENT_QUESTION="Explain why edge AI matters for compliance"
```

### Session 06: Modelrouter

```bash
cd Workshop/samples
python -m session06.models_router
```

**Tester routinglogik** med flere hensigter (kode, opsummering, klassificering)

### Session 06: Pipeline

```bash
python -m session06.models_pipeline
```

**Kompleks pipeline med flere trin** med planlægning, udførelse og finpudsning

## Scripts

### Eksportér benchmarkrapport

```bash
cd Workshop/scripts
python export_benchmark_markdown.py \
    --models "qwen3-0.6b,qwen2.5-0.5b" \
    --prompt "Explain RAG briefly" \
    --rounds 3 \
    --output benchmark_report.md
```

**Output**: Markdown-tabel + JSON-målinger

### Lint CLI-mønstre i Markdown

```bash
python lint_markdown_cli.py --verbose
```

**Formål**: Find forældede CLI-mønstre i dokumentationen

## Test

### Røgt test

```bash
cd Workshop
python -m tests.smoke
```

**Tester**: Grundlæggende funktionalitet i vigtige eksempler

## Fejlfinding

### Tjenesten kører ikke

```bash
# Check status
foundry server status

# Start if not running
foundry server start

# Load a model
foundry run phi-4-mini
```

### Fejl ved modulimport

```bash
# Ensure virtual environment is activated
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# Reinstall dependencies
pip install -r requirements.txt
```

### Forbindelsesfejl

```bash
# Check endpoint
foundry server status

# Set explicit endpoint if needed
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>
```

### Modellen blev ikke fundet

```bash
# List available models
foundry model list

# Download and run a model
foundry run phi-4-mini
```

## Reference til miljøvariabler

### Grundlæggende konfiguration
| Variabel | Standardværdi | Beskrivelse |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | Varierer | Modelalias, der skal bruges |
| `FOUNDRY_LOCAL_ENDPOINT` | (tom) | Opret forbindelse til en eksisterende OpenAI-kompatibel tjeneste |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | Valgfri URL til binding af lokal SDK-tjeneste |
| `SHOW_USAGE` | `0` | Vis statistik over tokenforbrug |
| `RETRY_ON_FAIL` | `1` | Aktivér logik for gentagne forsøg |
| `RETRY_BACKOFF` | `1.0` | Indledende forsinkelse før nyt forsøg (sekunder) |

### Sessionsspecifik
| Variabel | Standardværdi | Beskrivelse |
|----------|---------|-------------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | Indlejringsmodel |
| `RAG_QUESTION` | Se eksemplet | Spørgsmål til RAG-test |
| `BENCH_MODELS` | Varierer | Kommaseparerede modeller |
| `BENCH_ROUNDS` | `3` | Benchmark-iterationer |
| `BENCH_PROMPT` | Se eksemplet | Benchmark-prompt |
| `BENCH_STREAM` | `0` | Mål latenstid til første token |
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | Primær agentmodel |
| `AGENT_MODEL_EDITOR` | Primær | Redigeringsagentens model |
| `SLM_ALIAS` | `qwen3-0.6b` | Lille sprogmodel |
| `LLM_ALIAS` | `qwen2.5-7b` | Stor sprogmodel |
| `COMPARE_PROMPT` | Se eksemplet | Sammenligningsprompt |

## Anbefalede modeller

### Udvikling og test
- **qwen3-0.6b** - Lille model, der kan køre på CPU, og et godt udgangspunkt
- **phi-4-mini** - Afbalanceret kvalitet og hastighed
- **qwen2.5-0.5b** - Meget hurtig til klassificering
- **qwen3-1.7b** - Større Qwen 3-model

### Produktionsscenarier
- **phi-4-mini** - Til generelle formål
- **qwen2.5-coder-0.5b** - Kodegenerering
- **qwen2.5-7b** - Svar af høj kvalitet

## SDK-dokumentation

- **Foundry Local**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python

## Få hjælp

1. Kontrollér tjenestens status: `foundry server status`
2. Se logfiler: Kontrollér logfilerne for Foundry Local-tjenesten
3. Se SDK-dokumentationen: https://github.com/microsoft/Foundry-Local
4. Gennemgå eksempelkoden: Alle eksempler har detaljerede docstrings

## Næste trin

1. Gennemfør alle workshop-sessioner i rækkefølge
2. Eksperimentér med forskellige modeller
3. Tilpas eksemplerne til dine anvendelsesscenarier

---

**Senest opdateret**: 2025-01-08  
**Workshopversion**: Seneste  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->