# Пример 04: производственные чат-приложения с Chainlit

Подробный пример, демонстрирующий различные подходы к созданию готовых к эксплуатации чат-приложений с помощью Microsoft Foundry Local, включая современные веб-интерфейсы, потоковую передачу ответов и передовые браузерные технологии.

## Что включено

- **🚀 Чат-приложение Chainlit** (`app.py`): готовое к эксплуатации чат-приложение с потоковой передачей данных
- **🌐 Демонстрация WebGPU** (`webgpu-demo/`): браузерный вывод ИИ с аппаратным ускорением
- **🎨 Интеграция с Open WebUI** (`open-webui-guide.md`): профессиональный интерфейс, похожий на ChatGPT
- **📚 Учебный блокнот** (`chainlit_app.ipynb`): интерактивные учебные материалы

## Быстрый старт

### 1. Чат-приложение Chainlit

```cmd
# Navigate to Module08 directory
cd Module08

# Start your model
foundry run phi-4-mini

# Run Chainlit app (using port 8080 to avoid conflicts)
chainlit run samples\04\app.py -w --port 8080
```

Откроется по адресу: `http://localhost:8080`

### 2. Браузерная демонстрация WebGPU

```cmd
# Navigate to WebGPU demo
cd Module08\samples\04\webgpu-demo

# Serve the demo
python -m http.server 5173
```

Откроется по адресу: `http://localhost:5173`

### 3. Настройка Open WebUI

```cmd
# Run Open WebUI with Docker
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

Откроется по адресу: `http://localhost:3000`

## Архитектурные шаблоны

### Матрица выбора: локально или в облаке

| Сценарий | Рекомендация | Причина |
|----------|----------------|--------|
| **Конфиденциальные данные** | 🏠 Локально (Foundry) | Данные никогда не покидают устройство |
| **Сложные рассуждения** | ☁️ Облако (Azure OpenAI) | Доступ к более крупным моделям |
| **Чат в реальном времени** | 🏠 Локально (Foundry) | Меньшая задержка, более быстрые ответы |
| **Анализ документов** | 🔄 Гибридный режим | Локально для извлечения данных, в облаке для анализа |
| **Генерация кода** | 🏠 Локально (Foundry) | Конфиденциальность и специализированные модели |
| **Исследовательские задачи** | ☁️ Облако (Azure OpenAI) | Требуется обширная база знаний |

### Сравнение технологий

| Технология | Сценарий использования | Преимущества | Недостатки |
|------------|----------|------|------|
| **Chainlit** | Разработчики на Python, быстрое прототипирование | Простая настройка, поддержка потоковой передачи | Только Python |
| **WebGPU** | Максимальная конфиденциальность, работа без подключения к сети | Работает в браузере, сервер не требуется | Ограниченный размер модели |
| **Open WebUI** | Развертывание в производственной среде, команды | Профессиональный интерфейс, управление пользователями | Требуется Docker |

## Предварительные требования

