# AGENTS.md

> **Водич за програмере који доприносе пројекту EdgeAI for Beginners**
> 
> Овај документ пружа свеобухватне информације за програмере, AI агенте и сараднике који раде на овом репозиторијуму. Обухвата подешавање, развојне токове рада, тестирање и најбоље праксе.
> 
> **Последње ажурирање**: 12. децембар 2026. | **Верзија документа**: 3.1

## Садржај

- [Преглед пројекта](#project-overview)
- [Структура репозиторијума](#repository-structure)
- [Предуслови](#prerequisites)
- [Команде за подешавање](#setup-commands)
- [Ток рада у развоју](#development-workflow)
- [Упутства за тестирање](#testing-instructions)
- [Смернице за стил кода](#code-style-guidelines)
- [Смернице за захтеве за спајање](#pull-request-guidelines)
- [Систем за превођење](#translation-system)
- [Интеграција са Foundry Local-ом](#foundry-local-integration)
- [Изградња и објављивање](#build-and-deployment)
- [Чести проблеми и њихово решавање](#common-issues-and-troubleshooting)
- [Додатни ресурси](#additional-resources)
- [Напомене специфичне за пројекат](#project-specific-notes)
- [Потражите помоћ](#getting-help)

## Преглед пројекта

EdgeAI for Beginners је свеобухватан образовни репозиторијум који подучава развој Edge AI решења помоћу малих језичких модела (SLM-ови). Курс обухвата основе EdgeAI-ја, примену модела, технике оптимизације и имплементације спремне за продукционо окружење помоћу Microsoft Foundry Local-а и различитих AI оквира.

**Кључне технологије:**
- Python 3.8+ за опште примере; Python 3.11+ за примере са Foundry Local SDK-ом
- .NET C# (AI/ML примери)
- JavaScript/Node.js са Electron-ом (за десктоп апликације)
- Microsoft Foundry Local SDK
- Microsoft Windows ML 
- VSCode AI Toolkit
- OpenAI SDK
- AI оквири: LangChain, Semantic Kernel, Chainlit
- Оптимизација модела: Llama.cpp, Microsoft Olive, OpenVINO, Apple MLX

**Тип репозиторијума:** Репозиторијум образовног садржаја са 8 модула и 10 свеобухватних примера апликација

**Архитектура:** Путања учења са више модула и практичним примерима који приказују обрасце примене Edge AI-ја

## Структура репозиторијума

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

## Предуслови

### Потребни алати

- **Python 3.11+** - За примере са Foundry Local SDK-ом 2.5.0; остали примери могу имати сопствене захтеве
- **Node.js 16+** - За пример апликације Electron
- **Git** - За контролу верзија
- **Microsoft Foundry Local** - За локално покретање AI модела

### Препоручени алати

- **Visual Studio Code** - Са проширењима Python, Jupyter и Pylance
- **Windows Terminal** - За бољи рад у командној линији (корисници оперативног система Windows)
- **Docker** - За развој у контејнерима (опционо)

### Системски захтеви

- **RAM**: Најмање 8 GB; препоручује се 16 GB или више за сценарије са више модела
- **Простор за складиштење**: 10 GB или више слободног простора за моделе и зависности
- **ОС**: Windows 10/11, macOS 11+ или Linux (Ubuntu 20.04+)
- **Хардвер**: CPU са подршком за AVX2; GPU (CUDA, Qualcomm NPU) опционо, али препоручено

### Предзнање

- Основно разумевање програмирања у Python-у
- Познавање командних интерфејса
- Разумевање појмова из области AI-ја/ML (за развој примера)
- Токови рада са Git-ом и поступци за захтеве за спајање

## Команде за подешавање

### Подешавање репозиторијума

```bash
# Clone the repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners

# No build step required - this is primarily an educational content repository
```

### Подешавање Python примера (примери Module08 и Workshop)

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

### Подешавање Node.js примера (Пример 08 — апликација за ћаскање за Windows)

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

### Подешавање Foundry Local-а

За покретање примера потребан је Foundry Local. Преузмите га и инсталирајте из званичног репозиторијума:

**Инсталација:**
- **Windows**: `winget install Microsoft.FoundryLocal`
- **macOS**: `brew tap microsoft/foundrylocal && brew install foundrylocal`
- **Ручно**: Преузмите са странице [са издањима](https://github.com/microsoft/Foundry-Local/releases)

**Брзи почетак:**
```bash
# Run a small model in the current Foundry Local catalog
foundry run qwen3-0.6b

# List available models
foundry model list

# Check service status
foundry server status
```

**Напомена**: Foundry Local аутоматски бира најбољу варијанту модела за ваш хардвер (CUDA GPU, Qualcomm NPU или CPU).

### Статус опште доступности и смернице за API

- Microsoft је објавио да је Foundry Local опште доступан, али немојте претпостављати да сви SDK-ови или алати имају исти статус животног циклуса. На дан 2026-12-13, најновији Python пакет `foundry-local-sdk` 2.5.0, на PyPI-ју је означен као Alpha; и ранији пакет 1.2.4 је такође означен као Alpha. За ове примере користите фиксирану верзију пакета 2.5.0, али његов Python API описујте као Alpha док званични метаподаци пакета не потврде издање опште доступности.
- Foundry Local CLI је у статусу Preview у Microsoft Learn-у. Најновије издање CLI-ја је `cli-preview-0.14.0`; упутства за CLI описујте као Preview, а не као опште доступна.
- Примери курса за Azure облак користе опште доступан API Microsoft Foundry Models v1, компатибилан са OpenAI API-јем. Подесите основни URL на `<resource-endpoint>/openai/v1/`; немојте додавати параметар `api-version` Курс тренутно не користи `azure-ai-projects`, зато га немојте додавати као непотребну зависност.
- Минимална верзија OpenAI клијента за Python у окружењима курса је `3.68.0`. Одржавајте ту минималну верзију усклађеном у свим датотекама requirements и ћелијама за инсталацију у бележницама.

Званични извори о статусу:

- [Најава опште доступности Foundry Local-а](https://devblogs.microsoft.com/foundry/foundry-local-ga/)
- [Foundry Local Python SDK на PyPI-ју](https://pypi.org/project/foundry-local-sdk/)
- [Референца за Foundry Local CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
- [Животни циклус API-ја Microsoft Foundry Models v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [OpenAI Python SDK на PyPI-ју](https://pypi.org/project/openai/)

## Ток рада у развоју

### Развој садржаја

Овај репозиторијум се углавном састоји од **образовног садржаја у формату Markdown**. Приликом уношења измена:

1. Уређујте датотеке `.md` у одговарајућим директоријумима модула
2. Пратите постојеће обрасце форматирања
3. Проверите тачност и тестирајте примере кода
4. По потреби ажурирајте одговарајући преведени садржај (или препустите то аутоматизацији)

### Развој примера апликација

За Python примере у Module08 (примери 01–07 и 09–10):
```bash
cd Module08
python samples/01/chat_quickstart.py "Test message"
```

За Python примере у Workshop-у:
```bash
cd Workshop/samples/session01
python chat_bootstrap.py "Test message"
```

За пример Electron-а (пример 08):
```bash
cd Module08/samples/08
npm run dev  # Development with hot reload
```

### Тестирање примера апликација

Python примери немају аутоматизоване тестове, али их можете проверити тако што ћете их покренути:
```bash
# Test basic chat functionality
python samples/01/chat_quickstart.py "Hello"

# Test with specific model
set MODEL=phi-4-mini
python samples/02/openai_sdk_client.py
```

Пример Electron-а има инфраструктуру за тестирање:
```bash
cd Module08/samples/08
npm test           # Run unit tests
npm run test:e2e   # Run end-to-end tests
npm run lint       # Check code style
```

## Упутства за тестирање

### Провера садржаја

Репозиторијум користи аутоматизоване токове рада за превођење. Ручно тестирање превода није потребно.

**Ручна провера измена садржаја:**
1. Прегледајте приказ Markdown-а помоћу прегледа датотека `.md` датотека
2. Проверите да ли све везе воде до важећих одредишта
3. Тестирајте исечке кода у документацији
4. Проверите да ли се слике исправно учитавају

### Тестирање примера апликација

**Module08/примери/08 (Electron апликација) има свеобухватно тестирање:**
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

**Python примере треба ручно тестирати:**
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

## Смернице за стил кода

### Markdown садржај

- Користите доследну хијерархију наслова (# за наслов, ## за главне одељке, ### за пододељке)
- У блоковима кода наведите спецификатор језика: ```python, ```bash, ```javascript
- Пратите постојеће форматирање табела, листа и истицања
- Нека редови буду читљиви (циљајте на ~80–100 знакова, али то није строго правило)
- За интерне референце користите релативне везе

### Стил кода за Python

- Пратите смернице PEP 8
- Користите типске назнаке када је то прикладно
- Додајте docstring описе функцијама и класама
- Користите смислене називе променљивих
- Нека функције буду усредсређене и сажете

### JavaScript/Стил кода за Node.js

```bash
# Electron sample follows ESLint configuration
cd Module08/samples/08
npm run lint        # Check for style issues
npm run lint:fix    # Auto-fix style issues
npm run format      # Format with Prettier
```

**Кључне конвенције:**
- Конфигурација ESLint-а налази се у примеру 08
- За форматирање кода користите Prettier
- Користите савремену синтаксу ES6+
- Пратите постојеће обрасце у бази кода

## Смернице за захтеве за спајање

### Ток рада за доприносе

1. **Направите форк репозиторијума** и креирајте нову грану на основу `main`
2. **Унесите измене** у складу са смерницама за стил кода
3. **Темељно тестирајте** пратећи горенаведена упутства за тестирање
4. **Направите комит са јасном поруком** у складу са форматом Conventional Commits
5. **Пошаљите измене у свој форк** и отворите захтев за спајање
6. **Одговорите на повратне информације** одржавалаца током прегледа

### Конвенција за именовање грана

- `feature/<module>-<description>` - За нове функције или садржај
- `fix/<module>-<description>` - За исправке грешака
- `docs/<description>` - За побољшања документације
- `refactor/<description>` - За рефакторисање кода

### Формат порука комита

Пратите конвенцију [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(<scope>): <description>

[optional body]

[optional footer]
```

**Примери:**
```
feat(Module08): add intent-based routing notebook
docs(AGENTS): update Foundry Local setup instructions
fix(samples/08): resolve Electron build issue
```

### Формат наслова
```
[ModuleXX] Brief description of change
```
или
```
[Module08/samples/XX] Description for sample changes
```

### Кодекс понашања

Сви сарадници морају да поштују [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/). Пре доприношења прочитајте [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) .

### Пре слања

**За измене садржаја:**
- Прегледајте све измењене Markdown датотеке
- Проверите да ли везе и слике раде
- Проверите да ли има словних и граматичких грешака

**За измене примера кода (Module08/примери/08):**
```bash
npm run lint
npm test
```

**За измене Python примера:**
- Проверите да ли се пример успешно покреће
- Проверите да ли обрада грешака функционише
- Проверите компатибилност са Foundry Local-ом

### Процес прегледа

- Измене образовног садржаја прегледају се ради тачности и јасноће
- Функционалност примера кода се тестира
- Ажурирања превода аутоматски обрађује GitHub Actions

## Систем за превођење

**ВАЖНО:** Овај репозиторијум користи аутоматизовано превођење путем GitHub Actions-а.

- Преводи се налазе у директоријуму `/translations/` директоријуму (више од 50 језика)
- Аутоматски се генеришу помоћу тока рада `co-op-translator.yml` тока рада
- **НЕМОЈТЕ ручно уређивати датотеке превода** - биће замењене
- Уређујте само изворне датотеке на енглеском језику у основном директоријуму и директоријумима модула
- Преводи се аутоматски генеришу приликом слања измена у грану `main` грану

## Интеграција са Foundry Local-ом

За већину примера у Module08 потребно је да је Microsoft Foundry Local покренут.

### Инсталација и подешавање

**Инсталирање Foundry Local-а:**
```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Инсталирање Python SDK-а:**
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### Покретање Foundry Local-а
```bash
# Start the runtime and run a small model from the current catalog
foundry run qwen3-0.6b

# Check service status
foundry server status

# List available models
foundry model list
```

### Коришћење SDK-а (Python)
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

### Провера рада Foundry Local-а
```bash
# Service status and endpoint
foundry server status

# List loaded models (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models

# Note: Port is displayed when running 'foundry server status'
```

### Променљиве окружења за примере

Већина примера користи следеће променљиве окружења:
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

**Напомена**: Foundry Local SDK 2.5.0 подразумевано извршава инференцу унутар процеса. Примери који користе HTTP компатибилан са OpenAI-јем морају изричито да покрену опциону веб-услугу и да користе URL који она пријави. Псеудоними каталога и доступне варијанте зависе од хардвера и могу се временом мењати. Python пакет је означен као Alpha; CLI је у статусу Preview.

## Изградња и објављивање

### Објављивање садржаја

Овај репозиторијум се углавном састоји од документације — за садржај није потребан процес изградње.

### Изградња примера апликација

**Electron апликација (Module08/примери/08):**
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

**Python примери:**
Није потребан процес изградње — примери се покрећу директно помоћу интерпретатора Python-а.

## Чести проблеми и њихово решавање

> **Савет**: Погледајте [GitHub Issues](https://github.com/microsoft/edgeai-for-beginners/issues) за познате проблеме и решења.

### Критични проблеми (Блокирајући)

#### Foundry Local није покренут
**Проблем:** Примери не раде и јављају грешке у вези са повезивањем

**Решење:**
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

### Чести проблеми (Умерени)

#### Проблеми са виртуелним окружењем за Python
**Проблем:** Грешке при увозу модула

**Решење:**
```bash
# Ensure virtual environment is activated
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

#### Проблеми при изградњи Electron-а
**Проблем:** Грешке при npm install или изградњи

**Решење:**
```bash
cd Module08/samples/08
# Clean install
npm run clean
rm -rf node_modules package-lock.json
npm install
```

### Проблеми са током рада (Мањи)

#### Сукоби у току рада за превођење
**Проблем:** Захтев за спајање превода је у сукобу са вашим изменама

**Решење:**
- Уређујте само изворне датотеке на енглеском језику
- Препустите аутоматизованом току рада за превођење да обрађује преводе
- Ако дође до сукоба, спојите грану `main` у своју грану након спајања превода

#### Неуспешно преузимање модела
**Проблем:** Foundry Local не успева да преузме моделе

**Решење:**
```bash
# Check internet connectivity
# Clear model cache and retry
foundry cache remove <model-alias>
foundry run <model-alias>

# Check available disk space (models can be 2-16GB)
# Verify firewall settings allow downloads
```

## Додатни ресурси

### Путање учења
- **Почетничка путања:** Модули 01–02 (7–9 сати)
- **Средњи ниво:** Модули 03–04 (9–11 сати)
- **Напредни ниво:** Модули 05–07 (12–15 сати)
- **Стручни ниво:** Модул 08 (8–10 сати)
- **Практична радионица:** Материјали за радионицу (6–8 сати)

### Кључни садржај модула
- **Module01:** Основе EdgeAI-ја и примери из стварног света
- **Module02:** Мали језички модел (SLM) породице и архитектуре
- **Module03:** Стратегије локалне примене и примене у облаку
- **Module04:** Оптимизација модела помоћу више оквира (Llama.cpp, Microsoft Olive, OpenVINO, Qualcomm QNN, Apple MLX)
- **Module05:** SLMOps — продукционе операције
- **Module06:** AI агенти и позивање функција
- **Module07:** Имплементације специфичне за платформу
- **Module08:** Алат Foundry Local са 10 свеобухватних примера

### Спољне зависности
- [Microsoft Foundry Local](https://github.com/microsoft/Foundry-Local) - Локално окружење за извршавање AI модела са API-јем компатибилним са OpenAI API-јем
  - [Документација](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
  - [Python SDK 2.5.0](https://github.com/microsoft/Foundry-Local/blob/releases/rel-2.5.0/sdk_v2/python/README.md)
  - [JavaScript SDK](https://github.com/microsoft/Foundry-Local/tree/main/sdk/javascript)
- [Llama.cpp](https://github.com/ggml-org/llama.cpp) - Оквир за оптимизацију
- [Microsoft Olive](https://microsoft.github.io/Olive/) - Комплет алата за оптимизацију модела
- [OpenVINO](https://docs.openvino.ai/) - Intel-ов комплет алата за оптимизацију

## Напомене специфичне за пројекат

### Примери апликација за Module08

Спремиште обухвата 10 свеобухватних примера апликација:

1. **01-REST Chat Quickstart** - Основна интеграција са OpenAI SDK-ом
2. **02-OpenAI SDK Integration** - Напредне функције SDK-а
3. **03-Model Discovery & Benchmarking** - Алатке за поређење модела
4. **04-Chainlit RAG Application** - Генерисање проширено проналажењем информација
5. **05-Multi-Agent Orchestration** - Основна координација агената
6. **06-Models-as-Tools Router** - Интелигентно усмеравање модела
7. **07-Direct API Client** - Нисконивојска интеграција са API-јем
8. **08-Windows 11 Chat App** - Нативна десктоп апликација Electron
9. **09-Advanced Multi-Agent System** - Сложена оркестрација агената
10. **10-Foundry Tools Framework** - Интеграција са LangChain-ом/и Semantic Kernel-ом

### Примери апликација за радионицу

Радионица обухвата 6 постепено напредујућих сесија са практичним имплементацијама:

1. **Сесија 01** - Покретање ћаскања уз интеграцију са Foundry Local-ом
2. **Сесија 02** - RAG процес и евалуација помоћу RAGAS-а
3. **Сесија 03** - Бенчмарковање модела отвореног кода
4. **Сесија 04** - Поређење и избор модела
5. **Сесија 05** - Системи за оркестрацију више агената
6. **Сесија 06** - Усмеравање модела и управљање процесима

Сваки пример приказује различите аспекте развоја рубног AI-ја уз Foundry Local.

### Разматрања о перформансама

- Мали језички модели (SLM) оптимизовани су за примену на рубним уређајима (2–16 GB RAM-а)
- Локално закључивање обезбеђује време одзива од 50–500 ms
- Технике квантизације омогућавају смањење величине за 75% уз задржавање 85% перформанси
- Могућности разговора у реалном времену са локалним моделима

### Безбедност и приватност

- Сва обрада се обавља локално — подаци се не шаљу у облак
- Погодно за апликације осетљиве на приватност (здравство, финансије)
- Испуњава захтеве за суверенитет података
- Foundry Local ради у потпуности на локалном хардверу

## Потражите помоћ

### Документација

- **Главни README**: [README.md](README.md) - Преглед спремишта и путање за учење
- **Водич за учење**: [STUDY_GUIDE.md](STUDY_GUIDE.md) - Материјали за учење и временски оквир
- **Подршка**: [SUPPORT.md](SUPPORT.md) - Како да потражите помоћ
- **Безбедност**: [SECURITY.md](SECURITY.md) - Пријављивање безбедносних проблема

### Подршка заједнице

- **GitHub Issues**: [Пријавите грешке или затражите нове функције](https://github.com/microsoft/edgeai-for-beginners/issues)
- **GitHub Discussions**: [Поставите питања и поделите идеје](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **Foundry Local Issues**: [Технички проблеми са Foundry Local-ом](https://github.com/microsoft/Foundry-Local/issues)

### Контакт

- **Одржаваоци**: Погледајте [CODEOWNERS](https://github.com/microsoft/edgeai-for-beginners/blob/main/.github/CODEOWNERS)
- **Безбедносни проблеми**: Пратите поступак одговорног откривања наведен у датотеци [SECURITY.md](SECURITY.md)
- **Microsoft подршка**: За подршку предузећима обратите се корисничкој служби компаније Microsoft

### Додатни ресурси

- **Microsoft Learn**: [Путање за учење о AI-ју и машинском учењу](https://learn.microsoft.com/training/browse/?products=ai-services)
- **Документација за Foundry Local**: [Званична документација](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
- **Примери заједнице**: Погледајте [GitHub Discussions](https://github.com/microsoft/edgeai-for-beginners/discussions) за доприносе заједнице

---

**Ово је образовно спремиште усмерено на подучавање развоја Edge AI решења. Примарни начин доприноса је унапређивање образовног садржаја и додавање/и побољшавање примера апликација који демонстрирају концепте Edge AI-ја.**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->