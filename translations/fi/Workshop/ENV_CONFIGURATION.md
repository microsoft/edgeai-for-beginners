# Ympäristömääritysten opas

## Yleiskatsaus

Workshop-esimerkeissä käytetään määrityksiin ympäristömuuttujia, jotka on keskitetty `.env` tiedostoon repositorion juuressa. Näin asetuksia voi mukauttaa helposti koodia muuttamatta.

## Pika-aloitus

### 1. Tarkista edellytykset

```bash
# Check Foundry Local is installed
foundry --version

# Check service is running
foundry server status

# Load a model
foundry run qwen3-0.6b
```

### 2. Määritä ympäristö

Tiedosto `.env` on jo määritetty järkevillä oletusarvoilla. Useimpien käyttäjien ei tarvitse muuttaa mitään.

**Valinnainen**: Tarkista asetukset ja mukauta niitä tarvittaessa:
```bash
# Edit .env file
notepad .env  # Windows
nano .env     # macOS/Linux
```

### 3. Ota määritykset käyttöön

**Python-skripteissä:**
```bash
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
# Environment variables automatically loaded
```

**Muistikirjoissa:**
```python
# Restart kernel after .env changes
# Variables are loaded when cells execute
```

## Ympäristömuuttujien viite

### Ydinmääritykset

| Muuttuja | Oletusarvo | Kuvaus |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | `qwen3-0.6b` | Esimerkkien oletusmalli |
| `FOUNDRY_LOCAL_ENDPOINT` | (tyhjä) | Yhdistä olemassa olevaan OpenAI-yhteensopivaan palveluun |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | Valinnainen paikallisen SDK-verkkopalvelun sidontaosoite |
| `PYTHONPATH` | Workshopin polut | Python-moduulien hakupolku |

**Milloin määritettävä FOUNDRY_LOCAL_ENDPOINT:**
- Etäkäytössä oleva Foundry Local -instanssi
- Käytä HTTPS-yhteyttä muissa kuin loopback-isännissä; HTTP hyväksytään vain localhost- tai loopback-IP-osoitteille.

**Esimerkki:**
```bash
# Local custom bind port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Remote instance
FOUNDRY_LOCAL_ENDPOINT=https://192.168.1.50:<port>/v1
```

### Istuntokohtaiset muuttujat

#### Istunto 02: RAG-putki
| Muuttuja | Oletusarvo | Tarkoitus |
|----------|---------|---------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | Upotusmalli |
| `RAG_QUESTION` | Esimääritetty | Testikysymys |

#### Istunto 03: Suorituskyvyn vertailu
| Muuttuja | Oletusarvo | Tarkoitus |
|----------|---------|---------|
| `BENCH_MODELS` | `qwen3-0.6b,qwen2.5-0.5b` | Vertailtavat mallit |
| `BENCH_ROUNDS` | `3` | Iteraatiot mallia kohden |
| `BENCH_PROMPT` | Esimääritetty | Testikehote |
| `BENCH_STREAM` | `0` | Mittaa ensimmäisen tokenin viive |

#### Istunto 04: Mallien vertailu
| Muuttuja | Oletusarvo | Tarkoitus |
|----------|---------|---------|
| `SLM_ALIAS` | `qwen3-0.6b` | Pieni kielimalli |
| `LLM_ALIAS` | `qwen2.5-7b` | Suuri kielimalli |
| `COMPARE_PROMPT` | Esimääritetty | Vertailukehote |
| `COMPARE_RETRIES` | `2` | Uudelleenyritykset |

#### Istunto 05: Moniagenttinen orkestrointi
| Muuttuja | Oletusarvo | Tarkoitus |
|----------|---------|---------|
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | Tutkija-agentin malli |
| `AGENT_MODEL_EDITOR` | `qwen3-0.6b` | Toimittaja-agentin malli |
| `AGENT_QUESTION` | Esimääritetty | Testikysymys |

### Luotettavuusmääritykset

| Muuttuja | Oletusarvo | Tarkoitus |
|----------|---------|---------|
| `SHOW_USAGE` | `1` | Tulosta tokenien käyttö |
| `RETRY_ON_FAIL` | `1` | Ota uudelleenyrityslogiikka käyttöön |
| `RETRY_BACKOFF` | `1.0` | Uudelleenyrityksen viive (sekuntia) |

## Yleiset määritykset

### Kehitysympäristön määritys (Nopea iterointi)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen3-0.6b
BENCH_MODELS=qwen3-0.6b
SHOW_USAGE=1
```

### Tuotantoympäristön määritys (Laatu etusijalla)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen2.5-7b
AGENT_MODEL_PRIMARY=phi-4-mini
AGENT_MODEL_EDITOR=qwen2.5-7b
SHOW_USAGE=0
```

### Suorituskyvyn vertailun määritys
```bash
BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b,qwen2.5-7b
BENCH_ROUNDS=5
BENCH_STREAM=1
```

