# AGENTS.md

> **„EdgeAI for Beginners“ kūrėjų vadovas**
> 
> Šiame dokumente pateikiama išsami informacija kūrėjams, DI agentams ir prie šios saugyklos prisidedantiems asmenims. Jame aptariamas parengimas, kūrimo darbo eiga, testavimas ir geriausia praktika.
> 
> **Paskutinį kartą atnaujinta**: 2026 m. gruodžio 12 d. | **Dokumento versija**: 3.1

## Turinys

- [Projekto apžvalga](#project-overview)
- [Saugyklos struktūra](#repository-structure)
- [Būtinosios sąlygos](#prerequisites)
- [Parengimo komandos](#setup-commands)
- [Kūrimo darbo eiga](#development-workflow)
- [Testavimo instrukcijos](#testing-instructions)
- [Kodo stiliaus gairės](#code-style-guidelines)
- [Pull Request gairės](#pull-request-guidelines)
- [Vertimo sistema](#translation-system)
- [Foundry Local integravimas](#foundry-local-integration)
- [Kūrimas ir diegimas](#build-and-deployment)
- [Dažniausios problemos ir jų sprendimas](#common-issues-and-troubleshooting)
- [Papildomi ištekliai](#additional-resources)
- [Konkretaus projekto pastabos](#project-specific-notes)
- [Kur kreiptis pagalbos](#getting-help)

## Projekto apžvalga

„EdgeAI for Beginners“ – išsami mokomoji saugykla, kurioje mokoma kurti „Edge AI“ sprendimus naudojant mažus kalbos modelius (SLM). Kurse aptariami „EdgeAI“ pagrindai, modelių diegimas, optimizavimo metodai ir paruošti naudoti sprendimai, kuriuose naudojamas „Microsoft Foundry Local“ ir įvairios DI sistemos.

**Pagrindinės technologijos:**
- Python 3.8+ bendriesiems pavyzdžiams; Python 3.11+ Foundry Local SDK pavyzdžiams
- .NET C# (DI/ML pavyzdžiai)
- JavaScript/Node.js su Electron (darbalaukio programoms)
- Microsoft Foundry Local SDK
- Microsoft Windows ML 
- VSCode AI Toolkit
- OpenAI SDK
- DI sistemos: LangChain, Semantic Kernel, Chainlit
- Modelių optimizavimas: Llama.cpp, Microsoft Olive, OpenVINO, Apple MLX

**Saugyklos tipas:** Mokomojo turinio saugykla su 8 moduliais ir 10 išsamių pavyzdinių programų

**Architektūra:** Kelių modulių mokymosi kelias su praktiniais pavyzdžiais, demonstruojančiais „Edge AI“ diegimo šablonus

## Saugyklos struktūra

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

## Būtinosios sąlygos

### Būtini įrankiai

- **Python 3.11+** – Foundry Local SDK 2.5.0 pavyzdžiams; kiti pavyzdžiai gali turėti savų reikalavimų
- **Node.js 16+** – Electron pavyzdinei programai
- **Git** – Versijų kontrolei
- **Microsoft Foundry Local** – DI modeliams paleisti vietoje

### Rekomenduojami įrankiai

- **Visual Studio Code** – Su Python, Jupyter ir Pylance plėtiniais
- **Windows Terminal** – Patogesniam darbui komandinėje eilutėje (Windows naudotojams)
- **Docker** – Kūrimo aplinkai konteineriuose (pasirinktinai)

### Sistemos reikalavimai

- **RAM**: Mažiausiai 8 GB, kelių modelių scenarijams rekomenduojama 16 GB ar daugiau
- **Saugykla**: 10 GB ar daugiau laisvos vietos modeliams ir priklausomybėms
- **OS**: Windows 10/11, macOS 11+ arba Linux (Ubuntu 20.04+)
- **Aparatinė įranga**: CPU su AVX2 palaikymu; GPU (CUDA, Qualcomm NPU) pasirenkama, bet rekomenduojama

### Reikalingos žinios

- Pagrindinės Python programavimo žinios
- Darbas su komandinės eilutės sąsajomis
- DI/ML sąvokų supratimas (pavyzdžiams kurti)
- Darbo su Git eiga ir pull request procesai

## Parengimo komandos

### Saugyklos parengimas

```bash
# Clone the repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners

# No build step required - this is primarily an educational content repository
```

### Python pavyzdžių parengimas (Module08 ir Workshop pavyzdžiai)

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

### Node.js pavyzdžių parengimas (08 pavyzdys – Windows pokalbių programa)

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

### Foundry Local parengimas

Pavyzdžiams paleisti būtina turėti Foundry Local. Atsisiųskite ir įdiekite jį iš oficialios saugyklos:

**Diegimas:**
- **Windows**: `winget install Microsoft.FoundryLocal`
- **macOS**: `brew tap microsoft/foundrylocal && brew install foundrylocal`
- **Rankiniu būdu**: Atsisiųskite iš [leidimų puslapio](https://github.com/microsoft/Foundry-Local/releases)

**Greita pradžia:**
```bash
# Run a small model in the current Foundry Local catalog
foundry run qwen3-0.6b

# List available models
foundry model list

# Check service status
foundry server status
```

**Pastaba**: Foundry Local automatiškai parenka geriausiai jūsų aparatinei įrangai tinkantį modelio variantą (CUDA GPU, Qualcomm NPU arba CPU).

### GA būsena ir API gairės

- „Microsoft“ paskelbė, kad Foundry Local tapo visuotinai prieinamas, tačiau nereikėtų manyti, kad kiekvieno SDK ar įrankio gyvavimo ciklas toks pat. 2026-12-13 duomenimis, naujausias Python paketas `foundry-local-sdk` 2.5.0, PyPI klasifikuojamas kaip „Alpha“; ankstesnis 1.2.4 paketas taip pat klasifikuojamas kaip „Alpha“. Šiuose pavyzdžiuose naudokite prisegtą 2.5.0 paketą, tačiau Python API laikykite „Alpha“, kol oficialiuose paketo metaduomenyse nebus nurodyta GA laida.
- Foundry Local CLI „Microsoft Learn“ nurodyta kaip „Preview“. Naujausias CLI leidimas yra `cli-preview-0.14.0`; CLI instrukcijas apibūdinkite kaip „Preview“, o ne GA.
- Kurso Azure debesijos pavyzdžiuose naudojama visuotinai prieinama „Microsoft Foundry Models v1“ su OpenAI suderinama API. Nustatykite bazinį URL į `<resource-endpoint>/openai/v1/`; nepridėkite datos `api-version` parametro. Šiuo metu kurse nenaudojamas `azure-ai-projects`, todėl nepridėkite jo kaip nenaudojamos priklausomybės.
- Kurso aplinkose naudojamas minimalus Python OpenAI klientas yra `3.68.0`. Šį minimalios versijos reikalavimą suderinkite visuose requirements failuose ir bloknotų diegimo langeliuose.

Oficialūs būsenos šaltiniai:

- [Foundry Local GA pranešimas](https://devblogs.microsoft.com/foundry/foundry-local-ga/)
- [Foundry Local Python SDK PyPI svetainėje](https://pypi.org/project/foundry-local-sdk/)
- [Foundry Local CLI nuoroda](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
- [Microsoft Foundry Models v1 API gyvavimo ciklas](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [OpenAI Python SDK PyPI svetainėje](https://pypi.org/project/openai/)

## Kūrimo darbo eiga

### Turinio kūrimas

Šioje saugykloje daugiausia pateikiamas **mokomasis Markdown turinys**. Atlikdami pakeitimus:

1. Redaguokite `.md` failus atitinkamuose modulių kataloguose
2. Laikykitės esamo formatavimo šablonų
3. Įsitikinkite, kad kodo pavyzdžiai tikslūs ir patikrinti
4. Jei reikia, atnaujinkite atitinkamą išverstą turinį (arba leiskite tai atlikti automatizavimui)

### Pavyzdinių programų kūrimas

Module08 Python pavyzdžiams (01–07 ir 09–10 pavyzdžiai):
```bash
cd Module08
python samples/01/chat_quickstart.py "Test message"
```

Workshop Python pavyzdžiams:
```bash
cd Workshop/samples/session01
python chat_bootstrap.py "Test message"
```

Electron pavyzdžiui (08 pavyzdys):
```bash
cd Module08/samples/08
npm run dev  # Development with hot reload
```

### Pavyzdinių programų testavimas

Python pavyzdžiai neturi automatinių testų, tačiau juos galima patikrinti paleidus:
```bash
# Test basic chat functionality
python samples/01/chat_quickstart.py "Hello"

# Test with specific model
set MODEL=phi-4-mini
python samples/02/openai_sdk_client.py
```

Electron pavyzdyje yra testavimo infrastruktūra:
```bash
cd Module08/samples/08
npm test           # Run unit tests
npm run test:e2e   # Run end-to-end tests
npm run lint       # Check code style
```

## Testavimo instrukcijos

### Turinio tikrinimas

Saugykloje naudojamos automatinės vertimo darbo eigos. Vertimų rankiniu būdu testuoti nereikia.

**Rankinis turinio pakeitimų tikrinimas:**
1. Peržiūrėkite Markdown atvaizdavimą, peržiūros lange atverdami `.md` failus
2. Patikrinkite, ar visos nuorodos veda į galiojančius adresus
3. Išbandykite dokumentacijoje esančius kodo fragmentus
4. Patikrinkite, ar vaizdai tinkamai įkeliami

### Pavyzdinių programų testavimas

**Module08/pavyzdžiai/08 (Electron programa) yra išsamiai ištestuota:**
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

**Python pavyzdžius reikia išbandyti rankiniu būdu:**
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

## Kodo stiliaus gairės

### Markdown turinys

- Naudokite nuoseklią antraščių hierarchiją (# pavadinimui ## pagrindinėms sekcijoms ### poskyrėms)
- Kodo blokuose nurodykite kalbą: ```python, ```bash, ```javascript
- Lentelių, sąrašų ir paryškinimo formatavimą derinkite prie esamo
- Pasirūpinkite, kad eilutes būtų lengva skaityti (siekite ~80–100 simbolių, bet tai nėra griežtas reikalavimas)
- Vidinėms nuorodoms naudokite santykinius kelius

### Python kodo stilius

- Laikykitės PEP 8 konvencijų
- Kur tinka, naudokite tipų anotacijas
- Funkcijoms ir klasėms pridėkite dokumentacijos eilutes
- Naudokite prasmingus kintamųjų pavadinimus
- Rašykite konkrečias ir glaustas funkcijas

### JavaScript/Node.js kodo stilius

```bash
# Electron sample follows ESLint configuration
cd Module08/samples/08
npm run lint        # Check for style issues
npm run lint:fix    # Auto-fix style issues
npm run format      # Format with Prettier
```

**Pagrindinės konvencijos:**
- 08 pavyzdyje pateikta ESLint konfigūracija
- Kodo formatavimui naudokite Prettier
- Naudokite šiuolaikinę ES6+ sintaksę
- Laikykitės esamų kodų bazės šablonų

## Pull Request gairės

### Prisidėjimo prie projekto eiga

1. **Sukurkite saugyklos šakutę** ir iš jos sukurkite naują šaką `main`
2. **Atlikite pakeitimus** laikydamiesi kodo stiliaus gairių
3. **Kruopščiai išbandykite** vadovaudamiesi pirmiau pateiktomis testavimo instrukcijomis
4. **Atlikite įskaitomais pranešimais pažymėtus įrašus** laikydamiesi „Conventional Commits“ formato
5. **Nusiųskite pakeitimus į savo šakutę** ir sukurkite pull request
6. **Atsakykite į pastabas** kurias peržiūros metu pateikia prižiūrėtojai

### Šakų pavadinimų konvencija

- `feature/<module>-<description>` – Naujoms funkcijoms ar turiniui
- `fix/<module>-<description>` – Klaidų taisymams
- `docs/<description>` – Dokumentacijos patobulinimams
- `refactor/<description>` – Kodo pertvarkymui

### Įrašo pranešimo formatas

Laikykitės [„Conventional Commits“](https://www.conventionalcommits.org/):

```
<type>(<scope>): <description>

[optional body]

[optional footer]
```

**Pavyzdžiai:**
```
feat(Module08): add intent-based routing notebook
docs(AGENTS): update Foundry Local setup instructions
fix(samples/08): resolve Electron build issue
```

### Pavadinimo formatas
```
[ModuleXX] Brief description of change
```
arba
```
[Module08/samples/XX] Description for sample changes
```

### Elgesio kodeksas

Visi prisidedantys asmenys privalo laikytis [„Microsoft“ atvirojo kodo elgesio kodekso](https://opensource.microsoft.com/codeofconduct/). Prieš prisidėdami peržiūrėkite [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) .

### Prieš pateikdami

**Turinio pakeitimams:**
- Peržiūrėkite visus pakeistus Markdown failus
- Patikrinkite, ar nuorodos ir vaizdai veikia
- Patikrinkite, ar nėra rašybos ir gramatikos klaidų

**Pavyzdinio kodo pakeitimams (Module08/pavyzdžiai/08):**
```bash
npm run lint
npm test
```

**Python pavyzdžių pakeitimams:**
- Patikrinkite, ar pavyzdys sėkmingai paleidžiamas
- Patikrinkite, ar tinkamai veikia klaidų apdorojimas
- Patikrinkite suderinamumą su Foundry Local

### Peržiūros procesas

- Mokomojo turinio pakeitimai peržiūrimi siekiant patikrinti jų tikslumą ir aiškumą
- Tikrinama, ar kodo pavyzdžiai veikia
- Vertimų naujinimus automatiškai tvarko GitHub Actions

## Vertimo sistema

**SVARBU:** Šioje saugykloje vertimas automatizuotas naudojant GitHub Actions.

- Vertimai pateikiami kataloge `/translations/` katalogas (daugiau nei 50 kalbų)
- Automatizuoja `co-op-translator.yml` darbo eiga
- **NEGALIMA rankiniu būdu redaguoti vertimo failų** – jie bus perrašyti
- Redaguokite tik angliškus šaltinio failus šakniniame kataloge ir modulių kataloguose
- Vertimai automatiškai sugeneruojami išsiunčiant pakeitimus į `main` šaką

## Foundry Local integravimas

Daugumai Module08 pavyzdžių reikia veikiančio Microsoft Foundry Local.

### Diegimas ir parengimas

**Įdiekite Foundry Local:**
```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Įdiekite Python SDK:**
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### Foundry Local paleidimas
```bash
# Start the runtime and run a small model from the current catalog
foundry run qwen3-0.6b

# Check service status
foundry server status

# List available models
foundry model list
```

### SDK naudojimas (Python)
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

### Foundry Local tikrinimas
```bash
# Service status and endpoint
foundry server status

# List loaded models (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models

# Note: Port is displayed when running 'foundry server status'
```

### Pavyzdžių aplinkos kintamieji

Daugumoje pavyzdžių naudojami šie aplinkos kintamieji:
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

**Pastaba**: Foundry Local SDK 2.5.0 pagal numatytuosius nustatymus išvadas vykdo tame pačiame procese. Pavyzdžiuose, kuriuose naudojamas su OpenAI suderinamas HTTP, reikia aiškiai paleisti pasirenkamą žiniatinklio paslaugą ir naudoti jos nurodytą URL. Katalogo pseudonimai ir galimi variantai priklauso nuo aparatinės įrangos ir laikui bėgant gali keistis. Python paketas klasifikuojamas kaip „Alpha“, o CLI – kaip „Preview“.

## Kūrimas ir diegimas

### Turinio diegimas

Šioje saugykloje daugiausia pateikiama dokumentacija, todėl turinio kūrimo procesas nereikalingas.

### Pavyzdinių programų kūrimas

**Electron programa (Module08/pavyzdžiai/08):**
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

**Python pavyzdžiai:**
Kūrimo procesas nereikalingas – pavyzdžiai tiesiogiai paleidžiami Python interpretatoriumi.

## Dažniausios problemos ir jų sprendimas

> **Patarimas**: Peržiūrėkite [GitHub problemas](https://github.com/microsoft/edgeai-for-beginners/issues) ir sužinokite apie žinomas problemas bei jų sprendimus.

### Kritinės problemos (Blokuojanti)

#### Neveikia Foundry Local
**Problema:** Pavyzdžiai nepaleidžiami dėl ryšio klaidų

**Sprendimas:**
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

### Dažnos problemos (Vidutinio svarbumo)

#### Python virtualiosios aplinkos problemos
**Problema:** Modulių importavimo klaidos

**Sprendimas:**
```bash
# Ensure virtual environment is activated
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

#### Electron kūrimo problemos
**Problema:** npm install arba kūrimo nesėkmės

**Sprendimas:**
```bash
cd Module08/samples/08
# Clean install
npm run clean
rm -rf node_modules package-lock.json
npm install
```

### Darbo eigos problemos (Nedidelė)

#### Vertimo darbo eigos konfliktai
**Problema:** Vertimo PR konfliktuoja su jūsų pakeitimais

**Sprendimas:**
- Redaguokite tik angliškus šaltinio failus
- Leiskite automatinio vertimo darbo eigai tvarkyti vertimus
- Jei kyla konfliktų, po vertimų sujungimo įtraukite `main` į savo šaką

#### Nepavyksta atsisiųsti modelių
**Problema:** Foundry Local nepavyksta atsisiųsti modelių

**Sprendimas:**
```bash
# Check internet connectivity
# Clear model cache and retry
foundry cache remove <model-alias>
foundry run <model-alias>

# Check available disk space (models can be 2-16GB)
# Verify firewall settings allow downloads
```

## Papildomi ištekliai

### Mokymosi keliai
- **Pradedančiųjų kelias:** 01–02 moduliai (7–9 valandos)
- **Pažengusiųjų kelias:** 03–04 moduliai (9–11 valandų)
- **Aukštesnio lygio kelias:** 05–07 moduliai (12–15 valandų)
- **Ekspertų kelias:** 08 modulis (8–10 valandų)
- **Praktinės dirbtuvės:** Workshop medžiaga (6–8 valandos)

### Pagrindinis modulių turinys
- **Module01:** „EdgeAI“ pagrindai ir realių atvejų analizė
- **Module02:** Mažų kalbos modelių (SLM) šeimos ir architektūros
- **Module03:** Vietinio ir debesijos diegimo strategijos
- **Module04:** Modelių optimizavimas naudojant kelias sistemas (Llama.cpp, Microsoft Olive, OpenVINO, Qualcomm QNN, Apple MLX)
- **Module05:** SLMOps – produkcinės operacijos
- **Module06:** DI agentai ir funkcijų iškvietimas
- **Module07:** Platformoms skirtos realizacijos
- **Module08:** Foundry Local įrankių rinkinys su 10 išsamių pavyzdžių

### Išorinės priklausomybės
- [Microsoft Foundry Local](https://github.com/microsoft/Foundry-Local) – vietinė DI modelių vykdymo aplinka su OpenAI suderinama API
  - [Dokumentacija](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
  - [Python SDK 2.5.0](https://github.com/microsoft/Foundry-Local/blob/releases/rel-2.5.0/sdk_v2/python/README.md)
  - [JavaScript SDK](https://github.com/microsoft/Foundry-Local/tree/main/sdk/javascript)
- [Llama.cpp](https://github.com/ggml-org/llama.cpp) – optimizavimo sistema
- [Microsoft Olive](https://microsoft.github.io/Olive/) – modelių optimizavimo įrankių rinkinys
- [OpenVINO](https://docs.openvino.ai/) – „Intel“ optimizavimo įrankių rinkinys

## Su projektu susijusios pastabos

### Module08 pavyzdinės programos

Saugykloje yra 10 išsamių pavyzdinių programų:

1. **01-REST Chat Quickstart** – pagrindinė integracija su OpenAI SDK
2. **02-OpenAI SDK Integration** – išplėstinės SDK funkcijos
3. **03-Model Discovery & Benchmarking** – modelių palyginimo įrankiai
4. **04-Chainlit RAG Application** – papildytas generavimas pagal paieškos rezultatus
5. **05-Multi-Agent Orchestration** – pagrindinis agentų koordinavimas
6. **06-Models-as-Tools Router** – išmanusis modelių parinkimas
7. **07-Direct API Client** – žemo lygio API integracija
8. **08-Windows 11 Chat App** – savoji „Electron“ darbalaukio programa
9. **09-Advanced Multi-Agent System** – sudėtingas agentų orkestravimas
10. **10-Foundry Tools Framework** – LangChain/Semantic Kernel integracija

### Praktinių užsiėmimų pavyzdinės programos

Praktinių užsiėmimų programą sudaro 6 nuoseklūs užsiėmimai su praktinėmis realizacijomis:

1. **01 užsiėmimas** – pokalbio aplinkos parengimas integruojant Foundry Local
2. **02 užsiėmimas** – RAG konvejeris ir vertinimas naudojant RAGAS
3. **03 užsiėmimas** – atvirojo kodo modelių lyginamoji analizė
4. **04 užsiėmimas** – modelių palyginimas ir pasirinkimas
5. **05 užsiėmimas** – kelių agentų orkestravimo sistemos
6. **06 užsiėmimas** – modelių parinkimas ir konvejerių valdymas

Kiekvienas pavyzdys parodo skirtingus kraštinio DI kūrimo aspektus naudojant Foundry Local.

### Našumo aspektai

- Mažieji kalbos modeliai (SLM) optimizuoti diegti kraštiniuose įrenginiuose (2–16 GB RAM)
- Vietinė išvada pateikia atsakymus per 50–500 ms
- Kvantavimo metodai leidžia sumažinti dydį 75 %, išlaikant 85 % našumo
- Vietiniai modeliai leidžia vykdyti pokalbius realiuoju laiku

### Saugumas ir privatumas

- Visas apdorojimas vyksta vietoje – duomenys į debesiją nesiunčiami
- Tinka privatumo požiūriu jautrioms programoms (sveikatos priežiūra, finansai)
- Atitinka duomenų suvereniteto reikalavimus
- Foundry Local veikia tik vietinėje aparatinėje įrangoje

## Kur gauti pagalbos

### Dokumentacija

- **Pagrindinis README**: [README.md](README.md) – saugyklos apžvalga ir mokymosi keliai
- **Mokymosi vadovas**: [STUDY_GUIDE.md](STUDY_GUIDE.md) – mokymosi ištekliai ir tvarkaraštis
- **Pagalba**: [SUPPORT.md](SUPPORT.md) – kaip gauti pagalbos
- **Saugumas**: [SECURITY.md](SECURITY.md) – pranešimas apie saugumo problemas

### Bendruomenės pagalba

- **GitHub problemos**: [Praneškite apie klaidas arba paprašykite naujų funkcijų](https://github.com/microsoft/edgeai-for-beginners/issues)
- **GitHub diskusijos**: [Užduokite klausimų ir dalykitės idėjomis](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **Foundry Local problemos**: [Techninės Foundry Local problemos](https://github.com/microsoft/Foundry-Local/issues)

### Kontaktai

- **Prižiūrėtojai**: Žr. [CODEOWNERS](https://github.com/microsoft/edgeai-for-beginners/blob/main/.github/CODEOWNERS)
- **Saugumo problemos**: Laikykitės atsakingo atskleidimo principų, nurodytų faile [SECURITY.md](SECURITY.md)
- **„Microsoft“ palaikymas**: Dėl įmonėms skirtos pagalbos kreipkitės į „Microsoft“ klientų aptarnavimo tarnybą

### Papildomi ištekliai

- **Microsoft Learn**: [DI ir mašininio mokymosi mokymosi keliai](https://learn.microsoft.com/training/browse/?products=ai-services)
- **Foundry Local dokumentacija**: [Oficiali dokumentacija](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
- **Bendruomenės pavyzdžiai**: Žr. [GitHub diskusijas](https://github.com/microsoft/edgeai-for-beginners/discussions) – bendruomenės indėlio pavyzdžius

---

**Tai mokomoji saugykla, skirta mokyti kurti kraštinio DI sprendimus. Pagrindinis indėlio būdas – tobulinti mokomąjį turinį ir papildyti/tobulinti pavyzdines programas, kuriose demonstruojamos kraštinio DI koncepcijos.**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->