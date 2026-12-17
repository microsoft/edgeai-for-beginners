# नमुना 02: OpenAI SDK एकत्रीकरण

OpenAI Python SDK सह प्रगत एकत्रीकरण दाखवते. यात Microsoft Foundry Local आणि Azure OpenAI या दोन्हींचे समर्थन, स्ट्रीमिंग प्रतिसाद आणि योग्य त्रुटी हाताळणी समाविष्ट आहे.

## आढावा

या नमुन्यात पुढील गोष्टी दाखवल्या आहेत:
- Foundry Local आणि Azure OpenAI यांमध्ये सहजपणे स्विच करणे
- वापरकर्ता अनुभव अधिक चांगला होण्यासाठी स्ट्रीमिंग चॅट पूर्णता
- FoundryLocalManager SDK चा योग्य वापर
- मजबूत त्रुटी हाताळणी आणि पर्यायी उपाययोजना
- उत्पादनासाठी सज्ज कोड पद्धती

Azure क्लाउड मार्ग GA Microsoft Foundry Models v1 API वापरतो. हे सेट करा
पाथ नसलेला संसाधन एंडपॉइंट; नमुना पुढे जोडतो `/openai/v1/` आणि जोडत नाही
याची आवश्यकता `api-version` सेटिंग.

## पूर्वतयारी

- **Foundry Local**: स्थापित केलेले (SDK निवडलेले मॉडेल लोड करते आणि पर्यायी HTTP सेवा सुरू करू शकते)
- **Python**: सामायिक Module08 आवश्यकता आणि OpenAI SDK सह 3.11–3.13
- **Azure OpenAI**: वैध एंडपॉइंट आणि API की (क्लाउड इन्फरन्ससाठी)

## इंस्टॉलेशन

1. **Python वातावरण सेट करा:**
   ```cmd
   cd Module08
   py -m venv .venv
   .venv\Scripts\activate
   ```

2. **अवलंबित्वे इंस्टॉल करा:**
   ```cmd
   pip install -r requirements.txt
   ```

3. **स्थानिक मॉडेल निवडा (पर्यायी):** सेट करा `MODEL` कॅटलॉग उपनामावर; डीफॉल्ट आहे `qwen3-0.6b`.

मॉडेलकडून दिसणारा मजकूर परत न आल्यास किंवा त्याची
आउटपुट मर्यादा गाठल्यास स्ट्रीमिंग उदाहरण सूचना देते. HTTP यशस्वी प्रतिसाद मिळाला म्हणजे उत्तर नेहमीच पूर्ण झाले असे नाही.
डीफॉल्ट Foundry Local Qwen3 मॉडेलसह, क्विकस्टार्ट दस्तऐवजीकरण केलेला
`/no_think` स्विच जोडते आणि किमान 512 आउटपुट टोकन्स वापरते, ज्यामुळे छोट्या डेमोसाठी पुरेशी जागा मिळते
दिसणाऱ्या मजकुरासाठी. इतर प्रदाते आणि मॉडेल उपनामांमध्ये त्यांच्या विद्यमान सेटिंग्ज कायम राहतात.

## वापर परिस्थिती

### Foundry Local (डीफॉल्ट)

**पर्याय 1: FoundryLocalManager वापरणे (शिफारस केलेले)**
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

### क्लायंट फॅक्टरी पॅटर्न

योग्य क्लायंट तयार करण्यासाठी हा नमुना फॅक्टरी पॅटर्न वापरतो:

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

### स्ट्रीमिंग प्रतिसाद

रिअल-टाइम प्रतिसाद निर्मितीसाठी हा नमुना स्ट्रीमिंग दाखवतो:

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

## पर्यावरणीय चल

### Foundry Local कॉन्फिगरेशन

| चल | वर्णन | डीफॉल्ट | आवश्यक |
|----------|-------------|---------|----------|
| `MODEL` | Foundry Local उपनाम किंवा Azure डिप्लॉयमेंटचे नाव | `qwen3-0.6b` | नाही |

