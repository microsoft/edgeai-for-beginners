# Кратки водич за почетак рада са радионицом

## Предуслови

### 1. Инсталирајте Foundry Local

Пратите званични водич за инсталацију:
https://github.com/microsoft/Foundry-Local

```bash
# Start Foundry Local service
foundry server start

# Load a small CPU-capable model
foundry run qwen3-0.6b

# Verify service is running
foundry server status
```

### 2. Инсталирајте Python зависности

Из директоријума Workshop:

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

## Покретање примера из радионице

### Сесија 01: Основно ћаскање

```bash
cd Workshop/samples
python -m session01.chat_bootstrap "What are the benefits of local AI?"
```

**Променљиве окружења:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
```

### Сесија 02: RAG цевовод

```bash
cd Workshop/samples
python -m session02.rag_pipeline
```

**Променљиве окружења:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set RAG_QUESTION="Why use RAG with local inference?"
set EMBED_MODEL=sentence-transformers/all-MiniLM-L6-v2
```

### Сесија 02: RAG евалуација (Ragas)

```bash
cd Workshop/samples
python -m session02.rag_eval_ragas
```

**Напомена**: Захтева инсталирање додатних зависности помоћу `requirements.txt`

### Сесија 03: Бенчмарковање

```bash
cd Workshop/samples
python -m session03.benchmark_oss_models
```

**Променљиве окружења:**
```bash
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=5
set BENCH_PROMPT="Explain RAG briefly"
set BENCH_STREAM=1
```

**Излаз**: JSON са метрикама кашњења, пропусности и времена до првог токена

### Сесија 04: Поређење модела

```bash
cd Workshop/samples
python -m session04.model_compare
```

**Променљиве окружења:**
```bash
set SLM_ALIAS=qwen3-0.6b
set LLM_ALIAS=qwen2.5-7b
set COMPARE_PROMPT="List 5 benefits of local AI inference"
```

### Сесија 05: Оркестрација више агената

```bash
cd Workshop/samples
python -m session05.agents_orchestrator
```

**Променљиве окружења:**
```bash
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=qwen3-0.6b
set AGENT_QUESTION="Explain why edge AI matters for compliance"
```

### Сесија 06: Рутер модела

```bash
cd Workshop/samples
python -m session06.models_router
```

**Тестира логику усмеравања** са више намера (код, резимирање, класификација)

### Сесија 06: Цевовод

```bash
python -m session06.models_pipeline
```

**Сложен вишекорачни цевовод** са планирањем, извршавањем и дорађивањем

## Скрипте

### Извоз извештаја о бенчмарковању

```bash
cd Workshop/scripts
python export_benchmark_markdown.py \
    --models "qwen3-0.6b,qwen2.5-0.5b" \
    --prompt "Explain RAG briefly" \
    --rounds 3 \
    --output benchmark_report.md
```

**Излаз**: Markdown табела + JSON метрике

### Обрасци Markdown CLI линтера

```bash
python lint_markdown_cli.py --verbose
```

**Сврха**: Откривање застарелих CLI образаца у документацији

## Тестирање

### Тестови основне функционалности

```bash
cd Workshop
python -m tests.smoke
```

**Тестира**: Основну функционалност кључних примера

## Решавање проблема

### Услуга није покренута

```bash
# Check status
foundry server status

# Start if not running
foundry server start

# Load a model
foundry run phi-4-mini
```

### Грешке при увозу модула

```bash
# Ensure virtual environment is activated
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# Reinstall dependencies
pip install -r requirements.txt
```

### Грешке при повезивању

```bash
# Check endpoint
foundry server status

# Set explicit endpoint if needed
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>
```

### Модел није пронађен

```bash
# List available models
foundry model list

# Download and run a model
foundry run phi-4-mini
```

## Референца променљивих окружења

### Основна конфигурација
| Променљива | Подразумевана вредност | Опис |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | Разликује се | Псеудоним модела који треба користити |
| `FOUNDRY_LOCAL_ENDPOINT` | (празно) | Повежите се са постојећом услугом компатибилном са OpenAI-јем |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | Опционална URL адреса за повезивање локалне SDK услуге |
| `SHOW_USAGE` | `0` | Прикажи статистику коришћења токена |
| `RETRY_ON_FAIL` | `1` | Омогући логику поновног покушаја |
| `RETRY_BACKOFF` | `1.0` | Почетно кашњење поновног покушаја (секунде) |

### Посебно за сесију
| Променљива | Подразумевана вредност | Опис |
|----------|---------|-------------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | Модел за уграђивање |
| `RAG_QUESTION` | Погледајте пример | Питање за RAG тест |
| `BENCH_MODELS` | Разликује се | Модели раздвојени зарезима |
| `BENCH_ROUNDS` | `3` | Број итерација бенчмарковања |
| `BENCH_PROMPT` | Погледајте пример | Упит за бенчмарковање |
| `BENCH_STREAM` | `0` | Мери кашњење до првог токена |
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | Модел примарног агента |
| `AGENT_MODEL_EDITOR` | Примарни | Модел агента за уређивање |
| `SLM_ALIAS` | `qwen3-0.6b` | Мали језички модел |
| `LLM_ALIAS` | `qwen2.5-7b` | Велики језички модел |
| `COMPARE_PROMPT` | Погледајте пример | Упит за поређење |

## Препоручени модели

### Развој и тестирање
- **qwen3-0.6b** - Добар почетни избор за мање захтевне CPU-ове
- **phi-4-mini** - Уравнотежен однос квалитета и брзине
- **qwen2.5-0.5b** - Веома брз за класификацију
- **qwen3-1.7b** - Већа опција из породице Qwen 3

### Продукциони сценарији
- **phi-4-mini** - За општу намену
- **qwen2.5-coder-0.5b** - Генерисање кода
- **qwen2.5-7b** - Одговори високог квалитета

## SDK документација

- **Foundry Local**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python

## Потражите помоћ

1. Проверите статус услуге: `foundry server status`
2. Прегледајте евиденције: Проверите евиденције услуге Foundry Local
3. Проверите SDK документацију: https://github.com/microsoft/Foundry-Local
4. Прегледајте пример кода: Сви примери садрже детаљне docstring коментаре

## Следећи кораци

1. Завршите све сесије радионице редом
2. Експериментишите са различитим моделима
3. Прилагодите примере својим случајевима употребе

---

**Последње ажурирање**: 2025-01-08  
**Верзија радионице**: Најновија  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->