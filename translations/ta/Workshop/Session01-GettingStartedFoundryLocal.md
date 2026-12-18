# அமர்வு 1: Foundry Local-ஐத் தொடங்குதல்

## சுருக்கம்

Microsoft Foundry Local-ஐப் பயன்படுத்தி உங்கள் முதல் AI மாதிரிகளை நிறுவவும், உள்ளமைக்கவும், இயக்கவும் கற்றுக்கொள்ளுங்கள். இந்தச் செயல்முறைப் பயிற்சி, நிறுவல் முதல் Phi-4, Qwen, DeepSeek போன்ற மாதிரிகளைப் பயன்படுத்தி உங்கள் முதல் அரட்டை பயன்பாட்டை உருவாக்குவது வரை, உள்ளக ஊகத்திறனைப் படிப்படியாக அறிமுகப்படுத்துகிறது.

**வெளியீட்டு நிலை:** Foundry Local என்பது GA தயாரிப்பு; ஆனால் தற்போதைய Python SDK
தொகுப்பு PyPI-இல் Alpha என வகைப்படுத்தப்பட்டுள்ளது; CLI முன்னோட்ட நிலையில் உள்ளது. இந்தப் பயிற்சியின் மாதிரிகளுக்கு
தற்போதைய SDK தொகுப்பே பயன்படுத்தப்படுகிறது; இந்த இடைமுகங்களை உற்பத்திச் சூழலில் பயன்படுத்துவதற்கு முன் [தொகுப்பின் நிலை](https://pypi.org/project/foundry-local-sdk/)
மற்றும் [CLI-இன் வாழ்க்கைச் சுழற்சி](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
ஆகியவற்றைச் சரிபார்க்கவும்.

## கற்றல் நோக்கங்கள்

இந்த அமர்வின் முடிவில், நீங்கள்:

- **நிறுவி உள்ளமைத்தல்**: சரியான நிறுவல் சரிபார்ப்புடன் Foundry Local-ஐ அமைத்தல்
- **CLI செயல்பாடுகளில் தேர்ச்சி பெறுதல்**: மாதிரி மேலாண்மை மற்றும் வரிசைப்படுத்தலுக்கு Foundry Local CLI-ஐப் பயன்படுத்துதல்
- **உங்கள் முதல் மாதிரியை இயக்குதல்**: உள்ளக AI மாதிரியை வெற்றிகரமாக வரிசைப்படுத்தி அதனுடன் தொடர்புகொள்ளுதல்
- **அரட்டை பயன்பாட்டை உருவாக்குதல்**: Foundry Local Python SDK-ஐப் பயன்படுத்தி அடிப்படை அரட்டை பயன்பாட்டை உருவாக்குதல்
- **உள்ளக AI-ஐப் புரிந்துகொள்ளுதல்**: உள்ளக ஊகத்திறன் மற்றும் மாதிரி மேலாண்மையின் அடிப்படைகளைப் புரிந்துகொள்ளுதல்

## முன்தேவைகள்

### கணினித் தேவைகள்

- **Windows**: Windows 11 (22H2 அல்லது அதற்குப் பிந்தைய பதிப்பு) அல்லது **macOS**: macOS 11+ (வரையறுக்கப்பட்ட ஆதரவு)
- **RAM**: குறைந்தபட்சம் 8GB; 16GB+ பரிந்துரைக்கப்படுகிறது
- **சேமிப்பிடம்**: மாதிரிகளுக்கு 10GB+ காலியிடம்
- **Python**: 3.11 அல்லது அதற்குப் பிந்தைய பதிப்பு நிறுவப்பட்டிருக்க வேண்டும்
- **நிர்வாகி அணுகல்**: நிறுவலுக்கு நிர்வாகி சலுகைகள்

### மேம்பாட்டு சூழல்

- Python நீட்டிப்புடன் கூடிய Visual Studio Code (பரிந்துரைக்கப்படுகிறது)
- கட்டளை வரி அணுகல் (Windows-இல் PowerShell; macOS-இல் Terminal)
- களஞ்சியங்களை நகலெடுக்க Git (விருப்பத்தேர்வு)

## பயிற்சியின் நடைமுறை (30 நிமிடங்கள்)

### படி 1: Foundry Local-ஐ நிறுவுதல் (5 நிமிடங்கள்)

#### Windows நிறுவல்

Windows தொகுப்பு மேலாளரைப் பயன்படுத்தி Foundry Local-ஐ நிறுவவும்:

```powershell
# Install via winget (recommended)
winget install Microsoft.FoundryLocal
```

மாற்றாக: இதிலிருந்து நேரடியாகப் பதிவிறக்கவும் [Microsoft Learn](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)

#### macOS நிறுவல் (வரையறுக்கப்பட்ட ஆதரவு)

> [!NOTE]
> macOS ஆதரவு தற்போது முன்னோட்ட நிலையில் உள்ளது. சமீபத்திய கிடைப்புத் தகவலுக்கு அதிகாரப்பூர்வ ஆவணங்களைப் பார்க்கவும்.

கிடைத்தால், Homebrew-ஐப் பயன்படுத்தி நிறுவவும்:

```bash
# If Homebrew formula is available
brew update
brew install foundry-local

# Or manual download (check official docs for latest)
curl -L -o foundry-local.tar.gz "https://download.microsoft.com/foundry-local/latest/macos/foundry-local.tar.gz"
tar -xzf foundry-local.tar.gz
sudo ./install.sh
```

**macOS பயனர்களுக்கான மாற்று வழி:**
- Windows 11 மெய்நிகர் கணினியைப் பயன்படுத்தவும் (Parallels/UTM) மற்றும் Windows படிகளைப் பின்பற்றவும்
- கிடைத்தால், கொள்கலன் வழியாக இயக்கி உள்ளமைக்கவும் `FOUNDRY_LOCAL_ENDPOINT`

### படி 2: நிறுவலைச் சரிபார்த்தல் (3 நிமிடங்கள்)

நிறுவிய பிறகு, உங்கள் முனையத்தை மறுதொடக்கம் செய்து Foundry Local செயல்படுகிறதா எனச் சரிபார்க்கவும்:

```powershell
# Check if Foundry Local is installed correctly
foundry --version

# View available commands
foundry --help
```

எதிர்பார்க்கப்படும் வெளியீட்டில் பதிப்புத் தகவலும் கிடைக்கக்கூடிய கட்டளைகளும் காட்டப்படும்.

### படி 3: Python சூழலை அமைத்தல் (5 நிமிடங்கள்)

இந்தப் பயிற்சிக்கென தனியான Python சூழலை உருவாக்கவும்:

**Windows:**
```powershell
# Create virtual environment
py -m venv .venv

# Activate environment
.\.venv\Scripts\Activate.ps1

# Upgrade pip and install dependencies
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

**macOS/Linux:**
```bash
# Create virtual environment
python3 -m venv .venv

# Activate environment
source .venv/bin/activate

# Upgrade pip and install dependencies
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### படி 4: உங்கள் முதல் மாதிரியை இயக்குதல் (7 நிமிடங்கள்)

இப்போது நமது முதல் AI மாதிரியை உள்ளகமாக இயக்குவோம்!

#### Phi-4 Mini-யுடன் தொடங்குங்கள் (முதலில் பரிந்துரைக்கப்படும் மாதிரி)

```powershell
# Download and start qwen3-0.6b (small CPU model)
foundry run qwen3-0.6b

# Test the model with a simple prompt
foundry complete qwen3-0.6b "Hello, introduce yourself in one sentence"
```

> [!TIP]
> இந்தக் கட்டளை மாதிரியைப் பதிவிறக்கும் (முதல் முறை) மேலும் Foundry Local சேவையைத் தானாகத் தொடங்கும்.

#### எது இயங்குகிறது எனப் பார்க்கவும்

```powershell
# List available models (shows downloaded models)
foundry model list

# Check service status
foundry server status

# See what models are cached locally
foundry cache list
```

#### வெவ்வேறு மாதிரிகளை முயற்சிக்கவும்

phi-4-mini சரியாக இயங்கியதும், பிற மாதிரிகளையும் முயற்சிக்கவும்:

```powershell
# Larger model with better capabilities
foundry complete gpt-oss-20b "Explain edge AI in simple terms"

# Fast, efficient model
foundry complete qwen2.5-0.5b "What are the benefits of local AI inference?"
```

### படி 5: உங்கள் முதல் அரட்டை பயன்பாட்டை உருவாக்குதல் (10 நிமிடங்கள்)

இப்போது, நாம் தொடங்கிய மாதிரிகளைப் பயன்படுத்தும் Python பயன்பாட்டை உருவாக்குவோம்.

#### அரட்டை ஸ்கிரிப்டை உருவாக்குதல்

எனப் பெயரிடப்பட்ட புதிய கோப்பை உருவாக்கவும் `my_first_chat.py` (அல்லது வழங்கப்பட்ட மாதிரியைப் பயன்படுத்தவும்):

```python
#!/usr/bin/env python3
"""
My First Foundry Local Chat Application
Using the Foundry Local SDK 2.5.0 Python API
"""

import os
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

def main():
    # Get model alias from environment or use default
    alias = os.getenv("FOUNDRY_LOCAL_ALIAS", "qwen3-0.6b")

    try:
        # Configure and initialize the SDK singleton with its optional web service.
        config = Configuration(
            app_name="edgeai-for-beginners-workshop",
            web=Configuration.WebService(urls="http://127.0.0.1:0"),
        )
        FoundryLocalManager.initialize(config)
        manager = FoundryLocalManager.instance

        # Resolve, download, and load the requested catalog model.
        model = manager.catalog.get_model(alias)
        if model is None:
            raise ValueError(f"Model {alias!r} was not found in the catalog")
        model.download()
        model.load()
        model_id = model.id

        # Start the optional service before reading its bound endpoint.
        manager.start_web_service()
        endpoint = f"{manager.urls[0].rstrip('/')}/v1"
        client = OpenAI(base_url=endpoint, api_key="none")

        print("🤖 Welcome to your first local AI chat!")
        print(f"🤖 Using model: {alias} -> {model_id}")
        print(f"🌐 Endpoint: {endpoint}")
        print("�💡 Type 'quit' to exit\n")

    except Exception as e:
        print(f"❌ Failed to initialize Foundry Local: {e}")
        print("💡 Make sure Foundry Local is installed: foundry --version")
        return

    while True:
        # Get user input
        user_message = input("You: ").strip()

        if user_message.lower() in ['quit', 'exit', 'bye']:
            print("👋 Goodbye!")
            break

        if not user_message:
            continue

        try:
            # Send message to local AI model
            response = client.chat.completions.create(
                model=model_id,
                messages=[
                    {"role": "system", "content": "You are a helpful AI assistant running locally."},
                    {"role": "user", "content": user_message}
                ],
                max_tokens=200,
                temperature=0.7
            )

            # Display the response
            ai_response = response.choices[0].message.content
            print(f"🤖 AI: {ai_response}\n")

        except Exception as e:
            print(f"❌ Error: {e}")
            print("💡 Check service status: foundry server status\n")

if __name__ == "__main__":
    main()
```

> [!TIP]
> **தொடர்புடைய எடுத்துக்காட்டுகள்**: மேலும் மேம்பட்ட பயன்பாட்டிற்கு, இவற்றைப் பார்க்கவும்:
>
> - **Python மாதிரி**: `Workshop/samples/session01/chat_bootstrap.py` - ஸ்ட்ரீமிங் பதில்களும் பிழை கையாளுதலும் அடங்கும்
> - **Jupyter Notebook**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - விரிவான விளக்கங்களுடன் கூடிய ஊடாடும் பதிப்பு

#### உங்கள் அரட்டை பயன்பாட்டைச் சோதித்தல்

```powershell
# The SDK initializes Foundry Local and loads the catalog model.
# Just run your chat application
python my_first_chat.py
```

மாற்றாக: வழங்கப்பட்ட மாதிரிகளை நேரடியாகப் பயன்படுத்தவும்

```powershell
# Try the complete sample with streaming support
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
```

அல்லது ஊடாடும் நோட்புக்கைப் பாருங்கள்
பயிற்சியின்/notebooks/session01_chat_bootstrap.ipynb கோப்பை VS Code-இல் திறக்கவும்

இந்த எடுத்துக்காட்டு உரையாடல்களை முயற்சிக்கவும்:

- "Microsoft Foundry Local என்றால் என்ன?"
- "AI மாதிரிகளை உள்ளகமாக இயக்குவதன் 3 நன்மைகளைப் பட்டியலிடு"
- "எட்ஜ் AI-ஐப் புரிந்துகொள்ள எனக்கு உதவு"

## நீங்கள் சாதித்தவை

வாழ்த்துகள்! நீங்கள் வெற்றிகரமாக:

1. ✅ **Foundry Local-ஐ நிறுவி** அது செயல்படுவதைச் சரிபார்த்துள்ளீர்கள்
2. ✅ **உங்கள் முதல் AI மாதிரியைத் தொடங்கி** (qwen3-0.6b) உள்ளகமாக இயக்கியுள்ளீர்கள்
3. ✅ **வெவ்வேறு மாதிரிகளைச் சோதித்து** கட்டளை வரி வழியாகப் பயன்படுத்தியுள்ளீர்கள்
4. ✅ **உள்ளக AI-உடன் இணைக்கும்** அரட்டை பயன்பாட்டை உருவாக்கியுள்ளீர்கள்
5. ✅ **மேகச் சார்புகள் இன்றி** உள்ளக AI ஊகத்திறனை அனுபவித்துள்ளீர்கள்

## நடந்தவற்றைப் புரிந்துகொள்ளுதல்

### உள்ளக AI ஊகத்திறன்

- உங்கள் AI மாதிரிகள் முழுமையாக உங்கள் கணினியிலேயே இயங்குகின்றன
- எந்தத் தரவும் மேகத்துக்கு அனுப்பப்படாது
- உங்கள் CPU-ஐப் பயன்படுத்தி பதில்கள் உள்ளகமாக உருவாக்கப்படுகின்றன/GPU
- தனியுரிமையும் பாதுகாப்பும் பராமரிக்கப்படுகின்றன

### மாதிரி மேலாண்மை

- `foundry run` மாதிரிகளைப் பதிவிறக்கி தொடங்குகிறது
- **Foundry Local SDK 2.5.0** மேலாளர், விருப்பத்தேர்வான வலைச் சேவை, மற்றும் பட்டியல் மாதிரியைத் தொடங்குகிறது
- எதிர்காலப் பயன்பாட்டிற்காக மாதிரிகள் உள்ளகமாகத் தேக்கப்படுகின்றன
- பல மாதிரிகளைப் பதிவிறக்கலாம்; ஆனால் பொதுவாக ஒரே நேரத்தில் ஒன்று மட்டுமே இயங்கும்
- சேவை மாதிரியின் வாழ்க்கைச் சுழற்சியைத் தானாக நிர்வகிக்கிறது

### SDK மற்றும் CLI அணுகுமுறைகள்

- **CLI அணுகுமுறை**: இதன் மூலம் கைமுறையாக மாதிரி மேலாண்மை `foundry run <model>`
- **SDK அணுகுமுறை**: தொடங்கி `FoundryLocalManager` உடன் `Configuration`, பின்னர் பதிவிறக்கி/பட்டியல் மாதிரியை ஏற்றவும்
- **பரிந்துரை**: பயன்பாடுகளுக்கு SDK-ஐயும், சோதனை மற்றும் ஆராய்ச்சிக்கு CLI-ஐயும் பயன்படுத்தவும்

## பொதுவான கட்டளைகள் குறிப்பு

### அத்தியாவசிய CLI கட்டளைகள்

```powershell
# Installation & Setup
foundry --version              # Check installation
foundry --help                 # View all commands

# Model Management
foundry model list             # List available models
foundry run <model>      # Download and start a model
foundry complete <model> "text"  # One-shot prompt
foundry cache list             # Show downloaded models

# Service Management
foundry server status         # Check if service is running
foundry server start          # Start the service manually
foundry server stop           # Stop the service
```

### மாதிரி பரிந்துரைகள்

- **qwen3-0.6b**: CPU-இல் இயங்கக்கூடிய சிறிய தொடக்க மாதிரி
- **phi-4-mini**: பெரிய, பொதுப் பயன்பாட்டு மாதிரி
- **qwen2.5-0.5b**: அதிவேக ஊகத்திறன்; குறைந்தபட்ச நினைவகப் பயன்பாடு
- **gpt-oss-20b**: உயர்தர பதில்கள்; அதிக வளங்கள் தேவை
- **qwen2.5-coder-0.5b**: நிரலாக்கம் மற்றும் குறியீட்டுப் பணிகளுக்காக மேம்படுத்தப்பட்டது

## சிக்கல் தீர்த்தல்

### "Foundry கட்டளை கிடைக்கவில்லை"

**தீர்வு:**

```powershell
# Restart your terminal after installation
# Or manually add to PATH (Windows)
$env:PATH += ";C:\Program Files\Microsoft\FoundryLocal"
```

### "மாதிரியை ஏற்ற முடியவில்லை"

**தீர்வு:**

```powershell
# Check available system memory
foundry server status

# Try a smaller model first
foundry run qwen3-0.6b

# Check disk space for model downloads
# Models are stored in: %USERPROFILE%\.foundry\models (Windows)
```

### "localhost-இல் இணைப்பு மறுக்கப்பட்டது"

**தீர்வு:**

```powershell
# Check if service is running
foundry server status

# Start service if needed
foundry server start

# Use the URL and port shown by `foundry server status`.
```

## அடுத்த படிகள்

### உடனடியாகச் செய்ய வேண்டியவை

1. **வெவ்வேறு மாதிரிகள் மற்றும் தூண்டுதல்களை** முயற்சிக்கவும்
2. **வெவ்வேறு மாதிரிகளை முயற்சிக்க உங்கள் அரட்டை பயன்பாட்டை** மாற்றியமைக்கவும்
3. **உங்கள் சொந்தத் தூண்டுதல்களை** உருவாக்கி பதில்களைச் சோதிக்கவும்
4. **அமர்வு 2: RAG பயன்பாடுகளை உருவாக்குதல்** ஆராயுங்கள்

### மேம்பட்ட கற்றல் பாதை

1. **அமர்வு 2**: RAG-ஐப் பயன்படுத்தி AI தீர்வுகளை உருவாக்குதல் (மீட்டெடுப்பு-மேம்படுத்தப்பட்ட உருவாக்கம்)
2. **அமர்வு 3**: பல்வேறு திறந்த மூல மாதிரிகளை ஒப்பிடுதல்
3. **அமர்வு 4**: அதிநவீன மாதிரிகளுடன் பணிபுரிதல்
4. **அமர்வு 5**: பல முகவர் AI அமைப்புகளை உருவாக்குதல்

## சூழல் மாறிகள் (விருப்பத்தேர்வு)

மேலும் மேம்பட்ட பயன்பாட்டிற்கு, இந்தச் சூழல் மாறிகளை அமைக்கலாம்:

| மாறி | நோக்கம் | எடுத்துக்காட்டு |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | பயன்படுத்த வேண்டிய இயல்புநிலை மாதிரி | `qwen3-0.6b` |
| `FOUNDRY_LOCAL_ENDPOINT` | முனைப்புள்ளி URL-ஐ மாற்றியமைத்தல் | `http://localhost:<port>/v1` |

உங்கள் திட்டக் கோப்பகத்தில் `.env` கோப்பை உருவாக்கவும்:
```
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
```

இதனை `<port>` எனக் காட்டப்படும் போர்ட்டுடன் மாற்றவும் `foundry server status`.

## கூடுதல் வளங்கள்

### ஆவணங்கள்

- [Foundry Local Python SDK குறிப்பு](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/reference/reference-sdk?pivots=programming-language-python)
- [Foundry Local நிறுவல் வழிகாட்டி](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)
- [மாதிரி பட்டியல்](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/models)

### மாதிரிக் குறியீடு

- **Session01 Python மாதிரி**: `Workshop/samples/session01/chat_bootstrap.py` ஸ்ட்ரீமிங் வசதியுடன் கூடிய முழுமையான அரட்டை பயன்பாடு
- **Session01 Notebook**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` ஊடாடும் பயிற்சி
- [Module08 Sample 01](../Module08/samples/01/README.md) REST அரட்டை விரைவு தொடக்க வழிகாட்டி
- [Module08 Sample 02](../Module08/samples/02/README.md) OpenAI SDK ஒருங்கிணைப்பு
- [Module08 Sample 03](../Module08/samples/03/README.md) மாதிரி கண்டறிதல் மற்றும் செயல்திறன் அளவீடு

### சமூகம்

- [Foundry Local GitHub கலந்துரையாடல்கள்](https://github.com/microsoft/Foundry-Local/discussions)
- [Azure AI சமூகம்](https://techcommunity.microsoft.com/category/artificialintelligence)

---

**அமர்வு கால அளவு**: 30 நிமிடங்கள் செயல்முறைப் பயிற்சி + 15 நிமிடங்கள் கேள்வி-பதில்
**சிரம நிலை**: தொடக்கநிலை
**முன்தேவைகள்**: Windows 11/macOS 11+, Python 3.11+, நிர்வாகி அணுகல்

## பயிற்சி எடுத்துக்காட்டு சூழல்

### நிஜ உலகச் சூழல்

**சூழ்நிலை**: முக்கியமான பணியாளர் கருத்துகளை வெளிப்புறச் சேவைகளுக்கு அனுப்பாமல் செயலாக்க, சாதனத்திலேயே AI ஊகத்திறனை மதிப்பிட வேண்டிய தேவை ஒரு நிறுவன IT குழுவுக்கு உள்ளது.

**உங்கள் இலக்கு**: முழுமையான தரவுத் தனியுரிமையைப் பராமரித்தபடி, உள்ளக AI மாதிரிகள் ஒரு வினாடிக்கும் குறைவான தாமதத்தில் தரமான பதில்களை வழங்க முடியும் என்பதை நிரூபிக்கவும்.

### சோதனைத் தூண்டுதல்கள்

உங்கள் அமைப்பைச் சரிபார்க்க இந்தத் தூண்டுதல்களைப் பயன்படுத்தவும்:

```json
[
    "List two benefits of local inference.",
    "Summarize why keeping data on device improves privacy.",
    "Give one trade-off when choosing a small model over a large model."
]
```

### வெற்றிக்கான அளவுகோல்கள்

- ✅ எல்லாத் தூண்டுதல்களுக்கும் 2 வினாடிகளுக்குள் பதில்கள் கிடைக்கின்றன
- ✅ உங்கள் உள்ளகக் கணினியிலிருந்து எந்தத் தரவும் வெளியேறாது
- ✅ பதில்கள் தொடர்புடையவையாகவும் பயனுள்ளதாகவும் உள்ளன
- ✅ உங்கள் அரட்டை பயன்பாடு தடையின்றி இயங்குகிறது

இந்தச் சரிபார்ப்பு, அமர்வுகள் 2-6-இல் உள்ள மேம்பட்ட பயிற்சிகளுக்குத் தயாராக உங்கள் Foundry Local அமைப்பு இருப்பதை உறுதிசெய்கிறது.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->