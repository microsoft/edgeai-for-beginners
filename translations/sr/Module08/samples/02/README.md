# Пример 02: интеграција OpenAI SDK-а

Приказује напредну интеграцију са OpenAI Python SDK-ом, уз подршку за Microsoft Foundry Local и Azure OpenAI, стриминг одговоре и правилно руковање грешкама.

## Преглед

Овај пример приказује:
- Једноставно пребацивање између Foundry Local-а и Azure OpenAI-а
- Стриминг допуна ћаскања за боље корисничко искуство
- Правилну употребу FoundryLocalManager SDK-а
- Робусно руковање грешкама и резервне механизме
- Обрасце кода спремне за продукциону употребу

Путања Azure cloud услуге користи GA Microsoft Foundry Models v1 API. Подесите
крајњу тачку ресурса без путање; пример додаје `/openai/v1/` и не захтева
подешавање `api-version` у том подешавању.

## Предуслови

- **Foundry Local**: Инсталиран (SDK учитава изабрани модел и може да покрене опциону HTTP услугу)
- **Python**: 3.11–3.13 са заједничким захтевима за Module08 и OpenAI SDK-ом
- **Azure OpenAI**: Важећа крајња тачка и API кључ (за закључивање у облаку)

## Инсталација

1. **Подесите Python окружење:**
   ```cmd
   cd Module08
   py -m venv .venv
   .venv\Scripts\activate
   ```

2. **Инсталирајте зависности:**
   ```cmd
   pip install -r requirements.txt
   ```

3. **Изаберите локални модел (опционо):** подесите `MODEL` на алијас из каталога; подразумевана вредност је `qwen3-0.6b`.

Пример стриминга приказује упозорење када модел не врати видљив текст или достигне ограничење
излазних токена. Успешан HTTP одговор не значи увек да је одговор довршен.
За подразумевани Foundry Local Qwen3 модел, брзи почетак додаје документовани
`/no_think` прекидач и користи најмање 512 излазних токена како би кратка демонстрација имала довољно простора
за видљив текст. Остали добављачи и алијаси модела задржавају постојећа подешавања.

## Сценарији употребе

### Foundry Local (Подразумевано)

**Опција 1: Коришћење FoundryLocalManager-а (Препоручено)**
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

### Образац фабрике клијената

Пример користи образац фабрике за креирање одговарајућих клијената:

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

### Стриминг одговори

Пример приказује стриминг за генерисање одговора у реалном времену:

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

## Променљиве окружења

### Конфигурација Foundry Local-а

| Променљива | Опис | Подразумевано | Обавезно |
|----------|-------------|---------|----------|
| `MODEL` | Алијас услуге Foundry Local или назив Azure примене | `qwen3-0.6b` | Не |

### Конфигурација Azure OpenAI-а

| Променљива | Опис | Подразумевано | Обавезно |
|----------|-------------|---------|----------|
| `AZURE_OPENAI_ENDPOINT` | Крајња тачка ресурса Azure OpenAI-а | - | Да |
| `AZURE_OPENAI_API_KEY` | API кључ за Azure OpenAI | - | Да |
| `MODEL` | Назив Azure примене | `your-deployment-name` | Да |

## Напредне функције

### Аутоматско откривање услуге

Пример аутоматски открива одговарајућу услугу на основу променљивих окружења:

1. **Azure режим**: Ако су `AZURE_OPENAI_ENDPOINT` и `AZURE_OPENAI_API_KEY` подешени
2. **Foundry Local**: Користи се подразумевано када Azure акредитиви нису конфигурисани

### Руковање грешкама

- Јасне поруке о грешкама за решавање проблема
- Јасне поруке о грешкама за решавање проблема
- Правилно руковање изузецима при проблемима са мрежом
- Провера обавезних променљивих окружења

## Разматрања о перформансама

### Компромиси између локалног рада и рада у облаку

**Предности услуге Foundry Local:**
- ✅ Нема трошкова за API
- ✅ Приватност података (подаци не напуштају уређај)
- ✅ Мало кашњење код подржаних модела
- ✅ Ради ван мреже

**Предности услуге Azure OpenAI:**
- ✅ Приступ најновијим великим моделима
- ✅ Већа пропусност
- ✅ Нису потребни локални рачунарски ресурси
- ✅ SLA пословног нивоа

## Решавање проблема

### Уобичајени проблеми

1. **Грешка при увозу SDK-а:**
   ```cmd
   pip install foundry-local-sdk
   ```

2. **Грешке при Azure аутентификацији:**
   ```cmd
   # Verify your endpoint format
   echo %AZURE_OPENAI_ENDPOINT%
   # Should be: https://your-resource.openai.azure.com
   ```

3. **Модел није доступан:**
   ```cmd
   # For Azure OpenAI
   # Check your deployment name in Azure Portal
   ```

### Провере исправности

```cmd
# Foundry Local starts its optional HTTP service through the Python SDK.

# Azure OpenAI
curl -H "api-key: %AZURE_OPENAI_API_KEY%" "%AZURE_OPENAI_ENDPOINT%/openai/v1/models"
```

## Следећи кораци

- **Пример 03**: Откривање модела и поређење перформанси
- **Пример 04**: Израда RAG апликације у Chainlit-у
- **Пример 05**: Оркестрација више агената
- **Пример 06**: Усмеравање модела као алата

## Референце

- [Azure OpenAI документација](https://learn.microsoft.com/azure/ai-services/openai/)
- [Животни циклус Microsoft Foundry Models v1 API-ја](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [Референца за Foundry Local SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [OpenAI Python SDK документација](https://github.com/openai/openai-python)
- [Водич за стриминг допуна](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->