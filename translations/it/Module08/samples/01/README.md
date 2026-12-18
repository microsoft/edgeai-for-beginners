# Esempio 01: chat rapida tramite OpenAI SDK

Un semplice esempio di chat che mostra come usare OpenAI SDK con Microsoft Foundry Local per l'inferenza AI locale.

## Panoramica

Questo esempio mostra come:
- Usare OpenAI Python SDK con Foundry Local
- Gestire sia le configurazioni di Azure OpenAI sia quelle di Foundry locale
- Implementare una corretta gestione degli errori e strategie di fallback
- Usare FoundryLocalManager per la gestione del servizio

## Prerequisiti

- **Foundry Local**: Installato e disponibile nel PATH
- **Python**: 3.11–3.13 (requisiti condivisi di Module08)
- **Modello**: Un alias del modello disponibile in Foundry Local (predefinito: `qwen3-0.6b`)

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

3. **Scegliere un modello (facoltativo):** impostare `MODEL` su un alias del catalogo Foundry Local. L'SDK lo scarica e lo carica.

## Utilizzo

### Foundry Local (Predefinito)

```cmd
# Using FoundryLocalManager (recommended)
python samples\01\chat_quickstart.py "Explain what Foundry Local is"

# Select another catalog alias
set MODEL=qwen2.5-0.5b
python samples\01\chat_quickstart.py "Write a welcome message"
```

### Azure OpenAI

Il percorso cloud usa l'API v1 di Microsoft Foundry Models, disponibile a livello generale, all'indirizzo
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; non è necessaria un'impostazione della versione API con data.

```cmd
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\01\chat_quickstart.py "Hello from Azure OpenAI"
```

## Funzionalità del codice

### Integrazione con FoundryLocalManager

L'esempio usa l'SDK ufficiale di Foundry Local per una corretta gestione del servizio:

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

# Initialize Foundry Local
FoundryLocalManager.initialize(Configuration(app_name="edgeai-sample-01"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen3-0.6b")
model.download()
model.load()
manager.start_web_service()
client = OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="none")
# After use: client.close(); manager.stop_web_service(); model.unload(); manager.close()
```

### Gestione degli errori

L'esempio segnala gli errori di caricamento del modello e delle richieste. Azure OpenAI resta disponibile quando sono configurati l'endpoint e la chiave.

## Variabili d'ambiente

| Variabile | Descrizione | Predefinito | Obbligatorio |
|----------|-------------|---------|----------|
| `MODEL` | Alias Foundry Local o nome della distribuzione Azure | `qwen3-0.6b` | No |
| `AZURE_OPENAI_ENDPOINT` | Endpoint della risorsa Azure OpenAI, senza `/openai/v1/` | - | Per Azure |
| `AZURE_OPENAI_API_KEY` | Chiave API di Azure OpenAI | - | Per Azure |

## Risoluzione dei problemi

### Problemi comuni

1. **Errore di importazione dell'SDK:** installa i requisiti di Module08 bloccati a una versione specifica.

2. **Connessione rifiutata:**
   - Verifica che l'alias selezionato sia disponibile nel catalogo e che il runtime locale sia installato.

3. **Modello non trovato:**
   - Elenca i modelli disponibili: `foundry model ls`
   - Verifica l'alias con `manager.catalog.list_models()` e riprova a scaricarlo.

### Verifica

```cmd
# The SDK starts the optional HTTP service and discovers its URL.
```

## Riferimenti

- [Documentazione di Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [OpenAI Python SDK](https://github.com/openai/openai-python)
- [GitHub di Foundry Local](https://github.com/microsoft/Foundry-Local)
- [Riferimento API compatibile con OpenAI](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->