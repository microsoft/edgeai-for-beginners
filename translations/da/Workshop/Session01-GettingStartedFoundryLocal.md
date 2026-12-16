# Session 1: Kom godt i gang med Foundry Local

## Resumé

Lær at installere, konfigurere og køre dine første AI-modeller med Microsoft Foundry Local. Denne praktiske session giver en trinvis introduktion til lokal inferens, fra installation til opbygning af din første chatapplikation med modeller som Phi-4, Qwen og DeepSeek.

**Udgivelsesstatus:** Foundry Local er et GA-produkt, men den aktuelle Python SDK
pakke er klassificeret som Alpha på PyPI, og CLI er en forhåndsvisning. Denne workshop
bruger den aktuelle SDK-pakke til eksemplerne. Kontrollér [pakkens status](https://pypi.org/project/foundry-local-sdk/)
og [CLI'ens livscyklus](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
før du bruger disse grænseflader i produktion.

## Læringsmål

Når denne session er slut, kan du:

- **Installation og konfiguration**: Konfigurere Foundry Local og kontrollere, at installationen er korrekt
- **Få styr på CLI-handlinger**: Bruge Foundry Local CLI til modeladministration og udrulning
- **Køre din første model**: Udrulle og interagere med en lokal AI-model
- **Bygge en chatapp**: Oprette en enkel chatapplikation med Foundry Local Python SDK
- **Forstå lokal AI**: Forstå det grundlæggende i lokal inferens og modeladministration

## Forudsætninger

### Systemkrav

- **Windows**: Windows 11 (22H2 eller nyere) ELLER **macOS**: macOS 11+ (begrænset understøttelse)
- **RAM**: 8 GB minimum, 16 GB+ anbefales
- **Lagerplads**: 10 GB+ ledig plads til modeller
- **Python**: 3.11 eller nyere installeret
- **Administratoradgang**: Administratorrettigheder til installation

### Udviklingsmiljø

- Visual Studio Code med Python-udvidelsen (anbefales)
- Adgang til kommandolinjen (PowerShell på Windows, Terminal på macOS)
- Git til kloning af repositories (valgfrit)

## Workshopforløb (30 minutter)

### Trin 1: Installer Foundry Local (5 minutter)

#### Installation på Windows

Installer Foundry Local med Windows-pakkehåndteringen:

```powershell
# Install via winget (recommended)
winget install Microsoft.FoundryLocal
```

Alternativ: Download direkte fra [Microsoft Learn](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)

#### Installation på macOS (Begrænset understøttelse)

> [!NOTE]
> Understøttelse af macOS er i øjeblikket en forhåndsvisning. Se den officielle dokumentation for de seneste oplysninger om tilgængelighed.

Hvis det er tilgængeligt, kan du installere med Homebrew:

```bash
# If Homebrew formula is available
brew update
brew install foundry-local

# Or manual download (check official docs for latest)
curl -L -o foundry-local.tar.gz "https://download.microsoft.com/foundry-local/latest/macos/foundry-local.tar.gz"
tar -xzf foundry-local.tar.gz
sudo ./install.sh
```

**Alternativ for macOS-brugere:**
- Brug en Windows 11-VM (Parallels/UTM) og følg trinnene for Windows
- Kør i en container, hvis det er muligt, og konfigurer den `FOUNDRY_LOCAL_ENDPOINT`

### Trin 2: Kontrollér installationen (3 minutter)

Genstart terminalen efter installationen, og kontrollér, at Foundry Local fungerer:

```powershell
# Check if Foundry Local is installed correctly
foundry --version

# View available commands
foundry --help
```

Det forventede output bør vise versionsoplysninger og tilgængelige kommandoer.

### Trin 3: Konfigurer Python-miljøet (5 minutter)

Opret et separat Python-miljø til denne workshop:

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

### Trin 4: Kør din første model (7 minutter)

Lad os nu køre vores første AI-model lokalt!

#### Start med Phi-4 Mini (Anbefalet første model)

```powershell
# Download and start qwen3-0.6b (small CPU model)
foundry run qwen3-0.6b

# Test the model with a simple prompt
foundry complete qwen3-0.6b "Hello, introduce yourself in one sentence"
```

> [!TIP]
> Denne kommando downloader modellen (første gang) og starter automatisk Foundry Local-tjenesten.

#### Se, hvad der kører

```powershell
# List available models (shows downloaded models)
foundry model list

# Check service status
foundry server status

# See what models are cached locally
foundry cache list
```

#### Prøv andre modeller

Når phi-4-mini fungerer, kan du eksperimentere med andre modeller:

```powershell
# Larger model with better capabilities
foundry complete gpt-oss-20b "Explain edge AI in simple terms"

# Fast, efficient model
foundry complete qwen2.5-0.5b "What are the benefits of local AI inference?"
```

### Trin 5: Byg din første chatapplikation (10 minutter)

Lad os nu oprette et Python-program, der bruger de modeller, vi lige har startet.

#### Opret chatscriptet

Opret en ny fil med navnet `my_first_chat.py` (eller brug det medfølgende eksempel):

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
> **Relaterede eksempler**: Se følgende for mere avanceret brug:
>
> - **Python-eksempel**: `Workshop/samples/session01/chat_bootstrap.py` - Indeholder streaming-svar og fejlhåndtering
> - **Jupyter Notebook**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - Interaktiv version med detaljerede forklaringer

#### Test din chatapplikation

```powershell
# The SDK initializes Foundry Local and loads the catalog model.
# Just run your chat application
python my_first_chat.py
```

Alternativ: Brug de medfølgende eksempler direkte

```powershell
# Try the complete sample with streaming support
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
```

Eller udforsk den interaktive notesbog
Åbn workshopens/notebooks/session01_chat_bootstrap.ipynb i VS Code

Prøv disse eksempelsamtaler:

- "Hvad er Microsoft Foundry Local?"
- "Nævn 3 fordele ved at køre AI-modeller lokalt"
- "Hjælp mig med at forstå edge-AI"

## Det har du opnået

Tillykke! Du har nu:

1. ✅ **Installeret Foundry Local** og kontrolleret, at det fungerer
2. ✅ **Startet din første AI-model** (qwen3-0.6b) lokalt
3. ✅ **Testet forskellige modeller** via kommandolinjen
4. ✅ **Bygget en chatapplikation** der opretter forbindelse til din lokale AI
5. ✅ **Oplevet lokal AI-inferens** uden afhængighed af cloudtjenester

## Forstå, hvad der skete

### Lokal AI-inferens

- Dine AI-modeller kører udelukkende på din computer
- Ingen data sendes til skyen
- Svar genereres lokalt ved hjælp af din CPU/GPU
- Privatliv og sikkerhed opretholdes

### Modeladministration

- `foundry run` downloader og starter modeller
- **Foundry Local SDK 2.5.0** initialiserer administratoren, den valgfrie webtjeneste og katalogmodellen
- Modeller caches lokalt til senere brug
- Flere modeller kan downloades, men typisk kører kun én ad gangen
- Tjenesten administrerer automatisk modellens livscyklus

### Tilgange med SDK og CLI

- **CLI-tilgang**: Manuel modeladministration med `foundry run <model>`
- **SDK-tilgang**: Initialiser `FoundryLocalManager` med `Configuration`, og download derefter/indlæs en katalogmodel
- **Anbefaling**: Brug SDK til applikationer og CLI til test og udforskning

## Oversigt over almindelige kommandoer

### Vigtige CLI-kommandoer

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

### Modelanbefalinger

- **qwen3-0.6b**: Lille startmodel, der kan køres på CPU
- **phi-4-mini**: Større model til generelle formål
- **qwen2.5-0.5b**: Hurtigste inferens, minimalt hukommelsesforbrug
- **gpt-oss-20b**: Svar af højere kvalitet, kræver flere ressourcer
- **qwen2.5-coder-0.5b**: Optimeret til programmering og kodeopgaver

## Fejlfinding

### "Foundry-kommandoen blev ikke fundet"

**Løsning:**

```powershell
# Restart your terminal after installation
# Or manually add to PATH (Windows)
$env:PATH += ";C:\Program Files\Microsoft\FoundryLocal"
```

### "Modellen kunne ikke indlæses"

**Løsning:**

```powershell
# Check available system memory
foundry server status

# Try a smaller model first
foundry run qwen3-0.6b

# Check disk space for model downloads
# Models are stored in: %USERPROFILE%\.foundry\models (Windows)
```

### "Forbindelse afvist på localhost"

**Løsning:**

```powershell
# Check if service is running
foundry server status

# Start service if needed
foundry server start

# Use the URL and port shown by `foundry server status`.
```

## Næste trin

### Næste handlinger

1. **Eksperimentér** med forskellige modeller og prompter
2. **Rediger** din chatapplikation for at prøve forskellige modeller
3. **Opret** dine egne prompter, og test svarene
4. **Udforsk** Session 2: Byg RAG-applikationer

### Avanceret læringsforløb

1. **Session 2**: Byg AI-løsninger med RAG (Retrieval-Augmented Generation)
2. **Session 3**: Sammenlign forskellige open source-modeller
3. **Session 4**: Arbejd med banebrydende modeller
4. **Session 5**: Byg AI-systemer med flere agenter

## Miljøvariabler (Valgfrit)

Til mere avanceret brug kan du angive disse miljøvariabler:

| Variabel | Formål | Eksempel |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | Standardmodel, der skal bruges | `qwen3-0.6b` |
| `FOUNDRY_LOCAL_ENDPOINT` | Tilsidesæt URL til endpoint | `http://localhost:<port>/v1` |

Opret en `.env` fil i projektmappen:
```
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
```

Erstat `<port>` med den port, der vises af `foundry server status`.

## Yderligere ressourcer

### Dokumentation

- [Reference til Foundry Local Python SDK](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/reference/reference-sdk?pivots=programming-language-python)
- [Installationsvejledning til Foundry Local](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)
- [Modelkatalog](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/models)

### Eksempelkode

- **Python-eksempel til Session01**: `Workshop/samples/session01/chat_bootstrap.py` - Komplet chatapp med streaming
- **Notesbog til Session01**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - Interaktiv vejledning
- [Module08-eksempel 01](../Module08/samples/01/README.md) - Hurtigstart til REST-chat
- [Module08-eksempel 02](../Module08/samples/02/README.md) - Integration med OpenAI SDK
- [Module08-eksempel 03](../Module08/samples/03/README.md) - Modelopdagelse og benchmarking

### Fællesskab

- [Foundry Local-diskussioner på GitHub](https://github.com/microsoft/Foundry-Local/discussions)
- [Azure AI-fællesskabet](https://techcommunity.microsoft.com/category/artificialintelligence)

---

**Sessionsvarighed**: 30 minutters praktiske øvelser + 15 minutters spørgsmål og svar
**Sværhedsgrad**: Begynder
**Forudsætninger**: Windows 11/macOS 11+, Python 3.11+, administratoradgang

## Eksempelscenarie for workshoppen

### Kontekst fra den virkelige verden

**Scenarie**: Et virksomheds-IT-team skal evaluere AI-inferens på enheden til behandling af følsom feedback fra medarbejdere uden at sende data til eksterne tjenester.

**Dit mål**: Demonstrer, at lokale AI-modeller kan levere svar af høj kvalitet med en latenstid på under ét sekund, samtidig med at fuldstændigt databeskyttelse opretholdes.

### Testprompter

Brug disse prompter til at validere din konfiguration:

```json
[
    "List two benefits of local inference.",
    "Summarize why keeping data on device improves privacy.",
    "Give one trade-off when choosing a small model over a large model."
]
```

### Succeskriterier

- ✅ Alle prompter får svar på under 2 sekunder
- ✅ Ingen data forlader din lokale maskine
- ✅ Svarene er relevante og nyttige
- ✅ Din chatapplikation fungerer problemfrit

Denne validering sikrer, at din Foundry Local-konfiguration er klar til de avancerede workshops i session 2-6.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->