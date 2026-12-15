# Пример 04: Продукционе апликације за ћаскање са Chainlit

Свеобухватан пример који приказује више приступа изради продукционих апликација за ћаскање помоћу Microsoft Foundry Local-а, са модерним веб-интерфејсима, стримингом одговора и најсавременијим технологијама прегледача.

## Шта је укључено

- **🚀 Chainlit апликација за ћаскање** (`app.py`): Продукциона апликација за ћаскање са стримингом
- **🌐 WebGPU демонстрација** (`webgpu-demo/`): Закључивање помоћу ВИ у прегледачу уз хардверско убрзање
- **🎨 Open WebUI интеграција** (`open-webui-guide.md`): Професионални интерфејс налик ChatGPT-у
- **📚 Образовна бележница** (`chainlit_app.ipynb`): Интерактивни материјали за учење

## Брзи почетак

### 1. Chainlit апликација за ћаскање

```cmd
# Navigate to Module08 directory
cd Module08

# Start your model
foundry run phi-4-mini

# Run Chainlit app (using port 8080 to avoid conflicts)
chainlit run samples\04\app.py -w --port 8080
```

Отвара се на: `http://localhost:8080`

### 2. WebGPU демонстрација у прегледачу

```cmd
# Navigate to WebGPU demo
cd Module08\samples\04\webgpu-demo

# Serve the demo
python -m http.server 5173
```

Отвара се на: `http://localhost:5173`

### 3. Подешавање Open WebUI-ја

```cmd
# Run Open WebUI with Docker
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

Отвара се на: `http://localhost:3000`

## Архитектонски обрасци

### Матрица за избор локалног или облачног решења

| Сценарио | Препорука | Разлог |
|----------|----------------|--------|
| **Подаци осетљиви на приватност** | 🏠 Локално (Foundry) | Подаци никада не напуштају уређај |
| **Сложено закључивање** | ☁️ Облак (Azure OpenAI) | Приступ већим моделима |
| **Ћаскање у реалном времену** | 🏠 Локално (Foundry) | Мање кашњење, бржи одговори |
| **Анализа докумената** | 🔄 Хибридно | Локално за издвајање, облак за анализу |
| **Генерисање кода** | 🏠 Локално (Foundry) | Приватност + специјализовани модели |
| **Истраживачки задаци** | ☁️ Облак (Azure OpenAI) | Потребна је широка база знања |

### Поређење технологија

| Технологија | Случај употребе | Предности | Недостаци |
|------------|----------|------|------|
| **Chainlit** | Python програмери, брза израда прототипова | Једноставно подешавање, подршка за стриминг | Само Python |
| **WebGPU** | Максимална приватност, рад без интернета | Нативно у прегледачу, сервер није потребан | Ограничена величина модела |
| **Open WebUI** | Продукционо постављање, тимови | Професионални интерфејс, управљање корисницима | Захтева Docker |

## Предуслови

