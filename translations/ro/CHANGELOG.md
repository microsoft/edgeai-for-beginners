# Jurnal de modificări

Toate modificările notabile aduse proiectului EdgeAI for Beginners sunt documentate aici. Acest proiect folosește intrări bazate pe date și stilul Keep a Changelog (Adăugate, Modificate, Remediate, Eliminate, Documentație, Mutate).

## 2026-12-13

### Modificate
- Am migrat exemplele Azure cloud de la endpointul `2024-08-01-preview` datat la API-ul Microsoft Foundry Models v1, disponibil în general `/openai/v1/`.
- Am actualizat versiunea minimă a SDK-ului Python OpenAI la 3.68.0 în cerințele cursului și în exemplele de instalare.
- Am documentat faptul că Foundry Local este un produs disponibil în general, în timp ce pachetul Python SDK actual este încă Alpha pe PyPI, iar interfața CLI rămâne Preview; cursul păstrează cea mai recentă versiune fixată a pachetului Python, deoarece nu este confirmată nicio versiune Python SDK disponibilă în general.
- Am actualizat versiunile fixate ale dependențelor Workshop la cele mai recente versiuni compatibile cu versiunea minimă Python 3.11 a cursului: datasets 5.2.0, NumPy 2.4.6, pandas 3.1.2, scikit-learn 1.9.1 și Rich 15.0.0. NumPy 2.5 și scikit-learn 1.10 necesită Python 3.12.
- Am actualizat `requests` versiunea fixată a Module08 la 2.34.2.
- Am migrat exemplul RAGAS și notebook-ul din Workshop Session 2 de la instanțele `ragas.metrics` depreciate și apelul `evaluate()` la `ragas.metrics.collections` cu `llm_factory`.
- Am actualizat exemplele LangChain și Semantic Kernel din eșantionul 10 al Module08 pentru LangChain 1.x `create_agent` și argumentele `async_client` și keyword ale `kernel.invoke` Semantic Kernel și am mărit versiunile minime corespunzătoare din cerințe.

### Eliminate
- Am eliminat `asyncio` backport-ul PyPI depreciat din eșantioanele 09 și 10 ale Module08; `asyncio` este inclus în Python.
- Am eliminat `langchain-community` dependența neutilizată din eșantionul 10 al Module08.

## 2026-12-12

### Modificate
- Am actualizat exemplele Foundry Local CLI pentru a folosi comenzile actuale `foundry run`, `foundry server`, iar comenzile de cache pentru modele/.
- Am clarificat că Foundry Local atribuie un port dinamic și că eșantioanele trebuie să folosească endpointul afișat de `foundry server status`.
- Am eliminat afirmațiile nesusținute despre durata totală a cursului și performanța Phi Silica.
- Am actualizat îndrumările despre Gemma și Qwen pentru a diferenția ponderile de modele disponibile de condițiile de licențiere și pentru a face trimitere la fișele actuale ale modelelor.

### Remediate
- Am corectat potrivirea importurilor din scriptul de validare Workshop și o eroare de sintaxă Python.
- Am actualizat runnerul de verificare rapidă Workshop pentru a rula eșantioanele ca module și a folosi comenzile actuale de stare Foundry Local.
- Am corectat linterul Markdown CLI pentru a permite comenzile `foundry model info`, `download`acceptate și `unload` ; am restabilit exemplele în engleză și am adăugat teste de regresie.
- Am actualizat dependența Chainlit din eșantionul de chat Module08 la o versiune actuală cu remedieri.

## 2025-10-30

### Adăugat - Îmbunătățire cuprinzătoare a Module06 AI Agents
- **Integrarea Microsoft Agent Framework** (`Module06/01.IntroduceAgent.md`):
  - Secțiune completă despre Microsoft Agent Framework pentru dezvoltarea de agenți gata pentru producție
  - Modele detaliate de integrare cu Foundry Local pentru implementarea la marginea rețelei
  - Exemple de orchestrare multi-agent cu modele SLM specializate
  - Modele de implementare la nivel de întreprindere, cu gestionarea și monitorizarea resurselor
  - Funcții de securitate și conformitate pentru sisteme de agenți edge
  - Exemple de implementare din lumea reală (retail, asistență medicală, servicii pentru clienți)

