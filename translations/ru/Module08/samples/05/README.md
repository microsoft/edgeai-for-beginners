# Пример для занятия 5: оркестрация нескольких агентов

В этом примере демонстрируется схема «координатор + специалисты» с использованием совместимой с OpenAI конечной точки Foundry Local.

## Запуск (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python -m samples.05.agents.coordinator
```

SDK загружает и запускает модель по умолчанию `qwen3-0.6b` затем запускает необязательную службу HTTP.

## Устранение неполадок
- Если VS Code отмечает `import specialists` как неразрешенный в `coordinator.py`, убедитесь, что запускаете как модуль, а интерпретатор указывает на `Module08/.venv`:
	- Запустите: `python -m samples.05.agents.coordinator`
	- Выберите интерпретатор: `Module08/.venv/Scripts/python.exe` (Ctrl+Shift+P → Python: Select Interpreter)

## Ссылки
- Foundry Local (Подробнее): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Обзор Azure AI Agents: https://learn.microsoft.com/azure/ai-services/agents/overview
- Пример вызова функции (Foundry Local): https://github.com/microsoft/Foundry-Local/tree/main/samples/python/functioncalling

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->