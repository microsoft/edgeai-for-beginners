# AGENTS.md

> **EdgeAI for Beginners मा योगदानका लागि विकासकर्ता मार्गदर्शिका**
> 
> यस कागजातमा यो रिपोजिटरीसँग काम गर्ने विकासकर्ता, AI एजेन्ट र योगदानकर्ताहरूका लागि विस्तृत जानकारी दिइएको छ। यसमा सेटअप, विकास कार्यप्रवाह, परीक्षण र उत्तम अभ्यासहरू समेटिएका छन्।
> 
> **अन्तिम अद्यावधिक**: डिसेम्बर १२, २०२६ | **कागजात संस्करण**: 3.1

## विषयसूची

- [परियोजना अवलोकन](#project-overview)
- [रिपोजिटरी संरचना](#repository-structure)
- [पूर्वापेक्षाहरू](#prerequisites)
- [सेटअप आदेशहरू](#setup-commands)
- [विकास कार्यप्रवाह](#development-workflow)
- [परीक्षण निर्देशनहरू](#testing-instructions)
- [कोड शैलीसम्बन्धी दिशानिर्देशहरू](#code-style-guidelines)
- [पुल अनुरोधसम्बन्धी दिशानिर्देशहरू](#pull-request-guidelines)
- [अनुवाद प्रणाली](#translation-system)
- [Foundry Local एकीकरण](#foundry-local-integration)
- [निर्माण र परिनियोजन](#build-and-deployment)
- [सामान्य समस्या र समाधान](#common-issues-and-troubleshooting)
- [थप स्रोतहरू](#additional-resources)
- [परियोजनासम्बन्धी विशेष टिप्पणीहरू](#project-specific-notes)
- [मद्दत प्राप्त गर्नुहोस्](#getting-help)

## परियोजना अवलोकन

EdgeAI for Beginners एउटा व्यापक शैक्षिक रिपोजिटरी हो, जसले Small Language Models प्रयोग गरेर Edge AI विकास सिकाउँछ (SLM)। यस पाठ्यक्रममा EdgeAI का आधारभूत कुरा, मोडेल परिनियोजन, अनुकूलनका प्रविधि र Microsoft Foundry Local तथा विभिन्न AI फ्रेमवर्क प्रयोग गरेर तयार उत्पादन-योग्य कार्यान्वयनहरू समेटिएका छन्।

**मुख्य प्रविधिहरू:**
- सामान्य नमुनाहरूका लागि Python 3.8+; Foundry Local SDK नमुनाहरूका लागि Python 3.11+
- .NET C# (AI/ML नमुनाहरू)
- JavaScript/Electron सहित Node.js (डेस्कटप अनुप्रयोगहरूका लागि)
- Microsoft Foundry Local SDK
- Microsoft Windows ML 
- VSCode AI Toolkit
- OpenAI SDK
- AI फ्रेमवर्कहरू: LangChain, Semantic Kernel, Chainlit
- मोडेल अनुकूलन: Llama.cpp, Microsoft Olive, OpenVINO, Apple MLX

**रिपोजिटरीको प्रकार:** ८ मोड्युल र १० वटा व्यापक नमुना अनुप्रयोगहरू भएको शैक्षिक सामग्री रिपोजिटरी

**वास्तुकला:** एज AI परिनियोजनका ढाँचाहरू देखाउने व्यावहारिक नमुनासहितको बहु-मोड्युल सिकाइ मार्ग

## रिपोजिटरी संरचना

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

## पूर्वापेक्षाहरू

### आवश्यक उपकरणहरू

- **Python 3.11+** - Foundry Local SDK 2.5.0 नमुनाहरूका लागि; अन्य उदाहरणका आफ्नै आवश्यकताहरू हुन सक्छन्
- **Node.js 16+** - Electron नमुना अनुप्रयोगका लागि
- **Git** - संस्करण नियन्त्रणका लागि
- **Microsoft Foundry Local** - AI मोडेलहरू स्थानीय रूपमा चलाउनका लागि

### सिफारिस गरिएका उपकरणहरू

- **Visual Studio Code** - Python, Jupyter र Pylance एक्सटेन्सनसहित
- **Windows Terminal** - अझ राम्रो कमान्ड-लाइन अनुभवका लागि (Windows प्रयोगकर्ताहरू)
- **Docker** - कन्टेनरमा आधारित विकासका लागि (वैकल्पिक)

### प्रणाली आवश्यकताहरू

- **RAM**: न्यूनतम 8GB; बहु-मोडेल अवस्थाका लागि 16GB+ सिफारिस गरिन्छ
- **भण्डारण**: मोडेल र निर्भरताका लागि 10GB+ खाली ठाउँ
- **OS**: Windows 10/11, macOS 11+ वा Linux (Ubuntu 20.04+)
- **हार्डवेयर**: AVX2 समर्थन भएको CPU; GPU (CUDA, Qualcomm NPU) वैकल्पिक तर सिफारिस गरिन्छ

### आवश्यक पूर्वज्ञान

- Python प्रोग्रामिङको आधारभूत बुझाइ
- कमान्ड-लाइन इन्टरफेससँग परिचित
- AI/ML अवधारणाहरूको बुझाइ (नमुना विकासका लागि)
- Git कार्यप्रवाह र पुल अनुरोध प्रक्रिया

## सेटअप आदेशहरू

### रिपोजिटरी सेटअप

```bash
# Clone the repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners

# No build step required - this is primarily an educational content repository
```

### Python नमुना सेटअप (Module08 र Workshop नमुनाहरू)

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

### Node.js नमुना सेटअप (नमुना 08 - Windows Chat App)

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

### Foundry Local सेटअप

नमुनाहरू चलाउन Foundry Local आवश्यक छ। आधिकारिक रिपोजिटरीबाट डाउनलोड र स्थापना गर्नुहोस्:

**स्थापना:**
- **Windows**: `winget install Microsoft.FoundryLocal`
- **macOS**: `brew tap microsoft/foundrylocal && brew install foundrylocal`
- **म्यानुअल**: यहाँबाट डाउनलोड गर्नुहोस् [रिलिज पृष्ठ](https://github.com/microsoft/Foundry-Local/releases)

**द्रुत सुरुवात:**
```bash
# Run a small model in the current Foundry Local catalog
foundry run qwen3-0.6b

# List available models
foundry model list

# Check service status
foundry server status
```

**टिप्पणी**: Foundry Local ले तपाईंको हार्डवेयरका लागि सबैभन्दा उपयुक्त मोडेल भेरियन्ट स्वतः चयन गर्छ (CUDA GPU, Qualcomm NPU वा CPU).

### GA स्थिति र API निर्देशन

- Microsoft ले Foundry Local सामान्य उपलब्धतामा पुगेको घोषणा गरेको छ, तर प्रत्येक SDK वा उपकरणको जीवनचक्र पनि उस्तै छ भनी नमान्नुहोस्। 2026-12-13 सम्ममा, पछिल्लो Python प्याकेज `foundry-local-sdk` 2.5.0 लाई PyPI मा Alpha का रूपमा वर्गीकृत गरिएको छ; अघिल्लो 1.2.4 प्याकेज पनि Alpha का रूपमा वर्गीकृत छ। यी नमुनाहरूका लागि पिन गरिएको 2.5.0 प्याकेज प्रयोग गर्नुहोस्, तर आधिकारिक प्याकेज मेटाडेटाले GA रिलिज पुष्टि नगरेसम्म यसको Python API लाई Alpha भनेर उल्लेख गर्नुहोस्।
- Foundry Local CLI Microsoft Learn मा Preview अवस्थामा छ। पछिल्लो CLI रिलिज `cli-preview-0.14.0`हो; CLI निर्देशनहरूलाई GA नभई Preview भनेर उल्लेख गर्नुहोस्।
- पाठ्यक्रमका Azure क्लाउड उदाहरणहरूले सामान्य उपलब्धतामा रहेको Microsoft Foundry Models v1 OpenAI-compatible API प्रयोग गर्छन्। आधार URL यसरी सेट गर्नुहोस् `<resource-endpoint>/openai/v1/`; मिति तोकिएको `api-version` प्यारामिटर नथप्नुहोस्। पाठ्यक्रमले हाल `azure-ai-projects`प्रयोग गर्दैन, त्यसैले प्रयोग नगरिने निर्भरताका रूपमा यसलाई नथप्नुहोस्।
- पाठ्यक्रमका वातावरणहरूमा Python OpenAI क्लाइन्टको न्यूनतम संस्करण `3.68.0`हो। requirements फाइल र notebook स्थापना सेलहरूमा यो न्यूनतम संस्करण एउटै राख्नुहोस्।

आधिकारिक स्थिति सन्दर्भहरू:

- [Foundry Local GA घोषणा](https://devblogs.microsoft.com/foundry/foundry-local-ga/)
- [PyPI मा Foundry Local Python SDK](https://pypi.org/project/foundry-local-sdk/)
- [Foundry Local CLI सन्दर्भ](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
- [Microsoft Foundry Models v1 API जीवनचक्र](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [PyPI मा OpenAI Python SDK](https://pypi.org/project/openai/)

## विकास कार्यप्रवाह

### सामग्री विकास

यस रिपोजिटरीमा मुख्यतः **Markdown शैक्षिक सामग्री**. परिवर्तन गर्दा:

1. सम्पादन गर्नुहोस् `.md` उपयुक्त मोड्युल डाइरेक्टरीका फाइलहरू
2. विद्यमान ढाँचाहरू पालना गर्नुहोस्
3. कोड उदाहरणहरू सही र परीक्षण गरिएका छन् भनी सुनिश्चित गर्नुहोस्
4. आवश्यक भएमा सम्बन्धित अनुवादित सामग्री अद्यावधिक गर्नुहोस् (वा स्वचालनलाई त्यसो गर्न दिनुहोस्)

### नमुना अनुप्रयोग विकास

Module08 का Python नमुनाहरूका लागि (नमुनाहरू 01-07, 09-10):
```bash
cd Module08
python samples/01/chat_quickstart.py "Test message"
```

Workshop का Python नमुनाहरूका लागि:
```bash
cd Workshop/samples/session01
python chat_bootstrap.py "Test message"
```

Electron नमुनाका लागि (नमुना 08):
```bash
cd Module08/samples/08
npm run dev  # Development with hot reload
```

### नमुना अनुप्रयोगहरूको परीक्षण

Python नमुनाहरूमा स्वचालित परीक्षण छैन, तर चलाएर तिनको प्रमाणीकरण गर्न सकिन्छ:
```bash
# Test basic chat functionality
python samples/01/chat_quickstart.py "Hello"

# Test with specific model
set MODEL=phi-4-mini
python samples/02/openai_sdk_client.py
```

Electron नमुनामा परीक्षण पूर्वाधार छ:
```bash
cd Module08/samples/08
npm test           # Run unit tests
npm run test:e2e   # Run end-to-end tests
npm run lint       # Check code style
```

## परीक्षण निर्देशनहरू

### सामग्री प्रमाणीकरण

रिपोजिटरीले स्वचालित अनुवाद कार्यप्रवाह प्रयोग गर्छ। अनुवादका लागि म्यानुअल परीक्षण आवश्यक छैन।

**सामग्री परिवर्तनको म्यानुअल प्रमाणीकरण:**
1. पूर्वावलोकन गरेर Markdown रेन्डरिङ जाँच गर्नुहोस् `.md` फाइलहरू
2. सबै लिङ्कले वैध गन्तव्यमा लैजान्छन् भनी सुनिश्चित गर्नुहोस्
3. कागजातमा समावेश गरिएका कुनै पनि कोड स्निपेट परीक्षण गर्नुहोस्
4. तस्बिरहरू सही रूपमा लोड हुन्छन् भनी जाँच गर्नुहोस्

### नमुना अनुप्रयोग परीक्षण

**Module08/नमुनाहरू/08 (Electron अनुप्रयोग) मा व्यापक परीक्षण व्यवस्था छ:**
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

**Python नमुनाहरूको म्यानुअल परीक्षण गर्नुपर्छ:**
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

## कोड शैलीसम्बन्धी दिशानिर्देशहरू

### Markdown सामग्री

- शीर्षकहरूको एकरूप तहक्रम प्रयोग गर्नुहोस् (# शीर्षकका लागि ## मुख्य खण्डहरूका लागि ### उपखण्डहरूका लागि)
- भाषा निर्दिष्ट गरिएको कोड ब्लक समावेश गर्नुहोस्: ```python, ```bash, ```javascript
- तालिका, सूची र जोड दिने पाठका लागि विद्यमान ढाँचा पालना गर्नुहोस्
- पङ्क्तिहरू पढ्न सजिलो राख्नुहोस् (लक्ष्य राख्नुहोस् ~८०-१०० अक्षर, तर कडा नियम होइन)
- आन्तरिक सन्दर्भका लागि सापेक्ष लिङ्क प्रयोग गर्नुहोस्

### Python कोड शैली

- PEP 8 परम्परा पालना गर्नुहोस्
- उपयुक्त ठाउँमा type hint प्रयोग गर्नुहोस्
- फङ्सन र क्लासका लागि docstring समावेश गर्नुहोस्
- अर्थपूर्ण भेरिएबल नाम प्रयोग गर्नुहोस्
- फङ्सनहरूलाई केन्द्रित र संक्षिप्त राख्नुहोस्

### JavaScript/Node.js कोड शैली

```bash
# Electron sample follows ESLint configuration
cd Module08/samples/08
npm run lint        # Check for style issues
npm run lint:fix    # Auto-fix style issues
npm run format      # Format with Prettier
```

**मुख्य परम्पराहरू:**
- नमुना 08 मा ESLint कन्फिगरेसन उपलब्ध छ
- कोड ढाँचाका लागि Prettier
- आधुनिक ES6+ सिन्ट्याक्स प्रयोग गर्नुहोस्
- कोडबेसमा विद्यमान ढाँचाहरू पालना गर्नुहोस्

## पुल अनुरोधसम्बन्धी दिशानिर्देशहरू

### योगदान कार्यप्रवाह

1. **रिपोजिटरी फोर्क गर्नुहोस्** र यसबाट नयाँ शाखा सिर्जना गर्नुहोस् `main`
2. **आफ्ना परिवर्तन गर्नुहोस्** कोड शैलीसम्बन्धी दिशानिर्देशहरू पालना गर्दै
3. **राम्ररी परीक्षण गर्नुहोस्** माथिका परीक्षण निर्देशनहरू प्रयोग गरेर
4. **स्पष्ट सन्देशसहित कमिट गर्नुहोस्** Conventional Commits ढाँचा पालना गर्दै
5. **आफ्नो फोर्कमा पुश गर्नुहोस्** र पुल अनुरोध सिर्जना गर्नुहोस्
6. **प्रतिक्रियाको जवाफ दिनुहोस्** समीक्षाका क्रममा अनुरक्षकहरूबाट प्राप्त

### शाखा नामकरण परम्परा

- `feature/<module>-<description>` - नयाँ सुविधा वा सामग्रीका लागि
- `fix/<module>-<description>` - बग समाधानका लागि
- `docs/<description>` - कागजात सुधारका लागि
- `refactor/<description>` - कोड पुनर्संरचनाका लागि

### कमिट सन्देशको ढाँचा

पालना गर्नुहोस् [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(<scope>): <description>

[optional body]

[optional footer]
```

**उदाहरणहरू:**
```
feat(Module08): add intent-based routing notebook
docs(AGENTS): update Foundry Local setup instructions
fix(samples/08): resolve Electron build issue
```

### शीर्षकको ढाँचा
```
[ModuleXX] Brief description of change
```
वा
```
[Module08/samples/XX] Description for sample changes
```

### आचार संहिता

सबै योगदानकर्ताले पालना गर्नुपर्छ [Microsoft Open Source आचार संहिता](https://opensource.microsoft.com/codeofconduct/)। कृपया समीक्षा गर्नुहोस् [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) योगदान गर्नुअघि।

### पेस गर्नुअघि

**सामग्री परिवर्तनका लागि:**
- परिमार्जित सबै Markdown फाइलको पूर्वावलोकन गर्नुहोस्
- लिङ्क र तस्बिरहरू काम गर्छन् भनी सुनिश्चित गर्नुहोस्
- टाइप र व्याकरणसम्बन्धी त्रुटि जाँच गर्नुहोस्

**नमुना कोड परिवर्तनका लागि (Module08/नमुनाहरू/08):**
```bash
npm run lint
npm test
```

**Python नमुना परिवर्तनका लागि:**
- नमुना सफलतापूर्वक चल्छ भनी परीक्षण गर्नुहोस्
- त्रुटि व्यवस्थापनले काम गर्छ भनी सुनिश्चित गर्नुहोस्
- Foundry Local सँगको अनुकूलता जाँच गर्नुहोस्

### समीक्षा प्रक्रिया

- शैक्षिक सामग्रीको शुद्धता र स्पष्टताका लागि समीक्षा गरिन्छ
- कोड नमुनाहरूको कार्यक्षमता परीक्षण गरिन्छ
- अनुवाद अद्यावधिकहरू GitHub Actions मार्फत स्वचालित रूपमा व्यवस्थापन गरिन्छ

## अनुवाद प्रणाली

**महत्त्वपूर्ण:** यो रिपोजिटरीले GitHub Actions मार्फत स्वचालित अनुवाद प्रयोग गर्छ।

- अनुवादहरू यहाँ छन् `/translations/` डाइरेक्टरीमा (५०+ भाषाहरू)
- स्वचालित रूपमा यसमार्फत `co-op-translator.yml` कार्यप्रवाह
- **अनुवाद फाइलहरू म्यानुअल रूपमा सम्पादन नगर्नुहोस्** - ती फेरि अधिलेखन हुनेछन्
- रूट र मोड्युल डाइरेक्टरीका अंग्रेजी स्रोत फाइल मात्र सम्पादन गर्नुहोस्
- अनुवादहरू पुश गर्दा स्वतः सिर्जना हुन्छन् `main` शाखामा

## Foundry Local एकीकरण

अधिकांश Module08 नमुनाहरूका लागि Microsoft Foundry Local चलिरहेको हुनुपर्छ।

### स्थापना र सेटअप

**Foundry Local स्थापना गर्नुहोस्:**
```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Python SDK स्थापना गर्नुहोस्:**
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### Foundry Local सुरु गर्दै
```bash
# Start the runtime and run a small model from the current catalog
foundry run qwen3-0.6b

# Check service status
foundry server status

# List available models
foundry model list
```

### SDK प्रयोग (Python)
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

### Foundry Local प्रमाणीकरण
```bash
# Service status and endpoint
foundry server status

# List loaded models (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models

# Note: Port is displayed when running 'foundry server status'
```

### नमुनाहरूका लागि वातावरणीय चरहरू

अधिकांश नमुनाहरूले यी वातावरणीय चरहरू प्रयोग गर्छन्:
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

**टिप्पणी**: Foundry Local SDK 2.5.0 ले पूर्वनिर्धारित रूपमा inference प्रक्रियाभित्रै चलाउँछ। OpenAI-compatible HTTP प्रयोग गर्ने नमुनाहरूले वैकल्पिक वेब सेवा स्पष्ट रूपमा सुरु गरी त्यसले दिएको URL प्रयोग गर्नुपर्छ। क्याटलगका उपनाम र उपलब्ध भेरियन्टहरू हार्डवेयरअनुसार फरक हुन्छन् र समयसँगै परिवर्तन हुन सक्छन्। Python प्याकेज Alpha का रूपमा वर्गीकृत छ; CLI Preview अवस्थामा छ।

## निर्माण र परिनियोजन

### सामग्री परिनियोजन

यो रिपोजिटरी मुख्यतः कागजात हो - सामग्रीका लागि निर्माण प्रक्रिया आवश्यक छैन।

### नमुना अनुप्रयोग निर्माण

**Electron अनुप्रयोग (Module08/नमुनाहरू/08):**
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

**Python नमुनाहरू:**
निर्माण प्रक्रिया छैन - नमुनाहरू Python interpreter बाट सिधै चलाइन्छन्।

## सामान्य समस्या र समाधान

> **सुझाव**: हेर्नुहोस् [GitHub Issues](https://github.com/microsoft/edgeai-for-beginners/issues) ज्ञात समस्या र समाधानका लागि।

### गम्भीर समस्याहरू (काम अवरुद्ध गर्ने)

#### Foundry Local चलिरहेको छैन
**समस्या:** नमुनाहरूमा जडानसम्बन्धी त्रुटि आउँछ

**समाधान:**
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

### सामान्य समस्याहरू (मध्यम)

#### Python भर्चुअल वातावरणसम्बन्धी समस्या
**समस्या:** मोड्युल आयातसम्बन्धी त्रुटि

**समाधान:**
```bash
# Ensure virtual environment is activated
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

#### Electron निर्माणसम्बन्धी समस्या
**समस्या:** npm install वा निर्माण असफल हुन्छ

**समाधान:**
```bash
cd Module08/samples/08
# Clean install
npm run clean
rm -rf node_modules package-lock.json
npm install
```

### कार्यप्रवाहसम्बन्धी समस्या (सामान्य)

#### अनुवाद कार्यप्रवाह द्वन्द्व
**समस्या:** अनुवाद PR तपाईंका परिवर्तनसँग द्वन्द्वमा छ

**समाधान:**
- अंग्रेजी स्रोत फाइल मात्र सम्पादन गर्नुहोस्
- अनुवाद स्वचालित कार्यप्रवाहलाई व्यवस्थापन गर्न दिनुहोस्
- द्वन्द्व भएमा, मर्ज भएपछि `main` लाई आफ्नो शाखामा मर्ज गर्नुहोस्

#### मोडेल डाउनलोड असफलता
**समस्या:** Foundry Local ले मोडेल डाउनलोड गर्न सक्दैन

**समाधान:**
```bash
# Check internet connectivity
# Clear model cache and retry
foundry cache remove <model-alias>
foundry run <model-alias>

# Check available disk space (models can be 2-16GB)
# Verify firewall settings allow downloads
```

## थप स्रोतहरू

### सिकाइ मार्गहरू
- **सुरुआती मार्ग:** मोड्युल 01-02 (७-९ घण्टा)
- **मध्यम स्तरको मार्ग:** मोड्युल 03-04 (९-११ घण्टा)
- **उन्नत मार्ग:** मोड्युल 05-07 (१२-१५ घण्टा)
- **विशेषज्ञ मार्ग:** मोड्युल 08 (८-१० घण्टा)
- **व्यावहारिक कार्यशाला:** कार्यशालाका सामग्रीहरू (६-८ घण्टा)

### मुख्य मोड्युल सामग्री
- **Module01:** EdgeAI का आधारभूत कुरा र वास्तविक संसारका केस अध्ययनहरू
- **Module02:** Small Language Model (SLM) परिवार र वास्तुकलाहरू
- **Module03:** स्थानीय र क्लाउड परिनियोजन रणनीतिहरू
- **Module04:** धेरै फ्रेमवर्क प्रयोग गरेर मोडेल अनुकूलन (Llama.cpp, Microsoft Olive, OpenVINO, Qualcomm QNN, Apple MLX)
- **Module05:** SLMOps - उत्पादन सञ्चालन
- **Module06:** AI एजेन्टहरू र फङ्सन कलिङ
- **Module07:** प्लेटफर्म-विशिष्ट कार्यान्वयनहरू
- **Module08:** १० वटा विस्तृत नमुनासहित Foundry Local टुलकिट

### बाह्य निर्भरताहरू
- [Microsoft Foundry Local](https://github.com/microsoft/Foundry-Local) - OpenAI-सँग मिल्ने API सहितको स्थानीय AI मोडेल रनटाइम
  - [दस्तावेजीकरण](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
  - [Python SDK 2.5.0](https://github.com/microsoft/Foundry-Local/blob/releases/rel-2.5.0/sdk_v2/python/README.md)
  - [JavaScript SDK](https://github.com/microsoft/Foundry-Local/tree/main/sdk/javascript)
- [Llama.cpp](https://github.com/ggml-org/llama.cpp) - अनुकूलन फ्रेमवर्क
- [Microsoft Olive](https://microsoft.github.io/Olive/) - मोडेल अनुकूलन टुलकिट
- [OpenVINO](https://docs.openvino.ai/) - Intel को अनुकूलन टुलकिट

## परियोजना-विशिष्ट टिप्पणीहरू

### Module08 का नमुना अनुप्रयोगहरू

भण्डारमा १० वटा विस्तृत नमुना अनुप्रयोग समावेश छन्:

1. **01-REST Chat Quickstart** - आधारभूत OpenAI SDK एकीकरण
2. **02-OpenAI SDK Integration** - उन्नत SDK सुविधाहरू
3. **03-Model Discovery & Benchmarking** - मोडेल तुलना गर्ने उपकरणहरू
4. **04-Chainlit RAG Application** - पुनःप्राप्ति-वर्धित उत्पादन
5. **05-Multi-Agent Orchestration** - आधारभूत एजेन्ट समन्वय
6. **06-Models-as-Tools Router** - बुद्धिमान मोडेल राउटिङ
7. **07-Direct API Client** - न्यून-स्तरीय API एकीकरण
8. **08-Windows 11 Chat App** - नेटिभ Electron डेस्कटप अनुप्रयोग
9. **09-Advanced Multi-Agent System** - जटिल एजेन्ट संयोजन
10. **10-Foundry Tools Framework** - LangChain/Semantic Kernel एकीकरण

### कार्यशालाका नमुना अनुप्रयोगहरू

कार्यशालामा व्यावहारिक कार्यान्वयनसहित ६ वटा क्रमिक सत्रहरू समावेश छन्:

1. **सत्र ०१** - Foundry Local एकीकरणसहित च्याटको प्रारम्भिक सेटअप
2. **सत्र ०२** - RAGAS प्रयोग गरी RAG पाइपलाइन र मूल्याङ्कन
3. **सत्र ०३** - खुला स्रोतका मोडेलहरूको बेन्चमार्किङ
4. **सत्र ०४** - मोडेल तुलना र छनोट
5. **सत्र ०५** - बहु-एजेन्ट संयोजन प्रणालीहरू
6. **सत्र ०६** - मोडेल राउटिङ र पाइपलाइन व्यवस्थापन

प्रत्येक नमुनाले Foundry Local मार्फत एज AI विकासका विभिन्न पक्षहरू देखाउँछ।

### कार्यसम्पादनसम्बन्धी विचारहरू

- SLM हरू एजमा प्रयोगका लागि अनुकूलित छन् (२-१६ GB RAM)
- स्थानीय इन्फरेन्सले ५०-५०० ms प्रतिक्रिया समय दिन्छ
- क्वान्टाइजेसन प्रविधिले ८५% कार्यसम्पादन कायम राख्दै आकार ७५% सम्म घटाउँछ
- स्थानीय मोडेलहरूसँग वास्तविक-समय संवाद क्षमता

### सुरक्षा र गोपनीयता

- सबै प्रशोधन स्थानीय रूपमा हुन्छ - क्लाउडमा कुनै डेटा पठाइँदैन
- गोपनीयताप्रति संवेदनशील अनुप्रयोगहरूका लागि उपयुक्त (स्वास्थ्य सेवा, वित्त)
- डेटा सार्वभौमिकतासम्बन्धी आवश्यकताहरू पूरा गर्छ
- Foundry Local पूर्ण रूपमा स्थानीय हार्डवेयरमा चल्छ

## सहयोग प्राप्त गर्नुहोस्

### दस्तावेजीकरण

- **मुख्य README**: [README.md](README.md) - भण्डारको परिचय र सिकाइका मार्गहरू
- **अध्ययन मार्गदर्शिका**: [STUDY_GUIDE.md](STUDY_GUIDE.md) - सिकाइका स्रोतहरू र समयरेखा
- **सहयोग**: [SUPPORT.md](SUPPORT.md) - सहयोग कसरी प्राप्त गर्ने
- **सुरक्षा**: [SECURITY.md](SECURITY.md) - सुरक्षा समस्याहरूको रिपोर्ट गर्ने

### समुदायको सहयोग

- **GitHub Issues**: [त्रुटिहरू रिपोर्ट गर्नुहोस् वा सुविधाहरू अनुरोध गर्नुहोस्](https://github.com/microsoft/edgeai-for-beginners/issues)
- **GitHub Discussions**: [प्रश्न सोध्नुहोस् र विचारहरू साझा गर्नुहोस्](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **Foundry Local Issues**: [Foundry Local सम्बन्धी प्राविधिक समस्याहरू](https://github.com/microsoft/Foundry-Local/issues)

### सम्पर्क

- **मर्मतकर्ताहरू**: हेर्नुहोस् [CODEOWNERS](https://github.com/microsoft/edgeai-for-beginners/blob/main/.github/CODEOWNERS)
- **सुरक्षासम्बन्धी समस्याहरू**: मा जिम्मेवार प्रकटीकरण प्रक्रियाको पालना गर्नुहोस् [SECURITY.md](SECURITY.md)
- **Microsoft सहयोग**: व्यवसायिक सहयोगका लागि Microsoft ग्राहक सेवामा सम्पर्क गर्नुहोस्

### थप स्रोतहरू

- **Microsoft Learn**: [AI र मेसिन लर्निङका सिकाइ मार्गहरू](https://learn.microsoft.com/training/browse/?products=ai-services)
- **Foundry Local दस्तावेजीकरण**: [आधिकारिक दस्तावेजहरू](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
- **समुदायका नमुनाहरू**: हेर्नुहोस् [GitHub Discussions](https://github.com/microsoft/edgeai-for-beginners/discussions) समुदायका योगदानहरूका लागि

---

**यो एज AI विकास सिकाउन केन्द्रित शैक्षिक भण्डार हो। यसमा योगदान गर्ने मुख्य तरिका शैक्षिक सामग्री सुधार गर्नु र थप्नु हो/एज AI का अवधारणाहरू देखाउने नमुना अनुप्रयोगहरूलाई अझ राम्रो बनाउनु.**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->