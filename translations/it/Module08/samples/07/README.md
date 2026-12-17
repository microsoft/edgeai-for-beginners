# Esempio di Foundry Local come API

Questo esempio usa l'SDK Python v2 di Foundry Local per caricare i modelli del catalogo e avviare il servizio HTTP opzionale, quindi mostra modelli di integrazione HTTP diretta.

## Panoramica

Basato sui modelli ufficiali di Foundry Local di Microsoft, questo esempio offre:
- Integrazione diretta con l'API REST tramite FoundryLocalManager
- Implementazione di un client HTTP personalizzato
- Gestione dei modelli e monitoraggio dello stato
- Gestione delle risposte in streaming e non in streaming
- Gestione degli errori e logica di ripetizione dei tentativi pronte per la produzione

## Prerequisiti

1. **Installazione di Foundry Local**
   ```powershell
   # Install from GitHub releases
   winget install Microsoft.FoundryLocal
   ```

2. **Dipendenze Python**
   ```bash
   pip install foundry-local-sdk==2.5.0 requests aiohttp
   ```
   Usa Python 3.11–3.13 con i requisiti condivisi di Module08.

## Architettura

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Your App      │───▶│  REST API Client │───▶│  Foundry Local  │
│                 │    │                  │    │   Service       │
│ - Custom Logic  │    │ - HTTP Requests  │    │ - Model Loading │
│ - Business Rules│    │ - Authentication │    │ - Inference     │
│ - Data Pipeline │    │ - Error Handling │    │ - Health Check  │
└─────────────────┘    └──────────────────┘    └─────────────────┘
```

## Funzionalità principali

### 1. **Integrazione HTTP diretta**
- Chiamate REST pure, senza dipendenze dall'SDK
- Autenticazione e intestazioni personalizzate
- Controllo completo sulle richieste/gestione delle risposte

### 2. **Gestione dei modelli**
- Caricamento e scaricamento dinamico dei modelli
- Monitoraggio dello stato e controlli di stato
- Raccolta delle metriche delle prestazioni

### 3. **Modelli per la produzione**
- Meccanismi di ripetizione con backoff esponenziale
- Interruttore automatico per la tolleranza agli errori
- Registrazione e monitoraggio completi

### 4. **Gestione flessibile delle risposte**
- Risposte in streaming per applicazioni in tempo reale
- Elaborazione in batch per scenari ad alto throughput
- Analisi e convalida personalizzate delle risposte

## Esempi d'uso

### Integrazione API di base
```python
from api_client import CompletionRequest, FoundryAPIClient, ResponseStatus

async with FoundryAPIClient(model_alias="qwen3-0.6b") as client:
    response = await client.complete(
        CompletionRequest(prompt="Explain quantum computing", max_tokens=500)
    )
    if response.status != ResponseStatus.SUCCESS:
        raise RuntimeError(response.error_message)
    print(response.content)
```

### Integrazione dello streaming
```python
# Stream responses for real-time applications
async with FoundryAPIClient(model_alias="qwen3-0.6b") as client:
    async for chunk in client.stream_complete(
        CompletionRequest(prompt="Write a story about AI", stream=True)
    ):
        if chunk.status != ResponseStatus.SUCCESS:
            raise RuntimeError(chunk.error_message)
        print(chunk.content, end="", flush=True)
```

### Monitoraggio dello stato
```python
# Check service health
health = await client.health_check()
print(f"Service Status: {health.status}")
print(f"Active Models: {health.loaded_models}")
print(f"Memory Usage: {health.memory_usage}")
```

## Struttura dei file

```
07/
├── README.md              # This documentation
├── requirements.txt       # Python dependencies
├── api_client.py         # Core API client implementation
├── health_monitor.py     # Health checking and monitoring
├── examples/
│   ├── basic_usage.py    # Simple API integration example
│   ├── streaming.py      # Streaming response example
│   ├── batch_processing.py # Batch processing example
│   └── production.py     # Production-ready implementation
└── tests/
    ├── test_api_client.py    # Unit tests for API client
    └── test_integration.py   # Integration tests
```

## Integrazione con Microsoft Foundry Local

Questo esempio segue il modello dell'SDK Python Foundry Local v2.5.0:

1. **Integrazione con l'SDK**: Inizializza `Configuration` e utilizza il `FoundryLocalManager` singleton
2. **Endpoint REST**: Chiamate dirette a `/v1/chat/completions` e ad altri endpoint
3. **Autenticazione**: Usa il valore della chiave API del servizio locale `none`
4. **Gestione dei modelli**: Ricerca nel catalogo, download, caricamento e scaricamento tramite handle dei modelli
5. **Gestione degli errori**: Codici di errore e risposte consigliati da Microsoft

## Per iniziare

1. **Installa le dipendenze**
   ```bash
   pip install -r requirements.txt
   ```

2. **Esegui l'esempio di base**
   ```bash
   python examples/basic_usage.py
   ```

3. **Prova lo streaming**
   ```bash
   python examples/streaming.py
   ```

4. **Configurazione per la produzione**
   ```bash
   python examples/production.py
   ```

## Configurazione

Variabili d'ambiente per la personalizzazione:
- `FOUNDRY_MODEL`: Modello predefinito da usare (predefinito: "qwen3-0.6b")
- `FOUNDRY_TIMEOUT`: Timeout della richiesta in secondi (predefinito: 30)
- `FOUNDRY_RETRIES`: Numero di tentativi di ripetizione (predefinito: 3)
- `FOUNDRY_LOG_LEVEL`: Livello di registrazione (predefinito: "INFO")

## Procedure consigliate

1. **Gestione delle connessioni**: Riutilizza le connessioni HTTP per ottenere prestazioni migliori
2. **Gestione degli errori**: Implementa una logica adeguata per ripetere i tentativi con backoff esponenziale
3. **Monitoraggio delle risorse**: Monitora l'utilizzo della memoria e le prestazioni dei modelli
4. **Sicurezza**: Usa un'autenticazione adeguata anche per i servizi locali
5. **Test**: Includi test unitari e di integrazione

## Risoluzione dei problemi

### Problemi comuni

**Il servizio non risponde**
```bash
# The sample starts the optional service and reads its URL from manager.urls.
```

**Problemi di caricamento del modello**
```bash
# Inspect aliases with manager.catalog.list_models(); the sample downloads the selected alias.
```

**Errori di connessione**
- Verifica che l'alias del modello selezionato esista nel catalogo dell'SDK
- Controlla le impostazioni del firewall
- Assicurati che le intestazioni di autenticazione siano corrette

## Ottimizzazione delle prestazioni

1. **Pooling delle connessioni**: Usa oggetti sessione per più richieste
2. **Operazioni asincrone**: Sfrutta asyncio per le richieste simultanee
3. **Memorizzazione nella cache**: Memorizza nella cache le risposte del modello, quando opportuno
4. **Monitoraggio**: Monitora i tempi di risposta e regola i timeout

## Risultati di apprendimento

Al termine di questo esempio, avrai compreso:
- Integrazione diretta con l'API REST di Foundry Local
- Modelli di implementazione di client HTTP personalizzati
- Gestione degli errori e monitoraggio pronti per la produzione
- Architettura del servizio Microsoft Foundry Local
- Tecniche di ottimizzazione delle prestazioni per i servizi di IA locali

## Passaggi successivi

- Esplora l'esempio 08: applicazione di chat per Windows 11
- Prova l'esempio 09: orchestrazione multi-agente
- Scopri l'esempio 10: integrazione di Foundry Local come strumenti

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->