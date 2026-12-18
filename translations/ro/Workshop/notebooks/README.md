# Caiete de atelier

> **Notebook-uri Jupyter interactive pentru învățarea practică a Edge AI**
>
> Tutoriale progresive, în ritm propriu, care pornesc de la completări de chat de bază și ajung la sisteme avansate cu mai mulți agenți, folosind Microsoft Foundry Local și modele lingvistice mici.

---

## 📖 Introducere

Bun venit la colecția de **notebook-uri de atelier EdgeAI for Beginners** . Aceste notebook-uri Jupyter interactive oferă o experiență practică de învățare în care veți scrie, executa și testa cod Edge AI în timp real.

### De ce notebook-uri Jupyter?

Spre deosebire de tutorialele tradiționale, aceste notebook-uri oferă:

- **Învățare interactivă**: Executați celule de cod și vedeți imediat rezultatele
- **Experimentare**: Modificați parametrii și observați schimbările în timp real
- **Documentație**: Explicațiile în linie și celulele Markdown vă ghidează prin concepte
- **Reproductibilitate**: Exemple funcționale complete pe care le puteți consulta și reutiliza
- **Vizualizare**: Vizualizați în linie indicatorii de performanță, încorporările și rezultatele

### Ce face aceste notebook-uri speciale?

Fiecare notebook este conceput urmând **cele mai bune practici, gata pentru producție**:

✅ **Gestionare completă a erorilor** - Degradare controlată și mesaje de eroare informative  
✅ **Indicii de tip și documentație** - Semnături clare ale funcțiilor și docstring-uri  
✅ **Monitorizarea performanței** - Urmărirea utilizării tokenurilor și măsurarea latenței  
✅ **Proiectare modulară** - Modele reutilizabile pe care le puteți adapta la proiectele proprii  
✅ **Complexitate progresivă** - Se bazează sistematic pe sesiunile anterioare

---

## 🎯 Obiective de învățare

### Competențele de bază pe care le veți dezvolta

Parcurgând aceste notebook-uri, veți dobândi măiestrie în:

1. **Gestionarea serviciilor AI locale**
   - Configurarea și gestionarea serviciilor Microsoft Foundry Local
   - Selectarea și încărcarea modelelor potrivite pentru hardware-ul dvs.
   - Monitorizarea utilizării resurselor și optimizarea performanței
   - Gestionarea descoperirii serviciilor și a verificărilor de stare

2. **Dezvoltarea aplicațiilor AI**
   - Implementarea locală a completărilor de chat compatibile cu OpenAI
   - Crearea de interfețe de streaming pentru o experiență mai bună
   - Proiectarea de prompturi eficiente pentru modelele lingvistice mici
   - Integrarea modelelor locale în aplicații

3. **Generare augmentată prin regăsire (RAG)**
   - Crearea căutării semantice cu încorporări vectoriale
   - Fundamentarea răspunsurilor LLM în documente specifice domeniului
   - Evaluarea calității RAG cu indicatorii RAGAS
   - Trecerea de la prototip la producție

4. **Optimizarea performanței**
   - Evaluarea sistematică a mai multor modele
   - Măsurarea latenței, a debitului și a timpului până la primul token
   - Compararea modelelor lingvistice mici cu modelele lingvistice mari
   - Selectarea modelelor optime în funcție de performanță/compromisuri privind calitatea

5. **Orchestrarea mai multor agenți**
   - Proiectarea de agenți specializați pentru diferite sarcini
   - Implementarea memoriei agenților și gestionarea contextului
   - Coordonarea mai multor agenți în fluxuri de lucru complexe
   - Crearea de modele de coordonare pentru colaborarea agenților

6. **Rutarea inteligentă a modelelor**
   - Implementarea detectării intenției și a potrivirii de tipare
   - Rutarea automată a interogărilor către modelele potrivite
   - Crearea de fluxuri de procesare în mai mulți pași (planificare → execuție → rafinare)
   - Proiectarea de arhitecturi scalabile bazate pe modele ca instrumente

---

## 🎓 Rezultatele învățării

### Ce veți construi

