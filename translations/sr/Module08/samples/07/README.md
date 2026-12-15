# Пример Foundry Local-а као API-ја

Овај пример користи Python SDK за Foundry Local v2 да учита моделе из каталога и покрене опциону HTTP услугу, а затим приказује начине директне интеграције путем HTTP-а.

## Преглед

На основу званичних Microsoft образаца за Foundry Local, овај пример пружа:
- Директну интеграцију са REST API-јем помоћу FoundryLocalManager-а
- Прилагођену имплементацију HTTP клијента
- Управљање моделима и праћење исправности
- Обраду одговора са стримовањем и без њега
- Обраду грешака и логику поновног покушаја спремне за продукциону употребу

## Предуслови

1. **Инсталација Foundry Local-а**
   ```powershell
   # Install from GitHub releases
   winget install Microsoft.FoundryLocal
   ```

2. **Зависности за Python**
   ```bash
   pip install foundry-local-sdk==2.5.0 requests aiohttp
   ```
   Користите Python 3.11–3.13 са заједничким захтевима за Module08.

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

## Кључне функције

### 1. **Директна интеграција путем HTTP-а**
- Чисти REST API позиви без зависности од SDK-а
- Прилагођена аутентификација и заглавља
- Потпуна контрола над обрадом/захтева и одговора

### 2. **Управљање моделима**
- Динамичко учитавање и уклањање модела
- Праћење исправности и провере статуса
- Прикупљање метрика перформанси

### 3. **Обрасци за продукциону употребу**
- Механизми поновног покушаја са експоненцијалним повећањем интервала
- Прекидач кола за толерантност на грешке
- Свеобухватно евидентирање и праћење

### 4. **Флексибилна обрада одговора**
- Одговори са стримовањем за апликације у реалном времену
- Пакетна обрада за сценарије са великим протоком
- Прилагођено рашчлањивање и провера одговора

## Примери употребе

### Основна интеграција са API-јем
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

### Интеграција са стримовањем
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

### Праћење исправности
```python
# Check service health
health = await client.health_check()
print(f"Service Status: {health.status}")
print(f"Active Models: {health.loaded_models}")
print(f"Memory Usage: {health.memory_usage}")
```

## Структура датотека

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

## Интеграција са Microsoft Foundry Local-ом

Овај пример прати образац Python SDK-а за Foundry Local v2.5.0:

1. **Интеграција са SDK-ом**: Иницијализује `Configuration` и користи `FoundryLocalManager` једноструку инстанцу
2. **REST крајње тачке**: Директни позиви ка `/v1/chat/completions` и другим крајњим тачкама
3. **Аутентификација**: Користи вредност API кључа локалне услуге `none`
4. **Управљање моделима**: Проналажење у каталогу, преузимање, учитавање и уклањање путем руковалаца моделима
5. **Обрада грешака**: Кодови грешака и одговори које препоручује Microsoft

## Почетак рада

1. **Инсталирање зависности**
   ```bash
   pip install -r requirements.txt
   ```

2. **Покретање основног примера**
   ```bash
   python examples/basic_usage.py
   ```

3. **Испробавање стримовања**
   ```bash
   python examples/streaming.py
   ```

4. **Подешавање за продукциону употребу**
   ```bash
   python examples/production.py
   ```

## Конфигурација

Променљиве окружења за прилагођавање:
- `FOUNDRY_MODEL`: Подразумевани модел који треба користити (подразумевано: "qwen3-0.6b")
- `FOUNDRY_TIMEOUT`: Временско ограничење захтева у секундама (подразумевано: 30)
- `FOUNDRY_RETRIES`: Број покушаја (подразумевано: 3)
- `FOUNDRY_LOG_LEVEL`: Ниво евидентирања (подразумевано: "INFO")

## Најбоље праксе

1. **Управљање везама**: Поново користите HTTP везе ради бољих перформанси
2. **Обрада грешака**: Примените одговарајућу логику поновног покушаја са експоненцијалним повећањем интервала
3. **Праћење ресурса**: Пратите потрошњу меморије модела и перформансе
4. **Безбедност**: Користите одговарајућу аутентификацију чак и за локалне услуге
5. **Тестирање**: Укључите и јединичне и интеграционе тестове

## Решавање проблема

### Чести проблеми

**Услуга не одговара**
```bash
# The sample starts the optional service and reads its URL from manager.urls.
```

**Проблеми при учитавању модела**
```bash
# Inspect aliases with manager.catalog.list_models(); the sample downloads the selected alias.
```

**Грешке при повезивању**
- Проверите да ли изабрани псеудоним модела постоји у каталогу SDK-а
- Проверите подешавања заштитног зида
- Обезбедите одговарајућа заглавља за аутентификацију

## Оптимизација перформанси

1. **Пул веза**: Користите објекте сесије за више захтева
2. **Асинхроне операције**: Користите asyncio за истовремене захтеве
3. **Кеширање**: Кеширајте одговоре модела када је то прикладно
4. **Праћење**: Пратите времена одзива и прилагодите временска ограничења

## Исходи учења

По завршетку овог примера разумећете:
- Директну интеграцију са REST API-јем Foundry Local-а
- Обрасце за прилагођену имплементацију HTTP клијента
- Обраду грешака и праћење спремне за продукциону употребу
- Архитектуру услуге Microsoft Foundry Local
- Технике оптимизације перформанси локалних AI услуга

## Следећи кораци

- Истражите пример 08: апликација за ћаскање за Windows 11
- Испробајте пример 09: оркестрација више агената
- Научите уз пример 10: интеграција Foundry Local-а као алата

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->