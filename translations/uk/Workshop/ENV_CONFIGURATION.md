# Посібник із налаштування середовища

## Огляд

У прикладах Workshop для налаштування використовуються змінні середовища, зібрані у `.env` файлі в корені репозиторію. Це дає змогу легко змінювати налаштування, не редагуючи код.

## Швидкий старт

### 1. Перевірте попередні вимоги

```bash
# Check Foundry Local is installed
foundry --version

# Check service is running
foundry server status

# Load a model
foundry run qwen3-0.6b
```

### 2. Налаштуйте середовище

Файл `.env` уже налаштовано з доцільними значеннями за замовчуванням. Більшості користувачів нічого змінювати не потрібно.

**Необов’язково**: Перегляньте та змініть налаштування:
```bash
# Edit .env file
notepad .env  # Windows
nano .env     # macOS/Linux
```

### 3. Застосуйте конфігурацію

**Для скриптів Python:**
```bash
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
# Environment variables automatically loaded
```

**Для ноутбуків:**
```python
# Restart kernel after .env changes
# Variables are loaded when cells execute
```

## Довідник змінних середовища

### Основна конфігурація

| Змінна | За замовчуванням | Опис |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | `qwen3-0.6b` | Модель за замовчуванням для прикладів |
| `FOUNDRY_LOCAL_ENDPOINT` | (порожнє значення) | Підключення до наявної служби, сумісної з OpenAI |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | Необов’язкова URL-адреса для прив’язування локальної вебслужби SDK |
| `PYTHONPATH` | Шляхи Workshop | Шлях пошуку модулів Python |

**Коли задавати FOUNDRY_LOCAL_ENDPOINT:**
- Віддалений екземпляр Foundry Local
- Для хостів, відмінних від loopback, використовуйте HTTPS; HTTP дозволено лише для localhost або IP-адреси loopback.

**Приклад:**
```bash
# Local custom bind port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Remote instance
FOUNDRY_LOCAL_ENDPOINT=https://192.168.1.50:<port>/v1
```

### Змінні для окремих сеансів

#### Сеанс 02: конвеєр RAG
| Змінна | За замовчуванням | Призначення |
|----------|---------|---------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | Модель векторизації |
| `RAG_QUESTION` | Попередньо налаштовано | Тестове запитання |

#### Сеанс 03: порівняльне тестування
| Змінна | За замовчуванням | Призначення |
|----------|---------|---------|
| `BENCH_MODELS` | `qwen3-0.6b,qwen2.5-0.5b` | Моделі для порівняльного тестування |
| `BENCH_ROUNDS` | `3` | Кількість ітерацій для кожної моделі |
| `BENCH_PROMPT` | Попередньо налаштовано | Тестовий запит |
| `BENCH_STREAM` | `0` | Вимірювання затримки до першого токена |

#### Сеанс 04: порівняння моделей
| Змінна | За замовчуванням | Призначення |
|----------|---------|---------|
| `SLM_ALIAS` | `qwen3-0.6b` | Мала мовна модель |
| `LLM_ALIAS` | `qwen2.5-7b` | Велика мовна модель |
| `COMPARE_PROMPT` | Попередньо налаштовано | Запит для порівняння |
| `COMPARE_RETRIES` | `2` | Кількість повторних спроб |

#### Сеанс 05: оркестрація кількох агентів
| Змінна | За замовчуванням | Призначення |
|----------|---------|---------|
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | Модель агента-дослідника |
| `AGENT_MODEL_EDITOR` | `qwen3-0.6b` | Модель агента-редактора |
| `AGENT_QUESTION` | Попередньо налаштовано | Тестове запитання |

### Налаштування надійності

| Змінна | За замовчуванням | Призначення |
|----------|---------|---------|
| `SHOW_USAGE` | `1` | Друкувати використання токенів |
| `RETRY_ON_FAIL` | `1` | Увімкнути логіку повторних спроб |
| `RETRY_BACKOFF` | `1.0` | Затримка перед повторною спробою (секунд) |

