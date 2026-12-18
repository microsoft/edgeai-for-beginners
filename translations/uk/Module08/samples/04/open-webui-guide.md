# Посібник з інтеграції Open WebUI та Foundry Local

У цьому посібнику показано, як підключити Open WebUI до Microsoft Foundry Local, щоб отримати професійний інтерфейс, подібний до ChatGPT, на базі локальних моделей ШІ.

## Огляд

Open WebUI — це сучасний зручний інтерфейс чату, який можна підключити до будь-якого API, сумісного з OpenAI. Підключивши його до Foundry Local, ви отримаєте:

- **Професійний інтерфейс**: Інтерфейс, подібний до ChatGPT, із сучасним дизайном
- **Конфіденційність на локальному пристрої**: Уся обробка відбувається на вашому пристрої
- **Перемикання моделей**: Легке перемикання між різними локальними моделями
- **Історія розмов**: Збереження історії чату та контексту
- **Завантаження файлів**: Можливості аналізу документів і обробки файлів
- **Власні персонажі**: Системні підказки та налаштування ролей

## Попередні вимоги

### Необхідне програмне забезпечення

```cmd
# Verify Foundry Local installation
foundry --version

# Verify Docker installation
docker --version

# Start Foundry Local service
foundry server start
```

### Завантаження моделі

```cmd
# List available models
foundry model ls

# Load your preferred model
foundry run qwen3-0.6b

# Verify model is running
foundry model ls
```

## Швидке налаштування (Рекомендовано)

### Крок 1: Запустіть Open WebUI за допомогою Docker

```cmd
# Pull the latest Open WebUI image
docker pull ghcr.io/open-webui/open-webui:main

# Run Open WebUI connected to Foundry Local
docker run -d \
  --name open-webui \
  -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  -v open-webui-data:/app/backend/data \
  ghcr.io/open-webui/open-webui:main
```

**Windows PowerShell:**
```powershell
docker run -d `
  --name open-webui `
  -p 3000:8080 `
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 `
  -e OPENAI_API_KEY=foundry-local-key `
  -v open-webui-data:/app/backend/data `
  ghcr.io/open-webui/open-webui:main
```

### Крок 2: Початкове налаштування

1. **Відкрийте браузер**: Перейдіть за адресою `http://localhost:3000`
2. **Створіть обліковий запис**: Створіть обліковий запис адміністратора (перший користувач стає адміністратором)
3. **Перевірте підключення**: Моделі мають автоматично з’явитися у спадному списку

### Крок 3: Перевірте підключення

1. Виберіть модель зі спадного списку (наприклад, «qwen3-0.6b»)
2. Введіть тестове повідомлення: «Привіт! Можеш представитися?»
3. Ви маєте побачити потокову відповідь від локальної моделі

## Розширене налаштування

### Змінні середовища

| Змінна | Призначення | За замовчуванням | Приклад |
|----------|---------|---------|----------|
| `OPENAI_API_BASE_URL` | Кінцева точка Foundry Local | - | `http://host.docker.internal:<port>/v1` |
| `OPENAI_API_KEY` | Ключ API (потрібен, але локально не використовується) | - | `foundry-local-key` |
| `WEBUI_SECRET_KEY` | Ключ шифрування сеансу | генерується автоматично | `your-secret-key` |
| `ENABLE_SIGNUP` | Дозволити реєстрацію нових користувачів | `True` | `False` |

### Налаштування вручну (Альтернативний спосіб)

Якщо змінні середовища не працюють, налаштуйте вручну:

1. **Відкрийте налаштування**: Натисніть «Налаштування» (значок шестерні)
2. **Перейдіть до розділу «Підключення»**: Налаштування → Підключення → OpenAI
3. **Укажіть дані API**:
   - Базова URL-адреса API: `http://host.docker.internal:<port>/v1`
   - Ключ API: `foundry-local-key` (підійде будь-яке значення)
4. **Збережіть і перевірте**: Натисніть «Зберегти», а потім перевірте роботу моделі

### Постійне зберігання даних

Щоб зберігати розмови й налаштування:

```cmd
# Windows - Create data directory
mkdir %USERPROFILE%\openwebui-data

# Run with persistent storage
docker run -d \
  --name open-webui \
  -p 3000:8080 \
  -v "%USERPROFILE%\openwebui-data:/app/backend/data" \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## Усунення несправностей

### Проблеми з підключенням

**Проблема**: "З’єднання відхилено" або моделі не завантажуються

**Рішення**:
```cmd
# 1. Verify Foundry Local is running
foundry server status
foundry model ls

# 2. Test API endpoint directly
curl http://localhost:<port>/v1/models

# 3. Check Docker container logs
docker logs open-webui

# 4. Restart Open WebUI container
docker restart open-webui
```

### Модель не відображається

**Проблема**: У спадному списку Open WebUI не відображаються моделі

**Кроки діагностики**:
```cmd
# Check if model is loaded in Foundry Local
foundry model ls

# Test API response
curl -X GET http://localhost:<port>/v1/models \
  -H "Content-Type: application/json"

# Use the endpoint and port shown by `foundry server status`.
```

**Виправлення**: Переконайтеся, що модель належним чином завантажена:
```cmd
# Restart the local server and load the model again
foundry server stop
foundry server start
foundry run qwen3-0.6b

