# Foundry Local у Windows і Mac

Цей посібник допоможе встановити, запустити й інтегрувати Microsoft Foundry Local у Windows і Mac. Усі кроки й команди перевірено за документацією Microsoft Learn.

- Початок роботи: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- Архітектура: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- Довідник CLI: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- Інтеграція SDK: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- Компіляція моделей HF (BYOM): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models
- Windows AI: локально чи в хмарі: https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers

## 1) Встановлення / Оновлення у Windows

- Встановлення:
```cmd
winget install Microsoft.FoundryLocal
```
- Оновлення:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```
- Перевірка версії:
```cmd
foundry --version
```
     
**Встановлення / Mac**

**macOS**: 
Відкрийте термінал і виконайте таку команду:
```bash
   brew tap microsoft/foundrylocal
   brew install foundrylocal
```

## 2) Основи CLI (Три категорії)

- Модель:
```cmd
foundry model --help
foundry model list
foundry run qwen3-0.6b
```
- Служба:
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

Примітки:
- Служба надає REST API, сумісний з OpenAI. Порт кінцевої точки призначається динамічно; скористайтеся `foundry server status` щоб визначити його.
- Для зручності використовуйте SDK; там, де це підтримується, вони автоматично визначають кінцеву точку.
- У Foundry Local v2.5.0 для Windows невеликий псевдонім чату `qwen3-0.6b` відповідає `qwen3-0.6b-generic-cpu:4`. Використовуйте псевдонім із CLI, а визначений ідентифікатор варіанта — у запитах, сумісних з OpenAI. Записи каталогу й доступні варіанти залежать від пристрою, апаратного забезпечення та доступності каталогу; перевірте `foundry model list` на цільовому комп’ютері.
- Див. [нотатки до випуску Foundry Local v2.5.0](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0), [короткі посібники з SDK для v2.5.0](https://github.com/microsoft/foundry-local/blob/releases/rel-2.5.0/README.md), а також [актуальну довідку SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current).

## 3) Визначення локальної кінцевої точки (Динамічний порт)

Foundry Local призначає динамічний порт щоразу, коли запускається служба:
```cmd
foundry server status
```
Використовуйте вказаний `http://localhost:<PORT>` як свій `base_url` для шляхів, сумісних з OpenAI (наприклад, `/v1/chat/completions`).

## 4) Швидкий тест за допомогою OpenAI Python SDK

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
Джерела:
- Інтеграція SDK: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

## 5) Використання власної моделі (Компіляція за допомогою Olive)

Якщо потрібна модель, якої немає в каталозі, скомпілюйте її в ONNX для Foundry Local за допомогою Olive.

Загальний процес (див. документацію з інструкціями):
```cmd
foundry cache cd models
foundry cache list
foundry run qwen3-0.6b
```
Документація:
- Компіляція BYOM: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## 6) Усунення несправностей

- Перевірте стан служби та журнали:
```cmd
foundry server status
foundry status
```
- Очистьте кеш або перемістіть його:
```cmd
foundry cache list
foundry cache remove <model>
foundry cache cd <path>
```
- Оновіть до останньої попередньої версії:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```

## 7) Пов’язані можливості Windows для розробників

- Варіанти локального ШІ та хмарного ШІ у Windows, зокрема Foundry Local і Windows ML:
  https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers
- VS Code AI Toolkit із Foundry Local (використайте `foundry server status` щоб отримати URL-адресу кінцевої точки чату):
  https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture#key-components

[Далі для розробників Windows](./windowdeveloper.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->