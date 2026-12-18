# EdgeAI pentru începători - atelier

> **Parcurs practic de învățare pentru dezvoltarea de aplicații Edge AI gata de producție**
>
> Stăpâniți implementarea locală a inteligenței artificiale cu Microsoft Foundry Local, de la prima completare de chat până la orchestrarea mai multor agenți, în 6 sesiuni progresive.

---

## 🎯 Introducere

Bun venit la atelierul **EdgeAI pentru începători** - ghidul practic, bazat pe exerciții, pentru dezvoltarea de aplicații inteligente care rulează complet pe hardware local. Acest atelier transformă conceptele teoretice Edge AI în competențe practice prin exerciții cu dificultate progresivă, folosind Microsoft Foundry Local și modele lingvistice mici (SLM-uri).

### De ce acest atelier?

**Revoluția Edge AI este aici**

Organizațiile din întreaga lume trec de la inteligența artificială dependentă de cloud la edge computing din trei motive esențiale:

1. **Confidențialitate și conformitate** - Procesați local date sensibile, fără transmitere în cloud (HIPAA, GDPR, reglementări financiare)
2. **Performanță** - Eliminați latența rețelei (50–500 ms local, față de 500–2000 ms pentru o călătorie dus-întors prin cloud)
3. **Controlul costurilor** - Eliminați costurile API per token și scalați fără cheltuieli pentru cloud

**Dar Edge AI este diferit**

Rularea inteligenței artificiale local necesită competențe noi:
- Selectarea și optimizarea modelelor pentru resurse limitate
- Gestionarea serviciilor locale și accelerarea hardware
- Proiectarea prompturilor pentru modele mai mici
- Modele de implementare în producție pentru dispozitive edge

**Acest atelier vă oferă aceste competențe**

În șase sesiuni concentrate, veți trece de la un exemplu de bază de chat local la compararea modelelor, recuperarea informațiilor și modele cu mai mulți agenți. Alegeți exercițiile opționale în funcție de configurația și timpul disponibil.

---

## 📚 Obiective de învățare

La finalizarea acestui atelier, veți putea să:

### Competențe de bază
1. **Implementați și gestionați servicii AI locale**
   - Instalați și configurați Microsoft Foundry Local
   - Selectați modele potrivite pentru implementarea edge
   - Gestionați ciclul de viață al modelelor (descărcare, încărcare, stocare în cache)
   - Monitorizați utilizarea resurselor și optimizați performanța

2. **Dezvoltați aplicații bazate pe inteligență artificială**
   - Implementați local completări de chat compatibile cu OpenAI
   - Proiectați prompturi eficiente pentru modelele lingvistice mici
   - Gestionați răspunsuri transmise în flux pentru o experiență mai bună
   - Integrați modele locale în aplicațiile existente

3. **Creați sisteme RAG (Generare augmentată prin recuperare) de informații**
   - Construiți căutare semantică folosind încorporări
   - Fundamentați răspunsurile LLM pe cunoștințe specifice domeniului
   - Evaluați calitatea RAG cu metrici standard din industrie
   - Scalați de la prototip la producție

4. **Optimizați performanța modelelor**
   - Comparați mai multe modele pentru cazul dvs. de utilizare
   - Măsurați latența, debitul și timpul până la primul token
   - Selectați modelele optime în funcție de viteză/și compromisurile de calitate
   - Comparați compromisurile dintre SLM și LLM în situații reale

5. **Orchestrați sisteme cu mai mulți agenți**
   - Proiectați agenți specializați pentru diferite sarcini
   - Implementați memoria agenților și gestionarea contextului
   - Coordonați agenții în fluxuri de lucru complexe
   - Direcționați inteligent solicitările între mai multe modele

6. **Implementați soluții gata de producție**
   - Implementați gestionarea erorilor și logica de reîncercare
   - Monitorizați utilizarea tokenurilor și resursele sistemului
   - Construiți arhitecturi scalabile cu modele de tip model-ca-instrument
   - Planificați căi de migrare de la edge la hibrid (edge + cloud)

---

## 🎓 Rezultatele învățării

### Ce veți construi

La finalul acestui atelier, veți fi creat:

| Sesiune | Rezultat | Competențe demonstrate |
|---------|-------------|---------------------|
| **1** | Aplicație de chat cu transmitere în flux | Configurarea serviciului, completări de bază, experiență de utilizare pentru fluxul de date |
| **2** | Sistem RAG cu evaluare | Încorporări, căutare semantică, metrici de calitate |
| **3** | Suită de comparare a mai multor modele | Măsurarea performanței, compararea modelelor |
| **4** | Comparator SLM vs. LLM | Analiza compromisurilor, strategii de optimizare |
| **5** | Orchestrator cu mai mulți agenți | Proiectarea agenților, gestionarea memoriei, coordonare |
| **6** | Sistem inteligent de rutare | Detectarea intenției, selectarea modelelor, scalabilitate |

### Matricea competențelor

| Nivel de competență | Sesiunea 1-2 | Sesiunea 3-4 | Sesiunea 5-6 |
|-------------|-------------|-------------|-------------|
| **Începător** | ✅ Configurare și noțiuni de bază | ⚠️ Provocator | ❌ Prea avansat |
| **Intermediar** | ✅ Recapitulare rapidă | ✅ Învățare esențială | ⚠️ Obiective suplimentare |
| **Avansat** | ✅ Parcurgere rapidă | ✅ Perfecționare | ✅ Modele de producție |

### Competențe pentru carieră

**După acest atelier, veți fi pregătit să:**

✅ **Construiți aplicații care pun confidențialitatea pe primul loc**
- Aplicații medicale care gestionează PHI/și PII local
- Servicii financiare cu cerințe de conformitate
- Sisteme guvernamentale cu cerințe de suveranitate a datelor

✅ **Optimizați pentru medii edge**
- Dispozitive IoT cu resurse limitate
- Aplicații mobile concepute să funcționeze fără conexiune
- Sisteme în timp real cu latență redusă

✅ **Proiectați arhitecturi inteligente**
- Sisteme cu mai mulți agenți pentru fluxuri de lucru complexe
- Implementări hibride edge-cloud
- Infrastructură AI cu costuri optimizate

✅ **Coordonați inițiative Edge AI**
- Evaluați fezabilitatea Edge AI pentru proiecte
- Selectați modele și cadre de lucru adecvate
- Proiectați soluții AI locale scalabile

---

## 🗺️ Structura atelierului

### Prezentarea sesiunilor (6 sesiuni × 30 de minute = 3 ore)

| Sesiune | Subiect | Conținut principal | Durată |
|---------|-------|-------|----------|
| **1** | Primii pași cu Foundry Local | Instalare, validare, primele completări | 30 min |
| **2** | Dezvoltarea soluțiilor AI cu RAG | Proiectarea prompturilor, încorporări, evaluare | 30 min |
| **3** | Modele open-source | Descoperirea, compararea și selectarea modelelor | 30 min |
| **4** | Modele de ultimă generație | SLM vs. LLM, optimizare, cadre de lucru | 30 min |
| **5** | Agenți bazați pe inteligență artificială | Proiectarea agenților, orchestrare, memorie | 30 min |
| **6** | Modelele ca instrumente | Rutare, înlănțuire, strategii de scalare | 30 min |

---

## 🚀 Pornire rapidă

### Cerințe preliminare

**Cerințe de sistem:**
- **Sistem de operare**: Windows 10/11, macOS 11+ sau Linux (Ubuntu 20.04+)
- **Memorie RAM**: Minimum 8 GB, recomandat 16 GB+
- **Stocare**: Peste 10 GB de spațiu liber pentru modele
- **CPU**: Procesor modern cu suport AVX2
- **GPU** (opțional): compatibil cu CUDA sau NPU Qualcomm pentru accelerare

