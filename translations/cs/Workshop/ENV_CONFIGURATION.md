# Průvodce konfigurací prostředí

## Přehled

Ukázky Workshopu používají ke konfiguraci proměnné prostředí, které jsou soustředěné v `.env` souboru v kořenovém adresáři úložiště. Díky tomu lze snadno upravovat nastavení bez změn kódu.

## Rychlý začátek

### 1. Ověřte předpoklady

```bash
# Check Foundry Local is installed
foundry --version

# Check service is running
foundry server status

# Load a model
foundry run qwen3-0.6b
```

### 2. Nakonfigurujte prostředí

Soubor `.env` je již nakonfigurován s vhodnými výchozími hodnotami. Většina uživatelů nebude muset nic měnit.

**Volitelné**: Zkontrolujte nastavení a upravte je podle potřeby:
```bash
# Edit .env file
notepad .env  # Windows
nano .env     # macOS/Linux
```

### 3. Použijte konfiguraci

**Pro skripty Python:**
```bash
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
# Environment variables automatically loaded
```

**Pro notebooky:**
```python
# Restart kernel after .env changes
# Variables are loaded when cells execute
```

## Přehled proměnných prostředí

### Základní konfigurace

| Proměnná | Výchozí hodnota | Popis |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | `qwen3-0.6b` | Výchozí model pro ukázky |
| `FOUNDRY_LOCAL_ENDPOINT` | (prázdné) | Připojení k existující službě kompatibilní s OpenAI |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | Volitelná adresa URL pro vazbu webové služby místní sady SDK |
| `PYTHONPATH` | Cesty Workshopu | Cesta pro vyhledávání modulů Python |

**Kdy nastavit FOUNDRY_LOCAL_ENDPOINT:**
- Vzdálená instance Foundry Local
- Pro hostitele mimo loopback použijte HTTPS; HTTP je povoleno pouze pro localhost nebo IP adresu loopback.

**Příklad:**
```bash
# Local custom bind port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Remote instance
FOUNDRY_LOCAL_ENDPOINT=https://192.168.1.50:<port>/v1
```

### Proměnné pro konkrétní relace

#### Relace 02: RAG pipeline
| Proměnná | Výchozí hodnota | Účel |
|----------|---------|---------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | Model pro vkládání |
| `RAG_QUESTION` | Předkonfigurováno | Testovací otázka |

#### Relace 03: Benchmarking
| Proměnná | Výchozí hodnota | Účel |
|----------|---------|---------|
| `BENCH_MODELS` | `qwen3-0.6b,qwen2.5-0.5b` | Modely pro benchmark |
| `BENCH_ROUNDS` | `3` | Počet iterací na model |
| `BENCH_PROMPT` | Předkonfigurováno | Testovací prompt |
| `BENCH_STREAM` | `0` | Měření latence do prvního tokenu |

#### Relace 04: Porovnání modelů
| Proměnná | Výchozí hodnota | Účel |
|----------|---------|---------|
| `SLM_ALIAS` | `qwen3-0.6b` | Malý jazykový model |
| `LLM_ALIAS` | `qwen2.5-7b` | Velký jazykový model |
| `COMPARE_PROMPT` | Předkonfigurováno | Prompt pro porovnání |
| `COMPARE_RETRIES` | `2` | Počet opakovaných pokusů |

#### Relace 05: Orchestrace více agentů
| Proměnná | Výchozí hodnota | Účel |
|----------|---------|---------|
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | Model agenta výzkumníka |
| `AGENT_MODEL_EDITOR` | `qwen3-0.6b` | Model agenta editora |
| `AGENT_QUESTION` | Předkonfigurováno | Testovací otázka |

### Konfigurace spolehlivosti

| Proměnná | Výchozí hodnota | Účel |
|----------|---------|---------|
| `SHOW_USAGE` | `1` | Výpis využití tokenů |
| `RETRY_ON_FAIL` | `1` | Povolení logiky opakování pokusů |
| `RETRY_BACKOFF` | `1.0` | Prodleva mezi opakovanými pokusy (sekundy) |

## Běžné konfigurace

### Vývojové prostředí (Rychlé iterace)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen3-0.6b
BENCH_MODELS=qwen3-0.6b
SHOW_USAGE=1
```

### Produkční prostředí (Důraz na kvalitu)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen2.5-7b
AGENT_MODEL_PRIMARY=phi-4-mini
AGENT_MODEL_EDITOR=qwen2.5-7b
SHOW_USAGE=0
```

### Konfigurace pro benchmarking
```bash
BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b,qwen2.5-7b
BENCH_ROUNDS=5
BENCH_STREAM=1
```

