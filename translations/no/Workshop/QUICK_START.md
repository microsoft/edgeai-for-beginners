# Hurtigstartveiledning for verkstedet

## Forutsetninger

### 1. Installer Foundry Local

Følg den offisielle installasjonsveiledningen:
https://github.com/microsoft/Foundry-Local

```bash
# Start Foundry Local service
foundry server start

# Load a small CPU-capable model
foundry run qwen3-0.6b

# Verify service is running
foundry server status
```

### 2. Installer Python-avhengigheter

Fra Workshop-katalogen:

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

## Kjøring av Workshop-eksempler

### Økt 01: Grunnleggende chat

```bash
cd Workshop/samples
python -m session01.chat_bootstrap "What are the benefits of local AI?"
```

**Miljøvariabler:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
```

### Økt 02: RAG-pipeline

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

### Økt 02: RAG-evaluering (Ragas)

```bash
cd Workshop/samples
python -m session02.rag_eval_ragas
```

**Merk**: Krever at ekstra avhengigheter installeres via `requirements.txt`

### Økt 03: Benchmarking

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

**Utdata**: JSON med målinger av latenstid, gjennomstrømming og tid til første token

### Økt 04: Sammenligning av modeller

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

### Økt 05: Orkestrering av flere agenter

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

### Økt 06: Modellruter

```bash
cd Workshop/samples
python -m session06.models_router
```

**Tester rutelogikken** med flere intensjoner (kode, oppsummering, klassifisering)

### Økt 06: Pipeline

```bash
python -m session06.models_pipeline
```

**Kompleks pipeline med flere trinn** med planlegging, utføring og forbedring

## Skript

### Eksporter benchmark-rapport

```bash
cd Workshop/scripts
python export_benchmark_markdown.py \
    --models "qwen3-0.6b,qwen2.5-0.5b" \
    --prompt "Explain RAG briefly" \
    --rounds 3 \
    --output benchmark_report.md
```

**Utdata**: Markdown-tabell + JSON-målinger

### CLI-mønstre for Markdown-linting

```bash
python lint_markdown_cli.py --verbose
```

**Formål**: Oppdag utdaterte CLI-mønstre i dokumentasjonen

## Testing

### Røyktester

```bash
cd Workshop
python -m tests.smoke
```

**Tester**: Grunnleggende funksjonalitet i viktige eksempler

## Feilsøking

### Tjenesten kjører ikke

```bash
# Check status
foundry server status

# Start if not running
foundry server start

# Load a model
foundry run phi-4-mini
```

### Feil ved modulimport

```bash
# Ensure virtual environment is activated
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# Reinstall dependencies
pip install -r requirements.txt
```

### Tilkoblingsfeil

```bash
# Check endpoint
foundry server status

# Set explicit endpoint if needed
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>
```

### Finner ikke modellen

```bash
# List available models
foundry model list

# Download and run a model
foundry run phi-4-mini
```

## Referanse for miljøvariabler

### Kjerneinnstillinger
| Variabel | Standardverdi | Beskrivelse |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | Varierer | Modellalias som skal brukes |
| `FOUNDRY_LOCAL_ENDPOINT` | (tom) | Koble til en eksisterende OpenAI-kompatibel tjeneste |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | Valgfri bindings-URL for lokal SDK-tjeneste |
| `SHOW_USAGE` | `0` | Vis statistikk over tokenbruk |
| `RETRY_ON_FAIL` | `1` | Aktiver logikk for nye forsøk |
| `RETRY_BACKOFF` | `1.0` | Innledende forsinkelse før nytt forsøk (sekunder) |

### Øktspesifikk
| Variabel | Standardverdi | Beskrivelse |
|----------|---------|-------------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | Embedding-modell |
| `RAG_QUESTION` | Se eksempelet | Spørsmål for RAG-test |
| `BENCH_MODELS` | Varierer | Modeller atskilt med komma |
| `BENCH_ROUNDS` | `3` | Benchmark-iterasjoner |
| `BENCH_PROMPT` | Se eksempelet | Benchmark-ledetekst |
| `BENCH_STREAM` | `0` | Mål latenstid til første token |
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | Modell for primæragenten |
| `AGENT_MODEL_EDITOR` | Primær | Modell for redigeringsagenten |
| `SLM_ALIAS` | `qwen3-0.6b` | Liten språkmodell |
| `LLM_ALIAS` | `qwen2.5-7b` | Stor språkmodell |
| `COMPARE_PROMPT` | Se eksempelet | Sammenligningsledetekst |

## Anbefalte modeller

### Utvikling og testing
- **qwen3-0.6b** - Lite utgangspunkt som kan kjøres på CPU
- **phi-4-mini** - Balansert kvalitet og hastighet
- **qwen2.5-0.5b** - Svært rask for klassifisering
- **qwen3-1.7b** - Større Qwen 3-alternativ

### Produksjonsscenarioer
- **phi-4-mini** - Til generelle formål
- **qwen2.5-coder-0.5b** - Kodegenerering
- **qwen2.5-7b** - Svar av høy kvalitet

## SDK-dokumentasjon

- **Foundry Local**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python

## Få hjelp

1. Kontroller tjenestestatus: `foundry server status`
2. Vis logger: Kontroller loggene for Foundry Local-tjenesten
3. Se SDK-dokumentasjonen: https://github.com/microsoft/Foundry-Local
4. Se gjennom eksempelkoden: Alle eksemplene har detaljerte docstrings

## Neste steg

1. Fullfør alle øktene i verkstedet i rekkefølge
2. Eksperimenter med ulike modeller
3. Tilpass eksemplene til dine bruksområder

---

**Sist oppdatert**: 2025-01-08  
**Verkstedversjon**: Siste  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->