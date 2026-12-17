# AI Toolkit per Visual Studio Code - Guida allo sviluppo di Edge AI

## Introduzione

Benvenuti nella guida completa all'uso di AI Toolkit per Visual Studio Code nello sviluppo di Edge AI. Man mano che l'intelligenza artificiale passa dal cloud computing centralizzato ai dispositivi edge distribuiti, gli sviluppatori hanno bisogno di strumenti integrati e potenti, in grado di affrontare le sfide specifiche della distribuzione edge: dai vincoli delle risorse ai requisiti di funzionamento offline.

AI Toolkit per Visual Studio Code colma questa lacuna offrendo un ambiente di sviluppo completo, progettato appositamente per creare, testare e ottimizzare applicazioni di IA che funzionano in modo efficiente sui dispositivi edge. Che si sviluppi per sensori IoT, dispositivi mobili, sistemi embedded o server edge, questo toolkit semplifica l'intero flusso di lavoro di sviluppo nel familiare ambiente VS Code.

Questa guida illustra i concetti essenziali, gli strumenti e le procedure consigliate per sfruttare AI Toolkit nei progetti di Edge AI, dalla selezione iniziale del modello fino alla distribuzione in produzione.

## Panoramica

AI Toolkit per Visual Studio Code è una potente estensione che semplifica lo sviluppo di agenti e la creazione di applicazioni di IA. Il toolkit offre funzionalità complete per esplorare, valutare e distribuire modelli di IA di provider come Microsoft Foundry Models, Anthropic, OpenAI e Google, supportando al contempo l'esecuzione locale dei modelli tramite ONNX e Ollama.

Ciò che distingue AI Toolkit è il suo approccio completo all'intero ciclo di vita dello sviluppo dell'IA. A differenza degli strumenti tradizionali per lo sviluppo dell'IA, incentrati su singoli aspetti, AI Toolkit offre un ambiente integrato che comprende individuazione dei modelli, sperimentazione, sviluppo di agenti, valutazione e distribuzione, tutto nel familiare ambiente VS Code.

La piattaforma è progettata appositamente per la prototipazione rapida e la distribuzione in produzione e offre funzionalità come la generazione di prompt, gli avvii rapidi, le integrazioni MCP (Model Context Protocol) senza interruzioni e ampie funzionalità di valutazione. Per lo sviluppo di Edge AI, questo significa poter creare, testare e ottimizzare in modo efficiente applicazioni di IA per scenari di distribuzione edge, mantenendo l'intero flusso di lavoro di sviluppo in VS Code.

## Obiettivi di apprendimento

Al termine di questa guida, sarai in grado di:

### Competenze fondamentali
- **Installare e configurare** AI Toolkit per Visual Studio Code per i flussi di lavoro di sviluppo di Edge AI
- **Esplorare e utilizzare** l'interfaccia di AI Toolkit, inclusi Catalogo modelli, Playground e Agent Builder
- **Selezionare e valutare** modelli di IA adatti alla distribuzione edge in base alle prestazioni e ai vincoli delle risorse
- **Convertire e ottimizzare** modelli usando il formato ONNX e tecniche di quantizzazione per dispositivi edge

### Competenze di sviluppo di Edge AI
- **Progettare e implementare** applicazioni di Edge AI usando l'ambiente di sviluppo integrato
- **Eseguire test sui modelli** in condizioni simili a quelle edge, utilizzando l'inferenza locale e il monitoraggio delle risorse
- **Creare e personalizzare** agenti di IA ottimizzati per scenari di distribuzione edge
- **Valutare le prestazioni dei modelli** utilizzando metriche pertinenti al edge computing (latenza, utilizzo della memoria, accuratezza)

### Ottimizzazione e distribuzione
- **Applicare quantizzazione e potatura** per ridurre le dimensioni dei modelli mantenendo prestazioni accettabili
- **Ottimizzare i modelli** per specifiche piattaforme hardware edge, inclusa l'accelerazione CPU, GPU e NPU
- **Applicare le procedure consigliate** per lo sviluppo di Edge AI, inclusa la gestione delle risorse e le strategie di fallback
- **Preparare modelli e applicazioni** per la distribuzione in produzione sui dispositivi edge

