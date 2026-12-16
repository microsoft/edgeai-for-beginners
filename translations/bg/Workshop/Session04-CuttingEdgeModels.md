# Сесия 4: Изследване на най-новите модели – LLMs, SLMs и локално извеждане

## Резюме

Сравнете големи езикови модели (LLMs) и малки езикови модели (SLMs) за сценарии на локално и облачно извеждане. Научете модели за внедряване, използвайки ускорение на ONNX Runtime, изпълнение с WebGPU и хибридни RAG преживявания. Включва демонстрация на Chainlit RAG с локален модел плюс опционално изследване на OpenWebUI. Ще адаптирате начален проект за WebGPU извеждане и ще оцените възможностите и компромисите между Phi и GPT-OSS-20B по отношение на цена и производителност.

## Цели на обучението

- **Сравнете** SLM и LLM по осите на латентност, памет и качество
- **Внедрете** модели с ONNXRuntime и (където е възможно) WebGPU
- **Изпълнете** извеждане в браузър (демонстрация с опазване на поверителността)
- **Интегрирайте** RAG тръбопровод на Chainlit с локален SLM бекенд
- **Оценете** с помощта на леки качествени + ценови евристики

## Предварителни изисквания

- Сесии 1–3 завършени
- `chainlit` инсталиран (вече в `requirements.txt` за Module08)
- Браузър с поддръжка на WebGPU (Edge / Най-новата версия на Chrome под Windows 11)
- Foundry Local работи (`foundry server status`)

### Бележки за различни платформи

Windows остава основната целева среда. За разработчици на macOS, които чакат родни бинарни файлове:
1. Стартирайте Foundry Local във виртуална машина с Windows 11 (Parallels / UTM) ИЛИ на отдалечена работна станция с Windows.
2. Излагайте услугата само в доверена мрежа и използвайте URL адреса, показан от `foundry server status`, и задайте крайната точка в macOS:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```
3. Използвайте същите стъпки за виртуална Python среда, както в предишните сесии.

Инсталиране на Chainlit (и за двете платформи):
```bash
pip install chainlit
```

## Демонстрационен процес (30 минути)

### 1. Сравнение между Phi (SLM) и GPT-OSS-20B (LLM) (6 минути)

```powershell
foundry run phi-4-mini
foundry run gpt-oss-20b

# Quick capability probes (one-shot non-interactive)
foundry complete phi-4-mini "Summarize retrieval augmented generation in 2 sentences."
foundry complete gpt-oss-20b "Summarize retrieval augmented generation in 2 sentences."

# Basic token / latency test (repeat a few times for intuition)
foundry complete phi-4-mini "List 5 creative IoT edge AI ideas."
foundry complete gpt-oss-20b "List 5 creative IoT edge AI ideas."
```

Проследете: дълбочина на отговорите, фактическа точност, стилово богатство, латентност.

Наблюдавайте промените в производителността след активиране на GPU спрямо само CPU.

### 3. WebGPU извеждане в браузър (6 минути)

Адаптирайте начален проект `04-webgpu-inference` (създайте `samples/04-cutting-edge/webgpu_demo.html`):

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <title>Foundry Local WebGPU Demo</title>
  <style>body{font-family:system-ui;margin:2rem;max-width:820px;} textarea{width:100%;height:120px;} pre{background:#111;color:#eee;padding:1rem;} .resp{white-space:pre-wrap;margin-top:1rem;border:1px solid #444;padding:1rem;border-radius:6px;}</style>
</head>
<body>
  <h1>WebGPU Inference (Experimental)</h1>
  <p>Demonstration placeholder for a WebGPU-backed transformer (concept). Replace with actual JS runtime once exposed by Foundry Local or associated runtime libs.</p>
  <textarea id="prompt" placeholder="Enter your prompt..."></textarea>
  <button id="run">Generate</button>
  <div id="out" class="resp"></div>
  <script>
    document.getElementById('run').onclick = async () => {
      const p = document.getElementById('prompt').value.trim();
      if(!p) return;
      document.getElementById('out').textContent = 'Running (simulated)...';
      // Placeholder: in a real implementation you'd call into a WASM/WebGPU pipeline or local gateway endpoint.
      const resp = await fetch('http://localhost:<port>/v1/chat/completions', {
        method: 'POST', headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          model: 'qwen3-0.6b-generic-cpu:4',
          messages: [ { role: 'user', content: p } ],
          max_tokens: 200, temperature: 0.5
        })
      }).then(r=>r.json()).catch(e=>({error:e.toString()}));
      if(resp.error){
        document.getElementById('out').textContent = 'Error: '+resp.error;
      } else {
        document.getElementById('out').textContent = resp.choices?.[0]?.message?.content || JSON.stringify(resp,null,2);
      }
    };
  </script>
</body>
</html>
```

