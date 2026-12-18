# Session 1: Kom igång med Foundry Local

## Sammanfattning

Lär dig installera, konfigurera och köra dina första AI-modeller med Microsoft Foundry Local. Den här praktiska sessionen ger en stegvis introduktion till lokal inferens, från installation till att bygga ditt första chattprogram med modeller som Phi-4, Qwen och DeepSeek.

**Versionsstatus:** Foundry Local är en GA-produkt, men det aktuella Python SDK-
paketet klassificeras som Alpha på PyPI och CLI är en förhandsversion. Den här workshopen
använder det aktuella SDK-paketet i sina exempel. Kontrollera [paketstatusen](https://pypi.org/project/foundry-local-sdk/)
och [CLI-livscykeln](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
innan du använder dessa gränssnitt i produktion.

## Lärandemål

När den här sessionen är slut kommer du att kunna:

- **Installera och konfigurera**: Konfigurera Foundry Local och verifiera installationen på rätt sätt
- **Bemästra CLI-åtgärder**: Använda Foundry Local CLI för modellhantering och distribution
- **Köra din första modell**: Distribuera en lokal AI-modell och interagera med den
- **Bygga ett chattprogram**: Skapa ett enkelt chattprogram med Foundry Local Python SDK
- **Förstå lokal AI**: Förstå grunderna i lokal inferens och modellhantering

## Förutsättningar

### Systemkrav

- **Windows**: Windows 11 (22H2 eller senare) ELLER **macOS**: macOS 11+ (begränsat stöd)
- **RAM**: Minst 8 GB, 16 GB+ rekommenderas
- **Lagringsutrymme**: 10 GB+ ledigt utrymme för modeller
- **Python**: Version 3.11 eller senare installerad
- **Administratörsåtkomst**: Administratörsbehörighet krävs för installation

### Utvecklingsmiljö

- Visual Studio Code med Python-tillägget (rekommenderas)
- Åtkomst till kommandoraden (PowerShell på Windows, Terminal på macOS)
- Git för att klona databaser (valfritt)

## Workshopens upplägg (30 minuter)

### Steg 1: Installera Foundry Local (5 minuter)

#### Installation på Windows

Installera Foundry Local med Windows pakethanterare:

```powershell
# Install via winget (recommended)
winget install Microsoft.FoundryLocal
```

Alternativ: Ladda ned direkt från [Microsoft Learn](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)

#### Installation på macOS (Begränsat stöd)

> [!NOTE]
> Stödet för macOS är för närvarande i förhandsversion. Se den officiella dokumentationen för den senaste informationen om tillgänglighet.

Om det är tillgängligt installerar du med Homebrew:

```bash
# If Homebrew formula is available
brew update
brew install foundry-local

# Or manual download (check official docs for latest)
curl -L -o foundry-local.tar.gz "https://download.microsoft.com/foundry-local/latest/macos/foundry-local.tar.gz"
tar -xzf foundry-local.tar.gz
sudo ./install.sh
```

**Alternativ för macOS-användare:**
- Använd en virtuell Windows 11-dator (Parallels/UTM) och följ stegen för Windows
- Kör i en container om det är tillgängligt och konfigurera `FOUNDRY_LOCAL_ENDPOINT`

### Steg 2: Verifiera installationen (3 minuter)

Starta om terminalen efter installationen och kontrollera att Foundry Local fungerar:

```powershell
# Check if Foundry Local is installed correctly
foundry --version

# View available commands
foundry --help
```

Förväntade utdata bör visa versionsinformation och tillgängliga kommandon.

### Steg 3: Konfigurera Python-miljön (5 minuter)

Skapa en separat Python-miljö för den här workshopen:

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

### Steg 4: Kör din första modell (7 minuter)

Nu kör vi vår första AI-modell lokalt!

#### Börja med Phi-4 Mini (Rekommenderad första modell)

```powershell
# Download and start qwen3-0.6b (small CPU model)
foundry run qwen3-0.6b

# Test the model with a simple prompt
foundry complete qwen3-0.6b "Hello, introduce yourself in one sentence"
```

> [!TIP]
> Det här kommandot laddar ned modellen (första gången) och startar Foundry Local-tjänsten automatiskt.

#### Kontrollera vad som körs

```powershell
# List available models (shows downloaded models)
foundry model list

# Check service status
foundry server status

# See what models are cached locally
foundry cache list
```

#### Prova olika modeller

När phi-4-mini fungerar kan du prova andra modeller:

```powershell
# Larger model with better capabilities
foundry complete gpt-oss-20b "Explain edge AI in simple terms"

# Fast, efficient model
foundry complete qwen2.5-0.5b "What are the benefits of local AI inference?"
```

### Steg 5: Bygg ditt första chattprogram (10 minuter)

Nu skapar vi ett Python-program som använder modellerna vi just startade.

#### Skapa chattskriptet

Skapa en ny fil med namnet `my_first_chat.py` (eller använd det medföljande exemplet):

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
> **Relaterade exempel**: Mer avancerad användning finns i:
>
> - **Python-exempel**: `Workshop/samples/session01/chat_bootstrap.py` – Innehåller strömmande svar och felhantering
> - **Jupyter Notebook**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` – Interaktiv version med detaljerade förklaringar

#### Testa chattprogrammet

```powershell
# The SDK initializes Foundry Local and loads the catalog model.
# Just run your chat application
python my_first_chat.py
```

Alternativ: Använd de medföljande exemplen direkt

```powershell
# Try the complete sample with streaming support
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
```

Eller utforska den interaktiva notebooken
Öppna workshopens/notebooks/session01_chat_bootstrap.ipynb i VS Code

Prova följande exempelsamtal:

- ”Vad är Microsoft Foundry Local?”
- ”Nämn tre fördelar med att köra AI-modeller lokalt”
- ”Hjälp mig att förstå edge-AI”

## Det här har du åstadkommit

Grattis! Du har nu:

1. ✅ **Installerat Foundry Local** och verifierat att det fungerar
2. ✅ **Startat din första AI-modell** (qwen3-0.6b) lokalt
3. ✅ **Testat olika modeller** via kommandoraden
4. ✅ **Byggt ett chattprogram** som ansluter till din lokala AI
5. ✅ **Provat lokal AI-inferens** utan beroenden av molnet

## Förstå vad som hände

### Lokal AI-inferens

- AI-modellerna körs helt och hållet på din dator
- Inga data skickas till molnet
- Svar genereras lokalt med hjälp av processorn/GPU:n
- Sekretess och säkerhet upprätthålls

### Modellhantering

- `foundry run` laddar ned och startar modeller
- **Foundry Local SDK 2.5.0** initierar hanteraren, en valfri webbtjänst och katalogmodellen
- Modeller cachelagras lokalt för framtida användning
- Flera modeller kan laddas ned, men vanligtvis körs bara en åt gången
- Tjänsten hanterar automatiskt modellernas livscykel

### SDK- jämfört med CLI-metoder

- **CLI-metoden**: Manuell modellhantering med `foundry run <model>`
- **SDK-metoden**: Initiera `FoundryLocalManager` med `Configuration`, och ladda sedan ned/och läs in en katalogmodell
- **Rekommendation**: Använd SDK för program och CLI för testning och utforskning

## Referens för vanliga kommandon

### Viktiga CLI-kommandon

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

### Modellrekommendationer

- **qwen3-0.6b**: Liten startmodell som kan köras på processorn
- **phi-4-mini**: Större modell för allmän användning
- **qwen2.5-0.5b**: Snabbast inferens och minimal minnesanvändning
- **gpt-oss-20b**: Svar av högre kvalitet, kräver mer resurser
- **qwen2.5-coder-0.5b**: Optimerad för programmering och koduppgifter

## Felsökning

### ”Kommandot Foundry hittades inte”

**Lösning:**

```powershell
# Restart your terminal after installation
# Or manually add to PATH (Windows)
$env:PATH += ";C:\Program Files\Microsoft\FoundryLocal"
```

### ”Modellen kunde inte läsas in”

**Lösning:**

```powershell
# Check available system memory
foundry server status

# Try a smaller model first
foundry run qwen3-0.6b

# Check disk space for model downloads
# Models are stored in: %USERPROFILE%\.foundry\models (Windows)
```

### ”Anslutningen till localhost nekades”

**Lösning:**

```powershell
# Check if service is running
foundry server status

# Start service if needed
foundry server start

# Use the URL and port shown by `foundry server status`.
```

## Nästa steg

### Nästa steg direkt

1. **Experimentera** med olika modeller och uppmaningar
2. **Ändra** chattprogrammet så att det provar olika modeller
3. **Skapa** egna uppmaningar och testa svaren
4. **Utforska** Session 2: Bygga RAG-program

### Avancerad inlärningsväg

1. **Session 2**: Bygg AI-lösningar med RAG (generering med förstärkt hämtning)
2. **Session 3**: Jämför olika modeller med öppen källkod
3. **Session 4**: Arbeta med banbrytande modeller
4. **Session 5**: Bygg AI-system med flera agenter

## Miljövariabler (Valfritt)

För mer avancerad användning kan du ange följande miljövariabler:

| Variabel | Syfte | Exempel |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | Standardmodell som ska användas | `qwen3-0.6b` |
| `FOUNDRY_LOCAL_ENDPOINT` | Åsidosätt URL för slutpunkt | `http://localhost:<port>/v1` |

Skapa en `.env` fil i projektkatalogen:
```
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
```

Ersätt `<port>` med den port som visas av `foundry server status`.

## Ytterligare resurser

### Dokumentation

- [Referens för Foundry Local Python SDK](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/reference/reference-sdk?pivots=programming-language-python)
- [Installationsguide för Foundry Local](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)
- [Modellkatalog](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/models)

### Exempelkod

- **Python-exempel för Session01**: `Workshop/samples/session01/chat_bootstrap.py` – Komplett chattprogram med strömning
- **Notebook för Session01**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` – Interaktiv handledning
- [Exempel 01 för Module08](../Module08/samples/01/README.md) – Snabbstart för REST-chatt
- [Exempel 02 för Module08](../Module08/samples/02/README.md) – OpenAI SDK-integrering
- [Exempel 03 för Module08](../Module08/samples/03/README.md) – Modellidentifiering och prestandamätning

### Community

- [Foundry Local-diskussioner på GitHub](https://github.com/microsoft/Foundry-Local/discussions)
- [Azure AI-communityn](https://techcommunity.microsoft.com/category/artificialintelligence)

---

**Sessionslängd**: 30 minuter praktiskt arbete + 15 minuter frågor och svar
**Svårighetsgrad**: Nybörjare
**Förutsättningar**: Windows 11/macOS 11+, Python 3.11+, administratörsåtkomst

## Exempelscenario för workshopen

### Verklighetsnära sammanhang

**Scenario**: Ett IT-team på ett företag behöver utvärdera AI-inferens på enheten för att bearbeta känslig feedback från anställda utan att skicka data till externa tjänster.

**Ditt mål**: Visa att lokala AI-modeller kan ge svar av god kvalitet med en svarstid på under en sekund, samtidigt som fullständig datasekretess upprätthålls.

### Testuppmaningar

Använd dessa uppmaningar för att verifiera konfigurationen:

```json
[
    "List two benefits of local inference.",
    "Summarize why keeping data on device improves privacy.",
    "Give one trade-off when choosing a small model over a large model."
]
```

### Kriterier för godkänt resultat

- ✅ Alla uppmaningar får svar på mindre än två sekunder
- ✅ Inga data lämnar din lokala dator
- ✅ Svaren är relevanta och användbara
- ✅ Chattprogrammet fungerar smidigt

Den här valideringen säkerställer att Foundry Local-konfigurationen är redo för de avancerade workshopparna i session 2–6.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->