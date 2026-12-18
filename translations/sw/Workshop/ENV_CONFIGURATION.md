# Mwongozo wa Usanidi wa Mazingira

## Muhtasari

Sampuli za Workshop hutumia vigezo vya mazingira kwa ajili ya usanidi, vilivyokusanywa katika `.env` faili kwenye mzizi wa hazina. Hii hurahisisha ubinafsishaji bila kurekebisha msimbo.

## Anza Haraka

### 1. Thibitisha Mahitaji ya Awali

```bash
# Check Foundry Local is installed
foundry --version

# Check service is running
foundry server status

# Load a model
foundry run qwen3-0.6b
```

### 2. Sanidi Mazingira

Faili `.env` imesanidiwa tayari kwa mipangilio msingi inayofaa. Watumiaji wengi hawatahitaji kubadilisha chochote.

**Hiari**: Kagua na ubinafsishe mipangilio:
```bash
# Edit .env file
notepad .env  # Windows
nano .env     # macOS/Linux
```

### 3. Tekeleza Usanidi

**Kwa Hati za Python:**
```bash
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
# Environment variables automatically loaded
```

**Kwa Daftari:**
```python
# Restart kernel after .env changes
# Variables are loaded when cells execute
```

## Marejeleo ya Vigezo vya Mazingira

### Usanidi wa Msingi

| Kigezo | Chaguomsingi | Maelezo |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | `qwen3-0.6b` | Muundo chaguomsingi wa sampuli |
| `FOUNDRY_LOCAL_ENDPOINT` | (tupu) | Unganisha kwenye huduma iliyopo inayooana na OpenAI |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | URL ya hiari ya kufungamanisha huduma ya wavuti ya SDK ya ndani |
| `PYTHONPATH` | Njia za Workshop | Njia ya utafutaji wa moduli za Python |

**Wakati wa kuweka FOUNDRY_LOCAL_ENDPOINT:**
- Tukio la mbali la Foundry Local
- Tumia HTTPS kwa seva zisizo za kitanzi cha ndani; HTTP inakubaliwa tu kwa localhost au anwani ya IP ya kitanzi cha ndani.

**Mfano:**
```bash
# Local custom bind port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Remote instance
FOUNDRY_LOCAL_ENDPOINT=https://192.168.1.50:<port>/v1
```

### Vigezo Mahususi kwa Kikao

#### Kikao cha 02: Mfuatano wa RAG
| Kigezo | Chaguomsingi | Madhumuni |
|----------|---------|---------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | Muundo wa upachikaji |
| `RAG_QUESTION` | Imesanidiwa mapema | Swali la majaribio |

#### Kikao cha 03: Upimaji Linganishi
| Kigezo | Chaguomsingi | Madhumuni |
|----------|---------|---------|
| `BENCH_MODELS` | `qwen3-0.6b,qwen2.5-0.5b` | Miundo ya kulinganisha |
| `BENCH_ROUNDS` | `3` | Marudio kwa kila muundo |
| `BENCH_PROMPT` | Imesanidiwa mapema | Agizo la majaribio |
| `BENCH_STREAM` | `0` | Pima muda wa kutoa tokeni ya kwanza |

#### Kikao cha 04: Ulinganisho wa Miundo
| Kigezo | Chaguomsingi | Madhumuni |
|----------|---------|---------|
| `SLM_ALIAS` | `qwen3-0.6b` | Muundo mdogo wa lugha |
| `LLM_ALIAS` | `qwen2.5-7b` | Muundo mkubwa wa lugha |
| `COMPARE_PROMPT` | Imesanidiwa mapema | Agizo la kulinganisha |
| `COMPARE_RETRIES` | `2` | Majaribio ya kurudia |

#### Kikao cha 05: Upangaji wa Kazi wa Mawakala Wengi
| Kigezo | Chaguomsingi | Madhumuni |
|----------|---------|---------|
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | Muundo wa wakala mtafiti |
| `AGENT_MODEL_EDITOR` | `qwen3-0.6b` | Muundo wa wakala mhariri |
| `AGENT_QUESTION` | Imesanidiwa mapema | Swali la majaribio |

### Usanidi wa Uaminifu

| Kigezo | Chaguomsingi | Madhumuni |
|----------|---------|---------|
| `SHOW_USAGE` | `1` | Chapisha matumizi ya tokeni |
| `RETRY_ON_FAIL` | `1` | Washa mantiki ya kujaribu tena |
| `RETRY_BACKOFF` | `1.0` | Kuchelewa kabla ya kujaribu tena (sekunde) |

## Usanidi wa Kawaida

### Usanidi wa Uendelezaji (Marudio ya Haraka)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen3-0.6b
BENCH_MODELS=qwen3-0.6b
SHOW_USAGE=1
```

### Usanidi wa Uzalishaji (Kipaumbele kwa Ubora)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen2.5-7b
AGENT_MODEL_PRIMARY=phi-4-mini
AGENT_MODEL_EDITOR=qwen2.5-7b
SHOW_USAGE=0
```

### Usanidi wa Upimaji Linganishi
```bash
BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b,qwen2.5-7b
BENCH_ROUNDS=5
BENCH_STREAM=1
```

