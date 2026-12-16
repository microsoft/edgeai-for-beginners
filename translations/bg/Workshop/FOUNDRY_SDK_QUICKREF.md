# Foundry Local SDK – кратка справка

Примерите са за Foundry Local Python SDK 2.5.0. Продуктът е GA, но PyPI
класифицира този пакет на Python като алфа; Foundry Local CLI е в предварителен преглед.

## Инсталиране

```bash
# Install the pinned Python SDK
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"

# Install Foundry Local service
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew tap microsoft/foundrylocal
brew install foundrylocal
```

## Управление на услугата

```bash
# Start service
foundry server start

# Check status
foundry server status

# Stop service
foundry server stop

# List models
foundry model list

# Download model
foundry model download qwen3-0.6b

# Get model info
foundry model info qwen3-0.6b
```

## Основен модел на използване

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

alias = "qwen3-0.6b"
config = Configuration(
    app_name="edgeai-for-beginners-workshop",
    web=Configuration.WebService(urls="http://127.0.0.1:0"),
)
FoundryLocalManager.initialize(config)
manager = FoundryLocalManager.instance

# Download and load the catalog model.
model = manager.catalog.get_model(alias)
if model is None:
    raise ValueError(f"Model {alias!r} was not found in the catalog")
model.download()
model.load()
model_id = model.id

# Start the optional service before reading its bound endpoint.
manager.start_web_service()
client = OpenAI(base_url=f"{manager.urls[0].rstrip('/')}/v1", api_key="none")

# Chat completion
response = client.chat.completions.create(
    model=model_id,
    messages=[{"role": "user", "content": "Hello!"}]
)

print(response.choices[0].message.content)
```

## Поточно предаване на отговора

```python
stream = client.chat.completions.create(
    model=model_id,
    messages=[{"role": "user", "content": "Tell me a story"}],
    stream=True
)

for chunk in stream:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
```

## Помощни средства за работилници (Опростено)

```python
from workshop_utils import chat_once

# Single call with caching and retry
text, usage = chat_once(
    'phi-4-mini',
    messages=[{"role": "user", "content": "What is AI?"}],
    max_tokens=100,
    temperature=0.7
)

print(text)
print(f"Tokens used: {usage.total_tokens}")
```

## Променливи на средата

```python
import os

# Show token usage
os.environ['SHOW_USAGE'] = '1'

# Enable retries
os.environ['RETRY_ON_FAIL'] = '1'

# Set retry delay
os.environ['RETRY_BACKOFF'] = '2.0'

# Connect to an existing local or remote service
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>'

# Optional: bind the SDK-managed local service to a custom address
os.environ['FOUNDRY_LOCAL_BIND_URL'] = 'http://127.0.0.1:<port>'
```

## Често използвани псевдоними на модели

| Псевдоним | Размер | Подходящ за |
|-------|------|----------|
| `qwen3-0.6b` | 0.6B | Лек чат, подходящ за CPU |
| `phi-4-mini` | ~4B | Общи задачи, обобщаване |
| `phi-3.5-mini` | ~3.5B | Код, рефакториране |
| `qwen2.5-0.5b` | ~0.5B | Бърза класификация |
| `qwen2.5-coder-0.5b` | ~0.5B | Генериране на код |
| `qwen3-1.7b` | 1.7B | Творческо писане |

## Обработка на грешки

```python
from openai import OpenAIError

try:
    text, usage = chat_once('qwen3-0.6b', messages=[...])
except RuntimeError as e:
    print(f"Manager initialization failed: {e}")
    print("Check: foundry server status")
except OpenAIError as e:
    print(f"API call failed: {e}")
    print("Check: foundry model list")
except Exception as e:
    print(f"Unexpected error: {e}")
```

## Отстраняване на неизправности

### Грешка при свързване
```bash
# Check service
foundry server status

# Restart
foundry server stop
foundry server start

# Test endpoint
curl http://localhost:<port>/v1/models
```

### Моделът не е намерен
```bash
# List available
foundry model list

# Download if needed
foundry model download qwen3-0.6b
```

### Грешка при импортиране
```bash
# Reinstall SDK
pip uninstall foundry-local-sdk
pip install foundry-local-sdk==2.5.0
```

## Разширено: няколко модела

```python
from workshop_utils import get_client

# Initialize multiple models
models = ['phi-4-mini', 'qwen2.5-0.5b', 'phi-3.5-mini']

clients = {}
for alias in models:
    manager, client, model_id = get_client(alias)
    clients[alias] = (client, model_id)

# Use different models
for alias, (client, model_id) in clients.items():
    response = client.chat.completions.create(
        model=model_id,
        messages=[{"role": "user", "content": "Hello"}],
        max_tokens=50
    )
    print(f"{alias}: {response.choices[0].message.content}")
```

## Съвети за производителност

1. **Кеширайте клиентите**: Използвайте повторно `FoundryLocalManager` екземпляри
2. **Групирайте заявките**: Обработвайте последователно няколко подкани
3. **Коригирайте max_tokens**: По-ниска стойност = по-бързи отговори
4. **Заредете моделите предварително**: Изтеглете ги преди използване в продукционна среда
5. **Наблюдавайте използването**: Проследявайте токените с `SHOW_USAGE=1`

## Ресурси

- **GitHub**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Discord**: https://aka.ms/foundry-local-discord
- **Проблеми**: https://github.com/microsoft/Foundry-Local/issues

---

**Кратко начало:**
```bash
# Install everything
winget install Microsoft.FoundryLocal
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"

# Test in Python
python -c "from foundry_local_sdk import Configuration, FoundryLocalManager; from openai import OpenAI; web=Configuration.WebService(urls='http://127.0.0.1:0'); FoundryLocalManager.initialize(Configuration(app_name='workshop', web=web)); m=FoundryLocalManager.instance; model=m.catalog.get_model('qwen3-0.6b'); model.download(); model.load(); m.start_web_service(); c=OpenAI(base_url=m.urls[0]+'/v1', api_key='none'); r=c.chat.completions.create(model=model.id, messages=[{'role':'user','content':'Hi'}]); print(r.choices[0].message.content)"
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->