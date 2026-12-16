# AGENTS.md

> **Ръководство за разработчици за принос към EdgeAI for Beginners**
> 
> Този документ предоставя изчерпателна информация за разработчици, AI агенти и сътрудници, работещи с това хранилище. Обхваща настройката, работните процеси за разработка, тестването и добрите практики.
> 
> **Последна актуализация**: 12 декември 2026 г. | **Версия на документа**: 3.1

## Съдържание

- [Общ преглед на проекта](#project-overview)
- [Структура на хранилището](#repository-structure)
- [Предварителни изисквания](#prerequisites)
- [Команди за настройка](#setup-commands)
- [Работен процес за разработка](#development-workflow)
- [Инструкции за тестване](#testing-instructions)
- [Насоки за стил на кода](#code-style-guidelines)
- [Насоки за заявки за изтегляне](#pull-request-guidelines)
- [Система за превод](#translation-system)
- [Интеграция с Foundry Local](#foundry-local-integration)
- [Компилиране и внедряване](#build-and-deployment)
- [Често срещани проблеми и отстраняване на неизправности](#common-issues-and-troubleshooting)
- [Допълнителни ресурси](#additional-resources)
- [Бележки за конкретния проект](#project-specific-notes)
- [Получаване на помощ](#getting-help)

## Общ преглед на проекта

EdgeAI for Beginners е изчерпателно образователно хранилище, което обучава за разработването на периферен AI със Small Language Models (SLM). Курсът обхваща основите на EdgeAI, внедряването на модели, техниките за оптимизация и готовите за продукционна среда реализации с Microsoft Foundry Local и различни AI рамки.

**Основни технологии:**
- Python 3.8+ за общите примери; Python 3.11+ за примерите с Foundry Local SDK
- За общи примери;# (ИИ/примери)
- JavaScript/Node.js с Electron (за настолни приложения)
- Microsoft Foundry Local SDK
- Microsoft Windows ML 
- VSCode AI Toolkit
- OpenAI SDK
- AI рамки: LangChain, Semantic Kernel, Chainlit
- Оптимизация на модели: Llama.cpp, Microsoft Olive, OpenVINO, Apple MLX

**Тип на хранилището:** Хранилище с образователно съдържание, включващо 8 модула и 10 изчерпателни примерни приложения

**Архитектура:** Учебен път от няколко модула с практически примери, демонстриращи модели за внедряване на периферен AI

## Структура на хранилището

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

## Предварителни изисквания

### Необходими инструменти

- **Python 3.11+** - За примерите с Foundry Local SDK 2.5.0; останалите примери може да имат собствени изисквания
- **Node.js 16+** - За примерното приложение Electron
- **Git** - За контрол на версиите
- **Microsoft Foundry Local** - За локално изпълнение на AI модели

### Препоръчителни инструменти

- **Visual Studio Code** - С разширенията Python, Jupyter и Pylance
- **Windows Terminal** - За по-добра работа с командния ред (За потребители на Windows)
- **Docker** - За разработка в контейнери (по избор)

### Системни изисквания

- **RAM**: Минимум 8 GB; за сценарии с няколко модела се препоръчват 16 GB или повече
- **Дисково пространство**: Над 10 GB свободно място за модели и зависимости
- **ОС**: Windows 10/11, macOS 11+ или Linux (Ubuntu 20.04+)
- **Хардуер**: Процесор с поддръжка на AVX2; GPU (CUDA, Qualcomm NPU) по избор, но препоръчително

### Необходими знания

- Основни познания по програмиране на Python
- Запознаване с интерфейсите на командния ред
- Разбиране на концепциите за AI/и ML (за разработване на примери)
- Работни процеси с Git и процедури за заявки за изтегляне

## Команди за настройка

### Настройка на хранилището

```bash
# Clone the repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners

# No build step required - this is primarily an educational content repository
```

### Настройка на примерите с Python (Примерите за Module08 и Workshop)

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

### Настройка на примерите с Node.js (Пример 08 – приложение за чат за Windows)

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

### Настройка на Foundry Local

За изпълнението на примерите е необходим Foundry Local. Изтеглете го и го инсталирайте от официалното хранилище:

**Инсталиране:**
- **Windows**: `winget install Microsoft.FoundryLocal`
- **macOS**: `brew tap microsoft/foundrylocal && brew install foundrylocal`
- **Ръчно**: Изтеглете от [страницата с изданията](https://github.com/microsoft/Foundry-Local/releases)

**Бърз старт:**
```bash
# Run a small model in the current Foundry Local catalog
foundry run qwen3-0.6b

# List available models
foundry model list

# Check service status
foundry server status
```

**Забележка**: Foundry Local автоматично избира най-подходящия вариант на модела за вашия хардуер (GPU с CUDA, Qualcomm NPU или CPU).

### Състояние на GA и насоки за API

- Microsoft обяви, че Foundry Local е общодостъпен, но не приемайте, че всички SDK и инструменти имат един и същ жизнен цикъл. Към 2026-12-13 най-новият Python пакет, `foundry-local-sdk` 2.5.0, е класифициран като Alpha в PyPI; по-ранният пакет 1.2.4 също е класифициран като Alpha. Използвайте фиксираната версия 2.5.0 за тези примери, но описвайте нейния Python API като Alpha, докато официалните метаданни на пакета не посочат издание с обща достъпност (GA).
- Foundry Local CLI е в предварителна версия (Preview) в Microsoft Learn. Най-новото издание на CLI е `cli-preview-0.14.0`; описвайте инструкциите за CLI като Preview, а не като GA.
- Примерите на курса за облака Azure използват общодостъпния API Microsoft Foundry Models v1, съвместим с OpenAI. Задайте базовия URL адрес на `<resource-endpoint>/openai/v1/`; не добавяйте параметър `api-version` . Курсът засега не използва `azure-ai-projects`, затова не го добавяйте като неизползвана зависимост.
- Минималната версия на Python OpenAI client в средите на курса е `3.68.0`. Поддържайте тази минимална версия съгласувана във файловете requirements и клетките за инсталиране в notebook.

Официални източници за състоянието:

- [Обявяване на GA за Foundry Local](https://devblogs.microsoft.com/foundry/foundry-local-ga/)
- [Foundry Local Python SDK в PyPI](https://pypi.org/project/foundry-local-sdk/)
- [Справка за Foundry Local CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
- [Жизнен цикъл на API Microsoft Foundry Models v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [OpenAI Python SDK в PyPI](https://pypi.org/project/openai/)

## Работен процес за разработка

### Разработване на съдържание

Това хранилище съдържа предимно **образователно съдържание в Markdown**. При извършване на промени:

1. Редактирайте `.md` файловете в подходящите директории на модулите
2. Следвайте съществуващите модели за форматиране
3. Уверете се, че примерите с код са точни и тествани
4. Актуализирайте съответното преведено съдържание, ако е необходимо (или оставете автоматизацията да се погрижи за това)

### Разработване на примерни приложения

За примерите с Python в Module08 (примери 01–07, 09–10):
```bash
cd Module08
python samples/01/chat_quickstart.py "Test message"
```

За примерите с Python от Workshop:
```bash
cd Workshop/samples/session01
python chat_bootstrap.py "Test message"
```

За примера с Electron (пример 08):
```bash
cd Module08/samples/08
npm run dev  # Development with hot reload
```

### Тестване на примерните приложения

Примерите с Python нямат автоматизирани тестове, но могат да бъдат проверени чрез изпълнението им:
```bash
# Test basic chat functionality
python samples/01/chat_quickstart.py "Hello"

# Test with specific model
set MODEL=phi-4-mini
python samples/02/openai_sdk_client.py
```

Примерът с Electron разполага с инфраструктура за тестване:
```bash
cd Module08/samples/08
npm test           # Run unit tests
npm run test:e2e   # Run end-to-end tests
npm run lint       # Check code style
```

## Инструкции за тестване

### Проверка на съдържанието

Хранилището използва автоматизирани работни процеси за превод. Ръчни тестове за преводите не са необходими.

**Ръчна проверка при промени в съдържанието:**
1. Проверете визуализацията на Markdown, като прегледате `.md` файловете
2. Уверете се, че всички връзки водят към валидни цели
3. Тествайте откъсите от код, включени в документацията
4. Проверете дали изображенията се зареждат правилно

### Тестване на примерните приложения

**Module08/примери/08 (приложението Electron) разполага с изчерпателни тестове:**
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

**Примерите с Python трябва да бъдат тествани ръчно:**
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

## Насоки за стил на кода

### Съдържание в Markdown

- Използвайте последователна йерархия на заглавията (# за заглавието, ## за основните раздели, ### за подразделите)
- Включвайте блокове с код, обозначавайки езика: ```python, ```bash, ```javascript
- Следвайте съществуващото форматиране на таблици, списъци и акценти
- Поддържайте четливостта на редовете (стремете се към ~80–100 знака, но това не е строго изискване)
- Използвайте относителни връзки за вътрешни препратки

### Стил на кода в Python

- Следвайте конвенциите на PEP 8
- Използвайте анотации на типовете, когато е уместно
- Добавяйте docstring към функциите и класовете
- Използвайте смислени имена на променливи
- Поддържайте функциите целенасочени и кратки

### Стил на кода в JavaScript/и Node.js

```bash
# Electron sample follows ESLint configuration
cd Module08/samples/08
npm run lint        # Check for style issues
npm run lint:fix    # Auto-fix style issues
npm run format      # Format with Prettier
```

**Основни конвенции:**
- В примера 08 е предоставена конфигурация на ESLint
- Prettier за форматиране на кода
- Използвайте съвременния синтаксис ES6+
- Следвайте съществуващите модели в кодовата база

## Насоки за заявки за изтегляне

### Работен процес за принос

1. **Създайте разклонение на хранилището** и създайте нов клон от `main`
2. **Направете промените си** като следвате насоките за стил на кода
3. **Тествайте щателно** съгласно инструкциите за тестване по-горе
4. **Създавайте комити с ясни съобщения** като следвате формата Conventional Commits
5. **Изпратете промените към своето разклонение** и създайте заявка за изтегляне
6. **Отговаряйте на обратната връзка** от поддържащите проекта по време на прегледа

### Конвенция за именуване на клонове

- `feature/<module>-<description>` - За нови функции или съдържание
- `fix/<module>-<description>` - За корекции на грешки
- `docs/<description>` - За подобрения в документацията
- `refactor/<description>` - За преструктуриране на кода

### Формат на съобщенията за комити

Следвайте формата [Conventional Commits](https://www.conventionalcommits.org/):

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

### Формат на заглавието
```
[ModuleXX] Brief description of change
```
или
```
[Module08/samples/XX] Description for sample changes
```

### Кодекс за поведение

Всички сътрудници трябва да спазват [Кодекса за поведение на Microsoft Open Source](https://opensource.microsoft.com/codeofconduct/). Прегледайте [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) преди да допринесете.

### Преди изпращане

**При промени в съдържанието:**
- Прегледайте визуализацията на всички променени Markdown файлове
- Проверете дали връзките и изображенията работят
- Проверете за печатни и граматически грешки

**При промени в примерния код (Module08/примери/08):**
```bash
npm run lint
npm test
```

**При промени в примерите с Python:**
- Тествайте дали примерът се изпълнява успешно
- Проверете дали обработката на грешки работи
- Проверете съвместимостта с Foundry Local

### Процес на преглед

- Промените в образователното съдържание се преглеждат за точност и яснота
- Примерите с код се тестват за функционалност
- Актуализациите на преводите се обработват автоматично от GitHub Actions

## Система за превод

**ВАЖНО:** Това хранилище използва автоматизиран превод чрез GitHub Actions.

- Преводите се намират в директорията `/translations/` директория (над 50 езика)
- Автоматично чрез работния процес `co-op-translator.yml` работен процес
- **НЕ редактирайте ръчно файловете с преводи** - те ще бъдат заменени
- Редактирайте само файловете на английски език в главната директория и директориите на модулите
- Преводите се генерират автоматично при изпращане на промени към клона `main` клон

## Интеграция с Foundry Local

За повечето примери от Module08 е необходимо да работи Microsoft Foundry Local.

### Инсталиране и настройка

**Инсталирайте Foundry Local:**
```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Инсталирайте Python SDK:**
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### Стартиране на Foundry Local
```bash
# Start the runtime and run a small model from the current catalog
foundry run qwen3-0.6b

# Check service status
foundry server status

# List available models
foundry model list
```

### Използване на SDK (Python)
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

### Проверка на Foundry Local
```bash
# Service status and endpoint
foundry server status

# List loaded models (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models

# Note: Port is displayed when running 'foundry server status'
```

### Променливи на средата за примерите

Повечето примери използват следните променливи на средата:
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

**Забележка**: Foundry Local SDK 2.5.0 изпълнява извод по подразбиране в рамките на процеса. За примерите, които използват HTTP, съвместим с OpenAI, трябва изрично да стартирате незадължителната уеб услуга и да използвате посочения от нея URL адрес. Псевдонимите в каталога и наличните варианти зависят от хардуера и могат да се променят с времето. Python пакетът е класифициран като Alpha; CLI е в предварителна версия (Preview).

## Компилиране и внедряване

### Внедряване на съдържание

Това хранилище съдържа предимно документация — за съдържанието не е необходим процес на компилиране.

### Компилиране на примерното приложение

**Приложение Electron (Module08/примери/08):**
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

**Примери с Python:**
Процес на компилиране не е необходим — примерите се изпълняват директно с интерпретатора на Python.

## Често срещани проблеми и отстраняване на неизправности

> **Съвет**: Проверете [проблемите в GitHub](https://github.com/microsoft/edgeai-for-beginners/issues) за известни проблеми и решения.

### Критични проблеми (Блокиращи)

#### Foundry Local не работи
**Проблем:** Примерите се провалят с грешки при свързване

**Решение:**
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

### Често срещани проблеми (Средна степен)

#### Проблеми с виртуалната среда на Python
**Проблем:** Грешки при импортирането на модули

**Решение:**
```bash
# Ensure virtual environment is activated
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

#### Проблеми при компилиране на Electron
**Проблем:** Грешки при изпълнение на npm install или компилиране

**Решение:**
```bash
cd Module08/samples/08
# Clean install
npm run clean
rm -rf node_modules package-lock.json
npm install
```

### Проблеми с работния процес (Незначителни)

#### Конфликти в работния процес за превод
**Проблем:** Заявката за изтегляне на превода е в конфликт с промените ви

**Решение:**
- Редактирайте само файловете на английски език
- Оставете автоматизирания работен процес за превод да обработи преводите
- Ако възникнат конфликти, слейте `main` във вашия клон след сливането на преводите

#### Неуспешно изтегляне на модели
**Проблем:** Foundry Local не успява да изтегли модели

**Решение:**
```bash
# Check internet connectivity
# Clear model cache and retry
foundry cache remove <model-alias>
foundry run <model-alias>

# Check available disk space (models can be 2-16GB)
# Verify firewall settings allow downloads
```

## Допълнителни ресурси

### Учебни пътища
- **Начинаещи:** Модули 01–02 (7–9 часа)
- **Средно напреднали:** Модули 03–04 (9–11 часа)
- **Напреднали:** Модули 05–07 (12–15 часа)
- **Експерти:** Модул 08 (8–10 часа)
- **Практически семинар:** Материали за семинара (6–8 часа)

### Основно съдържание на модулите
- **Module01:** Основи на EdgeAI и практически казуси
- **Module02:** Small Language Model (SLM) семейства и архитектури
- **Module03:** Стратегии за локално и облачно внедряване
- **Module04:** Оптимизиране на модели с множество рамки (Llama.cpp, Microsoft Olive, OpenVINO, Qualcomm QNN, Apple MLX)
- **Module05:** SLMOps — операции в продукционна среда
- **Module06:** AI агенти и извикване на функции
- **Module07:** Реализации за конкретни платформи
- **Module08:** Наборът от инструменти Foundry Local с 10 изчерпателни примера

### Външни зависимости
- [Microsoft Foundry Local](https://github.com/microsoft/Foundry-Local) - Локална среда за изпълнение на AI модели с API, съвместим с OpenAI
  - [Документация](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
  - [Python SDK 2.5.0](https://github.com/microsoft/Foundry-Local/blob/releases/rel-2.5.0/sdk_v2/python/README.md)
  - [JavaScript SDK](https://github.com/microsoft/Foundry-Local/tree/main/sdk/javascript)
- [Llama.cpp](https://github.com/ggml-org/llama.cpp) - Рамка за оптимизация
- [Microsoft Olive](https://microsoft.github.io/Olive/) - Набор от инструменти за оптимизиране на модели
- [OpenVINO](https://docs.openvino.ai/) - Инструментариумът за оптимизация на Intel

## Бележки за конкретния проект

### Примерни приложения на Module08

Хранилището включва 10 изчерпателни примерни приложения:

1. **01-REST Chat Quickstart** - Основна интеграция с OpenAI SDK
2. **02-OpenAI SDK Integration** - Разширени функции на SDK
3. **03-Model Discovery & Benchmarking** - Инструменти за сравнение на модели
4. **04-Chainlit RAG Application** - Генериране с допълнено извличане
5. **05-Multi-Agent Orchestration** - Основна координация на агенти
6. **06-Models-as-Tools Router** - Интелигентно маршрутизиране на модели
7. **07-Direct API Client** - Нисконивова интеграция с API
8. **08-Windows 11 Chat App** - Настолно приложение с Electron
9. **09-Advanced Multi-Agent System** - Сложна оркестрация на агенти
10. **10-Foundry Tools Framework** - LangChain/Интеграция със Semantic Kernel

### Примерни приложения за семинара

Семинарът включва 6 последователни сесии с практически реализации:

1. **Сесия 01** - Начално изграждане на чат с интеграция на Foundry Local
2. **Сесия 02** - RAG конвейер и оценяване с RAGAS
3. **Сесия 03** - Бенчмаркинг на модели с отворен код
4. **Сесия 04** - Сравнение и избор на модели
5. **Сесия 05** - Системи за оркестрация на множество агенти
6. **Сесия 06** - Маршрутизиране на модели и управление на конвейери

Всеки пример демонстрира различни аспекти на разработката на граничен AI с Foundry Local.

### Съображения относно производителността

- Малките езикови модели (SLM) са оптимизирани за внедряване на гранични устройства (2–16 GB RAM)
- Локалното извеждане осигурява време за отговор от 50–500 ms
- Техниките за квантизация намаляват размера със 75%, като запазват 85% от производителността
- Възможности за разговори в реално време с локални модели

### Сигурност и поверителност

- Цялата обработка се извършва локално — данните не се изпращат в облака
- Подходящо за приложения, чувствителни към поверителността (здравеопазване, финанси)
- Отговаря на изискванията за суверенитет на данните
- Foundry Local работи изцяло на локален хардуер

## Получаване на помощ

### Документация

- **Основният README**: [README.md](README.md) - Преглед на хранилището и учебни направления
- **Ръководство за обучение**: [STUDY_GUIDE.md](STUDY_GUIDE.md) - Учебни ресурси и график
- **Поддръжка**: [SUPPORT.md](SUPPORT.md) - Как да получите помощ
- **Сигурност**: [SECURITY.md](SECURITY.md) - Докладване на проблеми със сигурността

### Поддръжка от общността

- **Проблеми в GitHub**: [Докладвайте грешки или предлагайте функции](https://github.com/microsoft/edgeai-for-beginners/issues)
- **Обсъждания в GitHub**: [Задавайте въпроси и споделяйте идеи](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **Проблеми с Foundry Local**: [Технически проблеми с Foundry Local](https://github.com/microsoft/Foundry-Local/issues)

### Контакт

- **Поддържащи проекта**: Вижте [CODEOWNERS](https://github.com/microsoft/edgeai-for-beginners/blob/main/.github/CODEOWNERS)
- **Проблеми със сигурността**: Следвайте принципите за отговорно разкриване в [SECURITY.md](SECURITY.md)
- **Поддръжка от Microsoft**: За корпоративна поддръжка се свържете с отдела за обслужване на клиенти на Microsoft

### Допълнителни ресурси

- **Microsoft Learn**: [Учебни направления за AI и машинно обучение](https://learn.microsoft.com/training/browse/?products=ai-services)
- **Документация за Foundry Local**: [Официална документация](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
- **Примери от общността**: Проверете [Обсъждания в GitHub](https://github.com/microsoft/edgeai-for-beginners/discussions) за приноси от общността

---

**Това е образователно хранилище, чиято цел е да преподава разработката на граничен AI. Основният начин за принос е подобряването на образователното съдържание и/усъвършенстването на примерните приложения, които демонстрират концепции за граничен AI.**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->