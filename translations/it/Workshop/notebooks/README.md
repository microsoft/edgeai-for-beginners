# Quaderni del workshop

> **Quaderni Jupyter interattivi per imparare l'IA perimetrale in modo pratico**
>
> Tutorial progressivi e autogestiti, dalle basi del completamento delle chat ai sistemi multi-agente avanzati, con Microsoft Foundry Local e Small Language Model.

---

## 📖 Introduzione

Benvenuti nella raccolta di **quaderni del workshop EdgeAI for Beginners** . Questi quaderni Jupyter interattivi offrono un'esperienza pratica in cui scriverete, eseguirete e sperimenterete codice di IA perimetrale in tempo reale.

### Perché i quaderni Jupyter?

A differenza dei tutorial tradizionali, questi quaderni offrono:

- **Apprendimento interattivo**: Eseguite le celle di codice e osservate subito i risultati
- **Sperimentazione**: Modificate i parametri e osservate le variazioni in tempo reale
- **Documentazione**: Spiegazioni in linea e celle Markdown vi guidano attraverso i concetti
- **Riproducibilità**: Esempi completi e funzionanti da consultare e riutilizzare
- **Visualizzazione**: Visualizzate in linea metriche delle prestazioni, embedding e risultati

### Cosa rende speciali questi quaderni?

Ogni quaderno è progettato seguendo le **best practice pronte per la produzione**:

✅ **Gestione completa degli errori** - Degradazione controllata e messaggi di errore informativi  
✅ **Annotazioni di tipo e documentazione** - Firme delle funzioni e docstring chiare  
✅ **Monitoraggio delle prestazioni** - Tracciamento dell'uso dei token e misurazione della latenza  
✅ **Progettazione modulare** - Modelli riutilizzabili da adattare ai vostri progetti  
✅ **Complessità progressiva** - Ogni sessione si basa sistematicamente sulle precedenti

---

## 🎯 Obiettivi di apprendimento

### Competenze fondamentali che svilupperete

Completando questi quaderni, acquisirete padronanza di:

1. **Gestione dei servizi di IA locali**
   - Configurare e gestire i servizi Microsoft Foundry Local
   - Selezionare e caricare modelli adatti al vostro hardware
   - Monitorare l'uso delle risorse e ottimizzare le prestazioni
   - Gestire l'individuazione dei servizi e il controllo dello stato

2. **Sviluppo di applicazioni di IA**
   - Implementare localmente il completamento delle chat compatibile con OpenAI
   - Creare interfacce in streaming per una migliore esperienza utente
   - Progettare prompt efficaci per Small Language Model
   - Integrare modelli locali nelle applicazioni

3. **Generazione aumentata dal recupero (RAG)**
   - Creare ricerche semantiche con embedding vettoriali
   - Basare le risposte degli LLM su documenti specifici del dominio
   - Valutare la qualità della RAG con le metriche RAGAS
   - Passare dal prototipo alla produzione

4. **Ottimizzazione delle prestazioni**
   - Eseguire benchmark sistematici di più modelli
   - Misurare latenza, throughput e tempo al primo token
   - Confrontare Small Language Model e Large Language Model
   - Selezionare i modelli ottimali in base alle prestazioni/compromessi sulla qualità

5. **Orchestrazione multi-agente**
   - Progettare agenti specializzati per attività diverse
   - Implementare la memoria degli agenti e la gestione del contesto
   - Coordinare più agenti in flussi di lavoro complessi
   - Creare modelli di coordinamento per la collaborazione tra agenti

6. **Instradamento intelligente dei modelli**
   - Implementare il rilevamento dell'intento e la corrispondenza dei pattern
   - Instradare automaticamente le query ai modelli appropriati
   - Creare pipeline a più passaggi (pianifica → esegui → perfeziona)
   - Progettare architetture scalabili basate su modelli come strumenti

---

## 🎓 Risultati di apprendimento

### Cosa realizzerete

