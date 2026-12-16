# Sprievodca konfiguráciou prostredia

## Prehľad

Ukážky Workshopu používajú na konfiguráciu premenné prostredia, ktoré sú sústredené v súbore `.env` v koreňovom adresári repozitára. Vďaka tomu možno nastavenia jednoducho prispôsobiť bez úprav kódu.

## Rýchly začiatok

### 1. Overte predpoklady

```bash
# Check Foundry Local is installed
foundry --version

# Check service is running
foundry server status

# Load a model
foundry run qwen3-0.6b
```

### 2. Nakonfigurujte prostredie

Súbor `.env` je už nakonfigurovaný s rozumnými predvolenými hodnotami. Väčšina používateľov nebude musieť nič meniť.

**Voliteľné**: Skontrolujte a prispôsobte nastavenia:
```bash
# Edit .env file
notepad .env  # Windows
nano .env     # macOS/Linux
```

### 3. Použite konfiguráciu

**Pre skripty Python:**
```bash
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
# Environment variables automatically loaded
```

**Pre zápisníky:**
```python
# Restart kernel after .env changes
# Variables are loaded when cells execute
```

## Referencia premenných prostredia

### Základná konfigurácia

| Premenná | Predvolená hodnota | Opis |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | `qwen3-0.6b` | Predvolený model pre ukážky |
| `FOUNDRY_LOCAL_ENDPOINT` | (prázdna) | Pripojenie k existujúcej službe kompatibilnej s OpenAI |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | Voliteľná adresa URL na naviazanie webovej služby lokálnej súpravy SDK |
| `PYTHONPATH` | Cesty Workshopu | Cesta vyhľadávania modulov Python |

**Kedy nastaviť FOUNDRY_LOCAL_ENDPOINT:**
- Vzdialená inštancia Foundry Local
- Pre hostiteľov mimo lokálnej slučky použite HTTPS; HTTP je povolené iba pre localhost alebo IP adresu lokálnej slučky.

**Príklad:**
```bash
# Local custom bind port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Remote instance
FOUNDRY_LOCAL_ENDPOINT=https://192.168.1.50:<port>/v1
```

### Premenné špecifické pre jednotlivé relácie

#### Relácia 02: RAG Pipeline
| Premenná | Predvolená hodnota | Účel |
|----------|---------|---------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | Model na vkladanie |
| `RAG_QUESTION` | Predkonfigurované | Testovacia otázka |

#### Relácia 03: Porovnávanie výkonu
| Premenná | Predvolená hodnota | Účel |
|----------|---------|---------|
| `BENCH_MODELS` | `qwen3-0.6b,qwen2.5-0.5b` | Modely na porovnanie výkonu |
| `BENCH_ROUNDS` | `3` | Počet iterácií pre každý model |
| `BENCH_PROMPT` | Predkonfigurované | Testovacia výzva |
| `BENCH_STREAM` | `0` | Meranie latencie do prvého tokenu |

#### Relácia 04: Porovnávanie modelov
| Premenná | Predvolená hodnota | Účel |
|----------|---------|---------|
| `SLM_ALIAS` | `qwen3-0.6b` | Malý jazykový model |
| `LLM_ALIAS` | `qwen2.5-7b` | Veľký jazykový model |
| `COMPARE_PROMPT` | Predkonfigurované | Výzva na porovnanie |
| `COMPARE_RETRIES` | `2` | Počet opakovaných pokusov |

#### Relácia 05: Orchestrácia viacerých agentov
| Premenná | Predvolená hodnota | Účel |
|----------|---------|---------|
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | Model výskumného agenta |
| `AGENT_MODEL_EDITOR` | `qwen3-0.6b` | Model editora |
| `AGENT_QUESTION` | Predkonfigurované | Testovacia otázka |

### Konfigurácia spoľahlivosti

| Premenná | Predvolená hodnota | Účel |
|----------|---------|---------|
| `SHOW_USAGE` | `1` | Vypísať využitie tokenov |
| `RETRY_ON_FAIL` | `1` | Povoliť logiku opakovaných pokusov |
| `RETRY_BACKOFF` | `1.0` | Oneskorenie opakovaného pokusu (sekundy) |

## Bežné konfigurácie

### Vývojové nastavenie (Rýchla iterácia)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen3-0.6b
BENCH_MODELS=qwen3-0.6b
SHOW_USAGE=1
```

### Produkčné nastavenie (Dôraz na kvalitu)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen2.5-7b
AGENT_MODEL_PRIMARY=phi-4-mini
AGENT_MODEL_EDITOR=qwen2.5-7b
SHOW_USAGE=0
```

### Nastavenie na porovnávanie výkonu
```bash
BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b,qwen2.5-7b
BENCH_ROUNDS=5
BENCH_STREAM=1
```

