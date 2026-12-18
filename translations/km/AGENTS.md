# AGENTS.md

> **មគ្គុទ្ទេសក៍អ្នកអភិវឌ្ឍន៍សម្រាប់ការរួមចំណែកដល់ EdgeAI for Beginners**
> 
> ឯកសារនេះផ្តល់ព័ត៌មានលម្អិតសម្រាប់អ្នកអភិវឌ្ឍន៍ ភ្នាក់ងារ AI និងអ្នករួមចំណែកដែលធ្វើការជាមួយឃ្លាំងនេះ។ វាគ្របដណ្តប់លើការរៀបចំ ដំណើរការអភិវឌ្ឍន៍ ការធ្វើតេស្ត និងការអនុវត្តល្អបំផុត។
> 
> **ធ្វើបច្ចុប្បន្នភាពចុងក្រោយ**: ថ្ងៃទី 12 ខែធ្នូ ឆ្នាំ 2026 | **កំណែឯកសារ**: 3.1

## តារាងមាតិកា

- [ទិដ្ឋភាពទូទៅនៃគម្រោង](#project-overview)
- [រចនាសម្ព័ន្ធឃ្លាំង](#repository-structure)
- [តម្រូវការជាមុន](#prerequisites)
- [ពាក្យបញ្ជារៀបចំ](#setup-commands)
- [ដំណើរការអភិវឌ្ឍន៍](#development-workflow)
- [ការណែនាំអំពីការធ្វើតេស្ត](#testing-instructions)
- [គោលការណ៍ណែនាំអំពីរចនាប័ទ្មកូដ](#code-style-guidelines)
- [គោលការណ៍ណែនាំអំពី Pull Request](#pull-request-guidelines)
- [ប្រព័ន្ធបកប្រែ](#translation-system)
- [ការរួមបញ្ចូល Foundry Local](#foundry-local-integration)
- [ការបង្កើត និងដាក់ឱ្យប្រើប្រាស់](#build-and-deployment)
- [បញ្ហាទូទៅ និងការដោះស្រាយបញ្ហា](#common-issues-and-troubleshooting)
- [ធនធានបន្ថែម](#additional-resources)
- [កំណត់ចំណាំជាក់លាក់របស់គម្រោង](#project-specific-notes)
- [ស្វែងរកជំនួយ](#getting-help)

## ទិដ្ឋភាពទូទៅនៃគម្រោង

EdgeAI for Beginners គឺជាឃ្លាំងសិក្សាដ៏ទូលំទូលាយមួយដែលបង្រៀនអំពីការអភិវឌ្ឍ Edge AI ដោយប្រើ Small Language Models (SLMs)។ វគ្គសិក្សានេះគ្របដណ្តប់លើមូលដ្ឋានគ្រឹះ EdgeAI ការដាក់ឱ្យប្រើប្រាស់ម៉ូដែល បច្ចេកទេសបង្កើនប្រសិទ្ធភាព និងការអនុវត្តដែលត្រៀមរួចជាស្រេចសម្រាប់បរិស្ថានផលិតកម្ម ដោយប្រើ Microsoft Foundry Local និងក្របខណ្ឌ AI ផ្សេងៗ។

**បច្ចេកវិទ្យាសំខាន់ៗ:**
- Python 3.8+ សម្រាប់ឧទាហរណ៍ទូទៅ; Python 3.11+ សម្រាប់ឧទាហរណ៍ Foundry Local SDK
- .NET C# (AI/គំរូ ML)
- JavaScript/Node.js ជាមួយ Electron (សម្រាប់កម្មវិធីកុំព្យូទ័រ)
- Microsoft Foundry Local SDK
- Microsoft Windows ML 
- VSCode AI Toolkit
- OpenAI SDK
- ក្របខណ្ឌ AI៖ LangChain, Semantic Kernel, Chainlit
- ការបង្កើនប្រសិទ្ធភាពម៉ូដែល៖ Llama.cpp, Microsoft Olive, OpenVINO, Apple MLX

**ប្រភេទឃ្លាំង:** ឃ្លាំងមាតិកាអប់រំដែលមាន 8 ម៉ូឌុល និងកម្មវិធីគំរូទូលំទូលាយចំនួន 10

**ស្ថាបត្យកម្ម:** ផ្លូវសិក្សាពហុម៉ូឌុលដែលមានគំរូអនុវត្តជាក់ស្តែង បង្ហាញពីលំនាំនៃការដាក់ឱ្យប្រើប្រាស់ edge AI

## រចនាសម្ព័ន្ធឃ្លាំង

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

## តម្រូវការជាមុន

### ឧបករណ៍ដែលត្រូវការ

- **Python 3.11+** - សម្រាប់គំរូ Foundry Local SDK 2.5.0; ឧទាហរណ៍ផ្សេងទៀតអាចមានតម្រូវការផ្ទាល់ខ្លួន
- **Node.js 16+** - សម្រាប់កម្មវិធីគំរូ Electron
- **Git** - សម្រាប់ការគ្រប់គ្រងកំណែ
- **Microsoft Foundry Local** - សម្រាប់ដំណើរការម៉ូដែល AI ក្នុងម៉ាស៊ីន

### ឧបករណ៍ដែលណែនាំ

- **Visual Studio Code** - ជាមួយផ្នែកបន្ថែម Python, Jupyter និង Pylance
- **Windows Terminal** - សម្រាប់បទពិសោធន៍ប្រើបន្ទាត់ពាក្យបញ្ជាកាន់តែប្រសើរ (អ្នកប្រើ Windows)
- **Docker** - សម្រាប់ការអភិវឌ្ឍក្នុងកុងតឺន័រ (ជាជម្រើស)

### តម្រូវការប្រព័ន្ធ

- **RAM**: យ៉ាងតិច 8GB; ណែនាំ 16GB+ សម្រាប់សេណារីយ៉ូដែលប្រើម៉ូដែលច្រើន
- **ទំហំផ្ទុក**: ទំហំទំនេរ 10GB+ សម្រាប់ម៉ូដែល និងភាពអាស្រ័យ
- **ប្រព័ន្ធប្រតិបត្តិការ**: Windows 10/11, macOS 11+ ឬ Linux (Ubuntu 20.04+)
- **ផ្នែករឹង**: CPU ដែលគាំទ្រ AVX2; GPU (CUDA, Qualcomm NPU) ជាជម្រើស ប៉ុន្តែណែនាំឱ្យប្រើ

### ចំណេះដឹងដែលត្រូវមានជាមុន

- ការយល់ដឹងជាមូលដ្ឋានអំពីការសរសេរកម្មវិធី Python
- ស្គាល់ការប្រើប្រាស់ចំណុចប្រទាក់បន្ទាត់ពាក្យបញ្ជា
- ការយល់ដឹងអំពីគោលគំនិត/AI/ML (សម្រាប់ការអភិវឌ្ឍគំរូ)
- ដំណើរការ Git និងការដាក់ស្នើ pull request

## ពាក្យបញ្ជារៀបចំ

### ការរៀបចំឃ្លាំង

```bash
# Clone the repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners

# No build step required - this is primarily an educational content repository
```

### ការរៀបចំគំរូ Python (គំរូ Module08 និង Workshop)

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

### ការរៀបចំគំរូ Node.js (គំរូ 08 - កម្មវិធីជជែកសម្រាប់ Windows)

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

### ការរៀបចំ Foundry Local

ត្រូវមាន Foundry Local ដើម្បីដំណើរការគំរូ។ ទាញយក និងដំឡើងពីឃ្លាំងផ្លូវការ៖

**ការដំឡើង:**
- **Windows**: `winget install Microsoft.FoundryLocal`
- **macOS**: `brew tap microsoft/foundrylocal && brew install foundrylocal`
- **ដោយដៃ**: ទាញយកពី [ទំព័រ releases](https://github.com/microsoft/Foundry-Local/releases)

**ចាប់ផ្តើមរហ័ស:**
```bash
# Run a small model in the current Foundry Local catalog
foundry run qwen3-0.6b

# List available models
foundry model list

# Check service status
foundry server status
```

**ចំណាំ**: Foundry Local ជ្រើសរើសវ៉ារ្យ៉ង់ម៉ូដែលដែលសមស្របបំផុតដោយស្វ័យប្រវត្តិសម្រាប់ផ្នែករឹងរបស់អ្នក (CUDA GPU, Qualcomm NPU ឬ CPU).

### ស្ថានភាព GA និងការណែនាំអំពី API

- Microsoft បានប្រកាសថា Foundry Local មានស្ថានភាពអាចប្រើជាទូទៅបាន (GA) ប៉ុន្តែកុំសន្មតថា SDK ឬឧបករណ៍នីមួយៗមានវដ្តជីវិតដូចគ្នានោះទេ។ គិតត្រឹម 2026-12-13 កញ្ចប់ Python ចុងក្រោយបំផុត `foundry-local-sdk` 2.5.0 ត្រូវបានចាត់ថ្នាក់ជា Alpha នៅលើ PyPI; កញ្ចប់មុន 1.2.4 ក៏ត្រូវបានចាត់ថ្នាក់ជា Alpha ដែរ។ ប្រើកញ្ចប់ 2.5.0 ដែលបានកំណត់កំណែសម្រាប់គំរូទាំងនេះ ប៉ុន្តែពិពណ៌នា Python API របស់វាថា Alpha រហូតដល់ទិន្នន័យមេតាកញ្ចប់ផ្លូវការបញ្ជាក់ថាមានកំណែ GA។
- Foundry Local CLI មានស្ថានភាព Preview នៅក្នុង Microsoft Learn។ កំណែ CLI ចុងក្រោយបំផុតគឺ `cli-preview-0.14.0`; ពិពណ៌នាការណែនាំអំពី CLI ថា Preview មិនមែន GA ទេ។
- ឧទាហរណ៍ Azure cloud របស់វគ្គសិក្សាប្រើ Microsoft Foundry Models v1 OpenAI-compatible API ដែលមានស្ថានភាព GA។ កំណត់ base URL ទៅ `<resource-endpoint>/openai/v1/`; កុំបន្ថែមប៉ារ៉ាម៉ែត្រ `api-version` ។ បច្ចុប្បន្នវគ្គសិក្សាមិនប្រើ `azure-ai-projects`ទេ ដូច្នេះកុំបន្ថែមវាជាភាពអាស្រ័យដែលមិនបានប្រើ។
- កំណែអប្បបរមារបស់ Python OpenAI client នៅក្នុងបរិស្ថានវគ្គសិក្សាគឺ `3.68.0`។ រក្សាកំណែអប្បបរមានេះឱ្យដូចគ្នានៅក្នុងឯកសារ requirements និងក្រឡាដំឡើងក្នុង notebook។

ឯកសារយោងស្ថានភាពផ្លូវការ៖

- [សេចក្តីប្រកាស Foundry Local GA](https://devblogs.microsoft.com/foundry/foundry-local-ga/)
- [Foundry Local Python SDK នៅលើ PyPI](https://pypi.org/project/foundry-local-sdk/)
- [ឯកសារយោង Foundry Local CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
- [វដ្តជីវិត Microsoft Foundry Models v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [OpenAI Python SDK នៅលើ PyPI](https://pypi.org/project/openai/)

## ដំណើរការអភិវឌ្ឍន៍

### ការអភិវឌ្ឍមាតិកា

ឃ្លាំងនេះមានជាចម្បងនូវ **មាតិកាអប់រំជា Markdown**. នៅពេលធ្វើការផ្លាស់ប្តូរ៖

1. កែសម្រួលឯកសារ `.md` នៅក្នុងថតម៉ូឌុលដែលសមស្រប
2. អនុវត្តតាមទម្រង់ដែលមានស្រាប់
3. ធានាថាឧទាហរណ៍កូដត្រឹមត្រូវ និងបានធ្វើតេស្ត
4. ធ្វើបច្ចុប្បន្នភាពមាតិកាដែលបានបកប្រែដែលពាក់ព័ន្ធ បើចាំបាច់ (ឬទុកឱ្យស្វ័យប្រវត្តិកម្មដោះស្រាយ)

### ការអភិវឌ្ឍកម្មវិធីគំរូ

សម្រាប់គំរូ Python របស់ Module08 (គំរូ 01-07, 09-10):
```bash
cd Module08
python samples/01/chat_quickstart.py "Test message"
```

សម្រាប់គំរូ Python របស់ Workshop៖
```bash
cd Workshop/samples/session01
python chat_bootstrap.py "Test message"
```

សម្រាប់គំរូ Electron (គំរូ 08):
```bash
cd Module08/samples/08
npm run dev  # Development with hot reload
```

### ការធ្វើតេស្តកម្មវិធីគំរូ

គំរូ Python មិនមានការធ្វើតេស្តស្វ័យប្រវត្តិទេ ប៉ុន្តែអាចផ្ទៀងផ្ទាត់ដោយដំណើរការវា៖
```bash
# Test basic chat functionality
python samples/01/chat_quickstart.py "Hello"

# Test with specific model
set MODEL=phi-4-mini
python samples/02/openai_sdk_client.py
```

គំរូ Electron មានហេដ្ឋារចនាសម្ព័ន្ធសម្រាប់ធ្វើតេស្ត៖
```bash
cd Module08/samples/08
npm test           # Run unit tests
npm run test:e2e   # Run end-to-end tests
npm run lint       # Check code style
```

## ការណែនាំអំពីការធ្វើតេស្ត

### ការផ្ទៀងផ្ទាត់មាតិកា

ឃ្លាំងនេះប្រើដំណើរការបកប្រែស្វ័យប្រវត្តិ។ មិនចាំបាច់ធ្វើតេស្តដោយដៃសម្រាប់ការបកប្រែទេ។

**ការផ្ទៀងផ្ទាត់ដោយដៃសម្រាប់ការផ្លាស់ប្តូរមាតិកា:**
1. ពិនិត្យមើលការបង្ហាញ Markdown ដោយមើលជាមុននូវឯកសារ `.md` ឯកសារ
2. ផ្ទៀងផ្ទាត់ថាតំណភ្ជាប់ទាំងអស់ចង្អុលទៅគោលដៅត្រឹមត្រូវ
3. ធ្វើតេស្តកូដខ្លីៗណាមួយដែលមាននៅក្នុងឯកសារ
4. ពិនិត្យថារូបភាពបង្ហាញបានត្រឹមត្រូវ

### ការធ្វើតេស្តកម្មវិធីគំរូ

**គំរូ/Module08/08 (មានការធ្វើតេស្តទូលំទូលាយ) Electron app:**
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

**គំរូ Python គួរត្រូវបានធ្វើតេស្តដោយដៃ:**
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

## គោលការណ៍ណែនាំអំពីរចនាប័ទ្មកូដ

### មាតិកា Markdown

- ប្រើលំដាប់ក្បាលចំណងជើងឱ្យស៊ីសង្វាក់គ្នា (# សម្រាប់ចំណងជើង ## សម្រាប់ផ្នែកសំខាន់ៗ ### សម្រាប់ផ្នែករង)
- បញ្ចូលប្លុកកូដដែលមានការបញ្ជាក់ភាសា៖ ```python, ```bash, ```javascript
- អនុវត្តតាមទម្រង់ដែលមានស្រាប់សម្រាប់តារាង បញ្ជី និងការបន្លិច
- ធ្វើឱ្យបន្ទាត់អត្ថបទងាយអាន (ព្យាយាមកំណត់ប្រវែង ~80-100 តួអក្សរ ប៉ុន្តែមិនតឹងរ៉ឹងទេ)
- ប្រើតំណភ្ជាប់ទាក់ទងសម្រាប់ឯកសារយោងក្នុងឃ្លាំង

### រចនាប័ទ្មកូដ Python

- អនុវត្តតាមអនុសញ្ញា PEP 8
- ប្រើ type hints តាមភាពសមស្រប
- ដាក់ docstrings សម្រាប់មុខងារ និងថ្នាក់
- ប្រើឈ្មោះអថេរដែលមានន័យច្បាស់
- ធ្វើឱ្យមុខងារនីមួយៗមានគោលបំណងច្បាស់ និងសង្ខេប

### JavaScript/រចនាប័ទ្មកូដ Node.js

```bash
# Electron sample follows ESLint configuration
cd Module08/samples/08
npm run lint        # Check for style issues
npm run lint:fix    # Auto-fix style issues
npm run format      # Format with Prettier
```

**អនុសញ្ញាសំខាន់ៗ:**
- មានការកំណត់ ESLint សម្រាប់គំរូ 08
- ប្រើ Prettier ដើម្បីរៀបចំទម្រង់កូដ
- ប្រើវាក្យសម្ព័ន្ធ ES6+ ទំនើប
- អនុវត្តតាមលំនាំដែលមានស្រាប់ក្នុងមូលដ្ឋានកូដ

## គោលការណ៍ណែនាំអំពី Pull Request

### ដំណើរការរួមចំណែក

1. **Fork ឃ្លាំង** ហើយបង្កើត branch ថ្មីពី `main`
2. **ធ្វើការផ្លាស់ប្តូររបស់អ្នក** ដោយអនុវត្តតាមគោលការណ៍ណែនាំអំពីរចនាប័ទ្មកូដ
3. **ធ្វើតេស្តឱ្យបានហ្មត់ចត់** ដោយប្រើការណែនាំអំពីការធ្វើតេស្តខាងលើ
4. **Commit ដោយប្រើសារច្បាស់លាស់** តាមទម្រង់ conventional commits
5. **Push ទៅកាន់ fork របស់អ្នក** ហើយបង្កើត pull request
6. **ឆ្លើយតបនឹងមតិយោបល់** ពីអ្នកថែទាំគម្រោងក្នុងអំឡុងពេលពិនិត្យ

### អនុសញ្ញាដាក់ឈ្មោះ Branch

- `feature/<module>-<description>` - សម្រាប់មុខងារថ្មី ឬមាតិកាថ្មី
- `fix/<module>-<description>` - សម្រាប់ការកែបញ្ហា
- `docs/<description>` - សម្រាប់ការកែលម្អឯកសារ
- `refactor/<description>` - សម្រាប់ការរៀបចំកូដឡើងវិញ

### ទម្រង់សាររបស់ Commit

អនុវត្តតាម [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(<scope>): <description>

[optional body]

[optional footer]
```

**ឧទាហរណ៍:**
```
feat(Module08): add intent-based routing notebook
docs(AGENTS): update Foundry Local setup instructions
fix(samples/08): resolve Electron build issue
```

### ទម្រង់ចំណងជើង
```
[ModuleXX] Brief description of change
```
ឬ
```
[Module08/samples/XX] Description for sample changes
```

### ក្រមសីលធម៌

អ្នករួមចំណែកទាំងអស់ត្រូវអនុវត្តតាម [ក្រមសីលធម៌ប្រភពបើកចំហរបស់ Microsoft](https://opensource.microsoft.com/codeofconduct/)។ សូមអាន [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) មុនពេលរួមចំណែក។

### មុនពេលដាក់ស្នើ

**សម្រាប់ការផ្លាស់ប្តូរមាតិកា:**
- មើលជាមុនឯកសារ Markdown ទាំងអស់ដែលបានកែប្រែ
- ផ្ទៀងផ្ទាត់ថាតំណភ្ជាប់ និងរូបភាពដំណើរការ
- ពិនិត្យកំហុសអក្ខរាវិរុទ្ធ និងវេយ្យាករណ៍

**សម្រាប់ការផ្លាស់ប្តូរកូដគំរូ (គំរូ/Module08/08):**
```bash
npm run lint
npm test
```

**សម្រាប់ការផ្លាស់ប្តូរគំរូ Python:**
- ធ្វើតេស្តថាគំរូដំណើរការបានជោគជ័យ
- ផ្ទៀងផ្ទាត់ថាការដោះស្រាយកំហុសដំណើរការ
- ពិនិត្យភាពឆបគ្នាជាមួយ Foundry Local

### ដំណើរការពិនិត្យ

- ការផ្លាស់ប្តូរមាតិកាអប់រំត្រូវបានពិនិត្យលើភាពត្រឹមត្រូវ និងភាពច្បាស់លាស់
- កូដគំរូត្រូវបានធ្វើតេស្តលើមុខងារ
- ការធ្វើបច្ចុប្បន្នភាពការបកប្រែត្រូវបានគ្រប់គ្រងដោយស្វ័យប្រវត្តិតាមរយៈ GitHub Actions

## ប្រព័ន្ធបកប្រែ

**សំខាន់:** ឃ្លាំងនេះប្រើការបកប្រែស្វ័យប្រវត្តិតាមរយៈ GitHub Actions។

- ការបកប្រែស្ថិតនៅក្នុងថត `/translations/` ថត (ជាង 50 ភាសា)
- ដំណើរការដោយស្វ័យប្រវត្តិតាមរយៈ `co-op-translator.yml` workflow
- **កុំកែសម្រួលឯកសារបកប្រែដោយដៃ** - ព្រោះវានឹងត្រូវបានសរសេរជាន់
- កែសម្រួលតែឯកសារប្រភពជាភាសាអង់គ្លេសនៅថត root និងថតម៉ូឌុលប៉ុណ្ណោះ
- ការបកប្រែត្រូវបានបង្កើតដោយស្វ័យប្រវត្តិនៅពេល push ទៅកាន់ branch `main` branch

## ការរួមបញ្ចូល Foundry Local

គំរូភាគច្រើនរបស់ Module08 ត្រូវការឱ្យ Microsoft Foundry Local កំពុងដំណើរការ។

### ការដំឡើង និងរៀបចំ

**ដំឡើង Foundry Local:**
```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**ដំឡើង Python SDK:**
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### ចាប់ផ្តើម Foundry Local
```bash
# Start the runtime and run a small model from the current catalog
foundry run qwen3-0.6b

# Check service status
foundry server status

# List available models
foundry model list
```

### ការប្រើប្រាស់ SDK (Python)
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

### ផ្ទៀងផ្ទាត់ Foundry Local
```bash
# Service status and endpoint
foundry server status

# List loaded models (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models

# Note: Port is displayed when running 'foundry server status'
```

### អថេរបរិស្ថានសម្រាប់គំរូ

គំរូភាគច្រើនប្រើអថេរបរិស្ថានទាំងនេះ៖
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

**ចំណាំ**: Foundry Local SDK 2.5.0 ដំណើរការ inference នៅក្នុងដំណើរការកម្មវិធីតាមលំនាំដើម។ គំរូដែលប្រើ HTTP ឆបគ្នាជាមួយ OpenAI ត្រូវចាប់ផ្តើមសេវា web ជាជម្រើសដោយច្បាស់ ហើយប្រើ URL ដែលសេវានោះរាយការណ៍។ ឈ្មោះកាត់តាមកាតាឡុក និងវ៉ារ្យ៉ង់ដែលមានអាស្រ័យលើផ្នែករឹង ហើយអាចប្រែប្រួលតាមពេលវេលា។ កញ្ចប់ Python ត្រូវបានចាត់ថ្នាក់ជា Alpha; CLI មានស្ថានភាព Preview។

## ការបង្កើត និងដាក់ឱ្យប្រើប្រាស់

### ការដាក់ឱ្យប្រើប្រាស់មាតិកា

ឃ្លាំងនេះជាចម្បងជាឯកសារប៉ុណ្ណោះ - មិនចាំបាច់មានដំណើរការបង្កើតសម្រាប់មាតិកាទេ។

### ការបង្កើតកម្មវិធីគំរូ

**កម្មវិធី Electron (គំរូ/Module08/08):**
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

**គំរូ Python:**
មិនចាំបាច់មានដំណើរការបង្កើតទេ - ដំណើរការគំរូដោយផ្ទាល់ជាមួយកម្មវិធីបកប្រែ Python។

## បញ្ហាទូទៅ និងការដោះស្រាយបញ្ហា

> **គន្លឹះ**: ពិនិត្យ [បញ្ហា GitHub](https://github.com/microsoft/edgeai-for-beginners/issues) សម្រាប់បញ្ហា និងដំណោះស្រាយដែលគេស្គាល់។

### បញ្ហាធ្ងន់ធ្ងរ (រារាំងការងារ)

#### Foundry Local មិនកំពុងដំណើរការ
**បញ្ហា:** គំរូបរាជ័យដោយសារកំហុសការតភ្ជាប់

**ដំណោះស្រាយ:**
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

### បញ្ហាទូទៅ (កម្រិតមធ្យម)

#### បញ្ហាបរិស្ថាននិម្មិត Python
**បញ្ហា:** កំហុសនាំចូលម៉ូឌុល

**ដំណោះស្រាយ:**
```bash
# Ensure virtual environment is activated
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

#### បញ្ហាការបង្កើត Electron
**បញ្ហា:** ការបរាជ័យ npm install ឬ build

**ដំណោះស្រាយ:**
```bash
cd Module08/samples/08
# Clean install
npm run clean
rm -rf node_modules package-lock.json
npm install
```

### បញ្ហា Workflow (តិចតួច)

#### ជម្លោះក្នុងដំណើរការបកប្រែ
**បញ្ហា:** Pull request បកប្រែមានជម្លោះជាមួយការផ្លាស់ប្តូររបស់អ្នក

**ដំណោះស្រាយ:**
- កែសម្រួលតែឯកសារប្រភពជាភាសាអង់គ្លេសប៉ុណ្ណោះ
- ទុកឱ្យដំណើរការបកប្រែស្វ័យប្រវត្តិដោះស្រាយការបកប្រែ
- ប្រសិនបើមានជម្លោះ សូមបញ្ចូល `main` ទៅក្នុង branch របស់អ្នក បន្ទាប់ពីការបកប្រែត្រូវបានបញ្ចូលរួច

#### ការទាញយកម៉ូដែលបរាជ័យ
**បញ្ហា:** Foundry Local បរាជ័យក្នុងការទាញយកម៉ូដែល

**ដំណោះស្រាយ:**
```bash
# Check internet connectivity
# Clear model cache and retry
foundry cache remove <model-alias>
foundry run <model-alias>

# Check available disk space (models can be 2-16GB)
# Verify firewall settings allow downloads
```

## ធនធានបន្ថែម

### ផ្លូវសិក្សា
- **ផ្លូវអ្នកចាប់ផ្តើម:** ម៉ូឌុល 01-02 (7-9 ម៉ោង)
- **ផ្លូវកម្រិតមធ្យម:** ម៉ូឌុល 03-04 (9-11 ម៉ោង)
- **ផ្លូវកម្រិតខ្ពស់:** ម៉ូឌុល 05-07 (12-15 ម៉ោង)
- **ផ្លូវអ្នកជំនាញ:** ម៉ូឌុល 08 (8-10 ម៉ោង)
- **សិក្ខាសាលាអនុវត្តផ្ទាល់:** សម្ភារៈសិក្ខាសាលា (6-8 ម៉ោង)

### មាតិកាម៉ូឌុលសំខាន់ៗ
- **Module01:** មូលដ្ឋានគ្រឹះ EdgeAI និងករណីសិក្សាពីពិភពពិត
- **Module02:** ម៉ូដែលភាសាតូច (SLM) គ្រួសារ និងស្ថាបត្យកម្ម
- **Module03:** យុទ្ធសាស្ត្រដាក់ឱ្យប្រើប្រាស់ក្នុងម៉ាស៊ីន និងលើ cloud
- **Module04:** ការបង្កើនប្រសិទ្ធភាពម៉ូដែលដោយប្រើក្របខ័ណ្ឌច្រើន (Llama.cpp, Microsoft Olive, OpenVINO, Qualcomm QNN, Apple MLX)
- **Module05:** SLMOps - ប្រតិបត្តិការសម្រាប់បរិស្ថានផលិតកម្ម
- **Module06:** ភ្នាក់ងារ AI និងការហៅមុខងារ
- **Module07:** ការអនុវត្តជាក់លាក់តាមវេទិកា
- **Module08:** ប្រអប់ឧបករណ៍ Foundry Local ជាមួយគំរូទូលំទូលាយចំនួន 10

### ភាពអាស្រ័យខាងក្រៅ
- [Microsoft Foundry Local](https://github.com/microsoft/Foundry-Local) - បរិយាកាសដំណើរការម៉ូដែល AI ក្នុងមូលដ្ឋាន ជាមួយ API ដែលឆបគ្នានឹង OpenAI
  - [ឯកសារណែនាំ](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
  - [Python SDK 2.5.0](https://github.com/microsoft/Foundry-Local/blob/releases/rel-2.5.0/sdk_v2/python/README.md)
  - [JavaScript SDK](https://github.com/microsoft/Foundry-Local/tree/main/sdk/javascript)
- [Llama.cpp](https://github.com/ggml-org/llama.cpp) - ក្របខ័ណ្ឌបង្កើនប្រសិទ្ធភាព
- [Microsoft Olive](https://microsoft.github.io/Olive/) - ប្រអប់ឧបករណ៍បង្កើនប្រសិទ្ធភាពម៉ូដែល
- [OpenVINO](https://docs.openvino.ai/) - ប្រអប់ឧបករណ៍បង្កើនប្រសិទ្ធភាពរបស់ Intel

## កំណត់ចំណាំជាក់លាក់តាមគម្រោង

### កម្មវិធីគំរូ Module08

ឃ្លាំងផ្ទុកនេះមានកម្មវិធីគំរូទូលំទូលាយចំនួន 10៖

1. **01-ចាប់ផ្តើមរហ័សជជែកតាម REST** - ការរួមបញ្ចូល OpenAI SDK កម្រិតមូលដ្ឋាន
2. **02-ការរួមបញ្ចូល OpenAI SDK** - មុខងារ SDK កម្រិតខ្ពស់
3. **03-ការស្វែងរក និងការវាយតម្លៃសមត្ថភាពម៉ូដែល** - ឧបករណ៍ប្រៀបធៀបម៉ូដែល
4. **04-កម្មវិធី RAG ជាមួយ Chainlit** - ការបង្កើតដែលបន្ថែមព័ត៌មានពីការស្វែងរក
5. **05-ការរៀបចំភ្នាក់ងារច្រើន** - ការសម្របសម្រួលភ្នាក់ងារកម្រិតមូលដ្ឋាន
6. **06-រ៉ោតទ័រម៉ូដែលជាឧបករណ៍** - ការកំណត់ទិសដៅម៉ូដែលដោយឆ្លាតវៃ
7. **07-កម្មវិធីភ្ញៀវ API ផ្ទាល់** - ការរួមបញ្ចូល API កម្រិតទាប
8. **08-កម្មវិធីជជែក Windows 11** - កម្មវិធីកុំព្យូទ័រលើតុ Electron ដើម
9. **09-ប្រព័ន្ធភ្នាក់ងារច្រើនកម្រិតខ្ពស់** - ការរៀបចំភ្នាក់ងារស្មុគស្មាញ
10. **10-ក្របខ័ណ្ឌ Foundry Tools** - LangChain/ការរួមបញ្ចូល Semantic Kernel

### កម្មវិធីគំរូសម្រាប់សិក្ខាសាលា

សិក្ខាសាលានេះរួមមានវគ្គបន្តបន្ទាប់គ្នាចំនួន 6 ដែលមានការអនុវត្តជាក់ស្តែង៖

1. **វគ្គ 01** - ការចាប់ផ្តើមជជែកជាមួយការរួមបញ្ចូល Foundry Local
2. **វគ្គ 02** - បំពង់ដំណើរការ RAG និងការវាយតម្លៃដោយប្រើ RAGAS
3. **វគ្គ 03** - ការវាយតម្លៃសមត្ថភាពម៉ូដែលប្រភពបើកចំហ
4. **វគ្គ 04** - ការប្រៀបធៀប និងជ្រើសរើសម៉ូដែល
5. **វគ្គ 05** - ប្រព័ន្ធរៀបចំភ្នាក់ងារច្រើន
6. **វគ្គ 06** - ការកំណត់ទិសដៅម៉ូដែល និងការគ្រប់គ្រងបំពង់ដំណើរការ

គំរូនីមួយៗបង្ហាញពីទិដ្ឋភាពផ្សេងៗនៃការអភិវឌ្ឍ AI លើឧបករណ៍គែម ដោយប្រើ Foundry Local។

### ការពិចារណាអំពីប្រសិទ្ធភាព

- SLM ត្រូវបានបង្កើនប្រសិទ្ធភាពសម្រាប់ការដាក់ឱ្យប្រើលើឧបករណ៍គែម (RAM 2-16GB)
- ការសន្និដ្ឋានក្នុងមូលដ្ឋានផ្តល់ពេលឆ្លើយតប 50-500ms
- បច្ចេកទេសបង្រួមទំហំម៉ូដែលអាចកាត់បន្ថយទំហំបាន 75% ខណៈរក្សាប្រសិទ្ធភាពបាន 85%
- សមត្ថភាពសន្ទនាតាមពេលវេលាជាក់ស្តែងជាមួយម៉ូដែលក្នុងមូលដ្ឋាន

### សុវត្ថិភាព និងភាពឯកជន

- ការដំណើរការទាំងអស់ធ្វើឡើងក្នុងមូលដ្ឋាន - គ្មានទិន្នន័យត្រូវបានផ្ញើទៅក្លោដទេ
- សមស្របសម្រាប់កម្មវិធីដែលមានតម្រូវការការពារភាពឯកជនខ្ពស់ (សុខាភិបាល ហិរញ្ញវត្ថុ)
- បំពេញតាមតម្រូវការអធិបតេយ្យភាពទិន្នន័យ
- Foundry Local ដំណើរការទាំងស្រុងលើផ្នែករឹងក្នុងមូលដ្ឋាន

## ស្វែងរកជំនួយ

### ឯកសារណែនាំ

- **README ចម្បង**: [README.md](README.md) - ទិដ្ឋភាពទូទៅនៃឃ្លាំងផ្ទុក និងផ្លូវសិក្សា
- **សៀវភៅណែនាំការសិក្សា**: [STUDY_GUIDE.md](STUDY_GUIDE.md) - ធនធានសិក្សា និងកាលវិភាគ
- **ជំនួយ**: [SUPPORT.md](SUPPORT.md) - របៀបទទួលបានជំនួយ
- **សុវត្ថិភាព**: [SECURITY.md](SECURITY.md) - រាយការណ៍បញ្ហាសុវត្ថិភាព

### ជំនួយពីសហគមន៍

- **បញ្ហានៅ GitHub**: [រាយការណ៍កំហុស ឬស្នើសុំមុខងារ](https://github.com/microsoft/edgeai-for-beginners/issues)
- **ការពិភាក្សានៅ GitHub**: [សួរសំណួរ និងចែករំលែកគំនិត](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **បញ្ហា Foundry Local**: [បញ្ហាបច្ចេកទេសជាមួយ Foundry Local](https://github.com/microsoft/Foundry-Local/issues)

### ទំនាក់ទំនង

- **អ្នកថែទាំគម្រោង**: មើល [CODEOWNERS](https://github.com/microsoft/edgeai-for-beginners/blob/main/.github/CODEOWNERS)
- **បញ្ហាសុវត្ថិភាព**: អនុវត្តតាមការបង្ហាញព័ត៌មានដោយទទួលខុសត្រូវនៅក្នុង [SECURITY.md](SECURITY.md)
- **ជំនួយពី Microsoft**: សម្រាប់ជំនួយកម្រិតសហគ្រាស សូមទាក់ទងសេវាអតិថិជន Microsoft

### ធនធានបន្ថែម

- **Microsoft Learn**: [ផ្លូវសិក្សា AI និង Machine Learning](https://learn.microsoft.com/training/browse/?products=ai-services)
- **ឯកសារ Foundry Local**: [ឯកសារផ្លូវការ](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
- **គំរូពីសហគមន៍**: ពិនិត្យមើល [ការពិភាក្សានៅ GitHub](https://github.com/microsoft/edgeai-for-beginners/discussions) សម្រាប់ការចូលរួមពីសហគមន៍

---

**នេះជាឃ្លាំងផ្ទុកសម្រាប់ការអប់រំ ដែលផ្តោតលើការបង្រៀនការអភិវឌ្ឍ AI លើឧបករណ៍គែម។ របៀបរួមចំណែកចម្បងគឺការកែលម្អខ្លឹមសារអប់រំ និងការបន្ថែម/និងការកែលម្អកម្មវិធីគំរូដែលបង្ហាញពីគោលគំនិត AI លើឧបករណ៍គែម.**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->