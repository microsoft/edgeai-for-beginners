# Guida allo sviluppo di Edge AI per Windows

## Introduzione

Benvenuti nello sviluppo di Edge AI per Windows: la guida completa per creare applicazioni intelligenti che sfruttano la potenza dell'IA sul dispositivo utilizzando la piattaforma Windows AI Foundry di Microsoft. Questa guida è pensata specificamente per gli sviluppatori Windows che desiderano integrare funzionalità Edge AI all'avanguardia nelle proprie applicazioni, sfruttando appieno l'accelerazione hardware di Windows.

### I vantaggi dell'IA in Windows

Windows AI Foundry è una piattaforma unificata, affidabile e sicura che supporta l'intero ciclo di vita dello sviluppo dell'IA, dalla selezione e messa a punto dei modelli all'ottimizzazione e alla distribuzione su architetture CPU, GPU, NPU e cloud ibrido. Questa piattaforma democratizza lo sviluppo dell'IA offrendo:

- **Astrazione hardware**: Distribuzione senza interruzioni su chip AMD, Intel, NVIDIA e Qualcomm
- **Intelligenza sul dispositivo**: IA che tutela la privacy e viene eseguita interamente sull'hardware locale
- **Prestazioni ottimizzate**: Modelli preottimizzati per le configurazioni hardware Windows
- **Pronta per le aziende**: Funzionalità di sicurezza e conformità di livello produttivo

### Windows ML 
Windows Machine Learning (ML) consente agli sviluppatori C#, C++ e Python di eseguire localmente modelli di IA ONNX sui PC Windows tramite ONNX Runtime, con gestione automatica dei provider di esecuzione per hardware diversi (CPU, GPU e NPU). [ONNX Runtime](https://onnxruntime.ai/docs/) può essere utilizzato con modelli di PyTorch, Tensorflow/Keras, TFLite, scikit-learn e altri framework.


