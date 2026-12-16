# Handleiding voor omgevingsconfiguratie

## Overzicht

De Workshop-voorbeelden gebruiken omgevingsvariabelen voor de configuratie, die zijn gecentraliseerd in het `.env` bestand in de hoofdmap van de repository. Zo kunt u de configuratie eenvoudig aanpassen zonder de code te wijzigen.

## Snel aan de slag

### 1. Controleer de vereisten

```bash
# Check Foundry Local is installed
foundry --version

# Check service is running
foundry server status

# Load a model
foundry run qwen3-0.6b
```

### 2. Omgeving configureren

Het `.env` bestand is al ingesteld met geschikte standaardwaarden. De meeste gebruikers hoeven niets te wijzigen.

**Optioneel**: Instellingen bekijken en aanpassen:
```bash
# Edit .env file
notepad .env  # Windows
nano .env     # macOS/Linux
```

### 3. Configuratie toepassen

**Voor Python-scripts:**
```bash
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
# Environment variables automatically loaded
```

**Voor notebooks:**
```python
# Restart kernel after .env changes
# Variables are loaded when cells execute
```

## Naslaginformatie over omgevingsvariabelen

### Kernconfiguratie

| Variabele | Standaardwaarde | Beschrijving |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | `qwen3-0.6b` | Standaardmodel voor voorbeelden |
| `FOUNDRY_LOCAL_ENDPOINT` | (leeg) | Verbinding maken met een bestaande OpenAI-compatibele service |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | Optionele URL voor het binden van de lokale SDK-webservice |
| `PYTHONPATH` | Paden van de workshop | Zoekpad voor Python-modules |

**Wanneer instellen FOUNDRY_LOCAL_ENDPOINT:**
- Externe Foundry Local-instantie
- Gebruik HTTPS voor hosts die niet op een loopback-adres draaien; HTTP wordt alleen geaccepteerd voor localhost of een loopback-IP-adres.

**Voorbeeld:**
```bash
# Local custom bind port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Remote instance
FOUNDRY_LOCAL_ENDPOINT=https://192.168.1.50:<port>/v1
```

### Sessiespecifieke variabelen

#### Sessie 02: RAG-pijplijn
| Variabele | Standaardwaarde | Doel |
|----------|---------|---------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | Embeddingmodel |
| `RAG_QUESTION` | Vooraf geconfigureerd | Testvraag |

#### Sessie 03: Benchmarking
| Variabele | Standaardwaarde | Doel |
|----------|---------|---------|
| `BENCH_MODELS` | `qwen3-0.6b,qwen2.5-0.5b` | Te benchmarken modellen |
| `BENCH_ROUNDS` | `3` | Iteraties per model |
| `BENCH_PROMPT` | Vooraf geconfigureerd | Testprompt |
| `BENCH_STREAM` | `0` | Latentie tot het eerste token meten |

#### Sessie 04: Modelvergelijking
| Variabele | Standaardwaarde | Doel |
|----------|---------|---------|
| `SLM_ALIAS` | `qwen3-0.6b` | Klein taalmodel |
| `LLM_ALIAS` | `qwen2.5-7b` | Groot taalmodel |
| `COMPARE_PROMPT` | Vooraf geconfigureerd | Vergelijkingsprompt |
| `COMPARE_RETRIES` | `2` | Pogingen bij opnieuw proberen |

#### Sessie 05: Orkestratie van meerdere agents
| Variabele | Standaardwaarde | Doel |
|----------|---------|---------|
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | Model van de onderzoeksagent |
| `AGENT_MODEL_EDITOR` | `qwen3-0.6b` | Model van de redacteuragent |
| `AGENT_QUESTION` | Vooraf geconfigureerd | Testvraag |

### Betrouwbaarheidsconfiguratie

| Variabele | Standaardwaarde | Doel |
|----------|---------|---------|
| `SHOW_USAGE` | `1` | Tokengebruik afdrukken |
| `RETRY_ON_FAIL` | `1` | Logica voor opnieuw proberen inschakelen |
| `RETRY_BACKOFF` | `1.0` | Vertraging bij opnieuw proberen (seconden) |

