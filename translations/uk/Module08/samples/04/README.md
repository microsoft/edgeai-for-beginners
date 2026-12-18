# Приклад 04: виробничі чат-застосунки з Chainlit

Вичерпний приклад, що демонструє різні підходи до створення готових до виробничого використання чат-застосунків за допомогою Microsoft Foundry Local, із сучасними вебінтерфейсами, потоковими відповідями та передовими браузерними технологіями.

## Що входить до прикладу

- **🚀 Чат-застосунок Chainlit** (`app.py`): готовий до виробничого використання чат-застосунок із потоковою передачею даних
- **🌐 Демонстрація WebGPU** (`webgpu-demo/`): браузерний висновок ШІ з апаратним прискоренням
- **🎨 Інтеграція з Open WebUI** (`open-webui-guide.md`): професійний інтерфейс, схожий на ChatGPT
- **📚 Навчальний блокнот** (`chainlit_app.ipynb`): інтерактивні навчальні матеріали

## Швидкий початок

### 1. Чат-застосунок Chainlit

```cmd
# Navigate to Module08 directory
cd Module08

# Start your model
foundry run phi-4-mini

# Run Chainlit app (using port 8080 to avoid conflicts)
chainlit run samples\04\app.py -w --port 8080
```

Відкриється за адресою: `http://localhost:8080`

### 2. Браузерна демонстрація WebGPU

```cmd
# Navigate to WebGPU demo
cd Module08\samples\04\webgpu-demo

# Serve the demo
python -m http.server 5173
```

Відкриється за адресою: `http://localhost:5173`

### 3. Налаштування Open WebUI

```cmd
# Run Open WebUI with Docker
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

Відкриється за адресою: `http://localhost:3000`

## Архітектурні шаблони

### Матриця вибору між локальним і хмарним рішенням

| Сценарій | Рекомендація | Причина |
|----------|----------------|--------|
| **Дані, що потребують конфіденційності** | 🏠 Локально (Foundry) | Дані ніколи не залишають пристрій |
| **Складні міркування** | ☁️ Хмара (Azure OpenAI) | Доступ до більших моделей |
| **Чат у реальному часі** | 🏠 Локально (Foundry) | Менша затримка, швидші відповіді |
| **Аналіз документів** | 🔄 Гібридно | Локально для вилучення даних, хмара для аналізу |
| **Генерація коду** | 🏠 Локально (Foundry) | Конфіденційність і спеціалізовані моделі |
| **Дослідницькі завдання** | ☁️ Хмара (Azure OpenAI) | Потрібна широка база знань |

### Порівняння технологій

| Технологія | Варіант використання | Переваги | Недоліки |
|------------|----------|------|------|
| **Chainlit** | Розробники на Python, швидке створення прототипів | Просте налаштування, підтримка потокової передачі даних | Лише Python |
| **WebGPU** | Максимальна конфіденційність, робота без підключення до мережі | Вбудована підтримка в браузері, сервер не потрібен | Обмежений розмір моделі |
| **Open WebUI** | Розгортання у виробничому середовищі, команди | Професійний інтерфейс, керування користувачами | Потрібен Docker |

## Попередні вимоги

