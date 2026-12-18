# Пример 01: Брзо ћаскање помоћу OpenAI SDK-а

Једноставан пример ћаскања који показује како да користите OpenAI SDK са Microsoft Foundry Local за локално закључивање помоћу вештачке интелигенције.

## Преглед

Овај пример показује како да:
- користите OpenAI Python SDK са Foundry Local
- рукујете и Azure OpenAI и локалним конфигурацијама Foundry-а
- примените исправно руковање грешкама и резервне стратегије
- користите FoundryLocalManager за управљање услугом

## Предуслови

- **Foundry Local**: Инсталиран и доступан у PATH-у
- **Python**: 3.11–3.13 (дељене Module08 зависности)
- **Модел**: псеудоним модела доступан у Foundry Local (подразумевано: `qwen3-0.6b`)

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

3. **Изаберите модел (опционално):** подесите `MODEL` на псеудоним из каталога Foundry Local. SDK га преузима и учитава.

## Употреба

### Foundry Local (Подразумевано)

```cmd
# Using FoundryLocalManager (recommended)
python samples\01\chat_quickstart.py "Explain what Foundry Local is"

# Select another catalog alias
set MODEL=qwen2.5-0.5b
python samples\01\chat_quickstart.py "Write a welcome message"
```

### Azure OpenAI

Путања у облаку користи општедоступни API Microsoft Foundry Models v1 на
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; подешавање датиране верзије API-ја није потребно.

```cmd
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\01\chat_quickstart.py "Hello from Azure OpenAI"
```

## Функционалности кода

### Интеграција са FoundryLocalManager-ом

Пример користи званични Foundry Local SDK за исправно управљање услугом:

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

### Руковање грешкама

Пример приказује грешке при учитавању модела и слању захтева. Azure OpenAI остаје доступан када су конфигурисани његова крајња тачка и кључ.

## Променљиве окружења

| Променљива | Опис | Подразумевано | Обавезно |
|----------|-------------|---------|----------|
| `MODEL` | Псеудоним Foundry Local-а или назив Azure примене | `qwen3-0.6b` | Не |
| `AZURE_OPENAI_ENDPOINT` | Крајња тачка Azure OpenAI ресурса, без `/openai/v1/` | - | За Azure |
| `AZURE_OPENAI_API_KEY` | API кључ Azure OpenAI-а | - | За Azure |

## Решавање проблема

### Уобичајени проблеми

1. **Грешка при увозу SDK-а:** инсталирајте фиксиране Module08 зависности.

2. **Веза је одбијена:**
   - Проверите да ли је изабрани псеудоним каталога доступан и да ли је локално окружење за извршавање инсталирано.

3. **Модел није пронађен:**
   - Излистајте доступне моделе: `foundry model ls`
   - Проверите псеудоним помоћу `manager.catalog.list_models()` и поново покушајте са преузимањем.

### Провера

```cmd
# The SDK starts the optional HTTP service and discovers its URL.
```

## Референце

- [Документација за Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [OpenAI Python SDK](https://github.com/openai/openai-python)
- [Foundry Local на GitHub-у](https://github.com/microsoft/Foundry-Local)
- [Референца за API компатибилан са OpenAI-јем](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->