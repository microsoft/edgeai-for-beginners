# Сесија 6: Foundry Local – модели као алати

## Сажетак

Третирајте моделе као састављиве алате унутар локалног AI оперативног слоја. Ова сесија показује како повезати више специјализованих SLM/LLM позива, селективно усмеравати задатке и изложити апликацијама обједињени SDK интерфејс. Направићете лагани усмеривач модела + планер задатака, интегрисати га у скрипту апликације и представити путању скалирања до Azure AI Foundry за продукциона оптерећења.

## Циљеви учења

- **Осмислити** моделе као атомске алате са декларисаним могућностима
- **Усмеравати** захтеве на основу намере / хеуристичког бодовања
- **Повезивати** излазе у вишекорачним задацима (разложи → реши → доради)
- **Интегрисати** обједињени клијентски API за апликације које га користе
- **Скалирати** дизајн до облака (исти OpenAI-компатибилни уговор)

## Предуслови

- Завршене сесије 1–5
- Кеширано више локалних модела (нпр. `phi-4-mini`, `qwen2.5-coder-0.5b`, `qwen2.5-0.5b`)

### Исечак за више платформи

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

Удаљени/приступ услузи виртуелне машине са macOS-а:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## Ток демонстрације (30 мин)

### 1. Декларисање могућности алата (5 мин)

Направите `samples/06-tools/models_catalog.py`:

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

### 2. Препознавање намере и усмеравање (8 мин)

Направите `samples/06-tools/router.py`:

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

### 3. Повезивање вишекорачних задатака (7 мин)

Направите `samples/06-tools/pipeline.py`:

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

### 4. Почетни пројекат: прилагодите `06-models-as-tools` (5 мин)

Побољшања:
- Додајте подршку за токенско стримовање (постепено ажурирање корисничког интерфејса)
- Додајте бодовање поузданости: лексичко преклапање или рубрика упита
- Извезите JSON трага (намера → модел → кашњење → употреба токена)
- Примените поновну употребу кеша за понављане подкораке

### 5. Путања скалирања до Azure-а (5 мин)

| Слој | Локално (Foundry) | Облак (Azure AI Foundry) | Стратегија преласка |
|-------|-----------------|--------------------------|---------------------|
| Усмеравање | Хеуристички Python | Трајни микросервис | Контенеризујте и примените API |
| Модели | Кеширани SLM-ови | Управљане примене | Мапирајте локална имена на ID-ове примена |
| Опсервабилност | CLI статистика/ручна | Централизовано евидентирање и метрике | Додајте структурисане догађаје трага |
| Безбедност | Само локални хост | Azure аутентификација / умрежавање | Уведите трезор кључева за тајне |
| Цена | Ресурси уређаја | Обрачун према потрошњи | Додајте ограничења буџета |

## Контролна листа за валидацију

```powershell
foundry run phi-4-mini
foundry run qwen2.5-coder-0.5b
python samples/06-tools/router.py
python samples/06-tools/pipeline.py
```

Очекујте избор модела на основу намере и коначан дорађени излаз.

## Решавање проблема

| Проблем | Узрок | Решење |
|---------|-------|-----|
| Сви задаци се усмеравају на исти модел | Слаба правила | Обогатите INTENT_RULES скуп regex образаца |
| Цевовод отказује усред корака | Недостаје учитан модел | Покрените `foundry run <model>` |
| Слаба кохезија излаза | Нема фазе дораде | Додајте сумирање/фазу валидације |

## Референце

- Foundry Local SDK: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- Azure AI Foundry документација: https://learn.microsoft.com/azure/ai-foundry
- Обрасци квалитета упита: погледајте сесију 2

---

**Трајање сесије**: 30 мин  
**Тежина**: Стручни

## Пример сценарија и мапирање радионице

| Скрипте радионице / Бележнице | Сценарио | Циљ | Скуп података / Извор каталога |
|------------------------------|----------|-----------|---------------------------|
| `samples/session06/models_router.py` / `notebooks/session06_models_router.ipynb` | Помоћник за програмере који обрађује упите са мешовитим намерама (рефакторисање, сумирање, класификација) | Хеуристичко усмеравање намере → алијас модела уз употребу токена | Уграђено `CATALOG` + regex `RULES` |
| `samples/session06/models_pipeline.py` / `notebooks/session06_models_pipeline.ipynb` | Вишекорачко планирање и дорада за сложен задатак помоћи при програмирању | Разлагање → специјализовано извршавање → корак дораде сумирањем | Исто `CATALOG`; кораци изведени из излаза плана |

