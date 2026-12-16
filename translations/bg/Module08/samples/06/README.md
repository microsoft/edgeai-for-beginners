# Пример за сесия 6: модели като инструменти

Този пример реализира минимален маршрутизатор и регистър на инструменти, който избира модел въз основа на подканата на потребителя и извиква съвместимата с OpenAI крайна точка на Foundry Local.

## Файлове
- `router.py`: прост регистър и евристично маршрутизиране; откриване на крайна точка и проверка на изправността.

## Изпълнение (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python samples\06\router.py "Explain how local-first AI improves privacy in two sentences."
```

## Бележки
- Маршрутизаторът зарежда всеки модел от конфигурирания каталог, разрешава идентификатора на неговия вариант, стартира незадължителната уеб услуга на SDK и маршрутизира заявките, използвайки тези идентификатори.
- Конфигурирайте чрез променливи на средата:
```cmd
REM Override models per tool
set GENERAL_MODEL=qwen3-0.6b
set REASONING_MODEL=phi-3.5-mini
set CODE_MODEL=qwen2.5-0.5b
REM Or provide a full JSON registry
set TOOL_REGISTRY={"general":{"model":"qwen3-0.6b"},"reasoning":{"model":"phi-3.5-mini"},"code":{"model":"qwen2.5-0.5b"}}
```

## Препратки
- Foundry Local (Научете): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Интегриране със SDK за извеждане: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->