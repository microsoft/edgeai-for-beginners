# Capitolo 04: Conversione dei formati dei modelli e quantizzazione - Panoramica del capitolo

L’avvento dell’Edge AI ha reso la conversione dei formati dei modelli e la quantizzazione tecnologie essenziali per distribuire funzionalità avanzate di machine learning su dispositivi con risorse limitate. Questo capitolo completo offre una guida esaustiva per comprendere, implementare e ottimizzare i modelli per gli scenari di distribuzione edge.

## 📚 Struttura del capitolo e percorso di apprendimento

Questo capitolo è organizzato in sette sezioni progressive, ognuna delle quali si basa sulla precedente per offrire una comprensione completa dell’ottimizzazione dei modelli per l’edge computing:

---

## [Sezione 1: Fondamenti della conversione dei formati dei modelli e della quantizzazione](./01.Introduce.md)

### 🎯 Panoramica
Questa sezione introduttiva stabilisce il quadro teorico per l’ottimizzazione dei modelli negli ambienti di edge computing e illustra gli intervalli di quantizzazione, dalla precisione a 1 bit a quella a 8 bit, e le principali strategie di conversione dei formati.

**Argomenti principali:**
- Quadro di classificazione della precisione (precisione ultrabassa, bassa e media)
- Vantaggi e casi d’uso dei formati GGUF e ONNX
- Vantaggi della quantizzazione per l’efficienza operativa e la flessibilità di distribuzione
- Benchmark delle prestazioni e confronti dell’occupazione di memoria

**Obiettivi di apprendimento:**
- Comprendere gli intervalli e le classificazioni della quantizzazione
- Individuare le tecniche di conversione dei formati più appropriate
- Apprendere strategie di ottimizzazione avanzate per la distribuzione edge

---

## [Sezione 2: Guida all’implementazione di Llama.cpp](./02.Llamacpp.md)

### 🎯 Panoramica
Un tutorial completo per implementare Llama.cpp, un potente framework C++ che consente di eseguire in modo efficiente inferenze con modelli linguistici di grandi dimensioni, con una configurazione minima su diverse configurazioni hardware.

**Argomenti principali:**
- Installazione su Windows, macOS e Linux
- Conversione al formato GGUF e vari livelli di quantizzazione (Q2_K a Q8_0)
- Accelerazione hardware con CUDA, Metal, OpenCL e Vulkan
- Integrazione con Python e strategie di distribuzione in produzione

**Obiettivi di apprendimento:**
- Padroneggiare l’installazione multipiattaforma e la compilazione dai sorgenti
- Implementare tecniche di quantizzazione e ottimizzazione dei modelli
- Distribuire i modelli in modalità server con integrazione delle API REST

---

## [Sezione 3: Suite di ottimizzazione Microsoft Olive](./03.MicrosoftOlive.md)

### 🎯 Panoramica
Esplorazione di Microsoft Olive, un toolkit di ottimizzazione dei modelli consapevole dell’hardware con oltre 40 componenti di ottimizzazione integrati, progettato per la distribuzione di modelli di livello aziendale su diverse piattaforme hardware.

**Argomenti principali:**
- Funzionalità di ottimizzazione automatica con quantizzazione dinamica e statica
- Intelligenza consapevole dell’hardware per la distribuzione su CPU, GPU e NPU
- Supporto per i modelli più diffusi (Llama, Phi, Qwen, Gemma) pronto all’uso
- Integrazione aziendale con Azure ML e flussi di lavoro di produzione

**Obiettivi di apprendimento:**
- Sfruttare l’ottimizzazione automatizzata per diverse architetture di modelli
- Implementare strategie di distribuzione multipiattaforma
- Realizzare pipeline di ottimizzazione pronte per l’uso aziendale

---

## [Sezione 4: Suite di ottimizzazione del toolkit OpenVINO](./04.openvino.md)

### 🎯 Panoramica
Esplorazione completa del toolkit OpenVINO di Intel, una piattaforma open source per distribuire soluzioni AI ad alte prestazioni in ambienti cloud, on-premise ed edge, con funzionalità avanzate del Neural Network Compression Framework (NNCF) capabilities.

**Argomenti principali:**
- Distribuzione multipiattaforma con accelerazione hardware (CPU, GPU, VPU, acceleratori AI)
- Neural Network Compression Framework (NNCF) per la quantizzazione avanzata e il pruning
- OpenVINO GenAI per l’ottimizzazione e la distribuzione di modelli linguistici di grandi dimensioni
- Funzionalità di server di modelli di livello aziendale e strategie di distribuzione scalabili

**Obiettivi di apprendimento:**
- Padroneggiare i flussi di lavoro di conversione e ottimizzazione dei modelli OpenVINO
- Implementare tecniche di quantizzazione avanzate con NNCF
- Distribuire modelli ottimizzati su diverse piattaforme hardware con Model Server

---

## [Sezione 5: Approfondimento del framework Apple MLX](./05.AppleMLX.md)

### 🎯 Panoramica
Panoramica completa di Apple MLX, un framework innovativo progettato appositamente per il machine learning efficiente su Apple Silicon, con particolare attenzione alle funzionalità dei modelli linguistici di grandi dimensioni e alla distribuzione locale.

