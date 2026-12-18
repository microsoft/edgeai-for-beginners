# Esempio 02: integrazione con OpenAI SDK

Mostra l'integrazione avanzata con OpenAI Python SDK, supportando sia Microsoft Foundry Local sia Azure OpenAI, con risposte in streaming e una gestione appropriata degli errori.

## Panoramica

Questo esempio illustra:
- Passaggio fluido tra Foundry Local e Azure OpenAI
- Completamenti chat in streaming per una migliore esperienza utente
- Uso corretto dell'SDK FoundryLocalManager
- Gestione robusta degli errori e meccanismi di fallback
- Modelli di codice pronti per la produzione

Il percorso cloud di Azure usa l'API GA Microsoft Foundry Models v1. Impostare l'
endpoint della risorsa senza un percorso; l'esempio aggiunge `/openai/v1/` e non
richiede un'impostazione `api-version` Prerequisiti

## Prerequisiti

- **Foundry Local**: Installato (l'SDK carica il modello selezionato e può avviare il servizio HTTP facoltativo)
- **Python**: 3.11–3.13 con i requisiti condivisi di Module08 e OpenAI SDK
- **Azure OpenAI**: Endpoint e chiave API validi (per l'inferenza cloud)

## Installazione

1. **Configurare l'ambiente Python:**
   ```cmd
   cd Module08
   py -m venv .venv
   .venv\Scripts\activate
   ```

2. **Installare le dipendenze:**
   ```cmd
   pip install -r requirements.txt
   ```

3. **Scegliere un modello locale (facoltativo):** impostare `MODEL` su un alias del catalogo; il valore predefinito è `qwen3-0.6b`.

L'esempio di streaming avvisa quando il modello non restituisce testo visibile o raggiunge il limite di
output. Una risposta HTTP di successo non significa sempre che la risposta sia completa.
Con il modello predefinito Foundry Local Qwen3, la guida rapida aggiunge l'opzione documentata
`/no_think` e usa almeno 512 token di output, così la breve demo ha spazio sufficiente
per mostrare testo visibile. Gli altri provider e alias di modello mantengono le impostazioni esistenti.

## Scenari d'uso

### Foundry Local (Predefinito)

**Opzione 1: uso di FoundryLocalManager (Consigliato)**
```cmd
# Automatic service discovery and model management
set MODEL=qwen3-0.6b
python samples\02\sdk_quickstart.py
```

### Azure OpenAI

```cmd
# Azure OpenAI configuration
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\02\sdk_quickstart.py
```

## Architettura del codice

### Modello factory per i client

L'esempio usa un modello factory per creare i client appropriati:

```python
def create_foundry_client():
    """Load a local model and create its OpenAI-compatible client."""
    alias = os.environ.get("MODEL", "qwen3-0.6b")
    FoundryLocalManager.initialize(Configuration(app_name="edgeai-sample-02"))
    manager = FoundryLocalManager.instance
    model = manager.catalog.get_model(alias)
    model.download()
    model.load()
    manager.start_web_service()
    client = OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="none")
    return client, model.id, manager, model

# After local use: client.close(); manager.stop_web_service(); model.unload(); manager.close()

def create_azure_client():
    """Create Azure OpenAI client."""
    client = OpenAI(
        base_url=f"{endpoint.rstrip('/')}/openai/v1/",
        api_key=api_key
    )
    return client, model
```

### Risposte in streaming

L'esempio mostra lo streaming per generare risposte in tempo reale:

```python
stream = client.chat.completions.create(
    model=model,
    messages=[{"role": "user", "content": prompt}],
    stream=True
)

for chunk in stream:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
```

## Variabili d'ambiente

### Configurazione di Foundry Local

| Variabile | Descrizione | Predefinito | Obbligatorio |
|----------|-------------|---------|----------|
| `MODEL` | Alias di Foundry Local o nome della distribuzione Azure | `qwen3-0.6b` | No |

### Configurazione di Azure OpenAI

| Variabile | Descrizione | Predefinito | Obbligatorio |
|----------|-------------|---------|----------|
| `AZURE_OPENAI_ENDPOINT` | Endpoint della risorsa Azure OpenAI | - | Sì |
| `AZURE_OPENAI_API_KEY` | Chiave API di Azure OpenAI | - | Sì |
| `MODEL` | Nome della distribuzione Azure | `your-deployment-name` | Sì |

## Funzionalità avanzate

### Rilevamento automatico del servizio

L'esempio rileva automaticamente il servizio appropriato in base alle variabili d'ambiente:

1. **Modalità Azure**: Se `AZURE_OPENAI_ENDPOINT` e `AZURE_OPENAI_API_KEY` sono impostati
2. **Foundry Local**: Usato per impostazione predefinita quando non sono configurate credenziali Azure

### Gestione degli errori

- Messaggi di errore chiari per la risoluzione dei problemi
- Messaggi di errore chiari per la risoluzione dei problemi
- Gestione appropriata delle eccezioni per i problemi di rete
- Convalida delle variabili d'ambiente obbligatorie

## Considerazioni sulle prestazioni

### Compromessi tra locale e cloud

**Vantaggi di Foundry Local:**
- ✅ Nessun costo API
- ✅ Privacy dei dati (nessun dato lascia il dispositivo)
- ✅ Bassa latenza per i modelli supportati
- ✅ Funziona offline

**Vantaggi di Azure OpenAI:**
- ✅ Accesso ai più recenti modelli di grandi dimensioni
- ✅ Throughput più elevato
- ✅ Nessuna necessità di risorse di calcolo locali
- ✅ SLA di livello aziendale

## Risoluzione dei problemi

### Problemi comuni

1. **Errore di importazione dell'SDK:**
   ```cmd
   pip install foundry-local-sdk
   ```

2. **Errori di autenticazione Azure:**
   ```cmd
   # Verify your endpoint format
   echo %AZURE_OPENAI_ENDPOINT%
   # Should be: https://your-resource.openai.azure.com
   ```

3. **Modello non disponibile:**
   ```cmd
   # For Azure OpenAI
   # Check your deployment name in Azure Portal
   ```

### Controlli di integrità

```cmd
# Foundry Local starts its optional HTTP service through the Python SDK.

# Azure OpenAI
curl -H "api-key: %AZURE_OPENAI_API_KEY%" "%AZURE_OPENAI_ENDPOINT%/openai/v1/models"
```

## Passaggi successivi

- **Esempio 03**: Rilevamento e benchmarking dei modelli
- **Esempio 04**: Creazione di un'applicazione RAG con Chainlit
- **Esempio 05**: Orchestrazione multi-agente
- **Esempio 06**: Instradamento dei modelli come strumenti

## Riferimenti

- [Documentazione di Azure OpenAI](https://learn.microsoft.com/azure/ai-services/openai/)
- [Ciclo di vita dell'API Microsoft Foundry Models v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [Riferimento di Foundry Local SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [Documentazione di OpenAI Python SDK](https://github.com/openai/openai-python)
- [Guida ai completamenti in streaming](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->