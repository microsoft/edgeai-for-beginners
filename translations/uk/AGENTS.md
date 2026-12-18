# AGENTS.md

> **Посібник для розробників, які роблять внесок у EdgeAI for Beginners**
> 
> У цьому документі наведено вичерпну інформацію для розробників, агентів ШІ та учасників, які працюють із цим репозиторієм. Тут описано налаштування, робочі процеси розробки, тестування та найкращі практики.
> 
> **Останнє оновлення**: 12 грудня 2026 року | **Версія документа**: 3.1

## Зміст

- [Огляд проєкту](#project-overview)
- [Структура репозиторію](#repository-structure)
- [Попередні вимоги](#prerequisites)
- [Команди налаштування](#setup-commands)
- [Робочий процес розробки](#development-workflow)
- [Інструкції з тестування](#testing-instructions)
- [Стандарти стилю коду](#code-style-guidelines)
- [Рекомендації щодо pull request](#pull-request-guidelines)
- [Система перекладу](#translation-system)
- [Інтеграція з Foundry Local](#foundry-local-integration)
- [Збірка та розгортання](#build-and-deployment)
- [Поширені проблеми та їх усунення](#common-issues-and-troubleshooting)
- [Додаткові ресурси](#additional-resources)
- [Примітки щодо проєкту](#project-specific-notes)
- [Отримання допомоги](#getting-help)

## Огляд проєкту

EdgeAI for Beginners — це комплексний освітній репозиторій, присвячений розробці граничного ШІ за допомогою малих мовних моделей (МММ). Курс охоплює основи граничного ШІ, розгортання моделей, методи оптимізації та готові до виробничого використання реалізації з Microsoft Foundry Local і різними фреймворками ШІ.

**Ключові технології:**
- Python 3.8+ для загальних прикладів; Python 3.11+ для прикладів із Foundry Local SDK
- .NET C# (ШІ/приклади з ML)
- JavaScript/Node.js з Electron (для настільних програм)
- Microsoft Foundry Local SDK
- Microsoft Windows ML 
- VSCode AI Toolkit
- OpenAI SDK
- Фреймворки ШІ: LangChain, Semantic Kernel, Chainlit
- Оптимізація моделей: Llama.cpp, Microsoft Olive, OpenVINO, Apple MLX

**Тип репозиторію:** Репозиторій навчальних матеріалів із 8 модулями та 10 комплексними прикладами програм

**Архітектура:** Багатомодульний навчальний шлях із практичними прикладами шаблонів розгортання граничного ШІ

## Структура репозиторію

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

## Попередні вимоги

### Необхідні інструменти

- **Python 3.11+** — для прикладів Foundry Local SDK 2.5.0; інші приклади можуть мати власні вимоги
- **Node.js 16+** — для прикладу програми Electron
- **Git** — для керування версіями
- **Microsoft Foundry Local** — для локального запуску моделей ШІ

### Рекомендовані інструменти

- **Visual Studio Code** — із розширеннями Python, Jupyter і Pylance
- **Windows Terminal** — для зручнішої роботи з командним рядком (для користувачів Windows)
- **Docker** — для розробки в контейнерах (необов’язково)

### Системні вимоги

- **ОЗП**: мінімум 8 ГБ, рекомендовано 16 ГБ або більше для сценаріїв із кількома моделями
- **Сховище**: 10 ГБ або більше вільного місця для моделей і залежностей
- **ОС**: Windows 10/11, macOS 11+ або Linux (Ubuntu 20.04+)
- **Обладнання**: ЦП із підтримкою AVX2; графічний процесор (CUDA, Qualcomm NPU) необов’язково, але рекомендовано

### Необхідні знання

- Базове розуміння програмування на Python
- Знайомство з інтерфейсами командного рядка
- Розуміння понять ШІ/і ML (для розробки прикладів)
- Робочі процеси Git і процеси подання pull request

## Команди налаштування

### Налаштування репозиторію

```bash
# Clone the repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners

# No build step required - this is primarily an educational content repository
```

### Налаштування прикладів Python (Приклади Module08 і Workshop)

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

### Налаштування прикладів Node.js (Приклад 08 — програма чату для Windows)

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

### Налаштування Foundry Local

Для запуску прикладів потрібен Foundry Local. Завантажте та встановіть його з офіційного репозиторію:

**Встановлення:**
- **Windows**: `winget install Microsoft.FoundryLocal`
- **macOS**: `brew tap microsoft/foundrylocal && brew install foundrylocal`
- **Вручну**: Завантажте зі [сторінки випусків](https://github.com/microsoft/Foundry-Local/releases)

**Швидкий початок:**
```bash
# Run a small model in the current Foundry Local catalog
foundry run qwen3-0.6b

# List available models
foundry model list

# Check service status
foundry server status
```

**Примітка**: Foundry Local автоматично вибирає найкращий варіант моделі для вашого обладнання (графічний процесор CUDA, Qualcomm NPU або ЦП).

### Статус GA та рекомендації щодо API

- Microsoft оголосила про загальну доступність Foundry Local, але не слід вважати, що життєвий цикл кожного SDK або інструмента такий самий. Станом на 2026-12-13 останній пакет Python `foundry-local-sdk` 2.5.0 класифікується на PyPI як Alpha; попередній пакет 1.2.4 також класифікується як Alpha. У цих прикладах використовуйте пакет 2.5.0 із зафіксованою версією, але вважайте його API Python версією Alpha, доки офіційні метадані пакета не вкажуть на випуск GA.
- CLI Foundry Local має статус Preview у Microsoft Learn. Останній випуск CLI — `cli-preview-0.14.0`; описуйте інструкції для CLI як Preview, а не GA.
- У хмарних прикладах курсу використовується загальнодоступний API Microsoft Foundry Models v1, сумісний з OpenAI. Задайте базову URL-адресу `<resource-endpoint>/openai/v1/`; не додавайте параметр із датою `api-version` . Наразі курс не використовує `azure-ai-projects`, тому не додавайте її як невикористовувану залежність.
- Мінімальна версія клієнта OpenAI для Python у середовищах курсу — `3.68.0`. Дотримуйтеся однакового мінімального значення у файлах requirements і комірках встановлення ноутбуків.

Офіційні джерела зі статусом:

- [Оголошення про GA Foundry Local](https://devblogs.microsoft.com/foundry/foundry-local-ga/)
- [Foundry Local Python SDK на PyPI](https://pypi.org/project/foundry-local-sdk/)
- [Довідник CLI Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
- [Життєвий цикл API Microsoft Foundry Models v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [OpenAI Python SDK на PyPI](https://pypi.org/project/openai/)

## Робочий процес розробки

### Розробка матеріалів

Цей репозиторій містить переважно **навчальні матеріали Markdown**. Вносячи зміни:

1. Редагуйте `.md` файли у відповідних каталогах модулів
2. Дотримуйтеся наявних правил форматування
3. Переконайтеся, що приклади коду точні й протестовані
4. За потреби оновіть відповідний перекладений матеріал (або доручіть це автоматизації)

### Розробка прикладів програм

Для прикладів Python у Module08 (приклади 01–07, 09–10):
```bash
cd Module08
python samples/01/chat_quickstart.py "Test message"
```

Для прикладів Python у Workshop:
```bash
cd Workshop/samples/session01
python chat_bootstrap.py "Test message"
```

Для прикладу Electron (приклад 08):
```bash
cd Module08/samples/08
npm run dev  # Development with hot reload
```

### Тестування прикладів програм

Приклади Python не мають автоматизованих тестів, але їх можна перевірити, запустивши:
```bash
# Test basic chat functionality
python samples/01/chat_quickstart.py "Hello"

# Test with specific model
set MODEL=phi-4-mini
python samples/02/openai_sdk_client.py
```

У прикладі Electron є тестова інфраструктура:
```bash
cd Module08/samples/08
npm test           # Run unit tests
npm run test:e2e   # Run end-to-end tests
npm run lint       # Check code style
```

## Інструкції з тестування

### Перевірка матеріалів

У репозиторії використовуються автоматизовані робочі процеси перекладу. Переклади не потребують ручного тестування.

**Ручна перевірка змін у матеріалах:**
1. Перегляньте відображення Markdown у попередньому перегляді `.md` файлів
2. Переконайтеся, що всі посилання ведуть до правильних цілей
3. Перевірте фрагменти коду, наведені в документації
4. Переконайтеся, що зображення завантажуються правильно

### Тестування прикладів програм

**Module08/приклади/08 (програма Electron) має комплексні тести:**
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

**Приклади Python слід перевіряти вручну:**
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

## Стандарти стилю коду

### Матеріали Markdown

- Дотримуйтеся послідовної ієрархії заголовків (# для заголовка, ## для основних розділів, ### для підрозділів)
- Додавайте блокам коду позначення мови: ```python, ```bash, ```javascript
- Дотримуйтеся наявного форматування таблиць, списків і виділення
- Зберігайте читабельність рядків (орієнтуйтеся на ~80–100 символів, але це не суворе правило)
- Для внутрішніх посилань використовуйте відносні адреси

### Стиль коду Python

- Дотримуйтеся правил PEP 8
- За потреби використовуйте підказки типів
- Додавайте рядки документації для функцій і класів
- Використовуйте змістовні назви змінних
- Пишіть цілеспрямовані й лаконічні функції

### JavaScript/Стиль коду Node.js

```bash
# Electron sample follows ESLint configuration
cd Module08/samples/08
npm run lint        # Check for style issues
npm run lint:fix    # Auto-fix style issues
npm run format      # Format with Prettier
```

**Основні правила:**
- Конфігурація ESLint наведена в прикладі 08
- Для форматування коду використовуйте Prettier
- Використовуйте сучасний синтаксис ES6+
- Дотримуйтеся наявних шаблонів у кодовій базі

## Рекомендації щодо pull request

### Процес участі в розробці

1. **Створіть форк репозиторію** і створіть нову гілку від `main`
2. **Внесіть свої зміни** дотримуючись рекомендацій щодо стилю коду
3. **Ретельно протестуйте** відповідно до наведених вище інструкцій із тестування
4. **Створіть коміт із чітким повідомленням** дотримуючись формату conventional commits
5. **Надішліть зміни до свого форка** і створіть pull request
6. **Відповідайте на відгуки** від супроводжувачів під час перевірки

### Правила найменування гілок

- `feature/<module>-<description>` — для нових функцій або матеріалів
- `fix/<module>-<description>` — для виправлення помилок
- `docs/<description>` — для вдосконалення документації
- `refactor/<description>` — для рефакторингу коду

### Формат повідомлень комітів

Дотримуйтеся формату [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(<scope>): <description>

[optional body]

[optional footer]
```

**Приклади:**
```
feat(Module08): add intent-based routing notebook
docs(AGENTS): update Foundry Local setup instructions
fix(samples/08): resolve Electron build issue
```

### Формат заголовка
```
[ModuleXX] Brief description of change
```
або
```
[Module08/samples/XX] Description for sample changes
```

### Кодекс поведінки

Усі учасники мають дотримуватися [Кодексу поведінки Microsoft Open Source](https://opensource.microsoft.com/codeofconduct/). Ознайомтеся з [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) перед початком роботи.

### Перед поданням

**Для змін у матеріалах:**
- Перегляньте всі змінені файли Markdown
- Переконайтеся, що посилання та зображення працюють
- Перевірте наявність друкарських і граматичних помилок

**Для змін у прикладах коду (Module08/приклади/08):**
```bash
npm run lint
npm test
```

**Для змін у прикладах Python:**
- Переконайтеся, що приклад запускається успішно
- Перевірте обробку помилок
- Перевірте сумісність із Foundry Local

### Процес перевірки

- Зміни в навчальних матеріалах перевіряють на точність і зрозумілість
- Працездатність прикладів коду тестують
- Оновлення перекладів автоматично обробляються GitHub Actions

## Система перекладу

**ВАЖЛИВО:** У цьому репозиторії використовується автоматизований переклад через GitHub Actions.

- Переклади містяться в каталозі `/translations/` каталог (понад 50 мов)
- Автоматизовано за допомогою робочого процесу `co-op-translator.yml` робочий процес
- **НЕ редагуйте файли перекладу вручну** — вони будуть перезаписані
- Редагуйте лише англомовні вихідні файли в кореневому каталозі та каталогах модулів
- Переклади автоматично створюються під час надсилання змін до гілки `main` гілка

## Інтеграція з Foundry Local

Для роботи більшості прикладів Module08 потрібен запущений Microsoft Foundry Local.

### Встановлення та налаштування

**Встановіть Foundry Local:**
```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Встановіть Python SDK:**
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### Запуск Foundry Local
```bash
# Start the runtime and run a small model from the current catalog
foundry run qwen3-0.6b

# Check service status
foundry server status

# List available models
foundry model list
```

### Використання SDK (Python)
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

### Перевірка Foundry Local
```bash
# Service status and endpoint
foundry server status

# List loaded models (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models

# Note: Port is displayed when running 'foundry server status'
```

### Змінні середовища для прикладів

У більшості прикладів використовуються такі змінні середовища:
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

**Примітка**: Foundry Local SDK 2.5.0 за замовчуванням виконує висновування в процесі. У прикладах із HTTP, сумісним з OpenAI, потрібно явно запустити додаткову вебслужбу та використовувати URL-адресу, яку вона повідомляє. Псевдоніми каталогу й доступні варіанти залежать від обладнання та можуть змінюватися з часом. Пакет Python має класифікацію Alpha; CLI має статус Preview.

## Збірка та розгортання

### Розгортання матеріалів

Цей репозиторій переважно містить документацію — для матеріалів процес збірки не потрібен.

### Збірка прикладів програм

**Програма Electron (Module08/приклади/08):**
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

**Приклади Python:**
Процес збірки не потрібен — приклади запускаються безпосередньо інтерпретатором Python.

## Поширені проблеми та їх усунення

> **Порада**: Перевірте [проблеми на GitHub](https://github.com/microsoft/edgeai-for-beginners/issues) — там можуть бути відомі проблеми та способи їх вирішення.

### Критичні проблеми (Блокувальна)

#### Foundry Local не запущено
**Проблема:** Приклади завершуються помилками з’єднання

**Рішення:**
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

### Поширені проблеми (Помірна)

#### Проблеми з віртуальним середовищем Python
**Проблема:** Помилки імпорту модулів

**Рішення:**
```bash
# Ensure virtual environment is activated
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

#### Проблеми зі збіркою Electron
**Проблема:** Помилки npm install або збірки

**Рішення:**
```bash
cd Module08/samples/08
# Clean install
npm run clean
rm -rf node_modules package-lock.json
npm install
```

### Проблеми робочого процесу (Незначна)

#### Конфлікти робочого процесу перекладу
**Проблема:** Конфлікт pull request перекладу з вашими змінами

**Рішення:**
- Редагуйте лише англомовні вихідні файли
- Доручіть автоматизованому робочому процесу перекладу обробити переклади
- Якщо виникнуть конфлікти, злийте `main` у свою гілку після злиття перекладів

#### Помилки завантаження моделей
**Проблема:** Foundry Local не вдається завантажити моделі

**Рішення:**
```bash
# Check internet connectivity
# Clear model cache and retry
foundry cache remove <model-alias>
foundry run <model-alias>

# Check available disk space (models can be 2-16GB)
# Verify firewall settings allow downloads
```

## Додаткові ресурси

### Навчальні шляхи
- **Початковий рівень:** Модулі 01–02 (7–9 годин)
- **Середній рівень:** Модулі 03–04 (9–11 годин)
- **Просунутий рівень:** Модулі 05–07 (12–15 годин)
- **Експертний рівень:** Модуль 08 (8–10 годин)
- **Практичний семінар:** Матеріали семінару (6–8 годин)

### Основний вміст модулів
- **Module01:** Основи граничного ШІ та приклади його застосування в реальному світі
- **Module02:** Малі мовні моделі (МММ) сімейства й архітектури
- **Module03:** Стратегії локального та хмарного розгортання
- **Module04:** Оптимізація моделей за допомогою кількох платформ (Llama.cpp, Microsoft Olive, OpenVINO, Qualcomm QNN, Apple MLX)
- **Module05:** SLMOps — експлуатація у виробничому середовищі
- **Module06:** ШІ-агенти та виклик функцій
- **Module07:** Реалізації для конкретних платформ
- **Module08:** Набір інструментів Foundry Local із 10 докладними прикладами

### Зовнішні залежності
- [Microsoft Foundry Local](https://github.com/microsoft/Foundry-Local) - Середовище виконання локальних моделей ШІ з API, сумісним з OpenAI
  - [Документація](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
  - [Python SDK 2.5.0](https://github.com/microsoft/Foundry-Local/blob/releases/rel-2.5.0/sdk_v2/python/README.md)
  - [JavaScript SDK](https://github.com/microsoft/Foundry-Local/tree/main/sdk/javascript)
- [Llama.cpp](https://github.com/ggml-org/llama.cpp) - Фреймворк оптимізації
- [Microsoft Olive](https://microsoft.github.io/Olive/) - Інструментарій оптимізації моделей
- [OpenVINO](https://docs.openvino.ai/) - Інструментарій оптимізації Intel

## Примітки щодо проєкту

### Приклади застосунків Module08

Репозиторій містить 10 докладних прикладів застосунків:

1. **01 — швидкий старт із REST-чатом** - Базова інтеграція з OpenAI SDK
2. **02 — інтеграція з OpenAI SDK** - Розширені можливості SDK
3. **03 — пошук моделей і тестування продуктивності** - Засоби порівняння моделей
4. **04 — застосунок RAG на Chainlit** - Генерація з доповненням пошуком
5. **05 — оркестрація кількох агентів** - Базова координація агентів
6. **06 — маршрутизатор моделей як інструментів** - Інтелектуальна маршрутизація моделей
7. **07 — клієнт прямого доступу до API** - Низькорівнева інтеграція з API
8. **08 — чат-застосунок для Windows 11** - Власний настільний застосунок Electron
9. **09 — розширена система з кількома агентами** - Складна оркестрація агентів
10. **10 — фреймворк Foundry Tools** - LangChain/інтеграція з Semantic Kernel

### Приклади застосунків для практикуму

Практикум містить 6 послідовних занять із практичними реалізаціями:

1. **Заняття 01** - Початкове налаштування чату з інтеграцією Foundry Local
2. **Заняття 02** - Конвеєр RAG і оцінювання за допомогою RAGAS
3. **Заняття 03** - Тестування продуктивності моделей із відкритим кодом
4. **Заняття 04** - Порівняння та вибір моделей
5. **Заняття 05** - Системи оркестрації кількох агентів
6. **Заняття 06** - Маршрутизація моделей і керування конвеєрами

Кожен приклад демонструє різні аспекти розробки периферійного ШІ за допомогою Foundry Local.

### Міркування щодо продуктивності

- Малі мовні моделі оптимізовано для розгортання на периферійних пристроях (2–16 ГБ ОЗП)
- Локальний висновок моделі забезпечує час відгуку 50–500 мс
- Методи квантування дають змогу зменшити розмір на 75%, зберігаючи 85% продуктивності
- Можливості спілкування в реальному часі з локальними моделями

### Безпека та конфіденційність

- Уся обробка відбувається локально — дані не надсилаються в хмару
- Підходить для застосунків, чутливих до конфіденційності (охорона здоров’я, фінанси)
- Відповідає вимогам щодо суверенітету даних
- Foundry Local працює повністю на локальному обладнанні

## Де отримати допомогу

### Документація

- **Основний README**: [README.md](README.md) - Огляд репозиторію та навчальні маршрути
- **Посібник із навчання**: [STUDY_GUIDE.md](STUDY_GUIDE.md) - Навчальні матеріали та графік
- **Підтримка**: [SUPPORT.md](SUPPORT.md) - Як отримати допомогу
- **Безпека**: [SECURITY.md](SECURITY.md) - Повідомлення про проблеми безпеки

### Підтримка спільноти

- **Проблеми на GitHub**: [Повідомляйте про помилки або пропонуйте функції](https://github.com/microsoft/edgeai-for-beginners/issues)
- **Обговорення на GitHub**: [Ставте запитання та діліться ідеями](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **Проблеми Foundry Local**: [Технічні проблеми з Foundry Local](https://github.com/microsoft/Foundry-Local/issues)

### Контакти

- **Супроводжувачі**: Див. [CODEOWNERS](https://github.com/microsoft/edgeai-for-beginners/blob/main/.github/CODEOWNERS)
- **Проблеми безпеки**: Дотримуйтеся принципів відповідального розкриття інформації, описаних у [SECURITY.md](SECURITY.md)
- **Підтримка Microsoft**: Щоб отримати корпоративну підтримку, зверніться до служби підтримки клієнтів Microsoft

### Додаткові ресурси

- **Microsoft Learn**: [Навчальні маршрути з ШІ та машинного навчання](https://learn.microsoft.com/training/browse/?products=ai-services)
- **Документація Foundry Local**: [Офіційна документація](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
- **Приклади спільноти**: Перегляньте [Обговорення на GitHub](https://github.com/microsoft/edgeai-for-beginners/discussions) щоб знайти внески спільноти

---

**Цей навчальний репозиторій присвячено навчанню розробки периферійного ШІ. Основний спосіб зробити внесок — покращувати навчальні матеріали та додавати/удосконалювати приклади застосунків, що демонструють концепції периферійного ШІ.**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->