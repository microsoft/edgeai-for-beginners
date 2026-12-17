# Registro delle modifiche

Qui sono documentate tutte le modifiche più rilevanti a EdgeAI for Beginners. Questo progetto usa voci basate sulle date e lo stile Keep a Changelog (Aggiunto, Modificato, Corretto, Rimosso, Documentazione, Spostato).

## 2026-12-13

### Modificato
- Esempi cloud di Azure migrati dall'endpoint `2024-08-01-preview` all'API Microsoft Foundry Models v1 generalmente disponibile `/openai/v1/`.
- Aggiornato a 3.68.0 il requisito minimo per l'SDK OpenAI per Python in tutti i requisiti del corso e negli esempi di installazione.
- Documentato che Foundry Local è un prodotto GA, mentre il suo attuale pacchetto SDK Python rimane Alpha su PyPI e la CLI rimane Preview; il corso mantiene il pin più recente del pacchetto Python perché non è verificata alcuna versione GA dell'SDK Python.
- Aggiornati i pin delle dipendenze del Workshop alle versioni più recenti compatibili con il requisito minimo Python 3.11 del corso: datasets 5.2.0, NumPy 2.4.6, pandas 3.1.2, scikit-learn 1.9.1 e Rich 15.0.0. NumPy 2.5 e scikit-learn 1.10 richiedono Python 3.12.
- Aggiornato il pin di Module08 `requests` a 2.34.2.
- Migrati l'esempio RAGAS e il notebook della Sessione 2 del Workshop dalle istanze `ragas.metrics` deprecate `evaluate()` e dalla chiamata `ragas.metrics.collections` a `llm_factory`.
- Aggiornati gli esempi LangChain e Semantic Kernel del campione 10 di Module08 a LangChain 1.x `create_agent` e gli argomenti `async_client` posizionali `kernel.invoke` e per parola chiave di Semantic Kernel, innalzando i requisiti minimi corrispondenti.

### Rimosso
- Rimosso il backport PyPI `asyncio` deprecato `asyncio` è incluso in Python.
- Rimossa la dipendenza `langchain-community` non utilizzata dal campione 10 di Module08.

## 2026-12-12

### Modificato
- Aggiornati gli esempi della CLI Foundry Local per usare i comandi correnti `foundry run`, `foundry server`, e i comandi della cache dei modelli/.
- Chiarito che Foundry Local assegna una porta dinamica e che gli esempi devono usare l'endpoint mostrato da `foundry server status`.
- Rimosse le affermazioni non supportate sulla durata complessiva del corso e sulle prestazioni di Phi Silica.
- Aggiornate le indicazioni su Gemma e Qwen per distinguere i pesi dei modelli disponibili dai termini di licenza e fare riferimento alle schede dei modelli aggiornate.

### Corretto
- Corretto il confronto degli import negli script di convalida del Workshop e un errore di sintassi Python.
- Aggiornato lo smoke runner del Workshop affinché esegua gli esempi come moduli e utilizzi i comandi correnti di stato di Foundry Local.
- Corretto il linter CLI Markdown per consentire i comandi supportati `foundry model info`, `download`, e `unload` ; ripristinati i relativi esempi in inglese e aggiunti test di regressione.
- Aggiornata la dipendenza Chainlit del campione chat di Module08 a una versione corretta più recente.

## 2025-10-30

### Aggiunto - Miglioramento completo degli agenti IA di Module06
- **Integrazione con Microsoft Agent Framework** (`Module06/01.IntroduceAgent.md`):
  - Sezione completa su Microsoft Agent Framework per lo sviluppo di agenti pronti per la produzione
  - Modelli di integrazione dettagliati con Foundry Local per la distribuzione edge
  - Esempi di orchestrazione multi-agente con modelli SLM specializzati
  - Modelli di distribuzione enterprise con gestione delle risorse e monitoraggio
  - Funzionalità di sicurezza e conformità per sistemi di agenti edge
  - Esempi di implementazione reali (vendita al dettaglio, assistenza sanitaria, servizio clienti)

