# Vodnik za konfiguracijo okolja

## Pregled

Vzorci Workshop za konfiguracijo uporabljajo okoljske spremenljivke, ki so zbrane v datoteki `.env` v korenu repozitorija. To omogoča preprosto prilagajanje brez spreminjanja kode.

## Hitri začetek

### 1. Preverite predpogoje

```bash
# Check Foundry Local is installed
foundry --version

# Check service is running
foundry server status

# Load a model
foundry run qwen3-0.6b
```

### 2. Konfigurirajte okolje

Datoteka `.env` je že konfigurirana z ustreznimi privzetimi nastavitvami. Večini uporabnikov ni treba ničesar spreminjati.

**Izbirno**: Preglejte nastavitve in jih prilagodite:
```bash
# Edit .env file
notepad .env  # Windows
nano .env     # macOS/Linux
```

### 3. Uporabite konfiguracijo

**Za skripte Python:**
```bash
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
# Environment variables automatically loaded
```

**Za beležnice:**
```python
# Restart kernel after .env changes
# Variables are loaded when cells execute
```

## Referenca okoljskih spremenljivk

### Osnovna konfiguracija

| Spremenljivka | Privzeto | Opis |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | `qwen3-0.6b` | Privzeti model za vzorce |
| `FOUNDRY_LOCAL_ENDPOINT` | (prazno) | Povezava z obstoječo storitvijo, združljivo z OpenAI |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | Izbirni URL za povezavo lokalnega spletnega SDK-ja |
| `PYTHONPATH` | Poti Workshop | Iskalna pot modulov Python |

**Kdaj nastaviti FOUNDRY_LOCAL_ENDPOINT:**
- Oddaljeni primerek Foundry Local
- Za gostitelje, ki niso povratni, uporabite HTTPS; HTTP je dovoljen samo za localhost ali naslov IP povratne zanke.

**Primer:**
```bash
# Local custom bind port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Remote instance
FOUNDRY_LOCAL_ENDPOINT=https://192.168.1.50:<port>/v1
```

### Spremenljivke, specifične za sejo

#### Seja 02: cevovod RAG
| Spremenljivka | Privzeto | Namen |
|----------|---------|---------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | Model za vdelave |
| `RAG_QUESTION` | Vnaprej konfigurirano | Preskusno vprašanje |

#### Seja 03: primerjalno preizkušanje
| Spremenljivka | Privzeto | Namen |
|----------|---------|---------|
| `BENCH_MODELS` | `qwen3-0.6b,qwen2.5-0.5b` | Modeli za primerjalno preizkušanje |
| `BENCH_ROUNDS` | `3` | Ponovitve za posamezen model |
| `BENCH_PROMPT` | Vnaprej konfigurirano | Preskusni poziv |
| `BENCH_STREAM` | `0` | Merjenje zakasnitve do prvega žetona |

#### Seja 04: primerjava modelov
| Spremenljivka | Privzeto | Namen |
|----------|---------|---------|
| `SLM_ALIAS` | `qwen3-0.6b` | Majhen jezikovni model |
| `LLM_ALIAS` | `qwen2.5-7b` | Velik jezikovni model |
| `COMPARE_PROMPT` | Vnaprej konfigurirano | Poziv za primerjavo |
| `COMPARE_RETRIES` | `2` | Poskusi ponovnega izvajanja |

#### Seja 05: orkestracija več agentov
| Spremenljivka | Privzeto | Namen |
|----------|---------|---------|
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | Model raziskovalnega agenta |
| `AGENT_MODEL_EDITOR` | `qwen3-0.6b` | Model uredniškega agenta |
| `AGENT_QUESTION` | Vnaprej konfigurirano | Preskusno vprašanje |

### Konfiguracija zanesljivosti

| Spremenljivka | Privzeto | Namen |
|----------|---------|---------|
| `SHOW_USAGE` | `1` | Izpis porabe žetonov |
| `RETRY_ON_FAIL` | `1` | Omogočanje logike ponovnega poskusa |
| `RETRY_BACKOFF` | `1.0` | Zakasnitev med poskusi (sekund) |

## Pogoste konfiguracije

### Razvojno okolje (Hitro ponavljanje)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen3-0.6b
BENCH_MODELS=qwen3-0.6b
SHOW_USAGE=1
```

### Produkcijsko okolje (Poudarek na kakovosti)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen2.5-7b
AGENT_MODEL_PRIMARY=phi-4-mini
AGENT_MODEL_EDITOR=qwen2.5-7b
SHOW_USAGE=0
```

### Konfiguracija za primerjalno preizkušanje
```bash
BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b,qwen2.5-7b
BENCH_ROUNDS=5
BENCH_STREAM=1
```

