# Modulo 08: Sperimenta Microsoft Foundry Local - Toolkit completo per sviluppatori

## Panoramica

[Microsoft Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) rappresenta la nuova generazione dello sviluppo di IA edge e offre agli sviluppatori strumenti potenti per creare, distribuire e scalare applicazioni di IA localmente, mantenendo al contempo un'integrazione perfetta con Azure AI Foundry. Questo modulo offre una panoramica completa di Foundry Local, dall'installazione allo sviluppo avanzato di agenti.

**Tecnologie chiave:**
- CLI e SDK di Microsoft Foundry Local
- Integrazione con Azure AI Foundry
- Inferenza dei modelli sul dispositivo
- Memorizzazione nella cache e ottimizzazione dei modelli locali
- Architetture basate su agenti

## Obiettivi di apprendimento

Al termine di questo modulo, sarai in grado di:

- **Padroneggiare Foundry Local**: Installare, configurare e ottimizzare per lo sviluppo su Windows 11
- **Distribuire modelli diversi**: Eseguire localmente modelli phi, qwen, deepseek e GPT con i comandi CLI
- **Creare soluzioni pronte per la produzione**: Creare applicazioni di IA con tecniche avanzate di prompt engineering e integrazione dei dati
- **Sfruttare l'ecosistema open source**: Integrare modelli Hugging Face e contributi della community
- **Sviluppare agenti di IA**: Creare agenti intelligenti con funzionalità di grounding e orchestrazione
- **Implementare modelli aziendali**: Creare soluzioni di IA modulari e scalabili, pronte per la distribuzione in produzione

## Struttura delle sessioni

### [1: Primi passi con Foundry Local](./01.FoundryLocalSetup.md)
**Argomento**: Installazione, configurazione della CLI, distribuzione dei modelli e ottimizzazione hardware

**Argomenti principali**: Installazione completa • Comandi CLI • Memorizzazione nella cache dei modelli • Accelerazione hardware • Distribuzione di più modelli

**Esempio**: [Avvio rapido di REST Chat](./samples/01/README.md) • [Integrazione con OpenAI SDK](./samples/02/README.md) • [Individuazione e benchmark dei modelli](./samples/03/README.md)

**Durata**: 2-3 ore | **Livello**: Principiante

---

### [2: Creare soluzioni di IA con Azure AI Foundry](./02.AzureAIFoundryIntegration.md)
**Argomento**: Prompt engineering avanzato, integrazione dei dati e connettività cloud

**Argomenti principali**: Prompt engineering • Integrazione dei dati • Flussi di lavoro Azure • Ottimizzazione delle prestazioni • Monitoraggio

**Esempio**: [Applicazione RAG con Chainlit](./samples/04/README.md)

**Durata**: 2-3 ore | **Livello**: Intermedio

---

### [3: Modelli open source con Foundry Local](./03.OpenSourceModels.md)
**Argomento**: Integrazione con Hugging Face, strategie BYOM e modelli della community

**Argomenti principali**: Integrazione con HuggingFace • Usa il tuo modello • Approfondimenti di Model Mondays • Contributi della community • Selezione dei modelli

**Esempio**: [Orchestrazione multi-agente](./samples/05/README.md)

**Durata**: 2-3 ore | **Livello**: Intermedio

---

### [4: Esplorare i modelli all'avanguardia](./04.CuttingEdgeModels.md)
**Argomento**: LLM e SLM, implementazione di EdgeAI e demo avanzate

**Argomenti principali**: Confronto tra modelli • Inferenza edge e cloud • Phi + ONNX Runtime • App RAG con Chainlit • Ottimizzazione WebGPU

**Esempio**: [Router Models-as-Tools](./samples/06/README.md)

**Durata**: 3-4 ore | **Livello**: Avanzato

---

### [5: Creare rapidamente agenti basati sull'IA](./05.AIPoweredAgents.md)
**Argomento**: Architetture degli agenti, prompt di sistema, grounding e orchestrazione

**Argomenti principali**: Modelli di progettazione degli agenti • Prompt engineering di sistema • Tecniche di grounding • Sistemi multi-agente • Distribuzione in produzione

**Esempio**: [Orchestrazione multi-agente](./samples/05/README.md) • [Sistema multi-agente avanzato](./samples/09/README.md)

**Durata**: 3-4 ore | **Livello**: Avanzato

---

### [6: Foundry Local - Modelli come strumenti](./06.ModelsAsTools.md)
**Argomento**: Soluzioni di IA modulari, scalabilità aziendale e modelli per la produzione

**Argomenti principali**: Modelli come strumenti • Distribuzione sul dispositivo • SDK/Integrazione delle API • Architetture aziendali • Strategie di scalabilità

**Esempio**: [Router Models-as-Tools](./samples/06/README.md) • [Framework Foundry Tools](./samples/10/README.md)

