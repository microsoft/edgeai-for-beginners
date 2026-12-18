# AGENTS.md

> **Ontwikkelaarsgids voor bijdragen aan EdgeAI for Beginners**
> 
> Dit document bevat uitgebreide informatie voor ontwikkelaars, AI-agenten en bijdragers die aan deze repository werken. Het behandelt de configuratie, ontwikkelworkflows, tests en best practices.
> 
> **Laatst bijgewerkt**: 12 december 2026 | **Documentversie**: 3.1

## Inhoudsopgave

- [Projectoverzicht](#project-overview)
- [Repositorystructuur](#repository-structure)
- [Vereisten](#prerequisites)
- [Configuratieopdrachten](#setup-commands)
- [Ontwikkelworkflow](#development-workflow)
- [Testinstructies](#testing-instructions)
- [Richtlijnen voor codestijl](#code-style-guidelines)
- [Richtlijnen voor pull requests](#pull-request-guidelines)
- [Vertaalsysteem](#translation-system)
- [Foundry Local-integratie](#foundry-local-integration)
- [Bouwen en implementeren](#build-and-deployment)
- [Veelvoorkomende problemen en oplossingen](#common-issues-and-troubleshooting)
- [Aanvullende bronnen](#additional-resources)
- [Projectspecifieke opmerkingen](#project-specific-notes)
- [Hulp krijgen](#getting-help)

## Projectoverzicht

EdgeAI for Beginners is een uitgebreide educatieve repository waarin ontwikkeling van Edge AI met kleine taalmodellen wordt onderwezen (SLM's). De cursus behandelt de basisprincipes van EdgeAI, modelimplementatie, optimalisatietechnieken en productieklare implementaties met Microsoft Foundry Local en diverse AI-frameworks.

**Belangrijke technologieën:**
- Python 3.8+ voor algemene voorbeelden; Python 3.11+ voor Foundry Local SDK-voorbeelden
- .NET C# (AI/ML-voorbeelden)
- JavaScript/Node.js met Electron (voor desktoptoepassingen)
- Microsoft Foundry Local SDK
- Microsoft Windows ML 
- VSCode AI Toolkit
- OpenAI SDK
- AI-frameworks: LangChain, Semantic Kernel, Chainlit
- Modeloptimalisatie: Llama.cpp, Microsoft Olive, OpenVINO, Apple MLX

**Repositorytype:** Repository met educatieve inhoud, met 8 modules en 10 uitgebreide voorbeeldtoepassingen

**Architectuur:** Leertraject met meerdere modules en praktische voorbeelden van implementatiepatronen voor edge-AI

## Repositorystructuur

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

## Vereisten

### Benodigde tools

- **Python 3.11+** - Voor Foundry Local SDK 2.5.0-voorbeelden; andere voorbeelden kunnen eigen vereisten hebben
- **Node.js 16+** - Voor de Electron-voorbeeldtoepassing
- **Git** - Voor versiebeheer
- **Microsoft Foundry Local** - Voor het lokaal uitvoeren van AI-modellen

### Aanbevolen tools

- **Visual Studio Code** - Met de Python-, Jupyter- en Pylance-extensies
- **Windows Terminal** - Voor een betere opdrachtregelervaring (Windows-gebruikers)
- **Docker** - Voor ontwikkeling in containers (optioneel)

### Systeemvereisten

- **RAM**: Minimaal 8 GB; 16 GB of meer aanbevolen voor scenario's met meerdere modellen
- **Opslagruimte**: 10 GB of meer vrije ruimte voor modellen en afhankelijkheden
- **Besturingssysteem**: Windows 10/11, macOS 11+ of Linux (Ubuntu 20.04+)
- **Hardware**: CPU met AVX2-ondersteuning; GPU (CUDA, Qualcomm NPU) optioneel maar aanbevolen

### Benodigde voorkennis

- Basiskennis van programmeren in Python
- Bekendheid met opdrachtregelinterfaces
- Inzicht in AI-/ML-concepten (voor het ontwikkelen van voorbeelden)
- Git-workflows en procedures voor pull requests

## Configuratieopdrachten

### Repository configureren

```bash
# Clone the repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners

# No build step required - this is primarily an educational content repository
```

### Python-voorbeelden configureren (Module08- en Workshop-voorbeelden)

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

### Node.js-voorbeelden configureren (Voorbeeld 08 - Windows Chat-app)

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

### Foundry Local configureren

Foundry Local is vereist om de voorbeelden uit te voeren. Download en installeer het vanuit de officiële repository:

**Installatie:**
- **Windows**: `winget install Microsoft.FoundryLocal`
- **macOS**: `brew tap microsoft/foundrylocal && brew install foundrylocal`
- **Handmatig**: Downloaden via de [releases-pagina](https://github.com/microsoft/Foundry-Local/releases)

**Snel aan de slag:**
```bash
# Run a small model in the current Foundry Local catalog
foundry run qwen3-0.6b

# List available models
foundry model list

# Check service status
foundry server status
```

**Opmerking**: Foundry Local selecteert automatisch de beste modelvariant voor uw hardware (CUDA-GPU, Qualcomm NPU of CPU).

### GA-status en API-richtlijnen

- Microsoft heeft Foundry Local algemeen beschikbaar verklaard, maar ga er niet van uit dat elke SDK of tool dezelfde levenscyclus heeft. Op 2026-12-13 is het nieuwste Python-pakket, `foundry-local-sdk` 2.5.0, op PyPI geclassificeerd als Alpha; ook het eerdere pakket 1.2.4 is geclassificeerd als Alpha. Gebruik voor deze voorbeelden de vastgezette versie 2.5.0, maar beschrijf de Python-API als Alpha totdat de officiële pakketmetadata een GA-release aangeeft.
- De Foundry Local CLI heeft de status Preview in Microsoft Learn. De nieuwste CLI-release is `cli-preview-0.14.0`; beschrijf CLI-instructies als Preview, niet als GA.
- De Azure-cloudvoorbeelden van de cursus gebruiken de algemeen beschikbare Microsoft Foundry Models v1 OpenAI-compatibele API. Stel de basis-URL in op `<resource-endpoint>/openai/v1/`; voeg geen gedateerde `api-version` parameter toe. De cursus gebruikt momenteel geen `azure-ai-projects`, dus voeg deze niet toe als ongebruikte afhankelijkheid.
- Het minimum voor de Python OpenAI-client in de cursusomgevingen is `3.68.0`. Zorg dat dit minimum overeenkomt in requirements-bestanden en installatiecellen van notebooks.

Officiële statusverwijzingen:

- [Aankondiging van Foundry Local GA](https://devblogs.microsoft.com/foundry/foundry-local-ga/)
- [Foundry Local Python SDK op PyPI](https://pypi.org/project/foundry-local-sdk/)
- [Naslaginformatie over Foundry Local CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
- [Levenscyclus van de Microsoft Foundry Models v1-API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [OpenAI Python SDK op PyPI](https://pypi.org/project/openai/)

## Ontwikkelworkflow

### Inhoud ontwikkelen

Deze repository bevat voornamelijk **educatieve Markdown-inhoud**. Houd bij wijzigingen rekening met het volgende:

1. Bewerk `.md` bestanden in de juiste moduledirectories
2. Volg bestaande opmaakpatronen
3. Zorg dat codevoorbeelden correct zijn en zijn getest
4. Werk de overeenkomstige vertaalde inhoud indien nodig bij (of laat de automatisering dit afhandelen)

### Voorbeeldtoepassingen ontwikkelen

Voor Python-voorbeelden van Module08 (voorbeelden 01-07, 09-10):
```bash
cd Module08
python samples/01/chat_quickstart.py "Test message"
```

Voor Python-voorbeelden van de Workshop:
```bash
cd Workshop/samples/session01
python chat_bootstrap.py "Test message"
```

Voor het Electron-voorbeeld (voorbeeld 08):
```bash
cd Module08/samples/08
npm run dev  # Development with hot reload
```

### Voorbeeldtoepassingen testen

Python-voorbeelden hebben geen geautomatiseerde tests, maar kunnen worden gecontroleerd door ze uit te voeren:
```bash
# Test basic chat functionality
python samples/01/chat_quickstart.py "Hello"

# Test with specific model
set MODEL=phi-4-mini
python samples/02/openai_sdk_client.py
```

Het Electron-voorbeeld heeft een testinfrastructuur:
```bash
cd Module08/samples/08
npm test           # Run unit tests
npm run test:e2e   # Run end-to-end tests
npm run lint       # Check code style
```

## Testinstructies

### Inhoud valideren

De repository gebruikt geautomatiseerde vertaalworkflows. Voor vertalingen is geen handmatige test nodig.

**Handmatige validatie van inhoudswijzigingen:**
1. Controleer de Markdown-weergave door een voorbeeld van `.md` bestanden
2. te bekijken
3. Controleer of alle links naar geldige doelen verwijzen
4. Test eventuele codefragmenten in de documentatie

### Controleer of afbeeldingen correct worden geladen

**Module08/voorbeelden/08 (Electron-app) heeft uitgebreide tests:**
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

**Python-voorbeelden moeten handmatig worden getest:**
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

## Richtlijnen voor codestijl

### Markdown-inhoud

- Gebruik een consistente koppenhiërarchie (# voor de titel, ## voor hoofdsecties, ### voor subsecties)
- Voeg codeblokken met taalaanduidingen toe: ```python, ```bash, ```javascript
- Volg de bestaande opmaak voor tabellen, lijsten en nadruk
- Houd regels goed leesbaar (streef naar ~80-100 tekens, maar dit is geen strikte regel)
- Gebruik relatieve links voor interne verwijzingen

### Python-codestijl

- Volg de conventies van PEP 8
- Gebruik waar passend typeaanwijzingen
- Voeg docstrings toe aan functies en klassen
- Gebruik betekenisvolle variabelenamen
- Houd functies doelgericht en beknopt

### JavaScript-/codestijl voor Node.js

```bash
# Electron sample follows ESLint configuration
cd Module08/samples/08
npm run lint        # Check for style issues
npm run lint:fix    # Auto-fix style issues
npm run format      # Format with Prettier
```

**Belangrijke conventies:**
- ESLint-configuratie opgenomen in voorbeeld 08
- Prettier voor codeopmaak
- Gebruik moderne ES6+-syntaxis
- Volg bestaande patronen in de codebase

## Richtlijnen voor pull requests

### Bijdrageworkflow

1. **Fork de repository** en maak een nieuwe branch op basis van `main`
2. **Voer uw wijzigingen door** volgens de richtlijnen voor codestijl
3. **Test grondig** aan de hand van de bovenstaande testinstructies
4. **Commit met duidelijke berichten** volgens de conventionele commitindeling
5. **Push naar uw fork** en maak een pull request aan
6. **Reageer op feedback** van beheerders tijdens de beoordeling

### Conventie voor branchnamen

- `feature/<module>-<description>` - Voor nieuwe functies of inhoud
- `fix/<module>-<description>` - Voor bugfixes
- `docs/<description>` - Voor verbeteringen aan de documentatie
- `refactor/<description>` - Voor code-refactoring

### Indeling van commitberichten

Volg [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(<scope>): <description>

[optional body]

[optional footer]
```

**Voorbeelden:**
```
feat(Module08): add intent-based routing notebook
docs(AGENTS): update Foundry Local setup instructions
fix(samples/08): resolve Electron build issue
```

### Titelindeling
```
[ModuleXX] Brief description of change
```
of
```
[Module08/samples/XX] Description for sample changes
```

### Gedragscode

Alle bijdragers moeten de [Gedragscode voor opensourcesoftware van Microsoft](https://opensource.microsoft.com/codeofconduct/)volgen. Lees [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) voordat u bijdraagt.

### Voordat u een bijdrage indient

**Voor inhoudswijzigingen:**
- Bekijk een voorbeeld van alle gewijzigde Markdown-bestanden
- Controleer of links en afbeeldingen werken
- Controleer op type- en grammaticafouten

**Voor wijzigingen in voorbeeldcode (Module08/voorbeelden/08):**
```bash
npm run lint
npm test
```

**Voor wijzigingen in Python-voorbeelden:**
- Test of het voorbeeld succesvol wordt uitgevoerd
- Controleer of foutafhandeling werkt
- Controleer de compatibiliteit met Foundry Local

### Beoordelingsproces

- Wijzigingen in educatieve inhoud worden beoordeeld op nauwkeurigheid en helderheid
- Codevoorbeelden worden getest op functionaliteit
- Vertaalupdates worden automatisch afgehandeld door GitHub Actions

## Vertaalsysteem

**BELANGRIJK:** Deze repository gebruikt geautomatiseerde vertaling via GitHub Actions.

- Vertalingen staan in de `/translations/` directory (meer dan 50 talen)
- Geautomatiseerd via de `co-op-translator.yml` workflow
- **Bewerk vertaalbestanden NIET handmatig** - ze worden overschreven
- Bewerk alleen Engelstalige bronbestanden in de hoofdmap en moduledirectories
- Vertalingen worden automatisch gegenereerd wanneer er naar de branch `main` wordt gepusht

## Foundry Local-integratie

Voor de meeste Module08-voorbeelden moet Microsoft Foundry Local actief zijn.

### Installatie en configuratie

**Foundry Local installeren:**
```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Python SDK installeren:**
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### Foundry Local starten
```bash
# Start the runtime and run a small model from the current catalog
foundry run qwen3-0.6b

# Check service status
foundry server status

# List available models
foundry model list
```

### SDK-gebruik (Python)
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

### Foundry Local controleren
```bash
# Service status and endpoint
foundry server status

# List loaded models (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models

# Note: Port is displayed when running 'foundry server status'
```

### Omgevingsvariabelen voor voorbeelden

De meeste voorbeelden gebruiken deze omgevingsvariabelen:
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

**Opmerking**: Foundry Local SDK 2.5.0 voert standaard inferentie uit binnen het proces. Voorbeelden die OpenAI-compatibele HTTP gebruiken, moeten de optionele webservice expliciet starten en de gerapporteerde URL gebruiken. Catalogusaliases en beschikbare varianten zijn afhankelijk van de hardware en kunnen in de loop der tijd veranderen. Het Python-pakket is geclassificeerd als Alpha; de CLI als Preview.

## Bouwen en implementeren

### Inhoud implementeren

Deze repository bestaat voornamelijk uit documentatie; voor de inhoud is geen bouwproces nodig.

### Voorbeeldtoepassingen bouwen

**Electron-toepassing (Module08/voorbeelden/08):**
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

**Python-voorbeelden:**
Geen bouwproces nodig: voorbeelden worden rechtstreeks met de Python-interpreter uitgevoerd.

## Veelvoorkomende problemen en oplossingen

> **Tip**: Bekijk de [GitHub Issues](https://github.com/microsoft/edgeai-for-beginners/issues) voor bekende problemen en oplossingen.

### Kritieke problemen (Blokkerend)

#### Foundry Local is niet actief
**Probleem:** Voorbeelden mislukken met verbindingsfouten

**Oplossing:**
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

### Veelvoorkomende problemen (Gemiddeld)

#### Problemen met de Python-virtuele omgeving
**Probleem:** Fouten bij het importeren van modules

**Oplossing:**
```bash
# Ensure virtual environment is activated
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

#### Problemen met het bouwen van Electron
**Probleem:** Fouten bij npm install of het bouwen

**Oplossing:**
```bash
cd Module08/samples/08
# Clean install
npm run clean
rm -rf node_modules package-lock.json
npm install
```

### Workflowproblemen (Klein)

#### Conflicten in de vertaalworkflow
**Probleem:** Conflict tussen uw wijzigingen en een vertaalpull-request

**Oplossing:**
- Bewerk alleen Engelstalige bronbestanden
- Laat de geautomatiseerde vertaalworkflow de vertalingen afhandelen
- Als er conflicten optreden, merge dan `main` naar uw branch nadat de vertalingen zijn gemerged

#### Problemen met het downloaden van modellen
**Probleem:** Foundry Local kan geen modellen downloaden

**Oplossing:**
```bash
# Check internet connectivity
# Clear model cache and retry
foundry cache remove <model-alias>
foundry run <model-alias>

# Check available disk space (models can be 2-16GB)
# Verify firewall settings allow downloads
```

## Aanvullende bronnen

### Leertrajecten
- **Traject voor beginners:** Modules 01-02 (7-9 uur)
- **Traject voor gevorderden:** Modules 03-04 (9-11 uur)
- **Traject voor experts:** Modules 05-07 (12-15 uur)
- **Experttraject:** Module 08 (8-10 uur)
- **Praktijkworkshop:** Workshopmateriaal (6-8 uur)

### Belangrijke module-inhoud
- **Module01:** Basisprincipes van EdgeAI en praktijkvoorbeelden
- **Module02:** Klein taalmodel (SLM) families en architecturen
- **Module03:** Strategieën voor lokale implementatie en cloudimplementatie
- **Module04:** Modeloptimalisatie met meerdere frameworks (Llama.cpp, Microsoft Olive, OpenVINO, Qualcomm QNN, Apple MLX)
- **Module05:** SLMOps - productiebeheer
- **Module06:** AI-agenten en functieaanroepen
- **Module07:** Platformspecifieke implementaties
- **Module08:** Foundry Local-toolkit met 10 uitgebreide voorbeelden

### Externe afhankelijkheden
- [Microsoft Foundry Local](https://github.com/microsoft/Foundry-Local) - Lokale AI-modelruntime met een OpenAI-compatibele API
  - [Documentatie](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
  - [Python SDK 2.5.0](https://github.com/microsoft/Foundry-Local/blob/releases/rel-2.5.0/sdk_v2/python/README.md)
  - [JavaScript SDK](https://github.com/microsoft/Foundry-Local/tree/main/sdk/javascript)
- [Llama.cpp](https://github.com/ggml-org/llama.cpp) - Optimalisatieframework
- [Microsoft Olive](https://microsoft.github.io/Olive/) - Toolkit voor modeloptimalisatie
- [OpenVINO](https://docs.openvino.ai/) - Optimalisatietoolkit van Intel

## Projectspecifieke opmerkingen

### Voorbeeldtoepassingen van Module08

De repository bevat 10 uitgebreide voorbeeldtoepassingen:

1. **01-REST Chat Quickstart** - Basisintegratie van de OpenAI SDK
2. **02-OpenAI SDK Integration** - Geavanceerde SDK-functies
3. **03-Model Discovery & Benchmarking** - Hulpmiddelen voor modelvergelijking
4. **04-Chainlit RAG Application** - Retrieval-augmented generation
5. **05-Multi-Agent Orchestration** - Basiscoördinatie van agenten
6. **06-Models-as-Tools Router** - Intelligente modelroutering
7. **07-Direct API Client** - API-integratie op laag niveau
8. **08-Windows 11 Chat App** - Native Electron-desktoptoepassing
9. **09-Advanced Multi-Agent System** - Complexe orkestratie van agenten
10. **10-Foundry Tools Framework** - LangChain/integratie met Semantic Kernel

### Workshop-voorbeeldtoepassingen

De workshop omvat 6 opeenvolgende sessies met praktische implementaties:

1. **Sessie 01** - Chat opstarten met Foundry Local-integratie
2. **Sessie 02** - RAG-pipeline en evaluatie met RAGAS
3. **Sessie 03** - Open-sourcemodellen benchmarken
4. **Sessie 04** - Modellen vergelijken en selecteren
5. **Sessie 05** - Systemen voor orkestratie van meerdere agenten
6. **Sessie 06** - Modelroutering en pipelinebeheer

Elk voorbeeld demonstreert verschillende aspecten van edge-AI-ontwikkeling met Foundry Local.

### Prestatieoverwegingen

- SLM's zijn geoptimaliseerd voor implementatie aan de edge (2-16 GB RAM)
- Lokale inferentie levert responstijden van 50-500 ms
- Kwantiseringstechnieken zorgen voor een verkleining van 75% met behoud van 85% van de prestaties
- Mogelijkheden voor realtimegesprekken met lokale modellen

### Beveiliging en privacy

- Alle verwerking vindt lokaal plaats - er worden geen gegevens naar de cloud verzonden
- Geschikt voor privacygevoelige toepassingen (gezondheidszorg, financiën)
- Voldoet aan vereisten voor datasoevereiniteit
- Foundry Local draait volledig op lokale hardware

## Hulp krijgen

### Documentatie

- **Hoofd-README**: [README.md](README.md) - Overzicht van de repository en leertrajecten
- **Studiegids**: [STUDY_GUIDE.md](STUDY_GUIDE.md) - Leermiddelen en tijdlijn
- **Ondersteuning**: [SUPPORT.md](SUPPORT.md) - Hulp krijgen
- **Beveiliging**: [SECURITY.md](SECURITY.md) - Beveiligingsproblemen melden

### Ondersteuning vanuit de community

- **GitHub Issues**: [Meld bugs of vraag functies aan](https://github.com/microsoft/edgeai-for-beginners/issues)
- **GitHub Discussions**: [Stel vragen en deel ideeën](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **Foundry Local Issues**: [Technische problemen met Foundry Local](https://github.com/microsoft/Foundry-Local/issues)

### Contact

- **Beheerders**: Zie [CODEOWNERS](https://github.com/microsoft/edgeai-for-beginners/blob/main/.github/CODEOWNERS)
- **Beveiligingsproblemen**: Volg de richtlijnen voor verantwoorde openbaarmaking in [SECURITY.md](SECURITY.md)
- **Microsoft-ondersteuning**: Neem voor ondersteuning voor bedrijven contact op met de klantenservice van Microsoft

### Aanvullende bronnen

- **Microsoft Learn**: [Leertrajecten voor AI en machine learning](https://learn.microsoft.com/training/browse/?products=ai-services)
- **Documentatie van Foundry Local**: [Officiële documentatie](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
- **Voorbeelden van de community**: Bekijk [GitHub Discussions](https://github.com/microsoft/edgeai-for-beginners/discussions) voor bijdragen van de community

---

**Dit is een educatieve repository die is gericht op het onderwijzen van Edge AI-ontwikkeling. De belangrijkste manier om bij te dragen is educatieve inhoud verbeteren en voorbeeldtoepassingen toevoegen//verbeteren die Edge AI-concepten demonstreren.**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->