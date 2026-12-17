# सत्र १: Foundry Local सुरु गर्दै

## सारांश

Microsoft Foundry Local प्रयोग गरेर आफ्ना पहिलो AI मोडेलहरू स्थापना गर्ने, कन्फिगर गर्ने र चलाउने तरिका सिक्नुहोस्। यस व्यावहारिक सत्रमा Phi-4, Qwen र DeepSeek जस्ता मोडेलहरू प्रयोग गरेर स्थानीय अनुमान सञ्चालनदेखि आफ्नो पहिलो च्याट अनुप्रयोग निर्माण गर्नेसम्मका चरणहरू प्रस्तुत गरिन्छ।

**रिलिज स्थिति:** Foundry Local GA उत्पादन हो, तर हालको Python SDK
प्याकेज PyPI मा Alpha का रूपमा वर्गीकृत छ र CLI Preview अवस्थामा छ। यो कार्यशालाले नमुनाहरूका लागि हालको SDK
प्याकेज प्रयोग गर्छ; यी इन्टरफेसहरू उत्पादनमा प्रयोग गर्नुअघि [प्याकेजको स्थिति](https://pypi.org/project/foundry-local-sdk/)
र [CLI जीवनचक्र](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
जाँच गर्नुहोस्।

## सिकाइका उद्देश्यहरू

यो सत्रको अन्त्यसम्ममा तपाईंले:

- **स्थापना र कन्फिगर गर्ने**: उचित स्थापना प्रमाणीकरणसहित Foundry Local सेटअप गर्ने
- **CLI सञ्चालनमा दक्ष हुने**: मोडेल व्यवस्थापन र डिप्लोयमेन्टका लागि Foundry Local CLI प्रयोग गर्ने
- **आफ्नो पहिलो मोडेल चलाउने**: स्थानीय AI मोडेल सफलतापूर्वक डिप्लोय गरेर त्यससँग अन्तरक्रिया गर्ने
- **च्याट एप बनाउने**: Foundry Local Python SDK प्रयोग गरेर आधारभूत च्याट अनुप्रयोग बनाउने
- **स्थानीय AI बुझ्ने**: स्थानीय अनुमान र मोडेल व्यवस्थापनका आधारभूत कुरा बुझ्ने

## पूर्वापेक्षाहरू

### प्रणालीका आवश्यकताहरू

- **Windows**: Windows 11 (22H2 वा पछिल्लो संस्करण) वा **macOS**: macOS 11+ (सीमित समर्थन)
- **RAM**: न्यूनतम 8GB, 16GB+ सिफारिस गरिन्छ
- **भण्डारण**: मोडेलहरूका लागि 10GB+ खाली ठाउँ
- **Python**: 3.11 वा पछिल्लो संस्करण स्थापना भएको
- **प्रशासक पहुँच**: स्थापनाका लागि प्रशासक अधिकार

### विकास वातावरण

- Python एक्सटेन्सनसहित Visual Studio Code (सिफारिस गरिएको)
- कमाण्ड लाइन पहुँच (Windows मा PowerShell, macOS मा Terminal)
- रिपोजिटरी क्लोन गर्न Git (ऐच्छिक)

## कार्यशालाको क्रम (३० मिनेट)

### चरण १: Foundry Local स्थापना गर्नुहोस् (५ मिनेट)

#### Windows मा स्थापना

Windows प्याकेज व्यवस्थापक प्रयोग गरेर Foundry Local स्थापना गर्नुहोस्:

```powershell
# Install via winget (recommended)
winget install Microsoft.FoundryLocal
```

वैकल्पिक: यहाँबाट सिधै डाउनलोड गर्नुहोस् [Microsoft Learn](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)

#### macOS मा स्थापना (सीमित समर्थन)

> [!NOTE]
> macOS समर्थन हाल पूर्वावलोकन अवस्थामा छ। पछिल्लो उपलब्धताका लागि आधिकारिक दस्तावेज जाँच गर्नुहोस्।

उपलब्ध भएमा, Homebrew प्रयोग गरेर स्थापना गर्नुहोस्:

```bash
# If Homebrew formula is available
brew update
brew install foundry-local

# Or manual download (check official docs for latest)
curl -L -o foundry-local.tar.gz "https://download.microsoft.com/foundry-local/latest/macos/foundry-local.tar.gz"
tar -xzf foundry-local.tar.gz
sudo ./install.sh
```

**macOS प्रयोगकर्ताका लागि वैकल्पिक:**
- Windows 11 VM प्रयोग गर्नुहोस् (Parallels/UTM) र Windows का चरणहरू पालना गर्नुहोस्
- उपलब्ध भएमा कन्टेनरमार्फत चलाउनुहोस् र कन्फिगर गर्नुहोस् `FOUNDRY_LOCAL_ENDPOINT`

### चरण २: स्थापना प्रमाणित गर्नुहोस् (३ मिनेट)

स्थापनापछि आफ्नो टर्मिनल पुनः सुरु गर्नुहोस् र Foundry Local काम गरिरहेको छ भनी प्रमाणित गर्नुहोस्:

```powershell
# Check if Foundry Local is installed correctly
foundry --version

# View available commands
foundry --help
```

अपेक्षित आउटपुटमा संस्करण जानकारी र उपलब्ध कमाण्डहरू देखिनुपर्छ।

### चरण ३: Python वातावरण सेटअप गर्नुहोस् (५ मिनेट)

यस कार्यशालाका लागि छुट्टै Python वातावरण बनाउनुहोस्:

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

### चरण ४: आफ्नो पहिलो मोडेल चलाउनुहोस् (७ मिनेट)

अब हाम्रो पहिलो AI मोडेल स्थानीय रूपमा चलाऔँ!

#### Phi-4 Mini बाट सुरु गर्नुहोस् (सिफारिस गरिएको पहिलो मोडेल)

```powershell
# Download and start qwen3-0.6b (small CPU model)
foundry run qwen3-0.6b

# Test the model with a simple prompt
foundry complete qwen3-0.6b "Hello, introduce yourself in one sentence"
```

> [!TIP]
> यो कमाण्डले मोडेल डाउनलोड गर्छ (पहिलो पटक) र Foundry Local सेवा स्वतः सुरु गर्छ।

#### के चलिरहेको छ जाँच गर्नुहोस्

```powershell
# List available models (shows downloaded models)
foundry model list

# Check service status
foundry server status

# See what models are cached locally
foundry cache list
```

#### विभिन्न मोडेलहरू प्रयास गर्नुहोस्

phi-4-mini काम गर्न थालेपछि, अन्य मोडेलहरू पनि प्रयास गर्नुहोस्:

```powershell
# Larger model with better capabilities
foundry complete gpt-oss-20b "Explain edge AI in simple terms"

# Fast, efficient model
foundry complete qwen2.5-0.5b "What are the benefits of local AI inference?"
```

### चरण ५: आफ्नो पहिलो च्याट अनुप्रयोग बनाउनुहोस् (१० मिनेट)

अब भर्खरै सुरु गरेका मोडेलहरू प्रयोग गर्ने Python अनुप्रयोग बनाऔँ।

#### च्याट स्क्रिप्ट बनाउनुहोस्

यस नामको नयाँ फाइल बनाउनुहोस् `my_first_chat.py` (वा उपलब्ध नमुना प्रयोग गर्नुहोस्):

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
> **सम्बन्धित उदाहरणहरू**: थप उन्नत प्रयोगका लागि हेर्नुहोस्:
>
> - **Python नमुना**: `Workshop/samples/session01/chat_bootstrap.py` - स्ट्रिमिङ प्रतिक्रियाहरू र त्रुटि व्यवस्थापन समावेश छन्
> - **Jupyter Notebook**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - विस्तृत व्याख्यासहितको अन्तरक्रियात्मक संस्करण

#### आफ्नो च्याट अनुप्रयोग परीक्षण गर्नुहोस्

```powershell
# The SDK initializes Foundry Local and loads the catalog model.
# Just run your chat application
python my_first_chat.py
```

वैकल्पिक: उपलब्ध नमुनाहरू सिधै प्रयोग गर्नुहोस्

```powershell
# Try the complete sample with streaming support
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
```

वा अन्तरक्रियात्मक नोटबुक हेर्नुहोस्
कार्यशाला/नोटबुकहरू/session01_chat_bootstrap.ipynb VS Code मा

यी उदाहरणका संवादहरू प्रयास गर्नुहोस्:

- "Microsoft Foundry Local के हो?"
- "AI मोडेलहरू स्थानीय रूपमा चलाउनुका ३ फाइदा बताउनुहोस्"
- "एज AI बुझ्न मलाई मद्दत गर्नुहोस्"

## तपाईंले के हासिल गर्नुभयो

बधाई छ! तपाईंले सफलतापूर्वक:

1. ✅ **Foundry Local स्थापना गर्नुभयो** र यो काम गरिरहेको प्रमाणित गर्नुभयो
2. ✅ **आफ्नो पहिलो AI मोडेल सुरु गर्नुभयो** (qwen3-0.6b) स्थानीय रूपमा
3. ✅ **विभिन्न मोडेलहरू परीक्षण गर्नुभयो** कमाण्ड लाइनमार्फत
4. ✅ **च्याट अनुप्रयोग बनाउनुभयो** जसले तपाईंको स्थानीय AI सँग जडान गर्छ
5. ✅ **स्थानीय AI अनुमानको अनुभव लिनुभयो** क्लाउडमा निर्भर नभई

## के भयो भन्ने बुझाइ

### स्थानीय AI अनुमान

- तपाईंका AI मोडेलहरू पूर्ण रूपमा तपाईंको कम्प्युटरमा चल्छन्
- कुनै पनि डेटा क्लाउडमा पठाइँदैन
- प्रतिक्रियाहरू तपाईंको CPU प्रयोग गरेर स्थानीय रूपमा तयार हुन्छन्/GPU
- गोपनीयता र सुरक्षा कायम रहन्छ

### मोडेल व्यवस्थापन

- `foundry run` मोडेलहरू डाउनलोड गर्छ र सुरु गर्छ
- **Foundry Local SDK 2.5.0** प्रबन्धक, ऐच्छिक वेब सेवा र क्याटलग मोडेल प्रारम्भ गर्छ
- भविष्यमा प्रयोगका लागि मोडेलहरू स्थानीय रूपमा क्यास गरिन्छन्
- धेरै मोडेल डाउनलोड गर्न सकिन्छ, तर सामान्यतया एकपटकमा एउटा मात्र चल्छ
- सेवाले मोडेलको जीवनचक्र स्वतः व्यवस्थापन गर्छ

### SDK र CLI विधिहरू

- **CLI विधि**: मोडेलको म्यानुअल व्यवस्थापन `foundry run <model>`
- **SDK विधि**: प्रारम्भ गर्नुहोस् `FoundryLocalManager` सँग `Configuration`, त्यसपछि डाउनलोड गर्नुहोस्/क्याटलग मोडेल लोड गर्नुहोस्
- **सिफारिस**: अनुप्रयोगका लागि SDK र परीक्षण तथा अन्वेषणका लागि CLI प्रयोग गर्नुहोस्

## सामान्य कमाण्ड सन्दर्भ

### आवश्यक CLI कमाण्डहरू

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

### मोडेल सिफारिसहरू

- **qwen3-0.6b**: CPU मा चल्न सक्ने सानो सुरुवाती मोडेल
- **phi-4-mini**: ठूलो, सामान्य प्रयोजनको मोडेल
- **qwen2.5-0.5b**: सबैभन्दा छिटो अनुमान, न्यूनतम मेमोरी प्रयोग
- **gpt-oss-20b**: उच्च गुणस्तरका प्रतिक्रियाहरू, बढी स्रोतसाधन आवश्यक
- **qwen2.5-coder-0.5b**: प्रोग्रामिङ र कोडसम्बन्धी कार्यका लागि अनुकूलित

## समस्या निवारण

### "Foundry command not found"

**समाधान:**

```powershell
# Restart your terminal after installation
# Or manually add to PATH (Windows)
$env:PATH += ";C:\Program Files\Microsoft\FoundryLocal"
```

### "Model failed to load"

**समाधान:**

```powershell
# Check available system memory
foundry server status

# Try a smaller model first
foundry run qwen3-0.6b

# Check disk space for model downloads
# Models are stored in: %USERPROFILE%\.foundry\models (Windows)
```

### "Connection refused on localhost"

**समाधान:**

```powershell
# Check if service is running
foundry server status

# Start service if needed
foundry server start

# Use the URL and port shown by `foundry server status`.
```

## अर्का चरणहरू

### अब चाल्नुपर्ने कदमहरू

1. **प्रयोग गर्नुहोस्** विभिन्न मोडेल र प्रम्प्टहरूसँग
2. **परिमार्जन गर्नुहोस्** विभिन्न मोडेलहरू प्रयास गर्न आफ्नो च्याट अनुप्रयोग
3. **बनाउनुहोस्** आफ्नै प्रम्प्टहरू र प्रतिक्रियाहरू परीक्षण गर्नुहोस्
4. **अन्वेषण गर्नुहोस्** सत्र २: RAG अनुप्रयोगहरू निर्माण गर्ने

### उन्नत सिकाइ मार्ग

1. **सत्र २**: RAG प्रयोग गरेर AI समाधानहरू बनाउनुहोस् (पुनःप्राप्ति-वर्धित उत्पादन)
2. **सत्र ३**: विभिन्न खुला-स्रोत मोडेलहरू तुलना गर्नुहोस्
3. **सत्र ४**: अत्याधुनिक मोडेलहरूसँग काम गर्नुहोस्
4. **सत्र ५**: बहु-एजेन्ट AI प्रणालीहरू बनाउनुहोस्

## वातावरण चरहरू (ऐच्छिक)

थप उन्नत प्रयोगका लागि, तपाईंले यी वातावरण चरहरू सेट गर्न सक्नुहुन्छ:

| चर | प्रयोजन | उदाहरण |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | प्रयोग गरिने पूर्वनिर्धारित मोडेल | `qwen3-0.6b` |
| `FOUNDRY_LOCAL_ENDPOINT` | एन्डपोइन्ट URL अधिलेखन गर्नुहोस् | `http://localhost:<port>/v1` |

बनाउनुहोस् `.env` आफ्नो परियोजना डाइरेक्टरीमा फाइल:
```
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
```

यसलाई प्रतिस्थापन गर्नुहोस् `<port>` मा देखाइएको पोर्टसँग `foundry server status`.

## थप स्रोतहरू

### दस्तावेज

- [Foundry Local Python SDK सन्दर्भ](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/reference/reference-sdk?pivots=programming-language-python)
- [Foundry Local स्थापना मार्गदर्शिका](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)
- [मोडेल क्याटलग](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/models)

### नमुना कोड

- **सत्र ०१ Python नमुना**: `Workshop/samples/session01/chat_bootstrap.py` स्ट्रिमिङसहितको पूर्ण च्याट एप
- **सत्र ०१ Notebook**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` अन्तरक्रियात्मक ट्युटोरियल
- [Module08 नमुना 01](../Module08/samples/01/README.md) REST च्याट द्रुत सुरुवात
- [Module08 नमुना 02](../Module08/samples/02/README.md) OpenAI SDK एकीकरण
- [Module08 नमुना 03](../Module08/samples/03/README.md) मोडेल खोज र बेन्चमार्किङ

### समुदाय

- [Foundry Local GitHub छलफलहरू](https://github.com/microsoft/Foundry-Local/discussions)
- [Azure AI समुदाय](https://techcommunity.microsoft.com/category/artificialintelligence)

---

**सत्र अवधि**: ३० मिनेट व्यावहारिक अभ्यास + १५ मिनेट प्रश्नोत्तर
**कठिनाइ स्तर**: सुरुआती
**पूर्वापेक्षाहरू**: Windows 11/macOS 11+, Python 3.11+, प्रशासक पहुँच

## कार्यशालाको उदाहरण परिदृश्य

### वास्तविक संसारको सन्दर्भ

**परिदृश्य**: एउटा उद्यम IT टोलीले संवेदनशील कर्मचारी प्रतिक्रियाहरू प्रशोधन गर्दा बाह्य सेवाहरूमा डेटा नपठाई उपकरणमै AI अनुमानको मूल्याङ्कन गर्नुपर्नेछ।

**तपाईंको लक्ष्य**: पूर्ण डेटा गोपनीयता कायम राख्दै स्थानीय AI मोडेलहरूले एक सेकेन्डभन्दा कम विलम्बतामा गुणस्तरीय प्रतिक्रिया दिन सक्छन् भनी देखाउनुहोस्।

### परीक्षण प्रम्प्टहरू

आफ्नो सेटअप प्रमाणित गर्न यी प्रम्प्टहरू प्रयोग गर्नुहोस्:

```json
[
    "List two benefits of local inference.",
    "Summarize why keeping data on device improves privacy.",
    "Give one trade-off when choosing a small model over a large model."
]
```

### सफलताका मापदण्डहरू

- ✅ सबै प्रम्प्टको जवाफ २ सेकेन्डभन्दा कममा आउँछ
- ✅ कुनै पनि डेटा तपाईंको स्थानीय मेसिनबाट बाहिर जाँदैन
- ✅ प्रतिक्रियाहरू सान्दर्भिक र उपयोगी छन्
- ✅ तपाईंको च्याट अनुप्रयोग सहज रूपमा काम गर्छ

यो प्रमाणीकरणले सत्र २–६ का उन्नत कार्यशालाहरूका लागि तपाईंको Foundry Local सेटअप तयार छ भन्ने सुनिश्चित गर्छ।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->