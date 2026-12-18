# Capitolo 07: esempi di EdgeAI

L'Edge AI rappresenta la convergenza tra intelligenza artificiale ed edge computing e consente di elaborare i dati in modo intelligente direttamente sui dispositivi, senza dipendere dalla connessione al cloud. Questo capitolo illustra cinque diverse implementazioni di EdgeAI su varie piattaforme e framework, mostrando la versatilità e la potenza dell'esecuzione di modelli AI all'edge.

## 1. EdgeAI su NVIDIA Jetson Orin Nano

NVIDIA Jetson Orin Nano rappresenta una svolta nell'ambito dell'edge computing AI accessibile: offre prestazioni AI fino a 67 TOPS in un formato compatto, grande quanto una carta di credito. Questa potente piattaforma di edge AI rende lo sviluppo di IA generativa accessibile tanto agli appassionati e agli studenti quanto agli sviluppatori professionisti.

### Funzionalità principali
- Offre prestazioni AI fino a 67 TOPS, un miglioramento di 1,7 volte rispetto al modello precedente
- 1024 core CUDA e fino a 32 core Tensor per l'elaborazione AI
- CPU Arm Cortex-A78AE v8.2 a 64 bit e 6 core, con frequenza massima di 1,5 GHz
- Al prezzo di soli $249, offre a sviluppatori, studenti e maker la piattaforma più conveniente e accessibile

### Applicazioni
Jetson Orin Nano è ideale per eseguire moderni modelli di IA generativa, tra cui vision transformer, modelli linguistici di grandi dimensioni e modelli visione-linguaggio. È progettato specificamente per i casi d'uso di IA generativa e ora consente di eseguire diversi LLM su un dispositivo palmare. Tra gli usi più diffusi figurano la robotica basata sull'IA, i droni intelligenti, le videocamere intelligenti e i dispositivi edge autonomi.

