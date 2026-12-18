# Сесія 6: Foundry Local — моделі як інструменти

## Анотація

Використовуйте моделі як компоновані інструменти в локальному операційному шарі ШІ. У цій сесії показано, як поєднувати кілька спеціалізованих викликів SLM/і LLM, вибірково маршрутизувати завдання та надавати застосункам єдиний інтерфейс SDK. Ви створите легкий маршрутизатор моделей і планувальник завдань, інтегруєте їх у скрипт застосунку та окреслите шлях масштабування до Azure AI Foundry для робочих навантажень у виробничому середовищі.

## Цілі навчання

- **Концептуалізувати** моделі як атомарні інструменти з оголошеними можливостями
- **Маршрутизувати** запити на основі наміру / за допомогою евристичного оцінювання
- **Поєднувати** результати в багатокрокових завданнях (декомпонувати → розв’язувати → уточнювати)
- **Інтегрувати** єдиний API клієнта для подальших застосунків
- **Масштабувати** архітектуру до хмари (той самий контракт, сумісний з OpenAI)

## Попередні вимоги

- Пройдено сесії 1–5
- Кілька локальних моделей кешовано (наприклад, `phi-4-mini`, `qwen2.5-coder-0.5b`, `qwen2.5-0.5b`)

### Фрагмент середовища для різних платформ

Windows PowerShell:
```powershell
py -m venv .venv
 .\.venv\Scripts\Activate.ps1
pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

macOS / Linux:
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

Віддалений доступ/до служби VM із macOS:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## План демонстрації (30 хв)

### 1. Оголошення можливостей інструментів (5 хв)

Створити `samples/06-tools/models_catalog.py`:

```python
CATALOG = {
  "phi-4-mini": {
    "capabilities": ["general", "reasoning", "summarize"],
    "priority": 2
  },
  "qwen2.5-coder-0.5b": {
    "capabilities": ["code", "refactor", "explain_code"],
    "priority": 1
  },
  "qwen2.5-0.5b": {
    "capabilities": ["fast", "classification", "lightweight"],
    "priority": 3
  }
}
```

### 2. Виявлення наміру й маршрутизація (8 хв)

Створити `samples/06-tools/router.py`:

```python
#!/usr/bin/env python3
"""Model-as-tool router using Foundry Local OpenAI-compatible endpoint."""
from openai import OpenAI
from models_catalog import CATALOG
import re

client = OpenAI(base_url="http://localhost:<port>/v1", api_key="not-needed")

INTENT_RULES = [
  (re.compile(r"code|function|refactor|bug|optimi", re.I), "code"),
  (re.compile(r"summari|abstract|tl;dr", re.I), "summarize"),
  (re.compile(r"classif|label|category", re.I), "classification"),
]

def detect_intent(prompt: str) -> str:
    for pat, intent in INTENT_RULES:
        if pat.search(prompt):
            return intent
    return "general"

def select_model(intent: str) -> str:
    # Score catalog: capability match first, then priority
    scored = []
    for name, meta in CATALOG.items():
        caps = meta["capabilities"]
        match = intent in caps
        scored.append((name, match, meta["priority"]))
    # Sort: match True first, then lowest priority value
    scored.sort(key=lambda t: (not t[1], t[2]))
    return scored[0][0]

def run(prompt: str):
    intent = detect_intent(prompt)
    model = select_model(intent)
    messages = [{"role": "user", "content": prompt}]
    max_tokens = 400
    if "qwen3" in model.casefold():
        # Ask Qwen3 for a direct answer and leave room for visible text.
        messages[0]["content"] += "\n/no_think"
        max_tokens = max(max_tokens, 512)

    resp = client.chat.completions.create(
        model=model,
        messages=messages,
        max_tokens=max_tokens,
        temperature=0.5
    )
    choice = resp.choices[0]
    output = choice.message.content or ""
    if choice.finish_reason == "length":
        print("[WARN] The response may be incomplete because it reached its output limit.")
    elif not output.strip():
        print("[WARN] The model returned no visible answer.")
    return {"intent": intent, "model": model, "output": output}

if __name__ == "__main__":
    tests = [
        "Refactor this Python function for readability",
        "Summarize the importance of local AI governance",
        "Classify this feedback: 'The UI is slow and confusing'"
    ]
    for t in tests:
        r = run(t)
        print(f"Prompt: {t}\nModel: {r['model']} (intent={r['intent']})\nOutput: {r['output'][:160]}...\n")
