# Зразок сеансу 5: оркестрація кількох агентів

У цьому прикладі показано шаблон координатора та спеціалістів із використанням кінцевої точки Foundry Local, сумісної з OpenAI.

## Запуск (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python -m samples.05.agents.coordinator
```

SDK завантажує та ініціалізує стандартну `qwen3-0.6b` модель, а потім запускає необов’язкову службу HTTP.

## Усунення несправностей
- Якщо VS Code позначає `import specialists` як невирішений у `coordinator.py`, переконайтеся, що запускаєте як модуль, а інтерпретатор указує на `Module08/.venv`:
	- Виконайте: `python -m samples.05.agents.coordinator`
	- Виберіть інтерпретатор: `Module08/.venv/Scripts/python.exe` (Ctrl+Shift+P → Python: Select Interpreter)

## Посилання
- Foundry Local (Дізнатися): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Огляд Azure AI Agents: https://learn.microsoft.com/azure/ai-services/agents/overview
- Приклад виклику функцій (Foundry Local): https://github.com/microsoft/Foundry-Local/tree/main/samples/python/functioncalling

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->