- **Foundry Local**: Установлен и запущен ([Скачать](https://aka.ms/foundry-local-installer))
- **Python**: Версии с 3.11 по 3.13 в виртуальном окружении
- **Chainlit**: Версия 2.12.0, устанавливается из `Module08/requirements.txt`
- **Модель**: Совместимая локальная модель, например `qwen3-0.6b`
- **Браузер**: Chrome/Edge с поддержкой WebGPU для демонстраций
- **Docker**: Для Open WebUI (необязательно)

## Установка и настройка

### 1. Настройка среды Python

```cmd
# Navigate to Module08 directory
cd Module08

# Create and activate virtual environment
py -m venv .venv
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Настройка Foundry Local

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

## Примеры приложений

### Чат-приложение Chainlit

**Возможности:**
- 🚀 **Потоковая передача в реальном времени**: Токены отображаются по мере генерации
- 🛡️ **Надёжная обработка ошибок**: Корректная деградация функциональности и восстановление
- 🎨 **Современный интерфейс**: Профессиональный интерфейс чата из коробки
- 🔧 **Гибкая настройка**: Переменные среды и автоматическое обнаружение
- 📱 **Адаптивный дизайн**: Работает на настольных и мобильных устройствах

**Быстрый старт:**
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

### Браузерная демонстрация WebGPU

**Возможности:**
- 🌐 **ИИ работает в браузере**: Сервер не требуется, полностью работает в браузере
- ⚡ **Ускорение WebGPU**: Аппаратное ускорение, если оно доступно
- 🔒 **Максимальная конфиденциальность**: Данные никогда не покидают ваше устройство
- 🎯 **Не требует установки**: Работает в любом совместимом браузере
- 🔄 **Корректный переход на альтернативный режим**: При недоступности WebGPU используется ЦП

**Запуск:**
```cmd
cd samples\04\webgpu-demo
python -m http.server 5173
# Open http://localhost:5173
```

### Интеграция с Open WebUI

**Возможности:**
- 🎨 **Интерфейс, похожий на ChatGPT**: Профессиональный и привычный интерфейс
- 👥 **Поддержка нескольких пользователей**: Учётные записи пользователей и история бесед
- 📁 **Обработка файлов**: Загрузка и анализ документов
- 🔄 **Переключение моделей**: Простое переключение между разными моделями
- 🐳 **Развертывание с Docker**: Готовая к эксплуатации контейнеризированная настройка

**Быстрая настройка:**
```cmd
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## Справочник по настройке

### Переменные среды

| Переменная | Описание | Значение по умолчанию | Пример |
|----------|-------------|---------|----------|
| `MODEL` | Псевдоним используемой модели | `phi-4-mini` | `qwen2.5-7b` |
| `BASE_URL` | Конечная точка Foundry Local | Обнаруживается автоматически | `http://localhost:<port>` |
| `API_KEY` | Ключ API (необязательно для локального режима) | `""` | `your-api-key` |

## Устранение неполадок

### Распространённые проблемы

**Приложение Chainlit:**

1. **Служба недоступна:**
   ```cmd
   # Check Foundry Local status
   foundry server status
   foundry status
   
   # Validate API endpoint; replace <port> with the value from `foundry server status`.
   curl http://localhost:<port>/v1/models
   ```

2. **Конфликты портов:**
   ```cmd
   # Check what's using port 8080
   netstat -ano | findstr :8080
   
   # Use different port if needed
   chainlit run samples\04\app.py -w --port 3000
   ```

3. **Проблемы со средой Python:**
   ```cmd
   # Verify correct interpreter in VS Code
   # Ctrl+Shift+P → Python: Select Interpreter
   # Choose: Module08/.venv/Scripts/python.exe
   
   # Reinstall dependencies
   pip install -r requirements.txt
   ```

**Демонстрация WebGPU:**

1. **WebGPU не поддерживается:**
   - Обновите Chrome/Edge версии 113 и выше
   - Включите WebGPU: `chrome://flags/#enable-unsafe-webgpu`
   - Проверьте состояние графического процессора: `chrome://gpu`
   - Демонстрация автоматически перейдёт на использование ЦП

2. **Ошибки загрузки модели:**
   - Убедитесь, что подключение к интернету доступно для загрузки модели
   - Проверьте консоль браузера на наличие ошибок CORS
   - Убедитесь, что приложение предоставляется по HTTP (а не через file:////)

**Open WebUI:**

1. **Отказано в подключении:**
   ```cmd
   # Check Docker is running
   docker --version
   
   # Check container status
   docker ps | findstr open-webui
   
   # View container logs
   docker logs open-webui
   ```

2. **Модели не отображаются:**
   ```cmd
   # Verify Foundry Local endpoint
   curl http://localhost:<port>/v1/models
   
   # Restart Open WebUI
   docker restart open-webui
   ```

### Контрольный список проверки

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

## Расширенное использование

### Оптимизация производительности

**Chainlit:**
- Используйте потоковую передачу, чтобы повысить воспринимаемую скорость работы
- Реализуйте пул подключений для высокой параллельной нагрузки
- Кэшируйте ответы модели для повторяющихся запросов
- Следите за использованием памяти при большом объёме истории бесед

**WebGPU:**
- Используйте WebGPU для максимальной конфиденциальности и скорости
- Применяйте квантование модели, чтобы уменьшить её размер
- Используйте Web Workers для фоновой обработки
- Кэшируйте скомпилированные модели в хранилище браузера

**Open WebUI:**
- Используйте постоянные тома для хранения истории бесед
- Настройте ограничения ресурсов для контейнера Docker
- Реализуйте стратегии резервного копирования данных пользователей
- Настройте обратный прокси для завершения SSL-соединения

### Шаблоны интеграции

**Гибридный локальный режим/Облако:**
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

**Мультимодальный конвейер:**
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

## Развертывание в производственной среде

### Вопросы безопасности

- **Ключи API**: Используйте переменные среды, никогда не прописывайте значения напрямую в коде
- **Сеть**: Используйте HTTPS в производственной среде; для доступа команды рассмотрите VPN
- **Контроль доступа**: Реализуйте аутентификацию для Open WebUI
- **Конфиденциальность данных**: Проверяйте, какие данные остаются локально, а какие передаются в облако
- **Обновления**: Своевременно обновляйте Foundry Local и контейнеры

### Мониторинг и обслуживание

- **Проверки работоспособности**: Реализуйте мониторинг конечных точек
- **Ведение журналов**: Централизуйте журналы всех компонентов
- **Метрики**: Отслеживайте время ответа, частоту ошибок и использование ресурсов
- **Резервное копирование**: Регулярно создавайте резервные копии данных бесед и конфигураций

## Ссылки и ресурсы

### Документация
- [Документация Chainlit](https://docs.chainlit.io/) — полное руководство по платформе
- [Документация Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) — официальная документация Microsoft
- [ONNX Runtime Web](https://onnxruntime.ai/docs/get-started/with-javascript/web.html) — интеграция с WebGPU
- [Документация Open WebUI](https://docs.openwebui.com/) — расширенная настройка

### Файлы примеров
- [`app.py`](../../../../../Module08/samples/04/app.py) — производственное приложение Chainlit
- [`chainlit_app.ipynb`](./chainlit_app.ipynb) — учебный блокнот
- [`webgpu-demo/`](../../../../../Module08/samples/04/webgpu-demo) — браузерный вывод ИИ
- [`open-webui-guide.md`](./open-webui-guide.md) — полная настройка Open WebUI

### Связанные примеры
- [Документация занятия 4](../../04.CuttingEdgeModels.md) — полное руководство по занятию
- [Примеры Foundry Local](https://github.com/microsoft/foundry-local/tree/main/samples) — официальные примеры

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->