# Сесія 5: швидке створення агентів на основі ШІ за допомогою Foundry Local

## Анотація

Проєктуйте й оркеструйте багаторольових агентів ШІ, використовуючи середовище виконання Foundry Local із низькою затримкою та захистом конфіденційності. Ви визначите ролі агентів, стратегії пам’яті, шаблони виклику інструментів і графи виконання. На сесії будуть представлені шаблони каркаса проєкту, які можна розширити за допомогою Chainlit або LangGraph. Стартовий проєкт розширює наявний приклад архітектури агентів, додаючи збереження пам’яті й засоби оцінювання.

## Навчальні цілі

- **Визначити ролі**: Системні підказки й межі можливостей
- **Реалізувати пам’ять**: Короткострокова (розмовна), довгострокова (векторна / файлова), тимчасові чернетки
- **Створити каркас робочих процесів**: Послідовні, розгалужені й паралельні кроки агентів
- **Інтегрувати інструменти**: Полегшений шаблон виклику функцій-інструментів
- **Оцінювати**: Базове трасування й оцінювання результатів за рубрикою

## Необхідні знання

- Пройдено сесії 1–4
- Python із `foundry-local-sdk`, `openai`, за бажанням `chainlit`
- Запущені локальні моделі (щонайменше `qwen3-0.6b`)

### Фрагмент для кросплатформного середовища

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

Якщо агенти запускаються з macOS і звертаються до віддаленої служби на хості Windows:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## План демонстрації (30 хв)

### 1. Визначення ролей агентів і пам’яті (7 хв)

Створіть `samples/05-agents/agents_core.py`:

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

### 2. Шаблон каркаса CLI (3 хв)

```powershell
python samples/05-agents/agents_core.py
```

### 3. Додавання виклику інструментів (7 хв)

Розширте за допомогою `samples/05-agents/tools.py`:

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

Змініть `agents_core.py` так, щоб дозволити простий синтаксис інструментів: користувач вводить `#tool:get_time` і агент додає результат роботи інструмента до контексту перед генерацією.

### 4. Оркестровані робочі процеси (6 хв)

Створіть `samples/05-agents/orchestrator.py`:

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

### 5. Стартовий проєкт: розширення `05-agent-architecture` (7 хв)

Додайте:
1. Рівень постійного зберігання пам’яті (наприклад, додавання розмов у форматі JSON Lines)
2. Просту рубрику оцінювання: фактична точність / чіткість / заповнювачі стилю
3. Необов’язковий інтерфейс Chainlit (дві вкладки: розмова й трасування)
4. Необов’язкова машина станів у стилі LangGraph (якщо додавати залежність) для розгалуження рішень

## Контрольний список перевірки

```powershell
foundry run qwen3-0.6b
python samples/05-agents/orchestrator.py
```

Очікуйте структурований результат конвеєра з приміткою про вставлення інструменту.

## Огляд стратегій пам’яті

| Рівень | Призначення | Приклад |
|-------|---------|---------|
| Короткострокова | Безперервність діалогу | Останні N повідомлень |
| Епізодична | Відтворення сесії | JSON для кожної сесії |
| Семантична | Довгостроковий пошук | Векторне сховище зведень |
| Чернетка | Кроки міркування | Вбудований ланцюжок міркувань (приватний) |

## Засоби оцінювання (Концептуально)

```python
evaluation = {
  "factuality": None,  # manual or heuristic
  "clarity": None,
  "style": None,
  "latency_sec": generation_time,
  "model": model_used
}
```

## Усунення несправностей

| Проблема | Причина | Вирішення |
|-------|------|------------|
| Повторювані відповіді | Надто великий контекст/малий | Налаштуйте параметр розміру вікна пам’яті |
| Інструмент не викликається | Неправильний синтаксис | Використовуйте `#tool:tool_name` формат |
| Повільна оркестрація | Кілька неініціалізованих моделей | Попередньо прогрійте моделі запитами |

## Джерела

- Foundry Local SDK: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- LangGraph (необов’язкова концепція): https://github.com/langchain-ai/langgraph
- Chainlit: https://docs.chainlit.io

---

