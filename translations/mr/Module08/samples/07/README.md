# API नमुना म्हणून Foundry Local

हा नमुना Foundry Local v2 Python SDK वापरून कॅटलॉगमधील मॉडेल लोड करतो आणि त्याची पर्यायी HTTP सेवा सुरू करतो; त्यानंतर थेट HTTP एकत्रीकरणाच्या पद्धती दाखवतो.

## आढावा

Microsoft च्या अधिकृत Foundry Local पद्धतींवर आधारित, हा नमुना पुढील गोष्टी उपलब्ध करून देतो:
- FoundryLocalManager सह थेट REST API एकत्रीकरण
- सानुकूल HTTP क्लायंटची अंमलबजावणी
- मॉडेल व्यवस्थापन आणि आरोग्य निरीक्षण
- स्ट्रीमिंग आणि नॉन-स्ट्रीमिंग प्रतिसाद हाताळणी
- उत्पादनासाठी सज्ज त्रुटी हाताळणी आणि पुनर्प्रयत्न तर्कशास्त्र

## पूर्वतयारी

1. **Foundry Local ची स्थापना**
   ```powershell
   # Install from GitHub releases
   winget install Microsoft.FoundryLocal
   ```

2. **Python अवलंबने**
   ```bash
   pip install foundry-local-sdk==2.5.0 requests aiohttp
   ```
   सामायिक Module08 requirements सह Python 3.11–3.13 वापरा.

