# सत्र 1: Foundry Local ची सुरुवात

## सारांश

Microsoft Foundry Local वापरून तुमचे पहिले AI मॉडेल कसे स्थापित, कॉन्फिगर आणि चालवायचे ते शिका. या प्रात्यक्षिक सत्रात स्थानिक इन्फरन्सची टप्प्याटप्प्याने ओळख करून दिली आहे—स्थापनेपासून Phi-4, Qwen आणि DeepSeek सारखी मॉडेल्स वापरून तुमचे पहिले चॅट ॲप्लिकेशन तयार करण्यापर्यंत.

**रिलीज स्थिती:** Foundry Local हे GA उत्पादन आहे, परंतु सध्याचे Python SDK
पॅकेज PyPI वर Alpha म्हणून वर्गीकृत आहे आणि CLI हे Preview मध्ये आहे. या कार्यशाळेत नमुन्यांसाठी सध्याचे SDK
पॅकेज वापरले आहे; उत्पादनात हे इंटरफेस वापरण्यापूर्वी [पॅकेजची स्थिती](https://pypi.org/project/foundry-local-sdk/)
आणि [CLI चे जीवनचक्र](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
तपासा.

## अभ्यासाची उद्दिष्टे

या सत्राच्या शेवटी, तुम्ही पुढील गोष्टी करू शकाल:

- **स्थापित आणि कॉन्फिगर करा**: योग्य स्थापना पडताळणीसह Foundry Local सेट अप करा
- **CLI ऑपरेशन्समध्ये प्रभुत्व मिळवा**: मॉडेल व्यवस्थापन आणि उपयोजनासाठी Foundry Local CLI वापरा
- **तुमचे पहिले मॉडेल चालवा**: स्थानिक AI मॉडेल यशस्वीरित्या उपयोजित करा आणि त्याच्याशी संवाद साधा
- **चॅट ॲप तयार करा**: Foundry Local Python SDK वापरून मूलभूत चॅट ॲप्लिकेशन तयार करा
- **स्थानिक AI समजून घ्या**: स्थानिक इन्फरन्स आणि मॉडेल व्यवस्थापनाची मूलतत्त्वे समजून घ्या

## पूर्वतयारी

### सिस्टम आवश्यकता

- **Windows**: Windows 11 (22H2 किंवा त्यानंतरचे) किंवा **macOS**: macOS 11+ (मर्यादित समर्थन)
- **RAM**: किमान 8GB, 16GB+ ची शिफारस
- **स्टोरेज**: मॉडेल्ससाठी 10GB+ मोकळी जागा
- **Python**: 3.11 किंवा त्यानंतरची आवृत्ती स्थापित
- **प्रशासकीय प्रवेश**: स्थापनेसाठी प्रशासकाचे विशेषाधिकार

### विकास वातावरण

- Python एक्स्टेंशनसह Visual Studio Code (शिफारस केलेले)
- कमांड लाइन प्रवेश (Windows वर PowerShell, macOS वर Terminal)
- रिपॉझिटरी क्लोन करण्यासाठी Git (पर्यायी)

## कार्यशाळेचा क्रम (30 मिनिटे)

### पायरी 1: Foundry Local स्थापित करा (5 मिनिटे)

#### Windows स्थापना

Windows पॅकेज मॅनेजर वापरून Foundry Local स्थापित करा:

```powershell
# Install via winget (recommended)
winget install Microsoft.FoundryLocal
```

पर्याय: येथून थेट डाउनलोड करा [Microsoft Learn](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)

#### macOS स्थापना (मर्यादित समर्थन)

> [!NOTE]
> macOS समर्थन सध्या Preview मध्ये आहे. उपलब्धतेच्या अद्ययावत माहितीसाठी अधिकृत दस्तऐवज तपासा.

उपलब्ध असल्यास, Homebrew वापरून स्थापित करा:

```bash
# If Homebrew formula is available
brew update
brew install foundry-local

# Or manual download (check official docs for latest)
curl -L -o foundry-local.tar.gz "https://download.microsoft.com/foundry-local/latest/macos/foundry-local.tar.gz"
tar -xzf foundry-local.tar.gz
sudo ./install.sh
```

**macOS वापरकर्त्यांसाठी पर्याय:**
- Windows 11 VM वापरा (Parallels/UTM) आणि Windows साठीच्या पायऱ्या अनुसरा
- उपलब्ध असल्यास कंटेनरद्वारे चालवा आणि कॉन्फिगर करा `FOUNDRY_LOCAL_ENDPOINT`

### पायरी 2: स्थापना पडताळा (3 मिनिटे)

स्थापनेनंतर, तुमचे टर्मिनल पुन्हा सुरू करा आणि Foundry Local व्यवस्थित काम करत असल्याची पडताळणी करा:

```powershell
# Check if Foundry Local is installed correctly
foundry --version

# View available commands
foundry --help
```

अपेक्षित आउटपुटमध्ये आवृत्तीची माहिती आणि उपलब्ध कमांड्स दिसल्या पाहिजेत.

### पायरी 3: Python वातावरण सेट अप करा (5 मिनिटे)

या कार्यशाळेसाठी स्वतंत्र Python वातावरण तयार करा:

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

### पायरी 4: तुमचे पहिले मॉडेल चालवा (7 मिनिटे)

आता आपले पहिले AI मॉडेल स्थानिक पातळीवर चालवूया!

#### Phi-4 Mini ने सुरुवात करा (सुरुवातीसाठी शिफारस केलेले मॉडेल)

```powershell
# Download and start qwen3-0.6b (small CPU model)
foundry run qwen3-0.6b

# Test the model with a simple prompt
foundry complete qwen3-0.6b "Hello, introduce yourself in one sentence"
```

> [!TIP]
> हा कमांड मॉडेल डाउनलोड करतो (पहिल्यांदा) आणि Foundry Local सेवा आपोआप सुरू करतो.

#### काय चालू आहे ते तपासा

```powershell
# List available models (shows downloaded models)
foundry model list

# Check service status
foundry server status

# See what models are cached locally
foundry cache list
```

#### वेगवेगळी मॉडेल्स वापरून पाहा

phi-4-mini कार्यरत झाल्यावर, इतर मॉडेल्स वापरून पाहा:

```powershell
# Larger model with better capabilities
foundry complete gpt-oss-20b "Explain edge AI in simple terms"

# Fast, efficient model
foundry complete qwen2.5-0.5b "What are the benefits of local AI inference?"
```

### पायरी 5: तुमचे पहिले चॅट ॲप्लिकेशन तयार करा (10 मिनिटे)

आता आपण नुकतीच सुरू केलेली मॉडेल्स वापरणारे Python ॲप्लिकेशन तयार करूया.

#### चॅट स्क्रिप्ट तयार करा

नवीन फाइल तयार करा, तिचे नाव `my_first_chat.py` (किंवा दिलेला नमुना वापरा):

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
> **संबंधित उदाहरणे**: अधिक प्रगत वापरासाठी, हे पहा:
>
> - **Python नमुना**: `Workshop/samples/session01/chat_bootstrap.py` - यामध्ये स्ट्रीमिंग प्रतिसाद आणि त्रुटी हाताळणी समाविष्ट आहे
> - **Jupyter Notebook**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - तपशीलवार स्पष्टीकरणांसह परस्परसंवादी आवृत्ती

#### तुमच्या चॅट ॲप्लिकेशनची चाचणी करा

```powershell
# The SDK initializes Foundry Local and loads the catalog model.
# Just run your chat application
python my_first_chat.py
```

पर्याय: दिलेले नमुने थेट वापरा

```powershell
# Try the complete sample with streaming support
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
```

किंवा परस्परसंवादी नोटबुक पाहा
कार्यशाळेतील/नोटबुक/session01_chat_bootstrap.ipynb फाइल VS Code मध्ये उघडा

ही उदाहरणार्थ संभाषणे वापरून पाहा:

- "Microsoft Foundry Local म्हणजे काय?"
- "AI मॉडेल्स स्थानिक पातळीवर चालवण्याचे 3 फायदे सांगा"
- "एज AI समजून घेण्यात मला मदत करा"

## तुम्ही काय साध्य केले

अभिनंदन! तुम्ही यशस्वीरित्या:

1. ✅ **Foundry Local स्थापित केले** आणि ते कार्यरत असल्याची पडताळणी केली
2. ✅ **तुमचे पहिले AI मॉडेल सुरू केले** (qwen3-0.6b) स्थानिक पातळीवर
3. ✅ **वेगवेगळ्या मॉडेल्सची चाचणी केली** कमांड लाइनद्वारे
4. ✅ **चॅट ॲप्लिकेशन तयार केले** जे तुमच्या स्थानिक AI शी जोडले जाते
5. ✅ **स्थानिक AI इन्फरन्सचा अनुभव घेतला** क्लाउडवरील अवलंबित्वाशिवाय

## काय घडले ते समजून घेणे

### स्थानिक AI इन्फरन्स

- तुमची AI मॉडेल्स पूर्णपणे तुमच्या संगणकावर चालतात
- कोणताही डेटा क्लाउडवर पाठवला जात नाही
- तुमचा CPU वापरून प्रतिसाद स्थानिक पातळीवर तयार केले जातात/GPU
- गोपनीयता आणि सुरक्षितता जपली जाते

### मॉडेल व्यवस्थापन

- `foundry run` मॉडेल्स डाउनलोड आणि सुरू करते
- **Foundry Local SDK 2.5.0** मॅनेजर, पर्यायी वेब सेवा आणि कॅटलॉगमधील मॉडेल सुरू करते
- मॉडेल्स भविष्यातील वापरासाठी स्थानिक पातळीवर कॅश केली जातात
- अनेक मॉडेल्स डाउनलोड करता येतात, पण साधारणपणे एका वेळी एकच चालते
- ही सेवा मॉडेलचे जीवनचक्र आपोआप व्यवस्थापित करते

### SDK विरुद्ध CLI पद्धती

- **CLI पद्धत**: यासह मॅन्युअल मॉडेल व्यवस्थापन `foundry run <model>`
- **SDK पद्धत**: सुरू करा `FoundryLocalManager` यासह `Configuration`, नंतर डाउनलोड करा/कॅटलॉगमधील मॉडेल लोड करा
- **शिफारस**: ॲप्लिकेशन्ससाठी SDK, चाचणी आणि प्रयोगांसाठी CLI वापरा

## सामान्य कमांड्स संदर्भ

### आवश्यक CLI कमांड्स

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

### मॉडेल शिफारसी

- **qwen3-0.6b**: CPU वर चालणारे छोटे प्रारंभिक मॉडेल
- **phi-4-mini**: मोठे सर्वसाधारण वापराचे मॉडेल
- **qwen2.5-0.5b**: सर्वात जलद इन्फरन्स, कमीत कमी मेमरी वापर
- **gpt-oss-20b**: अधिक गुणवत्तापूर्ण प्रतिसाद, अधिक संसाधने आवश्यक
- **qwen2.5-coder-0.5b**: प्रोग्रामिंग आणि कोडिंगच्या कामांसाठी अनुकूलित

## समस्यानिवारण

### "Foundry कमांड सापडली नाही"

**उपाय:**

```powershell
# Restart your terminal after installation
# Or manually add to PATH (Windows)
$env:PATH += ";C:\Program Files\Microsoft\FoundryLocal"
```

### "मॉडेल लोड करण्यात अयशस्वी"

**उपाय:**

```powershell
# Check available system memory
foundry server status

# Try a smaller model first
foundry run qwen3-0.6b

# Check disk space for model downloads
# Models are stored in: %USERPROFILE%\.foundry\models (Windows)
```

### "localhost वर कनेक्शन नाकारले"

**उपाय:**

```powershell
# Check if service is running
foundry server status

# Start service if needed
foundry server start

# Use the URL and port shown by `foundry server status`.
```

## पुढील पायऱ्या

### आता लगेच करावयाच्या गोष्टी

1. **प्रयोग करा** वेगवेगळ्या मॉडेल्स आणि प्रॉम्प्ट्ससह
2. **बदल करा** वेगवेगळी मॉडेल्स वापरून पाहण्यासाठी तुमच्या चॅट ॲप्लिकेशनमध्ये
3. **तयार करा** तुमचे स्वतःचे प्रॉम्प्ट्स आणि प्रतिसादांची चाचणी घ्या
4. **पुढे जा** सत्र 2: RAG ॲप्लिकेशन्स तयार करणे

### प्रगत अध्ययन मार्ग

1. **सत्र 2**: RAG वापरून AI उपाय तयार करा (रिट्रीव्हल-ऑगमेंटेड जनरेशन)
2. **सत्र 3**: वेगवेगळ्या ओपन-सोर्स मॉडेल्सची तुलना करा
3. **सत्र 4**: अत्याधुनिक मॉडेल्ससोबत काम करा
4. **सत्र 5**: मल्टी-एजंट AI सिस्टम्स तयार करा

## पर्यावरण चल (पर्यायी)

अधिक प्रगत वापरासाठी, तुम्ही हे पर्यावरण चल सेट करू शकता:

| चल | उद्देश | उदाहरण |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | वापरण्यासाठीचे डीफॉल्ट मॉडेल | `qwen3-0.6b` |
| `FOUNDRY_LOCAL_ENDPOINT` | एंडपॉइंट URL बदलून सेट करा | `http://localhost:<port>/v1` |

तयार करा `.env` तुमच्या प्रोजेक्ट डिरेक्टरीमध्ये फाइल:
```
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
```

बदला `<port>` याने, आणि दाखवलेल्या पोर्टचा वापर करा `foundry server status`.

## अतिरिक्त संसाधने

### दस्तऐवजीकरण

- [Foundry Local Python SDK संदर्भ](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/reference/reference-sdk?pivots=programming-language-python)
- [Foundry Local स्थापना मार्गदर्शक](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)
- [मॉडेल कॅटलॉग](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/models)

### नमुना कोड

- **Session01 Python नमुना**: `Workshop/samples/session01/chat_bootstrap.py` - स्ट्रीमिंगसह संपूर्ण चॅट ॲप
- **Session01 Notebook**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - परस्परसंवादी ट्यूटोरियल
- [Module08 नमुना 01](../Module08/samples/01/README.md) - REST चॅट क्विकस्टार्ट
- [Module08 नमुना 02](../Module08/samples/02/README.md) - OpenAI SDK एकत्रीकरण
- [Module08 नमुना 03](../Module08/samples/03/README.md) - मॉडेल शोध आणि बेंचमार्किंग

### समुदाय

- [Foundry Local GitHub चर्चा](https://github.com/microsoft/Foundry-Local/discussions)
- [Azure AI समुदाय](https://techcommunity.microsoft.com/category/artificialintelligence)

---

**सत्राचा कालावधी**: 30 मिनिटे प्रत्यक्ष सराव + 15 मिनिटे प्रश्नोत्तरे
**कठीणता पातळी**: नवशिक्यांसाठी
**पूर्वतयारी**: Windows 11/macOS 11+, Python 3.11+, प्रशासकीय प्रवेश

## कार्यशाळेतील उदाहरण परिस्थिती

### वास्तविक जगातील संदर्भ

**परिस्थिती**: बाह्य सेवांवर डेटा न पाठवता, संवेदनशील कर्मचारी अभिप्रायावर प्रक्रिया करण्यासाठी ऑन-डिव्हाइस AI इन्फरन्सचे मूल्यमापन करणे एका एंटरप्राइझ IT टीमला आवश्यक आहे.

**तुमचे उद्दिष्ट**: डेटाची संपूर्ण गोपनीयता राखून, स्थानिक AI मॉडेल्स एका सेकंदापेक्षा कमी वेळेत दर्जेदार प्रतिसाद देऊ शकतात हे दाखवून द्या.

### चाचणी प्रॉम्प्ट्स

तुमची सेटअप प्रक्रिया पडताळण्यासाठी हे प्रॉम्प्ट्स वापरा:

```json
[
    "List two benefits of local inference.",
    "Summarize why keeping data on device improves privacy.",
    "Give one trade-off when choosing a small model over a large model."
]
```

### यशाचे निकष

- ✅ सर्व प्रॉम्प्ट्सना 2 सेकंदांच्या आत प्रतिसाद मिळतो
- ✅ कोणताही डेटा तुमच्या स्थानिक मशीनच्या बाहेर जात नाही
- ✅ प्रतिसाद संबंधित आणि उपयुक्त आहेत
- ✅ तुमचे चॅट ॲप्लिकेशन सुरळीत चालते

या पडताळणीमुळे सत्र 2-6 मधील प्रगत कार्यशाळांसाठी तुमची Foundry Local सेटअप तयार असल्याची खात्री होते.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->