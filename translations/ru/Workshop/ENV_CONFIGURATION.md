# Руководство по настройке среды

## Обзор

В примерах Workshop для настройки используются переменные среды, собранные в `.env` файле в корне репозитория. Это позволяет легко настраивать параметры без изменения кода.

## Быстрый старт

### 1. Проверьте предварительные условия

```bash
# Check Foundry Local is installed
foundry --version

# Check service is running
foundry server status

# Load a model
foundry run qwen3-0.6b
```

### 2. Настройте среду

Файл `.env` уже настроен с подходящими значениями по умолчанию. Большинству пользователей не потребуется ничего менять.

**Необязательно**: Просмотрите и настройте параметры:
```bash
# Edit .env file
notepad .env  # Windows
nano .env     # macOS/Linux
```

### 3. Примените настройки

**Для скриптов Python:**
```bash
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
# Environment variables automatically loaded
```

**Для ноутбуков:**
```python
# Restart kernel after .env changes
# Variables are loaded when cells execute
```

## Справочник по переменным среды

### Основная конфигурация

| Переменная | По умолчанию | Описание |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | `qwen3-0.6b` | Модель по умолчанию для примеров |
| `FOUNDRY_LOCAL_ENDPOINT` | (пусто) | Подключение к существующей службе, совместимой с OpenAI |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | Необязательный URL привязки веб-службы локального SDK |
| `PYTHONPATH` | Пути Workshop | Путь поиска модулей Python |

**Когда задавать FOUNDRY_LOCAL_ENDPOINT:**
- Удалённый экземпляр Foundry Local
- Используйте HTTPS для узлов, не являющихся адресами обратной связи; HTTP допускается только для localhost или IP-адреса обратной связи.

**Пример:**
```bash
# Local custom bind port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Remote instance
FOUNDRY_LOCAL_ENDPOINT=https://192.168.1.50:<port>/v1
```

### Переменные для отдельных сеансов

#### Сеанс 02: конвейер RAG
| Переменная | По умолчанию | Назначение |
|----------|---------|---------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | Модель эмбеддингов |
| `RAG_QUESTION` | Предварительно настроено | Тестовый вопрос |

#### Сеанс 03: сравнительный анализ
| Переменная | По умолчанию | Назначение |
|----------|---------|---------|
| `BENCH_MODELS` | `qwen3-0.6b,qwen2.5-0.5b` | Модели для сравнения |
| `BENCH_ROUNDS` | `3` | Количество итераций для каждой модели |
| `BENCH_PROMPT` | Предварительно настроено | Тестовый запрос |
| `BENCH_STREAM` | `0` | Измерение задержки до первого токена |

#### Сеанс 04: сравнение моделей
| Переменная | По умолчанию | Назначение |
|----------|---------|---------|
| `SLM_ALIAS` | `qwen3-0.6b` | Малая языковая модель |
| `LLM_ALIAS` | `qwen2.5-7b` | Большая языковая модель |
| `COMPARE_PROMPT` | Предварительно настроено | Запрос для сравнения |
| `COMPARE_RETRIES` | `2` | Количество повторных попыток |

#### Сеанс 05: оркестрация нескольких агентов
| Переменная | По умолчанию | Назначение |
|----------|---------|---------|
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | Модель агента-исследователя |
| `AGENT_MODEL_EDITOR` | `qwen3-0.6b` | Модель агента-редактора |
| `AGENT_QUESTION` | Предварительно настроено | Тестовый вопрос |

### Настройка надёжности

| Переменная | По умолчанию | Назначение |
|----------|---------|---------|
| `SHOW_USAGE` | `1` | Выводить сведения об использовании токенов |
| `RETRY_ON_FAIL` | `1` | Включить логику повторных попыток |
| `RETRY_BACKOFF` | `1.0` | Задержка перед повторной попыткой (секунд) |

## Распространённые конфигурации

### Настройка для разработки (Быстрые итерации)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen3-0.6b
BENCH_MODELS=qwen3-0.6b
SHOW_USAGE=1
```

### Настройка для production (Приоритет качества)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen2.5-7b
AGENT_MODEL_PRIMARY=phi-4-mini
AGENT_MODEL_EDITOR=qwen2.5-7b
SHOW_USAGE=0
```

### Настройка для сравнительного анализа
```bash
BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b,qwen2.5-7b
BENCH_ROUNDS=5
BENCH_STREAM=1
```

