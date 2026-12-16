# Beknopte workshophandleiding

## Vereisten

### 1. Foundry Local installeren

Volg de officiële installatiehandleiding:
https://github.com/microsoft/Foundry-Local

```bash
# Start Foundry Local service
foundry server start

# Load a small CPU-capable model
foundry run qwen3-0.6b

# Verify service is running
foundry server status
```

### 2. Python-afhankelijkheden installeren

Voer dit uit vanuit de map Workshop:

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

## Voorbeelden van de workshop uitvoeren

### Sessie 01: Basischat

```bash
cd Workshop/samples
python -m session01.chat_bootstrap "What are the benefits of local AI?"
```

**Omgevingsvariabelen:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
```

### Sessie 02: RAG-pipeline

```bash
cd Workshop/samples
python -m session02.rag_pipeline
```

**Omgevingsvariabelen:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set RAG_QUESTION="Why use RAG with local inference?"
set EMBED_MODEL=sentence-transformers/all-MiniLM-L6-v2
```

### Sessie 02: RAG-evaluatie (Ragas)

```bash
cd Workshop/samples
python -m session02.rag_eval_ragas
```

**Opmerking**: Vereist aanvullende afhankelijkheden die zijn geïnstalleerd via `requirements.txt`

### Sessie 03: Benchmarking

```bash
cd Workshop/samples
python -m session03.benchmark_oss_models
```

**Omgevingsvariabelen:**
```bash
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=5
set BENCH_PROMPT="Explain RAG briefly"
set BENCH_STREAM=1
```

**Uitvoer**: JSON met statistieken voor latentie, doorvoer en tijd tot het eerste token

### Sessie 04: Modellen vergelijken

```bash
cd Workshop/samples
python -m session04.model_compare
```

**Omgevingsvariabelen:**
```bash
set SLM_ALIAS=qwen3-0.6b
set LLM_ALIAS=qwen2.5-7b
set COMPARE_PROMPT="List 5 benefits of local AI inference"
```

### Sessie 05: Orkestratie van meerdere agents

```bash
cd Workshop/samples
python -m session05.agents_orchestrator
```

**Omgevingsvariabelen:**
```bash
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=qwen3-0.6b
set AGENT_QUESTION="Explain why edge AI matters for compliance"
```

### Sessie 06: Modelrouter

```bash
cd Workshop/samples
python -m session06.models_router
```

**Test de routeringslogica** met meerdere intenties (code, samenvatten, classificatie)

### Sessie 06: Pipeline

```bash
python -m session06.models_pipeline
```

**Complexe pipeline met meerdere stappen** met planning, uitvoering en verfijning

## Scripts

### Benchmarkrapport exporteren

```bash
cd Workshop/scripts
python export_benchmark_markdown.py \
    --models "qwen3-0.6b,qwen2.5-0.5b" \
    --prompt "Explain RAG briefly" \
    --rounds 3 \
    --output benchmark_report.md
```

**Uitvoer**: Markdown-tabel + JSON-statistieken

### Markdown CLI-patronen controleren

```bash
python lint_markdown_cli.py --verbose
```

**Doel**: Verouderde CLI-patronen in documentatie opsporen

## Testen

### Rooktests

```bash
cd Workshop
python -m tests.smoke
```

**Testen**: Basisfunctionaliteit van belangrijke voorbeelden

## Probleemoplossing

### Service is niet actief

```bash
# Check status
foundry server status

# Start if not running
foundry server start

# Load a model
foundry run phi-4-mini
```

### Fouten bij het importeren van modules

```bash
# Ensure virtual environment is activated
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# Reinstall dependencies
pip install -r requirements.txt
```

### Verbindingsfouten

```bash
# Check endpoint
foundry server status

# Set explicit endpoint if needed
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>
```

### Model niet gevonden

```bash
# List available models
foundry model list

# Download and run a model
foundry run phi-4-mini
```

## Naslag voor omgevingsvariabelen

### Basisconfiguratie
| Variabele | Standaardwaarde | Beschrijving |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | Verschilt | Te gebruiken modelalias |
| `FOUNDRY_LOCAL_ENDPOINT` | (leeg) | Verbinding maken met een bestaande OpenAI-compatibele service |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | Optionele URL voor het binden van de lokale SDK-service |
| `SHOW_USAGE` | `0` | Statistieken over tokengebruik weergeven |
| `RETRY_ON_FAIL` | `1` | Opnieuw proberen inschakelen |
| `RETRY_BACKOFF` | `1.0` | Aanvankelijke vertraging bij opnieuw proberen (seconden) |

### Per sessie
| Variabele | Standaardwaarde | Beschrijving |
|----------|---------|-------------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | Embeddingmodel |
| `RAG_QUESTION` | Zie voorbeeld | RAG-testvraag |
| `BENCH_MODELS` | Verschilt | Modellen, gescheiden door komma's |
| `BENCH_ROUNDS` | `3` | Benchmarkiteraties |
| `BENCH_PROMPT` | Zie voorbeeld | Benchmarkprompt |
| `BENCH_STREAM` | `0` | Latentie tot het eerste token meten |
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | Primair agentmodel |
| `AGENT_MODEL_EDITOR` | Primair | Editor-agentmodel |
| `SLM_ALIAS` | `qwen3-0.6b` | Klein taalmodel |
| `LLM_ALIAS` | `qwen2.5-7b` | Groot taalmodel |
| `COMPARE_PROMPT` | Zie voorbeeld | Vergelijkingsprompt |

## Aanbevolen modellen

### Ontwikkeling en testen
- **qwen3-0.6b** - Klein startpunt dat geschikt is voor CPU's
- **phi-4-mini** - Goede balans tussen kwaliteit en snelheid
- **qwen2.5-0.5b** - Zeer snel voor classificatie
- **qwen3-1.7b** - Grotere optie uit de Qwen 3-reeks

### Productiescenario's
- **phi-4-mini** - Algemeen gebruik
- **qwen2.5-coder-0.5b** - Codegeneratie
- **qwen2.5-7b** - Hoogwaardige antwoorden

## SDK-documentatie

- **Foundry Local**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python

## Hulp krijgen

1. Controleer de servicestatus: `foundry server status`
2. Logboeken bekijken: controleer de logboeken van de Foundry Local-service
3. Raadpleeg de SDK-documentatie: https://github.com/microsoft/Foundry-Local
4. Bekijk de voorbeeldcode: alle voorbeelden bevatten uitgebreide docstrings

## Volgende stappen

1. Voltooi alle workshopsessies in de aangegeven volgorde
2. Experimenteer met verschillende modellen
3. Pas de voorbeelden aan voor je eigen gebruikssituaties

---

**Laatst bijgewerkt**: 2025-01-08  
**Workshopversie**: Nieuwste  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->