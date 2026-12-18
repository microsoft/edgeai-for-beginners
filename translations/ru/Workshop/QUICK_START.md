# Краткое руководство по началу работы с Workshop

## Предварительные требования

### 1. Установите Foundry Local

Следуйте официальному руководству по установке:
https://github.com/microsoft/Foundry-Local

```bash
# Start Foundry Local service
foundry server start

# Load a small CPU-capable model
foundry run qwen3-0.6b

# Verify service is running
foundry server status
```

### 2. Установите зависимости Python

Из каталога Workshop:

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

## Запуск примеров Workshop

### Сеанс 01: базовый чат

```bash
cd Workshop/samples
python -m session01.chat_bootstrap "What are the benefits of local AI?"
```

**Переменные среды:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
```

### Сеанс 02: конвейер RAG

```bash
cd Workshop/samples
python -m session02.rag_pipeline
```

**Переменные среды:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set RAG_QUESTION="Why use RAG with local inference?"
set EMBED_MODEL=sentence-transformers/all-MiniLM-L6-v2
```

### Сеанс 02: оценка RAG (Ragas)

```bash
cd Workshop/samples
python -m session02.rag_eval_ragas
```

**Примечание**: Требуется установить дополнительные зависимости с помощью `requirements.txt`

### Сеанс 03: тестирование производительности

```bash
cd Workshop/samples
python -m session03.benchmark_oss_models
```

**Переменные среды:**
```bash
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=5
set BENCH_PROMPT="Explain RAG briefly"
set BENCH_STREAM=1
```

**Вывод**: JSON с показателями задержки, пропускной способности и времени до первого токена

### Сеанс 04: сравнение моделей

```bash
cd Workshop/samples
python -m session04.model_compare
```

**Переменные среды:**
```bash
set SLM_ALIAS=qwen3-0.6b
set LLM_ALIAS=qwen2.5-7b
set COMPARE_PROMPT="List 5 benefits of local AI inference"
```

### Сеанс 05: оркестрация нескольких агентов

```bash
cd Workshop/samples
python -m session05.agents_orchestrator
```

**Переменные среды:**
```bash
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=qwen3-0.6b
set AGENT_QUESTION="Explain why edge AI matters for compliance"
```

### Сеанс 06: маршрутизатор моделей

```bash
cd Workshop/samples
python -m session06.models_router
```

**Проверяет логику маршрутизации** для нескольких намерений (код, суммаризация, классификация)

### Сеанс 06: конвейер

```bash
python -m session06.models_pipeline
```

**Сложный многоэтапный конвейер** с планированием, выполнением и доработкой

## Скрипты

### Экспорт отчёта о тестировании производительности

```bash
cd Workshop/scripts
python export_benchmark_markdown.py \
    --models "qwen3-0.6b,qwen2.5-0.5b" \
    --prompt "Explain RAG briefly" \
    --rounds 3 \
    --output benchmark_report.md
```

**Вывод**: Таблица Markdown и метрики JSON

### Проверка шаблонов командной строки Markdown

```bash
python lint_markdown_cli.py --verbose
```

**Назначение**: Обнаружение устаревших шаблонов CLI в документации

## Тестирование

### Дымовые тесты

```bash
cd Workshop
python -m tests.smoke
```

**Тестирует**: базовую функциональность ключевых примеров

## Устранение неполадок

### Служба не запущена

```bash
# Check status
foundry server status

# Start if not running
foundry server start

# Load a model
foundry run phi-4-mini
```

### Ошибки импорта модулей

```bash
# Ensure virtual environment is activated
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# Reinstall dependencies
pip install -r requirements.txt
```

### Ошибки подключения

```bash
# Check endpoint
foundry server status

# Set explicit endpoint if needed
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>
```

### Модель не найдена

```bash
# List available models
foundry model list

# Download and run a model
foundry run phi-4-mini
```

## Справочник переменных среды

### Основная конфигурация
| Переменная | Значение по умолчанию | Описание |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | Зависит от конфигурации | Псевдоним используемой модели |
| `FOUNDRY_LOCAL_ENDPOINT` | (пусто) | Подключение к существующей службе, совместимой с OpenAI |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | Необязательный URL привязки службы локального SDK |
| `SHOW_USAGE` | `0` | Показывать статистику использования токенов |
| `RETRY_ON_FAIL` | `1` | Включить логику повторных попыток |
| `RETRY_BACKOFF` | `1.0` | Начальная задержка перед повторной попыткой (секунд) |

### Для отдельных сеансов
| Переменная | Значение по умолчанию | Описание |
|----------|---------|-------------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | Модель эмбеддингов |
| `RAG_QUESTION` | См. пример | Тестовый вопрос для RAG |
| `BENCH_MODELS` | Зависит от конфигурации | Модели, перечисленные через запятую |
| `BENCH_ROUNDS` | `3` | Число итераций тестирования производительности |
| `BENCH_PROMPT` | См. пример | Запрос для тестирования производительности |
| `BENCH_STREAM` | `0` | Измерение задержки до первого токена |
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | Модель основного агента |
| `AGENT_MODEL_EDITOR` | Основная | Модель агента-редактора |
| `SLM_ALIAS` | `qwen3-0.6b` | Малая языковая модель |
| `LLM_ALIAS` | `qwen2.5-7b` | Большая языковая модель |
| `COMPARE_PROMPT` | См. пример | Запрос для сравнения |

## Рекомендуемые модели

### Разработка и тестирование
- **qwen3-0.6b** — Начальный вариант, работающий на небольшом процессоре
- **phi-4-mini** — Сбалансированное качество и скорость
- **qwen2.5-0.5b** — Очень быстрая классификация
- **qwen3-1.7b** — Более крупный вариант Qwen 3

### Производственные сценарии
- **phi-4-mini** — Универсальная модель
- **qwen2.5-coder-0.5b** — Генерация кода
- **qwen2.5-7b** — Высокое качество ответов

## Документация SDK

- **Foundry Local**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python

## Получение помощи

1. Проверьте состояние службы: `foundry server status`
2. Просмотрите журналы: проверьте журналы службы Foundry Local
3. Проверьте документацию SDK: https://github.com/microsoft/Foundry-Local
4. Просмотрите примеры кода: все примеры снабжены подробными строками документации

## Дальнейшие шаги

1. Пройдите все сеансы Workshop по порядку
2. Поэкспериментируйте с разными моделями
3. Измените примеры кода с учётом своих задач

---

**Дата последнего обновления**: 2025-01-08  
**Версия Workshop**: Последняя  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->