```

### 3. Поєднання багатокрокових завдань (7 хв)

Створити `samples/06-tools/pipeline.py`:

```python
#!/usr/bin/env python3
"""Multi-step pipeline: plan -> solve -> refine using specialized models."""
from openai import OpenAI
from router import detect_intent, select_model

client = OpenAI(base_url="http://localhost:<port>/v1", api_key="not-needed")

def chat(model, content, temp=0.4):
    r = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": content}],
        max_tokens=350,
        temperature=temp
    )
    return r.choices[0].message.content

def pipeline(task: str):
    plan_model = select_model("general")
    plan = chat(plan_model, f"Break the task into 3 ordered steps. Task: {task}")
    steps = [s for s in plan.split('\n') if s.strip()][:3]
    outputs = []
    for step in steps:
        intent = detect_intent(step)
        model = select_model(intent)
        out = chat(model, step)
        outputs.append((step, model, out))
    refine_model = select_model("summarize")
    combined = '\n'.join(o[2] for o in outputs)
    refined = chat(refine_model, f"Condense results into a cohesive answer:\n{combined}")
    return {"plan": plan, "steps": outputs, "final": refined}

if __name__ == '__main__':
    result = pipeline("Generate a refactored version of a slow Python loop and summarize performance gains.")
    print("PLAN:\n", result['plan'])
    print("FINAL:\n", result['final'][:400])