### Specializacija več agentov
```bash
AGENT_MODEL_PRIMARY=qwen3-0.6b        # Small default model
AGENT_MODEL_EDITOR=qwen2.5-7b         # Quality for editing
```

### Oddaljeni razvoj
```bash
FOUNDRY_LOCAL_ENDPOINT=https://dev-server.local:<port>/v1
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
```

## Priporočeni modeli

### Glede na primer uporabe

**Splošna raba:**
- `phi-4-mini` - Uravnoteženo razmerje med kakovostjo in hitrostjo

**Hitri odzivi:**
- `qwen2.5-0.5b` - Zelo hitro, primerno za razvrščanje
- `phi-4-mini` - Hitro in kakovostno

**Visoka kakovost:**
- `qwen2.5-7b` - Najboljša kakovost, večja poraba virov
- `phi-4-mini` - Dobra kakovost, manjša poraba virov

**Ustvarjanje kode:**
- `qwen2.5-coder-0.5b` - Specializiran za kodo
- `phi-4-mini` - Splošen model za programiranje

### Glede na razpoložljive vire

**Malo virov (< 8 GB RAM-a):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-0.5b
SLM_ALIAS=qwen2.5-0.5b
LLM_ALIAS=phi-4-mini
```

**Srednje veliko virov (8–16 GB RAM-a):**
```bash
FOUNDRY_LOCAL_ALIAS=phi-4-mini
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-7b
```

**Veliko virov (16 GB RAM-a ali več):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-7b
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-14b
```

## Napredna konfiguracija

### Uporabniško določene končne točke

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

### Temperatura in vzorčenje (Preglasitev v kodi)

```python
# In your scripts/notebooks
os.environ['TEMPERATURE'] = '0.7'
os.environ['TOP_P'] = '0.9'
```

### Hibridna konfiguracija Azure OpenAI

```bash
# Use local for development
FOUNDRY_LOCAL_ALIAS=phi-4-mini

# Configure Azure for production fallback
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
AZURE_OPENAI_API_KEY=your-key-here
```

Vzorci Azure Cloud uporabljajo splošno razpoložljivi API Foundry Models v1 na naslovu
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; nastavitev z datumom `api-version` ni potrebna.
Glejte [življenjski cikel API-ja v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

## Odpravljanje težav

### Okoljske spremenljivke niso naložene

**Simptomi:**
- Skripti uporabljajo napačne modele
- Napake pri povezavi
- Spremenljivke niso prepoznane

**Rešitve:**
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

### Težave s povezavo s storitvijo

**Simptomi:**
- Napake »Povezava zavrnjena«
- »Storitev ni na voljo«
- Napake zaradi časovne omejitve

**Rešitve:**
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

### Modela ni mogoče najti

**Simptomi:**
- Napake »Modela ni mogoče najti«
- »Vzdevek ni prepoznan«

**Rešitve:**
```bash
# 1. List available models
foundry model list

# 2. Load required model
foundry run phi-4-mini

# 3. Update .env with available model
FOUNDRY_LOCAL_ALIAS=<available-model>
```

### Napake pri uvozu

**Simptomi:**
- Napake »Modula ni mogoče najti«

**Rešitve:**

```bash
# 1. Activate virtual environment
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# 2. Install dependencies
pip install -r requirements.txt
```

## Preizkušanje konfiguracije

### Preverjanje nalaganja okolja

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

### Preizkus povezave s Foundry Local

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

## Varnostne najboljše prakse

### 1. Skrivnosti nikoli ne dodajajte v sistem za nadzor različic

```bash
# .gitignore should include:
.env
.env.local
*.key
```

### 2. Uporabljajte ločene datoteke .env

```bash
.env              # Default configuration
.env.local        # Local overrides (gitignored)
.env.production   # Production config (secure storage)
```

### 3. Redno menjajte ključe API

```bash
# For Azure OpenAI or other cloud services
# Regularly rotate keys and update .env
```

### 4. Uporabljajte konfiguracijo za posamezna okolja

```bash
# Connect to an existing development service
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1

# Or bind the local SDK web service to a custom port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Production (use secrets management)
FOUNDRY_LOCAL_ENDPOINT=${PROD_FOUNDRY_ENDPOINT}
```

## Dokumentacija SDK-ja

- **Glavni repozitorij**: https://github.com/microsoft/Foundry-Local
- **SDK za Python**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Dokumentacija API-ja**: Najnovejše informacije preverite v repozitoriju SDK-ja

## Dodatni viri

- `QUICK_START.md` - Uvodni vodnik
- `Workshop/samples/*/README.md` - Vodniki za posamezne vzorce

---

**Nazadnje posodobljeno**: 2025-01-08  
**Različica**: 2.0  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->