Отворете файла в браузър; наблюдавайте локалния кръгов процес с ниска латентност.

### 4. Chainlit RAG чат приложение (7 минути)

Минимален `samples/04-cutting-edge/chainlit_app.py`:

```python
#!/usr/bin/env python3
"""Chainlit RAG demo using Foundry Local SLM as backend."""
import chainlit as cl
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

DOCS = [
  "Foundry Local enables local model execution with OpenAI-compatible APIs.",
  "RAG combines retrieval and generation for grounded answers.",
  "SLMs provide efficiency advantages on constrained hardware."  
]

FoundryLocalManager.initialize(
    Configuration(
        app_name="edgeai-workshop-session04",
        web=Configuration.WebService(urls="http://127.0.0.1:0"),
    )
)
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen3-0.6b")
if model is None:
    raise ValueError("Model 'qwen3-0.6b' was not found in the Foundry Local catalog")
model.download()
model.load()
manager.start_web_service()
client = OpenAI(
    base_url=f"{manager.urls[0].rstrip('/')}/v1",
    api_key="none",
)

def build_context(query: str):
    # Naive lexical scoring
    scored = sorted(DOCS, key=lambda d: sum(w in d.lower() for w in query.lower().split()), reverse=True)
    return "\n".join(scored[:2])

@cl.on_message
async def main(message: cl.Message):
    ctx = build_context(message.content)
    resp = client.chat.completions.create(
        model=model.id,
        messages=[
            {"role": "system", "content": "Answer using ONLY the provided context. If insufficient, say so."},
            {"role": "user", "content": f"Context:\n{ctx}\n\nQuestion: {message.content}"}
        ],
        max_tokens=300,
        temperature=0.3
    )
    await cl.Message(content=resp.choices[0].message.content).send()
```

Стартирайте:

```powershell
chainlit run samples/04-cutting-edge/chainlit_app.py -w
```

### 5. Начален проект: Адаптирайте `04-webgpu-inference` (6 минути)

Резултати:
- Заменете логиката за извличане на заместители с поточни токени (използвайте варианта на крайна точка `stream=True`, когато е активиран)
- Добавете диаграма за латентност (клиентска страна) за превключване между phi и gpt-oss-20b
- Вградете контекста на RAG (текстово поле за справочни документи)

## Евристики за оценка

| Категория | Phi-4-mini | GPT-OSS-20B | Наблюдение |
|-----------|------------|-------------|------------|
| Латентност (студено) | Бърза | По-бавна | SLM се загрява бързо |
| Памет | Ниска | Висока | Възможност за устройство |
| Спазване на контекста | Добро | Силно | По-големият модел може да бъде по-описателен |
| Цена (локално) | Минимална | По-висока (ресурси) | Компромис между енергия/време |
| Най-добър случай на употреба | Приложения на ръба | Дълбоко разсъждение | Възможен хибриден тръбопровод |

## Валидиране на средата

```powershell
# List catalog (no --running flag; loaded models are those you have previously run)
foundry model list

# For runtime metrics use the Python benchmark script (Session 3) and OS tools (Task Manager / nvidia-smi) instead of 'model stats'
# Example:
#   cd Workshop/samples
#   set BENCH_MODELS=phi-4-mini,gpt-oss-20b
#   python -m session03.benchmark_oss_models
```

## Отстраняване на проблеми

| Симптом | Причина | Действие |
|---------|---------|----------|
| Неуспешно извличане на уеб страница | CORS или услугата е прекъсната | Използвайте `curl`, за да проверите крайна точка; активирайте CORS прокси, ако е необходимо |
| Празен Chainlit | Средата не е активна | Активирайте venv и преинсталирайте зависимости |
| Висока латентност | Моделът току-що е зареден | Загрейте с малка последователност от подканващи |

## Референции

- Foundry Local SDK: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- Документация на Chainlit: https://docs.chainlit.io
- Оценка на RAG (Ragas): https://docs.ragas.io

---

**Продължителност на сесията**: 30 минути  
**Трудност**: Напреднала

## Примерен сценарий и картографиране на работилница

| Артефакти от работилницата | Сценарий | Цел | Източник на данни / подканващи |
|----------------------------|----------|-----|--------------------------------|
| `samples/session04/model_compare.py` / `notebooks/session04_model_compare.ipynb` | Екип по архитектура, оценяващ SLM спрямо LLM за генератор на резюмета за ръководството | Количествено определяне на латентност + разлика в използването на токени | Единична променлива на средата `COMPARE_PROMPT` |
| `chainlit_app.py` (демо на RAG) | Прототип на вътрешен помощник за знания | Основа за кратки отговори с минимално лексикално извличане | Вградени `DOCS` списък във файла |
| `webgpu_demo.html` | Преглед на футуристично извеждане в браузър на устройството | Показване на локален кръгов процес с ниска латентност + разказ за UX | Само жив потребителски подканващ |

