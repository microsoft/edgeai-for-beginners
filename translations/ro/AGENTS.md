# AGENTS.md

> **Ghidul dezvoltatorului pentru contribuția la EdgeAI pentru începători**
> 
> Acest document oferă informații cuprinzătoare pentru dezvoltatori, agenți AI și contribuitori care lucrează cu acest depozit. Acoperă configurarea, fluxurile de lucru pentru dezvoltare, testarea și cele mai bune practici.
> 
> **Ultima actualizare**: 12 decembrie 2026 | **Versiunea documentului**: 3.1

## Cuprins

- [Prezentarea proiectului](#project-overview)
- [Structura depozitului](#repository-structure)
- [Cerințe preliminare](#prerequisites)
- [Comenzi de configurare](#setup-commands)
- [Fluxul de lucru pentru dezvoltare](#development-workflow)
- [Instrucțiuni de testare](#testing-instructions)
- [Ghid de stil pentru cod](#code-style-guidelines)
- [Ghid pentru solicitările de modificare](#pull-request-guidelines)
- [Sistemul de traducere](#translation-system)
- [Integrarea Foundry Local](#foundry-local-integration)
- [Compilare și implementare](#build-and-deployment)
- [Probleme frecvente și depanare](#common-issues-and-troubleshooting)
- [Resurse suplimentare](#additional-resources)
- [Note specifice proiectului](#project-specific-notes)
- [Cum puteți obține ajutor](#getting-help)

## Prezentarea proiectului

EdgeAI pentru începători este un depozit educațional cuprinzător care predă dezvoltarea Edge AI cu modele lingvistice mici (SLM-uri). Cursul acoperă elementele fundamentale EdgeAI, implementarea modelelor, tehnici de optimizare și implementări pregătite pentru producție, utilizând Microsoft Foundry Local și diverse cadre AI.

**Tehnologii-cheie:**
- Python 3.8+ pentru exemple generale; Python 3.11+ pentru exemplele Foundry Local SDK
- .NET C# (AI/Exemple de ML)
- JavaScript/Node.js cu Electron (pentru aplicații desktop)
- Microsoft Foundry Local SDK
- Microsoft Windows ML 
- VSCode AI Toolkit
- OpenAI SDK
- Cadre AI: LangChain, Semantic Kernel, Chainlit
- Optimizarea modelelor: Llama.cpp, Microsoft Olive, OpenVINO, Apple MLX

**Tipul depozitului:** Depozit cu conținut educațional, cu 8 module și 10 aplicații demonstrative cuprinzătoare

**Arhitectură:** Traseu de învățare cu mai multe module și exemple practice care demonstrează modele de implementare Edge AI

## Structura depozitului

```
edgeai-for-beginners/
├── introduction.md          # Course introduction and overview
├── Module01-07/            # Core educational modules (Markdown)
├── Module08/               # Foundry Local toolkit with 10 samples
│   ├── samples/01-06/     # Foundation samples (Python)
│   ├── samples/07/        # API client (Python)
│   ├── samples/08/        # Windows 11 chat app (Electron)
│   └── samples/09-10/     # Advanced multi-agent systems (Python)
├── Workshop/               # Hands-on workshop materials
│   ├── samples/           # Workshop Python samples with utilities
│   │   ├── session01/     # Chat bootstrap samples
│   │   ├── session02-06/  # Progressive workshop sessions
│   │   └── util/          # Workshop utility modules
│   ├── notebooks/         # Jupyter notebook tutorials
│   └── scripts/           # Validation and testing tools
├── translations/          # Multi-language translations (50+ languages)
├── translated_images/     # Localized images
└── imgs/                  # Course images and assets
```

## Cerințe preliminare

### Instrumente necesare

- **Python 3.11+** - Pentru exemplele Foundry Local SDK 2.5.0; alte exemple pot avea propriile cerințe
- **Node.js 16+** - Pentru aplicația demonstrativă Electron
- **Git** - Pentru gestionarea versiunilor
- **Microsoft Foundry Local** - Pentru rularea locală a modelelor AI

### Instrumente recomandate

- **Visual Studio Code** - Cu extensiile Python, Jupyter și Pylance
- **Windows Terminal** - Pentru o experiență mai bună în linia de comandă (utilizatorii Windows)
- **Docker** - Pentru dezvoltarea în containere (opțional)

### Cerințe de sistem

- **RAM**: Minimum 8 GB, se recomandă 16 GB+ pentru scenarii cu mai multe modele
- **Stocare**: Peste 10 GB de spațiu liber pentru modele și dependențe
- **Sistem de operare**: Windows 10/11, macOS 11+ sau Linux (Ubuntu 20.04+)
- **Hardware**: CPU cu suport AVX2; GPU (CUDA, NPU Qualcomm) opțional, dar recomandat

### Cunoștințe preliminare

- Înțelegere de bază a programării în Python
- Familiaritate cu interfețele de linie de comandă
- Înțelegerea conceptelor/AI/ML (pentru dezvoltarea exemplelor)
- Fluxuri de lucru Git și procese pentru solicitările de modificare

## Comenzi de configurare

### Configurarea depozitului

```bash
# Clone the repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners

# No build step required - this is primarily an educational content repository
```

### Configurarea exemplelor Python (Exemplele Module08 și Workshop)

```bash
# Create and activate virtual environment
python -m venv .venv
# On Windows
.venv\Scripts\activate
# On macOS/Linux
source .venv/bin/activate

# Install Foundry Local SDK and dependencies
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"

# Install additional dependencies for Module08 samples
cd Module08
pip install -r requirements.txt

# Install Workshop dependencies
cd ../Workshop
pip install -r requirements.txt
```

### Configurarea exemplelor Node.js (Exemplul 08 - Aplicație de chat Windows)

```bash
cd Module08/samples/08
npm install

# Start in development mode
npm run dev

# Build for production
npm run build

# Create installer
npm run dist
```

### Configurarea Foundry Local

Foundry Local este necesar pentru rularea exemplelor. Descărcați-l și instalați-l din depozitul oficial:

**Instalare:**
- **Windows**: `winget install Microsoft.FoundryLocal`
- **macOS**: `brew tap microsoft/foundrylocal && brew install foundrylocal`
- **Manual**: Descărcați de pe [pagina de versiuni](https://github.com/microsoft/Foundry-Local/releases)

**Pornire rapidă:**
```bash
# Run a small model in the current Foundry Local catalog
foundry run qwen3-0.6b

# List available models
foundry model list

# Check service status
foundry server status
```

**Notă**: Foundry Local selectează automat cea mai potrivită variantă de model pentru hardware-ul dvs. (GPU CUDA, NPU Qualcomm sau CPU).

### Starea GA și recomandări pentru API

- Microsoft a anunțat disponibilitatea generală a Foundry Local, dar nu presupuneți că fiecare SDK sau instrument are același ciclu de viață. La data de 2026-12-13, cel mai recent pachet Python, `foundry-local-sdk` 2.5.0, este clasificat ca Alpha pe PyPI; și pachetul anterior 1.2.4 este clasificat ca Alpha. Utilizați pachetul 2.5.0 fixat pentru aceste exemple, dar descrieți API-ul său Python ca Alpha până când metadatele oficiale ale pachetului indică o versiune GA.
- CLI-ul Foundry Local este în versiune Preview în Microsoft Learn. Cea mai recentă versiune a CLI-ului este `cli-preview-0.14.0`; descrieți instrucțiunile pentru CLI ca Preview, nu ca GA.
- Exemplele cloud Azure din curs utilizează API-ul Microsoft Foundry Models v1 compatibil cu OpenAI, disponibil în general. Setați URL-ul de bază la `<resource-endpoint>/openai/v1/`; nu adăugați un parametru `api-version` . Cursul nu utilizează în prezent `azure-ai-projects`, așadar nu-l adăugați ca dependență neutilizată.
- Versiunea minimă a clientului OpenAI pentru Python în mediile cursului este `3.68.0`. Păstrați această versiune minimă consecventă în fișierele requirements și în celulele de instalare ale notebook-urilor.

Referințe oficiale privind starea:

- [Anunțul GA pentru Foundry Local](https://devblogs.microsoft.com/foundry/foundry-local-ga/)
- [Foundry Local Python SDK pe PyPI](https://pypi.org/project/foundry-local-sdk/)
- [Referința CLI Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
- [Ciclul de viață al API-ului Microsoft Foundry Models v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [OpenAI Python SDK pe PyPI](https://pypi.org/project/openai/)

## Fluxul de lucru pentru dezvoltare

### Dezvoltarea conținutului

Acest depozit conține în principal **conținut educațional Markdown**. La efectuarea modificărilor:

1. Editați fișierele `.md` din directoarele de module corespunzătoare
2. Urmați tiparele de formatare existente
3. Asigurați-vă că exemplele de cod sunt corecte și testate
4. Actualizați conținutul tradus corespunzător dacă este necesar (sau lăsați automatizarea să se ocupe de acest lucru)

### Dezvoltarea aplicațiilor demonstrative

Pentru exemplele Python din Module08 (exemplele 01-07, 09-10):
```bash
cd Module08
python samples/01/chat_quickstart.py "Test message"
```

Pentru exemplele Python din Workshop:
```bash
cd Workshop/samples/session01
python chat_bootstrap.py "Test message"
```

Pentru exemplul Electron (exemplul 08):
```bash
cd Module08/samples/08
npm run dev  # Development with hot reload
```

### Testarea aplicațiilor demonstrative

Exemplele Python nu au teste automate, dar pot fi validate prin rularea lor:
```bash
# Test basic chat functionality
python samples/01/chat_quickstart.py "Hello"

# Test with specific model
set MODEL=phi-4-mini
python samples/02/openai_sdk_client.py
```

Exemplul Electron dispune de infrastructură de testare:
```bash
cd Module08/samples/08
npm test           # Run unit tests
npm run test:e2e   # Run end-to-end tests
npm run lint       # Check code style
```

## Instrucțiuni de testare

### Validarea conținutului

Depozitul utilizează fluxuri de lucru automate pentru traducere. Nu este necesară testarea manuală a traducerilor.

**Validare manuală pentru modificările de conținut:**
1. Verificați randarea Markdown previzualizând fișierele `.md` fișierele
2. Verificați dacă toate linkurile indică spre destinații valide
3. Testați fragmentele de cod incluse în documentație
4. Verificați dacă imaginile se încarcă corect

### Testarea aplicațiilor demonstrative

**Module08/exemplele/08 (aplicația Electron) are teste cuprinzătoare:**
```bash
cd Module08/samples/08

# Run all tests
npm test

# Run unit tests only
npm test -- --testPathPattern=unit

# Run integration tests
npm run test:integration

# Run E2E tests
npm run test:e2e

# Check test coverage
npm test -- --coverage
```

**Exemplele Python trebuie testate manual:**
```bash
# Module08 samples
python samples/01/chat_quickstart.py "Test prompt"
python samples/04/chainlit_rag.py
python samples/09/multi_agent_system.py

# Workshop samples
cd Workshop/samples/session01
python chat_bootstrap.py "Test prompt"

# Use Workshop validation tools
cd Workshop/scripts
python validate_samples.py  # Validate syntax and imports
python test_samples.py      # Run smoke tests
```

## Ghid de stil pentru cod

### Conținut Markdown

- Utilizați o ierarhie consecventă a titlurilor (# pentru titlu, ## pentru secțiunile principale, ### pentru subsecțiuni)
- Includeți blocuri de cod cu specificatori de limbaj: ```python, ```bash, ```javascript
- Respectați formatarea existentă pentru tabele, liste și evidențieri
- Păstrați liniile ușor de citit (vizați ~80-100 de caractere, fără ca aceasta să fie o regulă strictă)
- Utilizați linkuri relative pentru referințele interne

### Stilul codului Python

- Respectați convențiile PEP 8
- Utilizați adnotări de tipuri atunci când este cazul
- Includeți docstring-uri pentru funcții și clase
- Utilizați nume de variabile descriptive
- Păstrați funcțiile concise și concentrate

### Stilul codului JavaScript/și Node.js

```bash
# Electron sample follows ESLint configuration
cd Module08/samples/08
npm run lint        # Check for style issues
npm run lint:fix    # Auto-fix style issues
npm run format      # Format with Prettier
```

**Convenții-cheie:**
- Configurația ESLint este furnizată în exemplul 08
- Prettier pentru formatarea codului
- Utilizați sintaxa modernă ES6+
- Respectați tiparele existente în baza de cod

## Ghid pentru solicitările de modificare

### Fluxul de contribuție

1. **Creați un fork al depozitului** și creați o ramură nouă pornind de la `main`
2. **Efectuați modificările** respectând ghidul de stil pentru cod
3. **Testați temeinic** folosind instrucțiunile de testare de mai sus
4. **Creați commit-uri cu mesaje clare** respectând formatul Conventional Commits
5. **Încărcați modificările în fork-ul dvs.** și creați o solicitare de modificare
6. **Răspundeți la feedback** primit de la responsabilii cu întreținerea în timpul revizuirii

### Convenția de denumire a ramurilor

- `feature/<module>-<description>` - Pentru funcționalități sau conținut nou
- `fix/<module>-<description>` - Pentru remedieri de erori
- `docs/<description>` - Pentru îmbunătățiri ale documentației
- `refactor/<description>` - Pentru refactorizarea codului

### Formatul mesajelor de commit

Respectați formatul [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(<scope>): <description>

[optional body]

[optional footer]
```

**Exemple:**
```
feat(Module08): add intent-based routing notebook
docs(AGENTS): update Foundry Local setup instructions
fix(samples/08): resolve Electron build issue
```

### Formatul titlului
```
[ModuleXX] Brief description of change
```
sau
```
[Module08/samples/XX] Description for sample changes
```

### Codul de conduită

Toți contribuitorii trebuie să respecte [Codul de conduită Microsoft Open Source](https://opensource.microsoft.com/codeofconduct/). Vă rugăm să consultați [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) înainte de a contribui.

### Înainte de trimitere

**Pentru modificări de conținut:**
- Previzualizați toate fișierele Markdown modificate
- Verificați dacă linkurile și imaginile funcționează
- Verificați dacă există greșeli de scriere și erori gramaticale

**Pentru modificări ale codului din exemple (Module08/exemplele/08):**
```bash
npm run lint
npm test
```

**Pentru modificări ale exemplelor Python:**
- Testați dacă exemplul rulează cu succes
- Verificați dacă tratarea erorilor funcționează
- Verificați compatibilitatea cu Foundry Local

### Procesul de revizuire

- Modificările conținutului educațional sunt revizuite pentru acuratețe și claritate
- Exemplele de cod sunt testate din punctul de vedere al funcționalității
- Actualizările traducerilor sunt gestionate automat de GitHub Actions

## Sistemul de traducere

**IMPORTANT:** Acest depozit utilizează traducerea automată prin GitHub Actions.

- Traducerile se află în directorul `/translations/` director (peste 50 de limbi)
- Automatizate prin fluxul de lucru `co-op-translator.yml` fluxul de lucru
- **NU editați manual fișierele de traducere** - acestea vor fi suprascrise
- Editați numai fișierele sursă în limba engleză din rădăcină și din directoarele modulelor
- Traducerile sunt generate automat la trimiterea modificărilor către ramura `main` ramură

## Integrarea Foundry Local

Majoritatea exemplelor Module08 necesită ca Microsoft Foundry Local să ruleze.

### Instalare și configurare

**Instalați Foundry Local:**
```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Instalați Python SDK:**
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### Pornirea Foundry Local
```bash
# Start the runtime and run a small model from the current catalog
foundry run qwen3-0.6b

# Check service status
foundry server status

# List available models
foundry model list
```

### Utilizarea SDK-ului (Python)
```python
from foundry_local_sdk import (
    ChatSession,
    Configuration,
    FoundryLocalManager,
    MessageItem,
    Request,
    TextItem,
)

FoundryLocalManager.initialize(Configuration(app_name="EdgeAIForBeginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen3-0.6b")
if model is None:
    raise RuntimeError("The qwen3-0.6b alias is not available in this catalog.")
model.download()
model.load()

with ChatSession(model) as session:
    with Request().add_item(MessageItem.user("Hello!")) as request:
        with session.process_request(request) as response:
            for item in response:
                if isinstance(item, TextItem):
                    print(item.text)

model.unload()
manager.close()
```

### Verificarea Foundry Local
```bash
# Service status and endpoint
foundry server status

# List loaded models (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models

# Note: Port is displayed when running 'foundry server status'
```

### Variabile de mediu pentru exemple

Majoritatea exemplelor utilizează aceste variabile de mediu:
```bash
# Foundry Local configuration
# Model alias used by the local samples
set MODEL=qwen3-0.6b
# The in-process SDK does not require an API key. HTTP samples may use a
# placeholder key when they explicitly start the optional local web service.
set API_KEY=none

# Optional HTTP endpoint (only for samples using the web service).
# Replace PORT with the port reported by the running service.
set BASE_URL=http://localhost:PORT

# Microsoft Foundry project clients use this endpoint with Microsoft Entra ID.
set FOUNDRY_PROJECT_ENDPOINT=https://your-resource.services.ai.azure.com/api/projects/your-project

# OpenAI-compatible Microsoft Foundry endpoints accept a key or bearer token.
set AZURE_INFERENCE_CREDENTIAL=your-key-or-token
```

**Notă**: Foundry Local SDK 2.5.0 rulează inferența în proces în mod implicit. Exemplele care utilizează HTTP compatibil cu OpenAI trebuie să pornească explicit serviciul web opțional și să utilizeze URL-ul raportat de acesta. Aliasurile din catalog și variantele disponibile depind de hardware și se pot modifica în timp. Pachetul Python este clasificat ca Alpha; CLI-ul este Preview.

## Compilare și implementare

### Implementarea conținutului

Acest depozit este în principal documentație — nu este necesar niciun proces de compilare pentru conținut.

### Compilarea aplicațiilor demonstrative

**Aplicația Electron (Module08/exemplele/08):**
```bash
cd Module08/samples/08

# Development build
npm run dev

# Production build
npm run build

# Create Windows installer
npm run dist

# Create portable executable
npm run pack
```

**Exemple Python:**
Nu este necesar niciun proces de compilare — exemplele se rulează direct cu interpretul Python.

## Probleme frecvente și depanare

> **Sfat**: Consultați [problemele de pe GitHub](https://github.com/microsoft/edgeai-for-beginners/issues) pentru probleme cunoscute și soluții.

### Probleme critice (Blocante)

#### Foundry Local nu rulează
**Problemă:** Exemplele eșuează cu erori de conectare

**Soluție:**
```bash
# Check if service is running
foundry server status

# Start service with a model
foundry run qwen3-0.6b

# Or explicitly start service
foundry server start

# List loaded models
foundry model list

# Verify via REST API (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models
```

### Probleme frecvente (Moderate)

#### Probleme cu mediul virtual Python
**Problemă:** Erori de importare a modulelor

**Soluție:**
```bash
# Ensure virtual environment is activated
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

#### Probleme de compilare Electron
**Problemă:** Eșecuri la npm install sau la compilare

**Soluție:**
```bash
cd Module08/samples/08
# Clean install
npm run clean
rm -rf node_modules package-lock.json
npm install
```

### Probleme cu fluxul de lucru (Minore)

#### Conflicte în fluxul de traducere
**Problemă:** Solicitarea de modificare pentru traducere intră în conflict cu modificările dvs.

**Soluție:**
- Editați numai fișierele sursă în limba engleză
- Lăsați fluxul automat de traducere să gestioneze traducerile
- Dacă apar conflicte, îmbinați `main` în ramura dvs. după îmbinarea traducerilor

#### Eșecuri la descărcarea modelelor
**Problemă:** Foundry Local nu reușește să descarce modelele

**Soluție:**
```bash
# Check internet connectivity
# Clear model cache and retry
foundry cache remove <model-alias>
foundry run <model-alias>

# Check available disk space (models can be 2-16GB)
# Verify firewall settings allow downloads
```

## Resurse suplimentare

### Trasee de învățare
- **Traseu pentru începători:** Modulele 01-02 (7-9 ore)
- **Traseu intermediar:** Modulele 03-04 (9-11 ore)
- **Traseu avansat:** Modulele 05-07 (12-15 ore)
- **Traseu de expert:** Modulul 08 (8-10 ore)
- **Atelier practic:** Materialele atelierului (6-8 ore)

### Conținutul principal al modulelor
- **Module01:** Elemente fundamentale EdgeAI și studii de caz din lumea reală
- **Module02:** Modele lingvistice mici (SLM) familii și arhitecturi
- **Module03:** Strategii de implementare locală și în cloud
- **Module04:** Optimizarea modelelor cu mai multe cadre de lucru (Llama.cpp, Microsoft Olive, OpenVINO, Qualcomm QNN, Apple MLX)
- **Module05:** SLMOps - operațiuni în producție
- **Module06:** Agenți AI și apelarea funcțiilor
- **Module07:** Implementări specifice platformei
- **Module08:** Setul de instrumente Foundry Local cu 10 exemple cuprinzătoare

### Dependențe externe
- [Microsoft Foundry Local](https://github.com/microsoft/Foundry-Local) - Mediu de execuție pentru modele AI locale, cu API compatibil cu OpenAI
  - [Documentație](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
  - [SDK Python 2.5.0](https://github.com/microsoft/Foundry-Local/blob/releases/rel-2.5.0/sdk_v2/python/README.md)
  - [SDK JavaScript](https://github.com/microsoft/Foundry-Local/tree/main/sdk/javascript)
- [Llama.cpp](https://github.com/ggml-org/llama.cpp) - Cadru de optimizare
- [Microsoft Olive](https://microsoft.github.io/Olive/) - Set de instrumente pentru optimizarea modelelor
- [OpenVINO](https://docs.openvino.ai/) - Setul de instrumente de optimizare Intel

## Note specifice proiectului

### Aplicații exemplu pentru Module08

Depozitul include 10 aplicații exemplu cuprinzătoare:

1. **01-REST Chat Quickstart** - Integrare de bază cu SDK-ul OpenAI
2. **02-OpenAI SDK Integration** - Funcționalități avansate ale SDK-ului
3. **03-Model Discovery & Benchmarking** - Instrumente pentru compararea modelelor
4. **04-Chainlit RAG Application** - Generare augmentată prin regăsire
5. **05-Multi-Agent Orchestration** - Coordonare de bază a agenților
6. **06-Models-as-Tools Router** - Rutare inteligentă a modelelor
7. **07-Direct API Client** - Integrare API de nivel inferior
8. **08-Windows 11 Chat App** - Aplicație desktop nativă Electron
9. **09-Advanced Multi-Agent System** - Orchestrare complexă a agenților
10. **10-Foundry Tools Framework** - LangChain/integrare Semantic Kernel

### Aplicații exemplu pentru atelier

Atelierul include 6 sesiuni progresive, cu implementări practice:

1. **Sesiunea 01** - Inițializarea chatului cu integrare Foundry Local
2. **Sesiunea 02** - Pipeline RAG și evaluare cu RAGAS
3. **Sesiunea 03** - Evaluarea comparativă a modelelor open-source
4. **Sesiunea 04** - Compararea și selectarea modelelor
5. **Sesiunea 05** - Sisteme de orchestrare multi-agent
6. **Sesiunea 06** - Rutarea modelelor și gestionarea pipeline-urilor

Fiecare exemplu demonstrează diferite aspecte ale dezvoltării AI la marginea rețelei cu Foundry Local.

### Considerații privind performanța

- SLM-urile sunt optimizate pentru implementarea la marginea rețelei (2–16 GB RAM)
- Inferența locală oferă timpi de răspuns de 50–500 ms
- Tehnicile de cuantizare reduc dimensiunea cu 75%, păstrând 85% din performanță
- Capacități de conversație în timp real cu modele locale

### Securitate și confidențialitate

- Toată procesarea are loc local - nu se trimit date în cloud
- Potrivit pentru aplicații sensibile la confidențialitate (sănătate, finanțe)
- Îndeplinește cerințele privind suveranitatea datelor
- Foundry Local rulează integral pe hardware local

## Obțineți ajutor

### Documentație

- **README principal**: [README.md](README.md) - Prezentarea depozitului și trasee de învățare
- **Ghid de studiu**: [STUDY_GUIDE.md](STUDY_GUIDE.md) - Resurse de învățare și calendar
- **Asistență**: [SUPPORT.md](SUPPORT.md) - Cum să obțineți ajutor
- **Securitate**: [SECURITY.md](SECURITY.md) - Raportarea problemelor de securitate

### Asistență comunitară

- **Probleme GitHub**: [Raportați erori sau solicitați funcționalități](https://github.com/microsoft/edgeai-for-beginners/issues)
- **Discuții GitHub**: [Puneți întrebări și împărtășiți idei](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **Probleme Foundry Local**: [Probleme tehnice cu Foundry Local](https://github.com/microsoft/Foundry-Local/issues)

### Contact

- **Responsabili de mentenanță**: Consultați [CODEOWNERS](https://github.com/microsoft/edgeai-for-beginners/blob/main/.github/CODEOWNERS)
- **Probleme de securitate**: Urmați procedura de divulgare responsabilă din [SECURITY.md](SECURITY.md)
- **Asistență Microsoft**: Pentru asistență pentru companii, contactați serviciul de relații cu clienții Microsoft

### Resurse suplimentare

- **Microsoft Learn**: [Trasee de învățare despre AI și învățarea automată](https://learn.microsoft.com/training/browse/?products=ai-services)
- **Documentație Foundry Local**: [Documentația oficială](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
- **Exemple ale comunității**: Consultați [Discuții GitHub](https://github.com/microsoft/edgeai-for-beginners/discussions) pentru contribuții din partea comunității

---

**Acesta este un depozit educațional axat pe predarea dezvoltării AI la marginea rețelei. Principalul mod de a contribui este îmbunătățirea conținutului educațional și adăugarea/și îmbunătățirea aplicațiilor exemplu care demonstrează concepte AI la marginea rețelei.**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->