**Argomenti principali:**
- Vantaggi dell’architettura di memoria unificata e Metal Performance Shaders
- Supporto per i modelli LLaMA, Mistral, Phi-3, Qwen e Code Llama
- Fine-tuning LoRA per personalizzare i modelli in modo efficiente
- Integrazione con Hugging Face e supporto alla quantizzazione (a 4 e 8 bit)

**Obiettivi di apprendimento:**
- Padroneggiare l’ottimizzazione di Apple Silicon per la distribuzione di LLM
- Implementare tecniche di fine-tuning e personalizzazione dei modelli
- Creare applicazioni AI aziendali con funzionalità avanzate per la tutela della privacy

---

## [Sezione 6: Sintesi del flusso di lavoro di sviluppo Edge AI](./06.workflow-synthesis.md)

### 🎯 Panoramica
Sintesi completa di tutti i framework di ottimizzazione in flussi di lavoro unificati, matrici decisionali e best practice per la distribuzione di Edge AI pronta per la produzione su diverse piattaforme e per vari casi d’uso, inclusi gli ambienti mobili, desktop e cloud.

**Argomenti principali:**
- Architettura unificata del flusso di lavoro che integra più framework di ottimizzazione
- Alberi decisionali per la scelta dei framework e analisi dei compromessi sulle prestazioni
- Convalida della preparazione alla produzione e strategie complete di distribuzione
- Strategie per prepararsi alle evoluzioni dell’hardware e delle architetture dei modelli

**Obiettivi di apprendimento:**
- Padroneggiare la selezione sistematica dei framework in base a requisiti e vincoli
- Implementare pipeline Edge AI di livello produttivo con monitoraggio completo
- Progettare flussi di lavoro adattabili che evolvano con le nuove tecnologie e i nuovi requisiti

---

## [Sezione 7: Suite di ottimizzazione Qualcomm QNN](./07.QualcommQNN.md)

### 🎯 Panoramica
Esplorazione completa di Qualcomm QNN (Qualcomm Neural Network), un framework unificato per l’inferenza AI progettato per sfruttare l’architettura di calcolo eterogenea di Qualcomm, che include NPU Hexagon, GPU Adreno e CPU Kryo, per ottenere prestazioni ed efficienza energetica massime su dispositivi mobili ed edge.

**Argomenti principali:**
- Calcolo eterogeneo con accesso unificato a NPU, GPU e CPU
- Ottimizzazione consapevole dell’hardware per le piattaforme Snapdragon con distribuzione intelligente dei carichi di lavoro
- Tecniche di quantizzazione avanzate (INT8, INT16, precisione mista) per la distribuzione mobile
- Inferenza a basso consumo energetico, ottimizzata per dispositivi alimentati a batteria e applicazioni in tempo reale

**Obiettivi di apprendimento:**
- Padroneggiare l’accelerazione hardware Qualcomm per la distribuzione di AI su dispositivi mobili
- Implementare strategie di ottimizzazione a basso consumo per l’edge computing
- Distribuire modelli pronti per la produzione nell’ecosistema Qualcomm con prestazioni ottimali

---

## 🎯 Obiettivi di apprendimento del capitolo

Al termine di questo capitolo completo, i lettori saranno in grado di:

### **Competenze tecniche**
- Comprendere a fondo gli intervalli di quantizzazione e le relative applicazioni pratiche
- Acquisire esperienza pratica con più framework di ottimizzazione
- Sviluppare competenze per la distribuzione in produzione negli ambienti di edge computing

### **Comprensione strategica**
- Essere in grado di scegliere le ottimizzazioni tenendo conto dell’hardware
- Prendere decisioni consapevoli sui compromessi tra prestazioni
- Adottare strategie di distribuzione e monitoraggio pronte per l’uso aziendale

### **Benchmark delle prestazioni**

| Framework | Quantizzazione | Utilizzo della memoria | Miglioramento della velocità | Caso d’uso |
|-----------|-------------|--------------|-------------------|----------|
| Llama.cpp | Q4_K_M | ~4GB | 2-3x | Distribuzione multipiattaforma |
| Olive | INT4 | riduzione del 60-75% | 2-6x | Flussi di lavoro aziendali |
| OpenVINO | INT8/INT4 | riduzione del 50-75% | 2-5x | Ottimizzazione per hardware Intel |
| QNN | INT8/INT4 | riduzione del 50-80% | 5-15x | Dispositivi mobili Qualcomm/edge |
| MLX | 4 bit | ~4GB | 2-4x | Ottimizzazione per Apple Silicon |

## 🚀 Passi successivi e applicazioni avanzate

- [Laboratorio facoltativo: eseguire modelli linguistici quantizzati su NXP FRDM-i.MX95](./examples/frdm-imx95/README.md)
  Esegui un modello GGUF quantizzato sulla CPU ARM64 con llama.cpp e prova un
  benchmark ONNX separato con le impostazioni della CPU e del provider Neutron.

Questo capitolo fornisce solide basi per:
- Sviluppo di modelli personalizzati per domini specifici
- Ricerca sull’ottimizzazione dell’edge AI
- Sviluppo di applicazioni AI commerciali
- Distribuzioni di edge AI aziendale su larga scala

Le conoscenze acquisite in queste sette sezioni offrono un toolkit completo per orientarsi nel panorama in rapida evoluzione dell’ottimizzazione e della distribuzione dei modelli di edge AI.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->