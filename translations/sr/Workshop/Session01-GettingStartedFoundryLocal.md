# Сесија 1: Почетак рада са Foundry Local

## Сажетак

Научите како да инсталирате, конфигуришете и покренете своје прве AI моделе помоћу Microsoft Foundry Local. Ова практична сесија пружа увод корак по корак у локално закључивање, од инсталације до израде прве апликације за ћаскање помоћу модела као што су Phi-4, Qwen и DeepSeek.

**Статус издања:** Foundry Local је производ опште доступности (GA), али је тренутни Python SDK
пакет на PyPI класификован као Alpha, а CLI је у статусу Preview. Ова радионица
користи тренутни SDK пакет у примерима; проверите [статус пакета](https://pypi.org/project/foundry-local-sdk/)
и [животни циклус CLI-ја](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
пре коришћења тих интерфејса у продукцији.

## Циљеви учења

До краја ове сесије моћи ћете да:

- **Инсталирате и конфигуришете**: Подесите Foundry Local и правилно проверите инсталацију
- **Овладате радом са CLI-јем**: Користите Foundry Local CLI за управљање моделима и њихово постављање
- **Покренете свој први модел**: Успешно поставите локални AI модел и остварите интеракцију са њим
- **Направите апликацију за ћаскање**: Направите једноставну апликацију за ћаскање користећи Foundry Local Python SDK
- **Разумете локални AI**: Схватите основе локалног закључивања и управљања моделима

## Предуслови

### Системски захтеви

- **Windows**: Windows 11 (22H2 или новија верзија) ИЛИ **macOS**: macOS 11+ (ограничена подршка)
- **RAM**: Најмање 8 GB, препоручује се 16 GB или више
- **Простор за складиштење**: 10 GB или више слободног простора за моделе
- **Python**: Инсталирана верзија 3.11 или новија
- **Администраторски приступ**: Администраторске привилегије за инсталацију

### Развојно окружење

- Visual Studio Code са Python проширењем (препоручује се)
- Приступ командној линији (PowerShell у оперативном систему Windows, Terminal у macOS-у)
- Git за клонирање спремишта (опционо)

## Ток радионице (30 минута)

### Корак 1: Инсталирајте Foundry Local (5 минута)

#### Инсталација у Windows-у

Инсталирајте Foundry Local помоћу менаџера пакета за Windows:

```powershell
# Install via winget (recommended)
winget install Microsoft.FoundryLocal
```

Алтернатива: Преузмите директно са странице [Microsoft Learn](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)

#### Инсталација у macOS-у (Ограничена подршка)

> [!NOTE]
> Подршка за macOS је тренутно у фази preview. Проверите званичну документацију за најновије информације о доступности.

Ако је доступно, инсталирајте помоћу Homebrew-а:

```bash
# If Homebrew formula is available
brew update
brew install foundry-local

# Or manual download (check official docs for latest)
curl -L -o foundry-local.tar.gz "https://download.microsoft.com/foundry-local/latest/macos/foundry-local.tar.gz"
tar -xzf foundry-local.tar.gz
sudo ./install.sh
```

**Алтернатива за кориснике macOS-а:**
- Користите Windows 11 виртуелну машину (Parallels/UTM) и пратите кораке за Windows
- Покрените у контејнеру ако је доступан и конфигуришите га `FOUNDRY_LOCAL_ENDPOINT`

### Корак 2: Проверите инсталацију (3 минута)

Након инсталације поново покрените терминал и проверите да ли Foundry Local ради:

```powershell
# Check if Foundry Local is installed correctly
foundry --version

# View available commands
foundry --help
```

Очекивани излаз треба да приказује информације о верзији и доступне команде.

### Корак 3: Подесите Python окружење (5 минута)

Направите наменско Python окружење за ову радионицу:

**Windows:**
```powershell
# Create virtual environment
py -m venv .venv

# Activate environment
.\.venv\Scripts\Activate.ps1

# Upgrade pip and install dependencies
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

**macOS/Linux:**
```bash
# Create virtual environment
python3 -m venv .venv

# Activate environment
source .venv/bin/activate

# Upgrade pip and install dependencies
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### Корак 4: Покрените свој први модел (7 минута)

Сада покренимо наш први AI модел локално!

#### Почните са моделом Phi-4 Mini (Препоручени први модел)

```powershell
# Download and start qwen3-0.6b (small CPU model)
foundry run qwen3-0.6b

# Test the model with a simple prompt
foundry complete qwen3-0.6b "Hello, introduce yourself in one sentence"
```

> [!TIP]
> Ова команда преузима модел (при првом покретању) и аутоматски покреће услугу Foundry Local.

#### Проверите шта је покренуто

```powershell
# List available models (shows downloaded models)
foundry model list

# Check service status
foundry server status

# See what models are cached locally
foundry cache list
```

#### Испробајте друге моделе

Када phi-4-mini проради, испробајте и друге моделе:

```powershell
# Larger model with better capabilities
foundry complete gpt-oss-20b "Explain edge AI in simple terms"

# Fast, efficient model
foundry complete qwen2.5-0.5b "What are the benefits of local AI inference?"
```

### Корак 5: Направите своју прву апликацију за ћаскање (10 минута)

Сада направимо Python апликацију која користи моделе које смо управо покренули.

#### Направите скрипту за ћаскање

Направите нову датотеку под називом `my_first_chat.py` (или користите приложени пример):

```python
#!/usr/bin/env python3
"""
My First Foundry Local Chat Application
Using the Foundry Local SDK 2.5.0 Python API
"""

import os
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

def main():
    # Get model alias from environment or use default
    alias = os.getenv("FOUNDRY_LOCAL_ALIAS", "qwen3-0.6b")

    try:
        # Configure and initialize the SDK singleton with its optional web service.
        config = Configuration(
            app_name="edgeai-for-beginners-workshop",
            web=Configuration.WebService(urls="http://127.0.0.1:0"),
        )
        FoundryLocalManager.initialize(config)
        manager = FoundryLocalManager.instance

        # Resolve, download, and load the requested catalog model.
        model = manager.catalog.get_model(alias)
        if model is None:
            raise ValueError(f"Model {alias!r} was not found in the catalog")
        model.download()
        model.load()
        model_id = model.id

        # Start the optional service before reading its bound endpoint.
        manager.start_web_service()
        endpoint = f"{manager.urls[0].rstrip('/')}/v1"
        client = OpenAI(base_url=endpoint, api_key="none")

        print("🤖 Welcome to your first local AI chat!")
        print(f"🤖 Using model: {alias} -> {model_id}")
        print(f"🌐 Endpoint: {endpoint}")
        print("�💡 Type 'quit' to exit\n")

    except Exception as e:
        print(f"❌ Failed to initialize Foundry Local: {e}")
        print("💡 Make sure Foundry Local is installed: foundry --version")
        return

    while True:
        # Get user input
        user_message = input("You: ").strip()

        if user_message.lower() in ['quit', 'exit', 'bye']:
            print("👋 Goodbye!")
            break

        if not user_message:
            continue

        try:
            # Send message to local AI model
            response = client.chat.completions.create(
                model=model_id,
                messages=[
                    {"role": "system", "content": "You are a helpful AI assistant running locally."},
                    {"role": "user", "content": user_message}
                ],
                max_tokens=200,
                temperature=0.7
            )

            # Display the response
            ai_response = response.choices[0].message.content
            print(f"🤖 AI: {ai_response}\n")

        except Exception as e:
            print(f"❌ Error: {e}")
            print("💡 Check service status: foundry server status\n")

if __name__ == "__main__":
    main()
```

> [!TIP]
> **Повезани примери**: За напреднију употребу погледајте:
>
> - **Python пример**: `Workshop/samples/session01/chat_bootstrap.py` - Укључује стриминг одговора и обраду грешака
> - **Jupyter Notebook**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - Интерактивна верзија са детаљним објашњењима

#### Тестирајте апликацију за ћаскање

```powershell
# The SDK initializes Foundry Local and loads the catalog model.
# Just run your chat application
python my_first_chat.py
```

Алтернатива: Користите директно приложене примере

```powershell
# Try the complete sample with streaming support
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
```

Или истражите интерактивну бележницу
Отворите бележницу радионице/notebooks/session01_chat_bootstrap.ipynb у VS Code-у

Испробајте ове примере разговора:

- „Шта је Microsoft Foundry Local?“
- „Наведите 3 предности локалног покретања AI модела“
- „Помозите ми да разумем edge AI“

## Шта сте постигли

Честитамо! Успешно сте:

1. ✅ **Инсталирали Foundry Local** и проверили да ли ради
2. ✅ **Покренули свој први AI модел** (qwen3-0.6b) локално
3. ✅ **Тестирали различите моделе** помоћу командне линије
4. ✅ **Направили апликацију за ћаскање** која се повезује са вашим локалним AI-јем
5. ✅ **Испробали локално AI закључивање** без зависности од облака

## Разумевање онога што се догодило

### Локално AI закључивање

- Ваши AI модели се покрећу у потпуности на вашем рачунару
- Подаци се не шаљу у облак
- Одговори се генеришу локално помоћу CPU-а/GPU-а
- Приватност и безбедност су очуване

### Управљање моделима

- `foundry run` преузима и покреће моделе
- **Foundry Local SDK 2.5.0** иницијализује менаџер, опциону веб-услугу и модел из каталога
- Модели се кеширају локално за будућу употребу
- Могуће је преузети више модела, али се обично истовремено покреће само један
- Услуга аутоматски управља животним циклусом модела

### Начини рада са SDK-јем и CLI-јем

- **Начин рада са CLI-јем**: Ручно управљање моделима помоћу `foundry run <model>`
- **Начин рада са SDK-јем**: Иницијализујте `FoundryLocalManager` помоћу `Configuration`, а затим преузмите/и учитајте модел из каталога
- **Препорука**: Користите SDK за апликације, а CLI за тестирање и истраживање

## Преглед уобичајених команди

### Основне CLI команде

```powershell
# Installation & Setup
foundry --version              # Check installation
foundry --help                 # View all commands

# Model Management
foundry model list             # List available models
foundry run <model>      # Download and start a model
foundry complete <model> "text"  # One-shot prompt
foundry cache list             # Show downloaded models

# Service Management
foundry server status         # Check if service is running
foundry server start          # Start the service manually
foundry server stop           # Stop the service
```

### Препоруке за моделе

- **qwen3-0.6b**: Почетни модел мале величине који може да ради на CPU-у
- **phi-4-mini**: Већи модел опште намене
- **qwen2.5-0.5b**: Најбрже закључивање и минимална потрошња меморије
- **gpt-oss-20b**: Квалитетнији одговори, захтева више ресурса
- **qwen2.5-coder-0.5b**: Оптимизован за програмирање и задатке писања кода

## Решавање проблема

### „Команда Foundry није пронађена“

**Решење:**

```powershell
# Restart your terminal after installation
# Or manually add to PATH (Windows)
$env:PATH += ";C:\Program Files\Microsoft\FoundryLocal"
```

### „Учитавање модела није успело“

**Решење:**

```powershell
# Check available system memory
foundry server status

# Try a smaller model first
foundry run qwen3-0.6b

# Check disk space for model downloads
# Models are stored in: %USERPROFILE%\.foundry\models (Windows)
```

### „Веза је одбијена на localhost-у“

**Решење:**

```powershell
# Check if service is running
foundry server status

# Start service if needed
foundry server start

# Use the URL and port shown by `foundry server status`.
```

## Следећи кораци

### Непосредни следећи кораци

1. **Експериментишите** са различитим моделима и упитима
2. **Измените** апликацију за ћаскање да бисте испробали различите моделе
3. **Направите** своје упите и тестирајте одговоре
4. **Истражите** Сесију 2: Израда RAG апликација

### Напредни пут учења

1. **Сесија 2**: Изградите AI решења помоћу RAG-а (генерисање поткрепљено претрагом)
2. **Сесија 3**: Упоредите различите моделе отвореног кода
3. **Сесија 4**: Радите са најсавременијим моделима
4. **Сесија 5**: Изградите AI системе са више агената

## Променљиве окружења (Опционо)

За напреднију употребу можете да подесите следеће променљиве окружења:

| Променљива | Намена | Пример |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | Подразумевани модел за коришћење | `qwen3-0.6b` |
| `FOUNDRY_LOCAL_ENDPOINT` | Замена URL адресе крајње тачке | `http://localhost:<port>/v1` |

Направите датотеку `.env` у директоријуму пројекта:
```
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
```

Замените `<port>` портом који приказује `foundry server status`.

## Додатни ресурси

### Документација

- [Референца за Foundry Local Python SDK](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/reference/reference-sdk?pivots=programming-language-python)
- [Водич за инсталацију Foundry Local-а](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)
- [Каталог модела](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/models)

### Пример кода

- **Python пример за Session01**: `Workshop/samples/session01/chat_bootstrap.py` - Комплетна апликација за ћаскање са стримингом
- **Бележница за Session01**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - Интерактивни водич
- [Пример 01 за Module08](../Module08/samples/01/README.md) - Брзи почетак за REST Chat
- [Пример 02 за Module08](../Module08/samples/02/README.md) - Интеграција са OpenAI SDK-јем
- [Пример 03 за Module08](../Module08/samples/03/README.md) - Откривање и тестирање перформанси модела

### Заједница

- [Дискусије на GitHub-у о Foundry Local-у](https://github.com/microsoft/Foundry-Local/discussions)
- [Azure AI заједница](https://techcommunity.microsoft.com/category/artificialintelligence)

---

**Трајање сесије**: 30 минута практичног рада + 15 минута за питања и одговоре
**Ниво тежине**: Почетни
**Предуслови**: Windows 11/macOS 11+, Python 3.11+, администраторски приступ

## Пример сценарија радионице

### Контекст из стварног света

**Сценарио**: ИТ тим једне компаније треба да процени AI закључивање на уређају ради обраде поверљивих повратних информација запослених, без слања података спољним услугама.

**Ваш циљ**: Покажите да локални AI модели могу да пруже квалитетне одговоре са кашњењем мањим од једне секунде, уз очување потпуне приватности података.

### Пробни упити

Користите ове упите да бисте проверили подешавање:

```json
[
    "List two benefits of local inference.",
    "Summarize why keeping data on device improves privacy.",
    "Give one trade-off when choosing a small model over a large model."
]
```

### Критеријуми успеха

- ✅ На све упите стижу одговори за мање од 2 секунде
- ✅ Ниједан податак не напушта ваш локални рачунар
- ✅ Одговори су релевантни и корисни
- ✅ Ваша апликација за ћаскање ради без застоја

Ова провера потврђује да је ваше окружење Foundry Local спремно за напредне радионице у сесијама 2–6.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->