### Concetti avanzati di Edge AI
- **Integrare framework di Edge AI** tra cui ONNX Runtime, Windows ML e TensorFlow Lite
- **Implementare architetture multimodello** e scenari di apprendimento federato per ambienti edge
- **Risolvere i problemi comuni di Edge AI** tra cui vincoli di memoria, velocità di inferenza e compatibilità hardware
- **Progettare strategie di monitoraggio e registrazione** per applicazioni di Edge AI in produzione

### Applicazione pratica
- **Creare soluzioni Edge AI complete** dalla selezione dei modelli alla distribuzione
- **Dimostrare competenza** nei flussi di lavoro di sviluppo specifici per edge e nelle tecniche di ottimizzazione
- **Applicare i concetti appresi** a casi d'uso reali di Edge AI, incluse applicazioni IoT, mobili ed embedded
- **Valutare e confrontare** diverse strategie di distribuzione di Edge AI e i relativi compromessi

## Funzionalità chiave per lo sviluppo di Edge AI

### 1. Catalogo e individuazione dei modelli
- **Supporto multiprovider**: Esplora e accedi ai modelli di IA di Microsoft Foundry Models, Anthropic, OpenAI, Google e altri provider
- **Integrazione dei modelli locali**: Individuazione semplificata dei modelli ONNX e Ollama per la distribuzione edge
- **Microsoft Foundry Models**: Connettiti ai modelli distribuiti usando un endpoint di progetto Foundry e una chiave API oppure l'autenticazione Microsoft Entra
- **Confronto dei modelli**: Confronta i modelli affiancati per trovare il compromesso ottimale rispetto ai vincoli dei dispositivi edge

### 2. Playground interattivo
- **Ambiente di test interattivo**: Sperimenta rapidamente le funzionalità dei modelli in un ambiente controllato
- **Supporto multimodale**: Esegui test con immagini, testo e altri input tipici degli scenari edge
- **Sperimentazione in tempo reale**: Riscontri immediati sulle risposte e sulle prestazioni dei modelli
- **Ottimizzazione dei parametri**: Ottimizza i parametri dei modelli in base ai requisiti della distribuzione edge

### 3. Generatore (di agenti) di prompt
- **Generazione in linguaggio naturale**: Genera prompt iniziali a partire da descrizioni in linguaggio naturale
- **Ottimizzazione iterativa**: Migliora i prompt in base alle risposte e alle prestazioni dei modelli
- **Scomposizione delle attività**: Scomponi attività complesse con concatenamento di prompt e output strutturati
- **Supporto delle variabili**: Usa variabili nei prompt per ottenere un comportamento dinamico degli agenti
- **Generazione di codice per la produzione**: Genera codice pronto per la produzione e accelera lo sviluppo delle app

### 4. Esecuzione in blocco e valutazione
- **Test multimodello**: Esegui simultaneamente più prompt sui modelli selezionati
- **Test efficiente su larga scala**: Testa in modo efficiente diversi input e configurazioni
- **Casi di test personalizzati**: Esegui agenti con casi di test per convalidarne le funzionalità
- **Confronto delle prestazioni**: Confronta i risultati tra modelli e configurazioni diversi

### 5. Valutazione dei modelli con set di dati
- **Metriche standard**: Testa i modelli di IA usando valutatori integrati (punteggio F1, pertinenza, similarità, coerenza)
- **Valutatori personalizzati**: Crea metriche di valutazione personalizzate per casi d'uso specifici
- **Integrazione dei set di dati**: Testa i modelli su set di dati completi
- **Misurazione delle prestazioni**: Quantifica le prestazioni dei modelli per decidere sulla distribuzione edge

### 6. Funzionalità di fine-tuning
- **Personalizzazione dei modelli**: Personalizza i modelli per casi d'uso e ambiti specifici
- **Adattamento specializzato**: Adatta i modelli ad ambiti e requisiti specialistici
- **Ottimizzazione edge**: Esegui il fine-tuning dei modelli appositamente per i vincoli della distribuzione edge
- **Addestramento specifico per dominio**: Crea modelli su misura per casi d'uso edge specifici

### 7. Integrazione di strumenti MCP
- **Connettività con strumenti esterni**: Collega gli agenti a strumenti esterni tramite server Model Context Protocol
- **Azioni nel mondo reale**: Consenti agli agenti di interrogare database, accedere ad API o eseguire logiche personalizzate
- **Server MCP esistenti**: Usa strumenti tramite i protocolli (stdio) o (server-sent event) HTTP
- **Sviluppo di MCP personalizzato**: Crea e imposta nuovi server MCP con test in Agent Builder

