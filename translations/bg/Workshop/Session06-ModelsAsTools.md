# Сесия 6: Foundry Local – моделите като инструменти

## Общ преглед

Третирайте моделите като композируеми инструменти в рамките на локален оперативен слой за ИИ. В тази сесия ще научите как да свързвате няколко специализирани SLM/и LLM повиквания, да насочвате избирателно задачите и да предоставяте на приложенията унифициран SDK интерфейс. Ще създадете олекотен маршрутизатор на модели и планировчик на задачи, ще ги интегрирате в скрипт на приложение и ще очертаете пътя за мащабиране към Azure AI Foundry за продукционни натоварвания.

## Цели на обучението

- **Концептуализирайте** моделите като атомарни инструменти с декларирани възможности
- **Насочвайте** заявките въз основа на намерението / евристично оценяване
- **Свързвайте** резултатите в многоетапни задачи (разлагане → решаване → прецизиране)
- **Интегрирайте** унифициран клиентски API за приложенията надолу по веригата
- **Мащабирайте** дизайна към облака (същият съвместим с OpenAI договор)

## Предварителни изисквания

- Завършени сесии 1–5
- Кеширани са няколко локални модела (напр. `phi-4-mini`, `qwen2.5-coder-0.5b`, `qwen2.5-0.5b`)

### Междуплатформен откъс от средата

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

Отдалечен/достъп до услугата във виртуална машина от macOS:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## Демонстрационен поток (30 мин)

### 1. Деклариране на възможностите на инструментите (5 мин)

Създайте `samples/06-tools/models_catalog.py`:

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

### 2. Разпознаване на намерението и маршрутизиране (8 мин)

Създайте `samples/06-tools/router.py`:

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

### 3. Свързване на многоетапни задачи (7 мин)

Създайте `samples/06-tools/pipeline.py`:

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

### 4. Начален проект: адаптирайте `06-models-as-tools` (5 мин)

Подобрения:
- Добавете поддръжка за поточно предаване на токени (постепенно обновяване на интерфейса)
- Добавете оценка на увереността: лексикално сходство или рубрика за подсказката
- Експортирайте JSON на трасето (намерение → модел → латентност → използване на токени)
- Реализирайте повторно използване на кеша за повтарящи се подзадачи

### 5. Път за мащабиране към Azure (5 мин)

| Слой | Локално (Foundry) | Облак (Azure AI Foundry) | Стратегия за преход |
|-------|-----------------|--------------------------|---------------------|
| Маршрутизиране | Евристичен Python код | Устойчива микрос услуга | Контейнеризирайте и разположете API |
| Модели | Кеширани SLM | Управлявани разполагания | Съпоставете локалните имена с идентификаторите на разполаганията |
| Наблюдаемост | Статистика от CLI/ръчно | Централизирани регистрационни файлове и метрики | Добавете структурирани събития за трасето |
| Сигурност | Само локален хост | Удостоверяване в Azure / мрежи | Въведете хранилище на ключове за тайните |
| Разходи | Ресурси на устройството | Таксуване според потреблението | Добавете ограничения за бюджета |

## Контролен списък за проверка

```powershell
foundry run phi-4-mini
foundry run qwen2.5-coder-0.5b
python samples/06-tools/router.py
python samples/06-tools/pipeline.py
```

Очаквайте избор на модел въз основа на намерението и окончателен, прецизиран резултат.

## Отстраняване на неизправности

| Проблем | Причина | Решение |
|---------|-------|-----|
| Всички задачи се насочват към един и същ модел | Слаби правила | Разширете INTENT_RULES набор от регулярни изрази |
| Конвейерът се проваля по средата на стъпка | Липсва зареден модел | Изпълнете `foundry run <model>` |
| Ниска съгласуваност на резултата | Липсва етап за прецизиране | Добавете обобщаване/етап за проверка |

## Източници

- Foundry Local SDK: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- Документация за Azure AI Foundry: https://learn.microsoft.com/azure/ai-foundry
- Модели за качество на подсказките: вижте сесия 2

---

**Продължителност на сесията**: 30 мин  
**Трудност**: Експертно

## Примерен сценарий и съответствие с практическото занятие

