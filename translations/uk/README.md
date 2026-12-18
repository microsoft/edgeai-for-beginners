# EdgeAI для початківців 


![Зображення обкладинки курсу](../../translated_images/uk/cover.eb18d1b9605d754b.webp)

[![Учасники GitHub](https://img.shields.io/github/contributors/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/graphs/contributors)
[![Проблеми GitHub](https://img.shields.io/github/issues/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/issues)
[![Запити на злиття GitHub](https://img.shields.io/github/issues-pr/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/pulls)
[![Ми вітаємо PR](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)

[![Форки GitHub](https://img.shields.io/github/forks/microsoft/edgeai-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/edgeai-for-beginners/fork)


[![Discord Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Виконайте наведені нижче кроки, щоб почати користуватися цими ресурсами:

1. **Створіть форк репозиторію**: Натисніть [![форки GitHub](https://img.shields.io/github/forks/microsoft/edgeai-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/edgeai-for-beginners/fork)
2. **Клонуйте репозиторій**:   `git clone https://github.com/microsoft/edgeai-for-beginners.git`
3. [**Приєднуйтеся до Discord Azure AI Foundry, знайомтеся з експертами та іншими розробниками**](https://discord.com/invite/ByRwuEEgH4)


### 🌐 Підтримка багатьох мов

#### Переклади підтримуються за допомогою [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Арабська](../ar/README.md) | [Бенгальська](../bn/README.md) | [Болгарська](../bg/README.md) | [Бірманська (М'янма)](../my/README.md) | [Китайська (Спрощена)](../zh-CN/README.md) | [Китайська (Традиційна, Гонконг)](../zh-HK/README.md) | [Китайська (Традиційна, Макао)](../zh-MO/README.md) | [Китайська (Традиційна, Тайвань)](../zh-TW/README.md) | [Хорватська](../hr/README.md) | [Чеська](../cs/README.md) | [Данська](../da/README.md) | [Нідерландська](../nl/README.md) | [Естонська](../et/README.md) | [Фінська](../fi/README.md) | [Французька](../fr/README.md) | [Німецька](../de/README.md) | [Грецька](../el/README.md) | [Іврит](../he/README.md) | [Гінді](../hi/README.md) | [Угорська](../hu/README.md) | [Індонезійська](../id/README.md) | [Італійська](../it/README.md) | [Японська](../ja/README.md) | [Каннада](../kn/README.md) | [Кхмерська](../km/README.md) | [Корейська](../ko/README.md) | [Литовська](../lt/README.md) | [Малайська](../ms/README.md) | [Малаялам](../ml/README.md) | [Маратхі](../mr/README.md) | [Непальська](../ne/README.md) | [Нігерійський піджин](../pcm/README.md) | [Норвезька](../no/README.md) | [Перська (Фарсі)](../fa/README.md) | [Польська](../pl/README.md) | [Португальська (Бразилія)](../pt-BR/README.md) | [Португальська (Португалія)](../pt-PT/README.md) | [Панджабі (Гурмукхі)](../pa/README.md) | [Румунська](../ro/README.md) | [Російська](../ru/README.md) | [Сербська (Кирилиця)](../sr/README.md) | [Словацька](../sk/README.md) | [Словенська](../sl/README.md) | [Іспанська](../es/README.md) | [Суахілі](../sw/README.md) | [Шведська](../sv/README.md) | [Тагальська (Філіппінська)](../tl/README.md) | [Тамільська](../ta/README.md) | [Телугу](../te/README.md) | [Тайська](../th/README.md) | [Турецька](../tr/README.md) | [Українська](./README.md) | [Урду](../ur/README.md) | [В'єтнамська](../vi/README.md)

> **Бажаєте клонувати репозиторій локально??**
>
> Цей репозиторій містить переклади понад 50 мовами, що значно збільшує розмір завантаження. Щоб клонувати репозиторій без перекладів, скористайтеся розрідженим отриманням:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/edgeai-for-beginners.git
> cd edgeai-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/edgeai-for-beginners.git
> cd edgeai-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> Так ви отримаєте все необхідне для проходження курсу, значно швидше завантаживши репозиторій.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

**Якщо вам потрібні додаткові мови перекладу, їхній список наведено [тут](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md)**
## Вступ

Ласкаво просимо до курсу **EdgeAI для початківців** — вашого всебічного знайомства з перетворювальним світом штучного інтелекту на периферії. Цей курс поєднує потужні можливості ШІ з практичним розгортанням у реальних умовах на периферійних пристроях, даючи змогу використовувати потенціал ШІ безпосередньо там, де генеруються дані та потрібно ухвалювати рішення.

### Чого ви навчитеся

Цей курс проведе вас від базових понять до готових до виробничого використання реалізацій і охопить:
- **Малі мовні моделі (SLM)** оптимізовані для розгортання на периферії
- **Оптимізація з урахуванням апаратного забезпечення** для різноманітних платформ
- **Виведення в реальному часі** із можливостями захисту конфіденційності
- **Розгортання у виробничому середовищі** стратегії для корпоративних застосунків

### Чому периферійний ШІ має значення

Периферійний ШІ змінює підхід до розв'язання ключових сучасних проблем:
- **Конфіденційність і безпека**: Обробляйте конфіденційні дані локально, не передаючи їх у хмару
- **Продуктивність у реальному часі**: Усувайте мережеві затримки в застосунках, чутливих до часу
- **Економічна ефективність**: Зменшуйте витрати на пропускну здатність і хмарні обчислення
- **Стійка робота**: Зберігайте функціональність під час збоїв мережі
- **Відповідність нормативним вимогам**: Дотримуйтеся вимог щодо суверенітету даних

### Периферійний ШІ

Периферійний ШІ — це запуск алгоритмів ШІ та мовних моделей локально на апаратному забезпеченні, поблизу місця генерування даних, без використання хмарних ресурсів для інференсу. Це зменшує затримку, підвищує конфіденційність і дає змогу ухвалювати рішення в реальному часі.

### Основні принципи:
- **Інференс на пристрої**: Моделі ШІ працюють на периферійних пристроях (телефонах, маршрутизаторах, мікроконтролерах, промислових ПК)
- **Автономна робота**: Функціонує без постійного підключення до Інтернету
- **Низька затримка**: Миттєві відповіді для систем реального часу
- **Суверенітет даних**: Конфіденційні дані залишаються локально, що підвищує безпеку та сприяє дотриманню вимог

### Малі мовні моделі (SLM)

Такі SLM, як Phi-4, Mistral-7B і Gemma, — це оптимізовані версії більших LLM, навчені або дистильовані для:
- **Зменшення обсягу пам'яті**: Ефективного використання обмеженої пам'яті периферійного пристрою
- **Зниження обчислювальних потреб**: Оптимізації продуктивності на ЦП і периферійних графічних процесорах
- **Прискорення запуску**: Швидкої ініціалізації для чутливих до часу застосунків

Вони відкривають доступ до потужних можливостей NLP, водночас відповідаючи обмеженням:
- **Вбудованих систем**: пристроїв IoT і промислових контролерів
- **Мобільних пристроїв**: смартфонів і планшетів із можливістю автономної роботи
- **Пристроїв IoT**: датчиків і розумних пристроїв з обмеженими ресурсами
- **Периферійних серверів**: локальних обчислювальних блоків з обмеженими ресурсами GPU
- **Персональних комп'ютерів**: сценаріїв розгортання на настільних і портативних комп'ютерах

## Модулі курсу та навігація

| Модуль | Тема | Напрям | Основний зміст | Рівень | Тривалість |
|--------|-------|------------|-------------|--------|----------|
| [📖 00 ](./introduction.md) | [Вступ до EdgeAI](./introduction.md) | Основи та контекст | Огляд EdgeAI • Галузеві застосунки • Вступ до SLM • Навчальні цілі | Початковий | 1–2 год |
| [📚 01](../../Module01) | [Основи EdgeAI](./Module01/README.md) | Порівняння хмарного та периферійного ШІ | Основи EdgeAI • Практичні приклади • Посібник із впровадження • Розгортання на периферії | Початковий | 3–4 год |
| [🧠 02](../../Module02) | [Основи моделей SLM](./Module02/README.md) | Сімейства моделей та архітектура | Сімейство Phi • Сімейство Qwen • Сімейство Gemma • BitNET • μModel • Phi-Silica | Початковий | 4–5 год |
| [🚀 03](../../Module03) | [Практика розгортання SLM](./Module03/README.md) | Локальне та хмарне розгортання | Поглиблене навчання • Локальне середовище • Розгортання у хмарі | Середній | 4–5 год |
| [⚙️ 04](../../Module04) | [Набір інструментів для оптимізації моделей](./Module04/README.md) | Кросплатформна оптимізація | Вступ • Llama.cpp • Microsoft Olive • OpenVINO • Apple MLX • Синтез робочого процесу | Середній | 5–6 год |
| [🔧 05](../../Module05) | [SLMOps у виробничому середовищі](./Module05/README.md) | Експлуатація у виробничому середовищі | Вступ до SLMOps • Дистиляція моделей • Тонке налаштування • Розгортання у виробничому середовищі | Просунутий | 5–6 год |
| [🤖 06](../../Module06) | [Агенти ШІ та виклик функцій](./Module06/README.md) | Фреймворки агентів і MCP | Вступ до агентів • Виклик функцій • Протокол контексту моделі | Просунутий | 4–5 год |
| [💻 07](../../Module07) | [Реалізація на платформах](./Module07/README.md) | Кросплатформні приклади | AI Toolkit • Foundry Local • Розробка для Windows | Просунутий | 3–4 год |
| [🏭 08](../../Module08) | [Набір інструментів Foundry Local](./Module08/README.md) | Приклади, готові до виробничого використання | Приклади застосунків (див. подробиці нижче) | Експертний | Змінюється; див. оцінки в розділах |

### 🏭 **Модуль 08: Приклади застосунків**

- [01: Швидкий запуск чату REST](./Module08/samples/01/README.md)
- [02: Інтеграція з OpenAI SDK](./Module08/samples/02/README.md)
- [03: Пошук моделей і порівняльне тестування](./Module08/samples/03/README.md)
- [04: Застосунок RAG на Chainlit](./Module08/samples/04/README.md)
- [05: Оркестрація кількох агентів](./Module08/samples/05/README.md)
- [06: Маршрутизатор моделей як інструментів](./Module08/samples/06/README.md)
- [07: Клієнт прямого доступу до API](./Module08/samples/07/README.md)
- [08: Застосунок чату для Windows 11](./Module08/samples/08/README.md)
- [09: Розширена система з кількома агентами](./Module08/samples/09/README.md)
- [10: Фреймворк Foundry Tools](./Module08/samples/10/README.md)

### 🎓 **Практикум: практичний навчальний маршрут**

Вичерпні матеріали практикуму з реалізаціями, готовими до виробничого використання:

- **[Посібник практикуму](./Workshop/Readme.md)** - Повний перелік навчальних цілей і результатів, а також навігація ресурсами
- **Приклади на Python** (6 занять) - Оновлено відповідно до найкращих практик; додано обробку помилок і вичерпну документацію
- **Блокноти Jupyter** (8 інтерактивних) - Покрокові посібники з порівняльними тестами та моніторингом продуктивності
- **Посібники до занять** - Докладні посібники у форматі Markdown для кожного заняття практикуму
- **Інструменти перевірки** - Скрипти для перевірки якості коду та запуску димових тестів

**Що ви створите:**
- Локальні застосунки для чату з ШІ з підтримкою потокової передачі
- Конвеєри RAG із оцінюванням якості (RAGAS)
- Інструменти порівняльного тестування та зіставлення кількох моделей
- Системи оркестрації кількох агентів
- Інтелектуальна маршрутизація моделей із вибором на основі завдань

### 🎙️ **Практикум з агентного ШІ: практична робота — студія подкастів зі ШІ**

Створіть з нуля конвеєр виробництва подкастів на основі ШІ! У цьому захопливому практикумі ви навчитеся створювати повноцінну систему з кількома агентами, яка перетворює ідеї на професійні епізоди подкасту.

**[🎬 Почати практикум зі студії подкастів зі ШІ](./WorkshopForAgentic/README.md)**

**Ваша місія**: Запустіть «Future Bytes» — технологічний подкаст, повністю створений агентами ШІ, яких ви розробите самостійно. Без хмарних залежностей і витрат на API — усе працює локально на вашому комп'ютері.

**У чому унікальність:**
- **🤖 Справжня оркестрація кількох агентів** - Створіть спеціалізованих агентів ШІ, які досліджують, пишуть і створюють аудіо
- **🎯 Повний виробничий конвеєр** - Від вибору теми до готового аудіозапису подкасту
- **💻 Повністю локальне розгортання** - Використовує Ollama та локальні моделі (Qwen-3-8B) для повної конфіденційності та контролю
- **🎤 Інтеграція перетворення тексту на мовлення** - Перетворюйте сценарії на природні діалоги за участю кількох мовців
- **✋ Робочі процеси з участю людини** - Етапи затвердження гарантують якість, зберігаючи автоматизацію

**Навчальна подорож із трьох актів:**

| Акт | Фокус | Ключові навички | Тривалість |
|-----|-------|------------|----------|
| **[Акт 1: Знайомство з вашими AI-помічниками](./WorkshopForAgentic/md/01.BuildAIAgentWithSLM.md)** | Створіть свого першого AI-агента | Інтеграція інструментів • Пошук в Інтернеті • Розв’язання проблем • Агентне мислення | 2–3 год |
| **[Акт 2: Зберіть свою виробничу команду](./WorkshopForAgentic/md/02.AIAgentOrchestrationAndWorkflows.md)** | Керуйте роботою кількох агентів | Координація команди • Робочі процеси затвердження • Інтерфейс DevUI • Контроль людини | 3–4 год |
| **[Акт 3: Додайте життєвості своєму подкасту](./WorkshopForAgentic/md/03.Multi-SpeakerPodcastGenerationWithVibeVoice.md)** | Створіть аудіо подкасту | Перетворення тексту на мовлення • Синтез мовлення кількох мовців • Довгоформатне аудіо • Повна автоматизація | 2–3 год |

**Використані технології:**
- **Microsoft Agent Framework** - Оркестрація та координація кількох агентів
- **Ollama** - Середовище виконання локальних моделей ШІ (хмара не потрібна)
- **Qwen-3-8B** - Мовна модель із відкритим кодом, оптимізована для агентних завдань
- **API перетворення тексту на мовлення** - Синтез природного голосу для створення подкастів

**Підтримка апаратного забезпечення:**
- ✅ **Режим CPU** - Працює на будь-якому сучасному комп’ютері (Рекомендовано від 8 ГБ оперативної пам’яті)
- 🚀 **Прискорення за допомогою GPU** - Значно швидший висновок із GPU NVIDIA/AMD
- ⚡ **Підтримка NPU** - Прискорення за допомогою нейронного процесора нового покоління

**Для кого це ідеально:**
- Розробники, які вивчають системи ШІ з кількома агентами
- Усі, хто цікавиться автоматизацією ШІ та робочими процесами
- Автори контенту, які вивчають створення матеріалів за допомогою ШІ
- Студенти, які вивчають практичні шаблони оркестрації ШІ

**Почніть створювати**: [🎙️ Майстерня AI Podcast Studio →](./WorkshopForAgentic/README.md)

### 📊 **Підсумок навчального шляху**
- **Шлях для початківців**: Модулі 01–02: основи Edge AI та сімейства моделей SLM
- **Шлях середнього рівня**: Модулі 03–04: локальне та хмарне розгортання й оптимізація моделей
- **Просунутий шлях**: Модулі 05–07: SLMOps, AI-агенти та реалізація платформи
- **Шлях для експертів**: Модуль 08 із десятьма прикладами Foundry Local

## Що ви створите

### 🎯 Ключові компетенції
- **Архітектура Edge AI**: Проєктуйте системи ШІ з пріоритетом локальної роботи та інтеграцією з хмарою
- **Оптимізація моделей**: Квантуйте та стискайте моделі для розгортання на периферійних пристроях, а потім вимірюйте якість і продуктивність на цільовому пристрої
- **Розгортання на кількох платформах**: Windows, мобільні пристрої, вбудовані системи та гібридні хмарно-периферійні системи
- **Експлуатація у виробничому середовищі**: Моніторинг, масштабування та підтримка Edge AI у виробничому середовищі

### 🏗️ Практичні проєкти
- **Чат-застосунки Foundry Local**: Власний застосунок для Windows 11 із перемиканням моделей
- **Системи з кількома агентами**: Координатор зі спеціалізованими агентами для складних робочих процесів  
- **Застосунки RAG**: Локальна обробка документів із векторним пошуком
- **Маршрутизатори моделей**: Інтелектуальний вибір моделей на основі аналізу завдання
- **Фреймворки API**: Готові до виробничого використання клієнти з потоковою передачею даних і моніторингом стану
- **Кросплатформні інструменти**: LangChain/шаблони інтеграції Semantic Kernel

### 🏢 Галузеві застосування
**Виробництво** • **Охорона здоров’я** • **Автономні транспортні засоби** • **Розумні міста** • **Мобільні застосунки**

## Швидкий старт

**Рекомендований навчальний шлях** (час залежить від вибраних модулів, прикладів і вправ):

0. **📖 Вступ** ([Introduction.md](./introduction.md)): основи EdgeAI + галузевий контекст + навчальна структура
1. **📚 Основи** (Модулі 01–02): поняття EdgeAI + сімейства моделей SLM
2. **⚙️ Оптимізація** (Модулі 03–04): розгортання + фреймворки квантування  
3. **🚀 Виробниче використання** (Модулі 05–06): SLMOps + AI-агенти + виклик функцій
4. **💻 Реалізація** (Модулі 07–08): приклади платформ + набір інструментів Foundry Local

Кожен модуль містить теоретичні матеріали, практичні вправи та приклади коду, готові до виробничого використання.

## Кар’єрні перспективи

**Технічні посади**: Архітектор рішень EdgeAI • Інженер машинного навчання (Edge) • Розробник ШІ для IoT • Розробник мобільного ШІ

**Галузі**: Виробництво 4.0 • Технології охорони здоров’я • Автономні системи • Фінансові технології • Побутова електроніка

**Проєкти для портфоліо**: Системи з кількома агентами • Виробничі застосунки RAG • Кросплатформне розгортання • Оптимізація продуктивності

## Структура репозиторію

```
edgeai-for-beginners/
├── 📖 introduction.md  # Foundation: EdgeAI Overview & Learning Framework
├── 📚 Module01-04/     # Fundamentals → SLMs → Deployment → Optimization  
├── 🔧 Module05-06/     # SLMOps → AI Agents → Function Calling
├── 💻 Module07/        # Platform Samples (VS Code, Windows, Jetson, Mobile)
├── 🏭 Module08/        # Foundry Local Toolkit + 10 Comprehensive Samples
│   ├── samples/01-06/  # Foundation: REST, SDK, RAG, Agents, Routing
│   └── samples/07-10/  # Advanced: API Client, Windows App, Enterprise Agents, Tools
├── 🌐 translations/    # Multi-language support (50+ languages)
└── 📋 STUDY_GUIDE.md   # Structured learning paths & time allocation
```

## Основні переваги курсу

✅ **Поетапне навчання**: Теорія → Практика → Розгортання у виробничому середовищі  
✅ **Реальні приклади**: Microsoft, Japan Airlines, корпоративні впровадження  
✅ **Практичні приклади**: 10 прикладів Foundry Local, 6 практичних занять із Python і 8 блокнотів
✅ **Фокус на продуктивності**: Вимірюйте якість моделі, затримку та використання ресурсів на цільовому пристрої
✅ **Кілька платформ**: Windows, мобільні пристрої, вбудовані системи, гібридні хмарно-периферійні системи  
✅ **Готовність до виробничого використання**: Моніторинг, масштабування, безпека, фреймворки відповідності вимогам

📖 **[Доступний навчальний посібник](STUDY_GUIDE.md)**: Структуровані навчальні шляхи та інструменти самооцінювання; обирайте заняття відповідно до наявного часу.

---

**EdgeAI — це майбутнє розгортання ШІ**: локальна робота з пріоритетом конфіденційності та ефективності. Опануйте ці навички, щоб створювати інтелектуальні застосунки наступного покоління.

## Інші курси

Наша команда створює інші курси! Перегляньте:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j для початківців](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js для початківців](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain для початківців](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Агенти
[![AZD для початківців](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI для початківців](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP для початківців](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![AI-агенти для початківців](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Серія про генеративний ШІ
[![Генеративний ШІ для початківців](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Генеративний ШІ (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Генеративний ШІ (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Генеративний ШІ (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Основи навчання
[![Машинне навчання для початківців](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Наука про дані для початківців](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![ШІ для початківців](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Кібербезпека для початківців](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Веброзробка для початківців](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![Інтернет речей для початківців](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![Розробка XR для початківців](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Серія про Copilot
[![Copilot для парного програмування з ШІ](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot для C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Пригода з Copilot](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

## Отримання допомоги

Якщо ви зіткнулися з труднощами або маєте запитання про створення застосунків ШІ, приєднуйтеся:

[![Discord Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Якщо хочете залишити відгук про продукт або повідомити про помилки під час розробки, відвідайте:

[![Форум розробників Microsoft Foundry](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->