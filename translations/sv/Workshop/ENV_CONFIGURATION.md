# Guide för miljökonfiguration

## Översikt

Workshop-exemplen använder miljövariabler för konfiguration, som centraliseras i `.env` filen i kodförrådets rot. Det gör det enkelt att anpassa inställningarna utan att ändra kod.

## Kom igång snabbt

### 1. Kontrollera förutsättningarna

```bash
# Check Foundry Local is installed
foundry --version

# Check service is running
foundry server status

# Load a model
foundry run qwen3-0.6b
```

### 2. Konfigurera miljön

Filen `.env` är redan konfigurerad med lämpliga standardvärden. De flesta användare behöver inte ändra något.

**Valfritt**: Granska och anpassa inställningarna:
```bash
# Edit .env file
notepad .env  # Windows
nano .env     # macOS/Linux
```

### 3. Tillämpa konfigurationen

**För Python-skript:**
```bash
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
# Environment variables automatically loaded
```

**För notebooks:**
```python
# Restart kernel after .env changes
# Variables are loaded when cells execute
```

## Referens för miljövariabler

### Grundläggande konfiguration

| Variabel | Standardvärde | Beskrivning |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | `qwen3-0.6b` | Standardmodell för exemplen |
| `FOUNDRY_LOCAL_ENDPOINT` | (tomt) | Anslut till en befintlig OpenAI-kompatibel tjänst |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | Valfri bindnings-URL för SDK:ns lokala webbtjänst |
| `PYTHONPATH` | Workshop-sökvägar | Sökväg för Python-moduler |

**När ska den anges? FOUNDRY_LOCAL_ENDPOINT:**
- Fjärrinstans av Foundry Local
- Använd HTTPS för värdar som inte är loopback; HTTP godtas endast för localhost eller en loopback-IP-adress.

**Exempel:**
```bash
# Local custom bind port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Remote instance
FOUNDRY_LOCAL_ENDPOINT=https://192.168.1.50:<port>/v1
```

### Sessionsspecifika variabler

#### Session 02: RAG-pipeline
| Variabel | Standardvärde | Syfte |
|----------|---------|---------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | Inbäddningsmodell |
| `RAG_QUESTION` | Förkonfigurerad | Testfråga |

#### Session 03: Benchmarking
| Variabel | Standardvärde | Syfte |
|----------|---------|---------|
| `BENCH_MODELS` | `qwen3-0.6b,qwen2.5-0.5b` | Modeller att jämföra |
| `BENCH_ROUNDS` | `3` | Iterationer per modell |
| `BENCH_PROMPT` | Förkonfigurerad | Testprompt |
| `BENCH_STREAM` | `0` | Mät latensen till den första tokenen |

#### Session 04: Modelljämförelse
| Variabel | Standardvärde | Syfte |
|----------|---------|---------|
| `SLM_ALIAS` | `qwen3-0.6b` | Liten språkmodell |
| `LLM_ALIAS` | `qwen2.5-7b` | Stor språkmodell |
| `COMPARE_PROMPT` | Förkonfigurerad | Jämförelseprompt |
| `COMPARE_RETRIES` | `2` | Nya försök |

#### Session 05: Orkestrering av flera agenter
| Variabel | Standardvärde | Syfte |
|----------|---------|---------|
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | Modell för researchagent |
| `AGENT_MODEL_EDITOR` | `qwen3-0.6b` | Modell för redigeringsagent |
| `AGENT_QUESTION` | Förkonfigurerad | Testfråga |

### Tillförlitlighetskonfiguration

| Variabel | Standardvärde | Syfte |
|----------|---------|---------|
| `SHOW_USAGE` | `1` | Skriv ut tokenanvändning |
| `RETRY_ON_FAIL` | `1` | Aktivera logik för nya försök |
| `RETRY_BACKOFF` | `1.0` | Fördröjning mellan nya försök (sekunder) |

## Vanliga konfigurationer

### Utvecklingskonfiguration (Snabb iteration)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen3-0.6b
BENCH_MODELS=qwen3-0.6b
SHOW_USAGE=1
```

### Produktionskonfiguration (Fokus på kvalitet)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen2.5-7b
AGENT_MODEL_PRIMARY=phi-4-mini
AGENT_MODEL_EDITOR=qwen2.5-7b
SHOW_USAGE=0
```

### Konfiguration för benchmarking
```bash
BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b,qwen2.5-7b
BENCH_ROUNDS=5
BENCH_STREAM=1
```

