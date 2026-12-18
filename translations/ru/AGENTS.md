# AGENTS.md

> **Руководство для разработчиков по участию в проекте EdgeAI for Beginners**
> 
> В этом документе собрана подробная информация для разработчиков, ИИ-агентов и участников, работающих с этим репозиторием. Здесь описаны настройка, процессы разработки, тестирование и рекомендации.
> 
> **Последнее обновление**: 12 декабря 2026 г. | **Версия документа**: 3.1

## Содержание

- [Обзор проекта](#project-overview)
- [Структура репозитория](#repository-structure)
- [Необходимые компоненты](#prerequisites)
- [Команды настройки](#setup-commands)
- [Процесс разработки](#development-workflow)
- [Инструкции по тестированию](#testing-instructions)
- [Рекомендации по стилю кода](#code-style-guidelines)
- [Рекомендации по отправке запросов на включение изменений](#pull-request-guidelines)
- [Система переводов](#translation-system)
- [Интеграция с Foundry Local](#foundry-local-integration)
- [Сборка и развертывание](#build-and-deployment)
- [Типичные проблемы и их устранение](#common-issues-and-troubleshooting)
- [Дополнительные ресурсы](#additional-resources)
- [Примечания к проекту](#project-specific-notes)
- [Получение помощи](#getting-help)

## Обзор проекта

EdgeAI for Beginners — это подробный образовательный репозиторий, посвященный разработке периферийного ИИ с использованием малых языковых моделей (МЯМ). Курс охватывает основы периферийного ИИ, развертывание моделей, методы оптимизации и готовые к эксплуатации реализации с использованием Microsoft Foundry Local и различных фреймворков ИИ.

**Ключевые технологии:**
- Python 3.8+ для общих примеров; Python 3.11+ для примеров с Foundry Local SDK
- .NET C# (ИИ/Примеры МО)
- JavaScript/Node.js с Electron (для настольных приложений)
- Microsoft Foundry Local SDK
- Microsoft Windows ML 
- VSCode AI Toolkit
- OpenAI SDK
- Фреймворки ИИ: LangChain, Semantic Kernel, Chainlit
- Оптимизация моделей: Llama.cpp, Microsoft Olive, OpenVINO, Apple MLX

**Тип репозитория:** Образовательный репозиторий с 8 модулями и 10 подробными примерами приложений

**Архитектура:** Многомодульный учебный курс с практическими примерами шаблонов развертывания периферийного ИИ

## Структура репозитория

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

## Необходимые компоненты

### Необходимые инструменты

- **Python 3.11+** — для примеров Foundry Local SDK 2.5.0; у других примеров могут быть свои требования
- **Node.js 16+** — для примера приложения Electron
- **Git** — для контроля версий
- **Microsoft Foundry Local** — для локального запуска моделей ИИ

### Рекомендуемые инструменты

- **Visual Studio Code** — с расширениями Python, Jupyter и Pylance
- **Windows Terminal** — для более удобной работы с командной строкой (пользователям Windows)
- **Docker** — для разработки в контейнерах (необязательно)

### Системные требования

- **ОЗУ**: Минимум 8 ГБ, рекомендуется 16 ГБ и более для сценариев с несколькими моделями
- **Хранилище**: Не менее 10 ГБ свободного места для моделей и зависимостей
- **ОС**: Windows 10/11, macOS 11+ или Linux (Ubuntu 20.04+)
- **Оборудование**: ЦП с поддержкой AVX2; GPU (CUDA, NPU Qualcomm) необязательно, но рекомендуется

### Необходимые знания

- Базовое понимание программирования на Python
- Знакомство с интерфейсами командной строки
- Понимание концепций/ИИ и МО (для разработки примеров)
- Работа с Git и процесс отправки запросов на включение изменений

## Команды настройки

### Настройка репозитория

```bash
# Clone the repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners

# No build step required - this is primarily an educational content repository
```

### Настройка примеров Python (Примеры Module08 и Workshop)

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

### Настройка примеров Node.js (Пример 08 — приложение чата для Windows)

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

### Настройка Foundry Local

Для запуска примеров необходим Foundry Local. Скачайте и установите его из официального репозитория:

**Установка:**
- **Windows**: `winget install Microsoft.FoundryLocal`
- **macOS**: `brew tap microsoft/foundrylocal && brew install foundrylocal`
- **Вручную**: Скачайте со [страницы выпусков](https://github.com/microsoft/Foundry-Local/releases)

**Быстрый старт:**
```bash
# Run a small model in the current Foundry Local catalog
foundry run qwen3-0.6b

# List available models
foundry model list

# Check service status
foundry server status
```

**Примечание**: Foundry Local автоматически выбирает оптимальный вариант модели для вашего оборудования (GPU CUDA, NPU Qualcomm или ЦП).

### Статус GA и рекомендации по API

- Microsoft объявила о выходе Foundry Local в статусе общедоступной версии, но не следует считать, что у каждого SDK или инструмента такой же жизненный цикл. По состоянию на 13.12.2026 последний пакет Python, `foundry-local-sdk` 2.5.0, классифицируется на PyPI как Alpha; предыдущий пакет 1.2.4 также классифицируется как Alpha. Используйте в этих примерах закрепленный пакет 2.5.0, но описывайте его API Python как Alpha, пока в официальных метаданных пакета не будет указан выпуск со статусом GA.
- CLI Foundry Local имеет статус Preview в Microsoft Learn. Последняя версия CLI — `cli-preview-0.14.0`; описывайте инструкции по CLI как Preview, а не как GA.
- В облачных примерах курса используется общедоступный API Microsoft Foundry Models v1, совместимый с OpenAI. Укажите базовый URL `<resource-endpoint>/openai/v1/`; не добавляйте параметр с датой `api-version` . В курсе сейчас не используется `azure-ai-projects`, поэтому не добавляйте его как неиспользуемую зависимость.
- Минимальная версия клиента OpenAI для Python в средах курса — `3.68.0`. Указывайте это минимальное требование согласованно во всех файлах requirements и ячейках установки в ноутбуках.

Официальные источники о статусе:

- [Объявление о выпуске Foundry Local со статусом GA](https://devblogs.microsoft.com/foundry/foundry-local-ga/)
- [Foundry Local Python SDK на PyPI](https://pypi.org/project/foundry-local-sdk/)
- [Справочник CLI Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
- [Жизненный цикл API Microsoft Foundry Models v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [OpenAI Python SDK на PyPI](https://pypi.org/project/openai/)

## Процесс разработки

### Разработка материалов

Этот репозиторий в основном содержит **учебные материалы в формате Markdown**. При внесении изменений:

1. редактируйте файлы `.md` в соответствующих каталогах модулей
2. соблюдайте существующие правила форматирования
3. проверяйте точность и работоспособность примеров кода
4. при необходимости обновляйте соответствующий перевод (или предоставьте это автоматизации)

### Разработка примеров приложений

Для примеров Python из Module08 (примеры 01–07, 09–10):
```bash
cd Module08
python samples/01/chat_quickstart.py "Test message"
```

Для примеров Python из Workshop:
```bash
cd Workshop/samples/session01
python chat_bootstrap.py "Test message"
```

Для примера Electron (пример 08):
```bash
cd Module08/samples/08
npm run dev  # Development with hot reload
```

### Тестирование примеров приложений

У примеров Python нет автоматических тестов, но проверить их можно, запустив приложение:
```bash
# Test basic chat functionality
python samples/01/chat_quickstart.py "Hello"

# Test with specific model
set MODEL=phi-4-mini
python samples/02/openai_sdk_client.py
```

Для примера Electron предусмотрена инфраструктура тестирования:
```bash
cd Module08/samples/08
npm test           # Run unit tests
npm run test:e2e   # Run end-to-end tests
npm run lint       # Check code style
```

## Инструкции по тестированию

### Проверка материалов

В репозитории используются автоматизированные процессы перевода. Переводы не требуют ручного тестирования.

**Ручная проверка изменений в материалах:**
1. Проверьте отображение Markdown в режиме предварительного просмотра `.md` файлов
2. Убедитесь, что все ссылки ведут на действующие адреса
3. Проверьте фрагменты кода, включенные в документацию
4. Убедитесь, что изображения загружаются

### Тестирование примеров приложений

**примеры/Module08/08 (приложение Electron) имеет полноценную систему тестирования:**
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

**Примеры Python следует тестировать вручную:**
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

## Рекомендации по стилю кода

### Материалы в формате Markdown

- Соблюдайте единообразную иерархию заголовков (# для заголовка, ## для основных разделов, ### для подразделов)
- Указывайте язык в блоках кода: ```python, ```bash, ```javascript
- Соблюдайте существующие правила оформления таблиц, списков и выделения
- Следите за удобочитаемостью строк (стремитесь к длине ~80–100 символов, но строго соблюдать это правило не нужно)
- Для внутренних ссылок используйте относительные пути

### Стиль кода Python

- Соблюдайте соглашения PEP 8
- При необходимости используйте аннотации типов
- Добавляйте строки документации для функций и классов
- Используйте осмысленные имена переменных
- Пишите узкоспециализированные и лаконичные функции

### Стиль кода/JavaScript и Node.js

```bash
# Electron sample follows ESLint configuration
cd Module08/samples/08
npm run lint        # Check for style issues
npm run lint:fix    # Auto-fix style issues
npm run format      # Format with Prettier
```

**Основные соглашения:**
- В примере 08 предоставлена конфигурация ESLint
- Для форматирования кода используйте Prettier
- Используйте современный синтаксис ES6+
- Следуйте существующим шаблонам в кодовой базе

## Рекомендации по отправке запросов на включение изменений

### Процесс участия

1. **Создайте форк репозитория** и создайте новую ветку на основе `main`
2. **Внесите изменения** соблюдая рекомендации по стилю кода
3. **Тщательно протестируйте изменения** в соответствии с приведенными выше инструкциями по тестированию
4. **Добавьте понятные сообщения к коммитам** соблюдая формат Conventional Commits
5. **Отправьте изменения в свой форк** и создайте запрос на включение изменений
6. **Ответьте на замечания** сопровождающих в ходе проверки

### Соглашение об именовании веток

- `feature/<module>-<description>` — для новых функций или материалов
- `fix/<module>-<description>` — для исправления ошибок
- `docs/<description>` — для улучшения документации
- `refactor/<description>` — для рефакторинга кода

### Формат сообщений коммитов

Следуйте [соглашению Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(<scope>): <description>

[optional body]

[optional footer]
```

**Примеры:**
```
feat(Module08): add intent-based routing notebook
docs(AGENTS): update Foundry Local setup instructions
fix(samples/08): resolve Electron build issue
```

### Формат заголовка
```
[ModuleXX] Brief description of change
```
или
```
[Module08/samples/XX] Description for sample changes
```

### Правила поведения

Все участники должны соблюдать [Правила поведения в проектах с открытым исходным кодом Microsoft](https://opensource.microsoft.com/codeofconduct/). Ознакомьтесь с файлом [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) перед тем, как вносить изменения.

### Перед отправкой

**При изменении материалов:**
- Просмотрите все измененные файлы Markdown
- Убедитесь, что ссылки и изображения работают
- Проверьте орфографию и грамматику

**При изменении примеров кода (примеры/Module08/08):**
```bash
npm run lint
npm test
```

**При изменении примеров Python:**
- Убедитесь, что пример запускается без ошибок
- Проверьте обработку ошибок
- Проверьте совместимость с Foundry Local

### Процесс проверки

- Изменения в учебных материалах проверяются на точность и ясность
- Примеры кода проверяются на работоспособность
- Переводы обновляются автоматически с помощью GitHub Actions

## Система переводов

**ВАЖНО:** В этом репозитории используется автоматический перевод с помощью GitHub Actions.

- Переводы находятся в каталоге `/translations/` каталог (более чем на 50 языках)
- Автоматически создаются рабочим процессом `co-op-translator.yml` рабочий процесс
- **НЕ редактируйте файлы переводов вручную** — такие изменения будут перезаписаны
- Редактируйте только исходные файлы на английском языке в корневом каталоге и каталогах модулей
- Переводы автоматически создаются при отправке изменений в ветку `main` ветку

## Интеграция с Foundry Local

Для работы большинства примеров из Module08 требуется запущенный Microsoft Foundry Local.

### Установка и настройка

**Установка Foundry Local:**
```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Установка Python SDK:**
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

### Использование SDK (Python)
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

### Проверка Foundry Local
```bash
# Service status and endpoint
foundry server status

# List loaded models (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models

# Note: Port is displayed when running 'foundry server status'
```

### Переменные среды для примеров

В большинстве примеров используются следующие переменные среды:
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

**Примечание**: Foundry Local SDK 2.5.0 по умолчанию выполняет инференс внутри процесса. В примерах, использующих HTTP с совместимостью с OpenAI, необходимо явно запустить дополнительную веб-службу и использовать указанный ею URL. Псевдонимы каталога и доступные варианты зависят от оборудования и могут со временем меняться. Пакет Python классифицируется как Alpha; CLI имеет статус Preview.

## Сборка и развертывание

### Развертывание материалов

Этот репозиторий в основном содержит документацию — для материалов не требуется сборка.

### Сборка примеров приложений

**Приложение Electron (примеры/Module08/08):**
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

**Примеры Python:**
Сборка не требуется — примеры запускаются непосредственно интерпретатором Python.

## Типичные проблемы и их устранение

> **Совет**: Проверьте [проблемы на GitHub](https://github.com/microsoft/edgeai-for-beginners/issues) — возможно, там уже есть известные проблемы и их решения.

### Критические проблемы (Блокирующие)

#### Foundry Local не запущен
**Проблема:** Примеры завершаются с ошибками подключения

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

### Типичные проблемы (Средней степени серьезности)

#### Проблемы с виртуальной средой Python
**Проблема:** Ошибки импорта модулей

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

#### Проблемы со сборкой Electron
**Проблема:** Сбои при выполнении npm install или сборки

**Решение:**
```bash
cd Module08/samples/08
# Clean install
npm run clean
rm -rf node_modules package-lock.json
npm install
```

### Проблемы с рабочими процессами (Незначительные)

#### Конфликты в процессе перевода
**Проблема:** Конфликт между запросом на включение перевода и вашими изменениями

**Решение:**
- Редактируйте только исходные файлы на английском языке
- Поручите переводы автоматическому рабочему процессу
- При возникновении конфликтов влейте `main` в свою ветку после того, как изменения с переводами будут влиты

#### Сбои при загрузке моделей
**Проблема:** Foundry Local не удается загрузить модели

**Решение:**
```bash
# Check internet connectivity
# Clear model cache and retry
foundry cache remove <model-alias>
foundry run <model-alias>

# Check available disk space (models can be 2-16GB)
# Verify firewall settings allow downloads
```

## Дополнительные ресурсы

### Учебные траектории
- **Начальный уровень:** Модули 01–02 (7–9 часов)
- **Средний уровень:** Модули 03–04 (9–11 часов)
- **Продвинутый уровень:** Модули 05–07 (12–15 часов)
- **Экспертный уровень:** Модуль 08 (8–10 часов)
- **Практический семинар:** Материалы семинара (6–8 часов)

### Основные темы модулей
- **Module01:** Основы периферийного ИИ и реальные примеры его применения
- **Module02:** малые языковые модели (МЯМ) семейства моделей и архитектуры
- **Module03:** стратегии локального и облачного развертывания
- **Module04:** Оптимизация моделей с использованием нескольких фреймворков (Llama.cpp, Microsoft Olive, OpenVINO, Qualcomm QNN, Apple MLX)
- **Module05:** SLMOps — эксплуатация в production
- **Module06:** ИИ-агенты и вызов функций
- **Module07:** Реализации для конкретных платформ
- **Module08:** Набор инструментов Foundry Local с 10 подробными примерами

### Внешние зависимости
- [Microsoft Foundry Local](https://github.com/microsoft/Foundry-Local) - Среда выполнения локальных моделей ИИ с API, совместимым с OpenAI
  - [Документация](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
  - [Python SDK 2.5.0](https://github.com/microsoft/Foundry-Local/blob/releases/rel-2.5.0/sdk_v2/python/README.md)
  - [JavaScript SDK](https://github.com/microsoft/Foundry-Local/tree/main/sdk/javascript)
- [Llama.cpp](https://github.com/ggml-org/llama.cpp) - Фреймворк оптимизации
- [Microsoft Olive](https://microsoft.github.io/Olive/) - Набор инструментов для оптимизации моделей
- [OpenVINO](https://docs.openvino.ai/) - Набор инструментов оптимизации Intel

## Примечания к проекту

### Примеры приложений Module08

В репозитории представлены 10 подробных примеров приложений:

1. **01-REST Chat Quickstart** - Базовая интеграция с OpenAI SDK
2. **02-OpenAI SDK Integration** - Расширенные возможности SDK
3. **03-Model Discovery & Benchmarking** - Инструменты сравнения моделей
4. **04-Chainlit RAG Application** - Генерация с дополненной выборкой
5. **05-Multi-Agent Orchestration** - Базовая координация агентов
6. **06-Models-as-Tools Router** - Интеллектуальная маршрутизация моделей
7. **07-Direct API Client** - Низкоуровневая интеграция с API
8. **08-Windows 11 Chat App** - Нативное настольное приложение Electron
9. **09-Advanced Multi-Agent System** - Сложная оркестрация агентов
10. **10-Foundry Tools Framework** - Интеграция с LangChain/и Semantic Kernel

### Примеры приложений Workshop

Workshop включает 6 последовательных занятий с практическими реализациями:

1. **Занятие 01** - Настройка чата с интеграцией Foundry Local
2. **Занятие 02** - Конвейер RAG и оценка с помощью RAGAS
3. **Занятие 03** - Сравнительное тестирование моделей с открытым исходным кодом
4. **Занятие 04** - Сравнение и выбор моделей
5. **Занятие 05** - Системы оркестрации нескольких агентов
6. **Занятие 06** - Маршрутизация моделей и управление конвейерами

Каждый пример демонстрирует различные аспекты разработки периферийного ИИ с Foundry Local.

### Особенности производительности

- Малые языковые модели оптимизированы для развертывания на периферийных устройствах (2–16 ГБ ОЗУ)
- Локальный вывод обеспечивает время отклика 50–500 мс
- Методы квантования позволяют уменьшить размер на 75%, сохранив 85% производительности
- Возможность вести диалог в реальном времени с локальными моделями

### Безопасность и конфиденциальность

- Вся обработка выполняется локально — данные не отправляются в облако
- Подходит для приложений, требующих конфиденциальности (здравоохранение, финансы)
- Соответствует требованиям к суверенитету данных
- Foundry Local работает полностью на локальном оборудовании

## Получение помощи

### Документация

- **Основной README**: [README.md](README.md) - Обзор репозитория и учебные маршруты
- **Учебное руководство**: [STUDY_GUIDE.md](STUDY_GUIDE.md) - Учебные материалы и график
- **Поддержка**: [SUPPORT.md](SUPPORT.md) - Как получить помощь
- **Безопасность**: [SECURITY.md](SECURITY.md) - Сообщение о проблемах безопасности

### Поддержка сообщества

- **Проблемы на GitHub**: [Сообщайте об ошибках и предлагайте новые функции](https://github.com/microsoft/edgeai-for-beginners/issues)
- **Обсуждения на GitHub**: [Задавайте вопросы и делитесь идеями](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **Проблемы Foundry Local**: [Технические проблемы с Foundry Local](https://github.com/microsoft/Foundry-Local/issues)

### Контакты

- **Сопровождающие**: См. [CODEOWNERS](https://github.com/microsoft/edgeai-for-beginners/blob/main/.github/CODEOWNERS)
- **Проблемы безопасности**: Следуйте принципам ответственного раскрытия информации, описанным в [SECURITY.md](SECURITY.md)
- **Поддержка Microsoft**: По вопросам корпоративной поддержки обращайтесь в службу поддержки клиентов Microsoft

### Дополнительные ресурсы

- **Microsoft Learn**: [Учебные маршруты по ИИ и машинному обучению](https://learn.microsoft.com/training/browse/?products=ai-services)
- **Документация Foundry Local**: [Официальная документация](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
- **Примеры сообщества**: См. [Обсуждения на GitHub](https://github.com/microsoft/edgeai-for-beginners/discussions) , чтобы ознакомиться с материалами сообщества

---

**Это учебный репозиторий, посвящённый обучению разработке периферийного ИИ. Основной способ внести вклад — улучшать учебные материалы и добавлять/улучшенные примеры приложений, демонстрирующие концепции периферийного ИИ.**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->