- **Strategii de implementare în producție a agenților SLM**:
  - **Foundry Local**: Documentație completă, de nivel enterprise, pentru runtime-ul edge AI, cu instalare, configurare și modele pentru producție
  - **Ollama**: Implementare îmbunătățită, axată pe comunitate, cu monitorizare cuprinzătoare și gestionarea modelelor
  - **VLLM**: Motor de inferență de înaltă performanță, cu tehnici avansate de optimizare și funcții pentru întreprinderi
  - Liste de verificare pentru implementarea în producție și tabele comparative pentru toate cele trei platforme

- **Îmbunătățirea cadrelor SLM optimizate pentru edge**:
  - **ONNX Runtime**: Secțiune nouă și cuprinzătoare pentru implementarea agenților SLM multiplatformă
  - Modele universale de implementare pentru Windows, Linux, macOS, iOS și Android
  - Opțiuni de accelerare hardware (CPU, GPU, NPU) cu detectare automată
  - Funcții pregătite pentru producție și optimizări specifice agenților
  - Exemple complete de implementare cu integrarea Microsoft Agent Framework

- **Referințe și lecturi suplimentare**:
  - Bibliotecă cuprinzătoare de resurse, cu peste 100 de surse de încredere
  - Lucrări de cercetare esențiale despre agenții AI și Small Language Models
  - Documentație oficială pentru toate cadrele și instrumentele majore
  - Rapoarte din industrie, analize de piață și benchmark-uri tehnice
  - Resurse educaționale, conferințe și forumuri ale comunității
  - Standarde, specificații și cadre de conformitate

### Modificate - Modernizarea conținutului Module06
- **Obiective de învățare îmbunătățite**: Am adăugat competențe avansate pentru Microsoft Agent Framework și capabilități de implementare edge
- **Orientare către producție**: Am trecut de la concepte la îndrumări gata de implementare, cu exemple pentru producție
- **Exemple de cod**: Am actualizat toate exemplele pentru a folosi modele SDK moderne și bune practici
- **Modele de arhitectură**: Am adăugat arhitecturi de agenți ierarhice și coordonare edge-to-cloud
- **Optimizarea performanței**: Am îmbunătățit conținutul cu recomandări pentru gestionarea resurselor și scalarea automată

### Documentație - Îmbunătățirea structurii Module06
- **Acoperire cuprinzătoare a Agent Framework**: De la concepte de bază la implementarea la nivel de întreprindere
- **Strategii de implementare în producție**: Ghiduri complete pentru Foundry Local, Ollama și VLLM
- **Optimizare multiplatformă**: Am adăugat ONNX Runtime pentru implementare universală
- **Bibliotecă de resurse**: Referințe ample pentru continuarea învățării și a implementării

### Adăugat - Protocolul Model Context pentru Module06 (MCP) Actualizare documentație
- **Modernizarea introducerii în MCP** (`Module06/03.IntroduceMCP.md`):
  - Actualizat cu cele mai recente specificații MCP de pe modelcontextprotocol.io (versiunea din 2025-06-18)
  - Am adăugat analogia oficială USB-C pentru conexiunile standardizate ale aplicațiilor AI
  - Am actualizat secțiunea despre arhitectură cu proiectarea oficială în două straturi (Stratul de date + Stratul de transport)
  - Am îmbunătățit documentația despre primitivele de bază, adăugând primitivele serverului (Instrumente, resurse, prompturi) și primitivele clientului (Eșantionare, solicitare de informații, jurnalizare)

