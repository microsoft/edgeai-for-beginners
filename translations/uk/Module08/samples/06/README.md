# Зразок сеансу 6: моделі як інструменти

У цьому зразку реалізовано мінімальний маршрутизатор і реєстр інструментів, який вибирає модель на основі запиту користувача та викликає сумісну з OpenAI кінцеву точку Foundry Local.

## Файли
- `router.py`: простий реєстр і маршрутизація на основі евристик; виявлення кінцевої точки та перевірка її працездатності.

## Запуск (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python samples\06\router.py "Explain how local-first AI improves privacy in two sentences."
```

## Примітки
- Маршрутизатор завантажує кожну налаштовану модель із каталогу, визначає її ідентифікатор варіанта, запускає необов’язкову вебслужбу SDK і маршрутизує запити за допомогою цих ідентифікаторів.
- Налаштуйте за допомогою змінних середовища:
```cmd
REM Override models per tool
set GENERAL_MODEL=qwen3-0.6b
set REASONING_MODEL=phi-3.5-mini
set CODE_MODEL=qwen2.5-0.5b
REM Or provide a full JSON registry
set TOOL_REGISTRY={"general":{"model":"qwen3-0.6b"},"reasoning":{"model":"phi-3.5-mini"},"code":{"model":"qwen2.5-0.5b"}}
```

## Посилання
- Foundry Local (Докладніше): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Інтеграція з SDK для інференсу: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->