# Пример 02: интеграция с OpenAI SDK

Демонстрирует расширенную интеграцию с OpenAI Python SDK с поддержкой Microsoft Foundry Local и Azure OpenAI, потоковой передачей ответов и корректной обработкой ошибок.

## Обзор

В этом примере показаны:
- Простое переключение между Foundry Local и Azure OpenAI
- Потоковая передача завершений чата для повышения удобства пользователей
- Корректное использование SDK FoundryLocalManager
- Надёжная обработка ошибок и механизмы резервного переключения
- Шаблоны кода, готовые к использованию в рабочей среде

В пути Azure cloud используется общедоступный API Microsoft Foundry Models v1. Задайте
конечную точку ресурса без пути; пример добавляет `/openai/v1/` и не
требует параметр `api-version` в настройках.

## Предварительные требования

- **Foundry Local**: Установлен (SDK загружает выбранную модель и может запустить необязательную HTTP-службу)
- **Python**: версии 3.11–3.13, общие зависимости Module08 и OpenAI SDK
- **Azure OpenAI**: Действительная конечная точка и ключ API (для облачного вывода)

## Установка

1. **Настройте среду Python:**
   ```cmd
   cd Module08
   py -m venv .venv
   .venv\Scripts\activate
   ```

2. **Установите зависимости:**
   ```cmd
   pip install -r requirements.txt
   ```

3. **Выберите локальную модель (необязательно):** задайте `MODEL` как псевдоним из каталога; по умолчанию используется `qwen3-0.6b`.

В примере потоковой передачи выводится предупреждение, если модель не возвращает видимый текст или достигает предела
вывода. Успешный ответ HTTP не всегда означает, что ответ завершён.
Для используемой по умолчанию модели Foundry Local Qwen3 инструкция по быстрому запуску добавляет документированный
`/no_think` параметр и задаёт не менее 512 токенов вывода, чтобы короткая демонстрация могла показать
видимый текст. Для других поставщиков и псевдонимов моделей сохраняются существующие настройки.

## Сценарии использования

### Foundry Local (По умолчанию)

**Вариант 1: использование FoundryLocalManager (Рекомендуется)**
```cmd
# Automatic service discovery and model management
set MODEL=qwen3-0.6b
python samples\02\sdk_quickstart.py
```

### Azure OpenAI

```cmd
# Azure OpenAI configuration
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\02\sdk_quickstart.py
```

## Архитектура кода

### Шаблон фабрики клиентов

В примере используется шаблон фабрики для создания соответствующих клиентов:

```python
def create_foundry_client():
    """Load a local model and create its OpenAI-compatible client."""
    alias = os.environ.get("MODEL", "qwen3-0.6b")
    FoundryLocalManager.initialize(Configuration(app_name="edgeai-sample-02"))
    manager = FoundryLocalManager.instance
    model = manager.catalog.get_model(alias)
    model.download()
    model.load()
    manager.start_web_service()
    client = OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="none")
    return client, model.id, manager, model

# After local use: client.close(); manager.stop_web_service(); model.unload(); manager.close()

def create_azure_client():
    """Create Azure OpenAI client."""
    client = OpenAI(
        base_url=f"{endpoint.rstrip('/')}/openai/v1/",
        api_key=api_key
    )
    return client, model
```

### Потоковые ответы

В примере показана потоковая передача для генерации ответов в реальном времени:

```python
stream = client.chat.completions.create(
    model=model,
    messages=[{"role": "user", "content": prompt}],
    stream=True
)

for chunk in stream:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
```

## Переменные среды

### Настройка Foundry Local

| Переменная | Описание | По умолчанию | Обязательно |
|----------|-------------|---------|----------|
| `MODEL` | Псевдоним Foundry Local или имя развертывания Azure | `qwen3-0.6b` | Нет |

### Настройка Azure OpenAI

| Переменная | Описание | По умолчанию | Обязательно |
|----------|-------------|---------|----------|
| `AZURE_OPENAI_ENDPOINT` | Конечная точка ресурса Azure OpenAI | - | Да |
| `AZURE_OPENAI_API_KEY` | Ключ API Azure OpenAI | - | Да |
| `MODEL` | Имя развертывания Azure | `your-deployment-name` | Да |

## Расширенные возможности

### Автоматическое обнаружение службы

Пример автоматически определяет подходящую службу на основе переменных среды:

1. **Режим Azure**: Если заданы `AZURE_OPENAI_ENDPOINT` и `AZURE_OPENAI_API_KEY` —
2. **Foundry Local**: Используется по умолчанию, если учётные данные Azure не настроены

### Обработка ошибок

- Понятные сообщения об ошибках для устранения неполадок
- Понятные сообщения об ошибках для устранения неполадок
- Корректная обработка исключений при проблемах с сетью
- Проверка обязательных переменных среды

## Вопросы производительности

### Компромиссы локального и облачного вариантов

**Преимущества Foundry Local:**
- ✅ Нет затрат на API
- ✅ Конфиденциальность данных (данные не покидают устройство)
- ✅ Низкая задержка для поддерживаемых моделей
- ✅ Работает без подключения к сети

**Преимущества Azure OpenAI:**
- ✅ Доступ к новейшим большим моделям
- ✅ Более высокая пропускная способность
- ✅ Не требуются локальные вычислительные ресурсы
- ✅ Соглашение об уровне обслуживания корпоративного класса

## Устранение неполадок

### Распространённые проблемы

1. **Ошибка импорта SDK:**
   ```cmd
   pip install foundry-local-sdk
   ```

2. **Ошибки аутентификации Azure:**
   ```cmd
   # Verify your endpoint format
   echo %AZURE_OPENAI_ENDPOINT%
   # Should be: https://your-resource.openai.azure.com
   ```

3. **Модель недоступна:**
   ```cmd
   # For Azure OpenAI
   # Check your deployment name in Azure Portal
   ```

### Проверки работоспособности

```cmd
# Foundry Local starts its optional HTTP service through the Python SDK.

# Azure OpenAI
curl -H "api-key: %AZURE_OPENAI_API_KEY%" "%AZURE_OPENAI_ENDPOINT%/openai/v1/models"
```

## Следующие шаги

- **Пример 03**: Обнаружение моделей и сравнительное тестирование
- **Пример 04**: Создание приложения RAG на Chainlit
- **Пример 05**: Оркестрация нескольких агентов
- **Пример 06**: Маршрутизация моделей как инструментов

## Ссылки

- [Документация Azure OpenAI](https://learn.microsoft.com/azure/ai-services/openai/)
- [Жизненный цикл API Microsoft Foundry Models v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [Справочник по Foundry Local SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [Документация OpenAI Python SDK](https://github.com/openai/openai-python)
- [Руководство по потоковой передаче завершений](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->