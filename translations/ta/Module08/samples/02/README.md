# மாதிரி 02: OpenAI SDK ஒருங்கிணைப்பு

OpenAI Python SDK உடனான மேம்பட்ட ஒருங்கிணைப்பை இது விளக்குகிறது. ஸ்ட்ரீமிங் பதில்களுடனும் முறையான பிழை கையாளுதலுடனும் Microsoft Foundry Local மற்றும் Azure OpenAI இரண்டையும் இது ஆதரிக்கிறது.

## மேலோட்டம்

இந்த மாதிரி பின்வருவனவற்றைக் காட்டுகிறது:
- Foundry Local மற்றும் Azure OpenAI இடையே தடையற்ற மாறுதல்
- சிறந்த பயனர் அனுபவத்திற்கான ஸ்ட்ரீமிங் அரட்டை நிறைவுகள்
- FoundryLocalManager SDK-ஐ முறையாகப் பயன்படுத்துதல்
- வலுவான பிழை கையாளுதலும் மாற்று வழிமுறைகளும்
- உற்பத்திக்குத் தயாரான குறியீட்டு வடிவங்கள்

Azure கிளவுட் பாதை, GA Microsoft Foundry Models v1 API-ஐப் பயன்படுத்துகிறது. இதை அமைக்கவும்
வள எண்ட்பாயிண்ட்டில் பாதை இல்லாமல்; மாதிரி இதைச் சேர்க்கும் `/openai/v1/` மேலும் இதற்கு
தேவையில்லை `api-version` அமைப்பு.

## முன்தேவைகள்

- **Foundry Local**: நிறுவப்பட்டிருக்க வேண்டும் (SDK தேர்ந்தெடுக்கப்பட்ட மாதிரியை ஏற்றி, விருப்ப HTTP சேவையைத் தொடங்க முடியும்)
- **Python**: பகிரப்பட்ட Module08 தேவைகளுடனும் OpenAI SDK-யுடனும் 3.11–3.13
- **Azure OpenAI**: சரியான எண்ட்பாயிண்ட்டும் API விசையும் (கிளவுட் ஊகத்திற்காக)

## நிறுவல்

1. **Python சூழலை அமைக்கவும்:**
   ```cmd
   cd Module08
   py -m venv .venv
   .venv\Scripts\activate
   ```

2. **சார்புகளை நிறுவவும்:**
   ```cmd
   pip install -r requirements.txt
   ```

3. **உள்ளூர் மாதிரியைத் தேர்ந்தெடுக்கவும் (விருப்பத்தேர்வு):** அமைக்கவும் `MODEL` பட்டியல் மாற்றுப் பெயராக; இயல்புநிலை `qwen3-0.6b`.

மாதிரி காணக்கூடிய உரையைத் தராவிட்டால் அல்லது அதன் வெளியீட்டு வரம்பை எட்டினால், ஸ்ட்ரீமிங் எடுத்துக்காட்டு எச்சரிக்கிறது.
HTTP வெற்றிப் பதில் வந்துவிட்டது என்பதால் பதில் முழுமையானது என்று எப்போதும் அர்த்தமல்ல.
இயல்புநிலை Foundry Local Qwen3 மாதிரியைப் பயன்படுத்தும்போது, விரைவு தொடக்கத்தில் ஆவணப்படுத்தப்பட்ட
`/no_think` மாற்றியைச் சேர்த்து, சுருக்கமான விளக்கத்துக்கு போதிய இடமளிக்க குறைந்தது 512 வெளியீட்டு டோக்கன்களைப் பயன்படுத்துகிறது
காணக்கூடிய உரைக்காக. பிற வழங்குநர்களும் மாதிரி மாற்றுப் பெயர்களும் தங்களின் ஏற்கனவே உள்ள அமைப்புகளையே பயன்படுத்துகின்றன.

## பயன்பாட்டுச் சூழல்கள்

### Foundry Local (இயல்புநிலை)

**விருப்பம் 1: FoundryLocalManager-ஐப் பயன்படுத்துதல் (பரிந்துரைக்கப்படுகிறது)**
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

## குறியீட்டு கட்டமைப்பு

### கிளையன்ட் ஃபேக்டரி வடிவம்

பொருத்தமான கிளையன்ட்களை உருவாக்க இந்த மாதிரி ஃபேக்டரி வடிவத்தைப் பயன்படுத்துகிறது:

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

### ஸ்ட்ரீமிங் பதில்கள்

நிகழ்நேர பதில் உருவாக்கத்திற்கான ஸ்ட்ரீமிங்கை இந்த மாதிரி விளக்குகிறது:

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

## சூழல் மாறிகள்