- **Foundry Local**: Инсталиран и покренут ([Преузимање](https://aka.ms/foundry-local-installer))
- **Python**: од 3.11 до 3.13 са виртуелним окружењем
- **Chainlit**: 2.12.0, инсталиран из `Module08/requirements.txt`
- **Модел**: Компатибилан локални модел, као што је `qwen3-0.6b`
- **Прегледач**: Chrome/Edge са подршком за WebGPU за демонстрације
- **Docker**: За Open WebUI (опционално)

## Инсталација и подешавање

### 1. Подешавање Python окружења

```cmd
# Navigate to Module08 directory
cd Module08

# Create and activate virtual environment
py -m venv .venv
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Подешавање Foundry Local-а

```cmd
# Verify Foundry Local installation
foundry --version

# Start the service
foundry server start

# Load a model
foundry run phi-4-mini

# Verify model is running
foundry status
```

## Примери апликација

### Chainlit апликација за ћаскање

**Функционалности:**
- 🚀 **Стриминг у реалном времену**: Токени се приказују док се генеришу
- 🛡️ **Робусно руковање грешкама**: Елегантно деградирање функционалности и опоравак
- 🎨 **Модеран интерфејс**: Професионални интерфејс за ћаскање спреман за употребу
- 🔧 **Флексибилна конфигурација**: Променљиве окружења и аутоматско откривање
- 📱 **Прилагодљив дизајн**: Ради на рачунарима и мобилним уређајима

**Брзи почетак:**
```cmd
# Run with default settings (recommended)
chainlit run samples\04\app.py -w --port 8080

# Use specific model
set MODEL=qwen2.5-7b
chainlit run samples\04\app.py -w --port 8080

# Manual endpoint configuration
set BASE_URL=http://localhost:<port>
set API_KEY=your-api-key
chainlit run samples\04\app.py -w --port 8080
```

### WebGPU демонстрација у прегледачу

**Функционалности:**
- 🌐 **ВИ изворна за прегледач**: Сервер није потребан, све се извршава у прегледачу
- ⚡ **WebGPU убрзање**: Хардверско убрзање када је доступно
- 🔒 **Максимална приватност**: Подаци никада не напуштају ваш уређај
- 🎯 **Без инсталације**: Ради у сваком компатибилном прегледачу
- 🔄 **Елегантно резервно решење**: Прелази на CPU ако WebGPU није доступан

**Покретање:**
```cmd
cd samples\04\webgpu-demo
python -m http.server 5173
# Open http://localhost:5173
```

### Open WebUI интеграција

**Функционалности:**
- 🎨 **Интерфејс налик ChatGPT-у**: Професионалан, познат интерфејс
- 👥 **Подршка за више корисника**: Кориснички налози и историја разговора
- 📁 **Обрада датотека**: Отпремање и анализа докумената
- 🔄 **Промена модела**: Једноставно пребацивање између различитих модела
- 🐳 **Постављање помоћу Docker-а**: Продукционо окружење засновано на контејнерима

**Брзо подешавање:**
```cmd
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## Референца конфигурације

### Променљиве окружења

| Променљива | Опис | Подразумевано | Пример |
|----------|-------------|---------|----------|
| `MODEL` | Псеудоним модела који треба користити | `phi-4-mini` | `qwen2.5-7b` |
| `BASE_URL` | Крајња тачка Foundry Local-а | Аутоматски откривено | `http://localhost:<port>` |
| `API_KEY` | API кључ (опционо за локалну употребу) | `""` | `your-api-key` |

## Решавање проблема

### Уобичајени проблеми

**Chainlit апликација:**

1. **Услуга није доступна:**
   ```cmd
   # Check Foundry Local status
   foundry server status
   foundry status
   
   # Validate API endpoint; replace <port> with the value from `foundry server status`.
   curl http://localhost:<port>/v1/models
   ```

2. **Сукоби портова:**
   ```cmd
   # Check what's using port 8080
   netstat -ano | findstr :8080
   
   # Use different port if needed
   chainlit run samples\04\app.py -w --port 3000
   ```

3. **Проблеми са Python окружењем:**
   ```cmd
   # Verify correct interpreter in VS Code
   # Ctrl+Shift+P → Python: Select Interpreter
   # Choose: Module08/.venv/Scripts/python.exe
   
   # Reinstall dependencies
   pip install -r requirements.txt
   ```

**WebGPU демонстрација:**

1. **WebGPU није подржан:**
   - Ажурирајте на Chrome/Edge 113+
   - Омогућите WebGPU: `chrome://flags/#enable-unsafe-webgpu`
   - Проверите статус GPU-а: `chrome://gpu`
   - Демонстрација ће аутоматски прећи на CPU

2. **Грешке при учитавању модела:**
   - Проверите интернет везу за преузимање модела
   - Проверите да ли у конзоли прегледача има CORS грешака
   - Проверите да ли приступате преко HTTP-а (не преко file:////)

**Open WebUI:**

1. **Веза је одбијена:**
   ```cmd
   # Check Docker is running
   docker --version
   
   # Check container status
   docker ps | findstr open-webui
   
   # View container logs
   docker logs open-webui
   ```

2. **Модели се не приказују:**
   ```cmd
   # Verify Foundry Local endpoint
   curl http://localhost:<port>/v1/models
   
   # Restart Open WebUI
   docker restart open-webui
   ```

### Контролна листа за проверу

```cmd
# ✅ 1. Foundry Local Setup
foundry --version                    # Should show version
foundry server status               # Should show "running"
foundry model list                   # Should show loaded models
curl http://localhost:<port>/v1/models  # Should return JSON

# ✅ 2. Python Environment  
python --version                     # Should be 3.10+
pip list | findstr chainlit         # Should show chainlit package
pip list | findstr openai           # Should show openai package

# ✅ 3. Application Testing
chainlit run samples\04\app.py -w --port 8080  # Should open browser
# Test WebGPU demo at localhost:5173
# Test Open WebUI at localhost:3000
```

## Напредна употреба

### Оптимизација перформанси

**Chainlit:**
- Користите стриминг за бољи доживљај брзине
- Примените обједињавање веза за већи број истовремених корисника
- Кеширајте одговоре модела за поновљене упите
- Пратите употребу меморије код дугих историја разговора

**WebGPU:**
- Користите WebGPU за максималну приватност и брзину
- Примените квантизацију модела за мање моделе
- Користите Web Workers за позадинску обраду
- Кеширајте компајлиране моделе у складишту прегледача

**Open WebUI:**
- Користите трајне волумене за историју разговора
- Подесите ограничења ресурса за Docker контејнер
- Примените стратегије прављења резервних копија корисничких података
- Подесите обрнути прокси за завршетак SSL-а

### Обрасци интеграције

**Хибридно локално/облак:**
```python
# Route based on complexity and privacy requirements
async def intelligent_routing(prompt: str, metadata: dict):
    if metadata.get("contains_pii"):
        return await foundry_local_completion(prompt)  # Privacy-sensitive
    elif len(prompt.split()) > 200:
        return await azure_openai_completion(prompt)   # Complex reasoning
    else:
        return await foundry_local_completion(prompt)  # Default local
```

**Вишемодални цевовод:**
```python
# Combine different AI capabilities
async def analyze_document(file_path: str):
    # 1. OCR with WebGPU (browser-based)
    text = await webgpu_ocr(file_path)
    
    # 2. Analysis with Foundry Local (private)
    summary = await foundry_local_analyze(text)
    
    # 3. Enhancement with cloud (if needed)
    if summary.confidence < 0.8:
        summary = await azure_openai_enhance(summary)
    
    return summary
```

## Продукционо постављање

### Безбедносна разматрања

- **API кључеви**: Користите променљиве окружења, никада их не уписујте директно у код
- **Мрежа**: Користите HTTPS у продукцији; размислите о VPN-у за тимски приступ
- **Контрола приступа**: Примените аутентификацију за Open WebUI
- **Приватност података**: Проверите који подаци остају локално, а који се шаљу у облак
- **Ажурирања**: Одржавајте Foundry Local и контејнере ажурним

### Надгледање и одржавање

- **Провере исправности**: Примените надгледање крајњих тачака
- **Евидентирање**: Централизујте евиденције из свих компоненти
- **Метрике**: Пратите времена одговора, стопе грешака и употребу ресурса
- **Резервна копија**: Редовно правите резервне копије података о разговорима и конфигурација

## Референце и ресурси

### Документација
- [Chainlit документација](https://docs.chainlit.io/) - Потпуни водич за оквир
- [Foundry Local документација](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) - Званична Microsoft документација
- [ONNX Runtime Web](https://onnxruntime.ai/docs/get-started/with-javascript/web.html) - Интеграција са WebGPU-ом
- [Open WebUI документација](https://docs.openwebui.com/) - Напредна конфигурација

### Датотеке примера
- [`app.py`](../../../../../Module08/samples/04/app.py) - Продукциона Chainlit апликација
- [`chainlit_app.ipynb`](./chainlit_app.ipynb) - Образовна бележница
- [`webgpu-demo/`](../../../../../Module08/samples/04/webgpu-demo) - Закључивање помоћу ВИ у прегледачу
- [`open-webui-guide.md`](./open-webui-guide.md) - Потпуно подешавање Open WebUI-ја

### Повезани примери
- [Документација за сесију 4](../../04.CuttingEdgeModels.md) - Потпуни водич за сесију
- [Foundry Local примери](https://github.com/microsoft/foundry-local/tree/main/samples) - Званични примери

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->