### Špecializácia viacerých agentov
```bash
AGENT_MODEL_PRIMARY=qwen3-0.6b        # Small default model
AGENT_MODEL_EDITOR=qwen2.5-7b         # Quality for editing
```

### Vzdialený vývoj
```bash
FOUNDRY_LOCAL_ENDPOINT=https://dev-server.local:<port>/v1
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
```

## Odporúčané modely

### Podľa prípadu použitia

**Na všeobecné použitie:**
- `phi-4-mini` - Vyvážená kvalita a rýchlosť

**Rýchle odpovede:**
- `qwen2.5-0.5b` - Veľmi rýchly, vhodný na klasifikáciu
- `phi-4-mini` - Rýchly a kvalitný

**Vysoká kvalita:**
- `qwen2.5-7b` - Najvyššia kvalita, vyššie nároky na zdroje
- `phi-4-mini` - Dobrá kvalita pri nižších nárokoch na zdroje

**Generovanie kódu:**
- `qwen2.5-coder-0.5b` - Špecializovaný na kód
- `phi-4-mini` - Programovanie na všeobecné použitie

### Podľa dostupných zdrojov

**Málo zdrojov (< 8 GB RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-0.5b
SLM_ALIAS=qwen2.5-0.5b
LLM_ALIAS=phi-4-mini
```

**Stredné zdroje (8 – 16 GB RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=phi-4-mini
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-7b
```

**Veľa zdrojov (16 GB+ RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-7b
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-14b
```

## Rozšírená konfigurácia

### Vlastné koncové body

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

### Teplota a vzorkovanie (Prepísať v kóde)

```python
# In your scripts/notebooks
os.environ['TEMPERATURE'] = '0.7'
os.environ['TOP_P'] = '0.9'
```

### Hybridné nastavenie Azure OpenAI

```bash
# Use local for development
FOUNDRY_LOCAL_ALIAS=phi-4-mini

# Configure Azure for production fallback
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
AZURE_OPENAI_API_KEY=your-key-here
```

Ukážky Azure cloudu používajú všeobecne dostupné rozhranie Foundry Models v1 API na
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; nie je potrebné žiadne nastavenie s dátumovou verziou `api-version` .
Pozrite si [životný cyklus rozhrania v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

## Riešenie problémov

### Premenné prostredia sa nenačítali

**Príznaky:**
- Skripty používajú nesprávne modely
- Chyby pripojenia
- Premenné sa nerozpoznávajú

**Riešenia:**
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

### Problémy s pripojením k službe

**Príznaky:**
- Chyby „Pripojenie odmietnuté“
- „Služba nie je dostupná“
- Chyby časového limitu

**Riešenia:**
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

### Model sa nenašiel

**Príznaky:**
- Chyby „Model sa nenašiel“
- „Alias sa nerozpoznal“

**Riešenia:**
```bash
# 1. List available models
foundry model list

# 2. Load required model
foundry run phi-4-mini

# 3. Update .env with available model
FOUNDRY_LOCAL_ALIAS=<available-model>
```

### Chyby importu

**Príznaky:**
- Chyby „Modul sa nenašiel“

**Riešenia:**

```bash
# 1. Activate virtual environment
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# 2. Install dependencies
pip install -r requirements.txt
```

## Testovanie konfigurácie

### Overenie načítania prostredia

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

### Testovanie pripojenia k Foundry Local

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

## Osvedčené bezpečnostné postupy

### 1. Nikdy nezverejňujte tajné údaje v repozitári

```bash
# .gitignore should include:
.env
.env.local
*.key
```

### 2. Používajte samostatné súbory .env

```bash
.env              # Default configuration
.env.local        # Local overrides (gitignored)
.env.production   # Production config (secure storage)
```

### 3. Pravidelne obmieňajte kľúče API

```bash
# For Azure OpenAI or other cloud services
# Regularly rotate keys and update .env
```

### 4. Používajte konfiguráciu špecifickú pre prostredie

```bash
# Connect to an existing development service
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1

# Or bind the local SDK web service to a custom port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Production (use secrets management)
FOUNDRY_LOCAL_ENDPOINT=${PROD_FOUNDRY_ENDPOINT}
```

## Dokumentácia súpravy SDK

- **Hlavný repozitár**: https://github.com/microsoft/Foundry-Local
- **Súprava SDK pre Python**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Dokumentácia API**: Najnovšie informácie nájdete v repozitári súpravy SDK

## Ďalšie zdroje

- `QUICK_START.md` - Sprievodca prvými krokmi
- `Workshop/samples/*/README.md` - Sprievodcovia pre jednotlivé ukážky

---

**Posledná aktualizácia**: 2025-01-08  
**Verzia**: 2.0  
**Súprava SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->