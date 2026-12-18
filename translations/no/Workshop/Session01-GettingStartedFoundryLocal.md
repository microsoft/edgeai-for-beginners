# Økt 1: Kom i gang med Foundry Local

## Sammendrag

Lær å installere, konfigurere og kjøre dine første AI-modeller med Microsoft Foundry Local. Denne praktiske økten gir en trinnvis introduksjon til lokal inferens, fra installasjon til bygging av din første chat-applikasjon med modeller som Phi-4, Qwen og DeepSeek.

**Utgivelsesstatus:** Foundry Local er et GA-produkt, men den gjeldende Python SDK
-pakken er klassifisert som Alpha på PyPI, og CLI er i forhåndsversjon. Denne workshopen
bruker den gjeldende SDK-pakken i eksemplene; sjekk [pakkestatusen](https://pypi.org/project/foundry-local-sdk/)
og [livssyklusen til CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
før du bruker disse grensesnittene i produksjon.

## Læringsmål

Når denne økten er ferdig, vil du kunne:

- **Installere og konfigurere**: Konfigurere Foundry Local og kontrollere at installasjonen er riktig
- **Bli kjent med CLI-operasjoner**: Bruke Foundry Local CLI til modelladministrasjon og distribusjon
- **Kjøre din første modell**: Distribuere og bruke en lokal AI-modell
- **Bygge en chat-app**: Opprette en enkel chat-applikasjon med Foundry Local Python SDK
- **Forstå lokal AI**: Forstå grunnleggende lokal inferens og modelladministrasjon

## Forutsetninger

### Systemkrav

- **Windows**: Windows 11 (22H2 eller nyere) ELLER **macOS**: macOS 11+ (begrenset støtte)
- **RAM**: Minst 8 GB, 16 GB+ anbefales
- **Lagring**: Minst 10 GB ledig plass til modeller
- **Python**: 3.11 eller nyere installert
- **Administratortilgang**: Administratorrettigheter for installasjon

### Utviklingsmiljø

- Visual Studio Code med Python-utvidelsen (anbefales)
- Kommandolinjetilgang (PowerShell på Windows, Terminal på macOS)
- Git for kloning av repositorier (valgfritt)

## Workshopforløp (30 minutter)

### Trinn 1: Installer Foundry Local (5 minutter)

#### Installasjon på Windows

Installer Foundry Local med Windows-pakkebehandleren:

```powershell
# Install via winget (recommended)
winget install Microsoft.FoundryLocal
```

Alternativt: Last ned direkte fra [Microsoft Learn](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)

#### Installasjon på macOS (Begrenset støtte)

> [!NOTE]
> Støtte for macOS er for øyeblikket i forhåndsversjon. Se den offisielle dokumentasjonen for siste nytt om tilgjengelighet.

Hvis det er tilgjengelig, installerer du med Homebrew:

```bash
# If Homebrew formula is available
brew update
brew install foundry-local

# Or manual download (check official docs for latest)
curl -L -o foundry-local.tar.gz "https://download.microsoft.com/foundry-local/latest/macos/foundry-local.tar.gz"
tar -xzf foundry-local.tar.gz
sudo ./install.sh
```

**Alternativ for macOS-brukere:**
- Bruk en Windows 11-VM (Parallels/UTM) og følg trinnene for Windows
- Kjør i en container hvis det er tilgjengelig, og konfigurer `FOUNDRY_LOCAL_ENDPOINT`

### Trinn 2: Bekreft installasjonen (3 minutter)

Start terminalen på nytt etter installasjonen, og bekreft at Foundry Local fungerer:

```powershell
# Check if Foundry Local is installed correctly
foundry --version

# View available commands
foundry --help
```

Forventet resultat viser versjonsinformasjon og tilgjengelige kommandoer.

### Trinn 3: Konfigurer Python-miljøet (5 minutter)

Opprett et eget Python-miljø for denne workshopen:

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

### Trinn 4: Kjør din første modell (7 minutter)

Nå skal vi kjøre vår første AI-modell lokalt!

#### Begynn med Phi-4 Mini (Anbefalt første modell)

```powershell
# Download and start qwen3-0.6b (small CPU model)
foundry run qwen3-0.6b

# Test the model with a simple prompt
foundry complete qwen3-0.6b "Hello, introduce yourself in one sentence"
```

> [!TIP]
> Denne kommandoen laster ned modellen (første gang) og starter Foundry Local-tjenesten automatisk.

#### Se hva som kjører

```powershell
# List available models (shows downloaded models)
foundry model list

# Check service status
foundry server status

# See what models are cached locally
foundry cache list
```

#### Prøv andre modeller

Når phi-4-mini fungerer, kan du prøve andre modeller:

```powershell
# Larger model with better capabilities
foundry complete gpt-oss-20b "Explain edge AI in simple terms"

# Fast, efficient model
foundry complete qwen2.5-0.5b "What are the benefits of local AI inference?"
```

### Trinn 5: Bygg din første chat-applikasjon (10 minutter)

Nå skal vi lage en Python-applikasjon som bruker modellene vi nettopp startet.

#### Opprett chat-skriptet

Opprett en ny fil med navnet `my_first_chat.py` (eller bruk det medfølgende eksemplet):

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
> **Relaterte eksempler**: Se følgende for mer avansert bruk:
>
> - **Python-eksempel**: `Workshop/samples/session01/chat_bootstrap.py` – Inkluderer strømming av svar og feilhåndtering
> - **Jupyter-notatblokk**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` – Interaktiv versjon med detaljerte forklaringer

#### Test chat-applikasjonen

```powershell
# The SDK initializes Foundry Local and loads the catalog model.
# Just run your chat application
python my_first_chat.py
```

Alternativt: Bruk de medfølgende eksemplene direkte

```powershell
# Try the complete sample with streaming support
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
```

Eller utforsk den interaktive notatblokken
Åpne workshopens/notatbøker/session01_chat_bootstrap.ipynb i VS Code

Prøv disse eksempelsamtalene:

- «Hva er Microsoft Foundry Local?»
- «List opp tre fordeler ved å kjøre AI-modeller lokalt»
- «Hjelp meg med å forstå edge-AI»

## Dette har du oppnådd

Gratulerer! Du har nå:

1. ✅ **Installert Foundry Local** og bekreftet at det fungerer
2. ✅ **Startet din første AI-modell** (qwen3-0.6b) lokalt
3. ✅ **Testet ulike modeller** via kommandolinjen
4. ✅ **Bygget en chat-applikasjon** som kobler til din lokale AI
5. ✅ **Prøvd lokal AI-inferens** uten avhengigheter av skyen

## Forstå hva som skjedde

### Lokal AI-inferens

- AI-modellene kjører utelukkende på datamaskinen din
- Ingen data sendes til skyen
- Svar genereres lokalt ved hjelp av CPU-en/GPU
- Personvernet og sikkerheten ivaretas

### Modelladministrasjon

- `foundry run` laster ned og starter modeller
- **Foundry Local SDK 2.5.0** initialiserer behandleren, den valgfrie webtjenesten og katalogmodellen
- Modeller lagres lokalt for fremtidig bruk
- Flere modeller kan lastes ned, men vanligvis kjører bare én om gangen
- Tjenesten administrerer modellens livssyklus automatisk

### SDK- og CLI-tilnærminger

- **CLI-tilnærming**: Manuell modelladministrasjon med `foundry run <model>`
- **SDK-tilnærming**: Initialiser `FoundryLocalManager` med `Configuration`, og last deretter ned/en katalogmodell
- **Anbefaling**: Bruk SDK for applikasjoner og CLI til testing og utforsking

## Referanse for vanlige kommandoer

### Viktige CLI-kommandoer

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

### Modellanbefalinger

- **qwen3-0.6b**: Liten startmodell som kan kjøres på CPU
- **phi-4-mini**: Større modell for generell bruk
- **qwen2.5-0.5b**: Raskest inferens, minimalt minneforbruk
- **gpt-oss-20b**: Svar av høyere kvalitet, krever mer ressurser
- **qwen2.5-coder-0.5b**: Optimalisert for programmering og kodeoppgaver

## Feilsøking

### «Fant ikke Foundry-kommandoen»

**Løsning:**

```powershell
# Restart your terminal after installation
# Or manually add to PATH (Windows)
$env:PATH += ";C:\Program Files\Microsoft\FoundryLocal"
```

### «Modellen kunne ikke lastes inn»

**Løsning:**

```powershell
# Check available system memory
foundry server status

# Try a smaller model first
foundry run qwen3-0.6b

# Check disk space for model downloads
# Models are stored in: %USERPROFILE%\.foundry\models (Windows)
```

### «Tilkobling avvist på localhost»

**Løsning:**

```powershell
# Check if service is running
foundry server status

# Start service if needed
foundry server start

# Use the URL and port shown by `foundry server status`.
```

## Neste trinn

### Neste handlinger

1. **Eksperimenter** med ulike modeller og ledetekster
2. **Endre** chat-applikasjonen for å prøve ulike modeller
3. **Lag** dine egne ledetekster og test svarene
4. **Utforsk** Økt 2: Bygging av RAG-applikasjoner

### Videre læringsløp

1. **Økt 2**: Bygg AI-løsninger med RAG (generering med utvidet informasjonsinnhenting)
2. **Økt 3**: Sammenlign ulike modeller med åpen kildekode
3. **Økt 4**: Jobb med banebrytende modeller
4. **Økt 5**: Bygg AI-systemer med flere agenter

## Miljøvariabler (Valgfritt)

For mer avansert bruk kan du angi disse miljøvariablene:

| Variabel | Formål | Eksempel |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | Standardmodell som skal brukes | `qwen3-0.6b` |
| `FOUNDRY_LOCAL_ENDPOINT` | Overstyr URL-adressen til endepunktet | `http://localhost:<port>/v1` |

Opprett en `.env` fil i prosjektkatalogen:
```
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
```

Erstatt `<port>` med porten som vises av `foundry server status`.

## Flere ressurser

### Dokumentasjon

- [Referanse for Foundry Local Python SDK](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/reference/reference-sdk?pivots=programming-language-python)
- [Installasjonsveiledning for Foundry Local](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)
- [Modellkatalog](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/models)

### Eksempelkode

- **Session01 Python-eksempel**: `Workshop/samples/session01/chat_bootstrap.py` – Komplett chat-app med strømming
- **Session01-notatblokk**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` – Interaktiv veiledning
- [Module08 Sample 01](../Module08/samples/01/README.md) – Hurtigstart for REST-chat
- [Module08 Sample 02](../Module08/samples/02/README.md) – OpenAI SDK-integrasjon
- [Module08 Sample 03](../Module08/samples/03/README.md) – Modelloppdagelse og sammenligning

### Fellesskap

- [Foundry Local-diskusjoner på GitHub](https://github.com/microsoft/Foundry-Local/discussions)
- [Azure AI-fellesskapet](https://techcommunity.microsoft.com/category/artificialintelligence)

---

**Varighet**: 30 minutter praktisk arbeid + 15 minutter spørsmål og svar
**Vanskelighetsgrad**: Nybegynner
**Forutsetninger**: Windows 11/macOS 11+, Python 3.11+, administratortilgang

## Eksempelscenario for workshopen

### Kontekst fra virkeligheten

**Scenario**: Et IT-team i en virksomhet må evaluere AI-inferens på enheten for å behandle sensitive tilbakemeldinger fra ansatte uten å sende data til eksterne tjenester.

**Målet ditt**: Demonstrer at lokale AI-modeller kan gi svar av god kvalitet med under ett sekunds forsinkelse, samtidig som personvernet ivaretas fullt ut.

### Testledetekster

Bruk disse ledetekstene til å validere oppsettet:

```json
[
    "List two benefits of local inference.",
    "Summarize why keeping data on device improves privacy.",
    "Give one trade-off when choosing a small model over a large model."
]
```

### Suksesskriterier

- ✅ Alle ledetekstene får svar på under 2 sekunder
- ✅ Ingen data forlater den lokale maskinen
- ✅ Svarene er relevante og nyttige
- ✅ Chat-applikasjonen fungerer problemfritt

Denne valideringen sikrer at Foundry Local-oppsettet er klart for de avanserte workshopene i økt 2–6.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->