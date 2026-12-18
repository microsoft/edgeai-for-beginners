# Aplinkos konfigūravimo vadovas

## Apžvalga

Workshop pavyzdžiuose konfigūracijai naudojami aplinkos kintamieji, centralizuoti `.env` faile, esančiame saugyklos šakniniame kataloge. Taip galima lengvai tinkinti nustatymus nekeičiant kodo.

## Greita pradžia

### 1. Patikrinkite būtinas sąlygas

```bash
# Check Foundry Local is installed
foundry --version

# Check service is running
foundry server status

# Load a model
foundry run qwen3-0.6b
```

### 2. Konfigūruokite aplinką

Failas `.env` jau sukonfigūruotas naudojant tinkamas numatytąsias reikšmes. Daugumai naudotojų nieko keisti nereikės.

**Pasirinktinai**: Peržiūrėkite ir tinkinkite nustatymus:
```bash
# Edit .env file
notepad .env  # Windows
nano .env     # macOS/Linux
```

### 3. Pritaikykite konfigūraciją

**Python scenarijams:**
```bash
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
# Environment variables automatically loaded
```

**Užrašinėms:**
```python
# Restart kernel after .env changes
# Variables are loaded when cells execute
```

## Aplinkos kintamųjų žinynas

### Pagrindinė konfigūracija

| Kintamasis | Numatytoji reikšmė | Aprašas |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | `qwen3-0.6b` | Numatytasis pavyzdžiuose naudojamas modelis |
| `FOUNDRY_LOCAL_ENDPOINT` | (tuščia) | Prisijungimas prie esamos su OpenAI suderinamos paslaugos |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | Pasirinktinis vietinio SDK žiniatinklio paslaugos susiejimo URL |
| `PYTHONPATH` | Workshop keliai | Python modulių paieškos kelias |

**Kada nustatyti FOUNDRY_LOCAL_ENDPOINT:**
- Nuotolinis Foundry Local egzempliorius
- Ne ciklo adresų pagrindiniams kompiuteriams naudokite HTTPS; HTTP priimamas tik localhost arba ciklo IP adresui.

**Pavyzdys:**
```bash
# Local custom bind port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Remote instance
FOUNDRY_LOCAL_ENDPOINT=https://192.168.1.50:<port>/v1
```

### Seansui skirti kintamieji

#### 02 seansas: RAG konvejeris
| Kintamasis | Numatytoji reikšmė | Paskirtis |
|----------|---------|---------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | Įterpinių modelis |
| `RAG_QUESTION` | Iš anksto sukonfigūruota | Bandomasis klausimas |

#### 03 seansas: našumo lyginamoji analizė
| Kintamasis | Numatytoji reikšmė | Paskirtis |
|----------|---------|---------|
| `BENCH_MODELS` | `qwen3-0.6b,qwen2.5-0.5b` | Lyginami modeliai |
| `BENCH_ROUNDS` | `3` | Iteracijų skaičius vienam modeliui |
| `BENCH_PROMPT` | Iš anksto sukonfigūruota | Bandomoji užklausa |
| `BENCH_STREAM` | `0` | Pirmojo žetono delsos matavimas |

#### 04 seansas: modelių palyginimas
| Kintamasis | Numatytoji reikšmė | Paskirtis |
|----------|---------|---------|
| `SLM_ALIAS` | `qwen3-0.6b` | Mažas kalbos modelis |
| `LLM_ALIAS` | `qwen2.5-7b` | Didelis kalbos modelis |
| `COMPARE_PROMPT` | Iš anksto sukonfigūruota | Palyginimo užklausa |
| `COMPARE_RETRIES` | `2` | Pakartotinių bandymų skaičius |

#### 05 seansas: kelių agentų orkestravimas
| Kintamasis | Numatytoji reikšmė | Paskirtis |
|----------|---------|---------|
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | Tyrėjo agento modelis |
| `AGENT_MODEL_EDITOR` | `qwen3-0.6b` | Redaktoriaus agento modelis |
| `AGENT_QUESTION` | Iš anksto sukonfigūruota | Bandomasis klausimas |

### Patikimumo konfigūracija

| Kintamasis | Numatytoji reikšmė | Paskirtis |
|----------|---------|---------|
| `SHOW_USAGE` | `1` | Žetonų naudojimo spausdinimas |
| `RETRY_ON_FAIL` | `1` | Pakartotinių bandymų logikos įjungimas |
| `RETRY_BACKOFF` | `1.0` | Pakartotinio bandymo delsa (sekundės) |

## Dažniausios konfigūracijos

### Kūrimo aplinka (Greita iteracija)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen3-0.6b
BENCH_MODELS=qwen3-0.6b
SHOW_USAGE=1
```

### Gamybinė aplinka (Kokybės prioritetas)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen2.5-7b
AGENT_MODEL_PRIMARY=phi-4-mini
AGENT_MODEL_EDITOR=qwen2.5-7b
SHOW_USAGE=0
```

