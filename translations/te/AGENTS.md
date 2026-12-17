# AGENTS.md

> **EdgeAI for Beginnersకు సహకరించడానికి డెవలపర్ మార్గదర్శిని**
> 
> ఈ పత్రం ఈ రిపాజిటరీతో పని చేసే డెవలపర్లు, AI ఏజెంట్లు మరియు సహకారులకు సమగ్ర సమాచారాన్ని అందిస్తుంది. ఇందులో సెటప్, అభివృద్ధి వర్క్‌ఫ్లోలు, పరీక్షలు మరియు ఉత్తమ పద్ధతులు ఉన్నాయి.
> 
> **చివరిగా నవీకరించిన తేదీ**: డిసెంబర్ 12, 2026 | **పత్రం సంస్కరణ**: 3.1

## విషయ సూచిక

- [ప్రాజెక్ట్ అవలోకనం](#project-overview)
- [రిపాజిటరీ నిర్మాణం](#repository-structure)
- [ముందస్తు అవసరాలు](#prerequisites)
- [సెటప్ ఆదేశాలు](#setup-commands)
- [అభివృద్ధి వర్క్‌ఫ్లో](#development-workflow)
- [పరీక్షా సూచనలు](#testing-instructions)
- [కోడ్ శైలి మార్గదర్శకాలు](#code-style-guidelines)
- [పుల్ రిక్వెస్ట్ మార్గదర్శకాలు](#pull-request-guidelines)
- [అనువాద వ్యవస్థ](#translation-system)
- [Foundry Local సమీకరణ](#foundry-local-integration)
- [బిల్డ్ మరియు డిప్లాయ్‌మెంట్](#build-and-deployment)
- [సాధారణ సమస్యలు మరియు పరిష్కార మార్గాలు](#common-issues-and-troubleshooting)
- [అదనపు వనరులు](#additional-resources)
- [ప్రాజెక్ట్-నిర్దిష్ట గమనికలు](#project-specific-notes)
- [సహాయం పొందండి](#getting-help)

## ప్రాజెక్ట్ అవలోకనం

EdgeAI for Beginners అనేది Small Language Models ఉపయోగించి Edge AI అభివృద్ధిని బోధించే సమగ్ర విద్యా రిపాజిటరీ (SLMలు). ఈ కోర్సులో Microsoft Foundry Local మరియు వివిధ AI ఫ్రేమ్‌వర్క్‌లను ఉపయోగించి EdgeAI ప్రాథమికాలు, మోడల్ డిప్లాయ్‌మెంట్, ఆప్టిమైజేషన్ పద్ధతులు మరియు ఉత్పత్తి-సిద్ధమైన అమలులు ఉంటాయి.

**ప్రధాన సాంకేతికతలు:**
- సాధారణ నమూనాల కోసం Python 3.8+; Foundry Local SDK నమూనాల కోసం Python 3.11+
- .NET C# (AI/ML నమూనాలు)
- JavaScript/Node.js మరియు Electron (డెస్క్‌టాప్ అప్లికేషన్‌ల కోసం)
- Microsoft Foundry Local SDK
- Microsoft Windows ML 
- VSCode AI Toolkit
- OpenAI SDK
- AI ఫ్రేమ్‌వర్క్‌లు: LangChain, Semantic Kernel, Chainlit
- మోడల్ ఆప్టిమైజేషన్: Llama.cpp, Microsoft Olive, OpenVINO, Apple MLX

**రిపాజిటరీ రకం:** 8 మాడ్యూల్‌లు మరియు 10 సమగ్ర నమూనా అప్లికేషన్‌లతో కూడిన విద్యా కంటెంట్ రిపాజిటరీ

**ఆర్కిటెక్చర్:** ఎడ్జ్ AI డిప్లాయ్‌మెంట్ నమూనాలను చూపించే ఆచరణాత్మక నమూనాలతో కూడిన బహుళ-మాడ్యూల్ అభ్యాస మార్గం

## రిపాజిటరీ నిర్మాణం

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

## ముందస్తు అవసరాలు

### అవసరమైన సాధనాలు

- **Python 3.11+** - Foundry Local SDK 2.5.0 నమూనాల కోసం; ఇతర ఉదాహరణలకు వాటి స్వంత అవసరాలు ఉండవచ్చు
- **Node.js 16+** - Electron నమూనా అప్లికేషన్ కోసం
- **Git** - సంస్కరణ నియంత్రణ కోసం
- **Microsoft Foundry Local** - AI మోడళ్లను స్థానికంగా అమలు చేయడానికి

### సిఫార్సు చేయబడిన సాధనాలు

- **Visual Studio Code** - Python, Jupyter మరియు Pylance ఎక్స్‌టెన్షన్‌లతో
- **Windows Terminal** - మెరుగైన కమాండ్-లైన్ అనుభవం కోసం (Windows వినియోగదారుల కోసం)
- **Docker** - కంటైనర్ ఆధారిత అభివృద్ధి కోసం (ఐచ్ఛికం)

### సిస్టమ్ అవసరాలు

- **RAM**: కనీసం 8GB; బహుళ-మోడల్ సందర్భాల కోసం 16GB+ సిఫార్సు చేయబడింది
- **నిల్వ స్థలం**: మోడళ్లు మరియు డిపెండెన్సీల కోసం 10GB+ ఖాళీ స్థలం
- **OS**: Windows 10/11, macOS 11+ లేదా Linux (Ubuntu 20.04+)
- **హార్డ్‌వేర్**: AVX2 మద్దతు ఉన్న CPU; GPU (CUDA, Qualcomm NPU) ఐచ్ఛికమైనవి, కానీ సిఫార్సు చేయబడతాయి

### అవసరమైన పరిజ్ఞానం

- Python ప్రోగ్రామింగ్‌పై ప్రాథమిక అవగాహన
- కమాండ్-లైన్ ఇంటర్‌ఫేస్‌లతో పరిచయం
- AI భావనలపై అవగాహన/ML భావనలు (నమూనా అభివృద్ధి కోసం)
- Git వర్క్‌ఫ్లోలు మరియు పుల్ రిక్వెస్ట్ ప్రక్రియలు

## సెటప్ ఆదేశాలు

### రిపాజిటరీ సెటప్

```bash
# Clone the repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners

# No build step required - this is primarily an educational content repository
```

### Python నమూనా సెటప్ (Module08 మరియు Workshop నమూనాలు)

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

### Node.js నమూనా సెటప్ (నమూనా 08 - Windows చాట్ యాప్)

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

### Foundry Local సెటప్

నమూనాలను అమలు చేయడానికి Foundry Local అవసరం. అధికారిక రిపాజిటరీ నుంచి డౌన్‌లోడ్ చేసి ఇన్‌స్టాల్ చేయండి:

**ఇన్‌స్టాలేషన్:**
- **Windows**: `winget install Microsoft.FoundryLocal`
- **macOS**: `brew tap microsoft/foundrylocal && brew install foundrylocal`
- **మాన్యువల్**: దీని నుంచి డౌన్‌లోడ్ చేయండి [విడుదలల పేజీ](https://github.com/microsoft/Foundry-Local/releases)

**త్వరిత ప్రారంభం:**
```bash
# Run a small model in the current Foundry Local catalog
foundry run qwen3-0.6b

# List available models
foundry model list

# Check service status
foundry server status
```

**గమనిక**: మీ హార్డ్‌వేర్‌కు సరిపోయే ఉత్తమ మోడల్ వేరియంట్‌ను Foundry Local స్వయంచాలకంగా ఎంచుకుంటుంది (CUDA GPU, Qualcomm NPU లేదా CPU).

### GA స్థితి మరియు API మార్గదర్శకం

- Foundry Local సాధారణ లభ్యతకు చేరుకుందని Microsoft ప్రకటించింది; అయితే ప్రతి SDK లేదా సాధనం కూడా అదే జీవితచక్ర దశలో ఉందని భావించవద్దు. 2026-12-13 నాటికి, తాజా Python ప్యాకేజీ `foundry-local-sdk` 2.5.0, PyPIలో Alphaగా వర్గీకరించబడింది; మునుపటి 1.2.4 ప్యాకేజీ కూడా Alphaగానే వర్గీకరించబడింది. ఈ నమూనాల కోసం 2.5.0 ప్యాకేజీని నిర్దిష్ట సంస్కరణగా ఉపయోగించండి; అయితే అధికారిక ప్యాకేజీ మెటాడేటా GA విడుదలను సూచించే వరకు దాని Python APIని Alphaగా పేర్కొనండి.
- Foundry Local CLI, Microsoft Learnలో Preview దశలో ఉంది. తాజా CLI విడుదల `cli-preview-0.14.0`; CLI సూచనలను GAగా కాకుండా Previewగా పేర్కొనండి.
- కోర్సులోని Azure క్లౌడ్ ఉదాహరణలు సాధారణ లభ్యతలో ఉన్న Microsoft Foundry Models v1 OpenAI-compatible APIని ఉపయోగిస్తాయి. బేస్ URLను `<resource-endpoint>/openai/v1/`గా సెట్ చేయండి; తేదీతో కూడిన `api-version` పారామీటర్‌ను జోడించవద్దు. ప్రస్తుతం ఈ కోర్సు `azure-ai-projects`ను ఉపయోగించదు; కాబట్టి దాన్ని ఉపయోగించని డిపెండెన్సీగా జోడించవద్దు.
- కోర్సు పరిసరాల్లో Python OpenAI క్లయింట్ కనీస సంస్కరణ `3.68.0`గా ఉంది. requirements ఫైళ్లు మరియు notebook ఇన్‌స్టాల్ సెల్‌లలో ఈ కనీస సంస్కరణను ఒకేలా ఉంచండి.

అధికారిక స్థితి సూచనలు:

- [Foundry Local GA ప్రకటన](https://devblogs.microsoft.com/foundry/foundry-local-ga/)
- [PyPIలో Foundry Local Python SDK](https://pypi.org/project/foundry-local-sdk/)
- [Foundry Local CLI సూచన](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
- [Microsoft Foundry Models v1 API జీవితచక్రం](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [PyPIలో OpenAI Python SDK](https://pypi.org/project/openai/)

## అభివృద్ధి వర్క్‌ఫ్లో

### కంటెంట్ అభివృద్ధి

ఈ రిపాజిటరీలో ప్రధానంగా **Markdown విద్యా కంటెంట్**. మార్పులు చేస్తున్నప్పుడు:

1. తగిన మాడ్యూల్ డైరెక్టరీల్లోని `.md` ఫైళ్లను సవరించండి
2. ఇప్పటికే ఉన్న ఫార్మాటింగ్ నమూనాలను అనుసరించండి
3. కోడ్ ఉదాహరణలు ఖచ్చితమైనవని, పరీక్షించబడ్డాయని నిర్ధారించండి
4. అవసరమైతే సంబంధిత అనువదించిన కంటెంట్‌ను నవీకరించండి (లేదా ఆటోమేషన్ దాన్ని చూసుకునేలా వదిలేయండి)

### నమూనా అప్లికేషన్ అభివృద్ధి

Module08 Python నమూనాల కోసం (నమూనాలు 01-07, 09-10):
```bash
cd Module08
python samples/01/chat_quickstart.py "Test message"
```

Workshop Python నమూనాల కోసం:
```bash
cd Workshop/samples/session01
python chat_bootstrap.py "Test message"
```

Electron నమూనా కోసం (నమూనా 08):
```bash
cd Module08/samples/08
npm run dev  # Development with hot reload
```

### నమూనా అప్లికేషన్‌ల పరీక్ష

Python నమూనాలకు ఆటోమేటెడ్ పరీక్షలు లేవు; అయితే వాటిని అమలు చేసి ధృవీకరించవచ్చు:
```bash
# Test basic chat functionality
python samples/01/chat_quickstart.py "Hello"

# Test with specific model
set MODEL=phi-4-mini
python samples/02/openai_sdk_client.py
```

Electron నమూనాకు పరీక్షా మౌలిక సదుపాయాలు ఉన్నాయి:
```bash
cd Module08/samples/08
npm test           # Run unit tests
npm run test:e2e   # Run end-to-end tests
npm run lint       # Check code style
```

## పరీక్షా సూచనలు

### కంటెంట్ ధృవీకరణ

ఈ రిపాజిటరీ ఆటోమేటెడ్ అనువాద వర్క్‌ఫ్లోలను ఉపయోగిస్తుంది. అనువాదాల కోసం మాన్యువల్ పరీక్ష అవసరం లేదు.

**కంటెంట్ మార్పుల కోసం మాన్యువల్ ధృవీకరణ:**
1. ప్రివ్యూ చేసి Markdown రెండరింగ్‌ను పరిశీలించండి `.md` ఫైళ్లను
2. అన్ని లింక్‌లు చెల్లుబాటు అయ్యే లక్ష్యాలకు దారి తీస్తున్నాయని నిర్ధారించండి
3. డాక్యుమెంటేషన్‌లోని కోడ్ స్నిప్పెట్‌లను పరీక్షించండి
4. చిత్రాలు సరిగ్గా లోడ్ అవుతున్నాయో తనిఖీ చేయండి

### నమూనా అప్లికేషన్ పరీక్ష

**Module08/నమూనాలు/08 (Electron యాప్) సమగ్ర పరీక్షలను కలిగి ఉంది:**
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

**Python నమూనాలను మాన్యువల్‌గా పరీక్షించాలి:**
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

## కోడ్ శైలి మార్గదర్శకాలు

### Markdown కంటెంట్

- శీర్షికల క్రమాన్ని స్థిరంగా పాటించండి (# శీర్షిక కోసం, ## ప్రధాన విభాగాల కోసం, ### ఉపవిభాగాల కోసం)
- భాషను సూచించే కోడ్ బ్లాక్‌లను చేర్చండి: ```python, ```bash, ```javascript
- పట్టికలు, జాబితాలు మరియు హైలైట్‌లకు ఇప్పటికే ఉన్న ఫార్మాటింగ్‌ను అనుసరించండి
- చదవడానికి సులభంగా ఉండేలా లైన్లను ఉంచండి (సుమారు ~80-100 అక్షరాలను లక్ష్యంగా పెట్టుకోండి; అయితే ఇది కఠిన నియమం కాదు)
- అంతర్గత సూచనల కోసం సాపేక్ష లింక్‌లను ఉపయోగించండి

### Python కోడ్ శైలి

- PEP 8 సంప్రదాయాలను అనుసరించండి
- తగిన చోట టైప్ హింట్‌లను ఉపయోగించండి
- ఫంక్షన్‌లు మరియు క్లాస్‌ల కోసం docstringలను చేర్చండి
- అర్థవంతమైన వేరియబుల్ పేర్లను ఉపయోగించండి
- ఫంక్షన్‌లను నిర్దిష్ట పనికి పరిమితం చేసి సంక్షిప్తంగా ఉంచండి

### JavaScript/Node.js కోడ్ శైలి

```bash
# Electron sample follows ESLint configuration
cd Module08/samples/08
npm run lint        # Check for style issues
npm run lint:fix    # Auto-fix style issues
npm run format      # Format with Prettier
```

**ప్రధాన సంప్రదాయాలు:**
- నమూనా 08లో ESLint కాన్ఫిగరేషన్ అందించబడింది
- కోడ్ ఫార్మాటింగ్ కోసం Prettier
- ఆధునిక ES6+ సింటాక్స్‌ను ఉపయోగించండి
- కోడ్‌బేస్‌లోని ప్రస్తుత నమూనాలను అనుసరించండి

## పుల్ రిక్వెస్ట్ మార్గదర్శకాలు

### సహకార వర్క్‌ఫ్లో

1. **రిపాజిటరీని ఫోర్క్ చేయండి** మరియు దాని నుంచి కొత్త బ్రాంచ్‌ను సృష్టించండి `main`
2. **మీ మార్పులు చేయండి** కోడ్ శైలి మార్గదర్శకాలను అనుసరిస్తూ
3. **సమగ్రంగా పరీక్షించండి** పై పరీక్షా సూచనలను ఉపయోగించి
4. **స్పష్టమైన సందేశాలతో కమిట్ చేయండి** conventional commits ఆకృతిని అనుసరిస్తూ
5. **మీ ఫోర్క్‌కు పుష్ చేయండి** మరియు పుల్ రిక్వెస్ట్ సృష్టించండి
6. **సమీక్ష సమయంలో మెయింటెయినర్ల** అభిప్రాయానికి స్పందించండి

### బ్రాంచ్ పేరుపెట్టే సంప్రదాయం

- `feature/<module>-<description>` - కొత్త ఫీచర్‌లు లేదా కంటెంట్ కోసం
- `fix/<module>-<description>` - బగ్ పరిష్కారాల కోసం
- `docs/<description>` - డాక్యుమెంటేషన్ మెరుగుదలల కోసం
- `refactor/<description>` - కోడ్ రీఫ్యాక్టరింగ్ కోసం

### కమిట్ సందేశ ఆకృతి

అనుసరించండి [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(<scope>): <description>

[optional body]

[optional footer]
```

**ఉదాహరణలు:**
```
feat(Module08): add intent-based routing notebook
docs(AGENTS): update Foundry Local setup instructions
fix(samples/08): resolve Electron build issue
```

### శీర్షిక ఆకృతి
```
[ModuleXX] Brief description of change
```
లేదా
```
[Module08/samples/XX] Description for sample changes
```

### ప్రవర్తనా నియమావళి

సహకారులందరూ తప్పనిసరిగా అనుసరించాల్సింది [Microsoft Open Source ప్రవర్తనా నియమావళి](https://opensource.microsoft.com/codeofconduct/). దయచేసి సమర్పణకు ముందు [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) ను సమీక్షించండి.

### సమర్పించే ముందు

**కంటెంట్ మార్పుల కోసం:**
- మార్చిన అన్ని Markdown ఫైళ్లను ప్రివ్యూ చేయండి
- లింక్‌లు మరియు చిత్రాలు పనిచేస్తున్నాయని నిర్ధారించండి
- అక్షరదోషాలు మరియు వ్యాకరణ దోషాల కోసం తనిఖీ చేయండి

**నమూనా కోడ్ మార్పుల కోసం (Module08/నమూనాలు/08):**
```bash
npm run lint
npm test
```

**Python నమూనా మార్పుల కోసం:**
- నమూనా విజయవంతంగా అమలవుతుందని పరీక్షించండి
- లోపాల నిర్వహణ పనిచేస్తోందని నిర్ధారించండి
- Foundry Localతో అనుకూలతను తనిఖీ చేయండి

### సమీక్షా ప్రక్రియ

- విద్యా కంటెంట్ మార్పులను ఖచ్చితత్వం మరియు స్పష్టత కోసం సమీక్షిస్తారు
- కోడ్ నమూనాల పనితీరును పరీక్షిస్తారు
- అనువాద నవీకరణలను GitHub Actions స్వయంచాలకంగా నిర్వహిస్తుంది

## అనువాద వ్యవస్థ

**ముఖ్యం:** ఈ రిపాజిటరీ GitHub Actions ద్వారా ఆటోమేటెడ్ అనువాదాన్ని ఉపయోగిస్తుంది.

- అనువాదాలు `/translations/` డైరెక్టరీలో ఉన్నాయి (50కి పైగా భాషలు)
- దీని ద్వారా ఆటోమేట్ చేయబడతాయి `co-op-translator.yml` వర్క్‌ఫ్లో
- **అనువాద ఫైళ్లను మాన్యువల్‌గా సవరించవద్దు** - అవి తిరిగి భర్తీ చేయబడతాయి
- రూట్ మరియు మాడ్యూల్ డైరెక్టరీల్లోని ఆంగ్ల మూల ఫైళ్లను మాత్రమే సవరించండి
- పుష్ చేసినప్పుడు అనువాదాలు స్వయంచాలకంగా రూపొందించబడతాయి `main` బ్రాంచ్‌కు

## Foundry Local సమీకరణ

చాలా Module08 నమూనాలు Microsoft Foundry Local అమలులో ఉండాలని కోరుకుంటాయి.

### ఇన్‌స్టాలేషన్ మరియు సెటప్

**Foundry Localను ఇన్‌స్టాల్ చేయండి:**
```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Python SDKను ఇన్‌స్టాల్ చేయండి:**
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### Foundry Localను ప్రారంభించడం
```bash
# Start the runtime and run a small model from the current catalog
foundry run qwen3-0.6b

# Check service status
foundry server status

# List available models
foundry model list
```

### SDK వినియోగం (Python)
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

### Foundry Localను ధృవీకరించడం
```bash
# Service status and endpoint
foundry server status

# List loaded models (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models

# Note: Port is displayed when running 'foundry server status'
```

### నమూనాల కోసం ఎన్విరాన్‌మెంట్ వేరియబుల్‌లు

చాలా నమూనాలు ఈ ఎన్విరాన్‌మెంట్ వేరియబుల్‌లను ఉపయోగిస్తాయి:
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

**గమనిక**: Foundry Local SDK 2.5.0 డిఫాల్ట్‌గా ఇన్-ప్రాసెస్‌లో ఇన్‌ఫరెన్స్‌ను అమలు చేస్తుంది. OpenAI-compatible HTTPను ఉపయోగించే నమూనాలు ఐచ్ఛిక వెబ్ సేవను స్పష్టంగా ప్రారంభించి, అది నివేదించిన URLను ఉపయోగించాలి. కాటలాగ్ అలియాస్‌లు మరియు అందుబాటులోని వేరియంట్‌లు హార్డ్‌వేర్‌పై ఆధారపడి ఉంటాయి; కాలక్రమేణా మారవచ్చు. Python ప్యాకేజీ Alphaగా వర్గీకరించబడింది; CLI Preview దశలో ఉంది.

## బిల్డ్ మరియు డిప్లాయ్‌మెంట్

### కంటెంట్ డిప్లాయ్‌మెంట్

ఈ రిపాజిటరీ ప్రధానంగా డాక్యుమెంటేషన్ మాత్రమే - కంటెంట్ కోసం బిల్డ్ ప్రక్రియ అవసరం లేదు.

### నమూనా అప్లికేషన్ బిల్డింగ్

**Electron అప్లికేషన్ (Module08/నమూనాలు/08):**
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

**Python నమూనాలు:**
బిల్డ్ ప్రక్రియ లేదు - నమూనాలను నేరుగా Python ఇంటర్‌ప్రెటర్‌తో అమలు చేయవచ్చు.

## సాధారణ సమస్యలు మరియు పరిష్కార మార్గాలు

> **చిట్కా**: చూడండి [GitHub సమస్యలు](https://github.com/microsoft/edgeai-for-beginners/issues) తెలిసిన సమస్యలు మరియు పరిష్కారాల కోసం.

### తీవ్రమైన సమస్యలు (పని నిలిపివేసేవి)

#### Foundry Local అమలులో లేదు
**సమస్య:** కనెక్షన్ లోపాల వల్ల నమూనాలు విఫలమవుతున్నాయి

**పరిష్కారం:**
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

### సాధారణ సమస్యలు (మధ్యస్థం)

#### Python వర్చువల్ ఎన్విరాన్‌మెంట్ సమస్యలు
**సమస్య:** మాడ్యూల్ దిగుమతి లోపాలు

**పరిష్కారం:**
```bash
# Ensure virtual environment is activated
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

#### Electron బిల్డ్ సమస్యలు
**సమస్య:** npm install లేదా బిల్డ్ విఫలమవుతోంది

**పరిష్కారం:**
```bash
cd Module08/samples/08
# Clean install
npm run clean
rm -rf node_modules package-lock.json
npm install
```

### వర్క్‌ఫ్లో సమస్యలు (స్వల్పం)

#### అనువాద వర్క్‌ఫ్లో విభేదాలు
**సమస్య:** అనువాద PR మీ మార్పులతో విభేదిస్తోంది

**పరిష్కారం:**
- ఆంగ్ల మూల ఫైళ్లను మాత్రమే సవరించండి
- అనువాదాలను ఆటోమేటెడ్ అనువాద వర్క్‌ఫ్లో నిర్వహించనివ్వండి
- విభేదాలు వస్తే, అనువాదాలు విలీనం అయిన తర్వాత `main` ను మీ బ్రాంచ్‌లో విలీనం చేయండి

#### మోడల్ డౌన్‌లోడ్ వైఫల్యాలు
**సమస్య:** Foundry Local మోడళ్లను డౌన్‌లోడ్ చేయడంలో విఫలమవుతోంది

**పరిష్కారం:**
```bash
# Check internet connectivity
# Clear model cache and retry
foundry cache remove <model-alias>
foundry run <model-alias>

# Check available disk space (models can be 2-16GB)
# Verify firewall settings allow downloads
```

## అదనపు వనరులు

### అభ్యాస మార్గాలు
- **ప్రారంభకుల మార్గం:** మాడ్యూల్‌లు 01-02 (7-9 గంటలు)
- **మధ్యంతర మార్గం:** మాడ్యూల్‌లు 03-04 (9-11 గంటలు)
- **అధునాతన మార్గం:** మాడ్యూల్‌లు 05-07 (12-15 గంటలు)
- **నిపుణుల మార్గం:** మాడ్యూల్ 08 (8-10 గంటలు)
- **ప్రయోగాత్మక వర్క్‌షాప్:** Workshop మెటీరియల్‌లు (6-8 గంటలు)

### ప్రధాన మాడ్యూల్ కంటెంట్
- **Module01:** EdgeAI ప్రాథమికాలు మరియు వాస్తవ ప్రపంచ కేస్ స్టడీలు
- **Module02:** Small Language Model (SLM) కుటుంబాలు మరియు ఆర్కిటెక్చర్‌లు
- **Module03:** స్థానిక మరియు క్లౌడ్ డిప్లాయ్‌మెంట్ వ్యూహాలు
- **Module04:** బహుళ ఫ్రేమ్‌వర్క్‌లతో మోడల్ ఆప్టిమైజేషన్ (Llama.cpp, Microsoft Olive, OpenVINO, Qualcomm QNN, Apple MLX)
- **Module05:** SLMOps - ఉత్పత్తి కార్యకలాపాలు
- **Module06:** AI ఏజెంట్లు మరియు ఫంక్షన్ కాలింగ్
- **Module07:** ప్లాట్‌ఫారమ్-నిర్దిష్ట అమలులు
- **Module08:** 10 సమగ్ర నమూనాలతో Foundry Local టూల్‌కిట్

### బాహ్య ఆధారాలు
- [Microsoft Foundry Local](https://github.com/microsoft/Foundry-Local) - OpenAI-అనుకూల APIతో స్థానిక AI మోడల్ రన్‌టైమ్
  - [డాక్యుమెంటేషన్](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
  - [Python SDK 2.5.0](https://github.com/microsoft/Foundry-Local/blob/releases/rel-2.5.0/sdk_v2/python/README.md)
  - [JavaScript SDK](https://github.com/microsoft/Foundry-Local/tree/main/sdk/javascript)
- [Llama.cpp](https://github.com/ggml-org/llama.cpp) - ఆప్టిమైజేషన్ ఫ్రేమ్‌వర్క్
- [Microsoft Olive](https://microsoft.github.io/Olive/) - మోడల్ ఆప్టిమైజేషన్ టూల్‌కిట్
- [OpenVINO](https://docs.openvino.ai/) - Intel ఆప్టిమైజేషన్ టూల్‌కిట్

## ప్రాజెక్ట్-నిర్దిష్ట గమనికలు

### Module08 నమూనా అప్లికేషన్లు

రిపాజిటరీలో 10 సమగ్ర నమూనా అప్లికేషన్లు ఉన్నాయి:

1. **01-REST చాట్ త్వరిత ప్రారంభం** - ప్రాథమిక OpenAI SDK అనుసంధానం
2. **02-OpenAI SDK అనుసంధానం** - అధునాతన SDK ఫీచర్లు
3. **03-మోడల్ కనుగొనడం మరియు బెంచ్‌మార్కింగ్** - మోడల్ పోలిక సాధనాలు
4. **04-Chainlit RAG అప్లికేషన్** - రిట్రీవల్-ఆగ్మెంటెడ్ జనరేషన్
5. **05-బహుళ-ఏజెంట్ ఆర్కెస్ట్రేషన్** - ప్రాథమిక ఏజెంట్ సమన్వయం
6. **06-మోడల్స్-యాజ్-టూల్స్ రూటర్** - తెలివైన మోడల్ రూటింగ్
7. **07-డైరెక్ట్ API క్లయింట్** - తక్కువ-స్థాయి API అనుసంధానం
8. **08-Windows 11 చాట్ యాప్** - స్థానిక Electron డెస్క్‌టాప్ అప్లికేషన్
9. **09-అధునాతన బహుళ-ఏజెంట్ సిస్టమ్** - సంక్లిష్ట ఏజెంట్ ఆర్కెస్ట్రేషన్
10. **10-Foundry Tools ఫ్రేమ్‌వర్క్** - LangChain/Semantic Kernel అనుసంధానం

### వర్క్‌షాప్ నమూనా అప్లికేషన్లు

వర్క్‌షాప్‌లో ఆచరణాత్మక అమలులతో 6 క్రమానుగత సెషన్‌లు ఉన్నాయి:

1. **సెషన్ 01** - Foundry Local అనుసంధానంతో చాట్ ప్రారంభ సెటప్
2. **సెషన్ 02** - RAGASతో RAG పైప్‌లైన్ మరియు మూల్యాంకనం
3. **సెషన్ 03** - ఓపెన్-సోర్స్ మోడళ్ల బెంచ్‌మార్కింగ్
4. **సెషన్ 04** - మోడల్ పోలిక మరియు ఎంపిక
5. **సెషన్ 05** - బహుళ-ఏజెంట్ ఆర్కెస్ట్రేషన్ సిస్టమ్‌లు
6. **సెషన్ 06** - మోడల్ రూటింగ్ మరియు పైప్‌లైన్ నిర్వహణ

ప్రతి నమూనా Foundry Localతో ఎడ్జ్ AI అభివృద్ధిలోని విభిన్న అంశాలను ప్రదర్శిస్తుంది.

### పనితీరు పరిగణనలు

- SLMలు ఎడ్జ్ అమలు కోసం ఆప్టిమైజ్ చేయబడ్డాయి (2-16GB RAM)
- స్థానిక ఇన్‌ఫరెన్స్ 50-500ms ప్రతిస్పందన సమయాలను అందిస్తుంది
- క్వాంటైజేషన్ పద్ధతులు 85% పనితీరును నిలుపుకుంటూ పరిమాణాన్ని 75% తగ్గిస్తాయి
- స్థానిక మోడళ్లతో నిజ-సమయ సంభాషణ సామర్థ్యాలు

### భద్రత మరియు గోప్యత

- ప్రాసెసింగ్ అంతా స్థానికంగానే జరుగుతుంది - క్లౌడ్‌కు డేటా పంపబడదు
- గోప్యతకు సున్నితమైన అప్లికేషన్లకు అనుకూలం (ఆరోగ్య సంరక్షణ, ఆర్థిక సేవలు)
- డేటా సార్వభౌమత్వ అవసరాలను తీరుస్తుంది
- Foundry Local పూర్తిగా స్థానిక హార్డ్‌వేర్‌పై నడుస్తుంది

## సహాయం పొందడం

### డాక్యుమెంటేషన్

- **ప్రధాన README**: [README.md](README.md) - రిపాజిటరీ అవలోకనం మరియు అభ్యాస మార్గాలు
- **అధ్యయన మార్గదర్శి**: [STUDY_GUIDE.md](STUDY_GUIDE.md) - అభ్యాస వనరులు మరియు కాలక్రమం
- **మద్దతు**: [SUPPORT.md](SUPPORT.md) - సహాయం ఎలా పొందాలి
- **భద్రత**: [SECURITY.md](SECURITY.md) - భద్రతా సమస్యలను నివేదించడం

### సముదాయ మద్దతు

- **GitHub Issues**: [బగ్‌లను నివేదించండి లేదా ఫీచర్‌లను అభ్యర్థించండి](https://github.com/microsoft/edgeai-for-beginners/issues)
- **GitHub Discussions**: [ప్రశ్నలు అడగండి మరియు ఆలోచనలు పంచుకోండి](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **Foundry Local Issues**: [Foundry Localకు సంబంధించిన సాంకేతిక సమస్యలు](https://github.com/microsoft/Foundry-Local/issues)

### సంప్రదింపు

- **నిర్వాహకులు**: చూడండి [CODEOWNERS](https://github.com/microsoft/edgeai-for-beginners/blob/main/.github/CODEOWNERS)
- **భద్రతా సమస్యలు**: లోని బాధ్యతాయుతమైన వెల్లడింపు విధానాన్ని అనుసరించండి [SECURITY.md](SECURITY.md)
- **Microsoft మద్దతు**: ఎంటర్‌ప్రైజ్ మద్దతు కోసం, Microsoft కస్టమర్ సేవను సంప్రదించండి

### అదనపు వనరులు

- **Microsoft Learn**: [AI మరియు మెషిన్ లెర్నింగ్ అభ్యాస మార్గాలు](https://learn.microsoft.com/training/browse/?products=ai-services)
- **Foundry Local డాక్యుమెంటేషన్**: [అధికారిక డాక్స్](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
- **సముదాయ నమూనాలు**: చూడండి [GitHub Discussions](https://github.com/microsoft/edgeai-for-beginners/discussions) సముదాయ సహకారాల కోసం

---

**ఇది ఎడ్జ్ AI అభివృద్ధిని బోధించడంపై దృష్టి సారించిన విద్యా రిపాజిటరీ. ప్రధాన సహకార విధానం విద్యా కంటెంట్‌ను మెరుగుపరచడం మరియు జోడించడం/ఎడ్జ్ AI భావనలను ప్రదర్శించే నమూనా అప్లికేషన్లను మెరుగుపరచడం.**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->