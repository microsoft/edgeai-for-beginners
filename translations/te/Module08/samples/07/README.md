# Foundry Local as API Sample

ఈ నమూనా Foundry Local v2 Python SDKను ఉపయోగించి కేటలాగ్ మోడళ్లను లోడ్ చేసి, దాని ఐచ్ఛిక HTTP సేవను ప్రారంభిస్తుంది; ఆపై నేరుగా HTTPతో అనుసంధానించే పద్ధతులను ప్రదర్శిస్తుంది.

## అవలోకనం

Microsoft యొక్క అధికారిక Foundry Local నమూనాల ఆధారంగా, ఈ నమూనా అందిస్తుంది:
- FoundryLocalManager తో ప్రత్యక్ష REST API ఇంటిగ్రేషన్
- కస్టమ్ HTTP క్లయింట్ అమలు
- మోడల్ నిర్వహణ మరియు ఆరోగ్య పర్యవేక్షణ
- స్ట్రీమింగ్ మరియు నాన్-స్ట్రీమింగ్ ప్రతిస్పందన నిర్వహణ
- ఉత్పత్తి-సిద్ధమైన లోప నిర్వహణ మరియు రీట్రై లాజిక్

## ముందస్తు అవసరాలు

1. **Foundry Local ఇన్‌స్టాలేషన్**
   ```powershell
   # Install from GitHub releases
   winget install Microsoft.FoundryLocal
   ```

2. **Python డిపెండెన్సీలు**
   ```bash
   pip install foundry-local-sdk==2.5.0 requests aiohttp
   ```
   భాగస్వామ్య Module08 requirements‌తో Python 3.11–3.13 ఉపయోగించండి.

