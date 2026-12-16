# Ghid de configurare a mediului

## Prezentare generală

Exemplele Workshop folosesc variabile de mediu pentru configurare, centralizate în fișierul `.env` din rădăcina depozitului. Astfel, personalizarea este simplă și nu necesită modificarea codului.

## Pornire rapidă

### 1. Verificați cerințele preliminare

```bash
# Check Foundry Local is installed
foundry --version

# Check service is running
foundry server status

# Load a model
foundry run qwen3-0.6b
```

### 2. Configurați mediul

Fișierul `.env` este deja configurat cu valori implicite adecvate. Majoritatea utilizatorilor nu vor trebui să schimbe nimic.

**Opțional**: Examinați și personalizați setările:
```bash
# Edit .env file
notepad .env  # Windows
nano .env     # macOS/Linux
```

### 3. Aplicați configurația

**Pentru scripturile Python:**
```bash
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
# Environment variables automatically loaded
```

**Pentru notebook-uri:**
```python
# Restart kernel after .env changes
# Variables are loaded when cells execute
```

## Referință pentru variabilele de mediu

### Configurația de bază

| Variabilă | Valoare implicită | Descriere |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | `qwen3-0.6b` | Model implicit pentru exemple |
| `FOUNDRY_LOCAL_ENDPOINT` | (gol) | Conectare la un serviciu OpenAI compatibil existent |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | Adresa URL opțională de legare a serviciului web al SDK-ului local |
| `PYTHONPATH` | Căile Workshop | Calea de căutare a modulelor Python |

**Când se setează FOUNDRY_LOCAL_ENDPOINT:**
- Instanță Foundry Local la distanță
- Folosiți HTTPS pentru gazdele care nu sunt de tip loopback; HTTP este acceptat doar pentru localhost sau pentru o adresă IP loopback.

**Exemplu:**
```bash
# Local custom bind port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Remote instance
FOUNDRY_LOCAL_ENDPOINT=https://192.168.1.50:<port>/v1
```

### Variabile specifice sesiunii

#### Sesiunea 02: Pipeline RAG
| Variabilă | Valoare implicită | Scop |
|----------|---------|---------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | Model de încorporare |
| `RAG_QUESTION` | Preconfigurat | Întrebare de test |

#### Sesiunea 03: Evaluarea performanței
| Variabilă | Valoare implicită | Scop |
|----------|---------|---------|
| `BENCH_MODELS` | `qwen3-0.6b,qwen2.5-0.5b` | Modele de evaluat |
| `BENCH_ROUNDS` | `3` | Iterații per model |
| `BENCH_PROMPT` | Preconfigurat | Prompt de test |
| `BENCH_STREAM` | `0` | Măsurarea latenței până la primul token |

#### Sesiunea 04: Compararea modelelor
| Variabilă | Valoare implicită | Scop |
|----------|---------|---------|
| `SLM_ALIAS` | `qwen3-0.6b` | Model lingvistic mic |
| `LLM_ALIAS` | `qwen2.5-7b` | Model lingvistic mare |
| `COMPARE_PROMPT` | Preconfigurat | Prompt de comparare |
| `COMPARE_RETRIES` | `2` | Încercări repetate |

#### Sesiunea 05: Orchestrarea mai multor agenți
| Variabilă | Valoare implicită | Scop |
|----------|---------|---------|
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | Modelul agentului de cercetare |
| `AGENT_MODEL_EDITOR` | `qwen3-0.6b` | Modelul agentului editor |
| `AGENT_QUESTION` | Preconfigurat | Întrebare de test |

### Configurația fiabilității

| Variabilă | Valoare implicită | Scop |
|----------|---------|---------|
| `SHOW_USAGE` | `1` | Afișarea utilizării tokenurilor |
| `RETRY_ON_FAIL` | `1` | Activarea logicii de reîncercare |
| `RETRY_BACKOFF` | `1.0` | Întârziere între reîncercări (secunde) |

## Configurații uzuale

### Configurare pentru dezvoltare (Iterare rapidă)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen3-0.6b
BENCH_MODELS=qwen3-0.6b
SHOW_USAGE=1
```

### Configurare pentru producție (Accent pe calitate)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen2.5-7b
AGENT_MODEL_PRIMARY=phi-4-mini
AGENT_MODEL_EDITOR=qwen2.5-7b
SHOW_USAGE=0
```

### Configurare pentru evaluarea performanței
```bash
BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b,qwen2.5-7b
BENCH_ROUNDS=5
BENCH_STREAM=1
```

