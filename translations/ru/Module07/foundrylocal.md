# Foundry Local в Windows и Mac

Это руководство поможет установить и запустить Microsoft Foundry Local в Windows и Mac, а также интегрировать его. Все шаги и команды сверены с документацией Microsoft Learn.

- Начало работы: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- Архитектура: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- Справочник по CLI: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- Интеграция SDK: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- Компиляция моделей HF (BYOM): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models
- Windows AI: локально или в облаке: https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers

## 1) Установка / Обновление в Windows

- Установка:
```cmd
winget install Microsoft.FoundryLocal
```
- Обновление:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```
- Проверка версии:
```cmd
foundry --version
```
     
**Установка / Mac**

**macOS**: 
Откройте терминал и выполните следующую команду:
```bash
   brew tap microsoft/foundrylocal
   brew install foundrylocal
```

## 2) Основы CLI (Три категории)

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
- Кэш:
```cmd
foundry cache --help
foundry cache list
```

Примечания:
- Служба предоставляет REST API, совместимый с OpenAI. Порт конечной точки назначается динамически; используйте `foundry server status` чтобы узнать его.
- Для удобства используйте SDK: там, где это поддерживается, они автоматически определяют конечную точку.
- В Windows Foundry Local v2.5.0 псевдоним small-chat `qwen3-0.6b` соответствует `qwen3-0.6b-generic-cpu:4`. Используйте псевдоним с CLI, а разрешённый идентификатор варианта — в запросах, совместимых с OpenAI. Доступные записи каталога и варианты зависят от устройства, оборудования и наличия в каталоге; проверьте `foundry model list` на целевом компьютере.
- См. [примечания к выпуску Foundry Local v2.5.0](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0), [краткие руководства по SDK для v2.5.0](https://github.com/microsoft/foundry-local/blob/releases/rel-2.5.0/README.md), а также [актуальную справочную документацию по SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current).

## 3) Определение локальной конечной точки (Динамический порт)

При каждом запуске службы Foundry Local назначает динамический порт:
```cmd
foundry server status
```
Используйте указанное `http://localhost:<PORT>` в качестве `base_url` с путями, совместимыми с OpenAI (например, `/v1/chat/completions`).

## 4) Быстрая проверка с помощью OpenAI Python SDK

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
Ссылки:
- Интеграция SDK: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

## 5) Использование собственной модели (Компиляция с помощью Olive)

Если нужной модели нет в каталоге, скомпилируйте её в ONNX для Foundry Local с помощью Olive.

Общий процесс (этапы описаны в документации):
```cmd
foundry cache cd models
foundry cache list
foundry run qwen3-0.6b
```
Документация:
- Компиляция BYOM: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## 6) Устранение неполадок

- Проверьте состояние службы и журналы:
```cmd
foundry server status
foundry status
```
- Очистите кэш или переместите его:
```cmd
foundry cache list
foundry cache remove <model>
foundry cache cd <path>
```
- Обновите до последней предварительной версии:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```

## 7) Другие материалы о разработке для Windows

- Варианты использования ИИ локально и в облаке в Windows, включая Foundry Local и Windows ML:
  https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers
- AI Toolkit в VS Code с Foundry Local (используйте `foundry server status` чтобы получить URL конечной точки чата):
  https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture#key-components

[Следующий материал о разработке для Windows](./windowdeveloper.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->