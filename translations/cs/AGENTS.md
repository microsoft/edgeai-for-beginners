# AGENTS.md

> **Příručka pro vývojáře přispívající do EdgeAI for Beginners**
> 
> Tento dokument obsahuje podrobné informace pro vývojáře, agenty AI a přispěvatele pracující s tímto repozitářem. Popisuje nastavení, pracovní postupy vývoje, testování a osvědčené postupy.
> 
> **Poslední aktualizace**: 12. prosince 2026 | **Verze dokumentu**: 3.1

## Obsah

- [Přehled projektu](#project-overview)
- [Struktura repozitáře](#repository-structure)
- [Požadavky](#prerequisites)
- [Příkazy pro nastavení](#setup-commands)
- [Pracovní postup vývoje](#development-workflow)
- [Pokyny k testování](#testing-instructions)
- [Pokyny ke stylu kódu](#code-style-guidelines)
- [Pokyny pro žádosti o začlenění](#pull-request-guidelines)
- [Systém překladů](#translation-system)
- [Integrace Foundry Local](#foundry-local-integration)
- [Sestavení a nasazení](#build-and-deployment)
- [Časté problémy a jejich řešení](#common-issues-and-troubleshooting)
- [Další zdroje](#additional-resources)
- [Poznámky specifické pro projekt](#project-specific-notes)
- [Získání pomoci](#getting-help)

## Přehled projektu

EdgeAI for Beginners je komplexní vzdělávací repozitář, který učí vývoj Edge AI s malými jazykovými modely (SLM). Kurz pokrývá základy EdgeAI, nasazování modelů, optimalizační techniky a implementace připravené pro produkční prostředí s využitím Microsoft Foundry Local a různých frameworků AI.

**Klíčové technologie:**
- Python 3.8+ pro obecné ukázky; Python 3.11+ pro ukázky SDK Foundry Local
- .NET C# (AI/ML Samples)
- JavaScript/Node.js s Electronem (pro desktopové aplikace)
- Microsoft Foundry Local SDK
- Microsoft Windows ML 
- VSCode AI Toolkit
- OpenAI SDK
- Frameworky AI: LangChain, Semantic Kernel, Chainlit
- Optimalizace modelů: Llama.cpp, Microsoft Olive, OpenVINO, Apple MLX

**Typ repozitáře:** Repozitář vzdělávacího obsahu s 8 moduly a 10 komplexními ukázkovými aplikacemi

**Architektura:** Více modulů tvořících studijní cestu s praktickými ukázkami vzorů nasazení edge AI

## Struktura repozitáře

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

## Požadavky

### Požadované nástroje

- **Python 3.11+** - Pro ukázky Foundry Local SDK 2.5.0; další ukázky mohou mít vlastní požadavky
- **Node.js 16+** - Pro ukázkovou aplikaci Electron
- **Git** - Pro správu verzí
- **Microsoft Foundry Local** - Pro místní spouštění modelů AI

### Doporučené nástroje

- **Visual Studio Code** - S rozšířeními Python, Jupyter a Pylance
- **Windows Terminal** - Pro lepší práci s příkazovým řádkem (uživatelé Windows)
- **Docker** - Pro vývoj v kontejnerech (volitelné)

### Požadavky na systém

- **RAM**: Minimálně 8 GB, pro scénáře s více modely se doporučuje 16 GB nebo více
- **Úložiště**: 10 GB a více volného místa pro modely a závislosti
- **OS**: Windows 10/11, macOS 11+ nebo Linux (Ubuntu 20.04+)
- **Hardware**: Procesor s podporou AVX2; GPU (CUDA, Qualcomm NPU) volitelné, ale doporučené

### Požadované znalosti

- Základní znalost programování v Pythonu
- Znalost práce s rozhraními příkazového řádku
- Porozumění konceptům/AI/ML (pro vývoj ukázek)
- Pracovní postupy Git a procesy žádostí o začlenění

## Příkazy pro nastavení

### Nastavení repozitáře

```bash
# Clone the repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners

# No build step required - this is primarily an educational content repository
```

### Nastavení ukázek v Pythonu (Ukázky Module08 a Workshop)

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

### Nastavení ukázek Node.js (Ukázka 08 – chatovací aplikace pro Windows)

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

### Nastavení Foundry Local

Ke spuštění ukázek je potřeba Foundry Local. Stáhněte a nainstalujte ji z oficiálního repozitáře:

**Instalace:**
- **Windows**: `winget install Microsoft.FoundryLocal`
- **macOS**: `brew tap microsoft/foundrylocal && brew install foundrylocal`
- **Ruční**: Stáhněte z [stránky vydání](https://github.com/microsoft/Foundry-Local/releases)

**Rychlý start:**
```bash
# Run a small model in the current Foundry Local catalog
foundry run qwen3-0.6b

# List available models
foundry model list

# Check service status
foundry server status
```

**Poznámka**: Foundry Local automaticky vybere nejvhodnější variantu modelu pro váš hardware (GPU CUDA, Qualcomm NPU nebo CPU).

### Stav GA a pokyny k API

- Microsoft oznámil všeobecnou dostupnost Foundry Local, ale nepředpokládejte, že všechny sady SDK nebo nástroje mají stejný životní cyklus. K datu 2026-12-13 je nejnovější balíček Pythonu `foundry-local-sdk` 2.5.0 na PyPI klasifikován jako Alpha; jako Alpha je klasifikován také dřívější balíček 1.2.4. Pro tyto ukázky použijte připnutý balíček 2.5.0, ale jeho Python API označujte jako Alpha, dokud oficiální metadata balíčku neurčí vydání GA.
- Foundry Local CLI má v Microsoft Learn stav Preview. Nejnovější vydání CLI je `cli-preview-0.14.0`; pokyny k CLI označujte jako Preview, nikoli GA.
- Příklady kurzu využívající cloud Azure používají obecně dostupné API Microsoft Foundry Models v1 kompatibilní s OpenAI. Nastavte základní adresu URL na `<resource-endpoint>/openai/v1/`; nepřidávejte datovaný parametr `api-version` Kurz v současnosti nepoužívá `azure-ai-projects`, proto jej nepřidávejte jako nepoužívanou závislost.
- Minimální verze klienta OpenAI pro Python v prostředích kurzu je `3.68.0`. Tuto minimální verzi udržujte jednotnou v souborech requirements i v buňkách instalace notebooků.

Oficiální zdroje informací o stavu:

- [Oznámení GA pro Foundry Local](https://devblogs.microsoft.com/foundry/foundry-local-ga/)
- [Foundry Local Python SDK na PyPI](https://pypi.org/project/foundry-local-sdk/)
- [Referenční příručka Foundry Local CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
- [Životní cyklus API Microsoft Foundry Models v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [OpenAI Python SDK na PyPI](https://pypi.org/project/openai/)

## Pracovní postup vývoje

### Tvorba obsahu

Tento repozitář obsahuje především **vzdělávací obsah v Markdownu**. Při provádění změn:

1. Upravujte `.md` soubory v příslušných adresářích modulů
2. Dodržujte stávající pravidla formátování
3. Dbejte na správnost a otestování ukázek kódu
4. V případě potřeby aktualizujte odpovídající přeložený obsah (nebo to nechte na automatizaci)

### Vývoj ukázkových aplikací

Pro ukázky Pythonu v Module08 (ukázky 01–07, 09–10):
```bash
cd Module08
python samples/01/chat_quickstart.py "Test message"
```

Pro ukázky Pythonu ve Workshop:
```bash
cd Workshop/samples/session01
python chat_bootstrap.py "Test message"
```

Pro ukázku Electron (ukázka 08):
```bash
cd Module08/samples/08
npm run dev  # Development with hot reload
```

### Testování ukázkových aplikací

Ukázky Pythonu nemají automatizované testy, ale lze je ověřit spuštěním:
```bash
# Test basic chat functionality
python samples/01/chat_quickstart.py "Hello"

# Test with specific model
set MODEL=phi-4-mini
python samples/02/openai_sdk_client.py
```

Ukázka Electron má testovací infrastrukturu:
```bash
cd Module08/samples/08
npm test           # Run unit tests
npm run test:e2e   # Run end-to-end tests
npm run lint       # Check code style
```

## Pokyny k testování

### Ověření obsahu

Repozitář používá automatizované pracovní postupy překladu. U překladů není potřeba ruční testování.

**Ruční ověření změn obsahu:**
1. Zkontrolujte vykreslení Markdownu v náhledu `.md` souborů
2. Ověřte, že všechny odkazy vedou na platné cíle
3. Otestujte všechny úryvky kódu uvedené v dokumentaci
4. Zkontrolujte, že se obrázky správně načítají

### Testování ukázkových aplikací

**Ukázky/Module08/08 (aplikace Electron) má komplexní testování:**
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

**Ukázky Pythonu je třeba testovat ručně:**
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

## Pokyny ke stylu kódu

### Obsah v Markdownu

- Používejte jednotnou hierarchii nadpisů (# pro název, ## pro hlavní oddíly, ### pro pododdíly)
- Bloky kódu označujte specifikátory jazyka: ```python, ```bash, ```javascript
- U tabulek, seznamů a zvýraznění dodržujte stávající formátování
- Zachovávejte dobrou čitelnost řádků (usilujte o délku ~80–100 znaků, není to však přísné pravidlo)
- Pro interní odkazy používejte relativní cesty

### Styl kódu Pythonu

- Dodržujte konvence PEP 8
- Vhodně používejte typové anotace
- Funkce a třídy opatřujte dokumentačními řetězci
- Používejte výstižné názvy proměnných
- Pište účelově zaměřené a stručné funkce

### JavaScript/Styl kódu Node.js

```bash
# Electron sample follows ESLint configuration
cd Module08/samples/08
npm run lint        # Check for style issues
npm run lint:fix    # Auto-fix style issues
npm run format      # Format with Prettier
```

**Hlavní konvence:**
- Konfigurace ESLint je součástí ukázky 08
- Pro formátování kódu používejte Prettier
- Používejte moderní syntaxi ES6+
- Dodržujte stávající vzory v kódové základně

## Pokyny pro žádosti o začlenění

### Pracovní postup přispívání

1. **Vytvořte fork repozitáře** a vytvořte novou větev z `main`
2. **Proveďte změny** v souladu s pokyny ke stylu kódu
3. **Důkladně vše otestujte** podle výše uvedených pokynů k testování
4. **Vytvořte commit s jasnými zprávami** podle formátu Conventional Commits
5. **Odešlete změny do svého forku** a vytvořte žádost o začlenění
6. **Reagujte na připomínky** správců během kontroly

### Konvence pojmenování větví

- `feature/<module>-<description>` - Pro nové funkce nebo obsah
- `fix/<module>-<description>` - Pro opravy chyb
- `docs/<description>` - Pro vylepšení dokumentace
- `refactor/<description>` - Pro refaktoring kódu

### Formát zpráv commitů

Dodržujte [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(<scope>): <description>

[optional body]

[optional footer]
```

**Příklady:**
```
feat(Module08): add intent-based routing notebook
docs(AGENTS): update Foundry Local setup instructions
fix(samples/08): resolve Electron build issue
```

### Formát názvu
```
[ModuleXX] Brief description of change
```
nebo
```
[Module08/samples/XX] Description for sample changes
```

### Kodex chování

Všichni přispěvatelé musí dodržovat [Kodex chování pro open source od Microsoftu](https://opensource.microsoft.com/codeofconduct/). Před přispíváním si přečtěte [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) .

### Před odesláním

**U změn obsahu:**
- Zobrazte náhled všech upravených souborů Markdown
- Ověřte funkčnost odkazů a obrázků
- Zkontrolujte překlepy a gramatické chyby

**U změn ukázkového kódu (ukázky/Module08/08):**
```bash
npm run lint
npm test
```

**U změn ukázek Pythonu:**
- Otestujte, zda se ukázka úspěšně spustí
- Ověřte funkčnost zpracování chyb
- Zkontrolujte kompatibilitu s Foundry Local

### Proces kontroly

- Změny vzdělávacího obsahu se kontrolují z hlediska správnosti a srozumitelnosti
- Funkčnost ukázek kódu se testuje
- Aktualizace překladů zpracovávají automaticky GitHub Actions

## Systém překladů

**DŮLEŽITÉ:** Tento repozitář používá automatizovaný překlad prostřednictvím GitHub Actions.

- Překlady jsou v adresáři `/translations/` adresář (více než 50 jazyků)
- Automatizováno prostřednictvím pracovního postupu `co-op-translator.yml` pracovní postup
- **NEUPRAVUJTE ručně soubory překladů** - budou přepsány
- Upravujte pouze anglické zdrojové soubory v kořenovém adresáři a adresářích modulů
- Překlady se automaticky generují při odeslání změn do větve `main` větev

## Integrace Foundry Local

Většina ukázek Module08 vyžaduje spuštěnou službu Microsoft Foundry Local.

### Instalace a nastavení

**Nainstalujte Foundry Local:**
```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Nainstalujte Python SDK:**
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### Spuštění Foundry Local
```bash
# Start the runtime and run a small model from the current catalog
foundry run qwen3-0.6b

# Check service status
foundry server status

# List available models
foundry model list
```

### Použití SDK (Python)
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

### Ověření Foundry Local
```bash
# Service status and endpoint
foundry server status

# List loaded models (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models

# Note: Port is displayed when running 'foundry server status'
```

### Proměnné prostředí pro ukázky

Většina ukázek používá tyto proměnné prostředí:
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

**Poznámka**: Foundry Local SDK 2.5.0 ve výchozím nastavení spouští inferenci v rámci procesu. Ukázky využívající HTTP kompatibilní s OpenAI musí výslovně spustit volitelnou webovou službu a použít její oznámenou adresu URL. Aliasy katalogu a dostupné varianty závisí na hardwaru a mohou se časem měnit. Balíček Pythonu je klasifikován jako Alpha; CLI má stav Preview.

## Sestavení a nasazení

### Nasazení obsahu

Tento repozitář obsahuje především dokumentaci – pro obsah není potřeba žádný proces sestavení.

### Sestavení ukázkové aplikace

**Aplikace Electron (ukázky/Module08/08):**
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

**Ukázky Pythonu:**
Žádný proces sestavení není potřeba – ukázky se spouštějí přímo interpretem Pythonu.

## Časté problémy a jejich řešení

> **Tip**: Podívejte se na [problémy na GitHubu](https://github.com/microsoft/edgeai-for-beginners/issues) kvůli známým problémům a jejich řešením.

### Závažné problémy (Blokující)

#### Foundry Local není spuštěna
**Problém:** Ukázky selhávají kvůli chybám připojení

**Řešení:**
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

### Časté problémy (Středně závažné)

#### Problémy s virtuálním prostředím Pythonu
**Problém:** Chyby při importu modulů

**Řešení:**
```bash
# Ensure virtual environment is activated
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

#### Problémy se sestavením Electron
**Problém:** Selhání npm install nebo sestavení

**Řešení:**
```bash
cd Module08/samples/08
# Clean install
npm run clean
rm -rf node_modules package-lock.json
npm install
```

### Problémy s pracovním postupem (Méně závažné)

#### Konflikty v pracovním postupu překladu
**Problém:** Konflikt žádosti o začlenění překladu s vašimi změnami

**Řešení:**
- Upravujte pouze anglické zdrojové soubory
- Překlady ponechte na automatizovaném pracovním postupu překladu
- Pokud dojde ke konfliktům, začleňte `main` do své větve poté, co budou překlady začleněny

#### Selhání stahování modelů
**Problém:** Foundry Local nedokáže stáhnout modely

**Řešení:**
```bash
# Check internet connectivity
# Clear model cache and retry
foundry cache remove <model-alias>
foundry run <model-alias>

# Check available disk space (models can be 2-16GB)
# Verify firewall settings allow downloads
```

## Další zdroje

### Studijní cesty
- **Cesta pro začátečníky:** Moduly 01–02 (7–9 hodin)
- **Cesta pro středně pokročilé:** Moduly 03–04 (9–11 hodin)
- **Pokročilá cesta:** Moduly 05–07 (12–15 hodin)
- **Expertní cesta:** Modul 08 (8–10 hodin)
- **Praktický workshop:** Materiály workshopu (6–8 hodin)

### Klíčový obsah modulů
- **Module01:** Základy EdgeAI a případové studie z praxe
- **Module02:** malých jazykových modelů (SLM) a jejich architektur
- **Module03:** Strategie místního a cloudového nasazení
- **Modul04:** Optimalizace modelů pomocí více frameworků (Llama.cpp, Microsoft Olive, OpenVINO, Qualcomm QNN, Apple MLX)
- **Modul05:** SLMOps – provozní správa
- **Modul06:** AI agenti a volání funkcí
- **Modul07:** Implementace specifické pro jednotlivé platformy
- **Modul08:** Sada nástrojů Foundry Local s 10 komplexními ukázkami

### Externí závislosti
- [Microsoft Foundry Local](https://github.com/microsoft/Foundry-Local) - Lokální běhové prostředí pro modely AI s rozhraním API kompatibilním s OpenAI
  - [Dokumentace](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
  - [Python SDK 2.5.0](https://github.com/microsoft/Foundry-Local/blob/releases/rel-2.5.0/sdk_v2/python/README.md)
  - [JavaScript SDK](https://github.com/microsoft/Foundry-Local/tree/main/sdk/javascript)
- [Llama.cpp](https://github.com/ggml-org/llama.cpp) - Framework pro optimalizaci
- [Microsoft Olive](https://microsoft.github.io/Olive/) - Sada nástrojů pro optimalizaci modelů
- [OpenVINO](https://docs.openvino.ai/) - Optimalizační sada nástrojů společnosti Intel

## Poznámky ke konkrétnímu projektu

### Ukázkové aplikace modulu 08

Úložiště obsahuje 10 komplexních ukázkových aplikací:

1. **01-REST Chat Quickstart** - Základní integrace s OpenAI SDK
2. **02-OpenAI SDK Integration** - Pokročilé funkce SDK
3. **03-Model Discovery & Benchmarking** - Nástroje pro porovnávání modelů
4. **04-Chainlit RAG Application** - Generování rozšířené o vyhledávání
5. **05-Multi-Agent Orchestration** - Základní koordinace agentů
6. **06-Models-as-Tools Router** - Inteligentní směrování modelů
7. **07-Direct API Client** - Integrace API na nízké úrovni
8. **08-Windows 11 Chat App** - Nativní desktopová aplikace Electron
9. **09-Advanced Multi-Agent System** - Komplexní orchestraci agentů
10. **10-Foundry Tools Framework** - LangChain/Integrace se Semantic Kernel

### Ukázkové aplikace workshopu

Workshop zahrnuje 6 navazujících lekcí s praktickými implementacemi:

1. **Lekce 01** - Základní nastavení chatu s integrací Foundry Local
2. **Lekce 02** - Datový tok RAG a vyhodnocování pomocí RAGAS
3. **Lekce 03** - Benchmarkování modelů s otevřeným zdrojovým kódem
4. **Lekce 04** - Porovnání a výběr modelů
5. **Lekce 05** - Systémy orchestrací více agentů
6. **Lekce 06** - Směrování modelů a správa datových toků

Každá ukázka představuje různé aspekty vývoje edge AI pomocí Foundry Local.

### Aspekty výkonu

- SLM jsou optimalizované pro nasazení na okrajových zařízeních (2–16 GB RAM)
- Lokální inference poskytuje dobu odezvy 50–500 ms
- Kvantizační techniky dosahují 75% zmenšení velikosti při zachování 85% výkonu
- Možnost konverzace v reálném čase s lokálními modely

### Zabezpečení a ochrana soukromí

- Veškeré zpracování probíhá lokálně – žádná data se neodesílají do cloudu
- Vhodné pro aplikace citlivé z hlediska ochrany soukromí (zdravotnictví, finance)
- Splňuje požadavky na suverenitu dat
- Foundry Local běží výhradně na místním hardwaru

## Kde získat pomoc

### Dokumentace

- **Hlavní soubor README**: [README.md](README.md) - Přehled úložiště a studijní cesty
- **Studijní příručka**: [STUDY_GUIDE.md](STUDY_GUIDE.md) - Studijní materiály a časový plán
- **Podpora**: [SUPPORT.md](SUPPORT.md) - Jak získat pomoc
- **Zabezpečení**: [SECURITY.md](SECURITY.md) - Nahlášení bezpečnostních problémů

### Podpora komunity

- **Problémy na GitHubu**: [Nahlaste chyby nebo požádejte o nové funkce](https://github.com/microsoft/edgeai-for-beginners/issues)
- **Diskuze na GitHubu**: [Pokládejte otázky a sdílejte nápady](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **Problémy s Foundry Local**: [Technické problémy s Foundry Local](https://github.com/microsoft/Foundry-Local/issues)

### Kontakt

- **Správci**: Viz [CODEOWNERS](https://github.com/microsoft/edgeai-for-beginners/blob/main/.github/CODEOWNERS)
- **Bezpečnostní problémy**: Dodržujte zásady odpovědného zveřejňování uvedené v souboru [SECURITY.md](SECURITY.md)
- **Podpora Microsoftu**: V případě podnikové podpory kontaktujte zákaznický servis Microsoftu

### Další zdroje

- **Microsoft Learn**: [Studijní cesty pro AI a strojové učení](https://learn.microsoft.com/training/browse/?products=ai-services)
- **Dokumentace Foundry Local**: [Oficiální dokumentace](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
- **Komunitní ukázky**: Podívejte se na [Diskuze na GitHubu](https://github.com/microsoft/edgeai-for-beginners/discussions) s příspěvky komunity

---

**Toto úložiště slouží ke vzdělávání a zaměřuje se na výuku vývoje edge AI. Hlavní způsob přispívání spočívá ve vylepšování vzdělávacího obsahu a přidávání/a vylepšování ukázkových aplikací, které představují koncepty edge AI.**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->