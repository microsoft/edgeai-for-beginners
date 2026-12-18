# Рабочие блокноты — руководство по устранению неполадок

## Содержание

- [Распространённые проблемы и решения](#common-issues-and-solutions)
- [Проблемы, характерные для занятия 04](#session-04-specific-issues)
- [Проблемы, характерные для занятия 05](#session-05-specific-issues)
- [Проблемы, характерные для занятия 06](#session-06-specific-issues)
- [Проблемы, связанные с оборудованием](#hardware-specific-issues)
- [Диагностические команды](#diagnostic-commands)
- [Получение помощи](#getting-help)

---

## Распространённые проблемы и решения

### 🔴 Недостаточно памяти CUDA

**Сообщение об ошибке:**
```
CUDA failure 2: out of memory
```

**Основная причина:** Видеопамяти GPU недостаточно для загрузки модели.

**Решения:**

#### Вариант 1: используйте версии для CPU (Рекомендуется)
```python
# In your notebook, update the CATALOG to use CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

#### Вариант 2: используйте на GPU модели меньшего размера
```python
# Use only the smallest model
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['general','code','summarize','classification'],'priority':1},
}
```

#### Вариант 3: очистите память GPU
```bash
# Close other GPU-intensive applications
# Check GPU memory usage
nvidia-smi

# Restart Foundry Local service
foundry server stop
foundry server start
```

#### Вариант 4: увеличьте объём памяти GPU (если возможно)
- Закройте вкладки браузера, видеоредакторы и другие приложения, использующие GPU
- Уменьшите визуальные эффекты Windows
- Используйте дискретный GPU, если у вас есть встроенный и дискретный GPU

---

### 🔴 APIConnectionError: ошибка подключения

**Сообщение об ошибке:**
```
APIConnectionError: Connection error
[Retry 1/2] Setup failed for 'phi-4-mini': APIConnectionError: Connection error.
```

**Основная причина:** Служба Foundry Local не запущена или недоступна.

**Решения:**

#### Шаг 1: проверьте состояние службы
```bash
foundry server status
```

#### Шаг 2: запустите службу, если она остановлена
```bash
foundry server start
```

#### Шаг 3: проверьте конечную точку
```bash
# Check what port the service is using
foundry server status

# Test with curl (adjust port if different)
curl http://localhost:<port>/health
curl http://localhost:<port>/health
```

#### Шаг 4: загрузите необходимые модели
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### Шаг 5: перезапустите ядро блокнота
После запуска службы и загрузки моделей перезапустите ядро блокнота и выполните все ячейки заново.

---

### 🔴 Модель не найдена в каталоге

**Сообщение об ошибке:**
```
ValueError: Model phi-3.5-mini not found in the catalog.
[ERROR] Model 'phi-4-mini' not found in the catalog
```

**Основная причина:** Модель не загружена или не активирована в Foundry Local.

**Решения:**

#### Вариант 1: загрузите и активируйте модели
```bash
# List available models
foundry model list

# Download the model if not present
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the model into memory
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### Вариант 2: используйте режим автоматического выбора
Измените CATALOG, чтобы использовать базовые имена моделей (без `-cpu` суффикса):

```python
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

SDK Foundry Local автоматически выберет наиболее подходящий вариант (CPU, GPU или NPU) для вашего оборудования.

---

### 🔴 HttpResponseError: 500 — не удалось загрузить модель

**Сообщение об ошибке:**
```
HttpResponseError: 500 - Failed loading model
```

**Основная причина:** Файл модели повреждён или несовместим с оборудованием.

**Решения:**

#### Загрузите модель заново
```bash
# Remove corrupted model
foundry cache remove phi-3.5-mini

# Download fresh copy
foundry model download phi-3.5-mini
```

#### Используйте другой вариант
```bash
# Try CPU variant instead
foundry run phi-3.5-mini
```

---

### 🔴 ImportError: модуль не найден

**Сообщение об ошибке:**
```
ModuleNotFoundError: No module named 'foundry_local_sdk'
```

**Основная причина:** Пакет foundry-local-sdk не установлен.

**Решения:**

```bash
# Install SDK
pip install foundry-local-sdk==2.5.0

# Verify installation
pip show foundry-local-sdk
python -c "from foundry_local_sdk import Configuration, FoundryLocalManager; print('SDK OK')"
```

---

### � Медленный первый запрос

**Симптом:** Первый запрос занимает более 30 секунд, последующие выполняются быстро.

**Основная причина:** Это нормальное поведение: при первом запросе служба загружает модель в память.

**Решения:**

#### Загрузите модели заранее
```bash
# Download models you'll use before running notebooks
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the models you need
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

#### Не останавливайте службу
```bash
# Start service manually and leave it running
foundry server start
```

---

## Проблемы, характерные для занятия 04

### Неправильная настройка порта

**Проблема:** В блокноте используется устаревшая или неправильная конечная точка.

**Решение:**

1. Проверьте, какую конечную точку использует Foundry Local:
```bash
foundry server status
# Use the URL shown in the status output.
```

2. Обновите ячейку 10 в блокноте:
```python
ENDPOINT = os.getenv('FOUNDRY_LOCAL_ENDPOINT', 'http://localhost:<port>/v1')
# Replace <port> with your actual port
```

3. Перезапустите ядро и заново выполните ячейки 6, 8, 10, 12, 16, 20, 22

---

### Выбрана неправильная модель

**Проблема:** В блокноте отображается gpt-oss-20b или qwen2.5-7b вместо qwen2.5-1.5b

**Решение:**

1. Перезапустите ядро блокнота (это очистит состояние старых переменных)
2. Заново выполните ячейку 10 (Задайте псевдонимы моделей)
3. Заново выполните ячейку 12 (Отобразите конфигурацию)
4. **Проверьте:** В ячейке 12 должно отображаться `LLM Model: qwen2.5-1.5b`

---

### Сбой диагностической ячейки

**Проблема:** В ячейке 16 отображается «❌ Служба Foundry Local не найдена!"

**Решение:**

1. Убедитесь, что служба запущена:
```bash
foundry server status
```

2. Проверьте конечную точку вручную:
```bash
curl http://localhost:<port>/v1/models
```

3. Если curl работает, а блокнот — нет:
   - Перезапустите ядро блокнота
   - Заново выполните ячейки по порядку: 6, 8, 10, 12, 14, 16

4. Если curl не работает:
   - Запустите службу: `foundry server start`
   - Загрузите модели: `foundry run phi-4-mini` и `foundry run qwen2.5-1.5b`

---

### Сбой предварительной проверки

**Проблема:** В ячейке 20 возникают ошибки подключения, хотя диагностика прошла успешно

**Решение:**

1. Проверьте, загружены ли модели:
```bash
foundry model list
# Should show phi-4-mini and qwen2.5-1.5b
```

2. Если моделей не хватает:
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

3. Заново выполните ячейку 20 после загрузки моделей

---

### Сравнение завершается значениями None

**Проблема:** Ячейка 22 выполняется, но для задержки отображается None

**Решение:**

1. Сначала убедитесь, что предварительная проверка пройдена (ячейка 20)
2. Заново выполните ячейку 22 — при первом запросе моделям может потребоваться прогрев
3. Убедитесь, что обе модели загружены: `foundry model list`

---

## Проблемы, характерные для занятия 05

### Агент использует неправильную модель

**Проблема:** Агент использует не ту модель, которую ожидалось

**Решение:**

Проверьте конфигурацию:
```python
# Check which models are assigned
print(f"Researcher: {researcher.model_id}")
print(f"Editor: {editor.model_id}")
```

Если выбраны неправильные модели, перезапустите ядро.

---

### Переполнение контекста памяти

**Проблема:** Со временем ответы агента становятся хуже

**Решение:** Это уже обрабатывается автоматически: агенты хранят в памяти только последние 6 сообщений.

---

## Проблемы, характерные для занятия 06

### Путаница между моделями для CPU и GPU

**Проблема:** При использовании конфигурации по умолчанию возникают ошибки CUDA

**Решение:** Теперь в конфигурации по умолчанию используются модели для CPU. Если возникают ошибки CUDA:

1. Убедитесь, что используется каталог CPU по умолчанию:
```python
# Cell should show CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

2. Перезапустите ядро и заново выполните все ячейки

---

### Не работает определение намерения

**Проблема:** Запросы направляются не к тем моделям

**Решение:**

Проверьте определение намерения:
```python
# Run the intent detection test cell
for prompt in test_prompts:
    intent = detect_intent(prompt)
    print(f"{prompt[:50]}... → {intent}")
```

Обновите RULES, если шаблоны нужно скорректировать.

---

## Проблемы, связанные с оборудованием

### Графический процессор NVIDIA

**Проверка состояния GPU:**
```bash
nvidia-smi
```

**Распространённые проблемы:**
- **Устаревший драйвер**: Обновите драйверы NVIDIA
- **Несовпадение версии CUDA**: Переустановите Foundry Local
- **Фрагментация памяти GPU**: Перезагрузите систему

### NPU Qualcomm

**Проверка состояния NPU:**
```bash
foundry device info
```

**Распространённые проблемы:**
- **Драйверы NPU не установлены**: Установите драйверы NPU Qualcomm
- **Вариант для NPU недоступен**: Используйте вариант для CPU
- **Слишком старая версия Windows**: Обновите Windows до последней версии Windows 11

### Системы только с CPU

**Рекомендуемые модели:**
```python
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','general'],'priority':2},
}
```

**Советы по повышению производительности:**
- Используйте самые маленькие модели
- Уменьшите max_tokens
- При первом запросе наберитесь терпения

---

## Диагностические команды

### Проверить всё
```bash
# Service status
foundry server status

# List models
foundry model list

# Device info
foundry device info

# Version info
foundry --version

# Health check
curl http://localhost:<port>/health
```

### В Python
```python
# Check SDK import
try:
    from foundry_local_sdk import Configuration, FoundryLocalManager
    print('✓ SDK imported')
except ImportError as e:
    print(f'✗ SDK import failed: {e}')

# Check service connectivity
from openai import OpenAI

try:
    client = OpenAI(base_url='http://localhost:<port>/v1', api_key='test')
    models = client.models.list()
    print(f'✓ Service reachable, {len(list(models.data))} models available')
except Exception as e:
    print(f'✗ Service not reachable: {e}')
```

---

## Получение помощи

### 1. Проверьте журналы
```bash
# Windows
foundry server logs

# Or check Windows Event Viewer
# Application Logs -> Microsoft-FoundryLocal
```

### 2. Обсуждения на GitHub
- Найдите существующие обсуждения: https://github.com/microsoft/Foundry-Local/issues
- Создайте новое обсуждение и укажите:
  - Текст ошибки (полностью)
  - Вывод команды `foundry server status`
  - Вывод команды `foundry --version`
  - сведения о GPU/и NPU (например, nvidia-smi и т. д.)
  - Шаги для воспроизведения

### 3. Документация
- **Основной репозиторий**: https://github.com/microsoft/Foundry-Local
- **SDK для Python**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Справочник по CLI**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **Устранение неполадок**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-troubleshooting.md

---

## Список быстрых решений

Если возникла проблема, попробуйте выполнить следующие действия по порядку:

- [ ] Убедитесь, что служба запущена: `foundry server status`
- [ ] Перезапустите службу: `foundry server stop && foundry server start`
- [ ] Убедитесь, что модель существует: `foundry model list | grep phi-4-mini`
- [ ] Загрузите необходимые модели: `foundry run phi-4-mini`
- [ ] Проверьте память GPU: `nvidia-smi` (если у вас NVIDIA)
- [ ] Используйте базовый псевдоним, поддерживающий CPU, например `qwen3-0.6b`; пусть каталог выберет подходящий вариант
- [ ] Перезапустите ядро блокнота
- [ ] Очистите вывод блокнота и заново выполните все ячейки
- [ ] Переустановите SDK: `pip install --upgrade --force-reinstall foundry-local-sdk==2.5.0`
- [ ] Перезагрузите систему (в крайнем случае)

---

## Советы по предотвращению проблем

### Рекомендации

1. **Всегда сначала проверяйте состояние службы:**
   ```bash
   foundry server status
   ```

2. **По умолчанию используйте варианты для CPU:**
   ```python
   CATALOG = {
       'qwen3-0.6b': {...},
       'qwen2.5-0.5b': {...},
   }
   ```

3. **Загружайте модели до запуска блокнотов:**
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-1.5b
   ```

4. **Не останавливайте службу:**
   - Не останавливайте/и не запускайте службу без необходимости
   - Оставляйте её работающей в фоновом режиме между сеансами

5. **Следите за ресурсами:**
   - Перед запуском проверьте память GPU
   - Закройте ненужные приложения, использующие GPU
   - Используйте диспетчер задач / nvidia-smi

6. **Регулярно обновляйте:**
   ```bash
   winget upgrade Microsoft.FoundryLocal
   pip install --upgrade foundry-local-sdk==2.5.0
   ```

---

**Последнее обновление:** 8 октября 2025 г.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->