# Примери за уъркшопа — кратка справочна карта

**Последна актуализация**: 8 октомври 2025 г.

---

## 🚀 Бърз старт

```bash
# 1. Ensure Foundry Local is running
foundry server status
foundry run qwen3-0.6b

# 2. Install dependencies
pip install -r Workshop/requirements.txt

# 3. Run a sample
cd Workshop/samples
python -m session01.chat_bootstrap "What is edge AI?"
```

---

## 📂 Общ преглед на примерите

| Сесия | Пример | Предназначение | Време |
|---------|--------|---------|------|
| 01 | `chat_bootstrap.py` | Основен чат + поточно предаване | ~30 сек. |
| 02 | `rag_pipeline.py` | RAG с вграждания | ~45 сек. |
| 02 | `rag_eval_ragas.py` | Оценяване на RAG | ~60 сек. |
| 03 | `benchmark_oss_models.py` | Сравнителен тест на модели | ~2 мин. |
| 04 | `model_compare.py` | SLM срещу LLM | ~45 сек. |
| 05 | `agents_orchestrator.py` | Многоагентна система | ~60 сек. |
| 06 | `models_router.py` | Маршрутизиране по намерение | ~45 сек. |
| 06 | `models_pipeline.py` | Многоетапен конвейер | ~60 сек. |

---

## 🛠️ Променливи на средата

### Основни
```bash
# Choose model
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b

# Connect to an existing service (optional)
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1

# Or bind the local SDK service to a custom port
set FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Show token usage
set SHOW_USAGE=1
```

### Специфични за сесията
```bash
# Session 02: RAG
set RAG_QUESTION="What is local inference?"
set EMBED_MODEL=sentence-transformers/all-MiniLM-L6-v2

# Session 03: Benchmarking
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=3
set BENCH_STREAM=1

# Session 04: Comparison
set SLM_ALIAS=qwen3-0.6b
set LLM_ALIAS=qwen2.5-7b

# Session 05: Agents
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_QUESTION="Why use edge AI?"

# Session 06: Pipeline
set PIPELINE_TASK="Your task here"
```

---

## ✅ Проверка и тестване

```bash
# Validate syntax and imports
python scripts/validate_samples.py

# Validate specific session
python scripts/validate_samples.py --session 01

# Run smoke tests
python scripts/test_samples.py --quick

# Verbose testing
python scripts/test_samples.py --verbose
```

---

## 🐛 Отстраняване на неизправности

### Грешка при свързване
```bash
# Check Foundry Local
foundry server status

# Start if needed
foundry server start
foundry run qwen3-0.6b
```

### Грешка при импортиране
```bash
# Install missing dependencies
pip install sentence-transformers ragas==0.4.4 datasets

# Or install all
pip install -r Workshop/requirements.txt
```

### Моделът не е намерен
```bash
# List available models
foundry model list

# Download model
foundry model download qwen3-0.6b
```

### Бавна работа
```bash
# Use smaller model
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b

# Reduce benchmark rounds
set BENCH_ROUNDS=1
```

---

## 📖 Често срещани шаблони

### Основен чат
```python
from workshop_utils import chat_once

text, usage = chat_once(
    'phi-4-mini',
    messages=[{"role": "user", "content": "Hello"}],
    max_tokens=100,
    temperature=0.7
)
```

### Получаване на клиент
```python
from workshop_utils import get_client

manager, client, model_id = get_client(
    alias='phi-4-mini',
    endpoint=None  # Auto-detect
)
```

### Обработка на грешки
```python
try:
    manager, client, model_id = get_client(alias)
except Exception as e:
    print(f"[ERROR] Failed: {e}")
    print("[INFO] Check: foundry server status")
    sys.exit(1)
```

### Поточно предаване
```python
stream = client.chat.completions.create(
    model=model_id,
    messages=messages,
    stream=True
)

for chunk in stream:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
```

---

## 📊 Избор на модел

| Модел | Размер | Най-подходящ за | Скорост |
|-------|------|----------|-------|
| `qwen2.5-0.5b` | 0,5B | Бърза класификация | ⚡⚡⚡ |
| `qwen2.5-coder-0.5b` | 0,5B | Бързо генериране на код | ⚡⚡⚡ |
| `qwen3-1.7b` | 1,7B | Творческо писане | ⚡⚡ |
| `phi-3.5-mini` | 3,5B | Код, рефакториране | ⚡⚡ |
| `qwen3-0.6b` | 0,6B | Обща употреба, обобщаване | ⚡⚡⚡ |
| `phi-4-mini` | 4B | Обща употреба, обобщаване | ⚡⚡ |
| `qwen2.5-7b` | 7B | Сложни разсъждения | ⚡ |

---

## 🔗 Ресурси

- **Документация на SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Кратка справка**: `Workshop/FOUNDRY_SDK_QUICKREF.md`

---

## 💡 Съвети

1. **Кеширайте клиентите**: `workshop_utils` кешира вместо вас
2. **Използвайте по-малки модели**: Започнете с `qwen3-0.6b` за тестване
3. **Включете статистиката за използването**: Задайте `SHOW_USAGE=1` за проследяване на токените
4. **Пакетна обработка**: Обработвайте последователно няколко подкани
5. **Намалете max_tokens**: Намалява забавянето за бързи отговори

---

## 🎯 Работни потоци с примери

### Тествайте всичко
```bash
python scripts/validate_samples.py
python scripts/test_samples.py --quick
```

### Сравнете моделите
```bash
cd samples
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=3
python -m session03.benchmark_oss_models
```

### RAG конвейер
```bash
cd samples
set RAG_QUESTION="What is RAG?"
python -m session02.rag_pipeline
```

### Многоагентна система
```bash
cd samples
set AGENT_QUESTION="Why edge AI for healthcare?"
python -m session05.agents_orchestrator
```

---

**Бърза помощ**: Стартирайте който и да е пример с `--help` от директорията `samples` или проверете docstring-а:
```bash
python -c "import session01.chat_bootstrap; help(session01.chat_bootstrap)"
```

---

**Всички примери са актуализирани през октомври 2025 г. в съответствие с най-добрите практики за Foundry Local SDK ✨** ✨

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->