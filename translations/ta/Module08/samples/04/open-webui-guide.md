# Open WebUI + Foundry Local ஒருங்கிணைப்பு வழிகாட்டி

உங்கள் உள்ளூர் AI மாதிரிகள் மூலம் இயங்கும், ChatGPT போன்ற தொழில்முறை இடைமுகத்தைப் பெற Open WebUI-ஐ Microsoft Foundry Local-உடன் எவ்வாறு இணைப்பது என்பதை இந்த வழிகாட்டி விளக்குகிறது.

## மேலோட்டம்

Open WebUI நவீனமான, பயனர் நட்பான அரட்டை இடைமுகத்தை வழங்குகிறது; இது OpenAI-க்கு இணக்கமான எந்த API-யுடனும் இணைக்கப்படலாம். இதை Foundry Local-உடன் இணைப்பதன் மூலம், நீங்கள் பெறுவது:

- **தொழில்முறை UI**: நவீன வடிவமைப்புடன் ChatGPT போன்ற இடைமுகம்
- **உள்ளூர் தனியுரிமை**: அனைத்துச் செயலாக்கமும் உங்கள் சாதனத்திலேயே நடைபெறும்
- **மாதிரிகளை மாற்றுதல்**: வெவ்வேறு உள்ளூர் மாதிரிகளுக்கு இடையே எளிதாக மாறுதல்
- **உரையாடல் வரலாறு**: நிரந்தர அரட்டை வரலாறும் சூழலும்
- **கோப்புகளைப் பதிவேற்றுதல்**: ஆவணப் பகுப்பாய்வு மற்றும் கோப்புச் செயலாக்கத் திறன்கள்
- **தனிப்பயன் ஆளுமைகள்**: கணினி அறிவுறுத்தல்களும் பங்கு தனிப்பயனாக்கமும்

## முன்தேவைகள்

### தேவையான மென்பொருள்

```cmd
# Verify Foundry Local installation
foundry --version

# Verify Docker installation
docker --version

# Start Foundry Local service
foundry server start
```

### ஒரு மாதிரியை ஏற்றவும்

```cmd
# List available models
foundry model ls

# Load your preferred model
foundry run qwen3-0.6b

# Verify model is running
foundry model ls
```

## விரைவு அமைப்பு (பரிந்துரைக்கப்படுகிறது)

### படி 1: Docker மூலம் Open WebUI-ஐ இயக்கவும்

```cmd
# Pull the latest Open WebUI image
docker pull ghcr.io/open-webui/open-webui:main

# Run Open WebUI connected to Foundry Local
docker run -d \
  --name open-webui \
  -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  -v open-webui-data:/app/backend/data \
  ghcr.io/open-webui/open-webui:main
```

**Windows PowerShell:**
```powershell
docker run -d `
  --name open-webui `
  -p 3000:8080 `
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 `
  -e OPENAI_API_KEY=foundry-local-key `
  -v open-webui-data:/app/backend/data `
  ghcr.io/open-webui/open-webui:main
```

### படி 2: ஆரம்ப அமைப்பு

1. **உலாவியைத் திறக்கவும்**: இதற்குச் செல்லவும் `http://localhost:3000`
2. **கணக்கை உருவாக்கவும்**: நிர்வாகிப் பயனரை அமைக்கவும் (முதல் பயனரே நிர்வாகியாகிறார்)
3. **இணைப்பைச் சரிபார்க்கவும்**: மாதிரிகள் தானாகவே கீழிறங்கும் பட்டியலில் தோன்ற வேண்டும்

### படி 3: இணைப்பைச் சோதிக்கவும்

1. கீழிறங்கும் பட்டியலிலிருந்து உங்கள் மாதிரியைத் தேர்ந்தெடுக்கவும் (எ.கா., "qwen3-0.6b")
2. சோதனைச் செய்தியை உள்ளிடவும்: "வணக்கம்! உங்களை அறிமுகப்படுத்திக் கொள்கிறீர்களா?"
3. உங்கள் உள்ளூர் மாதிரியிலிருந்து தொடர்ச்சியாக வரும் பதிலைப் பார்க்க வேண்டும்

