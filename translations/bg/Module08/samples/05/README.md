# Пример за сесия 5: Оркестрация с множество агенти

Този пример демонстрира модел с координатор и специалисти, използващ съвместимата с OpenAI крайна точка на Foundry Local.

## Стартиране (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python -m samples.05.agents.coordinator
```

SDK изтегля и зарежда модела `qwen3-0.6b` по подразбиране, след което стартира незадължителната си HTTP услуга.

## Отстраняване на неизправности
- Ако VS Code маркира `import specialists` като неразрешен в `coordinator.py`, уверете се, че стартирате като модул и че интерпретаторът сочи към `Module08/.venv`:
	- Стартирайте: `python -m samples.05.agents.coordinator`
	- Изберете интерпретатора: `Module08/.venv/Scripts/python.exe` (Ctrl+Shift+P → Python: Select Interpreter)

## Препратки
- Foundry Local (Научете): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Общ преглед на Azure AI Agents: https://learn.microsoft.com/azure/ai-services/agents/overview
- Пример за извикване на функции (Foundry Local): https://github.com/microsoft/Foundry-Local/tree/main/samples/python/functioncalling

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->