# AGENTS.md

> **Mwongozo wa Wasanidi Programu wa Kuchangia katika EdgeAI for Beginners**
> 
> Hati hii inatoa maelezo ya kina kwa wasanidi programu, mawakala wa AI na wachangiaji wanaofanya kazi na hazina hii. Inashughulikia usanidi, mtiririko wa kazi ya uendelezaji, majaribio na mbinu bora.
> 
> **Ilisasishwa Mwisho**: Desemba 12, 2026 | **Toleo la Hati**: 3.1

## Yaliyomo

- [Muhtasari wa Mradi](#project-overview)
- [Muundo wa Hazina](#repository-structure)
- [Mahitaji ya Awali](#prerequisites)
- [Amri za Usanidi](#setup-commands)
- [Mtiririko wa Kazi ya Uendelezaji](#development-workflow)
- [Maelekezo ya Majaribio](#testing-instructions)
- [Mwongozo wa Mtindo wa Msimbo](#code-style-guidelines)
- [Mwongozo wa Maombi ya Kuvuta](#pull-request-guidelines)
- [Mfumo wa Tafsiri](#translation-system)
- [Muunganisho wa Foundry Local](#foundry-local-integration)
- [Ujenzi na Utoaji](#build-and-deployment)
- [Matatizo ya Kawaida na Utatuzi](#common-issues-and-troubleshooting)
- [Nyenzo za Ziada](#additional-resources)
- [Maelezo Mahususi ya Mradi](#project-specific-notes)
- [Pata Usaidizi](#getting-help)

## Muhtasari wa Mradi

EdgeAI for Beginners ni hazina pana ya kielimu inayofundisha uendelezaji wa Edge AI kwa kutumia Miundo Midogo ya Lugha (SLMs). Kozi hii inashughulikia misingi ya EdgeAI, usambazaji wa modeli, mbinu za uboreshaji na utekelezaji ulio tayari kwa uzalishaji kwa kutumia Microsoft Foundry Local na mifumo mbalimbali ya AI.

**Teknolojia Muhimu:**
- Python 3.8+ kwa mifano ya jumla; Python 3.11+ kwa mifano ya Foundry Local SDK
- .NET C# (AI/Mifano ya ML)
- JavaScript/Node.js yenye Electron (kwa programu za kompyuta za mezani)
- Microsoft Foundry Local SDK
- Microsoft Windows ML 
- VSCode AI Toolkit
- OpenAI SDK
- Mifumo ya AI: LangChain, Semantic Kernel, Chainlit
- Uboreshaji wa Modeli: Llama.cpp, Microsoft Olive, OpenVINO, Apple MLX

**Aina ya Hazina:** Hazina ya maudhui ya kielimu yenye moduli 8 na programu 10 za mfano za kina

**Usanifu:** Njia ya kujifunza yenye moduli nyingi na mifano ya vitendo inayoonyesha mifumo ya usambazaji wa AI kwenye vifaa vya pembeni

## Muundo wa Hazina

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

## Mahitaji ya Awali

### Zana Zinazohitajika

- **Python 3.11+** - Kwa mifano ya Foundry Local SDK 2.5.0; mifano mingine inaweza kuwa na mahitaji yake
- **Node.js 16+** - Kwa programu ya mfano ya Electron
- **Git** - Kwa udhibiti wa matoleo
- **Microsoft Foundry Local** - Kwa kuendesha modeli za AI ndani ya kifaa

### Zana Zinazopendekezwa

- **Visual Studio Code** - Pamoja na viendelezi vya Python, Jupyter na Pylance
- **Windows Terminal** - Kwa matumizi bora zaidi ya mstari wa amri (Watumiaji wa Windows)
- **Docker** - Kwa uendelezaji unaotumia kontena (si lazima)

### Mahitaji ya Mfumo

- **RAM**: Kima cha chini ni 8GB; 16GB+ inapendekezwa kwa hali zinazotumia modeli nyingi
- **Hifadhi**: Nafasi ya ziada ya 10GB+ kwa modeli na vitegemezi
- **Mfumo wa Uendeshaji**: Windows 10/11, macOS 11+ au Linux (Ubuntu 20.04+)
- **Vifaa**: CPU yenye usaidizi wa AVX2; GPU (CUDA, Qualcomm NPU) si lazima lakini inapendekezwa

### Maarifa ya Awali Yanayohitajika

- Uelewa wa msingi wa upangaji programu kwa Python
- Uzoefu wa kutumia violesura vya mstari wa amri
- Uelewa wa dhana za AI/ML (kwa uendelezaji wa mifano)
- Mtiririko wa kazi wa Git na taratibu za maombi ya kuvuta

## Amri za Usanidi

### Usanidi wa Hazina

```bash
# Clone the repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners

# No build step required - this is primarily an educational content repository
```

### Usanidi wa Mifano ya Python (Mifano ya Module08 na Workshop)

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

### Usanidi wa Mifano ya Node.js (Mfano wa 08 - Programu ya Gumzo ya Windows)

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

### Usanidi wa Foundry Local

Foundry Local inahitajika ili kuendesha mifano. Pakua na usakinishe kutoka kwenye hazina rasmi:

**Usakinishaji:**
- **Windows**: `winget install Microsoft.FoundryLocal`
- **macOS**: `brew tap microsoft/foundrylocal && brew install foundrylocal`
- **Kwa Mkono**: Pakua kutoka [ukurasa wa matoleo](https://github.com/microsoft/Foundry-Local/releases)

**Anza Haraka:**
```bash
# Run a small model in the current Foundry Local catalog
foundry run qwen3-0.6b

# List available models
foundry model list

# Check service status
foundry server status
```

**Kumbuka**: Foundry Local huchagua kiotomatiki toleo bora zaidi la modeli kwa maunzi yako (CUDA GPU, Qualcomm NPU au CPU).

### Hali ya Upatikanaji wa Jumla na Mwongozo wa API

- Microsoft ilitangaza kuwa Foundry Local imefikia upatikanaji wa jumla, lakini usidhani kuwa kila SDK au zana ina mzunguko sawa wa maisha. Kufikia 2026-12-13, kifurushi cha hivi karibuni cha Python, `foundry-local-sdk` 2.5.0, kimeainishwa kama Alpha kwenye PyPI; kifurushi cha awali cha 1.2.4 pia kimeainishwa kama Alpha. Tumia kifurushi cha 2.5.0 kilichobandikwa kwa mifano hii, lakini eleza API yake ya Python kuwa Alpha hadi metadata rasmi ya kifurushi itambue toleo la GA.
- CLI ya Foundry Local iko katika hatua ya Preview kwenye Microsoft Learn. Toleo la hivi karibuni la CLI ni `cli-preview-0.14.0`; eleza maelekezo ya CLI kuwa Preview, si GA.
- Mifano ya wingu ya Azure ya kozi hii hutumia API ya Microsoft Foundry Models v1 inayooana na OpenAI na inayopatikana kwa jumla. Weka URL ya msingi kuwa `<resource-endpoint>/openai/v1/`; usiongeze kigezo cha tarehe `api-version` Kozi hii haitumii kwa sasa `azure-ai-projects`, kwa hiyo usiongeze kama kitegemezi kisichotumika.
- Kiwango cha chini cha mteja wa Python OpenAI katika mazingira ya kozi ni `3.68.0`. Dumisha kiwango hicho cha chini kikiwa sawa katika faili za requirements na visanduku vya usakinishaji vya notebook.

Marejeleo rasmi ya hali:

- [Tangazo la GA la Foundry Local](https://devblogs.microsoft.com/foundry/foundry-local-ga/)
- [Foundry Local Python SDK kwenye PyPI](https://pypi.org/project/foundry-local-sdk/)
- [Marejeleo ya Foundry Local CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
- [Mzunguko wa maisha wa API ya Microsoft Foundry Models v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [OpenAI Python SDK kwenye PyPI](https://pypi.org/project/openai/)

## Mtiririko wa Kazi ya Uendelezaji

### Uendelezaji wa Maudhui

Hazina hii ina hasa maudhui ya kielimu ya **Markdown**. Unapofanya mabadiliko:

1. Hariri faili za `.md` katika saraka zinazofaa za moduli
2. Fuata mifumo iliyopo ya uumbizaji
3. Hakikisha mifano ya msimbo ni sahihi na imejaribiwa
4. Sasisha maudhui yaliyotafsiriwa yanayolingana inapohitajika (au ruhusu uotomatiki kuyashughulikia)

### Uendelezaji wa Programu za Mfano

Kwa mifano ya Python ya Module08 (mifano 01-07, 09-10):
```bash
cd Module08
python samples/01/chat_quickstart.py "Test message"
```

Kwa mifano ya Python ya Workshop:
```bash
cd Workshop/samples/session01
python chat_bootstrap.py "Test message"
```

Kwa mfano wa Electron (mfano 08):
```bash
cd Module08/samples/08
npm run dev  # Development with hot reload
```

### Kujaribu Programu za Mfano

Mifano ya Python haina majaribio ya kiotomatiki, lakini inaweza kuthibitishwa kwa kuiendesha:
```bash
# Test basic chat functionality
python samples/01/chat_quickstart.py "Hello"

# Test with specific model
set MODEL=phi-4-mini
python samples/02/openai_sdk_client.py
```

Mfano wa Electron una miundombinu ya majaribio:
```bash
cd Module08/samples/08
npm test           # Run unit tests
npm run test:e2e   # Run end-to-end tests
npm run lint       # Check code style
```

## Maelekezo ya Majaribio

### Uthibitishaji wa Maudhui

Hazina hii hutumia mtiririko wa kazi wa tafsiri ya kiotomatiki. Hakuna majaribio ya mkono yanayohitajika kwa tafsiri.

**Uthibitishaji wa mkono wa mabadiliko ya maudhui:**
1. Kagua uwasilishaji wa Markdown kwa kuhakiki `.md` faili
2. Thibitisha kuwa viungo vyote vinaelekeza kwenye malengo halali
3. Jaribu vijisehemu vyovyote vya msimbo vilivyojumuishwa kwenye nyaraka
4. Hakikisha picha zinafunguka ipasavyo

### Majaribio ya Programu za Mfano

**Module08/mifano/08 (programu ya Electron) ina majaribio ya kina:**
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

**Mifano ya Python inapaswa kujaribiwa kwa mkono:**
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

## Mwongozo wa Mtindo wa Msimbo

### Maudhui ya Markdown

- Tumia ngazi thabiti za vichwa (# kwa kichwa, ## kwa sehemu kuu, ### kwa vijisehemu)
- Jumuisha vizuizi vya msimbo vyenye vibainishi vya lugha: ```python, ```bash, ```javascript
- Fuata uumbizaji uliopo wa majedwali, orodha na msisitizo
- Hakikisha mistari inasomeka (lenga takriban ~herufi 80-100, lakini si sharti kali)
- Tumia viungo vya njia linganishi kwa marejeleo ya ndani

### Mtindo wa Msimbo wa Python

- Fuata kanuni za PEP 8
- Tumia vidokezo vya aina inapofaa
- Jumuisha docstring kwa vitendaji na madarasa
- Tumia majina ya vigeu yenye maana
- Hakikisha vitendaji vina jukumu mahsusi na ni vifupi

### Mtindo wa Msimbo wa/JavaScript na Node.js

```bash
# Electron sample follows ESLint configuration
cd Module08/samples/08
npm run lint        # Check for style issues
npm run lint:fix    # Auto-fix style issues
npm run format      # Format with Prettier
```

**Kanuni muhimu:**
- Usanidi wa ESLint umetolewa kwenye mfano wa 08
- Tumia Prettier kuumbiza msimbo
- Tumia sintaksia ya kisasa ya ES6+
- Fuata mifumo iliyopo kwenye msingi wa msimbo

## Mwongozo wa Maombi ya Kuvuta

### Mtiririko wa Kazi wa Uchangiaji

1. **Unda fork ya hazina** na uunde tawi jipya kutoka `main`
2. **Fanya mabadiliko yako** kwa kufuata mwongozo wa mtindo wa msimbo
3. **Jaribu kwa kina** kwa kutumia maelekezo ya majaribio hapo juu
4. **Wasilisha commit yenye ujumbe wazi** kwa kufuata muundo wa conventional commits
5. **Sukuma mabadiliko kwenye fork yako** na uunde ombi la kuvuta
6. **Jibu maoni** kutoka kwa wasimamizi wakati wa ukaguzi

### Kanuni ya Kutaja Matawi

- `feature/<module>-<description>` - Kwa vipengele au maudhui mapya
- `fix/<module>-<description>` - Kwa marekebisho ya hitilafu
- `docs/<description>` - Kwa maboresho ya nyaraka
- `refactor/<description>` - Kwa urekebishaji wa msimbo

### Muundo wa Ujumbe wa Commit

Fuata [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(<scope>): <description>

[optional body]

[optional footer]
```

**Mifano:**
```
feat(Module08): add intent-based routing notebook
docs(AGENTS): update Foundry Local setup instructions
fix(samples/08): resolve Electron build issue
```

### Muundo wa Kichwa
```
[ModuleXX] Brief description of change
```
au
```
[Module08/samples/XX] Description for sample changes
```

### Kanuni za Maadili

Wachangiaji wote lazima wafuate [Kanuni za Maadili za Microsoft Open Source](https://opensource.microsoft.com/codeofconduct/). Tafadhali kagua [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) kabla ya kuchangia.

### Kabla ya Kuwasilisha

**Kwa mabadiliko ya maudhui:**
- Hakiki faili zote za Markdown zilizobadilishwa
- Thibitisha kuwa viungo na picha vinafanya kazi
- Kagua makosa ya tahajia na sarufi

**Kwa mabadiliko ya msimbo wa mfano (Module08/mifano/08):**
```bash
npm run lint
npm test
```

**Kwa mabadiliko ya mifano ya Python:**
- Jaribu kuwa mfano unaendeshwa kwa mafanikio
- Thibitisha kuwa ushughulikiaji wa hitilafu unafanya kazi
- Kagua uoanifu na Foundry Local

### Mchakato wa Ukaguzi

- Mabadiliko ya maudhui ya kielimu hukaguliwa ili kuhakikisha usahihi na uwazi
- Mifano ya msimbo hujaribiwa ili kuthibitisha utendaji
- Masasisho ya tafsiri hushughulikiwa kiotomatiki na GitHub Actions

## Mfumo wa Tafsiri

**MUHIMU:** Hazina hii hutumia tafsiri ya kiotomatiki kupitia GitHub Actions.

- Tafsiri ziko kwenye saraka ya `/translations/` directory (lugha 50+)
- Huendeshwa kiotomatiki kupitia mtiririko wa kazi wa `co-op-translator.yml` workflow
- **USIHARIRI faili za tafsiri wewe mwenyewe** - zitafutwa na kuandikwa upya
- Hariri faili za chanzo za Kiingereza pekee kwenye saraka kuu na za moduli
- Tafsiri huzalishwa kiotomatiki unaposukuma mabadiliko kwenye tawi la `main` branch

## Muunganisho wa Foundry Local

Mifano mingi ya Module08 inahitaji Microsoft Foundry Local iwe inaendeshwa.

### Usakinishaji na Usanidi

**Sakinisha Foundry Local:**
```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Sakinisha Python SDK:**
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### Kuanzisha Foundry Local
```bash
# Start the runtime and run a small model from the current catalog
foundry run qwen3-0.6b

# Check service status
foundry server status

# List available models
foundry model list
```

### Matumizi ya SDK (Python)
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

### Kuthibitisha Foundry Local
```bash
# Service status and endpoint
foundry server status

# List loaded models (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models

# Note: Port is displayed when running 'foundry server status'
```

### Vigeu vya Mazingira kwa Mifano

Mifano mingi hutumia vigeu hivi vya mazingira:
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

**Kumbuka**: Foundry Local SDK 2.5.0 huendesha inference ndani ya mchakato kwa chaguo-msingi. Mifano inayotumia HTTP inayooana na OpenAI lazima ianzishe wazi huduma ya hiari ya wavuti na itumie URL yake iliyoripotiwa. Majina ya utani ya katalogi na matoleo yanayopatikana hutegemea maunzi na yanaweza kubadilika kadiri muda unavyopita. Kifurushi cha Python kimeainishwa kama Alpha; CLI iko katika hatua ya Preview.

## Ujenzi na Utoaji

### Utoaji wa Maudhui

Hazina hii ina nyaraka hasa - hakuna mchakato wa ujenzi unaohitajika kwa maudhui.

### Ujenzi wa Programu za Mfano

**Programu ya Electron (Module08/mifano/08):**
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

**Mifano ya Python:**
Hakuna mchakato wa ujenzi - mifano huendeshwa moja kwa moja kwa kutumia mkalimani wa Python.

## Matatizo ya Kawaida na Utatuzi

> **Kidokezo**: Angalia [GitHub Issues](https://github.com/microsoft/edgeai-for-beginners/issues) kwa matatizo na suluhisho zinazojulikana.

### Matatizo Muhimu (Yanayozuia)

#### Foundry Local Haifanyi Kazi
**Tatizo:** Mifano hushindwa kwa hitilafu za muunganisho

**Suluhisho:**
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

### Matatizo ya Kawaida (Ya Kiwango cha Wastani)

#### Matatizo ya Mazingira Pepe ya Python
**Tatizo:** Hitilafu za uingizaji wa moduli

**Suluhisho:**
```bash
# Ensure virtual environment is activated
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

#### Matatizo ya Ujenzi wa Electron
**Tatizo:** Kushindwa kwa npm install au ujenzi

**Suluhisho:**
```bash
cd Module08/samples/08
# Clean install
npm run clean
rm -rf node_modules package-lock.json
npm install
```

### Matatizo ya Mtiririko wa Kazi (Madogo)

#### Migongano ya Mtiririko wa Kazi wa Tafsiri
**Tatizo:** Ombi la kuvuta la tafsiri linakinzana na mabadiliko yako

**Suluhisho:**
- Hariri faili za chanzo za Kiingereza pekee
- Acha mtiririko wa kazi wa tafsiri ya kiotomatiki ushughulikie tafsiri
- Migongano ikitokea, unganisha `main` kwenye tawi lako baada ya tafsiri kuunganishwa

#### Kushindwa kwa Upakuaji wa Modeli
**Tatizo:** Foundry Local inashindwa kupakua modeli

**Suluhisho:**
```bash
# Check internet connectivity
# Clear model cache and retry
foundry cache remove <model-alias>
foundry run <model-alias>

# Check available disk space (models can be 2-16GB)
# Verify firewall settings allow downloads
```

## Nyenzo za Ziada

### Njia za Kujifunza
- **Njia ya Mwanzo:** Moduli 01-02 (saa 7-9)
- **Njia ya Kati:** Moduli 03-04 (saa 9-11)
- **Njia ya Juu:** Moduli 05-07 (saa 12-15)
- **Njia ya Mtaalamu:** Moduli 08 (saa 8-10)
- **Warsha ya Vitendo:** Nyenzo za Workshop (saa 6-8)

### Maudhui Muhimu ya Moduli
- **Module01:** Misingi ya EdgeAI na mifano ya matumizi katika ulimwengu halisi
- **Module02:** Miundo Midogo ya Lugha (SLM) familia na usanifu
- **Module03:** Mikakati ya usambazaji wa ndani na wa wingu
- **Moduli04:** Uboreshaji wa modeli kwa kutumia mifumo mingi (Llama.cpp, Microsoft Olive, OpenVINO, Qualcomm QNN, Apple MLX)
- **Moduli05:** SLMOps - shughuli za uzalishaji
- **Moduli06:** Ajenti za AI na kuita vitendaji
- **Moduli07:** Utekelezaji mahususi wa jukwaa
- **Moduli08:** Zana ya Foundry Local yenye sampuli 10 za kina

### Mategemezi ya Nje
- [Microsoft Foundry Local](https://github.com/microsoft/Foundry-Local) - Mazingira ya utekelezaji wa modeli za AI za ndani yenye API inayooana na OpenAI
  - [Nyaraka](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
  - [SDK ya Python 2.5.0](https://github.com/microsoft/Foundry-Local/blob/releases/rel-2.5.0/sdk_v2/python/README.md)
  - [SDK ya JavaScript](https://github.com/microsoft/Foundry-Local/tree/main/sdk/javascript)
- [Llama.cpp](https://github.com/ggml-org/llama.cpp) - Mfumo wa uboreshaji
- [Microsoft Olive](https://microsoft.github.io/Olive/) - Zana ya uboreshaji wa modeli
- [OpenVINO](https://docs.openvino.ai/) - Zana ya uboreshaji ya Intel

## Vidokezo Mahususi vya Mradi

### Programu za Mfano za Moduli08

Hazina hii inajumuisha programu 10 za kina za mfano:

1. **01-REST Chat Quickstart** - Ujumuishaji wa msingi wa OpenAI SDK
2. **02-OpenAI SDK Integration** - Vipengele vya kina vya SDK
3. **03-Model Discovery & Benchmarking** - Zana za kulinganisha modeli
4. **04-Chainlit RAG Application** - Uzalishaji ulioboreshwa kwa urejeshaji
5. **05-Multi-Agent Orchestration** - Uratibu wa msingi wa ajenti
6. **06-Models-as-Tools Router** - Uelekezaji mahiri wa modeli
7. **07-Direct API Client** - Ujumuishaji wa API wa kiwango cha chini
8. **08-Windows 11 Chat App** - Programu asilia ya kompyuta ya mezani ya Electron
9. **09-Advanced Multi-Agent System** - Uratibu changamano wa ajenti
10. **10-Foundry Tools Framework** - LangChain/Ujumuishaji wa Semantic Kernel

### Programu za Mfano za Warsha

Warsha inajumuisha vipindi 6 vinavyoendelea hatua kwa hatua vyenye utekelezaji wa vitendo:

1. **Kipindi 01** - Uanzishaji wa mazungumzo kwa ujumuishaji wa Foundry Local
2. **Kipindi 02** - Mchakato wa RAG na tathmini kwa kutumia RAGAS
3. **Kipindi 03** - Upimaji wa modeli huria
4. **Kipindi 04** - Ulinganishaji na uteuzi wa modeli
5. **Kipindi 05** - Mifumo ya uratibu wa ajenti wengi
6. **Kipindi 06** - Uelekezaji wa modeli na usimamizi wa mchakato

Kila sampuli huonyesha vipengele tofauti vya uundaji wa AI ya edge kwa kutumia Foundry Local.

### Mazingatio ya Utendaji

- SLM zimeboreshwa kwa ajili ya utekelezaji kwenye vifaa vya edge (RAM ya GB 2-16)
- Uendeshaji wa ndani hutoa nyakati za majibu za ms 50-500
- Mbinu za upunguzaji wa usahihi hufanikisha kupunguza ukubwa kwa 75% huku zikihifadhi 85% ya utendaji
- Uwezo wa mazungumzo ya wakati halisi kwa kutumia modeli za ndani

### Usalama na Faragha

- Uchakataji wote hufanyika ndani ya kifaa - hakuna data inayotumwa kwenye wingu
- Inafaa kwa programu zinazohitaji faragha ya hali ya juu (huduma za afya, fedha)
- Hukidhi mahitaji ya uhuru wa data
- Foundry Local huendeshwa kikamilifu kwenye maunzi ya ndani

## Kupata Usaidizi

### Nyaraka

- **README Kuu**: [README.md](README.md) - Muhtasari wa hazina na njia za kujifunza
- **STUDY_GUIDE**: [STUDY_GUIDE.md](STUDY_GUIDE.md) - Nyenzo za kujifunzia na ratiba
- **Usaidizi**: [SUPPORT.md](SUPPORT.md) - Jinsi ya kupata usaidizi
- **Usalama**: [SECURITY.md](SECURITY.md) - Kuripoti masuala ya usalama

### Usaidizi wa Jumuiya

- **Masuala ya GitHub**: [Ripoti hitilafu au omba vipengele](https://github.com/microsoft/edgeai-for-beginners/issues)
- **Majadiliano ya GitHub**: [Uliza maswali na ushiriki mawazo](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **Masuala ya Foundry Local**: [Masuala ya kiufundi ya Foundry Local](https://github.com/microsoft/Foundry-Local/issues)

### Mawasiliano

- **Wasimamizi**: Tazama [CODEOWNERS](https://github.com/microsoft/edgeai-for-beginners/blob/main/.github/CODEOWNERS)
- **Masuala ya Usalama**: Fuata utaratibu wa ufichuaji unaowajibika katika [SECURITY.md](SECURITY.md)
- **Usaidizi wa Microsoft**: Kwa usaidizi wa biashara, wasiliana na huduma kwa wateja ya Microsoft

### Nyenzo za Ziada

- **Microsoft Learn**: [Njia za Kujifunza kuhusu AI na Kujifunza kwa Mashine](https://learn.microsoft.com/training/browse/?products=ai-services)
- **Nyaraka za Foundry Local**: [Nyaraka Rasmi](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
- **Sampuli za Jumuiya**: Angalia [Majadiliano ya GitHub](https://github.com/microsoft/edgeai-for-beginners/discussions) kwa michango ya jumuiya

---

**Hii ni hazina ya kielimu inayolenga kufundisha uundaji wa Edge AI. Njia kuu ya kuchangia ni kuboresha maudhui ya kielimu na kuongeza/na kuboresha programu za mfano zinazoonyesha dhana za Edge AI.**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->