### Specializare pentru mai mulți agenți
```bash
AGENT_MODEL_PRIMARY=qwen3-0.6b        # Small default model
AGENT_MODEL_EDITOR=qwen2.5-7b         # Quality for editing
```

### Dezvoltare la distanță
```bash
FOUNDRY_LOCAL_ENDPOINT=https://dev-server.local:<port>/v1
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
```

## Modele recomandate

### În funcție de scenariu

**Scop general:**
- `phi-4-mini` - Calitate și viteză echilibrate

**Răspunsuri rapide:**
- `qwen2.5-0.5b` - Foarte rapid, potrivit pentru clasificare
- `phi-4-mini` - Rapid și de bună calitate

**Calitate ridicată:**
- `qwen2.5-7b` - Cea mai bună calitate, cu un consum mai mare de resurse
- `phi-4-mini` - Calitate bună, cu un consum mai mic de resurse

**Generare de cod:**
- `qwen2.5-coder-0.5b` - Specializat pentru cod
- `phi-4-mini` - Programare de uz general

### În funcție de resursele disponibile

**Resurse limitate (< 8 GB RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-0.5b
SLM_ALIAS=qwen2.5-0.5b
LLM_ALIAS=phi-4-mini
```

**Resurse medii (8–16 GB RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=phi-4-mini
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-7b
```

**Resurse abundente (16 GB+ RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-7b
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-14b
```

## Configurare avansată

### Puncte finale personalizate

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

### Temperatură și eșantionare (Suprascriere în cod)

```python
# In your scripts/notebooks
os.environ['TEMPERATURE'] = '0.7'
os.environ['TOP_P'] = '0.9'
```

### Configurare hibridă Azure OpenAI

```bash
# Use local for development
FOUNDRY_LOCAL_ALIAS=phi-4-mini

# Configure Azure for production fallback
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
AZURE_OPENAI_API_KEY=your-key-here
```

Exemplele pentru cloudul Azure folosesc API-ul Foundry Models v1, disponibil în general, la adresa
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; nu este necesară o setare cu dată `api-version` pentru versiune.
Consultați [ciclul de viață al API-ului v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

## Depanare

### Variabilele de mediu nu sunt încărcate

**Simptome:**
- Scripturile folosesc modele greșite
- Erori de conexiune
- Variabilele nu sunt recunoscute

**Soluții:**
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

### Probleme de conectare la serviciu

**Simptome:**
- Erori „Conexiune refuzată”
- „Serviciul nu este disponibil”
- Erori de expirare a conexiunii

**Soluții:**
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

### Modelul nu a fost găsit

**Simptome:**
- Erori „Modelul nu a fost găsit”
- „Aliasul nu este recunoscut”

**Soluții:**
```bash
# 1. List available models
foundry model list

# 2. Load required model
foundry run phi-4-mini

# 3. Update .env with available model
FOUNDRY_LOCAL_ALIAS=<available-model>
```

### Erori de import

**Simptome:**
- Erori „Modulul nu a fost găsit”

**Soluții:**

```bash
# 1. Activate virtual environment
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# 2. Install dependencies
pip install -r requirements.txt
```

## Testarea configurației

### Verificarea încărcării mediului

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

### Testarea conexiunii la Foundry Local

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

## Cele mai bune practici de securitate

### 1. Nu publicați niciodată secretele în depozit

```bash
# .gitignore should include:
.env
.env.local
*.key
```

### 2. Folosiți fișiere .env separate

```bash
.env              # Default configuration
.env.local        # Local overrides (gitignored)
.env.production   # Production config (secure storage)
```

### 3. Rotiți cheile API

```bash
# For Azure OpenAI or other cloud services
# Regularly rotate keys and update .env
```

### 4. Folosiți o configurație specifică mediului

```bash
# Connect to an existing development service
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1

# Or bind the local SDK web service to a custom port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Production (use secrets management)
FOUNDRY_LOCAL_ENDPOINT=${PROD_FOUNDRY_ENDPOINT}
```

## Documentația SDK

- **Depozitul principal**: https://github.com/microsoft/Foundry-Local
- **SDK Python**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Documentația API**: Consultați depozitul SDK pentru cele mai recente informații

## Resurse suplimentare

- `QUICK_START.md` - Ghid de inițiere
- `Workshop/samples/*/README.md` - Ghiduri specifice exemplelor

---

**Ultima actualizare**: 2025-01-08  
**Versiune**: 2.0  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->