- **Strategie di distribuzione di SLM in produzione**:
  - **Foundry Local**: Documentazione completa del runtime edge AI di livello enterprise, con installazione, configurazione e modelli per la produzione
  - **Ollama**: Distribuzione potenziata, orientata alla community, con monitoraggio completo e gestione dei modelli
  - **VLLM**: Motore di inferenza ad alte prestazioni con tecniche avanzate di ottimizzazione e funzionalità enterprise
  - Liste di controllo per la distribuzione in produzione e tabelle comparative per tutte e tre le piattaforme

- **Miglioramento dei framework SLM ottimizzati per edge**:
  - **ONNX Runtime**: Nuova sezione completa per la distribuzione multipiattaforma di agenti SLM
  - Modelli universali di distribuzione su Windows, Linux, macOS, iOS e Android
  - Opzioni di accelerazione hardware (CPU, GPU, NPU) con rilevamento automatico
  - Funzionalità pronte per la produzione e ottimizzazioni specifiche per gli agenti
  - Esempi completi di implementazione con integrazione di Microsoft Agent Framework

- **Riferimenti e ulteriori letture**:
  - Libreria completa di risorse con oltre 100 fonti autorevoli
  - Articoli di ricerca fondamentali su agenti IA e Small Language Models
  - Documentazione ufficiale per tutti i principali framework e strumenti
  - Rapporti di settore, analisi di mercato e benchmark tecnici
  - Risorse didattiche, conferenze e forum della community
  - Standard, specifiche e framework di conformità

### Modificato - Modernizzazione dei contenuti di Module06
- **Obiettivi didattici potenziati**: Aggiunte competenze approfondite in Microsoft Agent Framework e capacità di distribuzione edge
- **Orientamento alla produzione**: Passaggio da contenuti concettuali a indicazioni pronte per l'implementazione, con esempi per la produzione
- **Esempi di codice**: Aggiornati tutti gli esempi per usare modelli SDK moderni e best practice
- **Modelli architetturali**: Aggiunte architetture di agenti gerarchiche e coordinamento tra edge e cloud
- **Ottimizzazione delle prestazioni**: Migliorato con raccomandazioni per la gestione delle risorse e la scalabilità automatica

### Documentazione - Miglioramento della struttura di Module06
- **Copertura completa di Agent Framework**: Dai concetti di base alla distribuzione enterprise
- **Strategie di distribuzione in produzione**: Guide complete per Foundry Local, Ollama e VLLM
- **Ottimizzazione multipiattaforma**: Aggiunto ONNX Runtime per una distribuzione universale
- **Libreria di risorse**: Riferimenti approfonditi per continuare l'apprendimento e l'implementazione

### Aggiunto - Protocollo Model Context di Module06 (MCP) Aggiornamento della documentazione
- **Modernizzazione dell'introduzione a MCP** (`Module06/03.IntroduceMCP.md`):
  - Aggiornata con le specifiche MCP più recenti di modelcontextprotocol.io (versione del 2025-06-18)
  - Aggiunta l'analogia ufficiale USB-C per le connessioni standardizzate delle applicazioni IA
  - Aggiornata la sezione sull'architettura con il modello ufficiale a due livelli (Livello dati + livello di trasporto)
  - Migliorata la documentazione dei primitivi fondamentali, includendo quelli server (Strumenti, risorse, prompt) e i primitivi client (Campionamento, elicitazione, registrazione)