| Notebook | Rezultat concret | Competențe demonstrate | Dificultate |
|----------|-------------|---------------------|------------|
| **Sesiunea 01** | Aplicație de chat cu streaming | Configurarea serviciului, completări de bază, experiență de streaming | ⭐ Începător |
| **Sesiunea 02 (RAG)** | Flux RAG cu evaluare | Încorporări, căutare semantică, indicatori de calitate | ⭐⭐ Intermediar |
| **Sesiunea 02 (Evaluare)** | Evaluator al calității RAG | Indicatori RAGAS, evaluare sistematică | ⭐⭐ Intermediar |
| **Sesiunea 03** | Evaluare comparativă a mai multor modele | Măsurarea performanței, compararea modelelor | ⭐⭐ Intermediar |
| **Sesiunea 04** | Comparator SLM vs LLM | Analiza compromisurilor, strategii de optimizare | ⭐⭐⭐ Avansat |
| **Sesiunea 05** | Orchestrator cu mai mulți agenți | Proiectarea agenților, memorie, coordonare | ⭐⭐⭐ Avansat |
| **Sesiunea 06 (Router)** | Sistem de rutare inteligentă | Detectarea intenției, selectarea modelului | ⭐⭐⭐ Avansat |
| **Sesiunea 06 (Flux de procesare)** | Flux de procesare în mai mulți pași | Planificare/execuție/fluxuri de lucru rafinate | ⭐⭐⭐ Avansat |

### Progresul competențelor

```
Session 01 ────► Session 02 ────► Session 03 ────► Session 04 ────► Session 05-06
   Basic            RAG             Benchmarking      Comparison      Multi-Agent
   Chat             Systems         & Performance     & Optimization  Orchestration
   
Foundation    │   Intermediate   │   Advanced       │   Expert
──────────────┴──────────────────┴──────────────────┴──────────────►
```

---

## 📅 Programul atelierului

### 🚀 Atelier de o jumătate de zi (3,5 ore)

**Ideal pentru: sesiuni de instruire în echipă, hackathoane, ateliere la conferințe**

| Ora | Durată | Sesiune | Subiecte | Activități |
|------|----------|---------|--------|------------|
| **0:00** | 30 min | Configurare și introducere | Configurarea mediului, instalarea Foundry Local | Instalați dependențele, verificați configurarea |
| **0:30** | 30 min | Sesiunea 01 | Completări de chat de bază, streaming | Rulați notebook-ul, modificați prompturile |
| **1:00** | 45 min | Sesiunea 02 | Flux RAG, încorporări, evaluare | Construiți sistemul RAG, testați interogările |
| **1:45** | 15 min | Pauză | ☕ Cafea și întrebări | — |
| **2:00** | 30 min | Sesiunea 03 | Evaluare comparativă a mai multor modele | Comparați peste 3 modele |
| **2:30** | 30 min | Sesiunea 04 | Compromisuri SLM vs LLM | Analizați performanța/calitate |
| **3:00** | 30 min | Sesiunile 05-06 | Sisteme cu mai mulți agenți și rutare | Explorați modele avansate |

**Rezultat**: Participanții pleacă cu 6 aplicații Edge AI funcționale și modele de cod gata pentru producție.

---

### 🎓 Atelier de o zi întreagă (6 ore)

**Ideal pentru: instruire aprofundată, bootcamp-uri, cursuri universitare**

| Ora | Durată | Sesiune | Subiecte | Activități |
|------|----------|---------|--------|------------|
| **0:00** | 45 min | Configurare și teorie | Configurarea mediului, elemente fundamentale Edge AI | Instalați, verificați, discutați cazuri de utilizare |
| **0:45** | 45 min | Sesiunea 01 | Analiză aprofundată a completărilor de chat | Implementați chat de bază și streaming |
| **1:30** | 30 min | Pauză | ☕ Cafea și socializare | — |
| **2:00** | 60 min | Sesiunea 02 (Ambele) | Flux RAG + evaluare RAGAS | Construiți un sistem RAG complet |
| **3:00** | 30 min | Laborator practic 1 | RAG personalizat pentru domeniul dvs. | Aplicați-l propriilor documente |
| **3:30** | 30 min | Prânz | 🍽️ | — |
| **4:00** | 45 min | Sesiunea 03 | Metodologia evaluării comparative | Comparare sistematică a modelelor |
| **4:45** | 45 min | Sesiunea 04 | Strategii de optimizare | Analiză SLM vs LLM |
| **5:30** | 60 min | Sesiunile 05-06 | Orchestrare avansată | Sisteme cu mai mulți agenți, rutare |
| **6:30** | 30 min | Laborator practic 2 | Construiți un sistem de agenți personalizat | Proiectați-vă propriul orchestrator |

