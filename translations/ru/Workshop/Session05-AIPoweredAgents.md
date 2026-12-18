# Занятие 5: быстрое создание AI-агентов с помощью Foundry Local

## Краткое описание

Проектирование и оркестрация многоролевых AI-агентов с использованием среды выполнения Foundry Local с низкой задержкой и защитой конфиденциальности. Вы определите роли агентов, стратегии работы с памятью, шаблоны вызова инструментов и графы выполнения. На занятии рассматриваются шаблоны каркасов, которые можно расширить с помощью Chainlit или LangGraph. Стартовый проект расширяет существующий пример архитектуры агента, добавляя сохранение памяти и средства оценки.

## Цели обучения

- **Определять роли**: Системные промпты и границы возможностей
- **Реализовывать память**: Краткосрочная (диалог), долгосрочная (векторная / файловая)и эфемерные черновики
- **Создавать каркасы рабочих процессов**: Последовательные, разветвляющиеся и параллельные шаги агента
- **Интегрировать инструменты**: Шаблон лёгкого вызова функций-инструментов
- **Оценивать**: Базовая трассировка и оценка результатов по критериям

## Предварительные требования

- Пройдены занятия 1–4
- Python с `foundry-local-sdk`, `openai`, при необходимости `chainlit`
- Запущены локальные модели (как минимум `qwen3-0.6b`)

### Фрагмент для кроссплатформенной среды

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

Если агенты запускаются на macOS и обращаются к удалённой службе на Windows:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## План демонстрации (30 мин)

### 1. Определение ролей агентов и настройка памяти (7 мин)

Создать `samples/05-agents/agents_core.py`:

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

### 2. Шаблон создания каркаса через CLI (3 мин)

```powershell
python samples/05-agents/agents_core.py
```

### 3. Добавление вызова инструмента (7 мин)

Расширить с помощью `samples/05-agents/tools.py`:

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

Изменить `agents_core.py` так, чтобы разрешить простой синтаксис инструментов: пользователь вводит `#tool:get_time` и агент добавляет результат работы инструмента в контекст перед генерацией.

### 4. Оркестрация рабочего процесса (6 мин)

Создать `samples/05-agents/orchestrator.py`:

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

### 5. Стартовый проект: расширение `05-agent-architecture` (7 мин)

Добавить:
1. Слой постоянного хранения памяти (например, добавление диалогов в JSON Lines)
2. Простую систему оценки: фактическая точность / ясность / заполнители стиля
3. Необязательный интерфейс Chainlit (две вкладки: диалог и трассировки)
4. Необязательный автомат состояний в стиле LangGraph (при добавлении зависимости) для решений о ветвлении

## Контрольный список проверки

```powershell
foundry run qwen3-0.6b
python samples/05-agents/orchestrator.py
```

Ожидается структурированный результат конвейера с примечанием о внедрении инструмента.

## Обзор стратегий работы с памятью

| Уровень | Назначение | Пример |
|-------|---------|---------|
| Краткосрочная | Непрерывность диалога | Последние N сообщений |
| Эпизодическая | Воспроизведение сеанса | JSON для каждого сеанса |
| Семантическая | Долгосрочный поиск | Векторное хранилище сводок |
| Черновик | Шаги рассуждения | Встроенная цепочка рассуждений (приватная) |

## Средства оценки (Концептуально)

```python
evaluation = {
  "factuality": None,  # manual or heuristic
  "clarity": None,
  "style": None,
  "latency_sec": generation_time,
  "model": model_used
}
```

## Устранение неполадок

| Проблема | Причина | Решение |
|-------|------|------------|
| Повторяющиеся ответы | Слишком большое контекстное окно/маленькое | Настроить параметр окна памяти |
| Инструмент не вызван | Неверный синтаксис | Использовать формат `#tool:tool_name` формат |
| Медленная оркестрация | Несколько неразогретых моделей | Заранее отправить запросы для прогрева |

## Справочные материалы

- Foundry Local SDK: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- LangGraph (необязательная концепция): https://github.com/langchain-ai/langgraph
- Chainlit: https://docs.chainlit.io