| Скриптове за практическото занятие / Тетрадки | Сценарий | Цел | Набор от данни / Източник на каталога |
|------------------------------|----------|-----------|---------------------------|
| `samples/session06/models_router.py` / `notebooks/session06_models_router.ipynb` | Асистент за разработчици, който обработва подсказки със смесени намерения (рефакториране, обобщаване, класифициране) | Евристично маршрутизиране от намерение към псевдоним на модел с използване на токени | Вградено `CATALOG` + регулярни изрази `RULES` |
| `samples/session06/models_pipeline.py` / `notebooks/session06_models_pipeline.ipynb` | Многоетапно планиране и прецизиране за сложна задача за помощ при писане на код | Разлагане → специализирано изпълнение → стъпка за прецизиране чрез обобщаване | Същото `CATALOG`; стъпките се извеждат от резултата на плана |

### Описание на сценария
Инструмент за инженерна продуктивност получава разнородни задачи: рефакториране на код, обобщаване на архитектурни бележки и класифициране на отзиви. За да се сведат до минимум латентността и използването на ресурси, малък универсален модел планира и обобщава, модел, специализиран в код, обработва рефакторирането, а лек модел с възможности за класификация обозначава отзивите. Скриптът на конвейера демонстрира свързване и прецизиране; скриптът на маршрутизатора изолира адаптивното маршрутизиране на единични подсказки.

### Моментна снимка на каталога
```python
CATALOG = {
    "phi-4-mini": {"capabilities": ["general", "summarize"], "priority": 2},
    "qwen2.5-coder-0.5b": {"capabilities": ["code", "refactor"], "priority": 1},
    "qwen2.5-0.5b": {"capabilities": ["classification", "fast"], "priority": 3}
}
```

### Примерни тестови подсказки
```json
[
    "Refactor this Python function for readability",
    "Summarize the importance of small language models",
    "Classify this feedback: The UI is slow but pretty",
    "Generate a refactored version of a slow Python loop and summarize performance gains."
]
```

### Разширение на трасето (Незадължително)
Добавете JSON редове за трасето за всяка стъпка за `models_pipeline.py`:
```python
trace.append({
    "step": step_idx,
    "intent": intent,
    "alias": alias,
    "latency_ms": round((end-start)*1000,2),
    "tokens": getattr(usage,'total_tokens',None)
})
```

### Евристика за ескалация (Идея)
Ако планът съдържа ключови думи като „optimize“, „security“ или ако дължината на стъпката > надвишава 280 знака → ескалирайте към по-голям модел (напр. `gpt-oss-20b`) само за тази стъпка.

### Незадължителни подобрения

| Област | Подобрение | Полза | Подсказка |
|------|-------------|-------|------|
| Кеширане | Повторно използване на обектите за управление и клиента | По-ниска латентност, по-малко натоварване | Използвайте `workshop_utils.get_client` |
| Метрики за използване | Записвайте токените и латентността за всяка стъпка | Профилиране и оптимизация | Измервайте времето на всяко маршрутизирано повикване; съхранявайте го в списъка на трасето |
| Адаптивно маршрутизиране | Увереност / с отчитане на разходите | По-добър компромис между качество и разходи | Добавете оценяване: ако подсказката > съдържа N знака или регулярният израз съвпада с областта → ескалирайте към по-голям модел |
| Динамичен регистър на възможностите | Презареждане на каталога без рестартиране | Без повторно разполагане след рестартиране | Заредете `catalog.json` по време на изпълнение; следете времевия отпечатък на файла |
| Резервна стратегия | Устойчивост при откази | По-висока достъпност | Опитайте основния вариант → при изключение използвайте резервния псевдоним |
| Потоков конвейер | Ранна обратна връзка | Подобрение на UX | Поточно предавайте всяка стъпка и буферирайте входа за окончателното прецизиране |
| Векторни вложения за намерения | По-нюансирано маршрутизиране | По-точно разпознаване на намерението | Вложете подсказката, групирайте и съпоставете центроида с възможността |
| Експортиране на трасето | Проследима верига | Съответствие/отчитане | Извеждайте JSON редове: стъпка, намерение, модел, latency_ms, токени |
| Симулация на разходите | Предварителна оценка преди облака | Планиране на бюджета | Припишете условна цена/за токен за всеки модел и обобщете за всяка задача |
| Детерминистичен режим | Възпроизводимост | Стабилно сравнително тестване | Среда: `temperature=0`, фиксиран брой стъпки |

#### Пример за структура на трасето

```python
trace.append({
  "step": idx,
  "intent": intent,
  "alias": alias,
  "latency_ms": round((end-start)*1000,2),
  "tokens": getattr(usage,'total_tokens',None)
})
```

#### Схема за адаптивна ескалация

```python
if len(prompt) > 280 or 'compliance' in prompt.lower():
    # escalate to larger reasoning model if available
    alias = 'gpt-oss-20b'
```

#### Презареждане на каталога с модели при изпълнение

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
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->