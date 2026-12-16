# Ръководство за конфигуриране на средата

## Общ преглед

Примерите от Workshop използват променливи на средата за конфигуриране, централизирани във `.env` файла в основната директория на хранилището. Това позволява лесно персонализиране, без да се променя кодът.

## Бърз старт

### 1. Проверете предварителните условия

```bash
# Check Foundry Local is installed
foundry --version

# Check service is running
foundry server status

# Load a model
foundry run qwen3-0.6b
```

### 2. Конфигурирайте средата

Файлът `.env` вече е конфигуриран с подходящи стойности по подразбиране. Повечето потребители няма да трябва да променят нищо.

**По избор**: Прегледайте и персонализирайте настройките:
```bash
# Edit .env file
notepad .env  # Windows
nano .env     # macOS/Linux
```

### 3. Приложете конфигурацията

**За скриптове на Python:**
```bash
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
# Environment variables automatically loaded
```

**За бележници:**
```python
# Restart kernel after .env changes
# Variables are loaded when cells execute
```

## Справочник за променливите на средата

### Основна конфигурация

| Променлива | По подразбиране | Описание |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | `qwen3-0.6b` | Модел по подразбиране за примерите |
| `FOUNDRY_LOCAL_ENDPOINT` | (празно) | Свързване към съществуваща услуга, съвместима с OpenAI |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | Незадължителен URL адрес за привързване на уеб услуга от локалния SDK |
| `PYTHONPATH` | Пътища към Workshop | Път за търсене на модули на Python |

**Кога да зададете FOUNDRY_LOCAL_ENDPOINT:**
- отдалечен екземпляр на Foundry Local
- Използвайте HTTPS за хостове, различни от loopback; HTTP се приема само за localhost или IP адрес от loopback диапазона.

**Пример:**
```bash
# Local custom bind port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Remote instance
FOUNDRY_LOCAL_ENDPOINT=https://192.168.1.50:<port>/v1
```

### Променливи за отделните сесии

#### Сесия 02: RAG конвейер
| Променлива | По подразбиране | Предназначение |
|----------|---------|---------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | Модел за вграждания |
| `RAG_QUESTION` | Предварително конфигурирано | Тестов въпрос |

#### Сесия 03: Сравнителен анализ
| Променлива | По подразбиране | Предназначение |
|----------|---------|---------|
| `BENCH_MODELS` | `qwen3-0.6b,qwen2.5-0.5b` | Модели за сравнителен анализ |
| `BENCH_ROUNDS` | `3` | Итерации за всеки модел |
| `BENCH_PROMPT` | Предварително конфигурирано | Тестова подкана |
| `BENCH_STREAM` | `0` | Измерване на латентността до първия токен |

#### Сесия 04: Сравнение на модели
| Променлива | По подразбиране | Предназначение |
|----------|---------|---------|
| `SLM_ALIAS` | `qwen3-0.6b` | Малък езиков модел |
| `LLM_ALIAS` | `qwen2.5-7b` | Голям езиков модел |
| `COMPARE_PROMPT` | Предварително конфигурирано | Подкана за сравнение |
| `COMPARE_RETRIES` | `2` | Опити за повторение |

#### Сесия 05: Оркестриране на множество агенти
| Променлива | По подразбиране | Предназначение |
|----------|---------|---------|
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | Модел за агента изследовател |
| `AGENT_MODEL_EDITOR` | `qwen3-0.6b` | Модел за агента редактор |
| `AGENT_QUESTION` | Предварително конфигурирано | Тестов въпрос |

### Конфигурация за надеждност

| Променлива | По подразбиране | Предназначение |
|----------|---------|---------|
| `SHOW_USAGE` | `1` | Отпечатване на използването на токени |
| `RETRY_ON_FAIL` | `1` | Активиране на логиката за повторни опити |
| `RETRY_BACKOFF` | `1.0` | Забавяне между повторните опити (секунди) |

## Често срещани конфигурации

### Настройка за разработка (Бърза итерация)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen3-0.6b
BENCH_MODELS=qwen3-0.6b
SHOW_USAGE=1
```

### Настройка за продукционна среда (Фокус върху качеството)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen2.5-7b
AGENT_MODEL_PRIMARY=phi-4-mini
AGENT_MODEL_EDITOR=qwen2.5-7b
SHOW_USAGE=0
```

