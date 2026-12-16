# Modulul 08: Practică cu Microsoft Foundry Local - set complet de instrumente pentru dezvoltatori

## Prezentare generală

[Microsoft Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) reprezintă următoarea generație de dezvoltare AI la edge, oferind dezvoltatorilor instrumente puternice pentru a crea, implementa și scala aplicații AI local, menținând în același timp integrarea fără întreruperi cu Azure AI Foundry. Acest modul prezintă în detaliu Foundry Local, de la instalare până la dezvoltarea avansată de agenți.

**Tehnologii-cheie:**
- CLI și SDK-ul Microsoft Foundry Local
- Integrarea cu Azure AI Foundry
- Inferență de modele pe dispozitiv
- Memorarea locală în cache și optimizarea modelelor
- Arhitecturi bazate pe agenți

## Obiective de învățare

După parcurgerea acestui modul, veți putea:

- **Stăpâni Foundry Local**: Să instalați, configurați și optimizați mediul de dezvoltare pentru Windows 11
- **Implementa modele diverse**: Să rulați local modele phi, qwen, deepseek și GPT folosind comenzi CLI
- **Crea soluții pentru producție**: Să creați aplicații AI folosind tehnici avansate de inginerie a prompturilor și integrarea datelor
- **Folosi ecosistemul open-source**: Să integrați modele Hugging Face și contribuții ale comunității
- **Dezvolta agenți AI**: Să creați agenți inteligenți cu capacități de ancorare și orchestrare
- **Implementa tipare pentru întreprinderi**: Să creați soluții AI modulare și scalabile, gata de implementare în producție

## Structura sesiunilor

### [1: Introducere în Foundry Local](./01.FoundryLocalSetup.md)
**Obiectiv**: Instalare, configurarea CLI-ului, implementarea modelelor și optimizarea hardware-ului

**Subiecte-cheie**: Instalare completă • Comenzi CLI • Memorarea modelelor în cache • Accelerare hardware • Implementarea mai multor modele

**Exemplu**: [Pornire rapidă pentru chat REST](./samples/01/README.md) • [Integrarea SDK-ului OpenAI](./samples/02/README.md) • [Descoperirea și evaluarea comparativă a modelelor](./samples/03/README.md)

**Durată**: 2-3 ore | **Nivel**: Începător

---

### [2: Creați soluții AI cu Azure AI Foundry](./02.AzureAIFoundryIntegration.md)
**Obiectiv**: Ingineria avansată a prompturilor, integrarea datelor și conectivitatea la cloud

**Subiecte-cheie**: Ingineria prompturilor • Integrarea datelor • Fluxuri de lucru Azure • Optimizarea performanței • Monitorizare

**Exemplu**: [Aplicație RAG Chainlit](./samples/04/README.md)

**Durată**: 2-3 ore | **Nivel**: Intermediar

---

### [3: Modele open-source în Foundry Local](./03.OpenSourceModels.md)
**Obiectiv**: Integrarea Hugging Face, strategii BYOM și modele ale comunității

**Subiecte-cheie**: Integrarea Hugging Face • Aduceți-vă propriul model • Perspective din Model Mondays • Contribuții ale comunității • Selectarea modelelor

**Exemplu**: [Orchestrare multi-agent](./samples/05/README.md)

**Durată**: 2-3 ore | **Nivel**: Intermediar

---

### [4: Explorați modele de ultimă generație](./04.CuttingEdgeModels.md)
**Obiectiv**: LLM-uri vs SLM-uri, implementarea EdgeAI și demonstrații avansate

**Subiecte-cheie**: Compararea modelelor • Inferență la edge vs în cloud • Phi + ONNX Runtime • Aplicație RAG Chainlit • Optimizare WebGPU

**Exemplu**: [Router Models-as-Tools](./samples/06/README.md)

**Durată**: 3-4 ore | **Nivel**: Avansat

---

