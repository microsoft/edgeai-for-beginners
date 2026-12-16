# Пример 04: Производствени чат приложения с Chainlit

Изчерпателен пример, който представя няколко подхода за създаване на готови за производствена среда чат приложения с помощта на Microsoft Foundry Local, с модерни уеб интерфейси, поточно предаване на отговори и най-съвременни браузърни технологии.

## Какво включва

- **🚀 Чат приложение с Chainlit** (`app.py`): Готово за производствена среда чат приложение с поточно предаване
- **🌐 Демонстрация на WebGPU** (`webgpu-demo/`): Базиран на браузър AI извод с хардуерно ускорение
- **🎨 Интеграция с Open WebUI** (`open-webui-guide.md`): Професионален интерфейс, подобен на ChatGPT
- **📚 Образователен бележник** (`chainlit_app.ipynb`): Интерактивни учебни материали

## Бърз старт

### 1. Чат приложение с Chainlit

```cmd
# Navigate to Module08 directory
cd Module08

# Start your model
foundry run phi-4-mini

# Run Chainlit app (using port 8080 to avoid conflicts)
chainlit run samples\04\app.py -w --port 8080
```

Отваря се на: `http://localhost:8080`

### 2. Браузърна демонстрация на WebGPU

```cmd
# Navigate to WebGPU demo
cd Module08\samples\04\webgpu-demo

# Serve the demo
python -m http.server 5173
```

Отваря се на: `http://localhost:5173`

### 3. Настройка на Open WebUI

```cmd
# Run Open WebUI with Docker
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

Отваря се на: `http://localhost:3000`

## Архитектурни шаблони

### Матрица за избор между локална и облачна среда

| Сценарий | Препоръка | Причина |
|----------|----------------|--------|
| **Чувствителни към поверителността данни** | 🏠 Локално (Foundry) | Данните никога не напускат устройството |
| **Сложни разсъждения** | ☁️ Облак (Azure OpenAI) | Достъп до по-големи модели |
| **Чат в реално време** | 🏠 Локално (Foundry) | По-малко забавяне, по-бързи отговори |
| **Анализ на документи** | 🔄 Хибридно | Локално извличане, облачен анализ |
| **Генериране на код** | 🏠 Локално (Foundry) | Поверителност + специализирани модели |
| **Изследователски задачи** | ☁️ Облак (Azure OpenAI) | Необходима е обширна база от знания |

### Сравнение на технологиите

| Технология | Случай на употреба | Предимства | Недостатъци |
|------------|----------|------|------|
| **Chainlit** | Разработчици на Python, бързо прототипиране | Лесна настройка, поддръжка на поточно предаване | Само Python |
| **WebGPU** | Максимална поверителност, сценарии без връзка с интернет | Работи директно в браузъра, не е необходим сървър | Ограничен размер на модела |
| **Open WebUI** | Внедряване в производствена среда, екипи | Професионален интерфейс, управление на потребители | Изисква Docker |

## Предварителни изисквания