## மேம்பட்ட உள்ளமைவு

### சுற்றுச்சூழல் மாறிகள்

| மாறி | பயன் | இயல்புநிலை | எடுத்துக்காட்டு |
|----------|---------|---------|----------|
| `OPENAI_API_BASE_URL` | Foundry Local முனைப்புள்ளி | - | `http://host.docker.internal:<port>/v1` |
| `OPENAI_API_KEY` | API விசை (தேவை, ஆனால் உள்ளூரில் பயன்படுத்தப்படாது) | - | `foundry-local-key` |
| `WEBUI_SECRET_KEY` | அமர்வு குறியாக்க விசை | தானாக உருவாக்கப்படும் | `your-secret-key` |
| `ENABLE_SIGNUP` | புதிய பயனர் பதிவை அனுமதி | `True` | `False` |

### கைமுறை உள்ளமைவு (மாற்று வழி)

சுற்றுச்சூழல் மாறிகள் செயல்படவில்லை என்றால், கைமுறையாக உள்ளமைக்கவும்:

1. **அமைப்புகளைத் திறக்கவும்**: அமைப்புகள் என்பதைக் கிளிக் செய்யவும் (கியர் சின்னம்)
2. **இணைப்புகள் பகுதிக்குச் செல்லவும்**: அமைப்புகள் → இணைப்புகள் → OpenAI
3. **API விவரங்களை அமைக்கவும்**:
   - API அடிப்படை URL: `http://host.docker.internal:<port>/v1`
   - API விசை: `foundry-local-key` (எந்த மதிப்பும் செயல்படும்)
4. **சேமித்து சோதிக்கவும்**: "சேமி" என்பதைக் கிளிக் செய்து, பின்னர் ஒரு மாதிரியைக் கொண்டு சோதிக்கவும்

### நிரந்தரத் தரவு சேமிப்பு

உரையாடல்களையும் அமைப்புகளையும் நிரந்தரமாகச் சேமிக்க:

```cmd
# Windows - Create data directory
mkdir %USERPROFILE%\openwebui-data

# Run with persistent storage
docker run -d \
  --name open-webui \
  -p 3000:8080 \
  -v "%USERPROFILE%\openwebui-data:/app/backend/data" \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## பிழைநீக்கம்

### இணைப்புச் சிக்கல்கள்

**சிக்கல்**: "இணைப்பு மறுக்கப்பட்டது" அல்லது மாதிரிகள் ஏற்றப்படவில்லை

**தீர்வுகள்**:
```cmd
# 1. Verify Foundry Local is running
foundry server status
foundry model ls

# 2. Test API endpoint directly
curl http://localhost:<port>/v1/models

# 3. Check Docker container logs
docker logs open-webui

# 4. Restart Open WebUI container
docker restart open-webui
```

### மாதிரி தோன்றவில்லை

**சிக்கல்**: Open WebUI-யின் கீழிறங்கும் பட்டியலில் மாதிரிகள் எதுவும் இல்லை

**பிழைத்திருத்தப் படிகள்**:
```cmd
# Check if model is loaded in Foundry Local
foundry model ls

# Test API response
curl -X GET http://localhost:<port>/v1/models \
  -H "Content-Type: application/json"

# Use the endpoint and port shown by `foundry server status`.
```

**சரிசெய்தல்**: மாதிரி சரியாக ஏற்றப்பட்டுள்ளதா என்பதை உறுதிசெய்யவும்:
```cmd
# Restart the local server and load the model again
foundry server stop
foundry server start
foundry run qwen3-0.6b

