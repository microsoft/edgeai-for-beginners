# Vejledning til miljøkonfiguration

## Oversigt

Workshop-eksemplerne bruger miljøvariabler til konfiguration, som er samlet i `.env` filen i roden af lageret. Det gør det nemt at tilpasse indstillinger uden at ændre kode.

## Hurtig start

### 1. Kontrollér forudsætningerne

```bash
# Check Foundry Local is installed
foundry --version

# Check service is running
foundry server status

# Load a model
foundry run qwen3-0.6b
```

### 2. Konfigurer miljøet

Filen `.env` er allerede konfigureret med fornuftige standardværdier. De fleste behøver ikke at ændre noget.

**Valgfrit**: Gennemgå og tilpas indstillingerne:
```bash
# Edit .env file
notepad .env  # Windows
nano .env     # macOS/Linux
```

### 3. Anvend konfigurationen

**Til Python-scripts:**
```bash
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
# Environment variables automatically loaded
```

**Til notesbøger:**
```python
# Restart kernel after .env changes
# Variables are loaded when cells execute
```

## Reference for miljøvariabler

### Grundlæggende konfiguration

| Variabel | Standardværdi | Beskrivelse |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | `qwen3-0.6b` | Standardmodel for eksempler |
| `FOUNDRY_LOCAL_ENDPOINT` | (tom) | Opret forbindelse til en eksisterende OpenAI-kompatibel tjeneste |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | Valgfri bind-URL til lokal SDK-webtjeneste |
| `PYTHONPATH` | Workshop-stier | Søgesti for Python-moduler |

**Hvornår skal den angives? FOUNDRY_LOCAL_ENDPOINT:**
- Ekstern Foundry Local-instans
- Brug HTTPS til værter, der ikke er loopback; HTTP accepteres kun for localhost eller en loopback-IP-adresse.

**Eksempel:**
```bash
# Local custom bind port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Remote instance
FOUNDRY_LOCAL_ENDPOINT=https://192.168.1.50:<port>/v1
```

### Sessionsspecifikke variabler

#### Session 02: RAG-pipeline
| Variabel | Standardværdi | Formål |
|----------|---------|---------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | Embedding-model |
| `RAG_QUESTION` | Forudkonfigureret | Testspørgsmål |

#### Session 03: Benchmarking
| Variabel | Standardværdi | Formål |
|----------|---------|---------|
| `BENCH_MODELS` | `qwen3-0.6b,qwen2.5-0.5b` | Modeller, der skal benchmarkes |
| `BENCH_ROUNDS` | `3` | Gentagelser pr. model |
| `BENCH_PROMPT` | Forudkonfigureret | Testprompt |
| `BENCH_STREAM` | `0` | Mål forsinkelsen til det første token |

#### Session 04: Sammenligning af modeller
| Variabel | Standardværdi | Formål |
|----------|---------|---------|
| `SLM_ALIAS` | `qwen3-0.6b` | Lille sprogmodel |
| `LLM_ALIAS` | `qwen2.5-7b` | Stor sprogmodel |
| `COMPARE_PROMPT` | Forudkonfigureret | Sammenligningsprompt |
| `COMPARE_RETRIES` | `2` | Forsøg på ny |

#### Session 05: Orkestrering af flere agenter
| Variabel | Standardværdi | Formål |
|----------|---------|---------|
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | Forskningsagentens model |
| `AGENT_MODEL_EDITOR` | `qwen3-0.6b` | Redigeringsagentens model |
| `AGENT_QUESTION` | Forudkonfigureret | Testspørgsmål |

### Konfiguration af pålidelighed

| Variabel | Standardværdi | Formål |
|----------|---------|---------|
| `SHOW_USAGE` | `1` | Udskriv tokenforbrug |
| `RETRY_ON_FAIL` | `1` | Aktivér logik for nye forsøg |
| `RETRY_BACKOFF` | `1.0` | Ventetid mellem forsøg (sekunder) |

## Almindelige konfigurationer

### Udviklingsopsætning (Hurtig iteration)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen3-0.6b
BENCH_MODELS=qwen3-0.6b
SHOW_USAGE=1
```

### Produktionsopsætning (Fokus på kvalitet)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen2.5-7b
AGENT_MODEL_PRIMARY=phi-4-mini
AGENT_MODEL_EDITOR=qwen2.5-7b
SHOW_USAGE=0
```

