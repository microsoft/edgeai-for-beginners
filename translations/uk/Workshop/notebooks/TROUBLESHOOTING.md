# Посібники Workshop Notebooks — усунення несправностей

## Зміст

- [Поширені проблеми та рішення](#common-issues-and-solutions)
- [Проблеми, характерні для сеансу 04](#session-04-specific-issues)
- [Проблеми, характерні для сеансу 05](#session-05-specific-issues)
- [Проблеми, характерні для сеансу 06](#session-06-specific-issues)
- [Проблеми, пов’язані з обладнанням](#hardware-specific-issues)
- [Діагностичні команди](#diagnostic-commands)
- [Отримання допомоги](#getting-help)

---

## Поширені проблеми та рішення

### 🔴 Недостатньо пам’яті CUDA

**Повідомлення про помилку:**
```
CUDA failure 2: out of memory
```

**Причина:** На GPU недостатньо відеопам’яті для завантаження моделі.

**Рішення:**

#### Варіант 1: використовуйте варіанти для CPU (Рекомендовано)
```python
# In your notebook, update the CATALOG to use CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

#### Варіант 2: використовуйте на GPU менші моделі
```python
# Use only the smallest model
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['general','code','summarize','classification'],'priority':1},
}
```

#### Варіант 3: звільніть пам’ять GPU
```bash
# Close other GPU-intensive applications
# Check GPU memory usage
nvidia-smi

# Restart Foundry Local service
foundry server stop
foundry server start
```

#### Варіант 4: збільште обсяг пам’яті GPU (якщо можливо)
- Закрийте вкладки браузера, відеоредактори та інші програми, що використовують GPU
- Зменште кількість візуальних ефектів Windows
- Використовуйте дискретний GPU, якщо у вас є інтегрований і дискретний GPU

---

### 🔴 APIConnectionError: помилка з’єднання

**Повідомлення про помилку:**
```
APIConnectionError: Connection error
[Retry 1/2] Setup failed for 'phi-4-mini': APIConnectionError: Connection error.
```

**Причина:** Служба Foundry Local не запущена або недоступна.

**Рішення:**

#### Крок 1: перевірте стан служби
```bash
foundry server status
```

#### Крок 2: запустіть зупинену службу
```bash
foundry server start
```

#### Крок 3: перевірте кінцеву точку
```bash
# Check what port the service is using
foundry server status

# Test with curl (adjust port if different)
curl http://localhost:<port>/health
curl http://localhost:<port>/health
```

#### Крок 4: завантажте потрібні моделі
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### Крок 5: перезапустіть ядро блокнота
Після запуску служби та завантаження моделей перезапустіть ядро блокнота й повторно виконайте всі комірки.

---

### 🔴 Модель відсутня в каталозі

**Повідомлення про помилку:**
```
ValueError: Model phi-3.5-mini not found in the catalog.
[ERROR] Model 'phi-4-mini' not found in the catalog
```

**Причина:** Модель не завантажено або не активовано у Foundry Local.

**Рішення:**

#### Варіант 1: завантажте й активуйте моделі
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

#### Варіант 2: використовуйте режим автоматичного вибору
Оновіть CATALOG, щоб використовувати базові назви моделей (без `-cpu` суфікса):

```python
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

SDK Foundry Local автоматично вибере найкращий варіант (CPU, GPU або NPU) для вашого обладнання.

---

### 🔴 HttpResponseError: 500 — не вдалося завантажити модель

**Повідомлення про помилку:**
```
HttpResponseError: 500 - Failed loading model
```

**Причина:** Файл моделі пошкоджений або несумісний з обладнанням.

**Рішення:**

#### Завантажте модель повторно
```bash
# Remove corrupted model
foundry cache remove phi-3.5-mini

# Download fresh copy
foundry model download phi-3.5-mini
```

#### Використайте інший варіант
```bash
# Try CPU variant instead
foundry run phi-3.5-mini
```

---

### 🔴 ImportError: модуль не знайдено

**Повідомлення про помилку:**
```
ModuleNotFoundError: No module named 'foundry_local_sdk'
```

**Причина:** Пакет foundry-local-sdk не встановлено.

**Рішення:**

```bash
# Install SDK
pip install foundry-local-sdk==2.5.0

# Verify installation
pip show foundry-local-sdk
python -c "from foundry_local_sdk import Configuration, FoundryLocalManager; print('SDK OK')"
```

---

### Повільний перший запит

**Ознака:** Перше завершення займає понад 30 секунд, а наступні запити виконуються швидко.

**Причина:** Це нормальна поведінка: під час першого запиту служба завантажує модель у пам’ять.

**Рішення:**

#### Попередньо завантажте моделі
```bash
# Download models you'll use before running notebooks
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the models you need
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

#### Не зупиняйте службу
```bash
# Start service manually and leave it running
foundry server start
```

---

## Проблеми, характерні для сеансу 04

### Неправильно налаштований порт

**Проблема:** У блокноті використовується застаріла або неправильна кінцева точка.

**Рішення:**

1. Перевірте, яку кінцеву точку використовує Foundry Local:
```bash
foundry server status
# Use the URL shown in the status output.
```

2. Оновіть комірку 10 у блокноті:
```python
ENDPOINT = os.getenv('FOUNDRY_LOCAL_ENDPOINT', 'http://localhost:<port>/v1')
# Replace <port> with your actual port
```

3. Перезапустіть ядро та повторно виконайте комірки 6, 8, 10, 12, 16, 20, 22

---

### Неправильний вибір моделі

**Проблема:** У блокноті відображається gpt-oss-20b або qwen2.5-7b замість qwen2.5-1.5b

**Рішення:**

1. Перезапустіть ядро блокнота (це очистить старий стан змінних)
2. Повторно виконайте комірку 10 (Задайте псевдоніми моделей)
3. Повторно виконайте комірку 12 (Відобразьте конфігурацію)
4. **Перевірка:** у комірці 12 має відображатися `LLM Model: qwen2.5-1.5b`

---

### Помилка діагностичної комірки

**Проблема:** У комірці 16 відображається «❌ Службу Foundry Local не знайдено!"

**Рішення:**

1. Переконайтеся, що службу запущено:
```bash
foundry server status
```

2. Перевірте кінцеву точку вручну:
```bash
curl http://localhost:<port>/v1/models
```

3. Якщо curl працює, але блокнот — ні:
   - Перезапустіть ядро блокнота
   - Повторно виконайте комірки по порядку: 6, 8, 10, 12, 14, 16

4. Якщо curl не працює:
   - Запустіть службу: `foundry server start`
   - Завантажте моделі: `foundry run phi-4-mini` і `foundry run qwen2.5-1.5b`

---

### Помилка попередньої перевірки

**Проблема:** У комірці 20 відображаються помилки з’єднання, хоча діагностику пройдено

**Рішення:**

1. Перевірте, чи завантажено моделі:
```bash
foundry model list
# Should show phi-4-mini and qwen2.5-1.5b
```

2. Якщо моделей немає:
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

3. Повторно виконайте комірку 20 після завантаження моделей

---

### Порівняння повертає значення None

**Проблема:** Комірка 22 виконується, але затримка відображається як None

**Рішення:**

1. Спершу переконайтеся, що попередню перевірку пройдено (комірка 20)
2. Повторно виконайте комірку 22 — під час першого запиту моделям може знадобитися прогрівання
3. Переконайтеся, що обидві моделі завантажено: `foundry model list`

---

## Проблеми, характерні для сеансу 05

### Агент використовує не ту модель

**Проблема:** Агент не використовує очікувану модель

**Рішення:**

Перевірте конфігурацію:
```python
# Check which models are assigned
print(f"Researcher: {researcher.model_id}")
print(f"Editor: {editor.model_id}")
```

Якщо моделі неправильні, перезапустіть ядро.

---

### Переповнення контексту пам’яті

**Проблема:** З часом відповіді агента погіршуються

**Рішення:** Це вже обробляється автоматично: агенти зберігають у пам’яті лише останні 6 повідомлень.

---

## Проблеми, характерні для сеансу 06

### Плутанина між моделями CPU та GPU

**Проблема:** Під час використання стандартної конфігурації виникають помилки CUDA

**Рішення:** Тепер у стандартній конфігурації використовуються моделі для CPU. Якщо виникають помилки CUDA:

1. Переконайтеся, що використовується стандартний каталог CPU:
```python
# Cell should show CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

2. Перезапустіть ядро та повторно виконайте всі комірки

---

### Не працює визначення наміру

**Проблема:** Запити спрямовуються не до тих моделей

**Рішення:**

Перевірте визначення наміру:
```python
# Run the intent detection test cell
for prompt in test_prompts:
    intent = detect_intent(prompt)
    print(f"{prompt[:50]}... → {intent}")
```

За потреби оновіть RULES.

---

## Проблеми, пов’язані з обладнанням

### Графічний процесор NVIDIA

**Перевірка стану GPU:**
```bash
nvidia-smi
```

**Поширені проблеми:**
- **Застарілий драйвер**: Оновіть драйвери NVIDIA
- **Невідповідність версії CUDA**: Перевстановіть Foundry Local
- **Фрагментована пам’ять GPU**: Перезапустіть систему

### Qualcomm NPU

**Перевірка стану NPU:**
```bash
foundry device info
```

**Поширені проблеми:**
- **Драйвери NPU не встановлено**: Установіть драйвери Qualcomm NPU
- **Варіант для NPU недоступний**: Використайте варіант для CPU
- **Застаріла версія Windows**: Оновіть Windows до останньої версії Windows 11

### Системи лише з CPU

**Рекомендовані моделі:**
```python
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','general'],'priority':2},
}
```

**Поради щодо продуктивності:**
- Використовуйте найменші моделі
- Зменште max_tokens
- Наберіться терпіння під час першого запиту

---

## Діагностичні команди

### Перевірте все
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

### У Python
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

## Отримання допомоги

### 1. Перевірте журнали
```bash
# Windows
foundry server logs

# Or check Windows Event Viewer
# Application Logs -> Microsoft-FoundryLocal
```

### 2. Проблеми на GitHub
- Пошукайте наявні проблеми: https://github.com/microsoft/Foundry-Local/issues
- Створюючи нову проблему, додайте:
  - Текст помилки (повністю)
  - Вивід команди `foundry server status`
  - Вивід команди `foundry --version`
  - інформацію про GPU/інформацію про NPU (nvidia-smi тощо)
  - Кроки для відтворення

### 3. Документація
- **Основний репозиторій**: https://github.com/microsoft/Foundry-Local
- **SDK Python**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Довідник CLI**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **Усунення несправностей**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-troubleshooting.md

---

## Список швидких виправлень

Якщо щось пішло не так, спробуйте виконати ці кроки по порядку:

- [ ] Переконайтеся, що службу запущено: `foundry server status`
- [ ] Перезапустіть службу: `foundry server stop && foundry server start`
- [ ] Переконайтеся, що модель існує: `foundry model list | grep phi-4-mini`
- [ ] Завантажте потрібні моделі: `foundry run phi-4-mini`
- [ ] Перевірте пам’ять GPU: `nvidia-smi` (якщо у вас NVIDIA)
- [ ] Використовуйте базовий псевдонім, сумісний із CPU, наприклад `qwen3-0.6b`; нехай каталог вибере варіант
- [ ] Перезапустіть ядро блокнота
- [ ] Очистьте результати блокнота та повторно виконайте всі комірки
- [ ] Перевстановіть SDK: `pip install --upgrade --force-reinstall foundry-local-sdk==2.5.0`
- [ ] Перезавантажте систему (у крайньому разі)

---

## Поради для запобігання проблемам

### Рекомендації

1. **Завжди спершу перевіряйте службу:**
   ```bash
   foundry server status
   ```

2. **Типово використовуйте варіанти для CPU:**
   ```python
   CATALOG = {
       'qwen3-0.6b': {...},
       'qwen2.5-0.5b': {...},
   }
   ```

3. **Попередньо завантажуйте моделі перед запуском блокнотів:**
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-1.5b
   ```

4. **Не зупиняйте службу:**
   - Не зупиняйте/і не запускайте службу без потреби
   - Залишайте її працювати у фоновому режимі між сеансами

5. **Стежте за використанням ресурсів:**
   - Перед запуском перевірте пам’ять GPU
   - Закривайте непотрібні програми, що використовують GPU
   - Використовуйте диспетчер завдань / nvidia-smi

6. **Регулярно оновлюйте:**
   ```bash
   winget upgrade Microsoft.FoundryLocal
   pip install --upgrade foundry-local-sdk==2.5.0
   ```

---

**Останнє оновлення:** 8 жовтня 2025 року

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->