### [5: Creați rapid agenți bazați pe AI](./05.AIPoweredAgents.md)
**Obiectiv**: Arhitecturi de agenți, prompturi de sistem, ancorare și orchestrare

**Subiecte-cheie**: Tipare de proiectare a agenților • Ingineria prompturilor de sistem • Tehnici de ancorare • Sisteme multi-agent • Implementare în producție

**Exemplu**: [Orchestrare multi-agent](./samples/05/README.md) • [Sistem multi-agent avansat](./samples/09/README.md)

**Durată**: 3-4 ore | **Nivel**: Avansat

---

### [6: Foundry Local - Modele ca instrumente](./06.ModelsAsTools.md)
**Obiectiv**: Soluții AI modulare, scalare la nivel de întreprindere și tipare pentru producție

**Subiecte-cheie**: Modele ca instrumente • Implementare pe dispozitiv • SDK/Integrare API • Arhitecturi pentru întreprinderi • Strategii de scalare

**Exemplu**: [Router Models-as-Tools](./samples/06/README.md) • [Cadrul Foundry Tools](./samples/10/README.md)

**Durată**: 3-4 ore | **Nivel**: Expert

---

### [7: Tipare de integrare directă a API-urilor](./samples/07/README.md)
**Obiectiv**: Integrare REST API pură, fără dependențe de SDK, pentru control maxim

**Subiecte-cheie**: Implementarea unui client HTTP • Autentificare personalizată • Monitorizarea stării modelelor • Răspunsuri în flux continuu • Gestionarea erorilor în producție

**Exemplu**: [Client API direct](./samples/07/README.md)

**Durată**: 2-3 ore | **Nivel**: Intermediar

---

### [8: Aplicație nativă de chat pentru Windows 11](./samples/08/README.md)
**Obiectiv**: Crearea de aplicații moderne de chat native, cu integrare Foundry Local

**Subiecte-cheie**: Dezvoltare Electron • Fluent Design System • Integrare nativă Windows • Flux continuu în timp real • Proiectarea interfeței de chat

**Exemplu**: [Aplicație de chat Windows 11](./samples/08/README.md)

**Durată**: 3-4 ore | **Nivel**: Avansat

---

### [9: Orchestrare multi-agent avansată](./samples/09/README.md)
**Obiectiv**: Coordonarea sofisticată a agenților, delegarea sarcinilor specializate și fluxuri de lucru AI colaborative

**Subiecte-cheie**: Coordonarea inteligentă a agenților • Tipare de apelare a funcțiilor • Comunicare între agenți • Orchestrarea fluxurilor de lucru • Mecanisme de asigurare a calității

**Exemplu**: [Sistem multi-agent avansat](./samples/09/README.md)

**Durată**: 4-5 ore | **Nivel**: Expert

---

### [10: Foundry Local ca un cadru de instrumente](./samples/10/README.md)
**Obiectiv**: Arhitectură axată pe instrumente pentru integrarea Foundry Local în aplicații și cadre existente

**Subiecte-cheie**: Integrare LangChain • Funcții Semantic Kernel • Cadre REST API • Instrumente CLI • Integrare Jupyter • Tipare de implementare în producție

**Exemplu**: [Cadrul Foundry Tools](./samples/10/README.md)

**Durată**: 4-5 ore | **Nivel**: Expert

## Cerințe preliminare

În mod implicit, Foundry Local atribuie un port dinamic. Exemplele Python care folosesc versiunea v2 a
SDK-ului pornesc serviciul HTTP opțional și citesc adresa URL a acestuia de la `manager.urls`; clienții externi
ar putea avea nevoie de portul indicat de `foundry server status`.

### Cerințe de sistem
- **Sistem de operare**: Windows 11 (versiunea 22H2 sau o versiune ulterioară)
- **Memorie**: 16 GB RAM (Se recomandă 32 GB pentru modele mai mari)
- **Stocare**: 50 GB spațiu liber pentru memorarea modelelor în cache
- **Hardware**: Se recomandă un dispozitiv cu NPU (Copilot+ PC), GPU opțional
- **Rețea**: Internet de mare viteză pentru descărcarea inițială a modelelor

