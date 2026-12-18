# API नमूने के रूप में Foundry Local

यह नमूना Foundry Local v2 Python SDK का उपयोग करके कैटलॉग मॉडल लोड करता है और इसकी वैकल्पिक HTTP सेवा शुरू करता है, फिर सीधे HTTP एकीकरण के तरीके दिखाता है।

## अवलोकन

Microsoft के आधिकारिक Foundry Local तरीकों पर आधारित, यह नमूना प्रदान करता है:
- FoundryLocalManager के साथ सीधा REST API एकीकरण
- कस्टम HTTP क्लाइंट कार्यान्वयन
- मॉडल प्रबंधन और स्वास्थ्य निगरानी
- स्ट्रीमिंग और गैर-स्ट्रीमिंग प्रतिक्रियाओं का प्रबंधन
- उत्पादन के लिए तैयार त्रुटि प्रबंधन और पुनः प्रयास तर्क

## आवश्यकताएँ

1. **Foundry Local की स्थापना**
   ```powershell
   # Install from GitHub releases
   winget install Microsoft.FoundryLocal
   ```

2. **Python निर्भरताएँ**
   ```bash
   pip install foundry-local-sdk==2.5.0 requests aiohttp
   ```
   साझा Module08 आवश्यकताओं के साथ Python 3.11–3.13 का उपयोग करें।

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

## मुख्य विशेषताएँ

### 1. **सीधा HTTP एकीकरण**
- SDK निर्भरताओं के बिना सीधे REST API कॉल
- कस्टम प्रमाणीकरण और हेडर
- अनुरोध पर पूरा नियंत्रण/प्रतिक्रिया प्रबंधन

### 2. **मॉडल प्रबंधन**
- गतिशील रूप से मॉडल लोड और अनलोड करना
- स्वास्थ्य निगरानी और स्थिति जाँच
- प्रदर्शन मेट्रिक्स संग्रह

### 3. **उत्पादन संबंधी पैटर्न**
- एक्सपोनेंशियल बैकऑफ़ के साथ पुनः प्रयास तंत्र
- दोष सहनशीलता के लिए सर्किट ब्रेकर
- व्यापक लॉगिंग और निगरानी

### 4. **लचीला प्रतिक्रिया प्रबंधन**
- वास्तविक समय वाले अनुप्रयोगों के लिए स्ट्रीमिंग प्रतिक्रियाएँ
- उच्च थ्रूपुट वाले परिदृश्यों के लिए बैच प्रोसेसिंग
- कस्टम प्रतिक्रिया पार्सिंग और सत्यापन

## उपयोग के उदाहरण

### बुनियादी API एकीकरण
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

### स्ट्रीमिंग एकीकरण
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

### स्वास्थ्य निगरानी
```python
# Check service health
health = await client.health_check()
print(f"Service Status: {health.status}")
print(f"Active Models: {health.loaded_models}")
print(f"Memory Usage: {health.memory_usage}")
```

## फ़ाइल संरचना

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

यह नमूना Foundry Local v2.5.0 Python SDK पैटर्न का अनुसरण करता है:

1. **SDK एकीकरण**: प्रारंभ करता है `Configuration` और उपयोग करता है `FoundryLocalManager` सिंगलटन
2. **REST एंडपॉइंट**: सीधे कॉल `/v1/chat/completions` और अन्य एंडपॉइंट
3. **प्रमाणीकरण**: स्थानीय सेवा API कुंजी मान का उपयोग करता है `none`
4. **मॉडल प्रबंधन**: मॉडल हैंडल के ज़रिए कैटलॉग में खोज, डाउनलोड, लोड और अनलोड करना
5. **त्रुटि प्रबंधन**: Microsoft द्वारा सुझाए गए त्रुटि कोड और प्रतिक्रियाएँ

## शुरू करें

1. **निर्भरताएँ इंस्टॉल करें**
   ```bash
   pip install -r requirements.txt
   ```

2. **बुनियादी उदाहरण चलाएँ**
   ```bash
   python examples/basic_usage.py
   ```

3. **स्ट्रीमिंग आज़माएँ**
   ```bash
   python examples/streaming.py
   ```

4. **उत्पादन सेटअप**
   ```bash
   python examples/production.py
   ```

## कॉन्फ़िगरेशन

अनुकूलन के लिए परिवेश चर:
- `FOUNDRY_MODEL`: उपयोग करने के लिए डिफ़ॉल्ट मॉडल (डिफ़ॉल्ट: "qwen3-0.6b")
- `FOUNDRY_TIMEOUT`: अनुरोध का टाइमआउट, सेकंड में (डिफ़ॉल्ट: 30)
- `FOUNDRY_RETRIES`: पुनः प्रयास की संख्या (डिफ़ॉल्ट: 3)
- `FOUNDRY_LOG_LEVEL`: लॉगिंग स्तर (डिफ़ॉल्ट: "INFO")

## सर्वोत्तम अभ्यास

1. **कनेक्शन प्रबंधन**: बेहतर प्रदर्शन के लिए HTTP कनेक्शन का पुनः उपयोग करें
2. **त्रुटि प्रबंधन**: एक्सपोनेंशियल बैकऑफ़ के साथ उचित पुनः प्रयास तर्क लागू करें
3. **संसाधन निगरानी**: मॉडल की मेमोरी खपत और प्रदर्शन पर नज़र रखें
4. **सुरक्षा**: स्थानीय सेवाओं के लिए भी उचित प्रमाणीकरण का उपयोग करें
5. **परीक्षण**: यूनिट और एकीकरण, दोनों तरह के परीक्षण शामिल करें

## समस्या निवारण

### आम समस्याएँ

**सेवा प्रतिक्रिया नहीं दे रही**
```bash
# The sample starts the optional service and reads its URL from manager.urls.
```

**मॉडल लोड करने में समस्याएँ**
```bash
# Inspect aliases with manager.catalog.list_models(); the sample downloads the selected alias.
```

**कनेक्शन संबंधी त्रुटियाँ**
- जाँचें कि चुना गया मॉडल उपनाम SDK कैटलॉग में मौजूद है
- फ़ायरवॉल सेटिंग्स जाँचें
- सुनिश्चित करें कि प्रमाणीकरण हेडर सही हैं

## प्रदर्शन अनुकूलन

1. **कनेक्शन पूलिंग**: एकाधिक अनुरोधों के लिए सेशन ऑब्जेक्ट का उपयोग करें
2. **एसिंक्रोनस ऑपरेशन**: समवर्ती अनुरोधों के लिए asyncio का लाभ उठाएँ
3. **कैशिंग**: जहाँ उचित हो, मॉडल प्रतिक्रियाओं को कैश करें
4. **निगरानी**: प्रतिक्रिया समय पर नज़र रखें और टाइमआउट समायोजित करें

## सीखने के परिणाम

इस नमूने को पूरा करने के बाद, आप समझ पाएँगे:
- Foundry Local के साथ सीधा REST API एकीकरण
- कस्टम HTTP क्लाइंट कार्यान्वयन पैटर्न
- उत्पादन के लिए तैयार त्रुटि प्रबंधन और निगरानी
- Microsoft Foundry Local सेवा आर्किटेक्चर
- स्थानीय AI सेवाओं के लिए प्रदर्शन अनुकूलन तकनीकें

## अगले चरण

- नमूना 08 देखें: Windows 11 चैट एप्लिकेशन
- नमूना 09 आज़माएँ: मल्टी-एजेंट ऑर्केस्ट्रेशन
- नमूना 10 जानें: टूल एकीकरण के रूप में Foundry Local

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->