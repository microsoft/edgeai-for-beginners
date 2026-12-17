# Guida alla configurazione dell'ambiente

## Panoramica

Gli esempi di Workshop usano variabili di ambiente per la configurazione, raccolte nel file `.env` nella radice del repository. In questo modo è possibile personalizzare facilmente la configurazione senza modificare il codice.

## Avvio rapido

### 1. Verificare i prerequisiti

```bash
# Check Foundry Local is installed
foundry --version

# Check service is running
foundry server status

# Load a model
foundry run qwen3-0.6b
```

### 2. Configurare l'ambiente

Il file `.env` è già configurato con valori predefiniti ragionevoli. La maggior parte degli utenti non dovrà modificare nulla.

**Facoltativo**: Esaminare e personalizzare le impostazioni:
```bash
# Edit .env file
notepad .env  # Windows
nano .env     # macOS/Linux
```

### 3. Applicare la configurazione

**Per gli script Python:**
```bash
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
# Environment variables automatically loaded
```

**Per i notebook:**
```python
# Restart kernel after .env changes
# Variables are loaded when cells execute
```

## Riferimento alle variabili di ambiente

### Configurazione principale

| Variabile | Valore predefinito | Descrizione |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | `qwen3-0.6b` | Modello predefinito per gli esempi |
| `FOUNDRY_LOCAL_ENDPOINT` | (vuoto) | Connettersi a un servizio compatibile con OpenAI esistente |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | URL di associazione facoltativo del servizio Web SDK locale |
| `PYTHONPATH` | Percorsi di Workshop | Percorso di ricerca dei moduli Python |

**Quando impostarlo FOUNDRY_LOCAL_ENDPOINT:**
- Istanza remota di Foundry Local
- Usare HTTPS per gli host non loopback; HTTP è consentito solo per localhost o un indirizzo IP loopback.

**Esempio:**
```bash
# Local custom bind port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Remote instance
FOUNDRY_LOCAL_ENDPOINT=https://192.168.1.50:<port>/v1
```

### Variabili specifiche della sessione

#### Sessione 02: pipeline RAG
| Variabile | Valore predefinito | Scopo |
|----------|---------|---------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | Modello di embedding |
| `RAG_QUESTION` | Preconfigurato | Domanda di test |

#### Sessione 03: benchmarking
| Variabile | Valore predefinito | Scopo |
|----------|---------|---------|
| `BENCH_MODELS` | `qwen3-0.6b,qwen2.5-0.5b` | Modelli da sottoporre a benchmark |
| `BENCH_ROUNDS` | `3` | Iterazioni per modello |
| `BENCH_PROMPT` | Preconfigurato | Prompt di test |
| `BENCH_STREAM` | `0` | Misurare la latenza del primo token |

#### Sessione 04: confronto tra modelli
| Variabile | Valore predefinito | Scopo |
|----------|---------|---------|
| `SLM_ALIAS` | `qwen3-0.6b` | Modello linguistico di piccole dimensioni |
| `LLM_ALIAS` | `qwen2.5-7b` | Modello linguistico di grandi dimensioni |
| `COMPARE_PROMPT` | Preconfigurato | Prompt di confronto |
| `COMPARE_RETRIES` | `2` | Tentativi |

#### Sessione 05: orchestrazione multi-agente
| Variabile | Valore predefinito | Scopo |
|----------|---------|---------|
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | Modello dell'agente ricercatore |
| `AGENT_MODEL_EDITOR` | `qwen3-0.6b` | Modello dell'agente editor |
| `AGENT_QUESTION` | Preconfigurato | Domanda di test |

### Configurazione dell'affidabilità

| Variabile | Valore predefinito | Scopo |
|----------|---------|---------|
| `SHOW_USAGE` | `1` | Stampare l'utilizzo dei token |
| `RETRY_ON_FAIL` | `1` | Abilitare la logica di nuovo tentativo |
| `RETRY_BACKOFF` | `1.0` | Ritardo tra i tentativi (secondi) |

## Configurazioni comuni

### Configurazione per lo sviluppo (Iterazione rapida)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen3-0.6b
BENCH_MODELS=qwen3-0.6b
SHOW_USAGE=1
```

### Configurazione per la produzione (Priorità alla qualità)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen2.5-7b
AGENT_MODEL_PRIMARY=phi-4-mini
AGENT_MODEL_EDITOR=qwen2.5-7b
SHOW_USAGE=0
```

### Configurazione per il benchmarking
```bash
BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b,qwen2.5-7b
BENCH_ROUNDS=5
BENCH_STREAM=1
```