### Moniagenttinen erikoistuminen
```bash
AGENT_MODEL_PRIMARY=qwen3-0.6b        # Small default model
AGENT_MODEL_EDITOR=qwen2.5-7b         # Quality for editing
```

### Etäkehitys
```bash
FOUNDRY_LOCAL_ENDPOINT=https://dev-server.local:<port>/v1
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
```

## Suositellut mallit

### Käyttötarkoituksen mukaan

**Yleiskäyttöinen:**
- `phi-4-mini` - Tasapainoinen laatu ja nopeus

**Nopeat vastaukset:**
- `qwen2.5-0.5b` - Erittäin nopea, sopii hyvin luokitteluun
- `phi-4-mini` - Nopea ja laadukas

**Korkea laatu:**
- `qwen2.5-7b` - Paras laatu, suurempi resurssien käyttö
- `phi-4-mini` - Hyvä laatu, pienempi resurssien tarve

**Koodin generointi:**
- `qwen2.5-coder-0.5b` - Erikoistunut koodin tuottamiseen
- `phi-4-mini` - Yleiskäyttöinen koodaukseen

### Käytettävissä olevien resurssien mukaan

**Vähän resursseja (< 8 Gt RAM-muistia):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-0.5b
SLM_ALIAS=qwen2.5-0.5b
LLM_ALIAS=phi-4-mini
```

**Kohtalaisesti resursseja (8–16 Gt RAM-muistia):**
```bash
FOUNDRY_LOCAL_ALIAS=phi-4-mini
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-7b
```

**Paljon resursseja (Yli 16 Gt RAM-muistia):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-7b
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-14b
```

## Lisäasetukset

### Mukautetut päätepisteet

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

### Lämpötila ja näytteistys (Ohita koodissa)

```python
# In your scripts/notebooks
os.environ['TEMPERATURE'] = '0.7'
os.environ['TOP_P'] = '0.9'
```

### Azure OpenAI -hybridimääritys

```bash
# Use local for development
FOUNDRY_LOCAL_ALIAS=phi-4-mini

# Configure Azure for production fallback
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
AZURE_OPENAI_API_KEY=your-key-here
```

Azuren pilviesimerkeissä käytetään yleisesti saatavilla olevaa Foundry Models v1 -rajapintaa osoitteessa
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; päivättyä `api-version` asetusta ei tarvita.
Katso [v1-rajapinnan elinkaari](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

## Vianmääritys

### Ympäristömuuttujia ei ladattu

**Oireet:**
- Skriptit käyttävät vääriä malleja
- Yhteysvirheet
- Muuttujia ei tunnisteta

**Ratkaisut:**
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

### Palvelun yhteysongelmat

**Oireet:**
- ”Yhteys evätty” -virheet
- ”Palvelu ei ole käytettävissä”
- Aikakatkaisuvirheet

**Ratkaisut:**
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

### Mallia ei löydy

**Oireet:**
- ”Mallia ei löydy” -virheet
- ”Aliasta ei tunnisteta”

**Ratkaisut:**
```bash
# 1. List available models
foundry model list

# 2. Load required model
foundry run phi-4-mini

# 3. Update .env with available model
FOUNDRY_LOCAL_ALIAS=<available-model>
```

### Tuontivirheet

**Oireet:**
- ”Moduulia ei löydy” -virheet

**Ratkaisut:**

```bash
# 1. Activate virtual environment
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# 2. Install dependencies
pip install -r requirements.txt
```

## Määritysten testaaminen

### Varmista ympäristön latautuminen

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

### Testaa Foundry Local -yhteys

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

## Tietoturvan parhaat käytännöt

### 1. Älä koskaan lisää salaisuuksia versionhallintaan

```bash
# .gitignore should include:
.env
.env.local
*.key
```

### 2. Käytä erillisiä .env-tiedostoja

```bash
.env              # Default configuration
.env.local        # Local overrides (gitignored)
.env.production   # Production config (secure storage)
```

### 3. Kierrätä API-avaimia

```bash
# For Azure OpenAI or other cloud services
# Regularly rotate keys and update .env
```

### 4. Käytä ympäristökohtaisia määrityksiä

```bash
# Connect to an existing development service
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1

# Or bind the local SDK web service to a custom port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Production (use secrets management)
FOUNDRY_LOCAL_ENDPOINT=${PROD_FOUNDRY_ENDPOINT}
```

## SDK-dokumentaatio

- **Päärepositorio**: https://github.com/microsoft/Foundry-Local
- **Python-SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **API-dokumentaatio**: Tarkista SDK-repositoriosta uusimmat tiedot

## Lisäresurssit

- `QUICK_START.md` - Aloitusopas
- `Workshop/samples/*/README.md` - Esimerkkikohtaiset oppaat

---

**Päivitetty viimeksi**: 2025-01-08  
**Versio**: 2.0  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->