### Azure OpenAI कॉन्फिगरेशन

| चल | वर्णन | डीफॉल्ट | आवश्यक |
|----------|-------------|---------|----------|
| `AZURE_OPENAI_ENDPOINT` | Azure OpenAI संसाधन एंडपॉइंट | - | होय |
| `AZURE_OPENAI_API_KEY` | Azure OpenAI API की | - | होय |
| `MODEL` | Azure डिप्लॉयमेंटचे नाव | `your-deployment-name` | होय |

## प्रगत वैशिष्ट्ये

### स्वयंचलित सेवा शोध

पर्यावरणीय चलांच्या आधारे हा नमुना योग्य सेवा आपोआप ओळखतो:

1. **Azure मोड**: जर `AZURE_OPENAI_ENDPOINT` आणि `AZURE_OPENAI_API_KEY` सेट केले असतील
2. **Foundry Local**: Azure क्रेडेन्शियल्स कॉन्फिगर केलेले नसल्यास डीफॉल्टनुसार वापरले जाते

### त्रुटी हाताळणी

- समस्यानिवारणासाठी स्पष्ट त्रुटी संदेश
- समस्यानिवारणासाठी स्पष्ट त्रुटी संदेश
- नेटवर्क समस्यांसाठी योग्य अपवाद हाताळणी
- आवश्यक पर्यावरणीय चलांचे प्रमाणीकरण

## कार्यक्षमता विचार

### स्थानिक विरुद्ध क्लाउड पर्यायांचे फायदे-तोटे

**Foundry Local चे फायदे:**
- ✅ API खर्च नाही
- ✅ डेटाची गोपनीयता (कोणताही डेटा डिव्हाइसच्या बाहेर जात नाही)
- ✅ समर्थित मॉडेल्ससाठी कमी विलंब
- ✅ ऑफलाइन कार्य करते

**Azure OpenAI चे फायदे:**
- ✅ नवीनतम मोठ्या मॉडेल्सचा वापर
- ✅ अधिक थ्रूपुट
- ✅ स्थानिक संगणकीय संसाधनांची आवश्यकता नाही
- ✅ एंटरप्राइझ-स्तरीय SLA

## समस्यानिवारण

### सामान्य समस्या

1. **SDK इम्पोर्ट त्रुटी:**
   ```cmd
   pip install foundry-local-sdk
   ```

2. **Azure प्रमाणीकरण त्रुटी:**
   ```cmd
   # Verify your endpoint format
   echo %AZURE_OPENAI_ENDPOINT%
   # Should be: https://your-resource.openai.azure.com
   ```

3. **मॉडेल उपलब्ध नाही:**
   ```cmd
   # For Azure OpenAI
   # Check your deployment name in Azure Portal
   ```

### हेल्थ चेक्स

```cmd
# Foundry Local starts its optional HTTP service through the Python SDK.

# Azure OpenAI
curl -H "api-key: %AZURE_OPENAI_API_KEY%" "%AZURE_OPENAI_ENDPOINT%/openai/v1/models"
```

## पुढील पायऱ्या

- **नमुना 03**: मॉडेल शोध आणि बेंचमार्किंग
- **नमुना 04**: Chainlit RAG अनुप्रयोग तयार करणे
- **नमुना 05**: बहु-एजंट ऑर्केस्ट्रेशन
- **नमुना 06**: मॉडेल्स-ॲज-टूल्स राउटिंग

## संदर्भ

- [Azure OpenAI दस्तऐवजीकरण](https://learn.microsoft.com/azure/ai-services/openai/)
- [Microsoft Foundry Models v1 API जीवनचक्र](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [Foundry Local SDK संदर्भ](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [OpenAI Python SDK दस्तऐवजीकरण](https://github.com/openai/openai-python)
- [स्ट्रीमिंग पूर्णता मार्गदर्शक](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->