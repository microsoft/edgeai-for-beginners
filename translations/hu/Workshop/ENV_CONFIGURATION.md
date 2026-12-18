# Környezetkonfigurációs útmutató

## Áttekintés

A Workshop-példák konfigurációhoz környezeti változókat használnak, amelyek központi helye a `.env` fájl a tároló gyökérkönyvtárában. Így egyszerűen testre szabhatók a kód módosítása nélkül.

## Gyors kezdés

### 1. Az előfeltételek ellenőrzése

```bash
# Check Foundry Local is installed
foundry --version

# Check service is running
foundry server status

# Load a model
foundry run qwen3-0.6b
```

### 2. A környezet konfigurálása

A `.env` fájl már ésszerű alapértékekkel van beállítva. A legtöbb felhasználónak nem kell semmit módosítania.

**Nem kötelező**: A beállítások áttekintése és testreszabása:
```bash
# Edit .env file
notepad .env  # Windows
nano .env     # macOS/Linux
```

### 3. A konfiguráció alkalmazása

**Python-szkriptekhez:**
```bash
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
# Environment variables automatically loaded
```

**Jegyzetfüzetekhez:**
```python
# Restart kernel after .env changes
# Variables are loaded when cells execute
```

## Környezeti változók referenciája

### Alapkonfiguráció

| Változó | Alapérték | Leírás |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | `qwen3-0.6b` | A példák alapértelmezett modellje |
| `FOUNDRY_LOCAL_ENDPOINT` | (üres) | Csatlakozás egy meglévő, OpenAI-kompatibilis szolgáltatáshoz |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | Nem kötelező helyi SDK-webszolgáltatás-kötési URL |
| `PYTHONPATH` | Workshop-elérési utak | Python-modulok keresési útvonala |

**Mikor kell beállítani FOUNDRY_LOCAL_ENDPOINT:**
- Távoli Foundry Local-példány
- Nem loopback gazdagépek esetén HTTPS-t használjon; HTTP csak localhost vagy loopback IP-cím esetén engedélyezett.

**Példa:**
```bash
# Local custom bind port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Remote instance
FOUNDRY_LOCAL_ENDPOINT=https://192.168.1.50:<port>/v1
```

### Munkamenet-specifikus változók

#### 02. munkamenet: RAG-folyamat
| Változó | Alapérték | Rendeltetés |
|----------|---------|---------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | Beágyazási modell |
| `RAG_QUESTION` | Előre konfigurálva | Tesztkérdés |

#### 03. munkamenet: Teljesítménytesztelés
| Változó | Alapérték | Rendeltetés |
|----------|---------|---------|
| `BENCH_MODELS` | `qwen3-0.6b,qwen2.5-0.5b` | Teljesítménytesztelendő modellek |
| `BENCH_ROUNDS` | `3` | Modellenkénti iterációk száma |
| `BENCH_PROMPT` | Előre konfigurálva | Tesztprompt |
| `BENCH_STREAM` | `0` | Az első token késleltetésének mérése |

#### 04. munkamenet: Modell-összehasonlítás
| Változó | Alapérték | Rendeltetés |
|----------|---------|---------|
| `SLM_ALIAS` | `qwen3-0.6b` | Kis nyelvi modell |
| `LLM_ALIAS` | `qwen2.5-7b` | Nagy nyelvi modell |
| `COMPARE_PROMPT` | Előre konfigurálva | Összehasonlítási prompt |
| `COMPARE_RETRIES` | `2` | Újrapróbálkozások száma |

#### 05. munkamenet: Többügynökös vezénylés
| Változó | Alapérték | Rendeltetés |
|----------|---------|---------|
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | Kutató ügynök modellje |
| `AGENT_MODEL_EDITOR` | `qwen3-0.6b` | Szerkesztő ügynök modellje |
| `AGENT_QUESTION` | Előre konfigurálva | Tesztkérdés |

### Megbízhatósági konfiguráció

| Változó | Alapérték | Rendeltetés |
|----------|---------|---------|
| `SHOW_USAGE` | `1` | Tokenhasználat kiírása |
| `RETRY_ON_FAIL` | `1` | Újrapróbálkozási logika engedélyezése |
| `RETRY_BACKOFF` | `1.0` | Újrapróbálkozási késleltetés (másodperc) |

## Gyakori konfigurációk

### Fejlesztői beállítás (Gyors iteráció)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen3-0.6b
BENCH_MODELS=qwen3-0.6b
SHOW_USAGE=1
```

### Éles környezet beállítása (A minőség előtérben)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen2.5-7b
AGENT_MODEL_PRIMARY=phi-4-mini
AGENT_MODEL_EDITOR=qwen2.5-7b
SHOW_USAGE=0
```

