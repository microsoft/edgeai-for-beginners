# Примеры для практикума — краткая справочная карточка

**Последнее обновление**: 8 октября 2025 г.

---

## 🚀 Быстрый старт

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

## 📂 Обзор примеров

| Сессия | Пример | Назначение | Время |
|---------|--------|---------|------|
| 01 | `chat_bootstrap.py` | Базовый чат и потоковая передача | ~30 с |
| 02 | `rag_pipeline.py` | RAG с эмбеддингами | ~45 с |
| 02 | `rag_eval_ragas.py` | Оценка RAG | ~60 с |
| 03 | `benchmark_oss_models.py` | Сравнение производительности моделей | ~2 мин |
| 04 | `model_compare.py` | SLM и LLM | ~45 с |
| 05 | `agents_orchestrator.py` | Мультиагентная система | ~60 с |
| 06 | `models_router.py` | Маршрутизация намерений | ~45 с |
| 06 | `models_pipeline.py` | Многоэтапный конвейер | ~60 с |

---

## 🛠️ Переменные среды

### Основные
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

### Для отдельных сессий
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

## ✅ Проверка и тестирование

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

## 🐛 Устранение неполадок

### Ошибка подключения
```bash
# Check Foundry Local
foundry server status

# Start if needed
foundry server start
foundry run qwen3-0.6b
```

### Ошибка импорта
```bash
# Install missing dependencies
pip install sentence-transformers ragas==0.4.4 datasets

# Or install all
pip install -r Workshop/requirements.txt
```

### Модель не найдена
```bash
# List available models
foundry model list

# Download model
foundry model download qwen3-0.6b
```

### Низкая производительность
```bash
# Use smaller model
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b

# Reduce benchmark rounds
set BENCH_ROUNDS=1
```

---

## 📖 Типовые шаблоны

### Базовый чат
```python
from workshop_utils import chat_once

text, usage = chat_once(
    'phi-4-mini',
    messages=[{"role": "user", "content": "Hello"}],
    max_tokens=100,
    temperature=0.7
)
```

### Получение клиента
```python
from workshop_utils import get_client

manager, client, model_id = get_client(
    alias='phi-4-mini',
    endpoint=None  # Auto-detect
)
```

### Обработка ошибок
```python
try:
    manager, client, model_id = get_client(alias)
except Exception as e:
    print(f"[ERROR] Failed: {e}")
    print("[INFO] Check: foundry server status")
    sys.exit(1)
```

### Потоковая передача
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

## 📊 Выбор модели

| Модель | Размер | Оптимально для | Скорость |
|-------|------|----------|-------|
| `qwen2.5-0.5b` | 0,5B | Быстрая классификация | ⚡⚡⚡ |
| `qwen2.5-coder-0.5b` | 0,5B | Быстрая генерация кода | ⚡⚡⚡ |
| `qwen3-1.7b` | 1,7B | Творческое письмо | ⚡⚡ |
| `phi-3.5-mini` | 3,5B | Код, рефакторинг | ⚡⚡ |
| `qwen3-0.6b` | 0,6B | Универсальные задачи, суммаризация | ⚡⚡⚡ |
| `phi-4-mini` | 4B | Универсальные задачи, суммаризация | ⚡⚡ |
| `qwen2.5-7b` | 7B | Сложные рассуждения | ⚡ |

---

## 🔗 Ресурсы

- **Документация SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Краткая справка**: `Workshop/FOUNDRY_SDK_QUICKREF.md`

---

## 💡 Советы

1. **Кэшируйте клиентов**: `workshop_utils` кэширует за вас
2. **Используйте модели поменьше**: Начните с `qwen3-0.6b` для тестирования
3. **Включите статистику использования**: Задайте `SHOW_USAGE=1` для отслеживания токенов
4. **Пакетная обработка**: Последовательно обрабатывайте несколько запросов
5. **Уменьшите max_tokens**: Снижает задержку при получении быстрых ответов

---

## 🎯 Примеры рабочих процессов

### Протестируйте всё
```bash
python scripts/validate_samples.py
python scripts/test_samples.py --quick
```

### Сравните производительность моделей
```bash
cd samples
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=3
python -m session03.benchmark_oss_models
```

### Конвейер RAG
```bash
cd samples
set RAG_QUESTION="What is RAG?"
python -m session02.rag_pipeline
```

### Мультиагентная система
```bash
cd samples
set AGENT_QUESTION="Why edge AI for healthcare?"
python -m session05.agents_orchestrator
```

---

**Быстрая помощь**: Запустите любой пример с помощью `--help` из каталога `samples` или проверьте строку документации:
```bash
python -c "import session01.chat_bootstrap; help(session01.chat_bootstrap)"
```

---

**Все примеры обновлены в октябре 2025 года с учетом рекомендаций по работе с Foundry Local SDK** ✨

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->