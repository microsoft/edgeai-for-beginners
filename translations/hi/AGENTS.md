# AGENTS.md

> **EdgeAI for Beginners में योगदान देने के लिए डेवलपर गाइड**
> 
> यह दस्तावेज़ इस रिपॉज़िटरी पर काम करने वाले डेवलपरों, AI एजेंटों और योगदानकर्ताओं के लिए विस्तृत जानकारी देता है। इसमें सेटअप, विकास कार्यप्रवाह, परीक्षण और सर्वोत्तम प्रथाएँ शामिल हैं।
> 
> **अंतिम अपडेट**: 12 दिसंबर, 2026 | **दस्तावेज़ संस्करण**: 3.1

## विषय-सूची

- [प्रोजेक्ट का अवलोकन](#project-overview)
- [रिपॉज़िटरी संरचना](#repository-structure)
- [आवश्यकताएँ](#prerequisites)
- [सेटअप कमांड](#setup-commands)
- [विकास कार्यप्रवाह](#development-workflow)
- [परीक्षण निर्देश](#testing-instructions)
- [कोड शैली दिशानिर्देश](#code-style-guidelines)
- [पुल रिक्वेस्ट दिशानिर्देश](#pull-request-guidelines)
- [अनुवाद प्रणाली](#translation-system)
- [Foundry Local एकीकरण](#foundry-local-integration)
- [बिल्ड और परिनियोजन](#build-and-deployment)
- [सामान्य समस्याएँ और उनका निवारण](#common-issues-and-troubleshooting)
- [अतिरिक्त संसाधन](#additional-resources)
- [प्रोजेक्ट-विशिष्ट नोट्स](#project-specific-notes)
- [सहायता प्राप्त करें](#getting-help)

## प्रोजेक्ट का अवलोकन

EdgeAI for Beginners एक व्यापक शैक्षिक रिपॉज़िटरी है, जो Small Language Models के साथ Edge AI विकास सिखाती है (SLMs). इस पाठ्यक्रम में EdgeAI की मूल बातें, मॉडल परिनियोजन, अनुकूलन तकनीकें और Microsoft Foundry Local तथा विभिन्न AI फ़्रेमवर्क का उपयोग करके उत्पादन के लिए तैयार कार्यान्वयन शामिल हैं।

**प्रमुख तकनीकें:**
- सामान्य नमूनों के लिए Python 3.8+; Foundry Local SDK नमूनों के लिए Python 3.11+
- .NET C# (AI/ML नमूने)
- JavaScript/Electron के साथ Node.js (डेस्कटॉप ऐप्लिकेशन के लिए)
- Microsoft Foundry Local SDK
- Microsoft Windows ML 
- VSCode AI Toolkit
- OpenAI SDK
- AI फ़्रेमवर्क: LangChain, Semantic Kernel, Chainlit
- मॉडल अनुकूलन: Llama.cpp, Microsoft Olive, OpenVINO, Apple MLX

**रिपॉज़िटरी का प्रकार:** 8 मॉड्यूल और 10 व्यापक नमूना ऐप्लिकेशन वाली शैक्षिक सामग्री रिपॉज़िटरी

**आर्किटेक्चर:** व्यावहारिक नमूनों वाला बहु-मॉड्यूल शिक्षण पथ, जो एज AI परिनियोजन पैटर्न दर्शाता है

## रिपॉज़िटरी संरचना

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

## आवश्यकताएँ

### आवश्यक टूल

- **Python 3.11+** - Foundry Local SDK 2.5.0 नमूनों के लिए; अन्य उदाहरणों की अपनी आवश्यकताएँ हो सकती हैं
- **Node.js 16+** - Electron नमूना ऐप्लिकेशन के लिए
- **Git** - संस्करण नियंत्रण के लिए
- **Microsoft Foundry Local** - AI मॉडल स्थानीय रूप से चलाने के लिए

### अनुशंसित टूल

- **Visual Studio Code** - Python, Jupyter और Pylance एक्सटेंशन के साथ
- **Windows Terminal** - बेहतर कमांड-लाइन अनुभव के लिए (Windows उपयोगकर्ताओं के लिए)
- **Docker** - कंटेनर-आधारित विकास के लिए (वैकल्पिक)

### सिस्टम आवश्यकताएँ

- **RAM**: न्यूनतम 8GB; कई मॉडल वाले परिदृश्यों के लिए 16GB+ अनुशंसित
- **स्टोरेज**: मॉडल और निर्भरताओं के लिए 10GB+ खाली जगह
- **OS**: Windows 10/11, macOS 11+ या Linux (Ubuntu 20.04+)
- **हार्डवेयर**: AVX2 समर्थन वाला CPU; GPU (CUDA, Qualcomm NPU) वैकल्पिक, लेकिन अनुशंसित

### आवश्यक पूर्वज्ञान

- Python प्रोग्रामिंग की बुनियादी समझ
- कमांड-लाइन इंटरफ़ेस से परिचित होना
- AI/ML अवधारणाओं की समझ (नमूने विकसित करने के लिए)
- Git कार्यप्रवाह और पुल रिक्वेस्ट प्रक्रियाएँ

## सेटअप कमांड

### रिपॉज़िटरी सेटअप

```bash
# Clone the repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners

# No build step required - this is primarily an educational content repository
```

### Python नमूना सेटअप (Module08 और Workshop नमूने)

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

### Node.js नमूना सेटअप (नमूना 08 - Windows Chat ऐप)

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

नमूने चलाने के लिए Foundry Local आवश्यक है। आधिकारिक रिपॉज़िटरी से डाउनलोड करके इंस्टॉल करें:

**इंस्टॉलेशन:**
- **Windows**: `winget install Microsoft.FoundryLocal`
- **macOS**: `brew tap microsoft/foundrylocal && brew install foundrylocal`
- **मैन्युअल**: यहाँ से डाउनलोड करें [रिलीज़ पेज](https://github.com/microsoft/Foundry-Local/releases)

**त्वरित प्रारंभ:**
```bash
# Run a small model in the current Foundry Local catalog
foundry run qwen3-0.6b

# List available models
foundry model list

# Check service status
foundry server status
```

**नोट**: Foundry Local आपके हार्डवेयर के लिए सबसे उपयुक्त मॉडल वेरिएंट अपने आप चुनता है (CUDA GPU, Qualcomm NPU या CPU).

### GA स्थिति और API मार्गदर्शन

- Microsoft ने Foundry Local को आम तौर पर उपलब्ध घोषित किया है, लेकिन यह न मानें कि हर SDK या टूल का जीवनचक्र समान है। 2026-12-13 तक, नवीनतम Python पैकेज `foundry-local-sdk` 2.5.0 को PyPI पर Alpha के रूप में वर्गीकृत किया गया है; इससे पहले का 1.2.4 पैकेज भी Alpha के रूप में वर्गीकृत है। इन नमूनों के लिए पिन किए गए 2.5.0 पैकेज का उपयोग करें, लेकिन इसकी Python API को Alpha ही बताएं, जब तक आधिकारिक पैकेज मेटाडेटा किसी GA रिलीज़ की पहचान न करे।
- Microsoft Learn में Foundry Local CLI को Preview के रूप में दिखाया गया है। नवीनतम CLI रिलीज़ `cli-preview-0.14.0`है; CLI निर्देशों को Preview बताएं, GA नहीं।
- पाठ्यक्रम के Azure क्लाउड उदाहरण आम तौर पर उपलब्ध Microsoft Foundry Models v1 OpenAI-संगत API का उपयोग करते हैं। बेस URL को इस पर सेट करें `<resource-endpoint>/openai/v1/`; कोई दिनांकित `api-version` पैरामीटर न जोड़ें। पाठ्यक्रम फ़िलहाल इसका उपयोग नहीं करता `azure-ai-projects`इसलिए इसे अप्रयुक्त निर्भरता के रूप में न जोड़ें।
- पाठ्यक्रम के परिवेशों में Python OpenAI क्लाइंट का न्यूनतम संस्करण है `3.68.0`। requirements फ़ाइलों और notebook इंस्टॉल सेल में इस न्यूनतम संस्करण को एकसमान रखें।

आधिकारिक स्थिति संदर्भ:

- [Foundry Local GA घोषणा](https://devblogs.microsoft.com/foundry/foundry-local-ga/)
- [PyPI पर Foundry Local Python SDK](https://pypi.org/project/foundry-local-sdk/)
- [Foundry Local CLI संदर्भ](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
- [Microsoft Foundry Models v1 API जीवनचक्र](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [PyPI पर OpenAI Python SDK](https://pypi.org/project/openai/)

## विकास कार्यप्रवाह

### सामग्री विकास

इस रिपॉज़िटरी में मुख्य रूप से **Markdown शैक्षिक सामग्री**. परिवर्तन करते समय:

1. उपयुक्त मॉड्यूल डायरेक्टरी में मौजूद `.md` फ़ाइलें संपादित करें
2. मौजूदा फ़ॉर्मैटिंग पैटर्न का पालन करें
3. सुनिश्चित करें कि कोड उदाहरण सटीक और परीक्षित हों
4. ज़रूरत पड़ने पर संबंधित अनुवादित सामग्री अपडेट करें (या इसे स्वचालन पर छोड़ दें)

### नमूना ऐप्लिकेशन विकास

Module08 Python नमूनों के लिए (नमूने 01-07, 09-10):
```bash
cd Module08
python samples/01/chat_quickstart.py "Test message"
```

Workshop Python नमूनों के लिए:
```bash
cd Workshop/samples/session01
python chat_bootstrap.py "Test message"
```

Electron नमूने के लिए (नमूना 08):
```bash
cd Module08/samples/08
npm run dev  # Development with hot reload
```

### नमूना ऐप्लिकेशन का परीक्षण

Python नमूनों के स्वचालित परीक्षण नहीं हैं, लेकिन इन्हें चलाकर सत्यापित किया जा सकता है:
```bash
# Test basic chat functionality
python samples/01/chat_quickstart.py "Hello"

# Test with specific model
set MODEL=phi-4-mini
python samples/02/openai_sdk_client.py
```

Electron नमूने में परीक्षण इन्फ़्रास्ट्रक्चर है:
```bash
cd Module08/samples/08
npm test           # Run unit tests
npm run test:e2e   # Run end-to-end tests
npm run lint       # Check code style
```

## परीक्षण निर्देश

### सामग्री सत्यापन

यह रिपॉज़िटरी स्वचालित अनुवाद कार्यप्रवाहों का उपयोग करती है। अनुवादों के लिए मैन्युअल परीक्षण आवश्यक नहीं है।

**सामग्री में बदलाव के लिए मैन्युअल सत्यापन:**
1. पूर्वावलोकन करके Markdown रेंडरिंग की समीक्षा करें `.md` फ़ाइलों का
2. सत्यापित करें कि सभी लिंक सही लक्ष्यों पर जाते हैं
3. दस्तावेज़ में शामिल कोड स्निपेट का परीक्षण करें
4. जाँचें कि चित्र सही ढंग से लोड होते हैं

### नमूना ऐप्लिकेशन परीक्षण

**Module08/नमूनों/08 (Electron ऐप) का व्यापक परीक्षण किया जाता है:**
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

**Python नमूनों का मैन्युअल परीक्षण किया जाना चाहिए:**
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

## कोड शैली दिशानिर्देश

### Markdown सामग्री

- शीर्षकों का क्रम एकसमान रखें (# शीर्षक के लिए ## मुख्य अनुभागों के लिए ### उप-अनुभागों के लिए)
- भाषा निर्दिष्ट करने वाले कोड ब्लॉक शामिल करें: ```python, ```bash, ```javascript
- तालिकाओं, सूचियों और ज़ोर देने के लिए मौजूदा फ़ॉर्मैटिंग का पालन करें
- पंक्तियों को पढ़ने योग्य रखें (लक्ष्य रखें ~80-100 अक्षरों का, लेकिन यह सख़्त नियम नहीं है)
- आंतरिक संदर्भों के लिए सापेक्ष लिंक का उपयोग करें

### Python कोड शैली

- PEP 8 परंपराओं का पालन करें
- जहाँ उपयुक्त हो, टाइप हिंट का उपयोग करें
- फ़ंक्शन और क्लास के लिए docstring शामिल करें
- अर्थपूर्ण वेरिएबल नामों का उपयोग करें
- फ़ंक्शन को केंद्रित और संक्षिप्त रखें

### JavaScript/Node.js कोड शैली

```bash
# Electron sample follows ESLint configuration
cd Module08/samples/08
npm run lint        # Check for style issues
npm run lint:fix    # Auto-fix style issues
npm run format      # Format with Prettier
```

**मुख्य परंपराएँ:**
- नमूना 08 में ESLint कॉन्फ़िगरेशन दिया गया है
- कोड फ़ॉर्मैटिंग के लिए Prettier
- आधुनिक ES6+ सिंटैक्स का उपयोग करें
- कोडबेस में मौजूदा पैटर्न का पालन करें

## पुल रिक्वेस्ट दिशानिर्देश

### योगदान कार्यप्रवाह

1. **रिपॉज़िटरी को फ़ोर्क करें** और इससे एक नई ब्रांच बनाएँ `main`
2. **अपने बदलाव करें** कोड शैली दिशानिर्देशों का पालन करते हुए
3. **अच्छी तरह परीक्षण करें** ऊपर दिए गए परीक्षण निर्देशों के अनुसार
4. **स्पष्ट संदेशों के साथ कमिट करें** conventional commits फ़ॉर्मैट का पालन करते हुए
5. **अपने फ़ोर्क में पुश करें** और पुल रिक्वेस्ट बनाएँ
6. **प्रतिक्रिया का जवाब दें** समीक्षा के दौरान अनुरक्षकों से मिली

### ब्रांच नामकरण परंपरा

- `feature/<module>-<description>` - नई सुविधाओं या सामग्री के लिए
- `fix/<module>-<description>` - बग फ़िक्स के लिए
- `docs/<description>` - दस्तावेज़ीकरण में सुधार के लिए
- `refactor/<description>` - कोड रीफ़ैक्टरिंग के लिए

### कमिट संदेश फ़ॉर्मैट

इसका पालन करें [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(<scope>): <description>

[optional body]

[optional footer]
```

**उदाहरण:**
```
feat(Module08): add intent-based routing notebook
docs(AGENTS): update Foundry Local setup instructions
fix(samples/08): resolve Electron build issue
```

### शीर्षक फ़ॉर्मैट
```
[ModuleXX] Brief description of change
```
या
```
[Module08/samples/XX] Description for sample changes
```

### आचार संहिता

सभी योगदानकर्ताओं को इसका पालन करना होगा [Microsoft Open Source आचार संहिता](https://opensource.microsoft.com/codeofconduct/). कृपया योगदान देने से पहले इसकी समीक्षा करें [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) .

### सबमिट करने से पहले

**सामग्री में बदलाव के लिए:**
- सभी संशोधित Markdown फ़ाइलों का पूर्वावलोकन करें
- सत्यापित करें कि लिंक और चित्र काम करते हैं
- टाइपिंग और व्याकरण की त्रुटियाँ जाँचें

**नमूना कोड में बदलाव के लिए (Module08/नमूनों/08):**
```bash
npm run lint
npm test
```

**Python नमूनों में बदलाव के लिए:**
- जाँचें कि नमूना सफलतापूर्वक चलता है
- सत्यापित करें कि त्रुटि प्रबंधन काम करता है
- Foundry Local के साथ संगतता जाँचें

### समीक्षा प्रक्रिया

- शैक्षिक सामग्री की सटीकता और स्पष्टता के लिए समीक्षा की जाती है
- कोड नमूनों की कार्यक्षमता जाँची जाती है
- अनुवाद अपडेट GitHub Actions द्वारा स्वचालित रूप से संभाले जाते हैं

## अनुवाद प्रणाली

**महत्वपूर्ण:** यह रिपॉज़िटरी GitHub Actions के माध्यम से स्वचालित अनुवाद का उपयोग करती है।

- अनुवाद यहाँ उपलब्ध हैं `/translations/` डायरेक्टरी (50+ भाषाओं में)
- यह कार्यप्रवाह द्वारा `co-op-translator.yml` स्वचालित रूप से किया जाता है
- **अनुवाद फ़ाइलों को मैन्युअल रूप से संपादित न करें** - वे ओवरराइट हो जाएँगी
- रूट और मॉड्यूल डायरेक्टरी में केवल अंग्रेज़ी स्रोत फ़ाइलें संपादित करें
- अनुवाद पुश करने पर अपने आप जनरेट होते हैं `main` ब्रांच पर

## Foundry Local एकीकरण

अधिकांश Module08 नमूनों को Microsoft Foundry Local चालू होना आवश्यक है।

### इंस्टॉलेशन और सेटअप

**Foundry Local इंस्टॉल करें:**
```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Python SDK इंस्टॉल करें:**
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### Foundry Local शुरू करना
```bash
# Start the runtime and run a small model from the current catalog
foundry run qwen3-0.6b

# Check service status
foundry server status

# List available models
foundry model list
```

### SDK का उपयोग (Python)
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

### Foundry Local सत्यापित करना
```bash
# Service status and endpoint
foundry server status

# List loaded models (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models

# Note: Port is displayed when running 'foundry server status'
```

### नमूनों के लिए पर्यावरण वेरिएबल

अधिकांश नमूने इन पर्यावरण वेरिएबल का उपयोग करते हैं:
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

**नोट**: Foundry Local SDK 2.5.0 डिफ़ॉल्ट रूप से इन-प्रोसेस अनुमान चलाता है। OpenAI-संगत HTTP का उपयोग करने वाले नमूनों को वैकल्पिक वेब सेवा स्पष्ट रूप से शुरू करनी होगी और उसके द्वारा बताई गई URL का उपयोग करना होगा। कैटलॉग एलियास और उपलब्ध वेरिएंट हार्डवेयर पर निर्भर करते हैं और समय के साथ बदल सकते हैं। Python पैकेज को Alpha के रूप में वर्गीकृत किया गया है; CLI Preview है।

## बिल्ड और परिनियोजन

### सामग्री परिनियोजन

यह रिपॉज़िटरी मुख्यतः दस्तावेज़ीकरण है—सामग्री के लिए बिल्ड प्रक्रिया आवश्यक नहीं है।

### नमूना ऐप्लिकेशन बिल्ड करना

**Electron ऐप्लिकेशन (Module08/नमूनों/08):**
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

**Python नमूने:**
बिल्ड प्रक्रिया नहीं है—नमूने सीधे Python इंटरप्रेटर से चलाए जाते हैं।

## सामान्य समस्याएँ और उनका निवारण

> **सुझाव**: यहाँ देखें [GitHub Issues](https://github.com/microsoft/edgeai-for-beginners/issues) ज्ञात समस्याओं और समाधानों के लिए।

### गंभीर समस्याएँ (काम रोकने वाली)

#### Foundry Local नहीं चल रहा
**समस्या:** नमूने कनेक्शन त्रुटियों के साथ विफल होते हैं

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

### सामान्य समस्याएँ (मध्यम)

#### Python वर्चुअल एनवायरनमेंट समस्याएँ
**समस्या:** मॉड्यूल इम्पोर्ट त्रुटियाँ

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

#### Electron बिल्ड समस्याएँ
**समस्या:** npm install या बिल्ड विफलताएँ

**समाधान:**
```bash
cd Module08/samples/08
# Clean install
npm run clean
rm -rf node_modules package-lock.json
npm install
```

### कार्यप्रवाह संबंधी समस्याएँ (मामूली)

#### अनुवाद कार्यप्रवाह टकराव
**समस्या:** अनुवाद PR का आपके बदलावों से टकराव

**समाधान:**
- केवल अंग्रेज़ी स्रोत फ़ाइलें संपादित करें
- अनुवादों को स्वचालित अनुवाद कार्यप्रवाह पर छोड़ दें
- यदि टकराव हों, तो मर्ज करें `main` अनुवाद मर्ज होने के बाद अपनी ब्रांच में

#### मॉडल डाउनलोड विफलताएँ
**समस्या:** Foundry Local मॉडल डाउनलोड करने में विफल होता है

**समाधान:**
```bash
# Check internet connectivity
# Clear model cache and retry
foundry cache remove <model-alias>
foundry run <model-alias>

# Check available disk space (models can be 2-16GB)
# Verify firewall settings allow downloads
```

## अतिरिक्त संसाधन

### शिक्षण पथ
- **शुरुआती पथ:** मॉड्यूल 01-02 (7-9 घंटे)
- **मध्यवर्ती पथ:** मॉड्यूल 03-04 (9-11 घंटे)
- **उन्नत पथ:** मॉड्यूल 05-07 (12-15 घंटे)
- **विशेषज्ञ पथ:** मॉड्यूल 08 (8-10 घंटे)
- **व्यावहारिक कार्यशाला:** Workshop सामग्री (6-8 घंटे)

### मुख्य मॉड्यूल सामग्री
- **Module01:** EdgeAI की मूल बातें और वास्तविक दुनिया के केस स्टडी
- **Module02:** Small Language Model (SLM) परिवार और आर्किटेक्चर
- **Module03:** स्थानीय और क्लाउड परिनियोजन रणनीतियाँ
- **Module04:** कई फ्रेमवर्क के साथ मॉडल अनुकूलन (Llama.cpp, Microsoft Olive, OpenVINO, Qualcomm QNN, Apple MLX)
- **Module05:** SLMOps - उत्पादन संचालन
- **Module06:** AI एजेंट और फ़ंक्शन कॉलिंग
- **Module07:** प्लेटफ़ॉर्म-विशिष्ट कार्यान्वयन
- **Module08:** 10 व्यापक नमूनों वाला Foundry Local टूलकिट

### बाहरी निर्भरताएँ
- [Microsoft Foundry Local](https://github.com/microsoft/Foundry-Local) - OpenAI-संगत API वाला स्थानीय AI मॉडल रनटाइम
  - [दस्तावेज़ीकरण](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
  - [Python SDK 2.5.0](https://github.com/microsoft/Foundry-Local/blob/releases/rel-2.5.0/sdk_v2/python/README.md)
  - [JavaScript SDK](https://github.com/microsoft/Foundry-Local/tree/main/sdk/javascript)
- [Llama.cpp](https://github.com/ggml-org/llama.cpp) - अनुकूलन फ़्रेमवर्क
- [Microsoft Olive](https://microsoft.github.io/Olive/) - मॉडल अनुकूलन टूलकिट
- [OpenVINO](https://docs.openvino.ai/) - Intel का अनुकूलन टूलकिट

## परियोजना-विशिष्ट टिप्पणियाँ

### Module08 नमूना अनुप्रयोग

रिपॉज़िटरी में 10 व्यापक नमूना अनुप्रयोग शामिल हैं:

1. **01-REST Chat Quickstart** - OpenAI SDK का बुनियादी एकीकरण
2. **02-OpenAI SDK Integration** - SDK की उन्नत सुविधाएँ
3. **03-Model Discovery & Benchmarking** - मॉडल तुलना उपकरण
4. **04-Chainlit RAG Application** - पुनर्प्राप्ति-संवर्धित जनरेशन
5. **05-Multi-Agent Orchestration** - एजेंटों का बुनियादी समन्वय
6. **06-Models-as-Tools Router** - बुद्धिमान मॉडल रूटिंग
7. **07-Direct API Client** - निम्न-स्तरीय API एकीकरण
8. **08-Windows 11 Chat App** - नेटिव Electron डेस्कटॉप अनुप्रयोग
9. **09-Advanced Multi-Agent System** - जटिल एजेंट ऑर्केस्ट्रेशन
10. **10-Foundry Tools Framework** - LangChain/Semantic Kernel एकीकरण

### वर्कशॉप के नमूना अनुप्रयोग

वर्कशॉप में व्यावहारिक कार्यान्वयनों वाले 6 क्रमिक सत्र शामिल हैं:

1. **सत्र 01** - Foundry Local एकीकरण के साथ चैट की शुरुआत
2. **सत्र 02** - RAGAS के साथ RAG पाइपलाइन और मूल्यांकन
3. **सत्र 03** - ओपन-सोर्स मॉडल का बेंचमार्किंग
4. **सत्र 04** - मॉडल की तुलना और चयन
5. **सत्र 05** - बहु-एजेंट ऑर्केस्ट्रेशन सिस्टम
6. **सत्र 06** - मॉडल रूटिंग और पाइपलाइन प्रबंधन

हर नमूना Foundry Local के साथ एज AI विकास के अलग-अलग पहलुओं को दर्शाता है।

### प्रदर्शन संबंधी विचार

- SLM को एज पर परिनियोजन के लिए अनुकूलित किया गया है (2-16GB RAM)
- स्थानीय अनुमान से 50-500ms का प्रतिक्रिया समय मिलता है
- क्वांटाइज़ेशन तकनीकों से आकार में 75% की कमी और प्रदर्शन का 85% प्रतिधारण हासिल होता है
- स्थानीय मॉडल के साथ रीयल-टाइम बातचीत की क्षमताएँ

### सुरक्षा और गोपनीयता

- सारा प्रसंस्करण स्थानीय रूप से होता है - क्लाउड पर कोई डेटा नहीं भेजा जाता
- गोपनीयता-संवेदनशील अनुप्रयोगों के लिए उपयुक्त (स्वास्थ्य सेवा, वित्त)
- डेटा संप्रभुता संबंधी आवश्यकताओं को पूरा करता है
- Foundry Local पूरी तरह स्थानीय हार्डवेयर पर चलता है

## सहायता प्राप्त करें

### दस्तावेज़ीकरण

- **मुख्य README**: [README.md](README.md) - रिपॉज़िटरी का परिचय और सीखने के मार्ग
- **अध्ययन मार्गदर्शिका**: [STUDY_GUIDE.md](STUDY_GUIDE.md) - सीखने के संसाधन और समय-सीमा
- **सहायता**: [SUPPORT.md](SUPPORT.md) - सहायता कैसे प्राप्त करें
- **सुरक्षा**: [SECURITY.md](SECURITY.md) - सुरक्षा समस्याओं की रिपोर्ट करना

### समुदाय से सहायता

- **GitHub Issues**: [बग रिपोर्ट करें या सुविधाओं का अनुरोध करें](https://github.com/microsoft/edgeai-for-beginners/issues)
- **GitHub Discussions**: [प्रश्न पूछें और विचार साझा करें](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **Foundry Local Issues**: [Foundry Local से जुड़ी तकनीकी समस्याएँ](https://github.com/microsoft/Foundry-Local/issues)

### संपर्क

- **रखरखावकर्ता**: देखें [CODEOWNERS](https://github.com/microsoft/edgeai-for-beginners/blob/main/.github/CODEOWNERS)
- **सुरक्षा समस्याएँ**: में जिम्मेदार प्रकटीकरण प्रक्रिया का पालन करें [SECURITY.md](SECURITY.md)
- **Microsoft सहायता**: एंटरप्राइज़ सहायता के लिए Microsoft ग्राहक सेवा से संपर्क करें

### अतिरिक्त संसाधन

- **Microsoft Learn**: [AI और मशीन लर्निंग के सीखने के मार्ग](https://learn.microsoft.com/training/browse/?products=ai-services)
- **Foundry Local दस्तावेज़ीकरण**: [आधिकारिक दस्तावेज़](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
- **समुदाय के नमूने**: देखें [GitHub Discussions](https://github.com/microsoft/edgeai-for-beginners/discussions) समुदाय के योगदान के लिए

---

**यह एज AI विकास सिखाने पर केंद्रित एक शैक्षिक रिपॉज़िटरी है। योगदान का मुख्य तरीका शैक्षिक सामग्री में सुधार करना और ऐसे नमूना अनुप्रयोग जोड़ना है जो एज AI की अवधारणाएँ प्रदर्शित करते हैं/जो एज AI की अवधारणाओं को प्रदर्शित करने वाले नमूना अनुप्रयोगों को बेहतर बनाते हैं.**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->