# AGENTS.md

> **தொடக்கநிலையாளர்களுக்கான EdgeAI-யில் பங்களிப்பதற்கான டெவலப்பர் வழிகாட்டி**
> 
> இந்த ஆவணம், இந்தக் களஞ்சியத்துடன் பணிபுரியும் டெவலப்பர்கள், AI முகவர்கள் மற்றும் பங்களிப்பாளர்களுக்கான விரிவான தகவல்களை வழங்குகிறது. அமைப்பு, மேம்பாட்டுப் பணிச்சுற்றுகள், சோதனை மற்றும் சிறந்த நடைமுறைகள் இதில் அடங்கும்.
> 
> **கடைசியாகப் புதுப்பிக்கப்பட்டது**: டிசம்பர் 12, 2026 | **ஆவணப் பதிப்பு**: 3.1

## உள்ளடக்க அட்டவணை

- [திட்டக் கண்ணோட்டம்](#project-overview)
- [களஞ்சியத்தின் கட்டமைப்பு](#repository-structure)
- [முன்தேவைகள்](#prerequisites)
- [அமைப்புக் கட்டளைகள்](#setup-commands)
- [மேம்பாட்டுப் பணிச்சுற்று](#development-workflow)
- [சோதனை வழிமுறைகள்](#testing-instructions)
- [குறியீட்டு பாணி வழிகாட்டுதல்கள்](#code-style-guidelines)
- [Pull Request வழிகாட்டுதல்கள்](#pull-request-guidelines)
- [மொழிபெயர்ப்பு அமைப்பு](#translation-system)
- [Foundry Local ஒருங்கிணைப்பு](#foundry-local-integration)
- [கட்டமைத்தல் மற்றும் பயன்படுத்தல்](#build-and-deployment)
- [பொதுவான சிக்கல்கள் மற்றும் அவற்றைத் தீர்த்தல்](#common-issues-and-troubleshooting)
- [கூடுதல் வளங்கள்](#additional-resources)
- [திட்டம் சார்ந்த குறிப்புகள்](#project-specific-notes)
- [உதவி பெறுதல்](#getting-help)

## திட்டக் கண்ணோட்டம்

EdgeAI for Beginners என்பது Small Language Models மூலம் Edge AI மேம்பாட்டைக் கற்பிக்கும் விரிவான கல்விக் களஞ்சியமாகும் (SLM-கள்). இந்தப் பாடத்திட்டம் EdgeAI அடிப்படைகள், மாதிரி பயன்படுத்தல், மேம்படுத்தல் நுட்பங்கள் மற்றும் Microsoft Foundry Local, பல்வேறு AI கட்டமைப்புகளைப் பயன்படுத்தும் தயார்நிலைச் செயலாக்கங்கள் ஆகியவற்றை உள்ளடக்கியது.

**முக்கியத் தொழில்நுட்பங்கள்:**
- பொதுவான மாதிரிகளுக்கு Python 3.8+; Foundry Local SDK மாதிரிகளுக்கு Python 3.11+
- .NET C# (AI/ML மாதிரிகள்)
- JavaScript/Electron உடன் Node.js (டெஸ்க்டாப் பயன்பாடுகளுக்கு)
- Microsoft Foundry Local SDK
- Microsoft Windows ML 
- VSCode AI Toolkit
- OpenAI SDK
- AI கட்டமைப்புகள்: LangChain, Semantic Kernel, Chainlit
- மாதிரி மேம்படுத்தல்: Llama.cpp, Microsoft Olive, OpenVINO, Apple MLX

**களஞ்சிய வகை:** 8 தொகுதிகளையும் 10 விரிவான மாதிரிப் பயன்பாடுகளையும் கொண்ட கல்வி உள்ளடக்கக் களஞ்சியம்

**கட்டமைப்பு:** Edge AI பயன்படுத்தல் முறைகளை விளக்கும் நடைமுறை மாதிரிகளுடன் கூடிய பல்தொகுதி கற்றல் பாதை

## களஞ்சியத்தின் கட்டமைப்பு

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

## முன்தேவைகள்

### தேவையான கருவிகள்

- **Python 3.11+** - Foundry Local SDK 2.5.0 மாதிரிகளுக்கு; பிற எடுத்துக்காட்டுகளுக்கு அவற்றுக்கெனத் தனித் தேவைகள் இருக்கலாம்
- **Node.js 16+** - Electron மாதிரிப் பயன்பாட்டிற்கு
- **Git** - பதிப்புக் கட்டுப்பாட்டிற்கு
- **Microsoft Foundry Local** - AI மாதிரிகளை உள்ளூரில் இயக்குவதற்கு

### பரிந்துரைக்கப்படும் கருவிகள்

- **Visual Studio Code** - Python, Jupyter, Pylance நீட்டிப்புகளுடன்
- **Windows Terminal** - சிறந்த கட்டளைவரி அனுபவத்திற்கு (Windows பயனர்களுக்கு)
- **Docker** - கண்டெய்னரில் மேம்பாடு செய்வதற்கு (விருப்பத்தேர்வு)

### கணினித் தேவைகள்

- **RAM**: குறைந்தபட்சம் 8GB; பல மாதிரிச் சூழல்களுக்கு 16GB+ பரிந்துரைக்கப்படுகிறது
- **சேமிப்பிடம்**: மாதிரிகள் மற்றும் சார்புகளுக்கு 10GB+ காலியிடம்
- **OS**: Windows 10/11, macOS 11+ அல்லது Linux (Ubuntu 20.04+)
- **வன்பொருள்**: AVX2 ஆதரவுள்ள CPU; GPU (CUDA, Qualcomm NPU) விருப்பத்தேர்வு, ஆனால் பரிந்துரைக்கப்படுகிறது

### முன்தேவையான அறிவு

- Python நிரலாக்கத்தின் அடிப்படைப் புரிதல்
- கட்டளைவரி இடைமுகங்களைப் பயன்படுத்திப் பழக்கம்
- AI பற்றிய புரிதல்/ML கருத்துகள் (மாதிரி மேம்பாட்டிற்கு)
- Git பணிச்சுற்றுகள் மற்றும் pull request செயல்முறைகள்

## அமைப்புக் கட்டளைகள்

### களஞ்சிய அமைப்பு

```bash
# Clone the repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners

# No build step required - this is primarily an educational content repository
```

### Python மாதிரி அமைப்பு (Module08 மற்றும் Workshop மாதிரிகள்)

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

### Node.js மாதிரி அமைப்பு (மாதிரி 08 - Windows Chat App)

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

### Foundry Local அமைப்பு

மாதிரிகளை இயக்க Foundry Local தேவை. அதிகாரப்பூர்வக் களஞ்சியத்திலிருந்து பதிவிறக்கி நிறுவவும்:

**நிறுவல்:**
- **Windows**: `winget install Microsoft.FoundryLocal`
- **macOS**: `brew tap microsoft/foundrylocal && brew install foundrylocal`
- **கைமுறை**: இதிலிருந்து பதிவிறக்கவும் [வெளியீடுகள் பக்கம்](https://github.com/microsoft/Foundry-Local/releases)

**விரைவுத் தொடக்கம்:**
```bash
# Run a small model in the current Foundry Local catalog
foundry run qwen3-0.6b

# List available models
foundry model list

# Check service status
foundry server status
```

**குறிப்பு**: உங்கள் வன்பொருளுக்கு ஏற்ற சிறந்த மாதிரி மாறுபாட்டை Foundry Local தானாகத் தேர்ந்தெடுக்கும் (CUDA GPU, Qualcomm NPU அல்லது CPU).

### GA நிலை மற்றும் API வழிகாட்டுதல்

- Foundry Local பொதுப் பயன்பாட்டிற்குக் கிடைக்கிறது என்று Microsoft அறிவித்துள்ளது; ஆனால் ஒவ்வொரு SDK அல்லது கருவிக்கும் அதே வாழ்க்கைச்சுழற்சி நிலை என்று கருத வேண்டாம். 2026-12-13 நிலவரப்படி, சமீபத்திய Python தொகுப்பு `foundry-local-sdk` 2.5.0, PyPI-இல் Alpha என வகைப்படுத்தப்பட்டுள்ளது; முந்தைய 1.2.4 தொகுப்பும் Alpha என வகைப்படுத்தப்பட்டுள்ளது. இந்த மாதிரிகளுக்கு 2.5.0 என்ற குறிப்பிட்ட தொகுப்பைப் பயன்படுத்தவும்; ஆனால் அதிகாரப்பூர்வத் தொகுப்பு மெட்டாடேட்டா GA வெளியீட்டை அடையாளம் காணும் வரை அதன் Python API-ஐ Alpha எனக் குறிப்பிடவும்.
- Microsoft Learn-இல் Foundry Local CLI Preview நிலையில் உள்ளது. சமீபத்திய CLI வெளியீடு `cli-preview-0.14.0`; CLI வழிமுறைகளை GA என அல்ல, Preview எனக் குறிப்பிடவும்.
- பாடத்திட்டத்தின் Azure கிளவுட் எடுத்துக்காட்டுகள் பொதுப் பயன்பாட்டில் உள்ள Microsoft Foundry Models v1 OpenAI-இணக்கமான API-ஐப் பயன்படுத்துகின்றன. அடிப்படை URL-ஐ இவ்வாறு அமைக்கவும் `<resource-endpoint>/openai/v1/`; தேதியுடன் கூடிய `api-version` அளவுருவைச் சேர்க்க வேண்டாம். பாடத்திட்டம் தற்போது இதைப் பயன்படுத்தவில்லை `azure-ai-projects`, எனவே பயன்படுத்தப்படாத சார்பாக இதைச் சேர்க்க வேண்டாம்.
- பாடத்திட்டச் சூழல்களில் Python OpenAI கிளையண்டின் குறைந்தபட்சப் பதிப்பு `3.68.0`. இந்தக் குறைந்தபட்சப் பதிப்பை requirements கோப்புகளிலும் notebook நிறுவல் கலங்களிலும் ஒரேபடி வைத்திருக்கவும்.

அதிகாரப்பூர்வ நிலை பற்றிய குறிப்புகள்:

- [Foundry Local GA அறிவிப்பு](https://devblogs.microsoft.com/foundry/foundry-local-ga/)
- [PyPI-இல் Foundry Local Python SDK](https://pypi.org/project/foundry-local-sdk/)
- [Foundry Local CLI குறிப்பு](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
- [Microsoft Foundry Models v1 API வாழ்க்கைச்சுழற்சி](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [PyPI-இல் OpenAI Python SDK](https://pypi.org/project/openai/)

## மேம்பாட்டுப் பணிச்சுற்று

### உள்ளடக்க மேம்பாடு

இந்தக் களஞ்சியத்தில் முக்கியமாக **Markdown கல்வி உள்ளடக்கம்**. மாற்றங்களைச் செய்யும்போது:

1. திருத்தவும் `.md` பொருத்தமான தொகுதிக் கோப்பகங்களில் உள்ள கோப்புகளை
2. ஏற்கெனவே உள்ள வடிவமைப்பு முறைகளைப் பின்பற்றவும்
3. குறியீட்டு எடுத்துக்காட்டுகள் துல்லியமாகவும் சோதிக்கப்பட்டதாகவும் இருப்பதை உறுதிசெய்யவும்
4. தேவையெனில் தொடர்புடைய மொழிபெயர்க்கப்பட்ட உள்ளடக்கத்தையும் புதுப்பிக்கவும் (அல்லது தானியக்கத்தைக் கையாள விடவும்)

### மாதிரிப் பயன்பாட்டு மேம்பாடு

Module08 Python மாதிரிகளுக்கு (மாதிரிகள் 01-07, 09-10):
```bash
cd Module08
python samples/01/chat_quickstart.py "Test message"
```

Workshop Python மாதிரிகளுக்கு:
```bash
cd Workshop/samples/session01
python chat_bootstrap.py "Test message"
```

Electron மாதிரிக்கு (மாதிரி 08):
```bash
cd Module08/samples/08
npm run dev  # Development with hot reload
```

### மாதிரிப் பயன்பாடுகளைச் சோதித்தல்

Python மாதிரிகளுக்கு தானியங்கிச் சோதனைகள் இல்லை; அவற்றை இயக்குவதன் மூலம் சரிபார்க்கலாம்:
```bash
# Test basic chat functionality
python samples/01/chat_quickstart.py "Hello"

# Test with specific model
set MODEL=phi-4-mini
python samples/02/openai_sdk_client.py
```

Electron மாதிரியில் சோதனை உள்கட்டமைப்பு உள்ளது:
```bash
cd Module08/samples/08
npm test           # Run unit tests
npm run test:e2e   # Run end-to-end tests
npm run lint       # Check code style
```

## சோதனை வழிமுறைகள்

### உள்ளடக்கச் சரிபார்ப்பு

களஞ்சியம் தானியங்கி மொழிபெயர்ப்புப் பணிச்சுற்றுகளைப் பயன்படுத்துகிறது. மொழிபெயர்ப்புகளுக்குக் கைமுறைச் சோதனை தேவையில்லை.

**உள்ளடக்க மாற்றங்களுக்கான கைமுறைச் சரிபார்ப்பு:**
1. முன்னோட்டமிட்டுப் பார்க்கும்போது Markdown காட்சியமைப்பைச் சரிபார்க்கவும் `.md` கோப்புகள்
2. எல்லா இணைப்புகளும் சரியான இலக்குகளுக்குச் செல்கின்றனவா எனச் சரிபார்க்கவும்
3. ஆவணத்தில் இடம்பெற்றுள்ள குறியீட்டுத் துணுக்குகளைச் சோதிக்கவும்
4. படங்கள் சரியாக ஏற்றப்படுகின்றனவா எனச் சரிபார்க்கவும்

### மாதிரிப் பயன்பாட்டுச் சோதனை

**Module08/மாதிரிகள்/08 (Electron பயன்பாடு) விரிவான சோதனை வசதிகளைக் கொண்டுள்ளது:**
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

**Python மாதிரிகளை கைமுறையாகச் சோதிக்க வேண்டும்:**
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

## குறியீட்டு பாணி வழிகாட்டுதல்கள்

### Markdown உள்ளடக்கம்

- தலைப்புகளின் படிநிலையைச் சீராகப் பயன்படுத்தவும் (# தலைப்புக்கு, ## முக்கியப் பிரிவுகளுக்கு, ### துணைப் பிரிவுகளுக்கு)
- மொழி அடையாளங்களுடன் கூடிய குறியீட்டுத் தொகுதிகளைச் சேர்க்கவும்: ```python, ```bash, ```javascript
- அட்டவணைகள், பட்டியல்கள், வலியுறுத்தல் ஆகியவற்றுக்கான ஏற்கெனவே உள்ள வடிவமைப்பைப் பின்பற்றவும்
- வரிகளை வாசிக்க எளிதாக வைத்திருக்கவும் (இலக்காகக் கொள்ளவும் ~80-100 எழுத்துகள்; ஆனால் இது கட்டாயமில்லை)
- உள் குறிப்புகளுக்கு சார்பு இணைப்புகளைப் பயன்படுத்தவும்

### Python குறியீட்டு பாணி

- PEP 8 மரபுகளைப் பின்பற்றவும்
- பொருத்தமான இடங்களில் வகைக் குறிப்புகளைப் பயன்படுத்தவும்
- செயல்பாடுகள் மற்றும் வகுப்புகளுக்கு docstring-களைச் சேர்க்கவும்
- பொருளுள்ள மாறிப் பெயர்களைப் பயன்படுத்தவும்
- செயல்பாடுகளை ஒருமுகப்படுத்தி சுருக்கமாக வைத்திருக்கவும்

### JavaScript/Node.js குறியீட்டு பாணி

```bash
# Electron sample follows ESLint configuration
cd Module08/samples/08
npm run lint        # Check for style issues
npm run lint:fix    # Auto-fix style issues
npm run format      # Format with Prettier
```

**முக்கிய மரபுகள்:**
- மாதிரி 08-இல் ESLint கட்டமைப்பு வழங்கப்பட்டுள்ளது
- குறியீட்டு வடிவமைப்பிற்கு Prettier
- நவீன ES6+ தொடரியலைப் பயன்படுத்தவும்
- குறியீட்டுத் தளத்தில் ஏற்கெனவே உள்ள முறைகளைப் பின்பற்றவும்

## Pull Request வழிகாட்டுதல்கள்

### பங்களிப்புப் பணிச்சுற்று

1. **களஞ்சியத்தை Fork செய்யவும்** இதிலிருந்து புதிய கிளையை உருவாக்கவும் `main`
2. **உங்கள் மாற்றங்களைச் செய்யவும்** குறியீட்டு பாணி வழிகாட்டுதல்களைப் பின்பற்றி
3. **முழுமையாகச் சோதிக்கவும்** மேலே உள்ள சோதனை வழிமுறைகளைப் பயன்படுத்தி
4. **தெளிவான செய்திகளுடன் commit செய்யவும்** conventional commits வடிவத்தைப் பின்பற்றி
5. **உங்கள் fork-க்குத் தள்ளவும்** pull request உருவாக்கவும்
6. **கருத்துகளுக்குப் பதிலளிக்கவும்** மதிப்பாய்வின்போது பராமரிப்பாளர்களிடமிருந்து வரும்

### கிளைப் பெயரிடும் மரபு

- `feature/<module>-<description>` - புதிய அம்சங்கள் அல்லது உள்ளடக்கத்திற்கு
- `fix/<module>-<description>` - பிழைத் திருத்தங்களுக்கு
- `docs/<description>` - ஆவண மேம்பாடுகளுக்கு
- `refactor/<description>` - குறியீட்டை மறுசீரமைப்பதற்கு

### Commit செய்தி வடிவம்

பின்பற்றவும் [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(<scope>): <description>

[optional body]

[optional footer]
```

**எடுத்துக்காட்டுகள்:**
```
feat(Module08): add intent-based routing notebook
docs(AGENTS): update Foundry Local setup instructions
fix(samples/08): resolve Electron build issue
```

### தலைப்பு வடிவம்
```
[ModuleXX] Brief description of change
```
அல்லது
```
[Module08/samples/XX] Description for sample changes
```

### நடத்தை விதிகள்

பங்களிப்பாளர்கள் அனைவரும் இதைப் பின்பற்ற வேண்டும் [Microsoft Open Source நடத்தை விதிகள்](https://opensource.microsoft.com/codeofconduct/). பங்களிப்பதற்கு முன் [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) என்பதைப் படிக்கவும்.

### சமர்ப்பிப்பதற்கு முன்

**உள்ளடக்க மாற்றங்களுக்கு:**
- திருத்திய அனைத்து Markdown கோப்புகளையும் முன்னோட்டமிட்டுப் பார்க்கவும்
- இணைப்புகளும் படங்களும் இயங்குகின்றனவா எனச் சரிபார்க்கவும்
- எழுத்துப்பிழை மற்றும் இலக்கணப் பிழைகள் உள்ளனவா எனப் பார்க்கவும்

**மாதிரிக் குறியீட்டு மாற்றங்களுக்கு (Module08/மாதிரிகள்/08):**
```bash
npm run lint
npm test
```

**Python மாதிரி மாற்றங்களுக்கு:**
- மாதிரி வெற்றிகரமாக இயங்குகிறதா எனச் சோதிக்கவும்
- பிழைக் கையாளுதல் சரியாகச் செயல்படுகிறதா எனச் சரிபார்க்கவும்
- Foundry Local உடனான இணக்கத்தன்மையைச் சரிபார்க்கவும்

### மதிப்பாய்வுச் செயல்முறை

- கல்வி உள்ளடக்க மாற்றங்கள் துல்லியம் மற்றும் தெளிவுக்காக மதிப்பாய்வு செய்யப்படும்
- குறியீட்டு மாதிரிகள் செயல்பாட்டிற்காகச் சோதிக்கப்படும்
- மொழிபெயர்ப்பு புதுப்பிப்புகள் GitHub Actions மூலம் தானாகக் கையாளப்படும்

## மொழிபெயர்ப்பு அமைப்பு

**முக்கியம்:** இந்தக் களஞ்சியம் GitHub Actions வழியாகத் தானியங்கி மொழிபெயர்ப்பைப் பயன்படுத்துகிறது.

- மொழிபெயர்ப்புகள் `/translations/` கோப்பகத்தில் உள்ளன (50+ மொழிகள்)
- இதன் மூலம் தானியக்கமாக்கப்படுகிறது `co-op-translator.yml` பணிச்சுற்று
- **மொழிபெயர்ப்புக் கோப்புகளை கைமுறையாகத் திருத்த வேண்டாம்** - அவை மேலெழுதப்படும்
- மூல மற்றும் தொகுதிக் கோப்பகங்களில் உள்ள ஆங்கில மூலக் கோப்புகளை மட்டும் திருத்தவும்
- மொழிபெயர்ப்புகள் தள்ளப்பட்டதும் தானாக உருவாக்கப்படும் `main` கிளைக்கு

## Foundry Local ஒருங்கிணைப்பு

Module08 மாதிரிகளில் பெரும்பாலானவற்றை இயக்க Microsoft Foundry Local இயங்கிக்கொண்டிருக்க வேண்டும்.

### நிறுவல் மற்றும் அமைப்பு

**Foundry Local-ஐ நிறுவவும்:**
```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Python SDK-ஐ நிறுவவும்:**
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### Foundry Local-ஐத் தொடங்கவும்
```bash
# Start the runtime and run a small model from the current catalog
foundry run qwen3-0.6b

# Check service status
foundry server status

# List available models
foundry model list
```

### SDK பயன்பாடு (Python)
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

### Foundry Local சரிபார்ப்பு
```bash
# Service status and endpoint
foundry server status

# List loaded models (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models

# Note: Port is displayed when running 'foundry server status'
```

### மாதிரிகளுக்கான சூழல் மாறிகள்

பெரும்பாலான மாதிரிகள் இந்தச் சூழல் மாறிகளைப் பயன்படுத்துகின்றன:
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

**குறிப்பு**: Foundry Local SDK 2.5.0 இயல்பாகவே செயல்முறைக்குள் inference-ஐ இயக்குகிறது. OpenAI-இணக்கமான HTTP-ஐப் பயன்படுத்தும் மாதிரிகள் விருப்பமான web சேவையைத் தெளிவாகத் தொடங்கி, அது வழங்கும் URL-ஐப் பயன்படுத்த வேண்டும். பட்டியல் மாற்றுப்பெயர்களும் கிடைக்கும் மாறுபாடுகளும் வன்பொருளைப் பொறுத்து மாறும்; காலப்போக்கிலும் மாறக்கூடும். Python தொகுப்பு Alpha என வகைப்படுத்தப்பட்டுள்ளது; CLI Preview நிலையில் உள்ளது.

## கட்டமைத்தல் மற்றும் பயன்படுத்தல்

### உள்ளடக்கப் பயன்படுத்தல்

இந்தக் களஞ்சியம் முதன்மையாக ஆவணங்களைக் கொண்டது - உள்ளடக்கத்திற்குக் கட்டமைப்புச் செயல்முறை தேவையில்லை.

### மாதிரிப் பயன்பாட்டைக் கட்டமைத்தல்

**Electron பயன்பாடு (Module08/மாதிரிகள்/08):**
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

**Python மாதிரிகள்:**
கட்டமைப்புச் செயல்முறை இல்லை - Python interpreter மூலம் மாதிரிகளை நேரடியாக இயக்கலாம்.

## பொதுவான சிக்கல்கள் மற்றும் அவற்றைத் தீர்த்தல்

> **குறிப்பு**: பார்க்கவும் [GitHub Issues](https://github.com/microsoft/edgeai-for-beginners/issues) அறியப்பட்ட சிக்கல்கள் மற்றும் தீர்வுகளுக்கு.

### முக்கியமான சிக்கல்கள் (தடுக்கும்)

#### Foundry Local இயங்கவில்லை
**சிக்கல்:** இணைப்புப் பிழைகளுடன் மாதிரிகள் தோல்வியடைகின்றன

**தீர்வு:**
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

### பொதுவான சிக்கல்கள் (மிதமான)

#### Python மெய்நிகர் சூழல் சிக்கல்கள்
**சிக்கல்:** தொகுதி இறக்குமதிப் பிழைகள்

**தீர்வு:**
```bash
# Ensure virtual environment is activated
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

#### Electron கட்டமைப்புச் சிக்கல்கள்
**சிக்கல்:** npm install அல்லது கட்டமைப்புத் தோல்விகள்

**தீர்வு:**
```bash
cd Module08/samples/08
# Clean install
npm run clean
rm -rf node_modules package-lock.json
npm install
```

### பணிச்சுற்றுச் சிக்கல்கள் (சிறிய)

#### மொழிபெயர்ப்புப் பணிச்சுற்று முரண்பாடுகள்
**சிக்கல்:** மொழிபெயர்ப்பு PR, உங்கள் மாற்றங்களுடன் முரண்படுகிறது

**தீர்வு:**
- ஆங்கில மூலக் கோப்புகளை மட்டும் திருத்தவும்
- மொழிபெயர்ப்புகளைத் தானியங்கி மொழிபெயர்ப்புப் பணிச்சுற்று கையாள விடவும்
- முரண்பாடுகள் ஏற்பட்டால், இதை merge செய்யவும் `main` மொழிபெயர்ப்புகள் merge செய்யப்பட்ட பிறகு உங்கள் கிளைக்குள்

#### மாதிரிப் பதிவிறக்கத் தோல்விகள்
**சிக்கல்:** Foundry Local மாதிரிகளைப் பதிவிறக்கத் தவறுகிறது

**தீர்வு:**
```bash
# Check internet connectivity
# Clear model cache and retry
foundry cache remove <model-alias>
foundry run <model-alias>

# Check available disk space (models can be 2-16GB)
# Verify firewall settings allow downloads
```

## கூடுதல் வளங்கள்

### கற்றல் பாதைகள்
- **தொடக்கநிலைப் பாதை:** தொகுதிகள் 01-02 (7-9 மணி நேரம்)
- **இடைநிலைப் பாதை:** தொகுதிகள் 03-04 (9-11 மணி நேரம்)
- **மேம்பட்ட நிலைப் பாதை:** தொகுதிகள் 05-07 (12-15 மணி நேரம்)
- **நிபுணர் பாதை:** தொகுதி 08 (8-10 மணி நேரம்)
- **நடைமுறைப் பயிலரங்கு:** பயிலரங்குப் பொருட்கள் (6-8 மணி நேரம்)

### முக்கிய தொகுதி உள்ளடக்கம்
- **Module01:** EdgeAI அடிப்படைகள் மற்றும் நிஜ உலக வழக்குக் கள ஆய்வுகள்
- **Module02:** Small Language Model (SLM) குடும்பங்கள் மற்றும் கட்டமைப்புகள்
- **Module03:** உள்ளூர் மற்றும் கிளவுட் பயன்படுத்தல் உத்திகள்
- **Module04:** பல கட்டமைப்புகளுடன் மாதிரி மேம்படுத்தல் (Llama.cpp, Microsoft Olive, OpenVINO, Qualcomm QNN, Apple MLX)
- **Module05:** SLMOps - உற்பத்திச் செயல்பாடுகள்
- **Module06:** AI முகவர்கள் மற்றும் செயல்பாட்டு அழைப்புகள்
- **Module07:** தளத்திற்கேற்ற செயலாக்கங்கள்
- **Module08:** 10 விரிவான எடுத்துக்காட்டுகளைக் கொண்ட Foundry Local கருவித்தொகுப்பு

### வெளிப்புறச் சார்புகள்
- [Microsoft Foundry Local](https://github.com/microsoft/Foundry-Local) - OpenAI-க்கு இணக்கமான API கொண்ட உள்ளூர் AI மாதிரி இயக்கநேரம்
  - [ஆவணங்கள்](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
  - [Python SDK 2.5.0](https://github.com/microsoft/Foundry-Local/blob/releases/rel-2.5.0/sdk_v2/python/README.md)
  - [JavaScript SDK](https://github.com/microsoft/Foundry-Local/tree/main/sdk/javascript)
- [Llama.cpp](https://github.com/ggml-org/llama.cpp) - மேம்படுத்தல் கட்டமைப்பு
- [Microsoft Olive](https://microsoft.github.io/Olive/) - மாதிரி மேம்படுத்தல் கருவித்தொகுப்பு
- [OpenVINO](https://docs.openvino.ai/) - Intel-இன் மேம்படுத்தல் கருவித்தொகுப்பு

## திட்டத்திற்கே உரிய குறிப்புகள்

### Module08 மாதிரி பயன்பாடுகள்

இந்தக் களஞ்சியத்தில் 10 விரிவான மாதிரி பயன்பாடுகள் உள்ளன:

1. **01-REST Chat Quickstart** - அடிப்படை OpenAI SDK ஒருங்கிணைப்பு
2. **02-OpenAI SDK Integration** - மேம்பட்ட SDK அம்சங்கள்
3. **03-Model Discovery & Benchmarking** - மாதிரி ஒப்பீட்டுக் கருவிகள்
4. **04-Chainlit RAG Application** - மீட்டெடுப்பு-மேம்படுத்தப்பட்ட உருவாக்கம்
5. **05-Multi-Agent Orchestration** - அடிப்படை முகவர் ஒருங்கிணைப்பு
6. **06-Models-as-Tools Router** - புத்திசாலித்தனமான மாதிரி வழிப்படுத்தல்
7. **07-Direct API Client** - கீழ்நிலை API ஒருங்கிணைப்பு
8. **08-Windows 11 Chat App** - சொந்த Electron டெஸ்க்டாப் பயன்பாடு
9. **09-Advanced Multi-Agent System** - சிக்கலான முகவர் ஒருங்கிணைப்பு
10. **10-Foundry Tools Framework** - LangChain/Semantic Kernel ஒருங்கிணைப்பு

### பயிலரங்கு மாதிரி பயன்பாடுகள்

பயிலரங்கில் நடைமுறைச் செயலாக்கங்களுடன் 6 படிப்படியான அமர்வுகள் உள்ளன:

1. **அமர்வு 01** - Foundry Local ஒருங்கிணைப்புடன் உரையாடல் தொடக்கம்
2. **அமர்வு 02** - RAGAS மூலம் RAG செயல்முறை மற்றும் மதிப்பீடு
3. **அமர்வு 03** - திறந்த மூல மாதிரிகளின் செயல்திறன் அளவீடு
4. **அமர்வு 04** - மாதிரி ஒப்பீடும் தேர்வும்
5. **அமர்வு 05** - பல முகவர் ஒருங்கிணைப்பு அமைப்புகள்
6. **அமர்வு 06** - மாதிரி வழிப்படுத்தல் மற்றும் செயல்முறை மேலாண்மை

Foundry Local மூலம் எட்ஜ் AI உருவாக்கத்தின் வெவ்வேறு அம்சங்களை ஒவ்வொரு எடுத்துக்காட்டும் விளக்குகிறது.

### செயல்திறன் தொடர்பான அம்சங்கள்

- SLM-கள் எட்ஜ் பயன்பாட்டிற்காக மேம்படுத்தப்பட்டவை (2-16GB RAM)
- உள்ளூர் ஊகித்தல் 50-500ms மறுமொழி நேரத்தை வழங்குகிறது
- அளவுச்சுருக்க நுட்பங்கள் 85% செயல்திறனைத் தக்கவைத்தபடி அளவில் 75% குறைப்பை அடைகின்றன
- உள்ளூர் மாதிரிகளுடன் நிகழ்நேர உரையாடல் திறன்கள்

### பாதுகாப்பும் தனியுரிமையும்

- அனைத்து செயலாக்கமும் உள்ளூரிலேயே நடைபெறும் - தரவு மேகத்துக்கு அனுப்பப்படாது
- தனியுரிமை உணர்திறன் கொண்ட பயன்பாடுகளுக்கு ஏற்றது (சுகாதாரம், நிதி)
- தரவு இறையாண்மைத் தேவைகளைப் பூர்த்தி செய்கிறது
- Foundry Local முழுவதும் உள்ளூர் வன்பொருளிலேயே இயங்குகிறது

## உதவி பெறுதல்

### ஆவணங்கள்

- **முதன்மை README**: [README.md](README.md) - களஞ்சியத்தின் கண்ணோட்டமும் கற்றல் வழிகளும்
- **படிப்பு வழிகாட்டி**: [STUDY_GUIDE.md](STUDY_GUIDE.md) - கற்றல் வளங்களும் கால அட்டவணையும்
- **ஆதரவு**: [SUPPORT.md](SUPPORT.md) - உதவி பெறுவது எப்படி
- **பாதுகாப்பு**: [SECURITY.md](SECURITY.md) - பாதுகாப்புச் சிக்கல்களைப் புகாரளித்தல்

### சமூக ஆதரவு

- **GitHub Issues**: [பிழைகளைப் புகாரளிக்கவும் அல்லது அம்சங்களைக் கோரவும்](https://github.com/microsoft/edgeai-for-beginners/issues)
- **GitHub Discussions**: [கேள்விகளைக் கேட்டு யோசனைகளைப் பகிரவும்](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **Foundry Local Issues**: [Foundry Local தொடர்பான தொழில்நுட்பச் சிக்கல்கள்](https://github.com/microsoft/Foundry-Local/issues)

### தொடர்பு

- **பராமரிப்பாளர்கள்**: பார்க்கவும் [CODEOWNERS](https://github.com/microsoft/edgeai-for-beginners/blob/main/.github/CODEOWNERS)
- **பாதுகாப்புச் சிக்கல்கள்**: இதில் உள்ள பொறுப்பான வெளிப்படுத்தல் நடைமுறையைப் பின்பற்றவும் [SECURITY.md](SECURITY.md)
- **Microsoft ஆதரவு**: நிறுவன ஆதரவுக்கு, Microsoft வாடிக்கையாளர் சேவையைத் தொடர்புகொள்ளவும்

### கூடுதல் வளங்கள்

- **Microsoft Learn**: [AI மற்றும் இயந்திரக் கற்றல் கற்றல் வழிகள்](https://learn.microsoft.com/training/browse/?products=ai-services)
- **Foundry Local ஆவணங்கள்**: [அதிகாரப்பூர்வ ஆவணங்கள்](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
- **சமூக எடுத்துக்காட்டுகள்**: பார்க்கவும் [GitHub Discussions](https://github.com/microsoft/edgeai-for-beginners/discussions) சமூகப் பங்களிப்புகளுக்கு

---

**இது எட்ஜ் AI உருவாக்கத்தைக் கற்பிப்பதில் கவனம் செலுத்தும் கல்விக் களஞ்சியமாகும். கல்வி உள்ளடக்கத்தை மேம்படுத்துவதும், எட்ஜ் AI கருத்துகளை விளக்கும் மாதிரி பயன்பாடுகளைச் சேர்ப்பதும் இதன் முதன்மைப் பங்களிப்பு முறையாகும்; மேலும்/எட்ஜ் AI கருத்துகளை விளக்கும் மாதிரி பயன்பாடுகளை மேம்படுத்துவதும்.**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->