# Wait for model to fully load, then refresh Open WebUI
```

### Проблеми з мережею Docker

**Проблема**: `host.docker.internal` не вдається визначити адресу

**Рішення для Windows**:
```cmd
# Use localhost alternative (may need admin privileges)
docker run -d \
  --name open-webui \
  -p 3000:8080 \
  --add-host=host.docker.internal:host-gateway \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

**Альтернативний спосіб**: Дізнайтеся IP-адресу свого комп’ютера:
```cmd
ipconfig | findstr IPv4
# Use your actual IP instead of host.docker.internal
# Example: http://<host>:<port>/v1; use the endpoint shown by `foundry server status`.
```

### Проблеми з продуктивністю

**Повільні відповіді**:
1. Переконайтеся, що модель використовує прискорення GPU: `foundry model ls`
2. Перевірте, чи достатньо системних ресурсів (оперативної пам’яті/пам’яті GPU)
3. Для тестування можна скористатися меншою моделлю

**Проблеми з пам’яттю**:
```cmd
# Check Docker container memory usage
docker stats open-webui

# Restart Docker if needed
docker restart open-webui
```

## Посібник із використання

### Основи спілкування в чаті

1. **Виберіть модель**: Виберіть її зі спадного списку (відображаються моделі Foundry Local)
2. **Введіть повідомлення**: Скористайтеся полем введення тексту внизу
3. **Надішліть**: Натисніть Enter або кнопку «Надіслати»
4. **Перегляньте відповідь**: Переглядайте потокову відповідь у реальному часі

### Розширені функції

**Завантаження файлів**:
1. Натисніть значок скріпки
2. Завантажте документ (PDF, TXT тощо)
3. Ставте запитання про вміст
4. Модель проаналізує документ і надасть відповідь на його основі

**Власні системні підказки**:
1. Налаштування → Персоналізація
2. Задайте власну системну підказку
3. Створює послідовну особистість ШІ/поведінку

**Керування розмовами**:
- **Новий чат**: Натисніть «+», щоб почати нову розмову
- **Історія чатів**: Переглядайте попередні розмови на бічній панелі
- **Експорт**: Завантажте історію чату як текст/JSON

**Порівняння моделей**:
1. Відкрийте кілька вкладок браузера з тим самим Open WebUI
2. Виберіть різні моделі в кожній вкладці
3. Порівняйте відповіді на однакові підказки

### Сценарії інтеграції

**Робочий процес розробки**:
```cmd
# Terminal 1: Start Foundry Local with development model
foundry run qwen3-0.6b

# Terminal 2: Start Open WebUI for testing
docker run --rm -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=dev-key \
  ghcr.io/open-webui/open-webui:main

# Terminal 3: Test API directly for debugging
curl -X POST http://localhost:<port>/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model":"qwen3-0.6b","messages":[{"role":"user","content":"test"}]}'
```

## Розгортання у виробничому середовищі

### Безпечне налаштування

```cmd
# Generate secure secret key
openssl rand -base64 32

# Production deployment with security
docker run -d \
  --name open-webui-prod \
  -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-prod \
  -e WEBUI_SECRET_KEY=your-secure-key-here \
  -e ENABLE_SIGNUP=False \
  -v /path/to/secure/storage:/app/backend/data \
  --restart unless-stopped \
  ghcr.io/open-webui/open-webui:main
```

### Налаштування для кількох користувачів

```cmd
# Allow controlled user registration
docker run -d \
  --name open-webui-team \
  -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-team \
  -e ENABLE_SIGNUP=True \
  -e WEBUI_SECRET_KEY=team-secret-key \
  -v team-data:/app/backend/data \
  ghcr.io/open-webui/open-webui:main
```

### Моніторинг і ведення журналів

```cmd
# View real-time logs
docker logs -f open-webui

# Monitor container resources
docker stats open-webui

# Check container health
docker inspect open-webui | grep -i health
```

## Очищення

```cmd
# Stop Open WebUI
docker stop open-webui

# Remove container
docker rm open-webui

# Remove data volume (WARNING: deletes all chats)
docker volume rm open-webui-data

# Remove image
docker rmi ghcr.io/open-webui/open-webui:main
```

## Наступні кроки

### Ідеї для вдосконалення

1. **Власні моделі**: Додайте власні моделі, донавчені у Foundry Local
2. **Інтеграція API**: Підключайте зовнішні API за допомогою функцій Open WebUI
3. **Обробка документів**: Налаштуйте розширені конвеєри RAG
4. **Мультимодальність**: Налаштуйте моделі комп’ютерного зору для аналізу зображень

### Міркування щодо масштабування

- **Балансування навантаження**: Кілька екземплярів Foundry Local за зворотним проксі-сервером
- **Маршрутизація моделей**: Різні моделі для різних сценаріїв використання
- **Керування ресурсами**: Оптимізація пам’яті GPU для одночасної роботи кількох користувачів
- **Стратегія резервного копіювання**: Регулярне резервне копіювання даних розмов і конфігурацій

## Довідкові матеріали

- [Документація Open WebUI](https://docs.openwebui.com/)
- [Репозиторій Open WebUI на GitHub](https://github.com/open-webui/open-webui)
- [Документація Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [Посібник зі встановлення Docker](https://docs.docker.com/get-docker/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->