### 8. Sviluppo e test degli agenti
- **Supporto alle chiamate di funzione**: Consenti agli agenti di richiamare dinamicamente funzioni esterne
- **Test di integrazione in tempo reale**: Testa le integrazioni con esecuzioni in tempo reale e uso di strumenti
- **Controllo delle versioni degli agenti**: Controllo delle versioni degli agenti con funzionalità di confronto dei risultati di valutazione
- **Debug e tracciamento**: Funzionalità di tracciamento locale e debug per lo sviluppo di agenti

## Flusso di lavoro per lo sviluppo di Edge AI

### Fase 1: individuazione e selezione dei modelli
1. **Esplorare il catalogo dei modelli**: Usa il catalogo dei modelli per trovare quelli adatti alla distribuzione edge
2. **Confrontare le prestazioni**: Valuta i modelli in base a dimensioni, accuratezza e velocità di inferenza
3. **Eseguire test in locale**: Usa modelli Ollama o ONNX per eseguire test in locale prima della distribuzione edge
4. **Valutare i requisiti delle risorse**: Determina le esigenze di memoria e di calcolo dei dispositivi edge di destinazione

### Fase 2: ottimizzazione dei modelli
1. **Convertire in ONNX**: Converti i modelli selezionati nel formato ONNX per la compatibilità edge
2. **Applicare la quantizzazione**: Riduci le dimensioni dei modelli con la quantizzazione INT8 o INT4
3. **Ottimizzazione hardware**: Ottimizza per l'hardware edge di destinazione (ARM, x86, acceleratori specializzati)
4. **Convalida delle prestazioni**: Verifica che i modelli ottimizzati mantengano un'accuratezza accettabile

### Fase 3: sviluppo delle applicazioni
1. **Progettazione degli agenti**: Usa Agent Builder per creare agenti di IA ottimizzati per edge
2. **Progettazione dei prompt**: Sviluppa prompt efficaci con modelli edge più piccoli
3. **Test di integrazione**: Testa gli agenti in condizioni edge simulate
4. **Generazione del codice**: Genera codice di produzione ottimizzato per la distribuzione edge

### Fase 4: valutazione e test
1. **Valutazione in batch**: Testa più configurazioni per trovare le impostazioni edge ottimali
2. **Profilazione delle prestazioni**: Analizza velocità di inferenza, utilizzo della memoria e accuratezza
3. **Simulazione edge**: Esegui test in condizioni simili all'ambiente di distribuzione edge di destinazione
4. **Test di stress**: Valuta le prestazioni in diverse condizioni di carico

### Fase 5: preparazione alla distribuzione
1. **Ottimizzazione finale**: Applica le ottimizzazioni finali in base ai risultati dei test
2. **Creazione del pacchetto di distribuzione**: Prepara modelli e codice per la distribuzione edge
3. **Documentazione**: Documenta i requisiti e la configurazione della distribuzione
4. **Configurazione del monitoraggio**: Prepara il monitoraggio e la registrazione per la distribuzione edge

## Destinatari dello sviluppo di Edge AI

### Sviluppatori di Edge AI
- Sviluppatori di applicazioni che creano dispositivi edge basati sull'IA e soluzioni IoT
- Sviluppatori di sistemi embedded che integrano funzionalità di IA in dispositivi con risorse limitate
- Sviluppatori di applicazioni mobili che creano app di IA eseguite direttamente su smartphone e tablet

### Ingegneri di Edge AI
- Ingegneri di IA che ottimizzano modelli per la distribuzione edge e gestiscono pipeline di inferenza
- Ingegneri DevOps che distribuiscono e gestiscono modelli di IA su infrastrutture edge distribuite
- Ingegneri delle prestazioni che ottimizzano i carichi di lavoro di IA in base ai vincoli dell'hardware edge

### Ricercatori e docenti
- Ricercatori di IA che sviluppano modelli e algoritmi efficienti per l'edge computing
- Docenti che insegnano i concetti di Edge AI e illustrano le tecniche di ottimizzazione
- Studenti che apprendono le sfide e le soluzioni della distribuzione di Edge AI

## Casi d'uso di Edge AI

