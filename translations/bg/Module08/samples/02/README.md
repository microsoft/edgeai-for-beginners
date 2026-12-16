# Пример 02: Интеграция с OpenAI SDK

Показва усъвършенствана интеграция с OpenAI Python SDK с поддръжка както на Microsoft Foundry Local, така и на Azure OpenAI, включително поточни отговори и правилна обработка на грешки.

## Общ преглед

Този пример демонстрира:
- Безпроблемно превключване между Foundry Local и Azure OpenAI
- Поточни завършвания на чат за по-добро потребителско изживяване
- Правилно използване на SDK на FoundryLocalManager
- Надеждна обработка на грешки и механизми за резервен вариант
- Готови за продукционна среда програмни шаблони

Пътят през облака Azure използва GA API на Microsoft Foundry Models v1. Задайте
крайната точка на ресурса без път; примерното приложение добавя `/openai/v1/` и не
изисква настройка за `api-version` настройка.

## Предварителни изисквания

- **Foundry Local**: Инсталиран (SDK зарежда избрания модел и може да стартира незадължителната HTTP услуга)
- **Python**: 3.11–3.13 със споделените изисквания на Module08 и OpenAI SDK
- **Azure OpenAI**: Валидна крайна точка и API ключ (за облачно изпълнение на инференция)

## Инсталиране

1. **Настройване на средата на Python:**
   ```cmd
   cd Module08
   py -m venv .venv
   .venv\Scripts\activate
   ```

2. **Инсталиране на зависимостите:**
   ```cmd
   pip install -r requirements.txt
   ```

3. **Избор на локален модел (незадължително):** задайте `MODEL` на псевдоним от каталога; стойността по подразбиране е `qwen3-0.6b`.

Примерът с поточно предаване предупреждава, когато моделът не връща видим текст или достигне ограничението си за
изход. Успешният HTTP отговор невинаги означава, че отговорът е завършен.
При модела Qwen3 на Foundry Local по подразбиране, бързото начало добавя документирания
`/no_think` параметър и използва поне 512 токена за изход, за да има достатъчно място за
видим текст в кратката демонстрация. Другите доставчици и псевдоними на модели запазват съществуващите си настройки.

## Сценарии на използване

### Foundry Local (По подразбиране)

**Вариант 1: Използване на FoundryLocalManager (Препоръчително)**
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

## Архитектура на кода

### Шаблон за фабрика на клиенти

Примерът използва шаблон за фабрика, за да създава подходящи клиенти:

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

### Поточни отговори

Примерът демонстрира поточно предаване за генериране на отговори в реално време:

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

## Променливи на средата

### Конфигурация на Foundry Local

| Променлива | Описание | По подразбиране | Задължително |
|----------|-------------|---------|----------|
| `MODEL` | Псевдоним на Foundry Local или име на внедряване в Azure | `qwen3-0.6b` | Не |

### Конфигурация на Azure OpenAI

| Променлива | Описание | По подразбиране | Задължително |
|----------|-------------|---------|----------|
| `AZURE_OPENAI_ENDPOINT` | Крайна точка на ресурса Azure OpenAI | - | Да |
| `AZURE_OPENAI_API_KEY` | API ключ на Azure OpenAI | - | Да |
| `MODEL` | Име на внедряване в Azure | `your-deployment-name` | Да |

## Разширени функции

### Автоматично откриване на услуги

Примерът автоматично открива подходящата услуга въз основа на променливите на средата:

1. **Режим Azure**: Ако `AZURE_OPENAI_ENDPOINT` и `AZURE_OPENAI_API_KEY` са зададени
2. **Foundry Local**: Използва се по подразбиране, когато идентификационните данни на Azure не са конфигурирани

### Обработка на грешки

- Ясни съобщения за грешки при отстраняване на неизправности
- Ясни съобщения за грешки при отстраняване на неизправности
- Правилна обработка на изключения при мрежови проблеми
- Проверка на задължителните променливи на средата

## Съображения за производителността

### Компромиси между локална и облачна среда

**Предимства на Foundry Local:**
- ✅ Няма разходи за API
- ✅ Поверителност на данните (не напускат устройството)
- ✅ Ниска латентност при поддържаните модели
- ✅ Работи офлайн

**Предимства на Azure OpenAI:**
- ✅ Достъп до най-новите големи модели
- ✅ По-висока пропускателна способност
- ✅ Не са необходими локални изчислителни ресурси
- ✅ SLA от корпоративен клас

## Отстраняване на неизправности

### Често срещани проблеми

1. **Грешка при импортиране на SDK:**
   ```cmd
   pip install foundry-local-sdk
   ```

2. **Грешки при удостоверяване в Azure:**
   ```cmd
   # Verify your endpoint format
   echo %AZURE_OPENAI_ENDPOINT%
   # Should be: https://your-resource.openai.azure.com
   ```

3. **Моделът не е наличен:**
   ```cmd
   # For Azure OpenAI
   # Check your deployment name in Azure Portal
   ```

### Проверки на състоянието

```cmd
# Foundry Local starts its optional HTTP service through the Python SDK.

# Azure OpenAI
curl -H "api-key: %AZURE_OPENAI_API_KEY%" "%AZURE_OPENAI_ENDPOINT%/openai/v1/models"
```

## Следващи стъпки

- **Пример 03**: Откриване и сравнително тестване на модели
- **Пример 04**: Създаване на RAG приложение с Chainlit
- **Пример 05**: Оркестрация на множество агенти
- **Пример 06**: Маршрутизиране на модели като инструменти

## Източници

- [Документация за Azure OpenAI](https://learn.microsoft.com/azure/ai-services/openai/)
- [Жизнен цикъл на API на Microsoft Foundry Models v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [Справочник за Foundry Local SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [Документация за OpenAI Python SDK](https://github.com/openai/openai-python)
- [Ръководство за поточно предаване на завършвания](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->