# EdgeAI per principianti - Workshop

> **Percorso di apprendimento pratico per creare applicazioni Edge AI pronte per la produzione**
>
> Impara a distribuire l'IA localmente con Microsoft Foundry Local, dal primo completamento di chat all'orchestrazione multi-agente in 6 sessioni progressive.

---

## 🎯 Introduzione

Benvenuto al **Workshop EdgeAI per principianti** - la guida pratica e operativa per creare applicazioni intelligenti che funzionano interamente su hardware locale. Questo workshop trasforma i concetti teorici dell'Edge AI in competenze reali attraverso esercizi progressivamente più impegnativi con Microsoft Foundry Local e Small Language Model (SLM).

### Perché questo workshop?

**La rivoluzione dell'Edge AI è arrivata**

Le organizzazioni di tutto il mondo stanno passando dall'IA dipendente dal cloud all'edge computing per tre motivi fondamentali:

1. **Privacy e conformità** - Elabora localmente i dati sensibili senza trasmetterli al cloud (HIPAA, GDPR, normative finanziarie)
2. **Prestazioni** - Elimina la latenza di rete (50-500 ms in locale contro 500-2000 ms per il round trip nel cloud)
3. **Controllo dei costi** - Elimina i costi API per token e scala senza spese per il cloud

**Ma l'Edge AI è diverso**

L'esecuzione dell'IA in locale richiede nuove competenze:
- Selezione e ottimizzazione dei modelli in base ai vincoli delle risorse
- Gestione dei servizi locali e accelerazione hardware
- Progettazione dei prompt per modelli più piccoli
- Modelli di distribuzione in produzione per dispositivi edge

**Questo workshop fornisce queste competenze**

Nel corso di sei sessioni mirate, passerai da un semplice esempio di chat locale al confronto tra modelli, al recupero delle informazioni e ai modelli multi-agente. Scegli gli esercizi facoltativi in base alla tua configurazione e al tempo disponibile.

---

## 📚 Obiettivi di apprendimento

Al termine di questo workshop, sarai in grado di:

### Competenze fondamentali
1. **Distribuire e gestire servizi IA locali**
   - Installare e configurare Microsoft Foundry Local
   - Selezionare i modelli adatti alla distribuzione edge
   - Gestire il ciclo di vita dei modelli (download, caricamento, cache)
   - Monitorare l'utilizzo delle risorse e ottimizzare le prestazioni

2. **Creare applicazioni basate sull'IA**
   - Implementare localmente completamenti di chat compatibili con OpenAI
   - Progettare prompt efficaci per Small Language Model
   - Gestire risposte in streaming per migliorare l'esperienza utente
   - Integrare modelli locali nelle applicazioni esistenti

3. **Creare sistemi RAG (generazione aumentata dal recupero) (Retrieval Augmented Generation)**
   - Creare ricerche semantiche con gli embedding
   - Basare le risposte degli LLM su conoscenze specifiche del dominio
   - Valutare la qualità dei sistemi RAG con metriche standard del settore
   - Passare dal prototipo alla produzione

4. **Ottimizzare le prestazioni dei modelli**
   - Confrontare più modelli per il proprio caso d'uso
   - Misurare latenza, throughput e tempo al primo token
   - Selezionare i modelli ottimali in base alla velocità/e ai compromessi sulla qualità
   - Confrontare in scenari reali i compromessi tra SLM e LLM

5. **Orchestrare sistemi multi-agente**
   - Progettare agenti specializzati per attività diverse
   - Implementare la memoria degli agenti e la gestione del contesto
   - Coordinare gli agenti nei flussi di lavoro complessi
   - Instradare intelligentemente le richieste tra più modelli

6. **Distribuire soluzioni pronte per la produzione**
   - Implementare la gestione degli errori e la logica di ripetizione
   - Monitorare l'utilizzo dei token e le risorse di sistema
   - Creare architetture scalabili con modelli che fungono da strumenti
   - Pianificare percorsi di migrazione dall'edge a soluzioni ibride (edge + cloud)

---

## 🎓 Risultati di apprendimento

### Cosa realizzerai

Al termine di questo workshop, avrai creato:

| Sessione | Risultato finale | Competenze dimostrate |
|---------|-------------|---------------------|
| **1** | Applicazione di chat con streaming | Configurazione del servizio, completamenti di base, esperienza utente in streaming |
| **2** | Sistema RAG con valutazione | Embedding, ricerca semantica, metriche di qualità |
| **3** | Suite di benchmark multi-modello | Misurazione delle prestazioni, confronto tra modelli |
| **4** | Confronto SLM e LLM | Analisi dei compromessi, strategie di ottimizzazione |
| **5** | Orchestratore multi-agente | Progettazione degli agenti, gestione della memoria, coordinamento |
| **6** | Sistema di instradamento intelligente | Rilevamento dell'intento, selezione dei modelli, scalabilità |

### Matrice delle competenze

| Livello di competenza | Sessioni 1-2 | Sessioni 3-4 | Sessioni 5-6 |
|-------------|-------------|-------------|-------------|
| **Principiante** | ✅ Configurazione e nozioni di base | ⚠️ Impegnativo | ❌ Troppo avanzato |
| **Intermedio** | ✅ Ripasso rapido | ✅ Apprendimento fondamentale | ⚠️ Obiettivi aggiuntivi |
| **Avanzato** | ✅ Da completare facilmente | ✅ Approfondimento | ✅ Modelli per la produzione |

### Competenze utili per la carriera

**Dopo questo workshop, sarai pronto a:**

✅ **Creare applicazioni che mettono la privacy al primo posto**
- Applicazioni sanitarie che gestiscono PHI/e PII localmente
- Servizi finanziari con requisiti di conformità
- Sistemi governativi che richiedono la sovranità dei dati

✅ **Ottimizzare per gli ambienti edge**
- Dispositivi IoT con risorse limitate
- Applicazioni mobili progettate per funzionare offline
- Sistemi in tempo reale a bassa latenza

✅ **Progettare architetture intelligenti**
- Sistemi multi-agente per flussi di lavoro complessi
- Distribuzioni ibride edge-cloud
- Infrastrutture IA ottimizzate per i costi

✅ **Guidare iniziative di Edge AI**
- Valutare la fattibilità dell'Edge AI per i progetti
- Selezionare modelli e framework adatti
- Progettare soluzioni IA locali scalabili

---

## 🗺️ Struttura del workshop

### Panoramica delle sessioni (6 sessioni × 30 minuti = 3 ore)

| Sessione | Argomento | Focus | Durata |
|---------|-------|-------|----------|
| **1** | Primi passi con Foundry Local | Installazione, convalida, primi completamenti | 30 min |
| **2** | Creazione di soluzioni IA con RAG | Progettazione dei prompt, embedding, valutazione | 30 min |
| **3** | Modelli open source | Individuazione, benchmark e selezione dei modelli | 30 min |
| **4** | Modelli all'avanguardia | SLM e LLM, ottimizzazione, framework | 30 min |
| **5** | Agenti basati sull'IA | Progettazione degli agenti, orchestrazione, memoria | 30 min |
| **6** | Modelli come strumenti | Instradamento, concatenazione, strategie di scalabilità | 30 min |

---

## 🚀 Avvio rapido

### Prerequisiti

**Requisiti di sistema:**
- **Sistema operativo**: Windows 10/11, macOS 11+ o Linux (Ubuntu 20.04+)
- **RAM**: 8 GB minimo, 16 GB+ consigliati
- **Spazio di archiviazione**: 10 GB+ di spazio libero per i modelli
- **CPU**: Processore moderno con supporto AVX2
- **GPU** (facoltativa): compatibile con CUDA o NPU Qualcomm per l'accelerazione

