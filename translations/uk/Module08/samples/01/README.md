# Приклад 01: швидкий чат через OpenAI SDK

Простий приклад чату, який демонструє використання OpenAI SDK із Microsoft Foundry Local для локального виконання ШІ.

## Огляд

У цьому прикладі показано, як:
- використовувати OpenAI Python SDK із Foundry Local
- обробляти конфігурації Azure OpenAI та локального Foundry
- реалізувати належну обробку помилок і стратегії резервного перемикання
- використовувати FoundryLocalManager для керування службою

## Попередні вимоги

- **Foundry Local**: Установлено та доступно в PATH
- **Python**: 3.11–3.13 (спільні вимоги Module08)
- **Модель**: Псевдонім моделі, доступний у Foundry Local (за замовчуванням: `qwen3-0.6b`)

## Установлення

1. **Налаштуйте середовище Python:**
   ```cmd
   cd Module08
   py -m venv .venv
   .venv\Scripts\activate
   ```

2. **Установіть залежності:**
   ```cmd
   pip install -r requirements.txt
   ```

3. **Виберіть модель (необов’язково):** встановіть `MODEL` на псевдонім каталогу Foundry Local. SDK завантажить і завантажить її.

## Використання

### Foundry Local (За замовчуванням)

```cmd
# Using FoundryLocalManager (recommended)
python samples\01\chat_quickstart.py "Explain what Foundry Local is"

# Select another catalog alias
set MODEL=qwen2.5-0.5b
python samples\01\chat_quickstart.py "Write a welcome message"
```

### Azure OpenAI

У хмарному режимі використовується загальнодоступний API Microsoft Foundry Models v1 за адресою
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; налаштовувати датовану версію API не потрібно.

```cmd
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\01\chat_quickstart.py "Hello from Azure OpenAI"
```

## Особливості коду

### Інтеграція FoundryLocalManager

У прикладі використовується офіційний SDK Foundry Local для належного керування службою:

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

### Обробка помилок

У прикладі повідомляється про помилки завантаження моделі та запитів. Azure OpenAI залишається доступним, якщо налаштовано його кінцеву точку й ключ.

## Змінні середовища

| Змінна | Опис | За замовчуванням | Обов’язково |
|----------|-------------|---------|----------|
| `MODEL` | Псевдонім Foundry Local або ім’я розгортання Azure | `qwen3-0.6b` | Ні |
| `AZURE_OPENAI_ENDPOINT` | Кінцева точка ресурсу Azure OpenAI, без `/openai/v1/` | - | Для Azure |
| `AZURE_OPENAI_API_KEY` | Ключ API Azure OpenAI | - | Для Azure |

## Усунення несправностей

### Поширені проблеми

1. **Помилка імпорту SDK:** установіть зафіксовані вимоги Module08.

2. **Відмовлено в підключенні:**
   - Переконайтеся, що вибраний псевдонім каталогу доступний, а локальне середовище виконання встановлено.

3. **Модель не знайдено:**
   - Перегляньте список доступних моделей: `foundry model ls`
   - Перевірте псевдонім за допомогою `manager.catalog.list_models()` і повторіть спробу завантаження.

### Перевірка

```cmd
# The SDK starts the optional HTTP service and discovers its URL.
```

## Посилання

- [Документація Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [OpenAI Python SDK](https://github.com/openai/openai-python)
- [GitHub Foundry Local](https://github.com/microsoft/Foundry-Local)
- [Довідник API, сумісного з OpenAI](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->