## आर्किटेक्चर

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Your App      │───▶│  REST API Client │───▶│  Foundry Local  │
│                 │    │                  │    │   Service       │
│ - Custom Logic  │    │ - HTTP Requests  │    │ - Model Loading │
│ - Business Rules│    │ - Authentication │    │ - Inference     │
│ - Data Pipeline │    │ - Error Handling │    │ - Health Check  │
└─────────────────┘    └──────────────────┘    └─────────────────┘
```

## मुख्य वैशिष्ट्ये

### 1. **थेट HTTP एकत्रीकरण**
- SDK अवलंबनांशिवाय थेट REST API कॉल
- सानुकूल प्रमाणीकरण आणि हेडर्स
- विनंतीवर पूर्ण नियंत्रण/आणि प्रतिसाद हाताळणी

### 2. **मॉडेल व्यवस्थापन**
- मॉडेल डायनॅमिकरीत्या लोड आणि अनलोड करणे
- आरोग्य निरीक्षण आणि स्थिती तपासणी
- कार्यक्षमता मेट्रिक्सचे संकलन

### 3. **उत्पादन पद्धती**
- एक्स्पोनेंशियल बॅकऑफसह पुनर्प्रयत्न यंत्रणा
- दोष-सहनशीलतेसाठी सर्किट ब्रेकर
- व्यापक लॉगिंग आणि निरीक्षण

### 4. **लवचिक प्रतिसाद हाताळणी**
- रिअल-टाइम अनुप्रयोगांसाठी स्ट्रीमिंग प्रतिसाद
- उच्च थ्रूपुटच्या परिस्थितींसाठी बॅच प्रक्रिया
- सानुकूल प्रतिसाद पार्सिंग आणि प्रमाणीकरण

## वापराची उदाहरणे

### मूलभूत API एकत्रीकरण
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

### स्ट्रीमिंग एकत्रीकरण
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

### आरोग्य निरीक्षण
```python
# Check service health
health = await client.health_check()
print(f"Service Status: {health.status}")
print(f"Active Models: {health.loaded_models}")
print(f"Memory Usage: {health.memory_usage}")
```

## फाइल रचना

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

## Microsoft Foundry Local एकत्रीकरण

हा नमुना Foundry Local v2.5.0 Python SDK पद्धतीनुसार आहे:

1. **SDK एकत्रीकरण**: आरंभ करते `Configuration` आणि वापरते `FoundryLocalManager` सिंगलटन
2. **REST एंडपॉइंट्स**: थेट कॉल `/v1/chat/completions` आणि इतर एंडपॉइंट्सना
3. **प्रमाणीकरण**: स्थानिक सेवा API की मूल्य वापरते `none`
4. **मॉडेल व्यवस्थापन**: मॉडेल हँडल्सद्वारे कॅटलॉग शोध, डाउनलोड, लोड आणि अनलोड
5. **त्रुटी हाताळणी**: Microsoft ने शिफारस केलेले त्रुटी कोड आणि प्रतिसाद

## सुरुवात करा

1. **अवलंबने स्थापित करा**
   ```bash
   pip install -r requirements.txt
   ```

2. **मूलभूत उदाहरण चालवा**
   ```bash
   python examples/basic_usage.py
   ```

3. **स्ट्रीमिंग वापरून पाहा**
   ```bash
   python examples/streaming.py
   ```

4. **उत्पादन सेटअप**
   ```bash
   python examples/production.py
   ```

## कॉन्फिगरेशन

सानुकूलनासाठी पर्यावरण चल:
- `FOUNDRY_MODEL`: वापरायचे डीफॉल्ट मॉडेल (डीफॉल्ट: "qwen3-0.6b")
- `FOUNDRY_TIMEOUT`: विनंतीची वेळमर्यादा, सेकंदांत (डीफॉल्ट: 30)
- `FOUNDRY_RETRIES`: पुनर्प्रयत्नांच्या प्रयत्नांची संख्या (डीफॉल्ट: 3)
- `FOUNDRY_LOG_LEVEL`: लॉगिंग स्तर (डीफॉल्ट: "INFO")

## सर्वोत्तम पद्धती

1. **कनेक्शन व्यवस्थापन**: अधिक चांगल्या कार्यक्षमतेसाठी HTTP कनेक्शन्सचा पुनर्वापर करा
2. **त्रुटी हाताळणी**: एक्स्पोनेंशियल बॅकऑफसह योग्य पुनर्प्रयत्न तर्कशास्त्र लागू करा
3. **संसाधन निरीक्षण**: मॉडेलचा मेमरी वापर आणि कार्यक्षमता यांचा मागोवा घ्या
4. **सुरक्षा**: स्थानिक सेवांसाठीही योग्य प्रमाणीकरण वापरा
5. **चाचणी**: युनिट आणि एकत्रीकरण चाचण्या दोन्ही समाविष्ट करा

## समस्यानिवारण

### सामान्य समस्या

**सेवा प्रतिसाद देत नाही**
```bash
# The sample starts the optional service and reads its URL from manager.urls.
```

**मॉडेल लोड करण्यात समस्या**
```bash
# Inspect aliases with manager.catalog.list_models(); the sample downloads the selected alias.
```

**कनेक्शन त्रुटी**
- निवडलेल्या मॉडेलचे उपनाव SDK कॅटलॉगमध्ये अस्तित्वात आहे याची खात्री करा
- फायरवॉल सेटिंग्ज तपासा
- योग्य प्रमाणीकरण हेडर्स असल्याची खात्री करा

## कार्यक्षमता ऑप्टिमायझेशन

1. **कनेक्शन पूलिंग**: अनेक विनंत्यांसाठी session objects वापरा
2. **असिंक्रोनस ऑपरेशन्स**: समांतर विनंत्यांसाठी asyncio चा उपयोग करा
3. **कॅशिंग**: योग्य ठिकाणी मॉडेल प्रतिसाद कॅश करा
4. **निरीक्षण**: प्रतिसाद वेळेचा मागोवा घ्या आणि वेळमर्यादा समायोजित करा

## शिकण्याचे निष्कर्ष

हा नमुना पूर्ण केल्यानंतर, तुम्हाला पुढील गोष्टी समजतील:
- Foundry Local सह थेट REST API एकत्रीकरण
- सानुकूल HTTP क्लायंट अंमलबजावणीच्या पद्धती
- उत्पादनासाठी सज्ज त्रुटी हाताळणी आणि निरीक्षण
- Microsoft Foundry Local सेवा आर्किटेक्चर
- स्थानिक AI सेवांसाठी कार्यक्षमता ऑप्टिमायझेशन तंत्रे

## पुढील पायऱ्या

- नमुना 08 पाहा: Windows 11 चॅट अनुप्रयोग
- नमुना 09 वापरून पाहा: मल्टी-एजंट ऑर्केस्ट्रेशन
- नमुना 10 शिका: Foundry Local चे Tools एकत्रीकरण

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->