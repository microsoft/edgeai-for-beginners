# Сесія 1: Початок роботи з Foundry Local

## Анотація

Навчіться встановлювати, налаштовувати та запускати перші моделі ШІ за допомогою Microsoft Foundry Local. На цьому практичному занятті ви крок за кроком ознайомитеся з локальним виведенням: від встановлення до створення першої програми чату з використанням моделей Phi-4, Qwen і DeepSeek.

**Статус випуску:** Foundry Local — продукт загальної доступності, але поточний пакет Python SDK
класифікується на PyPI як Alpha, а CLI має статус Preview. У цьому практикумі
для прикладів використовується поточний пакет SDK; перевірте [статус пакета](https://pypi.org/project/foundry-local-sdk/)
і [життєвий цикл CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
перш ніж використовувати ці інтерфейси у виробничому середовищі.

## Навчальні цілі

Після завершення цього заняття ви зможете:

- **Встановити й налаштувати**: Налаштувати Foundry Local і належним чином перевірити встановлення
- **Опановувати операції CLI**: Використовувати CLI Foundry Local для керування моделями та їх розгортання
- **Запустити першу модель**: Успішно розгорнути локальну модель ШІ та взаємодіяти з нею
- **Створити програму чату**: Створити просту програму чату за допомогою Python SDK Foundry Local
- **Зрозуміти локальний ШІ**: Засвоїти основи локального виведення та керування моделями

## Попередні вимоги

### Системні вимоги

- **Windows**: Windows 11 (22H2 або новіша версія) АБО **macOS**: macOS 11+ (обмежена підтримка)
- **ОЗП**: Щонайменше 8 ГБ, рекомендовано 16 ГБ або більше
- **Сховище**: Понад 10 ГБ вільного місця для моделей
- **Python**: Встановлена версія 3.11 або новіша
- **Доступ адміністратора**: Для встановлення потрібні права адміністратора

### Середовище розробки

- Visual Studio Code із розширенням Python (рекомендовано)
- Доступ до командного рядка (PowerShell у Windows, Terminal у macOS)
- Git для клонування репозиторіїв (необов’язково)

## План практикуму (30 хвилин)

### Крок 1: Встановлення Foundry Local (5 хвилин)

#### Встановлення у Windows

Встановіть Foundry Local за допомогою менеджера пакетів Windows:

```powershell
# Install via winget (recommended)
winget install Microsoft.FoundryLocal
```

Альтернативний варіант: завантажте безпосередньо з [Microsoft Learn](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)

#### Встановлення у macOS (Обмежена підтримка)

> [!NOTE]
> Підтримка macOS наразі перебуває на етапі попереднього перегляду. Перевірте офіційну документацію, щоб дізнатися про останню інформацію щодо доступності.

Якщо доступно, установіть за допомогою Homebrew:

```bash
# If Homebrew formula is available
brew update
brew install foundry-local

# Or manual download (check official docs for latest)
curl -L -o foundry-local.tar.gz "https://download.microsoft.com/foundry-local/latest/macos/foundry-local.tar.gz"
tar -xzf foundry-local.tar.gz
sudo ./install.sh
```

**Альтернативи для користувачів macOS:**
- Використайте віртуальну машину з Windows 11 (Parallels/UTM) і виконайте кроки для Windows
- За наявності запустіть у контейнері та налаштуйте його `FOUNDRY_LOCAL_ENDPOINT`

### Крок 2: Перевірка встановлення (3 хвилини)

Після встановлення перезапустіть термінал і перевірте, чи працює Foundry Local:

```powershell
# Check if Foundry Local is installed correctly
foundry --version

# View available commands
foundry --help
```

У результаті мають відображатися відомості про версію та доступні команди.

### Крок 3: Налаштування середовища Python (5 хвилин)

Створіть окреме середовище Python для цього практикуму:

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

### Крок 4: Запуск першої моделі (7 хвилин)

Тепер запустімо нашу першу модель ШІ локально!

#### Почніть із Phi-4 Mini (Рекомендована перша модель)

```powershell
# Download and start qwen3-0.6b (small CPU model)
foundry run qwen3-0.6b

# Test the model with a simple prompt
foundry complete qwen3-0.6b "Hello, introduce yourself in one sentence"
```

> [!TIP]
> Ця команда завантажує модель (під час першого запуску) і автоматично запускає службу Foundry Local.

#### Перевірте, що запущено

```powershell
# List available models (shows downloaded models)
foundry model list

# Check service status
foundry server status

# See what models are cached locally
foundry cache list
```

#### Спробуйте інші моделі

Коли phi-4-mini запрацює, спробуйте інші моделі:

```powershell
# Larger model with better capabilities
foundry complete gpt-oss-20b "Explain edge AI in simple terms"

# Fast, efficient model
foundry complete qwen2.5-0.5b "What are the benefits of local AI inference?"
```

### Крок 5: Створення першої програми чату (10 хвилин)

Тепер створімо програму Python, яка використовує щойно запущені моделі.

#### Створіть скрипт чату

Створіть новий файл із назвою `my_first_chat.py` (або скористайтеся наданим прикладом):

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
> **Пов’язані приклади**: Докладніше про розширене використання дивіться тут:
>
> - **Приклад Python**: `Workshop/samples/session01/chat_bootstrap.py` — містить потокові відповіді та обробку помилок
> - **Блокнот Jupyter**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` — інтерактивна версія з докладними поясненнями

#### Перевірте роботу програми чату

```powershell
# The SDK initializes Foundry Local and loads the catalog model.
# Just run your chat application
python my_first_chat.py
```

Альтернатива: безпосередньо скористайтеся наданими прикладами

```powershell
# Try the complete sample with streaming support
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
```

Або ознайомтеся з інтерактивним блокнотом
Відкрийте практикум/notebooks/session01_chat_bootstrap.ipynb у VS Code

Спробуйте такі приклади розмов:

- «Що таке Microsoft Foundry Local?»
- «Назви 3 переваги локального запуску моделей ШІ»
- «Допоможи мені зрозуміти периферійний ШІ»

## Чого ви досягли

Вітаємо! Ви успішно:

1. ✅ **встановили Foundry Local** і перевірили, що він працює
2. ✅ **запустили першу модель ШІ** (qwen3-0.6b) локально
3. ✅ **перевірили різні моделі** через командний рядок
4. ✅ **створили програму чату** яка підключається до локального ШІ
5. ✅ **ознайомилися з локальним виведенням ШІ** без залежності від хмарних сервісів

## Що відбулося

### Локальне виведення ШІ

- Ваші моделі ШІ працюють повністю на вашому комп’ютері
- Дані не надсилаються в хмару
- Відповіді генеруються локально за допомогою вашого процесора/графічного процесора
- Конфіденційність і безпека зберігаються

### Керування моделями

- `foundry run` завантажує моделі та запускає їх
- **Foundry Local SDK 2.5.0** ініціалізує менеджер, необов’язкову вебслужбу та модель із каталогу
- Моделі кешуються локально для подальшого використання
- Можна завантажити кілька моделей, але зазвичай одночасно працює лише одна
- Служба автоматично керує життєвим циклом моделей

### Підходи SDK і CLI

- **Підхід CLI**: Ручне керування моделями за допомогою `foundry run <model>`
- **Підхід SDK**: Ініціалізуйте `FoundryLocalManager` за допомогою `Configuration`, а потім завантажте/модель із каталогу
- **Рекомендація**: Для програм використовуйте SDK, а для тестування та дослідження — CLI

## Довідник поширених команд

### Основні команди CLI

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

### Рекомендації щодо моделей

- **qwen3-0.6b**: Невелика стартова модель, що працює на процесорі
- **phi-4-mini**: Більша модель загального призначення
- **qwen2.5-0.5b**: Найшвидше виведення, мінімальне використання пам’яті
- **gpt-oss-20b**: Якісніші відповіді, потребує більше ресурсів
- **qwen2.5-coder-0.5b**: Оптимізована для програмування та роботи з кодом

## Усунення несправностей

### «Команду Foundry не знайдено»

**Рішення:**

```powershell
# Restart your terminal after installation
# Or manually add to PATH (Windows)
$env:PATH += ";C:\Program Files\Microsoft\FoundryLocal"
```

### «Не вдалося завантажити модель»

**Рішення:**

```powershell
# Check available system memory
foundry server status

# Try a smaller model first
foundry run qwen3-0.6b

# Check disk space for model downloads
# Models are stored in: %USERPROFILE%\.foundry\models (Windows)
```

### «Відмовлено в підключенні до localhost»

**Рішення:**

```powershell
# Check if service is running
foundry server status

# Start service if needed
foundry server start

# Use the URL and port shown by `foundry server status`.
```

## Наступні кроки

### Найближчі наступні кроки

1. **Експериментуйте** з різними моделями та запитами
2. **Змініть** програму чату, щоб спробувати різні моделі
3. **Створіть** власні запити та перевірте відповіді
4. **Перейдіть до** сесії 2: створення програм RAG

### Поглиблений навчальний шлях

1. **Сесія 2**: Створення рішень ШІ з RAG (генерація з доповненням пошуком)
2. **Сесія 3**: Порівняння різних моделей із відкритим кодом
3. **Сесія 4**: Робота з передовими моделями
4. **Сесія 5**: Створення мультиагентних систем ШІ

## Змінні середовища (Необов’язково)

Для розширеного використання можна задати такі змінні середовища:

| Змінна | Призначення | Приклад |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | Модель за замовчуванням | `qwen3-0.6b` |
| `FOUNDRY_LOCAL_ENDPOINT` | Перевизначення URL-адреси кінцевої точки | `http://localhost:<port>/v1` |

Створіть файл `.env` у каталозі проєкту:
```
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
```

Замініть `<port>` портом, який відображає `foundry server status`.

## Додаткові ресурси

### Документація

- [Довідник Foundry Local Python SDK](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/reference/reference-sdk?pivots=programming-language-python)
- [Посібник зі встановлення Foundry Local](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)
- [Каталог моделей](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/models)

### Приклади коду

- **Приклад Python для Session01**: `Workshop/samples/session01/chat_bootstrap.py` — повна програма чату з потоковою передачею
- **Блокнот Session01**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` — інтерактивний посібник
- [Приклад Module08 Sample 01](../Module08/samples/01/README.md) — короткий посібник із REST-чату
- [Приклад Module08 Sample 02](../Module08/samples/02/README.md) — інтеграція з OpenAI SDK
- [Приклад Module08 Sample 03](../Module08/samples/03/README.md) — пошук моделей і тестування продуктивності

### Спільнота

- [Обговорення Foundry Local на GitHub](https://github.com/microsoft/Foundry-Local/discussions)
- [Спільнота Azure AI](https://techcommunity.microsoft.com/category/artificialintelligence)

---

**Тривалість сесії**: 30 хвилин практики + 15 хвилин запитань і відповідей
**Рівень складності**: Початковий
**Попередні вимоги**: Windows 11/macOS 11+, Python 3.11+, доступ адміністратора

## Приклад сценарію практикуму

### Контекст із реального світу

**Сценарій**: Команді корпоративних ІТ-фахівців потрібно оцінити локальне виведення ШІ на пристрої для обробки конфіденційних відгуків працівників без надсилання даних зовнішнім службам.

**Ваша мета**: Продемонструвати, що локальні моделі ШІ можуть надавати якісні відповіді із затримкою менш як секунду, забезпечуючи повну конфіденційність даних.

### Тестові запити

Використайте ці запити, щоб перевірити налаштування:

```json
[
    "List two benefits of local inference.",
    "Summarize why keeping data on device improves privacy.",
    "Give one trade-off when choosing a small model over a large model."
]
```

### Критерії успіху

- ✅ На всі запити отримано відповіді менш ніж за 2 секунди
- ✅ Жодні дані не залишають ваш локальний комп’ютер
- ✅ Відповіді доречні та корисні
- ✅ Програма чату працює без збоїв

Ця перевірка підтверджує, що ваше налаштування Foundry Local готове до поглиблених практикумів у сесіях 2–6.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->