## Veelgebruikte configuraties

### Ontwikkelomgeving (Snelle iteratie)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen3-0.6b
BENCH_MODELS=qwen3-0.6b
SHOW_USAGE=1
```

### Productieomgeving (Focus op kwaliteit)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen2.5-7b
AGENT_MODEL_PRIMARY=phi-4-mini
AGENT_MODEL_EDITOR=qwen2.5-7b
SHOW_USAGE=0
```

### Benchmarkconfiguratie
```bash
BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b,qwen2.5-7b
BENCH_ROUNDS=5
BENCH_STREAM=1
```

### Specialisatie van meerdere agents
```bash
AGENT_MODEL_PRIMARY=qwen3-0.6b        # Small default model
AGENT_MODEL_EDITOR=qwen2.5-7b         # Quality for editing
```

### Ontwikkeling op afstand
```bash
FOUNDRY_LOCAL_ENDPOINT=https://dev-server.local:<port>/v1
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
```

## Aanbevolen modellen

### Per gebruikssituatie

**Algemeen gebruik:**
- `phi-4-mini` - Goede balans tussen kwaliteit en snelheid

**Snelle reacties:**
- `qwen2.5-0.5b` - Zeer snel, geschikt voor classificatie
- `phi-4-mini` - Snel en van goede kwaliteit

**Hoge kwaliteit:**
- `qwen2.5-7b` - Beste kwaliteit, maar gebruikt meer resources
- `phi-4-mini` - Goede kwaliteit, gebruikt minder resources

**Codegeneratie:**
- `qwen2.5-coder-0.5b` - Gespecialiseerd in code
- `phi-4-mini` - Codering voor algemeen gebruik

### Per beschikbare resources

