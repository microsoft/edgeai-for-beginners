# API नमुनाका रूपमा Foundry Local

यो नमुनाले क्याटलगका मोडेलहरू लोड गर्न र यसको वैकल्पिक HTTP सेवा सुरु गर्न Foundry Local v2 Python SDK प्रयोग गर्छ, त्यसपछि प्रत्यक्ष HTTP एकीकरणका तरिकाहरू देखाउँछ।

## अवलोकन

Microsoft का आधिकारिक Foundry Local ढाँचाहरूमा आधारित यो नमुनाले निम्न सुविधाहरू प्रदान गर्छ:
- FoundryLocalManager सँग प्रत्यक्ष REST API एकीकरण
- अनुकूलित HTTP क्लाइन्ट कार्यान्वयन
- मोडेल व्यवस्थापन र स्वास्थ्य अनुगमन
- स्ट्रिमिङ र गैर-स्ट्रिमिङ प्रतिक्रियाहरूको व्यवस्थापन
- उत्पादनका लागि तयार त्रुटि व्यवस्थापन र पुनःप्रयास तर्क

## पूर्वापेक्षाहरू

1. **Foundry Local स्थापना**
   ```powershell
   # Install from GitHub releases
   winget install Microsoft.FoundryLocal
   ```

2. **Python निर्भरताहरू**
   ```bash
   pip install foundry-local-sdk==2.5.0 requests aiohttp
   ```
   साझा Module08 आवश्यकताहरूका साथ Python 3.11–3.13 प्रयोग गर्नुहोस्।

## वास्तुकला

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Your App      │───▶│  REST API Client │───▶│  Foundry Local  │
│                 │    │                  │    │   Service       │
│ - Custom Logic  │    │ - HTTP Requests  │    │ - Model Loading │
│ - Business Rules│    │ - Authentication │    │ - Inference     │
│ - Data Pipeline │    │ - Error Handling │    │ - Health Check  │
└─────────────────┘    └──────────────────┘    └─────────────────┘
```

## मुख्य सुविधाहरू

### 1. **प्रत्यक्ष HTTP एकीकरण**
- SDK निर्भरताबिनाका विशुद्ध REST API कलहरू
- अनुकूलित प्रमाणीकरण र हेडरहरू
- अनुरोध/प्रतिक्रिया व्यवस्थापनमा पूर्ण नियन्त्रण

### 2. **मोडेल व्यवस्थापन**
- गतिशील रूपमा मोडेल लोड गर्ने र अनलोड गर्ने
- स्वास्थ्य अनुगमन र स्थिति जाँच
- कार्यसम्पादन मेट्रिक सङ्कलन

### 3. **उत्पादन ढाँचाहरू**
- एक्सपोनेन्शियल ब्याकअफसहित पुनःप्रयास संयन्त्रहरू
- त्रुटि सहनशीलताका लागि सर्किट ब्रेकर
- व्यापक लगिङ र अनुगमन

### 4. **लचिलो प्रतिक्रिया व्यवस्थापन**
- वास्तविक-समयका अनुप्रयोगहरूका लागि स्ट्रिमिङ प्रतिक्रियाहरू
- उच्च थ्रुपुटका परिदृश्यहरूका लागि ब्याच प्रशोधन
- अनुकूलित प्रतिक्रिया पार्सिङ र प्रमाणीकरण

## प्रयोगका उदाहरणहरू

### आधारभूत API एकीकरण
```python
from api_client import CompletionRequest, FoundryAPIClient, ResponseStatus

async with FoundryAPIClient(model_alias="qwen3-0.6b") as client:
    response = await client.complete(
        CompletionRequest(prompt="Explain quantum computing", max_tokens=500)
    )
    if response.status != ResponseStatus.SUCCESS:
        raise RuntimeError(response.error_message)
    print(response.content)
```

### स्ट्रिमिङ एकीकरण
```python
# Stream responses for real-time applications
async with FoundryAPIClient(model_alias="qwen3-0.6b") as client:
    async for chunk in client.stream_complete(
        CompletionRequest(prompt="Write a story about AI", stream=True)
    ):
        if chunk.status != ResponseStatus.SUCCESS:
            raise RuntimeError(chunk.error_message)
        print(chunk.content, end="", flush=True)
```

### स्वास्थ्य अनुगमन
```python
# Check service health
health = await client.health_check()
print(f"Service Status: {health.status}")
print(f"Active Models: {health.loaded_models}")
print(f"Memory Usage: {health.memory_usage}")
```

## फाइल संरचना

```
07/
├── README.md              # This documentation
├── requirements.txt       # Python dependencies
├── api_client.py         # Core API client implementation
├── health_monitor.py     # Health checking and monitoring
├── examples/
│   ├── basic_usage.py    # Simple API integration example
│   ├── streaming.py      # Streaming response example
│   ├── batch_processing.py # Batch processing example
│   └── production.py     # Production-ready implementation
└── tests/
    ├── test_api_client.py    # Unit tests for API client
    └── test_integration.py   # Integration tests
