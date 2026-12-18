# Keskkonna seadistamise juhend

## Ülevaade

Töötoa näidistes kasutatakse seadistamiseks keskkonnamuutujaid, mis on koondatud `.env` faili hoidla juurkaustas. Nii saab seadeid hõlpsalt kohandada ilma koodi muutmata.

## Kiirstart

### 1. Kontrollige eeltingimusi

```bash
# Check Foundry Local is installed
foundry --version

# Check service is running
foundry server status

# Load a model
foundry run qwen3-0.6b
```

### 2. Seadistage keskkond

Fail `.env` on juba mõistlike vaikeväärtustega seadistatud. Enamik kasutajaid ei pea midagi muutma.

**Valikuline**: Vaadake seaded üle ja kohandage neid:
```bash
# Edit .env file
notepad .env  # Windows
nano .env     # macOS/Linux
```

### 3. Rakendage seadistus

**Pythoni skriptide jaoks:**
```bash
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
# Environment variables automatically loaded
```

**Märkmike jaoks:**
```python
# Restart kernel after .env changes
# Variables are loaded when cells execute
```

## Keskkonnamuutujate viide

### Põhiseadistus

| Muutuja | Vaikeväärtus | Kirjeldus |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | `qwen3-0.6b` | Näidiste vaikemudel |
| `FOUNDRY_LOCAL_ENDPOINT` | (tühi) | Olemasoleva OpenAI-ga ühilduva teenusega ühenduse loomine |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | Valikuline kohaliku SDK veebiteenuse sidumise URL |
| `PYTHONPATH` | Töötoa teed | Pythoni moodulite otsingutee |

**Millal määrata FOUNDRY_LOCAL_ENDPOINT:**
- Kaugühendusega Foundry Locali eksemplar
- Mitte-silmusside hostide puhul kasutage HTTPS-i; HTTP on lubatud ainult localhosti või silmusside IP-aadressi korral.

**Näide:**
```bash
# Local custom bind port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Remote instance
FOUNDRY_LOCAL_ENDPOINT=https://192.168.1.50:<port>/v1
```

### Seansipõhised muutujad

#### Seanss 02: RAG-konveier
| Muutuja | Vaikeväärtus | Eesmärk |
|----------|---------|---------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | Manustamismudel |
| `RAG_QUESTION` | Eelseadistatud | Testküsimus |

#### Seanss 03: Võrdlustestimine
| Muutuja | Vaikeväärtus | Eesmärk |
|----------|---------|---------|
| `BENCH_MODELS` | `qwen3-0.6b,qwen2.5-0.5b` | Võrdlustestimisel kasutatavad mudelid |
| `BENCH_ROUNDS` | `3` | Korduste arv mudeli kohta |
| `BENCH_PROMPT` | Eelseadistatud | Testviip |
| `BENCH_STREAM` | `0` | Esimese tokeni latentsuse mõõtmine |

#### Seanss 04: Mudelite võrdlus
| Muutuja | Vaikeväärtus | Eesmärk |
|----------|---------|---------|
| `SLM_ALIAS` | `qwen3-0.6b` | Väike keelemudel |
| `LLM_ALIAS` | `qwen2.5-7b` | Suur keelemudel |
| `COMPARE_PROMPT` | Eelseadistatud | Võrdlusviip |
| `COMPARE_RETRIES` | `2` | Uuesti proovimise katsed |

#### Seanss 05: Mitme agendi orkestreerimine
| Muutuja | Vaikeväärtus | Eesmärk |
|----------|---------|---------|
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | Uurijaagendi mudel |
| `AGENT_MODEL_EDITOR` | `qwen3-0.6b` | Toimetajaagendi mudel |
| `AGENT_QUESTION` | Eelseadistatud | Testküsimus |

### Töökindluse seadistus

| Muutuja | Vaikeväärtus | Eesmärk |
|----------|---------|---------|
| `SHOW_USAGE` | `1` | Tokenikasutuse printimine |
| `RETRY_ON_FAIL` | `1` | Uuesti proovimise loogika lubamine |
| `RETRY_BACKOFF` | `1.0` | Uuesti proovimise viivitus (sekundit) |

## Levinud seadistused

### Arenduskeskkonna seadistus (Kiire iteratsioon)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen3-0.6b
BENCH_MODELS=qwen3-0.6b
SHOW_USAGE=1
```

### Tootmiskeskkonna seadistus (Kvaliteedi esikohale seadmine)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen2.5-7b
AGENT_MODEL_PRIMARY=phi-4-mini
AGENT_MODEL_EDITOR=qwen2.5-7b
SHOW_USAGE=0
```

### Võrdlustestimise seadistus
```bash
BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b,qwen2.5-7b
BENCH_ROUNDS=5
BENCH_STREAM=1
```

