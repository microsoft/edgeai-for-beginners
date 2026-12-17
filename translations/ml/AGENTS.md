# AGENTS.md

> **EdgeAI for Beginners-ലേക്ക് സംഭാവന ചെയ്യുന്നതിനുള്ള ഡെവലപ്പർ ഗൈഡ്**
> 
> ഈ രേഖയിൽ ഈ ശേഖരവുമായി പ്രവർത്തിക്കുന്ന ഡെവലപ്പർമാർക്കും AI ഏജന്റുമാർക്കും സംഭാവനക്കാർക്കുമുള്ള സമഗ്ര വിവരങ്ങൾ നൽകിയിരിക്കുന്നു. സജ്ജീകരണം, വികസന പ്രവാഹങ്ങൾ, പരിശോധന, മികച്ച രീതികൾ എന്നിവ ഇതിൽ ഉൾപ്പെടുന്നു.
> 
> **അവസാനം പുതുക്കിയത്**: ഡിസംബർ 12, 2026 | **രേഖയുടെ പതിപ്പ്**: 3.1

## ഉള്ളടക്കപ്പട്ടിക

- [പ്രോജക്റ്റിന്റെ അവലോകനം](#project-overview)
- [ശേഖരത്തിന്റെ ഘടന](#repository-structure)
- [മുൻവ്യവസ്ഥകൾ](#prerequisites)
- [സജ്ജീകരണ കമാൻഡുകൾ](#setup-commands)
- [വികസന പ്രവാഹം](#development-workflow)
- [പരിശോധനാ നിർദ്ദേശങ്ങൾ](#testing-instructions)
- [കോഡ് ശൈലി മാർഗ്ഗനിർദ്ദേശങ്ങൾ](#code-style-guidelines)
- [Pull Request മാർഗ്ഗനിർദ്ദേശങ്ങൾ](#pull-request-guidelines)
- [വിവർത്തന സംവിധാനം](#translation-system)
- [Foundry Local സംയോജനം](#foundry-local-integration)
- [ബിൽഡും വിന്യാസവും](#build-and-deployment)
- [സാധാരണ പ്രശ്നങ്ങളും പരിഹാരങ്ങളും](#common-issues-and-troubleshooting)
- [കൂടുതൽ വിഭവങ്ങൾ](#additional-resources)
- [പ്രോജക്റ്റ്-നിർദ്ദിഷ്ട കുറിപ്പുകൾ](#project-specific-notes)
- [സഹായം നേടുക](#getting-help)

## പ്രോജക്റ്റിന്റെ അവലോകനം

Small Language Models ഉപയോഗിച്ചുള്ള Edge AI വികസനം പഠിപ്പിക്കുന്ന സമഗ്ര വിദ്യാഭ്യാസ ശേഖരമാണ് EdgeAI for Beginners (SLMs). Microsoft Foundry Local-ഉം വിവിധ AI ഫ്രെയിംവർക്കുകളും ഉപയോഗിച്ച് EdgeAI അടിസ്ഥാനകാര്യങ്ങൾ, മോഡൽ വിന്യാസം, ഒപ്റ്റിമൈസേഷൻ സാങ്കേതികവിദ്യകൾ, ഉൽപ്പാദനത്തിന് തയ്യാറായ നടപ്പാക്കലുകൾ എന്നിവ കോഴ്സിൽ ഉൾക്കൊള്ളുന്നു.

**പ്രധാന സാങ്കേതികവിദ്യകൾ:**
- പൊതുവായ ഉദാഹരണങ്ങൾക്ക് Python 3.8+; Foundry Local SDK ഉദാഹരണങ്ങൾക്ക് Python 3.11+
- .NET C# (AI/ML ഉദാഹരണങ്ങൾ)
- JavaScript/Electron സഹിതമുള്ള Node.js (ഡെസ്ക്ടോപ്പ് ആപ്ലിക്കേഷനുകൾക്കായി)
- Microsoft Foundry Local SDK
- Microsoft Windows ML 
- VSCode AI Toolkit
- OpenAI SDK
- AI ഫ്രെയിംവർക്കുകൾ: LangChain, Semantic Kernel, Chainlit
- മോഡൽ ഒപ്റ്റിമൈസേഷൻ: Llama.cpp, Microsoft Olive, OpenVINO, Apple MLX

**ശേഖരത്തിന്റെ തരം:** 8 മൊഡ്യൂളുകളും 10 സമഗ്ര മാതൃകാ ആപ്ലിക്കേഷനുകളും അടങ്ങിയ വിദ്യാഭ്യാസ ഉള്ളടക്ക ശേഖരം

**ആർക്കിടെക്ചർ:** Edge AI വിന്യാസ മാതൃകകൾ പ്രദർശിപ്പിക്കുന്ന പ്രായോഗിക ഉദാഹരണങ്ങളുള്ള ബഹു-മൊഡ്യൂൾ പഠനപാത

## ശേഖരത്തിന്റെ ഘടന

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

## മുൻവ്യവസ്ഥകൾ

### ആവശ്യമായ ഉപകരണങ്ങൾ

- **Python 3.11+** - Foundry Local SDK 2.5.0 ഉദാഹരണങ്ങൾക്ക്; മറ്റ് ഉദാഹരണങ്ങൾക്ക് അവരുടേതായ ആവശ്യകതകൾ ഉണ്ടായേക്കാം
- **Node.js 16+** - Electron മാതൃകാ ആപ്ലിക്കേഷനായി
- **Git** - പതിപ്പ് നിയന്ത്രണത്തിനായി
- **Microsoft Foundry Local** - AI മോഡലുകൾ പ്രാദേശികമായി പ്രവർത്തിപ്പിക്കാൻ

### ശുപാർശ ചെയ്യുന്ന ഉപകരണങ്ങൾ

- **Visual Studio Code** - Python, Jupyter, Pylance വിപുലീകരണങ്ങളോടെ
- **Windows Terminal** - മെച്ചപ്പെട്ട കമാൻഡ്-ലൈൻ അനുഭവത്തിനായി (Windows ഉപയോക്താക്കൾക്ക്)
- **Docker** - കണ്ടെയ്‌നർ അടിസ്ഥാനമാക്കിയുള്ള വികസനത്തിനായി (ഐച്ഛികം)

### സിസ്റ്റം ആവശ്യകതകൾ

- **RAM**: കുറഞ്ഞത് 8GB; ഒന്നിലധികം മോഡൽ സാഹചര്യങ്ങൾക്ക് 16GB+ ശുപാർശ ചെയ്യുന്നു
- **സംഭരണശേഷി**: മോഡലുകൾക്കും ആശ്രിത ഘടകങ്ങൾക്കുമായി 10GB+ ഒഴിവുള്ള ഇടം
- **OS**: Windows 10/11, macOS 11+, അല്ലെങ്കിൽ Linux (Ubuntu 20.04+)
- **ഹാർഡ്‌വെയർ**: AVX2 പിന്തുണയുള്ള CPU; GPU (CUDA, Qualcomm NPU) ഐച്ഛികമാണെങ്കിലും ശുപാർശ ചെയ്യുന്നു

### മുൻകൂർ അറിവ്

- Python പ്രോഗ്രാമിങ്ങിനെക്കുറിച്ചുള്ള അടിസ്ഥാന ധാരണ
- കമാൻഡ്-ലൈൻ ഇന്റർഫേസുകളിലുള്ള പരിചയം
- AI/ML ആശയങ്ങളെക്കുറിച്ചുള്ള ധാരണ (മാതൃകാ വികസനത്തിനായി)
- Git പ്രവാഹങ്ങളും pull request പ്രക്രിയകളും

## സജ്ജീകരണ കമാൻഡുകൾ

### ശേഖരം സജ്ജീകരിക്കൽ

```bash
# Clone the repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners

# No build step required - this is primarily an educational content repository
```

### Python മാതൃക സജ്ജീകരിക്കൽ (Module08, Workshop മാതൃകകൾ)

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

### Node.js മാതൃക സജ്ജീകരിക്കൽ (മാതൃക 08 - Windows ചാറ്റ് ആപ്പ്)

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

### Foundry Local സജ്ജീകരണം

മാതൃകകൾ പ്രവർത്തിപ്പിക്കാൻ Foundry Local ആവശ്യമാണ്. ഔദ്യോഗിക ശേഖരത്തിൽ നിന്ന് ഡൗൺലോഡ് ചെയ്ത് ഇൻസ്റ്റാൾ ചെയ്യുക:

**ഇൻസ്റ്റാളേഷൻ:**
- **Windows**: `winget install Microsoft.FoundryLocal`
- **macOS**: `brew tap microsoft/foundrylocal && brew install foundrylocal`
- **മാനുവൽ**: ഇതിൽ നിന്ന് ഡൗൺലോഡ് ചെയ്യുക [റിലീസുകളുടെ പേജ്](https://github.com/microsoft/Foundry-Local/releases)

**ദ്രുതാരംഭം:**
```bash
# Run a small model in the current Foundry Local catalog
foundry run qwen3-0.6b

# List available models
foundry model list

# Check service status
foundry server status
```

**കുറിപ്പ്**: നിങ്ങളുടെ ഹാർഡ്‌വെയറിന് ഏറ്റവും അനുയോജ്യമായ മോഡൽ വകഭേദം Foundry Local സ്വയമേവ തിരഞ്ഞെടുക്കുന്നു (CUDA GPU, Qualcomm NPU, അല്ലെങ്കിൽ CPU).

### GA നിലയും API മാർഗ്ഗനിർദ്ദേശവും

- Foundry Local പൊതുവായി ലഭ്യമായതായി Microsoft പ്രഖ്യാപിച്ചെങ്കിലും, ഓരോ SDK-ക്കും ഉപകരണത്തിനും ഒരേ ജീവിതചക്രമാണെന്ന് കരുതരുത്. 2026-12-13-നുള്ള നിലയിൽ, ഏറ്റവും പുതിയ Python പാക്കേജ് `foundry-local-sdk` 2.5.0, PyPI-യിൽ Alpha ആയി വർഗ്ഗീകരിച്ചിരിക്കുന്നു; അതിന് മുമ്പുള്ള 1.2.4 പാക്കേജും Alpha ആയി വർഗ്ഗീകരിച്ചിരിക്കുന്നു. ഈ മാതൃകകൾക്കായി പിൻ ചെയ്ത 2.5.0 പാക്കേജ് ഉപയോഗിക്കുക; ഔദ്യോഗിക പാക്കേജ് മെറ്റാഡാറ്റ GA റിലീസ് സൂചിപ്പിക്കുന്നതുവരെ അതിന്റെ Python API-യെ Alpha എന്ന് വിശേഷിപ്പിക്കുക.
- Foundry Local CLI Microsoft Learn-ൽ Preview ആണ്. ഏറ്റവും പുതിയ CLI റിലീസ് `cli-preview-0.14.0`ആണ്; CLI നിർദ്ദേശങ്ങളെ GA എന്നല്ല, Preview എന്നാണു വിശേഷിപ്പിക്കേണ്ടത്.
- കോഴ്സിലെ Azure ക്ലൗഡ് ഉദാഹരണങ്ങൾ പൊതുവായി ലഭ്യമായ Microsoft Foundry Models v1 OpenAI-അനുയോജ്യ API ഉപയോഗിക്കുന്നു. അടിസ്ഥാന URL ഇങ്ങനെ സജ്ജമാക്കുക `<resource-endpoint>/openai/v1/`; തീയതി ചേർത്ത `api-version` പാരാമീറ്റർ ചേർക്കരുത്. കോഴ്സ് നിലവിൽ ഇത് ഉപയോഗിക്കുന്നില്ല `azure-ai-projects`, അതിനാൽ ഉപയോഗിക്കാത്ത ആശ്രിത ഘടകമായി ഇത് ചേർക്കരുത്.
- കോഴ്സ് പരിതസ്ഥിതികളിലെ OpenAI Python ക്ലയന്റിന്റെ ഏറ്റവും കുറഞ്ഞ പതിപ്പ് `3.68.0`ആണ്. requirements ഫയലുകളിലും notebook ഇൻസ്റ്റാൾ സെല്ലുകളിലും ഈ കുറഞ്ഞ പതിപ്പ് ഒരേപോലെ നിലനിർത്തുക.

ഔദ്യോഗിക നിലാ പരാമർശങ്ങൾ:

- [Foundry Local GA പ്രഖ്യാപനം](https://devblogs.microsoft.com/foundry/foundry-local-ga/)
- [PyPI-യിലെ Foundry Local Python SDK](https://pypi.org/project/foundry-local-sdk/)
- [Foundry Local CLI റഫറൻസ്](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
- [Microsoft Foundry Models v1 API ജീവിതചക്രം](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [PyPI-യിലെ OpenAI Python SDK](https://pypi.org/project/openai/)

## വികസന പ്രവാഹം

### ഉള്ളടക്ക വികസനം

ഈ ശേഖരത്തിൽ പ്രധാനമായും **Markdown വിദ്യാഭ്യാസ ഉള്ളടക്കമാണ്**. മാറ്റങ്ങൾ വരുത്തുമ്പോൾ:

1. തിരുത്തുക `.md` ഉചിതമായ മൊഡ്യൂൾ ഡയറക്ടറികളിലുള്ള ഫയലുകൾ
2. നിലവിലുള്ള ഫോർമാറ്റിംഗ് മാതൃകകൾ പിന്തുടരുക
3. കോഡ് ഉദാഹരണങ്ങൾ കൃത്യവും പരീക്ഷിച്ചതുമാണെന്ന് ഉറപ്പാക്കുക
4. ആവശ്യമെങ്കിൽ അനുബന്ധ വിവർത്തനം ചെയ്ത ഉള്ളടക്കം പുതുക്കുക (അല്ലെങ്കിൽ ഓട്ടോമേഷൻ അത് കൈകാര്യം ചെയ്യട്ടെ)

### മാതൃകാ ആപ്ലിക്കേഷൻ വികസനം

Module08 Python മാതൃകകൾക്കായി (മാതൃകകൾ 01-07, 09-10):
```bash
cd Module08
python samples/01/chat_quickstart.py "Test message"
```

Workshop Python മാതൃകകൾക്കായി:
```bash
cd Workshop/samples/session01
python chat_bootstrap.py "Test message"
```

Electron മാതൃകയ്ക്കായി (മാതൃക 08):
```bash
cd Module08/samples/08
npm run dev  # Development with hot reload
```

### മാതൃകാ ആപ്ലിക്കേഷനുകൾ പരിശോധിക്കൽ

Python മാതൃകകൾക്ക് സ്വയമേവയുള്ള പരിശോധനകളില്ല; അവ പ്രവർത്തിപ്പിച്ച് സാധുത പരിശോധിക്കാം:
```bash
# Test basic chat functionality
python samples/01/chat_quickstart.py "Hello"

# Test with specific model
set MODEL=phi-4-mini
python samples/02/openai_sdk_client.py
```

Electron മാതൃകയ്ക്ക് പരിശോധനാ സൗകര്യമുണ്ട്:
```bash
cd Module08/samples/08
npm test           # Run unit tests
npm run test:e2e   # Run end-to-end tests
npm run lint       # Check code style
```

## പരിശോധനാ നിർദ്ദേശങ്ങൾ

### ഉള്ളടക്ക സാധൂകരണം

ഈ ശേഖരം സ്വയമേവയുള്ള വിവർത്തന പ്രവാഹങ്ങൾ ഉപയോഗിക്കുന്നു. വിവർത്തനങ്ങൾക്ക് മാനുവൽ പരിശോധന ആവശ്യമില്ല.

**ഉള്ളടക്ക മാറ്റങ്ങൾക്കുള്ള മാനുവൽ പരിശോധന:**
1. പ്രിവ്യൂ ചെയ്ത് Markdown റെൻഡറിംഗ് പരിശോധിക്കുക `.md` ഫയലുകൾ
2. എല്ലാ ലിങ്കുകളും ശരിയായ ലക്ഷ്യങ്ങളിലേക്കാണ് പോകുന്നതെന്ന് ഉറപ്പാക്കുക
3. രേഖകളിൽ ഉൾപ്പെടുത്തിയിരിക്കുന്ന കോഡ് സ്നിപ്പെറ്റുകൾ പരിശോധിക്കുക
4. ചിത്രങ്ങൾ ശരിയായി ലോഡ് ചെയ്യുന്നുണ്ടെന്ന് ഉറപ്പാക്കുക

### മാതൃകാ ആപ്ലിക്കേഷൻ പരിശോധന

**Module08/മാതൃകകൾ/08 (Electron ആപ്പ്) സമഗ്രമായ പരിശോധനയുണ്ട്:**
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

**Python മാതൃകകൾ മാനുവലായി പരിശോധിക്കണം:**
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

## കോഡ് ശൈലി മാർഗ്ഗനിർദ്ദേശങ്ങൾ

### Markdown ഉള്ളടക്കം

- തലക്കെട്ടുകളുടെ ഏകീകൃത ശ്രേണി ഉപയോഗിക്കുക (# തലക്കെട്ടിന് ## പ്രധാന വിഭാഗങ്ങൾക്ക് ### ഉപവിഭാഗങ്ങൾക്ക്)
- ഭാഷാ സൂചകങ്ങളുള്ള കോഡ് ബ്ലോക്കുകൾ ഉൾപ്പെടുത്തുക: ```python, ```bash, ```javascript
- പട്ടികകൾ, ലിസ്റ്റുകൾ, ഊന്നൽ എന്നിവയ്ക്ക് നിലവിലുള്ള ഫോർമാറ്റിംഗ് പിന്തുടരുക
- വരികൾ വായിക്കാൻ എളുപ്പമുള്ളതാക്കുക (ഏകദേശം ~80-100 അക്ഷരങ്ങൾ ലക്ഷ്യമിടുക, എന്നാൽ കർശനമായ പരിധിയല്ല)
- дотоод ишлэлд харьцангуй холбоос ашиглах

### Python кодын хэв маяг

- PEP 8 дүрмийг мөрдөх
- Тохиромжтой үед төрлийн тайлбар ашиглах
- Функц болон класст docstring оруулах
- Утга илэрхийлэх хувьсагчийн нэр ашиглах
- Функцийг тодорхой зорилготой, товч байлгах

### JavaScript/Node.js кодын хэв маяг

```bash
# Electron sample follows ESLint configuration
cd Module08/samples/08
npm run lint        # Check for style issues
npm run lint:fix    # Auto-fix style issues
npm run format      # Format with Prettier
```

**Үндсэн дүрмүүд:**
- ESLint тохиргоог жишээ 08-д өгсөн
- Код форматлахад Prettier ашиглах
- Орчин үеийн ES6+ синтакс ашиглах
- Кодын санд байгаа хэв маягийг дагах

## Pull Request-ийн заавар

### Хувь нэмэр оруулах ажлын урсгал

1. **Репозиторыг fork хийх** мөн үүнээс шинэ branch үүсгэх `main`
2. **Өөрчлөлтөө хийх** кодын хэв маягийн удирдамжийг дагаж
3. **Сайтар шалгах** дээрх шалгалтын зааврыг ашиглан
4. **Тодорхой мессежээр commit хийх** conventional commits форматыг дагаж
5. **Өөрийн fork руу push хийх** мөн pull request үүсгэх
6. **Санал хүсэлтэд хариулах** хяналтын үеэр хариуцагчдаас ирсэн

### Branch нэрлэх дүрэм

- `feature/<module>-<description>` - Шинэ боломж эсвэл агуулгад зориулсан
- `fix/<module>-<description>` - Алдаа засварт зориулсан
- `docs/<description>` - Баримт бичгийн сайжруулалтад зориулсан
- `refactor/<description>` - Кодыг дахин бүтцэлэхэд зориулсан

### Commit мессежийн формат

Дагах [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(<scope>): <description>

[optional body]

[optional footer]
```

**Жишээнүүд:**
```
feat(Module08): add intent-based routing notebook
docs(AGENTS): update Foundry Local setup instructions
fix(samples/08): resolve Electron build issue
```

### Гарчгийн формат
```
[ModuleXX] Brief description of change
```
эсвэл
```
[Module08/samples/XX] Description for sample changes
```

### Үйл ажиллагааны дүрэм

Бүх хувь нэмэр оруулагч дараах дүрмийг дагах ёстой [Microsoft Нээлттэй эхийн үйл ажиллагааны дүрэм](https://opensource.microsoft.com/codeofconduct/). Хувь нэмэр оруулахаасаа өмнө [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) баримтыг уншина уу.

### Илгээхээс өмнө

**Агуулгын өөрчлөлтөд:**
- Өөрчилсөн бүх Markdown файлыг урьдчилан харах
- Холбоос болон зураг ажиллаж байгааг шалгах
- Үг үсэг болон дүрмийн алдаа байгаа эсэхийг шалгах

**Жишээ кодын өөрчлөлтөд (Module08/жишээнүүд/08):**
```bash
npm run lint
npm test
```

**Python жишээний өөрчлөлтөд:**
- Жишээ амжилттай ажиллаж байгааг шалгах
- Алдааны боловсруулалт ажиллаж байгааг шалгах
- Foundry Local-тэй нийцтэй эсэхийг шалгах

### Хяналтын үйл явц

- Боловсролын агуулгыг үнэн зөв, ойлгомжтой эсэхээр хянана
- Кодын жишээг ажиллагааны хувьд шалгана
- Орчуулгын шинэчлэлтийг GitHub Actions автоматаар хариуцна

## Орчуулгын систем

**ЧУХАЛ:** Энэ репозитори нь GitHub Actions ашиглан орчуулгыг автоматаар хийдэг.

- Орчуулгууд `/translations/` лавлахад байна (50 гаруй хэл)
- Автоматаар, дараах `co-op-translator.yml` ажлын урсгалаар
- **Орчуулгын файлуудыг ГАРААР засварлаж БОЛОХГҮЙ** - тэдгээрийг дарж бичих болно
- Зөвхөн үндсэн болон модулийн лавлах дахь англи эх файлуудыг засварла
- Push хийхэд орчуулгууд автоматаар үүснэ `main` салбар

## Foundry Local интеграц

Module08-ийн ихэнх жишээг ажиллуулахын тулд Microsoft Foundry Local ажиллаж байх шаардлагатай.

### Суулгалт ба тохиргоо

**Foundry Local-ийг суулгах:**
```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Python SDK суулгах:**
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### Foundry Local-ийг эхлүүлэх
```bash
# Start the runtime and run a small model from the current catalog
foundry run qwen3-0.6b

# Check service status
foundry server status

# List available models
foundry model list
```

### SDK ашиглалт (Python)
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

### Foundry Local-ийг шалгах
```bash
# Service status and endpoint
foundry server status

# List loaded models (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models

# Note: Port is displayed when running 'foundry server status'
```

### Жишээнүүдийн орчны хувьсагчид

Ихэнх жишээнд эдгээр орчны хувьсагчийг ашигладаг:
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

**Тэмдэглэл**: Foundry Local SDK 2.5.0 нь өгөгдмөл байдлаар inference-ийг процесс дотор ажиллуулдаг. OpenAI-тэй нийцтэй HTTP ашигладаг жишээнүүд нэмэлт web үйлчилгээг ил тод эхлүүлж, түүний мэдээлсэн URL-ийг ашиглах ёстой. Каталогийн alias болон боломжтой хувилбарууд нь техник хангамжаас хамаарах бөгөөд цаг хугацааны явцад өөрчлөгдөж болно. Python багцыг Alpha гэж ангилсан; CLI нь Preview төлөвтэй.

## Бүтээх ба байршуулалт

### Агуулгыг байрлуулах

Энэ репозитори нь голчлон баримт бичиг тул агуулгад зориулсан build процесс шаардлагагүй.

### Жишээ аппликейшн бүтээх

**Electron аппликейшн (Module08/жишээнүүд/08):**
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

**Python жишээнүүд:**
Build процесс байхгүй - жишээнүүдийг Python интерпретатороор шууд ажиллуулна.

## Нийтлэг асуудал ба алдааг олж засварлах

> **Зөвлөмж**: Шалгах [GitHub Issues](https://github.com/microsoft/edgeai-for-beginners/issues) мэдэгдэж буй асуудал, шийдлүүдийг үзнэ үү.

### Ноцтой асуудлууд (Блоклох)

#### Foundry Local ажиллахгүй байна
**Асуудал:** Жишээнүүд холболтын алдаатайгаар бүтэлгүйтдэг

**Шийдэл:**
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

### Нийтлэг асуудлууд (Дунд зэрэг)

#### Python виртуал орчны асуудал
**Асуудал:** Модулийг импортлох алдаа

**Шийдэл:**
```bash
# Ensure virtual environment is activated
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

#### Electron бүтээхтэй холбоотой асуудал
**Асуудал:** npm install эсвэл build бүтэлгүйтэх

**Шийдэл:**
```bash
cd Module08/samples/08
# Clean install
npm run clean
rm -rf node_modules package-lock.json
npm install
```

### Ажлын урсгалын асуудлууд (Бага)

#### Орчуулгын ажлын урсгалын зөрчил
**Асуудал:** Орчуулгын PR таны өөрчлөлттэй зөрчилдөх

**Шийдэл:**
- Зөвхөн англи эх файлуудыг засварла
- Орчуулгыг автоматаар боловсруулах ажлын урсгалд даатга
- Зөрчил гарвал `main` орчуулгууд нэгтгэгдсэний дараа салбартаа нэгтгэ

#### Загвар татаж авахад гарсан алдаа
**Асуудал:** Foundry Local загварыг татаж авч чадахгүй

**Шийдэл:**
```bash
# Check internet connectivity
# Clear model cache and retry
foundry cache remove <model-alias>
foundry run <model-alias>

# Check available disk space (models can be 2-16GB)
# Verify firewall settings allow downloads
```

## Нэмэлт нөөцүүд

### Суралцах замууд
- **Анхан шатны зам:** Модулиуд 01-02 (7-9 цаг)
- **Дунд шатны зам:** Модулиуд 03-04 (9-11 цаг)
- **Ахисан түвшний зам:** Модулиуд 05-07 (12-15 цаг)
- **Мэргэжилтний зам:** Модуль 08 (8-10 цаг)
- **Практик семинар:** Семинарын материал (6-8 цаг)

### Модулийн үндсэн агуулга
- **Module01:** EdgeAI-ийн үндсэн ойлголтууд болон бодит хэрэглээний жишээнүүд
- **Module02:** Жижиг хэлний загвар (SLM) бүлгүүд ба архитектурууд
- **Module03:** Локал ба үүлэн байршуулалтын стратеги
- **Module04:** ഒന്നിലധികം ഫ്രെയിംവർക്കുകൾ ഉപയോഗിച്ചുള്ള മോഡൽ ഒപ്റ്റിമൈസേഷൻ (Llama.cpp, Microsoft Olive, OpenVINO, Qualcomm QNN, Apple MLX)
- **Module05:** SLMOps - പ്രൊഡക്ഷൻ പ്രവർത്തനങ്ങൾ
- **Module06:** AI ഏജന്റുകളും ഫംഗ്ഷൻ കോളിംഗും
- **Module07:** പ്ലാറ്റ്‌ഫോം-നിർദ്ദിഷ്ട ഇംപ്ലിമെന്റേഷനുകൾ
- **Module08:** 10 സമഗ്ര സാമ്പിളുകളുള്ള Foundry Local ടൂൾകിറ്റ്

### ബാഹ്യ ആശ്രിത ഘടകങ്ങൾ
- [Microsoft Foundry Local](https://github.com/microsoft/Foundry-Local) - OpenAI-യുമായി പൊരുത്തപ്പെടുന്ന API ഉള്ള ലോക്കൽ AI മോഡൽ റൺടൈം
  - [ഡോക്യുമെന്റേഷൻ](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
  - [Python SDK 2.5.0](https://github.com/microsoft/Foundry-Local/blob/releases/rel-2.5.0/sdk_v2/python/README.md)
  - [JavaScript SDK](https://github.com/microsoft/Foundry-Local/tree/main/sdk/javascript)
- [Llama.cpp](https://github.com/ggml-org/llama.cpp) - ഒപ്റ്റിമൈസേഷൻ ഫ്രെയിംവർക്ക്
- [Microsoft Olive](https://microsoft.github.io/Olive/) - മോഡൽ ഒപ്റ്റിമൈസേഷൻ ടൂൾകിറ്റ്
- [OpenVINO](https://docs.openvino.ai/) - Intel-ന്റെ ഒപ്റ്റിമൈസേഷൻ ടൂൾകിറ്റ്

## പ്രോജക്റ്റ്-നിർദ്ദിഷ്ട കുറിപ്പുകൾ

### Module08 സാമ്പിൾ ആപ്ലിക്കേഷനുകൾ

റിപ്പോസിറ്ററിയിൽ 10 സമഗ്ര സാമ്പിൾ ആപ്ലിക്കേഷനുകൾ ഉൾപ്പെടുന്നു:

1. **01-REST Chat Quickstart** - അടിസ്ഥാന OpenAI SDK ഇന്റഗ്രേഷൻ
2. **02-OpenAI SDK Integration** - വിപുലമായ SDK സവിശേഷതകൾ
3. **03-Model Discovery & Benchmarking** - മോഡൽ താരതമ്യ ഉപകരണങ്ങൾ
4. **04-Chainlit RAG Application** - റിട്രീവൽ-ഓഗ്മെന്റഡ് ജനറേഷൻ
5. **05-Multi-Agent Orchestration** - അടിസ്ഥാന ഏജന്റ് ഏകോപനം
6. **06-Models-as-Tools Router** - ബുദ്ധിപരമായ മോഡൽ റൂട്ടിംഗ്
7. **07-Direct API Client** - ലോ-ലെവൽ API ഇന്റഗ്രേഷൻ
8. **08-Windows 11 Chat App** - നേറ്റീവ് Electron ഡെസ്‌ക്‌ടോപ്പ് ആപ്ലിക്കേഷൻ
9. **09-Advanced Multi-Agent System** - സങ്കീർണ്ണമായ ഏജന്റ് ഓർക്കസ്ട്രേഷൻ
10. **10-Foundry Tools Framework** - LangChain/Semantic Kernel ഇന്റഗ്രേഷൻ

### വർക്ക്‌ഷോപ്പ് സാമ്പിൾ ആപ്ലിക്കേഷനുകൾ

പ്രായോഗിക ഇംപ്ലിമെന്റേഷനുകളുള്ള 6 ഘട്ടംഘട്ടമായ സെഷനുകൾ വർക്ക്‌ഷോപ്പിൽ ഉൾപ്പെടുന്നു:

1. **സെഷൻ 01** - Foundry Local ഇന്റഗ്രേഷനോടുകൂടിയ ചാറ്റ് ബൂട്ട്സ്ട്രാപ്പ്
2. **സെഷൻ 02** - RAGAS ഉപയോഗിച്ചുള്ള RAG പൈപ്പ്‌ലൈനും മൂല്യനിർണയവും
3. **സെഷൻ 03** - ഓപ്പൺ-സോഴ്‌സ് മോഡലുകളുടെ ബെഞ്ച്മാർക്കിംഗ്
4. **സെഷൻ 04** - മോഡൽ താരതമ്യവും തിരഞ്ഞെടുപ്പും
5. **സെഷൻ 05** - മൾട്ടി-ഏജന്റ് ഓർക്കസ്ട്രേഷൻ സിസ്റ്റങ്ങൾ
6. **സെഷൻ 06** - മോഡൽ റൂട്ടിംഗും പൈപ്പ്‌ലൈൻ മാനേജ്മെന്റും

Foundry Local ഉപയോഗിച്ചുള്ള എഡ്ജ് AI വികസനത്തിന്റെ വ്യത്യസ്ത വശങ്ങൾ ഓരോ സാമ്പിളും പ്രദർശിപ്പിക്കുന്നു.

### പ്രകടന പരിഗണനകൾ

- എഡ്ജ് വിന്യാസത്തിനായി SLM-കൾ ഒപ്റ്റിമൈസ് ചെയ്തിരിക്കുന്നു (2-16GB RAM)
- ലോക്കൽ ഇൻഫറൻസ് 50-500ms പ്രതികരണ സമയം നൽകുന്നു
- ക്വാണ്ടൈസേഷൻ സാങ്കേതികവിദ്യകൾ 85% പ്രകടനം നിലനിർത്തിക്കൊണ്ട് വലുപ്പം 75% കുറയ്ക്കുന്നു
- ലോക്കൽ മോഡലുകളുപയോഗിച്ചുള്ള തത്സമയ സംഭാഷണ ശേഷികൾ

### സുരക്ഷയും സ്വകാര്യതയും

- എല്ലാ പ്രോസസ്സിംഗും ലോക്കലായി നടക്കുന്നു - ക്ലൗഡിലേക്ക് ഡാറ്റയൊന്നും അയയ്ക്കുന്നില്ല
- സ്വകാര്യതയ്ക്ക് പ്രാധാന്യമുള്ള ആപ്ലിക്കേഷനുകൾക്ക് അനുയോജ്യം (ആരോഗ്യപരിചരണം, ധനകാര്യം)
- ഡാറ്റാ പരമാധികാര ആവശ്യകതകൾ പാലിക്കുന്നു
- Foundry Local പൂർണ്ണമായും ലോക്കൽ ഹാർഡ്‌വെയറിൽ പ്രവർത്തിക്കുന്നു

## സഹായം നേടുക

### ഡോക്യുമെന്റേഷൻ

- **പ്രധാന README**: [README.md](README.md) - റിപ്പോസിറ്ററിയുടെ അവലോകനവും പഠനപാതകളും
- **പഠന മാർഗ്ഗദർശിക**: [STUDY_GUIDE.md](STUDY_GUIDE.md) - പഠന വിഭവങ്ങളും സമയക്രമവും
- **പിന്തുണ**: [SUPPORT.md](SUPPORT.md) - സഹായം എങ്ങനെ നേടാം
- **സുരക്ഷ**: [SECURITY.md](SECURITY.md) - സുരക്ഷാ പ്രശ്നങ്ങൾ റിപ്പോർട്ട് ചെയ്യൽ

### കമ്മ്യൂണിറ്റി പിന്തുണ

- **GitHub Issues**: [ബഗുകൾ റിപ്പോർട്ട് ചെയ്യുക അല്ലെങ്കിൽ സവിശേഷതകൾ അഭ്യർത്ഥിക്കുക](https://github.com/microsoft/edgeai-for-beginners/issues)
- **GitHub Discussions**: [ചോദ്യങ്ങൾ ചോദിക്കുകയും ആശയങ്ങൾ പങ്കിടുകയും ചെയ്യുക](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **Foundry Local Issues**: [Foundry Local-ലെ സാങ്കേതിക പ്രശ്നങ്ങൾ](https://github.com/microsoft/Foundry-Local/issues)

### ബന്ധപ്പെടുക

- **പരിപാലകർ**: കാണുക [CODEOWNERS](https://github.com/microsoft/edgeai-for-beginners/blob/main/.github/CODEOWNERS)
- **സുരക്ഷാ പ്രശ്നങ്ങൾ**: ഇതിലെ ഉത്തരവാദിത്തപരമായ വെളിപ്പെടുത്തൽ നടപടിക്രമം പിന്തുടരുക [SECURITY.md](SECURITY.md)
- **Microsoft പിന്തുണ**: എന്റർപ്രൈസ് പിന്തുണയ്ക്കായി Microsoft ഉപഭോക്തൃ സേവനവുമായി ബന്ധപ്പെടുക

### അധിക വിഭവങ്ങൾ

- **Microsoft Learn**: [AI, മെഷീൻ ലേണിംഗ് പഠനപാതകൾ](https://learn.microsoft.com/training/browse/?products=ai-services)
- **Foundry Local ഡോക്യുമെന്റേഷൻ**: [ഔദ്യോഗിക ഡോക്സ്](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
- **കമ്മ്യൂണിറ്റി സാമ്പിളുകൾ**: പരിശോധിക്കുക [GitHub Discussions](https://github.com/microsoft/edgeai-for-beginners/discussions) കമ്മ്യൂണിറ്റി സംഭാവനകൾക്കായി

---

**എഡ്ജ് AI വികസനം പഠിപ്പിക്കുന്നതിൽ ശ്രദ്ധ കേന്ദ്രീകരിക്കുന്ന ഒരു വിദ്യാഭ്യാസ റിപ്പോസിറ്ററിയാണിത്. വിദ്യാഭ്യാസ ഉള്ളടക്കം മെച്ചപ്പെടുത്തുന്നതും ചേർക്കുന്നതുമാണ് പ്രധാന സംഭാവനാ രീതി/എഡ്ജ് AI ആശയങ്ങൾ പ്രദർശിപ്പിക്കുന്ന സാമ്പിൾ ആപ്ലിക്കേഷനുകൾ മെച്ചപ്പെടുത്തുക.**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->