### Mediu de dezvoltare
- Visual Studio Code cu extensia AI Toolkit
- Python 3.11–3.13 și pip (compatibile cu cerințele comune ale Modulului 08)
- Git pentru controlul versiunilor
- PowerShell sau Command Prompt
- Azure CLI (opțional pentru integrarea în cloud)

### Cunoștințe preliminare
- Înțelegere de bază a AI/și a conceptelor ML
- Familiarizare cu linia de comandă
- Noțiuni de bază despre programarea în Python
- Concepte REST API
- Cunoștințe de bază despre prompturi și inferența modelelor

## Calendarul modulului

**Estimarea totală a secțiunilor**: 28-38 de ore dacă se adună estimările pentru toate cele zece secțiuni. Mai multe secțiuni reutilizează aceleași exemple, așadar această sumă nu reprezintă timpul necesar pentru a parcurge o singură dată fiecare exemplu unic.

| Sesiune | Domeniu de interes | Exemple | Durată | Complexitate |
|---------|------------|---------|------|------------|
|  1 | Configurare și noțiuni de bază | 01, 02, 03 | 2-3 ore | Începător |
|  2 | Soluții AI | 04 | 2-3 ore | Intermediar |
|  3 | Open-source | 05 | 2-3 ore | Intermediar |
|  4 | Modele avansate | 06 | 3-4 ore | Avansat |
|  5 | Agenți AI | 05, 09 | 3-4 ore | Avansat |
|  6 | Instrumente pentru întreprinderi | 06, 10 | 3-4 ore | Expert |
|  7 | Integrare API directă | 07 | 2-3 ore | Intermediar |
|  8 | Aplicație de chat pentru Windows 11 | 08 | 3-4 ore | Avansat |
|  9 | Multi-agent avansat | 09 | 4-5 ore | Expert |
| 10 | Cadru de instrumente | 10 | 4-5 ore | Expert |

## Resurse-cheie