![WindowsML Diagramma che illustra un modello ONNX che passa attraverso Windows ML per raggiungere quindi NPU, GPU e CPU.l](https://learn.microsoft.com/en-us/windows/ai/images/winml-diagram.png)

Windows ML fornisce una copia condivisa di ONNX Runtime a livello di Windows, oltre alla possibilità di scaricare dinamicamente i provider di esecuzione (EP).

### Perché Windows per l'Edge AI?

**Supporto hardware universale**
Windows ML offre un'ottimizzazione hardware automatica nell'intero ecosistema Windows, garantendo prestazioni ottimali delle applicazioni di IA indipendentemente dall'architettura del chip sottostante.

**Runtime di IA integrato**
Il motore di inferenza Windows ML integrato elimina i complessi requisiti di configurazione, consentendo agli sviluppatori di concentrarsi sulla logica applicativa anziché sull'infrastruttura.

**Ottimizzazione per i PC Copilot+**
API appositamente progettate per i dispositivi Windows di nuova generazione dotati di unità di elaborazione neurale dedicate (NPU) per offrire prestazioni eccezionali per watt.

**Ecosistema per sviluppatori**
Strumenti completi, tra cui l'integrazione con Visual Studio, documentazione approfondita ed esempi di applicazioni che accelerano i cicli di sviluppo.

## Obiettivi di apprendimento

Completando questa guida allo sviluppo di Edge AI per Windows, acquisirai le competenze essenziali per creare applicazioni di IA pronte per la produzione sulla piattaforma Windows.

### Competenze tecniche fondamentali

**Padronanza di Windows AI Foundry**
- Comprendere l'architettura e i componenti della piattaforma Windows AI Foundry
- Esplorare l'intero ciclo di sviluppo dell'IA nell'ecosistema Windows
- Applicare le procedure consigliate per la sicurezza nelle applicazioni di IA sul dispositivo
- Ottimizzare le applicazioni per diverse configurazioni hardware Windows

**Competenza nell'integrazione delle API**
- Padroneggiare le API di Windows AI per applicazioni di testo, visione e multimodali
- Integrare il modello linguistico Phi Silica per la generazione di testo e il ragionamento
- Distribuire funzionalità di visione artificiale con le API di elaborazione delle immagini integrate
- Personalizzare modelli preaddestrati usando LoRA (Low-Rank Adaptation) tecniche

**Implementazione di Foundry Local**
- Esplorare, valutare e distribuire modelli linguistici open source usando l'interfaccia a riga di comando di Foundry Local
- Comprendere l'ottimizzazione e la quantizzazione dei modelli per la distribuzione locale
- Implementare funzionalità di IA offline che funzionano senza connessione Internet
- Gestire i cicli di vita e gli aggiornamenti dei modelli negli ambienti di produzione

**Distribuzione con Windows ML**
- Integrare modelli ONNX personalizzati nelle applicazioni Windows usando Windows ML
- Sfruttare l'accelerazione hardware automatica su architetture CPU, GPU e NPU
- Implementare inferenze in tempo reale con un utilizzo ottimale delle risorse
- Progettare applicazioni di IA scalabili per diverse categorie di dispositivi Windows

### Competenze di sviluppo delle applicazioni

**Sviluppo Windows multipiattaforma**
- Creare applicazioni basate sull'IA con .NET MAUI per la distribuzione universale su Windows
- Integrare funzionalità di IA nelle applicazioni Win32, UWP e Progressive Web
- Implementare interfacce utente adattive che reagiscono agli stati di elaborazione dell'IA
- Gestire operazioni di IA asincrone con schemi che garantiscono un'esperienza utente adeguata

**Ottimizzazione delle prestazioni**
- Analizzare e ottimizzare le prestazioni dell'inferenza IA su diverse configurazioni hardware
- Implementare una gestione efficiente della memoria per i modelli linguistici di grandi dimensioni
- Progettare applicazioni che si adattino gradualmente alle funzionalità hardware disponibili
- Applicare strategie di memorizzazione nella cache per le operazioni di IA usate di frequente

**Preparazione per la produzione**
- Implementare una gestione completa degli errori e meccanismi di fallback
- Progettare telemetria e monitoraggio delle prestazioni delle applicazioni di IA
- Applicare le procedure consigliate per la sicurezza dell'archiviazione e dell'esecuzione dei modelli di IA locali
- Pianificare strategie di distribuzione per applicazioni aziendali e consumer

### Comprensione aziendale e strategica

**Architettura delle applicazioni di IA**
- Progettare architetture ibride che ottimizzino l'elaborazione dell'IA locale e cloud
- Valutare i compromessi tra dimensioni del modello, accuratezza e velocità di inferenza
- Pianificare architetture del flusso di dati che tutelino la privacy e al contempo abilitino l'intelligenza
- Implementare soluzioni di IA convenienti che si adattino alle esigenze degli utenti

**Posizionamento sul mercato**
- Comprendere i vantaggi competitivi delle applicazioni di IA native per Windows
- Individuare i casi d'uso in cui l'IA sul dispositivo offre esperienze utente superiori
- Sviluppare strategie di commercializzazione per le applicazioni Windows potenziate dall'IA
- Posizionare le applicazioni in modo da sfruttare i vantaggi dell'ecosistema Windows

## Esempi di IA di Windows App SDK

Windows App SDK offre esempi completi che illustrano l'integrazione dell'IA con diversi framework e scenari di distribuzione. Questi esempi sono riferimenti essenziali per comprendere gli schemi di sviluppo dell'IA in Windows.

### Esempi di Windows AI Foundry

| Esempio | Framework | Ambito | Funzionalità principali |
|--------|-----------|------------|-------------|
| [cs-winui](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsAIFoundry/cs-winui) | C# WinUI 3 | Integrazione delle API di Windows AI | Applicazione WinUI completa che illustra le API di Windows AI, l'ottimizzazione ARM64 e la distribuzione con pacchetto |

**Tecnologie principali:**
- API di Windows AI
- Framework WinUI 3
- Ottimizzazione della piattaforma ARM64
- Compatibilità con i PC Copilot+
- Distribuzione di app con pacchetto

**Prerequisiti:**
- Windows 11; PC Copilot+ consigliato
- Visual Studio 2022
- Configurazione di compilazione ARM64
- Windows App SDK 1.8.1 o versione successiva

### Esempi di Windows ML

#### Esempi C++

| Esempio | Tipo | Ambito | Funzionalità principali |
|--------|------|------------|-------------|
| [CppConsoleDesktop](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | App console | Nozioni di base su Windows ML | Individuazione degli EP, opzioni della riga di comando, compilazione del modello |
| [CppConsoleDesktop.FrameworkDependent](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | App console | Distribuzione del framework | Runtime condiviso, ingombro di distribuzione ridotto |
| [CppConsoleDesktop.SelfContained](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | App console | Distribuzione autonoma | Distribuzione indipendente, senza dipendenze dal runtime |
| [CppConsoleDll](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | DLL | Utilizzo della libreria | WindowsML in una libreria condivisa, gestione della memoria |
| [CppResnetBuildDemo](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Demo | Esercitazione ResNet | Conversione del modello, compilazione degli EP, esercitazione Build 2025 |

#### Esempi C# Applicazioni console

**Applicazioni console**

| Esempio | Tipo | Ambito | Funzionalità principali |
|--------|------|------------|-------------|
| [CSharpConsoleDesktop](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs) | App console | Nozioni di base sull'integrazione C# Integrazione | Utilizzo di helper condivisi, interfaccia a riga di comando |
| [ResnetBuildDemoCS](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs) | Demo | Esercitazione ResNet | Conversione del modello, compilazione degli EP, esercitazione Build 2025 |

**Applicazioni GUI**

| Esempio | Framework | Ambito | Funzionalità principali |
|--------|-----------|------------|-------------|
| [cs-wpf](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-wpf) | WPF | GUI desktop | Classificazione delle immagini con interfaccia WPF |
| [cs-winforms](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-winforms) | Windows Forms | GUI tradizionale | Classificazione delle immagini con Windows Forms |
| [cs-winui](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-winui) | WinUI 3 | GUI moderna | Classificazione delle immagini con interfaccia WinUI 3 |

#### Esempi Python

| Esempio | Linguaggio | Ambito | Funzionalità principali |
|--------|----------|------------|-------------|
| [SqueezeNetPython](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/python) | Python | Classificazione delle immagini | Binding WinML per Python, elaborazione batch delle immagini |

### Prerequisiti degli esempi

**Requisiti di sistema:**
- PC con Windows 11 versione 24H2 (build 26100) o superiore
- Visual Studio 2022 con carichi di lavoro C++ e .NET
- Windows App SDK 1.8 o versione successiva
- Python 3.10-3.13 per gli esempi Python su dispositivi x64 e ARM64

**Requisiti specifici di Windows AI Foundry:**
- PC Copilot+ consigliato per prestazioni ottimali
- Configurazione di compilazione ARM64 per gli esempi di Windows AI
- È necessaria l'identità del pacchetto (le app non pacchettizzate non sono più supportate)

### Flusso di lavoro comune degli esempi

La maggior parte degli esempi di Windows ML segue questo schema standard:

1. **Inizializzare l'ambiente** - Creare l'ambiente ONNX Runtime
2. **Registrare i provider di esecuzione** - Individuare e registrare gli acceleratori hardware disponibili (CPU, GPU e NPU)
3. **Caricare il modello** - Caricare il modello ONNX ed eventualmente compilarlo per l'hardware di destinazione
4. **Preelaborare l'input** - Convertire le immagini/i dati nel formato di input del modello
5. **Eseguire l'inferenza** - Eseguire il modello e ottenere le previsioni
6. **Elaborare i risultati** - Applicare softmax e visualizzare le previsioni principali

### File di modello utilizzati

| Modello | Scopo | Incluso | Note |
|-------|---------|----------|-------|
| SqueezeNet | Classificazione leggera delle immagini | ✅ Incluso | Preaddestrato, pronto all'uso |
| ResNet-50 | Classificazione delle immagini ad alta accuratezza | ❌ Richiede la conversione | Usare [AI Toolkit](https://code.visualstudio.com/docs/intelligentapps/modelconversion) per la conversione |

### Supporto hardware

Tutti gli esempi rilevano e utilizzano automaticamente l'hardware disponibile:
- **CPU** - Supporto universale su tutti i dispositivi Windows
- **GPU** - Rilevamento automatico e ottimizzazione per l'hardware grafico disponibile
- **NPU** - Sfrutta le unità di elaborazione neurale sui dispositivi supportati (PC Copilot+)

## Componenti della piattaforma Windows AI Foundry

### 1. API di Windows AI

Le API di Windows AI offrono funzionalità di IA pronte all'uso basate su modelli sul dispositivo, ottimizzate per efficienza e prestazioni sui PC Copilot+ con una configurazione minima.

#### Categorie principali di API

**Modello linguistico Phi Silica**
- Modello linguistico compatto ma potente per la generazione di testo e il ragionamento
- Ottimizzato per inferenze in tempo reale con un consumo energetico minimo
- Supporto per la messa a punto personalizzata con tecniche LoRA
- Integrazione con la ricerca semantica e il recupero delle conoscenze di Windows

**API di visione artificiale**
- **Riconoscimento del testo (OCR)**: Estrae il testo dalle immagini con elevata accuratezza
- **Super-risoluzione delle immagini**: Ingrandisce le immagini usando modelli di IA locali
- **Segmentazione delle immagini**: Individua e isola oggetti specifici nelle immagini
- **Descrizione delle immagini**: Genera descrizioni testuali dettagliate dei contenuti visivi
- **Rimozione di oggetti**: Rimuove dalle immagini gli oggetti indesiderati tramite riempimento basato sull'IA

**Funzionalità multimodali**
- **Integrazione visione-linguaggio**: Combina la comprensione di testo e immagini
- **Ricerca semantica**: Abilita query in linguaggio naturale nei contenuti multimediali
- **Recupero delle conoscenze**: Crea esperienze di ricerca intelligenti con dati locali

### 2. Foundry Local

Foundry Local offre agli sviluppatori un accesso rapido a modelli linguistici open source pronti all'uso su Windows Silicon, con la possibilità di esplorare, testare, interagire e distribuire modelli nelle applicazioni locali.

#### Applicazioni di esempio di Foundry Local

Il [repository Foundry Local](https://github.com/microsoft/Foundry-Local/tree/main/samples) offre esempi completi per diversi linguaggi di programmazione e framework, che illustrano vari schemi di integrazione e casi d'uso.

| Esempio | Linguaggio/Framework | Ambito | Funzionalità principali |
|--------|-------------------|------------|-------------|
| [dotNET/rag](https://github.com/microsoft/Foundry-Local/tree/main/samples/dotNET/rag) | C# / .NET | Implementazione RAG | Integrazione con Semantic Kernel, archivio vettoriale Qdrant, embedding JINA, acquisizione di documenti, chat in streaming |
| [electron/foundry-chat](https://github.com/microsoft/Foundry-Local/tree/main/samples/electron/foundry-chat) | JavaScript / Electron | App di chat desktop | Chat multipiattaforma, passaggio tra modelli locali/e cloud, integrazione con OpenAI SDK, streaming in tempo reale |
| [js/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/js/hello-foundry-local) | JavaScript / Node.js | Integrazione di base | Uso semplice dell'SDK, inizializzazione del modello, funzionalità di chat di base |
| [python/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/python/hello-foundry-local) | Python | Integrazione di base | Uso dell'SDK Python, risposte in streaming, API compatibile con OpenAI |
| [rust/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/rust/hello-foundry-local) | Rust | Integrazione di sistema | Uso di basso livello dell'SDK, operazioni asincrone, client HTTP reqwest |

#### Categorie di esempi per caso d'uso

**RAG (Generazione aumentata dal recupero)**
- **dotNET/rag**: Implementazione RAG completa con Semantic Kernel, database vettoriale Qdrant ed embedding JINA
- **Architettura**: Acquisizione dei documenti → Suddivisione del testo in segmenti → Embedding vettoriali → Ricerca per similarità → Risposte basate sul contesto
- **Tecnologie**: Microsoft.SemanticKernel, Qdrant.Client, embedding BERT ONNX, completamento chat in streaming

**Applicazioni desktop**
- **electron/foundry-chat**: Applicazione di chat pronta per la produzione con passaggio tra modelli locali/e cloud
- **Funzionalità**: Selettore di modelli, risposte in streaming, gestione degli errori, distribuzione multipiattaforma
- **Architettura**: Processo principale Electron, comunicazione IPC, script preload sicuri

**Esempi di integrazione dell'SDK**
- **JavaScript (Node.js)**: Interazione di base con i modelli e risposte in streaming
- **Python**: Uso dell'API compatibile con OpenAI con streaming asincrono
- **Rust**: Integrazione di basso livello con reqwest e tokio per operazioni asincrone

#### Prerequisiti degli esempi di Foundry Local

**Requisiti di sistema:**
- Windows 11 con Foundry Local installato
- Node.js v16+ per JavaScript/esempi Electron
- .NET 8.0+ per C# esempi
- Python 3.10+ per gli esempi Python
- Rust 1.70+ per gli esempi Rust

**Installazione:**
```powershell
# Install Foundry Local
winget install Microsoft.FoundryLocal

# Verify installation
foundry --version
foundry model list
```

#### Configurazione specifica degli esempi

**Esempio RAG dotNET:**
```powershell
# Install required packages via NuGet
# Microsoft.SemanticKernel.Connectors.Onnx
# Microsoft.SemanticKernel.Connectors.Qdrant
# Qdrant.Client

# Start Qdrant vector database
docker run -p 6333:6333 qdrant/qdrant

# Run Jupyter notebook
jupyter notebook rag_foundrylocal_demo.ipynb
```

**Esempio di chat Electron:**
```powershell
# Set environment variables for cloud fallback
$env:YOUR_API_KEY="your-cloud-api-key"
$env:YOUR_ENDPOINT="your-cloud-endpoint"
$env:YOUR_MODEL_NAME="your-cloud-model"

# Install dependencies and run
npm install
npm start
```

**JavaScript/Python/Esempi Rust:**
```powershell
# Download model (confirmed Windows v2.5.0 small-chat alias)
foundry run qwen3-0.6b

# Run respective sample
node src/app.js          # JavaScript
python src/app.py        # Python
cargo run               # Rust
```

#### Funzionalità principali

**Catalogo dei modelli**
- Raccolta completa di modelli open source preottimizzati
- Modelli ottimizzati per CPU, GPU e NPU, pronti per la distribuzione
- Supporto per le famiglie di modelli più diffuse, tra cui Llama, Mistral e Phi, e per modelli specializzati per specifici ambiti

**Integrazione CLI**
- Interfaccia a riga di comando per la gestione e la distribuzione dei modelli
- Flussi di lavoro automatizzati per l'ottimizzazione e la quantizzazione
- Integrazione con gli ambienti di sviluppo e le pipeline CI più diffuse/CD

**Distribuzione locale**
- Funzionamento completamente offline, senza dipendenze dal cloud
- Supporto per formati e configurazioni personalizzati dei modelli
- Servizio efficiente dei modelli con ottimizzazione automatica per l'hardware

### 3. Windows ML

Windows ML è la piattaforma AI di base e il runtime di inferenza integrato in Windows, che consente agli sviluppatori di distribuire in modo efficiente modelli personalizzati nell'ampio ecosistema hardware Windows.

#### Vantaggi dell'architettura

**Supporto hardware universale**
- Ottimizzazione automatica per i chip AMD, Intel, NVIDIA e Qualcomm
- Supporto per l'esecuzione su CPU, GPU e NPU con commutazione trasparente
- Astrazione hardware che elimina il lavoro di ottimizzazione specifico per piattaforma

**Flessibilità dei modelli**
- Supporto per il formato di modello ONNX, con conversione automatica dai framework più diffusi
- Distribuzione di modelli personalizzati con prestazioni di livello produttivo
- Integrazione con le architetture esistenti delle applicazioni Windows

**Integrazione aziendale**
- Compatibilità con i framework di sicurezza e conformità di Windows
- Supporto per strumenti di distribuzione e gestione aziendale
- Integrazione con i sistemi di gestione e monitoraggio dei dispositivi Windows

## Flusso di lavoro di sviluppo

### Fase 1: configurazione dell'ambiente e degli strumenti

**Preparazione dell'ambiente di sviluppo**
1. Installa Visual Studio 2022 con i workload C++ e .NET
2. Installa Windows App SDK 1.8.1 o versione successiva
3. Configura gli strumenti CLI di Windows AI Foundry
4. Configura l'estensione AI Toolkit per Visual Studio Code
5. Predisponi strumenti di profilazione e monitoraggio delle prestazioni
6. Assicurati che la configurazione di compilazione ARM64 sia impostata per l'ottimizzazione per Copilot+ PC

**Configurazione del repository degli esempi**
1. Clona il repository [Windows App SDK Samples](https://github.com/microsoft/WindowsAppSDK-Samples)
2. Vai a `Samples/WindowsAIFoundry/cs-winui` per gli esempi delle API Windows AI
3. Vai a `Samples/WindowsML` per esempi completi di Windows ML
4. Consulta i [requisiti di compilazione](https://learn.microsoft.com/windows/apps/windows-app-sdk/system-requirements) per le piattaforme di destinazione

**Esplorazione di AI Dev Gallery**
- Esplora le applicazioni di esempio e le implementazioni di riferimento
- Prova le API Windows AI con dimostrazioni interattive
- Consulta il codice sorgente per scoprire le procedure consigliate e i modelli ricorrenti
- Individua gli esempi pertinenti al tuo caso d'uso specifico

### Fase 2: selezione e integrazione dei modelli

**Analisi dei requisiti**
- Definisci i requisiti funzionali per le funzionalità AI
- Stabilisci i vincoli di prestazione e gli obiettivi di ottimizzazione
- Valuta i requisiti di privacy e sicurezza
- Pianifica l'architettura di distribuzione e le strategie di scalabilità

**Valutazione dei modelli**
- Usa Foundry Local per provare modelli open source per il tuo caso d'uso
- Valuta le API Windows AI rispetto ai requisiti dei modelli personalizzati
- Valuta i compromessi tra dimensioni del modello, precisione e velocità di inferenza
- Crea prototipi di approcci d'integrazione con i modelli selezionati

### Fase 3: sviluppo dell'applicazione

**Integrazione di base**
- Implementa l'integrazione delle API Windows AI con una corretta gestione degli errori
- Progetta interfacce utente che tengano conto dei flussi di lavoro di elaborazione AI
- Implementa strategie di memorizzazione nella cache e di ottimizzazione per l'inferenza dei modelli
- Aggiungi telemetria e monitoraggio delle prestazioni delle operazioni AI

**Test e convalida**
- Verifica le applicazioni su diverse configurazioni hardware Windows
- Convalida le metriche delle prestazioni in diverse condizioni di carico
- Implementa test automatizzati per garantire l'affidabilità delle funzionalità AI
- Esegui test dell'esperienza utente con le funzionalità basate sull'AI

### Fase 4: ottimizzazione e distribuzione

**Ottimizzazione delle prestazioni**
- Profila le prestazioni dell'applicazione sulle configurazioni hardware di destinazione
- Ottimizza l'uso della memoria e le strategie di caricamento dei modelli
- Implementa comportamenti adattivi in base alle funzionalità hardware disponibili
- Ottimizza l'esperienza utente per i diversi scenari prestazionali

**Distribuzione in produzione**
- Crea pacchetti delle applicazioni con le dipendenze appropriate per i modelli AI
- Implementa meccanismi di aggiornamento per i modelli e la logica dell'applicazione
- Configura il monitoraggio e l'analisi per gli ambienti di produzione
- Pianifica le strategie di distribuzione per le implementazioni aziendali e consumer

## Esempi pratici di implementazione

### Esempio 1: applicazione intelligente per l'elaborazione di documenti

Crea un'applicazione Windows che elabora documenti usando diverse funzionalità AI:

**Tecnologie utilizzate:**
- Phi Silica per riassumere documenti e rispondere a domande
- API OCR per estrarre testo da documenti scansionati
- API di descrizione delle immagini per analizzare grafici e diagrammi
- Modelli ONNX personalizzati per classificare i documenti

**Approccio di implementazione:**
- Progetta un'architettura modulare con componenti AI collegabili
- Implementa l'elaborazione asincrona per grandi gruppi di documenti
- Aggiungi indicatori di avanzamento e supporto per l'annullamento delle operazioni di lunga durata
- Includi la funzionalità offline per l'elaborazione di documenti sensibili

### Esempio 2: sistema di gestione delle scorte per la vendita al dettaglio

Crea un sistema di gestione delle scorte basato sull'AI per applicazioni di vendita al dettaglio:

**Tecnologie utilizzate:**
- Segmentazione delle immagini per identificare i prodotti
- Modelli di visione personalizzati per classificare marchi e categorie
- Distribuzione tramite Foundry Local di modelli linguistici specializzati per la vendita al dettaglio
- Integrazione con i sistemi POS e di gestione delle scorte esistenti

**Approccio di implementazione:**
- Integra le telecamere per la scansione dei prodotti in tempo reale
- Implementa il riconoscimento di codici a barre e prodotti tramite immagini
- Aggiungi query in linguaggio naturale sulle scorte usando modelli linguistici locali
- Progetta un'architettura scalabile per la distribuzione in più punti vendita

### Esempio 3: assistente per la documentazione sanitaria

Sviluppa uno strumento per la documentazione sanitaria che tuteli la privacy:

**Tecnologie utilizzate:**
- Phi Silica per generare note mediche e fornire supporto alle decisioni cliniche
- OCR per digitalizzare le cartelle cliniche scritte a mano
- Modelli linguistici medici personalizzati distribuiti tramite Windows ML
- Archiviazione vettoriale locale per recuperare informazioni mediche

**Approccio di implementazione:**
- Assicura il funzionamento completamente offline per tutelare la privacy dei pazienti
- Implementa la convalida e i suggerimenti della terminologia medica
- Aggiungi la registrazione degli audit per la conformità normativa
- Progetta l'integrazione con i sistemi esistenti di cartelle cliniche elettroniche

## Strategie di ottimizzazione delle prestazioni

### Sviluppo consapevole dell'hardware

**Ottimizzazione per NPU**
- Progetta le applicazioni in modo che sfruttino le funzionalità NPU dei Copilot+ PC
- Implementa il fallback automatico alla GPU/e alla CPU sui dispositivi senza NPU
- Ottimizza i formati dei modelli per l'accelerazione specifica delle NPU
- Monitora l'utilizzo della NPU e le caratteristiche termiche

**Gestione della memoria**
- Implementa strategie efficienti per caricare i modelli e memorizzarli nella cache
- Usa la mappatura della memoria per ridurre il tempo di avvio dei modelli di grandi dimensioni
- Progetta applicazioni attente all'uso della memoria per i dispositivi con risorse limitate
- Implementa la quantizzazione dei modelli per ottimizzare la memoria

**Efficienza della batteria**
- Ottimizza le operazioni AI per ridurre al minimo il consumo energetico
- Implementa l'elaborazione adattiva in base allo stato della batteria
- Progetta un'elaborazione efficiente in background per le operazioni AI continue
- Usa strumenti di profilazione energetica per ottimizzare il consumo

### Considerazioni sulla scalabilità

**Multithreading**
- Progetta operazioni AI thread-safe per l'elaborazione simultanea
- Implementa una distribuzione efficiente del carico di lavoro tra i core disponibili
- Usa i modelli/async/await per operazioni AI non bloccanti
- Pianifica l'ottimizzazione del pool di thread per diverse configurazioni hardware

**Strategie di memorizzazione nella cache**
- Implementa una cache intelligente per le operazioni AI usate di frequente
- Progetta strategie di invalidazione della cache per gli aggiornamenti dei modelli
- Usa la cache persistente per le operazioni di preelaborazione onerose
- Implementa una cache distribuita per gli scenari multiutente

## Procedure consigliate per sicurezza e privacy

### Protezione dei dati

**Elaborazione locale**
- Assicurati che i dati sensibili non escano mai dal dispositivo locale
- Implementa un'archiviazione sicura per i modelli AI e i dati temporanei
- Usa le funzionalità di sicurezza di Windows per isolare le applicazioni
- Applica la crittografia ai modelli archiviati e ai risultati intermedi dell'elaborazione

**Sicurezza dei modelli**
- Convalida l'integrità dei modelli prima del caricamento e dell'esecuzione
- Implementa meccanismi sicuri per l'aggiornamento dei modelli
- Usa modelli firmati per impedire manomissioni
- Applica controlli di accesso ai file dei modelli e alla configurazione

### Considerazioni sulla conformità

**Conformità normativa**
- Progetta applicazioni che soddisfino i requisiti del GDPR, dell'HIPAA e di altre normative
- Implementa la registrazione degli audit per i processi decisionali dell'AI
- Fornisci funzionalità di trasparenza per i risultati generati dall'AI
- Consenti agli utenti di controllare l'elaborazione dei dati da parte dell'AI

**Sicurezza aziendale**
- Integra le applicazioni con i criteri di sicurezza aziendali di Windows
- Supporta la distribuzione gestita tramite strumenti di gestione aziendale
- Implementa controlli di accesso basati sui ruoli per le funzionalità AI
- Fornisci controlli amministrativi per le funzionalità AI

## Risoluzione dei problemi e debug

### Problemi di sviluppo comuni

**Problemi di configurazione della compilazione**
- Assicurati che gli esempi delle API Windows AI usino la configurazione della piattaforma ARM64
- Verifica la compatibilità della versione di Windows App SDK (È richiesta la versione 1.8.1 o successive)
- Verifica che l'identità del pacchetto sia configurata correttamente (richiesta per le API Windows AI)
- Verifica che gli strumenti di compilazione supportino la versione del framework di destinazione

**Problemi di caricamento dei modelli**
- Convalida la compatibilità dei modelli ONNX con Windows ML
- Verifica l'integrità dei file dei modelli e i requisiti di formato
- Verifica i requisiti delle funzionalità hardware per i modelli specifici
- Esegui il debug dei problemi di allocazione della memoria durante il caricamento dei modelli
- Assicurati che il provider di esecuzione sia registrato per l'accelerazione hardware

**Considerazioni sulle modalità di distribuzione**
- **Modalità self-contained**: Completamente supportata, ma con dimensioni di distribuzione maggiori
- **Modalità dipendente dal framework**: Ingombro minore, ma richiede un runtime condiviso
- **Applicazioni non pacchettizzate**: Non più supportate per le API Windows AI
- Usa `dotnet run -p:Platform=ARM64 -p:SelfContained=true` per la distribuzione ARM64 self-contained

**Problemi di prestazioni**
- Profila le prestazioni dell'applicazione con diverse configurazioni hardware
- Individua i colli di bottiglia nelle pipeline di elaborazione AI
- Ottimizza le operazioni di preelaborazione e postelaborazione dei dati
- Implementa il monitoraggio delle prestazioni e gli avvisi

**Difficoltà di integrazione**
- Esegui il debug dei problemi d'integrazione delle API gestendo correttamente gli errori
- Convalida i formati dei dati di input e i requisiti di preelaborazione
- Verifica con attenzione i casi limite e le condizioni di errore
- Implementa una registrazione completa per eseguire il debug dei problemi in produzione

### Strumenti e tecniche di debug

**Integrazione con Visual Studio**
- Usa il debugger di AI Toolkit per analizzare l'esecuzione dei modelli
- Implementa la profilazione delle prestazioni per le operazioni AI
- Esegui il debug delle operazioni AI asincrone gestendo correttamente le eccezioni
- Usa strumenti di profilazione della memoria per l'ottimizzazione

**Strumenti Windows AI Foundry**
- Sfrutta la CLI di Foundry Local per testare e convalidare i modelli
- Usa gli strumenti di test delle API Windows AI per verificare l'integrazione
- Implementa una registrazione personalizzata per monitorare le operazioni AI
- Crea test automatizzati per garantire l'affidabilità delle funzionalità AI

## Rendere le applicazioni pronte per il futuro

### Tecnologie emergenti

**Hardware di nuova generazione**
- Progetta applicazioni che sfruttino le future funzionalità NPU
- Pianifica l'aumento delle dimensioni e della complessità dei modelli
- Implementa architetture adattive per hardware in continua evoluzione
- Valuta algoritmi compatibili con il calcolo quantistico per garantire la compatibilità futura

**Funzionalità AI avanzate**
- Preparati all'integrazione dell'AI multimodale con un numero maggiore di tipi di dati
- Pianifica la collaborazione AI in tempo reale tra più dispositivi
- Progetta soluzioni per supportare l'apprendimento federato
- Valuta architetture di intelligenza ibride edge-cloud

### Apprendimento e adattamento continui

**Aggiornamenti dei modelli**
- Implementa meccanismi di aggiornamento dei modelli senza interruzioni
- Progetta applicazioni in grado di adattarsi alle funzionalità migliorate dei modelli
- Pianifica la compatibilità con le versioni precedenti dei modelli esistenti
- Implementa test/A/B per valutare le prestazioni dei modelli

**Evoluzione delle funzionalità**
- Progetta architetture modulari in grado di integrare nuove funzionalità AI
- Pianifica l'integrazione delle API Windows AI emergenti
- Implementa flag delle funzionalità per il rilascio graduale delle capacità
- Progetta interfacce utente che si adattino alle funzionalità AI migliorate

## Conclusione

Lo sviluppo di soluzioni Edge AI per Windows rappresenta la convergenza tra potenti funzionalità AI e la piattaforma Windows, robusta, sicura e scalabile. Acquisendo competenze nell'ecosistema Windows AI Foundry, gli sviluppatori possono creare applicazioni intelligenti che offrono esperienze utente eccezionali, rispettando al contempo i più elevati standard di privacy, sicurezza e prestazioni.

La combinazione di API Windows AI, Foundry Local e Windows ML offre una base senza pari per creare la prossima generazione di applicazioni Windows intelligenti. Con la continua evoluzione dell'AI, la piattaforma Windows assicura che le tue applicazioni possano stare al passo con le tecnologie emergenti, mantenendo compatibilità e prestazioni nell'eterogeneo ecosistema hardware Windows.

Che tu stia sviluppando applicazioni consumer, soluzioni aziendali o strumenti specializzati per specifici settori, lo sviluppo di soluzioni Edge AI per Windows ti consente di creare esperienze intelligenti, reattive e profondamente integrate, che sfruttano appieno il potenziale dei moderni dispositivi Windows.

## Risorse aggiuntive

### Documentazione e formazione
- [Documentazione di Windows AI Foundry](https://learn.microsoft.com/windows/ai/)
- [Riferimento delle API Windows AI](https://learn.microsoft.com/windows/ai/apis/)
- [Introduzione allo sviluppo di un'app con le API Windows AI](https://learn.microsoft.com/windows/ai/apis/model-setup)
- [Guida introduttiva a Foundry Local](https://learn.microsoft.com/windows/ai/foundry-local/get-started/)
- [Panoramica di Windows ML](https://learn.microsoft.com/windows/ai/new-windows-ml/overview/)
- [Requisiti di sistema di Windows App SDK](https://docs.microsoft.com/windows/apps/windows-app-sdk/system-requirements)
- [Configurazione dell'ambiente di sviluppo di Windows App SDK](https://docs.microsoft.com/windows/apps/windows-app-sdk/set-up-your-development-environment)
- 

### Repository di esempi e codice
- [Esempi di Windows App SDK - Windows AI Foundry](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsAIFoundry)
- [Esempi di Windows App SDK - Windows ML](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML)
- [Esempi di inferenza con ONNX Runtime](https://github.com/microsoft/onnxruntime-inference-examples)
- [Repository degli esempi di Windows App SDK](https://github.com/microsoft/WindowsAppSDK-Samples)

### Strumenti di sviluppo
- [AI Toolkit per Visual Studio Code](https://learn.microsoft.com/windows/ai/toolkit/)
- [AI Dev Gallery](https://learn.microsoft.com/windows/ai/ai-dev-gallery/)
- [Esempi Windows AI](https://learn.microsoft.com/windows/ai/samples/)
- [Strumenti di conversione dei modelli](https://code.visualstudio.com/docs/intelligentapps/modelconversion)

### Supporto tecnico
- [Documentazione di Windows ML](https://learn.microsoft.com/windows/ai/new-windows-ml/overview)
- [Documentazione di ONNX Runtime](https://onnxruntime.ai/docs/)
- [Documentazione di Windows App SDK](https://docs.microsoft.com/windows/apps/windows-app-sdk/)
- [Segnala problemi - Windows App SDK Samples](https://github.com/microsoft/WindowsAppSDK-Samples/issues)

### Community e supporto
- [Community degli sviluppatori Windows](https://developer.microsoft.com/en-us/windows/)
- [Blog di Windows AI Foundry](https://blogs.windows.com/windowsdeveloper/)
- [Formazione AI di Microsoft Learn](https://learn.microsoft.com/training/browse/?products=windows&subjects=artificial-intelligence)

---

*Questa guida è pensata per evolversi insieme al rapido progresso dell'ecosistema Windows AI. Gli aggiornamenti periodici garantiscono l'allineamento con le più recenti funzionalità della piattaforma e le procedure consigliate per lo sviluppo.*

[08. Approfondimento pratico su Microsoft Foundry Local - Toolkit completo per sviluppatori](../Module08/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->