- **Foundry Local**: Установлено та запущено ([Завантажити](https://aka.ms/foundry-local-installer))
- **Python**: Від 3.11 до 3.13 зі створеним віртуальним середовищем
- **Chainlit**: 2.12.0, установіть за допомогою `Module08/requirements.txt`
- **Модель**: Сумісна локальна модель, наприклад `qwen3-0.6b`
- **Браузер**: Chrome/Edge із підтримкою WebGPU для демонстрацій
- **Docker**: Для Open WebUI (необов’язково)

## Установлення та налаштування

### 1. Налаштування середовища Python

```cmd
# Navigate to Module08 directory
cd Module08

# Create and activate virtual environment
py -m venv .venv
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Налаштування Foundry Local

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

## Зразки застосунків

### Чат-застосунок Chainlit

**Можливості:**
- 🚀 **Потокова передача даних у реальному часі**: Токени з’являються в міру генерування
- 🛡️ **Надійна обробка помилок**: Коректна робота в разі збоїв і відновлення
- 🎨 **Сучасний інтерфейс**: Професійний інтерфейс чату з коробки
- 🔧 **Гнучке налаштування**: Змінні середовища та автоматичне виявлення
- 📱 **Адаптивний дизайн**: Працює на комп’ютерах і мобільних пристроях

**Швидкий початок:**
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

### Браузерна демонстрація WebGPU

**Можливості:**
- 🌐 **ШІ, вбудований у браузер**: Сервер не потрібен, усе працює безпосередньо в браузері
- ⚡ **Прискорення WebGPU**: Апаратне прискорення, якщо доступне
- 🔒 **Максимальна конфіденційність**: Дані ніколи не залишають ваш пристрій
- 🎯 **Без установлення**: Працює в будь-якому сумісному браузері
- 🔄 **Коректне резервне перемикання**: Якщо WebGPU недоступний, використовується центральний процесор

**Запуск:**
```cmd
cd samples\04\webgpu-demo
python -m http.server 5173
# Open http://localhost:5173
```

### Інтеграція з Open WebUI

**Можливості:**
- 🎨 **Інтерфейс, схожий на ChatGPT**: Професійний і звичний інтерфейс
- 👥 **Підтримка кількох користувачів**: Облікові записи користувачів та історія розмов
- 📁 **Обробка файлів**: Завантаження й аналіз документів
- 🔄 **Перемикання моделей**: Легке перемикання між різними моделями
- 🐳 **Розгортання Docker**: Готове до виробничого використання контейнеризоване налаштування

**Швидке налаштування:**
```cmd
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## Довідник із налаштування

### Змінні середовища

| Змінна | Опис | За замовчуванням | Приклад |
|----------|-------------|---------|----------|
| `MODEL` | Псевдонім моделі для використання | `phi-4-mini` | `qwen2.5-7b` |
| `BASE_URL` | Кінцева точка Foundry Local | Визначається автоматично | `http://localhost:<port>` |
| `API_KEY` | Ключ API (необов’язковий для локального використання) | `""` | `your-api-key` |

## Усунення несправностей

### Поширені проблеми

**Застосунок Chainlit:**

1. **Служба недоступна:**
   ```cmd
   # Check Foundry Local status
   foundry server status
   foundry status
   
   # Validate API endpoint; replace <port> with the value from `foundry server status`.
   curl http://localhost:<port>/v1/models
   ```

2. **Конфлікти портів:**
   ```cmd
   # Check what's using port 8080
   netstat -ano | findstr :8080
   
   # Use different port if needed
   chainlit run samples\04\app.py -w --port 3000
   ```

3. **Проблеми із середовищем Python:**
   ```cmd
   # Verify correct interpreter in VS Code
   # Ctrl+Shift+P → Python: Select Interpreter
   # Choose: Module08/.venv/Scripts/python.exe
   
   # Reinstall dependencies
   pip install -r requirements.txt
   ```

**Демонстрація WebGPU:**

1. **WebGPU не підтримується:**
   - Оновіть Chrome до останньої версії/Edge 113+
   - Увімкніть WebGPU: `chrome://flags/#enable-unsafe-webgpu`
   - Перевірте стан графічного процесора: `chrome://gpu`
   - Демонстрація автоматично перейде на центральний процесор

2. **Помилки завантаження моделі:**
   - Переконайтеся, що є підключення до Інтернету для завантаження моделі
   - Перевірте консоль браузера на наявність помилок CORS
   - Переконайтеся, що доступ здійснюється через HTTP (а не file://)

**Open WebUI:**

1. **Відмовлено в підключенні:**
   ```cmd
   # Check Docker is running
   docker --version
   
   # Check container status
   docker ps | findstr open-webui
   
   # View container logs
   docker logs open-webui
   ```

2. **Моделі не відображаються:**
   ```cmd
   # Verify Foundry Local endpoint
   curl http://localhost:<port>/v1/models
   
   # Restart Open WebUI
   docker restart open-webui
   ```

### Контрольний список перевірки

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

## Розширене використання

### Оптимізація продуктивності

**Chainlit:**
- Використовуйте потокову передачу для кращого сприйняття швидкодії
- Для високої паралельності реалізуйте пул підключень
- Кешуйте відповіді моделі для повторюваних запитів
- Стежте за використанням пам’яті для довгих історій розмов

**WebGPU:**
- Використовуйте WebGPU для максимальної конфіденційності та швидкодії
- Застосовуйте квантування моделей, щоб використовувати моделі меншого розміру
- Використовуйте Web Workers для фонової обробки
- Кешуйте скомпільовані моделі в сховищі браузера

**Open WebUI:**
- Використовуйте постійні томи для збереження історії розмов
- Налаштуйте обмеження ресурсів для контейнера Docker
- Реалізуйте стратегії резервного копіювання даних користувачів
- Налаштуйте зворотний проксі для завершення SSL-з’єднань

### Шаблони інтеграції

**Гібридна локальна/хмарна схема:**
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

**Мультимодальний конвеєр:**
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

## Розгортання у виробничому середовищі

### Зауваження щодо безпеки

- **Ключі API**: Використовуйте змінні середовища, ніколи не вбудовуйте ключі безпосередньо в код
- **Мережа**: Використовуйте HTTPS у виробничому середовищі; для доступу команди розгляньте VPN
- **Контроль доступу**: Реалізуйте автентифікацію для Open WebUI
- **Конфіденційність даних**: Перевіряйте, які дані залишаються локально, а які передаються в хмару
- **Оновлення**: Підтримуйте Foundry Local і контейнери в актуальному стані

### Моніторинг і технічне обслуговування

- **Перевірки працездатності**: Реалізуйте моніторинг кінцевих точок
- **Журналювання**: Централізуйте журнали всіх компонентів
- **Метрики**: Відстежуйте час відповіді, частоту помилок і використання ресурсів
- **Резервне копіювання**: Регулярно створюйте резервні копії даних розмов і конфігурацій

## Посилання та ресурси

### Документація
- [Документація Chainlit](https://docs.chainlit.io/) - Повний посібник із фреймворку
- [Документація Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) - Офіційна документація Microsoft
- [ONNX Runtime Web](https://onnxruntime.ai/docs/get-started/with-javascript/web.html) - Інтеграція WebGPU
- [Документація Open WebUI](https://docs.openwebui.com/) - Розширене налаштування

### Файли зразків
- [`app.py`](../../../../../Module08/samples/04/app.py) - Виробничий застосунок Chainlit
- [`chainlit_app.ipynb`](./chainlit_app.ipynb) - Навчальний блокнот
- [`webgpu-demo/`](../../../../../Module08/samples/04/webgpu-demo) - Браузерний висновок ШІ
- [`open-webui-guide.md`](./open-webui-guide.md) - Повне налаштування Open WebUI

### Пов’язані зразки
- [Документація до сесії 4](../../04.CuttingEdgeModels.md) - Повний посібник із сесії
- [Зразки Foundry Local](https://github.com/microsoft/foundry-local/tree/main/samples) - Офіційні зразки

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->