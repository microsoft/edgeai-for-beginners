# மாதிரி 01: OpenAI SDK வழியாக விரைவு அரட்டை

உள்ளூர் AI அனுமானத்திற்கு Microsoft Foundry Local உடன் OpenAI SDK-ஐ எவ்வாறு பயன்படுத்துவது என்பதைக் காட்டும் எளிய அரட்டை எடுத்துக்காட்டு.

## மேலோட்டம்

இந்த மாதிரி பின்வருவனவற்றைக் காட்டுகிறது:
- Foundry Local உடன் OpenAI Python SDK-ஐப் பயன்படுத்துதல்
- Azure OpenAI மற்றும் உள்ளூர் Foundry அமைப்புகள் இரண்டையும் கையாளுதல்
- சரியான பிழைக் கையாளுதல் மற்றும் மாற்று வழிமுறைகளைச் செயல்படுத்துதல்
- சேவை நிர்வாகத்திற்கு FoundryLocalManager-ஐப் பயன்படுத்துதல்

## முன்தேவைகள்

- **Foundry Local**: நிறுவப்பட்டு PATH-இல் கிடைக்க வேண்டும்
- **Python**: 3.11–3.13 (பகிரப்பட்ட Module08 தேவைகள்)
- **மாதிரி**: Foundry Local-இல் கிடைக்கும் மாதிரி மாற்றுப்பெயர் (இயல்புநிலை: `qwen3-0.6b`)

## நிறுவல்

1. **Python சூழலை அமைத்தல்:**
   ```cmd
   cd Module08
   py -m venv .venv
   .venv\Scripts\activate
   ```

2. **சார்புகளை நிறுவுதல்:**
   ```cmd
   pip install -r requirements.txt
   ```

3. **ஒரு மாதிரியைத் தேர்ந்தெடுத்தல் (விருப்பத்தேர்வு):** அமைக்கவும் `MODEL` Foundry Local பட்டியல் மாற்றுப்பெயராக. SDK அதைப் பதிவிறக்கி ஏற்றும்.

## பயன்பாடு

### Foundry Local (இயல்புநிலை)

```cmd
# Using FoundryLocalManager (recommended)
python samples\01\chat_quickstart.py "Explain what Foundry Local is"

# Select another catalog alias
set MODEL=qwen2.5-0.5b
python samples\01\chat_quickstart.py "Write a welcome message"
```

### Azure OpenAI

கிளவுட் வழி, பொதுவாகக் கிடைக்கும் Microsoft Foundry Models v1 API-ஐப் பயன்படுத்துகிறது; அதன் முகவரி
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; தேதியிட்ட API-பதிப்பு அமைப்பு தேவையில்லை.

```cmd
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\01\chat_quickstart.py "Hello from Azure OpenAI"
```

## குறியீட்டு அம்சங்கள்

### FoundryLocalManager ஒருங்கிணைப்பு

சரியான சேவை நிர்வாகத்திற்காக இந்த மாதிரி அதிகாரப்பூர்வ Foundry Local SDK-ஐப் பயன்படுத்துகிறது:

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

### பிழைக் கையாளுதல்

மாதிரி ஏற்றுதல் மற்றும் கோரிக்கைப் பிழைகளை இந்த மாதிரி தெரிவிக்கிறது. Azure OpenAI-இன் endpoint மற்றும் key அமைக்கப்பட்டிருந்தால் அதையும் தொடர்ந்து பயன்படுத்தலாம்.

## சூழல் மாறிகள்

| மாறி | விளக்கம் | இயல்புநிலை | தேவை |
|----------|-------------|---------|----------|
| `MODEL` | Foundry Local மாற்றுப்பெயர் அல்லது Azure deployment பெயர் | `qwen3-0.6b` | இல்லை |
| `AZURE_OPENAI_ENDPOINT` | Azure OpenAI வளத்தின் endpoint, இதைச் சேர்க்காமல் `/openai/v1/` | - | Azure-க்கு |
| `AZURE_OPENAI_API_KEY` | Azure OpenAI API key | - | Azure-க்கு |

## சிக்கல் தீர்த்தல்

### பொதுவான சிக்கல்கள்

1. **SDK இறக்குமதிப் பிழை:** குறிப்பிட்ட Module08 தேவைகளை நிறுவவும்.

2. **இணைப்பு மறுக்கப்பட்டது:**
   - தேர்ந்தெடுத்த பட்டியல் மாற்றுப்பெயர் கிடைப்பதையும் உள்ளூர் இயக்கநேரம் நிறுவப்பட்டிருப்பதையும் உறுதிப்படுத்தவும்.

3. **மாதிரி கிடைக்கவில்லை:**
   - கிடைக்கும் மாதிரிகளைப் பட்டியலிடவும்: `foundry model ls`
   - இதைக் கொண்டு மாற்றுப்பெயரைச் சரிபார்த்து `manager.catalog.list_models()` பதிவிறக்கத்தை மீண்டும் முயற்சிக்கவும்.

### சரிபார்ப்பு

```cmd
# The SDK starts the optional HTTP service and discovers its URL.
```

## குறிப்புகள்

- [Foundry Local ஆவணங்கள்](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [OpenAI Python SDK](https://github.com/openai/openai-python)
- [Foundry Local GitHub](https://github.com/microsoft/Foundry-Local)
- [OpenAI-உடன் இணக்கமான API குறிப்பு](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->