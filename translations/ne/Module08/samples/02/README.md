# नमूना 02: OpenAI SDK एकीकरण

OpenAI Python SDK सँगको उन्नत एकीकरण देखाउँछ। यसले Microsoft Foundry Local र Azure OpenAI दुवैलाई स्ट्रिमिङ प्रतिक्रियाहरू र उचित त्रुटि व्यवस्थापनसहित समर्थन गर्छ।

## अवलोकन

यो नमुनाले यी कुराहरू देखाउँछ:
- Foundry Local र Azure OpenAI बीच सहज रूपमा स्विच गर्ने
- प्रयोगकर्ताको राम्रो अनुभवका लागि स्ट्रिमिङ च्याट पूरा गर्ने सुविधा
- FoundryLocalManager SDK को उचित प्रयोग
- बलियो त्रुटि व्यवस्थापन र वैकल्पिक उपायहरू
- उत्पादनमा प्रयोग गर्न तयार कोडका ढाँचाहरू

Azure क्लाउड मार्गले GA Microsoft Foundry Models v1 API प्रयोग गर्छ।
पथबिनाको resource endpoint सेट गर्नुहोस्; नमुनाले थप्छ `/openai/v1/` र यसको लागि
आवश्यक पर्ने `api-version` सेटिङ आवश्यक पर्दैन।

## पूर्वापेक्षाहरू

- **Foundry Local**: स्थापित (SDK ले छानिएको मोडेल लोड गर्छ र वैकल्पिक HTTP सेवा सुरु गर्न सक्छ)
- **Python**: साझा Module08 आवश्यकताहरू र OpenAI SDK सहित 3.11–3.13
- **Azure OpenAI**: मान्य endpoint र API key (क्लाउडबाट अनुमान गर्नका लागि)

## स्थापना

1. **Python वातावरण तयार गर्नुहोस्:**
   ```cmd
   cd Module08
   py -m venv .venv
   .venv\Scripts\activate
   ```

2. **निर्भरताहरू स्थापना गर्नुहोस्:**
   ```cmd
   pip install -r requirements.txt
   ```

3. **स्थानीय मोडेल छान्नुहोस् (वैकल्पिक):** सेट गर्नुहोस् `MODEL` क्याटलगको उपनाममा; पूर्वनिर्धारित मान `qwen3-0.6b`.

मोडेलले देखिने पाठ नदिँदा वा यसको
आउटपुट सीमा पुगेमा स्ट्रिमिङ उदाहरणले चेतावनी दिन्छ। HTTP सफलताको प्रतिक्रियाले सधैँ उत्तर पूरा भएको जनाउँदैन।
पूर्वनिर्धारित Foundry Local Qwen3 मोडेलका लागि, द्रुत सुरुआतले दस्तावेजीकृत
`/no_think` स्विच थप्छ र छोटो डेमोमा देखिने पाठका लागि पर्याप्त ठाउँ होस् भनेर कम्तीमा 512 आउटपुट टोकन प्रयोग गर्छ
अन्य प्रदायक र मोडेल उपनामहरूले आफ्ना विद्यमान सेटिङहरू कायम राख्छन्।

## प्रयोगका परिदृश्यहरू

### Foundry Local (पूर्वनिर्धारित)

**विकल्प 1: FoundryLocalManager प्रयोग गर्ने (सिफारिस गरिएको)**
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

## कोड संरचना

### क्लाइन्ट फ्याक्ट्री ढाँचा

उपयुक्त क्लाइन्टहरू बनाउन नमुनाले फ्याक्ट्री ढाँचा प्रयोग गर्छ:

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

### स्ट्रिमिङ प्रतिक्रियाहरू

नमुनाले वास्तविक समयमा प्रतिक्रिया सिर्जना गर्न स्ट्रिमिङ देखाउँछ:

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

## वातावरणीय चलहरू

### Foundry Local कन्फिगरेसन

| चल | विवरण | पूर्वनिर्धारित | आवश्यक |
|----------|-------------|---------|----------|
| `MODEL` | Foundry Local उपनाम वा Azure डिप्लोयमेन्ट नाम | `qwen3-0.6b` | होइन |

