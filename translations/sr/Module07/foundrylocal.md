# Foundry Local на Windows-у и Mac-у

Овај водич вам помаже да инсталирате, покренете и интегришете Microsoft Foundry Local на Windows-у и Mac-у. Сви кораци и команде проверени су у документацији Microsoft Learn.

- Почетак: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- Архитектура: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- Референца за CLI: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- Интеграција SDK-ова: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- Компилирање HF модела (BYOM): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models
- Windows AI: локално или у облаку: https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers

## 1) Инсталација / Надоградња на Windows-у

- Инсталација:
```cmd
winget install Microsoft.FoundryLocal
```
- Надоградња:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```
- Провера верзије:
```cmd
foundry --version
```
     
**Инсталација / Mac**

**MacOS**: 
Отворите терминал и покрените следећу команду:
```bash
   brew tap microsoft/foundrylocal
   brew install foundrylocal
```

## 2) Основе CLI-ја (Три категорије)

- Модел:
```cmd
foundry model --help
foundry model list
foundry run qwen3-0.6b
```
- Услуга:
```cmd
foundry server --help
foundry server status
foundry status
```
- Кеш:
```cmd
foundry cache --help
foundry cache list
```

Напомене:
- Услуга излаже REST API компатибилан са OpenAI-јем. Порт крајње тачке се додељује динамички; користите `foundry server status` да бисте га открили.
- Користите SDK-ове ради лакшег рада; они аутоматски откривају крајњу тачку тамо где је то подржано.
- За Windows Foundry Local v2.5.0, алијас small-chat `qwen3-0.6b` се разрешава у `qwen3-0.6b-generic-cpu:4`. Користите алијас са CLI-јем, а разрешени ID варијанте у захтевима компатибилним са OpenAI-јем. Ставке у каталогу и доступне варијанте зависе од уређаја, хардвера и доступности каталога; проверите `foundry model list` на циљном рачунару.
- Погледајте [напомене о издању Foundry Local v2.5.0](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0), [брзи почетак за SDK v2.5.0](https://github.com/microsoft/foundry-local/blob/releases/rel-2.5.0/README.md), као и [актуелну референцу за SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current).

## 3) Откривање локалне крајње тачке (Динамички порт)

Foundry Local додељује динамички порт сваки пут када се услуга покрене:
```cmd
foundry server status
```
Користите приказани `http://localhost:<PORT>` као свој `base_url` са путањама компатибилним са OpenAI-јем (на пример, `/v1/chat/completions`).

## 4) Брзи тест помоћу OpenAI Python SDK-а

```cmd
set BASE_URL=http://localhost:PORT
python - <<PY
from openai import OpenAI
client = OpenAI(base_url="%BASE_URL%/v1", api_key="")
resp = client.chat.completions.create(
    model="qwen3-0.6b-generic-cpu:4",
    messages=[{"role":"user","content":"Say hello from Foundry Local."}],
    max_tokens=64,
)
print(resp.choices[0].message.content)
PY
```
Референце:
- Интеграција SDK-а: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

## 5) Користите сопствени модел (Компилирање помоћу Olive-а)

Ако вам је потребан модел који није у каталогу, компилирајте га у ONNX за Foundry Local помоћу Olive-а.

Ток рада на високом нивоу (погледајте документацију за кораке):
```cmd
foundry cache cd models
foundry cache list
foundry run qwen3-0.6b
```
Документација:
- Компилирање BYOM-а: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## 6) Решавање проблема

- Проверите статус услуге и евиденције:
```cmd
foundry server status
foundry status
```
- Обришите или преместите кеш:
```cmd
foundry cache list
foundry cache remove <model>
foundry cache cd <path>
```
- Ажурирајте на најновију верзију за преглед:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```

## 7) Повезано са Windows Developer Experience

- Избор локалне вештачке интелигенције или вештачке интелигенције у облаку за Windows, укључујући Foundry Local и Windows ML:
  https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers
- VS Code AI Toolkit са Foundry Local-ом (користите `foundry server status` да бисте добили URL крајње тачке за ћаскање):
  https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture#key-components

[Следеће: Windows Developer](./windowdeveloper.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->