| Notebook | Risultato | Competenze dimostrate | Difficoltà |
|----------|-------------|---------------------|------------|
| **Sessione 01** | App di chat con streaming | Configurazione del servizio, completamenti di base, UX in streaming | ⭐ Principiante |
| **Sessione 02 (RAG)** | Pipeline RAG con valutazione | Embedding, ricerca semantica, metriche di qualità | ⭐⭐ Intermedio |
| **Sessione 02 (Valutazione)** | Valutatore della qualità RAG | Metriche RAGAS, valutazione sistematica | ⭐⭐ Intermedio |
| **Sessione 03** | Benchmark multi-modello | Misurazione delle prestazioni, confronto tra modelli | ⭐⭐ Intermedio |
| **Sessione 04** | Confronto tra SLM e LLM | Analisi dei compromessi, strategie di ottimizzazione | ⭐⭐⭐ Avanzato |
| **Sessione 05** | Orchestratore multi-agente | Progettazione degli agenti, memoria, coordinamento | ⭐⭐⭐ Avanzato |
| **Sessione 06 (Router)** | Sistema di instradamento intelligente | Rilevamento dell'intento, selezione del modello | ⭐⭐⭐ Avanzato |
| **Sessione 06 (Pipeline)** | Pipeline a più passaggi | Pianifica/esegui/perfeziona i flussi di lavoro | ⭐⭐⭐ Avanzato |

### Progressione delle competenze

```
Session 01 ────► Session 02 ────► Session 03 ────► Session 04 ────► Session 05-06
   Basic            RAG             Benchmarking      Comparison      Multi-Agent
   Chat             Systems         & Performance     & Optimization  Orchestration
   
Foundation    │   Intermediate   │   Advanced       │   Expert
──────────────┴──────────────────┴──────────────────┴──────────────►
```

---

## 📅 Programma del workshop

### 🚀 Workshop di mezza giornata (3,5 ore)

**Ideale per: sessioni di formazione di gruppo, hackathon, workshop in conferenza**

| Ora | Durata | Sessione | Argomenti | Attività |
|------|----------|---------|--------|------------|
| **0:00** | 30 min | Configurazione e introduzione | Configurazione dell'ambiente, installazione di Foundry Local | Installare le dipendenze, verificare la configurazione |
| **0:30** | 30 min | Sessione 01 | Completamenti di chat di base, streaming | Eseguire il notebook, modificare i prompt |
| **1:00** | 45 min | Sessione 02 | Pipeline RAG, embedding, valutazione | Creare un sistema RAG, provare le query |
| **1:45** | 15 min | Pausa | ☕ Caffè e domande | — |
| **2:00** | 30 min | Sessione 03 | Benchmark multi-modello | Confrontare più di 3 modelli |
| **2:30** | 30 min | Sessione 04 | Compromessi tra SLM e LLM | Analizzare le prestazioni/qualità |
| **3:00** | 30 min | Sessioni 05-06 | Sistemi multi-agente e instradamento | Esplorare pattern avanzati |

**Risultato**: I partecipanti terminano il workshop con 6 applicazioni di IA perimetrale funzionanti e pattern di codice pronti per la produzione.

---

### 🎓 Workshop di un'intera giornata (6 ore)

**Ideale per: formazione approfondita, bootcamp, corsi universitari**

| Ora | Durata | Sessione | Argomenti | Attività |
|------|----------|---------|--------|------------|
| **0:00** | 45 min | Configurazione e teoria | Configurazione dell'ambiente, fondamenti dell'IA perimetrale | Installare, verificare e discutere i casi d'uso |
| **0:45** | 45 min | Sessione 01 | Approfondimento sui completamenti di chat | Implementare chat di base e in streaming |
| **1:30** | 30 min | Pausa | ☕ Caffè e networking | — |
| **2:00** | 60 min | Sessione 02 (Entrambi) | Pipeline RAG e valutazione RAGAS | Creare un sistema RAG completo |
| **3:00** | 30 min | Laboratorio pratico 1 | RAG personalizzata per il vostro dominio | Applicare ai propri documenti |
| **3:30** | 30 min | Pranzo | 🍽️ | — |
| **4:00** | 45 min | Sessione 03 | Metodologia di benchmarking | Confronto sistematico dei modelli |
| **4:45** | 45 min | Sessione 04 | Strategie di ottimizzazione | Analisi SLM vs LLM |
| **5:30** | 60 min | Sessioni 05-06 | Orchestrazione avanzata | Sistemi multi-agente, instradamento |
| **6:30** | 30 min | Laboratorio pratico 2 | Creare un sistema di agenti personalizzato | Progettare il proprio orchestratore |

**Risultato**: Comprensione approfondita dei pattern di IA perimetrale e 2 progetti personalizzati.

---

### 📚 Apprendimento autogestito (2 settimane)

**Ideale per: studenti individuali, corsi online, studio autonomo**

