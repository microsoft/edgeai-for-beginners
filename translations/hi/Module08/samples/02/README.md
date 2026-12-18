# नमूना 02: OpenAI SDK एकीकरण

OpenAI Python SDK के साथ उन्नत एकीकरण दिखाता है, जो स्ट्रीमिंग प्रतिक्रियाओं और उचित त्रुटि प्रबंधन के साथ Microsoft Foundry Local और Azure OpenAI—दोनों का समर्थन करता है।

## अवलोकन

यह नमूना इन चीज़ों का प्रदर्शन करता है:
- Foundry Local और Azure OpenAI के बीच सहज रूप से स्विच करना
- बेहतर उपयोगकर्ता अनुभव के लिए स्ट्रीमिंग चैट पूर्णताएँ
- FoundryLocalManager SDK का उचित उपयोग
- मज़बूत त्रुटि प्रबंधन और फ़ॉलबैक तंत्र
- प्रोडक्शन के लिए तैयार कोड पैटर्न

Azure क्लाउड पथ GA Microsoft Foundry Models v1 API का उपयोग करता है। सेट करें
रिसोर्स एंडपॉइंट को बिना किसी पथ के; नमूना इसमें जोड़ता है `/openai/v1/` और यह
की आवश्यकता नहीं है `api-version` सेटिंग।

## पूर्वापेक्षाएँ

- **Foundry Local**: इंस्टॉल किया हुआ (SDK चुने गए मॉडल को लोड करता है और वैकल्पिक HTTP सेवा शुरू कर सकता है)
- **Python**: साझा Module08 आवश्यकताओं और OpenAI SDK के साथ 3.11–3.13
- **Azure OpenAI**: मान्य एंडपॉइंट और API कुंजी (क्लाउड इन्फ़रेंसिंग के लिए)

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

3. **स्थानीय मॉडल चुनें (वैकल्पिक):** सेट करें `MODEL` कैटलॉग एलियास पर; डिफ़ॉल्ट है `qwen3-0.6b`.

स्ट्रीमिंग उदाहरण तब चेतावनी देता है, जब मॉडल कोई दिखाई देने वाला पाठ नहीं लौटाता या अपनी
आउटपुट सीमा तक पहुँचता है। HTTP सफलता प्रतिक्रिया का हमेशा यह अर्थ नहीं होता कि उत्तर पूरा है।
डिफ़ॉल्ट Foundry Local Qwen3 मॉडल के साथ, क्विकस्टार्ट दस्तावेज़ में बताए गए
`/no_think` स्विच को जोड़ता है और कम-से-कम 512 आउटपुट टोकन का उपयोग करता है, ताकि छोटे डेमो में पर्याप्त जगह हो
दिखाई देने वाले पाठ के लिए। अन्य प्रदाता और मॉडल एलियास अपनी मौजूदा सेटिंग बनाए रखते हैं।

## उपयोग परिदृश्य

### Foundry Local (डिफ़ॉल्ट)

**विकल्प 1: FoundryLocalManager का उपयोग (अनुशंसित)**
```cmd
# Automatic service discovery and model management
set MODEL=qwen3-0.6b
python samples\02\sdk_quickstart.py
```

### Azure OpenAI

```cmd
# Azure OpenAI configuration
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\02\sdk_quickstart.py
```

## कोड आर्किटेक्चर

### क्लाइंट फ़ैक्टरी पैटर्न

नमूना उपयुक्त क्लाइंट बनाने के लिए फ़ैक्टरी पैटर्न का उपयोग करता है:

```python
def create_foundry_client():
    """Load a local model and create its OpenAI-compatible client."""
    alias = os.environ.get("MODEL", "qwen3-0.6b")
    FoundryLocalManager.initialize(Configuration(app_name="edgeai-sample-02"))
    manager = FoundryLocalManager.instance
    model = manager.catalog.get_model(alias)
    model.download()
    model.load()
    manager.start_web_service()
    client = OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="none")
    return client, model.id, manager, model

# After local use: client.close(); manager.stop_web_service(); model.unload(); manager.close()

def create_azure_client():
    """Create Azure OpenAI client."""
    client = OpenAI(
        base_url=f"{endpoint.rstrip('/')}/openai/v1/",
        api_key=api_key
    )
    return client, model
```

### स्ट्रीमिंग प्रतिक्रियाएँ

