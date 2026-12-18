# Занятие 6: Foundry Local — модели как инструменты

## Краткое описание

Рассматривайте модели как комбинируемые инструменты в локальном слое ИИ. На этом занятии вы узнаете, как объединять несколько специализированных SLM/и LLM-вызовов в цепочки, выборочно перенаправлять задачи и предоставлять приложениям унифицированный интерфейс SDK. Вы создадите легковесный маршрутизатор моделей и планировщик задач, интегрируете их в скрипт приложения и наметите путь масштабирования до Azure AI Foundry для производственных нагрузок.

## Цели обучения

- **Представлять** модели как атомарные инструменты с заявленными возможностями
- **Перенаправлять** запросы на основе намерения / с помощью эвристической оценки
- **Объединять в цепочки** результаты для многоэтапных задач (декомпозиция → решение → уточнение)
- **Интегрировать** унифицированный клиентский API для нижестоящих приложений
- **Масштабировать** архитектуру до облака (тот же контракт, совместимый с OpenAI)

## Предварительные требования

- Завершены занятия 1–5
- В кэше сохранено несколько локальных моделей (например, `phi-4-mini`, `qwen2.5-coder-0.5b`, `qwen2.5-0.5b`)

### Фрагмент кроссплатформенного окружения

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

Удалённый/доступ к службе ВМ с macOS:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## Ход демонстрации (30 мин)

### 1. Объявление возможностей инструмента (5 мин)

Создайте `samples/06-tools/models_catalog.py`:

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

### 2. Определение намерения и маршрутизация (8 мин)

Создайте `samples/06-tools/router.py`:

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

### 3. Объединение многоэтапных задач в цепочки (7 мин)

Создайте `samples/06-tools/pipeline.py`:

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

### 4. Стартовый проект: адаптация `06-models-as-tools` (5 мин)

Улучшения:
- Добавьте поддержку потоковой передачи токенов (постепенное обновление интерфейса)
- Добавьте оценку уверенности: лексическое совпадение или критерии промпта
- Экспортируйте трассировку в JSON (намерение → модель → задержка → использование токенов)
- Реализуйте повторное использование кэша для повторяющихся подзадач

### 5. Путь масштабирования до Azure (5 мин)

| Уровень | Локально (Foundry) | Облако (Azure AI Foundry) | Стратегия перехода |
|-------|-----------------|--------------------------|---------------------|
| Маршрутизация | Эвристика на Python | Надёжный микросервис | Упаковать в контейнер и развернуть API |
| Модели | Кэшированные SLM | Управляемые развёртывания | Сопоставить локальные имена с идентификаторами развёртываний |
| Наблюдаемость | Статистика CLI/вручную | Централизованное ведение журналов и метрики | Добавить структурированные события трассировки |
| Безопасность | Только локальный узел | Аутентификация Azure / сеть | Добавить хранилище ключей для секретов |
| Стоимость | Ресурсы устройства | Оплата по потреблению | Добавить ограничения бюджета |

## Контрольный список проверки

```powershell
foundry run phi-4-mini
foundry run qwen2.5-coder-0.5b
python samples/06-tools/router.py
python samples/06-tools/pipeline.py
```

Ожидается выбор модели на основе намерения и итоговый уточнённый результат.

## Устранение неполадок

| Проблема | Причина | Исправление |
|---------|-------|-----|
| Все задачи направляются в одну и ту же модель | Слабые правила | Расширьте INTENT_RULES набор регулярных выражений |
| Сбой конвейера на промежуточном этапе | Не загружена модель | Запустите `foundry run <model>` |
| Низкая связность результатов | Нет этапа уточнения | Добавьте суммаризацию/и этап проверки |

## Ссылки

- Foundry Local SDK: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- Документация Azure AI Foundry: https://learn.microsoft.com/azure/ai-foundry
- Шаблоны повышения качества промптов: см. занятие 2

---

**Продолжительность занятия**: 30 мин  
**Сложность**: Экспертный

## Пример сценария и связь с практическим занятием

| Скрипты практического занятия / Ноутбуки | Сценарий | Цель | Набор данных / Источник каталога |
|------------------------------|----------|-----------|---------------------------|
| `samples/session06/models_router.py` / `notebooks/session06_models_router.ipynb` | Помощник разработчика для обработки промптов с разными намерениями (рефакторинг, суммаризация, классификация) | Эвристическая маршрутизация по намерению → псевдоним модели с учётом использования токенов | Встроенный `CATALOG` + регулярное выражение `RULES` |
| `samples/session06/models_pipeline.py` / `notebooks/session06_models_pipeline.ipynb` | Многоэтапное планирование и уточнение для сложной задачи помощи в программировании | Декомпозиция → специализированное выполнение → этап уточнения с суммаризацией | То же `CATALOG`; шаги формируются на основе результата планирования |