## Типові конфігурації

### Налаштування для розробки (Швидкі ітерації)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen3-0.6b
BENCH_MODELS=qwen3-0.6b
SHOW_USAGE=1
```

### Налаштування для продуктивного середовища (Пріоритет якості)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen2.5-7b
AGENT_MODEL_PRIMARY=phi-4-mini
AGENT_MODEL_EDITOR=qwen2.5-7b
SHOW_USAGE=0
```

### Налаштування для порівняльного тестування
```bash
BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b,qwen2.5-7b
BENCH_ROUNDS=5
BENCH_STREAM=1
```

### Спеціалізація кількох агентів
```bash
AGENT_MODEL_PRIMARY=qwen3-0.6b        # Small default model
AGENT_MODEL_EDITOR=qwen2.5-7b         # Quality for editing
```

### Віддалена розробка
```bash
FOUNDRY_LOCAL_ENDPOINT=https://dev-server.local:<port>/v1
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
```

## Рекомендовані моделі

### За сценарієм використання

**Загального призначення:**
- `phi-4-mini` - Збалансоване поєднання якості та швидкості

**Швидкі відповіді:**
- `qwen2.5-0.5b` - Дуже швидка, добре підходить для класифікації
- `phi-4-mini` - Швидка, з гарною якістю

**Висока якість:**
- `qwen2.5-7b` - Найкраща якість, але більше споживання ресурсів
- `phi-4-mini` - Гарна якість, менше ресурсів

**Генерація коду:**
- `qwen2.5-coder-0.5b` - Спеціалізована для коду
- `phi-4-mini` - Кодування загального призначення

### За доступними ресурсами

