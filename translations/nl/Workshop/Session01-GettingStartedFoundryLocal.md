# Sessie 1: Aan de slag met Foundry Local

## Samenvatting

Leer AI-modellen te installeren, configureren en uit te voeren met Microsoft Foundry Local. In deze praktische sessie maak je stap voor stap kennis met lokale inferentie, van de installatie tot het bouwen van je eerste chattoepassing met modellen zoals Phi-4, Qwen en DeepSeek.

**Release status:** Foundry Local is een GA-product, maar het huidige Python SDK
-pakket is op PyPI geclassificeerd als Alpha en de CLI is Preview. Deze workshop
gebruikt het huidige SDK-pakket voor de voorbeelden; controleer de [pakketstatus](https://pypi.org/project/foundry-local-sdk/)
en [levenscyclus van de CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
voordat je deze interfaces in productie gebruikt.

## Leerdoelen

Na afloop van deze sessie kun je:

- **Installeren en configureren**: Foundry Local instellen en de installatie correct verifiëren
- **CLI-bewerkingen beheersen**: De Foundry Local CLI gebruiken voor modelbeheer en implementatie
- **Je eerste model uitvoeren**: Een lokaal AI-model succesvol implementeren en ermee communiceren
- **Een chatapp bouwen**: Een eenvoudige chattoepassing maken met de Foundry Local Python SDK
- **Lokale AI begrijpen**: De basisprincipes van lokale inferentie en modelbeheer begrijpen

## Vereisten

### Systeemvereisten

- **Windows**: Windows 11 (22H2 of hoger) OF **macOS**: macOS 11+ (beperkte ondersteuning)
- **RAM**: Minimaal 8 GB, 16 GB+ aanbevolen
- **Opslagruimte**: 10 GB+ vrije ruimte voor modellen
- **Python**: 3.11 of hoger geïnstalleerd
- **Beheerdersrechten**: Beheerdersrechten voor de installatie

### Ontwikkelomgeving

- Visual Studio Code met de Python-extensie (aanbevolen)
- Toegang tot de opdrachtregel (PowerShell op Windows, Terminal op macOS)
- Git om opslagplaatsen te klonen (optioneel)

## Workshopverloop (30 minuten)

### Stap 1: Foundry Local installeren (5 minuten)

#### Installatie op Windows

Installeer Foundry Local met de pakketbeheerder van Windows:

```powershell
# Install via winget (recommended)
winget install Microsoft.FoundryLocal
```

Alternatief: download rechtstreeks van [Microsoft Learn](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)

#### Installatie op macOS (Beperkte ondersteuning)

> [!NOTE]
> Ondersteuning voor macOS is momenteel in preview. Raadpleeg de officiële documentatie voor de meest recente beschikbaarheid.

Installeer indien beschikbaar met Homebrew:

```bash
# If Homebrew formula is available
brew update
brew install foundry-local

# Or manual download (check official docs for latest)
curl -L -o foundry-local.tar.gz "https://download.microsoft.com/foundry-local/latest/macos/foundry-local.tar.gz"
tar -xzf foundry-local.tar.gz
sudo ./install.sh
```

**Alternatief voor macOS-gebruikers:**
- Gebruik een Windows 11-VM (Parallels/UTM) en volg de stappen voor Windows
- Voer het indien beschikbaar uit in een container en configureer het `FOUNDRY_LOCAL_ENDPOINT`

### Stap 2: De installatie verifiëren (3 minuten)

Start na de installatie je terminal opnieuw en controleer of Foundry Local werkt:

```powershell
# Check if Foundry Local is installed correctly
foundry --version

# View available commands
foundry --help
```

De verwachte uitvoer toont versiegegevens en beschikbare opdrachten.

### Stap 3: De Python-omgeving instellen (5 minuten)

Maak een aparte Python-omgeving voor deze workshop:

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

### Stap 4: Je eerste model uitvoeren (7 minuten)

Laten we nu ons eerste AI-model lokaal uitvoeren!

#### Begin met Phi-4 Mini (Aanbevolen eerste model)

```powershell
# Download and start qwen3-0.6b (small CPU model)
foundry run qwen3-0.6b

# Test the model with a simple prompt
foundry complete qwen3-0.6b "Hello, introduce yourself in one sentence"
```

> [!TIP]
> Met deze opdracht wordt het model gedownload (de eerste keer) en wordt de Foundry Local-service automatisch gestart.

#### Controleren wat er wordt uitgevoerd

```powershell
# List available models (shows downloaded models)
foundry model list

# Check service status
foundry server status

# See what models are cached locally
foundry cache list
```

#### Andere modellen uitproberen

Zodra phi-4-mini werkt, kun je met andere modellen experimenteren:

```powershell
# Larger model with better capabilities
foundry complete gpt-oss-20b "Explain edge AI in simple terms"

# Fast, efficient model
foundry complete qwen2.5-0.5b "What are the benefits of local AI inference?"
```

### Stap 5: Je eerste chattoepassing bouwen (10 minuten)

Laten we nu een Python-toepassing maken die de modellen gebruikt die we zojuist hebben gestart.

#### Het chatscript maken

Maak een nieuw bestand met de naam `my_first_chat.py` (of gebruik het meegeleverde voorbeeld):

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
> **Gerelateerde voorbeelden**: Zie voor geavanceerder gebruik:
>
> - **Python-voorbeeld**: `Workshop/samples/session01/chat_bootstrap.py` - Bevat streamingreacties en foutafhandeling
> - **Jupyter-notebook**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - Interactieve versie met gedetailleerde uitleg

#### Je chattoepassing testen

```powershell
# The SDK initializes Foundry Local and loads the catalog model.
# Just run your chat application
python my_first_chat.py
```

Alternatief: gebruik de meegeleverde voorbeelden rechtstreeks

```powershell
# Try the complete sample with streaming support
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
```

Of verken het interactieve notebook
Open de workshop/notebooks/session01_chat_bootstrap.ipynb in VS Code

Probeer deze voorbeeldgesprekken:

- "Wat is Microsoft Foundry Local?"
- "Noem 3 voordelen van AI-modellen lokaal uitvoeren"
- "Help me edge-AI te begrijpen"

## Wat je hebt bereikt

Gefeliciteerd! Je hebt met succes:

1. ✅ **Foundry Local geïnstalleerd** en gecontroleerd of het werkt
2. ✅ **Je eerste AI-model gestart** (qwen3-0.6b) lokaal
3. ✅ **Verschillende modellen getest** via de opdrachtregel
4. ✅ **Een chattoepassing gebouwd** die verbinding maakt met je lokale AI
5. ✅ **Lokale AI-inferentie ervaren** zonder afhankelijk te zijn van de cloud

## Begrijpen wat er is gebeurd

### Lokale AI-inferentie

- Je AI-modellen draaien volledig op je computer
- Er worden geen gegevens naar de cloud verzonden
- Reacties worden lokaal gegenereerd met je CPU/GPU
- Privacy en beveiliging blijven gewaarborgd

### Modelbeheer

- `foundry run` downloadt modellen en start ze
- **Foundry Local SDK 2.5.0** initialiseert de manager, de optionele webservice en het catalogusmodel
- Modellen worden lokaal in de cache opgeslagen voor toekomstig gebruik
- Je kunt meerdere modellen downloaden, maar doorgaans wordt er slechts één tegelijk uitgevoerd
- De service beheert de levenscyclus van modellen automatisch

### SDK- versus CLI-aanpak

- **CLI-aanpak**: Handmatig modelbeheer met `foundry run <model>`
- **SDK-aanpak**: Initialiseer `FoundryLocalManager` met `Configuration`, download vervolgens/een catalogusmodel en laad het
- **Aanbeveling**: Gebruik de SDK voor toepassingen en de CLI voor testen en verkennen

## Overzicht van veelgebruikte opdrachten

### Essentiële CLI-opdrachten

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

### Modelaanbevelingen

- **qwen3-0.6b**: Klein startmodel dat op de CPU kan draaien
- **phi-4-mini**: Groter model voor algemene doeleinden
- **qwen2.5-0.5b**: Snelste inferentie, minimaal geheugengebruik
- **gpt-oss-20b**: Reacties van hogere kwaliteit; vereist meer resources
- **qwen2.5-coder-0.5b**: Geoptimaliseerd voor programmeren en codetaken

## Problemen oplossen

### "Opdracht Foundry niet gevonden"

**Oplossing:**

```powershell
# Restart your terminal after installation
# Or manually add to PATH (Windows)
$env:PATH += ";C:\Program Files\Microsoft\FoundryLocal"
```

### "Model kan niet worden geladen"

**Oplossing:**

```powershell
# Check available system memory
foundry server status

# Try a smaller model first
foundry run qwen3-0.6b

# Check disk space for model downloads
# Models are stored in: %USERPROFILE%\.foundry\models (Windows)
```

### "Verbinding geweigerd op localhost"

**Oplossing:**

```powershell
# Check if service is running
foundry server status

# Start service if needed
foundry server start

# Use the URL and port shown by `foundry server status`.
```

## Volgende stappen

### Directe vervolgstappen

1. **Experimenteer** met verschillende modellen en prompts
2. **Pas** je chattoepassing aan om verschillende modellen uit te proberen
3. **Maak** je eigen prompts en test de reacties
4. **Verken** Sessie 2: RAG-toepassingen bouwen

### Geavanceerd leertraject

1. **Sessie 2**: AI-oplossingen bouwen met RAG (Retrieval-Augmented Generation)
2. **Sessie 3**: Verschillende opensourcemodellen vergelijken
3. **Sessie 4**: Werken met geavanceerde modellen
4. **Sessie 5**: AI-systemen met meerdere agents bouwen

## Omgevingsvariabelen (Optioneel)

Voor geavanceerder gebruik kun je deze omgevingsvariabelen instellen:

| Variabele | Doel | Voorbeeld |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | Standaardmodel om te gebruiken | `qwen3-0.6b` |
| `FOUNDRY_LOCAL_ENDPOINT` | URL van het eindpunt overschrijven | `http://localhost:<port>/v1` |

Maak een `.env` bestand in de projectmap:
```
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
```

Vervang `<port>` door de poort die wordt weergegeven door `foundry server status`.

## Aanvullende informatiebronnen

### Documentatie

- [Naslaginformatie voor de Foundry Local Python SDK](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/reference/reference-sdk?pivots=programming-language-python)
- [Installatiehandleiding voor Foundry Local](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)
- [Modelcatalogus](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/models)

### Voorbeeldcode

- **Python-voorbeeld voor Sessie 01**: `Workshop/samples/session01/chat_bootstrap.py` - Complete chatapp met streaming
- **Notebook voor Sessie 01**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - Interactieve zelfstudie
- [Module08-voorbeeld 01](../Module08/samples/01/README.md) - Snelstartgids voor REST-chat
- [Module08-voorbeeld 02](../Module08/samples/02/README.md) - Integratie met de OpenAI SDK
- [Module08-voorbeeld 03](../Module08/samples/03/README.md) - Modellen ontdekken en benchmarken

### Community

- [GitHub-discussies over Foundry Local](https://github.com/microsoft/Foundry-Local/discussions)
- [Azure AI-community](https://techcommunity.microsoft.com/category/artificialintelligence)

---

**Duur van de sessie**: 30 minuten praktijk + 15 minuten vragen en antwoorden
**Moeilijkheidsgraad**: Beginner
**Vereisten**: Windows 11/macOS 11+, Python 3.11+, beheerdersrechten

## Voorbeeldscenario voor de workshop

### Praktijksituatie

**Scenario**: Een IT-team van een bedrijf wil AI-inferentie op apparaten evalueren voor het verwerken van gevoelige feedback van medewerkers, zonder gegevens naar externe services te sturen.

**Je doel**: Aantonen dat lokale AI-modellen kwalitatief goede reacties kunnen geven met een latentie van minder dan een seconde, terwijl de privacy van gegevens volledig behouden blijft.

### Testprompts

Gebruik deze prompts om je configuratie te valideren:

```json
[
    "List two benefits of local inference.",
    "Summarize why keeping data on device improves privacy.",
    "Give one trade-off when choosing a small model over a large model."
]
```

### Succescriteria

- ✅ Alle prompts krijgen binnen 2 seconden een reactie
- ✅ Er verlaten geen gegevens je lokale computer
- ✅ De reacties zijn relevant en behulpzaam
- ✅ Je chattoepassing werkt soepel

Met deze validatie weet je zeker dat je Foundry Local-configuratie klaar is voor de geavanceerde workshops in sessies 2-6.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->