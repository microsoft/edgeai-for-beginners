# AGENTS.md

> **EdgeAI for Beginners मध्ये योगदान देण्यासाठी विकसक मार्गदर्शिका**
> 
> या दस्तऐवजात या रिपॉझिटरीवर काम करणाऱ्या विकसकांसाठी, AI एजंट्ससाठी आणि योगदानकर्त्यांसाठी सर्वसमावेशक माहिती दिली आहे. यात सेटअप, विकास कार्यप्रवाह, चाचणी आणि सर्वोत्तम पद्धतींचा समावेश आहे.
> 
> **शेवटचे अद्यतन**: १२ डिसेंबर २०२६ | **दस्तऐवज आवृत्ती**: 3.1

## अनुक्रमणिका

- [प्रकल्पाचा आढावा](#project-overview)
- [रिपॉझिटरीची रचना](#repository-structure)
- [पूर्वतयारी](#prerequisites)
- [सेटअप कमांड्स](#setup-commands)
- [विकास कार्यप्रवाह](#development-workflow)
- [चाचणी सूचना](#testing-instructions)
- [कोड शैली मार्गदर्शक तत्त्वे](#code-style-guidelines)
- [पुल रिक्वेस्ट मार्गदर्शक तत्त्वे](#pull-request-guidelines)
- [भाषांतर प्रणाली](#translation-system)
- [Foundry Local एकत्रीकरण](#foundry-local-integration)
- [बिल्ड आणि तैनाती](#build-and-deployment)
- [सामान्य समस्या आणि समस्यानिवारण](#common-issues-and-troubleshooting)
- [अतिरिक्त संसाधने](#additional-resources)
- [प्रकल्प-विशिष्ट नोंदी](#project-specific-notes)
- [मदत मिळवा](#getting-help)

## प्रकल्पाचा आढावा

EdgeAI for Beginners ही Small Language Models वापरून Edge AI विकास शिकवणारी सर्वसमावेशक शैक्षणिक रिपॉझिटरी आहे (SLMs). या अभ्यासक्रमात EdgeAI ची मूलतत्त्वे, मॉडेल तैनाती, ऑप्टिमायझेशन तंत्रे आणि Microsoft Foundry Local तसेच विविध AI फ्रेमवर्क वापरून उत्पादनासाठी सज्ज अंमलबजावण्यांचा समावेश आहे.

**मुख्य तंत्रज्ञान:**
- सर्वसाधारण नमुन्यांसाठी Python 3.8+; Foundry Local SDK नमुन्यांसाठी Python 3.11+
- .NET C# (AI/ML नमुने)
- JavaScript/Electron सह Node.js (डेस्कटॉप अनुप्रयोगांसाठी)
- Microsoft Foundry Local SDK
- Microsoft Windows ML 
- VSCode AI Toolkit
- OpenAI SDK
- AI फ्रेमवर्क्स: LangChain, Semantic Kernel, Chainlit
- मॉडेल ऑप्टिमायझेशन: Llama.cpp, Microsoft Olive, OpenVINO, Apple MLX

**रिपॉझिटरीचा प्रकार:** ८ मॉड्यूल्स आणि १० सर्वसमावेशक नमुना अनुप्रयोग असलेली शैक्षणिक सामग्रीची रिपॉझिटरी

**आर्किटेक्चर:** एज AI तैनातीच्या पद्धती दर्शवणाऱ्या व्यावहारिक नमुन्यांसह बहु-मॉड्यूल शिक्षण मार्ग

## रिपॉझिटरीची रचना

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

## पूर्वतयारी

### आवश्यक साधने

- **Python 3.11+** - Foundry Local SDK 2.5.0 नमुन्यांसाठी; इतर उदाहरणांच्या आवश्यकता वेगळ्या असू शकतात
- **Node.js 16+** - Electron नमुना अनुप्रयोगासाठी
- **Git** - आवृत्ती नियंत्रणासाठी
- **Microsoft Foundry Local** - AI मॉडेल्स स्थानिक पातळीवर चालवण्यासाठी

### शिफारस केलेली साधने

- **Visual Studio Code** - Python, Jupyter आणि Pylance एक्स्टेन्शन्ससह
- **Windows Terminal** - अधिक चांगल्या कमांड-लाइन अनुभवासाठी (Windows वापरकर्त्यांसाठी)
- **Docker** - कंटेनरमध्ये विकास करण्यासाठी (पर्यायी)

### सिस्टम आवश्यकता

- **RAM**: किमान 8GB; एकापेक्षा अधिक मॉडेल्सच्या परिस्थितींसाठी 16GB+ शिफारसीय
- **स्टोरेज**: मॉडेल्स आणि अवलंबित घटकांसाठी 10GB+ मोकळी जागा
- **OS**: Windows 10/11, macOS 11+ किंवा Linux (Ubuntu 20.04+)
- **हार्डवेअर**: AVX2 समर्थन असलेला CPU; GPU (CUDA, Qualcomm NPU) पर्यायी, पण शिफारसीय

### पूर्वज्ञानाच्या आवश्यकता

- Python प्रोग्रामिंगची मूलभूत समज
- कमांड-लाइन इंटरफेसची ओळख
- AI/ML संकल्पनांची समज (नमुने विकसित करण्यासाठी)
- Git कार्यप्रवाह आणि पुल रिक्वेस्ट प्रक्रिया

## सेटअप कमांड्स

### रिपॉझिटरी सेटअप

```bash
# Clone the repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners

# No build step required - this is primarily an educational content repository
```

### Python नमुना सेटअप (Module08 आणि Workshop नमुने)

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

नमुने चालवण्यासाठी Foundry Local आवश्यक आहे. अधिकृत रिपॉझिटरीवरून डाउनलोड करून स्थापित करा:

**स्थापना:**
- **Windows**: `winget install Microsoft.FoundryLocal`
- **macOS**: `brew tap microsoft/foundrylocal && brew install foundrylocal`
- **स्वहस्ते**: येथून डाउनलोड करा [रिलीजेस पृष्ठ](https://github.com/microsoft/Foundry-Local/releases)

**त्वरित सुरुवात:**
```bash
# Run a small model in the current Foundry Local catalog
foundry run qwen3-0.6b

# List available models
foundry model list

# Check service status
foundry server status
```

**टीप**: Foundry Local तुमच्या हार्डवेअरसाठी सर्वोत्तम मॉडेल प्रकार आपोआप निवडते (CUDA GPU, Qualcomm NPU किंवा CPU).

### GA स्थिती आणि API मार्गदर्शन

- Microsoft ने Foundry Local सर्वसाधारणपणे उपलब्ध असल्याचे जाहीर केले आहे; मात्र प्रत्येक SDK किंवा साधनाची जीवनचक्र स्थिती सारखीच आहे असे गृहीत धरू नका. 2026-12-13 पर्यंत, नवीनतम Python पॅकेज `foundry-local-sdk` 2.5.0, PyPI वर Alpha म्हणून वर्गीकृत आहे; यापूर्वीचे 1.2.4 पॅकेजही Alpha म्हणून वर्गीकृत आहे. या नमुन्यांसाठी निश्चित केलेले 2.5.0 पॅकेज वापरा; मात्र अधिकृत पॅकेज मेटाडेटामध्ये GA रिलीजची नोंद होईपर्यंत त्याच्या Python API चे वर्णन Alpha असे करा.
- Foundry Local CLI ला Microsoft Learn मध्ये Preview स्थिती आहे. CLI ची नवीनतम रिलीज `cli-preview-0.14.0`आहे; CLI सूचनांचे वर्णन GA म्हणून नव्हे, तर Preview म्हणून करा.
- अभ्यासक्रमातील Azure क्लाउड उदाहरणे सर्वसाधारणपणे उपलब्ध असलेले Microsoft Foundry Models v1 OpenAI-सुसंगत API वापरतात. बेस URL असे सेट करा `<resource-endpoint>/openai/v1/`; दिनांकित `api-version` पॅरामीटर जोडू नका. अभ्यासक्रम सध्या `azure-ai-projects`वापरत नाही, त्यामुळे तो न वापरलेला अवलंबित घटक म्हणून जोडू नका.
- अभ्यासक्रमातील वातावरणांमध्ये OpenAI Python क्लायंटची किमान आवृत्ती `3.68.0`आहे. requirements फाइल्स आणि notebook मधील install सेल्समध्ये ही किमान आवृत्ती एकसारखी ठेवा.

अधिकृत स्थिती संदर्भ:

- [Foundry Local GA घोषणा](https://devblogs.microsoft.com/foundry/foundry-local-ga/)
- [PyPI वरील Foundry Local Python SDK](https://pypi.org/project/foundry-local-sdk/)
- [Foundry Local CLI संदर्भ](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
- [Microsoft Foundry Models v1 API जीवनचक्र](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [PyPI वरील OpenAI Python SDK](https://pypi.org/project/openai/)

## विकास कार्यप्रवाह

### सामग्री विकास

या रिपॉझिटरीमध्ये मुख्यतः **Markdown शैक्षणिक सामग्री**. बदल करताना:

1. योग्य मॉड्यूल निर्देशिकांमधील `.md` फाइल्स संपादित करा
2. आधीपासूनच्या स्वरूप पद्धतींचे अनुसरण करा
3. कोड उदाहरणे अचूक आणि तपासलेली असल्याची खात्री करा
4. आवश्यक असल्यास संबंधित भाषांतरित सामग्री अद्यतनित करा (किंवा स्वयंचलनाला ते करू द्या)

### नमुना अनुप्रयोग विकास

Module08 Python नमुन्यांसाठी (नमुने 01-07, 09-10):
```bash
cd Module08
python samples/01/chat_quickstart.py "Test message"
```

Workshop Python नमुन्यांसाठी:
```bash
cd Workshop/samples/session01
python chat_bootstrap.py "Test message"
```

Electron नमुन्यासाठी (नमुना 08):
```bash
cd Module08/samples/08
npm run dev  # Development with hot reload
```

### नमुना अनुप्रयोगांची चाचणी

Python नमुन्यांसाठी स्वयंचलित चाचण्या नाहीत; ते चालवून त्यांची पडताळणी करता येते:
```bash
# Test basic chat functionality
python samples/01/chat_quickstart.py "Hello"

# Test with specific model
set MODEL=phi-4-mini
python samples/02/openai_sdk_client.py
```

Electron नमुन्यासाठी चाचणी पायाभूत सुविधा आहे:
```bash
cd Module08/samples/08
npm test           # Run unit tests
npm run test:e2e   # Run end-to-end tests
npm run lint       # Check code style
```

## चाचणी सूचना

### सामग्रीची पडताळणी

या रिपॉझिटरीमध्ये स्वयंचलित भाषांतर कार्यप्रवाह वापरले जातात. भाषांतरांसाठी स्वहस्ते चाचणी करण्याची आवश्यकता नाही.

**सामग्रीतील बदलांची स्वहस्ते पडताळणी:**
1. पूर्वावलोकन करून Markdown रेंडरिंग तपासा `.md` फाइल्स
2. सर्व दुवे योग्य लक्ष्यांकडे निर्देश करतात याची खात्री करा
3. दस्तऐवजीकरणातील कोड स्निपेट्स तपासा
4. प्रतिमा योग्यरीत्या लोड होतात याची खात्री करा

### नमुना अनुप्रयोगांची चाचणी

**Module08/नमुने/08 (Electron अनुप्रयोग) याची सर्वसमावेशक चाचणी केली जाते:**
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

**Python नमुन्यांची स्वहस्ते चाचणी करावी:**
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

## कोड शैली मार्गदर्शक तत्त्वे

### Markdown सामग्री

- शीर्षकांची श्रेणी सुसंगत ठेवा (# शीर्षकासाठी, ## मुख्य विभागांसाठी, ### उपविभागांसाठी)
- भाषा निर्दिष्ट करणारे कोड ब्लॉक्स समाविष्ट करा: ```python, ```bash, ```javascript
- तक्ते, याद्या आणि ठळक मजकूर यांसाठी आधीपासूनच्या स्वरूपाचे अनुसरण करा
- ओळी वाचनीय ठेवा (लक्ष्य ठेवा ~80-100 वर्णांचे, पण हे कठोर बंधन नाही)
- अंतर्गत संदर्भांसाठी सापेक्ष दुवे वापरा

### Python कोड शैली

- PEP 8 नियमांचे पालन करा
- योग्य ठिकाणी टाइप हिंट्स वापरा
- फंक्शन्स आणि क्लासेससाठी docstrings समाविष्ट करा
- अर्थपूर्ण व्हेरिएबल नावे वापरा
- फंक्शन्स विशिष्ट कामावर केंद्रित आणि संक्षिप्त ठेवा

### JavaScript/Node.js कोड शैली

```bash
# Electron sample follows ESLint configuration
cd Module08/samples/08
npm run lint        # Check for style issues
npm run lint:fix    # Auto-fix style issues
npm run format      # Format with Prettier
```

**मुख्य नियमावली:**
- नमुना 08 मध्ये ESLint कॉन्फिगरेशन दिले आहे
- कोडचे स्वरूप निश्चित करण्यासाठी Prettier वापरा
- आधुनिक ES6+ सिंटॅक्स वापरा
- कोडबेसमधील आधीपासूनच्या पद्धतींचे अनुसरण करा

## पुल रिक्वेस्ट मार्गदर्शक तत्त्वे

### योगदान कार्यप्रवाह

1. **रिपॉझिटरीचा फोर्क तयार करा** आणि त्यातून नवीन ब्रँच तयार करा `main`
2. **तुमचे बदल करा** कोड शैली मार्गदर्शक तत्त्वांचे पालन करून
3. **संपूर्ण चाचणी करा** वरील चाचणी सूचनांनुसार
4. **स्पष्ट संदेशांसह कमिट करा** conventional commits स्वरूपाचे पालन करून
5. **तुमच्या फोर्कमध्ये पुश करा** आणि पुल रिक्वेस्ट तयार करा
6. **अभिप्रायाला प्रतिसाद द्या** पुनरावलोकनादरम्यान मेंटेनर्सकडून मिळालेल्या

### ब्रँच नामकरण पद्धत

- `feature/<module>-<description>` - नवीन वैशिष्ट्यांसाठी किंवा सामग्रीसाठी
- `fix/<module>-<description>` - दोष दुरुस्त्यांसाठी
- `docs/<description>` - दस्तऐवजीकरणातील सुधारणांसाठी
- `refactor/<description>` - कोड रीफॅक्टरिंगसाठी

### कमिट संदेशाचे स्वरूप

अनुसरण करा [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(<scope>): <description>

[optional body]

[optional footer]
```

**उदाहरणे:**
```
feat(Module08): add intent-based routing notebook
docs(AGENTS): update Foundry Local setup instructions
fix(samples/08): resolve Electron build issue
```

### शीर्षकाचे स्वरूप
```
[ModuleXX] Brief description of change
```
किंवा
```
[Module08/samples/XX] Description for sample changes
```

### आचारसंहिता

सर्व योगदानकर्त्यांनी याचे पालन केले पाहिजे [Microsoft Open Source आचारसंहिता](https://opensource.microsoft.com/codeofconduct/). कृपया योगदान देण्यापूर्वी [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) पहा.

### सबमिट करण्यापूर्वी

**सामग्रीतील बदलांसाठी:**
- बदललेल्या सर्व Markdown फाइल्सचे पूर्वावलोकन करा
- दुवे आणि प्रतिमा कार्यरत आहेत याची खात्री करा
- टंकदोष आणि व्याकरणाच्या चुका तपासा

**नमुना कोडमधील बदलांसाठी (Module08/नमुने/08):**
```bash
npm run lint
npm test
```

**Python नमुन्यांमधील बदलांसाठी:**
- नमुना यशस्वीरीत्या चालतो याची चाचणी करा
- त्रुटी हाताळणी योग्यरीत्या कार्य करते याची खात्री करा
- Foundry Local शी सुसंगतता तपासा

### पुनरावलोकन प्रक्रिया

- शैक्षणिक सामग्रीतील बदलांची अचूकता आणि स्पष्टतेसाठी तपासणी केली जाते
- कार्यक्षमतेसाठी कोड नमुन्यांची चाचणी केली जाते
- भाषांतर अद्यतने GitHub Actions द्वारे स्वयंचलितपणे हाताळली जातात

## भाषांतर प्रणाली

**महत्त्वाचे:** या रिपॉझिटरीमध्ये GitHub Actions द्वारे स्वयंचलित भाषांतर केले जाते.

- भाषांतरे येथे आहेत `/translations/` निर्देशिका (५०+ भाषा)
- स्वयंचलितपणे या `co-op-translator.yml` कार्यप्रवाहाद्वारे
- **भाषांतर फाइल्स स्वहस्ते संपादित करू नका** - त्या अधिलिखित केल्या जातील
- मूळ आणि मॉड्यूल निर्देशिकांमधील फक्त इंग्रजी स्रोत फाइल्स संपादित करा
- पुश केल्यावर भाषांतरे आपोआप तयार होतात `main` ब्रँचवर

## Foundry Local एकत्रीकरण

बहुतेक Module08 नमुने चालवण्यासाठी Microsoft Foundry Local सुरू असणे आवश्यक आहे.

### स्थापना आणि सेटअप

**Foundry Local स्थापित करा:**
```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Python SDK स्थापित करा:**
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### Foundry Local सुरू करणे
```bash
# Start the runtime and run a small model from the current catalog
foundry run qwen3-0.6b

# Check service status
foundry server status

# List available models
foundry model list
```

### SDK वापर (Python)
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

### Foundry Local ची पडताळणी
```bash
# Service status and endpoint
foundry server status

# List loaded models (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models

# Note: Port is displayed when running 'foundry server status'
```

### नमुन्यांसाठी पर्यावरणीय चल

बहुतेक नमुने हे पर्यावरणीय चल वापरतात:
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

**टीप**: Foundry Local SDK 2.5.0 मध्ये, डीफॉल्टनुसार inference ही प्रक्रिया-अंतर्गत चालते. OpenAI-सुसंगत HTTP वापरणाऱ्या नमुन्यांसाठी ऐच्छिक वेब सेवा स्पष्टपणे सुरू करावी आणि तिने दिलेला URL वापरावा लागतो. कॅटलॉगमधील उपनावे आणि उपलब्ध प्रकार हार्डवेअरवर अवलंबून असतात आणि काळानुसार बदलू शकतात. Python पॅकेज Alpha म्हणून वर्गीकृत आहे; CLI Preview आहे.

## बिल्ड आणि तैनाती

### सामग्रीची तैनाती

ही रिपॉझिटरी मुख्यतः दस्तऐवजीकरणासाठी आहे - सामग्रीसाठी बिल्ड प्रक्रिया आवश्यक नाही.

### नमुना अनुप्रयोग बिल्ड करणे

**Electron अनुप्रयोग (Module08/नमुने/08):**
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

**Python नमुने:**
बिल्ड प्रक्रिया नाही - नमुने थेट Python इंटरप्रिटरने चालवले जातात.

## सामान्य समस्या आणि समस्यानिवारण

> **सूचना**: तपासा [GitHub Issues](https://github.com/microsoft/edgeai-for-beginners/issues) ज्ञात समस्या आणि उपायांसाठी.

### गंभीर समस्या (कामात अडथळा आणणाऱ्या)

#### Foundry Local सुरू नाही
**समस्या:** नमुने कनेक्शन त्रुटींमुळे अयशस्वी होतात

**उपाय:**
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

### सामान्य समस्या (मध्यम)

#### Python व्हर्च्युअल एन्व्हायर्नमेंट समस्या
**समस्या:** मॉड्यूल इम्पोर्ट त्रुटी

**उपाय:**
```bash
# Ensure virtual environment is activated
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

#### Electron बिल्ड समस्या
**समस्या:** npm install किंवा बिल्ड अयशस्वी होतात

**उपाय:**
```bash
cd Module08/samples/08
# Clean install
npm run clean
rm -rf node_modules package-lock.json
npm install
```

### कार्यप्रवाह समस्या (किरकोळ)

#### भाषांतर कार्यप्रवाहातील संघर्ष
**समस्या:** भाषांतर PR तुमच्या बदलांशी संघर्ष करते

**उपाय:**
- फक्त इंग्रजी स्रोत फाइल्स संपादित करा
- भाषांतरे स्वयंचलित भाषांतर कार्यप्रवाहाला हाताळू द्या
- संघर्ष उद्भवल्यास, भाषांतरे मर्ज झाल्यानंतर `main` तुमच्या ब्रँचमध्ये मर्ज करा

#### मॉडेल डाउनलोड अयशस्वी
**समस्या:** Foundry Local मॉडेल्स डाउनलोड करण्यात अयशस्वी होते

**उपाय:**
```bash
# Check internet connectivity
# Clear model cache and retry
foundry cache remove <model-alias>
foundry run <model-alias>

# Check available disk space (models can be 2-16GB)
# Verify firewall settings allow downloads
```

## अतिरिक्त संसाधने

### शिक्षण मार्ग
- **नवशिक्यांसाठी मार्ग:** मॉड्यूल 01-02 (७-९ तास)
- **मध्यम स्तराचा मार्ग:** मॉड्यूल 03-04 (९-११ तास)
- **प्रगत मार्ग:** मॉड्यूल 05-07 (१२-१५ तास)
- **तज्ज्ञ मार्ग:** मॉड्यूल 08 (८-१० तास)
- **प्रत्यक्ष सराव कार्यशाळा:** Workshop सामग्री (६-८ तास)

### मुख्य मॉड्यूल सामग्री
- **Module01:** EdgeAI ची मूलतत्त्वे आणि वास्तविक जगातील केस स्टडीज
- **Module02:** Small Language Model (SLM) कुटुंबे आणि आर्किटेक्चर्स
- **Module03:** स्थानिक आणि क्लाउड तैनातीची धोरणे
- **Module04:** अनेक फ्रेमवर्कसह मॉडेल ऑप्टिमायझेशन (Llama.cpp, Microsoft Olive, OpenVINO, Qualcomm QNN, Apple MLX)
- **Module05:** SLMOps - उत्पादन कार्ये
- **Module06:** AI एजंट आणि फंक्शन कॉलिंग
- **Module07:** प्लॅटफॉर्मनुसार विशिष्ट अंमलबजावणी
- **Module08:** 10 सर्वसमावेशक नमुन्यांसह Foundry Local टूलकिट

### बाह्य अवलंबित्वे
- [Microsoft Foundry Local](https://github.com/microsoft/Foundry-Local) - OpenAI-सुसंगत API सह स्थानिक AI मॉडेल रनटाइम
  - [दस्तऐवजीकरण](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
  - [Python SDK 2.5.0](https://github.com/microsoft/Foundry-Local/blob/releases/rel-2.5.0/sdk_v2/python/README.md)
  - [JavaScript SDK](https://github.com/microsoft/Foundry-Local/tree/main/sdk/javascript)
- [Llama.cpp](https://github.com/ggml-org/llama.cpp) - ऑप्टिमायझेशन फ्रेमवर्क
- [Microsoft Olive](https://microsoft.github.io/Olive/) - मॉडेल ऑप्टिमायझेशन टूलकिट
- [OpenVINO](https://docs.openvino.ai/) - Intel चे ऑप्टिमायझेशन टूलकिट

## प्रकल्प-विशिष्ट नोंदी

### Module08 नमुना अनुप्रयोग

या रिपॉझिटरीमध्ये 10 सर्वसमावेशक नमुना अनुप्रयोग समाविष्ट आहेत:

1. **01-REST Chat Quickstart** - मूलभूत OpenAI SDK एकत्रीकरण
2. **02-OpenAI SDK Integration** - प्रगत SDK वैशिष्ट्ये
3. **03-Model Discovery & Benchmarking** - मॉडेल तुलना साधने
4. **04-Chainlit RAG Application** - पुनर्प्राप्ती-वर्धित निर्मिती
5. **05-Multi-Agent Orchestration** - मूलभूत एजंट समन्वय
6. **06-Models-as-Tools Router** - बुद्धिमान मॉडेल राउटिंग
7. **07-Direct API Client** - निम्न-स्तरीय API एकत्रीकरण
8. **08-Windows 11 Chat App** - मूळ Electron डेस्कटॉप अनुप्रयोग
9. **09-Advanced Multi-Agent System** - जटिल एजंट ऑर्केस्ट्रेशन
10. **10-Foundry Tools Framework** - LangChain/Semantic Kernel एकत्रीकरण

### कार्यशाळेतील नमुना अनुप्रयोग

कार्यशाळेत व्यावहारिक अंमलबजावणीसह 6 प्रगतीशील सत्रे समाविष्ट आहेत:

1. **सत्र 01** - Foundry Local एकत्रीकरणासह चॅटची सुरुवात
2. **सत्र 02** - RAGAS सह RAG पाइपलाइन आणि मूल्यमापन
3. **सत्र 03** - मुक्त-स्रोत मॉडेल्सचे बेंचमार्किंग
4. **सत्र 04** - मॉडेलची तुलना आणि निवड
5. **सत्र 05** - बहु-एजंट ऑर्केस्ट्रेशन प्रणाली
6. **सत्र 06** - मॉडेल राउटिंग आणि पाइपलाइन व्यवस्थापन

प्रत्येक नमुना Foundry Local सह एज AI विकासाचे वेगवेगळे पैलू दाखवतो.

### कार्यक्षमता विचार

- SLM हे एजवर तैनातीसाठी ऑप्टिमाइझ केलेले आहेत (2-16GB RAM)
- स्थानिक अनुमानामुळे 50-500ms प्रतिसाद वेळ मिळतो
- क्वांटायझेशन तंत्रांमुळे 85% कार्यक्षमता टिकवून आकारात 75% कपात होते
- स्थानिक मॉडेल्ससह रिअल-टाइम संभाषण क्षमता

### सुरक्षा आणि गोपनीयता

- सर्व प्रक्रिया स्थानिक पातळीवर होते - क्लाउडवर कोणताही डेटा पाठवला जात नाही
- गोपनीयतेबाबत संवेदनशील अनुप्रयोगांसाठी उपयुक्त (आरोग्यसेवा, वित्त)
- डेटा सार्वभौमत्वाच्या आवश्यकता पूर्ण करते
- Foundry Local पूर्णपणे स्थानिक हार्डवेअरवर चालते

## मदत मिळवा

### दस्तऐवजीकरण

- **मुख्य README**: [README.md](README.md) - रिपॉझिटरीचा आढावा आणि शिकण्याचे मार्ग
- **अभ्यास मार्गदर्शक**: [STUDY_GUIDE.md](STUDY_GUIDE.md) - शिकण्याची संसाधने आणि कालरेषा
- **सहाय्य**: [SUPPORT.md](SUPPORT.md) - मदत कशी मिळवावी
- **सुरक्षा**: [SECURITY.md](SECURITY.md) - सुरक्षा समस्यांची नोंद कशी करावी

### समुदायाचे सहाय्य

- **GitHub Issues**: [बग कळवा किंवा वैशिष्ट्यांची विनंती करा](https://github.com/microsoft/edgeai-for-beginners/issues)
- **GitHub Discussions**: [प्रश्न विचारा आणि कल्पना सामायिक करा](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **Foundry Local Issues**: [Foundry Local संबंधित तांत्रिक समस्या](https://github.com/microsoft/Foundry-Local/issues)

### संपर्क

- **देखभालकर्ते**: पहा [CODEOWNERS](https://github.com/microsoft/edgeai-for-beginners/blob/main/.github/CODEOWNERS)
- **सुरक्षा समस्या**: यामधील जबाबदार प्रकटीकरण प्रक्रियेचे अनुसरण करा [SECURITY.md](SECURITY.md)
- **Microsoft Support**: एंटरप्राइझ सहाय्यासाठी Microsoft ग्राहक सेवेशी संपर्क साधा

### अतिरिक्त संसाधने

- **Microsoft Learn**: [AI आणि मशीन लर्निंग शिकण्याचे मार्ग](https://learn.microsoft.com/training/browse/?products=ai-services)
- **Foundry Local दस्तऐवजीकरण**: [अधिकृत दस्तऐवज](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
- **समुदायाचे नमुने**: पहा [GitHub Discussions](https://github.com/microsoft/edgeai-for-beginners/discussions) समुदायाच्या योगदानासाठी

---

**ही एज AI विकास शिकवण्यावर केंद्रित शैक्षणिक रिपॉझिटरी आहे. योगदानाचा मुख्य मार्ग म्हणजे शैक्षणिक सामग्री सुधारणे आणि एज AI संकल्पना दाखवणारे/नमुना अनुप्रयोग अधिक विकसित करणे.**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->