### Foundry Local உள்ளமைவு

| மாறி | விளக்கம் | இயல்புநிலை | கட்டாயம் |
|----------|-------------|---------|----------|
| `MODEL` | Foundry Local மாற்றுப் பெயர் அல்லது Azure வரிசைப்படுத்தல் பெயர் | `qwen3-0.6b` | இல்லை |

### Azure OpenAI உள்ளமைவு

| மாறி | விளக்கம் | இயல்புநிலை | கட்டாயம் |
|----------|-------------|---------|----------|
| `AZURE_OPENAI_ENDPOINT` | Azure OpenAI வள எண்ட்பாயிண்ட் | - | ஆம் |
| `AZURE_OPENAI_API_KEY` | Azure OpenAI API விசை | - | ஆம் |
| `MODEL` | Azure வரிசைப்படுத்தல் பெயர் | `your-deployment-name` | ஆம் |

## மேம்பட்ட அம்சங்கள்

### தானியங்கி சேவை கண்டறிதல்

சூழல் மாறிகளின் அடிப்படையில் பொருத்தமான சேவையை இந்த மாதிரி தானாகக் கண்டறியும்:

1. **Azure பயன்முறை**: என்றால் `AZURE_OPENAI_ENDPOINT` மற்றும் `AZURE_OPENAI_API_KEY` அமைக்கப்பட்டிருந்தால்
2. **Foundry Local**: Azure சான்றுகள் உள்ளமைக்கப்படாதபோது இயல்பாகப் பயன்படுத்தப்படும்

### பிழை கையாளுதல்

- சிக்கல்களைக் கண்டறியத் தெளிவான பிழைச் செய்திகள்
- சிக்கல்களைக் கண்டறியத் தெளிவான பிழைச் செய்திகள்
- பிணையச் சிக்கல்களுக்கான முறையான விதிவிலக்கு கையாளுதல்
- தேவையான சூழல் மாறிகள் சரிபார்ப்பு

## செயல்திறன் கருத்தாய்வுகள்

### உள்ளூர் மற்றும் கிளவுட் இடையிலான சமநிலைகள்

**Foundry Local நன்மைகள்:**
- ✅ API செலவுகள் இல்லை
- ✅ தரவுத் தனியுரிமை (சாதனத்தை விட்டு தரவு வெளியேறாது)
- ✅ ஆதரிக்கப்படும் மாதிரிகளுக்கு குறைந்த தாமதம்
- ✅ இணையமின்றியும் இயங்கும்

**Azure OpenAI நன்மைகள்:**
- ✅ சமீபத்திய பெரிய மாதிரிகளை அணுகலாம்
- ✅ அதிக செயல்திறன்
- ✅ உள்ளூர் கணினி வளங்கள் தேவையில்லை
- ✅ நிறுவனத் தர SLA

## சிக்கல் தீர்த்தல்

### பொதுவான சிக்கல்கள்

1. **SDK இறக்குமதிப் பிழை:**
   ```cmd
   pip install foundry-local-sdk
   ```

2. **Azure அங்கீகாரப் பிழைகள்:**
   ```cmd
   # Verify your endpoint format
   echo %AZURE_OPENAI_ENDPOINT%
   # Should be: https://your-resource.openai.azure.com
   ```

3. **மாதிரி கிடைக்கவில்லை:**
   ```cmd
   # For Azure OpenAI
   # Check your deployment name in Azure Portal
   ```

### நலநிலைச் சரிபார்ப்புகள்

```cmd
# Foundry Local starts its optional HTTP service through the Python SDK.

# Azure OpenAI
curl -H "api-key: %AZURE_OPENAI_API_KEY%" "%AZURE_OPENAI_ENDPOINT%/openai/v1/models"
```

## அடுத்த படிகள்

- **மாதிரி 03**: மாதிரி கண்டறிதலும் செயல்திறன் அளவீடும்
- **மாதிரி 04**: Chainlit RAG பயன்பாட்டை உருவாக்குதல்
- **மாதிரி 05**: பல முகவர் ஒருங்கிணைப்பு
- **மாதிரி 06**: கருவிகளாக மாதிரிகள் வழிமாற்றம்

## குறிப்புகள்

- [Azure OpenAI ஆவணங்கள்](https://learn.microsoft.com/azure/ai-services/openai/)
- [Microsoft Foundry Models v1 API வாழ்க்கைச் சுழற்சி](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [Foundry Local SDK குறிப்பு](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [OpenAI Python SDK ஆவணங்கள்](https://github.com/openai/openai-python)
- [ஸ்ட்ரீமிங் நிறைவுகள் வழிகாட்டி](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->