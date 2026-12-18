# Foundry Local як зразок API

У цьому зразку використовується Python SDK Foundry Local v2 для завантаження моделей із каталогу та запуску додаткової служби HTTP, а також демонструються способи безпосередньої інтеграції через HTTP.

## Огляд

На основі офіційних прикладів використання Foundry Local від Microsoft у цьому зразку реалізовано:
- Безпосередня інтеграція з REST API через FoundryLocalManager
- Власна реалізація HTTP-клієнта
- Керування моделями та моніторинг працездатності
- Обробка потокових відповідей і відповідей без потокової передачі
- Готова до використання у виробничому середовищі обробка помилок і логіка повторних спроб

## Попередні вимоги

1. **Встановлення Foundry Local**
   ```powershell
   # Install from GitHub releases
   winget install Microsoft.FoundryLocal
   ```

2. **Залежності Python**
   ```bash
   pip install foundry-local-sdk==2.5.0 requests aiohttp
   ```
   Використовуйте Python 3.11–3.13 зі спільними вимогами Module08.

## Архітектура

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Your App      │───▶│  REST API Client │───▶│  Foundry Local  │
│                 │    │                  │    │   Service       │
│ - Custom Logic  │    │ - HTTP Requests  │    │ - Model Loading │
│ - Business Rules│    │ - Authentication │    │ - Inference     │
│ - Data Pipeline │    │ - Error Handling │    │ - Health Check  │
└─────────────────┘    └──────────────────┘    └─────────────────┘
```

## Основні функції

### 1. **Безпосередня інтеграція через HTTP**
- Виклики лише REST API без залежностей від SDK
- Власна автентифікація та заголовки
- Повний контроль над обробкою/запитів і відповідей

### 2. **Керування моделями**
- Динамічне завантаження моделей і вивантаження з пам’яті
- Моніторинг працездатності та перевірки стану
- Збирання показників продуктивності

### 3. **Практики для виробничого середовища**
- Механізми повторних спроб з експоненційною затримкою
- Автоматичний вимикач для забезпечення відмовостійкості
- Комплексне журналювання та моніторинг

### 4. **Гнучка обробка відповідей**
- Потокові відповіді для програм реального часу
- Пакетна обробка для сценаріїв із високою пропускною здатністю
- Власний розбір і перевірка відповідей

## Приклади використання

### Базова інтеграція через API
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

### Потокова інтеграція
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

### Моніторинг працездатності
```python
# Check service health
health = await client.health_check()
print(f"Service Status: {health.status}")
print(f"Active Models: {health.loaded_models}")
print(f"Memory Usage: {health.memory_usage}")
```

## Структура файлів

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

## Інтеграція з Microsoft Foundry Local

У цьому зразку дотримано підходу Python SDK Foundry Local v2.5.0:

1. **Інтеграція із SDK**: Ініціалізує `Configuration` і використовує `FoundryLocalManager` синглтон
2. **Кінцеві точки REST**: Безпосередні виклики до `/v1/chat/completions` та інших кінцевих точок
3. **Автентифікація**: Використовує значення ключа API локальної служби `none`
4. **Керування моделями**: Пошук у каталозі, завантаження, завантаження в пам’ять і вивантаження через дескриптори моделей
5. **Обробка помилок**: Рекомендовані Microsoft коди помилок і відповіді

## Початок роботи

1. **Встановлення залежностей**
   ```bash
   pip install -r requirements.txt
   ```

2. **Запуск базового прикладу**
   ```bash
   python examples/basic_usage.py
   ```

3. **Спробуйте потокову передачу**
   ```bash
   python examples/streaming.py
   ```

4. **Налаштування для виробничого середовища**
   ```bash
   python examples/production.py
   ```

## Конфігурація

Змінні середовища для налаштування:
- `FOUNDRY_MODEL`: Модель, яка використовуватиметься за замовчуванням (за замовчуванням: "qwen3-0.6b")
- `FOUNDRY_TIMEOUT`: Час очікування відповіді в секундах (за замовчуванням: 30)
- `FOUNDRY_RETRIES`: Кількість повторних спроб (за замовчуванням: 3)
- `FOUNDRY_LOG_LEVEL`: Рівень журналювання (за замовчуванням: "INFO")

## Рекомендовані практики

1. **Керування підключеннями**: Повторно використовуйте HTTP-підключення для підвищення продуктивності
2. **Обробка помилок**: Реалізуйте належну логіку повторних спроб з експоненційною затримкою
3. **Моніторинг ресурсів**: Відстежуйте використання пам’яті моделями та їхню продуктивність
4. **Безпека**: Використовуйте належну автентифікацію навіть для локальних служб
5. **Тестування**: Додавайте як модульні, так і інтеграційні тести

## Усунення несправностей

### Поширені проблеми

**Служба не відповідає**
```bash
# The sample starts the optional service and reads its URL from manager.urls.
```

**Проблеми із завантаженням моделі**
```bash
# Inspect aliases with manager.catalog.list_models(); the sample downloads the selected alias.
```

**Помилки підключення**
- Переконайтеся, що вибраний псевдонім моделі є в каталозі SDK
- Перевірте налаштування брандмауера
- Переконайтеся, що заголовки автентифікації налаштовано належним чином

## Оптимізація продуктивності

1. **Об’єднання підключень у пул**: Використовуйте об’єкти сеансів для кількох запитів
2. **Асинхронні операції**: Використовуйте asyncio для паралельного виконання запитів
3. **Кешування**: За потреби кешуйте відповіді моделей
4. **Моніторинг**: Відстежуйте час відповіді та коригуйте час очікування

## Результати навчання

Після завершення роботи з цим зразком ви розумітимете:
- Безпосередню інтеграцію з REST API через Foundry Local
- Підходи до реалізації власного HTTP-клієнта
- Готову до використання у виробничому середовищі обробку помилок і моніторинг
- Архітектуру служби Microsoft Foundry Local
- Методи оптимізації продуктивності локальних служб ШІ

## Наступні кроки

- Ознайомтеся зі зразком 08: чат-застосунок для Windows 11
- Спробуйте зразок 09: оркестрація мультиагентної системи
- Вивчіть зразок 10: інтеграція Foundry Local як інструментів

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->