**Requisiti software:**
- **Python 3.11+** ([Download](https://www.python.org/downloads/))
- **Microsoft Foundry Local** ([Guida all'installazione](#1-install-foundry-local))
- **Git** ([Download](https://git-scm.com/downloads))
- **Visual Studio Code** (consigliato) ([Download](https://code.visualstudio.com/))

### Configurazione in 3 passaggi

#### 1. Installa Foundry Local

**Windows:**
```powershell
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Verifica dell'installazione:**
```bash
foundry --version
foundry server status
```

**Per questo esempio, avvia Foundry Local specificando esplicitamente una porta**

```bash
# Choose a port for this example; Foundry Local may otherwise use a dynamic port.
foundry server start --port 58123

# Or use a different port
foundry server start --port 58000
```

**Verifica che funzioni:**
```bash
# Check service status
foundry server status

# Test the endpoint
curl http://127.0.0.1:58123/v1/models
```
**Ricerca dei modelli disponibili**
Per vedere quali modelli sono disponibili nella tua istanza di Foundry Local, puoi interrogare l'endpoint dei modelli:

```bash
# cmd/bash/powershell
foundry model list
```

Uso dell'endpoint Web 

```bash
# Windows PowerShell
powershell -Command "Invoke-RestMethod -Uri 'http://127.0.0.1:58123/v1/models' -Method Get"

# Or using curl (if available)
curl http://127.0.0.1:58123/v1/models
```

#### 2. Clona il repository e installa le dipendenze

```bash
# Clone repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners/Workshop

# Create virtual environment
python -m venv .venv

# Activate virtual environment
# Windows:
.\.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

#### 3. Esegui il primo esempio

```bash
# Start Foundry Local and load a model
foundry run phi-4-mini

# Run the chat bootstrap sample
cd samples
python -m session01.chat_bootstrap "What is edge AI?"
```

**✅ Completato!** Dovresti vedere una risposta in streaming sull'Edge AI.

---

## 📦 Risorse del workshop

### Esempi Python

Esempi pratici progressivi che illustrano ogni concetto:

| Sessione | Esempio | Descrizione | Tempo di esecuzione |
|---------|--------|-------------|----------|
| 1 | [`chat_bootstrap.py`](../../../Workshop/samples/session01/chat_bootstrap.py) | Chat di base e in streaming | ~30 s |
| 2 | [`rag_pipeline.py`](../../../Workshop/samples/session02/rag_pipeline.py) | RAG con embedding | ~45 s |
| 2 | [`rag_eval_ragas.py`](../../../Workshop/samples/session02/rag_eval_ragas.py) | Valutazione della qualità RAG | ~60 s |
| 3 | [`benchmark_oss_models.py`](../../../Workshop/samples/session03/benchmark_oss_models.py) | Benchmark multi-modello | ~2-3 min |
| 4 | [`model_compare.py`](../../../Workshop/samples/session04/model_compare.py) | Confronto SLM e LLM | ~45 s |
| 5 | [`agents_orchestrator.py`](../../../Workshop/samples/session05/agents_orchestrator.py) | Sistema multi-agente | ~60 s |
| 6 | [`models_router.py`](../../../Workshop/samples/session06/models_router.py) | Instradamento basato sull'intento | ~45 s |
| 6 | [`models_pipeline.py`](../../../Workshop/samples/session06/models_pipeline.py) | Pipeline a più passaggi | ~60 s |

### Notebook Jupyter

Esplorazione interattiva con spiegazioni e visualizzazioni:

| Sessione | Notebook | Descrizione | Difficoltà |
|---------|----------|-------------|------------|
| 1 | [`session01_chat_bootstrap.ipynb`](./notebooks/session01_chat_bootstrap.ipynb) | Nozioni di base sulla chat e streaming | ⭐ Principiante |
| 2 | [`session02_rag_pipeline.ipynb`](./notebooks/session02_rag_pipeline.ipynb) | Creazione di un sistema RAG | ⭐⭐ Intermedio |
| 2 | [`session02_rag_eval_ragas.ipynb`](./notebooks/session02_rag_eval_ragas.ipynb) | Valutazione della qualità RAG | ⭐⭐ Intermedio |
| 3 | [`session03_benchmark_oss_models.ipynb`](./notebooks/session03_benchmark_oss_models.ipynb) | Benchmark dei modelli | ⭐⭐ Intermedio |
| 4 | [`session04_model_compare.ipynb`](./notebooks/session04_model_compare.ipynb) | Confronto tra modelli | ⭐⭐ Intermedio |
| 5 | [`session05_agents_orchestrator.ipynb`](./notebooks/session05_agents_orchestrator.ipynb) | Orchestrazione degli agenti | ⭐⭐⭐ Avanzato |
| 6 | [`session06_models_router.ipynb`](./notebooks/session06_models_router.ipynb) | Instradamento dell'intento | ⭐⭐⭐ Avanzato |
| 6 | [`session06_models_pipeline.ipynb`](./notebooks/session06_models_pipeline.ipynb) | Orchestrazione della pipeline | ⭐⭐⭐ Avanzato |

### Documentazione

Guide e riferimenti completi:

| Documento | Descrizione | Da usare quando |
|----------|-------------|----------|
| [QUICK_START.md](./QUICK_START.md) | Guida alla configurazione rapida | Si parte da zero |
| [QUICK_REFERENCE.md](./QUICK_REFERENCE.md) | Promemoria di comandi e API | Servono risposte rapide |
| [FOUNDRY_SDK_QUICKREF.md](./FOUNDRY_SDK_QUICKREF.md) | Modelli ed esempi dell'SDK | Scrittura del codice |
| [ENV_CONFIGURATION.md](./ENV_CONFIGURATION.md) | Guida alle variabili d'ambiente | Configurazione degli esempi |
| [notebooks/TROUBLESHOOTING.md](./notebooks/TROUBLESHOOTING.md) | Problemi comuni e soluzioni | Risoluzione dei problemi |

---

## 🎓 Consigli sul percorso di apprendimento

### Per principianti (3-4 ore)
1. ✅ Sessione 1: Primi passi (concentrati sulla configurazione e sulla chat di base)
2. ✅ Sessione 2: Nozioni di base sul RAG (inizialmente salta la valutazione)
3. ✅ Sessione 3: Benchmark semplice (solo 2 modelli)
4. ⏭️ Per ora salta le sessioni 4-6
5. 🔄 Torna alle sessioni 4-6 dopo aver creato la prima applicazione

### Per sviluppatori di livello intermedio (3 ore)
1. ⚡ Sessione 1: Verifica rapida della configurazione
2. ✅ Sessione 2: Pipeline RAG completa con valutazione
3. ✅ Sessione 3: Suite completa di benchmark
4. ✅ Sessione 4: Ottimizzazione dei modelli
5. ✅ Sessioni 5-6: Concentrati sui modelli architetturali

### Per professionisti esperti (2-3 ore)
1. ⚡ Sessioni 1-3: Ripasso e verifica rapidi
2. ✅ Sessione 4: Approfondimento sull'ottimizzazione
3. ✅ Sessione 5: Architettura multi-agente
4. ✅ Sessione 6: Modelli per la produzione e scalabilità
5. 🚀 Approfondimento: crea una logica di instradamento personalizzata e distribuzioni ibride

---

## Pacchetto di sessioni del workshop (Laboratori mirati di 30 minuti)

Se segui il formato compatto del workshop in 6 sessioni, usa queste guide dedicate (ognuna corrisponde ai documenti dei moduli più ampi riportati sopra e li integra):

| Sessione del workshop | Guida | Focus principale |
|------------------|-------|------------|
| 1 | [Session01-GettingStartedFoundryLocal](./Session01-GettingStartedFoundryLocal.md) | Installazione, convalida, esecuzione di phi e GPT-OSS-20B, accelerazione |
| 2 | [Session02-BuildAISolutionsRAG](./Session02-BuildAISolutionsRAG.md) | Progettazione dei prompt, modelli RAG, grounding di CSV e documenti, migrazione |
| 3 | [Session03-OpenSourceModels](./Session03-OpenSourceModels.md) | Integrazione Hugging Face, benchmark, selezione dei modelli |
| 4 | [Session04-CuttingEdgeModels](./Session04-CuttingEdgeModels.md) | SLM e LLM, WebGPU, RAG con Chainlit, accelerazione ONNX |
| 5 | [Session05-AIPoweredAgents](./Session05-AIPoweredAgents.md) | Ruoli degli agenti, memoria, strumenti, orchestrazione |
| 6 | [Session06-ModelsAsTools](./Session06-ModelsAsTools.md) | Instradamento, concatenazione, percorso di scalabilità verso Azure |

Ogni file di sessione include: abstract, obiettivi di apprendimento, flusso della demo di 30 minuti, progetto iniziale, checklist di convalida, risoluzione dei problemi e riferimenti all'SDK Python ufficiale di Foundry Local.

### Script di esempio

Installare le dipendenze del workshop (Windows):

```powershell
cd Workshop
py -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
```

macOS / Linux:

```bash
cd Workshop
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Se si esegue il servizio Foundry Local su un (Windows) computer o VM diverso da macOS, esportare l'endpoint:

```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

| Sessione | Script(s) | Descrizione |
|---------|-----------|-------------|
| 1 | `samples/session01/chat_bootstrap.py` | Avvio del servizio e chat in streaming |
| 2 | `samples/session02/rag_pipeline.py` | RAG minimale (embedding in memoria) |
|   | `samples/session02/rag_eval_ragas.py` | Valutazione RAG con metriche ragas |
| 3 | `samples/session03/benchmark_oss_models.py` | Benchmarking della latenza e del throughput di più modelli |
| 4 | `samples/session04/model_compare.py` | Confronto SLM e LLM (latenza e output di esempio) |
| 5 | `samples/session05/agents_orchestrator.py` | Pipeline di ricerca a due agenti → revisione editoriale |
| 6 | `samples/session06/models_router.py` | Demo di instradamento basato sull'intento |
|   | `samples/session06/models_pipeline.py` | Piano a più passaggi/esegui/catena di perfezionamento |

### Variabili d'ambiente (Comuni a tutti gli esempi)

| Variabile | Scopo | Esempio |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | Alias predefinito del singolo modello per gli esempi di base | `qwen3-0.6b` |
| `SLM_ALIAS` / `LLM_ALIAS` | SLM esplicito rispetto a un modello più grande per il confronto | `qwen3-0.6b` / `qwen2.5-7b` |
| `BENCH_MODELS` | Elenco separato da virgole degli alias da sottoporre a benchmark | `qwen2.5-0.5b,mistral-7b-v0.2` |
| `BENCH_ROUNDS` | Ripetizioni del benchmark per modello | `3` |
| `BENCH_PROMPT` | Prompt usato nel benchmarking | `Explain retrieval augmented generation briefly.` |
| `EMBED_MODEL` | Modello di embedding sentence-transformers | `sentence-transformers/all-MiniLM-L6-v2` |
| `RAG_QUESTION` | Sovrascrive la query di test per la pipeline RAG | `Why use RAG with local inference?` |
| `AGENT_QUESTION` | Sovrascrive la query della pipeline degli agenti | `Explain why edge AI matters for compliance.` |
| `AGENT_MODEL_PRIMARY` | Alias del modello per l'agente di ricerca | `qwen3-0.6b` |
| `AGENT_MODEL_EDITOR` | Alias del modello per l'agente editoriale (può essere diverso) | `gpt-oss-20b` |
| `SHOW_USAGE` | Quando `1`, stampa l'utilizzo dei token per ogni completamento | `1` |
| `RETRY_ON_FAIL` | Quando `1`, riprova una volta in caso di errori temporanei di chat | `1` |
| `RETRY_BACKOFF` | Secondi di attesa prima di riprovare | `1.0` |

Se una variabile non è impostata, gli script ricorrono a valori predefiniti ragionevoli. Per le demo con un singolo modello, in genere basta `FOUNDRY_LOCAL_ALIAS`.

### Modulo di utilità

Tutti gli esempi ora condividono un helper `samples/workshop_utils.py` che fornisce:

* Memorizzazione nella cache `FoundryLocalManager` e creazione del client OpenAI
* `chat_once()` helper con ripetizione dei tentativi e stampa dell'utilizzo opzionali
* Semplice report sull'utilizzo dei token (abilita tramite `SHOW_USAGE=1`)

Questo riduce le duplicazioni e mette in evidenza le best practice per un'orchestrazione efficiente dei modelli locali.

## Miglioramenti opzionali (Trasversali alle sessioni)

| Tema | Miglioramento | Sessioni | Variabile d'ambiente / Opzione |
|-------|-------------|----------|--------------|
| Determinismo | Temperatura fissa e set di prompt stabili | 1–6 | Imposta `temperature=0`, `top_p=1` |
| Visibilità dell'utilizzo dei token | Insegnamento coerente dell'efficienza/dell'efficienza | 1–6 | `SHOW_USAGE=1` |
| Primo token in streaming | Metrica della latenza percepita | 1,3,4,6 | `BENCH_STREAM=1` (benchmark) |
| Resilienza ai nuovi tentativi | Gestisce gli avvii a freddo temporanei | Tutte | `RETRY_ON_FAIL=1` + `RETRY_BACKOFF` |
| Agenti multi-modello | Specializzazione eterogenea dei ruoli | 5 | `AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR` |
| Instradamento adattivo | Euristiche basate su intento e costo | 6 | Estendi il router con una logica di escalation |
| Memoria vettoriale | Richiamo semantico a lungo termine | 2,5,6 | Integra FAISS/Indice di embedding Chroma |
| Esportazione delle tracce | Verifica e valutazione | 2,5,6 | Aggiunge righe JSON per ogni passaggio |
| Rubriche di qualità | Monitoraggio qualitativo | 3–6 | Prompt secondari per il punteggio |
| Test di smoke | Convalida rapida prima del workshop | Tutte | `python Workshop/tests/smoke.py` |

### Avvio rapido deterministico

```powershell
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
python Workshop\tests\smoke.py
```

Aspettati conteggi di token stabili tra input identici ripetuti.

### Valutazione RAG (Sessione 2)

Usa `rag_eval_ragas.py` per calcolare la pertinenza della risposta, la fedeltà e la precisione del contesto su un piccolo set di dati sintetico:

```powershell
cd Workshop/samples
python -m session02.rag_eval_ragas
```

Estendi fornendo un file JSONL più grande di domande, contesti e verità di riferimento, quindi convertendolo in un `Dataset`.

## Appendice: accuratezza dei comandi CLI

Il workshop utilizza deliberatamente solo i comandi CLI di Foundry Local / stabili e attualmente documentati.

### Comandi stabili citati

| Categoria | Comando | Scopo |
|----------|---------|---------|
| Base | `foundry --version` | Mostra la versione installata |
| Servizio | `foundry server start` | Avvia il servizio locale (se non si avvia automaticamente) |
| Servizio | `foundry server status` | Mostra lo stato del servizio |
| Modelli | `foundry model list` | Elenca il catalogo / modelli disponibili |
| Modelli | `foundry model download <alias>` | Scarica i pesi del modello nella cache |
| Modelli | `foundry run <alias>` | Esegue un modello; la CLI lo scarica se necessario |
| Modelli | `foundry model unload <alias>` | Scarica un modello dalla memoria |
| Modelli | `foundry complete <model> "<prompt>"` | Invia un prompt singolo |
| Servizio | `foundry server stop` | Arresta il server Foundry Local |
| Cache | `foundry cache remove <alias>` | Rimuove un modello dalla cache |
| Cache | `foundry cache list` | Elenca i modelli (scaricati) nella cache |

### Schema per un prompt singolo

Invece di un `model chat` sottocomando deprecato, usa:

```powershell
foundry complete <alias> "Your question here"
```

Esegue un singolo ciclo di/risposta al prompt e poi termina.

### Schemi rimossi / Schemi da evitare

| Deprecato / Non documentato | Alternativa / Indicazioni |
|---------------------------|------------------------|
| `foundry model chat <model> "..."` | `foundry complete <model> "..."` |
| `foundry model list --running` | Usa `foundry model list` |
| `foundry model list --cached` | Usa `foundry cache list` |
| `foundry model stats <model>` | Usa uno script Python di benchmark e gli strumenti del sistema operativo (Gestione attività / `nvidia-smi`) |
| `foundry model benchmark ...` | `samples/session03/benchmark_oss_models.py` |

### Benchmarking e telemetria

- Latenza, p95, token/sec: `samples/session03/benchmark_oss_models.py`
- Latenza del primo token (streaming): imposta `BENCH_STREAM=1`
- Utilizzo delle risorse: monitor del sistema operativo (Gestione attività, Monitoraggio Attività, `nvidia-smi`).

Quando i nuovi comandi di telemetria CLI si saranno stabilizzati a monte, potranno essere integrati con modifiche minime ai file markdown delle sessioni.

### Controllo automatico del lint

Un linter automatico impedisce la reintroduzione di schemi CLI deprecati nei blocchi di codice delimitati dei file markdown:

Script: `Workshop/scripts/lint_markdown_cli.py`

Gli schemi deprecati vengono bloccati all'interno dei blocchi di codice.

Alternative consigliate:
| Deprecato | Alternativa |
|------------|-------------|
| `foundry model chat <a> "..."` | `foundry complete <a> "..."` |
| `model list --running` | `model list` |
| `model list --cached` | `cache list` |
| `model stats` | Script di benchmark e strumenti di sistema |
| `model benchmark` | `samples/session03/benchmark_oss_models.py` |
| `model list --available` | `model list` |

Esegui localmente:
```powershell
python Workshop\scripts\lint_markdown_cli.py --verbose
```

GitHub Action: `.github/workflows/markdown-cli-lint.yml` viene eseguita a ogni push e PR.

Hook pre-commit facoltativo:
```bash
echo "python Workshop/scripts/lint_markdown_cli.py" > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```

## Tabella rapida di migrazione da CLI a SDK

| Attività | Comando CLI in una riga | Equivalente SDK (Python) Equivalente | Note |
|------|---------------|-------------------------|-------|
| Eseguire un modello una volta (prompt) | `foundry complete qwen3-0.6b "Hello"` | Inizializza `FoundryLocalManager` con `Configuration`, usa `manager.catalog.get_model("qwen3-0.6b")`, scaricalo/caricalo, chiama `manager.start_web_service()`, poi usa `manager.urls[0] + "/v1"` | SDK 2.5.0 singleton e schema facoltativo del servizio web |
| Scaricare (cache) modello | `foundry model download qwen2.5-0.5b` | `model = manager.catalog.get_model("qwen2.5-0.5b"); model.download()` | Risolve il modello dal catalogo dell'SDK |
| Elenca il catalogo | `foundry model list` | `# use manager for each alias or maintain known list` | La CLI aggrega; l'SDK attualmente richiede l'istanziazione per ogni alias |
| Elencare i modelli nella cache | `foundry cache list` | Usa la CLI di Foundry Local per ispezionare i modelli scaricati | SDK 2.5.0 gestisce i modelli tramite il catalogo |
| Ottenere l'URL dell'endpoint | (implicito) | `manager.urls[0] + "/v1"` | Richiede la configurazione del servizio web facoltativo |
| Preparare un modello | `foundry run <alias>` poi il primo prompt | `chat_once(alias, messages=[...])` (utilità) | Le utilità gestiscono il riscaldamento iniziale della latenza a freddo |
| Misurare la latenza | `python -m session03.benchmark_oss_models` | `import benchmark_oss_models` (o nuovo script di esportazione) | Preferisci lo script per metriche coerenti |
| Arrestare / scaricare il modello dalla memoria | `foundry model unload <alias>` | (Non disponibile – riavvia il servizio / processo) | In genere non è necessario per il flusso del workshop |
| Recuperare l'utilizzo dei token | (visualizzare l'output) | `resp.usage.total_tokens` | Fornito se il backend restituisce un oggetto di utilizzo |

## Esportazione markdown del benchmark

Usa lo script `Workshop/scripts/export_benchmark_markdown.py` per eseguire un nuovo benchmark (la stessa logica di `samples/session03/benchmark_oss_models.py`) e generare una tabella markdown compatibile con GitHub e il JSON grezzo.

### Esempio

```powershell
python Workshop\scripts\export_benchmark_markdown.py --models "qwen2.5-0.5b,mistral-7b-v0.2" --prompt "Explain retrieval augmented generation briefly." --rounds 3 --output benchmark_report.md
```

File generati:
| File | Contenuto |
|------|----------|
| `benchmark_report.md` | Tabella markdown e suggerimenti per l'interpretazione |
| `benchmark_report.json` | Array di metriche grezze (per il confronto / monitoraggio delle tendenze) |

Imposta `BENCH_STREAM=1` nell'ambiente per includere la latenza del primo token, se supportata.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->