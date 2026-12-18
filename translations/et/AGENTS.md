# AGENTS.md

> **EdgeAI for Beginnersi kaasautorite arendajate juhend**
> 
> See dokument sisaldab põhjalikku teavet selle hoidla kallal töötavatele arendajatele, tehisintellekti agentidele ja kaasautoritele. See käsitleb seadistamist, arendustöövooge, testimist ja häid tavasid.
> 
> **Viimati uuendatud**: 12. detsember 2026 | **Dokumendi versioon**: 3.1

## Sisukord

- [Projekti ülevaade](#project-overview)
- [Hoidla struktuur](#repository-structure)
- [Eeltingimused](#prerequisites)
- [Seadistuskäsud](#setup-commands)
- [Arendustöövoog](#development-workflow)
- [Testimisjuhised](#testing-instructions)
- [Koodistiili juhised](#code-style-guidelines)
- [Tõmbetaotluste juhised](#pull-request-guidelines)
- [Tõlkesüsteem](#translation-system)
- [Foundry Locali integratsioon](#foundry-local-integration)
- [Järk ja juurutamine](#build-and-deployment)
- [Levinud probleemid ja tõrkeotsing](#common-issues-and-troubleshooting)
- [Lisaressursid](#additional-resources)
- [Projektipõhised märkused](#project-specific-notes)
- [Abi küsimine](#getting-help)

## Projekti ülevaade

EdgeAI for Beginners on põhjalik õppematerjalide hoidla, mis õpetab väikeste keelemudelitega servtehisintellekti arendamist (SLM-id). Kursus käsitleb servtehisintellekti põhialuseid, mudelite juurutamist, optimeerimistehnikaid ja tootmiskõlblikke teostusi Microsoft Foundry Locali ning mitmesuguste tehisintellekti raamistike abil.

**Põhitehnoloogiad:**
- Python 3.8+ üldnäidete jaoks; Python 3.11+ Foundry Locali SDK näidete jaoks
- .NET C# (AI/ML-i näited)
- JavaScript/Node.js Electroniga (töölauarakenduste jaoks)
- Microsoft Foundry Local SDK
- Microsoft Windows ML 
- VSCode AI Toolkit
- OpenAI SDK
- Tehisintellekti raamistikud: LangChain, Semantic Kernel, Chainlit
- Mudelite optimeerimine: Llama.cpp, Microsoft Olive, OpenVINO, Apple MLX

**Hoidla tüüp:** Õppematerjalide hoidla, mis sisaldab 8 moodulit ja 10 põhjalikku näidisrakendust

**Arhitektuur:** Mitmest moodulist koosnev õpitee praktiliste näidetega, mis tutvustavad tehisintellekti servseadmetesse juurutamise mustreid

## Hoidla struktuur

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

## Eeltingimused

### Vajalikud tööriistad

- **Python 3.11+** - Foundry Local SDK 2.5.0 näidete jaoks; teistel näidetel võivad olla oma nõuded
- **Node.js 16+** - Electroni näidisrakenduse jaoks
- **Git** - Versioonihalduseks
- **Microsoft Foundry Local** - Tehisintellekti mudelite kohalikuks käitamiseks

### Soovitatavad tööriistad

- **Visual Studio Code** - Python, Jupyter ja Pylance'i laiendustega
- **Windows Terminal** - Mugavamaks käsureal töötamiseks (Windowsi kasutajatele)
- **Docker** - Konteineripõhiseks arenduseks (valikuline)

### Süsteeminõuded

- **Muutmälu**: Vähemalt 8 GB, mitme mudeliga kasutuseks soovitatavalt 16 GB või rohkem
- **Salvestusruum**: Mudelide ja sõltuvuste jaoks vähemalt 10 GB vaba ruumi
- **Operatsioonisüsteem**: Windows 10/11, macOS 11+ või Linux (Ubuntu 20.04+)
- **Riistvara**: AVX2 toega protsessor; GPU (CUDA, Qualcommi NPU) valikuline, kuid soovitatav

### Eelteadmised

- Pythoniga programmeerimise põhialuste tundmine
- Käsurealiideste tundmine
- Tehisintellekti/ML-i mõistete tundmine (näidete arendamiseks)
- Giti töövoogude ja tõmbetaotluste protsesside tundmine

## Seadistuskäsud

### Hoidla seadistamine

```bash
# Clone the repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners

# No build step required - this is primarily an educational content repository
```

### Pythoni näidiste seadistamine (Mooduli 08 ja töötoa näidised)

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

### Node.js-i näidise seadistamine (Näidis 08 – Windowsi vestlusrakendus)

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

### Foundry Locali seadistamine

Näidiste käitamiseks on vaja Foundry Locali. Laadi see alla ja installi ametlikust hoidlast:

**Paigaldamine:**
- **Windows**: `winget install Microsoft.FoundryLocal`
- **macOS**: `brew tap microsoft/foundrylocal && brew install foundrylocal`
- **Käsitsi**: Laadi alla lehelt [väljalasked](https://github.com/microsoft/Foundry-Local/releases)

**Kiirkäivitus:**
```bash
# Run a small model in the current Foundry Local catalog
foundry run qwen3-0.6b

# List available models
foundry model list

# Check service status
foundry server status
```

**Märkus**: Foundry Local valib automaatselt sinu riistvara jaoks sobivaima mudelivariandi (CUDA GPU, Qualcommi NPU või CPU).

### Üldkättesaadavuse olek ja API juhised

- Microsoft teatas Foundry Locali üldkättesaadavaks muutmisest, kuid ära eelda, et kõigil SDK-del ja tööriistadel on sama elutsükkel. Seisuga 2026-12-13 on uusim Pythoni pakett `foundry-local-sdk` 2.5.0 PyPI-s Alpha-olekus; ka varasem pakett 1.2.4 on Alpha-olekus. Kasuta nende näidete jaoks fikseeritud versiooniga 2.5.0 paketti, kuid käsitle selle Pythoni API-t Alpha-versioonina, kuni ametlikud paketi metaandmed näitavad GA-versiooni.
- Foundry Locali CLI on Microsoft Learnis Preview-olekus. CLI uusim väljalase on `cli-preview-0.14.0`; kirjelda CLI juhiseid Preview-, mitte GA-versioonina.
- Kursuse Azure'i pilvenäited kasutavad üldkättesaadavat Microsoft Foundry Models v1 OpenAI-ga ühilduvat API-t. Määra baas-URL-iks `<resource-endpoint>/openai/v1/`; ära lisa kuupäevastatud `api-version` parameetrit. Kursus ei kasuta praegu `azure-ai-projects`; ära lisa seda kasutamata sõltuvusena.
- Kursuse keskkondades kasutatava OpenAI Pythoni kliendi miinimumversioon on `3.68.0`. Hoia see miinimum requirements-failides ja märkmike installimiskäskudes ühtsena.

Ametlikud olekuviited:

- [Foundry Locali GA-teade](https://devblogs.microsoft.com/foundry/foundry-local-ga/)
- [Foundry Locali Pythoni SDK PyPI-s](https://pypi.org/project/foundry-local-sdk/)
- [Foundry Locali CLI viide](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
- [Microsoft Foundry Models v1 API elutsükkel](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [OpenAI Pythoni SDK PyPI-s](https://pypi.org/project/openai/)

## Arendustöövoog

### Sisu arendamine

See hoidla sisaldab peamiselt **Markdownis õppematerjale**. Muudatuste tegemisel:

1. Muuda `.md` faile sobivates moodulikataloogides
2. Järgi olemasolevaid vormingutavasid
3. Veendu, et koodinäited on õiged ja testitud
4. Vajaduse korral uuenda vastavat tõlgitud sisu (või lase automatiseerimisel seda teha)

### Näidisrakenduste arendamine

Mooduli 08 Pythoni näidiste puhul (näidised 01–07 ja 09–10):
```bash
cd Module08
python samples/01/chat_quickstart.py "Test message"
```

Töötoa Pythoni näidiste puhul:
```bash
cd Workshop/samples/session01
python chat_bootstrap.py "Test message"
```

Electroni näidise puhul (näidis 08):
```bash
cd Module08/samples/08
npm run dev  # Development with hot reload
```

### Näidisrakenduste testimine

Pythoni näidistel pole automaatteste, kuid neid saab kontrollida käivitamise teel:
```bash
# Test basic chat functionality
python samples/01/chat_quickstart.py "Hello"

# Test with specific model
set MODEL=phi-4-mini
python samples/02/openai_sdk_client.py
```

Electroni näidisel on testitaristu:
```bash
cd Module08/samples/08
npm test           # Run unit tests
npm run test:e2e   # Run end-to-end tests
npm run lint       # Check code style
```

## Testimisjuhised

### Sisu valideerimine

Hoidla kasutab automaatseid tõlketöövooge. Tõlgete käsitsi testimine pole vajalik.

**Sisu muudatuste käsitsi valideerimine:**
1. Vaata Markdowni renderdust eelvaates `.md` faile
2. Kontrolli, et kõik lingid viiksid kehtivate sihtkohtadeni
3. Testi dokumentatsioonis sisalduvaid koodilõike
4. Kontrolli, et pildid laaditakse õigesti

### Näidisrakenduste testimine

**Mooduli 08/näidistel/08 (Electroni rakendusel) on põhjalik testimine:**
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

**Pythoni näidiseid tuleks testida käsitsi:**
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

## Koodistiili juhised

### Markdowni sisu

- Kasuta pealkirjade hierarhias ühtset stiili (# pealkirja jaoks ## põhijaotiste jaoks ### alajaotiste jaoks)
- Lisa koodiplokkidele keele tähised: ```python, ```bash, ```javascript
- Järgi tabelite, loendite ja rõhutuste puhul olemasolevat vormingut
- Hoia read hästi loetavad (püüa jääda ~80–100 märgi piiresse, kuid see pole range nõue)
- Kasuta sisemiste viidete jaoks suhtelisi linke

### Pythoni koodistiil

- Järgi PEP 8 tavasid
- Kasuta vajaduse korral tüübivihjeid
- Lisa funktsioonidele ja klassidele docstring'id
- Kasuta tähendusrikkaid muutujanimesid
- Hoia funktsioonid konkreetse ülesandega ja lühidad

### JavaScripti/Node.js-i koodistiil

```bash
# Electron sample follows ESLint configuration
cd Module08/samples/08
npm run lint        # Check for style issues
npm run lint:fix    # Auto-fix style issues
npm run format      # Format with Prettier
```

**Põhitavad:**
- Näidises 08 on ESLinti konfiguratsioon
- Kasuta koodi vormindamiseks Prettierit
- Kasuta tänapäevast ES6+ süntaksit
- Järgi koodibaasi olemasolevaid mustreid

## Tõmbetaotluste juhised

### Kaasautorluse töövoog

1. **Tee hoidlast haru** ja loo uus haru lähtepunktist `main`
2. **Tee oma muudatused** järgides koodistiili juhiseid
3. **Testi põhjalikult** kasutades ülaltoodud testimisjuhiseid
4. **Lisa selged sissekandeteated** järgides tavapäraste sissekannete vormingut
5. **Saada muudatused oma harusse** ja loo tõmbetaotlus
6. **Vasta tagasisidele** mida hooldajad ülevaatuse käigus annavad

### Harunimede kokkulepe

- `feature/<module>-<description>` - Uute funktsioonide või sisu jaoks
- `fix/<module>-<description>` - Veaparanduste jaoks
- `docs/<description>` - Dokumentatsiooni täiustamiseks
- `refactor/<description>` - Koodi ümberkorraldamiseks

### Sissekandeteate vorming

Järgi vormingut [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(<scope>): <description>

[optional body]

[optional footer]
```

**Näited:**
```
feat(Module08): add intent-based routing notebook
docs(AGENTS): update Foundry Local setup instructions
fix(samples/08): resolve Electron build issue
```

### Pealkirja vorming
```
[ModuleXX] Brief description of change
```
või
```
[Module08/samples/XX] Description for sample changes
```

### Käitumiskoodeks

Kõik kaasautorid peavad järgima [Microsofti avatud lähtekoodi käitumiskoodeksit](https://opensource.microsoft.com/codeofconduct/). Palun tutvu [CODE_OF_CONDUCT.md-failiga](CODE_OF_CONDUCT.md) enne kaasautorlusega alustamist.

### Enne esitamist

**Sisumuudatuste puhul:**
- Vaata kõigi muudetud Markdowni failide eelvaadet
- Kontrolli, et lingid ja pildid töötavad
- Kontrolli kirjavigu ja grammatikavigu

**Näidiskoodi muudatuste puhul (Mooduli 08/näidised/08):**
```bash
npm run lint
npm test
```

**Pythoni näidiste muudatuste puhul:**
- Testi, et näidis käivitub edukalt
- Kontrolli, et veakäsitlus töötab
- Kontrolli ühilduvust Foundry Localiga

### Ülevaatusprotsess

- Õppematerjalide muudatused vaadatakse üle täpsuse ja selguse suhtes
- Koodinäidiste funktsionaalsust testitakse
- GitHub Actions haldab tõlkeuuendusi automaatselt

## Tõlkesüsteem

**TÄHTIS:** See hoidla kasutab automaatset tõlkimist GitHub Actionsi kaudu.

- Tõlked asuvad kataloogis `/translations/` kataloogis (enam kui 50 keeles)
- Automatiseeritud töövoo kaudu `co-op-translator.yml` töövoog
- **ÄRA muuda tõlkefaile käsitsi** - need kirjutatakse üle
- Muuda ainult ingliskeelseid lähtefaile juur- ja moodulikataloogides
- Tõlked luuakse automaatselt pärast tõukamist harusse `main` harusse

## Foundry Locali integratsioon

Enamiku mooduli 08 näidiste käitamiseks peab Microsoft Foundry Local töötama.

### Paigaldamine ja seadistamine

**Installi Foundry Local:**
```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Installi Pythoni SDK:**
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### Foundry Locali käivitamine
```bash
# Start the runtime and run a small model from the current catalog
foundry run qwen3-0.6b

# Check service status
foundry server status

# List available models
foundry model list
```

### SDK kasutamine (Python)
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

### Foundry Locali kontrollimine
```bash
# Service status and endpoint
foundry server status

# List loaded models (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models

# Note: Port is displayed when running 'foundry server status'
```

### Näidiste keskkonnamuutujad

Enamik näidiseid kasutab järgmisi keskkonnamuutujaid:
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

**Märkus**: Foundry Local SDK 2.5.0 käivitab järeldamise vaikimisi protsessi sees. OpenAI-ga ühilduvat HTTP-d kasutavad näidised peavad valikulise veebiteenuse selgesõnaliselt käivitama ja kasutama teenuse teatatud URL-i. Kataloogi aliased ja saadaval olevad variandid sõltuvad riistvarast ning võivad ajas muutuda. Pythoni pakett on Alpha-olekus; CLI on Preview-olekus.

## Järk ja juurutamine

### Sisu juurutamine

See hoidla koosneb peamiselt dokumentatsioonist – sisu jaoks pole järk vajalik.

### Näidisrakenduste järk

**Electroni rakendus (Mooduli 08/näidised/08):**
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

**Pythoni näidised:**
Järku pole vaja – näidiseid käitatakse otse Pythoni interpretaatoriga.

## Levinud probleemid ja tõrkeotsing

> **Nõuanne**: Vaata [GitHubi probleeme](https://github.com/microsoft/edgeai-for-beginners/issues) teadaolevate probleemide ja lahenduste kohta.

### Kriitilised probleemid (Blokeeriv)

#### Foundry Local ei tööta
**Probleem:** Näidised nurjuvad ühenduse vigade tõttu

**Lahendus:**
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

### Levinud probleemid (Mõõdukas)

#### Pythoni virtuaalkeskkonna probleemid
**Probleem:** Mooduli importimise vead

**Lahendus:**
```bash
# Ensure virtual environment is activated
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

#### Electroni järgu probleemid
**Probleem:** npm install või järgu tõrked

**Lahendus:**
```bash
cd Module08/samples/08
# Clean install
npm run clean
rm -rf node_modules package-lock.json
npm install
```

### Töövoo probleemid (Väike)

#### Tõlketöövoo konfliktid
**Probleem:** Tõlke tõmbetaotlus on sinu muudatustega konfliktis

**Lahendus:**
- Muuda ainult ingliskeelseid lähtefaile
- Lase tõlgetega tegeleda automaatsel tõlketöövool
- Konflikti korral liida `main` oma harusse pärast tõlgete liitmist

#### Mudelite allalaadimise tõrked
**Probleem:** Foundry Local ei saa mudeleid alla laadida

**Lahendus:**
```bash
# Check internet connectivity
# Clear model cache and retry
foundry cache remove <model-alias>
foundry run <model-alias>

# Check available disk space (models can be 2-16GB)
# Verify firewall settings allow downloads
```

## Lisaressursid

### Õpiteed
- **Algajate õpitee:** Moodulid 01–02 (7–9 tundi)
- **Kesktaseme õpitee:** Moodulid 03–04 (9–11 tundi)
- **Edasijõudnute õpitee:** Moodulid 05–07 (12–15 tundi)
- **Ekspertide õpitee:** Moodul 08 (8–10 tundi)
- **Praktiline töötuba:** Töötoa materjalid (6–8 tundi)

### Moodulite põhisisu
- **Moodul 01:** Servtehisintellekti põhialused ja päriselulised juhtumiuuringud
- **Moodul 02:** Väikesed keelemudelid (SLM) perekonnad ja arhitektuurid
- **Moodul 03:** Kohaliku ja pilvepõhise juurutamise strateegiad
- **Module04:** Mudelide optimeerimine mitme raamistikuga (Llama.cpp, Microsoft Olive, OpenVINO, Qualcomm QNN, Apple MLX)
- **Module05:** SLMOps – tootmiskeskkonna toimingud
- **Module06:** Tehisintellekti agendid ja funktsioonikutse
- **Module07:** Platvormispetsiifilised teostused
- **Module08:** Foundry Locali tööriistakomplekt 10 põhjaliku näitega

### Välised sõltuvused
- [Microsoft Foundry Local](https://github.com/microsoft/Foundry-Local) - Kohalik tehisintellekti mudelite käituskeskkond OpenAI-ga ühilduva API-ga
  - [Dokumentatsioon](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
  - [Python SDK 2.5.0](https://github.com/microsoft/Foundry-Local/blob/releases/rel-2.5.0/sdk_v2/python/README.md)
  - [JavaScripti SDK](https://github.com/microsoft/Foundry-Local/tree/main/sdk/javascript)
- [Llama.cpp](https://github.com/ggml-org/llama.cpp) - Optimeerimisraamistik
- [Microsoft Olive](https://microsoft.github.io/Olive/) - Mudeli optimeerimise tööriistakomplekt
- [OpenVINO](https://docs.openvino.ai/) - Inteli optimeerimistööriistakomplekt

## Projektipõhised märkused

### Module08 näidisrakendused

Hoidla sisaldab 10 põhjalikku näidisrakendust:

1. **01-REST-vestluse kiirkäivitus** - OpenAI SDK lihtne integreerimine
2. **02-OpenAI SDK integreerimine** - SDK täiustatud funktsioonid
3. **03-Mudelite avastamine ja võrdlusnäitajate mõõtmine** - Mudelite võrdlustööriistad
4. **04-Chainliti RAG-rakendus** - Otsinguga täiendatud genereerimine
5. **05-Mitme agendi orkestreerimine** - Agentide lihtne koordineerimine
6. **06-Mudelid tööriistadena suunaja** - Nutikas mudelite suunamine
7. **07-Otsene API-klient** - Madala taseme API integreerimine
8. **08-Windows 11 vestlusrakendus** - Algupärane Electroni töölauarakendus
9. **09-Täiustatud mitme agendi süsteem** - Keerukas agentide orkestreerimine
10. **10-Foundry Toolsi raamistik** - LangChain/Semantic Kerneli integreerimine

### Töötoa näidisrakendused

Töötuba sisaldab 6 järjestikust praktiliste teostustega sessiooni:

1. **Sessioon 01** - Vestlusrakenduse käivitamine Foundry Locali integreerimisega
2. **Sessioon 02** - RAG-torujuhe ja hindamine RAGAS-iga
3. **Sessioon 03** - Avatud lähtekoodiga mudelite võrdlusnäitajate mõõtmine
4. **Sessioon 04** - Mudelite võrdlemine ja valimine
5. **Sessioon 05** - Mitme agendi orkestreerimissüsteemid
6. **Sessioon 06** - Mudelite suunamine ja torujuhtmete haldamine

Iga näide tutvustab Foundry Localiga servatehisintellekti arendamise eri aspekte.

### Jõudlusega seotud kaalutlused

- Väikesed keelemudelid on optimeeritud servaseadmetes juurutamiseks (2–16 GB muutmälu)
- Kohalik järeldamine annab vastuse 50–500 ms jooksul
- Kvantimismeetodid vähendavad mudeli mahtu 75%, säilitades 85% jõudlusest
- Kohalike mudelitega saab pidada vestlusi reaalajas

### Turvalisus ja privaatsus

- Kogu töötlemine toimub kohapeal – andmeid pilve ei saadeta
- Sobib privaatsustundlike rakenduste jaoks (tervishoid, rahandus)
- Vastab andmete suveräänsuse nõuetele
- Foundry Local töötab täielikult kohalikus riistvaras

## Abi saamine

### Dokumentatsioon

- **Põhi-README**: [README.md](README.md) - Hoidla ülevaade ja õpiteed
- **Õppematerjal**: [STUDY_GUIDE.md](STUDY_GUIDE.md) - Õppematerjalid ja ajakava
- **Tugi**: [SUPPORT.md](SUPPORT.md) - Kuidas abi saada
- **Turvalisus**: [SECURITY.md](SECURITY.md) - Turvaprobleemidest teatamine

### Kogukonna tugi

- **GitHubi probleemid**: [Teatage vigadest või esitage funktsioonisoove](https://github.com/microsoft/edgeai-for-beginners/issues)
- **GitHubi arutelud**: [Esitage küsimusi ja jagage ideid](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **Foundry Locali probleemid**: [Foundry Locali tehnilised probleemid](https://github.com/microsoft/Foundry-Local/issues)

### Kontakt

- **Haldajad**: Vaadake faili [CODEOWNERS](https://github.com/microsoft/edgeai-for-beginners/blob/main/.github/CODEOWNERS)
- **Turvaprobleemid**: Järgige vastutustundliku avalikustamise juhiseid failis [SECURITY.md](SECURITY.md)
- **Microsofti tugi**: Ettevõtetele mõeldud toe saamiseks võtke ühendust Microsofti klienditeenindusega

### Lisaressursid

- **Microsoft Learn**: [Tehisintellekti ja masinõppe õpiteed](https://learn.microsoft.com/training/browse/?products=ai-services)
- **Foundry Locali dokumentatsioon**: [Ametlik dokumentatsioon](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
- **Kogukonna näited**: Vaadake [GitHubi arutelusid](https://github.com/microsoft/edgeai-for-beginners/discussions) kogukonna panuse kohta

---

**See on õppematerjalide hoidla, mille eesmärk on õpetada servatehisintellekti arendamist. Peamine panustamisviis on õppesisu täiustamine ning/servatehisintellekti kontseptsioone tutvustavate näidisrakenduste lisamine ja täiustamine.**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->