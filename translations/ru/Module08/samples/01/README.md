# Пример 01: быстрый чат с помощью OpenAI SDK

Простой пример чата, демонстрирующий использование OpenAI SDK с Microsoft Foundry Local для локального выполнения ИИ-модели.

## Обзор

В этом примере показано, как:
- использовать OpenAI Python SDK с Foundry Local
- работать как с Azure OpenAI, так и с локальными конфигурациями Foundry
- реализовать корректную обработку ошибок и стратегии резервного переключения
- использовать FoundryLocalManager для управления сервисом

## Предварительные требования

- **Foundry Local**: Установлен и доступен через PATH
- **Python**: 3.11–3.13 (общие требования Module08)
- **Модель**: Псевдоним модели, доступный в Foundry Local (по умолчанию: `qwen3-0.6b`)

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

3. **Выберите модель (необязательно):** установить `MODEL` на псевдоним из каталога Foundry Local. SDK загружает и запускает модель.

## Использование

### Foundry Local (По умолчанию)

```cmd
# Using FoundryLocalManager (recommended)
python samples\01\chat_quickstart.py "Explain what Foundry Local is"

# Select another catalog alias
set MODEL=qwen2.5-0.5b
python samples\01\chat_quickstart.py "Write a welcome message"
```

### Azure OpenAI

Для облачной работы используется общедоступный API Microsoft Foundry Models v1 по адресу
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; указывать версию API с датой не требуется.

```cmd
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\01\chat_quickstart.py "Hello from Azure OpenAI"
```

## Особенности кода

### Интеграция с FoundryLocalManager

В примере используется официальный SDK Foundry Local для корректного управления сервисом:

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

# Initialize Foundry Local
FoundryLocalManager.initialize(Configuration(app_name="edgeai-sample-01"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen3-0.6b")
model.download()
model.load()
manager.start_web_service()
client = OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="none")
# After use: client.close(); manager.stop_web_service(); model.unload(); manager.close()
```

### Обработка ошибок

В примере сообщается об ошибках загрузки модели и выполнения запросов. Azure OpenAI по-прежнему доступен, если настроены его конечная точка и ключ.

## Переменные среды

| Переменная | Описание | Значение по умолчанию | Обязательный |
|----------|-------------|---------|----------|
| `MODEL` | Псевдоним Foundry Local или имя развертывания Azure | `qwen3-0.6b` | Нет |
| `AZURE_OPENAI_ENDPOINT` | Конечная точка ресурса Azure OpenAI, без `/openai/v1/` | - | Для Azure |
| `AZURE_OPENAI_API_KEY` | Ключ API Azure OpenAI | - | Для Azure |

## Устранение неполадок

### Распространенные проблемы

1. **Ошибка импорта SDK:** установите зафиксированные версии зависимостей Module08.

2. **Отказано в подключении:**
   - Убедитесь, что выбранный псевдоним каталога доступен, а локальная среда выполнения установлена.

3. **Модель не найдена:**
   - Выведите список доступных моделей: `foundry model ls`
   - Проверьте псевдоним с помощью `manager.catalog.list_models()` и повторите загрузку.

### Проверка

```cmd
# The SDK starts the optional HTTP service and discovers its URL.
```

## Ссылки

- [Документация Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [OpenAI Python SDK](https://github.com/openai/openai-python)
- [Foundry Local на GitHub](https://github.com/microsoft/Foundry-Local)
- [Справочник по API, совместимому с OpenAI](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->