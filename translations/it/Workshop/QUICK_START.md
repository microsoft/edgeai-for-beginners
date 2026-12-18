# Guida rapida a Workshop

## Prerequisiti

### 1. Installa Foundry Local

Segui la guida ufficiale all'installazione:
https://github.com/microsoft/Foundry-Local

```bash
# Start Foundry Local service
foundry server start

# Load a small CPU-capable model
foundry run qwen3-0.6b

# Verify service is running
foundry server status
```

### 2. Installa le dipendenze Python

Dalla directory Workshop:

```bash
# Create virtual environment (recommended)
python -m venv .venv

# Activate virtual environment
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# Install requirements
pip install -r requirements.txt
```

## Esecuzione degli esempi di Workshop

### Sessione 01: chat di base

```bash
cd Workshop/samples
python -m session01.chat_bootstrap "What are the benefits of local AI?"
```

**Variabili d'ambiente:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
```

### Sessione 02: pipeline RAG

```bash
cd Workshop/samples
python -m session02.rag_pipeline
```

**Variabili d'ambiente:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set RAG_QUESTION="Why use RAG with local inference?"
set EMBED_MODEL=sentence-transformers/all-MiniLM-L6-v2
```

### Sessione 02: valutazione RAG (Ragas)

```bash
cd Workshop/samples
python -m session02.rag_eval_ragas
```

**Nota**: Richiede l'installazione di dipendenze aggiuntive tramite `requirements.txt`

### Sessione 03: benchmarking

```bash
cd Workshop/samples
python -m session03.benchmark_oss_models
```

**Variabili d'ambiente:**
```bash
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=5
set BENCH_PROMPT="Explain RAG briefly"
set BENCH_STREAM=1
```

**Output**: JSON con metriche di latenza, throughput e primo token

### Sessione 04: confronto tra modelli

```bash
cd Workshop/samples
python -m session04.model_compare
```

**Variabili d'ambiente:**
```bash
set SLM_ALIAS=qwen3-0.6b
set LLM_ALIAS=qwen2.5-7b
set COMPARE_PROMPT="List 5 benefits of local AI inference"
```

### Sessione 05: orchestrazione multi-agente

```bash
cd Workshop/samples
python -m session05.agents_orchestrator
```

**Variabili d'ambiente:**
```bash
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=qwen3-0.6b
set AGENT_QUESTION="Explain why edge AI matters for compliance"
```

### Sessione 06: router dei modelli

```bash
cd Workshop/samples
python -m session06.models_router
```

**Verifica la logica di instradamento** con più intenti (codice, riepilogo, classificazione)

### Sessione 06: pipeline

```bash
python -m session06.models_pipeline
```

**Pipeline complessa a più passaggi** con pianificazione, esecuzione e perfezionamento

## Script

### Esporta il report di benchmark

```bash
cd Workshop/scripts
python export_benchmark_markdown.py \
    --models "qwen3-0.6b,qwen2.5-0.5b" \
    --prompt "Explain RAG briefly" \
    --rounds 3 \
    --output benchmark_report.md
```

**Output**: Tabella Markdown + metriche JSON

### CLI per il controllo dei pattern Markdown

```bash
python lint_markdown_cli.py --verbose
```

**Scopo**: Rileva i pattern CLI deprecati nella documentazione

## Test

### Test di verifica rapida

```bash
cd Workshop
python -m tests.smoke
```

**Test**: Funzionalità di base degli esempi principali

## Risoluzione dei problemi

### Servizio non in esecuzione

```bash
# Check status
foundry server status

# Start if not running
foundry server start

# Load a model
foundry run phi-4-mini
```

### Errori di importazione dei moduli

```bash
# Ensure virtual environment is activated
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# Reinstall dependencies
pip install -r requirements.txt
```

### Errori di connessione

```bash
# Check endpoint
foundry server status

# Set explicit endpoint if needed
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>
```

### Modello non trovato

```bash
# List available models
foundry model list

# Download and run a model
foundry run phi-4-mini
```

## Riferimento alle variabili d'ambiente

### Configurazione principale
| Variabile | Predefinito | Descrizione |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | Variabile | Alias del modello da utilizzare |
| `FOUNDRY_LOCAL_ENDPOINT` | (vuoto) | Connessione a un servizio compatibile con OpenAI esistente |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | URL di bind facoltativo del servizio SDK locale |
| `SHOW_USAGE` | `0` | Mostra le statistiche sull'utilizzo dei token |
| `RETRY_ON_FAIL` | `1` | Abilita la logica di ripetizione dei tentativi |
| `RETRY_BACKOFF` | `1.0` | Ritardo iniziale tra i tentativi (secondi) |

### Specifiche della sessione
| Variabile | Predefinito | Descrizione |
|----------|---------|-------------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | Modello di embedding |
| `RAG_QUESTION` | Vedi l'esempio | Domanda di test RAG |
| `BENCH_MODELS` | Variabile | Modelli separati da virgole |
| `BENCH_ROUNDS` | `3` | Iterazioni del benchmark |
| `BENCH_PROMPT` | Vedi l'esempio | Prompt del benchmark |
| `BENCH_STREAM` | `0` | Misura la latenza del primo token |
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | Modello dell'agente principale |
| `AGENT_MODEL_EDITOR` | Principale | Modello dell'agente editor |
| `SLM_ALIAS` | `qwen3-0.6b` | Modello linguistico di piccole dimensioni |
| `LLM_ALIAS` | `qwen2.5-7b` | Modello linguistico di grandi dimensioni |
| `COMPARE_PROMPT` | Vedi l'esempio | Prompt di confronto |

## Modelli consigliati

### Sviluppo e test
- **qwen3-0.6b** - Punto di partenza leggero, utilizzabile con CPU
- **phi-4-mini** - Equilibrio tra qualità e velocità
- **qwen2.5-0.5b** - Molto veloce per la classificazione
- **qwen3-1.7b** - Opzione Qwen 3 più grande

### Scenari di produzione
- **phi-4-mini** - Uso generale
- **qwen2.5-coder-0.5b** - Generazione di codice
- **qwen2.5-7b** - Risposte di alta qualità

## Documentazione SDK

- **Foundry Local**: https://github.com/microsoft/Foundry-Local
- **SDK Python**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python

## Assistenza

1. Controlla lo stato del servizio: `foundry server status`
2. Visualizza i log: controlla i log del servizio Foundry Local
3. Consulta la documentazione dell'SDK: https://github.com/microsoft/Foundry-Local
4. Esamina il codice di esempio: tutti gli esempi includono docstring dettagliate

## Passaggi successivi

1. Completa tutte le sessioni del workshop in ordine
2. Prova modelli diversi
3. Modifica gli esempi per i tuoi casi d'uso

---

**Ultimo aggiornamento**: 2025-01-08  
**Versione del workshop**: Ultima  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->