```

### 4. Стартовий проєкт: адаптація `06-models-as-tools` (5 хв)

Удосконалення:
- Додати підтримку потокової передачі токенів (поступове оновлення інтерфейсу)
- Додати оцінювання впевненості: лексичний перетин або рубрика промпту
- Експортувати JSON трасування (намір → модель → затримка → використання токенів)
- Реалізувати повторне використання кешу для повторюваних підзавдань

### 5. Шлях масштабування до Azure (5 хв)

| Рівень | Локальне середовище (Foundry) | Хмара (Azure AI Foundry) | Стратегія переходу |
|-------|-----------------|--------------------------|---------------------|
| Маршрутизація | Евристики Python | Надійний мікросервіс | Контейнеризувати й розгорнути API |
| Моделі | Кешовані SLM | Керовані розгортання | Зіставити локальні назви з ідентифікаторами розгортань |
| Спостережуваність | Статистика CLI/вручну | Централізоване журналювання й метрики | Додати структуровані події трасування |
| Безпека | Лише локальний хост | Автентифікація Azure / мережа | Запровадити сховище ключів для секретів |
| Вартість | Ресурси пристрою | Оплата за споживання | Додати обмеження бюджету |

## Контрольний список перевірки

```powershell
foundry run phi-4-mini
foundry run qwen2.5-coder-0.5b
python samples/06-tools/router.py
python samples/06-tools/pipeline.py
```

Очікується вибір моделі на основі наміру та остаточний уточнений результат.

## Усунення несправностей

| Проблема | Причина | Виправлення |
|---------|-------|-----|
| Усі завдання маршрутизуються до тієї самої моделі | Слабкі правила | Розширте INTENT_RULES набір регулярних виразів |
| Збій конвеєра на проміжному кроці | Не завантажено модель | Виконайте `foundry run <model>` |
| Низька цілісність результату | Немає етапу уточнення | Додайте підсумовування/і етап перевірки |

## Довідкові матеріали

- Foundry Local SDK: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- Документація Azure AI Foundry: https://learn.microsoft.com/azure/ai-foundry
- Рекомендації щодо якості промптів: див. сесію 2

---

**Тривалість сесії**: 30 хв  
**Складність**: Експертний рівень

## Приклад сценарію та зіставлення з практикумом

| Скрипти практикуму / Блокноти | Сценарій | Мета | Набір даних / Джерело каталогу |
|------------------------------|----------|-----------|---------------------------|
| `samples/session06/models_router.py` / `notebooks/session06_models_router.ipynb` | Помічник розробника для обробки промптів зі змішаними намірами (рефакторинг, підсумовування, класифікація) | Евристична маршрутизація наміру до псевдоніма моделі з урахуванням використання токенів | Вбудовані правила `CATALOG` + регулярні вирази `RULES` |
| `samples/session06/models_pipeline.py` / `notebooks/session06_models_pipeline.ipynb` | Багатокрокове планування й уточнення для складного завдання з допомоги в програмуванні | Декомпозиція → виконання спеціалізованою моделлю → етап уточнення підсумку | Той самий `CATALOG`; кроки визначаються на основі результату плану |

### Опис сценарію
Інструмент для підвищення продуктивності інженерної команди отримує різнорідні завдання: рефакторинг коду, підсумовування архітектурних нотаток, класифікація відгуків. Щоб мінімізувати затримку й використання ресурсів, невелика універсальна модель планує та підсумовує, спеціалізована на коді модель виконує рефакторинг, а легка модель із можливістю класифікації позначає відгуки. Скрипт конвеєра демонструє поєднання кроків та уточнення; скрипт маршрутизатора забезпечує адаптивну маршрутизацію окремих промптів.

### Знімок каталогу
```python
CATALOG = {
    "phi-4-mini": {"capabilities": ["general", "summarize"], "priority": 2},
    "qwen2.5-coder-0.5b": {"capabilities": ["code", "refactor"], "priority": 1},
    "qwen2.5-0.5b": {"capabilities": ["classification", "fast"], "priority": 3}
}
```

### Приклади тестових промптів
```json
[
    "Refactor this Python function for readability",
    "Summarize the importance of small language models",
    "Classify this feedback: The UI is slow but pretty",
    "Generate a refactored version of a slow Python loop and summarize performance gains."
]
```

### Розширення трасування (Необов’язково)
Додайте рядки JSON трасування для кожного кроку `models_pipeline.py`:
```python
trace.append({
    "step": step_idx,
    "intent": intent,
    "alias": alias,
    "latency_ms": round((end-start)*1000,2),
    "tokens": getattr(usage,'total_tokens',None)
})
```

### Евристика ескалації (Ідея)
Якщо план містить ключові слова на кшталт «optimize», «security» або довжину кроку > 280 символів → для цього кроку використати більшу модель (наприклад, `gpt-oss-20b`) лише для цього кроку.

### Додаткові вдосконалення

| Область | Удосконалення | Цінність | Підказка |
|------|-------------|-------|------|
| Кешування | Повторно використовувати об’єкти менеджера й клієнта | Менша затримка, менші накладні витрати | Використовуйте `workshop_utils.get_client` |
| Метрики використання | Фіксувати кількість токенів і затримку кожного кроку | Профілювання й оптимізація | Вимірювати час кожного маршрутизованого виклику; зберігати в списку трасування |
| Адаптивна маршрутизація | З урахуванням впевненості / і вартості | Кращий компроміс між якістю та вартістю | Додати оцінювання: якщо промпт містить > N символів або регулярний вираз збігається з предметною областю → перейти до більшої моделі |
| Динамічний реєстр можливостей | Перезавантаження каталогу без зупинки | Без повторного розгортання після перезапуску | Завантажувати `catalog.json` під час виконання; стежити за часовою позначкою файлу |
| Стратегія резервного переходу | Стійкість до збоїв | Вища доступність | Спробувати основну модель → у разі винятку перейти до резервного псевдоніма |
| Потоковий конвеєр | Швидкий зворотний зв’язок | Покращення UX | Передавати потоком кожен крок і буферизувати вхідні дані для остаточного уточнення |
| Векторні вбудовування наміру | Точніша маршрутизація | Вища точність визначення наміру | Створити вбудовування промпту, кластеризувати й зіставити центроїд із можливістю |
| Експорт трасування | Ланцюжок, придатний до аудиту | Звітність щодо/відповідності вимогам | Виводити рядки JSON: крок, намір, модель, latency_ms, токени |
| Моделювання вартості | Оцінювання до переходу в хмару | Планування бюджету | Призначати умовну вартість/токена для кожної моделі й підсумовувати для завдання |
| Детермінований режим | Відтворюваність результатів | Стабільне порівняльне тестування | Змінна середовища: `temperature=0`, фіксована кількість кроків |

#### Приклад структури трасування

```python
trace.append({
  "step": idx,
  "intent": intent,
  "alias": alias,
  "latency_ms": round((end-start)*1000,2),
  "tokens": getattr(usage,'total_tokens',None)
})
```

#### Схема адаптивної ескалації

```python
if len(prompt) > 280 or 'compliance' in prompt.lower():
    # escalate to larger reasoning model if available
    alias = 'gpt-oss-20b'
```

#### Гаряче перезавантаження каталогу моделей

```python
import json, time, os
CATALOG_PATH = 'catalog.json'
last_mtime = 0
def get_catalog():
    global last_mtime, CATALOG
    m = os.path.getmtime(CATALOG_PATH)
    if m != last_mtime:
        CATALOG = json.load(open(CATALOG_PATH))
        last_mtime = m
    return CATALOG
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->