### Specializzazione multi-agente
```bash
AGENT_MODEL_PRIMARY=qwen3-0.6b        # Small default model
AGENT_MODEL_EDITOR=qwen2.5-7b         # Quality for editing
```

### Sviluppo remoto
```bash
FOUNDRY_LOCAL_ENDPOINT=https://dev-server.local:<port>/v1
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
```

## Modelli consigliati

### Per caso d'uso

**Uso generale:**
- `phi-4-mini` - Qualità e velocità bilanciate

**Risposte rapide:**
- `qwen2.5-0.5b` - Molto veloce, ideale per la classificazione
- `phi-4-mini` - Veloce e di buona qualità

**Alta qualità:**
- `qwen2.5-7b` - Qualità migliore, con un maggiore utilizzo di risorse
- `phi-4-mini` - Buona qualità e minore utilizzo di risorse

**Generazione di codice:**
- `qwen2.5-coder-0.5b` - Specializzato nella generazione di codice
- `phi-4-mini` - Generazione di codice per uso generale

### In base alle risorse disponibili

**Risorse limitate (< 8 GB di RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-0.5b
SLM_ALIAS=qwen2.5-0.5b
LLM_ALIAS=phi-4-mini
```

**Risorse medie (8-16 GB di RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=phi-4-mini
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-7b
```

**Risorse elevate (16 GB o più di RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-7b
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-14b
```

## Configurazione avanzata

### Endpoint personalizzati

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

### Temperatura e campionamento (Sovrascrivere nel codice)

```python
# In your scripts/notebooks
os.environ['TEMPERATURE'] = '0.7'
os.environ['TOP_P'] = '0.9'
```

### Configurazione ibrida di Azure OpenAI

```bash
# Use local for development
FOUNDRY_LOCAL_ALIAS=phi-4-mini

# Configure Azure for production fallback
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
AZURE_OPENAI_API_KEY=your-key-here
```

Gli esempi cloud di Azure usano l'API Foundry Models v1, disponibile a livello generale all'indirizzo
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; non è necessaria un'impostazione `api-version` con data.
Consulta [ciclo di vita dell'API v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

## Risoluzione dei problemi

### Variabili di ambiente non caricate

**Sintomi:**
- Gli script usano modelli errati
- Errori di connessione
- Le variabili non vengono riconosciute

**Soluzioni:**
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

### Problemi di connessione al servizio

**Sintomi:**
- Errori «Connessione rifiutata»
- «Servizio non disponibile»
- Errori di timeout

**Soluzioni:**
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

### Modello non trovato

**Sintomi:**
- Errori «Modello non trovato»
- «Alias non riconosciuto»

**Soluzioni:**
```bash
# 1. List available models
foundry model list

# 2. Load required model
foundry run phi-4-mini

# 3. Update .env with available model
FOUNDRY_LOCAL_ALIAS=<available-model>
```

### Errori di importazione

**Sintomi:**
- Errori «Modulo non trovato»

**Soluzioni:**

```bash
# 1. Activate virtual environment
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# 2. Install dependencies
pip install -r requirements.txt
```

## Verifica della configurazione

### Verificare il caricamento delle variabili di ambiente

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

### Testare la connessione a Foundry Local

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

## Procedure consigliate per la sicurezza

### 1. Non eseguire mai il commit di segreti

```bash
# .gitignore should include:
.env
.env.local
*.key
```

### 2. Usare file .env separati

```bash
.env              # Default configuration
.env.local        # Local overrides (gitignored)
.env.production   # Production config (secure storage)
```

### 3. Ruotare le chiavi API

```bash
# For Azure OpenAI or other cloud services
# Regularly rotate keys and update .env
```

### 4. Usare configurazioni specifiche per l'ambiente

```bash
# Connect to an existing development service
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1

# Or bind the local SDK web service to a custom port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Production (use secrets management)
FOUNDRY_LOCAL_ENDPOINT=${PROD_FOUNDRY_ENDPOINT}
```

## Documentazione dell'SDK

- **Repository principale**: https://github.com/microsoft/Foundry-Local
- **SDK Python**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Documentazione API**: Consultare il repository dell'SDK per le informazioni più aggiornate

## Risorse aggiuntive

- `QUICK_START.md` - Guida introduttiva
- `Workshop/samples/*/README.md` - Guide specifiche per gli esempi

---

**Ultimo aggiornamento**: 2025-01-08  
**Versione**: 2.0  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->