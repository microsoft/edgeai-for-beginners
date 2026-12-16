# Пример 01: Бърз чат чрез OpenAI SDK

Опростен пример за чат, който показва как да използвате OpenAI SDK с Microsoft Foundry Local за локално изпълнение на AI модели.

## Общ преглед

Този пример показва как да:
- използвате OpenAI Python SDK с Foundry Local
- работите както с конфигурации на Azure OpenAI, така и с локални конфигурации на Foundry
- прилагате подходяща обработка на грешки и резервни стратегии
- използвате FoundryLocalManager за управление на услугата

## Предварителни изисквания

- **Foundry Local**: да е инсталиран и наличен в PATH
- **Python**: 3.11–3.13 (споделените изисквания на Module08)
- **Модел**: псевдоним на модел, наличен във Foundry Local (по подразбиране: `qwen3-0.6b`)

## Инсталиране

1. **Настройте средата на Python:**
   ```cmd
   cd Module08
   py -m venv .venv
   .venv\Scripts\activate
   ```

2. **Инсталирайте зависимостите:**
   ```cmd
   pip install -r requirements.txt
   ```

3. **Изберете модел (незадължително):** задайте `MODEL` като псевдоним от каталога на Foundry Local. SDK го изтегля и зарежда.

## Използване

### Foundry Local (По подразбиране)

```cmd
# Using FoundryLocalManager (recommended)
python samples\01\chat_quickstart.py "Explain what Foundry Local is"

# Select another catalog alias
set MODEL=qwen2.5-0.5b
python samples\01\chat_quickstart.py "Write a welcome message"
```

### Azure OpenAI

Облачният вариант използва общодостъпния API Microsoft Foundry Models v1 на
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; не е необходимо задаване на версия на API с конкретна дата.

```cmd
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\01\chat_quickstart.py "Hello from Azure OpenAI"
```

## Възможности на кода

### Интегриране с FoundryLocalManager

Примерът използва официалния SDK на Foundry Local за правилно управление на услугата:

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

### Обработка на грешки

Примерът съобщава за грешки при зареждане на модели и изпращане на заявки. Azure OpenAI остава наличен, когато са конфигурирани неговата крайна точка и ключ.

## Променливи на средата

| Променлива | Описание | По подразбиране | Задължително |
|----------|-------------|---------|----------|
| `MODEL` | Псевдоним на Foundry Local или име на внедряване в Azure | `qwen3-0.6b` | Не |
| `AZURE_OPENAI_ENDPOINT` | Крайна точка на ресурса Azure OpenAI, без `/openai/v1/` | - | За Azure |
| `AZURE_OPENAI_API_KEY` | Ключ за API на Azure OpenAI | - | За Azure |

## Отстраняване на неизправности

### Често срещани проблеми

1. **Грешка при импортиране на SDK:** инсталирайте фиксираните зависимости на Module08.

2. **Връзката е отказана:**
   - Уверете се, че избраният псевдоним от каталога е наличен и че локалната среда за изпълнение е инсталирана.

3. **Моделът не е намерен:**
   - Избройте наличните модели: `foundry model ls`
   - Проверете псевдонима с `manager.catalog.list_models()` и опитайте отново изтеглянето.

### Проверка

```cmd
# The SDK starts the optional HTTP service and discovers its URL.
```

## Справочни материали

- [Документация на Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [OpenAI Python SDK](https://github.com/openai/openai-python)
- [Foundry Local в GitHub](https://github.com/microsoft/Foundry-Local)
- [Справочник за съвместимия с OpenAI API](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->