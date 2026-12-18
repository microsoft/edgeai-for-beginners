# AGENTS.md

> **Príručka pre vývojárov prispievajúcich do EdgeAI for Beginners**
> 
> Tento dokument obsahuje podrobné informácie pre vývojárov, agentov AI a prispievateľov pracujúcich s týmto repozitárom. Zahŕňa nastavenie, pracovné postupy vývoja, testovanie a osvedčené postupy.
> 
> **Posledná aktualizácia**: 12. december 2026 | **Verzia dokumentu**: 3.1

## Obsah

- [Prehľad projektu](#project-overview)
- [Štruktúra repozitára](#repository-structure)
- [Predpoklady](#prerequisites)
- [Príkazy na nastavenie](#setup-commands)
- [Pracovný postup pri vývoji](#development-workflow)
- [Pokyny na testovanie](#testing-instructions)
- [Pokyny pre štýl kódu](#code-style-guidelines)
- [Pokyny pre žiadosti o začlenenie](#pull-request-guidelines)
- [Systém prekladov](#translation-system)
- [Integrácia Foundry Local](#foundry-local-integration)
- [Zostavenie a nasadenie](#build-and-deployment)
- [Bežné problémy a ich riešenie](#common-issues-and-troubleshooting)
- [Ďalšie zdroje](#additional-resources)
- [Poznámky špecifické pre projekt](#project-specific-notes)
- [Získanie pomoci](#getting-help)

## Prehľad projektu

EdgeAI for Beginners je komplexný vzdelávací repozitár, ktorý učí vývoj Edge AI pomocou malých jazykových modelov (SLM). Kurz sa venuje základom EdgeAI, nasadzovaniu modelov, optimalizačným technikám a implementáciám pripraveným na produkčné použitie pomocou Microsoft Foundry Local a rôznych rámcov AI.

**Kľúčové technológie:**
- Python 3.8+ pre všeobecné ukážky; Python 3.11+ pre ukážky Foundry Local SDK
- .NET C# (AI/ukážky ML)
- JavaScript/Node.js s Electron (pre desktopové aplikácie)
- Microsoft Foundry Local SDK
- Microsoft Windows ML 
- VSCode AI Toolkit
- OpenAI SDK
- Rámce AI: LangChain, Semantic Kernel, Chainlit
- Optimalizácia modelov: Llama.cpp, Microsoft Olive, OpenVINO, Apple MLX

**Typ repozitára:** Vzdelávací repozitár s 8 modulmi a 10 komplexnými ukážkovými aplikáciami

**Architektúra:** Viacmodulová vzdelávacia cesta s praktickými ukážkami vzorov nasadzovania edge AI

## Štruktúra repozitára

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

## Predpoklady

### Požadované nástroje

- **Python 3.11+** - Pre ukážky Foundry Local SDK 2.5.0; ostatné príklady môžu mať vlastné požiadavky
- **Node.js 16+** - Pre ukážkovú aplikáciu Electron
- **Git** - Na správu verzií
- **Microsoft Foundry Local** - Na lokálne spúšťanie modelov AI

### Odporúčané nástroje

- **Visual Studio Code** - S rozšíreniami Python, Jupyter a Pylance
- **Windows Terminal** - Na pohodlnejšiu prácu s príkazovým riadkom (používatelia Windows)
- **Docker** - Na vývoj v kontajneroch (voliteľné)

### Systémové požiadavky

- **Pamäť RAM**: Minimálne 8 GB, pre scenáre s viacerými modelmi sa odporúča 16 GB alebo viac
- **Úložisko**: Aspoň 10 GB voľného miesta pre modely a závislosti
- **OS**: Windows 10/11, macOS 11+ alebo Linux (Ubuntu 20.04+)
- **Hardvér**: Procesor s podporou AVX2; GPU (CUDA, Qualcomm NPU) voliteľné, ale odporúčané

### Požadované znalosti

- Základné znalosti programovania v jazyku Python
- Znalosť rozhraní príkazového riadka
- Znalosť konceptov/AI/ML (na vývoj ukážok)
- Pracovné postupy Git a procesy žiadostí o začlenenie

## Príkazy na nastavenie

### Nastavenie repozitára

```bash
# Clone the repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners

# No build step required - this is primarily an educational content repository
```

### Nastavenie ukážok Python (Ukážky Module08 a Workshop)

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

### Nastavenie ukážok Node.js (Ukážka 08 – aplikácia chatu pre Windows)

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

### Nastavenie Foundry Local

Na spúšťanie ukážok je potrebný Foundry Local. Stiahnite si ho a nainštalujte z oficiálneho repozitára:

**Inštalácia:**
- **Windows**: `winget install Microsoft.FoundryLocal`
- **macOS**: `brew tap microsoft/foundrylocal && brew install foundrylocal`
- **Manuálne**: Stiahnite si ho zo [stránky vydaní](https://github.com/microsoft/Foundry-Local/releases)

**Rýchly štart:**
```bash
# Run a small model in the current Foundry Local catalog
foundry run qwen3-0.6b

# List available models
foundry model list

# Check service status
foundry server status
```

**Poznámka**: Foundry Local automaticky vyberie najvhodnejší variant modelu pre váš hardvér (GPU CUDA, Qualcomm NPU alebo CPU).

### Stav GA a pokyny k API

- Microsoft oznámil všeobecnú dostupnosť Foundry Local, nepredpokladajte však, že každý SDK alebo nástroj má rovnaký životný cyklus. K 13. 12. 2026 má najnovší balík Python, `foundry-local-sdk` 2.5.0, na PyPI klasifikáciu Alpha; aj starší balík 1.2.4 má klasifikáciu Alpha. Pre tieto ukážky používajte pripnutý balík 2.5.0, ale rozhranie API pre Python označujte ako Alpha, kým oficiálne metadáta balíka neuvádzajú vydanie GA.
- Rozhranie CLI Foundry Local má v Microsoft Learn stav Preview. Najnovšie vydanie CLI je `cli-preview-0.14.0`; pokyny pre CLI označujte ako Preview, nie ako GA.
- Príklady kurzu využívajúce cloud Azure používajú všeobecne dostupné API Microsoft Foundry Models v1 kompatibilné s OpenAI. Nastavte základnú URL na `<resource-endpoint>/openai/v1/`; nepridávajte parameter `api-version` . Kurz momentálne nepoužíva `azure-ai-projects`, preto ho nepridávajte ako nepoužívanú závislosť.
- Minimálna verzia klienta OpenAI pre Python v prostrediach kurzu je `3.68.0`. Túto minimálnu verziu zachovajte vo všetkých súboroch requirements a bunkách inštalácie v notebookoch.

Oficiálne referencie k stavom:

- [Oznámenie o GA Foundry Local](https://devblogs.microsoft.com/foundry/foundry-local-ga/)
- [Foundry Local Python SDK na PyPI](https://pypi.org/project/foundry-local-sdk/)
- [Referencia CLI Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
- [Životný cyklus API Microsoft Foundry Models v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [OpenAI Python SDK na PyPI](https://pypi.org/project/openai/)

## Pracovný postup pri vývoji

### Tvorba obsahu

Tento repozitár obsahuje predovšetkým **vzdelávací obsah v Markdown**. Pri vykonávaní zmien:

1. Upravujte súbory `.md` v príslušných adresároch modulov
2. Dodržiavajte existujúce vzory formátovania
3. Dbajte na presnosť a otestovanie ukážok kódu
4. V prípade potreby aktualizujte príslušný preložený obsah (alebo to nechajte na automatizáciu)

### Vývoj ukážkových aplikácií

Pre ukážky Python v Module08 (ukážky 01 – 07, 09 – 10):
```bash
cd Module08
python samples/01/chat_quickstart.py "Test message"
```

Pre ukážky Python v Workshop:
```bash
cd Workshop/samples/session01
python chat_bootstrap.py "Test message"
```

Pre ukážku Electron (ukážka 08):
```bash
cd Module08/samples/08
npm run dev  # Development with hot reload
```

### Testovanie ukážkových aplikácií

Ukážky Python nemajú automatizované testy, ale možno ich overiť spustením:
```bash
# Test basic chat functionality
python samples/01/chat_quickstart.py "Hello"

# Test with specific model
set MODEL=phi-4-mini
python samples/02/openai_sdk_client.py
```

Ukážka Electron má testovaciu infraštruktúru:
```bash
cd Module08/samples/08
npm test           # Run unit tests
npm run test:e2e   # Run end-to-end tests
npm run lint       # Check code style
```

## Pokyny na testovanie

### Overenie obsahu

Repozitár využíva automatizované pracovné postupy prekladov. Pri prekladoch nie je potrebné manuálne testovanie.

**Manuálne overenie zmien obsahu:**
1. Skontrolujte vykreslenie Markdown zobrazením ukážky `.md` súborov
2. Overte, že všetky odkazy smerujú na platné ciele
3. Otestujte úryvky kódu uvedené v dokumentácii
4. Skontrolujte, či sa obrázky načítavajú správne

### Testovanie ukážkových aplikácií

**Ukážky/Module08/08 (aplikácia Electron) má komplexné testovanie:**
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

**Ukážky Python treba testovať manuálne:**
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

## Pokyny pre štýl kódu

### Obsah Markdown

- Používajte konzistentnú hierarchiu nadpisov (# pre názov, ## pre hlavné sekcie, ### pre podsekcie)
- Bloky kódu uvádzajte so špecifikátorom jazyka: ```python, ```bash, ```javascript
- Dodržiavajte existujúce formátovanie tabuliek, zoznamov a zvýraznenia
- Dbajte na čitateľnosť riadkov (snažte sa o ~80 – 100 znakov, nejde však o prísne pravidlo)
- Pre interné odkazy používajte relatívne cesty

### Štýl kódu Python

- Dodržiavajte konvencie PEP 8
- Podľa potreby používajte typové anotácie
- Funkcie a triedy dopĺňajte dokumentačnými reťazcami
- Používajte výstižné názvy premenných
- Funkcie by mali mať jasný účel a byť stručné

### JavaScript/Štýl kódu Node.js

```bash
# Electron sample follows ESLint configuration
cd Module08/samples/08
npm run lint        # Check for style issues
npm run lint:fix    # Auto-fix style issues
npm run format      # Format with Prettier
```

**Kľúčové konvencie:**
- Konfigurácia ESLint je k dispozícii v ukážke 08
- Na formátovanie kódu používajte Prettier
- Používajte modernú syntax ES6+
- Dodržiavajte existujúce vzory v kódovej základni

## Pokyny pre žiadosti o začlenenie

### Pracovný postup prispievania

1. **Vytvorte fork repozitára** a vytvorte novú vetvu z `main`
2. **Vykonajte svoje zmeny** podľa pokynov pre štýl kódu
3. **Dôkladne testujte** podľa vyššie uvedených pokynov na testovanie
4. **Zmeny potvrďte jasnými správami** podľa formátu Conventional Commits
5. **Odošlite zmeny do svojho forku** a vytvorte žiadosť o začlenenie
6. **Reagujte na spätnú väzbu** od správcov počas kontroly

### Konvencia pomenovávania vetiev

- `feature/<module>-<description>` - Pre nové funkcie alebo obsah
- `fix/<module>-<description>` - Pre opravy chýb
- `docs/<description>` - Pre vylepšenia dokumentácie
- `refactor/<description>` - Pre refaktorovanie kódu

### Formát správ pri potvrdení zmien

Dodržiavajte [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(<scope>): <description>

[optional body]

[optional footer]
```

**Príklady:**
```
feat(Module08): add intent-based routing notebook
docs(AGENTS): update Foundry Local setup instructions
fix(samples/08): resolve Electron build issue
```

### Formát názvu
```
[ModuleXX] Brief description of change
```
alebo
```
[Module08/samples/XX] Description for sample changes
```

### Kódex správania

Všetci prispievatelia musia dodržiavať [Kódex správania Microsoft Open Source](https://opensource.microsoft.com/codeofconduct/). Pred prispievaním si prečítajte [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) .

### Pred odoslaním

**Pri zmenách obsahu:**
- Zobrazte ukážku všetkých upravených súborov Markdown
- Overte funkčnosť odkazov a obrázkov
- Skontrolujte preklepy a gramatické chyby

**Pri zmenách ukážkového kódu (ukážok/Module08/08):**
```bash
npm run lint
npm test
```

**Pri zmenách ukážok Python:**
- Otestujte, či sa ukážka úspešne spúšťa
- Overte správne fungovanie spracovania chýb
- Skontrolujte kompatibilitu s Foundry Local

### Proces kontroly

- Zmeny vzdelávacieho obsahu sa kontrolujú z hľadiska presnosti a zrozumiteľnosti
- Funkčnosť ukážok kódu sa testuje
- Aktualizácie prekladov spracúvajú automaticky GitHub Actions

## Systém prekladov

**DÔLEŽITÉ:** Tento repozitár používa automatizované preklady prostredníctvom GitHub Actions.

- Preklady sa nachádzajú v adresári `/translations/` adresár (viac než 50 jazykov)
- Automatizuje ich pracovný postup `co-op-translator.yml` workflow
- **NEUPRAVUJTE prekladové súbory manuálne** - prepíšu sa
- Upravujte iba anglické zdrojové súbory v koreňovom adresári a adresároch modulov
- Preklady sa generujú automaticky po odoslaní zmien do vetvy `main` vetvy

## Integrácia Foundry Local

Väčšina ukážok Module08 vyžaduje spustený Microsoft Foundry Local.

### Inštalácia a nastavenie

**Nainštalujte Foundry Local:**
```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Nainštalujte Python SDK:**
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### Spustenie Foundry Local
```bash
# Start the runtime and run a small model from the current catalog
foundry run qwen3-0.6b

# Check service status
foundry server status

# List available models
foundry model list
```

### Používanie SDK (Python)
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

### Overenie Foundry Local
```bash
# Service status and endpoint
foundry server status

# List loaded models (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models

# Note: Port is displayed when running 'foundry server status'
```

### Premenné prostredia pre ukážky

Väčšina ukážok používa tieto premenné prostredia:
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

**Poznámka**: Foundry Local SDK 2.5.0 predvolene spúšťa inferenciu v rámci procesu. Ukážky používajúce HTTP kompatibilné s OpenAI musia výslovne spustiť voliteľnú webovú službu a použiť jej oznámenú URL. Aliasy katalógu a dostupné varianty závisia od hardvéru a časom sa môžu meniť. Balík Python má klasifikáciu Alpha; CLI má stav Preview.

## Zostavenie a nasadenie

### Nasadenie obsahu

Tento repozitár obsahuje predovšetkým dokumentáciu – pre obsah nie je potrebný proces zostavenia.

### Zostavenie ukážkovej aplikácie

**Aplikácia Electron (ukážok/Module08/08):**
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

**Ukážky Python:**
Proces zostavenia nie je potrebný – ukážky sa spúšťajú priamo pomocou interpretera Python.

## Bežné problémy a ich riešenie

> **Tip**: Pozrite si [problémy na GitHub](https://github.com/microsoft/edgeai-for-beginners/issues) a ich známe riešenia.

### Závažné problémy (Blokujúce)

#### Foundry Local nie je spustený
**Problém:** Ukážky zlyhávajú s chybami pripojenia

**Riešenie:**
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

### Bežné problémy (Stredne závažné)

#### Problémy s virtuálnym prostredím Python
**Problém:** Chyby pri importe modulov

**Riešenie:**
```bash
# Ensure virtual environment is activated
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

#### Problémy so zostavením Electron
**Problém:** Zlyhanie príkazu npm install alebo zostavenia

**Riešenie:**
```bash
cd Module08/samples/08
# Clean install
npm run clean
rm -rf node_modules package-lock.json
npm install
```

### Problémy s pracovným postupom (Menej závažné)

#### Konflikty v pracovnom postupe prekladov
**Problém:** Konflikt žiadosti o začlenenie prekladu s vašimi zmenami

**Riešenie:**
- Upravujte iba anglické zdrojové súbory
- Automatizované preklady nechajte na pracovný postup
- Ak dôjde ku konfliktom, začleňte `main` do svojej vetvy po zlúčení prekladov

#### Zlyhania pri sťahovaní modelov
**Problém:** Foundry Local nedokáže stiahnuť modely

**Riešenie:**
```bash
# Check internet connectivity
# Clear model cache and retry
foundry cache remove <model-alias>
foundry run <model-alias>

# Check available disk space (models can be 2-16GB)
# Verify firewall settings allow downloads
```

## Ďalšie zdroje

### Vzdelávacie cesty
- **Začiatočnícka cesta:** Moduly 01 – 02 (7 – 9 hodín)
- **Stredne pokročilá cesta:** Moduly 03 – 04 (9 – 11 hodín)
- **Pokročilá cesta:** Moduly 05 – 07 (12 – 15 hodín)
- **Expertná cesta:** Modul 08 (8 – 10 hodín)
- **Praktický workshop:** Materiály workshopu (6 – 8 hodín)

### Kľúčový obsah modulov
- **Module01:** Základy EdgeAI a prípadové štúdie z reálneho sveta
- **Module02:** Malé jazykové modely (SLM) rodiny a architektúry
- **Module03:** Stratégie lokálneho a cloudového nasadzovania
- **Module04:** Optimalizácia modelov s viacerými frameworkami (Llama.cpp, Microsoft Olive, OpenVINO, Qualcomm QNN, Apple MLX)
- **Module05:** SLMOps – prevádzka v produkcii
- **Module06:** Agenti AI a volanie funkcií
- **Module07:** Implementácie špecifické pre platformu
- **Module08:** Súprava nástrojov Foundry Local s 10 komplexnými ukážkami

### Externé závislosti
- [Microsoft Foundry Local](https://github.com/microsoft/Foundry-Local) - Lokálne prostredie na spúšťanie modelov AI s rozhraním API kompatibilným s OpenAI
  - [Dokumentácia](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
  - [Python SDK 2.5.0](https://github.com/microsoft/Foundry-Local/blob/releases/rel-2.5.0/sdk_v2/python/README.md)
  - [JavaScript SDK](https://github.com/microsoft/Foundry-Local/tree/main/sdk/javascript)
- [Llama.cpp](https://github.com/ggml-org/llama.cpp) - Framework na optimalizáciu
- [Microsoft Olive](https://microsoft.github.io/Olive/) - Súprava nástrojov na optimalizáciu modelov
- [OpenVINO](https://docs.openvino.ai/) - Optimalizačná súprava nástrojov od spoločnosti Intel

## Poznámky špecifické pre projekt

### Ukážkové aplikácie modulu 08

Repozitár obsahuje 10 komplexných ukážkových aplikácií:

1. **01-Rýchly úvod do chatu cez REST** - Základná integrácia OpenAI SDK
2. **02-Integrácia OpenAI SDK** - Pokročilé funkcie SDK
3. **03-Vyhľadávanie modelov a porovnávanie výkonnosti** - Nástroje na porovnávanie modelov
4. **04-Aplikácia RAG s Chainlit** - Generovanie rozšírené vyhľadávaním
5. **05-Orchestrácia viacerých agentov** - Základná koordinácia agentov
6. **06-Smerovač modelov ako nástrojov** - Inteligentné smerovanie modelov
7. **07-Klient priameho API** - Integrácia s nízkoúrovňovým API
8. **08-Chatovacia aplikácia pre Windows 11** - Natívna desktopová aplikácia Electron
9. **09-Pokročilý systém viacerých agentov** - Komplexná orchestrácia agentov
10. **10-Framework Foundry Tools** - LangChain/Integrácia so Semantic Kernel

### Ukážkové aplikácie workshopu

Workshop zahŕňa 6 postupne nadväzujúcich lekcií s praktickými implementáciami:

1. **Lekcia 01** - Základné nastavenie chatu s integráciou Foundry Local
2. **Lekcia 02** - Proces RAG a jeho vyhodnocovanie pomocou RAGAS
3. **Lekcia 03** - Porovnávanie výkonnosti open-source modelov
4. **Lekcia 04** - Porovnávanie a výber modelov
5. **Lekcia 05** - Systémy na orchestráciu viacerých agentov
6. **Lekcia 06** - Smerovanie modelov a správa procesov

Každá ukážka predstavuje rôzne aspekty vývoja edge AI pomocou Foundry Local.

### Aspekty výkonu

- SLM sú optimalizované na nasadenie na okrajových zariadeniach (2 – 16 GB RAM)
- Lokálne odvodzovanie poskytuje odozvu v trvaní 50 – 500 ms
- Techniky kvantizácie dosahujú 75 % zmenšenie veľkosti pri zachovaní 85 % výkonu
- Možnosť konverzácie v reálnom čase s lokálnymi modelmi

### Zabezpečenie a ochrana súkromia

- Všetko spracovanie prebieha lokálne – žiadne údaje sa neposielajú do cloudu
- Vhodné pre aplikácie citlivé na ochranu súkromia (zdravotníctvo, financie)
- Spĺňa požiadavky na suverenitu údajov
- Foundry Local funguje výhradne na lokálnom hardvéri

## Kde získať pomoc

### Dokumentácia

- **Hlavný súbor README**: [README.md](README.md) - Prehľad repozitára a študijné cesty
- **Študijná príručka**: [STUDY_GUIDE.md](STUDY_GUIDE.md) - Študijné zdroje a časový plán
- **Podpora**: [SUPPORT.md](SUPPORT.md) - Ako získať pomoc
- **Zabezpečenie**: [SECURITY.md](SECURITY.md) - Nahlasovanie bezpečnostných problémov

### Podpora komunity

- **Problémy na GitHube**: [Nahláste chyby alebo požiadajte o nové funkcie](https://github.com/microsoft/edgeai-for-beginners/issues)
- **Diskusie na GitHube**: [Pýtajte sa a zdieľajte nápady](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **Problémy s Foundry Local**: [Technické problémy s Foundry Local](https://github.com/microsoft/Foundry-Local/issues)

### Kontakt

- **Správcovia**: Pozrite si [CODEOWNERS](https://github.com/microsoft/edgeai-for-beginners/blob/main/.github/CODEOWNERS)
- **Bezpečnostné problémy**: Pri zodpovednom zverejňovaní postupujte podľa pokynov v súbore [SECURITY.md](SECURITY.md)
- **Podpora spoločnosti Microsoft**: V prípade podnikovej podpory kontaktujte zákaznícky servis spoločnosti Microsoft

### Ďalšie zdroje

- **Microsoft Learn**: [Študijné cesty pre AI a strojové učenie](https://learn.microsoft.com/training/browse/?products=ai-services)
- **Dokumentácia k Foundry Local**: [Oficiálna dokumentácia](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
- **Ukážky komunity**: Pozrite si [Diskusie na GitHube](https://github.com/microsoft/edgeai-for-beginners/discussions) kde nájdete príspevky komunity

---

**Ide o vzdelávací repozitár zameraný na výučbu vývoja Edge AI. Hlavným spôsobom prispievania je zlepšovanie vzdelávacieho obsahu a pridávanie/a vylepšovanie ukážkových aplikácií, ktoré predstavujú koncepty Edge AI.**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->