**Rezultat**: Înțelegere aprofundată a modelelor Edge AI, plus 2 proiecte personalizate.

---

### 📚 Învățare în ritm propriu (2 săptămâni)

**Ideal pentru: cursanți individuali, cursuri online, studiu individual**

#### Săptămâna 1: Fundamente (6 ore)

| Ziua | Subiect principal | Durată | Notebook-uri | Temă pentru acasă |
|-----|-------|----------|-----------|----------|
| **Lun** | Configurare și noțiuni de bază | 1,5 ore | Sesiunea 01 | Modificați prompturile, testați streamingul |
| **Mie** | Fundamentele RAG | 2 ore | Sesiunea 02 (ambele) | Adăugați propriile documente |
| **Vin** | Evaluare comparativă | 1,5 ore | Sesiunea 03 | Comparați modele suplimentare |
| **Sâm** | Recapitulare și practică | 1 oră | Toată săptămâna 1 | Finalizați exercițiile, depanați |

#### Săptămâna 2: Avansat (5 ore)

| Ziua | Subiect principal | Durată | Notebook-uri | Temă pentru acasă |
|-----|-------|----------|-----------|----------|
| **Lun** | Optimizare | 1,5 ore | Sesiunea 04 | Documentați compromisurile |
| **Mie** | Sisteme cu mai mulți agenți | 2 ore | Sesiunea 05 | Proiectați agenți personalizați |
| **Vin** | Rutare inteligentă | 1,5 ore | Sesiunea 06 (ambele) | Construiți logica de rutare |
| **Sâm** | Proiect final | 2 ore | Integrare | Combinați mai multe modele |

**Rezultat**: Stăpânirea modelelor Edge AI, plus un proiect pentru portofoliu.

---

## 📔 Descrierile notebook-urilor

### 📘 Sesiunea 01: Inițializarea chatului
**Fișier**: `session01_chat_bootstrap.ipynb`  
**Durată**: 20-30 de minute  
**Cerințe preliminare**: Niciuna  
**Dificultate**: ⭐ Începător

**Ce veți învăța**:
- Instalarea și configurarea SDK-ului Python Foundry Local
- Utilizați `FoundryLocalManager` pentru descoperirea automată a serviciilor
- Implementarea completărilor de chat de bază cu API-ul compatibil cu OpenAI
- Crearea răspunsurilor în streaming pentru o experiență mai bună
- Gestionarea elegantă a erorilor și a indisponibilității serviciilor

**Concepte-cheie**: Gestionarea serviciilor, completări de chat, streaming, gestionarea erorilor

**Ce veți construi**: Aplicație de chat interactivă cu suport pentru streaming

---

### 📗 Sesiunea 02: Fluxul RAG
**Fișier**: `session02_rag_pipeline.ipynb`  
**Durată**: 30-45 de minute  
**Cerințe preliminare**: Sesiunea 01  
**Dificultate**: ⭐⭐ Intermediar

**Ce veți învăța**:
- Implementarea generării augmentate prin regăsire (RAG) model
- Crearea încorporărilor vectoriale cu sentence-transformers
- Construirea căutării semantice cu similaritatea cosinus
- Fundamentarea răspunsurilor LLM în documente specifice domeniului
- Gestionarea dependențelor opționale cu protecții pentru importuri

**Concepte-cheie**: Arhitectura RAG, încorporări, căutare semantică, similaritate vectorială

**Ce veți construi**: Sistem de răspuns la întrebări bazat pe documente

---

### 📗 Sesiunea 02: Evaluarea RAG cu RAGAS
**Fișier**: `session02_rag_eval_ragas.ipynb`  
**Durată**: 30-45 de minute  
**Cerințe preliminare**: Sesiunea 02: Fluxul RAG  
**Dificultate**: ⭐⭐ Intermediar

**Ce veți învăța**:
- Evaluarea calității RAG cu indicatori standard în industrie
- Măsurarea relevanței contextului, relevanței răspunsului și fidelității
- Utilizarea cadrului RAGAS pentru evaluare sistematică
- Identificarea și remedierea problemelor de calitate RAG
- Crearea seturilor de date de evaluare pentru domeniul dvs.

**Concepte-cheie**: Evaluarea RAG, indicatori RAGAS, măsurarea calității, testare sistematică

**Ce veți construi**: Cadru de evaluare a calității RAG

---