### Dispositivi IoT intelligenti
- **Riconoscimento di immagini in tempo reale**: Distribuisci modelli di visione artificiale su telecamere e sensori IoT
- **Elaborazione vocale**: Implementa il riconoscimento vocale e l'elaborazione del linguaggio naturale su altoparlanti intelligenti
- **Manutenzione predittiva**: Esegui modelli di rilevamento delle anomalie su dispositivi edge industriali
- **Monitoraggio ambientale**: Distribuisci modelli di analisi dei dati dei sensori per applicazioni ambientali

### Applicazioni mobili ed embedded
- **Traduzione sul dispositivo**: Implementa modelli di traduzione linguistica che funzionano offline
- **Realtà aumentata**: Distribuisci il riconoscimento e il tracciamento di oggetti in tempo reale per applicazioni AR
- **Monitoraggio della salute**: Esegui modelli di analisi della salute su dispositivi indossabili e apparecchiature mediche
- **Sistemi autonomi**: Implementa modelli decisionali per droni, robot e veicoli

### Infrastruttura di edge computing
- **Data center edge**: Distribuisci modelli di IA nei data center edge per applicazioni a bassa latenza
- **Integrazione CDN**: Integra le funzionalità di elaborazione dell'IA nelle reti per la distribuzione di contenuti
- **Edge 5G**: Sfrutta l'edge computing 5G per applicazioni basate sull'IA
- **Fog computing**: Implementa l'elaborazione dell'IA negli ambienti di fog computing

## Installazione e configurazione

### Installazione dell'estensione
Installa l'estensione AI Toolkit direttamente da Visual Studio Code Marketplace:

**ID dell'estensione**: `ms-windows-ai-studio.windows-ai-studio`

