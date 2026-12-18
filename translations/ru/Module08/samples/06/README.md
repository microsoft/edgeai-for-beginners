# Пример для сессии 6: модели как инструменты

В этом примере реализован минимальный маршрутизатор и реестр инструментов, которые выбирают модель на основе запроса пользователя и обращаются к совместимой с OpenAI конечной точке Foundry Local.

## Файлы
- `router.py`: простой реестр и эвристическая маршрутизация; обнаружение конечной точки и проверка работоспособности.

## Запуск (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python samples\06\router.py "Explain how local-first AI improves privacy in two sentences."
```

## Примечания
- Маршрутизатор загружает каждую настроенную модель из каталога, определяет её ID варианта, при необходимости запускает веб-службу SDK и маршрутизирует запросы, используя эти ID.
- Настройте с помощью переменных среды:
```cmd
REM Override models per tool
set GENERAL_MODEL=qwen3-0.6b
set REASONING_MODEL=phi-3.5-mini
set CODE_MODEL=qwen2.5-0.5b
REM Or provide a full JSON registry
set TOOL_REGISTRY={"general":{"model":"qwen3-0.6b"},"reasoning":{"model":"phi-3.5-mini"},"code":{"model":"qwen2.5-0.5b"}}
```

## Ссылки
- Foundry Local (Подробнее): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Интеграция с SDK для инференса: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->