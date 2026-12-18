# AGENTS.md

> **Gabay ng Developer sa Pag-aambag sa EdgeAI for Beginners**
> 
> Nagbibigay ang dokumentong ito ng komprehensibong impormasyon para sa mga developer, AI agent, at contributor na nagtatrabaho sa repositoryong ito. Saklaw nito ang pag-setup, mga workflow sa development at testing, at mga pinakamahuhusay na kagawian.
> 
> **Huling Na-update**: Disyembre 12, 2026 | **Bersyon ng Dokumento**: 3.1

## Talaan ng mga Nilalaman

- [Pangkalahatang-ideya ng Proyekto](#project-overview)
- [Istruktura ng Repository](#repository-structure)
- [Mga Kinakailangan](#prerequisites)
- [Mga Utos sa Pag-setup](#setup-commands)
- [Workflow sa Development](#development-workflow)
- [Mga Tagubilin sa Testing](#testing-instructions)
- [Mga Alituntunin sa Estilo ng Code](#code-style-guidelines)
- [Mga Alituntunin sa Pull Request](#pull-request-guidelines)
- [Sistema ng Pagsasalin](#translation-system)
- [Integrasyon sa Foundry Local](#foundry-local-integration)
- [Build at Deployment](#build-and-deployment)
- [Mga Karaniwang Isyu at Pag-troubleshoot](#common-issues-and-troubleshooting)
- [Mga Karagdagang Sanggunian](#additional-resources)
- [Mga Tala na Partikular sa Proyekto](#project-specific-notes)
- [Humingi ng Tulong](#getting-help)

## Pangkalahatang-ideya ng Proyekto

Isang komprehensibong repositoryong pang-edukasyon ang EdgeAI for Beginners na nagtuturo ng pagbuo ng Edge AI gamit ang Small Language Model (SLM). Sinasaklaw ng kurso ang mga pangunahing kaalaman sa EdgeAI, pag-deploy ng modelo, mga teknik sa pag-optimize, at mga implementasyong handa para sa produksyon gamit ang Microsoft Foundry Local at iba't ibang AI framework.

**Mga Pangunahing Teknolohiya:**
- Python 3.8+ para sa mga pangkalahatang sample; Python 3.11+ para sa mga sample ng Foundry Local SDK
- .NET C# (AI/ML Samples)
- JavaScript/Node.js na may Electron (para sa mga desktop application)
- Microsoft Foundry Local SDK
- Microsoft Windows ML 
- VSCode AI Toolkit
- OpenAI SDK
- Mga AI Framework: LangChain, Semantic Kernel, Chainlit
- Pag-optimize ng Modelo: Llama.cpp, Microsoft Olive, OpenVINO, Apple MLX

**Uri ng Repository:** Repositoryong may nilalamang pang-edukasyon, na may 8 module at 10 komprehensibong sample application

**Arkitektura:** Landas ng pag-aaral na may maraming module at mga praktikal na sample na nagpapakita ng mga pattern sa pag-deploy ng edge AI

## Istruktura ng Repository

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

## Mga Kinakailangan

### Mga Kinakailangang Tool

- **Python 3.11+** - Para sa mga sample ng Foundry Local SDK 2.5.0; maaaring may sarili ring mga kinakailangan ang ibang halimbawa
- **Node.js 16+** - Para sa sample na application ng Electron
- **Git** - Para sa kontrol ng bersyon
- **Microsoft Foundry Local** - Para sa pagpapatakbo ng mga AI model nang lokal

### Mga Inirerekomendang Tool

- **Visual Studio Code** - May mga extension na Python, Jupyter, at Pylance
- **Windows Terminal** - Para sa mas mahusay na karanasan sa command line (Mga gumagamit ng Windows)
- **Docker** - Para sa development na naka-container (opsyonal)

### Mga Kinakailangan sa System

- **RAM**: 8GB ang minimum; 16GB+ ang inirerekomenda para sa mga sitwasyong gumagamit ng maraming modelo
- **Storage**: 10GB+ na bakanteng espasyo para sa mga modelo at dependency
- **OS**: Windows 10/11, macOS 11+, o Linux (Ubuntu 20.04+)
- **Hardware**: CPU na sumusuporta sa AVX2; GPU (CUDA, Qualcomm NPU) opsyonal ngunit inirerekomenda

### Mga Kinakailangang Kaalaman

- Pangunahing pag-unawa sa programming gamit ang Python
- Pamilyaridad sa mga command-line interface
- Pag-unawa sa mga konsepto ng AI/ML (para sa pagbuo ng mga sample)
- Mga workflow ng Git at proseso ng pull request

## Mga Utos sa Pag-setup

### Pag-setup ng Repository

```bash
# Clone the repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners

# No build step required - this is primarily an educational content repository
```

### Pag-setup ng mga Python Sample (Mga sample ng Module08 at Workshop)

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

### Pag-setup ng mga Node.js Sample (Sample 08 - Chat App para sa Windows)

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

### Pag-setup ng Foundry Local

Kailangan ang Foundry Local para patakbuhin ang mga sample. I-download at i-install ito mula sa opisyal na repository:

**Pag-install:**
- **Windows**: `winget install Microsoft.FoundryLocal`
- **macOS**: `brew tap microsoft/foundrylocal && brew install foundrylocal`
- **Manwal**: I-download mula sa [pahina ng mga release](https://github.com/microsoft/Foundry-Local/releases)

**Mabilisang Pagsisimula:**
```bash
# Run a small model in the current Foundry Local catalog
foundry run qwen3-0.6b

# List available models
foundry model list

# Check service status
foundry server status
```

**Tandaan**: Awtomatikong pinipili ng Foundry Local ang pinakamahusay na variant ng modelo para sa iyong hardware (CUDA GPU, Qualcomm NPU, o CPU).

### Status ng GA at Gabay sa API

- Inanunsyo ng Microsoft na karaniwang available na ang Foundry Local, ngunit huwag ipagpalagay na pare-pareho ang lifecycle ng bawat SDK o tool. Noong 2026-12-13, Alpha ang klasipikasyon ng pinakabagong Python package, `foundry-local-sdk` 2.5.0, sa PyPI; Alpha rin ang klasipikasyon ng naunang package na 1.2.4. Gamitin ang naka-pin na package na 2.5.0 para sa mga sample na ito, ngunit ilarawan ang Python API nito bilang Alpha hanggang tukuyin ng opisyal na metadata ng package na may GA release na.
- Preview ang Foundry Local CLI sa Microsoft Learn. Ang pinakabagong CLI release ay `cli-preview-0.14.0`; ilarawan ang mga tagubilin sa CLI bilang Preview, hindi GA.
- Ginagamit ng mga halimbawa sa kurso para sa Azure cloud ang karaniwang available na Microsoft Foundry Models v1 OpenAI-compatible API. Itakda ang base URL sa `<resource-endpoint>/openai/v1/`; huwag magdagdag ng may petsang parameter na `api-version` . Hindi ito kasalukuyang ginagamit ng kurso, kaya huwag itong idagdag bilang dependency na hindi naman ginagamit. `azure-ai-projects`na hindi naman ginagamit.
- Ang minimum na bersyon ng Python OpenAI client sa mga environment ng kurso ay `3.68.0`. Panatilihing pare-pareho ang minimum na ito sa lahat ng requirements file at cell ng pag-install sa notebook.

Mga opisyal na sanggunian sa status:

- [Anunsyo ng GA ng Foundry Local](https://devblogs.microsoft.com/foundry/foundry-local-ga/)
- [Foundry Local Python SDK sa PyPI](https://pypi.org/project/foundry-local-sdk/)
- [Sanggunian ng Foundry Local CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
- [Lifecycle ng Microsoft Foundry Models v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [OpenAI Python SDK sa PyPI](https://pypi.org/project/openai/)

## Workflow sa Development

### Pagbuo ng Nilalaman

Pangunahing binubuo ang repositoryong ito ng **nilalamang pang-edukasyon sa Markdown**. Kapag may binabago:

1. I-edit ang mga `.md` file sa naaangkop na mga direktoryo ng module
2. Sundin ang mga kasalukuyang pattern sa pag-format
3. Tiyaking tama at nasubukan ang mga halimbawa ng code
4. I-update ang katumbas na isinaling nilalaman kung kinakailangan (o hayaang asikasuhin ito ng automation)

### Pagbuo ng mga Sample Application

Para sa mga Python sample ng Module08 (mga sample 01-07, 09-10):
```bash
cd Module08
python samples/01/chat_quickstart.py "Test message"
```

Para sa mga Python sample ng Workshop:
```bash
cd Workshop/samples/session01
python chat_bootstrap.py "Test message"
```

Para sa sample ng Electron (sample 08):
```bash
cd Module08/samples/08
npm run dev  # Development with hot reload
```

### Pagsubok sa mga Sample Application

Walang automated test ang mga Python sample, ngunit mabe-validate ang mga ito sa pamamagitan ng pagpapatakbo:
```bash
# Test basic chat functionality
python samples/01/chat_quickstart.py "Hello"

# Test with specific model
set MODEL=phi-4-mini
python samples/02/openai_sdk_client.py
```

May imprastraktura para sa testing ang sample ng Electron:
```bash
cd Module08/samples/08
npm test           # Run unit tests
npm run test:e2e   # Run end-to-end tests
npm run lint       # Check code style
```

## Mga Tagubilin sa Testing

### Pag-validate ng Nilalaman

Gumagamit ang repository ng mga automated na workflow sa pagsasalin. Hindi kailangan ng manwal na testing para sa mga pagsasalin.

**Manwal na pag-validate para sa mga pagbabago sa nilalaman:**
1. Suriin ang pag-render ng Markdown sa pamamagitan ng pag-preview sa mga `.md` file
2. Tiyaking tumuturo sa mga wastong target ang lahat ng link
3. Subukan ang anumang snippet ng code na kasama sa dokumentasyon
4. Tiyaking naglo-load nang tama ang mga larawan

### Testing ng mga Sample Application

**Mga sample ng/Module08/08 (app ng Electron) ay may komprehensibong testing:**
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

**Dapat manu-manong subukan ang mga Python sample:**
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

## Mga Alituntunin sa Estilo ng Code

### Nilalaman sa Markdown

- Gumamit ng pare-parehong herarkiya ng heading (# para sa pamagat, ## para sa mga pangunahing seksyon, ### para sa mga subseksyon)
- Isama ang mga code block na may mga tagatukoy ng wika: ```python, ```bash, ```javascript
- Sundin ang kasalukuyang pag-format para sa mga talahanayan, listahan, at pagbibigay-diin
- Panatilihing madaling basahin ang mga linya (layuning magkaroon ng ~80-100 character, ngunit hindi ito mahigpit na tuntunin)
- Gumamit ng mga relative link para sa mga panloob na sanggunian

### Estilo ng Python Code

- Sundin ang mga kumbensiyon ng PEP 8
- Gumamit ng mga type hint kung naaangkop
- Magsama ng mga docstring para sa mga function at class
- Gumamit ng makahulugang mga pangalan ng variable
- Panatilihing nakatuon at maigsi ang mga function

### Estilo ng/Node.js Code

```bash
# Electron sample follows ESLint configuration
cd Module08/samples/08
npm run lint        # Check for style issues
npm run lint:fix    # Auto-fix style issues
npm run format      # Format with Prettier
```

**Mga pangunahing kumbensiyon:**
- May kasamang konfigurasyon ng ESLint sa sample 08
- Gamitin ang Prettier sa pag-format ng code
- Gumamit ng makabagong syntax na ES6+
- Sundin ang mga kasalukuyang pattern sa codebase

## Mga Alituntunin sa Pull Request

### Workflow sa Pag-aambag

1. **I-fork ang repository** at gumawa ng bagong branch mula sa `main`
2. **Gawin ang iyong mga pagbabago** nang sumusunod sa mga alituntunin sa estilo ng code
3. **Subukang mabuti** gamit ang mga tagubilin sa testing sa itaas
4. **Mag-commit gamit ang malinaw na mga mensahe** na sumusunod sa format ng conventional commits
5. **I-push sa iyong fork** at gumawa ng pull request
6. **Tumugon sa feedback** mula sa mga maintainer habang isinasagawa ang review

### Kumbensiyon sa Pagpapangalan ng Branch

- `feature/<module>-<description>` - Para sa mga bagong feature o nilalaman
- `fix/<module>-<description>` - Para sa mga pag-aayos ng bug
- `docs/<description>` - Para sa mga pagpapahusay sa dokumentasyon
- `refactor/<description>` - Para sa refactoring ng code

### Format ng Mensahe ng Commit

Sundin ang [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(<scope>): <description>

[optional body]

[optional footer]
```

**Mga Halimbawa:**
```
feat(Module08): add intent-based routing notebook
docs(AGENTS): update Foundry Local setup instructions
fix(samples/08): resolve Electron build issue
```

### Format ng Pamagat
```
[ModuleXX] Brief description of change
```
o
```
[Module08/samples/XX] Description for sample changes
```

### Code of Conduct

Dapat sundin ng lahat ng contributor ang [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/). Pakisuri ang [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) bago mag-ambag.

### Bago Magsumite

**Para sa mga pagbabago sa nilalaman:**
- I-preview ang lahat ng binagong Markdown file
- Tiyaking gumagana ang mga link at larawan
- Suriin kung may mga typo at pagkakamali sa gramatika

**Para sa mga pagbabago sa sample code (mga sample ng/Module08/08):**
```bash
npm run lint
npm test
```

**Para sa mga pagbabago sa Python sample:**
- Subukan kung matagumpay na tumatakbo ang sample
- Tiyaking gumagana ang paghawak sa error
- Suriin ang pagiging tugma sa Foundry Local

### Proseso ng Review

- Sinusuri kung tumpak at malinaw ang mga pagbabago sa nilalamang pang-edukasyon
- Sinusubukan kung gumagana ang mga sample ng code
- Awtomatikong pinangangasiwaan ng GitHub Actions ang mga update sa pagsasalin

## Sistema ng Pagsasalin

**MAHALAGA:** Gumagamit ang repositoryong ito ng awtomatikong pagsasalin sa pamamagitan ng GitHub Actions.

- Matatagpuan ang mga pagsasalin sa direktoryong `/translations/` na may mahigit 50 wika (mahigit 50 wika)
- Awtomatiko sa pamamagitan ng workflow na `co-op-translator.yml` workflow
- **HUWAG manu-manong mag-edit ng mga file ng pagsasalin** - mapapalitan ang mga ito
- I-edit lamang ang mga English source file sa root at mga direktoryo ng module
- Awtomatikong ginagawa ang mga pagsasalin kapag nag-push sa branch na `main` branch

## Integrasyon sa Foundry Local

Kailangan tumatakbo ang Microsoft Foundry Local para sa karamihan ng mga sample ng Module08.

### Pag-install at Pag-setup

**I-install ang Foundry Local:**
```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**I-install ang Python SDK:**
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### Pagsisimula sa Foundry Local
```bash
# Start the runtime and run a small model from the current catalog
foundry run qwen3-0.6b

# Check service status
foundry server status

# List available models
foundry model list
```

### Paggamit ng SDK (Python)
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

### Pag-verify sa Foundry Local
```bash
# Service status and endpoint
foundry server status

# List loaded models (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models

# Note: Port is displayed when running 'foundry server status'
```

### Mga Environment Variable para sa mga Sample

Ginagamit ng karamihan ng mga sample ang mga environment variable na ito:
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

**Tandaan**: Nagpapatakbo ang Foundry Local SDK 2.5.0 ng inference sa loob ng proseso bilang default. Kailangang tahasang simulan ng mga sample na gumagamit ng OpenAI-compatible HTTP ang opsyonal na web service at gamitin ang iniulat nitong URL. Nakadepende sa hardware ang mga alias sa catalog at mga available na variant, at maaari itong magbago sa paglipas ng panahon. Alpha ang klasipikasyon ng Python package; Preview naman ang CLI.

## Build at Deployment

### Deployment ng Nilalaman

Pangunahin nang dokumentasyon ang repositoryong ito - hindi kailangan ng proseso ng build para sa nilalaman.

### Pagbuo ng mga Sample Application

**Electron Application (mga sample ng/Module08/08):**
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

**Mga Python Sample:**
Walang proseso ng build - direktang pinapatakbo ang mga sample gamit ang Python interpreter.

## Mga Karaniwang Isyu at Pag-troubleshoot

> **Tip**: Tingnan ang [GitHub Issues](https://github.com/microsoft/edgeai-for-beginners/issues) para sa mga kilalang problema at solusyon.

### Mga Kritikal na Isyu (Nakakaharang)

#### Hindi Tumatakbo ang Foundry Local
**Isyu:** Nagkakaroon ng mga error sa koneksyon ang mga sample

**Solusyon:**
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

### Mga Karaniwang Isyu (Katamtaman)

#### Mga Isyu sa Python Virtual Environment
**Isyu:** Mga error sa pag-import ng module

**Solusyon:**
```bash
# Ensure virtual environment is activated
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

#### Mga Isyu sa Build ng Electron
**Isyu:** Mga pagkabigo sa npm install o build

**Solusyon:**
```bash
cd Module08/samples/08
# Clean install
npm run clean
rm -rf node_modules package-lock.json
npm install
```

### Mga Isyu sa Workflow (Maliit)

#### Mga Salungatan sa Workflow ng Pagsasalin
**Isyu:** Sumasalungat ang Translation PR sa iyong mga pagbabago

**Solusyon:**
- I-edit lamang ang mga English source file
- Hayaang asikasuhin ng automated na workflow ng pagsasalin ang mga pagsasalin
- Kung magkaroon ng mga salungatan, i-merge ang `main` sa iyong branch kapag na-merge na ang mga pagsasalin

#### Mga Pagkabigo sa Pag-download ng Modelo
**Isyu:** Hindi mada-download ng Foundry Local ang mga modelo

**Solusyon:**
```bash
# Check internet connectivity
# Clear model cache and retry
foundry cache remove <model-alias>
foundry run <model-alias>

# Check available disk space (models can be 2-16GB)
# Verify firewall settings allow downloads
```

## Mga Karagdagang Sanggunian

### Mga Landas sa Pag-aaral
- **Landas para sa Baguhan:** Mga Module 01-02 (7-9 oras)
- **Landas para sa Nasa Gitnang Antas:** Mga Module 03-04 (9-11 oras)
- **Landas para sa Advanced:** Mga Module 05-07 (12-15 oras)
- **Landas para sa Eksperto:** Module 08 (8-10 oras)
- **Workshop na Praktikal:** Mga materyal ng Workshop (6-8 oras)

### Pangunahing Nilalaman ng mga Module
- **Module01:** Mga pangunahing kaalaman sa EdgeAI at mga case study mula sa totoong mundo
- **Module02:** Small Language Model (SLM) mga pamilya at arkitektura
- **Module03:** Mga estratehiya sa lokal at cloud na deployment
- **Module04:** Pag-optimize ng modelo gamit ang maraming framework (Llama.cpp, Microsoft Olive, OpenVINO, Qualcomm QNN, Apple MLX)
- **Module05:** SLMOps - mga operasyon sa produksyon
- **Module06:** Mga AI agent at pagtawag ng function
- **Module07:** Mga implementasyong partikular sa platform
- **Module08:** Toolkit ng Foundry Local na may 10 komprehensibong sample

### Mga Panlabas na Dependency
- [Microsoft Foundry Local](https://github.com/microsoft/Foundry-Local) - Runtime ng lokal na AI model na may API na compatible sa OpenAI
  - [Dokumentasyon](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
  - [Python SDK 2.5.0](https://github.com/microsoft/Foundry-Local/blob/releases/rel-2.5.0/sdk_v2/python/README.md)
  - [JavaScript SDK](https://github.com/microsoft/Foundry-Local/tree/main/sdk/javascript)
- [Llama.cpp](https://github.com/ggml-org/llama.cpp) - Framework para sa pag-optimize
- [Microsoft Olive](https://microsoft.github.io/Olive/) - Toolkit para sa pag-optimize ng modelo
- [OpenVINO](https://docs.openvino.ai/) - Toolkit ng Intel para sa pag-optimize

## Mga Tala Partikular sa Proyekto

### Mga Sample Application ng Module08

May 10 komprehensibong sample application ang repository:

1. **01-REST Chat Quickstart** - Pangunahing integrasyon sa OpenAI SDK
2. **02-OpenAI SDK Integration** - Mga advanced na feature ng SDK
3. **03-Model Discovery & Benchmarking** - Mga tool para sa paghahambing ng modelo
4. **04-Chainlit RAG Application** - Pagbuo na pinalalawak ng retrieval
5. **05-Multi-Agent Orchestration** - Pangunahing koordinasyon ng agent
6. **06-Models-as-Tools Router** - Matalinong pagruruta ng modelo
7. **07-Direct API Client** - Mababang antas na integrasyon sa API
8. **08-Windows 11 Chat App** - Native na Electron desktop application
9. **09-Advanced Multi-Agent System** - Masalimuot na orkestrasyon ng agent
10. **10-Foundry Tools Framework** - LangChain/integrasyon sa Semantic Kernel

### Mga Sample Application ng Workshop

May 6 na progresibong sesyon ang Workshop na may mga praktikal na implementasyon:

1. **Sesyon 01** - Pagsisimula ng chat na may integrasyon sa Foundry Local
2. **Sesyon 02** - RAG pipeline at pagsusuri gamit ang RAGAS
3. **Sesyon 03** - Pag-benchmark ng mga open-source na modelo
4. **Sesyon 04** - Paghahambing at pagpili ng modelo
5. **Sesyon 05** - Mga sistema para sa orkestrasyon ng maraming agent
6. **Sesyon 06** - Pagruruta ng modelo at pamamahala ng pipeline

Ipinakikita ng bawat sample ang iba't ibang aspekto ng pagbuo ng edge AI gamit ang Foundry Local.

### Mga Pagsasaalang-alang sa Performance

- In-optimize ang mga SLM para sa edge deployment (2-16GB RAM)
- Nagbibigay ang lokal na inference ng mga oras ng pagtugon na 50-500ms
- Nakakamit ng mga teknik sa quantization ang 75% na pagbawas sa laki habang napapanatili ang 85% ng performance
- Mga kakayahan sa real-time na pakikipag-usap gamit ang mga lokal na modelo

### Seguridad at Privacy

- Lokal na nagaganap ang lahat ng pagproseso - walang datos na ipinapadala sa cloud
- Angkop para sa mga application na sensitibo sa privacy (pangangalagang pangkalusugan, pananalapi)
- Tumutugon sa mga kinakailangan sa soberanya ng datos
- Ganap na tumatakbo ang Foundry Local sa lokal na hardware

## Paghingi ng Tulong

### Dokumentasyon

- **Pangunahing README**: [README.md](README.md) - Pangkalahatang-ideya ng repository at mga landas ng pagkatuto
- **Gabay sa Pag-aaral**: [STUDY_GUIDE.md](STUDY_GUIDE.md) - Mga mapagkukunan sa pag-aaral at takdang panahon
- **Suporta**: [SUPPORT.md](SUPPORT.md) - Paano humingi ng tulong
- **Seguridad**: [SECURITY.md](SECURITY.md) - Pag-uulat ng mga isyu sa seguridad

### Suporta ng Komunidad

- **Mga Isyu sa GitHub**: [Mag-ulat ng mga bug o humiling ng mga feature](https://github.com/microsoft/edgeai-for-beginners/issues)
- **Mga Talakayan sa GitHub**: [Magtanong at magbahagi ng mga ideya](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **Mga Isyu sa Foundry Local**: [Mga teknikal na isyu sa Foundry Local](https://github.com/microsoft/Foundry-Local/issues)

### Makipag-ugnayan

- **Mga Tagapangasiwa**: Tingnan ang [CODEOWNERS](https://github.com/microsoft/edgeai-for-beginners/blob/main/.github/CODEOWNERS)
- **Mga Isyu sa Seguridad**: Sundin ang responsableng pagsisiwalat sa [SECURITY.md](SECURITY.md)
- **Suporta ng Microsoft**: Para sa suporta sa enterprise, makipag-ugnayan sa serbisyo sa customer ng Microsoft

### Mga Karagdagang Mapagkukunan

- **Microsoft Learn**: [Mga Landas sa Pag-aaral ng AI at Machine Learning](https://learn.microsoft.com/training/browse/?products=ai-services)
- **Dokumentasyon ng Foundry Local**: [Opisyal na Dokumentasyon](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
- **Mga Sample ng Komunidad**: Tingnan ang [Mga Talakayan sa GitHub](https://github.com/microsoft/edgeai-for-beginners/discussions) para sa mga kontribusyon ng komunidad

---

**Isa itong repositoryong pang-edukasyon na nakatuon sa pagtuturo ng pagbuo ng Edge AI. Pangunahing paraan ng pag-aambag ang pagpapahusay sa pang-edukasyong nilalaman at pagdaragdag at/pagpapahusay ng mga sample application na nagpapakita ng mga konsepto ng Edge AI.**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->