**Cerințe software:**
- **Python 3.11+** ([Descărcare](https://www.python.org/downloads/))
- **Microsoft Foundry Local** ([Ghid de instalare](#1-install-foundry-local))
- **Git** ([Descărcare](https://git-scm.com/downloads))
- **Visual Studio Code** (recomandat) ([Descărcare](https://code.visualstudio.com/))

### Configurarea în 3 pași

#### 1. Instalați Foundry Local

**Windows:**
```powershell
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Verificați instalarea:**
```bash
foundry --version
foundry server status
```

**Porniți Foundry Local pentru acest exemplu, specificând explicit un port**

```bash
# Choose a port for this example; Foundry Local may otherwise use a dynamic port.
foundry server start --port 58123

# Or use a different port
foundry server start --port 58000
```

**Verificați dacă funcționează:**
```bash
# Check service status
foundry server status

# Test the endpoint
curl http://127.0.0.1:58123/v1/models
```
**Găsirea modelelor disponibile**
Pentru a vedea ce modele sunt disponibile în instanța Foundry Local, puteți interoga endpointul pentru modele:

```bash
# cmd/bash/powershell
foundry model list
```

Utilizarea endpointului web 

```bash
# Windows PowerShell
powershell -Command "Invoke-RestMethod -Uri 'http://127.0.0.1:58123/v1/models' -Method Get"

# Or using curl (if available)
curl http://127.0.0.1:58123/v1/models
```

#### 2. Clonați depozitul și instalați dependențele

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

#### 3. Rulați primul exemplu

```bash
# Start Foundry Local and load a model
foundry run phi-4-mini

# Run the chat bootstrap sample
cd samples
python -m session01.chat_bootstrap "What is edge AI?"
```

**✅ Succes!** Ar trebui să vedeți un răspuns transmis în flux despre Edge AI.

---

## 📦 Resursele atelierului

### Exemple Python

Exemple practice progresive care demonstrează fiecare concept:

| Sesiune | Exemplu | Descriere | Timp de rulare |
|---------|--------|-------------|----------|
| 1 | [`chat_bootstrap.py`](../../../Workshop/samples/session01/chat_bootstrap.py) | Chat de bază și în flux | ~30 s |
| 2 | [`rag_pipeline.py`](../../../Workshop/samples/session02/rag_pipeline.py) | RAG cu încorporări | ~45 s |
| 2 | [`rag_eval_ragas.py`](../../../Workshop/samples/session02/rag_eval_ragas.py) | Evaluarea calității RAG | ~60 s |
| 3 | [`benchmark_oss_models.py`](../../../Workshop/samples/session03/benchmark_oss_models.py) | Compararea mai multor modele | ~2-3 min |
| 4 | [`model_compare.py`](../../../Workshop/samples/session04/model_compare.py) | Compararea SLM cu LLM | ~45 s |
| 5 | [`agents_orchestrator.py`](../../../Workshop/samples/session05/agents_orchestrator.py) | Sistem cu mai mulți agenți | ~60 s |
| 6 | [`models_router.py`](../../../Workshop/samples/session06/models_router.py) | Rutare bazată pe intenție | ~45 s |
| 6 | [`models_pipeline.py`](../../../Workshop/samples/session06/models_pipeline.py) | Flux cu mai mulți pași | ~60 s |

### Notebook-uri Jupyter

Explorare interactivă cu explicații și vizualizări:

| Sesiune | Notebook | Descriere | Dificultate |
|---------|----------|-------------|------------|
| 1 | [`session01_chat_bootstrap.ipynb`](./notebooks/session01_chat_bootstrap.ipynb) | Noțiuni de bază despre chat și flux | ⭐ Începător |
| 2 | [`session02_rag_pipeline.ipynb`](./notebooks/session02_rag_pipeline.ipynb) | Construiți un sistem RAG | ⭐⭐ Intermediar |
| 2 | [`session02_rag_eval_ragas.ipynb`](./notebooks/session02_rag_eval_ragas.ipynb) | Evaluați calitatea RAG | ⭐⭐ Intermediar |
| 3 | [`session03_benchmark_oss_models.ipynb`](./notebooks/session03_benchmark_oss_models.ipynb) | Compararea modelelor | ⭐⭐ Intermediar |
| 4 | [`session04_model_compare.ipynb`](./notebooks/session04_model_compare.ipynb) | Compararea modelelor | ⭐⭐ Intermediar |
| 5 | [`session05_agents_orchestrator.ipynb`](./notebooks/session05_agents_orchestrator.ipynb) | Orchestrarea agenților | ⭐⭐⭐ Avansat |
| 6 | [`session06_models_router.ipynb`](./notebooks/session06_models_router.ipynb) | Rutarea intențiilor | ⭐⭐⭐ Avansat |
| 6 | [`session06_models_pipeline.ipynb`](./notebooks/session06_models_pipeline.ipynb) | Orchestrarea fluxurilor | ⭐⭐⭐ Avansat |

### Documentație

Ghiduri și materiale de referință complete:

| Document | Descriere | Utilizați când |
|----------|-------------|----------|
| [QUICK_START.md](./QUICK_START.md) | Ghid de configurare rapidă | Începeți de la zero |
| [QUICK_REFERENCE.md](./QUICK_REFERENCE.md) | Fișă de referință pentru comenzi și API | Aveți nevoie de răspunsuri rapide |
| [FOUNDRY_SDK_QUICKREF.md](./FOUNDRY_SDK_QUICKREF.md) | Modele și exemple SDK | Scrieți cod |
| [ENV_CONFIGURATION.md](./ENV_CONFIGURATION.md) | Ghid pentru variabilele de mediu | Configurați exemplele |
| [notebooks/TROUBLESHOOTING.md](./notebooks/TROUBLESHOOTING.md) | Probleme frecvente și soluții | Depanarea problemelor |

---

## 🎓 Recomandări pentru parcursul de învățare

### Pentru începători (3-4 ore)
1. ✅ Sesiunea 1: Primii pași (concentrați-vă pe configurare și chat de bază)
2. ✅ Sesiunea 2: Noțiuni de bază despre RAG (omiteți evaluarea inițial)
3. ✅ Sesiunea 3: Comparare simplă a modelelor (doar 2 modele)
4. ⏭️ Omiteți deocamdată sesiunile 4-6
5. 🔄 Reveniți la sesiunile 4-6 după ce construiți prima aplicație

### Pentru dezvoltatori cu nivel intermediar (3 ore)
1. ⚡ Sesiunea 1: Validare rapidă a configurării
2. ✅ Sesiunea 2: Flux RAG complet cu evaluare
3. ✅ Sesiunea 3: Suită completă de comparare a modelelor
4. ✅ Sesiunea 4: Optimizarea modelelor
5. ✅ Sesiunile 5-6: Concentrați-vă pe modele de arhitectură

### Pentru practicieni avansați (2-3 ore)
1. ⚡ Sesiunile 1-3: Recapitulare și validare rapidă
2. ✅ Sesiunea 4: Analiză aprofundată a optimizării
3. ✅ Sesiunea 5: Arhitectură cu mai mulți agenți
4. ✅ Sesiunea 6: Modele de producție și scalare
5. 🚀 Extindere: Dezvoltați logică de rutare personalizată și implementări hibride

---

## Pachetul de sesiuni al atelierului (Laboratoare concentrate de 30 de minute)

Dacă urmați formatul condensat al atelierului, cu 6 sesiuni, utilizați aceste ghiduri dedicate (fiecare corespunde documentației mai ample a modulelor de mai sus și o completează):

| Sesiunea atelierului | Ghid | Conținut principal |
|------------------|-------|------------|
| 1 | [Session01-GettingStartedFoundryLocal](./Session01-GettingStartedFoundryLocal.md) | Instalare, validare, rularea phi și GPT-OSS-20B, accelerare |
| 2 | [Session02-BuildAISolutionsRAG](./Session02-BuildAISolutionsRAG.md) | Proiectarea prompturilor, modele RAG, fundamentarea pe CSV și documente, migrare |
| 3 | [Session03-OpenSourceModels](./Session03-OpenSourceModels.md) | Integrare Hugging Face, comparare, selectarea modelelor |
| 4 | [Session04-CuttingEdgeModels](./Session04-CuttingEdgeModels.md) | SLM vs. LLM, WebGPU, RAG cu Chainlit, accelerare ONNX |
| 5 | [Session05-AIPoweredAgents](./Session05-AIPoweredAgents.md) | Rolurile agenților, memorie, instrumente, orchestrare |
| 6 | [Session06-ModelsAsTools](./Session06-ModelsAsTools.md) | Rutare, înlănțuire, parcurs de scalare către Azure |

Fiecare fișier de sesiune include: rezumat, obiective de învățare, desfășurarea unei demonstrații de 30 de minute, proiect inițial, listă de verificare pentru validare, depanare și trimiteri la SDK-ul oficial Foundry Local pentru Python.

### Scripturi demonstrative

Instalați dependențele atelierului (Windows):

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

Dacă rulați serviciul Foundry Local pe o altă (Windows) mașină sau VM decât cea cu macOS, exportați endpointul:

```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

| Sesiune | Script(uri) | Descriere |
|---------|-----------|-------------|
| 1 | `samples/session01/chat_bootstrap.py` | Inițializarea serviciului și chat prin streaming |
| 2 | `samples/session02/rag_pipeline.py` | RAG minimal (încorporări în memorie) |
|   | `samples/session02/rag_eval_ragas.py` | Evaluarea RAG cu metrici ragas |
| 3 | `samples/session03/benchmark_oss_models.py` | Evaluarea comparativă a latenței și debitului pentru mai multe modele |
| 4 | `samples/session04/model_compare.py` | Comparație între SLM și LLM (latență și exemplu de ieșire) |
| 5 | `samples/session05/agents_orchestrator.py` | Flux de lucru cu doi agenți: cercetare → redactare |
| 6 | `samples/session06/models_router.py` | Demonstrație de rutare bazată pe intenție |
|   | `samples/session06/models_pipeline.py` | Plan cu mai mulți pași/executare/lanț de rafinare |

### Variabile de mediu (Comune tuturor exemplelor)

| Variabilă | Scop | Exemplu |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | Aliasul implicit pentru un singur model, folosit în exemplele de bază | `qwen3-0.6b` |
| `SLM_ALIAS` / `LLM_ALIAS` | SLM explicit versus model mai mare, pentru comparație | `qwen3-0.6b` / `qwen2.5-7b` |
| `BENCH_MODELS` | Listă de aliasuri separate prin virgulă, pentru evaluare comparativă | `qwen2.5-0.5b,mistral-7b-v0.2` |
| `BENCH_ROUNDS` | Repetări ale evaluării comparative pentru fiecare model | `3` |
| `BENCH_PROMPT` | Solicitare folosită în evaluarea comparativă | `Explain retrieval augmented generation briefly.` |
| `EMBED_MODEL` | Model de încorporări sentence-transformers | `sentence-transformers/all-MiniLM-L6-v2` |
| `RAG_QUESTION` | Suprascrie interogarea de test pentru fluxul RAG | `Why use RAG with local inference?` |
| `AGENT_QUESTION` | Suprascrie interogarea fluxului de lucru al agenților | `Explain why edge AI matters for compliance.` |
| `AGENT_MODEL_PRIMARY` | Aliasul modelului pentru agentul de cercetare | `qwen3-0.6b` |
| `AGENT_MODEL_EDITOR` | Aliasul modelului pentru agentul de redactare (poate fi diferit) | `gpt-oss-20b` |
| `SHOW_USAGE` | Când `1`, afișează utilizarea tokenurilor pentru fiecare completare | `1` |
| `RETRY_ON_FAIL` | Când `1`, reîncearcă o dată în cazul erorilor temporare de chat | `1` |
| `RETRY_BACKOFF` | Secunde de așteptat înainte de reîncercare | `1.0` |

Dacă o variabilă nu este setată, scripturile folosesc valori implicite adecvate. Pentru demonstrațiile cu un singur model, de obicei este suficient să `FOUNDRY_LOCAL_ALIAS`.

### Modul utilitar

Toate exemplele folosesc acum în comun un ajutor `samples/workshop_utils.py` care oferă:

* Client `FoundryLocalManager` + crearea clientului OpenAI
* `chat_once()` ajutor cu reîncercare opțională și afișarea utilizării
* Raportare simplă a utilizării tokenurilor (activați prin `SHOW_USAGE=1`)

Acest lucru reduce duplicarea și evidențiază cele mai bune practici pentru orchestrarea eficientă a modelelor locale.

## Îmbunătățiri opționale (transversale sesiunilor)

| Temă | Îmbunătățire | Sesiuni | Variabilă de mediu / Comutator |
|-------|-------------|----------|--------------|
| Determinism | Temperatură fixă și seturi stabile de solicitări | 1–6 | Setați `temperature=0`, `top_p=1` |
| Vizibilitatea utilizării tokenurilor | Predarea consecventă a eficienței/costurilor | 1–6 | `SHOW_USAGE=1` |
| Primul token în fluxul de streaming | Măsură a latenței percepute | 1,3,4,6 | `BENCH_STREAM=1` (evaluare comparativă) |
| Reziliență la reîncercări | Gestionează pornirile la rece temporare | Toate | `RETRY_ON_FAIL=1` + `RETRY_BACKOFF` |
| Agenți cu mai multe modele | Specializare eterogenă a rolurilor | 5 | `AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR` |
| Rutare adaptivă | Euristici bazate pe intenție și cost | 6 | Extindeți routerul cu logică de escaladare |
| Memorie vectorială | Reamintire semantică pe termen lung | 2,5,6 | Integrați FAISS/Index de încorporări Chroma |
| Exportul trasărilor | Auditare și evaluare | 2,5,6 | Adăugați câte o linie JSON pentru fiecare pas |
| Rubrici de calitate | Urmărire calitativă | 3–6 | Solicitări secundare de evaluare |
| Teste rapide | Validare rapidă înainte de atelier | Toate | `python Workshop/tests/smoke.py` |

### Pornire rapidă deterministă

```powershell
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
python Workshop\tests\smoke.py
```

Așteptați-vă la numărări stabile de tokenuri pentru intrări identice repetate.

### Evaluarea RAG (Sesiunea 2)

Folosiți `rag_eval_ragas.py` pentru a calcula relevanța răspunsului, fidelitatea și precizia contextului pe un set de date sintetic restrâns:

```powershell
cd Workshop/samples
python -m session02.rag_eval_ragas
```

Extindeți furnizând un fișier JSONL mai mare cu întrebări, contexte și adevăruri de referință, apoi convertiți-l într-un format Hugging Face `Dataset`.

## Anexă privind acuratețea comenzilor CLI

Atelierul folosește în mod deliberat numai comenzile CLI Foundry Local stabile / documentate în prezent.

### Comenzi stabile menționate

| Categorie | Comandă | Scop |
|----------|---------|---------|
| De bază | `foundry --version` | Afișează versiunea instalată |
| Serviciu | `foundry server start` | Pornește serviciul local (dacă nu pornește automat) |
| Serviciu | `foundry server status` | Afișează starea serviciului |
| Modele | `foundry model list` | Listează catalogul / modele disponibile |
| Modele | `foundry model download <alias>` | Descarcă ponderile modelului în memoria cache |
| Modele | `foundry run <alias>` | Rulează un model; CLI-ul îl descarcă dacă este necesar |
| Modele | `foundry model unload <alias>` | Descarcă un model din memorie |
| Modele | `foundry complete <model> "<prompt>"` | Trimite o solicitare unică |
| Serviciu | `foundry server stop` | Oprește serverul Foundry Local |
| Memorie cache | `foundry cache remove <alias>` | Elimină un model din memoria cache |
| Memorie cache | `foundry cache list` | Listează modelele (descărcate) din memoria cache |

### Model de solicitare unică

În locul subcomenzii `model chat` învechite, folosiți:

```powershell
foundry complete <alias> "Your question here"
```

Aceasta execută un singur ciclu de/răspuns la solicitare, apoi se închide.

### Modele eliminate / de evitat

| Învechit / Nedocumentat | Înlocuire / Recomandare |
|---------------------------|------------------------|
| `foundry model chat <model> "..."` | `foundry complete <model> "..."` |
| `foundry model list --running` | Folosiți `foundry model list` |
| `foundry model list --cached` | Folosiți `foundry cache list` |
| `foundry model stats <model>` | Folosiți scriptul Python de evaluare comparativă și instrumentele sistemului de operare (Managerul de activități / `nvidia-smi`) |
| `foundry model benchmark ...` | `samples/session03/benchmark_oss_models.py` |

### Evaluarea comparativă și telemetria

- Latență, p95, tokenuri/sec: `samples/session03/benchmark_oss_models.py`
- Latența până la primul token (în fluxul de streaming): setați `BENCH_STREAM=1`
- Utilizarea resurselor: monitoarele sistemului de operare (Managerul de activități, Monitor activități, `nvidia-smi`).

Pe măsură ce comenzile CLI de telemetrie se stabilizează în amonte, acestea pot fi integrate cu modificări minime în fișierele Markdown ale sesiunilor.

### Protecție automată cu linter

Un linter automat împiedică reintroducerea modelelor CLI învechite în blocurile de cod delimitate din fișierele Markdown:

Script: `Workshop/scripts/lint_markdown_cli.py`

Modelele învechite sunt blocate în interiorul blocurilor de cod delimitate.

Înlocuiri recomandate:
| Învechit | Înlocuire |
|------------|-------------|
| `foundry model chat <a> "..."` | `foundry complete <a> "..."` |
| `model list --running` | `model list` |
| `model list --cached` | `cache list` |
| `model stats` | Scriptul de evaluare comparativă și instrumentele sistemului |
| `model benchmark` | `samples/session03/benchmark_oss_models.py` |
| `model list --available` | `model list` |

Rulați local:
```powershell
python Workshop\scripts\lint_markdown_cli.py --verbose
```

Acțiune GitHub: `.github/workflows/markdown-cli-lint.yml` rulează la fiecare push și PR.

Hook opțional pre-commit:
```bash
echo "python Workshop/scripts/lint_markdown_cli.py" > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```

## Tabel de migrare rapidă de la CLI la SDK

| Sarcină | Comandă CLI pe o singură linie | Echivalent (SDK Python) echivalent | Note |
|------|---------------|-------------------------|-------|
| Rulați un model o dată (solicitare) | `foundry complete qwen3-0.6b "Hello"` | Inițializați `FoundryLocalManager` cu `Configuration`, folosiți `manager.catalog.get_model("qwen3-0.6b")`, descărcați/încărcați-l, apelați `manager.start_web_service()`apoi folosiți `manager.urls[0] + "/v1"` | Singleton din SDK 2.5.0 și model opțional de serviciu web |
| Descărcați (din memoria cache) modelul | `foundry model download qwen2.5-0.5b` | `model = manager.catalog.get_model("qwen2.5-0.5b"); model.download()` | Rezolvați modelul din catalogul SDK-ului |
| Listați catalogul | `foundry model list` | `# use manager for each alias or maintain known list` | CLI-ul le agregă; în prezent, SDK-ul instanțiază fiecare alias separat |
| Listați modelele din memoria cache | `foundry cache list` | Folosiți CLI-ul Foundry Local pentru a inspecta modelele descărcate | SDK 2.5.0 gestionează modelele prin catalog |
| Obțineți URL-ul endpointului | (implicit) | `manager.urls[0] + "/v1"` | Necesită configurarea serviciului web opțional |
| Încălziți un model | `foundry run <alias>` apoi prima solicitare | `chat_once(alias, messages=[...])` (utilitar) | Utilitarele gestionează încălzirea inițială pentru latența la pornirea la rece |
| Măsurați latența | `python -m session03.benchmark_oss_models` | `import benchmark_oss_models` (sau un script nou de export) | Preferați scriptul pentru metrici consecvente |
| Opriți / descărcați modelul din memorie | `foundry model unload <alias>` | (Nu este expus – reporniți procesul serviciului / procesul) | De obicei, nu este necesar pentru desfășurarea atelierului |
| Obțineți utilizarea tokenurilor | (vizualizați ieșirea) | `resp.usage.total_tokens` | Disponibil dacă backendul returnează un obiect de utilizare |

## Export Markdown al evaluării comparative

Folosiți scriptul `Workshop/scripts/export_benchmark_markdown.py` pentru a rula o evaluare comparativă nouă (aceeași logică precum `samples/session03/benchmark_oss_models.py`) și a genera un tabel Markdown compatibil cu GitHub, precum și JSON brut.

### Exemplu

```powershell
python Workshop\scripts\export_benchmark_markdown.py --models "qwen2.5-0.5b,mistral-7b-v0.2" --prompt "Explain retrieval augmented generation briefly." --rounds 3 --output benchmark_report.md
```

Fișiere generate:
| Fișier | Conținut |
|------|----------|
| `benchmark_report.md` | Tabel Markdown și sugestii de interpretare |
| `benchmark_report.json` | Tablou de metrici brut (pentru compararea diferențelor / urmărirea tendințelor) |

Setați `BENCH_STREAM=1` în mediul de execuție pentru a include latența până la primul token, dacă este acceptată.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->