### Benchmarkingopsætning
```bash
BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b,qwen2.5-7b
BENCH_ROUNDS=5
BENCH_STREAM=1
```

### Specialisering af flere agenter
```bash
AGENT_MODEL_PRIMARY=qwen3-0.6b        # Small default model
AGENT_MODEL_EDITOR=qwen2.5-7b         # Quality for editing
```

### Ekstern udvikling
```bash
FOUNDRY_LOCAL_ENDPOINT=https://dev-server.local:<port>/v1
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
```

## Anbefalede modeller

### Efter anvendelsesområde

**Generelt formål:**
- `phi-4-mini` - Afbalanceret kvalitet og hastighed

**Hurtige svar:**
- `qwen2.5-0.5b` - Meget hurtig, god til klassificering
- `phi-4-mini` - Hurtig og af god kvalitet

**Høj kvalitet:**
- `qwen2.5-7b` - Bedste kvalitet, men større ressourceforbrug
- `phi-4-mini` - God kvalitet og lavere ressourceforbrug

**Kodegenerering:**
- `qwen2.5-coder-0.5b` - Specialiseret til kode
- `phi-4-mini` - Kodning til generelle formål

### Efter tilgængelige ressourcer

**Begrænsede ressourcer (< 8 GB RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-0.5b
SLM_ALIAS=qwen2.5-0.5b
LLM_ALIAS=phi-4-mini
```

**Mellemstore ressourcer (8-16 GB RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=phi-4-mini
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-7b
```

**Mange ressourcer (16 GB+ RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-7b
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-14b
```

## Avanceret konfiguration

### Brugerdefinerede slutpunkter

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

### Temperatur og sampling (Tilsidesæt i kode)

```python
# In your scripts/notebooks
os.environ['TEMPERATURE'] = '0.7'
os.environ['TOP_P'] = '0.9'
```

### Hybridopsætning med Azure OpenAI

```bash
# Use local for development
FOUNDRY_LOCAL_ALIAS=phi-4-mini

# Configure Azure for production fallback
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
AZURE_OPENAI_API_KEY=your-key-here
```

Azure-cloud-eksemplerne bruger den generelt tilgængelige Foundry Models v1 API på
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; ingen dateret `api-version` indstilling er nødvendig.
Se [v1 API-livscyklus](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

## Fejlfinding

### Miljøvariabler indlæses ikke

**Symptomer:**
- Scripts bruger forkerte modeller
- Forbindelsesfejl
- Variabler genkendes ikke

**Løsninger:**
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

### Problemer med tjenesteforbindelsen

**Symptomer:**
- Fejl af typen »Connection refused«
- »Service not available«
- Timeout-fejl

**Løsninger:**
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

### Model blev ikke fundet

**Symptomer:**
- Fejl af typen »Model not found«
- »Alias not recognized«

**Løsninger:**
```bash
# 1. List available models
foundry model list

# 2. Load required model
foundry run phi-4-mini

# 3. Update .env with available model
FOUNDRY_LOCAL_ALIAS=<available-model>
```

### Importfejl

**Symptomer:**
- Fejl af typen »Module not found«

**Løsninger:**

```bash
# 1. Activate virtual environment
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# 2. Install dependencies
pip install -r requirements.txt
```

## Test af konfigurationen

### Kontrollér, at miljøet indlæses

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

### Test forbindelsen til Foundry Local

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

## Anbefalinger til sikkerhed

### 1. Indsend aldrig hemmeligheder til versionsstyring

```bash
# .gitignore should include:
.env
.env.local
*.key
```

### 2. Brug separate .env-filer

```bash
.env              # Default configuration
.env.local        # Local overrides (gitignored)
.env.production   # Production config (secure storage)
```

### 3. Rotér API-nøgler

```bash
# For Azure OpenAI or other cloud services
# Regularly rotate keys and update .env
```

### 4. Brug miljøspecifik konfiguration

```bash
# Connect to an existing development service
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1

# Or bind the local SDK web service to a custom port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Production (use secrets management)
FOUNDRY_LOCAL_ENDPOINT=${PROD_FOUNDRY_ENDPOINT}
```

## SDK-dokumentation

- **Hovedlager**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **API-dokumentation**: Se SDK-lageret for det nyeste

## Yderligere ressourcer

- `QUICK_START.md` - Kom godt i gang-vejledning
- `Workshop/samples/*/README.md` - Vejledninger til de enkelte eksempler

---

**Sidst opdateret**: 2025-01-08  
**Version**: 2.0  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->