# மாதிரி 04: Chainlit மூலம் தயாரிப்பு நிலைக்கான அரட்டை பயன்பாடுகள்

Microsoft Foundry Local-ஐப் பயன்படுத்தி, நவீன வலை இடைமுகங்கள், ஸ்ட்ரீமிங் பதில்கள் மற்றும் அதிநவீன உலாவித் தொழில்நுட்பங்களுடன், தயாரிப்பு நிலைக்குத் தயாரான அரட்டை பயன்பாடுகளை உருவாக்குவதற்கான பல அணுகுமுறைகளை விளக்கும் விரிவான மாதிரி.

## இதில் உள்ளவை

- **🚀 Chainlit அரட்டை பயன்பாடு** (`app.py`): ஸ்ட்ரீமிங்குடன் கூடிய தயாரிப்பு நிலைக்குத் தயாரான அரட்டை பயன்பாடு
- **🌐 WebGPU விளக்கக் காட்சி** (`webgpu-demo/`): வன்பொருள் முடுக்கத்துடன் உலாவி சார்ந்த AI ஊகிப்பு
- **🎨 Open WebUI ஒருங்கிணைப்பு** (`open-webui-guide.md`): ChatGPT போன்ற தொழில்முறை இடைமுகம்
- **📚 கல்வி நோட்டுப் புத்தகம்** (`chainlit_app.ipynb`): ஊடாடும் கற்றல் பொருட்கள்

## விரைவு தொடக்கம்

### 1. Chainlit அரட்டை பயன்பாடு

```cmd
# Navigate to Module08 directory
cd Module08

# Start your model
foundry run phi-4-mini

# Run Chainlit app (using port 8080 to avoid conflicts)
chainlit run samples\04\app.py -w --port 8080
```

இங்கு திறக்கும்: `http://localhost:8080`

### 2. WebGPU உலாவி விளக்கக் காட்சி

```cmd
# Navigate to WebGPU demo
cd Module08\samples\04\webgpu-demo

# Serve the demo
python -m http.server 5173
```

இங்கு திறக்கும்: `http://localhost:5173`

### 3. Open WebUI அமைப்பு

```cmd
# Run Open WebUI with Docker
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

இங்கு திறக்கும்: `http://localhost:3000`

## கட்டமைப்பு வடிவங்கள்

### உள்ளகமா அல்லது மேகமா என்பதைத் தீர்மானிக்கும் அட்டவணை

| சூழல் | பரிந்துரை | காரணம் |
|----------|----------------|--------|
| **தனியுரிமை உணர்திறன் கொண்ட தரவு** | 🏠 உள்ளகம் (Foundry) | தரவு சாதனத்தை விட்டு ஒருபோதும் வெளியேறாது |
| **சிக்கலான பகுத்தறிதல்** | ☁️ மேகம் (Azure OpenAI) | பெரிய மாதிரிகளை அணுகலாம் |
| **நிகழ்நேர அரட்டை** | 🏠 உள்ளகம் (Foundry) | குறைந்த தாமதம், விரைவான பதில்கள் |
| **ஆவணப் பகுப்பாய்வு** | 🔄 கலப்பு | பிரித்தெடுப்புக்கு உள்ளகம், பகுப்பாய்வுக்கு மேகம் |
| **குறியீடு உருவாக்கம்** | 🏠 உள்ளகம் (Foundry) | தனியுரிமை + சிறப்புப் பயன்பாட்டு மாதிரிகள் |
| **ஆய்வுப் பணிகள்** | ☁️ மேகம் (Azure OpenAI) | பரந்த அறிவுத் தளம் தேவை |

### தொழில்நுட்ப ஒப்பீடு

| தொழில்நுட்பம் | பயன்பாடு | நன்மைகள் | குறைபாடுகள் |
|------------|----------|------|------|
| **Chainlit** | Python உருவாக்குநர்கள், விரைவான முன்மாதிரி உருவாக்கம் | எளிய அமைப்பு, ஸ்ட்ரீமிங் ஆதரவு | Python-க்கு மட்டும் |
| **WebGPU** | அதிகபட்ச தனியுரிமை, இணையமில்லா சூழல்கள் | உலாவியிலேயே இயங்கும், சேவையகம் தேவையில்லை | மாதிரி அளவு வரம்புடையது |
| **Open WebUI** | தயாரிப்பு நிலை நிறுவல், குழுக்கள் | தொழில்முறை இடைமுகம், பயனர் மேலாண்மை | Docker தேவை |

## முன்தேவைகள்

