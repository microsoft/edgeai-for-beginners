# Кратко ръководство за начало на работилницата

## Предварителни изисквания

### 1. Инсталирайте Foundry Local

Следвайте официалното ръководство за инсталиране:
https://github.com/microsoft/Foundry-Local

```bash
# Start Foundry Local service
foundry server start

# Load a small CPU-capable model
foundry run qwen3-0.6b

# Verify service is running
foundry server status
```

### 2. Инсталирайте зависимостите за Python

От директорията Workshop:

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

## Стартиране на примерите от работилницата

### Сесия 01: Основен чат

```bash
cd Workshop/samples
python -m session01.chat_bootstrap "What are the benefits of local AI?"
```

**Променливи на средата:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
```

### Сесия 02: RAG конвейер

```bash
cd Workshop/samples
python -m session02.rag_pipeline
```

**Променливи на средата:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set RAG_QUESTION="Why use RAG with local inference?"
set EMBED_MODEL=sentence-transformers/all-MiniLM-L6-v2
```

### Сесия 02: Оценяване на RAG (Ragas)

```bash
cd Workshop/samples
python -m session02.rag_eval_ragas
```

**Забележка**: Изисква инсталиране на допълнителни зависимости чрез `requirements.txt`

### Сесия 03: Сравнителни тестове

```bash
cd Workshop/samples
python -m session03.benchmark_oss_models
```

**Променливи на средата:**
```bash
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=5
set BENCH_PROMPT="Explain RAG briefly"
set BENCH_STREAM=1
```

**Резултат**: JSON с показатели за латентност, пропускателна способност и време до първия токен

### Сесия 04: Сравнение на модели

```bash
cd Workshop/samples
python -m session04.model_compare
```

**Променливи на средата:**
```bash
set SLM_ALIAS=qwen3-0.6b
set LLM_ALIAS=qwen2.5-7b
set COMPARE_PROMPT="List 5 benefits of local AI inference"
```

### Сесия 05: Оркестрация на множество агенти

```bash
cd Workshop/samples
python -m session05.agents_orchestrator
```

**Променливи на средата:**
```bash
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=qwen3-0.6b
set AGENT_QUESTION="Explain why edge AI matters for compliance"
```

### Сесия 06: Маршрутизатор на модели

```bash
cd Workshop/samples
python -m session06.models_router
```

**Проверява логиката за маршрутизиране** с множество намерения (код, обобщаване, класификация)

### Сесия 06: Конвейер

```bash
python -m session06.models_pipeline
```

**Сложен многоетапен конвейер** с планиране, изпълнение и усъвършенстване

## Скриптове

### Експортиране на отчета от сравнителните тестове

```bash
cd Workshop/scripts
python export_benchmark_markdown.py \
    --models "qwen3-0.6b,qwen2.5-0.5b" \
    --prompt "Explain RAG briefly" \
    --rounds 3 \
    --output benchmark_report.md
```

**Резултат**: Таблица в Markdown + показатели в JSON

### Шаблони за CLI команди за проверка на Markdown

```bash
python lint_markdown_cli.py --verbose
```

**Предназначение**: Открива остарели шаблони за CLI команди в документацията

## Тестване

### Бързи тестове

```bash
cd Workshop
python -m tests.smoke
```

**Проверява**: основната функционалност на ключовите примери

## Отстраняване на проблеми

### Услугата не работи

```bash
# Check status
foundry server status

# Start if not running
foundry server start

# Load a model
foundry run phi-4-mini
```

### Грешки при импортиране на модули

```bash
# Ensure virtual environment is activated
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# Reinstall dependencies
pip install -r requirements.txt
```

### Грешки при свързване

```bash
# Check endpoint
foundry server status

# Set explicit endpoint if needed
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>
```

### Моделът не е намерен

```bash
# List available models
foundry model list

# Download and run a model
foundry run phi-4-mini
```

## Справочник за променливите на средата

### Основна конфигурация
| Променлива | Стойност по подразбиране | Описание |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | Различава се | Псевдоним на модела, който да се използва |
| `FOUNDRY_LOCAL_ENDPOINT` | (празно) | Свързване към съществуваща услуга, съвместима с OpenAI |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | Незадължителен URL адрес за обвързване на локална SDK услуга |
| `SHOW_USAGE` | `0` | Показване на статистиката за използването на токени |
| `RETRY_ON_FAIL` | `1` | Активиране на логиката за повторни опити |
| `RETRY_BACKOFF` | `1.0` | Първоначално изчакване преди повторен опит (секунди) |

### Специфични за сесията
| Променлива | Стойност по подразбиране | Описание |
|----------|---------|-------------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | Модел за вграждания |
| `RAG_QUESTION` | Вижте примера | Тестов въпрос за RAG |
| `BENCH_MODELS` | Различава се | Списък от модели, разделени със запетаи |
| `BENCH_ROUNDS` | `3` | Брой итерации на сравнителния тест |
| `BENCH_PROMPT` | Вижте примера | Заявка за сравнителен тест |
| `BENCH_STREAM` | `0` | Измерване на латентността до първия токен |
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | Модел на основния агент |
| `AGENT_MODEL_EDITOR` | Основен | Модел на агента редактор |
| `SLM_ALIAS` | `qwen3-0.6b` | Малък езиков модел |
| `LLM_ALIAS` | `qwen2.5-7b` | Голям езиков модел |
| `COMPARE_PROMPT` | Вижте примера | Заявка за сравнение |

## Препоръчани модели

### Разработка и тестване
- **qwen3-0.6b** - Малък модел за начален етап, който може да работи на CPU
- **phi-4-mini** - Баланс между качество и скорост
- **qwen2.5-0.5b** - Много бърз за класификация
- **qwen3-1.7b** - По-голям вариант на Qwen 3

### Производствени сценарии
- **phi-4-mini** - Модел с общо предназначение
- **qwen2.5-coder-0.5b** - Генериране на код
- **qwen2.5-7b** - Отговори с високо качество

## Документация на SDK

- **Foundry Local**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python

## Получаване на помощ

1. Проверете състоянието на услугата: `foundry server status`
2. Прегледайте регистрационните файлове: проверете регистрационните файлове на услугата Foundry Local
3. Проверете документацията на SDK: https://github.com/microsoft/Foundry-Local
4. Прегледайте примерния код: всички примери съдържат подробни docstring коментари

## Следващи стъпки

1. Преминете последователно през всички сесии на работилницата
2. Експериментирайте с различни модели
3. Променете примерите според нуждите си

---

**Последна актуализация**: 2025-01-08  
**Версия на работилницата**: Най-нова  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->