# Snabbstartsguide för Workshop

## Förutsättningar

### 1. Installera Foundry Local

Följ den officiella installationsguiden:
https://github.com/microsoft/Foundry-Local

```bash
# Start Foundry Local service
foundry server start

# Load a small CPU-capable model
foundry run qwen3-0.6b

# Verify service is running
foundry server status
```

### 2. Installera Python-beroenden

Från Workshop-katalogen:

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

## Köra Workshop-exempel

### Session 01: Grundläggande chatt

```bash
cd Workshop/samples
python -m session01.chat_bootstrap "What are the benefits of local AI?"
```

**Miljövariabler:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
```

### Session 02: RAG-pipeline

```bash
cd Workshop/samples
python -m session02.rag_pipeline
```

**Miljövariabler:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set RAG_QUESTION="Why use RAG with local inference?"
set EMBED_MODEL=sentence-transformers/all-MiniLM-L6-v2
```

### Session 02: RAG-utvärdering (Ragas)

```bash
cd Workshop/samples
python -m session02.rag_eval_ragas
```

**Obs**: Kräver ytterligare beroenden som installeras med `requirements.txt`

### Session 03: Jämförelsetester

```bash
cd Workshop/samples
python -m session03.benchmark_oss_models
```

**Miljövariabler:**
```bash
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=5
set BENCH_PROMPT="Explain RAG briefly"
set BENCH_STREAM=1
```

**Utdata**: JSON med mått för latens, genomströmning och tid till första token

### Session 04: Modelljämförelse

```bash
cd Workshop/samples
python -m session04.model_compare
```

**Miljövariabler:**
```bash
set SLM_ALIAS=qwen3-0.6b
set LLM_ALIAS=qwen2.5-7b
set COMPARE_PROMPT="List 5 benefits of local AI inference"
```

### Session 05: Orkestrering av flera agenter

```bash
cd Workshop/samples
python -m session05.agents_orchestrator
```

**Miljövariabler:**
```bash
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=qwen3-0.6b
set AGENT_QUESTION="Explain why edge AI matters for compliance"
```

### Session 06: Modellrouter

```bash
cd Workshop/samples
python -m session06.models_router
```

**Testar routningslogik** med flera avsikter (kod, sammanfattning, klassificering)

### Session 06: Pipeline

```bash
python -m session06.models_pipeline
```

**Komplex pipeline med flera steg** med planering, körning och förfining

## Skript

### Exportera jämförelserapport

```bash
cd Workshop/scripts
python export_benchmark_markdown.py \
    --models "qwen3-0.6b,qwen2.5-0.5b" \
    --prompt "Explain RAG briefly" \
    --rounds 3 \
    --output benchmark_report.md
```

**Utdata**: Markdown-tabell + JSON-mått

### Lint CLI-mönster i Markdown

```bash
python lint_markdown_cli.py --verbose
```

**Syfte**: Identifiera föråldrade CLI-mönster i dokumentationen

## Testning

### Snabbtester

```bash
cd Workshop
python -m tests.smoke
```

**Tester**: Grundläggande funktionalitet för viktiga exempel

## Felsökning

### Tjänsten körs inte

```bash
# Check status
foundry server status

# Start if not running
foundry server start

# Load a model
foundry run phi-4-mini
```

### Fel vid modulimport

```bash
# Ensure virtual environment is activated
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# Reinstall dependencies
pip install -r requirements.txt
```

### Anslutningsfel

```bash
# Check endpoint
foundry server status

# Set explicit endpoint if needed
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>
```

### Modellen hittades inte

```bash
# List available models
foundry model list

# Download and run a model
foundry run phi-4-mini
```

## Referens för miljövariabler

### Grundläggande konfiguration
| Variabel | Standardvärde | Beskrivning |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | Varierar | Modellalias att använda |
| `FOUNDRY_LOCAL_ENDPOINT` | (tom) | Anslut till en befintlig OpenAI-kompatibel tjänst |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | Valfri bindnings-URL för lokal SDK-tjänst |
| `SHOW_USAGE` | `0` | Visa statistik över tokenanvändning |
| `RETRY_ON_FAIL` | `1` | Aktivera återförsökslogik |
| `RETRY_BACKOFF` | `1.0` | Inledande fördröjning före återförsök (sekunder) |

### Sessionsspecifika
| Variabel | Standardvärde | Beskrivning |
|----------|---------|-------------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | Inbäddningsmodell |
| `RAG_QUESTION` | Se exempel | RAG-testfråga |
| `BENCH_MODELS` | Varierar | Kommaseparerade modeller |
| `BENCH_ROUNDS` | `3` | Antal jämförelsevarv |
| `BENCH_PROMPT` | Se exempel | Jämförelseprompt |
| `BENCH_STREAM` | `0` | Mät latensen till första token |
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | Primär agentmodell |
| `AGENT_MODEL_EDITOR` | Primär | Redigeringsagentens modell |
| `SLM_ALIAS` | `qwen3-0.6b` | Liten språkmodell |
| `LLM_ALIAS` | `qwen2.5-7b` | Stor språkmodell |
| `COMPARE_PROMPT` | Se exempel | Jämförelseprompt |

## Rekommenderade modeller

### Utveckling och testning
- **qwen3-0.6b** - Liten utgångspunkt som fungerar på CPU
- **phi-4-mini** - Balanserad kvalitet och hastighet
- **qwen2.5-0.5b** - Mycket snabb för klassificering
- **qwen3-1.7b** - Större Qwen 3-alternativ

### Produktionsscenarier
- **phi-4-mini** - Allmän användning
- **qwen2.5-coder-0.5b** - Kodgenerering
- **qwen2.5-7b** - Svar av hög kvalitet

## SDK-dokumentation

- **Foundry Local**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python

## Få hjälp

1. Kontrollera tjänstens status: `foundry server status`
2. Visa loggar: Kontrollera tjänsteloggarna för Foundry Local
3. Kontrollera SDK-dokumentationen: https://github.com/microsoft/Foundry-Local
4. Granska exempelkoden: Alla exempel har detaljerade docstrings

## Nästa steg

1. Gå igenom alla Workshop-sessioner i ordning
2. Experimentera med olika modeller
3. Anpassa exemplen efter dina användningsfall

---

**Senast uppdaterad**: 2025-01-08  
**Workshop-version**: Senaste  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->