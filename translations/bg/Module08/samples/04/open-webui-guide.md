# Ръководство за интегриране на Open WebUI и Foundry Local

Това ръководство показва как да свържете Open WebUI с Microsoft Foundry Local, за да получите професионален интерфейс, подобен на ChatGPT, задвижван от локалните ви AI модели.

## Общ преглед

Open WebUI предоставя модерен и лесен за използване интерфейс за чат, който може да се свърже с всеки API, съвместим с OpenAI. Като го свържете с Foundry Local, получавате:

- **Професионален интерфейс**: Интерфейс като ChatGPT с модерен дизайн
- **Поверителност на локалната обработка**: Цялата обработка се извършва на вашето устройство
- **Превключване между модели**: Лесно превключване между различни локални модели
- **История на разговорите**: Постоянно съхранение на историята на чатовете и контекста
- **Качване на файлове**: Възможности за анализ на документи и обработка на файлове
- **Персонализирани персони**: Системни подкани и персонализиране на роли

## Предварителни изисквания

### Необходим софтуер

```cmd
# Verify Foundry Local installation
foundry --version

# Verify Docker installation
docker --version

# Start Foundry Local service
foundry server start
```

### Зареждане на модел

```cmd
# List available models
foundry model ls

# Load your preferred model
foundry run qwen3-0.6b

# Verify model is running
foundry model ls
```

## Бърза настройка (Препоръчително)

### Стъпка 1: Стартирайте Open WebUI с Docker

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

### Стъпка 2: Първоначална настройка

1. **Отворете браузър**: Отидете на `http://localhost:3000`
2. **Създайте акаунт**: Настройте потребител с администраторски права (първият потребител става администратор)
3. **Проверете връзката**: Моделите трябва да се появят автоматично в падащото меню

### Стъпка 3: Тествайте връзката

1. Изберете модела си от падащото меню (напр. „qwen3-0.6b“)
2. Въведете тестово съобщение: „Здравей! Можеш ли да се представиш?“
3. Трябва да видите поточно генериран отговор от локалния си модел

## Разширена конфигурация

### Променливи на средата

| Променлива | Предназначение | Стойност по подразбиране | Пример |
|----------|---------|---------|----------|
| `OPENAI_API_BASE_URL` | Крайна точка на Foundry Local | - | `http://host.docker.internal:<port>/v1` |
| `OPENAI_API_KEY` | API ключ (задължителен, но не се използва локално) | - | `foundry-local-key` |
| `WEBUI_SECRET_KEY` | Ключ за криптиране на сесията | генерира се автоматично | `your-secret-key` |
| `ENABLE_SIGNUP` | Разрешаване на регистрацията на нови потребители | `True` | `False` |

### Ръчна конфигурация (Алтернатива)

Ако променливите на средата не работят, конфигурирайте ръчно:

1. **Отворете настройките**: Щракнете върху Settings (иконата със зъбно колело)
2. **Отидете на Connections**: Settings → Connections → OpenAI
3. **Задайте данните за API**:
   - Базов URL адрес на API: `http://host.docker.internal:<port>/v1`
   - API ключ: `foundry-local-key` (става всякаква стойност)
4. **Запазете и тествайте**: Щракнете върху „Save“, след което тествайте с даден модел

### Постоянно съхранение на данни

За да запазвате разговорите и настройките:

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

## Отстраняване на неизправности

### Проблеми с връзката

**Проблем**: "Връзката е отказана" или моделите не се зареждат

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

### Моделът не се показва

**Проблем**: В Open WebUI в падащото меню не се показват модели

**Стъпки за отстраняване на неизправности**:
```cmd
# Check if model is loaded in Foundry Local
foundry model ls

# Test API response
curl -X GET http://localhost:<port>/v1/models \
  -H "Content-Type: application/json"

# Use the endpoint and port shown by `foundry server status`.
```

**Корекция**: Уверете се, че моделът е зареден правилно:
```cmd
# Restart the local server and load the model again
foundry server stop
foundry server start
foundry run qwen3-0.6b

# Wait for model to fully load, then refresh Open WebUI
```

### Проблеми с мрежата на Docker

**Проблем**: `host.docker.internal` не се преобразува до IP адрес

**Решение за Windows**:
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

**Алтернатива**: Намерете IP адреса на компютъра си:
```cmd
ipconfig | findstr IPv4
# Use your actual IP instead of host.docker.internal
# Example: http://<host>:<port>/v1; use the endpoint shown by `foundry server status`.
```

### Проблеми с производителността

**Бавни отговори**:
1. Проверете дали моделът използва хардуерно ускорение с GPU: `foundry model ls`
2. Проверете дали системните ресурси са достатъчни (RAM/памет на GPU)
3. За тестване обмислете използването на по-малък модел

**Проблеми с паметта**:
```cmd
# Check Docker container memory usage
docker stats open-webui

# Restart Docker if needed
docker restart open-webui
```

## Ръководство за употреба

### Основен чат

1. **Изберете модел**: Изберете от падащото меню (показват се моделите на Foundry Local)
2. **Въведете съобщение**: Използвайте текстовото поле в долната част
3. **Изпращане**: Натиснете Enter или щракнете върху бутона Send
4. **Преглед на отговора**: Вижте поточно генерирания отговор в реално време

### Разширени функции

**Качване на файл**:
1. Щракнете върху иконата с кламер
2. Качете документ (PDF, TXT и др.)
3. Задавайте въпроси за съдържанието
4. Моделът ще анализира документа и ще отговори въз основа на него

**Персонализирани системни подкани**:
1. Settings → Personalization
2. Задайте персонализирана системна подкана
3. Създава последователна AI личност/поведение

**Управление на разговорите**:
- **Нов чат**: Щракнете върху „+“, за да започнете нов разговор
- **История на чатовете**: Отворете предишни разговори от страничната лента
- **Експортиране**: Изтеглете историята на чата като текст/JSON

**Сравняване на модели**:
1. Отворете няколко раздела на браузъра с една и съща инстанция на Open WebUI
2. Изберете различни модели във всеки раздел
3. Сравнете отговорите на едни и същи подкани

### Модели на интеграция

**Работен процес на разработка**:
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

## Разгръщане в производствена среда

### Защитена настройка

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

### Настройка за няколко потребители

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

### Наблюдение и регистриране

```cmd
# View real-time logs
docker logs -f open-webui

# Monitor container resources
docker stats open-webui

# Check container health
docker inspect open-webui | grep -i health
```

## Почистване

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

## Следващи стъпки

### Идеи за подобрения

1. **Персонализирани модели**: Добавете собствените си фино настроени модели във Foundry Local
2. **Интегриране с API**: Свързване с външни API чрез функциите на Open WebUI
3. **Обработка на документи**: Настройте разширени RAG конвейери
4. **Мултимодалност**: Конфигурирайте модели за компютърно зрение за анализ на изображения

### Съображения за мащабиране

- **Балансиране на натоварването**: Няколко инстанции на Foundry Local зад обратен прокси сървър
- **Насочване към модели**: Различни модели за различни случаи на употреба
- **Управление на ресурсите**: Оптимизиране на паметта на GPU за едновременни потребители
- **Стратегия за архивиране**: Редовно архивиране на данните за разговорите и конфигурациите

## Източници

- [Документация на Open WebUI](https://docs.openwebui.com/)
- [Хранилище на Open WebUI в GitHub](https://github.com/open-webui/open-webui)
- [Документация на Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [Ръководство за инсталиране на Docker](https://docs.docker.com/get-docker/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->