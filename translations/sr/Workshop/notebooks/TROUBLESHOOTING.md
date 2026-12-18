# Свеске за радионицу — водич за решавање проблема

## Садржај

- [Уобичајени проблеми и решења](#common-issues-and-solutions)
- [Проблеми специфични за сесију 04](#session-04-specific-issues)
- [Проблеми специфични за сесију 05](#session-05-specific-issues)
- [Проблеми специфични за сесију 06](#session-06-specific-issues)
- [Проблеми специфични за хардвер](#hardware-specific-issues)
- [Дијагностичке команде](#diagnostic-commands)
- [Потражите помоћ](#getting-help)

---

## Уобичајени проблеми и решења

### 🔴 Нема довољно CUDA меморије

**Порука о грешци:**
```
CUDA failure 2: out of memory
```

**Основни узрок:** Графички процесор нема довољно VRAM-а за учитавање модела.

**Решења:**

#### Опција 1: Користите варијанте за CPU (Препоручено)
```python
# In your notebook, update the CATALOG to use CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

#### Опција 2: Користите мање моделе на GPU-у
```python
# Use only the smallest model
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['general','code','summarize','classification'],'priority':1},
}
```

#### Опција 3: Ослободите GPU меморију
```bash
# Close other GPU-intensive applications
# Check GPU memory usage
nvidia-smi

# Restart Foundry Local service
foundry server stop
foundry server start
```

#### Опција 4: Повећајте GPU меморију (ако је могуће)
- Затворите картице прегледача, уређиваче видео-записа и друге апликације које користе GPU
- Смањите визуелне ефекте у оперативном систему Windows
- Користите наменски GPU ако имате интегрисани и наменски GPU

---

### 🔴 APIConnectionError: Грешка при повезивању

**Порука о грешци:**
```
APIConnectionError: Connection error
[Retry 1/2] Setup failed for 'phi-4-mini': APIConnectionError: Connection error.
```

**Основни узрок:** Услуга Foundry Local није покренута или јој није могуће приступити.

**Решења:**

#### Корак 1: Проверите статус услуге
```bash
foundry server status
```

#### Корак 2: Покрените услугу ако је заустављена
```bash
foundry server start
```

#### Корак 3: Проверите крајњу тачку
```bash
# Check what port the service is using
foundry server status

# Test with curl (adjust port if different)
curl http://localhost:<port>/health
curl http://localhost:<port>/health
```

#### Корак 4: Учитајте потребне моделе
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### Корак 5: Поново покрените језгро свеске
Након покретања услуге и учитавања модела, поново покрените језгро свеске и поново покрените све ћелије.

---

### 🔴 Модел није пронађен у каталогу

**Порука о грешци:**
```
ValueError: Model phi-3.5-mini not found in the catalog.
[ERROR] Model 'phi-4-mini' not found in the catalog
```

**Основни узрок:** Модел није преузет нити учитан у Foundry Local.

**Решења:**

#### Опција 1: Преузмите и учитајте моделе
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

#### Опција 2: Користите режим аутоматског избора
Измените CATALOG тако да користи називе основних модела (без `-cpu` суфикса):

```python
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

Foundry Local SDK ће аутоматски изабрати најбољу варијанту (CPU, GPU или NPU) за ваш хардвер.

---

### 🔴 HttpResponseError: 500 — Учитавање модела није успело

**Порука о грешци:**
```
HttpResponseError: 500 - Failed loading model
```

**Основни узрок:** Датотека модела је оштећена или некомпатибилна са хардвером.

**Решења:**

#### Поново преузмите модел
```bash
# Remove corrupted model
foundry cache remove phi-3.5-mini

# Download fresh copy
foundry model download phi-3.5-mini
```

#### Користите другу варијанту
```bash
# Try CPU variant instead
foundry run phi-3.5-mini
```

---

### 🔴 ImportError: Модул није пронађен

**Порука о грешци:**
```
ModuleNotFoundError: No module named 'foundry_local_sdk'
```

**Основни узрок:** Пакет foundry-local-sdk није инсталиран.

**Решења:**

```bash
# Install SDK
pip install foundry-local-sdk==2.5.0

# Verify installation
pip show foundry-local-sdk
python -c "from foundry_local_sdk import Configuration, FoundryLocalManager; print('SDK OK')"
```

---

### � Спор први захтев

**Симптом:** Прво генерисање траје више од 30 секунди, а наредни захтеви се обрађују брзо.

**Основни узрок:** Ово је очекивано понашање — услуга при првом захтеву учитава модел у меморију.

**Решења:**

#### Унапред учитајте моделе
```bash
# Download models you'll use before running notebooks
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the models you need
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

#### Оставите услугу покренутом
```bash
# Start service manually and leave it running
foundry server start
```

---

## Проблеми специфични за сесију 04

### Погрешна конфигурација порта

**Проблем:** Свеска користи застарелу или неисправну крајњу тачку.

**Решење:**

1. Проверите коју крајњу тачку користи Foundry Local:
```bash
foundry server status
# Use the URL shown in the status output.
```

2. Измените ћелију 10 у свесци:
```python
ENDPOINT = os.getenv('FOUNDRY_LOCAL_ENDPOINT', 'http://localhost:<port>/v1')
# Replace <port> with your actual port
```

3. Поново покрените језгро и поново покрените ћелије 6, 8, 10, 12, 16, 20, 22

---

### Погрешан избор модела

**Проблем:** Свеска приказује gpt-oss-20b или qwen2.5-7b уместо qwen2.5-1.5b

**Решење:**

1. Поново покрените језгро свеске (тако се брише стање старих променљивих)
2. Поново покрените ћелију 10 (Подесите псеудониме модела)
3. Поново покрените ћелију 12 (Прикажите конфигурацију)
4. **Проверите:** У ћелији 12 треба да буде приказано `LLM Model: qwen2.5-1.5b`

---

### Дијагностичка ћелија не ради

**Проблем:** У ћелији 16 се приказује „❌ Услуга Foundry Local није пронађена!"

**Решење:**

1. Проверите да ли је услуга покренута:
```bash
foundry server status
```

2. Ручно тестирајте крајњу тачку:
```bash
curl http://localhost:<port>/v1/models
```

3. Ако curl ради, а свеска не ради:
   - Поново покрените језгро свеске
   - Поново покрените ћелије редом: 6, 8, 10, 12, 14, 16

4. Ако curl не ради:
   - Покрените услугу: `foundry server start`
   - Учитајте моделе: `foundry run phi-4-mini` и `foundry run qwen2.5-1.5b`

---

### Провера пре покретања није успела

**Проблем:** У ћелији 20 се приказују грешке при повезивању иако је дијагностика прошла

**Решење:**

1. Проверите да ли су модели учитани:
```bash
foundry model list
# Should show phi-4-mini and qwen2.5-1.5b
```

2. Ако недостају модели:
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

3. Поново покрените ћелију 20 након учитавања модела

---

### Поређење не успева и приказује вредности None

**Проблем:** Ћелија 22 се извршава, али се кашњење приказује као None

**Решење:**

1. Прво проверите да ли је провера пре покретања успела (ћелија 20)
2. Поново покрените ћелију 22 — моделима ће можда бити потребно загревање при првом захтеву
3. Проверите да ли су оба модела учитана: `foundry model list`

---

## Проблеми специфични за сесију 05

### Агент користи погрешан модел

**Проблем:** Агент не користи очекивани модел

**Решење:**

Проверите конфигурацију:
```python
# Check which models are assigned
print(f"Researcher: {researcher.model_id}")
print(f"Editor: {editor.model_id}")
```

Поново покрените језгро ако су модели неисправни.

---

### Прекорачен контекст меморије

**Проблем:** Одговори агента временом постају све лошији

**Решење:** Ово се већ аутоматски обрађује — агенти у меморији задржавају само последњих 6 порука.

---

## Проблеми специфични за сесију 06

### Забуна око CPU и GPU модела

**Проблем:** Појављују се CUDA грешке при коришћењу подразумеване конфигурације

**Решење:** Подразумевана конфигурација сада користи CPU моделе. Ако се појаве CUDA грешке:

1. Проверите да ли користите подразумевани CPU каталог:
```python
# Cell should show CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

2. Поново покрените језгро и све ћелије

---

### Препознавање намере не ради

**Проблем:** Упити се усмеравају ка погрешним моделима

**Решење:**

Тестирајте препознавање намере:
```python
# Run the intent detection test cell
for prompt in test_prompts:
    intent = detect_intent(prompt)
    print(f"{prompt[:50]}... → {intent}")
```

Измените RULES ако је потребно прилагодити обрасце.

---

## Проблеми специфични за хардвер

### NVIDIA GPU

**Проверите статус GPU-а:**
```bash
nvidia-smi
```

**Уобичајени проблеми:**
- **Застарели управљачки програм**: Ажурирајте NVIDIA управљачке програме
- **Неусклађена верзија CUDA-е**: Поново инсталирајте Foundry Local
- **Фрагментисана GPU меморија**: Поново покрените систем

### Qualcomm NPU

**Проверите статус NPU-а:**
```bash
foundry device info
```

**Уобичајени проблеми:**
- **NPU управљачки програми нису инсталирани**: Инсталирајте Qualcomm NPU управљачке програме
- **NPU варијанта није доступна**: Користите CPU варијанту
- **Верзија оперативног система Windows је престара**: Ажурирајте на најновију верзију Windows 11

### Системи који користе само CPU

**Препоручени модели:**
```python
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','general'],'priority':2},
}
```

**Савети за перформансе:**
- Користите најмање моделе
- Смањите max_tokens
- Будите стрпљивији при првом захтеву

---

## Дијагностичке команде

### Проверите све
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

### У Python-у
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

## Потражите помоћ

### 1. Проверите евиденције
```bash
# Windows
foundry server logs

# Or check Windows Event Viewer
# Application Logs -> Microsoft-FoundryLocal
```

### 2. Пријаве на GitHub-у
- Претражите постојеће пријаве: https://github.com/microsoft/Foundry-Local/issues
- Отворите нову пријаву са следећим подацима:
  - Порука о грешци (пун текст)
  - Излаз команде `foundry server status`
  - Излаз команде `foundry --version`
  - GPU/подаци о NPU-у (nvidia-smi итд.)
  - Кораци за понављање проблема

### 3. Документација
- **Главно спремиште**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Референца за CLI**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **Решавање проблема**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-troubleshooting.md

---

## Контролна листа брзих решења

Када нешто крене наопако, покушајте следеће редом:

- [ ] Проверите да ли је услуга покренута: `foundry server status`
- [ ] Поново покрените услугу: `foundry server stop && foundry server start`
- [ ] Проверите да ли модел постоји: `foundry model list | grep phi-4-mini`
- [ ] Учитајте потребне моделе: `foundry run phi-4-mini`
- [ ] Проверите GPU меморију: `nvidia-smi` (ако користите NVIDIA)
- [ ] Користите псеудоним основног модела који подржава CPU, као што је `qwen3-0.6b`; препустите каталогу да изабере варијанту
- [ ] Поново покрените језгро свеске
- [ ] Обришите излазе свеске и поново покрените све ћелије
- [ ] Поново инсталирајте SDK: `pip install --upgrade --force-reinstall foundry-local-sdk==2.5.0`
- [ ] Поново покрените систем (као крајње решење)

---

## Савети за превенцију

### Најбоље праксе

1. **Увек прво проверите услугу:**
   ```bash
   foundry server status
   ```

2. **Подразумевано користите CPU варијанте:**
   ```python
   CATALOG = {
       'qwen3-0.6b': {...},
       'qwen2.5-0.5b': {...},
   }
   ```

3. **Унапред учитајте моделе пре покретања свески:**
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-1.5b
   ```

4. **Оставите услугу покренутом:**
   - Не заустављајте и не/покрећите услугу без потребе
   - Оставите је да ради у позадини између сесија

5. **Пратите ресурсе:**
   - Проверите GPU меморију пре покретања
   - Затворите непотребне апликације које користе GPU
   - Користите Управљач задатака / nvidia-smi

6. **Редовно ажурирајте:**
   ```bash
   winget upgrade Microsoft.FoundryLocal
   pip install --upgrade foundry-local-sdk==2.5.0
   ```

---

**Последње ажурирање:** 8. октобар 2025.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->