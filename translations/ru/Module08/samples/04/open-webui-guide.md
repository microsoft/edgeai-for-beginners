# Руководство по интеграции Open WebUI и Foundry Local

В этом руководстве показано, как подключить Open WebUI к Microsoft Foundry Local и получить профессиональный интерфейс, похожий на ChatGPT, работающий на локальных моделях ИИ.

## Обзор

Open WebUI предоставляет современный и удобный интерфейс чата, который можно подключить к любому API, совместимому с OpenAI. Подключив его к Foundry Local, вы получите:

- **Профессиональный интерфейс**: Интерфейс, похожий на ChatGPT, с современным дизайном
- **Конфиденциальность на локальном устройстве**: Вся обработка выполняется на вашем устройстве
- **Переключение моделей**: Простое переключение между разными локальными моделями
- **История диалогов**: Сохранение истории чатов и контекста
- **Загрузка файлов**: Возможности анализа документов и обработки файлов
- **Персонализированные профили**: Системные запросы и настройка ролей

## Предварительные требования

### Необходимое программное обеспечение

```cmd
# Verify Foundry Local installation
foundry --version

# Verify Docker installation
docker --version

# Start Foundry Local service
foundry server start
```

### Загрузка модели

```cmd
# List available models
foundry model ls

# Load your preferred model
foundry run qwen3-0.6b

# Verify model is running
foundry model ls
```

## Быстрая настройка (Рекомендуемый вариант)

### Шаг 1. Запустите Open WebUI с помощью Docker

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

### Шаг 2. Первоначальная настройка

1. **Откройте браузер**: Перейдите по адресу `http://localhost:3000`
2. **Создайте учетную запись**: Создайте учетную запись администратора (первый пользователь становится администратором)
3. **Проверьте подключение**: Модели должны автоматически появиться в раскрывающемся списке

### Шаг 3. Проверьте подключение

1. Выберите модель из раскрывающегося списка (например, «qwen3-0.6b»)
2. Введите тестовое сообщение: «Привет! Можешь представиться?»
3. Вы должны увидеть потоковый ответ от локальной модели

## Расширенная конфигурация

### Переменные среды

| Переменная | Назначение | Значение по умолчанию | Пример |
|----------|---------|---------|----------|
| `OPENAI_API_BASE_URL` | Конечная точка Foundry Local | - | `http://host.docker.internal:<port>/v1` |
| `OPENAI_API_KEY` | Ключ API (обязателен, но локально не используется) | - | `foundry-local-key` |
| `WEBUI_SECRET_KEY` | Ключ шифрования сеанса | создается автоматически | `your-secret-key` |
| `ENABLE_SIGNUP` | Разрешить регистрацию новых пользователей | `True` | `False` |

### Настройка вручную (Альтернативный способ)

Если переменные среды не работают, настройте параметры вручную:

1. **Откройте настройки**: Нажмите «Настройки» (значок шестеренки)
2. **Перейдите в раздел «Подключения»**: Настройки → Подключения → OpenAI
3. **Укажите параметры API**:
   - Базовый URL API: `http://host.docker.internal:<port>/v1`
   - Ключ API: `foundry-local-key` (подойдет любое значение)
4. **Сохраните и проверьте**: Нажмите «Сохранить», затем проверьте работу с моделью

### Постоянное хранение данных

Чтобы сохранять диалоги и настройки:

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

## Устранение неполадок

### Проблемы с подключением

**Проблема**: "Соединение отклонено» или модели не загружаются

**Решения**:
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

### Модель не отображается

**Проблема**: В Open WebUI в раскрывающемся списке нет моделей

**Шаги по диагностике**:
```cmd
# Check if model is loaded in Foundry Local
foundry model ls

# Test API response
curl -X GET http://localhost:<port>/v1/models \
  -H "Content-Type: application/json"

# Use the endpoint and port shown by `foundry server status`.
```

**Исправление**: Убедитесь, что модель загружена корректно:
```cmd
# Restart the local server and load the model again
foundry server stop
foundry server start
foundry run qwen3-0.6b

# Wait for model to fully load, then refresh Open WebUI
```

### Проблемы с сетью Docker

**Проблема**: `host.docker.internal` не удается разрешить имя

**Решение для Windows**:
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

**Альтернативный вариант**: Найдите IP-адрес своего компьютера:
```cmd
ipconfig | findstr IPv4
# Use your actual IP instead of host.docker.internal
# Example: http://<host>:<port>/v1; use the endpoint shown by `foundry server status`.
```

### Проблемы с производительностью

**Медленные ответы**:
1. Убедитесь, что модель использует ускорение на GPU: `foundry model ls`
2. Проверьте, достаточно ли системных ресурсов (ОЗУ/память GPU)
3. Для тестирования можно использовать модель меньшего размера

**Проблемы с памятью**:
```cmd
# Check Docker container memory usage
docker stats open-webui

# Restart Docker if needed
docker restart open-webui
```

## Руководство по использованию

### Обычный чат

1. **Выберите модель**: Выберите модель из раскрывающегося списка (показывает модели Foundry Local)
2. **Введите сообщение**: Используйте поле ввода внизу
3. **Отправка**: Нажмите Enter или кнопку «Отправить»
4. **Просмотр ответа**: Смотрите потоковый ответ в реальном времени

### Расширенные функции

**Загрузка файлов**:
1. Нажмите значок скрепки
2. Загрузите документ (PDF, TXT и т. д.)
3. Задавайте вопросы о содержимом
4. Модель проанализирует документ и ответит на основе его содержимого

**Пользовательские системные запросы**:
1. Настройки → Персонализация
2. Задайте пользовательский системный запрос
3. Создает постоянную личность ИИ/и манеру поведения

**Управление диалогами**:
- **Новый чат**: Нажмите «+», чтобы начать новый диалог
- **История чатов**: Откройте предыдущие диалоги на боковой панели
- **Экспорт**: Скачайте историю чата в виде текста/JSON

**Сравнение моделей**:
1. Откройте несколько вкладок браузера с одним и тем же Open WebUI
2. Выберите разные модели в каждой вкладке
3. Сравните ответы на одинаковые запросы

### Сценарии интеграции

**Рабочий процесс разработки**:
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

## Развертывание в рабочей среде

### Безопасная настройка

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

### Настройка для нескольких пользователей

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

### Мониторинг и ведение журналов

```cmd
# View real-time logs
docker logs -f open-webui

# Monitor container resources
docker stats open-webui

# Check container health
docker inspect open-webui | grep -i health
```

## Очистка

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

## Дальнейшие шаги

### Идеи для расширения

1. **Пользовательские модели**: Добавьте собственные дообученные модели в Foundry Local
2. **Интеграция с API**: Подключайтесь к внешним API с помощью функций Open WebUI
3. **Обработка документов**: Настройте расширенные конвейеры RAG
4. **Мультимодальность**: Настройте модели компьютерного зрения для анализа изображений

### Рекомендации по масштабированию

- **Балансировка нагрузки**: Несколько экземпляров Foundry Local за обратным прокси-сервером
- **Маршрутизация моделей**: Разные модели для разных сценариев использования
- **Управление ресурсами**: Оптимизация памяти GPU для нескольких пользователей
- **Стратегия резервного копирования**: Регулярное резервное копирование данных диалогов и конфигураций

## Справочные материалы

- [Документация Open WebUI](https://docs.openwebui.com/)
- [Репозиторий Open WebUI на GitHub](https://github.com/open-webui/open-webui)
- [Документация Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [Руководство по установке Docker](https://docs.docker.com/get-docker/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->