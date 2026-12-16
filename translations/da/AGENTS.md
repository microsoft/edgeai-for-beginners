# AGENTS.md

> **Udviklervejledning til bidrag til EdgeAI for Beginners**
> 
> Dette dokument indeholder omfattende oplysninger til udviklere, AI-agenter og bidragydere, der arbejder med dette repository. Det dækker opsætning, udviklingsarbejdsgange, test og bedste praksis.
> 
> **Senest opdateret**: 12. december 2026 | **Dokumentversion**: 3.1

## Indholdsfortegnelse

- [Projektoversigt](#project-overview)
- [Repositorystruktur](#repository-structure)
- [Forudsætninger](#prerequisites)
- [Opsætningskommandoer](#setup-commands)
- [Udviklingsarbejdsgang](#development-workflow)
- [Testinstruktioner](#testing-instructions)
- [Retningslinjer for kodestil](#code-style-guidelines)
- [Retningslinjer for pull requests](#pull-request-guidelines)
- [Oversættelsessystem](#translation-system)
- [Integration med Foundry Local](#foundry-local-integration)
- [Build og udrulning](#build-and-deployment)
- [Almindelige problemer og fejlfinding](#common-issues-and-troubleshooting)
- [Yderligere ressourcer](#additional-resources)
- [Projektspecifikke noter](#project-specific-notes)
- [Få hjælp](#getting-help)

## Projektoversigt

EdgeAI for Beginners er et omfattende undervisningsrepository, der lærer dig at udvikle Edge AI med små sprogmodeller (SLM'er). Kurset dækker grundlæggende EdgeAI, modelimplementering, optimeringsteknikker og produktionsklare implementeringer ved hjælp af Microsoft Foundry Local og forskellige AI-frameworks.

**Nøgleteknologier:**
- Python 3.8+ til generelle eksempler; Python 3.11+ til eksempler med Foundry Local SDK
- .NET C# (AI/ML-eksempler)
- JavaScript/Node.js med Electron (til desktopprogrammer)
- Microsoft Foundry Local SDK
- Microsoft Windows ML 
- VSCode AI Toolkit
- OpenAI SDK
- AI-frameworks: LangChain, Semantic Kernel, Chainlit
- Modeloptimering: Llama.cpp, Microsoft Olive, OpenVINO, Apple MLX

**Repositorytype:** Repository med undervisningsindhold, der indeholder 8 moduler og 10 omfattende eksempelprogrammer

**Arkitektur:** Læringsforløb med flere moduler og praktiske eksempler, der viser mønstre for implementering af edge AI

## Repositorystruktur

```
edgeai-for-beginners/
├── introduction.md          # Course introduction and overview
├── Module01-07/            # Core educational modules (Markdown)
├── Module08/               # Foundry Local toolkit with 10 samples
│   ├── samples/01-06/     # Foundation samples (Python)
│   ├── samples/07/        # API client (Python)
│   ├── samples/08/        # Windows 11 chat app (Electron)
│   └── samples/09-10/     # Advanced multi-agent systems (Python)
├── Workshop/               # Hands-on workshop materials
│   ├── samples/           # Workshop Python samples with utilities
│   │   ├── session01/     # Chat bootstrap samples
│   │   ├── session02-06/  # Progressive workshop sessions
│   │   └── util/          # Workshop utility modules
│   ├── notebooks/         # Jupyter notebook tutorials
│   └── scripts/           # Validation and testing tools
├── translations/          # Multi-language translations (50+ languages)
├── translated_images/     # Localized images
└── imgs/                  # Course images and assets
```

## Forudsætninger

### Nødvendige værktøjer

- **Python 3.11+** - Til eksempler med Foundry Local SDK 2.5.0; andre eksempler kan have deres egne krav
- **Node.js 16+** - Til eksempelprogrammet med Electron
- **Git** - Til versionsstyring
- **Microsoft Foundry Local** - Til lokal kørsel af AI-modeller

### Anbefalede værktøjer

- **Visual Studio Code** - Med udvidelserne Python, Jupyter og Pylance
- **Windows Terminal** - Giver en bedre kommandolinjeoplevelse (Windows-brugere)
- **Docker** - Til containerbaseret udvikling (valgfrit)

### Systemkrav

- **RAM**: 8 GB minimum, 16 GB+ anbefales til scenarier med flere modeller
- **Lagerplads**: 10 GB+ ledig plads til modeller og afhængigheder
- **Operativsystem**: Windows 10/11, macOS 11+ eller Linux (Ubuntu 20.04+)
- **Hardware**: CPU med AVX2-understøttelse; GPU (CUDA, Qualcomm NPU) valgfrit, men anbefalet

### Forudsætninger for viden

- Grundlæggende forståelse af Python-programmering
- Kendskab til kommandolinjegrænseflader
- Forståelse af AI/ML-begreber (til udvikling af eksempler)
- Git-arbejdsgange og processer for pull requests

## Opsætningskommandoer

### Opsætning af repository

```bash
# Clone the repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners

# No build step required - this is primarily an educational content repository
```

### Opsætning af Python-eksempler (Module08- og Workshop-eksempler)

```bash
# Create and activate virtual environment
python -m venv .venv
# On Windows
.venv\Scripts\activate
# On macOS/Linux
source .venv/bin/activate

# Install Foundry Local SDK and dependencies
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"

# Install additional dependencies for Module08 samples
cd Module08
pip install -r requirements.txt

# Install Workshop dependencies
cd ../Workshop
pip install -r requirements.txt
```

### Opsætning af Node.js-eksempel (Eksempel 08 – Chat-app til Windows)

```bash
cd Module08/samples/08
npm install

# Start in development mode
npm run dev

# Build for production
npm run build

# Create installer
npm run dist
```

### Opsætning af Foundry Local

Foundry Local er nødvendigt for at køre eksemplerne. Download og installer fra det officielle repository:

**Installation:**
- **Windows**: `winget install Microsoft.FoundryLocal`
- **macOS**: `brew tap microsoft/foundrylocal && brew install foundrylocal`
- **Manuel**: Download fra [udgivelsessiden](https://github.com/microsoft/Foundry-Local/releases)

**Hurtig start:**
```bash
# Run a small model in the current Foundry Local catalog
foundry run qwen3-0.6b

# List available models
foundry model list

# Check service status
foundry server status
```

**Bemærk**: Foundry Local vælger automatisk den bedste modelvariant til din hardware (CUDA GPU, Qualcomm NPU eller CPU).

### GA-status og API-vejledning

- Microsoft har annonceret, at Foundry Local er generelt tilgængeligt, men gå ikke ud fra, at alle SDK'er og værktøjer har samme livscyklus. Pr. 2026-12-13 er den nyeste Python-pakke `foundry-local-sdk` 2.5.0 klassificeret som Alpha på PyPI; den tidligere pakke 1.2.4 er også klassificeret som Alpha. Brug den fastlåste pakke 2.5.0 til disse eksempler, men beskriv dens Python-API som Alpha, indtil de officielle pakkemetadata angiver en GA-udgivelse.
- Foundry Local CLI er Preview i Microsoft Learn. Den nyeste CLI-udgivelse er `cli-preview-0.14.0`; beskriv CLI-instruktioner som Preview, ikke GA.
- Kursets Azure-skyeeksempler bruger den generelt tilgængelige Microsoft Foundry Models v1 OpenAI-kompatible API. Angiv basis-URL'en til `<resource-endpoint>/openai/v1/`; tilføj ikke en dateret `api-version` parameter. Kurset bruger i øjeblikket ikke `azure-ai-projects`, så tilføj den ikke som en ubrugt afhængighed.
- Minimumsversionen af Python OpenAI-klienten i kursusmiljøer er `3.68.0`. Sørg for, at dette minimum stemmer overens i alle requirements-filer og install-celler i notebooks.

Officielle statusreferencer:

- [Meddelelse om GA for Foundry Local](https://devblogs.microsoft.com/foundry/foundry-local-ga/)
- [Foundry Local Python SDK på PyPI](https://pypi.org/project/foundry-local-sdk/)
- [Reference til Foundry Local CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
- [Livscyklus for Microsoft Foundry Models v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [OpenAI Python SDK på PyPI](https://pypi.org/project/openai/)

## Udviklingsarbejdsgang

### Udvikling af indhold

Dette repository indeholder primært **undervisningsindhold i Markdown**. Følg disse retningslinjer, når du foretager ændringer:

1. Rediger `.md` filer i de relevante modulmapper
2. Følg eksisterende formateringsmønstre
3. Sørg for, at kodeeksemplerne er korrekte og testede
4. Opdater det tilsvarende oversatte indhold, hvis det er nødvendigt (eller lad automatiseringen håndtere det)

### Udvikling af eksempelprogrammer

For Python-eksempler i Module08 (eksemplerne 01-07, 09-10):
```bash
cd Module08
python samples/01/chat_quickstart.py "Test message"
```

For Python-eksempler i Workshop:
```bash
cd Workshop/samples/session01
python chat_bootstrap.py "Test message"
```

For Electron-eksemplet (eksempel 08):
```bash
cd Module08/samples/08
npm run dev  # Development with hot reload
```

### Test af eksempelprogrammer

Python-eksemplerne har ikke automatiserede tests, men kan valideres ved at køre dem:
```bash
# Test basic chat functionality
python samples/01/chat_quickstart.py "Hello"

# Test with specific model
set MODEL=phi-4-mini
python samples/02/openai_sdk_client.py
```

Electron-eksemplet har en testinfrastruktur:
```bash
cd Module08/samples/08
npm test           # Run unit tests
npm run test:e2e   # Run end-to-end tests
npm run lint       # Check code style
```

## Testinstruktioner

### Validering af indhold

Repositoryet bruger automatiserede oversættelsesarbejdsgange. Manuel test af oversættelser er ikke nødvendig.

**Manuel validering af indholdsændringer:**
1. Gennemgå Markdown-gengivelsen ved at få vist `.md` filerne
2. Kontrollér, at alle links fører til gyldige destinationer
3. Test eventuelle kodestykker i dokumentationen
4. Kontrollér, at billederne indlæses korrekt

### Test af eksempelprogrammer

**Module08/eksempler/08 (Electron-appen) har omfattende test:**
```bash
cd Module08/samples/08

# Run all tests
npm test

# Run unit tests only
npm test -- --testPathPattern=unit

# Run integration tests
npm run test:integration

# Run E2E tests
npm run test:e2e

# Check test coverage
npm test -- --coverage
```

**Python-eksempler bør testes manuelt:**
```bash
# Module08 samples
python samples/01/chat_quickstart.py "Test prompt"
python samples/04/chainlit_rag.py
python samples/09/multi_agent_system.py

# Workshop samples
cd Workshop/samples/session01
python chat_bootstrap.py "Test prompt"

# Use Workshop validation tools
cd Workshop/scripts
python validate_samples.py  # Validate syntax and imports
python test_samples.py      # Run smoke tests
```

## Retningslinjer for kodestil

### Markdown-indhold

- Brug et ensartet hierarki for overskrifter (# til titel, ## til hovedafsnit, ### til underafsnit)
- Brug kodeblokke med sprogangivelser: ```python, ```bash, ```javascript
- Følg den eksisterende formatering af tabeller, lister og fremhævelser
- Sørg for, at linjerne er læsevenlige (sigt efter ~80-100 tegn, men det er ikke et strengt krav)
- Brug relative links til interne henvisninger

### Retningslinjer for Python-kodestil

- Følg PEP 8-konventionerne
- Brug type hints, hvor det er relevant
- Skriv docstrings til funktioner og klasser
- Brug meningsfulde variabelnavne
- Hold funktioner fokuserede og korte

### Retningslinjer for JavaScript/Node.js-kodestil

```bash
# Electron sample follows ESLint configuration
cd Module08/samples/08
npm run lint        # Check for style issues
npm run lint:fix    # Auto-fix style issues
npm run format      # Format with Prettier
```

**Vigtige konventioner:**
- ESLint-konfigurationen findes i eksempel 08
- Brug Prettier til kodeformatering
- Brug moderne ES6+-syntaks
- Følg eksisterende mønstre i kodebasen

## Retningslinjer for pull requests

### Bidragsarbejdsgang

1. **Opret en fork af repositoryet** og opret en ny gren fra `main`
2. **Foretag dine ændringer** i overensstemmelse med retningslinjerne for kodestil
3. **Test grundigt** ved hjælp af testinstruktionerne ovenfor
4. **Commit med tydelige meddelelser** i overensstemmelse med formatet for Conventional Commits
5. **Push til din fork** og opret en pull request
6. **Svar på feedback** fra vedligeholderne under gennemgangen

### Konvention for navngivning af grene

- `feature/<module>-<description>` - Til nye funktioner eller nyt indhold
- `fix/<module>-<description>` - Til fejlrettelser
- `docs/<description>` - Til forbedringer af dokumentationen
- `refactor/<description>` - Til refaktorering af kode

### Format for commit-meddelelser

Følg [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(<scope>): <description>

[optional body]

[optional footer]
```

**Eksempler:**
```
feat(Module08): add intent-based routing notebook
docs(AGENTS): update Foundry Local setup instructions
fix(samples/08): resolve Electron build issue
```

### Titelformat
```
[ModuleXX] Brief description of change
```
eller
```
[Module08/samples/XX] Description for sample changes
```

### Adfærdskodeks

Alle bidragydere skal følge [Microsofts adfærdskodeks for open source](https://opensource.microsoft.com/codeofconduct/). Gennemgå venligst [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) før du bidrager.

### Før indsendelse

**Ved indholdsændringer:**
- Få vist alle ændrede Markdown-filer
- Kontrollér, at links og billeder fungerer
- Kontrollér, om der er stavefejl og grammatiske fejl

**Ved ændringer af eksempelkode (Module08/eksempler/08):**
```bash
npm run lint
npm test
```

**Ved ændringer af Python-eksempler:**
- Test, at eksemplet kører uden problemer
- Kontrollér, at fejlhåndteringen fungerer
- Kontrollér kompatibiliteten med Foundry Local

### Gennemgangsproces

- Ændringer af undervisningsindhold gennemgås med henblik på nøjagtighed og tydelighed
- Eksempelkode testes for funktionalitet
- Oversættelsesopdateringer håndteres automatisk af GitHub Actions

## Oversættelsessystem

**VIGTIGT:** Dette repository bruger automatiseret oversættelse via GitHub Actions.

- Oversættelser findes i mappen `/translations/` mappe (over 50 sprog)
- Automatiseret via arbejdsgangen `co-op-translator.yml` arbejdsgang
- **Rediger IKKE oversættelsesfiler manuelt** - de bliver overskrevet
- Rediger kun engelske kildefiler i rod- og modulmapper
- Oversættelser genereres automatisk ved push til grenen `main` gren

## Integration med Foundry Local

De fleste Module08-eksempler kræver, at Microsoft Foundry Local kører.

### Installation og opsætning

**Installer Foundry Local:**
```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Installer Python SDK:**
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### Start Foundry Local
```bash
# Start the runtime and run a small model from the current catalog
foundry run qwen3-0.6b

# Check service status
foundry server status

# List available models
foundry model list
```

### Brug af SDK (Python)
```python
from foundry_local_sdk import (
    ChatSession,
    Configuration,
    FoundryLocalManager,
    MessageItem,
    Request,
    TextItem,
)

FoundryLocalManager.initialize(Configuration(app_name="EdgeAIForBeginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen3-0.6b")
if model is None:
    raise RuntimeError("The qwen3-0.6b alias is not available in this catalog.")
model.download()
model.load()

with ChatSession(model) as session:
    with Request().add_item(MessageItem.user("Hello!")) as request:
        with session.process_request(request) as response:
            for item in response:
                if isinstance(item, TextItem):
                    print(item.text)

model.unload()
manager.close()
```

### Bekræft, at Foundry Local fungerer
```bash
# Service status and endpoint
foundry server status

# List loaded models (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models

# Note: Port is displayed when running 'foundry server status'
```

### Miljøvariabler til eksempler

De fleste eksempler bruger disse miljøvariabler:
```bash
# Foundry Local configuration
# Model alias used by the local samples
set MODEL=qwen3-0.6b
# The in-process SDK does not require an API key. HTTP samples may use a
# placeholder key when they explicitly start the optional local web service.
set API_KEY=none

# Optional HTTP endpoint (only for samples using the web service).
# Replace PORT with the port reported by the running service.
set BASE_URL=http://localhost:PORT

# Microsoft Foundry project clients use this endpoint with Microsoft Entra ID.
set FOUNDRY_PROJECT_ENDPOINT=https://your-resource.services.ai.azure.com/api/projects/your-project

# OpenAI-compatible Microsoft Foundry endpoints accept a key or bearer token.
set AZURE_INFERENCE_CREDENTIAL=your-key-or-token
```

**Bemærk**: Foundry Local SDK 2.5.0 kører som standard inferens i processen. Eksempler, der bruger OpenAI-kompatibel HTTP, skal starte den valgfrie webtjeneste eksplicit og bruge den rapporterede URL. Katalogaliaser og tilgængelige varianter afhænger af hardwaren og kan ændre sig over tid. Python-pakken er klassificeret som Alpha; CLI'en er Preview.

## Build og udrulning

### Udrulning af indhold

Dette repository består primært af dokumentation – indholdet kræver ingen buildproces.

### Build af eksempelprogrammer

**Electron-program (Module08/eksempler/08):**
```bash
cd Module08/samples/08

# Development build
npm run dev

# Production build
npm run build

# Create Windows installer
npm run dist

# Create portable executable
npm run pack
```

**Python-eksempler:**
Ingen buildproces – eksemplerne køres direkte med Python-fortolkeren.

## Almindelige problemer og fejlfinding

> **Tip**: Se [GitHub Issues](https://github.com/microsoft/edgeai-for-beginners/issues) for kendte problemer og løsninger.

### Kritiske problemer (Blokerende)

#### Foundry Local kører ikke
**Problem:** Eksemplerne fejler med forbindelsesfejl

**Løsning:**
```bash
# Check if service is running
foundry server status

# Start service with a model
foundry run qwen3-0.6b

# Or explicitly start service
foundry server start

# List loaded models
foundry model list

# Verify via REST API (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models
```

### Almindelige problemer (Moderat)

#### Problemer med Python-virtuelle miljøer
**Problem:** Fejl ved import af moduler

**Løsning:**
```bash
# Ensure virtual environment is activated
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

#### Problemer med Electron-build
**Problem:** Fejl ved npm install eller build

**Løsning:**
```bash
cd Module08/samples/08
# Clean install
npm run clean
rm -rf node_modules package-lock.json
npm install
```

### Problemer med arbejdsgangen (Mindre)

#### Konflikter i oversættelsesarbejdsgangen
**Problem:** Oversættelses-PR er i konflikt med dine ændringer

**Løsning:**
- Rediger kun engelske kildefiler
- Lad den automatiserede oversættelsesarbejdsgang håndtere oversættelserne
- Hvis der opstår konflikter, skal du flette `main` ind i din gren, efter at oversættelserne er flettet

#### Problemer med modeldownload
**Problem:** Foundry Local kan ikke downloade modeller

**Løsning:**
```bash
# Check internet connectivity
# Clear model cache and retry
foundry cache remove <model-alias>
foundry run <model-alias>

# Check available disk space (models can be 2-16GB)
# Verify firewall settings allow downloads
```

## Yderligere ressourcer

### Læringsforløb
- **Begynderforløb:** Moduler 01-02 (7-9 timer)
- **Mellemniveauforløb:** Moduler 03-04 (9-11 timer)
- **Avanceret forløb:** Moduler 05-07 (12-15 timer)
- **Ekspertforløb:** Module 08 (8-10 timer)
- **Praktisk workshop:** Workshopmaterialer (6-8 timer)

### Vigtigt modulindhold
- **Module01:** Grundlæggende EdgeAI og virkelige eksempler
- **Module02:** Små sprogmodeller (SLM) familier og arkitekturer
- **Module03:** Strategier for lokal udrulning og udrulning i skyen
- **Module04:** Modeloptimering med flere frameworks (Llama.cpp, Microsoft Olive, OpenVINO, Qualcomm QNN, Apple MLX)
- **Module05:** SLMOps – drift i produktion
- **Module06:** AI-agenter og funktionskald
- **Module07:** Platformsspecifikke implementeringer
- **Module08:** Foundry Local-værktøjskasse med 10 omfattende eksempler

### Eksterne afhængigheder
- [Microsoft Foundry Local](https://github.com/microsoft/Foundry-Local) - Lokalt AI-modelruntime med OpenAI-kompatibel API
  - [Dokumentation](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
  - [Python SDK 2.5.0](https://github.com/microsoft/Foundry-Local/blob/releases/rel-2.5.0/sdk_v2/python/README.md)
  - [JavaScript SDK](https://github.com/microsoft/Foundry-Local/tree/main/sdk/javascript)
- [Llama.cpp](https://github.com/ggml-org/llama.cpp) - Optimeringsframework
- [Microsoft Olive](https://microsoft.github.io/Olive/) - Værktøjssæt til modeloptimering
- [OpenVINO](https://docs.openvino.ai/) - Intels optimeringsværktøjssæt

## Projektspecifikke bemærkninger

### Eksempelprogrammer til Module08

Arkivet indeholder 10 omfattende eksempelprogrammer:

1. **01-REST Chat Quickstart** - Grundlæggende integration af OpenAI SDK
2. **02-OpenAI SDK Integration** - Avancerede SDK-funktioner
3. **03-Model Discovery & Benchmarking** - Værktøjer til sammenligning af modeller
4. **04-Chainlit RAG Application** - Retrieval-augmented generation
5. **05-Multi-Agent Orchestration** - Grundlæggende koordinering af agenter
6. **06-Models-as-Tools Router** - Intelligent modelrouting
7. **07-Direct API Client** - Integration på lavt API-niveau
8. **08-Windows 11 Chat App** - Indbygget Electron-skrivebordsprogram
9. **09-Advanced Multi-Agent System** - Kompleks orkestrering af agenter
10. **10-Foundry Tools Framework** - LangChain/integration med Semantic Kernel

### Eksempelprogrammer til workshoppen

Workshoppen indeholder 6 trinvise sessioner med praktiske implementeringer:

1. **Session 01** - Opstart af chat med Foundry Local-integration
2. **Session 02** - RAG-pipeline og evaluering med RAGAS
3. **Session 03** - Benchmarking af open source-modeller
4. **Session 04** - Sammenligning og udvælgelse af modeller
5. **Session 05** - Systemer til orkestrering af flere agenter
6. **Session 06** - Modelrouting og pipelineadministration

Hvert eksempel demonstrerer forskellige aspekter af udvikling af edge-AI med Foundry Local.

### Overvejelser om ydeevne

- SLM'er er optimeret til edge-implementering (2-16 GB RAM)
- Lokal inferens giver svartider på 50-500 ms
- Kvantiseringsmetoder giver en størrelsesreduktion på 75 % med en bevarelse af ydeevnen på 85 %
- Mulighed for samtaler i realtid med lokale modeller

### Sikkerhed og beskyttelse af personlige oplysninger

- Al behandling foregår lokalt – ingen data sendes til skyen
- Velegnet til applikationer, hvor beskyttelse af personlige oplysninger er vigtig (sundhedsvæsen, finans)
- Opfylder kravene til datasuverænitet
- Foundry Local kører udelukkende på lokal hardware

## Få hjælp

### Dokumentation

- **Primær README**: [README.md](README.md) - Oversigt over arkivet og læringsforløb
- **Studievejledning**: [STUDY_GUIDE.md](STUDY_GUIDE.md) - Læringsressourcer og tidsplan
- **Support**: [SUPPORT.md](SUPPORT.md) - Sådan får du hjælp
- **Sikkerhed**: [SECURITY.md](SECURITY.md) - Indberetning af sikkerhedsproblemer

### Support fra fællesskabet

- **GitHub Issues**: [Indberet fejl eller anmod om funktioner](https://github.com/microsoft/edgeai-for-beginners/issues)
- **GitHub Discussions**: [Stil spørgsmål, og del idéer](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **Foundry Local Issues**: [Tekniske problemer med Foundry Local](https://github.com/microsoft/Foundry-Local/issues)

### Kontakt

- **Vedligeholdere**: Se [CODEOWNERS](https://github.com/microsoft/edgeai-for-beginners/blob/main/.github/CODEOWNERS)
- **Sikkerhedsproblemer**: Følg ansvarlig offentliggørelse i [SECURITY.md](SECURITY.md)
- **Microsoft Support**: Kontakt Microsofts kundeservice for at få virksomhedssupport

### Yderligere ressourcer

- **Microsoft Learn**: [Læringsforløb inden for AI og maskinlæring](https://learn.microsoft.com/training/browse/?products=ai-services)
- **Dokumentation til Foundry Local**: [Officiel dokumentation](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
- **Eksempler fra fællesskabet**: Se [GitHub Discussions](https://github.com/microsoft/edgeai-for-beginners/discussions) for bidrag fra fællesskabet

---

**Dette er et undervisningsarkiv med fokus på at lære udvikling af Edge AI. Det primære bidragsmønster er at forbedre undervisningsindholdet og tilføje/at forbedre eksempelprogrammer, der demonstrerer Edge AI-begreber.**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->