**Durata**: 3-4 ore | **Livello**: Esperto

---

### [7: Modelli di integrazione diretta delle API](./samples/07/README.md)
**Argomento**: Integrazione tramite REST API pura, senza dipendenze da SDK, per il massimo controllo

**Argomenti principali**: Implementazione del client HTTP • Autenticazione personalizzata • Monitoraggio dello stato dei modelli • Risposte in streaming • Gestione degli errori in produzione

**Esempio**: [Client API diretto](./samples/07/README.md)

**Durata**: 2-3 ore | **Livello**: Intermedio

---

### [8: Applicazione di chat nativa per Windows 11](./samples/08/README.md)
**Argomento**: Creazione di moderne applicazioni di chat native con integrazione di Foundry Local

**Argomenti principali**: Sviluppo con Electron • Fluent Design System • Integrazione nativa con Windows • Streaming in tempo reale • Progettazione dell'interfaccia di chat

**Esempio**: [Applicazione di chat per Windows 11](./samples/08/README.md)

**Durata**: 3-4 ore | **Livello**: Avanzato

---

### [9: Orchestrazione multi-agente avanzata](./samples/09/README.md)
**Argomento**: Coordinamento sofisticato degli agenti, delega di attività specializzate e flussi di lavoro collaborativi di IA

**Argomenti principali**: Coordinamento intelligente degli agenti • Modelli di chiamata delle funzioni • Comunicazione tra agenti • Orchestrazione dei flussi di lavoro • Meccanismi di garanzia della qualità

**Esempio**: [Sistema multi-agente avanzato](./samples/09/README.md)

**Durata**: 4-5 ore | **Livello**: Esperto

---

### [10: Foundry Local come framework di strumenti](./samples/10/README.md)
**Argomento**: Architettura incentrata sugli strumenti per integrare Foundry Local in applicazioni e framework esistenti

**Argomenti principali**: Integrazione con LangChain • Funzioni di Semantic Kernel • Framework REST API • Strumenti CLI • Integrazione con Jupyter • Modelli di distribuzione in produzione

**Esempio**: [Framework Foundry Tools](./samples/10/README.md)

**Durata**: 4-5 ore | **Livello**: Esperto

## Prerequisiti

Per impostazione predefinita, Foundry Local assegna una porta dinamica. Gli esempi Python che usano la
SDK avviano il servizio HTTP facoltativo e leggono il relativo URL da `manager.urls`; i client esterni
potrebbero aver bisogno della porta indicata da `foundry server status`.

### Requisiti di sistema
- **Sistema operativo**: Windows 11 (22H2 o versione successiva)
- **Memoria**: 16 GB di RAM (32 GB consigliati per i modelli più grandi)
- **Spazio di archiviazione**: 50 GB di spazio libero per la cache dei modelli
- **Hardware**: Dispositivo con NPU consigliato (PC Copilot+), GPU facoltativa
- **Rete**: Connessione Internet ad alta velocità per il download iniziale dei modelli

