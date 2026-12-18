# API மாதிரியாக Foundry Local

இந்த மாதிரி, பட்டியல் மாதிரிகளை ஏற்றவும் அதன் விருப்ப HTTP சேவையைத் தொடங்கவும் Foundry Local v2 Python SDK-ஐப் பயன்படுத்துகிறது; பின்னர் நேரடி HTTP ஒருங்கிணைப்பு முறைகளை விளக்குகிறது.

## மேலோட்டம்

Microsoft-இன் அதிகாரப்பூர்வ Foundry Local முறைகளை அடிப்படையாகக் கொண்டு, இந்த மாதிரி வழங்குவது:
- FoundryLocalManager-உடனான நேரடி REST API ஒருங்கிணைப்பு
- தனிப்பயன் HTTP கிளையன்ட் செயலாக்கம்
- மாதிரி மேலாண்மை மற்றும் ஆரோக்கியக் கண்காணிப்பு
- ஸ்ட்ரீமிங் மற்றும் ஸ்ட்ரீமிங் அல்லாத பதில்களைக் கையாளுதல்
- உற்பத்திக்குத் தயாரான பிழைக் கையாளுதல் மற்றும் மறுமுயற்சி தர்க்கம்

## முன்நிபந்தனைகள்

1. **Foundry Local நிறுவல்**
   ```powershell
   # Install from GitHub releases
   winget install Microsoft.FoundryLocal
   ```

2. **Python சார்புகள்**
   ```bash
   pip install foundry-local-sdk==2.5.0 requests aiohttp
   ```
   பகிரப்பட்ட Module08 தேவைகளுடன் Python 3.11–3.13-ஐப் பயன்படுத்தவும்.

