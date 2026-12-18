# Sesyon 1: Pagsisimula sa Foundry Local

## Buod

Alamin kung paano i-install, i-configure, at patakbuhin ang iyong mga unang AI model gamit ang Microsoft Foundry Local. Nagbibigay ang hands-on na sesyong ito ng sunod-sunod na panimula sa lokal na inference, mula sa pag-install hanggang sa paggawa ng una mong chat application gamit ang mga model tulad ng Phi-4, Qwen, at DeepSeek.

**Status ng release:** Produkto nang GA ang Foundry Local, pero ang kasalukuyang Python SDK
package ay inuuri bilang Alpha sa PyPI at Preview ang CLI. Ginagamit ng workshop na ito
ang kasalukuyang SDK package para sa mga sample nito; tingnan ang [status ng package](https://pypi.org/project/foundry-local-sdk/)
at ang [lifecycle ng CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
bago gamitin ang mga interface na iyon sa production.

## Mga Layunin sa Pagkatuto

Sa pagtatapos ng sesyong ito, magagawa mong:

- **Mag-install at Mag-configure**: I-set up ang Foundry Local at tiyakin na tama ang pagkaka-install nito
- **Maging Dalubhasa sa mga Operasyon ng CLI**: Gamitin ang Foundry Local CLI para sa pamamahala at pag-deploy ng mga model
- **Patakbuhin ang Una Mong Model**: Matagumpay na mag-deploy at makipag-ugnayan sa isang lokal na AI model
- **Gumawa ng Chat App**: Gumawa ng simpleng chat application gamit ang Foundry Local Python SDK
- **Unawain ang Lokal na AI**: Unawain ang mga pangunahing kaalaman sa lokal na inference at pamamahala ng model

## Mga Kinakailangan

### Mga Kinakailangan sa System

- **Windows**: Windows 11 (22H2 o mas bago) O **macOS**: macOS 11+ (limitadong suporta)
- **RAM**: 8GB minimum, inirerekomenda ang 16GB+
- **Storage**: 10GB+ na bakanteng espasyo para sa mga model
- **Python**: Naka-install ang 3.11 o mas bago
- **Access ng Admin**: Mga pribilehiyo ng administrator para sa pag-install

### Kapaligiran sa Pag-develop

- Visual Studio Code na may extension para sa Python (inirerekomenda)
- Access sa command line (PowerShell sa Windows, Terminal sa macOS)
- Git para sa pag-clone ng mga repository (opsyonal)

## Daloy ng Workshop (30 minuto)

### Hakbang 1: I-install ang Foundry Local (5 minuto)

#### Pag-install sa Windows

I-install ang Foundry Local gamit ang package manager ng Windows:

```powershell
# Install via winget (recommended)
winget install Microsoft.FoundryLocal
```

Alternatibo: Direktang i-download mula sa [Microsoft Learn](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)

#### Pag-install sa macOS (Limitadong Suporta)

> [!NOTE]
> Kasalukuyang nasa preview ang suporta sa macOS. Tingnan ang opisyal na dokumentasyon para sa pinakabagong availability.

Kung available, mag-install gamit ang Homebrew:

```bash
# If Homebrew formula is available
brew update
brew install foundry-local

# Or manual download (check official docs for latest)
curl -L -o foundry-local.tar.gz "https://download.microsoft.com/foundry-local/latest/macos/foundry-local.tar.gz"
tar -xzf foundry-local.tar.gz
sudo ./install.sh
```

**Alternatibo para sa mga gumagamit ng macOS:**
- Gumamit ng Windows 11 VM (Parallels/UTM) at sundin ang mga hakbang para sa Windows
- Patakbuhin sa pamamagitan ng container kung available at i-configure ito `FOUNDRY_LOCAL_ENDPOINT`

### Hakbang 2: Tiyakin ang Pag-install (3 minuto)

Pagkatapos mag-install, i-restart ang terminal at tiyaking gumagana ang Foundry Local:

```powershell
# Check if Foundry Local is installed correctly
foundry --version

# View available commands
foundry --help
```

Dapat magpakita ang inaasahang output ng impormasyon tungkol sa bersyon at mga available na command.

### Hakbang 3: I-set Up ang Python Environment (5 minuto)

Gumawa ng nakalaang Python environment para sa workshop na ito:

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

### Hakbang 4: Patakbuhin ang Una Mong Model (7 minuto)

Ngayon, patakbuhin natin nang lokal ang una nating AI model!

#### Magsimula sa Phi-4 Mini (Inirerekomendang Unang Model)

```powershell
# Download and start qwen3-0.6b (small CPU model)
foundry run qwen3-0.6b

# Test the model with a simple prompt
foundry complete qwen3-0.6b "Hello, introduce yourself in one sentence"
```

> [!TIP]
> Ida-download ng command na ito ang model (sa unang pagkakataon) at awtomatikong sisimulan ang serbisyo ng Foundry Local.

#### Tingnan Kung Ano ang Tumatakbo

```powershell
# List available models (shows downloaded models)
foundry model list

# Check service status
foundry server status

# See what models are cached locally
foundry cache list
```

#### Subukan ang Iba't Ibang Model

Kapag gumagana na ang phi-4-mini, subukan ang iba pang mga model:

```powershell
# Larger model with better capabilities
foundry complete gpt-oss-20b "Explain edge AI in simple terms"

# Fast, efficient model
foundry complete qwen2.5-0.5b "What are the benefits of local AI inference?"
```

### Hakbang 5: Gawin ang Una Mong Chat Application (10 minuto)

Ngayon, gumawa tayo ng Python application na gumagamit sa mga model na kakasimula lang natin.

#### Gawin ang Chat Script

Gumawa ng bagong file na pinangalanang `my_first_chat.py` (o gamitin ang ibinigay na sample):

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
> **Mga Kaugnay na Halimbawa**: Para sa mas advanced na paggamit, tingnan ang:
>
> - **Python Sample**: `Workshop/samples/session01/chat_bootstrap.py` - May kasamang streaming response at paghawak ng error
> - **Jupyter Notebook**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - Interaktibong bersyon na may detalyadong paliwanag

#### Subukan ang Iyong Chat Application

```powershell
# The SDK initializes Foundry Local and loads the catalog model.
# Just run your chat application
python my_first_chat.py
```

Alternatibo: Direktang gamitin ang mga ibinigay na sample

```powershell
# Try the complete sample with streaming support
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
```

O tingnan ang interaktibong notebook
Buksan ang workshop/notebooks/session01_chat_bootstrap.ipynb sa VS Code

Subukan ang mga halimbawang pag-uusap na ito:

- "Ano ang Microsoft Foundry Local?"
- "Maglista ng 3 pakinabang ng lokal na pagpapatakbo ng mga AI model"
- "Tulungan akong maunawaan ang edge AI"

## Mga Nagawa Mo

Binabati kita! Matagumpay mong nagawa ang mga sumusunod:

1. ✅ **Na-install ang Foundry Local** at natiyak na gumagana ito
2. ✅ **Sinimulan ang una mong AI model** (qwen3-0.6b) nang lokal
3. ✅ **Sumubok ng iba't ibang model** sa pamamagitan ng command line
4. ✅ **Gumawa ng chat application** na kumokonekta sa iyong lokal na AI
5. ✅ **Naranasan ang lokal na AI inference** nang hindi umaasa sa cloud

## Pag-unawa sa Nangyari

### Lokal na AI Inference

- Ganap na tumatakbo sa iyong computer ang mga AI model mo
- Walang ipinapadalang data sa cloud
- Lokal na ginagawa ang mga tugon gamit ang CPU mo/GPU
- Napapanatili ang privacy at seguridad

### Pamamahala ng Model

- `foundry run` nagda-download at nagsisimula ng mga model
- **Foundry Local SDK 2.5.0** sinisimulan ang manager, opsyonal na web service, at catalog model
- Naka-cache nang lokal ang mga model para magamit sa hinaharap
- Maaaring mag-download ng maraming model, pero karaniwang paisa-isa lamang ang pinapatakbo
- Awtomatikong pinamamahalaan ng serbisyo ang lifecycle ng mga model

### Mga Paraan ng SDK at CLI

- **Paraan ng CLI**: Manu-manong pamamahala ng model gamit ang `foundry run <model>`
- **Paraan ng SDK**: Simulan `FoundryLocalManager` gamit ang `Configuration`, pagkatapos ay i-download/at i-load ang isang catalog model
- **Rekomendasyon**: Gamitin ang SDK para sa mga application, at ang CLI para sa pagsubok at paggalugad

## Sanggunian sa mga Karaniwang Command

### Mahahalagang CLI Command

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

### Mga Rekomendasyon sa Model

- **qwen3-0.6b**: Maliit na panimulang model na kayang patakbuhin sa CPU
- **phi-4-mini**: Mas malaking model para sa pangkalahatang gamit
- **qwen2.5-0.5b**: Pinakamabilis na inference at kaunting paggamit ng memory
- **gpt-oss-20b**: Mas de-kalidad na mga tugon, nangangailangan ng mas maraming resource
- **qwen2.5-coder-0.5b**: In-optimize para sa programming at mga gawain sa code

## Pag-troubleshoot

### "Hindi makita ang Foundry command"

**Solusyon:**

```powershell
# Restart your terminal after installation
# Or manually add to PATH (Windows)
$env:PATH += ";C:\Program Files\Microsoft\FoundryLocal"
```

### "Hindi ma-load ang model"

**Solusyon:**

```powershell
# Check available system memory
foundry server status

# Try a smaller model first
foundry run qwen3-0.6b

# Check disk space for model downloads
# Models are stored in: %USERPROFILE%\.foundry\models (Windows)
```

### "Tinanggihan ang koneksyon sa localhost"

**Solusyon:**

```powershell
# Check if service is running
foundry server status

# Start service if needed
foundry server start

# Use the URL and port shown by `foundry server status`.
```

## Mga Susunod na Hakbang

### Mga Agarang Susunod na Gagawin

1. **Mag-eksperimento** gamit ang iba't ibang model at prompt
2. **Baguhin** ang chat application mo para sumubok ng iba't ibang model
3. **Gumawa** ng sarili mong mga prompt at subukan ang mga tugon
4. **Tuklasin** ang Sesyon 2: Paggawa ng mga RAG application

### Mas Advanced na Landas sa Pagkatuto

1. **Sesyon 2**: Gumawa ng mga AI solution gamit ang RAG (Retrieval-Augmented Generation)
2. **Sesyon 3**: Ihambing ang iba't ibang open-source model
3. **Sesyon 4**: Gumamit ng mga makabagong model
4. **Sesyon 5**: Gumawa ng mga multi-agent AI system

## Mga Environment Variable (Opsyonal)

Para sa mas advanced na paggamit, maaari mong itakda ang mga environment variable na ito:

| Variable | Layunin | Halimbawa |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | Default na model na gagamitin | `qwen3-0.6b` |
| `FOUNDRY_LOCAL_ENDPOINT` | I-override ang URL ng endpoint | `http://localhost:<port>/v1` |

Gumawa ng `.env` file sa direktoryo ng proyekto mo:
```
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
```

Palitan ang `<port>` ng port na ipinapakita ng `foundry server status`.

## Mga Karagdagang Resource

### Dokumentasyon

- [Sanggunian sa Foundry Local Python SDK](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/reference/reference-sdk?pivots=programming-language-python)
- [Gabay sa Pag-install ng Foundry Local](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)
- [Catalog ng Model](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/models)

### Sample Code

- **Python Sample ng Session01**: `Workshop/samples/session01/chat_bootstrap.py` - Kumpletong chat app na may streaming
- **Notebook ng Session01**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - Interaktibong tutorial
- [Sample 01 ng Module08](../Module08/samples/01/README.md) - Mabilis na pagsisimula sa REST Chat
- [Sample 02 ng Module08](../Module08/samples/02/README.md) - Integrasyon sa OpenAI SDK
- [Sample 03 ng Module08](../Module08/samples/03/README.md) - Pagtuklas at pag-benchmark ng mga model

### Komunidad

- [Mga Talakayan sa Foundry Local GitHub](https://github.com/microsoft/Foundry-Local/discussions)
- [Komunidad ng Azure AI](https://techcommunity.microsoft.com/category/artificialintelligence)

---

**Tagal ng Sesyon**: 30 minutong hands-on + 15 minutong Q&A
**Antas ng Kahirapan**: Baguhan
**Mga Kinakailangan**: Windows 11/macOS 11+, Python 3.11+, access ng Admin

## Halimbawang Sitwasyon sa Workshop

### Konteksto sa Tunay na Mundo

**Sitwasyon**: Kailangang suriin ng isang enterprise IT team ang AI inference sa device para maproseso ang sensitibong feedback ng mga empleyado nang hindi ipinapadala ang data sa mga panlabas na serbisyo.

**Layunin Mo**: Ipakita na makapagbibigay ang mga lokal na AI model ng de-kalidad na tugon sa loob ng wala pang isang segundo habang napapanatili ang kumpletong privacy ng data.

### Mga Prompt na Susubukan

Gamitin ang mga prompt na ito para patunayan ang iyong setup:

```json
[
    "List two benefits of local inference.",
    "Summarize why keeping data on device improves privacy.",
    "Give one trade-off when choosing a small model over a large model."
]
```

### Pamantayan ng Tagumpay

- ✅ Nakakatanggap ng tugon ang lahat ng prompt sa loob ng wala pang 2 segundo
- ✅ Walang data na lumalabas sa iyong lokal na computer
- ✅ May kaugnayan at nakatutulong ang mga tugon
- ✅ Maayos na gumagana ang iyong chat application

Tinitiyak ng pagpapatunay na ito na handa na ang iyong Foundry Local setup para sa mga advanced na workshop sa Sesyon 2-6.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->