**Мало ресурсів (< 8 ГБ RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-0.5b
SLM_ALIAS=qwen2.5-0.5b
LLM_ALIAS=phi-4-mini
```

**Середній обсяг ресурсів (8–16 ГБ RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=phi-4-mini
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-7b
```

**Багато ресурсів (16 ГБ RAM або більше):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-7b
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-14b
```

## Розширене налаштування

### Користувацькі кінцеві точки

```bash
# Connect to an existing service
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>

# Remote staging service
FOUNDRY_LOCAL_ENDPOINT=https://staging.internal:<port>/v1

# Remote production service
FOUNDRY_LOCAL_ENDPOINT=https://prod.internal:<port>/v1

# To change the local SDK service's listening address instead:
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>
```

### Температура та семплювання (Перевизначення в коді)

```python
# In your scripts/notebooks
os.environ['TEMPERATURE'] = '0.7'
os.environ['TOP_P'] = '0.9'
```

### Гібридне налаштування Azure OpenAI

```bash
# Use local for development
FOUNDRY_LOCAL_ALIAS=phi-4-mini

# Configure Azure for production fallback
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
AZURE_OPENAI_API_KEY=your-key-here
```

У прикладах із хмарою Azure використовується загальнодоступний API Foundry Models v1 за адресою
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; датоване `api-version` налаштування не потрібне.
Див. [життєвий цикл API v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

## Усунення несправностей

### Змінні середовища не завантажено

**Ознаки:**
- Скрипти використовують неправильні моделі
- Помилки підключення
- Змінні не розпізнаються

**Рішення:**
```bash
# 1. Verify .env exists in repository root
ls -la .env  # macOS/Linux
dir .env     # Windows

# 2. Check file is not .env.txt (Windows)
# Ensure no hidden extension

# 3. For notebooks: Restart kernel
# Kernel > Restart

# 4. For scripts: Check working directory
pwd  # Should be in Workshop or repository root
```

### Проблеми з підключенням до служби

**Ознаки:**
- Помилки «З’єднання відхилено»
- «Служба недоступна»
- Помилки часу очікування

**Рішення:**
```bash
# 1. Check service status
foundry server status

# 2. Start if not running
foundry server start

# 3. Verify endpoint
# Check port in status output
foundry server status | grep "Port"

# 4. Update .env if needed
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>
```

### Модель не знайдено

**Ознаки:**
- Помилки «Модель не знайдено»
- «Псевдонім не розпізнано»

**Рішення:**
```bash
# 1. List available models
foundry model list

# 2. Load required model
foundry run phi-4-mini

# 3. Update .env with available model
FOUNDRY_LOCAL_ALIAS=<available-model>
```

### Помилки імпорту

**Ознаки:**
- Помилки «Модуль не знайдено»

**Рішення:**

```bash
# 1. Activate virtual environment
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# 2. Install dependencies
pip install -r requirements.txt
```

## Тестування конфігурації

### Перевірка завантаження середовища

```python
# test_env.py
import os
from dotenv import load_dotenv

load_dotenv()

print("Core Configuration:")
print(f"  FOUNDRY_LOCAL_ALIAS: {os.getenv('FOUNDRY_LOCAL_ALIAS')}")
print(f"  FOUNDRY_LOCAL_ENDPOINT: {os.getenv('FOUNDRY_LOCAL_ENDPOINT') or 'auto'}")

print("\nSession 04:")
print(f"  SLM_ALIAS: {os.getenv('SLM_ALIAS')}")
print(f"  LLM_ALIAS: {os.getenv('LLM_ALIAS')}")

print("\nSession 05:")
print(f"  AGENT_MODEL_PRIMARY: {os.getenv('AGENT_MODEL_PRIMARY')}")
print(f"  AGENT_MODEL_EDITOR: {os.getenv('AGENT_MODEL_EDITOR')}")
```

### Перевірка підключення до Foundry Local

```python
# test_connection.py
import os
from foundry_local_sdk import Configuration, FoundryLocalManager

alias = os.getenv('FOUNDRY_LOCAL_ALIAS', 'qwen3-0.6b')
endpoint = os.getenv('FOUNDRY_LOCAL_BIND_URL', 'http://127.0.0.1:0').rstrip('/')
if endpoint.endswith('/v1'):
    endpoint = endpoint[:-3]

try:
    config = Configuration(
        app_name="edgeai-for-beginners-workshop",
        web=Configuration.WebService(urls=endpoint),
    )
    FoundryLocalManager.initialize(config)
    manager = FoundryLocalManager.instance
    model = manager.catalog.get_model(alias)
    if model is None:
        raise ValueError(f"Model {alias!r} was not found in the catalog")
    model.download()
    model.load()
    manager.start_web_service()
    print(f"✓ Connected to {manager.urls[0]}/v1")
    print(f"✓ Model: {model.id}")
except Exception as e:
    print(f"✗ Connection failed: {e}")
```

## Рекомендації з безпеки

### 1. Ніколи не додавайте секрети до системи контролю версій

```bash
# .gitignore should include:
.env
.env.local
*.key
```

### 2. Використовуйте окремі файли .env

```bash
.env              # Default configuration
.env.local        # Local overrides (gitignored)
.env.production   # Production config (secure storage)
```

### 3. Регулярно змінюйте ключі API

```bash
# For Azure OpenAI or other cloud services
# Regularly rotate keys and update .env
```

### 4. Використовуйте конфігурацію для конкретного середовища

```bash
# Connect to an existing development service
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1

# Or bind the local SDK web service to a custom port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Production (use secrets management)
FOUNDRY_LOCAL_ENDPOINT=${PROD_FOUNDRY_ENDPOINT}
```

## Документація SDK

- **Основний репозиторій**: https://github.com/microsoft/Foundry-Local
- **SDK Python**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Документація API**: Перевірте репозиторій SDK, щоб отримати найновішу інформацію

## Додаткові ресурси

- `QUICK_START.md` - Посібник із початку роботи
- `Workshop/samples/*/README.md` - Посібники для окремих прикладів

---

**Останнє оновлення**: 2025-01-08  
**Версія**: 2.0  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->