# Посібник із робочих зошитів семінару — короткий посібник із початку роботи

## Зміст

- [Попередні вимоги](#prerequisites)
- [Початкове налаштування](#initial-setup)
- [Сесія 04: порівняння моделей](#session-04-model-comparison)
- [Сесія 05: оркестратор із кількома агентами](#session-05-multi-agent-orchestrator)
- [Сесія 06: маршрутизація моделей на основі намірів](#session-06-intent-based-model-routing)
- [Змінні середовища](#environment-variables)
- [Поширені команди](#common-commands)

---

## Попередні вимоги

### 1. Встановіть Foundry Local

**Windows:**
```bash
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Перевірте встановлення:**
```bash
foundry --version
```

### 2. Установіть залежності Python

```bash
cd Workshop
pip install -r requirements.txt
```

Або встановіть окремо:
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0" numpy requests
```

---

## Початкове налаштування

### Запустіть службу Foundry Local

**Необхідно перед запуском будь-якого робочого зошита:**

```bash
# Start the service
foundry server start

# Verify it's running
foundry server status
```

Очікуваний результат:
```
✅ Service started successfully
Endpoint: http://localhost:<port>
```

### Завантажте моделі та підготуйте їх до використання

За замовчуванням у робочих зошитах використовуються такі моделі:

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

### Перевірте налаштування

```bash
# List loaded models
foundry model list

# Check service health
curl http://localhost:<port>/v1/models
```

---

## Сесія 04: порівняння моделей

### Мета
Порівняти продуктивність малих мовних моделей (МММ) і великих мовних моделей (ВММ).

### Швидке налаштування

```bash
# Start service (if not already running)
foundry server start

# Load required models
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

### Запуск робочого зошита

1. **Відкрийте** `session04_model_compare.ipynb` у VS Code або Jupyter
2. **Перезапустіть ядро** (Ядро → Перезапустити ядро)
3. **Виконайте всі комірки** по черзі

### Основні параметри конфігурації

**Моделі за замовчуванням:**
- **МММ:** `phi-4-mini` (~4 ГБ оперативної пам’яті, швидша)
- **ВММ:** `qwen2.5-1.5b` (~3 ГБ оперативної пам’яті, оптимізована для пам’яті)

**Змінні середовища (необов’язково):**
```python
import os
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'
```

### Очікуваний результат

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

### Налаштування

**Використання інших моделей:**
```python
os.environ['SLM_ALIAS'] = 'phi-3.5-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
```

**Спеціальний запит:**
```python
os.environ['COMPARE_PROMPT'] = 'Explain quantum computing in simple terms'
```

### Контрольний список перевірки

- [ ] У комірці 12 відображаються правильні моделі (phi-4-mini, qwen2.5-1.5b)
- [ ] У комірці 12 відображається правильна кінцева точка (порт <port>)
- [ ] Діагностику в комірці 16 пройдено (✅ Служба працює)
- [ ] Попередню перевірку в комірці 20 пройдено (обидві моделі працюють)
- [ ] Порівняння в комірці 22 завершено, показано значення затримки
- [ ] Перевірка в комірці 24 показує 🎉 УСІ ПЕРЕВІРКИ ПРОЙДЕНО!

### Оцінка часу
- **Перший запуск:** 5–10 хвилин (включно із завантаженням моделей)
- **Наступні запуски:** 1–2 хвилини

---

## Сесія 05: оркестратор із кількома агентами

### Мета
Продемонструвати спільну роботу кількох агентів за допомогою Foundry Local SDK — агенти взаємодіють, щоб створювати вдосконалені результати.

### Швидке налаштування

```bash
# Start service
foundry server start

# Load models
foundry run phi-4-mini  # Primary model
foundry run qwen2.5-7b  # Optional: higher quality editor
```

### Запуск робочого зошита

1. **Відкрийте** `session05_agents_orchestrator.ipynb`
2. **Перезапустіть ядро**
3. **Виконайте всі комірки** по черзі

### Основні параметри конфігурації

**Налаштування за замовчуванням (Однакова модель для обох агентів):**
```python
PRIMARY_ALIAS = 'phi-4-mini'
EDITOR_ALIAS = 'phi-4-mini'  # Uses same model
```

**Розширене налаштування (Різні моделі):**
```python
import os
os.environ['AGENT_MODEL_PRIMARY'] = 'phi-4-mini'     # Fast for research
os.environ['AGENT_MODEL_EDITOR'] = 'qwen2.5-7b'      # High quality for editing
```

### Архітектура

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

### Очікуваний результат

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

### Розширення

**Додайте інших агентів:**
```python
critic = Agent(
    name='Critic',
    system='Review content for accuracy',
    client=client,
    model_id=model_id
)
```

**Пакетне тестування:**
```python
test_questions = [
    "What are benefits of local AI?",
    "How does RAG improve accuracy?",
]

for q in test_questions:
    result = pipeline(q, verbose=False)
    print(result['final'])
```

### Оцінка часу
- **Перший запуск:** 3–5 хвилин
- **Наступні запуски:** 1–2 хвилини на запитання

---

## Сесія 06: маршрутизація моделей на основі намірів

### Мета
Інтелектуально спрямовувати запити до спеціалізованих моделей на основі визначеного наміру.

### Швидке налаштування

```bash
# Start service
foundry server start

# Load all routing models (CPU variants recommended)
foundry run qwen3-0.6b
foundry run phi-4-mini
foundry run phi-3.5-mini
```

**Примітка:** У сесії 06 за замовчуванням використовуються моделі CPU для максимальної сумісності.

### Запуск робочого зошита

1. **Відкрийте** `session06_models_router.ipynb`
2. **Перезапустіть ядро**
3. **Виконайте всі комірки** по черзі

### Основні параметри конфігурації

**Каталог за замовчуванням (Моделі CPU):**
```python
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

**Альтернатива (Моделі GPU):**
```python
# Uncomment GPU catalog in Cell #6 if you have sufficient VRAM (8GB+)
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

### Визначення наміру

Маршрутизатор використовує регулярні вирази для визначення наміру:

| Намір | Приклади шаблонів | Спрямовується до |
|--------|-----------------|-----------|
| `code` | «refactor», «implement function» | phi-3.5-mini |
| `classification` | «categorize», «classify this» | qwen2.5-0.5b |
| `summarize` | «summarize», «tl;dr» | qwen3-0.6b |
| `general` | Усе інше | qwen3-0.6b |

### Очікуваний результат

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

### Налаштування

**Додайте власний намір:**
```python
import re

# Add to RULES
RULES.append((re.compile('translate|翻译', re.I), 'translation'))

# Add capability to catalog
CATALOG['qwen3-0.6b']['capabilities'].append('translation')
```

**Увімкніть відстеження токенів:**
```python
import os
os.environ['SHOW_USAGE'] = '1'
```

### Перехід на моделі GPU

Якщо у вас є 8 ГБ або більше відеопам’яті:

1. У **комірці #6**, закоментуйте каталог CPU
2. Розкоментуйте каталог GPU
3. Завантажте моделі GPU:
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-0.5b
   foundry run phi-3.5-mini
   ```
4. Перезапустіть ядро та повторно запустіть робочий зошит

### Оцінка часу
- **Перший запуск:** 5–10 хвилин (завантаження моделей)
- **Наступні запуски:** 30–60 секунд на тест

---

## Змінні середовища

### Глобальна конфігурація

Задайте перед запуском Jupyter/VS Code:

**Windows (Командний рядок):**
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

### Налаштування в робочому зошиті

Задайте на початку будь-якого робочого зошита:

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

## Поширені команди

### Керування службою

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

### Керування моделями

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

### Тестування кінцевих точок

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

### Команди діагностики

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

## Рекомендації

### Перед запуском будь-якого робочого зошита

1. **Переконайтеся, що служба працює:**
   ```bash
   foundry server status
   ```

2. **Перевірте, чи завантажено моделі:**
   ```bash
   foundry model list
   ```

3. **Перезапустіть ядро робочого зошита** якщо запускаєте його повторно

4. **Очистьте всі результати** для чистого запуску

### Керування ресурсами

1. **За замовчуванням використовуйте моделі CPU** для сумісності
2. **Переходьте на моделі GPU** лише за наявності 8 ГБ або більше відеопам’яті
3. **Закрийте інші програми, що використовують GPU** перед запуском
4. **Не зупиняйте службу** між сеансами роботи із зошитом
5. **Стежте за використанням ресурсів** за допомогою диспетчера завдань / nvidia-smi

### Виправлення неполадок

1. **Завжди спочатку перевіряйте службу** перш ніж налагоджувати код
2. **Перезапустіть ядро** якщо бачите застарілу конфігурацію
3. **Повторно виконайте діагностичні комірки** після будь-яких змін
4. **Перевірте назви моделей** вони мають відповідати завантаженим
5. **Перевірте порт кінцевої точки** він має відповідати стану служби

---

## Короткий довідник: псевдоніми моделей

### Поширені моделі

| Псевдонім | Розмір | Найкраще підходить для | Оперативна пам’ять/Відеопам’ять | Варіанти |
|-------|------|----------|----------|----------|
| `phi-4-mini` | ~4B | Загальний чат, узагальнення | 4–6 ГБ | `-cpu`, `-cuda-gpu`, `-npu` |
| `phi-3.5-mini` | ~3.5B | Генерація коду, рефакторинг | 3–5 ГБ | `-cpu`, `-cuda-gpu`, `-npu` |
| `qwen2.5-1.5b` | ~3B | Загальні завдання, ефективність | 3–4 ГБ | `-cpu`, `-cuda-gpu` |
| `qwen2.5-1.5b` | ~1.5B | Швидка робота, низьке споживання ресурсів | 2–3 ГБ | `-cpu`, `-cuda-gpu` |
| `qwen2.5-0.5b` | ~0.5B | Класифікація, мінімальне споживання ресурсів | 1–2 ГБ | `-cpu`, `-cuda-gpu` |

### Позначення варіантів

- **Базова назва** (наприклад, `phi-4-mini`): автоматично вибирає найкращий варіант для вашого обладнання
- **`-cpu`**: Оптимізовано для CPU, працює всюди
- **`-cuda-gpu`**: Оптимізовано для GPU NVIDIA, потрібно 8 ГБ або більше відеопам’яті
- **`-npu`**: Оптимізовано для NPU Qualcomm, потрібні драйвери NPU

**Рекомендація:** Використовуйте базові назви (без суфікса) і дозвольте Foundry Local автоматично вибрати найкращий варіант.

---

## Ознаки успішного запуску

Усе готово, коли ви бачите:

✅ `foundry server status` показує стан «running»
✅ `foundry model list` показує потрібні моделі
✅ Служба доступна за правильною кінцевою точкою
✅ Перевірка стану повертає 200 OK
✅ Діагностичні комірки робочого зошита виконуються успішно
✅ У результатах немає помилок з’єднання

---

## Отримання допомоги

### Документація
- **Основний репозиторій**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Довідник CLI**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **Виправлення неполадок**: Див. `troubleshooting.md` у цьому каталозі

### Проблеми на GitHub
- https://github.com/microsoft/Foundry-Local/issues
- https://github.com/microsoft/edgeai-for-beginners/issues

---

**Останнє оновлення:** 8 жовтня 2025 року
**Версія:** Робочі зошити семінару 2.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->