#### Settimana 1: Fondamenti (6 ore)

| Giorno | Argomento | Durata | Notebook | Compiti |
|-----|-------|----------|-----------|----------|
| **Lun** | Configurazione e basi | 1,5 ore | Sessione 01 | Modificare i prompt, provare lo streaming |
| **Mer** | Fondamenti della RAG | 2 ore | Sessione 02 (entrambi) | Aggiungere documenti propri |
| **Ven** | Benchmarking | 1,5 ore | Sessione 03 | Confrontare altri modelli |
| **Sab** | Ripasso e pratica | 1 ora | Tutta la settimana 1 | Completare gli esercizi, correggere gli errori |

#### Settimana 2: Avanzato (5 ore)

| Giorno | Argomento | Durata | Notebook | Compiti |
|-----|-------|----------|-----------|----------|
| **Lun** | Ottimizzazione | 1,5 ore | Sessione 04 | Documentare i compromessi |
| **Mer** | Sistemi multi-agente | 2 ore | Sessione 05 | Progettare agenti personalizzati |
| **Ven** | Instradamento intelligente | 1,5 ore | Sessione 06 (entrambi) | Creare la logica di instradamento |
| **Sab** | Progetto finale | 2 ore | Integrazione | Combinare più pattern |

**Risultato**: Padronanza dei pattern di IA perimetrale e progetto per il portfolio.

---

## 📔 Descrizioni dei notebook

### 📘 Sessione 01: Avvio della chat
**File**: `session01_chat_bootstrap.ipynb`  
**Durata**: 20-30 minuti  
**Prerequisiti**: Nessuno  
**Difficoltà**: ⭐ Principiante

**Cosa imparerete**:
- Installare e configurare l'SDK Python di Foundry Local
- Usare `FoundryLocalManager` per l'individuazione automatica dei servizi
- Implementare completamenti di chat di base con un'API compatibile con OpenAI
- Creare risposte in streaming per una migliore esperienza utente
- Gestire con eleganza gli errori e l'indisponibilità dei servizi

**Concetti chiave**: Gestione dei servizi, completamenti di chat, streaming, gestione degli errori

**Cosa realizzerete**: Applicazione di chat interattiva con supporto per lo streaming

---

### 📗 Sessione 02: Pipeline RAG
**File**: `session02_rag_pipeline.ipynb`  
**Durata**: 30-45 minuti  
**Prerequisiti**: Sessione 01  
**Difficoltà**: ⭐⭐ Intermedio

**Cosa imparerete**:
- Implementare la generazione aumentata dal recupero (RAG) pattern
- Creare embedding vettoriali con sentence-transformers
- Creare una ricerca semantica con similarità coseno
- Basare le risposte degli LLM su documenti di dominio
- Gestire le dipendenze facoltative con controlli sugli import

**Concetti chiave**: Architettura RAG, embedding, ricerca semantica, similarità vettoriale

**Cosa realizzerete**: Sistema di domande e risposte basato sui documenti

---

### 📗 Sessione 02: Valutazione RAG con RAGAS
**File**: `session02_rag_eval_ragas.ipynb`  
**Durata**: 30-45 minuti  
**Prerequisiti**: Sessione 02: Pipeline RAG  
**Difficoltà**: ⭐⭐ Intermedio

**Cosa imparerete**:
- Valutare la qualità RAG con metriche standard del settore
- Misurare la pertinenza del contesto e della risposta e la fedeltà
- Usare il framework RAGAS per una valutazione sistematica
- Individuare e risolvere problemi di qualità RAG
- Creare set di dati di valutazione per il vostro dominio

**Concetti chiave**: Valutazione RAG, metriche RAGAS, misurazione della qualità, test sistematici

**Cosa realizzerete**: Framework per la valutazione della qualità RAG

---

### 📙 Sessione 03: Benchmark dei modelli OSS
**File**: `session03_benchmark_oss_models.ipynb`  
**Durata**: 30-45 minuti  
**Prerequisiti**: Sessione 01  
**Difficoltà**: ⭐⭐ Intermedio

**Cosa imparerete**:
- Eseguire benchmark sistematici di più modelli
- Misurare latenza, throughput e tempo al primo token
- Implementare la degradazione controllata in caso di errore dei modelli
- Confrontare le prestazioni tra famiglie di modelli
- Visualizzare e analizzare i risultati dei benchmark

