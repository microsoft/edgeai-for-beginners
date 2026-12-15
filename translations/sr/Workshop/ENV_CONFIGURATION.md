# Водич за конфигурисање окружења

## Преглед

Примери за Workshop користе променљиве окружења за конфигурацију, обједињене у датотеци `.env` у основном директоријуму репозиторијума. То омогућава лако прилагођавање без измена кода.

## Брзи почетак

### 1. Проверите предуслове

```bash
# Check Foundry Local is installed
foundry --version

# Check service is running
foundry server status

# Load a model
foundry run qwen3-0.6b
```

### 2. Конфигуришите окружење

Датотека `.env` је већ конфигурисана са разумним подразумеваним вредностима. Већина корисника неће морати ништа да мења.

**Опционално**: Прегледајте и прилагодите подешавања:
```bash
# Edit .env file
notepad .env  # Windows
nano .env     # macOS/Linux
```

### 3. Примените конфигурацију

**За Python скрипте:**
```bash
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
# Environment variables automatically loaded
```

**За бележнице:**
```python
# Restart kernel after .env changes
# Variables are loaded when cells execute
```

## Референца за променљиве окружења

### Основна конфигурација

| Променљива | Подразумевано | Опис |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | `qwen3-0.6b` | Подразумевани модел за примере |
| `FOUNDRY_LOCAL_ENDPOINT` | (празно) | Повезивање са постојећом услугом компатибилном са OpenAI API-јем |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | Опционална URL адреса за локално везивање SDK веб-услуге |
| `PYTHONPATH` | Путање за Workshop | Путања за претрагу Python модула |

**Када треба подесити FOUNDRY_LOCAL_ENDPOINT:**
- Удаљена инстанца Foundry Local
- Користите HTTPS за хостове који нису повратна петља; HTTP је дозвољен само за localhost или IP адресу повратне петље.

**Пример:**
```bash
# Local custom bind port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Remote instance
FOUNDRY_LOCAL_ENDPOINT=https://192.168.1.50:<port>/v1
```

### Променљиве специфичне за сесију

#### Сесија 02: RAG цевовод
| Променљива | Подразумевано | Намена |
|----------|---------|---------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | Модел за уграђивање |
| `RAG_QUESTION` | Унапред конфигурисано | Пробно питање |

#### Сесија 03: Бенчмаркинг
| Променљива | Подразумевано | Намена |
|----------|---------|---------|
| `BENCH_MODELS` | `qwen3-0.6b,qwen2.5-0.5b` | Модели за бенчмаркинг |
| `BENCH_ROUNDS` | `3` | Број понављања за сваки модел |
| `BENCH_PROMPT` | Унапред конфигурисано | Пробни упит |
| `BENCH_STREAM` | `0` | Мерење кашњења до првог токена |

#### Сесија 04: Поређење модела
| Променљива | Подразумевано | Намена |
|----------|---------|---------|
| `SLM_ALIAS` | `qwen3-0.6b` | Мали језички модел |
| `LLM_ALIAS` | `qwen2.5-7b` | Велики језички модел |
| `COMPARE_PROMPT` | Унапред конфигурисано | Упит за поређење |
| `COMPARE_RETRIES` | `2` | Покушаји поновног покретања |

#### Сесија 05: Оркестрација више агената
| Променљива | Подразумевано | Намена |
|----------|---------|---------|
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | Модел агента истраживача |
| `AGENT_MODEL_EDITOR` | `qwen3-0.6b` | Модел агента уредника |
| `AGENT_QUESTION` | Унапред конфигурисано | Пробно питање |

### Конфигурација поузданости

| Променљива | Подразумевано | Намена |
|----------|---------|---------|
| `SHOW_USAGE` | `1` | Штампање употребе токена |
| `RETRY_ON_FAIL` | `1` | Омогућавање логике поновног покушаја |
| `RETRY_BACKOFF` | `1.0` | Пауза између покушаја (секунде) |

## Уобичајене конфигурације

### Развојно окружење (Брза итерација)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen3-0.6b
BENCH_MODELS=qwen3-0.6b
SHOW_USAGE=1
```

### Продукционо окружење (Приоритет је квалитет)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen2.5-7b
AGENT_MODEL_PRIMARY=phi-4-mini
AGENT_MODEL_EDITOR=qwen2.5-7b
SHOW_USAGE=0
```