- **Riferimenti e risorse MCP completi**:
  - Aggiunto **MCP per principianti** collegamento (https://aka.ms/mcp-for-beginners) 
  - Documentazione e specifiche MCP ufficiali (modelcontextprotocol.io)
  - Risorse di sviluppo, tra cui MCP Inspector e implementazioni di riferimento
  - Standard tecnici (JSON-RPC 2.0, JSON Schema, OpenAPI, Server-Sent Events)


### Aggiunto - Integrazione Qualcomm QNN in Module04
- **Nuova sezione 7: suite di ottimizzazione Qualcomm QNN** (`Module04/05.QualcommQNN.md`):
  - Guida completa di oltre 400 righe sul framework unificato di inferenza IA di Qualcomm
  - Copertura dettagliata del calcolo eterogeneo (NPU Hexagon, GPU Adreno, CPU Kryo)
  - Ottimizzazione consapevole dell'hardware per le piattaforme Snapdragon, con distribuzione intelligente del carico di lavoro
  - Tecniche avanzate di quantizzazione (INT8, INT16, precisione mista) per la distribuzione su dispositivi mobili
  - Ottimizzazione dell'inferenza a basso consumo per dispositivi alimentati a batteria e applicazioni in tempo reale
  - Guida completa all'installazione, con configurazione dell'SDK QNN e dell'ambiente
  - Esempi pratici: conversione da PyTorch a QNN, ottimizzazione multi-backend, generazione di file binari di contesto
  - Modelli di utilizzo avanzati: configurazione backend personalizzata, quantizzazione dinamica, profilazione delle prestazioni
  - Sezione completa per la risoluzione dei problemi e risorse della community

- **Struttura di Module04 migliorata**:
  - Aggiornato README.md per includere 7 sezioni progressive (erano 6)
  - Aggiunto Qualcomm QNN alla tabella dei benchmark delle prestazioni (Miglioramento della velocità da 5 a 15 volte, riduzione della memoria del 50-80%)
  - Risultati di apprendimento completi per la distribuzione dell'IA mobile e l'ottimizzazione dei consumi

### Modificato - Aggiornamenti alla documentazione di Module04
- **Miglioramento della documentazione di Microsoft Olive** (`Module04/03.MicrosoftOlive.md`):
  - Aggiunta la sezione completa "Repository delle ricette Olive", con oltre 100 ricette di ottimizzazione predefinite
  - Copertura dettagliata delle famiglie di modelli supportate (Phi, Llama, Qwen, Gemma, Mistral, DeepSeek)
  - Esempi pratici di personalizzazione delle ricette e contributi della community
  - Arricchita con benchmark delle prestazioni e indicazioni sull'integrazione

- **Riordino delle sezioni in Module04**:
  - Apple MLX spostato alla sezione 5 (era la sezione 6)
  - Sintesi del flusso di lavoro spostata alla sezione 6 (era la sezione 7)  
  - Qualcomm QNN collocato nella sezione 7 (specializzato per dispositivi mobili/con focus edge)
  - Aggiornati di conseguenza tutti i riferimenti ai file e i collegamenti di navigazione

### Corretto - Convalida dei campioni del Workshop
- **chat_bootstrapconvalida e correzione di .py**:
  - Corretto un'istruzione di import danneggiata (`util.util.workshop_utils` → `util.workshop_utils`)
  - Creato il file mancante `__init__.py` nel pacchetto util per una corretta risoluzione dei moduli Python
  - Installate le dipendenze richieste (openai, foundry-local-sdk) nell'ambiente conda
  - Convalidata con successo l'esecuzione dei campioni con prompt predefiniti e personalizzati
  - Confermata l'integrazione con il servizio Foundry Local e il caricamento dei modelli (phi-4-mini con ottimizzazione CUDA)

### Documentazione - Aggiornamenti completi delle guide
- **Ristrutturazione completa del README.md di Module04**:
  - Aggiunto Qualcomm QNN come importante framework di ottimizzazione, insieme a OpenVINO, Olive e MLX
  - Aggiornati i risultati di apprendimento del capitolo per includere la distribuzione dell'IA mobile e l'ottimizzazione dei consumi
  - Arricchita la tabella comparativa delle prestazioni con metriche QNN e casi d'uso/edge per dispositivi mobili
  - Mantenuta la progressione logica dalle soluzioni enterprise alle ottimizzazioni specifiche delle piattaforme

- **Riferimenti incrociati e navigazione**:
  - Aggiornati tutti i collegamenti interni e i riferimenti ai file per la nuova numerazione delle sezioni
  - Migliorata la descrizione della sintesi del flusso di lavoro per includere ambienti mobili, desktop e cloud
  - Aggiunti collegamenti completi alle risorse dell'ecosistema per sviluppatori Qualcomm

## 2025-10-08

### Aggiunto - Aggiornamento completo del Workshop
- **Riscrittura completa del README.md del Workshop**:
  - Aggiunta un'introduzione completa che illustra il valore dell'Edge AI (privacy, prestazioni, costi)
  - Creati 6 obiettivi didattici fondamentali con competenze dettagliate
  - Aggiunta una tabella dei risultati di apprendimento con materiali da produrre e matrice delle competenze
  - Inclusa una sezione sulle competenze utili per la carriera e rilevanti per il settore
  - Aggiunta una guida introduttiva con prerequisiti e configurazione in 3 passaggi
  - Create tabelle delle risorse per gli esempi Python (8 file con tempi di esecuzione)
  - Aggiunta una tabella dei notebook Jupyter (8 notebook con livelli di difficoltà)
  - Creata una tabella della documentazione (7 documenti chiave con indicazioni su "Quando usarli")
  - Aggiunti percorsi di apprendimento consigliati per diversi livelli di competenza

- **Infrastruttura di convalida e test del Workshop**:
  - Creato `scripts/validate_samples.py` - Strumento completo per convalidare sintassi, import e best practice
  - Creato `scripts/test_samples.py` - Smoke test runner per tutti gli esempi Python
  - Aggiunta documentazione sulla convalida a `scripts/README.md`

- **Documentazione completa**:
  - Creato `SAMPLES_UPDATE_SUMMARY.md` - Guida dettagliata di oltre 400 righe che illustra tutti i miglioramenti
  - Creato `UPDATE_COMPLETE.md` - Riepilogo esecutivo del completamento dell'aggiornamento
  - Creato `QUICK_REFERENCE.md` - Scheda di riferimento rapido per il Workshop

### Modificato - Modernizzazione degli esempi Python del Workshop
- **Tutti gli 8 esempi Python aggiornati con le best practice**:
  - Migliorata la gestione degli errori con blocchi try-except intorno a tutte le operazioni di I/O
  - Aggiunti suggerimenti di tipo e docstring complete
  - Implementato un modello coerente di [INFO]/[ERROR]/[RESULT] registrazione
  - Protetti gli import facoltativi con indicazioni per l'installazione
  - Migliorato il riscontro fornito all'utente in tutti gli esempi

- **session01/chat_bootstrap.py**:
  - Migliorata l'inizializzazione del client con messaggi di errore completi
  - Migliorata la gestione degli errori di streaming con convalida dei chunk
  - Aggiunta una migliore gestione delle eccezioni in caso di indisponibilità del servizio

- **session02/rag_pipeline.py**:
  - Aggiunti controlli per gli import di sentence-transformers con indicazioni per l'installazione
  - Migliorata la gestione degli errori per le operazioni di embedding e generazione
  - Migliorata la formattazione dell'output con risultati strutturati

- **session02/rag_eval_ragas.py**:
  - Protetti gli import facoltativi (ragas, datasets) con messaggi di errore intuitivi
  - Aggiunta la gestione degli errori per le metriche di valutazione
  - Migliorata la formattazione dell'output dei risultati di valutazione

- **session03/benchmark_oss_models.py**:
  - Implementato un ripiego graduale (prosegue in caso di errori del modello)
  - Aggiunti rapporti dettagliati sullo stato di avanzamento e gestione degli errori per ciascun modello
  - Migliorato il calcolo delle statistiche con un ripristino completo dagli errori

- **session04/model_compare.py**:
  - Aggiunti suggerimenti di tipo (tipi di ritorno Tuple)
  - Migliorata la formattazione dell'output con risultati JSON strutturati
  - Implementata la gestione degli errori per ogni modello, con ripristino

- **session05/agents_orchestrator.py**:
  - Migliorato Agent.act() con docstring complete
  - Aggiunta la gestione degli errori della pipeline con registrazione dettagliata per ogni fase
  - Migliorati la gestione della memoria e il monitoraggio dello stato

- **session06/models_router.py**:
  - Migliorata la documentazione delle funzioni per tutti i componenti di routing
  - Aggiunta una registrazione dettagliata nella funzione() route
  - Migliorato l'output dei test con risultati strutturati

- **session06/models_pipeline.py**:
  - Aggiunta la gestione degli errori alla funzione chat() helper
  - Migliorata la pipeline() con registrazione delle fasi e rapporti sullo stato di avanzamento
  - Migliorata la funzione principale() con ripristino completo dagli errori

### Documentazione - Miglioramento della documentazione del Workshop
- Aggiornato il README.md principale con una sezione sul Workshop che evidenzia un percorso di apprendimento pratico
- Migliorato STUDY_GUIDE.md con una sezione completa sul Workshop che include:
  - Obiettivi didattici e aree di approfondimento
  - Domande di autovalutazione
  - Esercitazioni pratiche con stime dei tempi
  - Ripartizione del tempo per lo studio intensivo e part-time
  - Aggiunto il Workshop al modello di monitoraggio dei progressi
- Aggiornata la guida alla ripartizione del tempo da 20 a 30 ore (incluso il Workshop)
- Aggiunte al README le descrizioni degli esempi del Workshop e i risultati di apprendimento

### Corretto
- Risolti i modelli incoerenti di gestione degli errori negli esempi del Workshop
- Corretti gli errori di import delle dipendenze facoltative con protezioni adeguate
- Corretti i suggerimenti di tipo mancanti nelle funzioni critiche
- Risolto il feedback insufficiente per l'utente negli scenari di errore
- Risolti i problemi di convalida con un'infrastruttura di test completa

---

## 2025-09-23

### Modificato - Modernizzazione principale del Modulo 08
- **Allineamento completo ai modelli del repository Microsoft Foundry-Local**
  - Aggiornati tutti gli esempi di codice per usare le moderne `FoundryLocalManager` e l'integrazione con OpenAI SDK
  - Sostituite le chiamate manuali `requests` obsolete con l'uso corretto dell'SDK
  - Modelli di implementazione allineati alla documentazione e agli esempi ufficiali Microsoft

- **Modernizzazione di 05.AIPoweredAgents.md**:
  - Orchestrazione multi-agente aggiornata per usare i moderni modelli SDK
  - Implementazione del coordinatore migliorata con funzionalità avanzate (cicli di feedback, monitoraggio delle prestazioni)
  - Aggiunti controlli completi degli errori e dello stato dei servizi
  - Integrati riferimenti appropriati agli esempi locali (`samples/05/multi_agent_orchestration.ipynb`)
  - Esempi di chiamata delle funzioni aggiornati per usare il moderno `tools` parametro al posto del parametro `functions`
  - Aggiunti modelli pronti per la produzione con monitoraggio e tracciamento delle statistiche

- **Riscrittura completa di 06.ModelsAsTools.md**:
  - Sostituito il registro degli strumenti di base con un router intelligente dei modelli
  - Aggiunta la selezione dei modelli basata su parole chiave per diversi tipi di attività (generale, ragionamento, codice, creatività)
  - Integrata la configurazione basata sull'ambiente con assegnazione flessibile dei modelli
  - Migliorato il monitoraggio completo dello stato dei servizi e la gestione degli errori
  - Aggiunti modelli di distribuzione in produzione con monitoraggio delle richieste e delle prestazioni
  - Allineato all'implementazione locale in `samples/06/router.py` e `samples/06/model_router.ipynb`

- **Miglioramenti alla struttura della documentazione**:
  - Aggiunte sezioni introduttive che evidenziano la modernizzazione e l'allineamento dell'SDK
  - Migliorati con emoji e una formattazione più chiara per facilitarne la lettura
  - Aggiunti riferimenti appropriati ai file di esempio locali in tutta la documentazione
  - Incluse indicazioni e best practice per implementazioni pronte per la produzione

### Aggiunti
- Sezioni introduttive complete nei file del Modulo 08, per evidenziare l'integrazione con gli SDK moderni
- Punti salienti dell'architettura che illustrano le funzionalità avanzate (sistemi multi-agente, instradamento intelligente)
- Riferimenti diretti alle implementazioni di esempio locali per fare pratica
- Indicazioni per la distribuzione in produzione con modelli di monitoraggio e gestione degli errori
- Esempi interattivi di notebook Jupyter con funzionalità avanzate e benchmark

### Corretti
- Discrepanze tra la documentazione e le implementazioni effettive degli esempi
- Modelli obsoleti di utilizzo dell'SDK in tutto il Modulo 08
- Riferimenti mancanti alla completa raccolta locale di esempi
- Approcci di implementazione incoerenti tra le diverse sezioni

---

## 2025-09-18

### Aggiunto
- Modulo 08: Microsoft Foundry Local – Toolkit completo per sviluppatori
  - Sei sessioni: configurazione, integrazione con Azure AI Foundry, modelli open source, demo all'avanguardia, agenti e modelli come strumenti
  - Esempi eseguibili in `Module08/samples/01`–`06` con istruzioni per Windows cmd
    - `01` Chat rapida REST (`chat_quickstart.py`)
    - `02` Guida introduttiva SDK con OpenAI/Supporto per Foundry Local e Azure OpenAI (`sdk_quickstart.py`)
    - `03` Elenco e benchmark tramite CLI (`list_and_bench.cmd`)
    - `04` Demo Chainlit (`app.py`)
    - `05` Orchestrazione multi-agente (`python -m samples.05.agents.coordinator`)
    - `06` Router Modelli come strumenti (`router.py`)
- Supporto Azure OpenAI nell'esempio SDK della Sessione 2 con configurazione tramite variabile d'ambiente
- `.vscode/settings.json` per puntare a `Module08/.venv` e migliorare la risoluzione dell'analisi Python
- `.env` con `PYTHONPATH` suggerimento per VS Code/supporto Pylance

### Modificato
- Modello predefinito aggiornato a `phi-4-mini` in tutta la documentazione e negli esempi del Modulo 08; rimosse le restanti `phi-3.5` menzioni nel Modulo 08
- Router (`Module08/samples/06/router.py`) miglioramenti:
  - Individuazione dell'endpoint tramite `foundry service status` con analisi tramite regex
  - `/v1/models` controllo dello stato all'avvio
  - Registro dei modelli configurabile tramite ambiente (`GENERAL_MODEL`, `REASONING_MODEL`, `CODE_MODEL`, `TOOL_REGISTRY` JSON)
- Requisiti aggiornati: `Module08/requirements.txt` ora include `openai` (insieme a `requests`, `chainlit`)
- Chiarite le indicazioni per l'esempio Chainlit e aggiunta la risoluzione dei problemi; risoluzione degli import tramite le impostazioni dell'area di lavoro

### Corretti
- Risolti i problemi di importazione:
  - Il router non dipende più da un modulo `utils` inesistente; le funzioni sono incorporate
  - Il coordinatore usa un'importazione relativa (`from .specialists import ...`) e viene richiamato tramite il percorso del modulo
  - VS Code/Configurazione Pylance per risolvere `chainlit` e gli import dei pacchetti
- Corretto un piccolo refuso in `STUDY_GUIDE.md` e aggiunta la copertura del Modulo 08

### Rimosso
- Eliminato il file `Module08/infra/obs.py` inutilizzato e rimossa la directory `infra/` vuota; i modelli di osservabilità restano facoltativi nella documentazione

### Spostato
- Demo del Modulo 08 consolidate in `Module08/samples` con cartelle numerate per sessione
  - App Chainlit spostata in `samples/04`
  - Agenti spostati in `samples/05` e aggiunti i file `__init__.py` per la risoluzione dei pacchetti

### Documenti
- Documentazione delle sessioni del Modulo 08 e tutti i README degli esempi arricchiti con riferimenti a Microsoft Learn e a fornitori affidabili
- `Module08/README.md` aggiornato con panoramica degli esempi, configurazione del router e suggerimenti per la convalida
- `Module07/README.md` Sezione Windows Foundry Local convalidata rispetto alla documentazione Learn
- `STUDY_GUIDE.md` aggiornato:
  - Aggiunto il Modulo 08 alla panoramica, ai programmi e al monitoraggio dei progressi
  - Aggiunta una sezione Riferimenti completa (Foundry Local, Azure AI, Olive, ONNX Runtime, OpenVINO, MLX, Llama.cpp, vLLM, Ollama, AI Toolkit, Windows ML)

---

## Storico (riepilogo)
- Architettura e moduli del corso definiti (Moduli 01–07)
- Modernizzazione iterativa dei contenuti, standardizzazione della formattazione e aggiunta di casi di studio
- Ampliata la copertura dei framework di ottimizzazione (Llama.cpp, Olive, OpenVINO, Apple MLX)

## Non rilasciato / Backlog (proposte)
- Test smoke facoltativi per ogni esempio, per verificare la disponibilità di Foundry Local
- Rivedere le traduzioni per uniformarle ai riferimenti ai modelli (ad es., `phi-4-mini`) ove opportuno
- Aggiungere una configurazione pyright minima, se i team preferiscono un rigore esteso all'intera area di lavoro

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->