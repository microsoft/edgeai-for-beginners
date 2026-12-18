# Сесия 1: Първи стъпки с Foundry Local

## Общ преглед

Научете как да инсталирате, конфигурирате и стартирате първите си модели с изкуствен интелект с помощта на Microsoft Foundry Local. Тази практическа сесия представя стъпка по стъпка локалното изпълнение на модели — от инсталирането до създаването на първото ви приложение за чат с модели като Phi-4, Qwen и DeepSeek.

**Статус на изданието:** Foundry Local е продукт с обща наличност (GA), но текущият Python SDK
пакет е класифициран като Alpha в PyPI, а CLI е във версия Preview. В този уъркшоп
се използва текущият SDK пакет за примерите; проверете [състоянието на пакета](https://pypi.org/project/foundry-local-sdk/)
и [жизнения цикъл на CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
преди да използвате тези интерфейси в производствена среда.

## Цели на обучението

До края на тази сесия ще можете да:

- **Инсталиране и конфигуриране**: Настроите Foundry Local с подходяща проверка на инсталацията
- **Овладяване на CLI операциите**: Използвате CLI на Foundry Local за управление и внедряване на модели
- **Стартиране на първия ви модел**: Успешно внедрите и взаимодействате с локален модел с изкуствен интелект
- **Създаване на приложение за чат**: Създадете базово приложение за чат с Python SDK на Foundry Local
- **Запознаване с локалния изкуствен интелект**: Разберете основите на локалното изпълнение и управлението на модели

## Предварителни изисквания

### Системни изисквания

- **Windows**: Windows 11 (22H2 или по-нова версия) ИЛИ **macOS**: macOS 11+ (ограничена поддръжка)
- **Оперативна памет**: Минимум 8 GB, препоръчват се 16 GB или повече
- **Дисково пространство**: Над 10 GB свободно място за моделите
- **Python**: Инсталирана версия 3.11 или по-нова
- **Администраторски достъп**: Администраторски права за инсталиране

### Среда за разработка

- Visual Studio Code с разширението за Python (препоръчва се)
- Достъп до командния ред (PowerShell в Windows, Terminal в macOS)
- Git за клониране на хранилища (незадължително)

## Програма на уъркшопа (30 минути)

### Стъпка 1: Инсталиране на Foundry Local (5 минути)

#### Инсталиране в Windows

Инсталирайте Foundry Local с помощта на мениджъра на пакети за Windows:

```powershell
# Install via winget (recommended)
winget install Microsoft.FoundryLocal
```

Алтернативно: изтеглете директно от [Microsoft Learn](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)

#### Инсталиране в macOS (Ограничена поддръжка)

> [!NOTE]
> Поддръжката на macOS в момента е във версия Preview. Проверете официалната документация за най-актуална информация относно наличността.

Ако е налично, инсталирайте чрез Homebrew:

```bash
# If Homebrew formula is available
brew update
brew install foundry-local

# Or manual download (check official docs for latest)
curl -L -o foundry-local.tar.gz "https://download.microsoft.com/foundry-local/latest/macos/foundry-local.tar.gz"
tar -xzf foundry-local.tar.gz
sudo ./install.sh
```

**Алтернатива за потребители на macOS:**
- Използвайте виртуална машина с Windows 11 (Parallels/UTM) и следвайте стъпките за Windows
- Стартирайте чрез контейнер, ако е наличен, и го конфигурирайте `FOUNDRY_LOCAL_ENDPOINT`

### Стъпка 2: Проверка на инсталацията (3 минути)

След инсталирането рестартирайте терминала и проверете дали Foundry Local работи:

```powershell
# Check if Foundry Local is installed correctly
foundry --version

# View available commands
foundry --help
```

Очакваният резултат трябва да показва информация за версията и наличните команди.

### Стъпка 3: Настройване на среда за Python (5 минути)

Създайте отделна среда за Python за този уъркшоп:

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

### Стъпка 4: Стартиране на първия ви модел (7 минути)

Сега нека стартираме първия си модел с изкуствен интелект локално!

#### Започнете с Phi-4 Mini (Препоръчителен първи модел)

```powershell
# Download and start qwen3-0.6b (small CPU model)
foundry run qwen3-0.6b

# Test the model with a simple prompt
foundry complete qwen3-0.6b "Hello, introduce yourself in one sentence"
```

> [!TIP]
> Тази команда изтегля модела (при първото стартиране) и автоматично стартира услугата Foundry Local.

#### Проверка на изпълняваните процеси

```powershell
# List available models (shows downloaded models)
foundry model list

# Check service status
foundry server status

# See what models are cached locally
foundry cache list
```

#### Изпробване на различни модели

След като phi-4-mini заработи, изпробвайте и други модели:

```powershell
# Larger model with better capabilities
foundry complete gpt-oss-20b "Explain edge AI in simple terms"

# Fast, efficient model
foundry complete qwen2.5-0.5b "What are the benefits of local AI inference?"
```

### Стъпка 5: Създаване на първото ви приложение за чат (10 минути)

Сега нека създадем приложение на Python, което използва моделите, които току-що стартирахме.

#### Създаване на скрипта за чат

Създайте нов файл с име `my_first_chat.py` (или използвайте предоставения пример):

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
> **Свързани примери**: За по-напреднало използване вижте:
>
> - **Пример на Python**: `Workshop/samples/session01/chat_bootstrap.py` - Включва поточни отговори и обработка на грешки
> - **Бележник на Jupyter**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - Интерактивна версия с подробни обяснения

#### Тестване на приложението за чат

```powershell
# The SDK initializes Foundry Local and loads the catalog model.
# Just run your chat application
python my_first_chat.py
```

Алтернативно: използвайте директно предоставените примери

```powershell
# Try the complete sample with streaming support
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
```

Или разгледайте интерактивния бележник
Отворете уъркшопа/notebooks/session01_chat_bootstrap.ipynb във VS Code

Изпробвайте тези примерни разговори:

- „Какво представлява Microsoft Foundry Local?“
- „Избройте 3 предимства на локалното изпълнение на модели с изкуствен интелект“
- „Помогнете ми да разбера периферния изкуствен интелект“

## Какво постигнахте

Поздравления! Успешно:

1. ✅ **инсталирахте Foundry Local** и проверихте, че работи
2. ✅ **стартирахте първия си модел с изкуствен интелект** (qwen3-0.6b) локално
3. ✅ **изпробвахте различни модели** чрез командния ред
4. ✅ **създадохте приложение за чат** което се свързва с локалния ви изкуствен интелект
5. ✅ **изпробвахте локално изпълнение на модел с изкуствен интелект** без зависимости от облачни услуги

## Какво се случи

### Локално изпълнение на модели с изкуствен интелект

- Моделите с изкуствен интелект се изпълняват изцяло на компютъра ви
- Данните не се изпращат в облака
- Отговорите се генерират локално с помощта на процесора ви/графичния процесор
- Поверителността и сигурността се запазват

### Управление на модели

- `foundry run` изтегля и стартира модели
- **Foundry Local SDK 2.5.0** инициализира мениджъра, незадължителната уеб услуга и модела от каталога
- Моделите се кешират локално за бъдеща употреба
- Могат да бъдат изтеглени няколко модела, но обикновено се изпълнява само един наведнъж
- Услугата автоматично управлява жизнения цикъл на моделите

### Подходи със SDK и CLI

- **Подход с CLI**: Ръчно управление на модели с `foundry run <model>`
- **Подход със SDK**: Инициализирайте `FoundryLocalManager` чрез `Configuration`, след което изтеглете/и заредете модел от каталога
- **Препоръка**: Използвайте SDK за приложения, а CLI — за тестване и проучване

## Справочник за често използвани команди

### Основни команди на CLI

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

### Препоръчителни модели

- **qwen3-0.6b**: Малък начален модел, който може да се изпълнява на процесор
- **phi-4-mini**: По-голям модел с общо предназначение
- **qwen2.5-0.5b**: Най-бързо изпълнение, минимално използване на памет
- **gpt-oss-20b**: По-качествени отговори, изисква повече ресурси
- **qwen2.5-coder-0.5b**: Оптимизиран за програмиране и задачи с код

## Отстраняване на неизправности

### „Командата Foundry не е намерена“

**Решение:**

```powershell
# Restart your terminal after installation
# Or manually add to PATH (Windows)
$env:PATH += ";C:\Program Files\Microsoft\FoundryLocal"
```

### „Неуспешно зареждане на модела“

**Решение:**

```powershell
# Check available system memory
foundry server status

# Try a smaller model first
foundry run qwen3-0.6b

# Check disk space for model downloads
# Models are stored in: %USERPROFILE%\.foundry\models (Windows)
```

### „Връзката към localhost е отказана“

**Решение:**

```powershell
# Check if service is running
foundry server status

# Start service if needed
foundry server start

# Use the URL and port shown by `foundry server status`.
```

## Следващи стъпки

### Незабавни следващи действия

1. **Експериментирайте** с различни модели и подкани
2. **Променете** приложението си за чат, за да изпробвате различни модели
3. **Създайте** собствени подкани и тествайте отговорите
4. **Разгледайте** Сесия 2: Създаване на RAG приложения

### Път за напреднало обучение

1. **Сесия 2**: Създавайте решения с изкуствен интелект с RAG (генериране с допълнено извличане)
2. **Сесия 3**: Сравнете различни модели с отворен код
3. **Сесия 4**: Работете с най-новите модели
4. **Сесия 5**: Създавайте многоагентни системи с изкуствен интелект

## Променливи на средата (Незадължително)

За по-напреднало използване можете да зададете следните променливи на средата:

| Променлива | Предназначение | Пример |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | Модел по подразбиране | `qwen3-0.6b` |
| `FOUNDRY_LOCAL_ENDPOINT` | Замяна на URL адреса на крайната точка | `http://localhost:<port>/v1` |

Създайте файл `.env` в директорията на проекта си:
```
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
```

Заменете `<port>` с порта, показан от `foundry server status`.

## Допълнителни ресурси

### Документация

- [Справочник за Foundry Local Python SDK](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/reference/reference-sdk?pivots=programming-language-python)
- [Ръководство за инсталиране на Foundry Local](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)
- [Каталог на модели](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/models)

### Примерен код

- **Пример на Python за Session01**: `Workshop/samples/session01/chat_bootstrap.py` - Пълно приложение за чат с поточно предаване
- **Бележник за Session01**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - Интерактивен урок
- [Пример 01 от Module08](../Module08/samples/01/README.md) - Кратко ръководство за чат чрез REST
- [Пример 02 от Module08](../Module08/samples/02/README.md) - Интеграция със OpenAI SDK
- [Пример 03 от Module08](../Module08/samples/03/README.md) - Откриване и сравнително тестване на модели

### Общност

- [Обсъждания в GitHub за Foundry Local](https://github.com/microsoft/Foundry-Local/discussions)
- [Общност на Azure AI](https://techcommunity.microsoft.com/category/artificialintelligence)

---

**Продължителност на сесията**: 30 минути практическа работа + 15 минути въпроси и отговори
**Ниво на трудност**: Начинаещи
**Предварителни изисквания**: Windows 11/macOS 11+, Python 3.11+, администраторски достъп

## Примерен сценарий за уъркшопа

### Контекст от реалния свят

**Сценарий**: Екип по ИТ в предприятие трябва да оцени изпълнението на модели с изкуствен интелект на устройството за обработка на поверителни отзиви от служители, без да изпраща данни към външни услуги.

**Вашата цел**: Покажете, че локалните модели с изкуствен интелект могат да предоставят качествени отговори със закъснение под една секунда, като същевременно запазват пълната поверителност на данните.

### Тестови подкани

Използвайте тези подкани, за да проверите настройката си:

```json
[
    "List two benefits of local inference.",
    "Summarize why keeping data on device improves privacy.",
    "Give one trade-off when choosing a small model over a large model."
]
```

### Критерии за успех

- ✅ Всички подкани получават отговори за по-малко от 2 секунди
- ✅ Никакви данни не напускат локалния ви компютър
- ✅ Отговорите са уместни и полезни
- ✅ Приложението ви за чат работи безпроблемно

Тази проверка гарантира, че настройката ви на Foundry Local е готова за напредналите уъркшопи в сесии 2–6.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->