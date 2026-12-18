# AGENTS.md

> **Vodnik za razvijalce, ki prispevajo k projektu EdgeAI for Beginners**
> 
> Ta dokument vsebuje izčrpne informacije za razvijalce, agente umetne inteligence in sodelavce, ki delajo s tem repozitorijem. Obravnava nastavitev, poteke dela pri razvoju, testiranje in najboljše prakse.
> 
> **Zadnja posodobitev**: 12. december 2026 | **Različica dokumenta**: 3.1

## Kazalo vsebine

- [Pregled projekta](#project-overview)
- [Struktura repozitorija](#repository-structure)
- [Pogoji](#prerequisites)
- [Ukazi za nastavitev](#setup-commands)
- [Potek dela pri razvoju](#development-workflow)
- [Navodila za testiranje](#testing-instructions)
- [Smernice za slog kode](#code-style-guidelines)
- [Smernice za zahteve za združitev](#pull-request-guidelines)
- [Sistem prevajanja](#translation-system)
- [Integracija Foundry Local](#foundry-local-integration)
- [Gradnja in uvajanje](#build-and-deployment)
- [Pogoste težave in odpravljanje napak](#common-issues-and-troubleshooting)
- [Dodatni viri](#additional-resources)
- [Opombe za ta projekt](#project-specific-notes)
- [Kje poiskati pomoč](#getting-help)

## Pregled projekta

EdgeAI for Beginners je obsežen izobraževalni repozitorij, ki uči razvoj robne umetne inteligence z majhnimi jezikovnimi modeli (SLM-ji). Tečaj obravnava osnove robne umetne inteligence, uvajanje modelov, tehnike optimizacije in izvedbe, pripravljene za produkcijo, z uporabo Microsoft Foundry Local in različnih ogrodij umetne inteligence.

**Ključne tehnologije:**
- Python 3.8+ za splošne primere; Python 3.11+ za primere SDK-ja Foundry Local
- .NET C# (UI/in strojnega učenja)
- JavaScript/Node.js z Electron (za namizne aplikacije)
- Microsoft Foundry Local SDK
- Microsoft Windows ML 
- VSCode AI Toolkit
- OpenAI SDK
- Ogrodja umetne inteligence: LangChain, Semantic Kernel, Chainlit
- Optimizacija modelov: Llama.cpp, Microsoft Olive, OpenVINO, Apple MLX

**Vrsta repozitorija:** Izobraževalna vsebina z 8 moduli in 10 obsežnimi vzorčnimi aplikacijami

**Arhitektura:** Učna pot z več moduli in praktičnimi primeri, ki prikazujejo vzorce uvajanja robne umetne inteligence

## Struktura repozitorija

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

## Pogoji

### Zahtevana orodja

- **Python 3.11+** – za primere Foundry Local SDK 2.5.0; drugi primeri imajo lahko svoje zahteve
- **Node.js 16+** – za vzorčno aplikacijo Electron
- **Git** – za nadzor različic
- **Microsoft Foundry Local** – za lokalno izvajanje modelov umetne inteligence

### Priporočena orodja

- **Visual Studio Code** – z razširitvami Python, Jupyter in Pylance
- **Windows Terminal** – za boljšo izkušnjo z ukazno vrstico (uporabniki sistema Windows)
- **Docker** – za razvoj v vsebnikih (izbirno)

### Sistemske zahteve

- **Pomnilnik RAM**: najmanj 8 GB, za uporabo več modelov priporočamo 16 GB ali več
- **Prostor na disku**: 10 GB ali več prostega prostora za modele in odvisnosti
- **Operacijski sistem**: Windows 10/11, macOS 11+ ali Linux (Ubuntu 20.04+)
- **Strojna oprema**: CPE s podporo za AVX2; grafični procesor (CUDA, Qualcomm NPU) izbirno, vendar priporočeno

### Potrebno predznanje

- Osnovno razumevanje programiranja v Pythonu
- Poznavanje vmesnikov ukazne vrstice
- Razumevanje konceptov umetne inteligence/in strojnega učenja (za razvoj primerov)
- Poteki dela Git in postopki za zahteve za združitev

## Ukazi za nastavitev

### Nastavitev repozitorija

```bash
# Clone the repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners

# No build step required - this is primarily an educational content repository
```

### Nastavitev vzorčnih aplikacij Python (vzorci Module08 in Workshop)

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

### Nastavitev vzorčne aplikacije Node.js (Primer 08 – aplikacija za klepet za Windows)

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

### Nastavitev Foundry Local

Za izvajanje vzorčnih aplikacij potrebujete Foundry Local. Prenesite ga in namestite iz uradnega repozitorija:

**Namestitev:**
- **Windows**: `winget install Microsoft.FoundryLocal`
- **macOS**: `brew tap microsoft/foundrylocal && brew install foundrylocal`
- **Ročno**: Prenesite s strani [z izdajami](https://github.com/microsoft/Foundry-Local/releases)

**Hitri začetek:**
```bash
# Run a small model in the current Foundry Local catalog
foundry run qwen3-0.6b

# List available models
foundry model list

# Check service status
foundry server status
```

**Opomba**: Foundry Local samodejno izbere najboljšo različico modela za vašo strojno opremo (grafični procesor CUDA, Qualcomm NPU ali CPE).

### Stanje GA in navodila za API

- Microsoft je Foundry Local razglasil za splošno dostopen, vendar ne predpostavljajte, da imajo vsi SDK-ji ali orodja enak življenjski cikel. Na dan 2026-12-13 je najnovejši paket Python na `foundry-local-sdk` PyPI razvrščen kot Alpha; tudi starejši paket 1.2.4 je razvrščen kot Alpha. Za te primere uporabite pripeti paket 2.5.0, njegov API za Python pa označujte kot Alpha, dokler uradni metapodatki paketa ne potrdijo izdaje GA.
- CLI Foundry Local ima v Microsoft Learn stanje Preview. Najnovejša izdaja CLI-ja je `cli-preview-0.14.0`; navodila za CLI označujte kot Preview in ne kot GA.
- Primeri uporabe oblaka Azure v tečaju temeljijo na splošno dostopnem API-ju Microsoft Foundry Models v1, združljivem z OpenAI. Osnovni URL nastavite na `<resource-endpoint>/openai/v1/`; ne dodajajte časovno določenega parametra `api-version` . Tečaj trenutno ne uporablja `azure-ai-projects`, zato ga ne dodajajte kot neuporabljeno odvisnost.
- Najnižja zahtevana različica odjemalca OpenAI za Python v okoljih tečaja je `3.68.0`. To minimalno različico uskladite v vseh datotekah requirements in celicah z namestitvijo v zvezkih.

Uradni viri s podatki o stanju:

- [Obvestilo o splošni dostopnosti Foundry Local](https://devblogs.microsoft.com/foundry/foundry-local-ga/)
- [Foundry Local Python SDK na PyPI](https://pypi.org/project/foundry-local-sdk/)
- [Referenca CLI-ja Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
- [Življenjski cikel API-ja Microsoft Foundry Models v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [OpenAI Python SDK na PyPI](https://pypi.org/project/openai/)

## Potek dela pri razvoju

### Razvoj vsebine

Ta repozitorij vsebuje predvsem **izobraževalno vsebino v Markdownu**. Pri spreminjanju:

1. urejajte datoteke `.md` v ustreznih imenikih modulov
2. Upoštevajte obstoječe vzorce oblikovanja
3. Poskrbite, da so primeri kode pravilni in preizkušeni
4. Po potrebi posodobite ustrezno prevedeno vsebino (ali prepustite to avtomatizaciji)

### Razvoj vzorčnih aplikacij

Za vzorčne aplikacije Python v Module08 (vzorci 01–07, 09–10):
```bash
cd Module08
python samples/01/chat_quickstart.py "Test message"
```

Za vzorčne aplikacije Python v Workshop:
```bash
cd Workshop/samples/session01
python chat_bootstrap.py "Test message"
```

Za vzorčno aplikacijo Electron (vzorec 08):
```bash
cd Module08/samples/08
npm run dev  # Development with hot reload
```

### Testiranje vzorčnih aplikacij

Vzorčne aplikacije Python nimajo avtomatiziranih testov, vendar jih lahko preverite tako, da jih zaženete:
```bash
# Test basic chat functionality
python samples/01/chat_quickstart.py "Hello"

# Test with specific model
set MODEL=phi-4-mini
python samples/02/openai_sdk_client.py
```

Vzorčna aplikacija Electron ima testno infrastrukturo:
```bash
cd Module08/samples/08
npm test           # Run unit tests
npm run test:e2e   # Run end-to-end tests
npm run lint       # Check code style
```

## Navodila za testiranje

### Preverjanje vsebine

Repozitorij uporablja avtomatizirane poteke dela za prevajanje. Za prevode ročno testiranje ni potrebno.

**Ročno preverjanje sprememb vsebine:**
1. Preglejte upodobitev Markdowna s predogledom `.md` datotek
2. Preverite, ali vse povezave vodijo do veljavnih ciljev
3. Preizkusite vse izrezke kode v dokumentaciji
4. Preverite, ali se slike pravilno naložijo

### Testiranje vzorčnih aplikacij

**Module08/vzorčne aplikacije/08 (aplikacija Electron) ima obsežne teste:**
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

**Vzorčne aplikacije Python je treba preizkusiti ročno:**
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

## Smernice za slog kode

### Vsebina Markdown

- Uporabljajte dosledno hierarhijo naslovov (# za naslov, ## za glavne razdelke, ### za podrazdelke)
- Bloke kode opremite z oznakami jezika: ```python, ```bash, ```javascript
- Pri tabelah, seznamih in poudarkih upoštevajte obstoječe oblikovanje
- Poskrbite za berljivo dolžino vrstic (prizadevajte si za ~80–100 znakov, vendar to ni strogo pravilo)
- Za notranje sklice uporabljajte relativne povezave

### Slog kode Python

- Upoštevajte konvencije PEP 8
- Kjer je primerno, uporabljajte tipske namige
- Za funkcije in razrede dodajte dokumentacijske nize
- Uporabljajte pomenska imena spremenljivk
- Funkcije naj bodo osredotočene in jedrnate

### Slog kode JavaScript/in Node.js

```bash
# Electron sample follows ESLint configuration
cd Module08/samples/08
npm run lint        # Check for style issues
npm run lint:fix    # Auto-fix style issues
npm run format      # Format with Prettier
```

**Ključne konvencije:**
- Za vzorec 08 je na voljo konfiguracija ESLint
- Za oblikovanje kode uporabite Prettier
- Uporabljajte sodobno sintakso ES6+
- Upoštevajte obstoječe vzorce v kodni zbirki

## Smernice za zahteve za združitev

### Potek dela za prispevke

1. **Razvejte repozitorij** in ustvarite novo vejo iz `main`
2. **Izvedite spremembe** v skladu s smernicami za slog kode
3. **Temeljito preizkusite** po zgornjih navodilih za testiranje
4. **Oddajte objavo z jasnim sporočilom** po obliki konvencionalnih objav
5. **Potisnite spremembe v svoj razvejani repozitorij** in ustvarite zahtevo za združitev
6. **Odzovite se na povratne informacije** vzdrževalcev med pregledom

### Konvencija poimenovanja vej

- `feature/<module>-<description>` – za nove funkcije ali vsebino
- `fix/<module>-<description>` – za odpravljanje napak
- `docs/<description>` – za izboljšave dokumentacije
- `refactor/<description>` – za preoblikovanje kode

### Oblika sporočila objave

Upoštevajte konvencijo [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(<scope>): <description>

[optional body]

[optional footer]
```

**Primeri:**
```
feat(Module08): add intent-based routing notebook
docs(AGENTS): update Foundry Local setup instructions
fix(samples/08): resolve Electron build issue
```

### Oblika naslova
```
[ModuleXX] Brief description of change
```
ali
```
[Module08/samples/XX] Description for sample changes
```

### Kodeks ravnanja

Vsi sodelavci morajo upoštevati [Kodeks ravnanja za odprtokodno programsko opremo Microsoft](https://opensource.microsoft.com/codeofconduct/). Pred prispevanjem preglejte datoteko [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) .

### Pred oddajo

**Za spremembe vsebine:**
- Oglejte si predogled vseh spremenjenih datotek Markdown
- Preverite, ali povezave in slike delujejo
- Preverite tipkarske in slovnične napake

**Za spremembe vzorčne kode (Module08/vzorčne aplikacije/08):**
```bash
npm run lint
npm test
```

**Za spremembe vzorčnih aplikacij Python:**
- Preverite, ali se vzorčna aplikacija uspešno zažene
- Preverite delovanje obravnave napak
- Preverite združljivost s Foundry Local

### Postopek pregleda

- Izobraževalno vsebino pregledamo glede točnosti in jasnosti
- Delovanje vzorčne kode se preizkusi
- Posodobitve prevodov samodejno obravnava GitHub Actions

## Sistem prevajanja

**POMEMBNO:** Ta repozitorij uporablja samodejno prevajanje prek GitHub Actions.

- Prevodi so v imeniku `/translations/` directory (več kot 50 jezikov)
- Samodejno prek poteka dela `co-op-translator.yml` workflow
- **NE urejajte prevodnih datotek ročno** – prepisane bodo
- Urejajte samo izvorne datoteke v angleščini v korenskem imeniku in imenikih modulov
- Prevodi se samodejno ustvarijo ob potisku sprememb v vejo `main` branch

## Integracija Foundry Local

Večina vzorčnih aplikacij Module08 zahteva, da se izvaja Microsoft Foundry Local.

### Namestitev in nastavitev

**Namestite Foundry Local:**
```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Namestite Python SDK:**
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### Zagon Foundry Local
```bash
# Start the runtime and run a small model from the current catalog
foundry run qwen3-0.6b

# Check service status
foundry server status

# List available models
foundry model list
```

### Uporaba SDK-ja (Python)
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

### Preverjanje Foundry Local
```bash
# Service status and endpoint
foundry server status

# List loaded models (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models

# Note: Port is displayed when running 'foundry server status'
```

### Spremenljivke okolja za vzorčne aplikacije

Večina vzorčnih aplikacij uporablja te spremenljivke okolja:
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

**Opomba**: Foundry Local SDK 2.5.0 privzeto izvaja sklepanje znotraj procesa. Vzorčne aplikacije, ki uporabljajo HTTP, združljiv s OpenAI, morajo izrecno zagnati izbirno spletno storitev in uporabiti njen sporočeni URL. Vzdevki kataloga in razpoložljive različice so odvisni od strojne opreme in se lahko sčasoma spremenijo. Paket Python je razvrščen kot Alpha, CLI pa kot Preview.

## Gradnja in uvajanje

### Uvajanje vsebine

Ta repozitorij je predvsem dokumentacija – za vsebino ni potreben postopek gradnje.

### Gradnja vzorčnih aplikacij

**Aplikacija Electron (Module08/vzorčne aplikacije/08):**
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

**Vzorčne aplikacije Python:**
Postopek gradnje ni potreben – vzorčne aplikacije se zaženejo neposredno z tolmačem Python.

## Pogoste težave in odpravljanje napak

> **Namig**: Oglejte si [težave na GitHubu](https://github.com/microsoft/edgeai-for-beginners/issues) za znane težave in rešitve.

### Kritične težave (Blokirajoče)

#### Foundry Local se ne izvaja
**Težava:** Vzorčne aplikacije se ne zaženejo zaradi napak pri povezavi

**Rešitev:**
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

### Pogoste težave (Zmerne)

#### Težave z navideznim okoljem Python
**Težava:** Napake pri uvažanju modulov

**Rešitev:**
```bash
# Ensure virtual environment is activated
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

#### Težave pri gradnji Electron
**Težava:** Napake pri npm install ali gradnji

**Rešitev:**
```bash
cd Module08/samples/08
# Clean install
npm run clean
rm -rf node_modules package-lock.json
npm install
```

### Težave s potekom dela (Manjše)

#### Spori v poteku dela za prevajanje
**Težava:** Zahteva za združitev prevoda je v sporu z vašimi spremembami

**Rešitev:**
- Urejajte samo izvorne datoteke v angleščini
- Prevode prepustite avtomatiziranemu poteku dela za prevajanje
- Če pride do sporov, združite vejo `main` v svojo vejo, potem ko so prevodi združeni

#### Neuspešni prenosi modelov
**Težava:** Foundry Local ne uspe prenesti modelov

**Rešitev:**
```bash
# Check internet connectivity
# Clear model cache and retry
foundry cache remove <model-alias>
foundry run <model-alias>

# Check available disk space (models can be 2-16GB)
# Verify firewall settings allow downloads
```

## Dodatni viri

### Učne poti
- **Začetna pot:** Moduli 01–02 (7–9 ur)
- **Srednja pot:** Moduli 03–04 (9–11 ur)
- **Napredna pot:** Moduli 05–07 (12–15 ur)
- **Ekspertna pot:** Modul 08 (8–10 ur)
- **Praktična delavnica:** Gradivo za delavnico (6–8 ur)

### Ključne vsebine modulov
- **Module01:** Osnove robne umetne inteligence in primeri uporabe iz resničnega sveta
- **Module02:** Majhni jezikovni modeli (SLM) družine in arhitekture
- **Module03:** Strategije lokalnega uvajanja in uvajanja v oblak
- **Module04:** Optimizacija modelov z več ogrodji (Llama.cpp, Microsoft Olive, OpenVINO, Qualcomm QNN, Apple MLX)
- **Module05:** SLMOps – operacije v produkciji
- **Module06:** Agenti UI in klicanje funkcij
- **Module07:** Implementacije za posamezne platforme
- **Module08:** Orodje Foundry Local z 10 obsežnimi primeri

### Zunanje odvisnosti
- [Microsoft Foundry Local](https://github.com/microsoft/Foundry-Local) - Lokalno izvajalno okolje za modele umetne inteligence z API-jem, združljivim z OpenAI
  - [Dokumentacija](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
  - [SDK za Python 2.5.0](https://github.com/microsoft/Foundry-Local/blob/releases/rel-2.5.0/sdk_v2/python/README.md)
  - [SDK za JavaScript](https://github.com/microsoft/Foundry-Local/tree/main/sdk/javascript)
- [Llama.cpp](https://github.com/ggml-org/llama.cpp) - Ogrodje za optimizacijo
- [Microsoft Olive](https://microsoft.github.io/Olive/) - Zbirka orodij za optimizacijo modelov
- [OpenVINO](https://docs.openvino.ai/) - Intelova zbirka orodij za optimizacijo

## Opombe za posamezne projekte

### Vzorčne aplikacije Module08

Repozitorij vključuje 10 obsežnih vzorčnih aplikacij:

1. **01-REST Chat Quickstart** - Osnovna integracija SDK-ja OpenAI
2. **02-OpenAI SDK Integration** - Napredne funkcije SDK-ja
3. **03-Model Discovery & Benchmarking** - Orodja za primerjavo modelov
4. **04-Chainlit RAG Application** - Generiranje, podprto z iskanjem
5. **05-Multi-Agent Orchestration** - Osnovno usklajevanje agentov
6. **06-Models-as-Tools Router** - Inteligentno usmerjanje modelov
7. **07-Direct API Client** - Nizkonivojska integracija API-ja
8. **08-Windows 11 Chat App** - Namizna aplikacija Electron
9. **09-Advanced Multi-Agent System** - Kompleksno usklajevanje agentov
10. **10-Foundry Tools Framework** - Integracija LangChain/in Semantic Kernel

### Vzorčne aplikacije delavnice

Delavnica vključuje 6 postopno zahtevnejših srečanj s praktičnimi izvedbami:

1. **Srečanje 01** - Začetna nastavitev klepeta z integracijo Foundry Local
2. **Srečanje 02** - Cevovod RAG in vrednotenje z RAGAS
3. **Srečanje 03** - Primerjalno preizkušanje odprtokodnih modelov
4. **Srečanje 04** - Primerjava in izbira modelov
5. **Srečanje 05** - Sistemi za orkestracijo več agentov
6. **Srečanje 06** - Usmerjanje modelov in upravljanje cevovodov

Vsak primer prikazuje različne vidike razvoja umetne inteligence na robu z orodjem Foundry Local.

### Premisleki glede zmogljivosti

- Mali jezikovni modeli so optimizirani za uporabo na robnih napravah (2–16 GB RAM-a)
- Lokalno izvajanje sklepanja zagotavlja odzivne čase 50–500 ms
- Tehnike kvantizacije omogočajo 75-odstotno zmanjšanje velikosti ob 85-odstotni ohranitvi zmogljivosti
- Možnost pogovora v realnem času z lokalnimi modeli

### Varnost in zasebnost

- Vsa obdelava poteka lokalno – podatki se ne pošiljajo v oblak
- Primerno za aplikacije, ki zahtevajo visoko stopnjo zasebnosti (zdravstvo, finance)
- Izpolnjuje zahteve glede suverenosti podatkov
- Foundry Local deluje v celoti na lokalni strojni opremi

## Pomoč

### Dokumentacija

- **Glavni README**: [README.md](README.md) - Pregled repozitorija in učne poti
- **Vodnik za učenje**: [STUDY_GUIDE.md](STUDY_GUIDE.md) - Učna gradiva in časovnica
- **Podpora**: [SUPPORT.md](SUPPORT.md) - Kako pridobiti pomoč
- **Varnost**: [SECURITY.md](SECURITY.md) - Prijava varnostnih težav

### Podpora skupnosti

- **Težave na GitHubu**: [Prijavite napake ali predlagajte funkcije](https://github.com/microsoft/edgeai-for-beginners/issues)
- **Razprave na GitHubu**: [Postavite vprašanja in delite zamisli](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **Težave z orodjem Foundry Local**: [Tehnične težave z orodjem Foundry Local](https://github.com/microsoft/Foundry-Local/issues)

### Stik

- **Vzdrževalci**: Glejte [CODEOWNERS](https://github.com/microsoft/edgeai-for-beginners/blob/main/.github/CODEOWNERS)
- **Varnostne težave**: Upoštevajte odgovorno razkrivanje, opisano v datoteki [SECURITY.md](SECURITY.md)
- **Microsoftova podpora**: Za podporo za podjetja se obrnite na Microsoftovo službo za stranke

### Dodatni viri

- **Microsoft Learn**: [Učne poti za umetno inteligenco in strojno učenje](https://learn.microsoft.com/training/browse/?products=ai-services)
- **Dokumentacija za Foundry Local**: [Uradna dokumentacija](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
- **Vzorci skupnosti**: Oglejte si [Razprave na GitHubu](https://github.com/microsoft/edgeai-for-beginners/discussions) za prispevke skupnosti

---

**To je izobraževalni repozitorij, namenjen učenju razvoja umetne inteligence na robu. Glavni način prispevanja je izboljševanje izobraževalnih vsebin in dodajanje/ter izpopolnjevanje vzorčnih aplikacij, ki prikazujejo koncepte umetne inteligence na robu.**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->