### Utaalamu wa Mawakala Wengi
```bash
AGENT_MODEL_PRIMARY=qwen3-0.6b        # Small default model
AGENT_MODEL_EDITOR=qwen2.5-7b         # Quality for editing
```

### Uendelezaji wa Mbali
```bash
FOUNDRY_LOCAL_ENDPOINT=https://dev-server.local:<port>/v1
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
```

## Miundo Inayopendekezwa

### Kulingana na Matumizi

**Matumizi ya Jumla:**
- `phi-4-mini` - Uwiano mzuri wa ubora na kasi

**Majibu ya Haraka:**
- `qwen2.5-0.5b` - Ya haraka sana, yanafaa kwa uainishaji
- `phi-4-mini` - Ya haraka na yenye ubora mzuri

**Ubora wa Juu:**
- `qwen2.5-7b` - Ubora bora zaidi, lakini hutumia rasilimali nyingi zaidi
- `phi-4-mini` - Ubora mzuri, hutumia rasilimali chache zaidi

**Uzalishaji wa Msimbo:**
- `qwen2.5-coder-0.5b` - Imebobea katika msimbo
- `phi-4-mini` - Uandishi wa msimbo wa matumizi ya jumla

### Kulingana na Upatikanaji wa Rasilimali

**Rasilimali Chache (< RAM ya 8GB):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-0.5b
SLM_ALIAS=qwen2.5-0.5b
LLM_ALIAS=phi-4-mini
```

**Rasilimali za Kati (RAM ya 8-16GB):**
```bash
FOUNDRY_LOCAL_ALIAS=phi-4-mini
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-7b
```

**Rasilimali Nyingi (RAM ya 16GB au zaidi):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-7b
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-14b
```

## Usanidi wa Kina

### Miisho Maalum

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

### Halijoto na Sampuli (Batilisha kwenye Msimbo)

```python
# In your scripts/notebooks
os.environ['TEMPERATURE'] = '0.7'
os.environ['TOP_P'] = '0.9'
```

### Usanidi Mseto wa Azure OpenAI

```bash
# Use local for development
FOUNDRY_LOCAL_ALIAS=phi-4-mini

# Configure Azure for production fallback
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
AZURE_OPENAI_API_KEY=your-key-here
```

Sampuli za wingu la Azure hutumia API ya Foundry Models v1 inayopatikana kwa ujumla katika
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; hakuna mpangilio wa tarehe `api-version` unaohitajika.
Tazama [mzunguko wa maisha wa API v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

## Utatuzi wa Matatizo

### Vigezo vya Mazingira Havijapakiwa

**Dalili:**
- Hati zinatumia miundo isiyo sahihi
- Hitilafu za muunganisho
- Vigezo havitambuliwi

**Suluhisho:**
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

### Matatizo ya Muunganisho wa Huduma

**Dalili:**
- Hitilafu za "Muunganisho umekataliwa"
- "Huduma haipatikani"
- Hitilafu za muda kuisha

**Suluhisho:**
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

### Muundo Haupatikani

**Dalili:**
- Hitilafu za "Muundo haupatikani"
- "Jina lingine halitambuliwi"

**Suluhisho:**
```bash
# 1. List available models
foundry model list

# 2. Load required model
foundry run phi-4-mini

# 3. Update .env with available model
FOUNDRY_LOCAL_ALIAS=<available-model>
```

### Hitilafu za Uingizaji

**Dalili:**
- Hitilafu za "Moduli haipatikani"

**Suluhisho:**

```bash
# 1. Activate virtual environment
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# 2. Install dependencies
pip install -r requirements.txt
```

## Kujaribu Usanidi

### Thibitisha Upakiaji wa Mazingira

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

### Jaribu Muunganisho wa Foundry Local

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

## Mbinu Bora za Usalama

### 1. Usikabidhi Kamwe Siri kwenye Hifadhi ya Msimbo

```bash
# .gitignore should include:
.env
.env.local
*.key
```

### 2. Tumia Faili Tofauti za .env

```bash
.env              # Default configuration
.env.local        # Local overrides (gitignored)
.env.production   # Production config (secure storage)
```

### 3. Badilisha Funguo za API Mara kwa Mara

```bash
# For Azure OpenAI or other cloud services
# Regularly rotate keys and update .env
```

### 4. Tumia Usanidi Mahususi kwa Mazingira

```bash
# Connect to an existing development service
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1

# Or bind the local SDK web service to a custom port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Production (use secrets management)
FOUNDRY_LOCAL_ENDPOINT=${PROD_FOUNDRY_ENDPOINT}
```

## Nyaraka za SDK

- **Hazina Kuu**: https://github.com/microsoft/Foundry-Local
- **SDK ya Python**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Nyaraka za API**: Angalia hazina ya SDK kwa toleo jipya zaidi

## Rasilimali za Ziada

- `QUICK_START.md` - Mwongozo wa kuanza
- `Workshop/samples/*/README.md` - Miongozo mahususi kwa sampuli

---

**Ilisasishwa Mwisho**: 2025-01-08  
**Toleo**: 2.0  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->