**Тривалість сесії**: 30 хв  
**Рівень складності**: Просунутий

## Приклад сценарію та структура воркшопу

| Сценарій воркшопу | Сценарій | Мета | Приклад запиту |
|-----------------|----------|-----------|----------------|
| `samples/session05/agents_orchestrator.py` / `notebooks/session05_agents_orchestrator.ipynb` | Бот для пошуку знань, що створює зручні для керівників зведення | Конвеєр із двох агентів (дослідження → редакційне доопрацювання) з можливістю використовувати різні моделі | Поясніть, чому периферійний запуск висновків важливий для дотримання вимог. |
| (Розширена) `tools.py` концепція | Додати інструменти оцінювання часу й кількості токенів | Продемонструвати шаблон полегшеного виклику інструментів | #інструмент:get_time |

### Опис сценарію
Команді з документації щодо відповідності вимогам потрібні швидкі внутрішні довідки на основі локальних знань, без надсилання чернеток до хмарних служб. Агент-дослідник збирає стислий перелік фактів; агент-редактор переписує його для керівників, роблячи текст зрозумілішим. Для оптимізації затримки можна призначати різні псевдоніми моделей (швидка мала мовна модель) проти стилістичного доопрацювання (більшою моделлю лише за потреби).

### Приклад середовища з кількома моделями
```powershell
cd Workshop/samples
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=gpt-oss-20b
python -m session05.agents_orchestrator
```

### Структура трасування (Необов’язково)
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

Зберігайте кожен крок у файлі JSONL для подальшого оцінювання за рубрикою.

### Необов’язкові вдосконалення

| Тема | Вдосконалення | Перевага | Ескіз реалізації |
|-------|------------|---------|-----------------------|
| Ролі з кількома моделями | Різні моделі для кожного агента (`AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR`) | Спеціалізація й швидкість | Виберіть псевдонім зі змінних середовища, викличте `chat_once` із псевдонімом для кожної ролі |
| Структуроване трасування | JSON-трасування кожної дії(інструмент, вхідні дані, затримка, токени) | Налагодження й оцінювання | Додайте dict до списку; запишіть `.jsonl` наприкінці |
| Збереження пам’яті | Контекст діалогу, який можна повторно завантажити | Безперервність сесії | Збережіть `Agent.memory` у `sessions/<ts>.json` |
| Реєстр інструментів | Динамічне виявлення інструментів | Розширюваність | Підтримуйте `TOOLS` dict і аналізуйте назви/опис |
| Повторні спроби й експоненційна затримка | Надійність довгих ланцюжків | Зменшення кількості тимчасових збоїв | Огорніть `act` у try/except і експоненційну затримку |
| Оцінювання за рубрикою | Автоматизовані якісні оцінки | Відстеження покращень | Другий запит до моделі: «Оцініть чіткість від 1 до 5» |
| Векторна пам’ять | Семантичне відтворення | Насичений довгостроковий контекст | Створіть вбудовані подання зведень і додайте до системного повідомлення top-k результатів пошуку |
| Потокові відповіді | Суб’єктивне пришвидшення відповіді | Покращення взаємодії з користувачем | Використовуйте потокову передачу, щойно вона стане доступною, і виводьте часткові токени |
| Детерміновані тести | Контроль регресій | Стабільний CI | Запускайте з `temperature=0`, фіксованими початковими значеннями запитів |
| Паралельне розгалуження | Швидше дослідження варіантів | Пропускна здатність | Використовуйте `concurrent.futures` для незалежних кроків агентів |

#### Приклад запису трасування

```python
trace.append({
    "agent": agent.name,
    "input": prompt,
    "output_tokens": getattr(usage,'completion_tokens',None),
    "latency_ms": round((end-start)*1000,2),
    "tools_used": list(tool_calls)
})
```

#### Приклад простого запиту для оцінювання

```python
score_prompt = f"Rate clarity (1-5) ONLY as a number for this answer:\n{answer}"
rating, _ = chat_once(PRIMARY_ALIAS, messages=[{"role":"user","content":score_prompt}], max_tokens=4, temperature=0)
```

Зберігайте (`answer`, `rating`) пари, щоб створити історичний графік якості.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->