- **Foundry Local**: நிறுவப்பட்டு இயங்கிக்கொண்டிருக்க வேண்டும் ([பதிவிறக்கம்](https://aka.ms/foundry-local-installer))
- **Python**: மெய்நிகர் சூழலுடன் 3.11 முதல் 3.13 வரை
- **Chainlit**: 2.12.0, இதிலிருந்து நிறுவப்பட்டது `Module08/requirements.txt`
- **மாதிரி**: இதுபோன்ற இணக்கமான உள்ளக மாதிரி `qwen3-0.6b`
- **உலாவி**: Chrome/விளக்கக் காட்சிகளுக்கு WebGPU ஆதரவுள்ள Edge
- **Docker**: Open WebUI-க்கு (விருப்பத்தேர்வு)

## நிறுவல் மற்றும் அமைப்பு

### 1. Python சூழல் அமைப்பு

```cmd
# Navigate to Module08 directory
cd Module08

# Create and activate virtual environment
py -m venv .venv
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Foundry Local அமைப்பு

```cmd
# Verify Foundry Local installation
foundry --version

# Start the service
foundry server start

# Load a model
foundry run phi-4-mini

# Verify model is running
foundry status
```

## மாதிரி பயன்பாடுகள்

### Chainlit அரட்டை பயன்பாடு

**அம்சங்கள்:**
- 🚀 **நிகழ்நேர ஸ்ட்ரீமிங்**: உருவாக்கப்படும்போதே டோக்கன்கள் தோன்றும்
- 🛡️ **வலுவான பிழை கையாளுதல்**: சீரான செயலிழப்பு கையாளலும் மீட்டெடுப்பும்
- 🎨 **நவீன UI**: தொடக்கத்திலிருந்தே தொழில்முறை அரட்டை இடைமுகம்
- 🔧 **நெகிழ்வான உள்ளமைவு**: சூழல் மாறிகள் மற்றும் தானியங்கிக் கண்டறிதல்
- 📱 **எல்லாத் திரைகளுக்கும் ஏற்ற வடிவமைப்பு**: கணினி மற்றும் மொபைல் சாதனங்களில் இயங்கும்

**விரைவு தொடக்கம்:**
```cmd
# Run with default settings (recommended)
chainlit run samples\04\app.py -w --port 8080

# Use specific model
set MODEL=qwen2.5-7b
chainlit run samples\04\app.py -w --port 8080

# Manual endpoint configuration
set BASE_URL=http://localhost:<port>
set API_KEY=your-api-key
chainlit run samples\04\app.py -w --port 8080
```

### WebGPU உலாவி விளக்கக் காட்சி

**அம்சங்கள்:**
- 🌐 **உலாவியிலேயே இயங்கும் AI**: சேவையகம் தேவையில்லை; முழுமையாக உலாவியிலேயே இயங்கும்
- ⚡ **WebGPU முடுக்கம்**: கிடைக்கும்போது வன்பொருள் முடுக்கம்
- 🔒 **அதிகபட்ச தனியுரிமை**: தரவு உங்கள் சாதனத்தை விட்டு ஒருபோதும் வெளியேறாது
- 🎯 **நிறுவல் தேவையில்லை**: எந்த இணக்கமான உலாவியிலும் இயங்கும்
- 🔄 **சீரான மாற்று செயல்பாடு**: WebGPU கிடைக்காவிட்டால் CPU-க்கு மாறும்

**இயக்குதல்:**
```cmd
cd samples\04\webgpu-demo
python -m http.server 5173
# Open http://localhost:5173
```

### Open WebUI ஒருங்கிணைப்பு

**அம்சங்கள்:**
- 🎨 **ChatGPT போன்ற இடைமுகம்**: தொழில்முறை, பழக்கமான UI
- 👥 **பல பயனர்களுக்கான ஆதரவு**: பயனர் கணக்குகள் மற்றும் உரையாடல் வரலாறு
- 📁 **கோப்புச் செயலாக்கம்**: ஆவணங்களைப் பதிவேற்றி பகுப்பாய்வு செய்யுங்கள்
- 🔄 **மாதிரி மாற்றம்**: வெவ்வேறு மாதிரிகளுக்கு இடையே எளிதாக மாறலாம்
- 🐳 **Docker நிறுவல்**: தயாரிப்பு நிலைக்குத் தயாரான கன்டெய்னர் அமைப்பு

**விரைவு அமைப்பு:**
```cmd
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## உள்ளமைவு குறிப்பு

### சூழல் மாறிகள்

| மாறி | விளக்கம் | இயல்புநிலை | எடுத்துக்காட்டு |
|----------|-------------|---------|----------|
| `MODEL` | பயன்படுத்த வேண்டிய மாதிரி மாற்றுப்பெயர் | `phi-4-mini` | `qwen2.5-7b` |
| `BASE_URL` | Foundry Local முனைப்புள்ளி | தானாகக் கண்டறியப்பட்டது | `http://localhost:<port>` |
| `API_KEY` | API விசை (உள்ளகப் பயன்பாட்டிற்கு விருப்பத்தேர்வு) | `""` | `your-api-key` |

## பிழைத் தீர்வு

### பொதுவான சிக்கல்கள்

**Chainlit பயன்பாடு:**

1. **சேவை கிடைக்கவில்லை:**
   ```cmd
   # Check Foundry Local status
   foundry server status
   foundry status
   
   # Validate API endpoint; replace <port> with the value from `foundry server status`.
   curl http://localhost:<port>/v1/models
   ```

2. **போர்ட் முரண்பாடுகள்:**
   ```cmd
   # Check what's using port 8080
   netstat -ano | findstr :8080
   
   # Use different port if needed
   chainlit run samples\04\app.py -w --port 3000
   ```

3. **Python சூழல் சிக்கல்கள்:**
   ```cmd
   # Verify correct interpreter in VS Code
   # Ctrl+Shift+P → Python: Select Interpreter
   # Choose: Module08/.venv/Scripts/python.exe
   
   # Reinstall dependencies
   pip install -r requirements.txt
   ```

**WebGPU விளக்கக் காட்சி:**

1. **WebGPU ஆதரிக்கப்படவில்லை:**
   - Chrome-ஐப் புதுப்பிக்கவும்/Edge 113+
   - WebGPU-ஐ இயக்கவும்: `chrome://flags/#enable-unsafe-webgpu`
   - GPU நிலையைச் சரிபார்க்கவும்: `chrome://gpu`
   - விளக்கக் காட்சி தானாகவே CPU-க்கு மாறும்

2. **மாதிரி ஏற்றுவதில் பிழைகள்:**
   - மாதிரியைப் பதிவிறக்க இணைய இணைப்பு இருப்பதை உறுதிசெய்யவும்
   - CORS பிழைகளுக்கு உலாவி கன்சோலைச் சரிபார்க்கவும்
   - HTTP வழியாக வழங்கப்படுவதை உறுதிசெய்யவும் (file: அல்ல//)

**Open WebUI:**

1. **இணைப்பு மறுக்கப்பட்டது:**
   ```cmd
   # Check Docker is running
   docker --version
   
   # Check container status
   docker ps | findstr open-webui
   
   # View container logs
   docker logs open-webui
   ```

2. **மாதிரிகள் காட்டப்படவில்லை:**
   ```cmd
   # Verify Foundry Local endpoint
   curl http://localhost:<port>/v1/models
   
   # Restart Open WebUI
   docker restart open-webui
   ```

### சரிபார்ப்புப் பட்டியல்

```cmd
# ✅ 1. Foundry Local Setup
foundry --version                    # Should show version
foundry server status               # Should show "running"
foundry model list                   # Should show loaded models
curl http://localhost:<port>/v1/models  # Should return JSON

# ✅ 2. Python Environment  
python --version                     # Should be 3.10+
pip list | findstr chainlit         # Should show chainlit package
pip list | findstr openai           # Should show openai package

# ✅ 3. Application Testing
chainlit run samples\04\app.py -w --port 8080  # Should open browser
# Test WebGPU demo at localhost:5173
# Test Open WebUI at localhost:3000
```

## மேம்பட்ட பயன்பாடு

### செயல்திறன் மேம்படுத்தல்

**Chainlit:**
- உணரப்படும் செயல்திறனை மேம்படுத்த ஸ்ட்ரீமிங்கைப் பயன்படுத்தவும்
- அதிக ஒரேநேரப் பயன்பாட்டிற்கு இணைப்புத் தொகுப்பாக்கத்தைச் செயல்படுத்தவும்
- மீண்டும் வரும் வினவல்களுக்கு மாதிரிப் பதில்களைத் தேக்ககப்படுத்தவும்
- நீண்ட உரையாடல் வரலாறுகளின்போது நினைவகப் பயன்பாட்டைக் கண்காணிக்கவும்

**WebGPU:**
- அதிகபட்ச தனியுரிமைக்கும் வேகத்திற்கும் WebGPU-ஐப் பயன்படுத்தவும்
- சிறிய மாதிரிகளுக்கு மாதிரி அளவுச் சுருக்கத்தைச் செயல்படுத்தவும்
- பின்னணிச் செயலாக்கத்திற்கு Web Workers-ஐப் பயன்படுத்தவும்
- தொகுக்கப்பட்ட மாதிரிகளை உலாவிச் சேமிப்பகத்தில் தேக்ககப்படுத்தவும்

**Open WebUI:**
- உரையாடல் வரலாற்றிற்குத் தொடர்நிலைத் தொகுதிகளைப் பயன்படுத்தவும்
- Docker கன்டெய்னருக்கான வள வரம்புகளை உள்ளமைக்கவும்
- பயனர் தரவுக்கான காப்புப் பிரதி உத்திகளைச் செயல்படுத்தவும்
- SSL நிறுத்தத்திற்காக தலைகீழ் ப்ராக்ஸியை அமைக்கவும்

### ஒருங்கிணைப்பு வடிவங்கள்

**கலப்பு உள்ளகம்/மேகம்:**
```python
# Route based on complexity and privacy requirements
async def intelligent_routing(prompt: str, metadata: dict):
    if metadata.get("contains_pii"):
        return await foundry_local_completion(prompt)  # Privacy-sensitive
    elif len(prompt.split()) > 200:
        return await azure_openai_completion(prompt)   # Complex reasoning
    else:
        return await foundry_local_completion(prompt)  # Default local
```

**பல்மாதிரி பைப்லைன்:**
```python
# Combine different AI capabilities
async def analyze_document(file_path: str):
    # 1. OCR with WebGPU (browser-based)
    text = await webgpu_ocr(file_path)
    
    # 2. Analysis with Foundry Local (private)
    summary = await foundry_local_analyze(text)
    
    # 3. Enhancement with cloud (if needed)
    if summary.confidence < 0.8:
        summary = await azure_openai_enhance(summary)
    
    return summary
```

## தயாரிப்பு நிலை நிறுவல்

### பாதுகாப்புக் கருத்துகள்

- **API விசைகள்**: சூழல் மாறிகளைப் பயன்படுத்தவும்; குறியீட்டில் ஒருபோதும் நேரடியாக எழுத வேண்டாம்
- **நெட்வொர்க்**: தயாரிப்பு சூழலில் HTTPS-ஐப் பயன்படுத்தவும்; குழு அணுகலுக்கு VPN-ஐப் பரிசீலிக்கவும்
- **அணுகல் கட்டுப்பாடு**: Open WebUI-க்கு அங்கீகாரத்தைச் செயல்படுத்தவும்
- **தரவு தனியுரிமை**: உள்ளகத்தில் இருக்கும் தரவு எது, மேகத்திற்குச் செல்லும் தரவு எது என்பதைத் தணிக்கை செய்யவும்
- **புதுப்பிப்புகள்**: Foundry Local மற்றும் கன்டெய்னர்களைப் புதுப்பித்த நிலையில் வைத்திருக்கவும்

### கண்காணிப்பும் பராமரிப்பும்

- **செயல்நிலைச் சரிபார்ப்புகள்**: முனைப்புள்ளிக் கண்காணிப்பைச் செயல்படுத்தவும்
- **பதிவேற்றம்**: அனைத்துக் கூறுகளிலிருந்தும் பதிவுகளை மையப்படுத்தவும்
- **அளவீடுகள்**: பதில் நேரங்கள், பிழை விகிதங்கள், வளப் பயன்பாடு ஆகியவற்றைக் கண்காணிக்கவும்
- **காப்புப் பிரதி**: உரையாடல் தரவு மற்றும் உள்ளமைவுகளைத் தொடர்ந்து காப்புப் பிரதி எடுக்கவும்

## மேற்கோள்களும் வளங்களும்

### ஆவணங்கள்
- [Chainlit ஆவணங்கள்](https://docs.chainlit.io/) - முழுமையான கட்டமைப்பு வழிகாட்டி
- [Foundry Local ஆவணங்கள்](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) - அதிகாரப்பூர்வ Microsoft ஆவணங்கள்
- [ONNX Runtime Web](https://onnxruntime.ai/docs/get-started/with-javascript/web.html) - WebGPU ஒருங்கிணைப்பு
- [Open WebUI ஆவணங்கள்](https://docs.openwebui.com/) - மேம்பட்ட உள்ளமைவு

### மாதிரிக் கோப்புகள்
- [`app.py`](../../../../../Module08/samples/04/app.py) - தயாரிப்பு நிலைக்கான முழுமையான Chainlit பயன்பாடு
- [`chainlit_app.ipynb`](./chainlit_app.ipynb) - கல்வி நோட்டுப் புத்தகம்
- [`webgpu-demo/`](../../../../../Module08/samples/04/webgpu-demo) - உலாவி சார்ந்த AI ஊகிப்பு
- [`open-webui-guide.md`](./open-webui-guide.md) - முழுமையான Open WebUI அமைப்பு

### தொடர்புடைய மாதிரிகள்
- [அமர்வு 4 ஆவணங்கள்](../../04.CuttingEdgeModels.md) - முழுமையான அமர்வு வழிகாட்டி
- [Foundry Local மாதிரிகள்](https://github.com/microsoft/foundry-local/tree/main/samples) - அதிகாரப்பூர்வ மாதிரிகள்

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->