### 📙 Sesiunea 03: Evaluarea comparativă a modelelor OSS
**Fișier**: `session03_benchmark_oss_models.ipynb`  
**Durată**: 30-45 de minute  
**Cerințe preliminare**: Sesiunea 01  
**Dificultate**: ⭐⭐ Intermediar

**Ce veți învăța**:
- Evaluarea comparativă sistematică a mai multor modele
- Măsurarea latenței, a debitului și a timpului până la primul token
- Implementarea degradării controlate în cazul erorilor modelelor
- Compararea performanței între familii de modele
- Vizualizarea și analiza rezultatelor evaluării comparative

**Concepte-cheie**: Evaluarea comparativă a performanței, măsurarea latenței, compararea modelelor, analiză statistică

**Ce veți construi**: Suită de evaluare comparativă a mai multor modele

---

### 📙 Sesiunea 04: Compararea modelelor (SLM vs LLM)
**Fișier**: `session04_model_compare.ipynb`  
**Durată**: 30-45 de minute  
**Cerințe preliminare**: Sesiunile 01, 03  
**Dificultate**: ⭐⭐⭐ Avansat

**Ce veți învăța**:
- Compararea modelelor lingvistice mici cu modelele lingvistice mari
- Analizarea compromisurilor dintre performanță și calitate
- Măsurarea indicatorilor de adecvare pentru Edge
- Selectarea modelelor optime în funcție de constrângerile de implementare
- Documentarea criteriilor de decizie pentru selectarea modelelor

**Concepte-cheie**: Selectarea modelelor, analiza compromisurilor, strategii de optimizare, planificarea implementării

**Ce veți construi**: Cadru de comparare SLM vs LLM

---

### 📕 Sesiunea 05: Orchestrator cu mai mulți agenți
**Fișier**: `session05_agents_orchestrator.ipynb`  
**Durată**: 45-60 de minute  
**Cerințe preliminare**: Sesiunile 01-02  
**Dificultate**: ⭐⭐⭐ Avansat

**Ce veți învăța**:
- Proiectarea de agenți specializați pentru diferite sarcini
- Implementarea memoriei agenților și gestionarea contextului
- Crearea de modele de coordonare pentru colaborarea agenților
- Gestionarea comunicării și a transferurilor între agenți
- Monitorizarea performanței sistemelor cu mai mulți agenți

**Concepte-cheie**: Arhitectura agenților, modele de coordonare, gestionarea memoriei, orchestrarea agenților

**Ce veți construi**: Sistem cu mai mulți agenți, coordonator și specialiști

---

### 📕 Sesiunea 06: Router de modele
**Fișier**: `session06_models_router.ipynb`  
**Durată**: 30-45 de minute  
**Cerințe preliminare**: Sesiunile 01, 03  
**Dificultate**: ⭐⭐⭐ Avansat

**Ce veți învăța**:
- Implementarea detectării intenției și a potrivirii de tipare
- Construirea rutării modelelor pe baza cuvintelor-cheie
- Rutarea automată a interogărilor către modelele potrivite
- Configurarea registrelor cu mai multe modele
- Monitorizarea deciziilor de rutare și a performanței

**Concepte-cheie**: Detectarea intenției, rutarea modelelor, potrivirea de tipare, selectarea inteligentă

**Ce veți construi**: Sistem de rutare inteligentă a modelelor

---

### 📕 Sesiunea 06: Flux de procesare în mai mulți pași
**Fișier**: `session06_models_pipeline.ipynb`  
**Durată**: 30-45 de minute  
**Cerințe preliminare**: Sesiunile 01, 06: Router  
**Dificultate**: ⭐⭐⭐ Avansat

**Ce veți învăța**:
- Construirea de fluxuri AI în mai mulți pași (planificare → execuție → rafinare)
- Integrarea routerului pentru selectarea inteligentă a modelelor
- Implementarea gestionării și recuperării după erorile fluxului de procesare
- Monitorizarea performanței și a etapelor fluxului de procesare
- Proiectarea de arhitecturi scalabile bazate pe modele ca instrumente

**Concepte-cheie**: Arhitectura fluxurilor de procesare, prelucrare în mai multe etape, recuperarea după erori, modele de scalabilitate

**Ce veți construi**: Flux inteligent de procesare în mai mulți pași, cu rutare

---

## 🚀 Începeți

### Cerințe preliminare

