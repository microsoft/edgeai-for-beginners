# Зразки практичного заняття — коротка довідкова картка

**Останнє оновлення**: 8 жовтня 2025 року

---

## 🚀 Швидкий старт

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

## 📂 Огляд зразків

| Сесія | Зразок | Призначення | Час |
|---------|--------|---------|------|
| 01 | `chat_bootstrap.py` | Базовий чат і потокова передача | ~30 с |
| 02 | `rag_pipeline.py` | RAG із векторними вбудовуваннями | ~45 с |
| 02 | `rag_eval_ragas.py` | Оцінювання RAG | ~60 с |
| 03 | `benchmark_oss_models.py` | Порівняльне тестування моделей | ~2 хв |
| 04 | `model_compare.py` | SLM проти LLM | ~45 с |
| 05 | `agents_orchestrator.py` | Мультиагентна система | ~60 с |
| 06 | `models_router.py` | Маршрутизація намірів | ~45 с |
| 06 | `models_pipeline.py` | Багатокроковий конвеєр | ~60 с |

---

## 🛠️ Змінні середовища

### Основні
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

### Специфічні для сесії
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

## ✅ Перевірка та тестування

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

## 🐛 Усунення несправностей

### Помилка з’єднання
```bash
# Check Foundry Local
foundry server status

# Start if needed
foundry server start
foundry run qwen3-0.6b
```

### Помилка імпорту
```bash
# Install missing dependencies
pip install sentence-transformers ragas==0.4.4 datasets

# Or install all
pip install -r Workshop/requirements.txt
```

### Модель не знайдено
```bash
# List available models
foundry model list

# Download model
foundry model download qwen3-0.6b
```

### Повільна робота
```bash
# Use smaller model
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b

# Reduce benchmark rounds
set BENCH_ROUNDS=1
```

---

## 📖 Типові шаблони

### Базовий чат
```python
from workshop_utils import chat_once

text, usage = chat_once(
    'phi-4-mini',
    messages=[{"role": "user", "content": "Hello"}],
    max_tokens=100,
    temperature=0.7
)
```

### Отримання клієнта
```python
from workshop_utils import get_client

manager, client, model_id = get_client(
    alias='phi-4-mini',
    endpoint=None  # Auto-detect
)
```

### Обробка помилок
```python
try:
    manager, client, model_id = get_client(alias)
except Exception as e:
    print(f"[ERROR] Failed: {e}")
    print("[INFO] Check: foundry server status")
    sys.exit(1)
```

### Потокова передача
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

## 📊 Вибір моделі

| Модель | Розмір | Найкраще підходить для | Швидкість |
|-------|------|----------|-------|
| `qwen2.5-0.5b` | 0.5B | Швидка класифікація | ⚡⚡⚡ |
| `qwen2.5-coder-0.5b` | 0.5B | Швидке генерування коду | ⚡⚡⚡ |
| `qwen3-1.7b` | 1.7B | Творче письмо | ⚡⚡ |
| `phi-3.5-mini` | 3.5B | Код, рефакторинг | ⚡⚡ |
| `qwen3-0.6b` | 0.6B | Загальне призначення, підсумовування | ⚡⚡⚡ |
| `phi-4-mini` | 4B | Загальне призначення, підсумовування | ⚡⚡ |
| `qwen2.5-7b` | 7B | Складні міркування | ⚡ |

---

## 🔗 Ресурси

- **Документація SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Коротка довідка**: `Workshop/FOUNDRY_SDK_QUICKREF.md`

---

## 💡 Поради

1. **Кешуйте клієнти**: `workshop_utils` кешує за вас
2. **Використовуйте менші моделі**: Почніть із `qwen3-0.6b` для тестування
3. **Увімкніть статистику використання**: Установіть `SHOW_USAGE=1` для відстеження токенів
4. **Пакетна обробка**: Послідовно обробляйте кілька запитів
5. **Зменште max_tokens**: Зменшує затримку для швидких відповідей

---

## 🎯 Робочі процеси зі зразками

### Перевірте все
```bash
python scripts/validate_samples.py
python scripts/test_samples.py --quick
```

### Порівняйте моделі
```bash
cd samples
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=3
python -m session03.benchmark_oss_models
```

### Конвеєр RAG
```bash
cd samples
set RAG_QUESTION="What is RAG?"
python -m session02.rag_pipeline
```

### Мультиагентна система
```bash
cd samples
set AGENT_QUESTION="Why edge AI for healthcare?"
python -m session05.agents_orchestrator
```

---

**Швидка допомога**: Запустіть будь-який зразок за допомогою `--help` з каталогу `samples` або перегляньте рядок документації:
```bash
python -c "import session01.chat_bootstrap; help(session01.chat_bootstrap)"
```

---

**Усі зразки оновлено в жовтні 2025 року з урахуванням найкращих практик Foundry Local SDK ✨** ✨

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->