### Mitme agendi spetsialiseerumine
```bash
AGENT_MODEL_PRIMARY=qwen3-0.6b        # Small default model
AGENT_MODEL_EDITOR=qwen2.5-7b         # Quality for editing
```

### Kaugarendus
```bash
FOUNDRY_LOCAL_ENDPOINT=https://dev-server.local:<port>/v1
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
```

## Soovitatavad mudelid

### Kasutusjuhtumi järgi

**Üldotstarbeline:**
- `phi-4-mini` - Tasakaalustatud kvaliteet ja kiirus

**Kiired vastused:**
- `qwen2.5-0.5b` - Väga kiire, sobib hästi klassifitseerimiseks
- `phi-4-mini` - Kiire ja hea kvaliteediga

**Kõrge kvaliteet:**
- `qwen2.5-7b` - Parim kvaliteet, suurem ressursikulu
- `phi-4-mini` - Hea kvaliteet ja väiksem ressursikulu

**Koodi genereerimine:**
- `qwen2.5-coder-0.5b` - Spetsialiseerunud koodi jaoks
- `phi-4-mini` - Üldotstarbeline kodeerimine

### Saadaolevate ressursside järgi

**Vähe ressursse (< 8 GB RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-0.5b
SLM_ALIAS=qwen2.5-0.5b
LLM_ALIAS=phi-4-mini
```

**Keskmiselt ressursse (8–16 GB RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=phi-4-mini
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-7b
```

**Palju ressursse (Vähemalt 16 GB RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-7b
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-14b
```

## Täpsem seadistamine

### Kohandatud lõpp-punktid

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

### Temperatuur ja valimivõtt (Koodis alistamine)

```python
# In your scripts/notebooks
os.environ['TEMPERATURE'] = '0.7'
os.environ['TOP_P'] = '0.9'
```

### Azure OpenAI hübriidseadistus

```bash
# Use local for development
FOUNDRY_LOCAL_ALIAS=phi-4-mini

# Configure Azure for production fallback
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
AZURE_OPENAI_API_KEY=your-key-here
```

Azure'i pilvenäidised kasutavad üldiselt kättesaadavat Foundry Models v1 API-t aadressil
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; kuupäevastatud `api-version` seadistust pole vaja.
Vaadake [v1 API elutsüklit](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

## Tõrkeotsing

### Keskkonnamuutujaid ei laadita

**Sümptomid:**
- Skriptid kasutavad valesid mudeleid
- Ühenduse vead
- Muutujaid ei tuvastata

**Lahendused:**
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

### Teenusega ühenduse probleemid

**Sümptomid:**
- Tõrked „Connection refused”
- „Service not available”
- Ajalõpu vead

**Lahendused:**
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

### Mudelit ei leitud

**Sümptomid:**
- Tõrked „Model not found”
- „Alias not recognized”

**Lahendused:**
```bash
# 1. List available models
foundry model list

# 2. Load required model
foundry run phi-4-mini

# 3. Update .env with available model
FOUNDRY_LOCAL_ALIAS=<available-model>
```

### Impordivead

**Sümptomid:**
- Tõrked „Module not found”

**Lahendused:**

```bash
# 1. Activate virtual environment
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# 2. Install dependencies
pip install -r requirements.txt
```

## Seadistuse testimine

### Keskkonna laadimise kontrollimine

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

### Foundry Locali ühenduse testimine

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

## Turvalisuse parimad tavad

### 1. Ärge kunagi lisage saladusi versioonihaldusse

```bash
# .gitignore should include:
.env
.env.local
*.key
```

### 2. Kasutage eraldi .env-faile

```bash
.env              # Default configuration
.env.local        # Local overrides (gitignored)
.env.production   # Production config (secure storage)
```

### 3. Vahetage API-võtmeid regulaarselt

```bash
# For Azure OpenAI or other cloud services
# Regularly rotate keys and update .env
```

### 4. Kasutage keskkonnapõhiseid seadeid

```bash
# Connect to an existing development service
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1

# Or bind the local SDK web service to a custom port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Production (use secrets management)
FOUNDRY_LOCAL_ENDPOINT=${PROD_FOUNDRY_ENDPOINT}
```

## SDK dokumentatsioon

- **Peamine hoidla**: https://github.com/microsoft/Foundry-Local
- **Pythoni SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **API dokumentatsioon**: Kontrollige SDK hoidlast uusimat teavet

## Lisaressursid

- `QUICK_START.md` - Alustamisjuhend
- `Workshop/samples/*/README.md` - Näidispõhised juhendid

---

**Viimati uuendatud**: 2025-01-08  
**Versioon**: 2.0  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->