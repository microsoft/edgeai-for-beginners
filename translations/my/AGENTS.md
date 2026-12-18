# AGENTS.md

> **EdgeAI for Beginners တွင် ပါဝင်ကူညီရန် Developer လမ်းညွှန်**
> 
> ဤစာတမ်းတွင် ဤ repository နှင့် လုပ်ဆောင်နေသော developer များ၊ AI agent များနှင့် ပံ့ပိုးကူညီသူများအတွက် ပြည့်စုံသော အချက်အလက်များကို ဖော်ပြထားသည်။ တပ်ဆင်မှု၊ ဖွံ့ဖြိုးရေးလုပ်ငန်းစဉ်များ၊ စမ်းသပ်မှုနှင့် အကောင်းဆုံးကျင့်ထုံးများ ပါဝင်သည်။
> 
> **နောက်ဆုံးပြင်ဆင်သည့်ရက်စွဲ**: ၂၀၂၆ ဒီဇင်ဘာ ၁၂ | **စာတမ်းဗားရှင်း**: 3.1

## မာတိကာ

- [ပရောဂျက်အကျဉ်းချုပ်](#project-overview)
- [Repository ဖွဲ့စည်းပုံ](#repository-structure)
- [လိုအပ်ချက်များ](#prerequisites)
- [တပ်ဆင်မှု အမိန့်များ](#setup-commands)
- [ဖွံ့ဖြိုးရေးလုပ်ငန်းစဉ်](#development-workflow)
- [စမ်းသပ်မှု လမ်းညွှန်ချက်များ](#testing-instructions)
- [ကုဒ်ရေးသားမှုပုံစံ လမ်းညွှန်ချက်များ](#code-style-guidelines)
- [Pull Request လမ်းညွှန်ချက်များ](#pull-request-guidelines)
- [ဘာသာပြန်စနစ်](#translation-system)
- [Foundry Local ပေါင်းစည်းမှု](#foundry-local-integration)
- [တည်ဆောက်ခြင်းနှင့် ဖြန့်ချိခြင်း](#build-and-deployment)
- [အဖြစ်များသော ပြဿနာများနှင့် ဖြေရှင်းနည်းများ](#common-issues-and-troubleshooting)
- [အခြားအရင်းအမြစ်များ](#additional-resources)
- [ပရောဂျက်ဆိုင်ရာ မှတ်စုများ](#project-specific-notes)
- [အကူအညီရယူခြင်း](#getting-help)

## ပရောဂျက်အကျဉ်းချုပ်

EdgeAI for Beginners သည် Small Language Models များဖြင့် Edge AI ဖွံ့ဖြိုးရေးကို သင်ကြားပေးသော ပြည့်စုံသည့် ပညာရေးဆိုင်ရာ repository တစ်ခုဖြစ်သည် (SLM များ)။ သင်တန်းတွင် EdgeAI အခြေခံများ၊ မော်ဒယ်ဖြန့်ချိခြင်း၊ အကောင်းဆုံးဖြစ်အောင် ပြုလုပ်သည့် နည်းစနစ်များနှင့် Microsoft Foundry Local၊ AI framework အမျိုးမျိုးကို အသုံးပြုသော ထုတ်လုပ်မှုပတ်ဝန်းကျင်အဆင်သင့် အကောင်အထည်ဖော်မှုများ ပါဝင်သည်။

**အဓိကနည်းပညာများ:**
- အထွေထွေနမူနာများအတွက် Python 3.8+၊ Foundry Local SDK နမူနာများအတွက် Python 3.11+
- .NET C# (AI/ML နမူနာများ)
- JavaScript/Electron နှင့်အတူ Node.js (desktop အက်ပ်များအတွက်)
- Microsoft Foundry Local SDK
- Microsoft Windows ML 
- VSCode AI Toolkit
- OpenAI SDK
- AI Framework များ: LangChain, Semantic Kernel, Chainlit
- မော်ဒယ်အကောင်းဆုံးဖြစ်အောင် ပြုလုပ်ခြင်း: Llama.cpp, Microsoft Olive, OpenVINO, Apple MLX

**Repository အမျိုးအစား:** မော်ဂျူး ၈ ခုနှင့် ပြည့်စုံသော နမူနာအက်ပ် ၁၀ ခုပါဝင်သည့် ပညာရေးဆိုင်ရာ အကြောင်းအရာ repository

**ဗိသုကာပုံစံ:** Edge AI ဖြန့်ချိမှုပုံစံများကို လက်တွေ့နမူနာများဖြင့် ပြသထားသော မော်ဂျူးစုံ သင်ယူရေးလမ်းကြောင်း

## Repository ဖွဲ့စည်းပုံ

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

## လိုအပ်ချက်များ

### လိုအပ်သော ကိရိယာများ

- **Python 3.11+** - Foundry Local SDK 2.5.0 နမူနာများအတွက်၊ အခြားနမူနာများတွင် သီးခြားလိုအပ်ချက်များ ရှိနိုင်သည်
- **Node.js 16+** - Electron နမူနာအက်ပ်အတွက်
- **Git** - ဗားရှင်းထိန်းချုပ်မှုအတွက်
- **Microsoft Foundry Local** - AI မော်ဒယ်များကို စက်တွင်းတွင် လုပ်ဆောင်ရန်

### အကြံပြုထားသော ကိရိယာများ

- **Visual Studio Code** - Python, Jupyter နှင့် Pylance extension များနှင့်အတူ
- **Windows Terminal** - command line အသုံးပြုမှု ပိုမိုကောင်းမွန်စေရန် (Windows အသုံးပြုသူများ)
- **Docker** - ကွန်တိန်နာအသုံးပြုသည့် ဖွံ့ဖြိုးရေးအတွက် (ရွေးချယ်နိုင်သည်)

### စနစ်လိုအပ်ချက်များ

- **RAM**: အနည်းဆုံး 8GB၊ မော်ဒယ်များစွာ အသုံးပြုမည့်အခြေအနေများအတွက် 16GB+ အကြံပြုသည်
- **သိုလှောင်မှုပမာဏ**: မော်ဒယ်များနှင့် မှီခိုမှုများအတွက် နေရာလွတ် 10GB+
- **OS**: Windows 10/11၊ macOS 11+ သို့မဟုတ် Linux (Ubuntu 20.04+)
- **ဟာ့ဒ်ဝဲ**: AVX2 ပံ့ပိုးမှုရှိသော CPU၊ GPU (CUDA၊ Qualcomm NPU) ရွေးချယ်နိုင်သော်လည်း အကြံပြုသည်

### လိုအပ်သော ဗဟုသုတ

- Python ပရိုဂရမ်ရေးသားခြင်းကို အခြေခံနားလည်မှု
- command-line interface များနှင့် ရင်းနှီးကျွမ်းဝင်မှု
- AI/ML သဘောတရားများကို နားလည်မှု (နမူနာများ ဖန်တီးရန်အတွက်)
- Git လုပ်ငန်းစဉ်များနှင့် pull request လုပ်ထုံးလုပ်နည်းများ

## တပ်ဆင်မှု အမိန့်များ

### Repository တပ်ဆင်ခြင်း

```bash
# Clone the repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners

# No build step required - this is primarily an educational content repository
```

### Python နမူနာ တပ်ဆင်ခြင်း (Module08 နှင့် Workshop နမူနာများ)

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

### Node.js နမူနာ တပ်ဆင်ခြင်း (နမူနာ 08 - Windows Chat အက်ပ်)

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

### Foundry Local တပ်ဆင်ခြင်း

နမူနာများကို လုပ်ဆောင်ရန် Foundry Local လိုအပ်သည်။ တရားဝင် repository မှ ဒေါင်းလုဒ်လုပ်ပြီး တပ်ဆင်ပါ-

**တပ်ဆင်ခြင်း:**
- **Windows**: `winget install Microsoft.FoundryLocal`
- **macOS**: `brew tap microsoft/foundrylocal && brew install foundrylocal`
- **လက်ဖြင့်**: ဒေါင်းလုဒ်လုပ်ရန် [releases စာမျက်နှာ](https://github.com/microsoft/Foundry-Local/releases)

**အမြန်စတင်ခြင်း:**
```bash
# Run a small model in the current Foundry Local catalog
foundry run qwen3-0.6b

# List available models
foundry model list

# Check service status
foundry server status
```

**မှတ်ချက်**: Foundry Local သည် သင့်ဟာ့ဒ်ဝဲအတွက် အသင့်တော်ဆုံး မော်ဒယ်မျိုးကွဲကို အလိုအလျောက် ရွေးချယ်သည် (CUDA GPU၊ Qualcomm NPU သို့မဟုတ် CPU).

### GA အခြေအနေနှင့် API လမ်းညွှန်ချက်

- Microsoft က Foundry Local ကို ယေဘုယျအသုံးပြုနိုင်ကြောင်း ကြေညာခဲ့သော်လည်း SDK သို့မဟုတ် ကိရိယာအားလုံး၏ lifecycle သည် အတူတူပင်ဟု မယူဆပါနှင့်။ 2026-12-13 အထိ နောက်ဆုံးထွက် Python package ကို `foundry-local-sdk` 2.5.0၊ PyPI တွင် Alpha အဖြစ် သတ်မှတ်ထားသည်။ ယခင် 1.2.4 package ကိုလည်း Alpha အဖြစ် သတ်မှတ်ထားသည်။ ဤနမူနာများအတွက် ပုံသေသတ်မှတ်ထားသော 2.5.0 package ကို အသုံးပြုပါ၊ သို့သော် တရားဝင် package metadata တွင် GA ထွက်ရှိမှုကို ဖော်ပြလာသည်အထိ ၎င်း၏ Python API ကို Alpha ဟု ဖော်ပြပါ။
- Foundry Local CLI ကို Microsoft Learn တွင် Preview အဖြစ် သတ်မှတ်ထားသည်။ နောက်ဆုံးထွက် CLI release မှာ `cli-preview-0.14.0`ဖြစ်သည်။ CLI လမ်းညွှန်ချက်များကို GA မဟုတ်ဘဲ Preview ဟု ဖော်ပြပါ။
- သင်တန်း၏ Azure cloud နမူနာများတွင် ယေဘုယျအသုံးပြုနိုင်သော Microsoft Foundry Models v1 OpenAI-compatible API ကို အသုံးပြုသည်။ base URL ကို `<resource-endpoint>/openai/v1/`ဟု သတ်မှတ်ပါ၊ ရက်စွဲပါသော `api-version` parameter ကို မထည့်ပါနှင့်။ သင်တန်းတွင် လက်ရှိ `azure-ai-projects`ကို အသုံးမပြုသဖြင့် အသုံးမပြုသော dependency အဖြစ် မထည့်ပါနှင့်။
- သင်တန်းပတ်ဝန်းကျင်များတွင် Python OpenAI client အတွက် အနည်းဆုံးဗားရှင်းမှာ `3.68.0`ဖြစ်သည်။ requirements ဖိုင်များနှင့် notebook တပ်ဆင်မှုဆဲလ်များအားလုံးတွင် ထိုအနည်းဆုံးဗားရှင်းကို တစ်သမတ်တည်း ထားပါ။

တရားဝင်အခြေအနေကိုးကားချက်များ-

- [Foundry Local GA ကြေညာချက်](https://devblogs.microsoft.com/foundry/foundry-local-ga/)
- [PyPI ရှိ Foundry Local Python SDK](https://pypi.org/project/foundry-local-sdk/)
- [Foundry Local CLI ကိုးကားချက်](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
- [Microsoft Foundry Models v1 API lifecycle](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [PyPI ရှိ OpenAI Python SDK](https://pypi.org/project/openai/)

## ဖွံ့ဖြိုးရေးလုပ်ငန်းစဉ်

### အကြောင်းအရာ ဖန်တီးခြင်း

ဤ repository တွင် အဓိကအားဖြင့် **Markdown ပညာရေးဆိုင်ရာ အကြောင်းအရာများ**. ပါဝင်သည်။ ပြင်ဆင်မှုများ ပြုလုပ်သည့်အခါ-

1. သက်ဆိုင်ရာ မော်ဂျူးလမ်းညွှန်များရှိ `.md` ဖိုင်များကို ပြင်ဆင်ပါ
2. လက်ရှိပုံစံများအတိုင်း လိုက်နာပါ
3. ကုဒ်နမူနာများ တိကျပြီး စမ်းသပ်ထားကြောင်း သေချာပါစေ
4. လိုအပ်ပါက သက်ဆိုင်ရာ ဘာသာပြန်ထားသော အကြောင်းအရာကို ပြင်ဆင်ပါ (သို့မဟုတ် အလိုအလျောက်စနစ်ကို လုပ်ဆောင်စေပါ)

### နမူနာအက်ပ် ဖွံ့ဖြိုးရေး

Module08 Python နမူနာများအတွက် (နမူနာ 01-07၊ 09-10):
```bash
cd Module08
python samples/01/chat_quickstart.py "Test message"
```

Workshop Python နမူနာများအတွက်-
```bash
cd Workshop/samples/session01
python chat_bootstrap.py "Test message"
```

Electron နမူနာအတွက် (နမူနာ 08):
```bash
cd Module08/samples/08
npm run dev  # Development with hot reload
```

### နမူနာအက်ပ်များကို စမ်းသပ်ခြင်း

Python နမူနာများတွင် အလိုအလျောက်စမ်းသပ်မှုများ မရှိသော်လည်း ၎င်းတို့ကို လုပ်ဆောင်ခြင်းဖြင့် စစ်ဆေးနိုင်သည်-
```bash
# Test basic chat functionality
python samples/01/chat_quickstart.py "Hello"

# Test with specific model
set MODEL=phi-4-mini
python samples/02/openai_sdk_client.py
```

Electron နမူနာတွင် စမ်းသပ်မှုအခြေခံအဆောက်အအုံ ပါဝင်သည်-
```bash
cd Module08/samples/08
npm test           # Run unit tests
npm run test:e2e   # Run end-to-end tests
npm run lint       # Check code style
```

## စမ်းသပ်မှု လမ်းညွှန်ချက်များ

### အကြောင်းအရာ စစ်ဆေးအတည်ပြုခြင်း

ဤ repository တွင် အလိုအလျောက် ဘာသာပြန်လုပ်ငန်းစဉ်များကို အသုံးပြုသည်။ ဘာသာပြန်ချက်များအတွက် လက်ဖြင့်စမ်းသပ်ရန် မလိုအပ်ပါ။

**အကြောင်းအရာပြင်ဆင်မှုများအတွက် လက်ဖြင့်စစ်ဆေးခြင်း:**
1. အစမ်းကြည့်ရှုခြင်းဖြင့် Markdown ပုံဖော်မှုကို ပြန်လည်စစ်ဆေးပါ `.md` ဖိုင်များ
2. လင့်ခ်အားလုံးသည် မှန်ကန်သောနေရာများသို့ ညွှန်ကြောင်း အတည်ပြုပါ
3. စာတမ်းတွင် ပါဝင်သော ကုဒ်အတိုအထွာများကို စမ်းသပ်ပါ
4. ပုံများ မှန်ကန်စွာ ပေါ်လာကြောင်း စစ်ဆေးပါ

### နမူနာအက်ပ် စမ်းသပ်ခြင်း

**Module08/နမူနာများ/08 (Electron အက်ပ်) တွင် ပြည့်စုံသော စမ်းသပ်မှုများ ပါဝင်သည်:**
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

**Python နမူနာများကို လက်ဖြင့် စမ်းသပ်သင့်သည်:**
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

## ကုဒ်ရေးသားမှုပုံစံ လမ်းညွှန်ချက်များ

### Markdown အကြောင်းအရာ

- ခေါင်းစဉ်အဆင့်ဆင့်ကို တစ်သမတ်တည်း အသုံးပြုပါ (# ခေါင်းစဉ်အတွက် ## အဓိကကဏ္ဍများအတွက် ### ကဏ္ဍခွဲများအတွက်)
- ဘာသာစကားသတ်မှတ်ချက် ပါဝင်သော ကုဒ်ဘလောက်များ ထည့်ပါ- ```python, ```bash၊ ```javascript
- ဇယားများ၊ စာရင်းများနှင့် အလေးပေးဖော်ပြမှုများအတွက် လက်ရှိပုံစံကို လိုက်နာပါ
- စာကြောင်းများကို ဖတ်ရလွယ်ကူအောင် ထားပါ (အက္ခရာ ~80-100 လုံးခန့် ရည်မှန်းပါ၊ သို့သော် တင်းကျပ်သော ကန့်သတ်ချက် မဟုတ်ပါ)
- အတွင်းပိုင်းကိုးကားချက်များအတွက် relative link များကို အသုံးပြုပါ

### Python ကုဒ်ရေးသားမှုပုံစံ

- PEP 8 စည်းမျဉ်းများကို လိုက်နာပါ
- သင့်လျော်သည့်နေရာများတွင် type hint များ အသုံးပြုပါ
- function များနှင့် class များအတွက် docstring များ ထည့်ပါ
- အဓိပ္ပာယ်ရှိသော variable အမည်များကို အသုံးပြုပါ
- function များကို သီးသန့်လုပ်ဆောင်ချက်ရှိပြီး တိုတောင်းစွာ ထားပါ

### JavaScript/Node.js ကုဒ်ရေးသားမှုပုံစံ

```bash
# Electron sample follows ESLint configuration
cd Module08/samples/08
npm run lint        # Check for style issues
npm run lint:fix    # Auto-fix style issues
npm run format      # Format with Prettier
```

**အဓိကစည်းမျဉ်းများ:**
- နမူနာ 08 တွင် ESLint configuration ပေးထားသည်
- ကုဒ်ပုံစံချရန် Prettier ကို အသုံးပြုပါ
- ခေတ်မီ ES6+ syntax ကို အသုံးပြုပါ
- codebase ရှိ လက်ရှိပုံစံများကို လိုက်နာပါ

## Pull Request လမ်းညွှန်ချက်များ

### ပံ့ပိုးကူညီမှု လုပ်ငန်းစဉ်

1. **repository ကို fork လုပ်ပါ** မှ branch အသစ်တစ်ခု ဖန်တီးပါ `main`
2. **သင်၏ ပြင်ဆင်မှုများကို ပြုလုပ်ပါ** ကုဒ်ရေးသားမှုပုံစံ လမ်းညွှန်ချက်များကို လိုက်နာ၍
3. **သေချာစွာ စမ်းသပ်ပါ** အထက်ပါ စမ်းသပ်မှုလမ်းညွှန်ချက်များကို အသုံးပြု၍
4. **ရှင်းလင်းသော မက်ဆေ့ချ်များဖြင့် commit လုပ်ပါ** conventional commits ပုံစံအတိုင်း
5. **သင်၏ fork သို့ push လုပ်ပါ** pull request တစ်ခု ဖန်တီးပါ
6. **အကြံပြုချက်များကို တုံ့ပြန်ပါ** ပြန်လည်သုံးသပ်နေစဉ် ထိန်းသိမ်းသူများထံမှ ရရှိသော

### Branch အမည်ပေးခြင်း စည်းမျဉ်း

- `feature/<module>-<description>` - အင်္ဂါရပ်အသစ်များ သို့မဟုတ် အကြောင်းအရာအသစ်များအတွက်
- `fix/<module>-<description>` - ချို့ယွင်းချက်ပြင်ဆင်မှုများအတွက်
- `docs/<description>` - စာတမ်းပြုပြင်မွမ်းမံမှုများအတွက်
- `refactor/<description>` - ကုဒ်ပြန်လည်ဖွဲ့စည်းမှုအတွက်

### Commit မက်ဆေ့ချ်ပုံစံ

လိုက်နာပါ [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(<scope>): <description>

[optional body]

[optional footer]
```

**ဥပမာများ:**
```
feat(Module08): add intent-based routing notebook
docs(AGENTS): update Foundry Local setup instructions
fix(samples/08): resolve Electron build issue
```

### ခေါင်းစဉ်ပုံစံ
```
[ModuleXX] Brief description of change
```
သို့မဟုတ်
```
[Module08/samples/XX] Description for sample changes
```

### ကျင့်ဝတ်စည်းမျဉ်း

ပါဝင်ကူညီသူအားလုံးသည် အောက်ပါစည်းမျဉ်းကို လိုက်နာရမည် [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/)။ ပါဝင်ကူညီခြင်းမပြုမီ [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) ကို ပြန်လည်ဖတ်ရှုပါ။

### မတင်သွင်းမီ

**အကြောင်းအရာပြင်ဆင်မှုများအတွက်:**
- ပြင်ဆင်ထားသော Markdown ဖိုင်အားလုံးကို အစမ်းကြည့်ပါ
- လင့်ခ်များနှင့် ပုံများ အလုပ်လုပ်ကြောင်း အတည်ပြုပါ
- စာလုံးပေါင်းနှင့် သဒ္ဒါအမှားများ ရှိမရှိ စစ်ဆေးပါ

**နမူနာကုဒ် ပြင်ဆင်မှုများအတွက် (Module08/နမူနာများ/08):**
```bash
npm run lint
npm test
```

**Python နမူနာပြင်ဆင်မှုများအတွက်:**
- နမူနာသည် အောင်မြင်စွာ လုပ်ဆောင်ကြောင်း စမ်းသပ်ပါ
- အမှားကိုင်တွယ်မှု အလုပ်လုပ်ကြောင်း အတည်ပြုပါ
- Foundry Local နှင့် ကိုက်ညီမှုကို စစ်ဆေးပါ

### ပြန်လည်သုံးသပ်မှု လုပ်ငန်းစဉ်

- ပညာရေးဆိုင်ရာ အကြောင်းအရာပြင်ဆင်မှုများကို တိကျမှုနှင့် ရှင်းလင်းမှုအတွက် ပြန်လည်သုံးသပ်သည်
- ကုဒ်နမူနာများ၏ လုပ်ဆောင်နိုင်မှုကို စမ်းသပ်သည်
- ဘာသာပြန်မွမ်းမံမှုများကို GitHub Actions က အလိုအလျောက် ကိုင်တွယ်သည်

## ဘာသာပြန်စနစ်

**အရေးကြီးသည်:** ဤ repository တွင် GitHub Actions မှတစ်ဆင့် အလိုအလျောက် ဘာသာပြန်ခြင်းကို အသုံးပြုသည်။

- ဘာသာပြန်ချက်များကို `/translations/` လမ်းညွှန်ထဲတွင် ထည့်ထားသည် (ဘာသာစကား ၅၀ ကျော်)
- အလိုအလျောက် လုပ်ဆောင်သည်။ `co-op-translator.yml` လုပ်ငန်းစဉ်မှတစ်ဆင့်
- **ဘာသာပြန်ဖိုင်များကို ကိုယ်တိုင် မပြင်ဆင်ပါနှင့်** - ၎င်းတို့ကို အစားထိုးသွားမည်
- root နှင့် module လမ်းညွှန်များရှိ အင်္ဂလိပ်ရင်းမြစ်ဖိုင်များကိုသာ ပြင်ဆင်ပါ
- ဘာသာပြန်ချက်များကို push လုပ်သည့်အခါ အလိုအလျောက် ထုတ်လုပ်ပေးသည် `main` branch သို့

## Foundry Local ပေါင်းစည်းမှု

Module08 နမူနာအများစုကို လုပ်ဆောင်ရန် Microsoft Foundry Local ကို လုပ်ဆောင်နေစေရန် လိုအပ်သည်။

### တပ်ဆင်ခြင်းနှင့် စတင်ပြင်ဆင်ခြင်း

**Foundry Local ကို တပ်ဆင်ပါ:**
```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Python SDK ကို တပ်ဆင်ပါ:**
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### Foundry Local ကို စတင်ခြင်း
```bash
# Start the runtime and run a small model from the current catalog
foundry run qwen3-0.6b

# Check service status
foundry server status

# List available models
foundry model list
```

### SDK အသုံးပြုမှု (Python)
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

### Foundry Local ကို စစ်ဆေးအတည်ပြုခြင်း
```bash
# Service status and endpoint
foundry server status

# List loaded models (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models

# Note: Port is displayed when running 'foundry server status'
```

### နမူနာများအတွက် ပတ်ဝန်းကျင်ကိန်းရှင်များ

နမူနာအများစုတွင် ဤပတ်ဝန်းကျင်ကိန်းရှင်များကို အသုံးပြုသည်-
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

**မှတ်ချက်**: Foundry Local SDK 2.5.0 သည် ပုံမှန်အားဖြင့် inference ကို လုပ်ငန်းစဉ်အတွင်းတွင် လုပ်ဆောင်သည်။ OpenAI-compatible HTTP ကို အသုံးပြုသော နမူနာများသည် ရွေးချယ်နိုင်သော web service ကို အတိအလင်း စတင်ပြီး ၎င်းက ဖော်ပြပေးသော URL ကို အသုံးပြုရမည်။ Catalog alias များနှင့် ရရှိနိုင်သော variant များသည် ဟာ့ဒ်ဝဲပေါ်မူတည်ပြီး အချိန်နှင့်အမျှ ပြောင်းလဲနိုင်သည်။ Python package ကို Alpha အဖြစ် သတ်မှတ်ထားပြီး CLI ကို Preview အဖြစ် သတ်မှတ်ထားသည်။

## တည်ဆောက်ခြင်းနှင့် ဖြန့်ချိခြင်း

### အကြောင်းအရာ ဖြန့်ချိခြင်း

ဤ repository သည် အဓိကအားဖြင့် စာတမ်းများဖြစ်သောကြောင့် အကြောင်းအရာအတွက် build လုပ်ငန်းစဉ် မလိုအပ်ပါ။

### နမူနာအက်ပ် တည်ဆောက်ခြင်း

**Electron အက်ပ် (Module08/နမူနာများ/08):**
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

**Python နမူနာများ:**
Build လုပ်ငန်းစဉ် မလိုအပ်ပါ - နမူနာများကို Python interpreter ဖြင့် တိုက်ရိုက်လုပ်ဆောင်သည်။

## အဖြစ်များသော ပြဿနာများနှင့် ဖြေရှင်းနည်းများ

> **အကြံပြုချက်**: စစ်ဆေးပါ [GitHub Issues](https://github.com/microsoft/edgeai-for-beginners/issues) တွင် သိရှိထားသော ပြဿနာများနှင့် ဖြေရှင်းနည်းများကို ကြည့်ပါ။

### အရေးကြီးသော ပြဿနာများ (လုပ်ငန်းပိတ်ဆို့စေသော)

#### Foundry Local လုပ်ဆောင်မနေခြင်း
**ပြဿနာ:** ချိတ်ဆက်မှုအမှားများကြောင့် နမူနာများ မအောင်မြင်ခြင်း

**ဖြေရှင်းနည်း:**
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

### အဖြစ်များသော ပြဿနာများ (အလယ်အလတ်)

#### Python Virtual Environment ပြဿနာများ
**ပြဿနာ:** မော်ဂျူးတင်သွင်းမှု အမှားများ

**ဖြေရှင်းနည်း:**
```bash
# Ensure virtual environment is activated
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

#### Electron Build ပြဿနာများ
**ပြဿနာ:** npm install သို့မဟုတ် build မအောင်မြင်ခြင်း

**ဖြေရှင်းနည်း:**
```bash
cd Module08/samples/08
# Clean install
npm run clean
rm -rf node_modules package-lock.json
npm install
```

### လုပ်ငန်းစဉ်ဆိုင်ရာ ပြဿနာများ (အသေးစား)

#### ဘာသာပြန်လုပ်ငန်းစဉ် ပဋိပက္ခများ
**ပြဿနာ:** ဘာသာပြန် PR သည် သင်၏ ပြင်ဆင်မှုများနှင့် ပဋိပက္ခဖြစ်ခြင်း

**ဖြေရှင်းနည်း:**
- အင်္ဂလိပ်ရင်းမြစ်ဖိုင်များကိုသာ ပြင်ဆင်ပါ
- ဘာသာပြန်လုပ်ငန်းစဉ်ကို အလိုအလျောက်စနစ်က ကိုင်တွယ်စေပါ
- ပဋိပက္ခဖြစ်ပါက ဘာသာပြန်ချက်များ merge လုပ်ပြီးနောက် `main` ကို သင်၏ branch ထဲသို့ merge လုပ်ပါ

#### မော်ဒယ်ဒေါင်းလုဒ် မအောင်မြင်ခြင်း
**ပြဿနာ:** Foundry Local က မော်ဒယ်များကို ဒေါင်းလုဒ်လုပ်ရန် မအောင်မြင်ခြင်း

**ဖြေရှင်းနည်း:**
```bash
# Check internet connectivity
# Clear model cache and retry
foundry cache remove <model-alias>
foundry run <model-alias>

# Check available disk space (models can be 2-16GB)
# Verify firewall settings allow downloads
```

## အခြားအရင်းအမြစ်များ

### သင်ယူရေးလမ်းကြောင်းများ
- **အစပြုသူ လမ်းကြောင်း:** မော်ဂျူး 01-02 (7-9 နာရီ)
- **အလယ်အလတ် လမ်းကြောင်း:** မော်ဂျူး 03-04 (9-11 နာရီ)
- **အဆင့်မြင့် လမ်းကြောင်း:** မော်ဂျူး 05-07 (12-15 နာရီ)
- **ကျွမ်းကျင်သူ လမ်းကြောင်း:** မော်ဂျူး 08 (8-10 နာရီ)
- **လက်တွေ့ Workshop:** Workshop ပစ္စည်းများ (6-8 နာရီ)

### မော်ဂျူးအလိုက် အဓိကအကြောင်းအရာ
- **Module01:** EdgeAI အခြေခံများနှင့် လက်တွေ့လုပ်ငန်းခွင် ဖြစ်ရပ်လေ့လာမှုများ
- **Module02:** Small Language Model (SLM) မိသားစုများနှင့် ဗိသုကာပုံစံများ
- **Module03:** စက်တွင်းနှင့် cloud ဖြန့်ချိရေး မဟာဗျူဟာများ
- **Module04:** framework မျိုးစုံဖြင့် မော်ဒယ်ကို အကောင်းဆုံးဖြစ်အောင် ပြုပြင်ခြင်း (Llama.cpp, Microsoft Olive, OpenVINO, Qualcomm QNN, Apple MLX)
- **Module05:** SLMOps - ထုတ်လုပ်မှုပတ်ဝန်းကျင် လုပ်ငန်းဆောင်ရွက်မှုများ
- **Module06:** AI agent များနှင့် function calling
- **Module07:** ပလက်ဖောင်းအလိုက် အကောင်အထည်ဖော်မှုများ
- **Module08:** နမူနာ ၁၀ ခုပါဝင်သည့် ပြည့်စုံသော Foundry Local toolkit

### ပြင်ပမှီခိုမှုများ
- [Microsoft Foundry Local](https://github.com/microsoft/Foundry-Local) - OpenAI နှင့် ကိုက်ညီသော API ပါဝင်သည့် ဒေသတွင်း AI မော်ဒယ် runtime
  - [စာရွက်စာတမ်းများ](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
  - [Python SDK 2.5.0](https://github.com/microsoft/Foundry-Local/blob/releases/rel-2.5.0/sdk_v2/python/README.md)
  - [JavaScript SDK](https://github.com/microsoft/Foundry-Local/tree/main/sdk/javascript)
- [Llama.cpp](https://github.com/ggml-org/llama.cpp) - အကောင်းဆုံးဖြစ်အောင် ပြုပြင်သည့် framework
- [Microsoft Olive](https://microsoft.github.io/Olive/) - မော်ဒယ်အကောင်းဆုံးဖြစ်အောင် ပြုပြင်သည့် toolkit
- [OpenVINO](https://docs.openvino.ai/) - Intel ၏ အကောင်းဆုံးဖြစ်အောင် ပြုပြင်သည့် toolkit

## ပရောဂျက်အလိုက် မှတ်စုများ

### Module08 နမူနာအက်ပ်များ

ဤ repository တွင် ပြည့်စုံသော နမူနာအက်ပ် ၁၀ ခု ပါဝင်သည်-

1. **01-REST Chat Quickstart** - အခြေခံ OpenAI SDK ပေါင်းစည်းအသုံးပြုမှု
2. **02-OpenAI SDK Integration** - အဆင့်မြင့် SDK လုပ်ဆောင်ချက်များ
3. **03-Model Discovery & Benchmarking** - မော်ဒယ်နှိုင်းယှဉ်ရေး ကိရိယာများ
4. **04-Chainlit RAG Application** - ရှာဖွေမှုဖြင့် ဖြည့်စွက်ထုတ်လုပ်ခြင်း
5. **05-Multi-Agent Orchestration** - အခြေခံ agent ညှိနှိုင်းဆောင်ရွက်မှု
6. **06-Models-as-Tools Router** - ဉာဏ်ရည်ထက်မြက်သော မော်ဒယ်လမ်းကြောင်းသတ်မှတ်မှု
7. **07-Direct API Client** - အဆင့်နိမ့် API ပေါင်းစည်းအသုံးပြုမှု
8. **08-Windows 11 Chat App** - မူရင်း Electron desktop အက်ပ်
9. **09-Advanced Multi-Agent System** - ရှုပ်ထွေးသော agent ညှိနှိုင်းဆောင်ရွက်မှု
10. **10-Foundry Tools Framework** - LangChain/Semantic Kernel ပေါင်းစည်းအသုံးပြုမှု

### အလုပ်ရုံဆွေးနွေးပွဲ နမူနာအက်ပ်များ

အလုပ်ရုံဆွေးနွေးပွဲတွင် လက်တွေ့အကောင်အထည်ဖော်မှုများပါဝင်သော အဆင့်ဆင့်လေ့လာသည့် သင်ခန်းစာ ၆ ခု ပါဝင်သည်-

1. **Session 01** - Foundry Local ပေါင်းစည်းအသုံးပြုထားသော ချတ်စနစ် စတင်တည်ဆောက်ခြင်း
2. **Session 02** - RAGAS ဖြင့် RAG pipeline နှင့် အကဲဖြတ်မှု
3. **Session 03** - open-source မော်ဒယ်များကို benchmark ပြုလုပ်ခြင်း
4. **Session 04** - မော်ဒယ်နှိုင်းယှဉ်ခြင်းနှင့် ရွေးချယ်ခြင်း
5. **Session 05** - multi-agent ညှိနှိုင်းဆောင်ရွက်မှု စနစ်များ
6. **Session 06** - မော်ဒယ်လမ်းကြောင်းသတ်မှတ်မှုနှင့် pipeline စီမံခန့်ခွဲမှု

နမူနာတစ်ခုစီသည် Foundry Local ဖြင့် edge AI ဖွံ့ဖြိုးတည်ဆောက်မှု၏ မတူညီသော အပိုင်းများကို ပြသသည်။

### စွမ်းဆောင်ရည်ဆိုင်ရာ ထည့်သွင်းစဉ်းစားချက်များ

- SLM များကို edge တွင် အသုံးပြုရန် အကောင်းဆုံးဖြစ်အောင် ပြုပြင်ထားသည် (RAM 2-16GB)
- ဒေသတွင်း inference ဖြင့် တုံ့ပြန်ချိန် 50-500ms ရရှိနိုင်သည်
- Quantization နည်းပညာများဖြင့် စွမ်းဆောင်ရည်၏ 85% ကို ထိန်းသိမ်းထားစဉ် အရွယ်အစားကို 75% လျှော့ချနိုင်သည်
- ဒေသတွင်းမော်ဒယ်များဖြင့် အချိန်နှင့်တစ်ပြေးညီ စကားပြောဆိုနိုင်စွမ်း

### လုံခြုံရေးနှင့် ကိုယ်ရေးအချက်အလက် ကာကွယ်ရေး

- လုပ်ဆောင်မှုအားလုံးကို ဒေသတွင်းတွင် ပြုလုပ်သည် - cloud သို့ ဒေတာမပို့ပါ
- ကိုယ်ရေးအချက်အလက် အထူးကာကွယ်ရန်လိုအပ်သည့် အက်ပ်များအတွက် သင့်လျော်သည် (ကျန်းမာရေးစောင့်ရှောက်မှု၊ ဘဏ္ဍာရေး)
- ဒေတာအချုပ်အခြာအာဏာဆိုင်ရာ လိုအပ်ချက်များကို ဖြည့်ဆည်းပေးသည်
- Foundry Local သည် ဒေသတွင်း hardware ပေါ်တွင်သာ အပြည့်အဝ လုပ်ဆောင်သည်

## အကူအညီရယူခြင်း

### စာရွက်စာတမ်းများ

- **ပင်မ README**: [README.md](README.md) - Repository အကျဉ်းချုပ်နှင့် လေ့လာရေးလမ်းကြောင်းများ
- **လေ့လာမှုလမ်းညွှန်**: [STUDY_GUIDE.md](STUDY_GUIDE.md) - လေ့လာရေးရင်းမြစ်များနှင့် အချိန်ဇယား
- **အကူအညီ**: [SUPPORT.md](SUPPORT.md) - အကူအညီရယူနည်း
- **လုံခြုံရေး**: [SECURITY.md](SECURITY.md) - လုံခြုံရေးပြဿနာများကို တင်ပြခြင်း

### အသိုင်းအဝိုင်း၏ အကူအညီ

- **GitHub Issues**: [ချို့ယွင်းချက်များကို တင်ပြပါ သို့မဟုတ် လုပ်ဆောင်ချက်များ တောင်းဆိုပါ](https://github.com/microsoft/edgeai-for-beginners/issues)
- **GitHub Discussions**: [မေးခွန်းများမေးပြီး အကြံဉာဏ်များ မျှဝေပါ](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **Foundry Local Issues**: [Foundry Local နှင့်ပတ်သက်သော နည်းပညာပိုင်းဆိုင်ရာ ပြဿနာများ](https://github.com/microsoft/Foundry-Local/issues)

### ဆက်သွယ်ရန်

- **ထိန်းသိမ်းသူများ**: ကြည့်ရန် [CODEOWNERS](https://github.com/microsoft/edgeai-for-beginners/blob/main/.github/CODEOWNERS)
- **လုံခြုံရေးပြဿနာများ**: ဤနေရာရှိ တာဝန်ယူမှုရှိသော ထုတ်ဖော်တင်ပြမှု လုပ်ထုံးလုပ်နည်းကို လိုက်နာပါ [SECURITY.md](SECURITY.md)
- **Microsoft အကူအညီ**: လုပ်ငန်းသုံး အကူအညီအတွက် Microsoft ဖောက်သည်ဝန်ဆောင်မှုကို ဆက်သွယ်ပါ

### ထပ်ဆောင်းရင်းမြစ်များ

- **Microsoft Learn**: [AI နှင့် Machine Learning လေ့လာရေးလမ်းကြောင်းများ](https://learn.microsoft.com/training/browse/?products=ai-services)
- **Foundry Local စာရွက်စာတမ်းများ**: [တရားဝင်စာရွက်စာတမ်းများ](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
- **အသိုင်းအဝိုင်း နမူနာများ**: ကြည့်ရှုရန် [GitHub Discussions](https://github.com/microsoft/edgeai-for-beginners/discussions) အသိုင်းအဝိုင်း၏ ပံ့ပိုးထည့်ဝင်မှုများကို ကြည့်ရှုရန်

---

**ဤသည် Edge AI ဖွံ့ဖြိုးတည်ဆောက်မှုကို သင်ကြားပေးရန် အဓိကထားသော ပညာရေးဆိုင်ရာ repository ဖြစ်သည်။ အဓိက ပံ့ပိုးမှုပုံစံမှာ ပညာရေးဆိုင်ရာ အကြောင်းအရာများကို ပိုမိုကောင်းမွန်အောင် ပြုလုပ်ခြင်းနှင့်/Edge AI အယူအဆများကို ပြသသည့် နမူနာအက်ပ်များကို ထပ်မံတိုးချဲ့ခြင်းဖြစ်သည်.**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->