## கட்டமைப்பு

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Your App      │───▶│  REST API Client │───▶│  Foundry Local  │
│                 │    │                  │    │   Service       │
│ - Custom Logic  │    │ - HTTP Requests  │    │ - Model Loading │
│ - Business Rules│    │ - Authentication │    │ - Inference     │
│ - Data Pipeline │    │ - Error Handling │    │ - Health Check  │
└─────────────────┘    └──────────────────┘    └─────────────────┘
```

## முக்கிய அம்சங்கள்

### 1. **நேரடி HTTP ஒருங்கிணைப்பு**
- SDK சார்புகள் இல்லாத தூய REST API அழைப்புகள்
- தனிப்பயன் அங்கீகாரம் மற்றும் தலைப்புகள்
- கோரிக்கையின் மீது முழுக் கட்டுப்பாடு/பதிலைக் கையாளுதல்

### 2. **மாதிரி மேலாண்மை**
- மாதிரிகளை மாறும் வகையில் ஏற்றுதல் மற்றும் இறக்குதல்
- ஆரோக்கியக் கண்காணிப்பு மற்றும் நிலைச் சரிபார்ப்புகள்
- செயல்திறன் அளவீடுகள் சேகரிப்பு

### 3. **உற்பத்தி முறைகள்**
- அதிகரிக்கும் இடைவெளியுடன் மறுமுயற்சி வழிமுறைகள்
- பிழைத் தாங்குதலுக்கான சர்க்யூட் பிரேக்கர்
- விரிவான பதிவேற்றம் மற்றும் கண்காணிப்பு

### 4. **நெகிழ்வான பதிலைக் கையாளுதல்**
- நிகழ்நேரப் பயன்பாடுகளுக்கான ஸ்ட்ரீமிங் பதில்கள்
- அதிக செயல்திறன் கொண்ட சூழல்களுக்கான தொகுதி செயலாக்கம்
- தனிப்பயன் பதில் பாகுபடுத்தல் மற்றும் சரிபார்த்தல்

## பயன்பாட்டு எடுத்துக்காட்டுகள்

### அடிப்படை API ஒருங்கிணைப்பு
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

### ஸ்ட்ரீமிங் ஒருங்கிணைப்பு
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

### ஆரோக்கியக் கண்காணிப்பு
```python
# Check service health
health = await client.health_check()
print(f"Service Status: {health.status}")
print(f"Active Models: {health.loaded_models}")
print(f"Memory Usage: {health.memory_usage}")
```

## கோப்பு அமைப்பு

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

## Microsoft Foundry Local ஒருங்கிணைப்பு

இந்த மாதிரி Foundry Local v2.5.0 Python SDK முறையைப் பின்பற்றுகிறது:

1. **SDK ஒருங்கிணைப்பு**: தொடங்குகிறது `Configuration` மேலும் பயன்படுத்துகிறது `FoundryLocalManager` ஒற்றைநிலை
2. **REST இறுதிப்புள்ளிகள்**: நேரடி அழைப்புகள் `/v1/chat/completions` மற்றும் பிற இறுதிப்புள்ளிகள்
3. **அங்கீகாரம்**: உள்ளூர் சேவை API விசை மதிப்பைப் பயன்படுத்துகிறது `none`
4. **மாதிரி மேலாண்மை**: மாதிரி கைப்பிடிகள் வழியாக பட்டியல் தேடல், பதிவிறக்கம், ஏற்றுதல் மற்றும் இறக்குதல்
5. **பிழைக் கையாளுதல்**: Microsoft பரிந்துரைத்த பிழைக் குறியீடுகள் மற்றும் பதில்கள்

## தொடங்குதல்

1. **சார்புகளை நிறுவுதல்**
   ```bash
   pip install -r requirements.txt
   ```

2. **அடிப்படை எடுத்துக்காட்டை இயக்குதல்**
   ```bash
   python examples/basic_usage.py
   ```

3. **ஸ்ட்ரீமிங்கை முயற்சித்தல்**
   ```bash
   python examples/streaming.py
   ```

4. **உற்பத்தி அமைப்பு**
   ```bash
   python examples/production.py
   ```

## உள்ளமைவு

தனிப்பயனாக்கத்திற்கான சூழல் மாறிகள்:
- `FOUNDRY_MODEL`பயன்படுத்த வேண்டிய இயல்புநிலை மாதிரி (இயல்புநிலை: "qwen3-0.6b")
- `FOUNDRY_TIMEOUT`கோரிக்கை நேரமுடிவு, நொடிகளில் (இயல்புநிலை: 30)
- `FOUNDRY_RETRIES`மறுமுயற்சிகளின் எண்ணிக்கை (இயல்புநிலை: 3)
- `FOUNDRY_LOG_LEVEL`பதிவேற்ற நிலை (இயல்புநிலை: "INFO")

## சிறந்த நடைமுறைகள்

1. **இணைப்பு மேலாண்மை**: சிறந்த செயல்திறனுக்காக HTTP இணைப்புகளை மீண்டும் பயன்படுத்தவும்
2. **பிழைக் கையாளுதல்**: அதிகரிக்கும் இடைவெளியுடன் சரியான மறுமுயற்சி தர்க்கத்தைச் செயல்படுத்தவும்
3. **வளக் கண்காணிப்பு**: மாதிரி நினைவகப் பயன்பாடு மற்றும் செயல்திறனைக் கண்காணிக்கவும்
4. **பாதுகாப்பு**: உள்ளூர் சேவைகளுக்குக்கூட முறையான அங்கீகாரத்தைப் பயன்படுத்தவும்
5. **சோதனை**: அலகு மற்றும் ஒருங்கிணைப்புச் சோதனைகள் இரண்டையும் சேர்க்கவும்

## சிக்கல் தீர்த்தல்

### பொதுவான சிக்கல்கள்

**சேவை பதிலளிக்கவில்லை**
```bash
# The sample starts the optional service and reads its URL from manager.urls.
```

**மாதிரி ஏற்றுவதில் சிக்கல்கள்**
```bash
# Inspect aliases with manager.catalog.list_models(); the sample downloads the selected alias.
```

**இணைப்புப் பிழைகள்**
- தேர்ந்தெடுத்த மாதிரி மாற்றுப்பெயர் SDK பட்டியலில் உள்ளதா எனச் சரிபார்க்கவும்
- ஃபயர்வால் அமைப்புகளைச் சரிபார்க்கவும்
- சரியான அங்கீகாரத் தலைப்புகள் இருப்பதை உறுதிசெய்யவும்

## செயல்திறன் மேம்படுத்தல்

1. **இணைப்புத் தொகுப்பாக்கம்**: பல கோரிக்கைகளுக்குப் அமர்வு பொருட்களைப் பயன்படுத்தவும்
2. **ஒத்திசைவற்ற செயல்பாடுகள்**: ஒரேநேரக் கோரிக்கைகளுக்கு asyncio-ஐப் பயன்படுத்தவும்
3. **தற்காலிகச் சேமிப்பு**: தேவையான இடங்களில் மாதிரிப் பதில்களைத் தற்காலிகமாகச் சேமிக்கவும்
4. **கண்காணிப்பு**: பதில் நேரங்களைக் கண்காணித்து நேரமுடிவுகளைச் சரிசெய்யவும்

## கற்றல் விளைவுகள்

இந்த மாதிரியை முடித்த பிறகு, நீங்கள் புரிந்துகொள்வது:
- Foundry Local உடனான நேரடி REST API ஒருங்கிணைப்பு
- தனிப்பயன் HTTP கிளையன்ட் செயலாக்க முறைகள்
- உற்பத்திக்குத் தயாரான பிழைக் கையாளுதல் மற்றும் கண்காணிப்பு
- Microsoft Foundry Local சேவை கட்டமைப்பு
- உள்ளூர் AI சேவைகளுக்கான செயல்திறன் மேம்பாட்டு நுட்பங்கள்

## அடுத்த படிகள்

- மாதிரி 08-ஐ ஆராயவும்: Windows 11 அரட்டை பயன்பாடு
- மாதிரி 09-ஐ முயற்சிக்கவும்: பல முகவர் ஒருங்கிணைப்பு
- மாதிரி 10-ஐக் கற்றுக்கொள்ளவும்: கருவிகள் ஒருங்கிணைப்பாக Foundry Local

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->