---

**Длительность занятия**: 30 мин  
**Сложность**: Продвинутый уровень

## Пример сценария и план семинара

| Сценарий семинара | Сценарий | Цель | Пример запроса |
|-----------------|----------|-----------|----------------|
| `samples/session05/agents_orchestrator.py` / `notebooks/session05_agents_orchestrator.ipynb` | Бот для исследования знаний, создающий краткие сводки для руководителей | Конвейер из двух агентов (исследование → редакторская доработка) с возможностью использовать разные модели | Объясните, почему периферийный вывод важен для соблюдения нормативных требований. |
| (Расширенная) `tools.py` концепция | Добавить инструменты оценки времени и количества токенов | Продемонстрировать шаблон лёгкого вызова инструмента | #инструмент:get_time |

### Описание сценария
Команде по документации соответствия требованиям нужны быстрые внутренние сводки, составленные на основе локальных знаний, без отправки черновиков в облачные службы. Агент-исследователь собирает краткие фактические тезисы; агент-редактор переписывает их для ясности изложения руководителям. Для оптимизации задержки можно назначить разные псевдонимы моделей (быстрая SLM) и стилистическая доработка (более крупной моделью только при необходимости).

### Пример среды с несколькими моделями
```powershell
cd Workshop/samples
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=gpt-oss-20b
python -m session05.agents_orchestrator
```

### Структура трассировки (Необязательно)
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

Сохранять каждый шаг в файл JSONL для последующей оценки по критериям.

### Необязательные улучшения

| Тема | Улучшение | Преимущество | Пример реализации |
|-------|------------|---------|-----------------------|
| Роли с несколькими моделями | Разные модели для каждого агента (`AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR`) | Специализация и скорость | Выбрать псевдоним через переменные среды, вызвать `chat_once` с псевдонимом для каждой роли |
| Структурированные трассировки | JSON-трассировка каждого действия(инструмент, ввод, задержка, токены) | Отладка и оценка | Добавлять словарь в список; записывать `.jsonl` в конце |
| Сохранение памяти | Перезагружаемый контекст диалога | Непрерывность сеанса | Сохранять `Agent.memory` в `sessions/<ts>.json` |
| Реестр инструментов | Динамическое обнаружение инструментов | Расширяемость | Поддерживать `TOOLS` словарь и исследовать имена/описания |
| Повторные попытки и экспоненциальная задержка | Надёжные длинные цепочки | Сокращение числа временных сбоев | Обернуть `act` в try/и except с экспоненциальной задержкой |
| Оценка по критериям | Автоматизированные качественные метки | Отслеживание улучшений | Второй проход с запросом к модели: «Оцените ясность по шкале от 1 до 5» |
| Векторная память | Семантическое извлечение | Богатый долгосрочный контекст | Векторизовать сводки и извлекать top-k в системное сообщение |
| Потоковые ответы | Более быстрое субъективное восприятие ответа | Улучшение UX | Использовать потоковую передачу, когда она станет доступна, и выводить частичные токены |
| Детерминированные тесты | Контроль регрессий | Стабильная CI | Запускать с `temperature=0`, фиксированными начальными значениями промптов |
| Параллельное ветвление | Более быстрое исследование вариантов | Пропускная способность | Использовать `concurrent.futures` для независимых шагов агентов |

#### Пример записи трассировки

```python
trace.append({
    "agent": agent.name,
    "input": prompt,
    "output_tokens": getattr(usage,'completion_tokens',None),
    "latency_ms": round((end-start)*1000,2),
    "tools_used": list(tool_calls)
})
```

#### Простой запрос для оценки

```python
score_prompt = f"Rate clarity (1-5) ONLY as a number for this answer:\n{answer}"
rating, _ = chat_once(PRIMARY_ALIAS, messages=[{"role":"user","content":score_prompt}], max_tokens=4, temperature=0)
```

Сохранять (`answer`, `rating`) пары, чтобы построить график качества за прошедшее время.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->