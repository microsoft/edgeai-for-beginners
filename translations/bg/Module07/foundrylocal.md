# Foundry Local за Windows и Mac

Това ръководство ще ви помогне да инсталирате, стартирате и интегрирате Microsoft Foundry Local в Windows и Mac. Всички стъпки и команди са проверени спрямо документацията на Microsoft Learn.

- Първи стъпки: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- Архитектура: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- Справочник за CLI: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- Интегриране на SDK: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- Компилиране на модели HF (BYOM): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models
- Windows AI: локално или в облака: https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers

## 1) Инсталиране / Надстройване в Windows

- Инсталиране:
```cmd
winget install Microsoft.FoundryLocal
```
- Надстройване:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```
- Проверка на версията:
```cmd
foundry --version
```
     
**Инсталиране / Mac**

**macOS**: 
Отворете терминал и изпълнете следната команда:
```bash
   brew tap microsoft/foundrylocal
   brew install foundrylocal
```

## 2) Основи на CLI (Три категории)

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

Бележки:
- Услугата предоставя REST API, съвместим с OpenAI. Портът на крайната точка се задава динамично; използвайте `foundry server status` за да го откриете.
- За удобство използвайте SDK; когато се поддържа, те автоматично откриват крайната точка.
- За Windows Foundry Local v2.5.0 псевдонимът за малък чат `qwen3-0.6b` се преобразува в `qwen3-0.6b-generic-cpu:4`. Използвайте псевдонима с CLI, а разрешения идентификатор на вариант — в заявките, съвместими с OpenAI. Записите в каталога и достъпните варианти зависят от устройството, хардуера и наличността в каталога; проверете `foundry model list` на целевата машина.
- Вижте [бележките към изданието Foundry Local v2.5.0](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0), [кратките ръководства за SDK v2.5.0](https://github.com/microsoft/foundry-local/blob/releases/rel-2.5.0/README.md), както и [актуалния справочник за SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current).

## 3) Откриване на локалната крайна точка (Динамичен порт)

Foundry Local задава динамичен порт при всяко стартиране на услугата:
```cmd
foundry server status
```
Използвайте посоченото `http://localhost:<PORT>` като свой `base_url` с пътища, съвместими с OpenAI (например, `/v1/chat/completions`).

## 4) Бърз тест чрез SDK за Python на OpenAI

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
Справочни материали:
- Интегриране на SDK: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

## 5) Използване на собствен модел (Компилиране с Olive)

Ако ви е необходим модел, който не е в каталога, компилирайте го до ONNX за Foundry Local с помощта на Olive.

Общ работен процес (вижте документацията за стъпките):
```cmd
foundry cache cd models
foundry cache list
foundry run qwen3-0.6b
```
Документация:
- Компилиране на BYOM: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## 6) Отстраняване на неизправности

- Проверете състоянието на услугата и журналите:
```cmd
foundry server status
foundry status
```
- Изчистете или преместете кеша:
```cmd
foundry cache list
foundry cache remove <model>
foundry cache cd <path>
```
- Актуализирайте до най-новата предварителна версия:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```

## 7) Свързани теми за Windows Developer Experience

- Възможности за използване на ИИ локално или в облака в Windows, включително Foundry Local и Windows ML:
  https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers
- AI Toolkit за VS Code с Foundry Local (използвайте `foundry server status` за да получите URL адреса на крайната точка за чат):
  https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture#key-components

[Следващо: Windows Developer](./windowdeveloper.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->