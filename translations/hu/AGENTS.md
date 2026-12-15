# AGENTS.md

> **Fejlesztői útmutató az EdgeAI for Beginners projekthez való hozzájáruláshoz**
> 
> Ez a dokumentum átfogó tájékoztatást nyújt a tárolóval dolgozó fejlesztők, AI-ügynökök és közreműködők számára. Ismerteti a beállítást, a fejlesztési munkafolyamatokat, a tesztelést és a bevált gyakorlatokat.
> 
> **Utolsó frissítés**: 2026. december 12. | **Dokumentumverzió**: 3.1

## Tartalomjegyzék

- [A projekt áttekintése](#project-overview)
- [A tároló felépítése](#repository-structure)
- [Előfeltételek](#prerequisites)
- [Beállítási parancsok](#setup-commands)
- [Fejlesztési munkafolyamat](#development-workflow)
- [Tesztelési útmutató](#testing-instructions)
- [Kódstílus-útmutató](#code-style-guidelines)
- [Pull requestekre vonatkozó útmutató](#pull-request-guidelines)
- [Fordítási rendszer](#translation-system)
- [Foundry Local-integráció](#foundry-local-integration)
- [Build és üzembe helyezés](#build-and-deployment)
- [Gyakori problémák és hibaelhárítás](#common-issues-and-troubleshooting)
- [További források](#additional-resources)
- [A projektre vonatkozó megjegyzések](#project-specific-notes)
- [Segítség kérése](#getting-help)

## A projekt áttekintése

Az EdgeAI for Beginners egy átfogó oktatási tároló, amely Small Language Modellek használatával tanítja az Edge AI fejlesztését (SLM-ek). A tananyag az EdgeAI alapjait, a modellek üzembe helyezését, az optimalizálási technikákat és a Microsoft Foundry Local, valamint különféle AI-keretrendszerek használatával készült, éles környezetben használható megvalósításokat tárgyalja.

**Főbb technológiák:**
- Python 3.8+ az általános példákhoz; Python 3.11+ a Foundry Local SDK-példákhoz
- .NET C# (AI/ML-példák)
- JavaScript/Node.js Electronnal (asztali alkalmazásokhoz)
- Microsoft Foundry Local SDK
- Microsoft Windows ML 
- VSCode AI Toolkit
- OpenAI SDK
- AI-keretrendszerek: LangChain, Semantic Kernel, Chainlit
- Modelloptimalizálás: Llama.cpp, Microsoft Olive, OpenVINO, Apple MLX

**A tároló típusa:** Oktatási tartalmakat tartalmazó tároló 8 modullal és 10 átfogó mintaalkalmazással

**Architektúra:** Többmodulos tanulási út gyakorlati példákkal, amelyek az Edge AI üzembe helyezési mintáit mutatják be

## A tároló felépítése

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

## Előfeltételek

### Szükséges eszközök

- **Python 3.11+** - A Foundry Local SDK 2.5.0-s példáihoz; más példáknak eltérő követelményeik lehetnek
- **Node.js 16+** - Az Electron-mintalkalmazáshoz
- **Git** - Verziókezeléshez
- **Microsoft Foundry Local** - AI-modellek helyi futtatásához

### Ajánlott eszközök

- **Visual Studio Code** - Python-, Jupyter- és Pylance-bővítményekkel
- **Windows Terminal** - A parancssori élmény javításához (Windows-felhasználóknak)
- **Docker** - Konténeralapú fejlesztéshez (nem kötelező)

### Rendszerkövetelmények

- **RAM**: Legalább 8 GB; több modell egyidejű használatához 16 GB vagy több ajánlott
- **Tárhely**: 10 GB vagy több szabad hely a modellek és függőségek számára
- **Operációs rendszer**: Windows 10/11, macOS 11+ vagy Linux (Ubuntu 20.04+)
- **Hardver**: AVX2-t támogató CPU; GPU (CUDA, Qualcomm NPU) nem kötelező, de ajánlott

### Előzetes ismeretek

- A Python-programozás alapvető ismerete
- A parancssori felületek ismerete
- Az AI/ML-fogalmak ismerete (minták fejlesztéséhez)
- A Git-munkafolyamatok és a pull requestek folyamatának ismerete

## Beállítási parancsok

### A tároló beállítása

```bash
# Clone the repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners

# No build step required - this is primarily an educational content repository
```

### Python-minták beállítása (Module08- és Workshop-minták)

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

### Node.js-minta beállítása (08-as minta – Windows Chat App)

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

### A Foundry Local beállítása

A minták futtatásához szükség van a Foundry Localra. Töltse le és telepítse a hivatalos tárolóból:

**Telepítés:**
- **Windows**: `winget install Microsoft.FoundryLocal`
- **macOS**: `brew tap microsoft/foundrylocal && brew install foundrylocal`
- **Manuális**: Letöltés innen: [kiadások oldala](https://github.com/microsoft/Foundry-Local/releases)

**Gyors üzembe helyezés:**
```bash
# Run a small model in the current Foundry Local catalog
foundry run qwen3-0.6b

# List available models
foundry model list

# Check service status
foundry server status
```

**Megjegyzés**: A Foundry Local automatikusan kiválasztja a hardveréhez legmegfelelőbb modellváltozatot (CUDA GPU, Qualcomm NPU vagy CPU).

### GA-státusz és API-útmutatás

- A Microsoft általánosan elérhetőként jelentette be a Foundry Locált, de ne feltételezze, hogy minden SDK vagy eszköz életciklusa azonos. 2026-12-13-i állapot szerint a legújabb Python-csomag, `foundry-local-sdk` a 2.5.0-s verzió, Alpha besorolású a PyPI-n; a korábbi 1.2.4-es csomag szintén Alpha besorolású. Ezekhez a példákhoz a rögzített 2.5.0-s csomagot használja, Python API-ját azonban tekintse Alpha állapotúnak mindaddig, amíg a hivatalos csomagmetaadatok nem jeleznek GA-kiadást.
- A Foundry Local CLI Preview állapotú a Microsoft Learn dokumentációjában. A CLI legújabb kiadása `cli-preview-0.14.0`; a CLI-útmutatásokat Preview, ne pedig GA állapotúként tüntesse fel.
- A tananyag Azure-felhővel kapcsolatos példái az általánosan elérhető Microsoft Foundry Models v1 OpenAI-kompatibilis API-t használják. Állítsa be az alap URL-t erre: `<resource-endpoint>/openai/v1/`; ne adjon hozzá dátumhoz kötött `api-version` paramétert. A tananyag jelenleg nem használja a következőt: `azure-ai-projects`, ezért ne adja hozzá nem használt függőségként.
- A Python OpenAI-ügyfél minimális verziója a tananyag-környezetekben: `3.68.0`. A requirements-fájlokban és a notebookok telepítési celláiban ezt a minimális verziót tartsa egységesen.

Hivatalos státuszra vonatkozó hivatkozások:

- [A Foundry Local GA-bejelentése](https://devblogs.microsoft.com/foundry/foundry-local-ga/)
- [Foundry Local Python SDK a PyPI-n](https://pypi.org/project/foundry-local-sdk/)
- [A Foundry Local CLI dokumentációja](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
- [A Microsoft Foundry Models v1 API életciklusa](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [OpenAI Python SDK a PyPI-n](https://pypi.org/project/openai/)

## Fejlesztési munkafolyamat

### Tartalomfejlesztés

Ez a tároló elsősorban **Markdown-formátumú oktatási tartalmakat**. tartalmaz. Módosítások esetén:

1. Szerkessze a megfelelő modulmappákban található `.md` fájlokat
2. Kövesse a meglévő formázási mintákat
3. Gondoskodjon róla, hogy a kódpéldák pontosak és teszteltek legyenek
4. Szükség esetén frissítse a megfelelő lefordított tartalmat (vagy bízza ezt az automatizálásra)

### Mintalkalmazások fejlesztése

A Module08 Python-mintáihoz (a 01–07. és a 09–10. minta):
```bash
cd Module08
python samples/01/chat_quickstart.py "Test message"
```

A Workshop Python-mintáihoz:
```bash
cd Workshop/samples/session01
python chat_bootstrap.py "Test message"
```

Az Electron-mintához (a 08. minta):
```bash
cd Module08/samples/08
npm run dev  # Development with hot reload
```

### Mintalkalmazások tesztelése

A Python-mintákhoz nincsenek automatizált tesztek, de futtatással ellenőrizhetők:
```bash
# Test basic chat functionality
python samples/01/chat_quickstart.py "Hello"

# Test with specific model
set MODEL=phi-4-mini
python samples/02/openai_sdk_client.py
```

Az Electron-minta tesztelési infrastruktúrával rendelkezik:
```bash
cd Module08/samples/08
npm test           # Run unit tests
npm run test:e2e   # Run end-to-end tests
npm run lint       # Check code style
```

## Tesztelési útmutató

### A tartalom ellenőrzése

A tároló automatizált fordítási munkafolyamatokat használ. A fordítások manuális tesztelése nem szükséges.

**A tartalmi módosítások manuális ellenőrzése:**
1. Ellenőrizze a Markdown megjelenítését az előnézetben `.md` fájlokat
2. Ellenőrizze, hogy minden hivatkozás érvényes célpontra mutat-e
3. Tesztelje a dokumentációban szereplő kódrészleteket
4. Ellenőrizze, hogy a képek megfelelően töltődnek-e be

### Mintalkalmazások tesztelése

**A Module08/mintái/08 (Electron-alkalmazás) átfogó teszteléssel rendelkezik:**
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

**A Python-mintákat manuálisan kell tesztelni:**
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

## Kódstílus-útmutató

### Markdown-tartalom

- Következetes címsorszinteket használjon (# a címhez, ## a fő szakaszokhoz, ### az alszakaszokhoz)
- A kódblokkoknál adja meg a nyelvet: ```python, ```bash, ```javascript
- A táblázatoknál, listáknál és kiemeléseknél kövesse a meglévő formázási mintákat
- Gondoskodjon a sorok olvashatóságáról (törekedjen ~80–100 karakterre, de ez nem szigorú korlát)
- A belső hivatkozásokhoz használjon relatív útvonalakat

### Python-kódstílus

- Kövesse a PEP 8 konvencióit
- Ahol indokolt, használjon típusmegjelöléseket
- Lássa el a függvényeket és osztályokat docstringekkel
- Használjon beszédes változóneveket
- A függvények legyenek célratörők és tömörek

### JavaScript/Node.js-kódstílus

```bash
# Electron sample follows ESLint configuration
cd Module08/samples/08
npm run lint        # Check for style issues
npm run lint:fix    # Auto-fix style issues
npm run format      # Format with Prettier
```

**Főbb konvenciók:**
- A 08. mintában található ESLint-konfiguráció
- Prettier a kód formázásához
- Használjon modern ES6+ szintaxist
- Kövesse a kódbázis meglévő mintáit

## Pull requestekre vonatkozó útmutató

### Közreműködési munkafolyamat

1. **Készítsen forkot a tárolóról** és hozzon létre egy új ágat innen: `main`
2. **Végezze el a módosításokat** a kódstílusra vonatkozó útmutatást követve
3. **Alaposan tesztelje** a fenti tesztelési útmutató szerint
4. **Készítsen egyértelmű üzenetű commitot** a Conventional Commits formátumát követve
5. **Küldje fel a módosításokat a saját forkjába** és hozzon létre egy pull requestet
6. **Válaszoljon a visszajelzésekre** amelyeket az ellenőrzés során a karbantartók adnak

### Ágelnevezési konvenció

- `feature/<module>-<description>` - Új funkciókhoz vagy tartalmakhoz
- `fix/<module>-<description>` - Hibajavításokhoz
- `docs/<description>` - Dokumentációs fejlesztésekhez
- `refactor/<description>` - Kód átalakításához

### Commitüzenet-formátum

Kövesse a [Conventional Commits szabványt](https://www.conventionalcommits.org/):

```
<type>(<scope>): <description>

[optional body]

[optional footer]
```

**Példák:**
```
feat(Module08): add intent-based routing notebook
docs(AGENTS): update Foundry Local setup instructions
fix(samples/08): resolve Electron build issue
```

### Cím formátuma
```
[ModuleXX] Brief description of change
```
vagy
```
[Module08/samples/XX] Description for sample changes
```

### Magatartási kódex

Minden közreműködőnek be kell tartania a [Microsoft nyílt forráskódú projektekre vonatkozó magatartási kódexét](https://opensource.microsoft.com/codeofconduct/). Közreműködés előtt olvassa el a [CODE_OF_CONDUCT.md fájlt](CODE_OF_CONDUCT.md) .

### Beküldés előtt

**Tartalmi módosítások esetén:**
- Tekintse meg az összes módosított Markdown-fájl előnézetét
- Ellenőrizze a hivatkozások és képek működését
- Ellenőrizze az elírásokat és a nyelvtani hibákat

**Mintakód módosítása esetén (A Module08/mintáihoz/08):**
```bash
npm run lint
npm test
```

**Python-minták módosítása esetén:**
- Tesztelje, hogy a minta sikeresen fut-e
- Ellenőrizze a hibakezelés működését
- Ellenőrizze a Foundry Locallal való kompatibilitást

### Ellenőrzési folyamat

- Az oktatási tartalom módosításait a pontosság és az érthetőség szempontjából ellenőrzik
- A kódmintákat működés szempontjából tesztelik
- A fordítási frissítéseket a GitHub Actions automatikusan kezeli

## Fordítási rendszer

**FONTOS:** Ez a tároló automatizált fordítást használ a GitHub Actions segítségével.

- A fordítások a következő mappában találhatók: `/translations/` könyvtár (több mint 50 nyelven)
- Automatizálása a következő munkafolyamattal történik: `co-op-translator.yml` munkafolyamat
- **NE szerkessze manuálisan a fordítási fájlokat** - ezeket felülírja a rendszer
- Csak a gyökérkönyvtárban és a modulmappákban lévő angol forrásfájlokat szerkessze
- A fordítások automatikusan létrejönnek, amikor feltolja a módosításokat a következő ágra: `main` ág

## Foundry Local-integráció

A Module08 legtöbb mintájának futtatásához el kell indítani a Microsoft Foundry Local szolgáltatást.

### Telepítés és beállítás

**A Foundry Local telepítése:**
```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**A Python SDK telepítése:**
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### A Foundry Local indítása
```bash
# Start the runtime and run a small model from the current catalog
foundry run qwen3-0.6b

# Check service status
foundry server status

# List available models
foundry model list
```

### Az SDK használata (Python)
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

### A Foundry Local működésének ellenőrzése
```bash
# Service status and endpoint
foundry server status

# List loaded models (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models

# Note: Port is displayed when running 'foundry server status'
```

### Környezeti változók a mintákhoz

A legtöbb minta a következő környezeti változókat használja:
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

**Megjegyzés**: A Foundry Local SDK 2.5.0 alapértelmezés szerint folyamaton belül futtatja az inferenciát. Az OpenAI-kompatibilis HTTP-t használó minták esetén kifejezetten el kell indítani az opcionális webszolgáltatást, és a jelentett URL-t kell használni. A katalógusbeli aliasok és az elérhető változatok a hardvertől függenek, és idővel változhatnak. A Python-csomag Alpha besorolású; a CLI Preview állapotú.

## Build és üzembe helyezés

### Tartalom üzembe helyezése

Ez a tároló elsősorban dokumentációt tartalmaz – a tartalomhoz nincs szükség buildfolyamatra.

### Mintalkalmazások buildelése

**Electron-alkalmazás (A Module08/mintáihoz/08):**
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

**Python-minták:**
Nincs buildfolyamat – a minták közvetlenül a Python-értelmezővel futtathatók.

## Gyakori problémák és hibaelhárítás

> **Tipp**: Tekintse meg a [GitHub-problémákat](https://github.com/microsoft/edgeai-for-beginners/issues) az ismert problémákért és megoldásokért.

### Kritikus problémák (Blokkoló)

#### A Foundry Local nem fut
**Probléma:** A minták kapcsolódási hibával leállnak

**Megoldás:**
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

### Gyakori problémák (Közepes súlyosságú)

#### Python virtuális környezetével kapcsolatos problémák
**Probléma:** Modulimportálási hibák

**Megoldás:**
```bash
# Ensure virtual environment is activated
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

#### Electron-buildelési problémák
**Probléma:** Az npm install vagy a build sikertelen

**Megoldás:**
```bash
cd Module08/samples/08
# Clean install
npm run clean
rm -rf node_modules package-lock.json
npm install
```

### Munkafolyamattal kapcsolatos problémák (Enyhe)

#### Fordítási munkafolyamatok ütközései
**Probléma:** A fordítási PR ütközik a módosításaival

**Megoldás:**
- Csak az angol forrásfájlokat szerkessze
- A fordításokat bízza az automatizált fordítási munkafolyamatra
- Ütközés esetén egyesítse a következőt: `main` az ágával, miután a fordítások össze lettek egyesítve

#### Modellletöltési hibák
**Probléma:** A Foundry Local nem tudja letölteni a modelleket

**Megoldás:**
```bash
# Check internet connectivity
# Clear model cache and retry
foundry cache remove <model-alias>
foundry run <model-alias>

# Check available disk space (models can be 2-16GB)
# Verify firewall settings allow downloads
```

## További források

### Tanulási útvonalak
- **Kezdő szintű útvonal:** 01–02. modul (7–9 óra)
- **Középhaladó útvonal:** 03–04. modul (9–11 óra)
- **Haladó útvonal:** 05–07. modul (12–15 óra)
- **Szakértői útvonal:** 08. modul (8–10 óra)
- **Gyakorlati workshop:** Workshop-anyagok (6–8 óra)

### A modulok főbb tartalma
- **Module01:** Az EdgeAI alapjai és valós esettanulmányok
- **Module02:** Small Language Model (SLM) családok és architektúrák
- **Module03:** Helyi és felhőalapú üzembe helyezési stratégiák
- **Module04:** Modelloptimalizálás több keretrendszerrel (Llama.cpp, Microsoft Olive, OpenVINO, Qualcomm QNN, Apple MLX)
- **Module05:** SLMOps – éles üzemi működtetés
- **Module06:** MI-ügynökök és függvényhívás
- **Module07:** Platformspecifikus implementációk
- **Module08:** Foundry Local eszközkészlet 10 átfogó mintával

### Külső függőségek
- [Microsoft Foundry Local](https://github.com/microsoft/Foundry-Local) - Helyi MI-modell-futtatókörnyezet OpenAI-kompatibilis API-val
  - [Dokumentáció](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
  - [Python SDK 2.5.0](https://github.com/microsoft/Foundry-Local/blob/releases/rel-2.5.0/sdk_v2/python/README.md)
  - [JavaScript SDK](https://github.com/microsoft/Foundry-Local/tree/main/sdk/javascript)
- [Llama.cpp](https://github.com/ggml-org/llama.cpp) - Optimalizálási keretrendszer
- [Microsoft Olive](https://microsoft.github.io/Olive/) - Modelloptimalizálási eszközkészlet
- [OpenVINO](https://docs.openvino.ai/) - Az Intel optimalizálási eszközkészlete

## Projekt-specifikus megjegyzések

### Module08 mintaprogramok

A tárház 10 átfogó mintaprogramot tartalmaz:

1. **01-REST Chat Quickstart** - Alapszintű OpenAI SDK-integráció
2. **02-OpenAI SDK Integration** - Az SDK speciális funkciói
3. **03-Model Discovery & Benchmarking** - Modell-összehasonlító eszközök
4. **04-Chainlit RAG Application** - Visszakereséssel kiegészített generálás
5. **05-Multi-Agent Orchestration** - Alapszintű ügynökkoordináció
6. **06-Models-as-Tools Router** - Intelligens modellútválasztás
7. **07-Direct API Client** - Alacsony szintű API-integráció
8. **08-Windows 11 Chat App** - Natív Electron asztali alkalmazás
9. **09-Advanced Multi-Agent System** - Összetett ügynökkoordináció
10. **10-Foundry Tools Framework** - LangChain- és/Semantic Kernel-integráció

### Workshop mintaprogramok

A workshop 6 fokozatosan felépülő alkalmat tartalmaz gyakorlati megvalósításokkal:

1. **01. alkalom** - Csevegőalkalmazás elindítása Foundry Local-integrációval
2. **02. alkalom** - RAG-folyamat és értékelés RAGAS-szal
3. **03. alkalom** - Nyílt forráskódú modellek teljesítménytesztelése
4. **04. alkalom** - Modell-összehasonlítás és -kiválasztás
5. **05. alkalom** - Többügynökös koordinációs rendszerek
6. **06. alkalom** - Modellútválasztás és folyamatkezelés

Minden minta az Edge AI-fejlesztés különböző aspektusait mutatja be a Foundry Local használatával.

### Teljesítménnyel kapcsolatos szempontok

- Az SLM-eket peremhálózati telepítésre optimalizálták (2–16 GB RAM)
- A helyi következtetés 50–500 ms-os válaszidőt biztosít
- A kvantálási technikák 75%-os méretcsökkenést érnek el a teljesítmény 85%-ának megtartása mellett
- Valós idejű beszélgetési lehetőségek helyi modellekkel

### Biztonság és adatvédelem

- A feldolgozás teljes egészében helyben történik – nem kerül adat a felhőbe
- Adatvédelem szempontjából érzékeny alkalmazásokhoz is megfelelő (egészségügy, pénzügy)
- Megfelel az adatszuverenitási követelményeknek
- A Foundry Local teljes egészében helyi hardveren fut

## Segítség kérése

### Dokumentáció

- **Fő README**: [README.md](README.md) - A tárház áttekintése és tanulási útvonalak
- **Tanulási útmutató**: [STUDY_GUIDE.md](STUDY_GUIDE.md) - Tanulási források és ütemterv
- **Támogatás**: [SUPPORT.md](SUPPORT.md) - Segítségkérés módja
- **Biztonság**: [SECURITY.md](SECURITY.md) - Biztonsági problémák bejelentése

### Közösségi támogatás

- **GitHub-problémák**: [Hibák bejelentése vagy funkciók kérése](https://github.com/microsoft/edgeai-for-beginners/issues)
- **GitHub-beszélgetések**: [Kérdések feltevése és ötletek megosztása](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **Foundry Local-problémák**: [A Foundry Local műszaki problémái](https://github.com/microsoft/Foundry-Local/issues)

### Kapcsolat

- **Karbantartók**: Lásd a [CODEOWNERS](https://github.com/microsoft/edgeai-for-beginners/blob/main/.github/CODEOWNERS)
- **Biztonsági problémák**: Kövesd a felelős közzétételi eljárást a [SECURITY.md](SECURITY.md)
- **Microsoft-támogatás**: Vállalati támogatásért fordulj a Microsoft ügyfélszolgálatához

### További források

- **Microsoft Learn**: [MI- és gépi tanulási tanulási útvonalak](https://learn.microsoft.com/training/browse/?products=ai-services)
- **Foundry Local-dokumentáció**: [Hivatalos dokumentáció](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
- **Közösségi minták**: Nézd meg a [GitHub-beszélgetések](https://github.com/microsoft/edgeai-for-beginners/discussions) részt a közösség hozzájárulásaiért

---

**Ez egy oktatási célú tárház, amely az Edge AI-fejlesztés tanítására összpontosít. A hozzájárulás elsődleges módja az oktatási tartalom fejlesztése és olyan mintaprogramok hozzáadása, valamint/az Edge AI fogalmait bemutató mintaprogramok továbbfejlesztése.**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->