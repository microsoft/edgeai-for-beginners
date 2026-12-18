# AGENTS.md

> **Utvecklarguide för bidrag till EdgeAI for Beginners**
> 
> Det här dokumentet innehåller omfattande information för utvecklare, AI-agenter och bidragsgivare som arbetar med det här kodarkivet. Det beskriver konfiguration, utvecklingsflöden, testning och bästa praxis.
> 
> **Senast uppdaterad**: 12 december 2026 | **Dokumentversion**: 3.1

## Innehållsförteckning

- [Projektöversikt](#project-overview)
- [Kodarkivets struktur](#repository-structure)
- [Förutsättningar](#prerequisites)
- [Konfigurationskommandon](#setup-commands)
- [Utvecklingsflöde](#development-workflow)
- [Testinstruktioner](#testing-instructions)
- [Riktlinjer för kodstil](#code-style-guidelines)
- [Riktlinjer för pull requests](#pull-request-guidelines)
- [Översättningssystem](#translation-system)
- [Foundry Local-integrering](#foundry-local-integration)
- [Bygg och distribution](#build-and-deployment)
- [Vanliga problem och felsökning](#common-issues-and-troubleshooting)
- [Ytterligare resurser](#additional-resources)
- [Projektspecifika anteckningar](#project-specific-notes)
- [Få hjälp](#getting-help)

## Projektöversikt

EdgeAI for Beginners är ett omfattande utbildningskodarkiv som lär ut utveckling av edge-AI med små språkmodeller (SLM:er). Kursen behandlar grunderna i EdgeAI, distribution av modeller, optimeringstekniker och produktionsklara implementationer med Microsoft Foundry Local och olika AI-ramverk.

**Nyckeltekniker:**
- Python 3.8+ för allmänna exempel; Python 3.11+ för exempel med Foundry Local SDK
- .NET C# (AI/ML-exempel)
- JavaScript/Node.js med Electron (för skrivbordsprogram)
- Microsoft Foundry Local SDK
- Microsoft Windows ML 
- VSCode AI Toolkit
- OpenAI SDK
- AI-ramverk: LangChain, Semantic Kernel, Chainlit
- Modelloptimering: Llama.cpp, Microsoft Olive, OpenVINO, Apple MLX

**Typ av kodarkiv:** Utbildningsinnehåll med 8 moduler och 10 omfattande exempelprogram

**Arkitektur:** Lärstig med flera moduler och praktiska exempel som visar mönster för distribution av edge-AI

## Kodarkivets struktur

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

## Förutsättningar

### Verktyg som krävs

- **Python 3.11+** - För exempel med Foundry Local SDK 2.5.0; andra exempel kan ha egna krav
- **Node.js 16+** - För Electron-exempelprogrammet
- **Git** - För versionshantering
- **Microsoft Foundry Local** - För att köra AI-modeller lokalt

### Rekommenderade verktyg

- **Visual Studio Code** - Med tilläggen Python, Jupyter och Pylance
- **Windows Terminal** - För en bättre kommandoradsupplevelse (Windows-användare)
- **Docker** - För utveckling i containrar (valfritt)

### Systemkrav

- **RAM**: Minst 8 GB, 16 GB eller mer rekommenderas för scenarier med flera modeller
- **Lagring**: Minst 10 GB ledigt utrymme för modeller och beroenden
- **Operativsystem**: Windows 10/11, macOS 11+ eller Linux (Ubuntu 20.04+)
- **Maskinvara**: CPU med stöd för AVX2; GPU (CUDA, Qualcomm NPU) valfritt men rekommenderat

### Kunskapskrav

- Grundläggande förståelse för programmering i Python
- Vana vid kommandoradsgränssnitt
- Förståelse för AI-/ML-koncept (för utveckling av exempel)
- Arbetsflöden i Git och processer för pull requests

## Konfigurationskommandon

### Konfigurera kodarkivet

```bash
# Clone the repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners

# No build step required - this is primarily an educational content repository
```

### Konfigurera Python-exempel (Exemplen i Module08 och Workshop)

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

### Konfigurera Node.js-exempel (Exempel 08 – Chatapp för Windows)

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

### Konfigurera Foundry Local

Foundry Local krävs för att köra exemplen. Hämta och installera det från det officiella kodarkivet:

**Installation:**
- **Windows**: `winget install Microsoft.FoundryLocal`
- **macOS**: `brew tap microsoft/foundrylocal && brew install foundrylocal`
- **Manuell**: Hämta från [sidan med versioner](https://github.com/microsoft/Foundry-Local/releases)

**Snabbstart:**
```bash
# Run a small model in the current Foundry Local catalog
foundry run qwen3-0.6b

# List available models
foundry model list

# Check service status
foundry server status
```

**Obs**: Foundry Local väljer automatiskt den bästa modellvarianten för din maskinvara (CUDA-GPU, Qualcomm NPU eller CPU).

### GA-status och vägledning för API:er

- Microsoft har meddelat att Foundry Local är allmänt tillgängligt, men utgå inte från att alla SDK:er och verktyg har samma livscykel. Per 2026-12-13 klassificeras det senaste Python-paketet, `foundry-local-sdk` 2.5.0, som Alpha på PyPI; det tidigare paketet 1.2.4 klassificeras också som Alpha. Använd den låsta versionen 2.5.0 för de här exemplen, men ange att Python-API:t är Alpha tills officiella paketmetadata visar att en GA-version har släppts.
- Foundry Local CLI är i förhandsversion i Microsoft Learn. Den senaste CLI-versionen är `cli-preview-0.14.0`; beskriv CLI-instruktionerna som förhandsversion, inte GA.
- Kursens molnexempel för Azure använder det allmänt tillgängliga, OpenAI-kompatibla API:t Microsoft Foundry Models v1. Ange bas-URL:en till `<resource-endpoint>/openai/v1/`; lägg inte till en daterad `api-version` parameter. Kursen använder för närvarande inte `azure-ai-projects`, så lägg inte till det som ett oanvänt beroende.
- Minimikravet för Python OpenAI-klienten i kursmiljöerna är `3.68.0`. Se till att minimiversionen stämmer överens i alla requirements-filer och installationsceller i anteckningsböcker.

Officiella statusreferenser:

- [Meddelande om GA-versionen av Foundry Local](https://devblogs.microsoft.com/foundry/foundry-local-ga/)
- [Foundry Local Python SDK på PyPI](https://pypi.org/project/foundry-local-sdk/)
- [Referens för Foundry Local CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
- [Livscykel för Microsoft Foundry Models v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [OpenAI Python SDK på PyPI](https://pypi.org/project/openai/)

## Utvecklingsflöde

### Utveckla innehåll

Det här kodarkivet innehåller främst **utbildningsinnehåll i Markdown**. Tänk på följande när du gör ändringar:

1. Redigera `.md` filer i lämpliga modulmappar
2. Följ befintliga formateringsmönster
3. Se till att kodexemplen är korrekta och testade
4. Uppdatera motsvarande översatta innehåll vid behov (eller låt automatiseringen sköta det)

### Utveckling av exempelprogram

För Python-exempel i Module08 (exempel 01–07, 09–10):
```bash
cd Module08
python samples/01/chat_quickstart.py "Test message"
```

För Python-exempel i Workshop:
```bash
cd Workshop/samples/session01
python chat_bootstrap.py "Test message"
```

För Electron-exemplet (exempel 08):
```bash
cd Module08/samples/08
npm run dev  # Development with hot reload
```

### Testa exempelprogram

Python-exemplen har inga automatiserade tester, men de kan valideras genom att köras:
```bash
# Test basic chat functionality
python samples/01/chat_quickstart.py "Hello"

# Test with specific model
set MODEL=phi-4-mini
python samples/02/openai_sdk_client.py
```

Electron-exemplet har en testinfrastruktur:
```bash
cd Module08/samples/08
npm test           # Run unit tests
npm run test:e2e   # Run end-to-end tests
npm run lint       # Check code style
```

## Testinstruktioner

### Validering av innehåll

Kodarkivet använder automatiserade översättningsflöden. Ingen manuell testning krävs för översättningar.

**Manuell validering vid innehållsändringar:**
1. Granska Markdown-renderingen genom att förhandsgranska `.md` filer
2. Kontrollera att alla länkar leder till giltiga mål
3. Testa eventuella kodsnuttar i dokumentationen
4. Kontrollera att bilderna läses in korrekt

### Testning av exempelprogram

**Module08/exempel/08 (Electron-appen) har omfattande tester:**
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

**Python-exempel bör testas manuellt:**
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

## Riktlinjer för kodstil

### Markdown-innehåll

- Använd en konsekvent rubrikhierarki (# för titel, ## för huvudavsnitt, ### för underavsnitt)
- Ange språk för kodblock: ```python, ```bash, ```javascript
- Följ befintlig formatering för tabeller, listor och betoning
- Se till att raderna är lättlästa (sikta på ~80–100 tecken, men det är inget strikt krav)
- Använd relativa länkar för interna referenser

### Kodstil för Python

- Följ PEP 8-konventionerna
- Använd typhintar där det är lämpligt
- Lägg till docstrings för funktioner och klasser
- Använd meningsfulla variabelnamn
- Håll funktionerna fokuserade och koncisa

### JavaScript/Kodstil för Node.js

```bash
# Electron sample follows ESLint configuration
cd Module08/samples/08
npm run lint        # Check for style issues
npm run lint:fix    # Auto-fix style issues
npm run format      # Format with Prettier
```

**Viktiga konventioner:**
- ESLint-konfiguration finns i exempel 08
- Använd Prettier för kodformatering
- Använd modern ES6+-syntax
- Följ befintliga mönster i kodbasen

## Riktlinjer för pull requests

### Arbetsflöde för bidrag

1. **Skapa en fork av kodarkivet** och skapa en ny gren från `main`
2. **Gör dina ändringar** i enlighet med riktlinjerna för kodstil
3. **Testa noggrant** med hjälp av testinstruktionerna ovan
4. **Gör en commit med tydliga meddelanden** enligt formatet för Conventional Commits
5. **Skicka ändringarna till din fork** och skapa en pull request
6. **Besvara återkoppling** från underhållarna under granskningen

### Konvention för grennamn

- `feature/<module>-<description>` - För nya funktioner eller nytt innehåll
- `fix/<module>-<description>` - För felkorrigeringar
- `docs/<description>` - För dokumentationsförbättringar
- `refactor/<description>` - För omstrukturering av kod

### Format för commit-meddelanden

Följ [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(<scope>): <description>

[optional body]

[optional footer]
```

**Exempel:**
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

### Uppförandekod

Alla bidragsgivare måste följa [Microsofts uppförandekod för öppen källkod](https://opensource.microsoft.com/codeofconduct/). Läs igenom [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) innan du bidrar.

### Innan du skickar in

**Vid innehållsändringar:**
- Förhandsgranska alla ändrade Markdown-filer
- Kontrollera att länkar och bilder fungerar
- Kontrollera stavning och grammatik

**Vid ändringar i exempelkod (Module08/exempel/08):**
```bash
npm run lint
npm test
```

**Vid ändringar i Python-exempel:**
- Testa att exemplet körs som förväntat
- Kontrollera att felhanteringen fungerar
- Kontrollera kompatibiliteten med Foundry Local

### Granskningsprocess

- Ändringar i utbildningsinnehåll granskas med avseende på korrekthet och tydlighet
- Exempelkod testas för att säkerställa att den fungerar
- Översättningsuppdateringar hanteras automatiskt av GitHub Actions

## Översättningssystem

**VIKTIGT:** Det här kodarkivet använder automatiserad översättning via GitHub Actions.

- Översättningar finns i katalogen `/translations/` -katalogen (över 50 språk)
- Automatiseras via arbetsflödet `co-op-translator.yml` arbetsflödet
- **Redigera INTE översättningsfiler manuellt** – de skrivs över
- Redigera endast engelska källfiler i rot- och modulmapparna
- Översättningar genereras automatiskt när du pushar till grenen `main` grenen

## Foundry Local-integrering

De flesta Module08-exempel kräver att Microsoft Foundry Local körs.

### Installation och konfiguration

**Installera Foundry Local:**
```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Installera Python SDK:**
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### Starta Foundry Local
```bash
# Start the runtime and run a small model from the current catalog
foundry run qwen3-0.6b

# Check service status
foundry server status

# List available models
foundry model list
```

### Använda SDK (Python)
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

### Verifiera Foundry Local
```bash
# Service status and endpoint
foundry server status

# List loaded models (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models

# Note: Port is displayed when running 'foundry server status'
```

### Miljövariabler för exempel

De flesta exempel använder dessa miljövariabler:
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

**Obs**: Foundry Local SDK 2.5.0 kör som standard inferens i processen. Exempel som använder OpenAI-kompatibel HTTP måste starta den valfria webbtjänsten uttryckligen och använda URL:en som den rapporterar. Katalogalias och tillgängliga varianter beror på maskinvaran och kan förändras över tid. Python-paketet klassificeras som Alpha; CLI är i förhandsversion.

## Bygg och distribution

### Distribution av innehåll

Det här kodarkivet består främst av dokumentation – det krävs ingen byggprocess för innehållet.

### Bygga exempelprogram

**Electron-program (Module08/exempel/08):**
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

**Python-exempel:**
Ingen byggprocess krävs – exemplen körs direkt med Python-tolken.

## Vanliga problem och felsökning

> **Tips**: Se [GitHub Issues](https://github.com/microsoft/edgeai-for-beginners/issues) om du vill hitta kända problem och lösningar.

### Kritiska problem (Blockerande)

#### Foundry Local körs inte
**Problem:** Exempel misslyckas med anslutningsfel

**Lösning:**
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

### Vanliga problem (Måttliga)

#### Problem med virtuell Python-miljö
**Problem:** Importfel för moduler

**Lösning:**
```bash
# Ensure virtual environment is activated
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

#### Problem med Electron-bygget
**Problem:** npm install eller bygget misslyckas

**Lösning:**
```bash
cd Module08/samples/08
# Clean install
npm run clean
rm -rf node_modules package-lock.json
npm install
```

### Problem med arbetsflöden (Mindre)

#### Konflikter i översättningsflödet
**Problem:** Översättnings-PR står i konflikt med dina ändringar

**Lösning:**
- Redigera endast engelska källfiler
- Låt det automatiserade översättningsflödet hantera översättningarna
- Om det uppstår konflikter kan du sammanfoga `main` med din gren när översättningarna har sammanfogats

#### Problem med nedladdning av modeller
**Problem:** Foundry Local kan inte ladda ned modeller

**Lösning:**
```bash
# Check internet connectivity
# Clear model cache and retry
foundry cache remove <model-alias>
foundry run <model-alias>

# Check available disk space (models can be 2-16GB)
# Verify firewall settings allow downloads
```

## Ytterligare resurser

### Lärstigar
- **Nybörjarstig:** Moduler 01–02 (7–9 timmar)
- **Mellannivåstig:** Moduler 03–04 (9–11 timmar)
- **Avancerad stig:** Moduler 05–07 (12–15 timmar)
- **Expertnivåstig:** Modul 08 (8–10 timmar)
- **Praktisk workshop:** Workshopmaterial (6–8 timmar)

### Viktigt modulinnhåll
- **Module01:** Grunderna i EdgeAI och fallstudier från verkligheten
- **Module02:** Små språkmodeller (SLM) familjer och arkitekturer
- **Module03:** Strategier för lokal distribution och molndistribution
- **Module04:** Modelloptimering med flera ramverk (Llama.cpp, Microsoft Olive, OpenVINO, Qualcomm QNN, Apple MLX)
- **Module05:** SLMOps – drift i produktion
- **Module06:** AI-agenter och funktionsanrop
- **Module07:** Plattformsspecifika implementationer
- **Module08:** Foundry Local-verktygslåda med 10 omfattande exempel

### Externa beroenden
- [Microsoft Foundry Local](https://github.com/microsoft/Foundry-Local) - Lokal AI-modellkörning med ett OpenAI-kompatibelt API
  - [Dokumentation](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
  - [Python SDK 2.5.0](https://github.com/microsoft/Foundry-Local/blob/releases/rel-2.5.0/sdk_v2/python/README.md)
  - [JavaScript SDK](https://github.com/microsoft/Foundry-Local/tree/main/sdk/javascript)
- [Llama.cpp](https://github.com/ggml-org/llama.cpp) - Optimeringsramverk
- [Microsoft Olive](https://microsoft.github.io/Olive/) - Verktygslåda för modelloptimering
- [OpenVINO](https://docs.openvino.ai/) - Intels optimeringsverktygslåda

## Projektspecifika anteckningar

### Exempelprogram för Module08

Förrådet innehåller 10 omfattande exempelprogram:

1. **01-REST Chat Quickstart** - Grundläggande integration med OpenAI SDK
2. **02-OpenAI SDK Integration** - Avancerade SDK-funktioner
3. **03-Model Discovery & Benchmarking** - Verktyg för modelljämförelser
4. **04-Chainlit RAG Application** - Retrieval-augmented generation
5. **05-Multi-Agent Orchestration** - Grundläggande agentsamordning
6. **06-Models-as-Tools Router** - Intelligent modellroutning
7. **07-Direct API Client** - API-integration på låg nivå
8. **08-Windows 11 Chat App** - Ursprunglig Electron-datorprogramapp
9. **09-Advanced Multi-Agent System** - Avancerad agentsamordning
10. **10-Foundry Tools Framework** - LangChain/integration med Semantic Kernel

### Exempelprogram för workshopen

Workshopen omfattar 6 sessioner i progression med praktiska implementationer:

1. **Session 01** - Chattstart med Foundry Local-integration
2. **Session 02** - RAG-pipeline och utvärdering med RAGAS
3. **Session 03** - Benchmarking av modeller med öppen källkod
4. **Session 04** - Modelljämförelse och modellval
5. **Session 05** - System för samordning av flera agenter
6. **Session 06** - Modellroutning och pipelinehantering

Varje exempel visar olika aspekter av utveckling av edge-AI med Foundry Local.

### Prestandaöverväganden

- Små språkmodeller (SLM) är optimerade för edge-distribution (2–16 GB RAM)
- Lokal inferens ger svarstider på 50–500 ms
- Kvantiseringsmetoder ger 75 % mindre storlek med 85 % bibehållen prestanda
- Konversationsfunktioner i realtid med lokala modeller

### Säkerhet och integritet

- All bearbetning sker lokalt – inga data skickas till molnet
- Lämpligt för integritetskänsliga tillämpningar (hälso- och sjukvård, finans)
- Uppfyller krav på datasuveränitet
- Foundry Local körs helt på lokal maskinvara

## Få hjälp

### Dokumentation

- **Huvud-README**: [README.md](README.md) - Översikt över förrådet och utbildningsvägar
- **Studiehandledning**: [STUDY_GUIDE.md](STUDY_GUIDE.md) - Utbildningsresurser och tidslinje
- **Support**: [SUPPORT.md](SUPPORT.md) - Så får du hjälp
- **Säkerhet**: [SECURITY.md](SECURITY.md) - Rapportera säkerhetsproblem

### Support från communityn

- **GitHub Issues**: [Rapportera buggar eller föreslå funktioner](https://github.com/microsoft/edgeai-for-beginners/issues)
- **GitHub Discussions**: [Ställ frågor och dela idéer](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **Foundry Local Issues**: [Tekniska problem med Foundry Local](https://github.com/microsoft/Foundry-Local/issues)

### Kontakt

- **Underhållsansvariga**: Se [CODEOWNERS](https://github.com/microsoft/edgeai-for-beginners/blob/main/.github/CODEOWNERS)
- **Säkerhetsproblem**: Följ ansvarsfulla rutiner för sårbarhetsrapportering i [SECURITY.md](SECURITY.md)
- **Microsoft Support**: Kontakta Microsofts kundtjänst för företagssupport

### Ytterligare resurser

- **Microsoft Learn**: [Utbildningsvägar för AI och maskininlärning](https://learn.microsoft.com/training/browse/?products=ai-services)
- **Dokumentation för Foundry Local**: [Officiell dokumentation](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
- **Exempel från communityn**: Kolla [GitHub Discussions](https://github.com/microsoft/edgeai-for-beginners/discussions) för bidrag från communityn

---

**Det här är ett utbildningsförråd med fokus på att lära ut utveckling av edge-AI. Det främsta sättet att bidra är att förbättra utbildningsinnehållet och lägga till/förbättrade exempelprogram som demonstrerar koncept inom edge-AI.**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->