**Concetti chiave**: Benchmarking delle prestazioni, misurazione della latenza, confronto tra modelli, analisi statistica

**Cosa realizzerete**: Suite di benchmark multi-modello

---

### 📙 Sessione 04: Confronto tra modelli (SLM vs LLM)
**File**: `session04_model_compare.ipynb`  
**Durata**: 30-45 minuti  
**Prerequisiti**: Sessioni 01, 03  
**Difficoltà**: ⭐⭐⭐ Avanzato

**Cosa imparerete**:
- Confrontare Small Language Model e Large Language Model
- Analizzare i compromessi tra prestazioni e qualità
- Misurare le metriche di idoneità per l'edge
- Selezionare i modelli ottimali in base ai vincoli di distribuzione
- Documentare i criteri decisionali per la selezione dei modelli

**Concetti chiave**: Selezione dei modelli, analisi dei compromessi, strategie di ottimizzazione, pianificazione della distribuzione

**Cosa realizzerete**: Framework di confronto tra SLM e LLM

---

### 📕 Sessione 05: Orchestratore multi-agente
**File**: `session05_agents_orchestrator.ipynb`  
**Durata**: 45-60 minuti  
**Prerequisiti**: Sessioni 01-02  
**Difficoltà**: ⭐⭐⭐ Avanzato

**Cosa imparerete**:
- Progettare agenti specializzati per attività diverse
- Implementare la memoria degli agenti e la gestione del contesto
- Creare modelli di coordinamento per la collaborazione tra agenti
- Gestire la comunicazione e il passaggio di consegne tra agenti
- Monitorare le prestazioni dei sistemi multi-agente

**Concetti chiave**: Architettura degli agenti, modelli di coordinamento, gestione della memoria, orchestrazione degli agenti

**Cosa realizzerete**: Sistema multi-agente con coordinatore e specialisti

---

### 📕 Sessione 06: Router dei modelli
**File**: `session06_models_router.ipynb`  
**Durata**: 30-45 minuti  
**Prerequisiti**: Sessioni 01, 03  
**Difficoltà**: ⭐⭐⭐ Avanzato

**Cosa imparerete**:
- Implementare il rilevamento dell'intento e la corrispondenza dei pattern
- Creare l'instradamento dei modelli basato su parole chiave
- Instradare automaticamente le query ai modelli appropriati
- Configurare registri multi-modello
- Monitorare le decisioni di instradamento e le prestazioni

**Concetti chiave**: Rilevamento dell'intento, instradamento dei modelli, corrispondenza dei pattern, selezione intelligente

**Cosa realizzerete**: Sistema di instradamento intelligente dei modelli

---

### 📕 Sessione 06: Pipeline a più passaggi
**File**: `session06_models_pipeline.ipynb`  
**Durata**: 30-45 minuti  
**Prerequisiti**: Sessioni 01, 06 Router  
**Difficoltà**: ⭐⭐⭐ Avanzato

**Cosa imparerete**:
- Creare pipeline di IA a più passaggi (pianifica → esegui → perfeziona)
- Integrare il router per la selezione intelligente dei modelli
- Implementare la gestione e il recupero dagli errori della pipeline
- Monitorare le prestazioni e le fasi della pipeline
- Progettare architetture scalabili basate su modelli come strumenti

**Concetti chiave**: Architettura della pipeline, elaborazione in più fasi, recupero dagli errori, pattern di scalabilità

**Cosa realizzerete**: Pipeline intelligente a più passaggi con instradamento

---

## 🚀 Per iniziare

### Prerequisiti

**Requisiti di sistema**:
- **Sistema operativo**: Windows 10/11, macOS 11+ o Linux (Ubuntu 20.04+)
- **RAM**: 8 GB minimo, 16 GB+ consigliati
- **Spazio di archiviazione**: 10 GB+ di spazio libero per i modelli
- **Hardware**: CPU con AVX2; GPU (CUDA, Qualcomm NPU) opzionale

**Requisiti software**:
- **Python 3.11+** con pip
- **Jupyter Notebook** o **VS Code** con l'estensione Jupyter
- **Microsoft Foundry Local** installato e configurato
- **Git** (per clonare il repository)

### Procedura di installazione

#### 1. Installa Foundry Local

**Windows**:
```cmd
winget install Microsoft.FoundryLocal
```

**macOS**:
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Verifica dell'installazione**:
```bash
foundry --version
```