नमूना रीयल-टाइम प्रतिक्रिया जनरेट करने के लिए स्ट्रीमिंग का प्रदर्शन करता है:

```python
stream = client.chat.completions.create(
    model=model,
    messages=[{"role": "user", "content": prompt}],
    stream=True
)

for chunk in stream:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
```

## परिवेश चर

### Foundry Local कॉन्फ़िगरेशन

| चर | विवरण | डिफ़ॉल्ट | आवश्यक |
|----------|-------------|---------|----------|
| `MODEL` | Foundry Local एलियास या Azure डिप्लॉयमेंट नाम | `qwen3-0.6b` | नहीं |

### Azure OpenAI कॉन्फ़िगरेशन

| चर | विवरण | डिफ़ॉल्ट | आवश्यक |
|----------|-------------|---------|----------|
| `AZURE_OPENAI_ENDPOINT` | Azure OpenAI रिसोर्स एंडपॉइंट | - | हाँ |
| `AZURE_OPENAI_API_KEY` | Azure OpenAI API कुंजी | - | हाँ |
| `MODEL` | Azure डिप्लॉयमेंट नाम | `your-deployment-name` | हाँ |

## उन्नत सुविधाएँ

### स्वचालित सेवा खोज

नमूना परिवेश चरों के आधार पर उपयुक्त सेवा का अपने-आप पता लगाता है:

1. **Azure मोड**: यदि `AZURE_OPENAI_ENDPOINT` और `AZURE_OPENAI_API_KEY` सेट हैं
2. **Foundry Local**: Azure क्रेडेंशियल कॉन्फ़िगर न होने पर डिफ़ॉल्ट रूप से उपयोग किया जाता है

### त्रुटि प्रबंधन

- समस्या निवारण के लिए स्पष्ट त्रुटि संदेश
- समस्या निवारण के लिए स्पष्ट त्रुटि संदेश
- नेटवर्क समस्याओं के लिए उचित अपवाद प्रबंधन
- आवश्यक परिवेश चरों का सत्यापन

## प्रदर्शन संबंधी विचार

### स्थानीय बनाम क्लाउड के फ़ायदे-नुकसान

**Foundry Local के लाभ:**
- ✅ कोई API लागत नहीं
- ✅ डेटा गोपनीयता (कोई डेटा डिवाइस से बाहर नहीं जाता)
- ✅ समर्थित मॉडलों के लिए कम विलंबता
- ✅ ऑफ़लाइन काम करता है

**Azure OpenAI के लाभ:**
- ✅ नवीनतम बड़े मॉडलों तक पहुँच
- ✅ अधिक थ्रूपुट
- ✅ स्थानीय कंप्यूट की आवश्यकता नहीं
- ✅ एंटरप्राइज़-स्तर का SLA

## समस्या निवारण

### आम समस्याएँ

1. **SDK आयात त्रुटि:**
   ```cmd
   pip install foundry-local-sdk
   ```

2. **Azure प्रमाणीकरण त्रुटियाँ:**
   ```cmd
   # Verify your endpoint format
   echo %AZURE_OPENAI_ENDPOINT%
   # Should be: https://your-resource.openai.azure.com
   ```

3. **मॉडल उपलब्ध नहीं है:**
   ```cmd
   # For Azure OpenAI
   # Check your deployment name in Azure Portal
   ```

### हेल्थ चेक

```cmd
# Foundry Local starts its optional HTTP service through the Python SDK.

# Azure OpenAI
curl -H "api-key: %AZURE_OPENAI_API_KEY%" "%AZURE_OPENAI_ENDPOINT%/openai/v1/models"
```

## अगले चरण

- **नमूना 03**: मॉडल खोज और बेंचमार्किंग
- **नमूना 04**: Chainlit RAG एप्लिकेशन बनाना
- **नमूना 05**: मल्टी-एजेंट ऑर्केस्ट्रेशन
- **नमूना 06**: मॉडल-एज़-टूल्स रूटिंग

## संदर्भ

- [Azure OpenAI दस्तावेज़](https://learn.microsoft.com/azure/ai-services/openai/)
- [Microsoft Foundry Models v1 API का जीवनचक्र](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [Foundry Local SDK संदर्भ](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [OpenAI Python SDK दस्तावेज़](https://github.com/openai/openai-python)
- [स्ट्रीमिंग पूर्णता मार्गदर्शिका](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->