# Wait for model to fully load, then refresh Open WebUI
```

### Docker பிணையச் சிக்கல்கள்

**சிக்கல்**: `host.docker.internal` தீர்க்கப்படவில்லை

**Windows தீர்வு**:
```cmd
# Use localhost alternative (may need admin privileges)
docker run -d \
  --name open-webui \
  -p 3000:8080 \
  --add-host=host.docker.internal:host-gateway \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

**மாற்று வழி**: உங்கள் கணினியின் IP-ஐக் கண்டறியவும்:
```cmd
ipconfig | findstr IPv4
# Use your actual IP instead of host.docker.internal
# Example: http://<host>:<port>/v1; use the endpoint shown by `foundry server status`.
```

### செயல்திறன் சிக்கல்கள்

**மெதுவான பதில்கள்**:
1. மாதிரி GPU முடுக்கத்தைப் பயன்படுத்துகிறதா எனச் சரிபார்க்கவும்: `foundry model ls`
2. போதுமான கணினி வளங்கள் உள்ளனவா எனச் சரிபார்க்கவும் (RAM/GPU நினைவகம்)
3. சோதனைக்காகச் சிறிய மாதிரியைப் பயன்படுத்திப் பார்க்கவும்

**நினைவகச் சிக்கல்கள்**:
```cmd
# Check Docker container memory usage
docker stats open-webui

# Restart Docker if needed
docker restart open-webui
```

## பயன்பாட்டு வழிகாட்டி

### அடிப்படை அரட்டை

1. **மாதிரியைத் தேர்ந்தெடுக்கவும்**: கீழிறங்கும் பட்டியலிலிருந்து தேர்ந்தெடுக்கவும் (Foundry Local மாதிரிகளைக் காட்டுகிறது)
2. **செய்தியை உள்ளிடவும்**: கீழே உள்ள உரை உள்ளீட்டைப் பயன்படுத்தவும்
3. **அனுப்பவும்**: Enter விசையை அழுத்தவும் அல்லது அனுப்பு பொத்தானைக் கிளிக் செய்யவும்
4. **பதிலைக் காண்க**: நிகழ்நேரத்தில் தொடர்ச்சியாக வரும் பதிலைப் பார்க்கவும்

### மேம்பட்ட அம்சங்கள்

**கோப்பைப் பதிவேற்றுதல்**:
1. காகிதக்கிளிப் சின்னத்தைக் கிளிக் செய்யவும்
2. ஆவணத்தைப் பதிவேற்றவும் (PDF, TXT போன்றவை)
3. உள்ளடக்கத்தைப் பற்றி கேள்விகள் கேட்கவும்
4. ஆவணத்தின் அடிப்படையில் மாதிரி பகுப்பாய்வு செய்து பதிலளிக்கும்

**தனிப்பயன் கணினி அறிவுறுத்தல்கள்**:
1. அமைப்புகள் → தனிப்பயனாக்கம்
2. தனிப்பயன் கணினி அறிவுறுத்தலை அமைக்கவும்
3. ஒரே மாதிரியான AI ஆளுமையை உருவாக்குகிறது/நடத்தை

**உரையாடல் மேலாண்மை**:
- **புதிய அரட்டை**: புதிய உரையாடலைத் தொடங்க "+" என்பதைக் கிளிக் செய்யவும்
- **அரட்டை வரலாறு**: பக்கப்பட்டியிலிருந்து முந்தைய உரையாடல்களை அணுகவும்
- **ஏற்றுமதி**: அரட்டை வரலாற்றை உரையாகப் பதிவிறக்கவும்/JSON

**மாதிரி ஒப்பீடு**:
1. ஒரே Open WebUI-ஐப் பல உலாவித் தாவல்களில் திறக்கவும்
2. ஒவ்வொரு தாவலிலும் வெவ்வேறு மாதிரிகளைத் தேர்ந்தெடுக்கவும்
3. ஒரே அறிவுறுத்தல்களுக்கான பதில்களை ஒப்பிடவும்