### Lyginamosios analizės aplinka
```bash
BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b,qwen2.5-7b
BENCH_ROUNDS=5
BENCH_STREAM=1
```

### Kelių agentų specializacija
```bash
AGENT_MODEL_PRIMARY=qwen3-0.6b        # Small default model
AGENT_MODEL_EDITOR=qwen2.5-7b         # Quality for editing
```

### Nuotolinis kūrimas
```bash
FOUNDRY_LOCAL_ENDPOINT=https://dev-server.local:<port>/v1
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
```

## Rekomenduojami modeliai

### Pagal naudojimo atvejį

**Bendrosios paskirties:**
- `phi-4-mini` - Subalansuota kokybė ir sparta

**Greiti atsakymai:**
- `qwen2.5-0.5b` - Labai greitas, tinkamas klasifikavimui
- `phi-4-mini` - Greitas ir pasižymi gera kokybe

**Aukšta kokybė:**
- `qwen2.5-7b` - Geriausia kokybė, bet reikia daugiau išteklių
- `phi-4-mini` - Gera kokybė, reikia mažiau išteklių

**Kodo generavimas:**
- `qwen2.5-coder-0.5b` - Specializuotas kodui
- `phi-4-mini` - Bendrosios paskirties kodavimui

### Pagal turimus išteklius

**Mažai išteklių (< 8 GB RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-0.5b
SLM_ALIAS=qwen2.5-0.5b
LLM_ALIAS=phi-4-mini
```

**Vidutiniškai išteklių (8–16 GB RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=phi-4-mini
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-7b
```

**Daug išteklių (16 GB ar daugiau RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-7b
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-14b
```

## Išplėstinė konfigūracija

### Pasirinktiniai galiniai punktai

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

### Temperatūra ir atranka (Perrašymas kode)

```python
# In your scripts/notebooks
os.environ['TEMPERATURE'] = '0.7'
os.environ['TOP_P'] = '0.9'
```

### Hibridinė Azure OpenAI sąranka

```bash
# Use local for development
FOUNDRY_LOCAL_ALIAS=phi-4-mini

# Configure Azure for production fallback
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
AZURE_OPENAI_API_KEY=your-key-here
```

Azure debesijos pavyzdžiuose naudojama visuotinai prieinama Foundry Models v1 API, pasiekiama adresu
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; nereikia nurodyti datos `api-version` nustatymo.
Žr. [v1 API gyvavimo ciklą](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

## Trikčių šalinimas

### Aplinkos kintamieji neįkelti

**Požymiai:**
- Scenarijuose naudojami netinkami modeliai
- Ryšio klaidos
- Kintamieji neatpažįstami

**Sprendimai:**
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

### Paslaugos ryšio problemos

**Požymiai:**
- Klaidos „Ryšys atmestas“
- Pranešimai „Paslauga nepasiekiama“
- Skirtojo laiko pabaigos klaidos

**Sprendimai:**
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

### Modelis nerastas

**Požymiai:**
- Klaidos „Modelis nerastas“
- Pranešimai „Pseudonimas neatpažintas“

**Sprendimai:**
```bash
# 1. List available models
foundry model list

# 2. Load required model
foundry run phi-4-mini

# 3. Update .env with available model
FOUNDRY_LOCAL_ALIAS=<available-model>
```

### Importavimo klaidos

**Požymiai:**
- Klaidos „Modulis nerastas“

**Sprendimai:**

```bash
# 1. Activate virtual environment
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# 2. Install dependencies
pip install -r requirements.txt
```

## Konfigūracijos bandymas

### Patikrinkite aplinkos įkėlimą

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

### Patikrinkite Foundry Local ryšį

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

## Geriausia saugumo praktika

### 1. Niekada neįtraukite paslapčių į saugyklą

```bash
# .gitignore should include:
.env
.env.local
*.key
```

### 2. Naudokite atskirus .env failus

```bash
.env              # Default configuration
.env.local        # Local overrides (gitignored)
.env.production   # Production config (secure storage)
```

### 3. Reguliariai keiskite API raktus

```bash
# For Azure OpenAI or other cloud services
# Regularly rotate keys and update .env
```

### 4. Naudokite aplinkai skirtą konfigūraciją

```bash
# Connect to an existing development service
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1

# Or bind the local SDK web service to a custom port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Production (use secrets management)
FOUNDRY_LOCAL_ENDPOINT=${PROD_FOUNDRY_ENDPOINT}
```

## SDK dokumentacija

- **Pagrindinė saugykla**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **API dokumentacija**: Naujausią informaciją rasite SDK saugykloje

## Papildomi ištekliai

- `QUICK_START.md` - Darbo pradžios vadovas
- `Workshop/samples/*/README.md` - Konkrečių pavyzdžių vadovai

---

**Atnaujinta**: 2025-01-08  
**Versija**: 2.0  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->