### Azure OpenAI कन्फिगरेसन

| चल | विवरण | पूर्वनिर्धारित | आवश्यक |
|----------|-------------|---------|----------|
| `AZURE_OPENAI_ENDPOINT` | Azure OpenAI resource endpoint | - | हो |
| `AZURE_OPENAI_API_KEY` | Azure OpenAI API key | - | हो |
| `MODEL` | Azure डिप्लोयमेन्ट नाम | `your-deployment-name` | हो |

## उन्नत सुविधाहरू

### स्वचालित सेवा पत्ता लगाउने सुविधा

नमुनाले वातावरणीय चलहरूका आधारमा उपयुक्त सेवा स्वचालित रूपमा पत्ता लगाउँछ:

1. **Azure मोड**: यदि `AZURE_OPENAI_ENDPOINT` र `AZURE_OPENAI_API_KEY` सेट गरिएका छन् भने
2. **Foundry Local**: Azure प्रमाणहरू कन्फिगर नगरिएको अवस्थामा पूर्वनिर्धारित रूपमा प्रयोग गरिन्छ

### त्रुटि व्यवस्थापन

- समस्या निवारणका लागि स्पष्ट त्रुटि सन्देशहरू
- समस्या निवारणका लागि स्पष्ट त्रुटि सन्देशहरू
- नेटवर्क समस्याहरूका लागि उचित अपवाद व्यवस्थापन
- आवश्यक वातावरणीय चलहरूको प्रमाणीकरण

## कार्यसम्पादनसम्बन्धी विचारहरू

### स्थानीय र क्लाउडबीचका फाइदा–बेफाइदा

**Foundry Local का फाइदाहरू:**
- ✅ API लागत छैन
- ✅ डेटा गोपनीयता (कुनै डेटा उपकरणबाट बाहिर जाँदैन)
- ✅ समर्थित मोडेलहरूमा कम विलम्बता
- ✅ अफलाइन काम गर्छ

**Azure OpenAI का फाइदाहरू:**
- ✅ सबैभन्दा नयाँ ठूला मोडेलहरूमा पहुँच
- ✅ उच्च थ्रुपुट
- ✅ स्थानीय कम्प्युटिङको आवश्यकता छैन
- ✅ इन्टरप्राइज-स्तरको SLA

## समस्या निवारण

### सामान्य समस्याहरू

1. **SDK आयात त्रुटि:**
   ```cmd
   pip install foundry-local-sdk
   ```

2. **Azure प्रमाणीकरण त्रुटिहरू:**
   ```cmd
   # Verify your endpoint format
   echo %AZURE_OPENAI_ENDPOINT%
   # Should be: https://your-resource.openai.azure.com
   ```

3. **मोडेल उपलब्ध छैन:**
   ```cmd
   # For Azure OpenAI
   # Check your deployment name in Azure Portal
   ```

### स्वास्थ्य जाँचहरू

```cmd
# Foundry Local starts its optional HTTP service through the Python SDK.

# Azure OpenAI
curl -H "api-key: %AZURE_OPENAI_API_KEY%" "%AZURE_OPENAI_ENDPOINT%/openai/v1/models"
```

## अर्का चरणहरू

- **नमूना 03**: मोडेल पत्ता लगाउने र बेन्चमार्किङ
- **नमूना 04**: Chainlit RAG अनुप्रयोग निर्माण
- **नमूना 05**: बहु-एजेन्ट समन्वय
- **नमूना 06**: Models-as-tools राउटिङ

## सन्दर्भहरू

- [Azure OpenAI दस्तावेजीकरण](https://learn.microsoft.com/azure/ai-services/openai/)
- [Microsoft Foundry Models v1 API को जीवनचक्र](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [Foundry Local SDK सन्दर्भ](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [OpenAI Python SDK दस्तावेजीकरण](https://github.com/openai/openai-python)
- [स्ट्रिमिङ पूरा गर्ने मार्गदर्शिका](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->