### ஒருங்கிணைப்பு முறைகள்

**மேம்பாட்டுப் பணிப்பாய்வு**:
```cmd
# Terminal 1: Start Foundry Local with development model
foundry run qwen3-0.6b

# Terminal 2: Start Open WebUI for testing
docker run --rm -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=dev-key \
  ghcr.io/open-webui/open-webui:main

# Terminal 3: Test API directly for debugging
curl -X POST http://localhost:<port>/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model":"qwen3-0.6b","messages":[{"role":"user","content":"test"}]}'
```

## உற்பத்திப் பயன்பாட்டுக்கான நிறுவல்

### பாதுகாப்பான அமைப்பு

```cmd
# Generate secure secret key
openssl rand -base64 32

# Production deployment with security
docker run -d \
  --name open-webui-prod \
  -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-prod \
  -e WEBUI_SECRET_KEY=your-secure-key-here \
  -e ENABLE_SIGNUP=False \
  -v /path/to/secure/storage:/app/backend/data \
  --restart unless-stopped \
  ghcr.io/open-webui/open-webui:main
```

### பல பயனர்களுக்கான அமைப்பு

```cmd
# Allow controlled user registration
docker run -d \
  --name open-webui-team \
  -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-team \
  -e ENABLE_SIGNUP=True \
  -e WEBUI_SECRET_KEY=team-secret-key \
  -v team-data:/app/backend/data \
  ghcr.io/open-webui/open-webui:main
```

### கண்காணிப்பும் பதிவேற்றலும்

```cmd
# View real-time logs
docker logs -f open-webui

# Monitor container resources
docker stats open-webui

# Check container health
docker inspect open-webui | grep -i health
```

## சுத்தப்படுத்துதல்

```cmd
# Stop Open WebUI
docker stop open-webui

# Remove container
docker rm open-webui

# Remove data volume (WARNING: deletes all chats)
docker volume rm open-webui-data

# Remove image
docker rmi ghcr.io/open-webui/open-webui:main
```

## அடுத்த படிகள்

### மேம்படுத்தல் யோசனைகள்

1. **தனிப்பயன் மாதிரிகள்**: Foundry Local-இல் உங்கள் சொந்த நுணுக்கமாகப் பயிற்றுவிக்கப்பட்ட மாதிரிகளைச் சேர்க்கவும்
2. **API ஒருங்கிணைப்பு**: Open WebUI செயல்பாடுகள் மூலம் வெளிப்புற API-களுடன் இணைக்கவும்
3. **ஆவணச் செயலாக்கம்**: மேம்பட்ட RAG வழித்தடங்களை அமைக்கவும்
4. **பல்மாதிரி**: படப் பகுப்பாய்வுக்காகக் காட்சித் திறன் கொண்ட மாதிரிகளை உள்ளமைக்கவும்

### விரிவாக்கக் கருத்துகள்

- **சுமைச் சமநிலைப்படுத்தல்**: தலைகீழ் ப்ராக்ஸிக்குப் பின்னால் பல Foundry Local நிகழ்வுகள்
- **மாதிரி வழிமாற்றம்**: வெவ்வேறு பயன்பாடுகளுக்கு வெவ்வேறு மாதிரிகள்
- **வள மேலாண்மை**: ஒரே நேரத்தில் பல பயனர்களுக்கான GPU நினைவக மேம்படுத்தல்
- **காப்புப் பிரதி உத்தி**: உரையாடல் தரவு மற்றும் உள்ளமைவுகளுக்கான வழக்கமான காப்புப் பிரதி

## மேற்கோள்கள்

- [Open WebUI ஆவணங்கள்](https://docs.openwebui.com/)
- [Open WebUI GitHub களஞ்சியம்](https://github.com/open-webui/open-webui)
- [Foundry Local ஆவணங்கள்](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [Docker நிறுவல் வழிகாட்டி](https://docs.docker.com/get-docker/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->