### Specialisering av flera agenter
```bash
AGENT_MODEL_PRIMARY=qwen3-0.6b        # Small default model
AGENT_MODEL_EDITOR=qwen2.5-7b         # Quality for editing
```

### Fjärrutveckling
```bash
FOUNDRY_LOCAL_ENDPOINT=https://dev-server.local:<port>/v1
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
```

## Rekommenderade modeller

### Efter användningsområde

**Allmänt bruk:**
- `phi-4-mini` - Balanserad kvalitet och hastighet

**Snabba svar:**
- `qwen2.5-0.5b` - Mycket snabb, passar bra för klassificering
- `phi-4-mini` - Snabb med god kvalitet

**Hög kvalitet:**
- `qwen2.5-7b` - Bäst kvalitet, men kräver mer resurser
- `phi-4-mini` - God kvalitet och lägre resursåtgång

**Kodgenerering:**
- `qwen2.5-coder-0.5b` - Specialiserad på kod
- `phi-4-mini` - Kodning för allmänt bruk

### Efter tillgängliga resurser

**Begränsade resurser (< 8 GB RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-0.5b
SLM_ALIAS=qwen2.5-0.5b
LLM_ALIAS=phi-4-mini
```

**Medelstora resurser (8–16 GB RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=phi-4-mini
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-7b
```

**Gott om resurser (16 GB+ RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-7b
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-14b
```

## Avancerad konfiguration

### Anpassade slutpunkter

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

### Temperatur och sampling (Åsidosätt i koden)

```python
# In your scripts/notebooks
os.environ['TEMPERATURE'] = '0.7'
os.environ['TOP_P'] = '0.9'
```

### Hybridkonfiguration med Azure OpenAI

```bash
# Use local for development
FOUNDRY_LOCAL_ALIAS=phi-4-mini

# Configure Azure for production fallback
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
AZURE_OPENAI_API_KEY=your-key-here
```

Azure-molnexemplen använder det allmänt tillgängliga Foundry Models v1-API:t på
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; ingen daterad `api-version` inställning behövs.
Se [livscykeln för v1-API:t](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

## Felsökning

### Miljövariabler läses inte in

**Symptom:**
- Skript använder fel modeller
- Anslutningsfel
- Variabler känns inte igen

**Lösningar:**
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

### Problem med tjänsteanslutningen

**Symptom:**
- Fel av typen ”Anslutningen avvisades”
- ”Tjänsten är inte tillgänglig”
- Tidsgränsfel

**Lösningar:**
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

### Modellen hittades inte

**Symptom:**
- Fel av typen ”Modellen hittades inte”
- ”Aliaset känns inte igen”

**Lösningar:**
```bash
# 1. List available models
foundry model list

# 2. Load required model
foundry run phi-4-mini

# 3. Update .env with available model
FOUNDRY_LOCAL_ALIAS=<available-model>
```

### Importfel

**Symptom:**
- Fel av typen ”Modulen hittades inte”

**Lösningar:**

```bash
# 1. Activate virtual environment
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# 2. Install dependencies
pip install -r requirements.txt
```

## Testa konfigurationen

### Verifiera att miljön läses in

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

### Testa anslutningen till Foundry Local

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

## Bästa säkerhetspraxis

### 1. Checka aldrig in hemligheter

```bash
# .gitignore should include:
.env
.env.local
*.key
```

### 2. Använd separata .env-filer

```bash
.env              # Default configuration
.env.local        # Local overrides (gitignored)
.env.production   # Production config (secure storage)
```

### 3. Rotera API-nycklar

```bash
# For Azure OpenAI or other cloud services
# Regularly rotate keys and update .env
```

### 4. Använd konfiguration som är specifik för miljön

```bash
# Connect to an existing development service
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1

# Or bind the local SDK web service to a custom port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Production (use secrets management)
FOUNDRY_LOCAL_ENDPOINT=${PROD_FOUNDRY_ENDPOINT}
```

## SDK-dokumentation

- **Huvudkodförråd**: https://github.com/microsoft/Foundry-Local
- **Python-SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **API-dokumentation**: Se SDK-kodförrådet för den senaste informationen

## Ytterligare resurser

- `QUICK_START.md` - Kom igång-guide
- `Workshop/samples/*/README.md` - Guider för specifika exempel

---

**Senast uppdaterad**: 2025-01-08  
**Version**: 2.0  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->