- **Referințe și resurse MCP cuprinzătoare**:
  - Am adăugat **MCP pentru începători** link (https://aka.ms/mcp-for-beginners) 
  - Documentația și specificațiile oficiale MCP (modelcontextprotocol.io)
  - Resurse de dezvoltare, inclusiv MCP Inspector și implementări de referință
  - Standarde tehnice (JSON-RPC 2.0, JSON Schema, OpenAPI, Server-Sent Events)


### Adăugat - Integrarea Qualcomm QNN în Module04
- **Secțiunea nouă 7: Qualcomm QNN Optimization Suite** (`Module04/05.QualcommQNN.md`):
  - Ghid cuprinzător de peste 400 de rânduri despre cadrul unificat de inferență AI de la Qualcomm
  - Prezentare detaliată a calculului eterogen (Hexagon NPU, Adreno GPU, Kryo CPU)
  - Optimizare ținând cont de hardware pentru platformele Snapdragon, cu distribuirea inteligentă a sarcinilor
  - Tehnici avansate de cuantizare (INT8, INT16, precizie mixtă) pentru implementarea pe dispozitive mobile
  - Optimizarea inferenței pentru eficiență energetică, pe dispozitive alimentate cu baterii și în aplicații în timp real
  - Ghid complet de instalare, cu configurarea QNN SDK și a mediului
  - Exemple practice: conversia PyTorch în QNN, optimizare cu mai multe backend-uri, generarea de fișiere binare de context
  - Modele avansate de utilizare: configurarea personalizată a backend-ului, cuantizare dinamică, profilarea performanței
  - Secțiune cuprinzătoare de depanare și resurse ale comunității

- **Structura Module04 îmbunătățită**:
  - Am actualizat README.md pentru a include 7 secțiuni progresive (anterior 6)
  - Am adăugat Qualcomm QNN în tabelul benchmark-urilor de performanță (Îmbunătățirea vitezei de 5–15x, reducerea memoriei cu 50–80%)
  - Rezultate cuprinzătoare ale învățării pentru implementarea AI pe dispozitive mobile și optimizarea consumului de energie

### Modificate - Actualizări ale documentației Module04
- **Îmbunătățirea documentației Microsoft Olive** (`Module04/03.MicrosoftOlive.md`):
  - Am adăugat secțiunea cuprinzătoare „Depozitul de rețete Olive”, cu peste 100 de rețete de optimizare predefinite
  - Prezentare detaliată a familiilor de modele acceptate (Phi, Llama, Qwen, Gemma, Mistral, DeepSeek)
  - Exemple practice de personalizare a rețetelor și contribuții ale comunității
  - Îmbunătățit cu benchmark-uri de performanță și îndrumări de integrare

- **Reordonarea secțiunilor din Module04**:
  - Apple MLX mutat în Secțiunea 5 (era Secțiunea 6)
  - Sinteza fluxului de lucru mutată în Secțiunea 6 (era Secțiunea 7)  
  - Qualcomm QNN plasat în Secțiunea 7 (mobil specializat/orientare edge)
  - Am actualizat corespunzător toate referințele la fișiere și linkurile de navigare

### Remediate - Validarea eșantioanelor Workshop
- **chat_bootstrapValidarea și repararea .py**:
  - Am remediat instrucțiunea de import deteriorată (`util.util.workshop_utils` → `util.workshop_utils`)
  - Am creat `__init__.py` lipsă în pachetul util pentru rezolvarea corectă a modulelor Python
  - Am instalat dependențele necesare (openai, foundry-local-sdk) în mediul conda
  - Am validat cu succes executarea eșantionului atât cu prompturile implicite, cât și cu cele personalizate
  - Am confirmat integrarea cu serviciul Foundry Local și încărcarea modelului (phi-4-mini cu optimizare CUDA)

### Documentație - Actualizări cuprinzătoare ale ghidului
- **Restructurarea completă a README.md pentru Module04**:
  - Am adăugat Qualcomm QNN ca principal cadru de optimizare, alături de OpenVINO, Olive și MLX
  - Am actualizat rezultatele învățării pentru capitol, incluzând implementarea AI pe dispozitive mobile și optimizarea consumului de energie
  - Am îmbunătățit tabelul comparativ de performanță cu valorile QNN și cazuri de utilizare/edge pe dispozitive mobile
  - Am păstrat progresia logică de la soluții enterprise la optimizări specifice platformelor

- **Referințe încrucișate și navigare**:
  - Am actualizat toate linkurile interne și referințele la fișiere pentru noua numerotare a secțiunilor
  - Am îmbunătățit descrierea sintezei fluxului de lucru pentru a include mediile mobile, desktop și cloud
  - Am adăugat linkuri cuprinzătoare către resursele ecosistemului pentru dezvoltatori Qualcomm

## 2025-10-08

### Adăugat - Actualizare cuprinzătoare a Workshop
- **Rescrierea completă a README.md pentru Workshop**:
  - Am adăugat o introducere cuprinzătoare care explică propunerea de valoare a Edge AI (confidențialitate, performanță, cost)
  - Am creat 6 obiective de învățare de bază, cu competențe detaliate
  - Am adăugat un tabel cu rezultatele învățării, livrabile și matricea competențelor
  - Am inclus o secțiune despre competențe utile pentru carieră, relevante pentru industrie
  - Am adăugat un ghid de pornire rapidă cu cerințe preliminare și configurare în 3 pași
  - Am creat tabele cu resurse pentru eșantioanele Python (8 fișiere cu durate de execuție)
  - Am adăugat un tabel cu notebook-urile Jupyter (8 notebook-uri cu niveluri de dificultate)
  - Am creat un tabel cu documentația (7 documente esențiale cu îndrumări despre „Când se utilizează”)
  - Am adăugat recomandări pentru trasee de învățare, potrivite pentru diferite niveluri de competență

- **Infrastructură de validare și testare pentru Workshop**:
  - Am creat `scripts/validate_samples.py` - Instrument de validare cuprinzător pentru sintaxă, importuri și bune practici
  - Am creat `scripts/test_samples.py` - Runner de teste rapide pentru toate eșantioanele Python
  - Am adăugat documentația de validare la `scripts/README.md`

- **Documentație cuprinzătoare**:
  - Am creat `SAMPLES_UPDATE_SUMMARY.md` - Ghid detaliat de peste 400 de rânduri, care prezintă toate îmbunătățirile
  - Am creat `UPDATE_COMPLETE.md` - Rezumat executiv privind finalizarea actualizării
  - Am creat `QUICK_REFERENCE.md` - Fișă de referință rapidă pentru Workshop

### Modificate - Modernizarea eșantioanelor Python Workshop
- **Toate cele 8 eșantioane Python au fost actualizate conform bunelor practici**:
  - Am îmbunătățit tratarea erorilor cu blocuri try-except în jurul tuturor operațiilor I/O
  - Am adăugat adnotări de tip și docstring-uri cuprinzătoare
  - Am implementat un model consecvent de [INFO]/[ERROR]/[RESULT] jurnalizare
  - Am protejat importurile opționale cu indicații de instalare
  - Am îmbunătățit feedbackul pentru utilizatori în toate eșantioanele

- **session01/chat_bootstrap.py**:
  - Am îmbunătățit inițializarea clientului cu mesaje de eroare cuprinzătoare
  - Am îmbunătățit tratarea erorilor de streaming cu validarea fragmentelor
  - Am îmbunătățit tratarea excepțiilor în cazul indisponibilității serviciului

- **session02/rag_pipeline.py**:
  - Am adăugat protecții pentru importurile sentence-transformers, cu indicații de instalare
  - Am îmbunătățit tratarea erorilor pentru operațiile de încorporare și generare
  - Am îmbunătățit formatarea rezultatelor, folosind rezultate structurate

- **session02/rag_eval_ragas.py**:
  - Am protejat importurile opționale (ragas, datasets) cu mesaje de eroare ușor de înțeles
  - Am adăugat tratarea erorilor pentru valorile de evaluare
  - Am îmbunătățit formatarea rezultatelor evaluării

- **session03/benchmark_oss_models.py**:
  - Am implementat degradarea controlată (continuă în cazul erorilor de model)
  - Am adăugat raportarea detaliată a progresului și tratarea erorilor pentru fiecare model
  - Am îmbunătățit calcularea statisticilor, cu recuperare cuprinzătoare în caz de eroare

- **session04/model_compare.py**:
  - Am adăugat adnotări de tip (tipuri de returnare Tuple)
  - Am îmbunătățit formatarea rezultatelor cu rezultate JSON structurate
  - Am implementat tratarea erorilor și recuperarea pentru fiecare model

- **session05/agents_orchestrator.py**:
  - Am îmbunătățit Agent.act() cu docstring-uri cuprinzătoare
  - Am adăugat tratarea erorilor în pipeline, cu jurnalizare pentru fiecare etapă
  - Am îmbunătățit gestionarea memoriei și urmărirea stării

- **session06/models_router.py**:
  - Am îmbunătățit documentația funcțiilor pentru toate componentele de rutare
  - Am adăugat jurnalizare detaliată în funcția() route
  - Am îmbunătățit rezultatele testelor, folosind rezultate structurate

- **session06/models_pipeline.py**:
  - Am adăugat tratarea erorilor la funcția auxiliară() chat
  - Am îmbunătățit pipeline-ul() cu jurnalizarea etapelor și raportarea progresului
  - Am îmbunătățit funcția principală() cu recuperare cuprinzătoare în caz de eroare

### Documentație - Îmbunătățirea documentației Workshop
- Am actualizat README.md principal cu o secțiune Workshop care evidențiază traseul de învățare practică
- Am îmbunătățit STUDY_GUIDE.md cu o secțiune Workshop cuprinzătoare, care include:
  - Obiective de învățare și domenii de studiu
  - Întrebări de autoevaluare
  - Exerciții practice cu estimări de timp
  - Alocarea timpului pentru studiu intensiv și cu jumătate de normă
  - Am adăugat Workshop la șablonul de monitorizare a progresului
- Am actualizat ghidul de alocare a timpului, de la 20 la 30 de ore (incluzând Workshop)
- Am adăugat în README descrieri ale eșantioanelor Workshop și rezultatele învățării

### Remediate
- Am rezolvat tiparele inconsecvente de tratare a erorilor din eșantioanele Workshop
- Am remediat erorile de import pentru dependențele opționale, adăugând protecțiile corespunzătoare
- Am corectat adnotările de tip lipsă din funcțiile esențiale
- Am remediat feedbackul insuficient pentru utilizatori în scenariile de eroare
- Am remediat problemele de validare printr-o infrastructură de testare cuprinzătoare

---

## 2025-09-23

### Modificări majore – modernizarea Modulului 08
- **Aliniere completă la modelele de organizare ale depozitului Microsoft Foundry-Local**
  - Am actualizat toate exemplele de cod pentru a utiliza `FoundryLocalManager` și integrarea cu OpenAI SDK
  - Am înlocuit apelurile manuale învechite `requests` cu utilizarea corectă a SDK-ului
  - Am aliniat modelele de implementare la documentația și exemplele oficiale Microsoft

- **Modernizarea 05.AIPoweredAgents.md**:
  - Am actualizat orchestrarea multi-agent pentru a utiliza modele moderne de SDK
  - Am îmbunătățit implementarea coordonatorului cu funcții avansate (bucle de feedback, monitorizarea performanței)
  - Am adăugat tratarea completă a erorilor și verificarea stării serviciului
  - Am integrat referințe adecvate la exemplele locale (`samples/05/multi_agent_orchestration.ipynb`)
  - Am actualizat exemplele de apelare a funcțiilor pentru a utiliza `tools` parametrul în locul celui învechit `functions`
  - Am adăugat modele gata de producție, cu monitorizare și urmărirea statisticilor

- **Rescrierea completă a 06.ModelsAsTools.md**:
  - Am înlocuit registrul de instrumente de bază cu o implementare inteligentă de router pentru modele
  - Am adăugat selectarea modelelor pe bază de cuvinte-cheie pentru diferite tipuri de sarcini (general, raționament, cod, creativitate)
  - Am integrat configurarea bazată pe mediu, cu atribuirea flexibilă a modelelor
  - Am îmbunătățit monitorizarea completă a stării serviciului și tratarea erorilor
  - Am adăugat modele de implementare în producție, cu monitorizarea solicitărilor și urmărirea performanței
  - Aliniat la implementarea locală din `samples/06/router.py` și `samples/06/model_router.ipynb`

- **Îmbunătățiri ale structurii documentației**:
  - Am adăugat secțiuni de prezentare generală care evidențiază modernizarea și alinierea la SDK
  - Am îmbunătățit formatarea și am adăugat emoji-uri pentru o lizibilitate mai bună
  - Am adăugat referințe corespunzătoare la fișierele cu exemple locale în întreaga documentație
  - Am inclus îndrumări și bune practici pentru implementări gata de producție

### Adăugate
- Secțiuni cu prezentări generale cuprinzătoare în fișierele Modulului 08, care evidențiază integrarea cu SDK-ul modern
- Prezentări ale arhitecturii care evidențiază funcții avansate (sisteme multi-agent, rutare inteligentă)
- Referințe directe la implementările locale de exemplu, pentru experiență practică
- Îndrumări pentru implementarea în producție, cu modele de monitorizare și tratare a erorilor
- Exemple interactive de notebook-uri Jupyter cu funcții avansate și teste comparative

### Remediate
- Neconcordanțe între documentație și implementările reale din exemple
- Modele învechite de utilizare a SDK-ului în întregul Modul 08
- Lipsa referințelor la biblioteca completă de exemple locale
- Abordări de implementare neuniforme între diferitele secțiuni

---

## 2025-09-18

### Adăugate
- Modulul 08: Microsoft Foundry Local – Set complet de instrumente pentru dezvoltatori
  - Șase sesiuni: configurare, integrare Azure AI Foundry, modele open source, demonstrații de ultimă generație, agenți și modele ca instrumente
  - Exemple executabile în `Module08/samples/01`–`06` cu instrucțiuni pentru Windows cmd
    - `01` Chat rapid prin REST (`chat_quickstart.py`)
    - `02` Pornire rapidă cu SDK și OpenAI/compatibilitate cu Foundry Local și Azure OpenAI (`sdk_quickstart.py`)
    - `03` Listare și testare comparativă prin CLI (`list_and_bench.cmd`)
    - `04` Demonstrație Chainlit (`app.py`)
    - `05` Orchestrare multi-agent (`python -m samples.05.agents.coordinator`)
    - `06` Router pentru modele ca instrumente (`router.py`)
- Compatibilitate cu Azure OpenAI în exemplul SDK din Sesiunea 2, cu configurarea variabilelor de mediu
- `.vscode/settings.json` pentru a indica `Module08/.venv` și a îmbunătăți rezolvarea analizei Python
- `.env` cu `PYTHONPATH` indicație pentru VS Code/compatibilitate cu Pylance

### Modificări
- Modelul implicit a fost actualizat la `phi-4-mini` în documentația și exemplele Modulului 08; au fost eliminate mențiunile rămase despre `phi-3.5` din Modulul 08
- Routerul (`Module08/samples/06/router.py`) îmbunătățiri:
  - Descoperirea endpoint-urilor prin `foundry service status` cu analiză regex
  - `/v1/models` verificarea stării la pornire
  - Registru de modele configurabil prin variabile de mediu (`GENERAL_MODEL`, `REASONING_MODEL`, `CODE_MODEL`, `TOOL_REGISTRY` JSON)
- Cerințele au fost actualizate: `Module08/requirements.txt` include acum `openai` (alături de `requests`, `chainlit`)
- Au fost clarificate instrucțiunile pentru exemplul Chainlit și adăugată depanarea; rezolvarea importurilor se face prin setările spațiului de lucru

### Remedieri
- Au fost rezolvate problemele de import:
  - Routerul nu mai depinde de un modul `utils` inexistent; funcțiile sunt incluse direct
  - Coordonatorul folosește import relativ (`from .specialists import ...`) și este invocat prin calea modulului
  - VS Code/configurarea Pylance pentru a rezolva `chainlit` și importurile pachetelor
- A fost corectată o mică greșeală de scriere în `STUDY_GUIDE.md` și a fost adăugată acoperirea Modulului 08

### Eliminat
- A fost șters elementul nefolosit `Module08/infra/obs.py` și eliminat directorul `infra/` gol; modelele de observabilitate sunt păstrate ca opționale în documentație

### Mutat
- Demonstrațiile Modulului 08 au fost reunite în `Module08/samples` cu dosare numerotate după sesiune
  - Aplicația Chainlit a fost mutată în `samples/04`
  - Agenții au fost mutați în `samples/05` și au fost adăugate fișierele `__init__.py` pentru rezolvarea pachetelor

### Documentație
- Documentația sesiunilor Modulului 08 și toate fișierele README ale exemplelor au fost îmbogățite cu referințe la Microsoft Learn și la furnizori de încredere
- `Module08/README.md` actualizat cu prezentarea generală a exemplelor, configurarea routerului și sfaturi de validare
- `Module07/README.md` Secțiunea Windows Foundry Local a fost verificată în raport cu documentația Learn
- `STUDY_GUIDE.md` actualizat:
  - Modulul 08 a fost adăugat la prezentare generală, programări și instrumentul de urmărire a progresului
  - A fost adăugată o secțiune cuprinzătoare de referințe (Foundry Local, Azure AI, Olive, ONNX Runtime, OpenVINO, MLX, Llama.cpp, vLLM, Ollama, AI Toolkit, Windows ML)

---

## Istoric (rezumat)
- Arhitectura cursului și modulele au fost stabilite (Modulele 01–07)
- Modernizarea iterativă a conținutului, standardizarea formatării și adăugarea de studii de caz
- Acoperire extinsă a cadrelor de optimizare (Llama.cpp, Olive, OpenVINO, Apple MLX)

## Nepublicat / Restanțe (propuneri)
- Teste rapide opționale pentru fiecare exemplu, pentru a valida disponibilitatea Foundry Local
- Revizuirea traducerilor pentru alinierea referințelor la modele (de exemplu, `phi-4-mini`) acolo unde este cazul
- Adăugarea unei configurații pyright minime, dacă echipele preferă verificări stricte la nivelul întregului spațiu de lucru

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->