# Vodič za konfiguraciju okruženja

## Pregled

Primjeri za Workshop koriste varijable okruženja za konfiguraciju, objedinjene u `.env` datoteci u korijenu repozitorija. To omogućuje jednostavnu prilagodbu bez izmjene koda.

## Brzi početak

### 1. Provjerite preduvjete

```bash
# Check Foundry Local is installed
foundry --version

# Check service is running
foundry server status

# Load a model
foundry run qwen3-0.6b
```

### 2. Konfigurirajte okruženje

Datoteka `.env` već je konfigurirana razumnim zadanim vrijednostima. Većina korisnika neće morati ništa mijenjati.

**Neobavezno**: Pregledajte i prilagodite postavke:
```bash
# Edit .env file
notepad .env  # Windows
nano .env     # macOS/Linux
```

### 3. Primijenite konfiguraciju

**Za Python skripte:**
```bash
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
# Environment variables automatically loaded
```

**Za bilježnice:**
```python
# Restart kernel after .env changes
# Variables are loaded when cells execute
```

## Referenca za varijable okruženja

### Osnovna konfiguracija

| Varijabla | Zadana vrijednost | Opis |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | `qwen3-0.6b` | Zadani model za primjere |
| `FOUNDRY_LOCAL_ENDPOINT` | (prazno) | Povežite se s postojećom uslugom kompatibilnom s OpenAI API-jem |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | Neobavezni URL za povezivanje lokalne SDK web-usluge |
| `PYTHONPATH` | Putevi za Workshop | Put pretraživanja Python modula |

**Kada postaviti FOUNDRY_LOCAL_ENDPOINT:**
- Udaljena instanca Foundry Local
- Za hostove koji nisu loopback upotrebljavajte HTTPS; HTTP je prihvaćen samo za localhost ili loopback IP adresu.

**Primjer:**
```bash
# Local custom bind port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Remote instance
FOUNDRY_LOCAL_ENDPOINT=https://192.168.1.50:<port>/v1
```

### Varijable specifične za sesiju

#### Sesija 02: RAG cjevovod
| Varijabla | Zadana vrijednost | Namjena |
|----------|---------|---------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | Model za ugrađivanje |
| `RAG_QUESTION` | Unaprijed konfigurirano | Probno pitanje |

#### Sesija 03: Usporedno testiranje
| Varijabla | Zadana vrijednost | Namjena |
|----------|---------|---------|
| `BENCH_MODELS` | `qwen3-0.6b,qwen2.5-0.5b` | Modeli za usporedno testiranje |
| `BENCH_ROUNDS` | `3` | Broj iteracija po modelu |
| `BENCH_PROMPT` | Unaprijed konfigurirano | Probni upit |
| `BENCH_STREAM` | `0` | Mjerenje latencije do prvog tokena |

#### Sesija 04: Usporedba modela
| Varijabla | Zadana vrijednost | Namjena |
|----------|---------|---------|
| `SLM_ALIAS` | `qwen3-0.6b` | Mali jezični model |
| `LLM_ALIAS` | `qwen2.5-7b` | Veliki jezični model |
| `COMPARE_PROMPT` | Unaprijed konfigurirano | Upit za usporedbu |
| `COMPARE_RETRIES` | `2` | Pokušaji ponavljanja |

#### Sesija 05: Orkestracija više agenata
| Varijabla | Zadana vrijednost | Namjena |
|----------|---------|---------|
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | Model agenta istraživača |
| `AGENT_MODEL_EDITOR` | `qwen3-0.6b` | Model agenta urednika |
| `AGENT_QUESTION` | Unaprijed konfigurirano | Probno pitanje |

### Konfiguracija pouzdanosti

| Varijabla | Zadana vrijednost | Namjena |
|----------|---------|---------|
| `SHOW_USAGE` | `1` | Ispis upotrebe tokena |
| `RETRY_ON_FAIL` | `1` | Omogući logiku ponovnih pokušaja |
| `RETRY_BACKOFF` | `1.0` | Odgoda ponovnog pokušaja (sekundi) |

## Uobičajene konfiguracije

### Razvojno okruženje (Brzo ponavljanje)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen3-0.6b
BENCH_MODELS=qwen3-0.6b
SHOW_USAGE=1
```

### Produkcijsko okruženje (Naglasak na kvaliteti)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen2.5-7b
AGENT_MODEL_PRIMARY=phi-4-mini
AGENT_MODEL_EDITOR=qwen2.5-7b
SHOW_USAGE=0
```

### Konfiguracija za usporedno testiranje
```bash
BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b,qwen2.5-7b
BENCH_ROUNDS=5
BENCH_STREAM=1
```