**Cerințe de sistem**:
- **Sistem de operare**: Windows 10/11, macOS 11+ sau Linux (Ubuntu 20.04+)
- **RAM**: minimum 8 GB, recomandat 16 GB sau mai mult
- **Spațiu de stocare**: cel puțin 10 GB de spațiu liber pentru modele
- **Hardware**: CPU cu AVX2; GPU (CUDA, Qualcomm NPU) opțional

**Cerințe software**:
- **Python 3.11+** cu pip
- **Jupyter Notebook** sau **VS Code** cu extensia Jupyter
- **Microsoft Foundry Local** instalat și configurat
- **Git** (pentru clonarea depozitului)

### Pași de instalare

#### 1. Instalați Foundry Local

**Windows**:
```cmd
winget install Microsoft.FoundryLocal
```

**macOS**:
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Verificați instalarea**:
```bash
foundry --version
```

#### 2. Configurați mediul Python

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

#### 3. Porniți Foundry Local

```bash
# Load a model (auto-downloads if needed)
foundry run phi-4-mini

# Verify service is running
foundry server status
```

#### 4. Lansați Jupyter

```bash
# Start Jupyter Notebook
jupyter notebook notebooks/

# Or use VS Code with Jupyter extension
code notebooks/
```

### Verificare rapidă

Rulați acest cod într-o celulă Python pentru a verifica configurarea:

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

**Rezultatul așteptat**: Un mesaj de salut de la modelul local.

---

## 📝 Bune practici pentru atelier

### Pentru instructori

**Înainte de atelier**:
- ✅ Trimiteți instrucțiunile de instalare cu o săptămână înainte
- ✅ Testați toate notebookurile pe hardware-ul vizat
- ✅ Pregătiți un ghid de depanare pentru problemele frecvente
- ✅ Pregătiți modele de rezervă (phi-3.5-mini dacă phi-4-mini nu funcționează)
- ✅ Configurați un canal de chat comun pentru întrebări

**În timpul atelierului**:
- ✅ Începeți cu o verificare rapidă a mediului (5 minute)
- ✅ Distribuiți imediat resursele de depanare
- ✅ Încurajați experimentarea și modificările
- ✅ Planificați pauzele în mod strategic (după fiecare 2 sesiuni)
- ✅ Asigurați-vă că asistenții didactici sunt disponibili pentru ajutor individual

**După atelier**:
- ✅ Distribuiți notebookurile complete, funcționale, și soluțiile
- ✅ Oferiți linkuri către resurse suplimentare
- ✅ Creați un chestionar de feedback pentru îmbunătățire
- ✅ Oferiți ore de consultații pentru întrebări ulterioare

### Pentru cursanți

**Profitați la maximum de învățare**:
- ✅ Finalizați configurarea înainte de începerea atelierului
- ✅ Rulați fiecare celulă de cod (nu doar să o citiți)
- ✅ Experimentați cu parametrii și prompturile
- ✅ Notați ideile importante și capcanele
- ✅ Puneți întrebări când vă blocați (este posibil ca și alții să aibă aceeași întrebare)

**Greșeli frecvente de evitat**:
- ❌ Sărirea peste ordinea de executare a celulelor (rulați-le în ordine)
- ❌ Necitirea atentă a mesajelor de eroare
- ❌ Grăbirea fără a înțelege
- ❌ Ignorarea explicațiilor Markdown
- ❌ Nesalvarea notebookurilor modificate

**Sfaturi pentru depanare**:
1. **Serviciul nu rulează**: Verificați `foundry server status`
2. **Erori de import**: Verificați dacă mediul virtual este activat
3. **Modelul nu a fost găsit**: Rulați `foundry model list` pentru a lista modelele încărcate
4. **Performanță lentă**: Verificați utilizarea RAM-ului și închideți celelalte aplicații
5. **Rezultate neașteptate**: Reporniți nucleul și rulați toate celulele de la început

---

## 🔗 Resurse suplimentare

### Materialele atelierului

- **[Ghidul principal al atelierului](../Readme.md)** - Prezentare generală, obiective de învățare, rezultate profesionale
- **[Exemple Python](../../../../Workshop/samples)** - Scripturile Python corespunzătoare fiecărei sesiuni
- **[Ghiduri de sesiune](../../../../Workshop)** - Ghiduri detaliate în format Markdown (Session01-06)
- **[Scripturi](../../../../Workshop/scripts)** - Utilitare de validare și testare
- **[Depanare](./TROUBLESHOOTING.md)** - Probleme frecvente și soluții
- **[Pornire rapidă](./quickstart.md)** - Ghid de inițiere rapidă