#### 2. Configura l'ambiente Python

```bash
# Navigate to Workshop directory
cd Workshop

# Create virtual environment
python -m venv .venv

# Activate virtual environment
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

#### 3. Avvia Foundry Local

```bash
# Load a model (auto-downloads if needed)
foundry run phi-4-mini

# Verify service is running
foundry server status
```

#### 4. Avvia Jupyter

```bash
# Start Jupyter Notebook
jupyter notebook notebooks/

# Or use VS Code with Jupyter extension
code notebooks/
```

### Verifica rapida

Esegui questo codice in una cella Python per verificare la configurazione:

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
import openai

# Initialize SDK and the optional OpenAI-compatible web service.
config = Configuration(
    app_name="edgeai-for-beginners-workshop",
    web=Configuration.WebService(urls="http://127.0.0.1:0"),
)
FoundryLocalManager.initialize(config)
manager = FoundryLocalManager.instance

# Resolve and load the catalog model.
model = manager.catalog.get_model("phi-4-mini")
if model is None:
    raise ValueError("Model 'phi-4-mini' was not found in the catalog")
model.download()
model.load()
manager.start_web_service()

# Configure OpenAI client
client = openai.OpenAI(
    base_url=f"{manager.urls[0].rstrip('/')}/v1",
    api_key="none"
)

# Test chat completion
response = client.chat.completions.create(
    model=model.id,
    messages=[{"role": "user", "content": "Hello!"}]
)

print(response.choices[0].message.content)
```

**Output previsto**: Una risposta di saluto dal modello locale.

---

## 📝 Buone pratiche per il workshop

### Per gli istruttori

**Prima del workshop**:
- ✅ Invia le istruzioni di installazione con una settimana di anticipo
- ✅ Prova tutti i notebook sull'hardware di destinazione
- ✅ Prepara una guida alla risoluzione dei problemi più comuni
- ✅ Tieni pronti modelli di riserva (phi-3.5-mini se phi-4-mini non funziona)
- ✅ Configura un canale di chat condiviso per le domande

**Durante il workshop**:
- ✅ Inizia con un rapido controllo dell'ambiente (5 minuti)
- ✅ Condividi subito le risorse per la risoluzione dei problemi
- ✅ Incoraggia la sperimentazione e le modifiche
- ✅ Pianifica le pause in modo strategico (dopo ogni 2 sessioni)
- ✅ Assicurati che gli assistenti siano disponibili per aiutare individualmente

**Dopo il workshop**:
- ✅ Condividi notebook funzionanti completi e soluzioni
- ✅ Fornisci link a risorse aggiuntive
- ✅ Crea un sondaggio di feedback per migliorare
- ✅ Offri orari di ricevimento per domande successive

### Per i partecipanti

**Ottimizza il tuo apprendimento**:
- ✅ Completa la configurazione prima dell'inizio del workshop
- ✅ Esegui personalmente ogni cella di codice (non limitarti a leggere)
- ✅ Sperimenta con parametri e prompt
- ✅ Prendi nota delle osservazioni e degli aspetti critici
- ✅ Fai domande quando ti blocchi (è probabile che altri abbiano la stessa domanda)

**Errori comuni da evitare**:
- ❌ Saltare l'ordine di esecuzione delle celle (esegui in sequenza)
- ❌ Non leggere attentamente i messaggi di errore
- ❌ Procedere in fretta senza capire
- ❌ Ignorare le spiegazioni in Markdown
- ❌ Non salvare i notebook modificati

**Suggerimenti per il debug**:
1. **Servizio non in esecuzione**: Controlla `foundry server status`
2. **Errori di importazione**: Verifica che l'ambiente virtuale sia attivato
3. **Modello non trovato**: Esegui `foundry model list` per elencare i modelli caricati
4. **Prestazioni lente**: Controlla l'utilizzo della RAM e chiudi le altre applicazioni
5. **Risultati imprevisti**: Riavvia il kernel ed esegui tutte le celle dall'inizio

---

## 🔗 Risorse aggiuntive

### Materiali del workshop

- **[Guida principale del workshop](../Readme.md)** - Panoramica, obiettivi di apprendimento, risultati professionali
- **[Esempi Python](../../../../Workshop/samples)** - Script Python corrispondenti a ogni sessione
- **[Guide delle sessioni](../../../../Workshop)** - Guide dettagliate in Markdown (Session01-06)
- **[Script](../../../../Workshop/scripts)** - Utilità di convalida e test
- **[Risoluzione dei problemi](./TROUBLESHOOTING.md)** - Problemi comuni e soluzioni
- **[Guida rapida](./quickstart.md)** - Guida rapida per iniziare

