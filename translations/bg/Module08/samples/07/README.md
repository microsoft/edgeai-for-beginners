# Foundry Local като API — пример

Този пример използва Python SDK на Foundry Local v2 за зареждане на модели от каталога и стартиране на незадължителната HTTP услуга, след което демонстрира модели за директна HTTP интеграция.

## Общ преглед

Въз основа на официалните модели за Foundry Local на Microsoft този пример предлага:
- Директна интеграция с REST API чрез FoundryLocalManager
- Персонализирана реализация на HTTP клиент
- Управление на модели и следене на изправността
- Обработка на поточни и непоточни отговори
- Обработка на грешки и логика за повторни опити, готови за продукционна среда

## Предварителни изисквания

1. **Инсталиране на Foundry Local**
   ```powershell
   # Install from GitHub releases
   winget install Microsoft.FoundryLocal
   ```

2. **Зависимости на Python**
   ```bash
   pip install foundry-local-sdk==2.5.0 requests aiohttp
   ```
   Използвайте Python 3.11–3.13 със споделените изисквания на Module08.

## Архитектура

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Your App      │───▶│  REST API Client │───▶│  Foundry Local  │
│                 │    │                  │    │   Service       │
│ - Custom Logic  │    │ - HTTP Requests  │    │ - Model Loading │
│ - Business Rules│    │ - Authentication │    │ - Inference     │
│ - Data Pipeline │    │ - Error Handling │    │ - Health Check  │
└─────────────────┘    └──────────────────┘    └─────────────────┘
```

## Основни функции

### 1. **Директна HTTP интеграция**
- Чисти REST API извиквания без зависимости от SDK
- Персонализирано удостоверяване и заглавки
- Пълен контрол върху заявките/и обработката на отговорите

### 2. **Управление на модели**
- Динамично зареждане и разтоварване на модели
- Следене на изправността и проверки на състоянието
- Събиране на показатели за производителността

### 3. **Модели за продукционна среда**
- Механизми за повторни опити с експоненциално нарастващо изчакване
- Прекъсвач на веригата за устойчивост към откази
- Цялостно регистриране и наблюдение

### 4. **Гъвкава обработка на отговорите**
- Поточни отговори за приложения в реално време
- Пакетна обработка за сценарии с висока пропускателна способност
- Персонализирано анализиране и валидиране на отговорите

## Примери за използване

### Основна интеграция с API
```python
from api_client import CompletionRequest, FoundryAPIClient, ResponseStatus

async with FoundryAPIClient(model_alias="qwen3-0.6b") as client:
    response = await client.complete(
        CompletionRequest(prompt="Explain quantum computing", max_tokens=500)
    )
    if response.status != ResponseStatus.SUCCESS:
        raise RuntimeError(response.error_message)
    print(response.content)
```

### Поточна интеграция
```python
# Stream responses for real-time applications
async with FoundryAPIClient(model_alias="qwen3-0.6b") as client:
    async for chunk in client.stream_complete(
        CompletionRequest(prompt="Write a story about AI", stream=True)
    ):
        if chunk.status != ResponseStatus.SUCCESS:
            raise RuntimeError(chunk.error_message)
        print(chunk.content, end="", flush=True)
```

### Наблюдение на изправността
```python
# Check service health
health = await client.health_check()
print(f"Service Status: {health.status}")
print(f"Active Models: {health.loaded_models}")
print(f"Memory Usage: {health.memory_usage}")
```

## Структура на файловете

```
07/
├── README.md              # This documentation
├── requirements.txt       # Python dependencies
├── api_client.py         # Core API client implementation
├── health_monitor.py     # Health checking and monitoring
├── examples/
│   ├── basic_usage.py    # Simple API integration example
│   ├── streaming.py      # Streaming response example
│   ├── batch_processing.py # Batch processing example
│   └── production.py     # Production-ready implementation
└── tests/
    ├── test_api_client.py    # Unit tests for API client
    └── test_integration.py   # Integration tests
```

## Интеграция с Microsoft Foundry Local

Този пример следва модела на Python SDK на Foundry Local v2.5.0:

1. **Интеграция със SDK**: Инициализира `Configuration` и използва `FoundryLocalManager` единичния екземпляр
2. **REST крайни точки**: Директни извиквания към `/v1/chat/completions` и други крайни точки
3. **Удостоверяване**: Използва стойността на API ключа на локалната услуга `none`
4. **Управление на модели**: Търсене в каталога, изтегляне, зареждане и разтоварване чрез дескриптори на модели
5. **Обработка на грешки**: Кодове на грешки и отговори, препоръчани от Microsoft

## Първи стъпки

1. **Инсталиране на зависимостите**
   ```bash
   pip install -r requirements.txt
   ```

2. **Стартиране на основния пример**
   ```bash
   python examples/basic_usage.py
   ```

3. **Изпробване на поточния режим**
   ```bash
   python examples/streaming.py
   ```

4. **Настройване за продукционна среда**
   ```bash
   python examples/production.py
   ```

## Конфигурация

Променливи на средата за персонализиране:
- `FOUNDRY_MODEL`: Модел по подразбиране (по подразбиране: "qwen3-0.6b")
- `FOUNDRY_TIMEOUT`: Време за изчакване на заявката в секунди (по подразбиране: 30)
- `FOUNDRY_RETRIES`: Брой опити за повторение (по подразбиране: 3)
- `FOUNDRY_LOG_LEVEL`: Ниво на регистриране (по подразбиране: "INFO")

## Най-добри практики

1. **Управление на връзките**: Използвайте повторно HTTP връзките за по-добра производителност
2. **Обработка на грешки**: Прилагайте подходяща логика за повторни опити с експоненциално нарастващо изчакване
3. **Наблюдение на ресурсите**: Следете използването на паметта от моделите и производителността
4. **Сигурност**: Използвайте подходящо удостоверяване дори за локални услуги
5. **Тестване**: Включвайте както модулни, така и интеграционни тестове

## Отстраняване на проблеми

### Често срещани проблеми

**Услугата не отговаря**
```bash
# The sample starts the optional service and reads its URL from manager.urls.
```

**Проблеми със зареждането на модели**
```bash
# Inspect aliases with manager.catalog.list_models(); the sample downloads the selected alias.
```

**Грешки при свързване**
- Проверете дали псевдонимът на избрания модел съществува в каталога на SDK
- Проверете настройките на защитната стена
- Уверете се, че заглавките за удостоверяване са правилни

## Оптимизиране на производителността

1. **Обединяване на връзки**: Използвайте обекти на сесия за множество заявки
2. **Асинхронни операции**: Използвайте asyncio за едновременни заявки
3. **Кеширане**: Кеширайте отговорите на моделите, когато е уместно
4. **Наблюдение**: Следете времето за отговор и коригирайте времевите ограничения

## Резултати от обучението

След като завършите този пример, ще разбирате:
- Директна интеграция с REST API на Foundry Local
- Модели за персонализирана реализация на HTTP клиент
- Обработка на грешки и наблюдение, готови за продукционна среда
- Архитектурата на услугата Microsoft Foundry Local
- Техники за оптимизиране на производителността на локални AI услуги

## Следващи стъпки

- Разгледайте пример 08: Приложение за чат за Windows 11
- Изпробвайте пример 09: Оркестрация на множество агенти
- Научете от пример 10: Foundry Local като интеграция с инструменти

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->