### Конфигурација за бенчмаркинг
```bash
BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b,qwen2.5-7b
BENCH_ROUNDS=5
BENCH_STREAM=1
```

### Специјализација више агената
```bash
AGENT_MODEL_PRIMARY=qwen3-0.6b        # Small default model
AGENT_MODEL_EDITOR=qwen2.5-7b         # Quality for editing
```

### Удаљени развој
```bash
FOUNDRY_LOCAL_ENDPOINT=https://dev-server.local:<port>/v1
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
```

## Препоручени модели

### Према случају употребе

**За општу намену:**
- `phi-4-mini` - Уравнотежен квалитет и брзина

**Брзи одговори:**
- `qwen2.5-0.5b` - Веома брз, добар за класификацију
- `phi-4-mini` - Брз и доброг квалитета

**Висок квалитет:**
- `qwen2.5-7b` - Најбољи квалитет, већа потрошња ресурса
- `phi-4-mini` - Добар квалитет, мања потрошња ресурса

**Генерисање кода:**
- `qwen2.5-coder-0.5b` - Специјализован за код
- `phi-4-mini` - Кодирање опште намене

### Према доступним ресурсима

**Мало ресурса (< 8 GB RAM-а):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-0.5b
SLM_ALIAS=qwen2.5-0.5b
LLM_ALIAS=phi-4-mini
```

**Средње ресурса (8–16 GB RAM-а):**
```bash
FOUNDRY_LOCAL_ALIAS=phi-4-mini
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-7b
```

**Много ресурса (16 GB+ RAM-а):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-7b
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-14b
```

## Напредна конфигурација

### Прилагођене крајње тачке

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

### Температура и узорковање (Замена у коду)

```python
# In your scripts/notebooks
os.environ['TEMPERATURE'] = '0.7'
os.environ['TOP_P'] = '0.9'
```

### Хибридно подешавање Azure OpenAI

```bash
# Use local for development
FOUNDRY_LOCAL_ALIAS=phi-4-mini

# Configure Azure for production fallback
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
AZURE_OPENAI_API_KEY=your-key-here
```

Примери за Azure cloud користе опште доступни API Foundry Models v1 на адреси
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; није потребно подешавање са датумом `api-version` —
Погледајте [животни циклус API-ја v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

## Решавање проблема

### Променљиве окружења нису учитане

**Симптоми:**
- Скрипте користе погрешне моделе
- Грешке при повезивању
- Променљиве нису препознате

**Решења:**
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

### Проблеми са везом са услугом

**Симптоми:**
- Грешке „Веза је одбијена“
- „Услуга није доступна“
- Грешке услед истека времена

**Решења:**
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

### Модел није пронађен

**Симптоми:**
- Грешке „Модел није пронађен“
- „Псеудоним није препознат“

**Решења:**
```bash
# 1. List available models
foundry model list

# 2. Load required model
foundry run phi-4-mini

# 3. Update .env with available model
FOUNDRY_LOCAL_ALIAS=<available-model>
```

### Грешке при увозу

**Симптоми:**
- Грешке „Модул није пронађен“

**Решења:**

```bash
# 1. Activate virtual environment
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# 2. Install dependencies
pip install -r requirements.txt
```

## Тестирање конфигурације

### Проверите учитавање окружења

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

### Тестирајте везу са Foundry Local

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

## Најбоље безбедносне праксе

### 1. Никада не предајте тајне у репозиторијум

```bash
# .gitignore should include:
.env
.env.local
*.key
```

### 2. Користите засебне .env датотеке

```bash
.env              # Default configuration
.env.local        # Local overrides (gitignored)
.env.production   # Production config (secure storage)
```

### 3. Редовно мењајте API кључеве

```bash
# For Azure OpenAI or other cloud services
# Regularly rotate keys and update .env
```

### 4. Користите конфигурацију специфичну за окружење

```bash
# Connect to an existing development service
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1

# Or bind the local SDK web service to a custom port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Production (use secrets management)
FOUNDRY_LOCAL_ENDPOINT=${PROD_FOUNDRY_ENDPOINT}
```

## Документација SDK-а

- **Главни репозиторијум**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **API документација**: Проверите најновије информације у репозиторијуму SDK-а

## Додатни ресурси

- `QUICK_START.md` - Водич за почетак рада
- `Workshop/samples/*/README.md` - Водичи за појединачне примере

---

**Последње ажурирање**: 2025-01-08  
**Верзија**: 2.0  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->