- **Foundry Local**: Инсталиран и работещ ([Изтегляне](https://aka.ms/foundry-local-installer))
- **Python**: От 3.11 до 3.13 с виртуална среда
- **Chainlit**: 2.12.0, инсталиран от `Module08/requirements.txt`
- **Модел**: Съвместим локален модел, например `qwen3-0.6b`
- **Браузър**: Chrome/Edge с поддръжка на WebGPU за демонстрациите
- **Docker**: За Open WebUI (незадължително)

## Инсталиране и настройка

### 1. Настройка на средата на Python

```cmd
# Navigate to Module08 directory
cd Module08

# Create and activate virtual environment
py -m venv .venv
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Настройка на Foundry Local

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

## Примерни приложения

### Чат приложение с Chainlit

**Възможности:**
- 🚀 **Поточно предаване в реално време**: Токените се показват по време на генерирането им
- 🛡️ **Надеждна обработка на грешки**: Плавно възстановяване и продължаване на работата
- 🎨 **Модерен потребителски интерфейс**: Професионален чат интерфейс още от самото начало
- 🔧 **Гъвкава конфигурация**: Променливи на средата и автоматично откриване
- 📱 **Адаптивен дизайн**: Работи на настолни и мобилни устройства

**Бърз старт:**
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

### Браузърна демонстрация на WebGPU

**Възможности:**
- 🌐 **AI, работещ директно в браузъра**: Не е необходим сървър; работи изцяло в браузъра
- ⚡ **Ускорение с WebGPU**: Хардуерно ускорение, когато е налично
- 🔒 **Максимална поверителност**: Данните никога не напускат устройството ви
- 🎯 **Без инсталиране**: Работи във всеки съвместим браузър
- 🔄 **Плавен резервен вариант**: При липса на WebGPU преминава към CPU

**Стартиране:**
```cmd
cd samples\04\webgpu-demo
python -m http.server 5173
# Open http://localhost:5173
```

### Интеграция с Open WebUI

**Възможности:**
- 🎨 **Интерфейс, подобен на ChatGPT**: Професионален, познат интерфейс
- 👥 **Поддръжка на множество потребители**: Потребителски акаунти и история на разговорите
- 📁 **Обработка на файлове**: Качване и анализ на документи
- 🔄 **Превключване между модели**: Лесно превключване между различни модели
- 🐳 **Внедряване с Docker**: Контейнеризирана настройка, готова за производствена среда

**Бърза настройка:**
```cmd
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## Справочник за конфигурацията

### Променливи на средата

| Променлива | Описание | Стойност по подразбиране | Пример |
|----------|-------------|---------|----------|
| `MODEL` | Псевдоним на модела за използване | `phi-4-mini` | `qwen2.5-7b` |
| `BASE_URL` | Крайна точка на Foundry Local | Открива се автоматично | `http://localhost:<port>` |
| `API_KEY` | API ключ (незадължителен за локална употреба) | `""` | `your-api-key` |

## Отстраняване на неизправности

### Често срещани проблеми

**Приложение Chainlit:**

1. **Услугата не е налична:**
   ```cmd
   # Check Foundry Local status
   foundry server status
   foundry status
   
   # Validate API endpoint; replace <port> with the value from `foundry server status`.
   curl http://localhost:<port>/v1/models
   ```

2. **Конфликти на портове:**
   ```cmd
   # Check what's using port 8080
   netstat -ano | findstr :8080
   
   # Use different port if needed
   chainlit run samples\04\app.py -w --port 3000
   ```

3. **Проблеми със средата на Python:**
   ```cmd
   # Verify correct interpreter in VS Code
   # Ctrl+Shift+P → Python: Select Interpreter
   # Choose: Module08/.venv/Scripts/python.exe
   
   # Reinstall dependencies
   pip install -r requirements.txt
   ```

**Демонстрация на WebGPU:**

1. **WebGPU не се поддържа:**
   - Актуализирайте до Chrome/Edge 113+
   - Активирайте WebGPU: `chrome://flags/#enable-unsafe-webgpu`
   - Проверете състоянието на GPU: `chrome://gpu`
   - Демонстрацията автоматично ще премине към CPU

2. **Грешки при зареждане на модела:**
   - Уверете се, че има интернет връзка за изтегляне на модела
   - Проверете конзолата на браузъра за грешки CORS
   - Уверете се, че се осъществява достъп чрез HTTP (а не чрез file://)

**Open WebUI:**

1. **Връзката е отказана:**
   ```cmd
   # Check Docker is running
   docker --version
   
   # Check container status
   docker ps | findstr open-webui
   
   # View container logs
   docker logs open-webui
   ```

2. **Моделите не се показват:**
   ```cmd
   # Verify Foundry Local endpoint
   curl http://localhost:<port>/v1/models
   
   # Restart Open WebUI
   docker restart open-webui
   ```

### Контролен списък за проверка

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

## Разширена употреба

### Оптимизиране на производителността

**Chainlit:**
- Използвайте поточно предаване за по-добра възприемана производителност
- Внедрете обединяване на връзки при висока едновременна натовареност
- Кеширайте отговорите на модела при повтарящи се заявки
- Следете използването на паметта при дълги истории на разговорите

**WebGPU:**
- Използвайте WebGPU за максимална поверителност и скорост
- Внедрете квантизация на модела за по-малки модели
- Използвайте Web Workers за обработка във фонов режим
- Кеширайте компилираните модели в хранилището на браузъра

**Open WebUI:**
- Използвайте постоянни томове за историята на разговорите
- Конфигурирайте ограниченията на ресурсите за контейнера Docker
- Внедрете стратегии за архивиране на потребителските данни
- Настройте обратен прокси за прекратяване на SSL

### Шаблони за интеграция

**Хибриден локален/облак:**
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

**Мултимодален конвейер:**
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

## Внедряване в производствена среда

### Съображения за сигурността

- **API ключове**: Използвайте променливи на средата, никога не задавайте стойности директно в кода
- **Мрежа**: Използвайте HTTPS в производствена среда и обмислете VPN за достъп на екипа
- **Контрол на достъпа**: Внедрете удостоверяване за Open WebUI
- **Поверителност на данните**: Проверявайте кои данни остават локално и кои се изпращат в облака
- **Актуализации**: Поддържайте Foundry Local и контейнерите актуализирани

### Наблюдение и поддръжка

- **Проверки на изправността**: Внедрете наблюдение на крайните точки
- **Регистриране**: Централизирайте регистрационните файлове от всички компоненти
- **Показатели**: Следете времето за отговор, честотата на грешките и използването на ресурси
- **Архивиране**: Редовно архивирайте данните за разговорите и конфигурациите

## Справки и ресурси

### Документация
- [Документация на Chainlit](https://docs.chainlit.io/) - Пълно ръководство за рамката
- [Документация на Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) - Официална документация на Microsoft
- [ONNX Runtime Web](https://onnxruntime.ai/docs/get-started/with-javascript/web.html) - Интеграция с WebGPU
- [Документация на Open WebUI](https://docs.openwebui.com/) - Разширена конфигурация

### Примерни файлове
- [`app.py`](../../../../../Module08/samples/04/app.py) - Производствено приложение с Chainlit
- [`chainlit_app.ipynb`](./chainlit_app.ipynb) - Образователен бележник
- [`webgpu-demo/`](../../../../../Module08/samples/04/webgpu-demo) - Базиран на браузър AI извод
- [`open-webui-guide.md`](./open-webui-guide.md) - Пълна настройка на Open WebUI

### Свързани примери
- [Документация за сесия 4](../../04.CuttingEdgeModels.md) - Пълно ръководство за сесията
- [Примери за Foundry Local](https://github.com/microsoft/foundry-local/tree/main/samples) - Официални примери

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->