```

## Microsoft Foundry Local एकीकरण

यो नमुनाले Foundry Local v2.5.0 Python SDK ढाँचा पछ्याउँछ:

1. **SDK एकीकरण**: प्रारम्भ गर्छ `Configuration` र प्रयोग गर्छ `FoundryLocalManager` एकल उदाहरण
2. **REST एन्डपोइन्टहरू**: मा प्रत्यक्ष कलहरू `/v1/chat/completions` र अन्य एन्डपोइन्टहरू
3. **प्रमाणीकरण**: स्थानीय सेवा API कुञ्जीको मान प्रयोग गर्छ `none`
4. **मोडेल व्यवस्थापन**: मोडेल ह्यान्डलमार्फत क्याटलग खोज, डाउनलोड, लोड र अनलोड
5. **त्रुटि व्यवस्थापन**: Microsoft ले सिफारिस गरेका त्रुटि कोड र प्रतिक्रियाहरू

## सुरु गर्ने तरिका

1. **निर्भरताहरू स्थापना गर्नुहोस्**
   ```bash
   pip install -r requirements.txt
   ```

2. **आधारभूत उदाहरण चलाउनुहोस्**
   ```bash
   python examples/basic_usage.py
   ```

3. **स्ट्रिमिङ प्रयोग गरी हेर्नुहोस्**
   ```bash
   python examples/streaming.py
   ```

4. **उत्पादन सेटअप**
   ```bash
   python examples/production.py
   ```

## कन्फिगरेसन

अनुकूलनका लागि वातावरणीय चरहरू:
- `FOUNDRY_MODEL`: प्रयोग गर्नुपर्ने पूर्वनिर्धारित मोडेल (पूर्वनिर्धारित: "qwen3-0.6b")
- `FOUNDRY_TIMEOUT`: अनुरोध समयसीमा, सेकेन्डमा (पूर्वनिर्धारित: 30)
- `FOUNDRY_RETRIES`: पुनःप्रयासको सङ्ख्या (पूर्वनिर्धारित: 3)
- `FOUNDRY_LOG_LEVEL`: लगिङ स्तर (पूर्वनिर्धारित: "INFO")

## उत्तम अभ्यासहरू

1. **जडान व्यवस्थापन**: राम्रो कार्यसम्पादनका लागि HTTP जडानहरू पुनःप्रयोग गर्नुहोस्
2. **त्रुटि व्यवस्थापन**: एक्सपोनेन्शियल ब्याकअफसहित उपयुक्त पुनःप्रयास तर्क लागू गर्नुहोस्
3. **स्रोत अनुगमन**: मोडेलको मेमोरी प्रयोग र कार्यसम्पादनको अनुगमन गर्नुहोस्
4. **सुरक्षा**: स्थानीय सेवाहरूमा समेत उचित प्रमाणीकरण प्रयोग गर्नुहोस्
5. **परीक्षण**: युनिट र एकीकरण दुवै परीक्षण समावेश गर्नुहोस्

## समस्या निवारण

### सामान्य समस्याहरू

**सेवाबाट प्रतिक्रिया आउँदैन**
```bash
# The sample starts the optional service and reads its URL from manager.urls.
```

**मोडेल लोड गर्ने समस्या**
```bash
# Inspect aliases with manager.catalog.list_models(); the sample downloads the selected alias.
```

**जडान त्रुटिहरू**
- चयन गरिएको मोडेल उपनाम SDK क्याटलगमा छ कि छैन जाँच गर्नुहोस्
- फायरवाल सेटिङहरू जाँच गर्नुहोस्
- प्रमाणीकरण हेडरहरू सही छन् भनी सुनिश्चित गर्नुहोस्

## कार्यसम्पादन अनुकूलन

1. **जडान पूलिङ**: धेरै अनुरोधहरूका लागि सत्र वस्तुहरू प्रयोग गर्नुहोस्
2. **एसिन्क्रोनस कार्यहरू**: समवर्ती अनुरोधहरूका लागि asyncio को उपयोग गर्नुहोस्
3. **क्यासिङ**: उपयुक्त ठाउँमा मोडेलका प्रतिक्रियाहरू क्यास गर्नुहोस्
4. **अनुगमन**: प्रतिक्रिया समयको अनुगमन गरी समयसीमा समायोजन गर्नुहोस्

## सिकाइका नतिजाहरू

यो नमुना पूरा गरेपछि, तपाईंले निम्न कुरा बुझ्नुहुनेछ:
- Foundry Local सँग प्रत्यक्ष REST API एकीकरण
- अनुकूलित HTTP क्लाइन्ट कार्यान्वयनका ढाँचाहरू
- उत्पादनका लागि तयार त्रुटि व्यवस्थापन र अनुगमन
- Microsoft Foundry Local सेवा वास्तुकला
- स्थानीय AI सेवाहरूका लागि कार्यसम्पादन अनुकूलन प्रविधिहरू

## अर्का चरणहरू

- नमुना 08: Windows 11 च्याट अनुप्रयोग अन्वेषण गर्नुहोस्
- नमुना 09: बहु-एजेन्ट संयोजन प्रयास गर्नुहोस्
- नमुना 10: Foundry Local लाई उपकरणका रूपमा एकीकरण गर्न सिक्नुहोस्

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->