**Scopri di più**: [Il supercomputer Jetson Orin Nano di NVIDIA: la prossima grande novità nell'EdgeAI](https://medium.com/data-science-in-your-pocket/nvidias-jetson-orin-nano-supercomputer-the-next-big-thing-in-edgeai-e9eff687ae62)

## 2. EdgeAI nelle applicazioni mobili con .NET MAUI e ONNX Runtime GenAI

Questa soluzione mostra come integrare l'IA generativa e i modelli linguistici di grandi dimensioni (LLM) nelle applicazioni mobili multipiattaforma usando .NET MAUI (Multi-platform App UI) e ONNX Runtime GenAI. Questo approccio consente agli sviluppatori .NET di creare sofisticate applicazioni mobili basate sull'IA, eseguite in modo nativo su dispositivi Android e iOS.

### Funzionalità principali
- Basato sul framework .NET MAUI, offre un'unica codebase per applicazioni Android e iOS
- L'integrazione con ONNX Runtime GenAI consente di eseguire modelli di IA generativa direttamente sui dispositivi mobili
- Supporta vari acceleratori hardware progettati per dispositivi mobili, tra cui CPU, GPU e processori mobili specializzati per l'IA
- Ottimizzazioni specifiche per piattaforma, come CoreML per iOS e NNAPI per Android tramite ONNX Runtime
- Implementa l'intero ciclo dell'IA generativa, inclusi pre-elaborazione e post-elaborazione, inferenza, elaborazione dei logits, ricerca e campionamento, e gestione della cache KV

### Vantaggi per lo sviluppo
L'approccio .NET MAUI consente agli sviluppatori di sfruttare le competenze esistenti in C# e .NET per creare applicazioni AI multipiattaforma. Il framework ONNX Runtime GenAI supporta diverse architetture di modelli, tra cui Llama, Mistral, Phi, Gemma e molte altre. I kernel ARM64 ottimizzati accelerano la moltiplicazione di matrici quantizzate INT4, garantendo prestazioni efficienti sull'hardware mobile e mantenendo al contempo la familiare esperienza di sviluppo .NET.

### Casi d'uso
Questa soluzione è ideale per gli sviluppatori che desiderano creare applicazioni mobili basate sull'IA con tecnologie .NET, tra cui chatbot intelligenti, app di riconoscimento delle immagini, strumenti di traduzione linguistica e sistemi di raccomandazione personalizzati. Le applicazioni vengono eseguite interamente sul dispositivo, garantendo maggiore privacy e funzionamento offline.

**Scopri di più**: [Esempio di .NET MAUI e ONNX Runtime GenAI](https://github.com/microsoft/onnxruntime-genai/tree/jialli/genny-maui/examples/csharp/GennyMaui)

## 3. EdgeAI in Azure con Small Language Models Engine

La soluzione EdgeAI di Microsoft basata su Azure si concentra sulla distribuzione efficiente di modelli linguistici di piccole dimensioni (SLM) in ambienti ibridi cloud-edge. Questo approccio colma il divario tra i servizi AI su scala cloud e i requisiti di distribuzione edge.

### Vantaggi dell'architettura
- Integrazione perfetta con i servizi Azure AI
- Eseguire SLM/LLM e modelli multimodali sul dispositivo e nel cloud con ONNX Runtime
- Ottimizzato per distribuzioni su scala aziendale
- Supporto per aggiornamento e gestione continui dei modelli

### Casi d'uso
L'implementazione EdgeAI di Azure è ideale per gli scenari che richiedono distribuzioni AI di livello aziendale con funzionalità di gestione cloud. Tra questi rientrano l'elaborazione intelligente dei documenti, l'analisi in tempo reale e i flussi di lavoro ibridi di IA che sfruttano risorse di cloud computing ed edge computing.

**Scopri di più**: [Azure EdgeAI SLM Engine](https://github.com/microsoft/onnxruntime-genai/tree/main/examples/slm_engine)

## [4. EdgeAI con Windows ML](./windowdeveloper.md)

Windows ML è il runtime all'avanguardia di Microsoft, ottimizzato per un'inferenza efficiente dei modelli sul dispositivo e una distribuzione semplificata, e costituisce la base di Windows AI Foundry. Questa piattaforma consente agli sviluppatori di creare applicazioni Windows basate sull'IA che sfruttano appieno le capacità hardware dei PC.

### Funzionalità della piattaforma
- Funziona su tutti i PC Windows 11 con versione 24H2 (build 26100) o successive
- Funziona su tutti i PC con hardware x64 e ARM64, anche quelli privi di NPU o GPU
- Consente agli sviluppatori di usare i propri modelli e distribuirli in modo efficiente nell'intero ecosistema di partner hardware, tra cui AMD, Intel, NVIDIA e Qualcomm, su CPU, GPU e NPU
- Grazie alle API dell'infrastruttura, gli sviluppatori non devono più creare versioni separate dell'app per i diversi componenti hardware

### Vantaggi per gli sviluppatori
Windows ML astrae l'hardware e i provider di esecuzione, consentendoti di concentrarti sulla scrittura del codice. Inoltre, Windows ML si aggiorna automaticamente per supportare le più recenti NPU, GPU e CPU non appena vengono rilasciate. La piattaforma offre un framework unificato per lo sviluppo AI nell'eterogeneo ecosistema hardware Windows.

**Scopri di più**: 
- [Panoramica di Windows ML](https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/overview)
- [Guida allo sviluppo EdgeAI per Windows](./windowdeveloper.md) - Guida completa allo sviluppo di Edge AI per Windows

## [5. EdgeAI con le applicazioni Foundry Local](./foundrylocal.md)

Foundry Local consente agli sviluppatori Windows e Mac di creare applicazioni di generazione aumentata dal recupero (RAG) usando risorse locali in .NET e combinando modelli linguistici locali con funzionalità di ricerca semantica. Questo approccio offre soluzioni AI incentrate sulla privacy, che funzionano interamente su infrastrutture locali.

### Architettura tecnica
- Combina il modello linguistico Phi, gli embedding locali e Semantic Kernel per creare uno scenario RAG
- Usa gli embedding come vettori (array) di valori in virgola mobile che rappresentano i contenuti e il loro significato semantico
- Semantic Kernel funge da orchestratore principale, integrando Phi e Smart Components per creare una pipeline RAG fluida
- Supporto per database vettoriali locali, tra cui SQLite e Qdrant

### Vantaggi dell'implementazione
RAG, ovvero generazione aumentata dal recupero, è un modo sofisticato per dire «cerca alcune informazioni e inseriscile nel prompt». Questa implementazione locale garantisce la privacy dei dati e fornisce risposte intelligenti basate su basi di conoscenza personalizzate. È particolarmente utile negli scenari aziendali che richiedono sovranità dei dati e funzionamento offline.

**Scopri di più**: 
- [Foundry Local](./foundrylocal.md)
- [Esempi RAG di Foundry Local](https://github.com/microsoft/Foundry-Local/tree/main/samples/dotNET/rag)

### Windows Foundry Local

Microsoft Foundry Local fornisce un server REST compatibile con OpenAI, basato su ONNX Runtime, per eseguire modelli localmente su Windows. Di seguito trovi un riepilogo rapido e verificato; consulta la documentazione ufficiale per tutti i dettagli.

- Per iniziare: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- Architettura: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- Riferimento CLI: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- Guida completa a Windows in questo repository: [foundrylocal.md](./foundrylocal.md)

Installare o aggiornare su Windows (cmd.exe):
```cmd
winget install Microsoft.FoundryLocal
winget upgrade --id Microsoft.FoundryLocal
foundry --version
```

Esplora le categorie della CLI:
```cmd
foundry model --help
foundry server --help
foundry cache --help
```

Esegui un modello e individua l'endpoint dinamico:
```cmd
foundry run qwen3-0.6b
foundry server status
```

Nell'esempio Windows Foundry Local v2.5.0, `qwen3-0.6b` è l'alias della CLI. La disponibilità di modelli e varianti può dipendere dal dispositivo di destinazione; consulta la [guida Foundry Local](./foundrylocal.md) per i dettagli del catalogo.

Verifica REST rapida per elencare i modelli (sostituisci PORT con il valore restituito da status):
```cmd
curl -s http://localhost:PORT/v1/models
```

Suggerimenti:
- Integrazione SDK: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- Usa un tuo modello (compilazione): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## Risorse per lo sviluppo EdgeAI su Windows

Per gli sviluppatori che si rivolgono specificamente alla piattaforma Windows, abbiamo creato una guida completa che illustra l'intero ecosistema EdgeAI di Windows. Questa risorsa fornisce informazioni dettagliate su Windows AI Foundry, incluse API, strumenti e procedure consigliate per lo sviluppo EdgeAI su Windows.

### Piattaforma Windows AI Foundry
La piattaforma Windows AI Foundry offre una suite completa di strumenti e API progettata appositamente per lo sviluppo di Edge AI su dispositivi Windows. Include supporto specifico per hardware con accelerazione NPU, integrazione con Windows ML e tecniche di ottimizzazione specifiche per la piattaforma.

**Guida completa**: [Guida allo sviluppo EdgeAI per Windows](./windowdeveloper.md)

La guida illustra:
- Panoramica della piattaforma Windows AI Foundry e dei suoi componenti
- API Phi Silica per un'inferenza efficiente su hardware NPU
- API di Computer Vision per l'elaborazione delle immagini e l'OCR
- Integrazione e ottimizzazione del runtime Windows ML
- CLI Foundry Local per lo sviluppo e i test locali
- Strategie di ottimizzazione hardware per dispositivi Windows
- Esempi pratici di implementazione e procedure consigliate

### [AI Toolkit per lo sviluppo di Edge AI](./aitoolkit.md)
Per gli sviluppatori che usano Visual Studio Code, l'estensione AI Toolkit offre un ambiente di sviluppo completo, progettato appositamente per creare, testare e distribuire applicazioni Edge AI. Questo toolkit semplifica l'intero flusso di lavoro di sviluppo Edge AI all'interno di VS Code.

**Guida allo sviluppo**: [AI Toolkit per lo sviluppo di Edge AI](./aitoolkit.md)

La guida di AI Toolkit illustra:
- Ricerca e selezione di modelli per la distribuzione edge
- Flussi di lavoro per test e ottimizzazione locali
- Integrazione di ONNX e Ollama per modelli edge
- Tecniche di conversione e quantizzazione dei modelli
- Sviluppo di agenti per scenari edge
- Valutazione e monitoraggio delle prestazioni
- Preparazione alla distribuzione e procedure consigliate

## Conclusione

Queste cinque implementazioni EdgeAI dimostrano la maturità e la varietà delle soluzioni di edge AI disponibili oggi. Dai dispositivi edge con accelerazione hardware, come Jetson Orin Nano, ai framework software come ONNX Runtime GenAI e Windows ML, gli sviluppatori dispongono di possibilità senza precedenti per distribuire applicazioni intelligenti all'edge. 

Il filo conduttore di tutte queste piattaforme è la democratizzazione delle funzionalità AI, che rende l'apprendimento automatico avanzato accessibile a sviluppatori con diversi livelli di competenza e per molteplici casi d'uso. Che si tratti di creare applicazioni mobili, software desktop o sistemi embedded, queste soluzioni EdgeAI forniscono le basi per la prossima generazione di applicazioni intelligenti, che funzionano in modo efficiente e rispettoso della privacy all'edge.

Ogni piattaforma offre vantaggi specifici: Jetson Orin Nano per l'edge computing con accelerazione hardware, ONNX Runtime GenAI per lo sviluppo mobile multipiattaforma, Azure EdgeAI per l'integrazione aziendale tra cloud ed edge, Windows ML per le applicazioni native Windows e Foundry Local per implementazioni RAG incentrate sulla privacy. Insieme, costituiscono un ecosistema completo per lo sviluppo EdgeAI.

[AI Toolkit successivo](aitoolkit.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->