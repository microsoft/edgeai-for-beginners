# सत्र 1: Foundry Local के साथ शुरुआत

## सारांश

Microsoft Foundry Local का उपयोग करके अपने पहले AI मॉडल इंस्टॉल करना, कॉन्फ़िगर करना और चलाना सीखें। इस व्यावहारिक सत्र में स्थानीय इन्फरेंस का चरण-दर-चरण परिचय दिया गया है—इंस्टॉलेशन से लेकर Phi-4, Qwen और DeepSeek जैसे मॉडल का उपयोग करके अपना पहला चैट एप्लिकेशन बनाने तक।

**रिलीज़ स्थिति:** Foundry Local एक GA उत्पाद है, लेकिन वर्तमान Python SDK
पैकेज को PyPI पर Alpha के रूप में वर्गीकृत किया गया है और CLI Preview में है। इस कार्यशाला
अपने उदाहरणों के लिए वर्तमान SDK पैकेज का उपयोग करती है; इन इंटरफ़ेस को प्रोडक्शन में उपयोग करने से पहले [पैकेज की स्थिति](https://pypi.org/project/foundry-local-sdk/)
और [CLI का जीवनचक्र](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
जाँच लें।

## सीखने के उद्देश्य

इस सत्र के अंत तक, आप यह कर पाएँगे:

- **इंस्टॉल और कॉन्फ़िगर करें**: इंस्टॉलेशन की उचित पुष्टि के साथ Foundry Local सेट अप करें
- **CLI संचालन में दक्षता हासिल करें**: मॉडल प्रबंधन और डिप्लॉयमेंट के लिए Foundry Local CLI का उपयोग करें
- **अपना पहला मॉडल चलाएँ**: किसी स्थानीय AI मॉडल को सफलतापूर्वक डिप्लॉय करें और उससे संवाद करें
- **चैट ऐप बनाएँ**: Foundry Local Python SDK का उपयोग करके एक बुनियादी चैट एप्लिकेशन बनाएँ
- **स्थानीय AI को समझें**: स्थानीय इन्फरेंस और मॉडल प्रबंधन की बुनियादी बातें समझें

## पूर्वापेक्षाएँ

### सिस्टम आवश्यकताएँ

- **Windows**: Windows 11 (22H2 या बाद का संस्करण) या **macOS**: macOS 11+ (सीमित समर्थन)
- **RAM**: न्यूनतम 8GB, 16GB+ अनुशंसित
- **स्टोरेज**: मॉडल के लिए 10GB+ खाली स्थान
- **Python**: 3.11 या बाद का संस्करण इंस्टॉल होना चाहिए
- **एडमिन पहुँच**: इंस्टॉलेशन के लिए एडमिनिस्ट्रेटर विशेषाधिकार

### डेवलपमेंट परिवेश

- Python एक्सटेंशन के साथ Visual Studio Code (अनुशंसित)
- कमांड लाइन तक पहुँच (Windows पर PowerShell, macOS पर Terminal)
- रिपॉज़िटरी क्लोन करने के लिए Git (वैकल्पिक)

## कार्यशाला का क्रम (30 मिनट)

### चरण 1: Foundry Local इंस्टॉल करें (5 मिनट)

#### Windows इंस्टॉलेशन

Windows पैकेज मैनेजर का उपयोग करके Foundry Local इंस्टॉल करें:

```powershell
# Install via winget (recommended)
winget install Microsoft.FoundryLocal
```

वैकल्पिक: यहाँ से सीधे डाउनलोड करें [Microsoft Learn](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)

#### macOS इंस्टॉलेशन (सीमित समर्थन)

> [!NOTE]
> macOS का समर्थन अभी प्रीव्यू में है। नवीनतम उपलब्धता के लिए आधिकारिक दस्तावेज़ देखें।

यदि उपलब्ध हो, तो Homebrew का उपयोग करके इंस्टॉल करें:

```bash
# If Homebrew formula is available
brew update
brew install foundry-local

# Or manual download (check official docs for latest)
curl -L -o foundry-local.tar.gz "https://download.microsoft.com/foundry-local/latest/macos/foundry-local.tar.gz"
tar -xzf foundry-local.tar.gz
sudo ./install.sh
```

**macOS उपयोगकर्ताओं के लिए विकल्प:**
- Windows 11 VM का उपयोग करें (Parallels/UTM) और Windows के चरणों का पालन करें
- यदि उपलब्ध हो तो कंटेनर के माध्यम से चलाएँ और कॉन्फ़िगर करें `FOUNDRY_LOCAL_ENDPOINT`

### चरण 2: इंस्टॉलेशन की पुष्टि करें (3 मिनट)

इंस्टॉलेशन के बाद, अपना टर्मिनल रीस्टार्ट करें और पुष्टि करें कि Foundry Local काम कर रहा है:

```powershell
# Check if Foundry Local is installed correctly
foundry --version

# View available commands
foundry --help
```

अपेक्षित आउटपुट में संस्करण की जानकारी और उपलब्ध कमांड दिखने चाहिए।

### चरण 3: Python परिवेश सेट अप करें (5 मिनट)

इस कार्यशाला के लिए एक समर्पित Python परिवेश बनाएँ:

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

### चरण 4: अपना पहला मॉडल चलाएँ (7 मिनट)

अब आइए अपना पहला AI मॉडल स्थानीय रूप से चलाएँ!

#### Phi-4 Mini से शुरुआत करें (पहले मॉडल के रूप में अनुशंसित)

```powershell
# Download and start qwen3-0.6b (small CPU model)
foundry run qwen3-0.6b

# Test the model with a simple prompt
foundry complete qwen3-0.6b "Hello, introduce yourself in one sentence"
```

> [!TIP]
> यह कमांड मॉडल डाउनलोड करती है (पहली बार) और Foundry Local सेवा को अपने आप शुरू करती है।

#### देखें कि क्या चल रहा है

```powershell
# List available models (shows downloaded models)
foundry model list

# Check service status
foundry server status

# See what models are cached locally
foundry cache list
```

#### अलग-अलग मॉडल आज़माएँ

phi-4-mini के काम करने के बाद, दूसरे मॉडल आज़माएँ:

```powershell
# Larger model with better capabilities
foundry complete gpt-oss-20b "Explain edge AI in simple terms"

# Fast, efficient model
foundry complete qwen2.5-0.5b "What are the benefits of local AI inference?"
```

### चरण 5: अपना पहला चैट एप्लिकेशन बनाएँ (10 मिनट)

अब आइए एक Python एप्लिकेशन बनाएँ, जो अभी शुरू किए गए मॉडल का उपयोग करे।

#### चैट स्क्रिप्ट बनाएँ

एक नई फ़ाइल बनाएँ, जिसका नाम हो `my_first_chat.py` (या दिया गया नमूना इस्तेमाल करें):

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
> **संबंधित उदाहरण**: अधिक उन्नत उपयोग के लिए देखें:
>
> - **Python नमूना**: `Workshop/samples/session01/chat_bootstrap.py` - इसमें स्ट्रीमिंग प्रतिक्रियाएँ और त्रुटि प्रबंधन शामिल हैं
> - **Jupyter Notebook**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - विस्तृत स्पष्टीकरण वाला इंटरैक्टिव संस्करण

#### अपने चैट एप्लिकेशन का परीक्षण करें

```powershell
# The SDK initializes Foundry Local and loads the catalog model.
# Just run your chat application
python my_first_chat.py
```

वैकल्पिक: दिए गए नमूनों का सीधे उपयोग करें

```powershell
# Try the complete sample with streaming support
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
```

या इंटरैक्टिव नोटबुक देखें
कार्यशाला के/notebooks/session01_chat_bootstrap.ipynb को VS Code में खोलें

इन उदाहरण वार्तालापों को आज़माएँ:

- "Microsoft Foundry Local क्या है?"
- "स्थानीय रूप से AI मॉडल चलाने के 3 लाभ बताएँ"
- "एज AI को समझने में मेरी मदद करें"

## आपने क्या हासिल किया

बधाई हो! आपने सफलतापूर्वक:

1. ✅ **Foundry Local इंस्टॉल किया** और पुष्टि की कि यह काम कर रहा है
2. ✅ **अपना पहला AI मॉडल शुरू किया** (qwen3-0.6b) स्थानीय रूप से
3. ✅ **अलग-अलग मॉडल आज़माए** कमांड लाइन के माध्यम से
4. ✅ **एक चैट एप्लिकेशन बनाया** जो आपके स्थानीय AI से जुड़ता है
5. ✅ **स्थानीय AI इन्फरेंस का अनुभव किया** क्लाउड पर निर्भर हुए बिना

## समझें कि क्या हुआ

### स्थानीय AI इन्फरेंस

- आपके AI मॉडल पूरी तरह आपके कंप्यूटर पर चलते हैं
- कोई डेटा क्लाउड पर नहीं भेजा जाता
- CPU का उपयोग करके प्रतिक्रियाएँ स्थानीय रूप से तैयार की जाती हैं/GPU
- गोपनीयता और सुरक्षा बनाए रखी जाती हैं

### मॉडल प्रबंधन

- `foundry run` मॉडल डाउनलोड और शुरू करता है
- **Foundry Local SDK 2.5.0** मैनेजर, वैकल्पिक वेब सेवा और कैटलॉग मॉडल को आरंभ करता है
- मॉडल भविष्य में उपयोग के लिए स्थानीय रूप से कैश किए जाते हैं
- कई मॉडल डाउनलोड किए जा सकते हैं, लेकिन आम तौर पर एक समय में एक ही चलता है
- सेवा मॉडल के जीवनचक्र का प्रबंधन अपने आप करती है

### SDK बनाम CLI के तरीके

- **CLI का तरीका**: इसके साथ मैन्युअल मॉडल प्रबंधन `foundry run <model>`
- **SDK का तरीका**: आरंभ करें `FoundryLocalManager` के साथ `Configuration`, फिर डाउनलोड करें/कैटलॉग मॉडल लोड करें
- **सुझाव**: एप्लिकेशन के लिए SDK और परीक्षण व खोजबीन के लिए CLI का उपयोग करें

## सामान्य कमांड संदर्भ

### ज़रूरी CLI कमांड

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

### मॉडल के सुझाव

- **qwen3-0.6b**: CPU पर चल सकने वाला छोटा शुरुआती मॉडल
- **phi-4-mini**: बड़ा, सामान्य प्रयोजन वाला मॉडल
- **qwen2.5-0.5b**: सबसे तेज़ इन्फरेंस, न्यूनतम मेमोरी उपयोग
- **gpt-oss-20b**: बेहतर गुणवत्ता वाली प्रतिक्रियाएँ, अधिक संसाधनों की आवश्यकता
- **qwen2.5-coder-0.5b**: प्रोग्रामिंग और कोड से जुड़े कार्यों के लिए अनुकूलित

## समस्या निवारण

### "Foundry कमांड नहीं मिली"

**समाधान:**

```powershell
# Restart your terminal after installation
# Or manually add to PATH (Windows)
$env:PATH += ";C:\Program Files\Microsoft\FoundryLocal"
```

### "मॉडल लोड नहीं हो सका"

**समाधान:**

```powershell
# Check available system memory
foundry server status

# Try a smaller model first
foundry run qwen3-0.6b

# Check disk space for model downloads
# Models are stored in: %USERPROFILE%\.foundry\models (Windows)
```

### "localhost पर कनेक्शन अस्वीकार किया गया"

**समाधान:**

```powershell
# Check if service is running
foundry server status

# Start service if needed
foundry server start

# Use the URL and port shown by `foundry server status`.
```

## अगले चरण

### तुरंत किए जाने वाले अगले काम

1. **प्रयोग करें** अलग-अलग मॉडल और प्रॉम्प्ट के साथ
2. **बदलाव करें** अलग-अलग मॉडल आज़माने के लिए अपने चैट एप्लिकेशन में
3. **बनाएँ** अपने प्रॉम्प्ट और प्रतिक्रियाओं का परीक्षण करें
4. **जानें** सत्र 2: RAG एप्लिकेशन बनाना

### उन्नत शिक्षण पथ

1. **सत्र 2**: RAG के साथ AI समाधान बनाएँ (रिट्रीवल-ऑगमेंटेड जनरेशन)
2. **सत्र 3**: अलग-अलग ओपन-सोर्स मॉडल की तुलना करें
3. **सत्र 4**: अत्याधुनिक मॉडल के साथ काम करें
4. **सत्र 5**: मल्टी-एजेंट AI सिस्टम बनाएँ

## पर्यावरण चर (वैकल्पिक)

अधिक उन्नत उपयोग के लिए, आप ये पर्यावरण चर सेट कर सकते हैं:

| चर | उद्देश्य | उदाहरण |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | उपयोग करने के लिए डिफ़ॉल्ट मॉडल | `qwen3-0.6b` |
| `FOUNDRY_LOCAL_ENDPOINT` | एंडपॉइंट URL बदलें | `http://localhost:<port>/v1` |

एक `.env` फ़ाइल अपनी प्रोजेक्ट डायरेक्टरी में बनाएँ:
```
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
```

बदलें `<port>` को उस पोर्ट से, जो यहाँ दिखाया गया है `foundry server status`.

## अतिरिक्त संसाधन

### दस्तावेज़ीकरण

- [Foundry Local Python SDK संदर्भ](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/reference/reference-sdk?pivots=programming-language-python)
- [Foundry Local इंस्टॉलेशन गाइड](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)
- [मॉडल कैटलॉग](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/models)

### नमूना कोड

- **Session01 Python नमूना**: `Workshop/samples/session01/chat_bootstrap.py` - स्ट्रीमिंग सुविधा वाला पूरा चैट ऐप
- **Session01 Notebook**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - इंटरैक्टिव ट्यूटोरियल
- [Module08 Sample 01](../Module08/samples/01/README.md) - REST चैट की त्वरित शुरुआत
- [Module08 Sample 02](../Module08/samples/02/README.md) - OpenAI SDK इंटीग्रेशन
- [Module08 Sample 03](../Module08/samples/03/README.md) - मॉडल खोज और बेंचमार्किंग

### समुदाय

- [Foundry Local GitHub चर्चाएँ](https://github.com/microsoft/Foundry-Local/discussions)
- [Azure AI समुदाय](https://techcommunity.microsoft.com/category/artificialintelligence)

---

**सत्र की अवधि**: 30 मिनट का व्यावहारिक अभ्यास + 15 मिनट प्रश्नोत्तर
**कठिनाई स्तर**: शुरुआती
**पूर्वापेक्षाएँ**: Windows 11/macOS 11+, Python 3.11+, एडमिन पहुँच

## कार्यशाला के उदाहरण का परिदृश्य

### वास्तविक दुनिया का संदर्भ

**परिदृश्य**: एक एंटरप्राइज़ IT टीम को संवेदनशील कर्मचारी फ़ीडबैक संसाधित करने के लिए डिवाइस पर AI इन्फरेंस का मूल्यांकन करना है, ताकि डेटा बाहरी सेवाओं को भेजे बिना यह काम किया जा सके।

**आपका लक्ष्य**: दिखाएँ कि स्थानीय AI मॉडल पूरी डेटा गोपनीयता बनाए रखते हुए एक सेकंड से कम समय में गुणवत्तापूर्ण प्रतिक्रियाएँ दे सकते हैं।

### परीक्षण प्रॉम्प्ट

अपना सेटअप जाँचने के लिए इन प्रॉम्प्ट का उपयोग करें:

```json
[
    "List two benefits of local inference.",
    "Summarize why keeping data on device improves privacy.",
    "Give one trade-off when choosing a small model over a large model."
]
```

### सफलता के मानदंड

- ✅ सभी प्रॉम्प्ट के जवाब 2 सेकंड से कम समय में मिलें
- ✅ कोई डेटा आपकी स्थानीय मशीन से बाहर न जाए
- ✅ प्रतिक्रियाएँ प्रासंगिक और उपयोगी हों
- ✅ आपका चैट एप्लिकेशन सहजता से काम करे

यह सत्यापन सुनिश्चित करता है कि आपका Foundry Local सेटअप सत्र 2-6 की उन्नत कार्यशालाओं के लिए तैयार है।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->