### Специализация нескольких агентов
```bash
AGENT_MODEL_PRIMARY=qwen3-0.6b        # Small default model
AGENT_MODEL_EDITOR=qwen2.5-7b         # Quality for editing
```

### Удалённая разработка
```bash
FOUNDRY_LOCAL_ENDPOINT=https://dev-server.local:<port>/v1
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
```

## Рекомендуемые модели

### По вариантам использования

**Универсальные:**
- `phi-4-mini` - Сочетание качества и скорости

**Быстрые ответы:**
- `qwen2.5-0.5b` - Очень быстрая, подходит для классификации
- `phi-4-mini` - Быстрая и качественная

**Высокое качество:**
- `qwen2.5-7b` - Лучшее качество, но требует больше ресурсов
- `phi-4-mini` - Хорошее качество при меньшем расходе ресурсов

**Генерация кода:**
- `qwen2.5-coder-0.5b` - Специализирована для работы с кодом
- `phi-4-mini` - Универсальная модель для программирования

### По доступным ресурсам

**Мало ресурсов (< 8 ГБ ОЗУ):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-0.5b
SLM_ALIAS=qwen2.5-0.5b
LLM_ALIAS=phi-4-mini
```

**Средний объём ресурсов (8–16 ГБ ОЗУ):**
```bash
FOUNDRY_LOCAL_ALIAS=phi-4-mini
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-7b
```

**Много ресурсов (16 ГБ ОЗУ и более):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-7b
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-14b
```

## Расширенная конфигурация

### Пользовательские конечные точки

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

### Температура и выборка (Переопределение в коде)

```python
# In your scripts/notebooks
os.environ['TEMPERATURE'] = '0.7'
os.environ['TOP_P'] = '0.9'
```

### Гибридная настройка Azure OpenAI

```bash
# Use local for development
FOUNDRY_LOCAL_ALIAS=phi-4-mini

# Configure Azure for production fallback
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
AZURE_OPENAI_API_KEY=your-key-here
```

В примерах для облака Azure используется общедоступный API Foundry Models v1 по адресу
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; настройка с указанием даты `api-version` не требуется.
См. [жизненный цикл API v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

## Устранение неполадок

### Переменные среды не загружены

**Симптомы:**
- Скрипты используют неправильные модели
- Ошибки подключения
- Переменные не распознаются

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

### Проблемы с подключением к службе

**Симптомы:**
- Ошибки «Соединение отклонено»
- «Служба недоступна»
- Ошибки времени ожидания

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

### Модель не найдена

**Симптомы:**
- Ошибки «Модель не найдена»
- «Псевдоним не распознан»

**Решения:**
```bash
# 1. List available models
foundry model list

# 2. Load required model
foundry run phi-4-mini

# 3. Update .env with available model
FOUNDRY_LOCAL_ALIAS=<available-model>
```

### Ошибки импорта

**Симптомы:**
- Ошибки «Модуль не найден»

**Решения:**

```bash
# 1. Activate virtual environment
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# 2. Install dependencies
pip install -r requirements.txt
```

## Тестирование конфигурации

### Проверьте загрузку переменных среды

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

### Проверьте подключение к Foundry Local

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

## Рекомендации по безопасности

### 1. Никогда не добавляйте секреты в систему контроля версий

```bash
# .gitignore should include:
.env
.env.local
*.key
```

### 2. Используйте отдельные файлы .env

```bash
.env              # Default configuration
.env.local        # Local overrides (gitignored)
.env.production   # Production config (secure storage)
```

### 3. Регулярно меняйте API-ключи

```bash
# For Azure OpenAI or other cloud services
# Regularly rotate keys and update .env
```

### 4. Используйте конфигурацию для конкретной среды

```bash
# Connect to an existing development service
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1

# Or bind the local SDK web service to a custom port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Production (use secrets management)
FOUNDRY_LOCAL_ENDPOINT=${PROD_FOUNDRY_ENDPOINT}
```

## Документация SDK

- **Основной репозиторий**: https://github.com/microsoft/Foundry-Local
- **SDK для Python**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Документация API**: Проверьте репозиторий SDK, чтобы узнать о последних изменениях

## Дополнительные материалы

- `QUICK_START.md` - Руководство для начала работы
- `Workshop/samples/*/README.md` - Руководства для отдельных примеров

---

**Дата последнего обновления**: 2025-01-08  
**Версия**: 2.0  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->