### Documentazione

- **[Documentazione di Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)** - Documentazione ufficiale Microsoft
- **[SDK OpenAI per Python](https://github.com/openai/openai-python)** - Riferimento dell'SDK OpenAI
- **[Sentence Transformers](https://www.sbert.net/)** - Documentazione dei modelli di embedding
- **[Framework RAGAS](https://docs.ragas.io/)** - Metriche di valutazione RAG

### Community

- **[Discussioni su GitHub](https://github.com/microsoft/edgeai-for-beginners/discussions)** - Fai domande e condividi progetti
- **[Discord di Azure AI Foundry](https://discord.com/invite/ByRwuEEgH4)** - Supporto della community in tempo reale
- **[Stack Overflow](https://stackoverflow.com/questions/tagged/foundry-local)** - Domande e risposte tecniche

---

## 🎯 Consigli sul percorso di apprendimento

### Percorso per principianti (Inizia qui)

1. **Sessione 01** - Avvio della chat
2. **Sessione 02** - Pipeline RAG
3. **Sessione 03** - Confronto tra modelli

**Durata**: ~2 ore | **Focus**: Schemi fondamentali

---

### Percorso intermedio

1. Completa il percorso per principianti
2. **Sessione 02** - Valutazione RAG
3. **Sessione 04** - Confronto tra modelli

**Durata**: ~4 ore | **Focus**: Qualità e ottimizzazione

---

### Percorso avanzato (Workshop completo)

1. Completa il percorso intermedio
2. **Sessione 05** - Orchestratore multi-agente
3. **Sessione 06** - Router dei modelli
4. **Sessione 06** - Pipeline in più fasi

**Durata**: ~6 ore | **Focus**: Schemi per la produzione

---

### Percorso per progetti personalizzati

1. Completa il percorso per principianti (Sessioni 01-03)
2. Scegli UNA sessione avanzata in base al tuo obiettivo:
   - **Creare un'app RAG?** → Valutazione della sessione 02
   - **Ottimizzare le prestazioni?** → Confronto della sessione 04
   - **Flussi di lavoro complessi?** → Orchestratore della sessione 05
   - **Architettura scalabile?** → Router + Pipeline della sessione 06

**Durata**: ~3 ore | **Focus**: Competenze specifiche per il progetto

---

## 📊 Metriche di successo

Monitora i tuoi progressi con queste tappe:

- [ ] **Configurazione completata** - Foundry Local in esecuzione, tutte le dipendenze installate
- [ ] **Prima chat** - Sessione 01 completata, chat in streaming funzionante
- [ ] **RAG realizzato** - Sessione 02 completata, sistema di domande e risposte sui documenti funzionante
- [ ] **Modelli confrontati** - Sessione 03 completata, dati sulle prestazioni raccolti
- [ ] **Compromessi analizzati** - Sessione 04 completata, criteri di selezione dei modelli documentati
- [ ] **Agenti orchestrati** - Sessione 05 completata, sistema multi-agente funzionante
- [ ] **Instradamento implementato** - Sessione 06 completata, selezione intelligente dei modelli funzionante
- [ ] **Progetto personalizzato** - Hai applicato gli schemi del workshop a un tuo caso d'uso

---

## 🤝 Contribuire

Hai trovato un problema o hai un suggerimento? Accogliamo con piacere i contributi!

- **Segnala problemi**: [Problemi di GitHub](https://github.com/microsoft/edgeai-for-beginners/issues)
- **Suggerisci miglioramenti**: [Discussioni su GitHub](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **Invia PR**: Consulta [Linee guida per contribuire](../../AGENTS.md)

---

## 📄 Licenza

Questo workshop fa parte del repository [EdgeAI for Beginners](https://github.com/microsoft/edgeai-for-beginners) ed è distribuito con licenza [MIT](../../../../LICENSE).

---

**Pronto a creare applicazioni Edge AI pronte per la produzione?**  
**Inizia da [Sessione 01: Avvio della chat](./session01_chat_bootstrap.ipynb) →**

---

*Ultimo aggiornamento: 8 ottobre 2025 | Versione del workshop: 2.0*

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->