# Бележници за семинари — ръководство за отстраняване на неизправности

## Съдържание

- [Често срещани проблеми и решения](#common-issues-and-solutions)
- [Проблеми, специфични за сесия 04](#session-04-specific-issues)
- [Проблеми, специфични за сесия 05](#session-05-specific-issues)
- [Проблеми, специфични за сесия 06](#session-06-specific-issues)
- [Проблеми, специфични за хардуера](#hardware-specific-issues)
- [Диагностични команди](#diagnostic-commands)
- [Получаване на помощ](#getting-help)

---

## Често срещани проблеми и решения

### 🔴 Недостатъчна памет на CUDA

**Съобщение за грешка:**
```
CUDA failure 2: out of memory
```

**Основна причина:** Графичният процесор няма достатъчно VRAM, за да зареди модела.

**Решения:**

#### Вариант 1: Използвайте варианти за CPU (Препоръчително)
```python
# In your notebook, update the CATALOG to use CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

#### Вариант 2: Използвайте по-малки модели на GPU
```python
# Use only the smallest model
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['general','code','summarize','classification'],'priority':1},
}
```

#### Вариант 3: Освободете паметта на GPU
```bash
# Close other GPU-intensive applications
# Check GPU memory usage
nvidia-smi

# Restart Foundry Local service
foundry server stop
foundry server start
```

#### Вариант 4: Увеличете паметта на GPU (ако е възможно)
- Затворете разделите на браузъра, видео редакторите и други приложения, използващи GPU
- Намалете визуалните ефекти на Windows
- Използвайте специализиран GPU, ако разполагате с интегриран и специализиран

---

### 🔴 APIConnectionError: Грешка при свързване

**Съобщение за грешка:**
```
APIConnectionError: Connection error
[Retry 1/2] Setup failed for 'phi-4-mini': APIConnectionError: Connection error.
```

**Основна причина:** Услугата Foundry Local не работи или няма достъп до нея.

**Решения:**

#### Стъпка 1: Проверете състоянието на услугата
```bash
foundry server status
```

#### Стъпка 2: Стартирайте услугата, ако е спряна
```bash
foundry server start
```

#### Стъпка 3: Проверете крайната точка
```bash
# Check what port the service is using
foundry server status

# Test with curl (adjust port if different)
curl http://localhost:<port>/health
curl http://localhost:<port>/health
```

#### Стъпка 4: Заредете необходимите модели
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### Стъпка 5: Рестартирайте ядрото на бележника
След като стартирате услугата и заредите моделите, рестартирайте ядрото на бележника и изпълнете отново всички клетки.

---

### 🔴 Моделът не е намерен в каталога

**Съобщение за грешка:**
```
ValueError: Model phi-3.5-mini not found in the catalog.
[ERROR] Model 'phi-4-mini' not found in the catalog
```

**Основна причина:** Моделът не е изтеглен или зареден във Foundry Local.

**Решения:**

#### Вариант 1: Изтеглете и заредете моделите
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

#### Вариант 2: Използвайте режим на автоматичен избор
Актуализирайте CATALOG, така че да използва базовите имена на моделите (без `-cpu` суфикс):

```python
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

Foundry Local SDK автоматично ще избере най-подходящия вариант (CPU, GPU или NPU) за вашия хардуер.

---

### 🔴 HttpResponseError: 500 — Неуспешно зареждане на модела

**Съобщение за грешка:**
```
HttpResponseError: 500 - Failed loading model
```

**Основна причина:** Файлът на модела е повреден или несъвместим с хардуера.

**Решения:**

#### Изтеглете модела отново
```bash
# Remove corrupted model
foundry cache remove phi-3.5-mini

# Download fresh copy
foundry model download phi-3.5-mini
```

#### Използвайте друг вариант
```bash
# Try CPU variant instead
foundry run phi-3.5-mini
```

---

### 🔴 ImportError: Няма намерен модул

**Съобщение за грешка:**
```
ModuleNotFoundError: No module named 'foundry_local_sdk'
```

**Основна причина:** Пакетът foundry-local-sdk не е инсталиран.

**Решения:**

```bash
# Install SDK
pip install foundry-local-sdk==2.5.0

# Verify installation
pip show foundry-local-sdk
python -c "from foundry_local_sdk import Configuration, FoundryLocalManager; print('SDK OK')"
```

---

### 🐢 Бавно първо запитване

**Симптом:** Първото генериране отнема над 30 секунди, а следващите заявки са бързи.

**Основна причина:** Това е нормално поведение — при първата заявка услугата зарежда модела в паметта.

**Решения:**

#### Предварително заредете моделите
```bash
# Download models you'll use before running notebooks
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the models you need
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

#### Оставете услугата да работи
```bash
# Start service manually and leave it running
foundry server start
```

---

## Проблеми, специфични за сесия 04

### Неправилна конфигурация на порта

**Проблем:** Бележникът използва остаряла или неправилна крайна точка.

**Решение:**

1. Проверете коя крайна точка използва Foundry Local:
```bash
foundry server status
# Use the URL shown in the status output.
```

2. Актуализирайте клетка 10 в бележника:
```python
ENDPOINT = os.getenv('FOUNDRY_LOCAL_ENDPOINT', 'http://localhost:<port>/v1')
# Replace <port> with your actual port
```

3. Рестартирайте ядрото и изпълнете отново клетки 6, 8, 10, 12, 16, 20, 22

---

### Неправилен избор на модел

**Проблем:** В бележника се показва gpt-oss-20b или qwen2.5-7b вместо qwen2.5-1.5b

**Решение:**

1. Рестартирайте ядрото на бележника (изчиства състоянието на старите променливи)
2. Изпълнете отново клетка 10 (Задайте псевдонимите на моделите)
3. Изпълнете отново клетка 12 (Покажете конфигурацията)
4. **Проверете:** В клетка 12 трябва да се показва `LLM Model: qwen2.5-1.5b`

---

### Диагностичната клетка не работи

**Проблем:** В клетка 16 се показва „❌ Услугата Foundry Local не е намерена!"

**Решение:**

1. Проверете дали услугата работи:
```bash
foundry server status
```

2. Тествайте ръчно крайната точка:
```bash
curl http://localhost:<port>/v1/models
```

3. Ако curl работи, но бележникът не:
   - Рестартирайте ядрото на бележника
   - Изпълнете клетките отново подред: 6, 8, 10, 12, 14, 16

4. Ако curl не работи:
   - Стартирайте услугата: `foundry server start`
   - Заредете моделите: `foundry run phi-4-mini` и `foundry run qwen2.5-1.5b`

---

### Проверката преди стартиране е неуспешна

**Проблем:** В клетка 20 се показват грешки при свързване, въпреки че диагностиката е преминала успешно

**Решение:**

1. Проверете дали моделите са заредени:
```bash
foundry model list
# Should show phi-4-mini and qwen2.5-1.5b
```

2. Ако липсват модели:
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

3. Изпълнете клетка 20 отново, след като моделите бъдат заредени

---

### Сравнението е неуспешно и показва стойности None

**Проблем:** Клетка 22 приключва, но показва латентност като None

**Решение:**

1. Проверете първо дали проверката преди стартиране е преминала успешно (Клетка 20)
2. Изпълнете клетка 22 отново — може да е необходимо моделите да се загреят при първата заявка
3. Проверете дали и двата модела са заредени: `foundry model list`

---

## Проблеми, специфични за сесия 05

### Агентът използва грешен модел

**Проблем:** Агентът не използва очаквания модел

**Решение:**

Проверете конфигурацията:
```python
# Check which models are assigned
print(f"Researcher: {researcher.model_id}")
print(f"Editor: {editor.model_id}")
```

Ако моделите са неправилни, рестартирайте ядрото.

---

### Препълване на контекста на паметта

**Проблем:** Отговорите на агента се влошават с времето

**Решение:** Това вече се обработва автоматично — агентите запазват в паметта само последните 6 съобщения.

---

## Проблеми, специфични за сесия 06

### Объркване между CPU и GPU модели

**Проблем:** Появяват се грешки на CUDA при използване на конфигурацията по подразбиране

**Решение:** Конфигурацията по подразбиране вече използва CPU модели. Ако виждате грешки на CUDA:

1. Проверете дали използвате CPU каталога по подразбиране:
```python
# Cell should show CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

2. Рестартирайте ядрото и изпълнете отново всички клетки

---

### Разпознаването на намерения не работи

**Проблем:** Подканите се насочват към грешни модели

**Решение:**

Тествайте разпознаването на намерения:
```python
# Run the intent detection test cell
for prompt in test_prompts:
    intent = detect_intent(prompt)
    print(f"{prompt[:50]}... → {intent}")
```

Актуализирайте RULES, ако е необходимо да коригирате шаблоните.

---

## Проблеми, специфични за хардуера

### NVIDIA GPU

**Проверка на състоянието на GPU:**
```bash
nvidia-smi
```

**Често срещани проблеми:**
- **Остарял драйвер**: Актуализирайте драйверите на NVIDIA
- **Несъответствие във версията на CUDA**: Преинсталирайте Foundry Local
- **Паметта на GPU е фрагментирана**: Рестартирайте системата

### Qualcomm NPU

**Проверка на състоянието на NPU:**
```bash
foundry device info
```

**Често срещани проблеми:**
- **Драйверите за NPU не са инсталирани**: Инсталирайте драйверите за Qualcomm NPU
- **Вариантът за NPU не е наличен**: Използвайте вариант за CPU
- **Версията на Windows е твърде стара**: Актуализирайте до най-новата версия на Windows 11

### Системи само с CPU

**Препоръчителни модели:**
```python
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','general'],'priority':2},
}
```

**Съвети за производителността:**
- Използвайте най-малките модели
- Намалете max_tokens
- Бъдете по-търпеливи при първата заявка

---

## Диагностични команди

### Проверка на всичко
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

## Получаване на помощ

### 1. Проверете регистрационните файлове
```bash
# Windows
foundry server logs

# Or check Windows Event Viewer
# Application Logs -> Microsoft-FoundryLocal
```

### 2. Проблеми в GitHub
- Потърсете съществуващи проблеми: https://github.com/microsoft/Foundry-Local/issues
- Създайте нов проблем, като включите:
  - Съобщението за грешка (пълния текст)
  - Резултат от `foundry server status`
  - Резултат от `foundry --version`
  - информация за GPU/информация за NPU (nvidia-smi и др.)
  - Стъпки за възпроизвеждане

### 3. Документация
- **Основно хранилище**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Справочник за CLI**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **Отстраняване на неизправности**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-troubleshooting.md

---

## Контролен списък за бързи решения

Когато нещо се обърка, опитайте следното подред:

- [ ] Проверете дали услугата работи: `foundry server status`
- [ ] Рестартирайте услугата: `foundry server stop && foundry server start`
- [ ] Проверете дали моделът съществува: `foundry model list | grep phi-4-mini`
- [ ] Заредете необходимите модели: `foundry run phi-4-mini`
- [ ] Проверете паметта на GPU: `nvidia-smi` (ако използвате NVIDIA)
- [ ] Използвайте базов псевдоним, съвместим с CPU, например `qwen3-0.6b`; оставете каталога да избере варианта
- [ ] Рестартирайте ядрото на бележника
- [ ] Изчистете резултатите в бележника и изпълнете отново всички клетки
- [ ] Преинсталирайте SDK: `pip install --upgrade --force-reinstall foundry-local-sdk==2.5.0`
- [ ] Рестартирайте системата (в краен случай)

---

## Съвети за предотвратяване на проблеми

### Най-добри практики

1. **Винаги първо проверявайте услугата:**
   ```bash
   foundry server status
   ```

2. **Използвайте по подразбиране варианти за CPU:**
   ```python
   CATALOG = {
       'qwen3-0.6b': {...},
       'qwen2.5-0.5b': {...},
   }
   ```

3. **Зареждайте предварително моделите, преди да стартирате бележниците:**
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-1.5b
   ```

4. **Оставяйте услугата да работи:**
   - Не спирайте и не/стартирайте услугата без нужда
   - Оставете я да работи във фонов режим между сесиите

5. **Следете ресурсите:**
   - Проверете паметта на GPU преди изпълнение
   - Затворете ненужните приложения, използващи GPU
   - Използвайте диспечера на задачите / nvidia-smi

6. **Актуализирайте редовно:**
   ```bash
   winget upgrade Microsoft.FoundryLocal
   pip install --upgrade foundry-local-sdk==2.5.0
   ```

---

**Последна актуализация:** 8 октомври 2025 г.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->