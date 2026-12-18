# AGENTS.md

> **Vodič za razvoj za doprinos projektu EdgeAI for Beginners**
> 
> Ovaj dokument pruža sveobuhvatne informacije za razvojne inženjere, agente umjetne inteligencije i suradnike koji rade na ovom repozitoriju. Obuhvaća postavljanje, tijekove rada za razvoj i testiranje te najbolje prakse.
> 
> **Posljednje ažuriranje**: 12. prosinca 2026. | **Verzija dokumenta**: 3.1

## Sadržaj

- [Pregled projekta](#project-overview)
- [Struktura repozitorija](#repository-structure)
- [Preduvjeti](#prerequisites)
- [Naredbe za postavljanje](#setup-commands)
- [Tijek rada za razvoj](#development-workflow)
- [Upute za testiranje](#testing-instructions)
- [Smjernice za stil koda](#code-style-guidelines)
- [Smjernice za zahtjeve za povlačenje](#pull-request-guidelines)
- [Sustav prevođenja](#translation-system)
- [Integracija s Foundry Local](#foundry-local-integration)
- [Izrada i implementacija](#build-and-deployment)
- [Uobičajeni problemi i otklanjanje poteškoća](#common-issues-and-troubleshooting)
- [Dodatni resursi](#additional-resources)
- [Napomene specifične za projekt](#project-specific-notes)
- [Zatražite pomoć](#getting-help)

## Pregled projekta

EdgeAI for Beginners sveobuhvatan je obrazovni repozitorij za učenje razvoja rubne umjetne inteligencije s malim jezičnim modelima (SLM-ovima). Tečaj obuhvaća osnove rubne umjetne inteligencije, implementaciju modela, tehnike optimizacije i implementacije spremne za produkciju pomoću Microsoft Foundry Local i raznih okvira umjetne inteligencije.

**Ključne tehnologije:**
- Python 3.8+ za opće primjere; Python 3.11+ za primjere SDK-a Foundry Local
- .NET C# (AI/Primjeri ML-a)
- JavaScript/Node.js s Electronom (za stolna računala)
- Microsoft Foundry Local SDK
- Microsoft Windows ML 
- VSCode AI Toolkit
- OpenAI SDK
- Okviri umjetne inteligencije: LangChain, Semantic Kernel, Chainlit
- Optimizacija modela: Llama.cpp, Microsoft Olive, OpenVINO, Apple MLX

**Vrsta repozitorija:** Repozitorij obrazovnog sadržaja s 8 modula i 10 sveobuhvatnih oglednih aplikacija

**Arhitektura:** Put učenja sastavljen od više modula s praktičnim primjerima koji prikazuju obrasce implementacije rubne umjetne inteligencije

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

## Preduvjeti

### Potrebni alati

- **Python 3.11+** - Za primjere Foundry Local SDK 2.5.0; ostali primjeri mogu imati vlastite zahtjeve
- **Node.js 16+** - Za oglednu aplikaciju Electron
- **Git** - Za upravljanje verzijama
- **Microsoft Foundry Local** - Za lokalno pokretanje modela umjetne inteligencije

### Preporučeni alati

- **Visual Studio Code** - S proširenjima Python, Jupyter i Pylance
- **Windows Terminal** - Za bolje iskustvo rada u naredbenom retku (korisnici sustava Windows)
- **Docker** - Za razvoj u spremnicima (neobavezno)

### Zahtjevi sustava

- **RAM**: Najmanje 8 GB; za scenarije s više modela preporučuje se 16 GB ili više
- **Pohrana**: Najmanje 10 GB slobodnog prostora za modele i ovisnosti
- **OS**: Windows 10/11, macOS 11+ ili Linux (Ubuntu 20.04+)
- **Hardver**: Procesor s podrškom za AVX2; GPU (CUDA, Qualcomm NPU) neobavezno, ali preporučeno

### Potrebno predznanje

- Osnovno poznavanje programiranja u Pythonu
- Poznavanje sučelja naredbenog retka
- Poznavanje koncepata/umjetne inteligencije/ML-a (za izradu oglednih primjera)
- Tijekovi rada Gita i postupci za zahtjeve za povlačenje

## Naredbe za postavljanje

### Postavljanje repozitorija

```bash
# Clone the repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners

# No build step required - this is primarily an educational content repository
```

### Postavljanje oglednih primjera za Python (Primjeri Module08 i Workshop)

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

### Postavljanje oglednih primjera za Node.js (Primjer 08 – aplikacija za čavrljanje za Windows)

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

### Postavljanje Foundry Local

Za pokretanje oglednih primjera potreban je Foundry Local. Preuzmite ga i instalirajte iz službenog repozitorija:

**Instalacija:**
- **Windows**: `winget install Microsoft.FoundryLocal`
- **macOS**: `brew tap microsoft/foundrylocal && brew install foundrylocal`
- **Ručno**: Preuzmite s [stranice izdanja](https://github.com/microsoft/Foundry-Local/releases)

**Brzi početak:**
```bash
# Run a small model in the current Foundry Local catalog
foundry run qwen3-0.6b

# List available models
foundry model list

# Check service status
foundry server status
```

**Napomena**: Foundry Local automatski odabire najbolju varijantu modela za vaš hardver (GPU s CUDA-om, Qualcomm NPU ili CPU).

### Status GA i smjernice za API

- Microsoft je objavio da je Foundry Local općenito dostupan, no nemojte pretpostaviti da svi SDK-ovi ili alati imaju isti životni ciklus. Na dan 2026-12-13 najnoviji paket za Python, `foundry-local-sdk` 2.5.0, na PyPI-ju je klasificiran kao Alpha; i raniji paket 1.2.4 klasificiran je kao Alpha. U ovim primjerima upotrebljavajte fiksnu verziju paketa 2.5.0, ali njegov Python API označite kao Alpha dok službeni metapodaci paketa ne navedu izdanje GA.
- CLI alata Foundry Local u Microsoft Learnu označen je kao Preview. Najnovije izdanje CLI-ja je `cli-preview-0.14.0`; upute za CLI označite kao Preview, a ne GA.
- Primjeri u oblaku u ovom tečaju upotrebljavaju općenito dostupan API Microsoft Foundry Models v1 kompatibilan s OpenAI API-jem. Postavite osnovni URL na `<resource-endpoint>/openai/v1/`; nemojte dodavati datirani parametar `api-version` Tečaj trenutačno ne upotrebljava `azure-ai-projects`, stoga ga nemojte dodavati kao neupotrijebljenu ovisnost.
- Minimalna verzija Python klijenta OpenAI u okruženjima tečaja je `3.68.0`. Održavajte tu minimalnu verziju usklađenom u datotekama requirements i ćelijama za instalaciju u bilježnicama.

Službene reference o statusu:

- [Obavijest o općoj dostupnosti Foundry Local](https://devblogs.microsoft.com/foundry/foundry-local-ga/)
- [Foundry Local Python SDK na PyPI-ju](https://pypi.org/project/foundry-local-sdk/)
- [Referenca za CLI alata Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
- [Životni ciklus API-ja Microsoft Foundry Models v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [OpenAI Python SDK na PyPI-ju](https://pypi.org/project/openai/)

## Tijek rada za razvoj

### Razvoj sadržaja

Ovaj repozitorij uglavnom sadrži **obrazovni sadržaj u Markdownu**. Prilikom izmjena:

1. Uredite datoteke `.md` u odgovarajućim direktorijima modula
2. Slijedite postojeće obrasce oblikovanja
3. Provjerite jesu li primjeri koda točni i testirani
4. Po potrebi ažurirajte odgovarajući prevedeni sadržaj (ili prepustite to automatizaciji)

### Razvoj oglednih aplikacija

Za ogledne primjere Pythona u Module08 (primjeri 01–07, 09–10):
```bash
cd Module08
python samples/01/chat_quickstart.py "Test message"
```

Za ogledne primjere Pythona u Workshop:
```bash
cd Workshop/samples/session01
python chat_bootstrap.py "Test message"
```

Za ogledni primjer Electron (primjer 08):
```bash
cd Module08/samples/08
npm run dev  # Development with hot reload
```

### Testiranje oglednih aplikacija

Ogledni primjeri Pythona nemaju automatizirane testove, no možete ih provjeriti tako da ih pokrenete:
```bash
# Test basic chat functionality
python samples/01/chat_quickstart.py "Hello"

# Test with specific model
set MODEL=phi-4-mini
python samples/02/openai_sdk_client.py
```

Ogledni primjer Electron ima infrastrukturu za testiranje:
```bash
cd Module08/samples/08
npm test           # Run unit tests
npm run test:e2e   # Run end-to-end tests
npm run lint       # Check code style
```

## Upute za testiranje

### Provjera sadržaja

U repozitoriju se upotrebljavaju automatizirani tijekovi rada za prevođenje. Ručno testiranje prijevoda nije potrebno.

**Ručna provjera izmjena sadržaja:**
1. Pregledajte prikaz Markdowna tako da pretpregledate `.md` datoteke
2. Provjerite vode li sve poveznice na važeće ciljeve
3. Testirajte sve isječke koda u dokumentaciji
4. Provjerite učitavaju li se slike ispravno

### Testiranje oglednih aplikacija

**Module08/primjeri/08 (aplikacija Electron) ima sveobuhvatno testiranje:**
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

**Ogledne primjere Pythona potrebno je testirati ručno:**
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

## Smjernice za stil koda

### Sadržaj u Markdownu

- Upotrebljavajte dosljednu hijerarhiju naslova (# za naslov, ## za glavne odjeljke, ### za pododjeljke)
- Dodajte jezične oznake blokovima koda: ```python, ```bash, ```javascript
- Slijedite postojeće oblikovanje tablica, popisa i isticanja
- Neka retci budu čitljivi (nastojte da imaju ~80–100 znakova, ali to nije strogo pravilo)
- Za interne reference upotrebljavajte relativne poveznice

### Stil koda za Python

- Slijedite pravila PEP 8
- Po potrebi upotrebljavajte naznake tipova
- Dodajte docstringove funkcijama i klasama
- Upotrebljavajte smislene nazive varijabli
- Neka funkcije budu usmjerene i sažete

### Stil koda za JavaScript/i Node.js

```bash
# Electron sample follows ESLint configuration
cd Module08/samples/08
npm run lint        # Check for style issues
npm run lint:fix    # Auto-fix style issues
npm run format      # Format with Prettier
```

**Ključne konvencije:**
- Uzorak 08 sadrži konfiguraciju ESLinta
- Prettier za oblikovanje koda
- Upotrebljavajte modernu sintaksu ES6+
- Slijedite postojeće obrasce u kodnoj bazi

## Smjernice za zahtjeve za povlačenje

### Tijek rada za doprinos

1. **Izradite račvanje repozitorija** i izradite novu granu na temelju `main`
2. **Unesite svoje izmjene** u skladu sa smjernicama za stil koda
3. **Temeljito testirajte** prema prethodnim uputama za testiranje
4. **Izradite predaju s jasnom porukom** u skladu s formatom Conventional Commits
5. **Pošaljite izmjene u svoje račvanje** i izradite zahtjev za povlačenje
6. **Odgovorite na povratne informacije** koje vam održavatelji daju tijekom pregleda

### Konvencija za imenovanje grana

- `feature/<module>-<description>` - Za nove značajke ili sadržaj
- `fix/<module>-<description>` - Za ispravke programskih pogrešaka
- `docs/<description>` - Za poboljšanja dokumentacije
- `refactor/<description>` - Za refaktoriranje koda

### Format poruke predaje

Slijedite format [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(<scope>): <description>

[optional body]

[optional footer]
```

**Primjeri:**
```
feat(Module08): add intent-based routing notebook
docs(AGENTS): update Foundry Local setup instructions
fix(samples/08): resolve Electron build issue
```

### Format naslova
```
[ModuleXX] Brief description of change
```
ili
```
[Module08/samples/XX] Description for sample changes
```

### Kodeks ponašanja

Svi suradnici moraju se pridržavati [Microsoftova kodeksa ponašanja za otvoreni izvorni kod](https://opensource.microsoft.com/codeofconduct/). Prije doprinosa proučite [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) .

### Prije slanja

**Za izmjene sadržaja:**
- Pregledajte pretpregled svih izmijenjenih Markdown datoteka
- Provjerite funkcioniraju li poveznice i slike
- Provjerite ima li pravopisnih i gramatičkih pogrešaka

**Za izmjene oglednog koda (Module08/primjeri/08):**
```bash
npm run lint
npm test
```

**Za izmjene oglednih primjera Pythona:**
- Provjerite pokreće li se ogledni primjer uspješno
- Provjerite funkcionira li obrada pogrešaka
- Provjerite kompatibilnost s Foundry Local

### Postupak pregleda

- Točnost i jasnoća izmjena obrazovnog sadržaja provjeravaju se tijekom pregleda
- Funkcionalnost oglednih primjera koda testira se
- Ažuriranja prijevoda automatski obrađuje GitHub Actions

## Sustav prevođenja

**VAŽNO:** U ovom se repozitoriju prijevod automatizira putem GitHub Actions.

- Prijevodi se nalaze u direktoriju `/translations/` direktoriju (više od 50 jezika)
- Automatizira se putem tijeka rada `co-op-translator.yml` tijeka rada
- **NEMOJTE ručno uređivati datoteke prijevoda** - bit će prebrisane
- Uređujte samo izvorne datoteke na engleskom jeziku u korijenskom direktoriju i direktorijima modula
- Prijevodi se automatski generiraju prilikom slanja izmjena u granu `main` granu

## Integracija s Foundry Local

Za većinu oglednih primjera Module08 potrebno je pokrenuti Microsoft Foundry Local.

### Instalacija i postavljanje

**Instalirajte Foundry Local:**
```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Instalirajte Python SDK:**
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### Pokretanje Foundry Local
```bash
# Start the runtime and run a small model from the current catalog
foundry run qwen3-0.6b

# Check service status
foundry server status

# List available models
foundry model list
```

### Upotreba SDK-a (Python)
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

### Provjera Foundry Local
```bash
# Service status and endpoint
foundry server status

# List loaded models (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models

# Note: Port is displayed when running 'foundry server status'
```

### Varijable okruženja za ogledne primjere

Većina oglednih primjera upotrebljava ove varijable okruženja:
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

**Napomena**: Foundry Local SDK 2.5.0 prema zadanim postavkama izvodi zaključivanje unutar procesa. U oglednim primjerima koji upotrebljavaju HTTP kompatibilan s OpenAI API-jem potrebno je izričito pokrenuti neobaveznu web-uslugu i upotrijebiti URL koji ona prikaže. Kataloški aliasi i dostupne varijante ovise o hardveru i mogu se s vremenom promijeniti. Python paket klasificiran je kao Alpha; CLI je Preview.

## Izrada i implementacija

### Implementacija sadržaja

Ovaj je repozitorij prvenstveno dokumentacija – za sadržaj nije potreban postupak izrade.

### Izrada oglednih aplikacija

**Aplikacija Electron (Module08/primjeri/08):**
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

**Ogledni primjeri Pythona:**
Nije potreban postupak izrade – ogledni primjeri pokreću se izravno Python interpreterom.

## Uobičajeni problemi i otklanjanje poteškoća

> **Savjet**: Provjerite [GitHub Issues](https://github.com/microsoft/edgeai-for-beginners/issues) da biste pronašli poznate probleme i rješenja.

### Kritični problemi (Blokirajući)

#### Foundry Local nije pokrenut
**Problem:** Ogledni primjeri ne uspijevaju zbog pogrešaka povezivanja

**Rješenje:**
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

### Uobičajeni problemi (Umjereni)

#### Problemi s virtualnim okruženjem Pythona
**Problem:** Pogreške pri uvozu modula

**Rješenje:**
```bash
# Ensure virtual environment is activated
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

#### Problemi pri izradi aplikacije Electron
**Problem:** Neuspjela instalacija npm paketa ili izrada

**Rješenje:**
```bash
cd Module08/samples/08
# Clean install
npm run clean
rm -rf node_modules package-lock.json
npm install
```

### Problemi s tijekovima rada (Manji)

#### Sukobi u tijeku rada za prevođenje
**Problem:** Sukob zahtjeva za povlačenje prijevoda s vašim izmjenama

**Rješenje:**
- Uređujte samo izvorne datoteke na engleskom jeziku
- Prepustite automatiziranom tijeku rada za prevođenje obradu prijevoda
- Ako dođe do sukoba, spojite `main` u svoju granu nakon spajanja prijevoda

#### Neuspjelo preuzimanje modela
**Problem:** Foundry Local ne uspijeva preuzeti modele

**Rješenje:**
```bash
# Check internet connectivity
# Clear model cache and retry
foundry cache remove <model-alias>
foundry run <model-alias>

# Check available disk space (models can be 2-16GB)
# Verify firewall settings allow downloads
```

## Dodatni resursi

### Putovi učenja
- **Početnička razina:** Moduli 01–02 (7–9 sati)
- **Srednja razina:** Moduli 03–04 (9–11 sati)
- **Napredna razina:** Moduli 05–07 (12–15 sati)
- **Ekspertna razina:** Modul 08 (8–10 sati)
- **Praktična radionica:** Materijali za radionicu (6–8 sati)

### Ključni sadržaj modula
- **Module01:** Osnove rubne umjetne inteligencije i primjeri iz stvarnog svijeta
- **Module02:** mali jezični modeli (SLM) obitelji i arhitekture
- **Module03:** Strategije lokalne implementacije i implementacije u oblaku
- **Module04:** Optimizacija modela uz više okvira (Llama.cpp, Microsoft Olive, OpenVINO, Qualcomm QNN, Apple MLX)
- **Module05:** SLMOps – operacije u produkciji
- **Module06:** AI agenti i pozivanje funkcija
- **Module07:** Implementacije specifične za platformu
- **Module08:** Alatni skup Foundry Local s 10 sveobuhvatnih primjera

### Vanjske ovisnosti
- [Microsoft Foundry Local](https://github.com/microsoft/Foundry-Local) - Lokalno okruženje za izvođenje AI modela s API-jem kompatibilnim s OpenAI-jem
  - [Dokumentacija](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
  - [Python SDK 2.5.0](https://github.com/microsoft/Foundry-Local/blob/releases/rel-2.5.0/sdk_v2/python/README.md)
  - [JavaScript SDK](https://github.com/microsoft/Foundry-Local/tree/main/sdk/javascript)
- [Llama.cpp](https://github.com/ggml-org/llama.cpp) - Okvir za optimizaciju
- [Microsoft Olive](https://microsoft.github.io/Olive/) - Alatni skup za optimizaciju modela
- [OpenVINO](https://docs.openvino.ai/) - Intelov alatni skup za optimizaciju

## Napomene specifične za projekt

### Primjeri aplikacija modula 08

Repozitorij obuhvaća 10 sveobuhvatnih oglednih aplikacija:

1. **01-REST Chat Quickstart** - Osnovna integracija OpenAI SDK-a
2. **02-OpenAI SDK Integration** - Napredne značajke SDK-a
3. **03-Model Discovery & Benchmarking** - Alati za usporedbu modela
4. **04-Chainlit RAG Application** - Generiranje potkrijepljeno dohvaćanjem
5. **05-Multi-Agent Orchestration** - Osnovno usklađivanje agenata
6. **06-Models-as-Tools Router** - Inteligentno usmjeravanje modela
7. **07-Direct API Client** - Integracija API-ja niske razine
8. **08-Windows 11 Chat App** - Izvorna stolna aplikacija Electron
9. **09-Advanced Multi-Agent System** - Složeno usklađivanje agenata
10. **10-Foundry Tools Framework** - Integracija LangChain/i Semantic Kernel

### Ogledne aplikacije radionice

Radionica obuhvaća 6 postupnih sesija s praktičnim implementacijama:

1. **Sesija 01** - Pokretanje čavrljanja uz integraciju Foundry Local
2. **Sesija 02** - RAG cjevovod i evaluacija uz RAGAS
3. **Sesija 03** - Usporedno testiranje modela otvorenog koda
4. **Sesija 04** - Usporedba i odabir modela
5. **Sesija 05** - Sustavi za usklađivanje više agenata
6. **Sesija 06** - Usmjeravanje modela i upravljanje cjevovodom

Svaki primjer prikazuje različite aspekte razvoja rubnog AI-ja uz Foundry Local.

### Razmatranja o performansama

- SLM-ovi su optimizirani za implementaciju na rubnim uređajima (2–16 GB RAM-a)
- Lokalno izvođenje zaključivanja omogućuje vrijeme odziva od 50–500 ms
- Tehnike kvantizacije smanjuju veličinu za 75 % uz zadržavanje 85 % performansi
- Mogućnosti razgovora u stvarnom vremenu s lokalnim modelima

### Sigurnost i privatnost

- Sva se obrada odvija lokalno – podaci se ne šalju u oblak
- Prikladno za aplikacije osjetljive na privatnost (zdravstvo, financije)
- Ispunjava zahtjeve za suverenitet podataka
- Foundry Local u cijelosti radi na lokalnom hardveru

## Zatražite pomoć

### Dokumentacija

- **Glavni README**: [README.md](README.md) - Pregled repozitorija i putovi učenja
- **Vodič za učenje**: [STUDY_GUIDE.md](STUDY_GUIDE.md) - Resursi za učenje i vremenski plan
- **Podrška**: [SUPPORT.md](SUPPORT.md) - Kako zatražiti pomoć
- **Sigurnost**: [SECURITY.md](SECURITY.md) - Prijava sigurnosnih problema

### Podrška zajednice

- **GitHub Issues**: [Prijavite pogreške ili zatražite nove značajke](https://github.com/microsoft/edgeai-for-beginners/issues)
- **GitHub Discussions**: [Postavite pitanja i podijelite ideje](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **Foundry Local Issues**: [Tehnički problemi s Foundry Local](https://github.com/microsoft/Foundry-Local/issues)

### Kontakt

- **Održavatelji**: Pogledajte [CODEOWNERS](https://github.com/microsoft/edgeai-for-beginners/blob/main/.github/CODEOWNERS)
- **Sigurnosni problemi**: Slijedite postupak odgovornog otkrivanja naveden u datoteci [SECURITY.md](SECURITY.md)
- **Microsoftova podrška**: Za podršku za tvrtke obratite se Microsoftovoj korisničkoj službi

### Dodatni resursi

- **Microsoft Learn**: [Putovi učenja za AI i strojno učenje](https://learn.microsoft.com/training/browse/?products=ai-services)
- **Dokumentacija za Foundry Local**: [Službena dokumentacija](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
- **Primjeri zajednice**: Provjerite [GitHub Discussions](https://github.com/microsoft/edgeai-for-beginners/discussions) za doprinose zajednice

---

**Ovo je edukacijski repozitorij usmjeren na poučavanje razvoja rubnog AI-ja. Glavni su načini doprinosa poboljšavanje edukacijskog sadržaja i dodavanje/te poboljšavanje oglednih aplikacija koje prikazuju koncepte rubnog AI-ja.**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->