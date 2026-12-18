# Foundry Local как пример API

В этом примере используется Python SDK Foundry Local v2 для загрузки моделей из каталога и запуска дополнительного HTTP-сервиса, а затем демонстрируются варианты прямой интеграции через HTTP.

## Обзор

На основе официальных шаблонов Foundry Local от Microsoft в этом примере показаны:
- Прямая интеграция с REST API через FoundryLocalManager
- Реализация собственного HTTP-клиента
- Управление моделями и мониторинг работоспособности
- Обработка потоковых ответов и ответов без потоковой передачи
- Обработка ошибок и логика повторных попыток, готовые для промышленной эксплуатации

## Предварительные требования

1. **Установка Foundry Local**
   ```powershell
   # Install from GitHub releases
   winget install Microsoft.FoundryLocal
   ```

2. **Зависимости Python**
   ```bash
   pip install foundry-local-sdk==2.5.0 requests aiohttp
   ```
   Используйте Python 3.11–3.13 и общие требования Module08.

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

## Ключевые возможности

### 1. **Прямая интеграция через HTTP**
- Прямые вызовы REST API без зависимостей от SDK
- Собственная аутентификация и заголовки
- Полный контроль над запросом/обработкой ответа

### 2. **Управление моделями**
- Динамическая загрузка и выгрузка моделей
- Мониторинг работоспособности и проверка состояния
- Сбор показателей производительности

### 3. **Шаблоны для промышленной эксплуатации**
- Механизмы повторных попыток с экспоненциальной задержкой
- Автоматический выключатель для отказоустойчивости
- Комплексное ведение журналов и мониторинг

### 4. **Гибкая обработка ответов**
- Потоковая передача ответов для приложений реального времени
- Пакетная обработка для сценариев с высокой пропускной способностью
- Собственный разбор и проверка ответов

## Примеры использования

### Базовая интеграция с API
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

### Интеграция с потоковой передачей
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

### Мониторинг работоспособности
```python
# Check service health
health = await client.health_check()
print(f"Service Status: {health.status}")
print(f"Active Models: {health.loaded_models}")
print(f"Memory Usage: {health.memory_usage}")
```

## Структура файлов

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

В этом примере используется шаблон Python SDK Foundry Local v2.5.0:

1. **Интеграция с SDK**: Инициализирует `Configuration` и использует `FoundryLocalManager` синглтон
2. **Конечные точки REST**: Прямые вызовы `/v1/chat/completions` и других конечных точек
3. **Аутентификация**: Используется значение ключа API локальной службы `none`
4. **Управление моделями**: Поиск в каталоге, загрузка, подключение и отключение с помощью дескрипторов моделей
5. **Обработка ошибок**: Рекомендуемые Microsoft коды ошибок и ответы

## Начало работы

1. **Установка зависимостей**
   ```bash
   pip install -r requirements.txt
   ```

2. **Запуск базового примера**
   ```bash
   python examples/basic_usage.py
   ```

3. **Попробуйте потоковую передачу**
   ```bash
   python examples/streaming.py
   ```

4. **Настройка для промышленной эксплуатации**
   ```bash
   python examples/production.py
   ```

## Конфигурация

Переменные среды для настройки:
- `FOUNDRY_MODEL`: Модель по умолчанию (по умолчанию: "qwen3-0.6b")
- `FOUNDRY_TIMEOUT`: Время ожидания запроса в секундах (по умолчанию: 30)
- `FOUNDRY_RETRIES`: Количество попыток повтора (по умолчанию: 3)
- `FOUNDRY_LOG_LEVEL`: Уровень ведения журналов (по умолчанию: "INFO")

## Рекомендации

1. **Управление подключениями**: Повторно используйте HTTP-подключения для повышения производительности
2. **Обработка ошибок**: Реализуйте корректную логику повторных попыток с экспоненциальной задержкой
3. **Мониторинг ресурсов**: Отслеживайте использование памяти моделями и их производительность
4. **Безопасность**: Используйте надлежащую аутентификацию даже для локальных служб
5. **Тестирование**: Добавляйте как модульные, так и интеграционные тесты

## Устранение неполадок

### Распространённые проблемы

**Служба не отвечает**
```bash
# The sample starts the optional service and reads its URL from manager.urls.
```

**Проблемы при загрузке модели**
```bash
# Inspect aliases with manager.catalog.list_models(); the sample downloads the selected alias.
```

**Ошибки подключения**
- Убедитесь, что выбранный псевдоним модели существует в каталоге SDK
- Проверьте настройки брандмауэра
- Убедитесь, что заголовки аутентификации заданы правильно

## Оптимизация производительности

1. **Пулинг подключений**: Используйте объекты сеанса для нескольких запросов
2. **Асинхронные операции**: Используйте asyncio для параллельной отправки запросов
3. **Кэширование**: При необходимости кэшируйте ответы моделей
4. **Мониторинг**: Отслеживайте время ответа и корректируйте тайм-ауты

## Результаты обучения

После выполнения этого примера вы будете понимать:
- Прямую интеграцию с REST API Foundry Local
- Шаблоны реализации собственного HTTP-клиента
- Обработку ошибок и мониторинг, готовые для промышленной эксплуатации
- Архитектуру службы Microsoft Foundry Local
- Методы оптимизации производительности локальных ИИ-служб

## Следующие шаги

- Изучите пример 08: приложение чата для Windows 11
- Попробуйте пример 09: оркестрация мультиагентных систем
- Изучите пример 10: интеграция Foundry Local в качестве инструментов

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->