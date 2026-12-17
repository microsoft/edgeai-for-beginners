# సెషన్ 1: Foundry Localతో ప్రారంభం

## సారాంశం

Microsoft Foundry Localను ఉపయోగించి మీ మొదటి AI మోడళ్లను ఇన్‌స్టాల్ చేయడం, కాన్ఫిగర్ చేయడం, అమలు చేయడం నేర్చుకోండి. ఈ ప్రాయోగిక సెషన్‌లో Phi-4, Qwen, DeepSeek వంటి మోడళ్లతో మీ మొదటి చాట్ అప్లికేషన్‌ను రూపొందించడం వరకు, ఇన్‌స్టాలేషన్ నుంచి స్థానిక ఇన్‌ఫరెన్స్‌కు దశలవారీ పరిచయం లభిస్తుంది.

**విడుదల స్థితి:** Foundry Local ఒక GA ఉత్పత్తి, అయితే ప్రస్తుత Python SDK
ప్యాకేజీ PyPIలో Alphaగా వర్గీకరించబడింది, CLI ప్రివ్యూ దశలో ఉంది. ఈ వర్క్‌షాప్
దాని నమూనాల కోసం ప్రస్తుత SDK ప్యాకేజీని ఉపయోగిస్తుంది; ఈ ఇంటర్‌ఫేస్‌లను ఉత్పత్తిలో ఉపయోగించే ముందు [ప్యాకేజీ స్థితి](https://pypi.org/project/foundry-local-sdk/)
మరియు [CLI జీవితచక్రం](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
తనిఖీ చేయండి.

## అభ్యసన లక్ష్యాలు

ఈ సెషన్ ముగిసే సమయానికి, మీరు:

- **ఇన్‌స్టాల్ చేసి కాన్ఫిగర్ చేయడం**: సరైన ఇన్‌స్టాలేషన్ ధృవీకరణతో Foundry Localను సెటప్ చేయడం
- **CLI కార్యకలాపాల్లో నైపుణ్యం సాధించడం**: మోడల్ నిర్వహణ, డిప్లాయ్‌మెంట్ కోసం Foundry Local CLIని ఉపయోగించడం
- **మీ మొదటి మోడల్‌ను అమలు చేయడం**: స్థానిక AI మోడల్‌ను విజయవంతంగా డిప్లాయ్ చేసి దానితో పరస్పర చర్య చేయడం
- **చాట్ యాప్‌ను రూపొందించడం**: Foundry Local Python SDKని ఉపయోగించి ప్రాథమిక చాట్ అప్లికేషన్‌ను సృష్టించడం
- **స్థానిక AIని అర్థం చేసుకోవడం**: స్థానిక ఇన్‌ఫరెన్స్, మోడల్ నిర్వహణకు సంబంధించిన ప్రాథమిక అంశాలను అర్థం చేసుకోవడం

## ముందస్తు అవసరాలు

### సిస్టమ్ అవసరాలు

- **Windows**: Windows 11 (22H2 లేదా ఆ తర్వాతి సంస్కరణ) లేదా **macOS**: macOS 11+ (పరిమిత మద్దతు)
- **RAM**: కనీసం 8GB, 16GB+ సిఫార్సు
- **నిల్వ స్థలం**: మోడళ్ల కోసం 10GB+ ఖాళీ స్థలం
- **Python**: 3.11 లేదా ఆ తర్వాతి సంస్కరణ ఇన్‌స్టాల్ అయి ఉండాలి
- **అడ్మిన్ యాక్సెస్**: ఇన్‌స్టాలేషన్ కోసం అడ్మినిస్ట్రేటర్ అనుమతులు

### డెవలప్‌మెంట్ వాతావరణం

- Python ఎక్స్‌టెన్షన్‌తో Visual Studio Code (సిఫార్సు చేయబడింది)
- కమాండ్ లైన్ యాక్సెస్ (Windowsలో PowerShell, macOSలో Terminal)
- రిపోజిటరీలను క్లోన్ చేయడానికి Git (ఐచ్ఛికం)

## వర్క్‌షాప్ క్రమం (30 నిమిషాలు)

### దశ 1: Foundry Localను ఇన్‌స్టాల్ చేయండి (5 నిమిషాలు)

#### Windows ఇన్‌స్టాలేషన్

Windows ప్యాకేజీ మేనేజర్‌ను ఉపయోగించి Foundry Localను ఇన్‌స్టాల్ చేయండి:

```powershell
# Install via winget (recommended)
winget install Microsoft.FoundryLocal
```

ప్రత్యామ్నాయం: దీనినుంచి నేరుగా డౌన్‌లోడ్ చేయండి [Microsoft Learn](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)

#### macOS ఇన్‌స్టాలేషన్ (పరిమిత మద్దతు)

> [!NOTE]
> ప్రస్తుతం macOS మద్దతు ప్రివ్యూ దశలో ఉంది. తాజా లభ్యత కోసం అధికారిక డాక్యుమెంటేషన్‌ను చూడండి.

అందుబాటులో ఉంటే, Homebrewను ఉపయోగించి ఇన్‌స్టాల్ చేయండి:

```bash
# If Homebrew formula is available
brew update
brew install foundry-local

# Or manual download (check official docs for latest)
curl -L -o foundry-local.tar.gz "https://download.microsoft.com/foundry-local/latest/macos/foundry-local.tar.gz"
tar -xzf foundry-local.tar.gz
sudo ./install.sh
```

**macOS వినియోగదారులకు ప్రత్యామ్నాయం:**
- Windows 11 VMను ఉపయోగించండి (Parallels/UTM) మరియు Windows దశలను అనుసరించండి
- అందుబాటులో ఉంటే కంటైనర్ ద్వారా అమలు చేసి కాన్ఫిగర్ చేయండి `FOUNDRY_LOCAL_ENDPOINT`

### దశ 2: ఇన్‌స్టాలేషన్‌ను ధృవీకరించండి (3 నిమిషాలు)

ఇన్‌స్టాలేషన్ తర్వాత, మీ టెర్మినల్‌ను పునఃప్రారంభించి Foundry Local సరిగ్గా పనిచేస్తోందో ధృవీకరించండి:

```powershell
# Check if Foundry Local is installed correctly
foundry --version

# View available commands
foundry --help
```

అంచనా ఫలితంలో వెర్షన్ సమాచారం, అందుబాటులో ఉన్న కమాండ్లు కనిపించాలి.

### దశ 3: Python వాతావరణాన్ని సెటప్ చేయండి (5 నిమిషాలు)

ఈ వర్క్‌షాప్ కోసం ప్రత్యేక Python వాతావరణాన్ని సృష్టించండి:

**Windows:**
```powershell
# Create virtual environment
py -m venv .venv

# Activate environment
.\.venv\Scripts\Activate.ps1

# Upgrade pip and install dependencies
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

**macOS/Linux:**
```bash
# Create virtual environment
python3 -m venv .venv

# Activate environment
source .venv/bin/activate

# Upgrade pip and install dependencies
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### దశ 4: మీ మొదటి మోడల్‌ను అమలు చేయండి (7 నిమిషాలు)

ఇప్పుడు మన మొదటి AI మోడల్‌ను స్థానికంగా అమలు చేద్దాం!

#### Phi-4 Miniతో ప్రారంభించండి (ప్రారంభించడానికి సిఫార్సు చేయబడిన మొదటి మోడల్)

```powershell
# Download and start qwen3-0.6b (small CPU model)
foundry run qwen3-0.6b

# Test the model with a simple prompt
foundry complete qwen3-0.6b "Hello, introduce yourself in one sentence"
```

> [!TIP]
> ఈ కమాండ్ మోడల్‌ను డౌన్‌లోడ్ చేస్తుంది (మొదటిసారి) మరియు Foundry Local సేవను స్వయంచాలకంగా ప్రారంభిస్తుంది.

#### ఏమి నడుస్తోందో తనిఖీ చేయండి

```powershell
# List available models (shows downloaded models)
foundry model list

# Check service status
foundry server status

# See what models are cached locally
foundry cache list
```

#### వేర్వేరు మోడళ్లను ప్రయత్నించండి

phi-4-mini సరిగ్గా పనిచేసిన తర్వాత, ఇతర మోడళ్లతో ప్రయోగాలు చేయండి:

```powershell
# Larger model with better capabilities
foundry complete gpt-oss-20b "Explain edge AI in simple terms"

# Fast, efficient model
foundry complete qwen2.5-0.5b "What are the benefits of local AI inference?"
```

### దశ 5: మీ మొదటి చాట్ అప్లికేషన్‌ను రూపొందించండి (10 నిమిషాలు)

ఇప్పుడు మనం ఇప్పుడే ప్రారంభించిన మోడళ్లను ఉపయోగించే Python అప్లికేషన్‌ను సృష్టిద్దాం.

#### చాట్ స్క్రిప్ట్‌ను సృష్టించండి

దీనిపేరుతో కొత్త ఫైల్‌ను సృష్టించండి `my_first_chat.py` (లేదా అందించిన నమూనాను ఉపయోగించండి):

```python
#!/usr/bin/env python3
"""
My First Foundry Local Chat Application
Using the Foundry Local SDK 2.5.0 Python API
"""

import os
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

def main():
    # Get model alias from environment or use default
    alias = os.getenv("FOUNDRY_LOCAL_ALIAS", "qwen3-0.6b")

    try:
        # Configure and initialize the SDK singleton with its optional web service.
        config = Configuration(
            app_name="edgeai-for-beginners-workshop",
            web=Configuration.WebService(urls="http://127.0.0.1:0"),
        )
        FoundryLocalManager.initialize(config)
        manager = FoundryLocalManager.instance

        # Resolve, download, and load the requested catalog model.
        model = manager.catalog.get_model(alias)
        if model is None:
            raise ValueError(f"Model {alias!r} was not found in the catalog")
        model.download()
        model.load()
        model_id = model.id

        # Start the optional service before reading its bound endpoint.
        manager.start_web_service()
        endpoint = f"{manager.urls[0].rstrip('/')}/v1"
        client = OpenAI(base_url=endpoint, api_key="none")

        print("🤖 Welcome to your first local AI chat!")
        print(f"🤖 Using model: {alias} -> {model_id}")
        print(f"🌐 Endpoint: {endpoint}")
        print("�💡 Type 'quit' to exit\n")

    except Exception as e:
        print(f"❌ Failed to initialize Foundry Local: {e}")
        print("💡 Make sure Foundry Local is installed: foundry --version")
        return

    while True:
        # Get user input
        user_message = input("You: ").strip()

        if user_message.lower() in ['quit', 'exit', 'bye']:
            print("👋 Goodbye!")
            break

        if not user_message:
            continue

        try:
            # Send message to local AI model
            response = client.chat.completions.create(
                model=model_id,
                messages=[
                    {"role": "system", "content": "You are a helpful AI assistant running locally."},
                    {"role": "user", "content": user_message}
                ],
                max_tokens=200,
                temperature=0.7
            )

            # Display the response
            ai_response = response.choices[0].message.content
            print(f"🤖 AI: {ai_response}\n")

        except Exception as e:
            print(f"❌ Error: {e}")
            print("💡 Check service status: foundry server status\n")

if __name__ == "__main__":
    main()
```

> [!TIP]
> **సంబంధిత ఉదాహరణలు**: మరింత అధునాతన వినియోగం కోసం, వీటిని చూడండి:
>
> - **Python నమూనా**: `Workshop/samples/session01/chat_bootstrap.py` - స్ట్రీమింగ్ ప్రతిస్పందనలు, ఎర్రర్ హ్యాండ్లింగ్‌ను కలిగి ఉంటుంది
> - **Jupyter Notebook**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - వివరణాత్మక వివరణలతో ఇంటరాక్టివ్ వెర్షన్

#### మీ చాట్ అప్లికేషన్‌ను పరీక్షించండి

```powershell
# The SDK initializes Foundry Local and loads the catalog model.
# Just run your chat application
python my_first_chat.py
```

ప్రత్యామ్నాయం: అందించిన నమూనాలను నేరుగా ఉపయోగించండి

```powershell
# Try the complete sample with streaming support
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
```

లేదా ఇంటరాక్టివ్ నోట్‌బుక్‌ను పరిశీలించండి
వర్క్‌షాప్/నోట్‌బుక్‌లలోని/session01_chat_bootstrap.ipynb ఫైల్‌ను VS Codeలో తెరవండి

ఈ ఉదాహరణ సంభాషణలను ప్రయత్నించండి:

- "Microsoft Foundry Local అంటే ఏమిటి?"
- "AI మోడళ్లను స్థానికంగా అమలు చేయడం వల్ల కలిగే 3 ప్రయోజనాలను జాబితా చేయండి"
- "ఎడ్జ్ AIని అర్థం చేసుకోవడంలో నాకు సహాయం చేయండి"

## మీరు సాధించినవి

అభినందనలు! మీరు విజయవంతంగా:

1. ✅ **Foundry Localను ఇన్‌స్టాల్ చేశారు** మరియు అది పనిచేస్తోందని ధృవీకరించారు
2. ✅ **మీ మొదటి AI మోడల్‌ను ప్రారంభించారు** (qwen3-0.6b) స్థానికంగా
3. ✅ **వేర్వేరు మోడళ్లను పరీక్షించారు** కమాండ్ లైన్ ద్వారా
4. ✅ **చాట్ అప్లికేషన్‌ను రూపొందించారు** అది మీ స్థానిక AIకి కనెక్ట్ అవుతుంది
5. ✅ **స్థానిక AI ఇన్‌ఫరెన్స్‌ను అనుభవించారు** క్లౌడ్‌పై ఆధారపడకుండా

## ఏమి జరిగిందో అర్థం చేసుకోవడం

### స్థానిక AI ఇన్‌ఫరెన్స్

- మీ AI మోడళ్లు పూర్తిగా మీ కంప్యూటర్‌పైనే నడుస్తాయి
- క్లౌడ్‌కు ఎలాంటి డేటా పంపబడదు
- మీ CPUని ఉపయోగించి ప్రతిస్పందనలు స్థానికంగా రూపొందించబడతాయి/GPU
- గోప్యత, భద్రత పరిరక్షించబడతాయి

### మోడల్ నిర్వహణ

- `foundry run` మోడళ్లను డౌన్‌లోడ్ చేసి ప్రారంభిస్తుంది
- **Foundry Local SDK 2.5.0** మేనేజర్, ఐచ్ఛిక వెబ్ సేవ, కేటలాగ్ మోడల్‌ను ప్రారంభిస్తుంది
- భవిష్యత్తులో ఉపయోగించేందుకు మోడళ్లు స్థానికంగా కాష్ చేయబడతాయి
- బహుళ మోడళ్లను డౌన్‌లోడ్ చేసుకోవచ్చు, కానీ సాధారణంగా ఒకేసారి ఒకటే నడుస్తుంది
- సేవ మోడల్ జీవితచక్రాన్ని స్వయంచాలకంగా నిర్వహిస్తుంది

### SDK మరియు CLI విధానాలు

- **CLI విధానం**: దీనితో మాన్యువల్ మోడల్ నిర్వహణ `foundry run <model>`
- **SDK విధానం**: ప్రారంభించండి `FoundryLocalManager` దీనితో `Configuration`, ఆపై డౌన్‌లోడ్ చేసి/కేటలాగ్ మోడల్‌ను లోడ్ చేయండి
- **సిఫార్సు**: అప్లికేషన్‌ల కోసం SDKని, పరీక్షలు మరియు అన్వేషణ కోసం CLIని ఉపయోగించండి

## సాధారణ కమాండ్ల సూచిక

### ముఖ్యమైన CLI కమాండ్లు

```powershell
# Installation & Setup
foundry --version              # Check installation
foundry --help                 # View all commands

# Model Management
foundry model list             # List available models
foundry run <model>      # Download and start a model
foundry complete <model> "text"  # One-shot prompt
foundry cache list             # Show downloaded models

# Service Management
foundry server status         # Check if service is running
foundry server start          # Start the service manually
foundry server stop           # Stop the service
```

### మోడల్ సిఫార్సులు

- **qwen3-0.6b**: CPUపై నడిచే చిన్న ప్రారంభ మోడల్
- **phi-4-mini**: పెద్ద, సాధారణ ప్రయోజనాల మోడల్
- **qwen2.5-0.5b**: అత్యంత వేగవంతమైన ఇన్‌ఫరెన్స్, కనీస మెమరీ వినియోగం
- **gpt-oss-20b**: మెరుగైన నాణ్యత గల ప్రతిస్పందనలు, ఎక్కువ వనరులు అవసరం
- **qwen2.5-coder-0.5b**: ప్రోగ్రామింగ్, కోడ్ పనుల కోసం ఆప్టిమైజ్ చేయబడింది

## సమస్య పరిష్కారం

### "Foundry కమాండ్ కనుగొనబడలేదు"

**పరిష్కారం:**

```powershell
# Restart your terminal after installation
# Or manually add to PATH (Windows)
$env:PATH += ";C:\Program Files\Microsoft\FoundryLocal"
```

### "మోడల్ లోడ్ కాలేదు"

**పరిష్కారం:**

```powershell
# Check available system memory
foundry server status

# Try a smaller model first
foundry run qwen3-0.6b

# Check disk space for model downloads
# Models are stored in: %USERPROFILE%\.foundry\models (Windows)
```

### "localhostలో కనెక్షన్ నిరాకరించబడింది"

**పరిష్కారం:**

```powershell
# Check if service is running
foundry server status

# Start service if needed
foundry server start

# Use the URL and port shown by `foundry server status`.
```

## తదుపరి దశలు

### తక్షణ తదుపరి చర్యలు

1. **ప్రయోగాలు చేయండి** వేర్వేరు మోడళ్లు, ప్రాంప్ట్‌లతో
2. **మార్పులు చేయండి** వేర్వేరు మోడళ్లను ప్రయత్నించేందుకు మీ చాట్ అప్లికేషన్‌లో
3. **సృష్టించండి** మీ స్వంత ప్రాంప్ట్‌లను, ప్రతిస్పందనలను పరీక్షించండి
4. **అన్వేషించండి** సెషన్ 2: RAG అప్లికేషన్‌లను రూపొందించడం

### అధునాతన అభ్యసన మార్గం

1. **సెషన్ 2**: RAGతో AI పరిష్కారాలను రూపొందించండి (రిట్రీవల్-ఆగ్మెంటెడ్ జనరేషన్)
2. **సెషన్ 3**: వేర్వేరు ఓపెన్-సోర్స్ మోడళ్లను పోల్చండి
3. **సెషన్ 4**: అత్యాధునిక మోడళ్లతో పని చేయండి
4. **సెషన్ 5**: మల్టీ-ఏజెంట్ AI సిస్టమ్‌లను రూపొందించండి

## పర్యావరణ వేరియబుల్స్ (ఐచ్ఛికం)

మరింత అధునాతన వినియోగం కోసం, మీరు ఈ పర్యావరణ వేరియబుల్స్‌ను సెట్ చేయవచ్చు:

| వేరియబుల్ | ఉద్దేశం | ఉదాహరణ |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | ఉపయోగించాల్సిన డిఫాల్ట్ మోడల్ | `qwen3-0.6b` |
| `FOUNDRY_LOCAL_ENDPOINT` | ఎండ్‌పాయింట్ URLను భర్తీ చేయండి | `http://localhost:<port>/v1` |

ఒక `.env` ఫైల్‌ను మీ ప్రాజెక్ట్ డైరెక్టరీలో సృష్టించండి:
```
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
```

దీనిని భర్తీ చేయండి `<port>` తో `foundry server status`.

## అదనపు వనరులు

### డాక్యుమెంటేషన్

- [Foundry Local Python SDK సూచిక](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/reference/reference-sdk?pivots=programming-language-python)
- [Foundry Local ఇన్‌స్టాలేషన్ గైడ్](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)
- [మోడల్ కేటలాగ్](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/models)

### నమూనా కోడ్

- **Session01 Python నమూనా**: `Workshop/samples/session01/chat_bootstrap.py` - స్ట్రీమింగ్‌తో కూడిన పూర్తి చాట్ యాప్
- **Session01 నోట్‌బుక్**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - ఇంటరాక్టివ్ ట్యుటోరియల్
- [Module08 నమూనా 01](../Module08/samples/01/README.md) - REST చాట్ త్వరిత ప్రారంభం
- [Module08 నమూనా 02](../Module08/samples/02/README.md) - OpenAI SDK ఇంటిగ్రేషన్
- [Module08 నమూనా 03](../Module08/samples/03/README.md) - మోడల్ కనుగొనడం, బెంచ్‌మార్కింగ్

### సంఘం

- [Foundry Local GitHub చర్చలు](https://github.com/microsoft/Foundry-Local/discussions)
- [Azure AI సంఘం](https://techcommunity.microsoft.com/category/artificialintelligence)

---

**సెషన్ వ్యవధి**: 30 నిమిషాల ప్రాయోగిక పని + 15 నిమిషాల ప్రశ్నోత్తరాలు
**కఠినత స్థాయి**: ప్రారంభ స్థాయి
**ముందస్తు అవసరాలు**: Windows 11/macOS 11+, Python 3.11+, అడ్మిన్ యాక్సెస్

## వర్క్‌షాప్ ఉదాహరణ సందర్భం

### వాస్తవ ప్రపంచ సందర్భం

**సందర్భం**: సున్నితమైన ఉద్యోగి అభిప్రాయాలను బాహ్య సేవలకు డేటా పంపకుండా ప్రాసెస్ చేయడానికి, పరికరంలోనే AI ఇన్‌ఫరెన్స్‌ను మూల్యాంకనం చేయాల్సిన అవసరం ఒక ఎంటర్‌ప్రైజ్ IT బృందానికి ఉంది.

**మీ లక్ష్యం**: పూర్తి డేటా గోప్యతను కాపాడుతూ, ఒక సెకను కంటే తక్కువ సమయంలో నాణ్యమైన ప్రతిస్పందనలను స్థానిక AI మోడళ్లు అందించగలవని ప్రదర్శించండి.

### పరీక్ష ప్రాంప్ట్‌లు

మీ సెటప్‌ను ధృవీకరించడానికి ఈ ప్రాంప్ట్‌లను ఉపయోగించండి:

```json
[
    "List two benefits of local inference.",
    "Summarize why keeping data on device improves privacy.",
    "Give one trade-off when choosing a small model over a large model."
]
```

### విజయ ప్రమాణాలు

- ✅ అన్ని ప్రాంప్ట్‌లకు 2 సెకన్లలోపు ప్రతిస్పందనలు వస్తాయి
- ✅ మీ స్థానిక కంప్యూటర్‌ నుంచి డేటా ఏదీ బయటకు వెళ్లదు
- ✅ ప్రతిస్పందనలు సంబంధితంగా, సహాయకరంగా ఉంటాయి
- ✅ మీ చాట్ అప్లికేషన్ సజావుగా పనిచేస్తుంది

ఈ ధృవీకరణ ద్వారా, సెషన్‌లు 2-6లోని అధునాతన వర్క్‌షాప్‌లకు మీ Foundry Local సెటప్ సిద్ధంగా ఉందని నిర్ధారించబడుతుంది.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->