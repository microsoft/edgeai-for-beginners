# Посібник із швидкого початку роботи з практикумом

## Передумови

### 1. Установіть Foundry Local

Дотримуйтеся офіційного посібника зі встановлення:
https://github.com/microsoft/Foundry-Local

```bash
# Start Foundry Local service
foundry server start

# Load a small CPU-capable model
foundry run qwen3-0.6b

# Verify service is running
foundry server status
```

### 2. Установіть залежності Python

У каталозі Workshop:

```bash
# Create virtual environment (recommended)
python -m venv .venv

# Activate virtual environment
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# Install requirements
pip install -r requirements.txt
```

## Запуск прикладів Workshop

### Сеанс 01: Базовий чат

```bash
cd Workshop/samples
python -m session01.chat_bootstrap "What are the benefits of local AI?"
```

**Змінні середовища:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
```

### Сеанс 02: Конвеєр RAG

```bash
cd Workshop/samples
python -m session02.rag_pipeline
```

**Змінні середовища:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set RAG_QUESTION="Why use RAG with local inference?"
set EMBED_MODEL=sentence-transformers/all-MiniLM-L6-v2
```

### Сеанс 02: Оцінювання RAG (Ragas)

```bash
cd Workshop/samples
python -m session02.rag_eval_ragas
```

**Примітка**: Потрібно встановити додаткові залежності за допомогою `requirements.txt`

### Сеанс 03: Порівняльне тестування

```bash
cd Workshop/samples
python -m session03.benchmark_oss_models
```

**Змінні середовища:**
```bash
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=5
set BENCH_PROMPT="Explain RAG briefly"
set BENCH_STREAM=1
```

**Вивід**: JSON із показниками затримки, пропускної здатності та часу до першого токена

### Сеанс 04: Порівняння моделей

```bash
cd Workshop/samples
python -m session04.model_compare
```

**Змінні середовища:**
```bash
set SLM_ALIAS=qwen3-0.6b
set LLM_ALIAS=qwen2.5-7b
set COMPARE_PROMPT="List 5 benefits of local AI inference"
```

### Сеанс 05: Оркестрація кількох агентів

```bash
cd Workshop/samples
python -m session05.agents_orchestrator
```

**Змінні середовища:**
```bash
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=qwen3-0.6b
set AGENT_QUESTION="Explain why edge AI matters for compliance"
```

### Сеанс 06: Маршрутизатор моделей

```bash
cd Workshop/samples
python -m session06.models_router
```

**Перевіряє логіку маршрутизації** із кількома намірами (код, підсумовування, класифікація)

### Сеанс 06: Конвеєр

```bash
python -m session06.models_pipeline
```

**Складний багатокроковий конвеєр** із плануванням, виконанням і вдосконаленням

## Скрипти

### Експортувати звіт про порівняльне тестування

```bash
cd Workshop/scripts
python export_benchmark_markdown.py \
    --models "qwen3-0.6b,qwen2.5-0.5b" \
    --prompt "Explain RAG briefly" \
    --rounds 3 \
    --output benchmark_report.md
```

**Вивід**: Таблиця Markdown і показники JSON

### Перевірка шаблонів Markdown CLI

```bash
python lint_markdown_cli.py --verbose
```

**Призначення**: Виявлення застарілих шаблонів CLI у документації

## Тестування

### Швидкі перевірки

```bash
cd Workshop
python -m tests.smoke
```

**Перевіряє**: базову функціональність ключових прикладів

## Усунення несправностей

### Служба не запущена

```bash
# Check status
foundry server status

# Start if not running
foundry server start

# Load a model
foundry run phi-4-mini
```

### Помилки імпорту модулів

```bash
# Ensure virtual environment is activated
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# Reinstall dependencies
pip install -r requirements.txt
```

### Помилки підключення

```bash
# Check endpoint
foundry server status

# Set explicit endpoint if needed
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>
```

### Модель не знайдено

```bash
# List available models
foundry model list

# Download and run a model
foundry run phi-4-mini
```

## Довідник зі змінних середовища

### Основні параметри
| Змінна | За замовчуванням | Опис |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | Залежить | Псевдонім моделі, яку слід використовувати |
| `FOUNDRY_LOCAL_ENDPOINT` | (порожньо) | Підключення до наявної служби, сумісної з OpenAI |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | Необов’язкова URL-адреса прив’язки локальної служби SDK |
| `SHOW_USAGE` | `0` | Показувати статистику використання токенів |
| `RETRY_ON_FAIL` | `1` | Увімкнути логіку повторних спроб |
| `RETRY_BACKOFF` | `1.0` | Початкова затримка перед повторною спробою (секунд) |

### Для окремих сеансів
| Змінна | За замовчуванням | Опис |
|----------|---------|-------------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | Модель векторних представлень |
| `RAG_QUESTION` | Див. приклад | Тестове запитання RAG |
| `BENCH_MODELS` | Залежить | Моделі, розділені комами |
| `BENCH_ROUNDS` | `3` | Кількість ітерацій порівняльного тестування |
| `BENCH_PROMPT` | Див. приклад | Запит для порівняльного тестування |
| `BENCH_STREAM` | `0` | Вимірювати затримку до першого токена |
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | Модель основного агента |
| `AGENT_MODEL_EDITOR` | Основна | Модель агента-редактора |
| `SLM_ALIAS` | `qwen3-0.6b` | Мала мовна модель |
| `LLM_ALIAS` | `qwen2.5-7b` | Велика мовна модель |
| `COMPARE_PROMPT` | Див. приклад | Запит для порівняння |

## Рекомендовані моделі

### Розробка й тестування
- **qwen3-0.6b** - Невеликий варіант для початку, що працює на CPU
- **phi-4-mini** - Збалансовані якість і швидкість
- **qwen2.5-0.5b** - Дуже швидка класифікація
- **qwen3-1.7b** - Більша модель із сімейства Qwen 3

### Виробничі сценарії
- **phi-4-mini** - Загального призначення
- **qwen2.5-coder-0.5b** - Генерація коду
- **qwen2.5-7b** - Високоякісні відповіді

## Документація SDK

- **Foundry Local**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python

## Де отримати допомогу

1. Перевірте стан служби: `foundry server status`
2. Перегляньте журнали: перевірте журнали служби Foundry Local
3. Перегляньте документацію SDK: https://github.com/microsoft/Foundry-Local
4. Перегляньте приклади коду: усі приклади містять докладні рядки документації

## Наступні кроки

1. Послідовно пройдіть усі сеанси практикуму
2. Експериментуйте з різними моделями
3. Змініть приклади відповідно до своїх сценаріїв використання

---

**Останнє оновлення**: 2025-01-08  
**Версія практикуму**: Остання  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->