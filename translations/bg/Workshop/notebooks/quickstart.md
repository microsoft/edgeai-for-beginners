# Работни тетрадки — кратко ръководство за бърз старт

## Съдържание

- [Предварителни изисквания](#prerequisites)
- [Първоначална настройка](#initial-setup)
- [Сесия 04: Сравнение на модели](#session-04-model-comparison)
- [Сесия 05: Оркестратор с множество агенти](#session-05-multi-agent-orchestrator)
- [Сесия 06: Маршрутизиране на модели според намерението](#session-06-intent-based-model-routing)
- [Променливи на средата](#environment-variables)
- [Често използвани команди](#common-commands)

---

## Предварителни изисквания

### 1. Инсталиране на Foundry Local

**Windows:**
```bash
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Проверка на инсталацията:**
```bash
foundry --version
```

### 2. Инсталиране на зависимости за Python

```bash
cd Workshop
pip install -r requirements.txt
```

Или инсталирайте поотделно:
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0" numpy requests
```

---

## Първоначална настройка

### Стартиране на услугата Foundry Local

**Необходимо е преди стартирането на която и да е тетрадка:**

```bash
# Start the service
foundry server start

# Verify it's running
foundry server status
```

Очакван резултат:
```
✅ Service started successfully
Endpoint: http://localhost:<port>
```

### Изтегляне и зареждане на модели

По подразбиране тетрадките използват следните модели:

```bash
# Download models (first time only - may take several minutes)
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini
foundry model download qwen2.5-0.5b

# Load models into memory
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

### Проверка на настройката

```bash
# List loaded models
foundry model list

# Check service health
curl http://localhost:<port>/v1/models
```

---

## Сесия 04: Сравнение на модели

### Цел
Сравнете производителността на малките езикови модели (SLM) и големите езикови модели (LLM).

### Бърза настройка

```bash
# Start service (if not already running)
foundry server start

# Load required models
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

### Стартиране на тетрадката

1. **Отворете** `session04_model_compare.ipynb` във VS Code или Jupyter
2. **Рестартирайте ядрото** (Ядро → Рестартиране на ядрото)
3. **Изпълнете всички клетки** последователно

### Основни настройки

**Модели по подразбиране:**
- **SLM:** `phi-4-mini` (~4 GB RAM, по-бърз)
- **LLM:** `qwen2.5-1.5b` (~3 GB RAM, оптимизиран за памет)

**Променливи на средата (по избор):**
```python
import os
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'
```

### Очакван резултат

```
================================================================================
COMPARISON SUMMARY
================================================================================
Alias                Latency(s)      Tokens     Route
--------------------------------------------------------------------------------
phi-4-mini           1.234           150        chat.completions
qwen2.5-1.5b           2.456           180        chat.completions
================================================================================

💡 SLM is 1.99x faster than LLM for this prompt
```

### Персонализиране

**Използване на други модели:**
```python
os.environ['SLM_ALIAS'] = 'phi-3.5-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
```

**Персонализирана подкана:**
```python
os.environ['COMPARE_PROMPT'] = 'Explain quantum computing in simple terms'
```

### Контролен списък за проверка

- [ ] В клетка 12 се показват правилните модели (phi-4-mini, qwen2.5-1.5b)
- [ ] В клетка 12 се показва правилната крайна точка (порт <port>)
- [ ] Диагностиката в клетка 16 преминава успешно (✅ Услугата работи)
- [ ] Проверката преди стартиране в клетка 20 преминава успешно (и двата модела са наред)
- [ ] Сравнението в клетка 22 приключва със стойности за забавянето
- [ ] Проверката в клетка 24 показва 🎉 ВСИЧКИ ПРОВЕРКИ ПРЕМИНАХА УСПЕШНО!

### Оценка на времето
- **Първо стартиране:** 5–10 минути (включително изтеглянето на моделите)
- **Следващи стартирания:** 1–2 минути

---

## Сесия 05: Оркестратор с множество агенти

### Цел
Демонстриране на сътрудничество между множество агенти чрез Foundry Local SDK — агентите работят заедно, за да създават усъвършенствани резултати.

### Бърза настройка

```bash
# Start service
foundry server start

# Load models
foundry run phi-4-mini  # Primary model
foundry run qwen2.5-7b  # Optional: higher quality editor
```

### Стартиране на тетрадката

1. **Отворете** `session05_agents_orchestrator.ipynb`
2. **Рестартирайте ядрото**
3. **Изпълнете всички клетки** последователно

### Основни настройки

**Настройка по подразбиране (Един и същ модел за двата агента):**
```python
PRIMARY_ALIAS = 'phi-4-mini'
EDITOR_ALIAS = 'phi-4-mini'  # Uses same model
```

**Разширена настройка (Различни модели):**
```python
import os
os.environ['AGENT_MODEL_PRIMARY'] = 'phi-4-mini'     # Fast for research
os.environ['AGENT_MODEL_EDITOR'] = 'qwen2.5-7b'      # High quality for editing
```

### Архитектура

```
User Question
    ↓
Researcher Agent (phi-4-mini)
  → Gathers bullet points
    ↓
Editor Agent (phi-4-mini or qwen2.5-7b)
  → Refines into executive summary
    ↓
Final Output
```

### Очакван резултат

```
================================================================================
[Pipeline] Question: Explain why edge AI matters for compliance.
================================================================================

[Stage 1: Research]
Output: • Edge AI processes data locally, reducing transmission...

[Stage 2: Editorial Refinement]
Output: Executive Summary: Edge AI enhances compliance by keeping data...

[FINAL OUTPUT]
Executive Summary: Edge AI enhances compliance by keeping sensitive data
on-premises and reduces latency through local processing.

[METADATA]
Models used: {'researcher': 'phi-4-mini', 'editor': 'phi-4-mini'}
```

### Разширения

**Добавяне на още агенти:**
```python
critic = Agent(
    name='Critic',
    system='Review content for accuracy',
    client=client,
    model_id=model_id
)
```

**Пакетно тестване:**
```python
test_questions = [
    "What are benefits of local AI?",
    "How does RAG improve accuracy?",
]

for q in test_questions:
    result = pipeline(q, verbose=False)
    print(result['final'])
```

### Оценка на времето
- **Първо стартиране:** 3–5 минути
- **Следващи стартирания:** 1–2 минути за въпрос

---

## Сесия 06: Маршрутизиране на модели според намерението

### Цел
Интелигентно маршрутизиране на подкани към специализирани модели според откритото намерение.

### Бърза настройка

```bash
# Start service
foundry server start

# Load all routing models (CPU variants recommended)
foundry run qwen3-0.6b
foundry run phi-4-mini
foundry run phi-3.5-mini
```

**Забележка:** По подразбиране в сесия 06 се използват модели за CPU за максимална съвместимост.

### Стартиране на тетрадката

1. **Отворете** `session06_models_router.ipynb`
2. **Рестартирайте ядрото**
3. **Изпълнете всички клетки** последователно

### Основни настройки

**Каталог по подразбиране (Модели за CPU):**
```python
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

**Алтернатива (Модели за GPU):**
```python
# Uncomment GPU catalog in Cell #6 if you have sufficient VRAM (8GB+)
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

### Откриване на намерението

Маршрутизаторът използва шаблони на регулярни изрази, за да открива намерението:

| Намерение | Примери за шаблони | Насочва към |
|--------|-----------------|-----------|
| `code` | „refactor“, „implement function“ | phi-3.5-mini |
| `classification` | „categorize“, „classify this“ | qwen2.5-0.5b |
| `summarize` | „summarize“, „tl;dr“ | qwen3-0.6b |
| `general` | Всичко останало | qwen3-0.6b |

### Очакван резултат

```
✓ Using CPU-optimized models (default configuration)
  Models: qwen3-0.6b, qwen2.5-0.5b, phi-3.5-mini

Routing prompts to specialized models...
============================================================

Prompt: Refactor this Python function for readability
  Intent: code           | Model: phi-3.5-mini
  Output: Here's a refactored version...
  Tokens: 156

Prompt: Categorize this email as urgent or normal
  Intent: classification | Model: qwen2.5-0.5b
  Output: Category: Normal
  Tokens: 45

✓ Success! All prompts routed correctly.
```

### Персонализиране

**Добавяне на персонализирано намерение:**
```python
import re

# Add to RULES
RULES.append((re.compile('translate|翻译', re.I), 'translation'))

# Add capability to catalog
CATALOG['qwen3-0.6b']['capabilities'].append('translation')
```

**Активиране на проследяването на токени:**
```python
import os
os.environ['SHOW_USAGE'] = '1'
```

### Преминаване към модели за GPU

Ако разполагате с поне 8 GB VRAM:

1. В **клетка #6**, закоментирайте каталога за CPU
2. Разкоментирайте каталога за GPU
3. Заредете моделите за GPU:
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-0.5b
   foundry run phi-3.5-mini
   ```
4. Рестартирайте ядрото и изпълнете тетрадката отново

### Оценка на времето
- **Първо стартиране:** 5–10 минути (зареждане на моделите)
- **Следващи стартирания:** 30–60 секунди за тест

---

## Променливи на средата

### Глобална конфигурация

Задайте преди стартиране на Jupyter/VS Code:

**Windows (Команден ред):**
```cmd
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
set SHOW_USAGE=1
set RETRY_ON_FAIL=1
```

**Windows (PowerShell):**
```powershell
$env:FOUNDRY_LOCAL_ENDPOINT="http://localhost:<port>/v1"
$env:SHOW_USAGE="1"
$env:RETRY_ON_FAIL="1"
```

**macOS/Linux:**
```bash
export FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
export SHOW_USAGE=1
export RETRY_ON_FAIL=1
```

### Конфигурация в тетрадката

Задайте в началото на която и да е тетрадка:

```python
import os

# Foundry Local configuration
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'

# Model selection
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'

# Agent models
os.environ['AGENT_MODEL_PRIMARY'] = 'phi-4-mini'
os.environ['AGENT_MODEL_EDITOR'] = 'qwen2.5-7b'

# Debugging
os.environ['SHOW_USAGE'] = '1'       # Show token usage
os.environ['RETRY_ON_FAIL'] = '1'    # Enable retries
os.environ['RETRY_BACKOFF'] = '2.0'  # Retry delay
```

---

## Често използвани команди

### Управление на услугата

```bash
# Start service
foundry server start

# Check status
foundry server status

# Stop service
foundry server stop

# View logs
foundry server logs
```

### Управление на модели

```bash
# List all available models in catalog
foundry model list

# List loaded models
foundry model list

# Download a model
foundry model download phi-4-mini

# Load a model
foundry run phi-4-mini

# Unload a model
foundry model unload phi-4-mini

# Remove a model
foundry cache remove phi-4-mini

# Get model info
foundry model info phi-4-mini
```

### Тестване на крайни точки

```bash
# Check service health
curl http://localhost:<port>/health

# List available models via API
curl http://localhost:<port>/v1/models

# Test model completion
# Use the exact variant ID returned by /v1/models, not the catalog alias.
curl http://localhost:<port>/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "qwen3-0.6b-generic-cpu:4",
    "messages": [{"role":"user","content":"Hello"}],
    "max_tokens": 50
  }'
```

### Диагностични команди

```bash
# Check everything
foundry --version
foundry server status
foundry model list
foundry device info

# GPU status (NVIDIA)
nvidia-smi

# NPU status (Qualcomm)
foundry device info
```

---

## Най-добри практики

### Преди стартиране на която и да е тетрадка

1. **Проверете дали услугата работи:**
   ```bash
   foundry server status
   ```

2. **Проверете дали моделите са заредени:**
   ```bash
   foundry model list
   ```

3. **Рестартирайте ядрото на тетрадката** при повторно изпълнение

4. **Изчистете всички резултати** за чисто изпълнение

### Управление на ресурсите

1. **Използвайте модели за CPU по подразбиране** за съвместимост
2. **Преминавайте към модели за GPU** само ако разполагате с поне 8 GB VRAM
3. **Затворете другите приложения, използващи GPU** преди стартиране
4. **Оставяйте услугата да работи** между сесиите с тетрадки
5. **Следете използването на ресурсите** чрез диспечера на задачите / nvidia-smi

### Отстраняване на неизправности

1. **Винаги първо проверявайте услугата** преди да отстранявате проблеми в кода
2. **Рестартирайте ядрото** ако видите остаряла конфигурация
3. **Изпълнете диагностичните клетки отново** след всяка промяна
4. **Проверете имената на моделите** дали съответстват на заредените модели
5. **Проверете порта на крайната точка** дали съответства на състоянието на услугата

---

## Кратък справочник: псевдоними на модели

### Често използвани модели

| Псевдоним | Размер | Най-подходящ за | RAM/VRAM | Варианти |
|-------|------|----------|----------|----------|
| `phi-4-mini` | ~4B | Общ чат, обобщаване | 4–6 GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `phi-3.5-mini` | ~3.5B | Генериране на код, рефакториране | 3–5 GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `qwen2.5-1.5b` | ~3B | Общи задачи, ефективност | 3–4 GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-1.5b` | ~1.5B | Бърз, с ниска консумация на ресурси | 2–3 GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-0.5b` | ~0.5B | Класификация, минимална консумация на ресурси | 1–2 GB | `-cpu`, `-cuda-gpu` |

### Наименуване на варианти

- **Основно име** (напр. `phi-4-mini`): Автоматично избира най-подходящия вариант за хардуера ви
- **`-cpu`**: Оптимизиран за CPU, работи навсякъде
- **`-cuda-gpu`**: Оптимизиран за NVIDIA GPU, изисква поне 8 GB VRAM
- **`-npu`**: Оптимизиран за Qualcomm NPU, изисква драйвери за NPU

**Препоръка:** Използвайте основните имена (без суфикс) и оставете Foundry Local автоматично да избере най-подходящия вариант.

---

## Признаци за успешно стартиране

Готови сте, когато видите:

✅ `foundry server status` показва „running“
✅ `foundry model list` показва необходимите ви модели
✅ Услугата е достъпна на правилната крайна точка
✅ Проверка на състоянието връща 200 OK
✅ Диагностичните клетки на тетрадката преминават успешно
✅ В резултата няма грешки при свързването

---

## Получаване на помощ

### Документация
- **Основно хранилище**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Справочник за CLI**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **Отстраняване на неизправности**: Вижте `troubleshooting.md` в тази директория

### Проблеми в GitHub
- https://github.com/microsoft/Foundry-Local/issues
- https://github.com/microsoft/edgeai-for-beginners/issues

---

**Последна актуализация:** 8 октомври 2025 г.
**Версия:** Работни тетрадки 2.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->