### Specializace více agentů
```bash
AGENT_MODEL_PRIMARY=qwen3-0.6b        # Small default model
AGENT_MODEL_EDITOR=qwen2.5-7b         # Quality for editing
```

### Vzdálený vývoj
```bash
FOUNDRY_LOCAL_ENDPOINT=https://dev-server.local:<port>/v1
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
```

## Doporučené modely

### Podle případu použití

**Pro obecné použití:**
- `phi-4-mini` - Vyvážený poměr kvality a rychlosti

**Rychlé odpovědi:**
- `qwen2.5-0.5b` - Velmi rychlý, vhodný pro klasifikaci
- `phi-4-mini` - Rychlý a kvalitní

**Vysoká kvalita:**
- `qwen2.5-7b` - Nejvyšší kvalita, vyšší nároky na zdroje
- `phi-4-mini` - Dobrá kvalita při nižších nárocích na zdroje

**Generování kódu:**
- `qwen2.5-coder-0.5b` - Specializovaný na kód
- `phi-4-mini` - Univerzální model pro programování

### Podle dostupných zdrojů

**Omezené zdroje (< 8 GB RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-0.5b
SLM_ALIAS=qwen2.5-0.5b
LLM_ALIAS=phi-4-mini
```

**Střední zdroje (8–16 GB RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=phi-4-mini
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-7b
```

**Dostatek zdrojů (16 GB a více RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-7b
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-14b
```

## Pokročilá konfigurace

### Vlastní koncové body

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

### Teplota a vzorkování (Přepsání v kódu)

```python
# In your scripts/notebooks
os.environ['TEMPERATURE'] = '0.7'
os.environ['TOP_P'] = '0.9'
```

### Hybridní konfigurace Azure OpenAI

```bash
# Use local for development
FOUNDRY_LOCAL_ALIAS=phi-4-mini

# Configure Azure for production fallback
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
AZURE_OPENAI_API_KEY=your-key-here
```

Ukázky Azure cloudu používají obecně dostupné rozhraní Foundry Models v1 API na adrese
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; není potřeba nastavení `api-version` s datovanou verzí.
Viz [životní cyklus rozhraní v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

## Řešení potíží

### Proměnné prostředí se nenačetly

**Příznaky:**
- Skripty používají nesprávné modely
- Chyby připojení
- Proměnné nebyly rozpoznány

**Řešení:**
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

### Problémy s připojením ke službě

**Příznaky:**
- Chyby „Připojení odmítnuto“
- „Služba není dostupná“
- Chyby časového limitu

**Řešení:**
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

### Model nebyl nalezen

**Příznaky:**
- Chyby „Model nebyl nalezen“
- „Alias nebyl rozpoznán“

**Řešení:**
```bash
# 1. List available models
foundry model list

# 2. Load required model
foundry run phi-4-mini

# 3. Update .env with available model
FOUNDRY_LOCAL_ALIAS=<available-model>
```

### Chyby importu

**Příznaky:**
- Chyby „Modul nebyl nalezen“

**Řešení:**

```bash
# 1. Activate virtual environment
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# 2. Install dependencies
pip install -r requirements.txt
```

## Testování konfigurace

### Ověření načtení prostředí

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

### Otestování připojení k Foundry Local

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

## Doporučené bezpečnostní postupy

### 1. Nikdy neukládejte tajné údaje do systému správy verzí

```bash
# .gitignore should include:
.env
.env.local
*.key
```

### 2. Používejte samostatné soubory .env

```bash
.env              # Default configuration
.env.local        # Local overrides (gitignored)
.env.production   # Production config (secure storage)
```

### 3. Pravidelně obměňujte klíče API

```bash
# For Azure OpenAI or other cloud services
# Regularly rotate keys and update .env
```

### 4. Používejte konfiguraci specifickou pro prostředí

```bash
# Connect to an existing development service
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1

# Or bind the local SDK web service to a custom port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Production (use secrets management)
FOUNDRY_LOCAL_ENDPOINT=${PROD_FOUNDRY_ENDPOINT}
```

## Dokumentace sady SDK

- **Hlavní úložiště**: https://github.com/microsoft/Foundry-Local
- **Sada SDK pro Python**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Dokumentace API**: Nejnovější informace najdete v úložišti sady SDK

## Další zdroje

- `QUICK_START.md` - Průvodce pro začátečníky
- `Workshop/samples/*/README.md` - Průvodci pro konkrétní ukázky

---

**Naposledy aktualizováno**: 2025-01-08  
**Verze**: 2.0  
**Sada SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->