### Разказ за сценария
Продуктовата организация иска генератор за резюмета за ръководството. Лек SLM (phi‑4‑mini) създава чернови на резюмета; по-голям LLM (gpt‑oss‑20b) може да ги усъвършенства само за доклади с висок приоритет. Скриптовете от сесията улавят емпирични латентност и метрики за токени, за да оправдаят хибридния дизайн, докато демонстрацията на Chainlit илюстрира как основното извличане поддържа фактологичността на отговорите от малкия модел. Концептуалната страница за WebGPU предоставя визия за напълно клиентска обработка, когато ускорението на браузъра узрее.

### Минимален контекст на RAG (Chainlit)
```python
DOCS = [
  "Foundry Local enables local model execution with OpenAI-compatible APIs.",
  "RAG combines retrieval and generation for grounded answers.",
  "SLMs provide efficiency advantages on constrained hardware."
]
```

### Хибриден поток Чернова→Усъвършенстване (Псевдо)
```python
draft, _ = chat_once('phi-4-mini', messages=[{"role":"user","content":prompt}], max_tokens=280)
if len(draft) < 600:  # heuristic: escalate only for longer briefs or flagged topics
    final = draft
else:
    final, _ = chat_once('gpt-oss-20b', messages=[{"role":"user","content":f"Refine and polish:\n{draft}"}], max_tokens=220)
```

Проследете и двата компонента на латентността, за да отчетете средната смесена цена.

### Опционални подобрения

| Фокус | Подобрение | Защо | Подсказка за имплементация |
|-------|------------|------|---------------------------|
| Сравнителни метрики | Проследяване на използването на токени + латентност на първия токен | Холистичен поглед върху производителността | Използвайте подобрен скрипт за бенчмарк (Сесия 3) с `BENCH_STREAM=1` |
| Хибриден тръбопровод | Чернова SLM → Усъвършенстване LLM | Намаляване на латентността и цената | Генерирайте с phi-4-mini, усъвършенствайте резюмето с gpt-oss-20b |
| Поточно UI | По-добър UX в Chainlit | Инкрементална обратна връзка | Използвайте `stream=True`, когато локалното поточно предаване е активирано; натрупвайте части |
| Кеширане на WebGPU | По-бързо инициализиране на JS | Намаляване на времето за повторно компилиране | Кеширайте компилирани артефакти на шейдъри (бъдеща възможност за изпълнение) |
| Детерминиран QA набор | Справедливо сравнение на модели | Премахване на вариациите | Фиксиран списък с подканващи + `temperature=0` за оценъчни изпълнения |
| Оценка на изхода | Структуриран качествен поглед | Надхвърляне на анекдотите | Прост рубрикатор: съгласуваност / фактологичност / краткост (1–5) |
| Бележки за енергия / ресурси | Дискусия в клас | Показване на компромиси | Използвайте OS монитори (Task Manager, `nvidia-smi`) + изходи от скриптове за бенчмарк |
| Емулация на разходи | Предварително оправдание за облак | Планиране на мащабиране | Картирайте токени към хипотетични облачни цени за разказ за TCO |
| Разграждане на латентността | Идентифициране на тесни места | Целеви оптимизации | Измерете подготовка на подканващи, изпращане на заявка, първи токен, пълно завършване |
| RAG + LLM резервен вариант | Мрежа за безопасност на качеството | Подобряване на трудни запитвания | Ако дължината на отговора на SLM < праг или ниска увереност → ескалирайте |

#### Примерен хибриден модел Чернова/Усъвършенстване

```python
draft, _ = chat_once('phi-4-mini', messages=[{"role":"user","content":task}], max_tokens=300, temperature=0.4)
refine, _ = chat_once('gpt-oss-20b', messages=[{"role":"user","content":f"Improve clarity but keep facts:\n{draft}"}], max_tokens=220, temperature=0.3)
```

#### Скица за разбивка на латентността

```python
import time
t0 = time.time(); # build messages
prep_ms = (time.time()-t0)*1000
t1 = time.time(); text,_ = chat_once(alias, messages=msgs, max_tokens=180)
full_ms = (time.time()-t1)*1000
print({"prep_ms": prep_ms, "full_gen_ms": full_ms})
```

Използвайте последователна рамка за измерване между моделите за справедливи сравнения.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->