**Weinig resources (< 8 GB RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-0.5b
SLM_ALIAS=qwen2.5-0.5b
LLM_ALIAS=phi-4-mini
```

**Gemiddelde hoeveelheid resources (8–16 GB RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=phi-4-mini
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-7b
```

**Veel resources (16 GB of meer RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-7b
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-14b
```

## Geavanceerde configuratie

### Aangepaste endpoints

```bash
# Connect to an existing service
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>

# Remote staging service
FOUNDRY_LOCAL_ENDPOINT=https://staging.internal:<port>/v1

# Remote production service
FOUNDRY_LOCAL_ENDPOINT=https://prod.internal:<port>/v1

# To change the local SDK service's listening address instead:
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>
```

### Temperatuur en sampling (Overschrijven in code)

```python
# In your scripts/notebooks
os.environ['TEMPERATURE'] = '0.7'
os.environ['TOP_P'] = '0.9'
```

### Hybride Azure OpenAI-configuratie

```bash
# Use local for development
FOUNDRY_LOCAL_ALIAS=phi-4-mini

# Configure Azure for production fallback
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
AZURE_OPENAI_API_KEY=your-key-here
```

De Azure-cloudvoorbeelden gebruiken de algemeen beschikbare Foundry Models v1-API op
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; er is geen gedateerde `api-version` instelling nodig.
Zie de [levenscyclus van de v1-API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

## Problemen oplossen

### Omgevingsvariabelen worden niet geladen

**Symptomen:**
- Scripts gebruiken de verkeerde modellen
- Verbindingsfouten
- Variabelen worden niet herkend

**Oplossingen:**
```bash
# 1. Verify .env exists in repository root
ls -la .env  # macOS/Linux
dir .env     # Windows

# 2. Check file is not .env.txt (Windows)
# Ensure no hidden extension

# 3. For notebooks: Restart kernel
# Kernel > Restart

# 4. For scripts: Check working directory
pwd  # Should be in Workshop or repository root
```

### Problemen met serviceverbindingen

**Symptomen:**
- Fouten met "Connection refused"
- "Service not available"
- Time-outfouten

**Oplossingen:**
```bash
# 1. Check service status
foundry server status

# 2. Start if not running
foundry server start

# 3. Verify endpoint
# Check port in status output
foundry server status | grep "Port"

# 4. Update .env if needed
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>
```

### Model niet gevonden

**Symptomen:**
- Fouten met "Model not found"
- "Alias not recognized"

**Oplossingen:**
```bash
# 1. List available models
foundry model list

# 2. Load required model
foundry run phi-4-mini

# 3. Update .env with available model
FOUNDRY_LOCAL_ALIAS=<available-model>
```

### Importfouten

**Symptomen:**
- Fouten met "Module not found"

**Oplossingen:**

```bash
# 1. Activate virtual environment
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# 2. Install dependencies
pip install -r requirements.txt
```

## Configuratie testen

### Controleren of de omgeving wordt geladen

```python
# test_env.py
import os
from dotenv import load_dotenv

load_dotenv()

print("Core Configuration:")
print(f"  FOUNDRY_LOCAL_ALIAS: {os.getenv('FOUNDRY_LOCAL_ALIAS')}")
print(f"  FOUNDRY_LOCAL_ENDPOINT: {os.getenv('FOUNDRY_LOCAL_ENDPOINT') or 'auto'}")

print("\nSession 04:")
print(f"  SLM_ALIAS: {os.getenv('SLM_ALIAS')}")
print(f"  LLM_ALIAS: {os.getenv('LLM_ALIAS')}")

print("\nSession 05:")
print(f"  AGENT_MODEL_PRIMARY: {os.getenv('AGENT_MODEL_PRIMARY')}")
print(f"  AGENT_MODEL_EDITOR: {os.getenv('AGENT_MODEL_EDITOR')}")
```

### Foundry Local-verbinding testen

```python
# test_connection.py
import os
from foundry_local_sdk import Configuration, FoundryLocalManager

alias = os.getenv('FOUNDRY_LOCAL_ALIAS', 'qwen3-0.6b')
endpoint = os.getenv('FOUNDRY_LOCAL_BIND_URL', 'http://127.0.0.1:0').rstrip('/')
if endpoint.endswith('/v1'):
    endpoint = endpoint[:-3]

try:
    config = Configuration(
        app_name="edgeai-for-beginners-workshop",
        web=Configuration.WebService(urls=endpoint),
    )
    FoundryLocalManager.initialize(config)
    manager = FoundryLocalManager.instance
    model = manager.catalog.get_model(alias)
    if model is None:
        raise ValueError(f"Model {alias!r} was not found in the catalog")
    model.download()
    model.load()
    manager.start_web_service()
    print(f"✓ Connected to {manager.urls[0]}/v1")
    print(f"✓ Model: {model.id}")
except Exception as e:
    print(f"✗ Connection failed: {e}")
```

## Aanbevolen beveiligingsprocedures

### 1. Commit nooit geheimen

```bash
# .gitignore should include:
.env
.env.local
*.key
```

### 2. Gebruik afzonderlijke .env-bestanden

```bash
.env              # Default configuration
.env.local        # Local overrides (gitignored)
.env.production   # Production config (secure storage)
```

### 3. Roteer API-sleutels

```bash
# For Azure OpenAI or other cloud services
# Regularly rotate keys and update .env
```

### 4. Gebruik omgevingsspecifieke configuratie

```bash
# Connect to an existing development service
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1

# Or bind the local SDK web service to a custom port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Production (use secrets management)
FOUNDRY_LOCAL_ENDPOINT=${PROD_FOUNDRY_ENDPOINT}
```

## SDK-documentatie

- **Hoofdrepository**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **API-documentatie**: Controleer de SDK-repository voor de nieuwste versie

## Aanvullende informatiebronnen

- `QUICK_START.md` - Aan de slag-gids
- `Workshop/samples/*/README.md` - Gidsen voor specifieke voorbeelden

---

**Laatst bijgewerkt**: 2025-01-08  
**Versie**: 2.0  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->