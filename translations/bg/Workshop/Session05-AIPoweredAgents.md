# Сесия 5: Бързо изграждане на агенти с ИИ с Foundry Local

## Обобщение

Проектирайте и оркестрирайте ИИ агенти с различни роли, като използвате средата за изпълнение Foundry Local с ниска латентност и защита на поверителността. Ще дефинирате роли на агенти, стратегии за памет, модели за извикване на инструменти и графи на изпълнение. Сесията представя шаблони за начална структура, които можете да разширите с Chainlit или LangGraph. Началният проект надгражда съществуващия пример за архитектура на агент, като добавя устойчиво съхранение на паметта и механизми за оценяване.

## Цели на обучението

- **Дефиниране на роли**: Системни подкани и граници на възможностите
- **Реализиране на памет**: Краткосрочна (разговорна), дългосрочна (векторна / файлова), временни чернови
- **Изграждане на работни потоци**: Последователни, разклонени и паралелни стъпки на агентите
- **Интегриране на инструменти**: Шаблон за извикване на леки функционални инструменти
- **Оценяване**: Основно проследяване и оценяване на резултатите въз основа на критерии

## Предварителни изисквания

- Завършени сесии 1–4
- Python с `foundry-local-sdk`, `openai`, по избор `chainlit`
- Работещи локални модели (поне `qwen3-0.6b`)

### Междуплатформен фрагмент за среда

Windows:
```powershell
py -m venv .venv
 .\.venv\Scripts\Activate.ps1
pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

macOS:
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

Ако изпълнявате агенти от macOS спрямо отдалечена услуга на хост с Windows:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## Демонстрационен план (30 мин)

### 1. Дефиниране на роли на агентите и памет (7 мин)

Създайте `samples/05-agents/agents_core.py`:

```python
#!/usr/bin/env python3
"""Minimal multi-agent scaffolding using Foundry Local (OpenAI-compatible)."""
from openai import OpenAI
from dataclasses import dataclass, field
from typing import List, Dict, Any, Callable
import time, json

client = OpenAI(base_url="http://localhost:<port>/v1", api_key="not-needed")

@dataclass
class AgentMessage:
    role: str
    content: str
    meta: Dict[str, Any] = field(default_factory=dict)

@dataclass
class Agent:
    name: str
    system_prompt: str
    tools: Dict[str, Callable] = field(default_factory=dict)
    memory: List[AgentMessage] = field(default_factory=list)

    def remember(self, role: str, content: str, **meta):
        self.memory.append(AgentMessage(role=role, content=content, meta=meta))

    def context(self, window:int=8):
        recent = self.memory[-window:]
        msgs = [ {"role": "system", "content": self.system_prompt}]
        msgs += [ {"role": m.role, "content": m.content} for m in recent ]
        return msgs

    def act(self, user_input: str, model: str = "qwen3-0.6b", temperature: float=0.4):
        self.remember("user", user_input)
        resp = client.chat.completions.create(
            model=model,
            messages=self.context() + [{"role": "user", "content": user_input}],
            temperature=temperature,
            max_tokens=400
        )
        answer = resp.choices[0].message.content
        self.remember("assistant", answer, model=model)
        return answer

researcher = Agent(
    name="Researcher",
    system_prompt="You gather factual, structured insights concisely."
)
writer = Agent(
    name="Writer",
    system_prompt="You rewrite content for clarity and engagement while preserving facts."
)

def demo():
    q = "Explain why edge inference matters for privacy and latency."
    r = researcher.act(q)
    print("Researcher ->", r[:200], "...\n")
    w = writer.act(f"Rewrite more user-friendly: {r}")
    print("Writer ->", w[:200], "...")

if __name__ == "__main__":
    demo()
```

### 2. Шаблон за начална структура от CLI (3 мин)

```powershell
python samples/05-agents/agents_core.py
```

### 3. Добавяне на извикване на инструменти (7 мин)

Разширете с `samples/05-agents/tools.py`:

```python
from datetime import datetime
import math, json

