# AGENTS.md

> **Guida per gli sviluppatori che contribuiscono a EdgeAI for Beginners**
> 
> Questo documento fornisce informazioni complete per sviluppatori, agenti IA e collaboratori che lavorano a questo repository. Illustra la configurazione, i flussi di lavoro di sviluppo, i test e le best practice.
> 
> **Ultimo aggiornamento**: 12 dicembre 2026 | **Versione del documento**: 3.1

## Indice

- [Panoramica del progetto](#project-overview)
- [Struttura del repository](#repository-structure)
- [Prerequisiti](#prerequisites)
- [Comandi di configurazione](#setup-commands)
- [Flusso di lavoro di sviluppo](#development-workflow)
- [Istruzioni per i test](#testing-instructions)
- [Linee guida per lo stile del codice](#code-style-guidelines)
- [Linee guida per le pull request](#pull-request-guidelines)
- [Sistema di traduzione](#translation-system)
- [Integrazione con Foundry Local](#foundry-local-integration)
- [Compilazione e distribuzione](#build-and-deployment)
- [Problemi comuni e risoluzione dei problemi](#common-issues-and-troubleshooting)
- [Risorse aggiuntive](#additional-resources)
- [Note specifiche del progetto](#project-specific-notes)
- [Come ottenere assistenza](#getting-help)

## Panoramica del progetto

EdgeAI for Beginners è un repository didattico completo che insegna lo sviluppo di Edge AI con Small Language Models (SLM). Il corso tratta i fondamenti di EdgeAI, la distribuzione dei modelli, le tecniche di ottimizzazione e implementazioni pronte per la produzione, utilizzando Microsoft Foundry Local e diversi framework di IA.

**Tecnologie principali:**
- Python 3.8+ per gli esempi generali; Python 3.11+ per gli esempi con Foundry Local SDK
- .NET C# (IA/Esempi ML)
- JavaScript/Node.js con Electron (per applicazioni desktop)
- Microsoft Foundry Local SDK
- Microsoft Windows ML 
- VSCode AI Toolkit
- OpenAI SDK
- Framework di IA: LangChain, Semantic Kernel, Chainlit
- Ottimizzazione dei modelli: Llama.cpp, Microsoft Olive, OpenVINO, Apple MLX

**Tipo di repository:** Repository di contenuti didattici con 8 moduli e 10 applicazioni di esempio complete

**Architettura:** Percorso di apprendimento modulare con esempi pratici che mostrano i modelli di distribuzione dell'IA edge

## Struttura del repository

```
edgeai-for-beginners/
├── introduction.md          # Course introduction and overview
├── Module01-07/            # Core educational modules (Markdown)
├── Module08/               # Foundry Local toolkit with 10 samples
│   ├── samples/01-06/     # Foundation samples (Python)
│   ├── samples/07/        # API client (Python)
│   ├── samples/08/        # Windows 11 chat app (Electron)
│   └── samples/09-10/     # Advanced multi-agent systems (Python)
├── Workshop/               # Hands-on workshop materials
│   ├── samples/           # Workshop Python samples with utilities
│   │   ├── session01/     # Chat bootstrap samples
│   │   ├── session02-06/  # Progressive workshop sessions
│   │   └── util/          # Workshop utility modules
│   ├── notebooks/         # Jupyter notebook tutorials
│   └── scripts/           # Validation and testing tools
├── translations/          # Multi-language translations (50+ languages)
├── translated_images/     # Localized images
└── imgs/                  # Course images and assets
```

## Prerequisiti

### Strumenti necessari

- **Python 3.11+** - Per gli esempi con Foundry Local SDK 2.5.0; gli altri esempi potrebbero avere requisiti specifici
- **Node.js 16+** - Per l'applicazione di esempio Electron
- **Git** - Per il controllo delle versioni
- **Microsoft Foundry Local** - Per eseguire modelli di IA in locale

### Strumenti consigliati

- **Visual Studio Code** - Con le estensioni Python, Jupyter e Pylance
- **Windows Terminal** - Per un'esperienza migliore con la riga di comando (utenti Windows)
- **Docker** - Per lo sviluppo in container (facoltativo)

### Requisiti di sistema

- **RAM**: Minimo 8 GB; consigliati 16 GB o più per scenari con più modelli
- **Spazio di archiviazione**: Oltre 10 GB di spazio libero per modelli e dipendenze
- **Sistema operativo**: Windows 10/11, macOS 11+ o Linux (Ubuntu 20.04+)
- **Hardware**: CPU con supporto AVX2; GPU (CUDA, Qualcomm NPU) facoltativi ma consigliati

### Prerequisiti di conoscenza

- Conoscenze di base della programmazione Python
- Familiarità con le interfacce della riga di comando
- Conoscenza dei concetti di IA/e ML (per lo sviluppo degli esempi)
- Flussi di lavoro Git e procedure per le pull request

## Comandi di configurazione

### Configurazione del repository

```bash
# Clone the repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners

# No build step required - this is primarily an educational content repository
```

### Configurazione degli esempi Python (Esempi Module08 e Workshop)

```bash
# Create and activate virtual environment
python -m venv .venv
# On Windows
.venv\Scripts\activate
# On macOS/Linux
source .venv/bin/activate

# Install Foundry Local SDK and dependencies
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"

# Install additional dependencies for Module08 samples
cd Module08
pip install -r requirements.txt

# Install Workshop dependencies
cd ../Workshop
pip install -r requirements.txt
```

### Configurazione degli esempi Node.js (Esempio 08 - App di chat per Windows)

```bash
cd Module08/samples/08
npm install

# Start in development mode
npm run dev

# Build for production
npm run build

# Create installer
npm run dist
```

### Configurazione di Foundry Local

Foundry Local è necessario per eseguire gli esempi. Scaricarlo e installarlo dal repository ufficiale:

**Installazione:**
- **Windows**: `winget install Microsoft.FoundryLocal`
- **macOS**: `brew tap microsoft/foundrylocal && brew install foundrylocal`
- **Manuale**: Scaricare dalla [pagina delle versioni](https://github.com/microsoft/Foundry-Local/releases)

**Avvio rapido:**
```bash
# Run a small model in the current Foundry Local catalog
foundry run qwen3-0.6b

# List available models
foundry model list

# Check service status
foundry server status
```

**Nota**: Foundry Local seleziona automaticamente la variante del modello più adatta all'hardware in uso (GPU CUDA, Qualcomm NPU o CPU).

### Stato GA e indicazioni sull'API

- Microsoft ha annunciato la disponibilità generale di Foundry Local, ma non dare per scontato che tutti gli SDK o gli strumenti abbiano lo stesso ciclo di vita. Al 2026-12-13, l'ultima versione del pacchetto Python, `foundry-local-sdk` 2.5.0, è classificata come Alpha su PyPI; anche la versione precedente, 1.2.4, è classificata come Alpha. Per questi esempi usa la versione 2.5.0 fissata, ma descrivi la sua API Python come Alpha finché i metadati ufficiali del pacchetto non indicheranno una versione GA.
- La CLI di Foundry Local è in anteprima in Microsoft Learn. L'ultima versione della CLI è `cli-preview-0.14.0`; descrivi le istruzioni della CLI come in anteprima, non GA.
- Gli esempi cloud del corso usano l'API v1 di Microsoft Foundry Models, compatibile con OpenAI e disponibile a livello generale. Imposta l'URL di base su `<resource-endpoint>/openai/v1/`; non aggiungere un parametro `api-version` . Al momento il corso non usa `azure-ai-projects`, quindi non aggiungerlo come dipendenza inutilizzata.
- La versione minima del client OpenAI Python negli ambienti del corso è `3.68.0`. Mantieni questo requisito minimo allineato tra i file requirements e le celle di installazione dei notebook.

Riferimenti ufficiali sullo stato:

- [Annuncio della disponibilità generale di Foundry Local](https://devblogs.microsoft.com/foundry/foundry-local-ga/)
- [Foundry Local Python SDK su PyPI](https://pypi.org/project/foundry-local-sdk/)
- [Riferimento della CLI di Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
- [Ciclo di vita dell'API v1 di Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [OpenAI Python SDK su PyPI](https://pypi.org/project/openai/)

## Flusso di lavoro di sviluppo

### Sviluppo dei contenuti

Questo repository contiene principalmente contenuti didattici in **Markdown**. Quando apporti modifiche:

1. Modifica i `.md` file nelle directory dei moduli appropriate
2. Segui gli schemi di formattazione esistenti
3. Assicurati che gli esempi di codice siano corretti e testati
4. Aggiorna i contenuti tradotti corrispondenti, se necessario (oppure lascia che se ne occupi l'automazione)

### Sviluppo delle applicazioni di esempio

Per gli esempi Python di Module08 (esempi 01-07, 09-10):
```bash
cd Module08
python samples/01/chat_quickstart.py "Test message"
```

Per gli esempi Python di Workshop:
```bash
cd Workshop/samples/session01
python chat_bootstrap.py "Test message"
```

Per l'esempio Electron (esempio 08):
```bash
cd Module08/samples/08
npm run dev  # Development with hot reload
```

### Test delle applicazioni di esempio

Gli esempi Python non dispongono di test automatizzati, ma è possibile verificarli eseguendoli:
```bash
# Test basic chat functionality
python samples/01/chat_quickstart.py "Hello"

# Test with specific model
set MODEL=phi-4-mini
python samples/02/openai_sdk_client.py
```

L'esempio Electron dispone di un'infrastruttura di test:
```bash
cd Module08/samples/08
npm test           # Run unit tests
npm run test:e2e   # Run end-to-end tests
npm run lint       # Check code style
```

## Istruzioni per i test

### Convalida dei contenuti

Il repository usa flussi di lavoro automatizzati per la traduzione. Non sono necessari test manuali per le traduzioni.

**Convalida manuale delle modifiche ai contenuti:**
1. Controlla il rendering Markdown visualizzando in anteprima i `.md` file
2. Verifica che tutti i link puntino a destinazioni valide
3. Testa gli eventuali frammenti di codice inclusi nella documentazione
4. Controlla che le immagini vengano caricate correttamente

### Test delle applicazioni di esempio

**Module08/esempi/08 (app Electron) dispone di test completi:**
```bash
cd Module08/samples/08

# Run all tests
npm test

# Run unit tests only
npm test -- --testPathPattern=unit

# Run integration tests
npm run test:integration

# Run E2E tests
npm run test:e2e

# Check test coverage
npm test -- --coverage
```

**Gli esempi Python devono essere testati manualmente:**
```bash
# Module08 samples
python samples/01/chat_quickstart.py "Test prompt"
python samples/04/chainlit_rag.py
python samples/09/multi_agent_system.py

# Workshop samples
cd Workshop/samples/session01
python chat_bootstrap.py "Test prompt"

# Use Workshop validation tools
cd Workshop/scripts
python validate_samples.py  # Validate syntax and imports
python test_samples.py      # Run smoke tests
```

## Linee guida per lo stile del codice

### Contenuti Markdown

- Usa una gerarchia coerente dei titoli (# per il titolo, ## per le sezioni principali, ### per le sottosezioni)
- Includi blocchi di codice con gli identificatori del linguaggio: ```python, ```bash, ```javascript
- Segui la formattazione esistente per tabelle, elenchi e testo evidenziato
- Mantieni le righe leggibili (cerca di rimanere entro ~80-100 caratteri, senza che sia un limite rigido)
- Usa link relativi per i riferimenti interni

### Stile del codice Python

- Segui le convenzioni PEP 8
- Usa le annotazioni di tipo quando opportuno
- Includi docstring per funzioni e classi
- Usa nomi di variabili significativi
- Mantieni le funzioni mirate e concise

### Stile del codice/JavaScript/Node.js

```bash
# Electron sample follows ESLint configuration
cd Module08/samples/08
npm run lint        # Check for style issues
npm run lint:fix    # Auto-fix style issues
npm run format      # Format with Prettier
```

**Convenzioni principali:**
- Configurazione ESLint fornita nell'esempio 08
- Prettier per la formattazione del codice
- Usa la sintassi moderna ES6+
- Segui gli schemi esistenti nel codebase

## Linee guida per le pull request

### Flusso di lavoro per i contributi

1. **Crea un fork del repository** e crea un nuovo branch a partire da `main`
2. **Apporta le modifiche** seguendo le linee guida sullo stile del codice
3. **Esegui test approfonditi** seguendo le istruzioni per i test riportate sopra
4. **Crea commit con messaggi chiari** seguendo il formato Conventional Commits
5. **Esegui il push sul tuo fork** e crea una pull request
6. **Rispondi ai commenti** dei responsabili della manutenzione durante la revisione

### Convenzioni per i nomi dei branch

- `feature/<module>-<description>` - Per nuove funzionalità o contenuti
- `fix/<module>-<description>` - Per correzioni di bug
- `docs/<description>` - Per miglioramenti alla documentazione
- `refactor/<description>` - Per il refactoring del codice

### Formato dei messaggi di commit

Segui [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(<scope>): <description>

[optional body]

[optional footer]
```

**Esempi:**
```
feat(Module08): add intent-based routing notebook
docs(AGENTS): update Foundry Local setup instructions
fix(samples/08): resolve Electron build issue
```

### Formato del titolo
```
[ModuleXX] Brief description of change
```
oppure
```
[Module08/samples/XX] Description for sample changes
```

### Codice di condotta

Tutti i collaboratori devono rispettare il [Codice di condotta per l'open source di Microsoft](https://opensource.microsoft.com/codeofconduct/). Consulta [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) prima di contribuire.

### Prima di inviare

**Per le modifiche ai contenuti:**
- Visualizza in anteprima tutti i file Markdown modificati
- Verifica che link e immagini funzionino
- Controlla la presenza di refusi ed errori grammaticali

**Per le modifiche al codice di esempio (Module08/esempi/08):**
```bash
npm run lint
npm test
```

**Per le modifiche agli esempi Python:**
- Verifica che l'esempio venga eseguito correttamente
- Verifica che la gestione degli errori funzioni
- Controlla la compatibilità con Foundry Local

### Processo di revisione

- Le modifiche ai contenuti didattici vengono esaminate per verificarne l'accuratezza e la chiarezza
- Il funzionamento degli esempi di codice viene testato
- Gli aggiornamenti delle traduzioni sono gestiti automaticamente da GitHub Actions

## Sistema di traduzione

**IMPORTANTE:** Questo repository usa traduzioni automatizzate tramite GitHub Actions.

- Le traduzioni si trovano nella `/translations/` directory (oltre 50 lingue)
- Automatizzate tramite il `co-op-translator.yml` flusso di lavoro
- **NON modificare manualmente i file di traduzione** - verranno sovrascritti
- Modifica solo i file sorgente in inglese nella directory principale e nelle directory dei moduli
- Le traduzioni vengono generate automaticamente al push sul branch `main` branch

## Integrazione con Foundry Local

La maggior parte degli esempi Module08 richiede che Microsoft Foundry Local sia in esecuzione.

### Installazione e configurazione

**Installa Foundry Local:**
```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Installa Python SDK:**
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### Avvio di Foundry Local
```bash
# Start the runtime and run a small model from the current catalog
foundry run qwen3-0.6b

# Check service status
foundry server status

# List available models
foundry model list
```

### Utilizzo di SDK (Python)
```python
from foundry_local_sdk import (
    ChatSession,
    Configuration,
    FoundryLocalManager,
    MessageItem,
    Request,
    TextItem,
)

FoundryLocalManager.initialize(Configuration(app_name="EdgeAIForBeginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen3-0.6b")
if model is None:
    raise RuntimeError("The qwen3-0.6b alias is not available in this catalog.")
model.download()
model.load()

with ChatSession(model) as session:
    with Request().add_item(MessageItem.user("Hello!")) as request:
        with session.process_request(request) as response:
            for item in response:
                if isinstance(item, TextItem):
                    print(item.text)

model.unload()
manager.close()
```

### Verifica di Foundry Local
```bash
# Service status and endpoint
foundry server status

# List loaded models (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models

# Note: Port is displayed when running 'foundry server status'
```

### Variabili d'ambiente per gli esempi

La maggior parte degli esempi usa queste variabili d'ambiente:
```bash
# Foundry Local configuration
# Model alias used by the local samples
set MODEL=qwen3-0.6b
# The in-process SDK does not require an API key. HTTP samples may use a
# placeholder key when they explicitly start the optional local web service.
set API_KEY=none

# Optional HTTP endpoint (only for samples using the web service).
# Replace PORT with the port reported by the running service.
set BASE_URL=http://localhost:PORT

# Microsoft Foundry project clients use this endpoint with Microsoft Entra ID.
set FOUNDRY_PROJECT_ENDPOINT=https://your-resource.services.ai.azure.com/api/projects/your-project

# OpenAI-compatible Microsoft Foundry endpoints accept a key or bearer token.
set AZURE_INFERENCE_CREDENTIAL=your-key-or-token
```

**Nota**: Foundry Local SDK 2.5.0 esegue l'inferenza in-process per impostazione predefinita. Gli esempi che usano HTTP compatibile con OpenAI devono avviare esplicitamente il servizio Web facoltativo e usare l'URL indicato. Gli alias del catalogo e le varianti disponibili dipendono dall'hardware e possono cambiare nel tempo. Il pacchetto Python è classificato come Alpha; la CLI è in anteprima.

## Compilazione e distribuzione

### Distribuzione dei contenuti

Questo repository è principalmente documentazione: per i contenuti non è necessario alcun processo di compilazione.

### Compilazione delle applicazioni di esempio

**Applicazione Electron (Module08/esempi/08):**
```bash
cd Module08/samples/08

# Development build
npm run dev

# Production build
npm run build

# Create Windows installer
npm run dist

# Create portable executable
npm run pack
```

**Esempi Python:**
Non è necessario alcun processo di compilazione: gli esempi vengono eseguiti direttamente con l'interprete Python.

## Problemi comuni e risoluzione dei problemi

> **Suggerimento**: Consulta [GitHub Issues](https://github.com/microsoft/edgeai-for-beginners/issues) per problemi noti e soluzioni.

### Problemi critici (Bloccanti)

#### Foundry Local non è in esecuzione
**Problema:** Gli esempi non funzionano e generano errori di connessione

**Soluzione:**
```bash
# Check if service is running
foundry server status

# Start service with a model
foundry run qwen3-0.6b

# Or explicitly start service
foundry server start

# List loaded models
foundry model list

# Verify via REST API (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models
```

### Problemi comuni (Moderati)

#### Problemi con gli ambienti virtuali Python
**Problema:** Errori di importazione dei moduli

**Soluzione:**
```bash
# Ensure virtual environment is activated
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

#### Problemi di compilazione Electron
**Problema:** Errori durante npm install o la compilazione

**Soluzione:**
```bash
cd Module08/samples/08
# Clean install
npm run clean
rm -rf node_modules package-lock.json
npm install
```

### Problemi del flusso di lavoro (Minori)

#### Conflitti nel flusso di lavoro di traduzione
**Problema:** La pull request di traduzione è in conflitto con le tue modifiche

**Soluzione:**
- Modifica solo i file sorgente in inglese
- Lascia che il flusso di lavoro automatizzato gestisca le traduzioni
- Se si verificano conflitti, integra `main` nel tuo branch dopo che le traduzioni sono state integrate

#### Errori durante il download dei modelli
**Problema:** Foundry Local non riesce a scaricare i modelli

**Soluzione:**
```bash
# Check internet connectivity
# Clear model cache and retry
foundry cache remove <model-alias>
foundry run <model-alias>

# Check available disk space (models can be 2-16GB)
# Verify firewall settings allow downloads
```

## Risorse aggiuntive

### Percorsi di apprendimento
- **Percorso per principianti:** Moduli 01-02 (7-9 ore)
- **Percorso intermedio:** Moduli 03-04 (9-11 ore)
- **Percorso avanzato:** Moduli 05-07 (12-15 ore)
- **Percorso esperto:** Module 08 (8-10 ore)
- **Workshop pratico:** Materiali del Workshop (6-8 ore)

### Contenuti principali dei moduli
- **Module01:** Fondamenti di EdgeAI e casi di studio reali
- **Module02:** Small Language Model (SLM) famiglie e architetture
- **Module03:** Strategie di distribuzione locale e cloud
- **Module04:** Ottimizzazione dei modelli con più framework (Llama.cpp, Microsoft Olive, OpenVINO, Qualcomm QNN, Apple MLX)
- **Module05:** SLMOps - operazioni in produzione
- **Module06:** Agenti IA e chiamata di funzioni
- **Module07:** Implementazioni specifiche per piattaforma
- **Module08:** Toolkit Foundry Local con 10 esempi completi

### Dipendenze esterne
- [Microsoft Foundry Local](https://github.com/microsoft/Foundry-Local) - Runtime per modelli IA locali con API compatibile con OpenAI
  - [Documentazione](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
  - [SDK Python 2.5.0](https://github.com/microsoft/Foundry-Local/blob/releases/rel-2.5.0/sdk_v2/python/README.md)
  - [SDK JavaScript](https://github.com/microsoft/Foundry-Local/tree/main/sdk/javascript)
- [Llama.cpp](https://github.com/ggml-org/llama.cpp) - Framework di ottimizzazione
- [Microsoft Olive](https://microsoft.github.io/Olive/) - Toolkit per l'ottimizzazione dei modelli
- [OpenVINO](https://docs.openvino.ai/) - Toolkit di ottimizzazione di Intel

## Note specifiche del progetto

### Applicazioni di esempio del Module08

Il repository include 10 applicazioni di esempio complete:

1. **01-REST Chat Quickstart** - Integrazione di base con l'SDK OpenAI
2. **02-OpenAI SDK Integration** - Funzionalità avanzate dell'SDK
3. **03-Model Discovery & Benchmarking** - Strumenti di confronto dei modelli
4. **04-Chainlit RAG Application** - Generazione aumentata dal recupero
5. **05-Multi-Agent Orchestration** - Coordinamento di base degli agenti
6. **06-Models-as-Tools Router** - Instradamento intelligente dei modelli
7. **07-Direct API Client** - Integrazione API a basso livello
8. **08-Windows 11 Chat App** - Applicazione desktop nativa Electron
9. **09-Advanced Multi-Agent System** - Orchestrazione complessa degli agenti
10. **10-Foundry Tools Framework** - Integrazione con LangChain/e Semantic Kernel

### Applicazioni di esempio del workshop

Il workshop include 6 sessioni progressive con implementazioni pratiche:

1. **Sessione 01** - Avvio della chat con integrazione di Foundry Local
2. **Sessione 02** - Pipeline RAG e valutazione con RAGAS
3. **Sessione 03** - Benchmark dei modelli open source
4. **Sessione 04** - Confronto e selezione dei modelli
5. **Sessione 05** - Sistemi di orchestrazione multi-agente
6. **Sessione 06** - Instradamento dei modelli e gestione delle pipeline

Ogni esempio illustra diversi aspetti dello sviluppo di IA edge con Foundry Local.

### Considerazioni sulle prestazioni

- Gli SLM sono ottimizzati per la distribuzione edge (2-16 GB di RAM)
- L'inferenza locale offre tempi di risposta di 50-500 ms
- Le tecniche di quantizzazione riducono le dimensioni del 75% mantenendo l'85% delle prestazioni
- Funzionalità di conversazione in tempo reale con modelli locali

### Sicurezza e privacy

- Tutta l'elaborazione avviene localmente: nessun dato viene inviato al cloud
- Adatto alle applicazioni che richiedono la tutela della privacy (sanità, finanza)
- Soddisfa i requisiti di sovranità dei dati
- Foundry Local viene eseguito interamente su hardware locale

## Come ottenere assistenza

### Documentazione

- **README principale**: [README.md](README.md) - Panoramica del repository e percorsi di apprendimento
- **Guida allo studio**: [STUDY_GUIDE.md](STUDY_GUIDE.md) - Risorse di apprendimento e cronologia
- **Assistenza**: [SUPPORT.md](SUPPORT.md) - Come ottenere assistenza
- **Sicurezza**: [SECURITY.md](SECURITY.md) - Segnalazione di problemi di sicurezza

### Assistenza della community

- **Problemi GitHub**: [Segnala bug o richiedi funzionalità](https://github.com/microsoft/edgeai-for-beginners/issues)
- **Discussioni GitHub**: [Fai domande e condividi idee](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **Problemi di Foundry Local**: [Problemi tecnici con Foundry Local](https://github.com/microsoft/Foundry-Local/issues)

### Contatti

- **Responsabili della manutenzione**: Consulta [CODEOWNERS](https://github.com/microsoft/edgeai-for-beginners/blob/main/.github/CODEOWNERS)
- **Problemi di sicurezza**: Segui la procedura di divulgazione responsabile descritta in [SECURITY.md](SECURITY.md)
- **Supporto Microsoft**: Per il supporto aziendale, contatta il servizio clienti Microsoft

### Risorse aggiuntive

- **Microsoft Learn**: [Percorsi di apprendimento su IA e machine learning](https://learn.microsoft.com/training/browse/?products=ai-services)
- **Documentazione di Foundry Local**: [Documentazione ufficiale](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
- **Esempi della community**: Consulta [Discussioni GitHub](https://github.com/microsoft/edgeai-for-beginners/discussions) per i contributi della community

---

**Questo repository didattico si concentra sull'insegnamento dello sviluppo di IA edge. Il principale modo di contribuire consiste nel migliorare i contenuti didattici e nell'aggiungere/e migliorare applicazioni di esempio che illustrano i concetti dell'IA edge.**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->