### Описание сценария
Инструмент для повышения продуктивности инженеров получает разнородные задачи: рефакторинг кода, суммаризация архитектурных заметок, классификация отзывов. Чтобы свести к минимуму задержку и расход ресурсов, небольшая универсальная модель планирует и выполняет суммаризацию, специализированная модель для кода обрабатывает запросы на рефакторинг, а легковесная модель с поддержкой классификации размечает отзывы. Скрипт конвейера демонстрирует объединение в цепочку и уточнение; скрипт маршрутизатора обеспечивает адаптивную маршрутизацию отдельных промптов.

### Обзор каталога
```python
CATALOG = {
    "phi-4-mini": {"capabilities": ["general", "summarize"], "priority": 2},
    "qwen2.5-coder-0.5b": {"capabilities": ["code", "refactor"], "priority": 1},
    "qwen2.5-0.5b": {"capabilities": ["classification", "fast"], "priority": 3}
}
```

### Примеры тестовых промптов
```json
[
    "Refactor this Python function for readability",
    "Summarize the importance of small language models",
    "Classify this feedback: The UI is slow but pretty",
    "Generate a refactored version of a slow Python loop and summarize performance gains."
]
```

### Расширение трассировки (Необязательно)
Добавьте строки JSON с трассировкой для каждого шага `models_pipeline.py`:
```python
trace.append({
    "step": step_idx,
    "intent": intent,
    "alias": alias,
    "latency_ms": round((end-start)*1000,2),
    "tokens": getattr(usage,'total_tokens',None)
})
```

### Эвристика эскалации (Идея)
Если план содержит такие ключевые слова, как «оптимизировать», «безопасность», или длина шага > составляет 280 символов → переключитесь на более крупную модель (например, `gpt-oss-20b`) только для этого шага.

### Необязательные улучшения

| Область | Улучшение | Преимущество | Подсказка |
|------|-------------|-------|------|
| Кэширование | Повторно использовать менеджер и клиентские объекты | Меньше задержек и накладных расходов | Используйте `workshop_utils.get_client` |
| Метрики использования | Собирать данные о токенах и задержке каждого шага | Профилирование и оптимизация | Измерять время каждого маршрутизируемого вызова; сохранять его в списке трассировки |
| Адаптивная маршрутизация | Уверенность / с учётом стоимости | Более выгодный баланс качества и стоимости | Добавьте оценку: если промпт содержит > N символов или регулярное выражение совпадает с предметной областью → переключиться на более крупную модель |
| Динамический реестр возможностей | Горячая перезагрузка каталога | Без перезапуска и повторного развёртывания | Загружать `catalog.json` во время выполнения; отслеживать время изменения файла |
| Стратегия резервного переключения | Устойчивость к сбоям | Повышение доступности | Попробовать основную модель → при исключении переключиться на резервный псевдоним |
| Потоковый конвейер | Быстрая обратная связь | Улучшение UX | Передавать каждый шаг потоком и буферизовать входные данные для итогового уточнения |
| Векторные эмбеддинги намерений | Более точная маршрутизация | Более точное определение намерения | Создать эмбеддинг промпта, кластеризовать и сопоставить центроид с возможностью |
| Экспорт трассировки | Цепочка, пригодная для аудита | Отчётность/по соответствию требованиям | Формировать строки JSON: шаг, намерение, модель, latency_ms, токены |
| Моделирование затрат | Предварительная оценка до перехода в облако | Планирование бюджета | Назначить условную стоимость/токена для каждой модели и рассчитать сумму для задачи |
| Детерминированный режим | Воспроизводимость | Стабильное тестирование производительности | Переменная окружения: `temperature=0`, фиксированное число шагов |

#### Пример структуры трассировки

```python
trace.append({
  "step": idx,
  "intent": intent,
  "alias": alias,
  "latency_ms": round((end-start)*1000,2),
  "tokens": getattr(usage,'total_tokens',None)
})
```

#### Схема адаптивной эскалации

```python
if len(prompt) > 280 or 'compliance' in prompt.lower():
    # escalate to larger reasoning model if available
    alias = 'gpt-oss-20b'
```

#### Горячая перезагрузка каталога моделей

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
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->