**Documentație oficială:**
- [GitHub Microsoft Foundry Local](https://github.com/microsoft/Foundry-Local) - Cod sursă și exemple oficiale
- [Documentația Azure AI Foundry](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/) - Ghid complet de configurare și utilizare
- [Seria Model Mondays](https://aka.ms/model-mondays) - Noutăți săptămânale despre modele și tutoriale

**Comunitate și asistență:**
- [Discuții despre Foundry Local](https://github.com/microsoft/Foundry-Local/discussions) - Întrebări și răspunsuri ale comunității și solicitări de funcționalități
- [Comunitatea Microsoft AI Developer](https://techcommunity.microsoft.com/category/artificialintelligence) - Cele mai recente știri și bune practici

## Rezultatele învățării

După parcurgerea acestui modul, veți putea:

### Competențe tehnice
- **Implementa și gestiona**: instalări Foundry Local în medii de dezvoltare și producție
- **Integra modele**: Lucra fără probleme cu diverse familii de modele de la Microsoft, Hugging Face și comunitate
- **Crea aplicații**: Crea aplicații AI pregătite pentru producție, cu funcționalități și optimizări avansate
- **Dezvolta agenți**: Implementa agenți AI sofisticați, cu ancorare, raționament și integrarea instrumentelor

### Înțelegere strategică
- **Decizii de arhitectură**: Alege în cunoștință de cauză între implementarea locală și cea în cloud
- **Optimizarea performanței**: Optimiza performanța inferenței pentru diverse configurații hardware
- **Scalare la nivel de întreprindere**: Proiecta aplicații scalabile de la prototipuri locale până la implementări la nivel de întreprindere
- **Confidențialitate și securitate**: Implementa soluții AI care protejează confidențialitatea prin inferență locală

### Capacități de inovare
- **Prototipare rapidă**: Crea și testa rapid concepte de aplicații AI pentru toate cele 10 tipare de exemple
- **Integrarea în comunitate**: Folosi modele open-source și contribui la ecosistem
- **Tipare avansate**: Implementa tipare AI de ultimă generație, inclusiv RAG, agenți și integrarea instrumentelor
- **Stăpânirea cadrelor de lucru**: Integrare la nivel de expert cu LangChain, Semantic Kernel, Chainlit și Electron
- **Implementare în producție**: Implementa soluții AI scalabile, de la prototipuri locale la sisteme pentru întreprinderi
- **Dezvoltare pregătită pentru viitor**: Crea aplicații pregătite pentru tehnologiile și tiparele AI emergente

## Primii pași

1. **Configurarea mediului**: Asigurați-vă că aveți Windows 11 și hardware-ul recomandat (consultați Cerințele preliminare)
2. **Instalarea Foundry Local**: Urmați Sesiunea 1 pentru instalarea și configurarea completă
3. **Rulați exemplul 01**: Începeți cu integrarea de bază REST API pentru a verifica instalarea
4. **Parcurgeți exemplele în ordine**: Parcurgeți exemplele 01-10 pentru a dobândi competențe cuprinzătoare

## Indicatori de succes

Urmăriți-vă progresul prin toate cele 10 exemple cuprinzătoare:

### Nivel de bază (Exemplele 01-03)
- [ ] Instalați și configurați cu succes Foundry Local
- [ ] Finalizați integrarea REST API (Exemplul 01)
- [ ] Implementați compatibilitatea cu SDK-ul OpenAI (Exemplul 02)
- [ ] Efectuați descoperirea și evaluarea comparativă a modelelor (Exemplul 03)

### Nivel de aplicație (Exemplele 04-06)
- [ ] Implementați și rulați cel puțin 4 familii diferite de modele
- [ ] Creați o aplicație funcțională de chat RAG (Exemplul 04)
- [ ] Creați un sistem de orchestrare multi-agent (Exemplul 05)
- [ ] Implementați rutarea inteligentă a modelelor (Exemplul 06)

### Nivel de integrare avansată (Exemplele 07-10)
- [ ] Creați un client API pregătit pentru producție (Exemplul 07)
- [ ] Dezvoltați o aplicație de chat nativă pentru Windows 11 (Exemplul 08)
- [ ] Implementați un sistem multi-agent avansat (Exemplul 09)
- [ ] Creați un cadru de instrumente cuprinzător (Exemplul 10)

### Indicatori ai stăpânirii subiectului
- [ ] Rulați cu succes toate cele 10 exemple fără erori
- [ ] Adaptați cel puțin 3 exemple pentru cazuri de utilizare specifice
- [ ] Implementați peste 2 exemple în medii similare producției
- [ ] Contribuiți cu îmbunătățiri sau extensii la codul exemplelor
- [ ] Integrați tiparele Foundry Local în proiecte/personale sau profesionale

## Ghid de pornire rapidă - toate cele 10 exemple

### Configurarea mediului (Necesară pentru toate exemplele)

```powershell
# 1. Clone and navigate to Module08
cd Module08

# 2. Create Python virtual environment
py -m venv .venv
.\.venv\Scripts\activate

# 3. Install base dependencies
pip install -r requirements.txt

# 4. Install Foundry Local (if not already installed)
winget install Microsoft.FoundryLocal

# 5. Verify Foundry Local and its catalog
foundry --version
foundry model ls
```

### Exemple de bază (01-06)

**Exemplul 01: Pornire rapidă pentru chat REST**
```powershell
# The SDK downloads/loads its catalog model and starts the optional HTTP service.
python samples/01/chat_quickstart.py
```

**Exemplul 02: Integrarea SDK-ului OpenAI**
```powershell
# Run SDK demo
python samples/02/sdk_quickstart.py
```

**Exemplul 03: Descoperirea și evaluarea comparativă a modelelor**
```powershell
# Run comprehensive model testing
samples/03/list_and_bench.cmd

# Or run individual components
foundry model ls
foundry run qwen2.5-0.5b
python Workshop/samples/session03/benchmark_oss_models.py
```

**Exemplul 04: Aplicație RAG Chainlit**
```powershell
# Start RAG chat application
chainlit run samples/04/app.py -w
# Opens browser at http://localhost:<port>
```

**Exemplul 05: Orchestrare multi-agent**
```powershell
# Run agent coordinator demo
python -m samples.05.agents.coordinator

# Run specific agent examples
python samples/05/examples/specialists_demo.py
```

**Exemplul 06: Router Models-as-Tools**
```powershell
# Optional catalog alias overrides
set GENERAL_MODEL=qwen3-0.6b
set CODE_MODEL=qwen2.5-0.5b

# Run intelligent router
python samples/06/router.py "Analyze this Python code for performance issues"
```

### Exemple de integrare avansată (07-10)

**Exemplul 07: Client API direct**
```powershell
# Navigate to sample directory
cd samples/07

# Install additional dependencies
pip install -r requirements.txt

# Run basic API examples
python examples/basic_usage.py

# Try streaming responses
python examples/streaming.py

# Test production patterns
python examples/production.py
```

**Exemplul 08: Aplicație de chat Windows 11**
```powershell
# Navigate to sample directory
cd samples/08

# Install Node.js dependencies
npm install

# Start Electron application
npm start

# Or build for production
npm run build
```

**Exemplul 09: Sistem multi-agent avansat**
```powershell
# Navigate to sample directory
cd samples/09

# Install agent system dependencies
pip install -r requirements.txt

# Run basic coordination example
python examples/basic_coordination.py

# Try complex workflow
python examples/complex_workflow.py

# Interactive agent demo
python examples/interactive_demo.py
```

**Eșantionul 10: Foundry Tools Framework**
```powershell
# Navigate to sample directory
cd samples/10

# Install framework dependencies
pip install -r requirements.txt

# Run basic tools demo
python examples/basic_tools.py

# Start REST API server
python examples/rest_api_server.py
# API available at http://localhost:8080

# Try CLI application
python examples/cli_application.py --help

# Launch Jupyter notebook
jupyter notebook examples/jupyter_notebook.ipynb

# Test LangChain integration
python examples/langchain_demo.py
```

### Depanarea problemelor frecvente

**Erori de conectare la Foundry Local**
```powershell
# Check service status
foundry model ls

# Restart if needed
foundry restart

# Verify endpoint accessibility
curl http://localhost:<port>/v1/models
```

**Probleme la încărcarea modelelor**
```powershell
# Inspect catalog aliases with `foundry model ls`; Python SDK samples download
# and load their selected models through their catalog model handles.
```

**Probleme de dependențe**
```powershell
# Upgrade pip and reinstall
python -m pip install --upgrade pip
pip install -r requirements.txt --force-reinstall

# For Node.js samples
npm cache clean --force
npm install
```

## Rezumat

Acest modul reprezintă avangarda dezvoltării inteligenței artificiale la marginea rețelei, combinând instrumentele Microsoft de nivel enterprise cu flexibilitatea și inovația ecosistemului open-source. Stăpânind Foundry Local prin toate cele 10 eșantioane cuprinzătoare, vei fi în avangarda dezvoltării aplicațiilor de inteligență artificială.

**Parcurs complet de învățare:**
- **Fundamente** (Eșantioanele 01-03): integrarea API-urilor și gestionarea modelelor
- **Aplicații** (Eșantioanele 04-06): RAG, agenți și rutare inteligentă 
- **Avansat** (Eșantioanele 07-10): cadre de producție și integrare enterprise

Pentru integrarea Azure OpenAI (Sesiunea 2), consultă fișierele README ale fiecărui eșantion pentru variabilele de mediu necesare și setările versiunii API.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->