### Specijalizacija agenata s više agenata
```bash
AGENT_MODEL_PRIMARY=qwen3-0.6b        # Small default model
AGENT_MODEL_EDITOR=qwen2.5-7b         # Quality for editing
```

### Udaljeni razvoj
```bash
FOUNDRY_LOCAL_ENDPOINT=https://dev-server.local:<port>/v1
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
```

## Preporučeni modeli

### Prema slučaju upotrebe

**Opća namjena:**
- `phi-4-mini` - Uravnoteženi kvaliteta i brzina

**Brzi odgovori:**
- `qwen2.5-0.5b` - Vrlo brz, dobar za klasifikaciju
- `phi-4-mini` - Brz i dobre kvalitete

**Visoka kvaliteta:**
- `qwen2.5-7b` - Najbolja kvaliteta, veća potrošnja resursa
- `phi-4-mini` - Dobra kvaliteta, manja potrošnja resursa

**Generiranje koda:**
- `qwen2.5-coder-0.5b` - Specijaliziran za kod
- `phi-4-mini` - Kodiranje opće namjene

### Prema dostupnosti resursa

**Malo resursa (< 8 GB RAM-a):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-0.5b
SLM_ALIAS=qwen2.5-0.5b
LLM_ALIAS=phi-4-mini
```

**Srednja količina resursa (8–16 GB RAM-a):**
```bash
FOUNDRY_LOCAL_ALIAS=phi-4-mini
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-7b
```

**Mnogo resursa (16 GB RAM-a ili više):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-7b
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-14b
```

## Napredna konfiguracija

### Prilagođene krajnje točke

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

### Temperatura i uzorkovanje (Nadjačavanje u kodu)

```python
# In your scripts/notebooks
os.environ['TEMPERATURE'] = '0.7'
os.environ['TOP_P'] = '0.9'
```

### Hibridno postavljanje za Azure OpenAI

```bash
# Use local for development
FOUNDRY_LOCAL_ALIAS=phi-4-mini

# Configure Azure for production fallback
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
AZURE_OPENAI_API_KEY=your-key-here
```

Primjeri za Azure cloud koriste općenito dostupan API Foundry Models v1 na
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; nije potrebno postaviti `api-version` postavku.
Pogledajte [životni ciklus API-ja v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

## Otklanjanje poteškoća

### Varijable okruženja nisu učitane

**Simptomi:**
- Skripte koriste pogrešne modele
- Pogreške povezivanja
- Varijable nisu prepoznate

**Rješenja:**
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

### Problemi s povezivanjem na uslugu

**Simptomi:**
- Pogreške „Povezivanje odbijeno”
- „Usluga nije dostupna”
- Pogreške isteka vremena

**Rješenja:**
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

### Model nije pronađen

**Simptomi:**
- Pogreške „Model nije pronađen”
- „Alias nije prepoznat”

**Rješenja:**
```bash
# 1. List available models
foundry model list

# 2. Load required model
foundry run phi-4-mini

# 3. Update .env with available model
FOUNDRY_LOCAL_ALIAS=<available-model>
```

### Pogreške pri uvozu

**Simptomi:**
- Pogreške „Modul nije pronađen”

**Rješenja:**

```bash
# 1. Activate virtual environment
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# 2. Install dependencies
pip install -r requirements.txt
```

## Testiranje konfiguracije

### Provjera učitavanja okruženja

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

### Testiranje veze s Foundry Local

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

## Najbolje sigurnosne prakse

### 1. Nikada nemojte pohranjivati tajne u repozitorij

```bash
# .gitignore should include:
.env
.env.local
*.key
```

### 2. Koristite zasebne datoteke .env

```bash
.env              # Default configuration
.env.local        # Local overrides (gitignored)
.env.production   # Production config (secure storage)
```

### 3. Redovito mijenjajte API ključeve

```bash
# For Azure OpenAI or other cloud services
# Regularly rotate keys and update .env
```

### 4. Koristite konfiguraciju specifičnu za okruženje

```bash
# Connect to an existing development service
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1

# Or bind the local SDK web service to a custom port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Production (use secrets management)
FOUNDRY_LOCAL_ENDPOINT=${PROD_FOUNDRY_ENDPOINT}
```

## Dokumentacija SDK-a

- **Glavni repozitorij**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Dokumentacija API-ja**: Najnovije informacije potražite u repozitoriju SDK-a

## Dodatni resursi

- `QUICK_START.md` - Vodič za početak
- `Workshop/samples/*/README.md` - Vodiči specifični za uzorke

---

**Posljednje ažuriranje**: 2025-01-08  
**Verzija**: 2.0  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->