### Documentație

- **[Documentația Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)** - Documentația oficială Microsoft
- **[OpenAI Python SDK](https://github.com/openai/openai-python)** - Referință pentru OpenAI SDK
- **[Sentence Transformers](https://www.sbert.net/)** - Documentație pentru modelele de încorporare
- **[Framework-ul RAGAS](https://docs.ragas.io/)** - Indicatori de evaluare RAG

### Comunitate

- **[Discuții GitHub](https://github.com/microsoft/edgeai-for-beginners/discussions)** - Puneți întrebări și distribuiți proiecte
- **[Discord Azure AI Foundry](https://discord.com/invite/ByRwuEEgH4)** - Asistență comunitară în timp real
- **[Stack Overflow](https://stackoverflow.com/questions/tagged/foundry-local)** - Întrebări și răspunsuri tehnice

---

## 🎯 Recomandări privind traseul de învățare

### Traseul pentru începători (Începeți aici)

1. **Sesiunea 01** - Inițializarea chatului
2. **Sesiunea 02** - Pipeline RAG
3. **Sesiunea 03** - Evaluarea comparativă a modelelor

**Durată**: ~2 ore | **Focus**: Modele fundamentale

---

### Traseul intermediar

1. Parcurgeți traseul pentru începători
2. **Sesiunea 02** - Evaluarea RAG
3. **Sesiunea 04** - Compararea modelelor

**Durată**: ~4 ore | **Focus**: Calitate și optimizare

---

### Traseul avansat (Atelierul complet)

1. Parcurgeți traseul intermediar
2. **Sesiunea 05** - Orchestrator multi-agent
3. **Sesiunea 06** - Router de modele
4. **Sesiunea 06** - Pipeline cu mai mulți pași

**Durată**: ~6 ore | **Focus**: Modele pentru producție

---

### Traseul proiectului personalizat

1. Parcurgeți traseul pentru începători (Sesiunile 01-03)
2. Alegeți O SINGURĂ sesiune avansată în funcție de obiectivul dvs.:
   - **Crearea unei aplicații RAG?** → Evaluarea din sesiunea 02
   - **Optimizarea performanței?** → Compararea din sesiunea 04
   - **Fluxuri de lucru complexe?** → Orchestratorul din sesiunea 05
   - **Arhitectură scalabilă?** → Routerul + Pipeline-ul din sesiunea 06

**Durată**: ~3 ore | **Focus**: Competențe specifice proiectului

---

## 📊 Indicatori de succes

Urmăriți-vă progresul cu ajutorul acestor repere:

- [ ] **Configurare finalizată** - Foundry Local rulează, toate dependențele sunt instalate
- [ ] **Primul chat** - Sesiunea 01 finalizată, chatul în flux funcționează
- [ ] **RAG creat** - Sesiunea 02 finalizată, sistemul de întrebări și răspunsuri despre documente funcționează
- [ ] **Modele evaluate comparativ** - Sesiunea 03 finalizată, datele de performanță colectate
- [ ] **Compromisuri analizate** - Sesiunea 04 finalizată, criteriile de selecție a modelelor documentate
- [ ] **Agenți orchestrați** - Sesiunea 05 finalizată, sistemul multi-agent funcționează
- [ ] **Rutare implementată** - Sesiunea 06 finalizată, selecția inteligentă a modelelor funcționează
- [ ] **Proiect personalizat** - Ați aplicat modelele din atelier propriului caz de utilizare

---

## 🤝 Contribuții

Ați găsit o problemă sau aveți o sugestie? Contribuțiile sunt binevenite!

- **Raportați probleme**: [Probleme GitHub](https://github.com/microsoft/edgeai-for-beginners/issues)
- **Propuneți îmbunătățiri**: [Discuții GitHub](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **Trimiteți PR-uri**: Consultați [Ghidul de contribuții](../../AGENTS.md)

---

## 📄 Licență

Acest atelier face parte din depozitul [EdgeAI pentru începători](https://github.com/microsoft/edgeai-for-beginners) și este distribuit sub licența [MIT](../../../../LICENSE).

---

**Sunteți gata să creați aplicații Edge AI pregătite pentru producție?**  
**Începeți cu [Sesiunea 01: Inițializarea chatului](./session01_chat_bootstrap.ipynb) →**

---

*Ultima actualizare: 8 octombrie 2025 | Versiunea atelierului: 2.0*

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->