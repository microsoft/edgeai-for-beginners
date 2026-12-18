# EdgeAI per principianti 


![Immagine di copertina del corso](../../translated_images/it/cover.eb18d1b9605d754b.webp)

[![Collaboratori su GitHub](https://img.shields.io/github/contributors/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/graphs/contributors)
[![Problemi GitHub](https://img.shields.io/github/issues/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/issues)
[![Richieste pull di GitHub](https://img.shields.io/github/issues-pr/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/pulls)
[![Le PR sono benvenute](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)

[![Fork GitHub](https://img.shields.io/github/forks/microsoft/edgeai-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/edgeai-for-beginners/fork)


[![Discord di Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Segui questi passaggi per iniziare a utilizzare queste risorse:

1. **Crea un fork del repository**: Fai clic su [![Fork GitHub](https://img.shields.io/github/forks/microsoft/edgeai-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/edgeai-for-beginners/fork)
2. **Clona il repository**:   `git clone https://github.com/microsoft/edgeai-for-beginners.git`
3. [**Unisciti a Discord di Azure AI Foundry e incontra esperti e altri sviluppatori**](https://discord.com/invite/ByRwuEEgH4)


### 🌐 Supporto multilingue

#### Traduzioni gestite con [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabo](../ar/README.md) | [Bengalese](../bn/README.md) | [Bulgaro](../bg/README.md) | [Birmano (Myanmar)](../my/README.md) | [Cinese (Semplificato)](../zh-CN/README.md) | [Cinese (Tradizionale, Hong Kong)](../zh-HK/README.md) | [Cinese (Tradizionale, Macao)](../zh-MO/README.md) | [Cinese (Tradizionale, Taiwan)](../zh-TW/README.md) | [Croato](../hr/README.md) | [Ceco](../cs/README.md) | [Danese](../da/README.md) | [Olandese](../nl/README.md) | [Estone](../et/README.md) | [Finlandese](../fi/README.md) | [Francese](../fr/README.md) | [Tedesco](../de/README.md) | [Greco](../el/README.md) | [Ebraico](../he/README.md) | [Hindi](../hi/README.md) | [Ungherese](../hu/README.md) | [Indonesiano](../id/README.md) | [Italiano](./README.md) | [Giapponese](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Coreano](../ko/README.md) | [Lituano](../lt/README.md) | [Malese](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepalese](../ne/README.md) | [Pidgin nigeriano](../pcm/README.md) | [Norvegese](../no/README.md) | [Persiano (Farsi)](../fa/README.md) | [Polacco](../pl/README.md) | [Portoghese (Brasile)](../pt-BR/README.md) | [Portoghese (Portogallo)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Rumeno](../ro/README.md) | [Russo](../ru/README.md) | [Serbo (Cirillico)](../sr/README.md) | [Slovacco](../sk/README.md) | [Sloveno](../sl/README.md) | [Spagnolo](../es/README.md) | [Swahili](../sw/README.md) | [Svedese](../sv/README.md) | [Tagalog (Filippino)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thailandese](../th/README.md) | [Turco](../tr/README.md) | [Ucraino](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamita](../vi/README.md)

> **Preferisci clonare in locale?**
>
> Questo repository include oltre 50 traduzioni, che aumentano notevolmente le dimensioni del download. Per clonarlo senza le traduzioni, usa sparse checkout:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/edgeai-for-beginners.git
> cd edgeai-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/edgeai-for-beginners.git
> cd edgeai-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> In questo modo avrai tutto ciò che ti serve per completare il corso, con un download molto più rapido.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

**Se desideri altre lingue, quelle supportate sono elencate [qui](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md)**
## Introduzione

Benvenuto in **EdgeAI per principianti** – il tuo percorso completo nel mondo trasformativo dell'intelligenza artificiale edge. Questo corso colma il divario tra le potenti capacità dell'IA e la sua implementazione pratica nel mondo reale sui dispositivi edge, consentendoti di sfruttare il potenziale dell'IA direttamente nel luogo in cui vengono generati i dati e devono essere prese le decisioni.

### Cosa imparerai

Questo corso ti guiderà dai concetti fondamentali alle implementazioni pronte per la produzione, trattando:
- **Modelli linguistici di piccole dimensioni (SLM)** ottimizzati per l'implementazione edge
- **Ottimizzazione consapevole dell'hardware** su piattaforme diverse
- **Inferenza in tempo reale** con funzionalità che tutelano la privacy
- **Distribuzione in produzione** strategie per applicazioni aziendali

### Perché l'EdgeAI è importante

L'IA edge rappresenta un cambiamento di paradigma che affronta sfide moderne fondamentali:
- **Privacy e sicurezza**: Elabora localmente i dati sensibili senza esporli al cloud
- **Prestazioni in tempo reale**: Elimina la latenza di rete per le applicazioni sensibili ai tempi
- **Efficienza dei costi**: Riduci le spese per la larghezza di banda e il calcolo nel cloud
- **Operazioni resilienti**: Mantieni le funzionalità durante le interruzioni di rete
- **Conformità normativa**: Rispetta i requisiti di sovranità dei dati

### IA edge

L'IA edge consiste nell'eseguire algoritmi di IA e modelli linguistici localmente sull'hardware, vicino al punto in cui vengono generati i dati, senza affidarsi alle risorse cloud per l'inferenza. Riduce la latenza, migliora la privacy e consente di prendere decisioni in tempo reale.

### Principi fondamentali:
- **Inferenza sul dispositivo**: I modelli di IA vengono eseguiti sui dispositivi edge (telefoni, router, microcontrollori, PC industriali)
- **Funzionamento offline**: Funziona senza una connessione Internet permanente
- **Bassa latenza**: Risposte immediate adatte ai sistemi in tempo reale
- **Sovranità dei dati**: Mantiene localmente i dati sensibili, migliorando sicurezza e conformità

### Modelli linguistici di piccole dimensioni (SLM)

Gli SLM come Phi-4, Mistral-7B e Gemma sono versioni ottimizzate di LLM più grandi, addestrate o distillate per offrire:
- **Ingombro di memoria ridotto**: Uso efficiente della memoria limitata dei dispositivi edge
- **Minore fabbisogno computazionale**: Ottimizzazione per le prestazioni di CPU e GPU edge
- **Avvio più rapido**: Inizializzazione rapida per applicazioni reattive

Consentono funzionalità NLP avanzate rispettando i vincoli di:
- **Sistemi embedded**: Dispositivi IoT e controller industriali
- **Dispositivi mobili**: Smartphone e tablet con funzionalità offline
- **Dispositivi IoT**: Sensori e dispositivi intelligenti con risorse limitate
- **Server edge**: Unità di elaborazione locali con risorse GPU limitate
- **Computer personali**: Scenari di distribuzione su computer desktop e portatili

## Moduli del corso e navigazione

| Modulo | Argomento | Area di interesse | Contenuti principali | Livello | Durata |
|--------|-------|------------|-------------|--------|----------|
| [📖 00 ](./introduction.md) | [Introduzione all'EdgeAI](./introduction.md) | Fondamenti e contesto | Panoramica sull'EdgeAI • Applicazioni industriali • Introduzione agli SLM • Obiettivi di apprendimento | Principiante | 1-2 ore |
| [📚 01](../../Module01) | [Fondamenti di EdgeAI](./Module01/README.md) | Confronto tra IA cloud e IA edge | Fondamenti di EdgeAI • Casi di studio reali • Guida all'implementazione • Distribuzione edge | Principiante | 3-4 ore |
| [🧠 02](../../Module02) | [Fondamenti dei modelli SLM](./Module02/README.md) | Famiglie di modelli e architettura | Famiglia Phi • Famiglia Qwen • Famiglia Gemma • BitNET • μModel • Phi-Silica | Principiante | 4-5 ore |
| [🚀 03](../../Module03) | [Esercitazioni sulla distribuzione degli SLM](./Module03/README.md) | Distribuzione locale e cloud | Approfondimento • Ambiente locale • Distribuzione nel cloud | Intermedio | 4-5 ore |
| [⚙️ 04](../../Module04) | [Kit di strumenti per l'ottimizzazione dei modelli](./Module04/README.md) | Ottimizzazione multipiattaforma | Introduzione • Llama.cpp • Microsoft Olive • OpenVINO • Apple MLX • Sintesi del flusso di lavoro | Intermedio | 5-6 ore |
| [🔧 05](../../Module05) | [SLMOps in produzione](./Module05/README.md) | Operazioni in produzione | Introduzione a SLMOps • Distillazione dei modelli • Fine-tuning • Distribuzione in produzione | Avanzato | 5-6 ore |
| [🤖 06](../../Module06) | [Agenti IA e chiamate di funzioni](./Module06/README.md) | Framework per agenti e MCP | Introduzione agli agenti • Chiamate di funzioni • Model Context Protocol | Avanzato | 4-5 ore |
| [💻 07](../../Module07) | [Implementazione su piattaforme](./Module07/README.md) | Esempi multipiattaforma | AI Toolkit • Foundry Local • Sviluppo per Windows | Avanzato | 3-4 ore |
| [🏭 08](../../Module08) | [Kit di strumenti Foundry Local](./Module08/README.md) | Esempi pronti per la produzione | Applicazioni di esempio (vedi i dettagli qui sotto) | Esperto | Variabile; consulta le stime per sezione |

### 🏭 **Modulo 08: Applicazioni di esempio**

- [01: Avvio rapido di chat REST](./Module08/samples/01/README.md)
- [02: Integrazione con OpenAI SDK](./Module08/samples/02/README.md)
- [03: Individuazione e benchmarking dei modelli](./Module08/samples/03/README.md)
- [04: Applicazione RAG con Chainlit](./Module08/samples/04/README.md)
- [05: Orchestrazione multi-agente](./Module08/samples/05/README.md)
- [06: Router di modelli come strumenti](./Module08/samples/06/README.md)
- [07: Client API diretto](./Module08/samples/07/README.md)
- [08: App di chat per Windows 11](./Module08/samples/08/README.md)
- [09: Sistema multi-agente avanzato](./Module08/samples/09/README.md)
- [10: Framework Foundry Tools](./Module08/samples/10/README.md)

### 🎓 **Workshop: percorso di apprendimento pratico**

Materiali completi per un workshop pratico con implementazioni pronte per la produzione:

- **[Guida al workshop](./Workshop/Readme.md)** - Obiettivi e risultati di apprendimento completi e guida alle risorse
- **Esempi Python** (6 sessioni) - Aggiornati con best practice, gestione degli errori e documentazione completa
- **Notebook Jupyter** (8 interattivi) - Tutorial passo passo con benchmark e monitoraggio delle prestazioni
- **Guide alle sessioni** - Guide dettagliate in Markdown per ogni sessione del workshop
- **Strumenti di convalida** - Script per verificare la qualità del codice ed eseguire smoke test

**Cosa realizzerai:**
- Applicazioni di chat IA locali con supporto allo streaming
- Pipeline RAG con valutazione della qualità (RAGAS)
- Strumenti di benchmarking e confronto multi-modello
- Sistemi di orchestrazione multi-agente
- Instradamento intelligente dei modelli con selezione basata sulle attività

### 🎙️ **Workshop Agentic pratico: lo studio podcast IA**

Crea da zero una pipeline di produzione podcast basata sull'IA! Questo workshop immersivo ti insegna a creare un sistema multi-agente completo che trasforma le idee in episodi podcast professionali.

**[🎬 Inizia il workshop dello studio podcast IA](./WorkshopForAgentic/README.md)**

**La tua missione**: Lancia «Future Bytes», un podcast tecnologico interamente basato su agenti IA che costruirai tu stesso. Nessuna dipendenza dal cloud, nessun costo API: tutto viene eseguito localmente sul tuo computer.

**Cosa lo rende unico:**
- **🤖 Orchestrazione multi-agente reale** - Crea agenti IA specializzati che svolgono ricerche, scrivono e producono audio
- **🎯 Pipeline di produzione completa** - Dalla scelta dell'argomento all'audio finale del podcast
- **💻 Distribuzione interamente locale** - Utilizza Ollama e modelli locali (Qwen-3-8B) per garantire privacy e controllo completi
- **🎤 Integrazione della sintesi vocale** - Trasforma gli script in conversazioni naturali con più interlocutori
- **✋ Flussi di lavoro con intervento umano** - I passaggi di approvazione garantiscono la qualità mantenendo l'automazione

**Percorso di apprendimento in tre atti:**

| Atto | Obiettivo | Competenze chiave | Durata |
|-----|-------|------------|----------|
| **[Atto 1: incontra i tuoi assistenti IA](./WorkshopForAgentic/md/01.BuildAIAgentWithSLM.md)** | Crea il tuo primo agente IA | Integrazione di strumenti • Ricerca sul Web • Risoluzione dei problemi • Ragionamento agentico | 2-3 ore |
| **[Atto 2: assembla il tuo team di produzione](./WorkshopForAgentic/md/02.AIAgentOrchestrationAndWorkflows.md)** | Orchestra più agenti | Coordinamento del team • Flussi di approvazione • Interfaccia DevUI • Supervisione umana | 3-4 ore |
| **[Atto 3: dai vita al tuo podcast](./WorkshopForAgentic/md/03.Multi-SpeakerPodcastGenerationWithVibeVoice.md)** | Genera l'audio del podcast | Sintesi vocale • Sintesi con più interlocutori • Audio di lunga durata • Automazione completa | 2-3 ore |

**Tecnologie utilizzate:**
- **Microsoft Agent Framework** - Orchestrazione e coordinamento multi-agente
- **Ollama** - Ambiente di esecuzione locale dei modelli IA (non richiede il cloud)
- **Qwen-3-8B** - Modello linguistico open source ottimizzato per attività agentiche
- **API di sintesi vocale** - Sintesi vocale naturale per la generazione di podcast

**Supporto hardware:**
- ✅ **Modalità CPU** - Funziona su qualsiasi computer moderno (Sono consigliati almeno 8 GB di RAM)
- 🚀 **Accelerazione GPU** - Inferenza notevolmente più veloce con GPU NVIDIA/e AMD
- ⚡ **Supporto NPU** - Accelerazione di nuova generazione tramite unità di elaborazione neurale

**Ideale per:**
- Sviluppatori che imparano a usare i sistemi IA multi-agente
- Chiunque sia interessato all'automazione e ai flussi di lavoro con l'IA
- Creatori di contenuti interessati alla produzione assistita dall'IA
- Studenti che approfondiscono modelli pratici di orchestrazione dell'IA

**Inizia a creare**: [🎙️ Workshop AI Podcast Studio →](./WorkshopForAgentic/README.md)

### 📊 **Riepilogo del percorso di apprendimento**
- **Percorso per principianti**: Moduli 01-02, dedicati ai fondamenti dell'Edge AI e alle famiglie di modelli SLM
- **Percorso intermedio**: Moduli 03-04, dedicati alla distribuzione locale e nel cloud e all'ottimizzazione dei modelli
- **Percorso avanzato**: Moduli 05-07, dedicati a SLMOps, agli agenti IA e all'implementazione della piattaforma
- **Percorso esperto**: Modulo 08, con dieci esempi di Foundry Local

## Cosa realizzerai

### 🎯 Competenze fondamentali
- **Architettura Edge AI**: Progetta sistemi IA con priorità all'elaborazione locale e integrati con il cloud
- **Ottimizzazione dei modelli**: Quantizza e comprimi i modelli per la distribuzione edge, quindi misura qualità e prestazioni sul dispositivo di destinazione
- **Distribuzione multipiattaforma**: Sistemi Windows, mobili, embedded e ibridi cloud-edge
- **Operazioni in produzione**: Monitoraggio, scalabilità e manutenzione dell'IA edge in produzione

### 🏗️ Progetti pratici
- **App di chat con Foundry Local**: Applicazione nativa per Windows 11 con cambio di modello
- **Sistemi multi-agente**: Coordinatore con agenti specializzati per flussi di lavoro complessi  
- **Applicazioni RAG**: Elaborazione locale di documenti con ricerca vettoriale
- **Router di modelli**: Selezione intelligente tra modelli in base all'analisi dell'attività
- **Framework API**: Client pronti per la produzione con streaming e monitoraggio dello stato di integrità
- **Strumenti multipiattaforma**: LangChain/Modelli di integrazione di Semantic Kernel

### 🏢 Applicazioni industriali
**Produzione** • **Assistenza sanitaria** • **Veicoli autonomi** • **Città intelligenti** • **App per dispositivi mobili**

## Guida rapida

**Percorso di apprendimento consigliato** (il tempo dipende dai moduli, dagli esempi e dagli esercizi scelti):

0. **📖 Introduzione** ([Introduction.md](./introduction.md)): Fondamenti di EdgeAI + contesto industriale + struttura del percorso di apprendimento
1. **📚 Fondamenti** (Moduli 01-02): Concetti di EdgeAI + famiglie di modelli SLM
2. **⚙️ Ottimizzazione** (Moduli 03-04): Framework di distribuzione + quantizzazione  
3. **🚀 Produzione** (Moduli 05-06): SLMOps + agenti IA + chiamate di funzione
4. **💻 Implementazione** (Moduli 07-08): Esempi della piattaforma + toolkit Foundry Local

Ogni modulo include teoria, esercitazioni pratiche ed esempi di codice pronti per la produzione.

## Impatto professionale

**Ruoli tecnici**: Architetto di soluzioni EdgeAI • Ingegnere ML (Edge) • Sviluppatore di IA per IoT • Sviluppatore di IA per dispositivi mobili

**Settori industriali**: Produzione 4.0 • Tecnologie sanitarie • Sistemi autonomi • FinTech • Elettronica di consumo

**Progetti per il portfolio**: Sistemi multi-agente • App RAG pronte per la produzione • Distribuzione multipiattaforma • Ottimizzazione delle prestazioni

## Struttura del repository

```
edgeai-for-beginners/
├── 📖 introduction.md  # Foundation: EdgeAI Overview & Learning Framework
├── 📚 Module01-04/     # Fundamentals → SLMs → Deployment → Optimization  
├── 🔧 Module05-06/     # SLMOps → AI Agents → Function Calling
├── 💻 Module07/        # Platform Samples (VS Code, Windows, Jetson, Mobile)
├── 🏭 Module08/        # Foundry Local Toolkit + 10 Comprehensive Samples
│   ├── samples/01-06/  # Foundation: REST, SDK, RAG, Agents, Routing
│   └── samples/07-10/  # Advanced: API Client, Windows App, Enterprise Agents, Tools
├── 🌐 translations/    # Multi-language support (50+ languages)
└── 📋 STUDY_GUIDE.md   # Structured learning paths & time allocation
```

## Punti salienti del corso

✅ **Apprendimento progressivo**: Teoria → Pratica → Distribuzione in produzione  
✅ **Casi di studio reali**: Microsoft, Japan Airlines, implementazioni aziendali  
✅ **Esempi pratici**: 10 esempi di Foundry Local, 6 sessioni Python del workshop e 8 notebook
✅ **Focus sulle prestazioni**: Misura la qualità del modello, la latenza e l'uso delle risorse sul dispositivo di destinazione
✅ **Multipiattaforma**: Windows, dispositivi mobili, sistemi embedded, sistemi ibridi cloud-edge  
✅ **Pronto per la produzione**: Framework di monitoraggio, scalabilità, sicurezza e conformità

📖 **[Guida allo studio disponibile](STUDY_GUIDE.md)**: Percorsi di apprendimento strutturati e strumenti di autovalutazione; scegli le attività in base al tempo a tua disposizione.

---

**EdgeAI rappresenta il futuro della distribuzione dell'IA**: con priorità all'elaborazione locale, rispettosa della privacy ed efficiente. Padroneggia queste competenze per creare la nuova generazione di applicazioni intelligenti.

## Altri corsi

Il nostro team realizza altri corsi! Scopri:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j per principianti](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js per principianti](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain per principianti](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Agenti
[![AZD per principianti](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI per principianti](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP per principianti](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Agenti IA per principianti](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Serie sull'IA generativa
[![IA generativa per principianti](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![IA generativa (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![IA generativa (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![IA generativa (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Apprendimento fondamentale
[![ML per principianti](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Data science per principianti](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![IA per principianti](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Sicurezza informatica per principianti](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Sviluppo Web per principianti](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT per principianti](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![Sviluppo XR per principianti](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Serie Copilot
[![Copilot per la programmazione in coppia con l'IA](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot per C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Avventura con Copilot](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

## Richiedere assistenza

Se hai difficoltà o domande sulla creazione di app IA, unisciti a:

[![Discord di Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Se hai commenti sui prodotti o riscontri errori durante lo sviluppo, visita:

[![Forum per sviluppatori di Microsoft Foundry](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->