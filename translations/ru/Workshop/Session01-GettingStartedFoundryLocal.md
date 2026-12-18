# Сессия 1: Начало работы с Foundry Local

## Аннотация

Научитесь устанавливать, настраивать и запускать первые модели ИИ с помощью Microsoft Foundry Local. На этом практическом занятии вы шаг за шагом познакомитесь с локальным инференсом: от установки до создания первого чат-приложения с использованием таких моделей, как Phi-4, Qwen и DeepSeek.

**Статус выпуска:** Foundry Local — продукт с общедоступной версией (GA), однако текущий пакет Python SDK
отнесён к категории Alpha на PyPI, а CLI находится в предварительной версии (Preview). На этом практическом занятии
используется текущий пакет SDK для примеров; перед использованием этих интерфейсов в рабочей среде проверьте [статус пакета](https://pypi.org/project/foundry-local-sdk/)
и [жизненный цикл CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
в производственной среде.

## Цели обучения

К концу этой сессии вы сможете:

- **Установить и настроить**: Настроить Foundry Local и правильно проверить установку
- **Освоить работу с CLI**: Использовать CLI Foundry Local для управления моделями и их развёртывания
- **Запустить первую модель**: Успешно развернуть локальную модель ИИ и взаимодействовать с ней
- **Создать чат-приложение**: Создать простое чат-приложение с помощью Python SDK Foundry Local
- **Разобраться в локальном ИИ**: Понять основы локального инференса и управления моделями

## Предварительные требования

### Системные требования

- **Windows**: Windows 11 (версии 22H2 или новее) ИЛИ **macOS**: macOS 11+ (ограниченная поддержка)
- **ОЗУ**: минимум 8 ГБ, рекомендуется 16 ГБ или больше
- **Хранилище**: не менее 10 ГБ свободного места для моделей
- **Python**: установленная версия 3.11 или новее
- **Права администратора**: права администратора для установки

### Среда разработки

- Visual Studio Code с расширением Python (рекомендуется)
- Доступ к командной строке (PowerShell в Windows, Terminal в macOS)
- Git для клонирования репозиториев (необязательно)

## План практического занятия (30 минут)

### Шаг 1: установка Foundry Local (5 минут)

#### Установка в Windows

Установите Foundry Local с помощью диспетчера пакетов Windows:

```powershell
# Install via winget (recommended)
winget install Microsoft.FoundryLocal
```

Альтернативный вариант: скачайте напрямую с сайта [Microsoft Learn](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)

#### Установка в macOS (Ограниченная поддержка)

> [!NOTE]
> Поддержка macOS пока находится на этапе предварительной версии. Актуальную информацию о доступности см. в официальной документации.

Если установка доступна, используйте Homebrew:

```bash
# If Homebrew formula is available
brew update
brew install foundry-local

# Or manual download (check official docs for latest)
curl -L -o foundry-local.tar.gz "https://download.microsoft.com/foundry-local/latest/macos/foundry-local.tar.gz"
tar -xzf foundry-local.tar.gz
sudo ./install.sh
```

**Альтернативный вариант для пользователей macOS:**
- Используйте виртуальную машину с Windows 11 (Parallels/UTM) и выполните действия для Windows
- При наличии такой возможности запустите в контейнере и настройте его `FOUNDRY_LOCAL_ENDPOINT`

### Шаг 2: проверка установки (3 минуты)

После установки перезапустите терминал и убедитесь, что Foundry Local работает:

```powershell
# Check if Foundry Local is installed correctly
foundry --version

# View available commands
foundry --help
```

В ожидаемом выводе должны отображаться сведения о версии и доступные команды.

### Шаг 3: настройка среды Python (5 минут)

Создайте отдельную среду Python для этого практического занятия:

**Windows:**
```powershell
# Create virtual environment
py -m venv .venv

# Activate environment
.\.venv\Scripts\Activate.ps1

# Upgrade pip and install dependencies
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

**macOS/Linux:**
```bash
# Create virtual environment
python3 -m venv .venv

# Activate environment
source .venv/bin/activate

# Upgrade pip and install dependencies
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### Шаг 4: запуск первой модели (7 минут)

Теперь запустим первую модель ИИ локально!

#### Начните с Phi-4 Mini (Рекомендуемая первая модель)

```powershell
# Download and start qwen3-0.6b (small CPU model)
foundry run qwen3-0.6b

# Test the model with a simple prompt
foundry complete qwen3-0.6b "Hello, introduce yourself in one sentence"
```

> [!TIP]
> При первом запуске эта команда скачает модель (при первом запуске) и автоматически запустит службу Foundry Local.

#### Проверьте, что запущено

```powershell
# List available models (shows downloaded models)
foundry model list

# Check service status
foundry server status

# See what models are cached locally
foundry cache list
```

#### Попробуйте другие модели

Когда phi-4-mini заработает, попробуйте другие модели:

```powershell
# Larger model with better capabilities
foundry complete gpt-oss-20b "Explain edge AI in simple terms"

# Fast, efficient model
foundry complete qwen2.5-0.5b "What are the benefits of local AI inference?"
```

### Шаг 5: создание первого чат-приложения (10 минут)

Теперь создадим приложение Python, использующее запущенные нами модели.

#### Создайте скрипт чата

Создайте новый файл с именем `my_first_chat.py` (или используйте предоставленный пример):

```python
#!/usr/bin/env python3
"""
My First Foundry Local Chat Application
Using the Foundry Local SDK 2.5.0 Python API
"""

import os
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

def main():
    # Get model alias from environment or use default
    alias = os.getenv("FOUNDRY_LOCAL_ALIAS", "qwen3-0.6b")

    try:
        # Configure and initialize the SDK singleton with its optional web service.
        config = Configuration(
            app_name="edgeai-for-beginners-workshop",
            web=Configuration.WebService(urls="http://127.0.0.1:0"),
        )
        FoundryLocalManager.initialize(config)
        manager = FoundryLocalManager.instance

        # Resolve, download, and load the requested catalog model.
        model = manager.catalog.get_model(alias)
        if model is None:
            raise ValueError(f"Model {alias!r} was not found in the catalog")
        model.download()
        model.load()
        model_id = model.id

        # Start the optional service before reading its bound endpoint.
        manager.start_web_service()
        endpoint = f"{manager.urls[0].rstrip('/')}/v1"
        client = OpenAI(base_url=endpoint, api_key="none")

        print("🤖 Welcome to your first local AI chat!")
        print(f"🤖 Using model: {alias} -> {model_id}")
        print(f"🌐 Endpoint: {endpoint}")
        print("�💡 Type 'quit' to exit\n")

    except Exception as e:
        print(f"❌ Failed to initialize Foundry Local: {e}")
        print("💡 Make sure Foundry Local is installed: foundry --version")
        return

    while True:
        # Get user input
        user_message = input("You: ").strip()

        if user_message.lower() in ['quit', 'exit', 'bye']:
            print("👋 Goodbye!")
            break

        if not user_message:
            continue

        try:
            # Send message to local AI model
            response = client.chat.completions.create(
                model=model_id,
                messages=[
                    {"role": "system", "content": "You are a helpful AI assistant running locally."},
                    {"role": "user", "content": user_message}
                ],
                max_tokens=200,
                temperature=0.7
            )

            # Display the response
            ai_response = response.choices[0].message.content
            print(f"🤖 AI: {ai_response}\n")

        except Exception as e:
            print(f"❌ Error: {e}")
            print("💡 Check service status: foundry server status\n")

if __name__ == "__main__":
    main()
```

> [!TIP]
> **Связанные примеры**: Дополнительные примеры расширенного использования:
>
> - **Пример на Python**: `Workshop/samples/session01/chat_bootstrap.py` — включает потоковую передачу ответов и обработку ошибок
> - **Записная книжка Jupyter**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` — интерактивная версия с подробными пояснениями

#### Проверьте работу чат-приложения

```powershell
# The SDK initializes Foundry Local and loads the catalog model.
# Just run your chat application
python my_first_chat.py
```

Альтернативный вариант: используйте непосредственно предоставленные примеры

```powershell
# Try the complete sample with streaming support
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
```

Или изучите интерактивную записную книжку
Откройте в VS Code файл/notebooks/session01_chat_bootstrap.ipynb

Попробуйте выполнить эти примеры запросов:

- «Что такое Microsoft Foundry Local?»
- «Перечисли 3 преимущества локального запуска моделей ИИ»
- «Помоги мне разобраться в периферийном ИИ»

## Чего вы достигли

Поздравляем! Вам удалось:

1. ✅ **Установить Foundry Local** и убедиться, что он работает
2. ✅ **Запустить первую модель ИИ** (qwen3-0.6b) локально
3. ✅ **Протестировать разные модели** через командную строку
4. ✅ **Создать чат-приложение** которое подключается к локальному ИИ
5. ✅ **Познакомиться с локальным инференсом ИИ** без зависимости от облачных сервисов

## Что произошло

### Локальный инференс ИИ

- Модели ИИ работают непосредственно на вашем компьютере
- Данные не отправляются в облако
- Ответы генерируются локально с использованием ЦП/ГП
- Конфиденциальность и безопасность обеспечены

### Управление моделями

- `foundry run` скачивает и запускает модели
- **Foundry Local SDK 2.5.0** инициализирует диспетчер, дополнительную веб-службу и модель из каталога
- Модели кэшируются локально для последующего использования
- Можно скачать несколько моделей, но обычно одновременно работает только одна
- Служба автоматически управляет жизненным циклом моделей

### Подходы SDK и CLI

- **Подход с CLI**: Ручное управление моделями с помощью `foundry run <model>`
- **Подход с SDK**: Инициализируйте `FoundryLocalManager` с помощью `Configuration`, затем скачайте/и загрузите модель из каталога
- **Рекомендация**: Для приложений используйте SDK, а для тестирования и изучения — CLI

## Справочник по основным командам

### Основные команды CLI

```powershell
# Installation & Setup
foundry --version              # Check installation
foundry --help                 # View all commands

# Model Management
foundry model list             # List available models
foundry run <model>      # Download and start a model
foundry complete <model> "text"  # One-shot prompt
foundry cache list             # Show downloaded models

# Service Management
foundry server status         # Check if service is running
foundry server start          # Start the service manually
foundry server stop           # Stop the service
```

### Рекомендации по моделям

- **qwen3-0.6b**: Компактная стартовая модель, способная работать на ЦП
- **phi-4-mini**: Более крупная модель общего назначения
- **qwen2.5-0.5b**: Самый быстрый инференс и минимальное использование памяти
- **gpt-oss-20b**: Более качественные ответы, требует больше ресурсов
- **qwen2.5-coder-0.5b**: Оптимизирована для программирования и работы с кодом

## Устранение неполадок

### «Команда Foundry не найдена»

**Решение:**

```powershell
# Restart your terminal after installation
# Or manually add to PATH (Windows)
$env:PATH += ";C:\Program Files\Microsoft\FoundryLocal"
```

### «Не удалось загрузить модель»

**Решение:**

```powershell
# Check available system memory
foundry server status

# Try a smaller model first
foundry run qwen3-0.6b

# Check disk space for model downloads
# Models are stored in: %USERPROFILE%\.foundry\models (Windows)
```

### «Отказано в подключении к localhost»

**Решение:**

```powershell
# Check if service is running
foundry server status

# Start service if needed
foundry server start

# Use the URL and port shown by `foundry server status`.
```

## Дальнейшие шаги

### Что сделать дальше

1. **Поэкспериментируйте** с разными моделями и запросами
2. **Измените** чат-приложение, чтобы попробовать разные модели
3. **Создайте** собственные запросы и проверьте ответы
4. **Перейдите к** сессии 2: созданию приложений RAG

### Продвинутый путь обучения

1. **Сессия 2**: Создание ИИ-решений с RAG (генерация с дополненной выборкой данных)
2. **Сессия 3**: Сравнение различных моделей с открытым исходным кодом
3. **Сессия 4**: Работа с передовыми моделями
4. **Сессия 5**: Создание мультиагентных систем ИИ

## Переменные среды (Необязательно)

Для более расширенного использования можно задать следующие переменные среды:

| Переменная | Назначение | Пример |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | Модель по умолчанию | `qwen3-0.6b` |
| `FOUNDRY_LOCAL_ENDPOINT` | Переопределение URL конечной точки | `http://localhost:<port>/v1` |

Создайте файл `.env` в каталоге проекта:
```
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
```

Замените `<port>` на порт, указанный командой `foundry server status`.

## Дополнительные ресурсы

### Документация

- [Справочник по Foundry Local Python SDK](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/reference/reference-sdk?pivots=programming-language-python)
- [Руководство по установке Foundry Local](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)
- [Каталог моделей](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/models)

### Примеры кода

- **Пример Python для Session01**: `Workshop/samples/session01/chat_bootstrap.py` — полноценное чат-приложение с потоковой передачей
- **Записная книжка Session01**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` — интерактивное руководство
- [Пример 01 модуля 08](../Module08/samples/01/README.md) — краткое руководство по чату REST
- [Пример 02 модуля 08](../Module08/samples/02/README.md) — интеграция с OpenAI SDK
- [Пример 03 модуля 08](../Module08/samples/03/README.md) — поиск моделей и сравнительное тестирование

### Сообщество

- [Обсуждения Foundry Local на GitHub](https://github.com/microsoft/Foundry-Local/discussions)
- [Сообщество Azure AI](https://techcommunity.microsoft.com/category/artificialintelligence)

---

**Длительность сессии**: 30 минут практической работы + 15 минут вопросов и ответов
**Уровень сложности**: Начальный
**Предварительные требования**: Windows 11/macOS 11+, Python 3.11+, права администратора

## Пример сценария практического занятия

### Контекст из реальной практики

**Сценарий**: Корпоративной ИТ-команде необходимо оценить возможность инференса ИИ на устройстве для обработки конфиденциальных отзывов сотрудников без отправки данных во внешние службы.

**Ваша цель**: Продемонстрировать, что локальные модели ИИ способны давать качественные ответы с задержкой менее секунды, обеспечивая при этом полную конфиденциальность данных.

### Тестовые запросы

Используйте эти запросы, чтобы проверить настройку:

```json
[
    "List two benefits of local inference.",
    "Summarize why keeping data on device improves privacy.",
    "Give one trade-off when choosing a small model over a large model."
]
```

### Критерии успеха

- ✅ На все запросы получены ответы менее чем за 2 секунды
- ✅ Данные не покидают локальный компьютер
- ✅ Ответы уместны и полезны
- ✅ Чат-приложение работает без сбоев

Эта проверка подтверждает, что Foundry Local настроен и готов к продвинутым практическим занятиям в сессиях 2–6.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->