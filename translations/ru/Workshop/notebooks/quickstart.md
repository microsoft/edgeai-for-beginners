# Рабочие тетради семинара — краткое руководство

## Содержание

- [Предварительные требования](#prerequisites)
- [Первоначальная настройка](#initial-setup)
- [Сессия 04: сравнение моделей](#session-04-model-comparison)
- [Сессия 05: оркестратор с несколькими агентами](#session-05-multi-agent-orchestrator)
- [Сессия 06: маршрутизация моделей на основе намерений](#session-06-intent-based-model-routing)
- [Переменные среды](#environment-variables)
- [Часто используемые команды](#common-commands)

---

## Предварительные требования

### 1. Установка Foundry Local

**Windows:**
```bash
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Проверка установки:**
```bash
foundry --version
```

### 2. Установка зависимостей Python

```bash
cd Workshop
pip install -r requirements.txt
```

Или установите по отдельности:
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0" numpy requests
```

---

## Первоначальная настройка

### Запуск службы Foundry Local

**Необходимо выполнить перед запуском любой рабочей тетради:**

```bash
# Start the service
foundry server start

# Verify it's running
foundry server status
```

Ожидаемый вывод:
```
✅ Service started successfully
Endpoint: http://localhost:<port>
```

### Загрузка и подключение моделей

По умолчанию в рабочих тетрадях используются следующие модели:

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

### Проверка настройки

```bash
# List loaded models
foundry model list

# Check service health
curl http://localhost:<port>/v1/models
```

---

## Сессия 04: сравнение моделей

### Цель
Сравнение производительности малых языковых моделей (SLM) и больших языковых моделей (LLM).

### Быстрая настройка

```bash
# Start service (if not already running)
foundry server start

# Load required models
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

### Запуск рабочей тетради

1. **Откройте** `session04_model_compare.ipynb` в VS Code или Jupyter
2. **Перезапустите ядро** (Ядро → Перезапустить ядро)
3. **Выполните все ячейки** по порядку

### Основные параметры конфигурации

**Модели по умолчанию:**
- **SLM:** `phi-4-mini` (~4 ГБ ОЗУ, быстрее)
- **LLM:** `qwen2.5-1.5b` (~3 ГБ ОЗУ, оптимизирована по памяти)

**Переменные среды (необязательно):**
```python
import os
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'
```

### Ожидаемый вывод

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

### Настройка

**Использование других моделей:**
```python
os.environ['SLM_ALIAS'] = 'phi-3.5-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
```

**Пользовательский запрос:**
```python
os.environ['COMPARE_PROMPT'] = 'Explain quantum computing in simple terms'
```

### Контрольный список проверки

- [ ] В ячейке 12 указаны правильные модели (phi-4-mini, qwen2.5-1.5b)
- [ ] В ячейке 12 указан правильный адрес конечной точки (порт <port>)
- [ ] Диагностика в ячейке 16 завершается успешно (✅ Служба запущена)
- [ ] Предварительная проверка в ячейке 20 завершается успешно (обе модели в порядке)
- [ ] Сравнение в ячейке 22 завершается и показывает значения задержки
- [ ] Проверка в ячейке 24 показывает 🎉 ВСЕ ПРОВЕРКИ ПРОЙДЕНЫ!

### Оценка времени
- **Первый запуск:** 5–10 минут (включая загрузку моделей)
- **Последующие запуски:** 1–2 минуты

---

## Сессия 05: оркестратор с несколькими агентами

### Цель
Демонстрация совместной работы нескольких агентов с помощью Foundry Local SDK: агенты взаимодействуют, чтобы создавать улучшенные результаты.

### Быстрая настройка

```bash
# Start service
foundry server start

# Load models
foundry run phi-4-mini  # Primary model
foundry run qwen2.5-7b  # Optional: higher quality editor
```

### Запуск рабочей тетради

1. **Откройте** `session05_agents_orchestrator.ipynb`
2. **Перезапустите ядро**
3. **Выполните все ячейки** по порядку

### Основные параметры конфигурации

**Настройка по умолчанию (Одна и та же модель для обоих агентов):**
```python
PRIMARY_ALIAS = 'phi-4-mini'
EDITOR_ALIAS = 'phi-4-mini'  # Uses same model
```

**Расширенная настройка (Разные модели):**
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

### Ожидаемый вывод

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

### Расширение возможностей

**Добавление агентов:**
```python
critic = Agent(
    name='Critic',
    system='Review content for accuracy',
    client=client,
    model_id=model_id
)
```

**Пакетное тестирование:**
```python
test_questions = [
    "What are benefits of local AI?",
    "How does RAG improve accuracy?",
]

for q in test_questions:
    result = pipeline(q, verbose=False)
    print(result['final'])
```

### Оценка времени
- **Первый запуск:** 3–5 минут
- **Последующие запуски:** 1–2 минуты на вопрос

---

## Сессия 06: маршрутизация моделей на основе намерений

### Цель
Интеллектуальная маршрутизация запросов к специализированным моделям на основе выявленного намерения.

### Быстрая настройка

```bash
# Start service
foundry server start

# Load all routing models (CPU variants recommended)
foundry run qwen3-0.6b
foundry run phi-4-mini
foundry run phi-3.5-mini
```

**Примечание:** По умолчанию в сессии 06 используются модели CPU для максимальной совместимости.

### Запуск рабочей тетради

1. **Откройте** `session06_models_router.ipynb`
2. **Перезапустите ядро**
3. **Выполните все ячейки** по порядку

### Основные параметры конфигурации

**Каталог по умолчанию (Модели CPU):**
```python
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

**Альтернатива (Модели GPU):**
```python
# Uncomment GPU catalog in Cell #6 if you have sufficient VRAM (8GB+)
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

### Определение намерений

Маршрутизатор определяет намерение с помощью шаблонов regex:

| Намерение | Примеры шаблонов | Направляется к |
|--------|-----------------|-----------|
| `code` | «refactor», «implement function» | phi-3.5-mini |
| `classification` | «categorize», «classify this» | qwen2.5-0.5b |
| `summarize` | «summarize», «tl;dr» | qwen3-0.6b |
| `general` | Все остальное | qwen3-0.6b |

### Ожидаемый вывод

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

### Настройка

**Добавление пользовательского намерения:**
```python
import re

# Add to RULES
RULES.append((re.compile('translate|翻译', re.I), 'translation'))

# Add capability to catalog
CATALOG['qwen3-0.6b']['capabilities'].append('translation')
```

**Включение отслеживания токенов:**
```python
import os
os.environ['SHOW_USAGE'] = '1'
```

### Переход на модели GPU

Если у вас не менее 8 ГБ видеопамяти:

1. В **ячейке #6**, закомментируйте каталог CPU
2. Раскомментируйте каталог GPU
3. Загрузите модели GPU:
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-0.5b
   foundry run phi-3.5-mini
   ```
4. Перезапустите ядро и повторно запустите рабочую тетрадь

### Оценка времени
- **Первый запуск:** 5–10 минут (загрузка модели)
- **Последующие запуски:** 30–60 секунд на тест

---

## Переменные среды

### Глобальная конфигурация

Задайте перед запуском Jupyter/VS Code:

**Windows (Командная строка):**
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

### Конфигурация в рабочей тетради

Задайте в начале любой рабочей тетради:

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

## Часто используемые команды

### Управление службой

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

### Управление моделями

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

### Проверка конечных точек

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

### Команды диагностики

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

## Рекомендации

### Перед запуском любой рабочей тетради

1. **Проверьте, запущена ли служба:**
   ```bash
   foundry server status
   ```

2. **Убедитесь, что модели загружены:**
   ```bash
   foundry model list
   ```

3. **Перезапустите ядро рабочей тетради** при повторном запуске

4. **Очистите весь вывод** для чистого запуска

### Управление ресурсами

1. **По умолчанию используйте модели CPU** для совместимости
2. **Переключайтесь на модели GPU** только если у вас не менее 8 ГБ видеопамяти
3. **Закройте другие приложения, использующие GPU** перед запуском
4. **Оставляйте службу запущенной** между сеансами работы с тетрадями
5. **Следите за использованием ресурсов** с помощью Диспетчера задач / nvidia-smi

### Устранение неполадок

1. **Всегда сначала проверяйте службу** прежде чем искать ошибки в коде
2. **Перезапустите ядро** если видите устаревшую конфигурацию
3. **Повторно выполните ячейки диагностики** после любых изменений
4. **Проверьте названия моделей** они должны совпадать с загруженными моделями
5. **Проверьте порт конечной точки** он должен соответствовать состоянию службы

---

## Краткий справочник: псевдонимы моделей

### Распространенные модели

| Псевдоним | Размер | Лучше всего подходит для | ОЗУ/Видеопамять | Варианты |
|-------|------|----------|----------|----------|
| `phi-4-mini` | ~4B | Общение, обобщение | 4–6 ГБ | `-cpu`, `-cuda-gpu`, `-npu` |
| `phi-3.5-mini` | ~3.5B | Генерация и рефакторинг кода | 3–5 ГБ | `-cpu`, `-cuda-gpu`, `-npu` |
| `qwen2.5-1.5b` | ~3B | Общие задачи, высокая эффективность | 3–4 ГБ | `-cpu`, `-cuda-gpu` |
| `qwen2.5-1.5b` | ~1.5B | Быстрая работа, низкое потребление ресурсов | 2–3 ГБ | `-cpu`, `-cuda-gpu` |
| `qwen2.5-0.5b` | ~0.5B | Классификация, минимальное потребление ресурсов | 1–2 ГБ | `-cpu`, `-cuda-gpu` |

### Обозначения вариантов

- **Базовое имя** (например, `phi-4-mini`): автоматически выбирает оптимальный вариант для вашего оборудования
- **`-cpu`**: Оптимизировано для CPU, работает везде
- **`-cuda-gpu`**: Оптимизировано для NVIDIA GPU, требуется не менее 8 ГБ видеопамяти
- **`-npu`**: Оптимизировано для Qualcomm NPU, требуются драйверы NPU

**Рекомендация:** Используйте базовые имена (без суффикса) и позвольте Foundry Local автоматически выбрать оптимальный вариант.

---

## Признаки успешной настройки

Настройка завершена, если вы видите:

✅ `foundry server status` отображается состояние «running»
✅ `foundry model list` отображаются необходимые модели
✅ Служба доступна по правильному адресу конечной точки
✅ Проверка работоспособности возвращает 200 OK
✅ Ячейки диагностики рабочей тетради выполняются успешно
✅ В выводе нет ошибок подключения

---

## Получение помощи

### Документация
- **Основной репозиторий**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Справочник CLI**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **Устранение неполадок**: См. `troubleshooting.md` в этом каталоге

### Проблемы на GitHub
- https://github.com/microsoft/Foundry-Local/issues
- https://github.com/microsoft/edgeai-for-beginners/issues

---

**Последнее обновление:** 8 октября 2025 г.
**Версия:** Рабочие тетради семинара 2.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->