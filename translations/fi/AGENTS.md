# AGENTS.md

> **EdgeAI for Beginners -opas kehittäjille**
> 
> Tämä asiakirja sisältää kattavat tiedot kehittäjille, tekoälyagenteille ja tähän tietovarastoon osallistuville. Se käsittelee käyttöönottoa, kehitystyönkulkuja, testausta ja parhaita käytäntöjä.
> 
> **Viimeksi päivitetty**: 12. joulukuuta 2026 | **Asiakirjan versio**: 3.1

## Sisällysluettelo

- [Projektin yleiskatsaus](#project-overview)
- [Tietovaraston rakenne](#repository-structure)
- [Edellytykset](#prerequisites)
- [Asennuskomennot](#setup-commands)
- [Kehitystyönkulku](#development-workflow)
- [Testausohjeet](#testing-instructions)
- [Koodityyliohjeet](#code-style-guidelines)
- [Pull-pyyntöjen ohjeet](#pull-request-guidelines)
- [Käännösjärjestelmä](#translation-system)
- [Foundry Local -integraatio](#foundry-local-integration)
- [Koonti ja käyttöönotto](#build-and-deployment)
- [Yleiset ongelmat ja vianmääritys](#common-issues-and-troubleshooting)
- [Lisäresurssit](#additional-resources)
- [Projektikohtaiset huomautukset](#project-specific-notes)
- [Ohjeen saaminen](#getting-help)

## Projektin yleiskatsaus

EdgeAI for Beginners on kattava oppimateriaali Edge AI -kehityksestä pienillä kielimalleilla (SLM-malleilla). Kurssi käsittelee EdgeAI:n perusteita, mallien käyttöönottoa, optimointitekniikoita ja tuotantovalmiita toteutuksia Microsoft Foundry Localin ja erilaisten tekoälykehysten avulla.

**Keskeiset teknologiat:**
- Python 3.8+ yleisiin esimerkkeihin; Python 3.11+ Foundry Local SDK -esimerkkeihin
- .NET C# (tekoäly/ML-esimerkit)
- JavaScript/Node.js ja Electron (työpöytäsovelluksille)
- Microsoft Foundry Local SDK
- Microsoft Windows ML 
- VSCode AI Toolkit
- OpenAI SDK
- Tekoälykehykset: LangChain, Semantic Kernel, Chainlit
- Mallien optimointi: Llama.cpp, Microsoft Olive, OpenVINO, Apple MLX

**Tietovaraston tyyppi:** Opetusmateriaali, jossa on 8 moduulia ja 10 kattavaa esimerkkisovellusta

**Arkkitehtuuri:** Monimoduulinen oppimispolku, jonka käytännön esimerkit havainnollistavat Edge AI:n käyttöönottomalleja

## Tietovaraston rakenne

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

## Edellytykset

### Tarvittavat työkalut

- **Python 3.11+** - Foundry Local SDK 2.5.0 -esimerkkeihin; muilla esimerkeillä voi olla omat vaatimuksensa
- **Node.js 16+** - Electron-esimerkkisovellukseen
- **Git** - Versionhallintaan
- **Microsoft Foundry Local** - Tekoälymallien paikalliseen suorittamiseen

### Suositellut työkalut

- **Visual Studio Code** - Python-, Jupyter- ja Pylance-laajennuksilla
- **Windows Terminal** - Parempaan komentorivikokemukseen (Windows-käyttäjille)
- **Docker** - Säiliöpohjaiseen kehitykseen (valinnainen)

### Järjestelmävaatimukset

- **RAM-muisti**: Vähintään 8 Gt, usean mallin käyttöön suositellaan vähintään 16 Gt
- **Tallennustila**: Vähintään 10 Gt vapaata tilaa malleille ja riippuvuuksille
- **Käyttöjärjestelmä**: Windows 10/11, macOS 11+ tai Linux (Ubuntu 20.04+)
- **Laitteisto**: AVX2-tukea sisältävä suoritin; näytönohjain (CUDA, Qualcomm NPU) valinnainen mutta suositeltava

### Osaamisvaatimukset

- Python-ohjelmoinnin perusteiden tuntemus
- Komentorivikäyttöliittymien tuntemus
- Tekoälyn/ML-käsitteiden ymmärtäminen (esimerkkien kehittämistä varten)
- Git-työnkulkujen ja pull-pyyntöjen tuntemus

## Asennuskomennot

### Tietovaraston käyttöönotto

```bash
# Clone the repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners

# No build step required - this is primarily an educational content repository
```

### Python-esimerkin käyttöönotto (Moduulin 08 ja työpajan esimerkit)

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

### Node.js-esimerkin käyttöönotto (Esimerkki 08 – Windows-chat-sovellus)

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

### Foundry Localin käyttöönotto

Esimerkkien suorittaminen edellyttää Foundry Localia. Lataa ja asenna se virallisesta tietovarastosta:

**Asennus:**
- **Windows**: `winget install Microsoft.FoundryLocal`
- **macOS**: `brew tap microsoft/foundrylocal && brew install foundrylocal`
- **Manuaalinen**: Lataa [julkaisusivulta](https://github.com/microsoft/Foundry-Local/releases)

**Pika-aloitus:**
```bash
# Run a small model in the current Foundry Local catalog
foundry run qwen3-0.6b

# List available models
foundry model list

# Check service status
foundry server status
```

**Huomautus**: Foundry Local valitsee laitteistollesi automaattisesti parhaiten sopivan malliversion (CUDA-näytönohjain, Qualcomm NPU tai suoritin).

### GA-tila ja API-ohjeet

- Microsoft ilmoitti Foundry Localin olevan yleisesti saatavilla, mutta älä oleta, että kaikilla SDK:illa tai työkaluilla on sama elinkaarivaihe. 13.12.2026 uusimman Python-paketin `foundry-local-sdk` 2.5.0, tilaksi on merkitty PyPI:ssä Alpha; myös aiemman 1.2.4-paketin tilaksi on merkitty Alpha. Käytä näissä esimerkeissä kiinnitettyä 2.5.0-pakettia, mutta kuvaile sen Python-API:a Alpha-vaiheessa olevaksi, kunnes viralliset paketin metatiedot ilmoittavat GA-julkaisusta.
- Foundry Local CLI on Microsoft Learnissä Preview-vaiheessa. Uusin CLI-julkaisu on `cli-preview-0.14.0`; kuvaile CLI-ohjeita Preview-vaiheen ohjeiksi, älä GA-julkaisuiksi.
- Kurssin Azure-pilviesimerkeissä käytetään yleisesti saatavilla olevaa Microsoft Foundry Models v1:n OpenAI-yhteensopivaa API:a. Aseta perus-URL-osoitteeksi `<resource-endpoint>/openai/v1/`; älä lisää päivättyä `api-version` parametria. Kurssilla ei tällä hetkellä käytetä `azure-ai-projects`-kirjastoa, joten älä lisää sitä käyttämättömänä riippuvuutena.
- Python-ympäristöjen OpenAI-asiakasohjelman vähimmäisversio on `3.68.0`. Pidä vähimmäisversio samana vaatimustiedostoissa ja muistikirjojen asennussoluissa.

Viralliset tilatiedot:

- [Foundry Localin GA-ilmoitus](https://devblogs.microsoft.com/foundry/foundry-local-ga/)
- [Foundry Local Python SDK PyPI:ssä](https://pypi.org/project/foundry-local-sdk/)
- [Foundry Local CLI -viite](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
- [Microsoft Foundry Models v1 API:n elinkaari](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [OpenAI Python SDK PyPI:ssä](https://pypi.org/project/openai/)

## Kehitystyönkulku

### Sisällön kehittäminen

Tämä tietovarasto sisältää pääasiassa **Markdown-opetussisältöä**. Kun teet muutoksia:

1. Muokkaa `.md` tiedostoja asianmukaisissa moduulihakemistoissa
2. Noudata olemassa olevia muotoilukäytäntöjä
3. Varmista, että koodiesimerkit ovat oikein ja testattuja
4. Päivitä vastaava käännössisältö tarvittaessa (tai anna automaation hoitaa se)

### Esimerkkisovellusten kehittäminen

Moduulin 08 Python-esimerkeissä (esimerkit 01–07 ja 09–10):
```bash
cd Module08
python samples/01/chat_quickstart.py "Test message"
```

Työpajan Python-esimerkeissä:
```bash
cd Workshop/samples/session01
python chat_bootstrap.py "Test message"
```

Electron-esimerkissä (esimerkki 08):
```bash
cd Module08/samples/08
npm run dev  # Development with hot reload
```

### Esimerkkisovellusten testaaminen

Python-esimerkeissä ei ole automatisoituja testejä, mutta ne voidaan tarkistaa suorittamalla ne:
```bash
# Test basic chat functionality
python samples/01/chat_quickstart.py "Hello"

# Test with specific model
set MODEL=phi-4-mini
python samples/02/openai_sdk_client.py
```

Electron-esimerkissä on testausinfrastruktuuri:
```bash
cd Module08/samples/08
npm test           # Run unit tests
npm run test:e2e   # Run end-to-end tests
npm run lint       # Check code style
```

## Testausohjeet

### Sisällön tarkistus

Tietovarastossa käytetään automatisoituja käännöstyönkulkuja. Käännöksiä ei tarvitse testata manuaalisesti.

**Sisältömuutosten manuaalinen tarkistus:**
1. Tarkista Markdownin hahmontuminen esikatselussa `.md` tiedostot
2. Varmista, että kaikki linkit osoittavat toimiviin kohteisiin
3. Testaa dokumentaatioon sisältyvät koodinpätkät
4. Varmista, että kuvat latautuvat oikein

### Esimerkkisovellusten testaus

**Moduulin 08/esimerkeissä/08 (Electron-sovelluksessa) on kattavat testit:**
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

**Python-esimerkit tulee testata manuaalisesti:**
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

## Koodityyliohjeet

### Markdown-sisältö

- Käytä yhdenmukaista otsikkohierarkiaa (# otsikossa ## pääosioissa ### alaosioissa)
- Sisällytä koodilohkoihin kielimääritykset: ```python, ```bash, ```javascript
- Noudata taulukoiden, luetteloiden ja korostusten olemassa olevia muotoilukäytäntöjä
- Pidä rivit helposti luettavina (tavoittele ~80–100 merkkiä, mutta tämä ei ole ehdoton raja)
- Käytä sisäisissä viittauksissa suhteellisia linkkejä

### Python-koodityyli

- Noudata PEP 8 -käytäntöjä
- Käytä tyyppivihjeitä tarpeen mukaan
- Lisää funktioille ja luokille dokumenttimerkkijonot
- Käytä kuvaavia muuttujanimiä
- Pidä funktiot tarkoitukseltaan rajattuina ja ytimekkäinä

### JavaScript- ja/Node.js-koodityyli

```bash
# Electron sample follows ESLint configuration
cd Module08/samples/08
npm run lint        # Check for style issues
npm run lint:fix    # Auto-fix style issues
npm run format      # Format with Prettier
```

**Keskeiset käytännöt:**
- ESLint-määritys sisältyy esimerkkiin 08
- Käytä Prettieriä koodin muotoiluun
- Käytä modernia ES6+-syntaksia
- Noudata koodikannan olemassa olevia käytäntöjä

## Pull-pyyntöjen ohjeet

### Osallistumisen työnkulku

1. **Haarauta tietovarasto** ja luo uusi haara lähteestä `main`
2. **Tee muutoksesi** noudattaen koodityyliohjeita
3. **Testaa perusteellisesti** yllä olevien testausohjeiden mukaan
4. **Tee commit selkeällä viestillä** tavanomaisten commit-käytäntöjen mukaisesti
5. **Vie muutokset haarauttamaasi tietovarastoon** ja luo pull-pyyntö
6. **Vastaa palautteeseen** jota ylläpitäjät antavat katselmoinnin aikana

### Haarojen nimeämiskäytäntö

- `feature/<module>-<description>` - Uusille ominaisuuksille tai sisällölle
- `fix/<module>-<description>` - Virheenkorjauksille
- `docs/<description>` - Dokumentaation parannuksille
- `refactor/<description>` - Koodin uudelleenjärjestelylle

### Commit-viestin muoto

Noudata [Conventional Commits -käytäntöä](https://www.conventionalcommits.org/):

```
<type>(<scope>): <description>

[optional body]

[optional footer]
```

**Esimerkkejä:**
```
feat(Module08): add intent-based routing notebook
docs(AGENTS): update Foundry Local setup instructions
fix(samples/08): resolve Electron build issue
```

### Otsikon muoto
```
[ModuleXX] Brief description of change
```
tai
```
[Module08/samples/XX] Description for sample changes
```

### Toimintaohjeet

Kaikkien osallistujien on noudatettava [Microsoftin avoimen lähdekoodin toimintaohjeita](https://opensource.microsoft.com/codeofconduct/). Tutustu [CODE_OF_CONDUCT.md-tiedostoon](CODE_OF_CONDUCT.md) ennen osallistumista.

### Ennen lähettämistä

**Sisältömuutoksissa:**
- Esikatsele kaikki muokatut Markdown-tiedostot
- Varmista, että linkit ja kuvat toimivat
- Tarkista kirjoitus- ja kielioppivirheet

**Esimerkkikoodin muutoksissa (Moduulin 08/esimerkeissä/08):**
```bash
npm run lint
npm test
```

**Python-esimerkkien muutoksissa:**
- Testaa, että esimerkki suoritetaan onnistuneesti
- Varmista, että virheenkäsittely toimii
- Tarkista yhteensopivuus Foundry Localin kanssa

### Katselmointiprosessi

- Opetussisällön muutokset katselmoidaan tarkkuuden ja selkeyden varmistamiseksi
- Koodiesimerkkien toimivuus testataan
- Käännöspäivitykset käsitellään automaattisesti GitHub Actionsilla

## Käännösjärjestelmä

**TÄRKEÄÄ:** Tässä tietovarastossa käytetään automaattista käännöstä GitHub Actionsin kautta.

- Käännökset ovat `/translations/` -hakemistossa (yli 50 kielellä)
- Automatisoitu `co-op-translator.yml` työnkulun avulla
- **ÄLÄ muokkaa käännöstiedostoja manuaalisesti** - niiden päälle kirjoitetaan
- Muokkaa vain englanninkielisiä lähdetiedostoja juuressa ja moduulihakemistoissa
- Käännökset luodaan automaattisesti, kun muutokset viedään `main` haaraan

## Foundry Local -integraatio

Useimpien moduulin 08 esimerkkien suorittaminen edellyttää Microsoft Foundry Localin olevan käynnissä.

### Asennus ja käyttöönotto

**Asenna Foundry Local:**
```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Asenna Python SDK:**
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### Foundry Localin käynnistäminen
```bash
# Start the runtime and run a small model from the current catalog
foundry run qwen3-0.6b

# Check service status
foundry server status

# List available models
foundry model list
```

### SDK:n käyttö (Python)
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

### Foundry Localin toiminnan tarkistaminen
```bash
# Service status and endpoint
foundry server status

# List loaded models (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models

# Note: Port is displayed when running 'foundry server status'
```

### Esimerkkien ympäristömuuttujat

Useimmissa esimerkeissä käytetään näitä ympäristömuuttujia:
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

**Huomautus**: Foundry Local SDK 2.5.0 suorittaa päättelyn oletusarvoisesti prosessin sisällä. OpenAI-yhteensopivaa HTTP:tä käyttävien esimerkkien on käynnistettävä valinnainen verkkopalvelu erikseen ja käytettävä sen ilmoittamaa URL-osoitetta. Luettelon aliakset ja käytettävissä olevat muunnelmat riippuvat laitteistosta ja voivat muuttua ajan mittaan. Python-paketin luokitus on Alpha; CLI:n luokitus on Preview.

## Koonti ja käyttöönotto

### Sisällön käyttöönotto

Tämä tietovarasto on pääasiassa dokumentaatiota – sisällön koontiprosessia ei tarvita.

### Esimerkkisovellusten koonti

**Electron-sovellus (Moduulin 08/esimerkeissä/08):**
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

**Python-esimerkit:**
Koontiprosessia ei tarvita – esimerkit suoritetaan suoraan Python-tulkin avulla.

## Yleiset ongelmat ja vianmääritys

> **Vinkki**: Tarkista [GitHub-ongelmat](https://github.com/microsoft/edgeai-for-beginners/issues) tunnettujen ongelmien ja ratkaisujen varalta.

### Kriittiset ongelmat (Estävä)

#### Foundry Local ei ole käynnissä
**Ongelma:** Esimerkit epäonnistuvat yhteysvirheiden vuoksi

**Ratkaisu:**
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

### Yleiset ongelmat (Kohtalainen)

#### Pythonin virtuaaliympäristön ongelmat
**Ongelma:** Moduulien tuontivirheet

**Ratkaisu:**
```bash
# Ensure virtual environment is activated
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

#### Electronin koontiongelmat
**Ongelma:** npm install- tai koontivirheet

**Ratkaisu:**
```bash
cd Module08/samples/08
# Clean install
npm run clean
rm -rf node_modules package-lock.json
npm install
```

### Työnkulun ongelmat (Vähäinen)

#### Käännöstyönkulun ristiriidat
**Ongelma:** Käännöspyyntö on ristiriidassa muutostesi kanssa

**Ratkaisu:**
- Muokkaa vain englanninkielisiä lähdetiedostoja
- Anna automaattisen käännöstyönkulun käsitellä käännökset
- Jos ristiriitoja ilmenee, yhdistä `main` haaraan sen jälkeen, kun käännökset on yhdistetty

#### Mallien latausvirheet
**Ongelma:** Foundry Local ei pysty lataamaan malleja

**Ratkaisu:**
```bash
# Check internet connectivity
# Clear model cache and retry
foundry cache remove <model-alias>
foundry run <model-alias>

# Check available disk space (models can be 2-16GB)
# Verify firewall settings allow downloads
```

## Lisäresurssit

### Oppimispolut
- **Aloittelijan polku:** Moduulit 01–02 (7–9 tuntia)
- **Keskitasoisen polku:** Moduulit 03–04 (9–11 tuntia)
- **Edistyneen polku:** Moduulit 05–07 (12–15 tuntia)
- **Asiantuntijan polku:** Moduuli 08 (8–10 tuntia)
- **Käytännön työpaja:** Työpajan materiaalit (6–8 tuntia)

### Moduulien keskeinen sisältö
- **Moduuli 01:** EdgeAI:n perusteet ja tosielämän tapaustutkimukset
- **Moduuli 02:** Pienet kielimallit (SLM) perheet ja arkkitehtuurit
- **Moduuli 03:** Paikalliset ja pilvipohjaiset käyttöönottostrategiat
- **Module04:** Mallin optimointi useilla kehyksillä (Llama.cpp, Microsoft Olive, OpenVINO, Qualcomm QNN, Apple MLX)
- **Module05:** SLMOps – tuotantokäytännöt
- **Module06:** Tekoälyagentit ja funktiokutsut
- **Module07:** Alustakohtaiset toteutukset
- **Module08:** Foundry Local -työkalupakki ja 10 kattavaa esimerkkiä

### Ulkoiset riippuvuudet
- [Microsoft Foundry Local](https://github.com/microsoft/Foundry-Local) - Paikallinen tekoälymallien suoritusympäristö, jossa on OpenAI-yhteensopiva API
  - [Dokumentaatio](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
  - [Python SDK 2.5.0](https://github.com/microsoft/Foundry-Local/blob/releases/rel-2.5.0/sdk_v2/python/README.md)
  - [JavaScript SDK](https://github.com/microsoft/Foundry-Local/tree/main/sdk/javascript)
- [Llama.cpp](https://github.com/ggml-org/llama.cpp) - Optimointikehys
- [Microsoft Olive](https://microsoft.github.io/Olive/) - Mallin optimointityökalupakki
- [OpenVINO](https://docs.openvino.ai/) - Intelin optimointityökalupakki

## Projektikohtaisia huomioita

### Module08:n esimerkkisovellukset

Tietovarasto sisältää 10 kattavaa esimerkkisovellusta:

1. **01-REST-keskustelun pika-aloitus** - OpenAI SDK:n peruskäyttö
2. **02-OpenAI SDK -integraatio** - SDK:n edistyneet ominaisuudet
3. **03-Mallien etsiminen ja vertailuarvojen mittaaminen** - Mallien vertailutyökalut
4. **04-Chainlit RAG -sovellus** - Hakua hyödyntävä generointi
5. **05-Moniagenttien orkestrointi** - Agenttien koordinoinnin perusteet
6. **06-Mallit reititystyökaluina** - Älykäs mallien reititys
7. **07-Suora API-asiakas** - Matalan tason API-integraatio
8. **08-Windows 11 -keskustelusovellus** - Natiivi Electron-työpöytäsovellus
9. **09-Edistynyt moniagenttijärjestelmä** - Monimutkainen agenttien orkestrointi
10. **10-Foundry Tools -kehys** - LangChain-/integraatio Semantic Kerneliin

### Työpajan esimerkkisovellukset

Työpaja sisältää kuusi etenevää osiota, joissa toteutetaan käytännön esimerkkejä:

1. **Osio 01** - Keskustelun alustus ja Foundry Local -integraatio
2. **Osio 02** - RAG-putki ja arviointi RAGASilla
3. **Osio 03** - Avoimen lähdekoodin mallien vertailuarvojen mittaaminen
4. **Osio 04** - Mallien vertailu ja valinta
5. **Osio 05** - Moniagenttien orkestrointijärjestelmät
6. **Osio 06** - Mallien reititys ja putkien hallinta

Kukin esimerkki havainnollistaa Foundry Localin avulla toteutettavan reunalaskennan tekoälykehityksen eri puolia.

### Suorituskykyyn liittyviä huomioita

- Pienet kielimallit on optimoitu reunalaitteille (2–16 Gt RAM-muistia)
- Paikallinen päättely tuottaa 50–500 ms:n vasteajat
- Kvantitointitekniikoilla voidaan pienentää kokoa 75 % ja säilyttää 85 % suorituskyvystä
- Paikalliset mallit mahdollistavat reaaliaikaiset keskustelut

### Tietoturva ja tietosuoja

- Kaikki käsittely tapahtuu paikallisesti – tietoja ei lähetetä pilveen
- Soveltuu tietosuojan kannalta arkaluonteisiin sovelluksiin (terveydenhuolto, rahoitus)
- Täyttää tietojen suvereniteettia koskevat vaatimukset
- Foundry Local toimii kokonaan paikallisessa laitteistossa

## Avun saaminen

### Dokumentaatio

- **Päätiedosto README**: [README.md](README.md) - Tietovaraston yleiskatsaus ja oppimispolut
- **Opas**: [STUDY_GUIDE.md](STUDY_GUIDE.md) - Oppimateriaalit ja aikataulu
- **Tuki**: [SUPPORT.md](SUPPORT.md) - Ohjeet avun saamiseen
- **Tietoturva**: [SECURITY.md](SECURITY.md) - Tietoturvaongelmista ilmoittaminen

### Yhteisön tuki

- **GitHub-ongelmat**: [Ilmoita virheistä tai pyydä ominaisuuksia](https://github.com/microsoft/edgeai-for-beginners/issues)
- **GitHub-keskustelut**: [Esitä kysymyksiä ja jaa ideoita](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **Foundry Local -ongelmat**: [Foundry Localiin liittyvät tekniset ongelmat](https://github.com/microsoft/Foundry-Local/issues)

### Yhteystiedot

- **Ylläpitäjät**: Katso [CODEOWNERS](https://github.com/microsoft/edgeai-for-beginners/blob/main/.github/CODEOWNERS)
- **Tietoturvaongelmat**: Noudata vastuullisen ilmoittamisen käytäntöä tiedostossa [SECURITY.md](SECURITY.md)
- **Microsoft-tuki**: Yritystukea varten ota yhteyttä Microsoftin asiakaspalveluun

### Lisäresurssit

- **Microsoft Learn**: [Tekoälyn ja koneoppimisen oppimispolut](https://learn.microsoft.com/training/browse/?products=ai-services)
- **Foundry Local -dokumentaatio**: [Virallinen dokumentaatio](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
- **Yhteisön esimerkit**: Tarkista [GitHub-keskustelut](https://github.com/microsoft/edgeai-for-beginners/discussions) yhteisön tekemien lisäysten osalta

---

**Tämä on opetuskäyttöön tarkoitettu tietovarasto, jonka tavoitteena on opettaa reunalaskennan tekoälykehitystä. Keskeisiä tapoja osallistua ovat opetussisällön parantaminen ja/reunalaskennan tekoälyä havainnollistavien esimerkkisovellusten kehittäminen.**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->