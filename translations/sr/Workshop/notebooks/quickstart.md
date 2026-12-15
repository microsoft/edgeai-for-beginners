# Радне свеске за радионицу — кратко упутство за почетак

## Садржај

- [Предуслови](#prerequisites)
- [Почетно подешавање](#initial-setup)
- [Сесија 04: Поређење модела](#session-04-model-comparison)
- [Сесија 05: Оркестратор са више агената](#session-05-multi-agent-orchestrator)
- [Сесија 06: Усмеравање модела на основу намере](#session-06-intent-based-model-routing)
- [Променљиве окружења](#environment-variables)
- [Уобичајене команде](#common-commands)

---

## Предуслови

### 1. Инсталирајте Foundry Local

**Windows:**
```bash
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Проверите инсталацију:**
```bash
foundry --version
```

### 2. Инсталирајте Python зависности

```bash
cd Workshop
pip install -r requirements.txt
```

Или их инсталирајте појединачно:
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0" numpy requests
```

---

## Почетно подешавање

### Покрените услугу Foundry Local

**Обавезно пре покретања било које радне свеске:**

```bash
# Start the service
foundry server start

# Verify it's running
foundry server status
```

Очекивани излаз:
```
✅ Service started successfully
Endpoint: http://localhost:<port>
```

### Преузмите и учитајте моделе

Радне свеске подразумевано користе ове моделе:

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

### Проверите подешавање

```bash
# List loaded models
foundry model list

# Check service health
curl http://localhost:<port>/v1/models
```

---

## Сесија 04: Поређење модела

### Сврха
Упоредите перформансе малих језичких модела (SLM) и великих језичких модела (LLM).

### Брзо подешавање

```bash
# Start service (if not already running)
foundry server start

# Load required models
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

### Покретање радне свеске

1. **Отворите** `session04_model_compare.ipynb` у VS Code-у или Jupyter-у
2. **Поново покрените језгро** (Језгро → Поново покрени језгро)
3. **Покрените све ћелије** редом

### Кључна подешавања

**Подразумевани модели:**
- **SLM:** `phi-4-mini` (~4 GB RAM-а, бржи)
- **LLM:** `qwen2.5-1.5b` (~3 GB RAM-а, оптимизован за меморију)

**Променљиве окружења (опционално):**
```python
import os
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'
```

### Очекивани излаз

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

### Прилагођавање

**Користите друге моделе:**
```python
os.environ['SLM_ALIAS'] = 'phi-3.5-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
```

**Прилагођени упит:**
```python
os.environ['COMPARE_PROMPT'] = 'Explain quantum computing in simple terms'
```

### Контролна листа за проверу

- [ ] Ћелија 12 приказује исправне моделе (phi-4-mini, qwen2.5-1.5b)
- [ ] Ћелија 12 приказује исправну крајњу тачку (порт <port>)
- [ ] Дијагностика у ћелији 16 је успешна (✅ Услуга је покренута)
- [ ] Провера пре покретања у ћелији 20 је успешна (оба модела су у реду)
- [ ] Поређење у ћелији 22 је завршено и приказане су вредности кашњења
- [ ] Провера у ћелији 24 приказује 🎉 СВЕ ПРОВЕРЕ СУ УСПЕШНО ОБАВЉЕНЕ!

### Процењено време
- **Прво покретање:** 5–10 минута (укључујући преузимање модела)
- **Наредна покретања:** 1–2 минута

---

## Сесија 05: Оркестратор са више агената

### Сврха
Прикажите сарадњу више агената помоћу Foundry Local SDK-а — агенти раде заједно како би добили дорађене резултате.

### Брзо подешавање

```bash
# Start service
foundry server start

# Load models
foundry run phi-4-mini  # Primary model
foundry run qwen2.5-7b  # Optional: higher quality editor
```

### Покретање радне свеске

1. **Отворите** `session05_agents_orchestrator.ipynb`
2. **Поново покрените језгро**
3. **Покрените све ћелије** редом

### Кључна подешавања

**Подразумевано подешавање (Исти модел за оба агента):**
```python
PRIMARY_ALIAS = 'phi-4-mini'
EDITOR_ALIAS = 'phi-4-mini'  # Uses same model
```

**Напредно подешавање (Различити модели):**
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

### Очекивани излаз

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

### Проширења

**Додајте још агената:**
```python
critic = Agent(
    name='Critic',
    system='Review content for accuracy',
    client=client,
    model_id=model_id
)
```

**Групно тестирање:**
```python
test_questions = [
    "What are benefits of local AI?",
    "How does RAG improve accuracy?",
]

for q in test_questions:
    result = pipeline(q, verbose=False)
    print(result['final'])
```

### Процењено време
- **Прво покретање:** 3–5 минута
- **Наредна покретања:** 1–2 минута по питању

---

## Сесија 06: Усмеравање модела на основу намере

### Сврха
Интелигентно усмеравајте упите специјализованим моделима на основу откривене намере.

### Брзо подешавање

```bash
# Start service
foundry server start

# Load all routing models (CPU variants recommended)
foundry run qwen3-0.6b
foundry run phi-4-mini
foundry run phi-3.5-mini
```

**Напомена:** Сесија 06 подразумевано користи CPU моделе ради максималне компатибилности.

### Покретање радне свеске

1. **Отворите** `session06_models_router.ipynb`
2. **Поново покрените језгро**
3. **Покрените све ћелије** редом

### Кључна подешавања

**Подразумевани каталог (CPU модели):**
```python
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

**Алтернатива (GPU модели):**
```python
# Uncomment GPU catalog in Cell #6 if you have sufficient VRAM (8GB+)
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

### Откривање намере

Усмеравач користи регуларне изразе за откривање намере:

| Намера | Примери образаца | Усмерено на |
|--------|-----------------|-----------|
| `code` | „рефакториши“, „имплементирај функцију“ | phi-3.5-mini |
| `classification` | „категоризуј“, „класификуј ово“ | qwen2.5-0.5b |
| `summarize` | „сажми“, „укратко“ | qwen3-0.6b |
| `general` | Све остало | qwen3-0.6b |

### Очекивани излаз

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

### Прилагођавање

**Додајте прилагођену намеру:**
```python
import re

# Add to RULES
RULES.append((re.compile('translate|翻译', re.I), 'translation'))

# Add capability to catalog
CATALOG['qwen3-0.6b']['capabilities'].append('translation')
```

**Омогућите праћење токена:**
```python
import os
os.environ['SHOW_USAGE'] = '1'
```

### Прелазак на GPU моделе

Ако имате најмање 8 GB VRAM-а:

1. У **ћелији #6**, закоментаришите CPU каталог
2. Уклоните коментар са GPU каталога
3. Учитајте GPU моделе:
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-0.5b
   foundry run phi-3.5-mini
   ```
4. Поново покрените језгро и поново покрените радну свеску

### Процењено време
- **Прво покретање:** 5–10 минута (учитавање модела)
- **Наредна покретања:** 30–60 секунди по тесту

---

## Променљиве окружења

### Глобална конфигурација

Подесите пре покретања Jupyter-а/VS Code:

**Windows (Командна линија):**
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

### Конфигурација у радној свесци

Поставите на почетку било које радне свеске:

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

## Уобичајене команде

### Управљање услугом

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

### Управљање моделима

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

### Тестирање крајњих тачака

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

### Дијагностичке команде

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

## Најбоље праксе

### Пре покретања било које радне свеске

1. **Проверите да ли је услуга покренута:**
   ```bash
   foundry server status
   ```

2. **Проверите да ли су модели учитани:**
   ```bash
   foundry model list
   ```

3. **Поново покрените језгро радне свеске** ако је поново покрећете

4. **Обришите све излазе** ради чистог покретања

### Управљање ресурсима

1. **Подразумевано користите CPU моделе** ради компатибилности
2. **Пређите на GPU моделе** само ако имате најмање 8 GB VRAM-а
3. **Затворите друге апликације које користе GPU** пре покретања
4. **Оставите услугу покренуту** између сесија радних свески
5. **Пратите коришћење ресурса** помоћу Менаџера задатака / nvidia-smi

### Решавање проблема

1. **Увек прво проверите услугу** пре отклањања грешака у коду
2. **Поново покрените језгро** ако видите застарелу конфигурацију
3. **Поново покрените дијагностичке ћелије** након свих измена
4. **Проверите називе модела** да ли одговарају учитаним моделима
5. **Проверите порт крајње тачке** да ли одговара статусу услуге

---

## Брзи подсетник: алијаси модела

### Уобичајени модели

| Алијас | Величина | Најпогоднији за | RAM/VRAM | Варијанте |
|-------|------|----------|----------|----------|
| `phi-4-mini` | ~4B | Општи разговор, сажимање | 4–6 GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `phi-3.5-mini` | ~3.5B | Генерисање кода, рефакторисање | 3–5 GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `qwen2.5-1.5b` | ~3B | Општи задаци, ефикасност | 3–4 GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-1.5b` | ~1.5B | Брз, захтева мало ресурса | 2–3 GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-0.5b` | ~0.5B | Класификација, минимални ресурси | 1–2 GB | `-cpu`, `-cuda-gpu` |

### Називи варијанти

- **Основни назив** (нпр. `phi-4-mini`): Аутоматски бира најбољу варијанту за ваш хардвер
- **`-cpu`**: Оптимизовано за CPU, ради свуда
- **`-cuda-gpu`**: Оптимизовано за NVIDIA GPU, захтева најмање 8 GB VRAM-а
- **`-npu`**: Оптимизовано за Qualcomm NPU, захтева NPU управљачке програме

**Препорука:** Користите основне називе (без суфикса) и дозволите да Foundry Local аутоматски изабере најбољу варијанту.

---

## Показатељи успешног рада

Спремни сте када видите:

✅ `foundry server status` приказује „running“
✅ `foundry model list` приказује потребне моделе
✅ Услуга је доступна на исправној крајњој тачки
✅ Провера исправности враћа 200 OK
✅ Дијагностичке ћелије радне свеске су успешно извршене
✅ У излазу нема грешака при повезивању

---

## Потражите помоћ

### Документација
- **Главно спремиште**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **CLI референца**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **Решавање проблема**: Погледајте `troubleshooting.md` у овом директоријуму

### Проблеми на GitHub-у
- https://github.com/microsoft/Foundry-Local/issues
- https://github.com/microsoft/edgeai-for-beginners/issues

---

**Последње ажурирање:** 8. октобар 2025.
**Верзија:** Радне свеске за радионицу 2.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->