### Настройка за сравнителен анализ
```bash
BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b,qwen2.5-7b
BENCH_ROUNDS=5
BENCH_STREAM=1
```

### Специализация на множество агенти
```bash
AGENT_MODEL_PRIMARY=qwen3-0.6b        # Small default model
AGENT_MODEL_EDITOR=qwen2.5-7b         # Quality for editing
```

### Отдалечена разработка
```bash
FOUNDRY_LOCAL_ENDPOINT=https://dev-server.local:<port>/v1
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
```

## Препоръчителни модели

### Според случая на употреба

**Универсална употреба:**
- `phi-4-mini` - Баланс между качество и скорост

**Бързи отговори:**
- `qwen2.5-0.5b` - Много бърз, подходящ за класификация
- `phi-4-mini` - Бърз и с добро качество

**Високо качество:**
- `qwen2.5-7b` - Най-добро качество, но изисква повече ресурси
- `phi-4-mini` - Добро качество и по-малко ресурси

**Генериране на код:**
- `qwen2.5-coder-0.5b` - Специализиран за код
- `phi-4-mini` - Универсален модел за програмиране

### Според наличните ресурси

**Малко ресурси (< 8 GB RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-0.5b
SLM_ALIAS=qwen2.5-0.5b
LLM_ALIAS=phi-4-mini
```

**Средно количество ресурси (8–16 GB RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=phi-4-mini
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-7b
```

**Много ресурси (16 GB+ RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-7b
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-14b
```

## Разширена конфигурация

### Персонализирани крайни точки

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

### Температура и извадка (Задаване на стойност в кода)

```python
# In your scripts/notebooks
os.environ['TEMPERATURE'] = '0.7'
os.environ['TOP_P'] = '0.9'
```

### Хибридна настройка с Azure OpenAI

```bash
# Use local for development
FOUNDRY_LOCAL_ALIAS=phi-4-mini

# Configure Azure for production fallback
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
AZURE_OPENAI_API_KEY=your-key-here
```

Примерите в облака на Azure използват общодостъпния API Foundry Models v1 на
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; не е необходима настройка с датирана версия `api-version` .
Вижте [жизнения цикъл на API v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

## Отстраняване на неизправности

### Променливите на средата не са заредени

**Симптоми:**
- Скриптовете използват грешни модели
- Грешки при свързване
- Променливите не се разпознават

**Решения:**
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

### Проблеми със свързването към услугата

**Симптоми:**
- Грешки „Връзката е отказана“
- „Услугата не е налична“
- Грешки при изчакване

**Решения:**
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

### Моделът не е намерен

**Симптоми:**
- Грешки „Моделът не е намерен“
- „Псевдонимът не е разпознат“

**Решения:**
```bash
# 1. List available models
foundry model list

# 2. Load required model
foundry run phi-4-mini

# 3. Update .env with available model
FOUNDRY_LOCAL_ALIAS=<available-model>
```

### Грешки при импортиране

**Симптоми:**
- Грешки „Модулът не е намерен“

**Решения:**

```bash
# 1. Activate virtual environment
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# 2. Install dependencies
pip install -r requirements.txt
```

## Тестване на конфигурацията

### Проверка на зареждането на средата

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

### Тестване на връзката с Foundry Local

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

## Най-добри практики за сигурност

### 1. Никога не добавяйте тайни в хранилището

```bash
# .gitignore should include:
.env
.env.local
*.key
```

### 2. Използвайте отделни .env файлове

```bash
.env              # Default configuration
.env.local        # Local overrides (gitignored)
.env.production   # Production config (secure storage)
```

### 3. Подменяйте API ключовете

```bash
# For Azure OpenAI or other cloud services
# Regularly rotate keys and update .env
```

### 4. Използвайте конфигурация според средата

```bash
# Connect to an existing development service
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1

# Or bind the local SDK web service to a custom port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Production (use secrets management)
FOUNDRY_LOCAL_ENDPOINT=${PROD_FOUNDRY_ENDPOINT}
```

## Документация на SDK

- **Основно хранилище**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Документация на API**: Проверете хранилището на SDK за най-актуалната информация

## Допълнителни ресурси

- `QUICK_START.md` - Ръководство за първи стъпки
- `Workshop/samples/*/README.md` - Ръководства за конкретни примери

---

**Последна актуализация**: 2025-01-08  
**Версия**: 2.0  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->