## నిర్మాణం

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Your App      │───▶│  REST API Client │───▶│  Foundry Local  │
│                 │    │                  │    │   Service       │
│ - Custom Logic  │    │ - HTTP Requests  │    │ - Model Loading │
│ - Business Rules│    │ - Authentication │    │ - Inference     │
│ - Data Pipeline │    │ - Error Handling │    │ - Health Check  │
└─────────────────┘    └──────────────────┘    └─────────────────┘
```

## ముఖ్య లక్షణాలు

### 1. **ప్రత్యక్ష HTTP ఇంటిగ్రేషన్**
- SDK ఆధారపడకుండా శుద్ధ REST API కాల్స్
- కస్టమ్ ప్రామాణీకరణ మరియు హెడ్డర్లు
- అభ్యర్థన/ప్రతిస్పందన నిర్వహణపై పూర్తి నియంత్రణ

### 2. **మోడల్ నిర్వహణ**
- డైనమిక్ మోడల్ లోడింగ్ మరియు అన్‌లోడింగ్
- ఆరోగ్య పర్యవేక్షణ మరియు స్థితి తనిఖీలు
- పనితీరు మెట్రిక్స్ సేకరణ

### 3. **ఉత్పత్తి నమూనాలు**
- ఎక్స్‌పోనెన్షియల్ బ్యాక్‌ఆఫ్‌తో రీట్రై మెకానిజంలు
- లోప సహనానికి సర్క్యూట్ బ్రేకర్
- సమగ్ర లాగింగ్ మరియు పర్యవేక్షణ

### 4. **అనుకూల ప్రతిస్పందన నిర్వహణ**
- రియల్-టైమ్ అప్లికేషన్ల కోసం స్ట్రీమింగ్ ప్రతిస్పందనలు
- అధిక-థ్రూపుట్ పరిస్థితుల కోసం బ్యాచ్ ప్రాసెసింగ్
- కస్టమ్ ప్రతిస్పందన పార్సింగ్ మరియు ధృవీకరణ

## ఉపయోగ ఉదాహరణలు

### ప్రాథమిక API ఇంటిగ్రేషన్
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

### స్ట్రీమింగ్ ఇంటిగ్రేషన్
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

### ఆరోగ్య పర్యవేక్షణ
```python
# సేవా ఆరోగ్యాన్ని తనిఖీ చేయండి
health = await client.health_check()
print(f"Service Status: {health.status}")
print(f"Active Models: {health.loaded_models}")
print(f"Memory Usage: {health.memory_usage}")
```

## ఫైల్ నిర్మాణం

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

## Microsoft Foundry Local ఇంటిగ్రేషన్

ఈ నమూనా Foundry Local v2.5.0 Python SDK విధానాన్ని అనుసరిస్తుంది:

1. **SDK ఇంటిగ్రేషన్**: ప్రారంభిస్తుంది `Configuration` మరియు ఉపయోగిస్తుంది `FoundryLocalManager` సింగిల్‌టన్
2. **REST ఎండ్‌పాయింట్లు**: నేరుగా కాల్స్ `/v1/chat/completions` మరియు ఇతర ఎండ్‌పాయింట్లు
3. **ప్రామాణీకరణ**: స్థానిక సేవ API కీ విలువను ఉపయోగిస్తుంది `none`
4. **మోడల్ నిర్వహణ**: మోడల్ హ్యాండిల్స్ ద్వారా కేటలాగ్ శోధన, డౌన్‌లోడ్, లోడ్ చేయడం మరియు అన్‌లోడ్ చేయడం
5. **లోపాల నిర్వహణ**: Microsoft సిఫార్సు చేసిన ఎర్రర్ కోడ్‌లు మరియు ప్రతిస్పందనలు

## ప్రారంభించడం

1. **ఆధారాలు ఇన్‌స్టాల్ చేయండి**
   ```bash
   pip install -r requirements.txt
   ```

2. **ప్రాథమిక ఉదాహరణ నడపండి**
   ```bash
   python examples/basic_usage.py
   ```

3. **స్ట్రీమింగ్ ప్రయత్నించండి**
   ```bash
   python examples/streaming.py
   ```

4. **ఉత్పత్తి సెటప్**
   ```bash
   python examples/production.py
   ```

## కాన్ఫిగరేషన్

అనుకూలీకరణ కోసం వాతావరణ చరాలు:
- `FOUNDRY_MODEL`: ఉపయోగించాల్సిన డిఫాల్ట్ మోడల్ (default: "qwen3-0.6b")
- `FOUNDRY_TIMEOUT`: సెకన్లలో అభ్యర్థన గడువు (default: 30)
- `FOUNDRY_RETRIES`: మళ్లీ ప్రయత్నించే సార్ల సంఖ్య (default: 3)
- `FOUNDRY_LOG_LEVEL`: లాగింగ్ స్థాయి (default: "INFO")

## ఉత్తమ ఆచారాలు

1. **కనెక్షన్ నిర్వహణ**: మెరుగైన పనితీరు కోసం HTTP కనెక్షన్లను పునర్వినియోగం చేయండి
2. **లోప నిర్వహణ**: ఎక్స్‌పోనెన్షియల్ బ్యాక్‌ఆఫ్‌తో సరైన రీట్రై లాజిక్ అమలు చేయండి
3. **వనరుల పర్యవేక్షణ**: మోడల్ మెమరీ వినియోగం మరియు పనితీరు ట్రాక్ చేయండి
4. **భద్రత**: స్థానిక సేవలకూ సరైన ప్రామాణీకరణ ఉపయోగించండి
5. **పరీక్షలు**: యూనిట్ మరియు ఇంటిగ్రేషన్ పరీక్షలను రెండింటినీ చేర్చండి

## సమస్య పరిష్కారం

### సాధారణ సమస్యలు

**సేవ స్పందించడం లేదు**
```bash
# The sample starts the optional service and reads its URL from manager.urls.
```

**మోడల్ లోడింగ్ సమస్యలు**
```bash
# Inspect aliases with manager.catalog.list_models(); the sample downloads the selected alias.
```

**కనెక్షన్ లోపాలు**
- ఎంచుకున్న మోడల్ అలియాస్ SDK కేటలాగ్‌లో ఉందో లేదో తనిఖీ చేయండి
- ఫైర్‌వాల్ సెట్టింగ్‌లను తనిఖీ చేయండి
- సరైన ప్రామాణీకరణ హెడర్‌లను నిర్ధారించండి

## పనితీరు మెరుగుదల

1. **కనెక్షన్ పూలింగ్**: బహుళ అభ్యర్థనల కోసం సెషన్ ఆబ్జెక్టులను ఉపయోగించండి
2. **అసింక్రోనస్ ఆపరేషన్లు**: సమాంతర అభ్యర్థనల కోసం asyncio ఉపయోగించండి
3. **క్యాషింగ్**: అవసరమైన చోట మోడల్ ప్రతిస్పందనలను క్యాష్ చేయండి
4. **పర్యవేక్షణ**: ప్రతిస్పందన సమయాలను ట్రాక్ చేసి టైమౌట్లను సర్దుబాటు చేయండి

## నేర్చుకునే ఫలితాలు

ఈ నమూనా పూర్తి చేసిన తర్వాత, మీరు అర్థం చేసుకుంటారు:
- Foundry Local తో ప్రత్యక్ష REST API ఇంటిగ్రేషన్
- కస్టమ్ HTTP క్లయింట్ అమలు నమూనాలు
- ఉత్పత్తి-సిద్ధమైన లోప నిర్వహణ మరియు పర్యవేక్షణ
- Microsoft Foundry Local సేవా నిర్మాణం
- స్థానిక AI సేవల కోసం పనితీరు మెరుగుదల సాంకేతికతలు

## తదుపరి దశలు

- నమూనా 08: Windows 11 చాట్ అప్లికేషన్ అన్వేషించండి
- నమూనా 09: మల్టీ-ఏజెంట్ ఆర్కెస్ట్రేషన్ ప్రయత్నించండి
- నమూనా 10: Foundry Local as Tools ఇంటిగ్రేషన్ నేర్చుకోండి

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->