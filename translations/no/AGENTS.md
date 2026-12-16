# AGENTS.md

> **Utviklerveiledning for bidrag til EdgeAI for Beginners**
> 
> Dette dokumentet gir omfattende informasjon for utviklere, AI-agenter og bidragsytere som arbeider med dette repositoriet. Det dekker oppsett, utviklingsarbeidsflyter, testing og anbefalte fremgangsmåter.
> 
> **Sist oppdatert**: 12. desember 2026 | **Dokumentversjon**: 3.1

## Innholdsfortegnelse

- [Prosjektoversikt](#project-overview)
- [Repositoriets struktur](#repository-structure)
- [Forutsetninger](#prerequisites)
- [Oppsettskommandoer](#setup-commands)
- [Utviklingsarbeidsflyt](#development-workflow)
- [Testinstruksjoner](#testing-instructions)
- [Retningslinjer for kodestil](#code-style-guidelines)
- [Retningslinjer for pull-forespørsler](#pull-request-guidelines)
- [Oversettelsessystem](#translation-system)
- [Foundry Local-integrasjon](#foundry-local-integration)
- [Bygging og distribusjon](#build-and-deployment)
- [Vanlige problemer og feilsøking](#common-issues-and-troubleshooting)
- [Flere ressurser](#additional-resources)
- [Prosjektspesifikke merknader](#project-specific-notes)
- [Få hjelp](#getting-help)

## Prosjektoversikt

EdgeAI for Beginners er et omfattende opplæringsrepositorium for utvikling av Edge AI med små språkmodeller (SLM-er). Kurset dekker grunnleggende EdgeAI, modelldistribusjon, optimaliseringsteknikker og produksjonsklare implementeringer med Microsoft Foundry Local og ulike AI-rammeverk.

**Nøkkelteknologier:**
- Python 3.8+ for generelle eksempler; Python 3.11+ for Foundry Local SDK-eksempler
- .NET C# (AI/ML-eksempler)
- JavaScript/Node.js med Electron (for skrivebordsprogrammer)
- Microsoft Foundry Local SDK
- Microsoft Windows ML 
- VSCode AI Toolkit
- OpenAI SDK
- AI-rammeverk: LangChain, Semantic Kernel, Chainlit
- Modelloptimalisering: Llama.cpp, Microsoft Olive, OpenVINO, Apple MLX

**Repositorietype:** Opplæringsinnhold med 8 moduler og 10 omfattende eksempelprogrammer

**Arkitektur:** Læringsløp med flere moduler og praktiske eksempler som viser mønstre for distribusjon av edge-AI

## Repositoriets struktur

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

## Forutsetninger

### Nødvendige verktøy

- **Python 3.11+** – For Foundry Local SDK 2.5.0-eksempler; andre eksempler kan ha egne krav
- **Node.js 16+** – For Electron-eksempelprogrammet
- **Git** – For versjonskontroll
- **Microsoft Foundry Local** – For å kjøre AI-modeller lokalt

### Anbefalte verktøy

- **Visual Studio Code** – Med utvidelsene Python, Jupyter og Pylance
- **Windows Terminal** – For en bedre kommandolinjeopplevelse (Windows-brukere)
- **Docker** – For containerbasert utvikling (valgfritt)

### Systemkrav

- **RAM**: 8 GB minimum, 16 GB eller mer anbefales for scenarier med flere modeller
- **Lagringsplass**: 10 GB eller mer ledig plass for modeller og avhengigheter
- **OS**: Windows 10/11, macOS 11+ eller Linux (Ubuntu 20.04+)
- **Maskinvare**: CPU med AVX2-støtte; GPU (CUDA, Qualcomm NPU) valgfritt, men anbefalt

### Kunnskapsforutsetninger

- Grunnleggende forståelse av Python-programmering
- Kjennskap til kommandolinjegrensesnitt
- Forståelse av AI-/ML-konsepter (for utvikling av eksempler)
- Git-arbeidsflyter og prosesser for pull-forespørsler

## Oppsettskommandoer

### Oppsett av repositoriet

```bash
# Clone the repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners

# No build step required - this is primarily an educational content repository
```

### Oppsett av Python-eksempler (Modul 08 og Workshop-eksempler)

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

### Oppsett av Node.js-eksempler (Eksempel 08 – Windows Chat App)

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

### Oppsett av Foundry Local

Foundry Local kreves for å kjøre eksemplene. Last ned og installer fra det offisielle repositoriet:

**Installasjon:**
- **Windows**: `winget install Microsoft.FoundryLocal`
- **macOS**: `brew tap microsoft/foundrylocal && brew install foundrylocal`
- **Manuelt**: Last ned fra [utgivelsessiden](https://github.com/microsoft/Foundry-Local/releases)

**Hurtigstart:**
```bash
# Run a small model in the current Foundry Local catalog
foundry run qwen3-0.6b

# List available models
foundry model list

# Check service status
foundry server status
```

**Merk**: Foundry Local velger automatisk den beste modellvarianten for maskinvaren din (CUDA GPU, Qualcomm NPU eller CPU).

### GA-status og veiledning for API

- Microsoft har kunngjort at Foundry Local er generelt tilgjengelig, men ikke anta at alle SDK-er og verktøy har samme livssyklus. Per 2026-12-13 er den nyeste Python-pakken, `foundry-local-sdk` 2.5.0, klassifisert som Alpha på PyPI; den tidligere pakken 1.2.4 er også klassifisert som Alpha. Bruk den låste pakken 2.5.0 for disse eksemplene, men beskriv Python-API-et som Alpha inntil de offisielle pakkemetadataene angir en GA-utgivelse.
- Foundry Local CLI er i forhåndsversjon i Microsoft Learn. Den nyeste CLI-utgivelsen er `cli-preview-0.14.0`; beskriv CLI-instruksjoner som forhåndsversjon, ikke GA.
- Kursets Azure-skyeksempler bruker det generelt tilgjengelige Microsoft Foundry Models v1 OpenAI-kompatible API-et. Angi basis-URL-en til `<resource-endpoint>/openai/v1/`; ikke legg til en datert `api-version` parameter. Kurset bruker for øyeblikket ikke `azure-ai-projects`, så ikke legg den til som en ubrukt avhengighet.
- Minimumsversjonen av Python OpenAI-klienten i kursmiljøene er `3.68.0`. Sørg for at minimumsversjonen er den samme i alle requirements-filer og installasjonsceller i notatbøker.

Offisielle statusreferanser:

- [Kunngjøring om GA for Foundry Local](https://devblogs.microsoft.com/foundry/foundry-local-ga/)
- [Foundry Local Python SDK på PyPI](https://pypi.org/project/foundry-local-sdk/)
- [Referanse for Foundry Local CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
- [Livssyklus for Microsoft Foundry Models v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [OpenAI Python SDK på PyPI](https://pypi.org/project/openai/)

## Utviklingsarbeidsflyt

### Utvikling av innhold

Dette repositoriet inneholder hovedsakelig **opplæringsinnhold i Markdown**. Når du gjør endringer:

1. Rediger `.md` filer i de aktuelle modulmappene
2. Følg eksisterende formateringsmønstre
3. Sørg for at kodeeksemplene er riktige og testet
4. Oppdater tilhørende oversatt innhold ved behov (eller la automatiseringen håndtere det)

### Utvikling av eksempelprogrammer

For Python-eksemplene i Module08 (eksemplene 01–07, 09–10):
```bash
cd Module08
python samples/01/chat_quickstart.py "Test message"
```

For Python-eksemplene i Workshop:
```bash
cd Workshop/samples/session01
python chat_bootstrap.py "Test message"
```

For Electron-eksemplet (eksempel 08):
```bash
cd Module08/samples/08
npm run dev  # Development with hot reload
```

### Testing av eksempelprogrammer

Python-eksemplene har ikke automatiserte tester, men kan valideres ved å kjøre dem:
```bash
# Test basic chat functionality
python samples/01/chat_quickstart.py "Hello"

# Test with specific model
set MODEL=phi-4-mini
python samples/02/openai_sdk_client.py
```

Electron-eksemplet har testinfrastruktur:
```bash
cd Module08/samples/08
npm test           # Run unit tests
npm run test:e2e   # Run end-to-end tests
npm run lint       # Check code style
```

## Testinstruksjoner

### Validering av innhold

Repositoriet bruker automatiserte arbeidsflyter for oversettelse. Manuell testing av oversettelser er ikke nødvendig.

**Manuell validering av innholdsendringer:**
1. Kontroller gjengivelsen av Markdown ved å forhåndsvise `.md` filene
2. Kontroller at alle lenker peker til gyldige mål
3. Test eventuelle kodeeksempler i dokumentasjonen
4. Kontroller at bilder lastes inn som de skal

### Testing av eksempelprogrammer

**Module08/eksempler/08 (Electron-appen) har omfattende testing:**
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

### Markdown-innhold

- Bruk et konsekvent hierarki for overskrifter (# for tittel, ## for hoveddeler, ### for underdeler)
- Bruk kodeblokker med språkangivelse: ```python, ```bash, ```javascript
- Følg eksisterende formatering for tabeller, lister og utheving
- Sørg for at linjene er lettleste (sikt mot ~80–100 tegn, men dette er ikke et strengt krav)
- Bruk relative lenker til interne referanser

### Retningslinjer for Python-kodestil

- Følg PEP 8-konvensjonene
- Bruk typehint der det passer
- Skriv docstringer for funksjoner og klasser
- Bruk beskrivende variabelnavn
- Hold funksjoner målrettede og konsise

### Retningslinjer for JavaScript/Node.js-kodestil

```bash
# Electron sample follows ESLint configuration
cd Module08/samples/08
npm run lint        # Check for style issues
npm run lint:fix    # Auto-fix style issues
npm run format      # Format with Prettier
```

**Viktige konvensjoner:**
- ESLint-konfigurasjon følger med i eksempel 08
- Prettier for kodeformatering
- Bruk moderne ES6+-syntaks
- Følg eksisterende mønstre i kodebasen

## Retningslinjer for pull-forespørsler

### Bidragsarbeidsflyt

1. **Opprett en fork av repositoriet** og opprett en ny gren fra `main`
2. **Gjør endringene dine** i tråd med retningslinjene for kodestil
3. **Test grundig** i henhold til testinstruksjonene ovenfor
4. **Utfør commit med tydelige meldinger** i tråd med formatet for Conventional Commits
5. **Push til forken din** og opprett en pull-forespørsel
6. **Svar på tilbakemeldinger** fra vedlikeholderne under gjennomgangen

### Konvensjon for grennavn

- `feature/<module>-<description>` – For nye funksjoner eller innhold
- `fix/<module>-<description>` – For feilrettinger
- `docs/<description>` – For dokumentasjonsforbedringer
- `refactor/<description>` – For refaktorering av kode

### Format for commit-meldinger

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

### Tittelformat
```
[ModuleXX] Brief description of change
```
eller
```
[Module08/samples/XX] Description for sample changes
```

### Atferdsregler

Alle bidragsytere må følge [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/). Les gjennom [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) før du bidrar.

### Før innsending

**For innholdsendringer:**
- Forhåndsvis alle endrede Markdown-filer
- Kontroller at lenker og bilder fungerer
- Se etter skrivefeil og grammatiske feil

**For endringer i eksempelkode (Module08/eksempler/08):**
```bash
npm run lint
npm test
```

**For endringer i Python-eksempler:**
- Test at eksemplet kjører som det skal
- Kontroller at feilhåndteringen fungerer
- Kontroller kompatibilitet med Foundry Local

### Gjennomgangsprosess

- Endringer i opplæringsinnhold gjennomgås for nøyaktighet og tydelighet
- Kodeeksempler testes for funksjonalitet
- Oversettelsesoppdateringer håndteres automatisk av GitHub Actions

## Oversettelsessystem

**VIKTIG:** Dette repositoriet bruker automatisert oversettelse via GitHub Actions.

- Oversettelsene ligger i `/translations/` mappen (over 50 språk)
- Automatisert via `co-op-translator.yml` arbeidsflyt
- **IKKE rediger oversettelsesfiler manuelt** – de blir overskrevet
- Rediger bare engelske kildefiler i rot- og modulmappene
- Oversettelser genereres automatisk når du pusher til `main` grenen

## Foundry Local-integrasjon

De fleste Module08-eksemplene krever at Microsoft Foundry Local kjører.

### Installasjon og oppsett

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

### Bruk av SDK (Python)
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

### Bekreft at Foundry Local fungerer
```bash
# Service status and endpoint
foundry server status

# List loaded models (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models

# Note: Port is displayed when running 'foundry server status'
```

### Miljøvariabler for eksempler

De fleste eksemplene bruker disse miljøvariablene:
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

**Merk**: Foundry Local SDK 2.5.0 kjører som standard inferens i prosessen. Eksempler som bruker OpenAI-kompatibel HTTP, må starte den valgfrie webtjenesten eksplisitt og bruke URL-en den oppgir. Katalogaliaser og tilgjengelige varianter avhenger av maskinvaren og kan endres over tid. Python-pakken er klassifisert som Alpha; CLI er i forhåndsversjon.

## Bygging og distribusjon

### Distribusjon av innhold

Dette repositoriet består hovedsakelig av dokumentasjon – det er ikke nødvendig med en byggeprosess for innholdet.

### Bygging av eksempelprogrammer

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
Ingen byggeprosess – eksemplene kjøres direkte med Python-tolken.

## Vanlige problemer og feilsøking

> **Tips**: Se gjennom [GitHub Issues](https://github.com/microsoft/edgeai-for-beginners/issues) for kjente problemer og løsninger.

### Kritiske problemer (Blokkerende)

#### Foundry Local kjører ikke
**Problem:** Eksempler feiler med tilkoblingsfeil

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

### Vanlige problemer (Moderat)

#### Problemer med Python-virtuelt miljø
**Problem:** Importfeil for moduler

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

#### Problemer med Electron-bygging
**Problem:** npm install- eller byggingsfeil

**Løsning:**
```bash
cd Module08/samples/08
# Clean install
npm run clean
rm -rf node_modules package-lock.json
npm install
```

### Problemer med arbeidsflyt (Mindre alvorlig)

#### Konflikter i oversettelsesarbeidsflyten
**Problem:** Oversettelses-PR er i konflikt med endringene dine

**Løsning:**
- Rediger bare engelske kildefiler
- La den automatiserte oversettelsesarbeidsflyten håndtere oversettelsene
- Hvis det oppstår konflikter, flett `main` inn i grenen din etter at oversettelsene er flettet inn

#### Feil ved nedlasting av modeller
**Problem:** Foundry Local klarer ikke å laste ned modeller

**Løsning:**
```bash
# Check internet connectivity
# Clear model cache and retry
foundry cache remove <model-alias>
foundry run <model-alias>

# Check available disk space (models can be 2-16GB)
# Verify firewall settings allow downloads
```

## Flere ressurser

### Læringsløp
- **Nybegynnerløp:** Modul 01–02 (7–9 timer)
- **Mellomnivåløp:** Modul 03–04 (9–11 timer)
- **Avansert løp:** Modul 05–07 (12–15 timer)
- **Ekspertløp:** Modul 08 (8–10 timer)
- **Praktisk workshop:** Workshop-materiell (6–8 timer)

### Viktig modulinnhold
- **Module01:** Grunnleggende EdgeAI og eksempler fra virkeligheten
- **Module02:** Små språkmodeller (SLM) familier og arkitekturer
- **Module03:** Lokale strategier og strategier for skybasert distribusjon
- **Module04:** Modelloptimalisering med flere rammeverk (Llama.cpp, Microsoft Olive, OpenVINO, Qualcomm QNN, Apple MLX)
- **Module05:** SLMOps – drift i produksjon
- **Module06:** AI-agenter og funksjonskall
- **Module07:** Plattformspesifikke implementasjoner
- **Module08:** Foundry Local-verktøysett med 10 omfattende eksempelapplikasjoner

### Eksterne avhengigheter
- [Microsoft Foundry Local](https://github.com/microsoft/Foundry-Local) - Lokalt kjøremiljø for AI-modeller med OpenAI-kompatibelt API
  - [Dokumentasjon](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
  - [Python SDK 2.5.0](https://github.com/microsoft/Foundry-Local/blob/releases/rel-2.5.0/sdk_v2/python/README.md)
  - [JavaScript SDK](https://github.com/microsoft/Foundry-Local/tree/main/sdk/javascript)
- [Llama.cpp](https://github.com/ggml-org/llama.cpp) - Optimaliseringsrammeverk
- [Microsoft Olive](https://microsoft.github.io/Olive/) - Verktøysett for modelloptimalisering
- [OpenVINO](https://docs.openvino.ai/) - Intels optimaliseringsverktøysett

## Prosjektspesifikke merknader

### Eksempelapplikasjoner for Module08

Repositoriet inneholder 10 omfattende eksempelapplikasjoner:

1. **01-REST Chat Quickstart** - Grunnleggende integrasjon med OpenAI SDK
2. **02-OpenAI SDK Integration** - Avanserte SDK-funksjoner
3. **03-Model Discovery & Benchmarking** - Verktøy for sammenligning av modeller
4. **04-Chainlit RAG Application** - Hentingstilleggsgenerering
5. **05-Multi-Agent Orchestration** - Grunnleggende koordinering av agenter
6. **06-Models-as-Tools Router** - Intelligent ruting av modeller
7. **07-Direct API Client** - API-integrasjon på lavt nivå
8. **08-Windows 11 Chat App** - Opprinnelig Electron-skrivebordsapplikasjon
9. **09-Advanced Multi-Agent System** - Komplisert orkestrering av agenter
10. **10-Foundry Tools Framework** - LangChain/integrasjon med Semantic Kernel

### Eksempelapplikasjoner for verkstedet

Verkstedet inneholder 6 økter med økende vanskelighetsgrad og praktiske implementeringer:

1. **Økt 01** - Oppstart av chat med Foundry Local-integrasjon
2. **Økt 02** - RAG-pipeline og evaluering med RAGAS
3. **Økt 03** - Referansemåling av modeller med åpen kildekode
4. **Økt 04** - Sammenligning og valg av modeller
5. **Økt 05** - Systemer for orkestrering av flere agenter
6. **Økt 06** - Ruting av modeller og administrasjon av pipelines

Hvert eksempel viser ulike aspekter ved utvikling av Edge AI med Foundry Local.

### Ytelseshensyn

- SLM-er er optimalisert for utrulling på kantenheter (2–16 GB RAM)
- Lokal inferens gir responstider på 50–500 ms
- Kvantiseringsteknikker gir 75 % reduksjon i størrelse med 85 % bevart ytelse
- Mulighet for sanntidssamtaler med lokale modeller

### Sikkerhet og personvern

- All behandling skjer lokalt – ingen data sendes til skyen
- Egnet for applikasjoner som håndterer sensitive personopplysninger (helsevesen, finans)
- Oppfyller krav til datasuverenitet
- Foundry Local kjører utelukkende på lokal maskinvare

## Få hjelp

### Dokumentasjon

- **Hoved-README**: [README.md](README.md) - Oversikt over repositoriet og læringsløp
- **Studieveiledning**: [STUDY_GUIDE.md](STUDY_GUIDE.md) - Læringsressurser og tidsplan
- **Støtte**: [SUPPORT.md](SUPPORT.md) - Slik får du hjelp
- **Sikkerhet**: [SECURITY.md](SECURITY.md) - Rapportering av sikkerhetsproblemer

### Støtte fra fellesskapet

- **GitHub Issues**: [Rapporter feil eller be om funksjoner](https://github.com/microsoft/edgeai-for-beginners/issues)
- **GitHub Discussions**: [Still spørsmål og del ideer](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **Foundry Local Issues**: [Tekniske problemer med Foundry Local](https://github.com/microsoft/Foundry-Local/issues)

### Kontakt

- **Vedlikeholdere**: Se [CODEOWNERS](https://github.com/microsoft/edgeai-for-beginners/blob/main/.github/CODEOWNERS)
- **Sikkerhetsproblemer**: Følg retningslinjene for ansvarlig varsling i [SECURITY.md](SECURITY.md)
- **Microsoft Support**: Kontakt Microsofts kundestøtte for bedriftsstøtte

### Flere ressurser

- **Microsoft Learn**: [Læringsløp innen AI og maskinlæring](https://learn.microsoft.com/training/browse/?products=ai-services)
- **Dokumentasjon for Foundry Local**: [Offisiell dokumentasjon](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
- **Eksempler fra fellesskapet**: Se [GitHub Discussions](https://github.com/microsoft/edgeai-for-beginners/discussions) for bidrag fra fellesskapet

---

**Dette er et pedagogisk repositorium med fokus på å lære bort utvikling av Edge AI. Den viktigste typen bidrag er å forbedre det pedagogiske innholdet og legge til/og forbedre eksempelapplikasjoner som demonstrerer Edge AI-konsepter.**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->