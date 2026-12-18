# Sessione 1: Primi passi con Foundry Local

## Abstract

Impara a installare, configurare ed eseguire i tuoi primi modelli di IA con Microsoft Foundry Local. Questa sessione pratica offre un'introduzione passo passo all'inferenza locale, dall'installazione alla creazione della prima applicazione di chat con modelli come Phi-4, Qwen e DeepSeek.

**Stato della versione:** Foundry Local è un prodotto GA, ma l'attuale pacchetto Python SDK
è classificato come Alpha su PyPI e la CLI è in anteprima. Questo workshop
utilizza per gli esempi il pacchetto SDK attualmente disponibile; controlla lo [stato del pacchetto](https://pypi.org/project/foundry-local-sdk/)
e [ciclo di vita della CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
prima di usare queste interfacce in produzione.

## Obiettivi di apprendimento

Al termine di questa sessione, sarai in grado di:

- **Installare e configurare**: Configurare Foundry Local verificando correttamente l'installazione
- **Padroneggiare le operazioni della CLI**: Usare la CLI di Foundry Local per la gestione e la distribuzione dei modelli
- **Eseguire il primo modello**: Distribuire correttamente e interagire con un modello di IA locale
- **Creare un'app di chat**: Creare una semplice applicazione di chat usando Python SDK di Foundry Local
- **Comprendere l'IA locale**: Comprendere i fondamenti dell'inferenza locale e della gestione dei modelli

## Prerequisiti

### Requisiti di sistema

- **Windows**: Windows 11 (22H2 o versione successiva) OPPURE **macOS**: macOS 11+ (supporto limitato)
- **RAM**: 8 GB minimo, consigliati almeno 16 GB
- **Archiviazione**: Almeno 10 GB di spazio libero per i modelli
- **Python**: Versione 3.11 o successiva installata
- **Accesso amministratore**: Privilegi di amministratore per l'installazione

### Ambiente di sviluppo

- Visual Studio Code con l'estensione Python (consigliato)
- Accesso alla riga di comando (PowerShell su Windows, Terminale su macOS)
- Git per clonare i repository (facoltativo)

## Programma del workshop (30 minuti)

### Passaggio 1: installare Foundry Local (5 minuti)

#### Installazione su Windows

Installa Foundry Local usando il gestore di pacchetti di Windows:

```powershell
# Install via winget (recommended)
winget install Microsoft.FoundryLocal
```

In alternativa: scaricalo direttamente da [Microsoft Learn](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)

#### Installazione su macOS (Supporto limitato)

> [!NOTE]
> Il supporto per macOS è attualmente in anteprima. Consulta la documentazione ufficiale per conoscere la disponibilità più recente.

Se disponibile, installalo con Homebrew:

```bash
# If Homebrew formula is available
brew update
brew install foundry-local

# Or manual download (check official docs for latest)
curl -L -o foundry-local.tar.gz "https://download.microsoft.com/foundry-local/latest/macos/foundry-local.tar.gz"
tar -xzf foundry-local.tar.gz
sudo ./install.sh
```

**Alternativa per gli utenti macOS:**
- Usa una macchina virtuale con Windows 11 (Parallels/UTM) e segui i passaggi per Windows
- Esegui tramite container, se disponibile, e configura `FOUNDRY_LOCAL_ENDPOINT`

### Passaggio 2: verificare l'installazione (3 minuti)

Dopo l'installazione, riavvia il terminale e verifica che Foundry Local funzioni:

```powershell
# Check if Foundry Local is installed correctly
foundry --version

# View available commands
foundry --help
```

L'output previsto dovrebbe mostrare le informazioni sulla versione e i comandi disponibili.

### Passaggio 3: configurare l'ambiente Python (5 minuti)

Crea un ambiente Python dedicato per questo workshop:

**Windows:**
```powershell
# Create virtual environment
py -m venv .venv

# Activate environment
.\.venv\Scripts\Activate.ps1

# Upgrade pip and install dependencies
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

**macOS/Linux:**
```bash
# Create virtual environment
python3 -m venv .venv

# Activate environment
source .venv/bin/activate

# Upgrade pip and install dependencies
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### Passaggio 4: eseguire il primo modello (7 minuti)

Ora eseguiamo il nostro primo modello di IA in locale!

#### Inizia con Phi-4 Mini (Primo modello consigliato)

```powershell
# Download and start qwen3-0.6b (small CPU model)
foundry run qwen3-0.6b

# Test the model with a simple prompt
foundry complete qwen3-0.6b "Hello, introduce yourself in one sentence"
```

> [!TIP]
> Questo comando scarica il modello (la prima volta) e avvia automaticamente il servizio Foundry Local.

#### Controlla cosa è in esecuzione

```powershell
# List available models (shows downloaded models)
foundry model list

# Check service status
foundry server status

# See what models are cached locally
foundry cache list
```

#### Prova modelli diversi

Dopo aver verificato che phi-4-mini funzioni, prova altri modelli:

```powershell
# Larger model with better capabilities
foundry complete gpt-oss-20b "Explain edge AI in simple terms"

# Fast, efficient model
foundry complete qwen2.5-0.5b "What are the benefits of local AI inference?"
```

### Passaggio 5: creare la prima applicazione di chat (10 minuti)

Ora creiamo un'applicazione Python che usa i modelli appena avviati.

#### Crea lo script di chat

Crea un nuovo file chiamato `my_first_chat.py` (oppure usa l'esempio fornito):

```python
#!/usr/bin/env python3
"""
My First Foundry Local Chat Application
Using the Foundry Local SDK 2.5.0 Python API
"""

import os
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

def main():
    # Get model alias from environment or use default
    alias = os.getenv("FOUNDRY_LOCAL_ALIAS", "qwen3-0.6b")

    try:
        # Configure and initialize the SDK singleton with its optional web service.
        config = Configuration(
            app_name="edgeai-for-beginners-workshop",
            web=Configuration.WebService(urls="http://127.0.0.1:0"),
        )
        FoundryLocalManager.initialize(config)
        manager = FoundryLocalManager.instance

        # Resolve, download, and load the requested catalog model.
        model = manager.catalog.get_model(alias)
        if model is None:
            raise ValueError(f"Model {alias!r} was not found in the catalog")
        model.download()
        model.load()
        model_id = model.id

        # Start the optional service before reading its bound endpoint.
        manager.start_web_service()
        endpoint = f"{manager.urls[0].rstrip('/')}/v1"
        client = OpenAI(base_url=endpoint, api_key="none")

        print("🤖 Welcome to your first local AI chat!")
        print(f"🤖 Using model: {alias} -> {model_id}")
        print(f"🌐 Endpoint: {endpoint}")
        print("�💡 Type 'quit' to exit\n")

    except Exception as e:
        print(f"❌ Failed to initialize Foundry Local: {e}")
        print("💡 Make sure Foundry Local is installed: foundry --version")
        return

    while True:
        # Get user input
        user_message = input("You: ").strip()

        if user_message.lower() in ['quit', 'exit', 'bye']:
            print("👋 Goodbye!")
            break

        if not user_message:
            continue

        try:
            # Send message to local AI model
            response = client.chat.completions.create(
                model=model_id,
                messages=[
                    {"role": "system", "content": "You are a helpful AI assistant running locally."},
                    {"role": "user", "content": user_message}
                ],
                max_tokens=200,
                temperature=0.7
            )

            # Display the response
            ai_response = response.choices[0].message.content
            print(f"🤖 AI: {ai_response}\n")

        except Exception as e:
            print(f"❌ Error: {e}")
            print("💡 Check service status: foundry server status\n")

if __name__ == "__main__":
    main()
```

> [!TIP]
> **Esempi correlati**: Per un uso più avanzato, consulta:
>
> - **Esempio Python**: `Workshop/samples/session01/chat_bootstrap.py` - Include risposte in streaming e gestione degli errori
> - **Notebook Jupyter**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - Versione interattiva con spiegazioni dettagliate

#### Verifica l'applicazione di chat

```powershell
# The SDK initializes Foundry Local and loads the catalog model.
# Just run your chat application
python my_first_chat.py
```

In alternativa: usa direttamente gli esempi forniti

```powershell
# Try the complete sample with streaming support
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
```

Oppure esplora il notebook interattivo
Apri il notebook del workshop/notebooks/session01_chat_bootstrap.ipynb in VS Code

Prova queste conversazioni di esempio:

- "Che cos'è Microsoft Foundry Local?"
- "Elenca 3 vantaggi dell'esecuzione locale dei modelli di IA"
- "Aiutami a comprendere l'IA edge"

## Risultati raggiunti

Congratulazioni! Hai completato con successo le seguenti attività:

1. ✅ **Installato Foundry Local** e verificato che funzioni
2. ✅ **Avviato il primo modello di IA** (qwen3-0.6b) in locale
3. ✅ **Provato diversi modelli** tramite riga di comando
4. ✅ **Creato un'applicazione di chat** che si connette alla tua IA locale
5. ✅ **Sperimentato l'inferenza IA locale** senza dipendenze dal cloud

## Capire cosa è successo

### Inferenza IA locale

- I tuoi modelli di IA vengono eseguiti interamente sul tuo computer
- Nessun dato viene inviato al cloud
- Le risposte vengono generate localmente usando la CPU/GPU
- La privacy e la sicurezza sono garantite

### Gestione dei modelli

- `foundry run` scarica e avvia i modelli
- **Foundry Local SDK 2.5.0** inizializza il gestore, il servizio Web facoltativo e il modello del catalogo
- I modelli vengono memorizzati nella cache locale per gli utilizzi futuri
- È possibile scaricare più modelli, ma in genere ne viene eseguito uno alla volta
- Il servizio gestisce automaticamente il ciclo di vita dei modelli

### Approcci con SDK e CLI

- **Approccio con CLI**: Gestione manuale dei modelli con `foundry run <model>`
- **Approccio con SDK**: Inizializza `FoundryLocalManager` con `Configuration`, quindi scarica/e carica un modello del catalogo
- **Consiglio**: Usa l'SDK per le applicazioni e la CLI per test ed esplorazione

## Riferimento ai comandi più comuni

### Comandi CLI essenziali

```powershell
# Installation & Setup
foundry --version              # Check installation
foundry --help                 # View all commands

# Model Management
foundry model list             # List available models
foundry run <model>      # Download and start a model
foundry complete <model> "text"  # One-shot prompt
foundry cache list             # Show downloaded models

# Service Management
foundry server status         # Check if service is running
foundry server start          # Start the service manually
foundry server stop           # Stop the service
```

### Modelli consigliati

- **qwen3-0.6b**: Modello iniziale compatto, adatto alla CPU
- **phi-4-mini**: Modello più grande e generico
- **qwen2.5-0.5b**: Inferenza più rapida, uso minimo della memoria
- **gpt-oss-20b**: Risposte di qualità superiore, richiede più risorse
- **qwen2.5-coder-0.5b**: Ottimizzato per la programmazione e le attività di codifica

## Risoluzione dei problemi

### "Comando Foundry non trovato"

**Soluzione:**

```powershell
# Restart your terminal after installation
# Or manually add to PATH (Windows)
$env:PATH += ";C:\Program Files\Microsoft\FoundryLocal"
```

### "Caricamento del modello non riuscito"

**Soluzione:**

```powershell
# Check available system memory
foundry server status

# Try a smaller model first
foundry run qwen3-0.6b

# Check disk space for model downloads
# Models are stored in: %USERPROFILE%\.foundry\models (Windows)
```

### "Connessione rifiutata su localhost"

**Soluzione:**

```powershell
# Check if service is running
foundry server status

# Start service if needed
foundry server start

# Use the URL and port shown by `foundry server status`.
```

## Passaggi successivi

### Azioni immediate successive

1. **Sperimenta** con modelli e prompt diversi
2. **Modifica** la tua applicazione di chat per provare modelli diversi
3. **Crea** prompt personali e prova le risposte
4. **Esplora** Sessione 2: creazione di applicazioni RAG

### Percorso di apprendimento avanzato

1. **Sessione 2**: Crea soluzioni di IA con RAG (Generazione aumentata dal recupero (Retrieval-Augmented Generation))
2. **Sessione 3**: Confronta diversi modelli open source
3. **Sessione 4**: Lavora con modelli all'avanguardia
4. **Sessione 5**: Crea sistemi di IA multi-agente

## Variabili di ambiente (Facoltativo)

Per un uso più avanzato, puoi impostare queste variabili di ambiente:

| Variabile | Scopo | Esempio |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | Modello predefinito da usare | `qwen3-0.6b` |
| `FOUNDRY_LOCAL_ENDPOINT` | Sostituisce l'URL dell'endpoint | `http://localhost:<port>/v1` |

Crea un file `.env` nella directory del progetto:
```
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
```

Sostituisci `<port>` con la porta indicata da `foundry server status`.

## Risorse aggiuntive

### Documentazione

- [Riferimento a Foundry Local Python SDK](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/reference/reference-sdk?pivots=programming-language-python)
- [Guida all'installazione di Foundry Local](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)
- [Catalogo dei modelli](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/models)

### Codice di esempio

- **Esempio Python della sessione 01**: `Workshop/samples/session01/chat_bootstrap.py` - App di chat completa con streaming
- **Notebook della sessione 01**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - Esercitazione interattiva
- [Esempio 01 del modulo 08](../Module08/samples/01/README.md) - Avvio rapido di REST Chat
- [Esempio 02 del modulo 08](../Module08/samples/02/README.md) - Integrazione con OpenAI SDK
- [Esempio 03 del modulo 08](../Module08/samples/03/README.md) - Individuazione e benchmarking dei modelli

### Community

- [Discussioni GitHub di Foundry Local](https://github.com/microsoft/Foundry-Local/discussions)
- [Community Azure AI](https://techcommunity.microsoft.com/category/artificialintelligence)

---

**Durata della sessione**: 30 minuti di attività pratiche + 15 minuti di domande e risposte
**Livello di difficoltà**: Principiante
**Prerequisiti**: Windows 11/macOS 11+, Python 3.11+, accesso amministratore

## Scenario di esempio del workshop

### Contesto reale

**Scenario**: Un team IT aziendale deve valutare l'inferenza IA sul dispositivo per elaborare feedback sensibili dei dipendenti senza inviare dati a servizi esterni.

**Il tuo obiettivo**: Dimostrare che i modelli di IA locali possono fornire risposte di qualità con una latenza inferiore al secondo, mantenendo al contempo la completa riservatezza dei dati.

### Prompt di prova

Usa questi prompt per verificare la configurazione:

```json
[
    "List two benefits of local inference.",
    "Summarize why keeping data on device improves privacy.",
    "Give one trade-off when choosing a small model over a large model."
]
```

### Criteri di successo

- ✅ Tutti i prompt ricevono risposta in meno di 2 secondi
- ✅ Nessun dato lascia il tuo computer locale
- ✅ Le risposte sono pertinenti e utili
- ✅ L'applicazione di chat funziona senza problemi

Questa verifica garantisce che la configurazione di Foundry Local sia pronta per i workshop avanzati delle sessioni 2-6.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->