def tool_time(_:str)->str:
    return f"Current UTC time: {datetime.utcnow().isoformat()}"

def tool_estimate_tokens(text:str)->str:
    approx = len(text.split()) * 1.35
    return f"Estimated tokens ~ {int(approx)}"

TOOLS = {
    "get_time": tool_time,
    "estimate_tokens": tool_estimate_tokens
}
```

Променете `agents_core.py` за да позволите прост синтаксис за инструменти: потребителят въвежда `#tool:get_time` и агентът включва резултата от инструмента в контекста преди генерирането.

### 4. Оркестриран работен поток (6 мин)

Създайте `samples/05-agents/orchestrator.py`:

```python
from agents_core import researcher, writer, Agent
from tools import TOOLS
from openai import OpenAI

client = OpenAI(base_url="http://localhost:<port>/v1", api_key="not-needed")

def inject_tools(agent: Agent, user_input: str) -> str:
    if user_input.startswith('#tool:'):
        name = user_input.split(':',1)[1].strip()
        if name in TOOLS:
            out = TOOLS[name](../../../Workshop/"")
            agent.remember("tool", out, tool=name)
            return f"Tool[{name}] => {out}"
    return None

def pipeline(question: str):
    tool_note = inject_tools(researcher, '#tool:get_time')
    r = researcher.act(question)
    w = writer.act(f"Improve readability:\n{r}\nAdd a friendly summary line.")
    return {"raw": r, "refined": w, "tool": tool_note}

if __name__ == '__main__':
    result = pipeline("List three concrete benefits of local SLM inference for regulated industries.")
    for k,v in result.items():
        print(f"== {k.upper()} ==\n{v}\n")
```

### 5. Начален проект: разширяване `05-agent-architecture` (7 мин)

Добавете:
1. Устойчив слой памет (напр. добавяне на разговори в JSON lines)
2. Прости критерии за оценяване: фактическа достоверност / яснота / заместващи елементи за стил
3. Необязателен интерфейс Chainlit (два раздела: разговор и проследявания)
4. Необязателна машина на състоянията в стил LangGraph (ако се добавя зависимост) за решения за разклоняване

## Контролен списък за проверка

```powershell
foundry run qwen3-0.6b
python samples/05-agents/orchestrator.py
```

Очаквайте структуриран изход от конвейера с бележка за инжектиране на инструменти.

## Преглед на стратегиите за памет

| Слой | Предназначение | Пример |
|-------|---------|---------|
| Краткосрочна | Последователност на диалога | Последните N съобщения |
| Епизодична | Извикване на сесия | JSON за всяка сесия |
| Семантична | Дългосрочно извличане | Векторно хранилище с обобщения |
| Чернова | Стъпки на разсъждение | Вградена верига на мисълта (поверителна) |

## Механизми за оценяване (Концептуално)

```python
evaluation = {
  "factuality": None,  # manual or heuristic
  "clarity": None,
  "style": None,
  "latency_sec": generation_time,
  "model": model_used
}
```

## Отстраняване на неизправности

| Проблем | Причина | Решение |
|-------|------|------------|
| Повтарящи се отговори | Твърде голям прозорец на контекста/малък | Настройте параметъра за прозореца на паметта |
| Инструментът не е извикан | Неправилен синтаксис | Използвайте `#tool:tool_name` формат |
| Бавна оркестрация | Множество студени модели | Предварително изпълнете подгряващи подкани |

## Справки

- Foundry Local SDK: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- LangGraph (незадължителна концепция): https://github.com/langchain-ai/langgraph
- Chainlit: https://docs.chainlit.io

---

**Продължителност на сесията**: 30 мин  
**Трудност**: Напреднала

## Примерен сценарий и съпоставка с работилницата

