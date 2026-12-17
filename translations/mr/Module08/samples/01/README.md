# नमुना 01: OpenAI SDK द्वारे झटपट गप्पा

स्थानिक AI अनुमानासाठी Microsoft Foundry Local सह OpenAI SDK कसे वापरावे हे दाखवणारे एक सोपे गप्पांचे उदाहरण.

## आढावा

या नमुन्यात पुढील गोष्टी दाखवल्या आहेत:
- Foundry Local सह OpenAI Python SDK वापरणे
- Azure OpenAI आणि स्थानिक Foundry कॉन्फिगरेशन दोन्ही हाताळणे
- योग्य त्रुटी हाताळणी आणि पर्यायी उपायांची अंमलबजावणी करणे
- सेवा व्यवस्थापनासाठी FoundryLocalManager वापरणे

## पूर्वतयारी

- **Foundry Local**: इंस्टॉल केलेले आणि PATH मध्ये उपलब्ध
- **Python**: 3.11–3.13 (सामायिक Module08 आवश्यकता)
- **मॉडेल**: Foundry Local मध्ये उपलब्ध असलेले मॉडेल उपनाम (डीफॉल्ट: `qwen3-0.6b`)

## इंस्टॉलेशन

1. **Python वातावरण सेट अप करा:**
   ```cmd
   cd Module08
   py -m venv .venv
   .venv\Scripts\activate
   ```

2. **अवलंबने इंस्टॉल करा:**
   ```cmd
   pip install -r requirements.txt
   ```

3. **मॉडेल निवडा (ऐच्छिक):** सेट करा `MODEL` Foundry Local कॅटलॉग उपनामावर. SDK ते डाउनलोड करून लोड करते.

## वापर

### Foundry Local (डीफॉल्ट)

```cmd
# Using FoundryLocalManager (recommended)
python samples\01\chat_quickstart.py "Explain what Foundry Local is"

# Select another catalog alias
set MODEL=qwen2.5-0.5b
python samples\01\chat_quickstart.py "Write a welcome message"
```

### Azure OpenAI

क्लाउड मार्गामध्ये सर्वसाधारणपणे उपलब्ध असलेला Microsoft Foundry Models v1 API वापरला जातो
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; दिनांकित API-version सेटिंगची आवश्यकता नाही.

```cmd
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\01\chat_quickstart.py "Hello from Azure OpenAI"
```

## कोडची वैशिष्ट्ये

### FoundryLocalManager एकत्रीकरण

योग्य सेवा व्यवस्थापनासाठी हा नमुना अधिकृत Foundry Local SDK वापरतो:

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

# Initialize Foundry Local
FoundryLocalManager.initialize(Configuration(app_name="edgeai-sample-01"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen3-0.6b")
model.download()
model.load()
manager.start_web_service()
client = OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="none")
# After use: client.close(); manager.stop_web_service(); model.unload(); manager.close()
```

### त्रुटी हाताळणी

हा नमुना मॉडेल लोड करताना आणि विनंती करताना येणाऱ्या त्रुटींची माहिती देतो. एंडपॉइंट आणि की कॉन्फिगर केलेली असल्यास Azure OpenAI उपलब्ध राहते.

## पर्यावरण चल

| चल | वर्णन | डीफॉल्ट | आवश्यक |
|----------|-------------|---------|----------|
| `MODEL` | Foundry Local उपनाम किंवा Azure डिप्लॉयमेंटचे नाव | `qwen3-0.6b` | नाही |
| `AZURE_OPENAI_ENDPOINT` | Azure OpenAI संसाधनाचा एंडपॉइंट, याशिवाय `/openai/v1/` | - | Azure साठी |
| `AZURE_OPENAI_API_KEY` | Azure OpenAI API की | - | Azure साठी |

## समस्या निवारण

### सामान्य समस्या

1. **SDK इंपोर्ट त्रुटी:** पिन केलेल्या Module08 आवश्यकता इंस्टॉल करा.

2. **कनेक्शन नाकारले:**
   - निवडलेले कॅटलॉग उपनाम उपलब्ध आहे आणि स्थानिक रनटाइम इंस्टॉल केलेला आहे याची खात्री करा.

3. **मॉडेल सापडले नाही:**
   - उपलब्ध मॉडेलची यादी करा: `foundry model ls`
   - उपनाम तपासा `manager.catalog.list_models()` आणि डाउनलोडचा पुन्हा प्रयत्न करा.

### पडताळणी

```cmd
# The SDK starts the optional HTTP service and discovers its URL.
```

## संदर्भ

- [Foundry Local दस्तऐवजीकरण](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [OpenAI Python SDK](https://github.com/openai/openai-python)
- [Foundry Local GitHub](https://github.com/microsoft/Foundry-Local)
- [OpenAI-सुसंगत API संदर्भ](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->