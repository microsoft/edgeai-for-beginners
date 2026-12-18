# नमूना ०१: OpenAI SDK मार्फत द्रुत च्याट

यो साधारण च्याट उदाहरणले स्थानीय AI अनुमानका लागि Microsoft Foundry Local सँग OpenAI SDK कसरी प्रयोग गर्ने भनेर देखाउँछ।

## अवलोकन

यो नमूनाले निम्न कार्यहरू गर्ने तरिका देखाउँछ:
- Foundry Local सँग OpenAI Python SDK प्रयोग गर्ने
- Azure OpenAI र स्थानीय Foundry कन्फिगरेसन दुवै सम्हाल्ने
- उचित त्रुटि व्यवस्थापन र वैकल्पिक रणनीतिहरू लागू गर्ने
- सेवा व्यवस्थापनका लागि FoundryLocalManager प्रयोग गर्ने

## पूर्वापेक्षाहरू

- **Foundry Local**: स्थापना गरिएको र PATH मा उपलब्ध
- **Python**: 3.11–3.13 (साझा Module08 आवश्यकताहरू)
- **मोडेल**: Foundry Local मा उपलब्ध मोडेल उपनाम (default: `qwen3-0.6b`)

## स्थापना

1. **Python वातावरण सेटअप गर्ने:**
   ```cmd
   cd Module08
   py -m venv .venv
   .venv\Scripts\activate
   ```

2. **निर्भरताहरू स्थापना गर्ने:**
   ```cmd
   pip install -r requirements.txt
   ```

3. **मोडेल छान्ने (वैकल्पिक):** सेट गर्नुहोस् `MODEL` Foundry Local क्याटलगको उपनाममा। SDK ले यसलाई डाउनलोड गरेर लोड गर्छ।

## प्रयोग

### Foundry Local (पूर्वनिर्धारित)

```cmd
# Using FoundryLocalManager (recommended)
python samples\01\chat_quickstart.py "Explain what Foundry Local is"

# Select another catalog alias
set MODEL=qwen2.5-0.5b
python samples\01\chat_quickstart.py "Write a welcome message"
```

### Azure OpenAI

क्लाउड मार्गले सामान्य रूपमा उपलब्ध Microsoft Foundry Models v1 API प्रयोग गर्छ, जुन यहाँ उपलब्ध छ
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; मिति तोकिएको API-version सेटिङ आवश्यक पर्दैन।

```cmd
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\01\chat_quickstart.py "Hello from Azure OpenAI"
```

## कोडका विशेषताहरू

### FoundryLocalManager एकीकरण

उचित सेवा व्यवस्थापनका लागि यो नमूनाले आधिकारिक Foundry Local SDK प्रयोग गर्छ:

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

### त्रुटि व्यवस्थापन

यो नमूनाले मोडेल लोड गर्ने र अनुरोधसम्बन्धी त्रुटिहरू देखाउँछ। Azure OpenAI को endpoint र key कन्फिगर गरिएको अवस्थामा उपलब्ध रहन्छ।

## वातावरणीय चरहरू

| चर | विवरण | पूर्वनिर्धारित | आवश्यक |
|----------|-------------|---------|----------|
| `MODEL` | Foundry Local उपनाम वा Azure deployment नाम | `qwen3-0.6b` | होइन |
| `AZURE_OPENAI_ENDPOINT` | Azure OpenAI स्रोत endpoint, यो बिना `/openai/v1/` | - | Azure का लागि |
| `AZURE_OPENAI_API_KEY` | Azure OpenAI API key | - | Azure का लागि |

## समस्या निवारण

### सामान्य समस्याहरू

1. **SDK आयात त्रुटि:** निर्धारित Module08 आवश्यकताहरू स्थापना गर्नुहोस्।

2. **जडान अस्वीकार गरियो:**
   - चयन गरिएको क्याटलग उपनाम उपलब्ध छ र स्थानीय रनटाइम स्थापना गरिएको छ भनी पुष्टि गर्नुहोस्।

3. **मोडेल फेला परेन:**
   - उपलब्ध मोडेलहरूको सूची हेर्नुहोस्: `foundry model ls`
   - यससँग उपनाम जाँच गर्नुहोस् `manager.catalog.list_models()` र डाउनलोड पुनः प्रयास गर्नुहोस्।

### प्रमाणीकरण

```cmd
# The SDK starts the optional HTTP service and discovers its URL.
```

## सन्दर्भहरू

- [Foundry Local दस्तावेज](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [OpenAI Python SDK](https://github.com/openai/openai-python)
- [Foundry Local GitHub](https://github.com/microsoft/Foundry-Local)
- [OpenAI-compatible API सन्दर्भ](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->