| Сценарий на работилницата | Сценарий | Цел | Примерна подкана |
|-----------------|----------|-----------|----------------|
| `samples/session05/agents_orchestrator.py` / `notebooks/session05_agents_orchestrator.ipynb` | Бот за проучване на знания, който изготвя удобни за ръководители обобщения | Конвейер с два агента (проучване → редакторска обработка) с възможност за използване на различни модели | Обяснете защо изводите на периферни устройства са важни за съответствието с изискванията. |
| (Разширена) `tools.py` концепция | Добавяне на инструменти за оценка на времето и броя токени | Демонстриране на шаблона за извикване на леки инструменти | #инструмент:get_time |

### Разказ за сценария
Екипът за документация по съответствие се нуждае от бързи вътрешни справки, основани на локални знания, без да изпраща чернови към облачни услуги. Агентът-изследовател събира кратки фактически точки; агентът-редактор ги преработва така, че да са ясни за ръководителите. За оптимизиране на латентността могат да се зададат различни псевдоними на моделите (бърз SLM) срещу стилистична редакция (по-голям модел само при необходимост).

### Примерна среда с множество модели
```powershell
cd Workshop/samples
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=gpt-oss-20b
python -m session05.agents_orchestrator
```

### Структура на проследяването (По избор)
```json
{
    "step": 1,
    "agent": "Researcher",
    "latency_ms": 412.3,
    "tokens_in": 22,
    "tokens_out": 168,
    "model": "qwen3-0.6b"
}
```

Съхранявайте всяка стъпка във файл JSONL за последващо оценяване по критерии.

### Незадължителни подобрения

| Тема | Подобрение | Полза | Примерна реализация |
|-------|------------|---------|-----------------------|
| Роли с множество модели | Различни модели за всеки агент (`AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR`) | Специализация и скорост | Изберете псевдоним чрез променливи на средата, извикайте `chat_once` с псевдоним за всяка роля |
| Структурирани проследявания | JSON проследяване на всяко действие(инструмент, вход, латентност, токени) | Отстраняване на грешки и оценяване | Добавете речник към списък; запишете `.jsonl` в края |
| Устойчиво съхранение на паметта | Контекст на диалога, който може да се презареди | Последователност на сесията | Запишете `Agent.memory` в `sessions/<ts>.json` |
| Регистър на инструментите | Динамично откриване на инструменти | Разширяемост | Поддържайте `TOOLS` речник и проверявайте имената/описание |
| Повторни опити и експоненциално изчакване | Надеждни дълги вериги | Намаляване на временните откази | Обвийте `act` с try/except и експоненциално изчакване |
| Оценяване по критерии | Автоматизирани качествени етикети | Проследяване на подобренията | Вторична подкана към модел: „Оценете яснотата от 1 до 5“ |
| Векторна памет | Семантично извикване | Богат дългосрочен контекст | Вградете обобщенията и извлечете top-k в системното съобщение |
| Поточно предаване на отговори | По-бърза възприемана реакция | Подобрение на UX | Използвайте поточно предаване, щом стане достъпно, и извеждайте частичните токени |
| Детерминистични тестове | Контрол на регресиите | Стабилен CI | Изпълнете с `temperature=0`, фиксирани начални стойности за подкани |
| Паралелно разклоняване | По-бързо проучване на варианти | Пропускателна способност | Използвайте `concurrent.futures` за независими стъпки на агентите |

#### Пример за запис на проследяване

```python
trace.append({
    "agent": agent.name,
    "input": prompt,
    "output_tokens": getattr(usage,'completion_tokens',None),
    "latency_ms": round((end-start)*1000,2),
    "tools_used": list(tool_calls)
})
```

#### Примерна подкана за оценяване

```python
score_prompt = f"Rate clarity (1-5) ONLY as a number for this answer:\n{answer}"
rating, _ = chat_once(PRIMARY_ALIAS, messages=[{"role":"user","content":score_prompt}], max_tokens=4, temperature=0)
```

Съхранявайте (`answer`, `rating`) двойки, за да изградите историческа графика на качеството.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->