### Ambiente di sviluppo
- Visual Studio Code con l'estensione AI Toolkit
- Python 3.11–3.13 e pip (compatibile con il file requirements condiviso di Module08)
- Git per il controllo del codice sorgente
- PowerShell o Prompt dei comandi
- Azure CLI (facoltativa per l'integrazione cloud)

### Prerequisiti di conoscenza
- Conoscenza di base dell'IA/Concetti di ML
- Familiarità con la riga di comando
- Nozioni di base di programmazione Python
- Concetti di REST API
- Conoscenza di base del prompting e dell'inferenza dei modelli

## Cronologia del modulo

**Stima complessiva delle sezioni**: 28-38 ore sommando le stime di tutte e dieci le sezioni. Diverse sezioni riutilizzano gli stessi esempi, quindi questa somma non rappresenta il tempo necessario per completare una sola volta ciascun esempio distinto.

| Sessione | Area tematica | Esempi | Tempo | Complessità |
|---------|------------|---------|------|------------|
|  1 | Configurazione e nozioni di base | 01, 02, 03 | 2-3 ore | Principiante |
|  2 | Soluzioni di IA | 04 | 2-3 ore | Intermedio |
|  3 | Open source | 05 | 2-3 ore | Intermedio |
|  4 | Modelli avanzati | 06 | 3-4 ore | Avanzato |
|  5 | Agenti di IA | 05, 09 | 3-4 ore | Avanzato |
|  6 | Strumenti aziendali | 06, 10 | 3-4 ore | Esperto |
|  7 | Integrazione diretta delle API | 07 | 2-3 ore | Intermedio |
|  8 | App di chat per Windows 11 | 08 | 3-4 ore | Avanzato |
|  9 | Multi-agente avanzato | 09 | 4-5 ore | Esperto |
| 10 | Framework di strumenti | 10 | 4-5 ore | Esperto |

## Risorse chiave

**Documentazione ufficiale:**
- [GitHub di Microsoft Foundry Local](https://github.com/microsoft/Foundry-Local) - Codice sorgente ed esempi ufficiali
- [Documentazione di Azure AI Foundry](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/) - Guida completa alla configurazione e all'utilizzo
- [Serie Model Mondays](https://aka.ms/model-mondays) - Approfondimenti settimanali sui modelli e tutorial

**Community e supporto:**
- [Discussioni su Foundry Local](https://github.com/microsoft/Foundry-Local/discussions) - Domande e risposte della community e richieste di funzionalità
- [Community di sviluppatori Microsoft AI](https://techcommunity.microsoft.com/category/artificialintelligence) - Ultime notizie e best practice

## Risultati di apprendimento

Al termine di questo modulo, avrai le competenze necessarie per:

### Competenze tecniche
- **Distribuire e gestire**: installazioni di Foundry Local in ambienti di sviluppo e produzione
- **Integrare i modelli**: Lavorare senza problemi con famiglie di modelli diverse, provenienti da Microsoft, Hugging Face e dalla community
- **Creare applicazioni**: Creare applicazioni di IA pronte per la produzione, con funzionalità avanzate e ottimizzazioni
- **Sviluppare agenti**: Implementare agenti di IA sofisticati con grounding, ragionamento e integrazione degli strumenti

### Comprensione strategica
- **Decisioni architetturali**: Scegliere con cognizione di causa tra distribuzione locale e cloud
- **Ottimizzazione delle prestazioni**: Ottimizzare le prestazioni di inferenza con diverse configurazioni hardware
- **Scalabilità aziendale**: Progettare applicazioni scalabili dai prototipi locali alle distribuzioni aziendali
- **Privacy e sicurezza**: Implementare soluzioni di IA che tutelano la privacy con inferenza locale

### Capacità di innovazione
- **Prototipazione rapida**: Creare e testare rapidamente concetti di applicazioni di IA con tutti e 10 i modelli di esempio
- **Integrazione nella community**: Sfruttare modelli open source e contribuire all'ecosistema
- **Modelli avanzati**: Implementare modelli di IA all'avanguardia, tra cui RAG, agenti e integrazione degli strumenti
- **Padronanza dei framework**: Integrazione di livello esperto con LangChain, Semantic Kernel, Chainlit ed Electron
- **Distribuzione in produzione**: Distribuire soluzioni di IA scalabili, dai prototipi locali ai sistemi aziendali
- **Sviluppo a prova di futuro**: Creare applicazioni pronte per le tecnologie e i modelli emergenti di IA

## Per iniziare

1. **Configurazione dell'ambiente**: Verifica che il sistema sia Windows 11 e disponga dell'hardware consigliato (vedi Prerequisiti)
2. **Installare Foundry Local**: Segui la sessione 1 per completare l'installazione e la configurazione
3. **Esegui l'esempio 01**: Inizia con l'integrazione di base della REST API per verificare la configurazione
4. **Avanzare con gli esempi**: Completa gli esempi 01-10 per acquisire una competenza completa

## Indicatori di successo

Monitora i tuoi progressi nei 10 esempi completi:

### Livello di base (Esempi 01-03)
- [ ] Installare e configurare correttamente Foundry Local
- [ ] Completare l'integrazione della REST API (Esempio 01)
- [ ] Implementare la compatibilità con OpenAI SDK (Esempio 02)
- [ ] Eseguire l'individuazione e il benchmark dei modelli (Esempio 03)

### Livello applicativo (Esempi 04-06)
- [ ] Distribuire ed eseguire almeno 4 famiglie di modelli diverse
- [ ] Creare un'applicazione di chat RAG funzionante (Esempio 04)
- [ ] Creare un sistema di orchestrazione multi-agente (Esempio 05)
- [ ] Implementare l'instradamento intelligente dei modelli (Esempio 06)

### Livello di integrazione avanzata (Esempi 07-10)
- [ ] Creare un client API pronto per la produzione (Esempio 07)
- [ ] Sviluppare un'applicazione di chat nativa per Windows 11 (Esempio 08)
- [ ] Implementare un sistema multi-agente avanzato (Esempio 09)
- [ ] Creare un framework di strumenti completo (Esempio 10)

### Indicatori di padronanza
- [ ] Eseguire correttamente tutti e 10 gli esempi senza errori
- [ ] Personalizzare almeno 3 esempi per casi d'uso specifici
- [ ] Distribuire più di 2 esempi in ambienti simili alla produzione
- [ ] Contribuire a migliorare o estendere il codice degli esempi
- [ ] Integrare i modelli di Foundry Local nei progetti/personali e professionali

## Guida rapida - Tutti e 10 gli esempi

### Configurazione dell'ambiente (Necessaria per tutti gli esempi)

```powershell
# 1. Clone and navigate to Module08
cd Module08

# 2. Create Python virtual environment
py -m venv .venv
.\.venv\Scripts\activate

# 3. Install base dependencies
pip install -r requirements.txt

# 4. Install Foundry Local (if not already installed)
winget install Microsoft.FoundryLocal

# 5. Verify Foundry Local and its catalog
foundry --version
foundry model ls
```

### Esempi fondamentali (01-06)

**Esempio 01: Avvio rapido di REST Chat**
```powershell
# The SDK downloads/loads its catalog model and starts the optional HTTP service.
python samples/01/chat_quickstart.py
```

**Esempio 02: Integrazione con OpenAI SDK**
```powershell
# Run SDK demo
python samples/02/sdk_quickstart.py
```

**Esempio 03: Individuazione e benchmark dei modelli**
```powershell
# Run comprehensive model testing
samples/03/list_and_bench.cmd

# Or run individual components
foundry model ls
foundry run qwen2.5-0.5b
python Workshop/samples/session03/benchmark_oss_models.py
```

**Esempio 04: Applicazione RAG con Chainlit**
```powershell
# Start RAG chat application
chainlit run samples/04/app.py -w
# Opens browser at http://localhost:<port>
```

**Esempio 05: Orchestrazione multi-agente**
```powershell
# Run agent coordinator demo
python -m samples.05.agents.coordinator

# Run specific agent examples
python samples/05/examples/specialists_demo.py
```

**Esempio 06: Router Models-as-Tools**
```powershell
# Optional catalog alias overrides
set GENERAL_MODEL=qwen3-0.6b
set CODE_MODEL=qwen2.5-0.5b

# Run intelligent router
python samples/06/router.py "Analyze this Python code for performance issues"
```

### Esempi di integrazione avanzata (07-10)

**Esempio 07: Client API diretto**
```powershell
# Navigate to sample directory
cd samples/07

# Install additional dependencies
pip install -r requirements.txt

# Run basic API examples
python examples/basic_usage.py

# Try streaming responses
python examples/streaming.py

# Test production patterns
python examples/production.py
```

**Esempio 08: Applicazione di chat per Windows 11**
```powershell
# Navigate to sample directory
cd samples/08

# Install Node.js dependencies
npm install

# Start Electron application
npm start

# Or build for production
npm run build
```

**Esempio 09: Sistema multi-agente avanzato**
```powershell
# Navigate to sample directory
cd samples/09

# Install agent system dependencies
pip install -r requirements.txt

# Run basic coordination example
python examples/basic_coordination.py

# Try complex workflow
python examples/complex_workflow.py

# Interactive agent demo
python examples/interactive_demo.py
```

**Esempio 10: Framework Foundry Tools**
```powershell
# Navigate to sample directory
cd samples/10

# Install framework dependencies
pip install -r requirements.txt

# Run basic tools demo
python examples/basic_tools.py

# Start REST API server
python examples/rest_api_server.py
# API available at http://localhost:8080

# Try CLI application
python examples/cli_application.py --help

# Launch Jupyter notebook
jupyter notebook examples/jupyter_notebook.ipynb

# Test LangChain integration
python examples/langchain_demo.py
```

### Risoluzione dei problemi più comuni

**Errori di connessione a Foundry Local**
```powershell
# Check service status
foundry model ls

# Restart if needed
foundry restart

# Verify endpoint accessibility
curl http://localhost:<port>/v1/models
```

**Problemi di caricamento dei modelli**
```powershell
# Inspect catalog aliases with `foundry model ls`; Python SDK samples download
# and load their selected models through their catalog model handles.
```

**Problemi di dipendenze**
```powershell
# Upgrade pip and reinstall
python -m pip install --upgrade pip
pip install -r requirements.txt --force-reinstall

# For Node.js samples
npm cache clean --force
npm install
```

## Riepilogo

Questo modulo rappresenta l'avanguardia dello sviluppo dell'IA edge e combina gli strumenti di livello enterprise di Microsoft con la flessibilità e l'innovazione dell'ecosistema open source. Padroneggiando Foundry Local attraverso tutti e 10 gli esempi completi, ti troverai in prima linea nello sviluppo di applicazioni di IA.

**Percorso di apprendimento completo:**
- **Fondamenti** (Esempi 01-03): integrazione API e gestione dei modelli
- **Applicazioni** (Esempi 04-06): RAG, agenti e instradamento intelligente 
- **Avanzato** (Esempi 07-10): framework di produzione e integrazione enterprise

Per l'integrazione con Azure OpenAI (Sessione 2), consulta i file README dei singoli esempi per conoscere le variabili di ambiente richieste e le impostazioni della versione API.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->