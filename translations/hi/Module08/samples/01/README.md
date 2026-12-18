# नमूना 01: OpenAI SDK के माध्यम से त्वरित चैट

एक सरल चैट उदाहरण, जो दिखाता है कि स्थानीय AI अनुमान के लिए Microsoft Foundry Local के साथ OpenAI SDK का उपयोग कैसे करें।

## अवलोकन

यह नमूना दिखाता है कि कैसे:
- Foundry Local के साथ OpenAI Python SDK का उपयोग करें
- Azure OpenAI और स्थानीय Foundry कॉन्फ़िगरेशन, दोनों को संभालें
- उचित त्रुटि प्रबंधन और फ़ॉलबैक रणनीतियाँ लागू करें
- सेवा प्रबंधन के लिए FoundryLocalManager का उपयोग करें

## पूर्वापेक्षाएँ

- **Foundry Local**: इंस्टॉल किया हुआ और PATH में उपलब्ध
- **Python**: 3.11–3.13 (साझा Module08 आवश्यकताएँ)
- **मॉडल**: Foundry Local में उपलब्ध मॉडल उपनाम (डिफ़ॉल्ट: `qwen3-0.6b`)

## इंस्टॉलेशन

1. **Python परिवेश सेट अप करें:**
   ```cmd
   cd Module08
   py -m venv .venv
   .venv\Scripts\activate
   ```

2. **निर्भरताएँ इंस्टॉल करें:**
   ```cmd
   pip install -r requirements.txt
   ```

3. **मॉडल चुनें (वैकल्पिक):** सेट करें `MODEL` Foundry Local कैटलॉग उपनाम पर। SDK इसे डाउनलोड और लोड करता है।

## उपयोग

### Foundry Local (डिफ़ॉल्ट)

```cmd
# Using FoundryLocalManager (recommended)
python samples\01\chat_quickstart.py "Explain what Foundry Local is"

# Select another catalog alias
set MODEL=qwen2.5-0.5b
python samples\01\chat_quickstart.py "Write a welcome message"
```

### Azure OpenAI

क्लाउड पथ आम तौर पर उपलब्ध Microsoft Foundry Models v1 API का उपयोग करता है, जो यहाँ उपलब्ध है
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; दिनांकित API-संस्करण सेटिंग की आवश्यकता नहीं है।

```cmd
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\01\chat_quickstart.py "Hello from Azure OpenAI"
```

## कोड की विशेषताएँ

### FoundryLocalManager एकीकरण

सेवा प्रबंधन को सही ढंग से करने के लिए यह नमूना आधिकारिक Foundry Local SDK का उपयोग करता है:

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

### त्रुटि प्रबंधन

यह नमूना मॉडल लोड करने और अनुरोध से जुड़ी त्रुटियों की जानकारी देता है। Azure OpenAI तब भी उपलब्ध रहता है, जब उसका एंडपॉइंट और कुंजी कॉन्फ़िगर किए गए हों।

## पर्यावरण चर

| चर | विवरण | डिफ़ॉल्ट | आवश्यक |
|----------|-------------|---------|----------|
| `MODEL` | Foundry Local उपनाम या Azure डिप्लॉयमेंट नाम | `qwen3-0.6b` | नहीं |
| `AZURE_OPENAI_ENDPOINT` | Azure OpenAI संसाधन का एंडपॉइंट, इसके बिना `/openai/v1/` | - | Azure के लिए |
| `AZURE_OPENAI_API_KEY` | Azure OpenAI API कुंजी | - | Azure के लिए |

## समस्या निवारण

### आम समस्याएँ

1. **SDK इंपोर्ट त्रुटि:** पिन की गई Module08 आवश्यकताएँ इंस्टॉल करें।

2. **कनेक्शन अस्वीकार किया गया:**
   - पुष्टि करें कि चुना गया कैटलॉग उपनाम उपलब्ध है और स्थानीय रनटाइम इंस्टॉल है।

3. **मॉडल नहीं मिला:**
   - उपलब्ध मॉडल सूचीबद्ध करें: `foundry model ls`
   - उपनाम जाँचें `manager.catalog.list_models()` और डाउनलोड का पुनः प्रयास करें।

### सत्यापन

```cmd
# The SDK starts the optional HTTP service and discovers its URL.
```

## संदर्भ

- [Foundry Local दस्तावेज़](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [OpenAI Python SDK](https://github.com/openai/openai-python)
- [Foundry Local GitHub](https://github.com/microsoft/Foundry-Local)
- [OpenAI-संगत API संदर्भ](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->