**Metodi di installazione**:
1. **Visual Studio Code Marketplace**: Cerca "AI Toolkit" nella vista Estensioni
2. **Riga di comando**: `code --install-extension ms-windows-ai-studio.windows-ai-studio`
3. **Installazione diretta**: Scarica da [Visual Studio Code Marketplace](https://marketplace.visualstudio.com/items?itemName=ms-windows-ai-studio.windows-ai-studio)

### Prerequisiti per lo sviluppo di Edge AI
- **Visual Studio Code**: Si consiglia la versione più recente
- **Ambiente Python**: Python 3.8+ con le librerie di IA richieste
- **ONNX Runtime** (Facoltativo): per l'inferenza dei modelli ONNX
- **Ollama** (Facoltativo): per la distribuzione locale dei modelli
- **Strumenti di accelerazione hardware**: CUDA, OpenVINO o acceleratori specifici della piattaforma

### Configurazione iniziale
1. **Attivazione dell'estensione**: Apri VS Code e verifica che AI Toolkit compaia nella barra delle attività
2. **Configurazione dei provider di modelli**: Configura l'accesso a Microsoft Foundry Models, OpenAI, Anthropic o altri provider di modelli
3. **Ambiente locale**: Configura l'ambiente Python e installa i pacchetti richiesti
4. **Accelerazione hardware**: Configura l'accelerazione GPU/e NPU, se disponibile
5. **Integrazione MCP**: Configura i server Model Context Protocol, se necessario

### Elenco di controllo per la prima configurazione
- [ ] Estensione AI Toolkit installata e attivata
- [ ] Catalogo dei modelli accessibile e modelli individuabili
- [ ] Playground funzionante per testare i modelli
- [ ] Agent Builder accessibile per lo sviluppo dei prompt
- [ ] Ambiente di sviluppo locale configurato
- [ ] Accelerazione hardware (se disponibile) configurata correttamente

## Primi passi con AI Toolkit

### Guida rapida

Microsoft Foundry Models è il percorso cloud consigliato per questa guida. GitHub Models è stato ritirato il 30 luglio 2026, quindi il relativo Playground, catalogo e API di inferenza non sono più disponibili. Usa invece l'endpoint del progetto Foundry e una chiave API o l'autenticazione Microsoft Entra.

1. **Installazione**: Segui la [guida all'installazione](https://code.visualstudio.com/docs/intelligentapps/overview#_install-and-setup) per configurare AI Toolkit sul tuo dispositivo
2. **Individuazione dei modelli**: Nella visualizzazione ad albero dell'estensione, seleziona **CATALOGO > Modelli** per esplorare i modelli disponibili
3. **Connettersi a Foundry**: Nella vista Chat, seleziona **Gestisci modelli linguistici**, scegli **Aggiungi modelli** > **Azure**, e inserisci l'endpoint del progetto Foundry e la chiave API, come descritto nella guida alla migrazione.
4. **Test nel Playground**: Da qualsiasi scheda del modello, seleziona **Prova nel Playground** per iniziare a sperimentare le funzionalità del modello

L'endpoint del progetto Foundry e l'endpoint della risorsa compatibile con OpenAI sono URL diversi. Un endpoint di progetto ha il formato `https://<resource>.services.ai.azure.com/api/projects/<project>` ed è usato con l'SDK del progetto Foundry. L'SDK OpenAI si connette invece a `https://<resource>.openai.azure.com/openai/v1/`.

Ad esempio, l'SDK del progetto Foundry può usare l'autenticazione Microsoft Entra:

```python
import os
from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential

project = AIProjectClient(
    endpoint=os.environ["PROJECT_ENDPOINT"],
    credential=DefaultAzureCredential(),
)
openai = project.get_openai_client()
```

Per le applicazioni che usano direttamente l'SDK OpenAI, imposta `model` sul nome della distribuzione. Imposta `AZURE_INFERENCE_CREDENTIAL` sulla chiave API di Foundry oppure usa un provider di token Microsoft Entra.

**Criteri di revisione della distribuzione:** Questa revisione richiede almeno otto mesi di disponibilità a partire dal 12 dicembre 2026. Distribuisci solo una versione GA esatta di un modello Microsoft Foundry/versione/offerta/area geografica se le prove ufficiali sul ciclo di vita mostrano che non verrà deprecato prima del 12 agosto 2027. Consulta il [calendario di ritiro dei modelli Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) e la [disponibilità per area geografica](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability). Una data di ritiro successiva alla scadenza non dimostra che la data di deprecazione sia posteriore. Se le fonti non dimostrano la disponibilità richiesta, lascia la distribuzione come segnaposto e non dichiarare la conformità.

```python
import os
from openai import OpenAI

client = OpenAI(
    base_url="https://<resource>.openai.azure.com/openai/v1/",
    api_key=os.environ["AZURE_INFERENCE_CREDENTIAL"],
)

response = client.chat.completions.create(
    model="<deployment-name>",
    messages=[{"role": "user", "content": "Hello!"}],
)
print(response.choices[0].message.content)
```

In questo modo si mantiene il familiare flusso di lavoro dell'SDK OpenAI: l'endpoint della risorsa identifica la risorsa Foundry, la variabile di ambiente fornisce la chiave e `model` indica la distribuzione. Per i dettagli sulla migrazione, consulta [Eseguire la migrazione da GitHub Models a Microsoft Foundry Models](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/quickstart-github-models), [Introduzione all'SDK Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/quickstarts/get-started-code)e [Eseguire la migrazione all'SDK OpenAI](https://learn.microsoft.com/en-us/azure/foundry/how-to/model-inference-to-openai-migration).

### Sviluppo di IA edge passo dopo passo

#### Passaggio 1: esplorazione e selezione dei modelli
1. Apri la visualizzazione AI Toolkit nella barra delle attività di VS Code
2. Esplora il catalogo dei modelli per trovare quelli adatti alla distribuzione edge
3. Filtra per provider (Microsoft Foundry Models, ONNX, Ollama) in base ai requisiti edge
4. Usa **Prova nel Playground** per testare subito le funzionalità dei modelli

#### Passaggio 2: sviluppo di agenti
1. Usa **Prompt (Agent) Builder** per creare agenti IA ottimizzati per edge
2. Genera prompt iniziali usando descrizioni in linguaggio naturale
3. Itera e perfeziona i prompt in base alle risposte dei modelli
4. Integra strumenti MCP per potenziare le funzionalità degli agenti

#### Passaggio 3: test e valutazione
1. Usa **Esecuzione in blocco** per testare più prompt su modelli selezionati
2. Esegui gli agenti con casi di test per convalidarne il funzionamento
3. Valuta accuratezza e prestazioni usando metriche integrate o personalizzate
4. Confronta modelli e configurazioni diversi

#### Passaggio 4: ottimizzazione e messa a punto
1. Personalizza i modelli per casi d'uso edge specifici
2. Applica una messa a punto specifica del dominio
3. Ottimizza in base ai vincoli della distribuzione edge
4. Crea versioni e confronta configurazioni diverse degli agenti

#### Passaggio 5: preparazione della distribuzione
1. Genera codice pronto per la produzione con Agent Builder
2. Configura le connessioni al server MCP per l'uso in produzione
3. Prepara pacchetti di distribuzione per i dispositivi edge
4. Configura metriche di monitoraggio e valutazione

## Esempi per AI Toolkit 

Prova i nostri esempi
Gli [esempi di AI Toolkit](https://github.com/Azure-Samples/AI_Toolkit_Samples) sono pensati per aiutare sviluppatori e ricercatori a esplorare e implementare efficacemente soluzioni di IA. 

I nostri esempi includono:

Codice di esempio: esempi predefiniti che illustrano funzionalità di IA, come l'addestramento, la distribuzione o l'integrazione di modelli nelle applicazioni.
Documentazione: guide ed esercitazioni per aiutare gli utenti a comprendere le funzionalità di AI Toolkit e a usarle.
Prerequisiti

- Visual Studio Code
- AI Toolkit per Visual Studio Code
- Endpoint del progetto Microsoft Foundry
- Chiave API Foundry o autenticazione Microsoft Entra
- Foundry Local

## Procedure consigliate per lo sviluppo di IA edge

### Selezione dei modelli
- **Limiti di dimensione**: Scegli modelli che rientrino nei limiti di memoria dei dispositivi di destinazione
- **Velocità di inferenza**: Per le applicazioni in tempo reale, dai la priorità ai modelli con tempi di inferenza rapidi
- **Compromessi sull'accuratezza**: Bilancia l'accuratezza del modello con i vincoli delle risorse
- **Compatibilità dei formati**: Per la distribuzione edge, preferisci ONNX o formati ottimizzati per l'hardware

### Tecniche di ottimizzazione
- **Quantizzazione**: Usa la quantizzazione INT8 o INT4 per ridurre le dimensioni dei modelli e migliorarne la velocità
- **Potatura**: Rimuovi i parametri del modello non necessari per ridurre i requisiti computazionali
- **Distillazione della conoscenza**: Crea modelli più piccoli che mantengano le prestazioni di quelli più grandi
- **Accelerazione hardware**: Sfrutta NPU, GPU o acceleratori specializzati quando disponibili

### Flusso di lavoro di sviluppo
- **Test iterativi**: Durante lo sviluppo, esegui test frequenti in condizioni simili a quelle edge
- **Monitoraggio delle prestazioni**: Monitora costantemente l'uso delle risorse e la velocità di inferenza
- **Controllo delle versioni**: Tieni traccia delle versioni dei modelli e delle impostazioni di ottimizzazione
- **Documentazione**: Documenta tutte le decisioni di ottimizzazione e i compromessi sulle prestazioni

### Considerazioni sulla distribuzione
- **Monitoraggio delle risorse**: Monitora in produzione l'uso di memoria, CPU ed energia
- **Strategie di fallback**: Implementa meccanismi di fallback in caso di errori del modello
- **Meccanismi di aggiornamento**: Pianifica gli aggiornamenti dei modelli e la gestione delle versioni
- **Sicurezza**: Implementa misure di sicurezza appropriate per le applicazioni di IA edge

## Integrazione con framework di IA edge

### ONNX Runtime
- **Distribuzione multipiattaforma**: Distribuisci modelli ONNX su diverse piattaforme edge
- **Ottimizzazione hardware**: Sfrutta le ottimizzazioni di ONNX Runtime specifiche per l'hardware
- **Supporto per dispositivi mobili**: Usa ONNX Runtime Mobile per applicazioni su smartphone e tablet
- **Integrazione IoT**: Distribuisci su dispositivi IoT usando le distribuzioni leggere di ONNX Runtime

### Windows ML
- **Dispositivi Windows**: Ottimizza per PC e dispositivi edge basati su Windows
- **Accelerazione NPU**: Sfrutta le unità di elaborazione neurale sui dispositivi Windows
- **DirectML**: Usa DirectML per l'accelerazione GPU sulle piattaforme Windows
- **Integrazione UWP**: Integra con le applicazioni Universal Windows Platform

### TensorFlow Lite
- **Ottimizzazione per dispositivi mobili**: Distribuisci modelli TensorFlow Lite su dispositivi mobili e integrati
- **Delegati hardware**: Usa delegati hardware specializzati per l'accelerazione
- **Microcontrollori**: Distribuisci su microcontrollori usando TensorFlow Lite Micro
- **Supporto multipiattaforma**: Distribuisci su Android, iOS e sistemi Linux integrati

### Azure IoT Edge
- **Soluzione ibrida cloud-edge**: Combina l'addestramento nel cloud con l'inferenza edge
- **Distribuzione dei moduli**: Distribuisci i modelli di IA come moduli IoT Edge
- **Gestione dei dispositivi**: Gestisci da remoto i dispositivi edge e gli aggiornamenti dei modelli
- **Telemetria**: Raccogli dati sulle prestazioni e metriche dei modelli dalle distribuzioni edge

## Scenari avanzati di IA edge

### Distribuzione di più modelli
- **Ensemble di modelli**: Distribuisci più modelli per migliorare l'accuratezza o garantire ridondanza
- **Test/A/B**: Testa contemporaneamente modelli diversi sui dispositivi edge
- **Selezione dinamica**: Scegli i modelli in base alle condizioni correnti del dispositivo
- **Condivisione delle risorse**: Ottimizza l'uso delle risorse tra più modelli distribuiti

### Apprendimento federato
- **Addestramento distribuito**: Addestra modelli su più dispositivi edge
- **Tutela della privacy**: Mantieni localmente i dati di addestramento condividendo i miglioramenti dei modelli
- **Apprendimento collaborativo**: Consenti ai dispositivi di apprendere dalle esperienze collettive
- **Coordinamento edge-cloud**: Coordina l'apprendimento tra dispositivi edge e infrastruttura cloud

### Elaborazione in tempo reale
- **Elaborazione dei flussi**: Elabora flussi di dati continui sui dispositivi edge
- **Inferenza a bassa latenza**: Ottimizza per ridurre al minimo la latenza dell'inferenza
- **Elaborazione in batch**: Elabora in modo efficiente batch di dati sui dispositivi edge
- **Elaborazione adattiva**: Adatta l'elaborazione alle capacità correnti del dispositivo

## Risoluzione dei problemi nello sviluppo di IA edge

### Problemi comuni
- **Limiti di memoria**: Il modello è troppo grande per la memoria del dispositivo di destinazione
- **Velocità di inferenza**: L'inferenza del modello è troppo lenta per i requisiti in tempo reale
- **Riduzione dell'accuratezza**: L'ottimizzazione riduce l'accuratezza del modello in modo inaccettabile
- **Compatibilità hardware**: Il modello non è compatibile con l'hardware di destinazione

### Strategie di debug
- **Profilazione delle prestazioni**: Usa le funzionalità di tracciamento di AI Toolkit per individuare i colli di bottiglia
- **Monitoraggio delle risorse**: Monitora l'uso della memoria e della CPU durante lo sviluppo
- **Test incrementali**: Testa le ottimizzazioni in modo incrementale per isolare i problemi
- **Simulazione hardware**: Usa gli strumenti di sviluppo per simulare l'hardware di destinazione

### Soluzioni di ottimizzazione
- **Ulteriore quantizzazione**: Applica tecniche di quantizzazione più aggressive
- **Architettura del modello**: Valuta architetture di modelli diverse, ottimizzate per l'edge
- **Ottimizzazione del preelaborazione**: Ottimizza la preelaborazione dei dati in base ai vincoli edge
- **Ottimizzazione dell'inferenza**: Usa ottimizzazioni dell'inferenza specifiche per l'hardware

## Risorse e passaggi successivi

### Documentazione ufficiale
- [Documentazione per sviluppatori di AI Toolkit](https://aka.ms/AIToolkit/doc)
- [Guida all'installazione e alla configurazione](https://code.visualstudio.com/docs/intelligentapps/overview#_install-and-setup)
- [Documentazione delle app intelligenti di VS Code](https://code.visualstudio.com/docs/intelligentapps)
- [Eseguire la migrazione da GitHub Models a Microsoft Foundry Models](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/quickstart-github-models)
- [Endpoint di Microsoft Foundry Models](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/endpoints)
- [Calendario di ritiro dei modelli Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule)
- [Eseguire la migrazione da Azure AI Inference SDK a OpenAI SDK](https://learn.microsoft.com/en-us/azure/foundry/how-to/model-inference-to-openai-migration)
- [Introduzione all'SDK Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/quickstarts/get-started-code)
- [Model Context Protocol (MCP) Documentazione](https://modelcontextprotocol.io/)

### Community e supporto
- [Repository GitHub di AI Toolkit](https://github.com/microsoft/vscode-ai-toolkit)
- [Problemi e richieste di funzionalità su GitHub](https://aka.ms/AIToolkit/feedback)
- [Community Discord di Azure AI Foundry](https://aka.ms/azureaifoundry/discord)
- [Marketplace delle estensioni di VS Code](https://marketplace.visualstudio.com/items?itemName=ms-windows-ai-studio.windows-ai-studio)

### Risorse tecniche
- [Documentazione di ONNX Runtime](https://onnxruntime.ai/)
- [Documentazione di Ollama](https://ollama.ai/)
- [Documentazione di Windows ML](https://docs.microsoft.com/en-us/windows/ai/)
- [Documentazione di Azure AI Foundry](https://learn.microsoft.com/en-us/azure/ai-foundry/)

### Percorsi di apprendimento
- [Corso sui fondamenti dell'IA edge](../Module01/README.md)
- [Guida ai modelli linguistici di piccole dimensioni](../Module02/README.md)
- [Strategie di distribuzione edge](../Module03/README.md)
- [Sviluppo di IA edge per Windows](./windowdeveloper.md)

### Risorse aggiuntive
- **Statistiche del repository**: Oltre 1,8 mila stelle, oltre 150 fork, oltre 18 collaboratori
- **Licenza**: Licenza MIT
- **Sicurezza**: Si applicano i criteri di sicurezza Microsoft
- **Telemetria**: Rispetta le impostazioni di telemetria di VS Code

## Conclusione

AI Toolkit per Visual Studio Code è una piattaforma completa per lo sviluppo moderno di IA, che offre funzionalità semplificate per lo sviluppo di agenti particolarmente utili per le applicazioni di IA edge. Grazie al catalogo di modelli che supporta provider come Microsoft Foundry Models, Anthropic, OpenAI e Google, insieme all'esecuzione locale tramite ONNX e Ollama, il toolkit offre la flessibilità necessaria per diversi scenari di distribuzione edge.

Il punto di forza del toolkit è il suo approccio integrato: dalla scoperta dei modelli e dalla sperimentazione nel Playground allo sviluppo avanzato di agenti con Prompt Builder, alle funzionalità complete di valutazione e alla perfetta integrazione degli strumenti MCP. Per gli sviluppatori di IA edge, questo significa poter prototipare e testare rapidamente gli agenti IA prima della distribuzione edge, iterando velocemente e ottimizzando per ambienti con risorse limitate.

I principali vantaggi per lo sviluppo di IA edge includono:
- **Sperimentazione rapida**: Testa rapidamente modelli e agenti prima di procedere alla distribuzione edge
- **Flessibilità multiprovider**: Accedi a modelli provenienti da varie fonti per trovare le soluzioni edge ottimali
- **Sviluppo locale**: Esegui test con ONNX e Ollama per uno sviluppo offline e rispettoso della privacy
- **Pronto per la produzione**: Genera codice pronto per la produzione e integra strumenti esterni tramite MCP
- **Valutazione completa**: Usa metriche integrate e personalizzate per convalidare le prestazioni dell'IA edge

Con il passaggio sempre più marcato dell'IA verso scenari di distribuzione edge, AI Toolkit per VS Code offre l'ambiente di sviluppo e il flusso di lavoro necessari per creare, testare e ottimizzare applicazioni intelligenti per ambienti con risorse limitate. Che tu stia sviluppando soluzioni IoT, applicazioni di IA per dispositivi mobili o sistemi di intelligenza integrati, l'ampio insieme di funzionalità e il flusso di lavoro integrato del toolkit supportano l'intero ciclo di vita dello sviluppo di IA edge.

Grazie allo sviluppo costante e a una community attiva (oltre 1,8 mila stelle su GitHub), AI Toolkit rimane all'avanguardia tra gli strumenti di sviluppo di IA e continua a evolversi per soddisfare le esigenze degli sviluppatori moderni che creano soluzioni per scenari di distribuzione edge.

[Foundry Local successivo](./foundrylocal.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->