### Опис сценарија
Алат за продуктивност инжењера прима разноврсне задатке: рефакторисање кода, сумирање архитектонских белешки и класификација повратних информација. Да би се смањили кашњење и употреба ресурса, мали модел опште намене планира и сумира, модел специјализован за код обавља рефакторисање, а лагани модел способан за класификацију означава повратне информације. Скрипта цевовода демонстрира повезивање + дораду; скрипта усмеривача изолује прилагодљиво усмеравање појединачних упита.

### Преглед каталога
```python
CATALOG = {
    "phi-4-mini": {"capabilities": ["general", "summarize"], "priority": 2},
    "qwen2.5-coder-0.5b": {"capabilities": ["code", "refactor"], "priority": 1},
    "qwen2.5-0.5b": {"capabilities": ["classification", "fast"], "priority": 3}
}
```

### Примери тестних упита
```json
[
    "Refactor this Python function for readability",
    "Summarize the importance of small language models",
    "Classify this feedback: The UI is slow but pretty",
    "Generate a refactored version of a slow Python loop and summarize performance gains."
]
```

### Проширење трага (Опционо)
Додајте JSON редове трага за сваки корак за `models_pipeline.py`:
```python
trace.append({
    "step": step_idx,
    "intent": intent,
    "alias": alias,
    "latency_ms": round((end-start)*1000,2),
    "tokens": getattr(usage,'total_tokens',None)
})
```

### Хеуристика за ескалацију (Идеја)
Ако план садржи кључне речи попут „оптимизуј“, „безбедност“ или ако је дужина корака > 280 знакова → пређите на већи модел (нпр. `gpt-oss-20b`) само за тај корак.

### Опциона побољшања

| Област | Побољшање | Вредност | Назнака |
|------|-------------|-------|------|
| Кеширање | Поново користите објекте менаџера + клијента | Мање кашњење, мање додатног оптерећења | Користите `workshop_utils.get_client` |
| Метрике употребе | Бележите токене и кашњење по кораку | Профилисање и оптимизација | Мерите време сваког усмереног позива; чувајте га у листи трага |
| Прилагодљиво усмеравање | Поузданост / уз уважавање цене | Бољи компромис између квалитета и цене | Додајте бодовање: ако упит > има N знакова или се поклапа са доменом помоћу regex-а → пређите на већи модел |
| Динамички регистар могућности | Поново учитајте каталог без заустављања | Без поновног покретања и поновне примене | Учитајте `catalog.json` у време извршавања; пратите временску ознаку датотеке |
| Стратегија резервног избора | Отпорност на отказе | Већа доступност | Покушајте примарни → при изузетку користите резервни алијас |
| Цевовод за стримовање | Ране повратне информације | Побољшање корисничког искуства | Стримујте сваки корак и баферујте улаз за завршну дораду |
| Векторска уграђивања намере | Нијансираније усмеравање | Већа тачност препознавања намере | Уградите упит, групишите и мапирајте центроид → могућност |
| Извоз трага | Ланац који се може ревидирати | Усклађеност/извештавање | Емитујте JSON редове: корак, намера, модел, latency_ms, токени |
| Симулација трошкова | Процена пре преласка у облак | Планирање буџета | Доделите процењену цену/по токену за сваки модел и агрегирајте по задатку |
| Детерминистички режим | Поновљивост резултата | Стабилно поређење перформанси | Променљива окружења: `temperature=0`, фиксни број корака |

#### Пример структуре трага

```python
trace.append({
  "step": idx,
  "intent": intent,
  "alias": alias,
  "latency_ms": round((end-start)*1000,2),
  "tokens": getattr(usage,'total_tokens',None)
})
```

#### Скица прилагодљиве ескалације

```python
if len(prompt) > 280 or 'compliance' in prompt.lower():
    # escalate to larger reasoning model if available
    alias = 'gpt-oss-20b'
```

#### Поновно учитавање каталога модела без заустављања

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
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->