# Водич за интеграцију Open WebUI и Foundry Local

Овај водич показује како да повежете Open WebUI са Microsoft Foundry Local-ом и добијете професионални интерфејс налик ChatGPT-у, који покрећу ваши локални модели вештачке интелигенције.

## Преглед

Open WebUI пружа модеран, једноставан интерфејс за ћаскање који може да се повеже са било којим API-јем компатибилним са OpenAI-јем. Повезивањем са Foundry Local-ом добијате:

- **Професионални интерфејс**: Интерфејс налик ChatGPT-у са модерним дизајном
- **Приватност на уређају**: Сва обрада се одвија на вашем уређају
- **Промена модела**: Једноставно пребацивање између различитих локалних модела
- **Историја разговора**: Трајно чување историје разговора и контекста
- **Отпремање датотека**: Могућности анализе докумената и обраде датотека
- **Прилагођене персоне**: Системска упутства и прилагођавање улога

## Предуслови

### Потребан софтвер

```cmd
# Verify Foundry Local installation
foundry --version

# Verify Docker installation
docker --version

# Start Foundry Local service
foundry server start
```

### Учитавање модела

```cmd
# List available models
foundry model ls

# Load your preferred model
foundry run qwen3-0.6b

# Verify model is running
foundry model ls
```

## Брзо подешавање (Препоручено)

### Корак 1: Покрените Open WebUI помоћу Docker-а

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

### Корак 2: Почетно подешавање

1. **Отворите прегледач**: Идите на `http://localhost:3000`
2. **Направите налог**: Подесите администраторског корисника (први корисник постаје администратор)
3. **Проверите везу**: Модели би требало аутоматски да се појаве у падајућој листи

### Корак 3: Тестирајте везу

1. Изаберите модел из падајуће листе (нпр. „qwen3-0.6b“)
2. Унесите пробну поруку: „Здраво! Можеш ли да се представиш?“
3. Требало би да видите одговор уживо који генерише ваш локални модел

## Напредна конфигурација

### Променљиве окружења

| Променљива | Намена | Подразумевана вредност | Пример |
|----------|---------|---------|----------|
| `OPENAI_API_BASE_URL` | Крајња тачка Foundry Local-а | - | `http://host.docker.internal:<port>/v1` |
| `OPENAI_API_KEY` | API кључ (обавезан, али се не користи локално) | - | `foundry-local-key` |
| `WEBUI_SECRET_KEY` | Кључ за шифровање сесије | аутоматски се генерише | `your-secret-key` |
| `ENABLE_SIGNUP` | Дозволи регистрацију нових корисника | `True` | `False` |

### Ручно подешавање (Алтернатива)

Ако променљиве окружења не раде, подесите параметре ручно:

1. **Отворите подешавања**: Кликните на „Подешавања“ (икона зупчаника)
2. **Идите на „Везе“**: Подешавања → Везе → OpenAI
3. **Подесите API детаље**:
   - Основна URL адреса API-ја: `http://host.docker.internal:<port>/v1`
   - API кључ: `foundry-local-key` (може да се користи било која вредност)
4. **Сачувајте и тестирајте**: Кликните на „Сачувај“, а затим тестирајте помоћу модела

### Трајно складиштење података

Да бисте сачували разговоре и подешавања:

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

## Решавање проблема

### Проблеми са везом

**Проблем**: "Веза је одбијена“ или се модели не учитавају

**Решења**:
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

### Модел се не појављује

**Проблем**: У Open WebUI-ју се у падајућој листи не приказују модели

**Кораци за отклањање грешака**:
```cmd
# Check if model is loaded in Foundry Local
foundry model ls

# Test API response
curl -X GET http://localhost:<port>/v1/models \
  -H "Content-Type: application/json"

# Use the endpoint and port shown by `foundry server status`.
```

**Решење**: Проверите да ли је модел исправно учитан:
```cmd
# Restart the local server and load the model again
foundry server stop
foundry server start
foundry run qwen3-0.6b

# Wait for model to fully load, then refresh Open WebUI
```

### Проблеми са Docker мрежом

**Проблем**: `host.docker.internal` не може да се разреши

**Решење за Windows**:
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

**Алтернатива**: Пронађите IP адресу свог рачунара:
```cmd
ipconfig | findstr IPv4
# Use your actual IP instead of host.docker.internal
# Example: http://<host>:<port>/v1; use the endpoint shown by `foundry server status`.
```

### Проблеми са перформансама

**Спори одговори**:
1. Проверите да ли модел користи GPU убрзање: `foundry model ls`
2. Проверите да ли има довољно системских ресурса (RAM/меморија GPU-а)
3. Размислите о коришћењу мањег модела за тестирање

**Проблеми са меморијом**:
```cmd
# Check Docker container memory usage
docker stats open-webui

# Restart Docker if needed
docker restart open-webui
```

## Водич за коришћење

### Основно ћаскање

1. **Изаберите модел**: Изаберите модел из падајуће листе (приказује Foundry Local моделе)
2. **Унесите поруку**: Користите поље за унос текста при дну
3. **Пошаљите**: Притисните Enter или кликните на дугме „Пошаљи“
4. **Погледајте одговор**: Пратите одговор уживо

### Напредне функције

**Отпремање датотека**:
1. Кликните на икону спајалице
2. Отпремите документ (PDF, TXT итд.)
3. Постављајте питања о садржају
4. Модел ће анализирати документ и одговорити на основу њега

**Прилагођена системска упутства**:
1. Подешавања → Персонализација
2. Поставите прилагођено системско упутство
3. Обезбеђује доследну личност вештачке интелигенције/понашање

**Управљање разговорима**:
- **Нови разговор**: Кликните на „+“ да бисте започели нови разговор
- **Историја ћаскања**: Приступите претходним разговорима преко бочне траке
- **Извоз**: Преузмите историју ћаскања као текстуалну датотеку/JSON

**Поређење модела**:
1. Отворите више картица прегледача са истим Open WebUI-јем
2. Изаберите различите моделе у свакој картици
3. Упоредите одговоре на иста упутства

### Обрасци интеграције

**Ток рада у развоју**:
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

## Продукционо постављање

### Безбедно подешавање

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

### Подешавање за више корисника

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

### Надгледање и евидентирање

```cmd
# View real-time logs
docker logs -f open-webui

# Monitor container resources
docker stats open-webui

# Check container health
docker inspect open-webui | grep -i health
```

## Чишћење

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

## Следећи кораци

### Идеје за унапређење

1. **Прилагођени модели**: Додајте сопствене дообучене моделе у Foundry Local
2. **Интеграција API-ја**: Повежите се са спољним API-јима помоћу функција Open WebUI-ја
3. **Обрада докумената**: Подесите напредне RAG токове обраде
4. **Мултимодалност**: Конфигуришите моделе за вид за анализу слика

### Разматрања о скалирању

- **Балансирање оптерећења**: Више инстанци Foundry Local-а иза обрнутог проксија
- **Усмеравање модела**: Различити модели за различите намене
- **Управљање ресурсима**: Оптимизација меморије GPU-а за истовремене кориснике
- **Стратегија прављења резервних копија**: Редовно прављење резервних копија података о разговорима и конфигурација

## Референце

- [Документација за Open WebUI](https://docs.openwebui.com/)
- [GitHub репозиторијум Open WebUI-ја](https://github.com/open-webui/open-webui)
- [Документација за Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [Водич за инсталацију Docker-а](https://docs.docker.com/get-docker/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->