### Teljesítménytesztelési beállítás
```bash
BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b,qwen2.5-7b
BENCH_ROUNDS=5
BENCH_STREAM=1
```

### Többügynökös specializáció
```bash
AGENT_MODEL_PRIMARY=qwen3-0.6b        # Small default model
AGENT_MODEL_EDITOR=qwen2.5-7b         # Quality for editing
```

### Távoli fejlesztés
```bash
FOUNDRY_LOCAL_ENDPOINT=https://dev-server.local:<port>/v1
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
```

## Ajánlott modellek

### Felhasználási eset szerint

**Általános célú:**
- `phi-4-mini` - Kiegyensúlyozott minőség és sebesség

**Gyors válaszok:**
- `qwen2.5-0.5b` - Nagyon gyors, osztályozásra kiváló
- `phi-4-mini` - Gyors és jó minőségű

**Kiváló minőség:**
- `qwen2.5-7b` - A legjobb minőség, nagyobb erőforrás-igény
- `phi-4-mini` - Jó minőség, kisebb erőforrás-igény

**Kódgenerálás:**
- `qwen2.5-coder-0.5b` - Kódhoz specializálva
- `phi-4-mini` - Általános célú kódolás

### Rendelkezésre álló erőforrások szerint

**Kevés erőforrás (< 8 GB RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-0.5b
SLM_ALIAS=qwen2.5-0.5b
LLM_ALIAS=phi-4-mini
```

**Közepes mennyiségű erőforrás (8–16 GB RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=phi-4-mini
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-7b
```

**Sok erőforrás (16 GB+ RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-7b
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-14b
```

## Speciális konfiguráció

### Egyéni végpontok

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

### Hőmérséklet és mintavételezés (Felülbírálás kódban)

```python
# In your scripts/notebooks
os.environ['TEMPERATURE'] = '0.7'
os.environ['TOP_P'] = '0.9'
```

### Hibrid Azure OpenAI-beállítás

```bash
# Use local for development
FOUNDRY_LOCAL_ALIAS=phi-4-mini

# Configure Azure for production fallback
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
AZURE_OPENAI_API_KEY=your-key-here
```

Az Azure-felhőhöz készült példák az általánosan elérhető Foundry Models v1 API-t használják, amely a
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; nincs szükség dátumozott `api-version` beállításra.
Tekintse meg a [v1 API életciklusát](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

## Hibaelhárítás

### A környezeti változók nem töltődnek be

**Jelenségek:**
- A szkriptek nem megfelelő modelleket használnak
- Kapcsolódási hibák
- A változók nem ismerhetők fel

**Megoldások:**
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

### Szolgáltatáskapcsolati problémák

**Jelenségek:**
- „Connection refused” hibák
- „Service not available” hiba
- Időtúllépési hibák

**Megoldások:**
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

### A modell nem található

**Jelenségek:**
- „Model not found” hibák
- „Alias not recognized” hiba

**Megoldások:**
```bash
# 1. List available models
foundry model list

# 2. Load required model
foundry run phi-4-mini

# 3. Update .env with available model
FOUNDRY_LOCAL_ALIAS=<available-model>
```

### Importálási hibák

**Jelenségek:**
- „Module not found” hibák

**Megoldások:**

```bash
# 1. Activate virtual environment
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# 2. Install dependencies
pip install -r requirements.txt
```

## A konfiguráció tesztelése

### A környezet betöltésének ellenőrzése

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

### A Foundry Local-kapcsolat tesztelése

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

## Biztonsági bevált gyakorlatok

### 1. Soha ne véglegesítsen titkokat

```bash
# .gitignore should include:
.env
.env.local
*.key
```

### 2. Használjon külön .env fájlokat

```bash
.env              # Default configuration
.env.local        # Local overrides (gitignored)
.env.production   # Production config (secure storage)
```

### 3. Cserélje rendszeresen az API-kulcsokat

```bash
# For Azure OpenAI or other cloud services
# Regularly rotate keys and update .env
```

### 4. Használjon környezetenkénti konfigurációt

```bash
# Connect to an existing development service
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1

# Or bind the local SDK web service to a custom port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Production (use secrets management)
FOUNDRY_LOCAL_ENDPOINT=${PROD_FOUNDRY_ENDPOINT}
```

## SDK-dokumentáció

- **Fő tároló**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **API-dokumentáció**: A legfrissebb információkért tekintse meg az SDK tárolóját

## További források

- `QUICK_START.md` - Első lépések útmutató
- `Workshop/samples/*/README.md` - Példaspecifikus útmutatók

---

**Utolsó frissítés**: 2025-01-08  
**Verzió**: 2.0  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->