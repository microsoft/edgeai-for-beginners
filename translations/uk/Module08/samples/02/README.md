# Приклад 02: інтеграція з OpenAI SDK

Демонструє розширену інтеграцію з OpenAI Python SDK із підтримкою Microsoft Foundry Local і Azure OpenAI, потоковими відповідями та належною обробкою помилок.

## Огляд

У цьому прикладі показано:
- Легке перемикання між Foundry Local і Azure OpenAI
- Потокове генерування відповідей у чаті для зручності користувачів
- Належне використання SDK FoundryLocalManager
- Надійна обробка помилок і механізми резервного перемикання
- Шаблони коду, готові до використання у виробничому середовищі

У хмарному сценарії Azure використовується загальнодоступна версія API Microsoft Foundry Models v1. Укажіть
кінцеву точку ресурсу без шляху; приклад додає `/openai/v1/` і не
вимагає `api-version` параметра.

## Попередні вимоги

- **Foundry Local**: Встановлено (SDK завантажує вибрану модель і може запустити додаткову службу HTTP)
- **Python**: 3.11–3.13 зі спільними залежностями Module08 і OpenAI SDK
- **Azure OpenAI**: Дійсна кінцева точка та ключ API (для хмарного виведення)

## Встановлення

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

3. **Виберіть локальну модель (необов’язково):** задайте `MODEL` як псевдонім із каталогу; за замовчуванням використовується `qwen3-0.6b`.

У прикладі потокової передачі відображається попередження, якщо модель не повертає видимого тексту або досягає ліміту
виводу. Успішна відповідь HTTP не завжди означає, що відповідь завершена.
Для стандартної моделі Foundry Local Qwen3 у швидкому старті додається задокументований
`/no_think` параметр і використовується щонайменше 512 токенів виводу, щоб у короткій демонстрації було достатньо місця
для видимого тексту. Інші постачальники та псевдоніми моделей зберігають наявні налаштування.

## Сценарії використання

### Foundry Local (За замовчуванням)

**Варіант 1: використання FoundryLocalManager (Рекомендовано)**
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

## Архітектура коду

### Шаблон фабрики клієнтів

У прикладі використовується шаблон фабрики для створення відповідних клієнтів:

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

### Потокові відповіді

У прикладі демонструється потокова передача для генерування відповідей у реальному часі:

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

## Змінні середовища

### Конфігурація Foundry Local

| Змінна | Опис | За замовчуванням | Обов’язково |
|----------|-------------|---------|----------|
| `MODEL` | Псевдонім Foundry Local або ім’я розгортання Azure | `qwen3-0.6b` | Ні |

### Конфігурація Azure OpenAI

| Змінна | Опис | За замовчуванням | Обов’язково |
|----------|-------------|---------|----------|
| `AZURE_OPENAI_ENDPOINT` | Кінцева точка ресурсу Azure OpenAI | - | Так |
| `AZURE_OPENAI_API_KEY` | Ключ API Azure OpenAI | - | Так |
| `MODEL` | Ім’я розгортання Azure | `your-deployment-name` | Так |

## Розширені функції

### Автоматичне виявлення служб

Приклад автоматично визначає відповідну службу на основі змінних середовища:

1. **Режим Azure**: Якщо задано `AZURE_OPENAI_ENDPOINT` і `AZURE_OPENAI_API_KEY` увімкнено
2. **Foundry Local**: Використовується за замовчуванням, якщо облікові дані Azure не налаштовано

### Обробка помилок

- Зрозумілі повідомлення про помилки для усунення несправностей
- Зрозумілі повідомлення про помилки для усунення несправностей
- Належна обробка винятків у разі проблем із мережею
- Перевірка обов’язкових змінних середовища

## Міркування щодо продуктивності

### Компроміси між локальним і хмарним виконанням

**Переваги Foundry Local:**
- ✅ Відсутність витрат на API
- ✅ Конфіденційність даних (дані не залишають пристрій)
- ✅ Низька затримка для підтримуваних моделей
- ✅ Працює без підключення до мережі

**Переваги Azure OpenAI:**
- ✅ Доступ до найновіших великих моделей
- ✅ Вища пропускна здатність
- ✅ Не потрібні локальні обчислювальні ресурси
- ✅ SLA корпоративного рівня

## Усунення несправностей

### Поширені проблеми

1. **Помилка імпорту SDK:**
   ```cmd
   pip install foundry-local-sdk
   ```

2. **Помилки автентифікації Azure:**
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

### Перевірки працездатності

```cmd
# Foundry Local starts its optional HTTP service through the Python SDK.

# Azure OpenAI
curl -H "api-key: %AZURE_OPENAI_API_KEY%" "%AZURE_OPENAI_ENDPOINT%/openai/v1/models"
```

## Наступні кроки

- **Приклад 03**: Виявлення моделей і порівняльне тестування
- **Приклад 04**: Створення RAG-застосунку на Chainlit
- **Приклад 05**: Оркестрація кількох агентів
- **Приклад 06**: Маршрутизація моделей як інструментів

## Довідкові матеріали

- [Документація Azure OpenAI](https://learn.microsoft.com/azure/ai-services/openai/)
- [Життєвий цикл API Microsoft Foundry Models v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [Довідник SDK Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [Документація OpenAI Python SDK](https://github.com/openai/openai-python)
- [Посібник із потокового генерування відповідей](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->