# EdgeAI для начинающих 


![Обложка курса](../../translated_images/ru/cover.eb18d1b9605d754b.webp)

[![Участники GitHub](https://img.shields.io/github/contributors/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/graphs/contributors)
[![Проблемы GitHub](https://img.shields.io/github/issues/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/issues)
[![Запросы на включение изменений GitHub](https://img.shields.io/github/issues-pr/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/pulls)
[![Мы рады вашим запросам на включение изменений](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)

[![Форки GitHub](https://img.shields.io/github/forks/microsoft/edgeai-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/edgeai-for-beginners/fork)


[![Discord Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Выполните следующие действия, чтобы начать работу с этими материалами:

1. **Создайте форк репозитория**: Нажмите [![Форки GitHub](https://img.shields.io/github/forks/microsoft/edgeai-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/edgeai-for-beginners/fork)
2. **Клонируйте репозиторий**:   `git clone https://github.com/microsoft/edgeai-for-beginners.git`
3. [**Присоединяйтесь к Discord Azure AI Foundry, знакомьтесь с экспертами и другими разработчиками**](https://discord.com/invite/ByRwuEEgH4)


### 🌐 Поддержка нескольких языков

#### Переводы поддерживаются [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Арабский](../ar/README.md) | [Бенгальский](../bn/README.md) | [Болгарский](../bg/README.md) | [Бирманский (Мьянма)](../my/README.md) | [Китайский (упрощённый)](../zh-CN/README.md) | [Китайский (традиционный, Гонконг)](../zh-HK/README.md) | [Китайский (традиционный, Макао)](../zh-MO/README.md) | [Китайский (традиционный, Тайвань)](../zh-TW/README.md) | [Хорватский](../hr/README.md) | [Чешский](../cs/README.md) | [Датский](../da/README.md) | [Нидерландский](../nl/README.md) | [Эстонский](../et/README.md) | [Финский](../fi/README.md) | [Французский](../fr/README.md) | [Немецкий](../de/README.md) | [Греческий](../el/README.md) | [Иврит](../he/README.md) | [Хинди](../hi/README.md) | [Венгерский](../hu/README.md) | [Индонезийский](../id/README.md) | [Итальянский](../it/README.md) | [Японский](../ja/README.md) | [Каннада](../kn/README.md) | [Кхмерский](../km/README.md) | [Корейский](../ko/README.md) | [Литовский](../lt/README.md) | [Малайский](../ms/README.md) | [Малаялам](../ml/README.md) | [Маратхи](../mr/README.md) | [Непальский](../ne/README.md) | [Нигерийский пиджин](../pcm/README.md) | [Норвежский](../no/README.md) | [Персидский (Фарси)](../fa/README.md) | [Польский](../pl/README.md) | [Португальский (Бразилия)](../pt-BR/README.md) | [Португальский (Португалия)](../pt-PT/README.md) | [Панджаби (гурмукхи)](../pa/README.md) | [Румынский](../ro/README.md) | [Русский](./README.md) | [Сербский (кириллица)](../sr/README.md) | [Словацкий](../sk/README.md) | [Словенский](../sl/README.md) | [Испанский](../es/README.md) | [Суахили](../sw/README.md) | [Шведский](../sv/README.md) | [Тагальский (Филиппинский)](../tl/README.md) | [Тамильский](../ta/README.md) | [Телугу](../te/README.md) | [Тайский](../th/README.md) | [Турецкий](../tr/README.md) | [Украинский](../uk/README.md) | [Урду](../ur/README.md) | [Вьетнамский](../vi/README.md)

> **Предпочитаете клонировать репозиторий локально??**
>
> В этом репозитории есть переводы более чем на 50 языков, что значительно увеличивает размер загрузки. Чтобы клонировать репозиторий без переводов, используйте выборочное извлечение:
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
> Так вы получите всё необходимое для прохождения курса и значительно ускорите загрузку.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

**Если вам нужны переводы на другие языки, список поддерживаемых языков приведён [здесь](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md)**
## Введение

Добро пожаловать на курс **EdgeAI для начинающих** — ваше подробное путешествие в преобразующий мир периферийного искусственного интеллекта. Этот курс поможет преодолеть разрыв между мощными возможностями ИИ и его практическим применением на периферийных устройствах, позволяя использовать потенциал ИИ непосредственно там, где генерируются данные и необходимо принимать решения.

### Чему вы научитесь

Курс проведёт вас от основ до готовых к промышленной эксплуатации решений и охватывает:
- **Малые языковые модели (SLM)** оптимизированные для периферийных устройств
- **Оптимизация с учётом аппаратного обеспечения** для различных платформ
- **Вывод в реальном времени** с возможностями защиты конфиденциальности
- **Развёртывание в промышленной среде** стратегии для корпоративных приложений

### Почему периферийный ИИ важен

Периферийный ИИ меняет подход к решению важнейших современных задач:
- **Конфиденциальность и безопасность**: Обрабатывайте конфиденциальные данные локально, не передавая их в облако
- **Производительность в реальном времени**: Исключите сетевые задержки в приложениях, критичных ко времени
- **Экономическая эффективность**: Сократите расходы на пропускную способность и облачные вычисления
- **Отказоустойчивая работа**: Сохраняйте работоспособность при перебоях в сети
- **Соответствие нормативным требованиям**: Выполняйте требования к локальному хранению данных

### Периферийный ИИ

Периферийный ИИ подразумевает локальное выполнение алгоритмов ИИ и языковых моделей на оборудовании, рядом с местом генерации данных, без использования облачных ресурсов для вывода. Это сокращает задержки, повышает уровень конфиденциальности и позволяет принимать решения в реальном времени.

### Основные принципы:
- **Вывод на устройстве**: Модели ИИ работают на периферийных устройствах (телефонах, маршрутизаторах, микроконтроллерах и промышленных ПК)
- **Работа без подключения к сети**: Функционирует без постоянного подключения к интернету
- **Низкая задержка**: Мгновенные ответы для систем реального времени
- **Суверенитет данных**: Конфиденциальные данные остаются локально, что повышает безопасность и упрощает соблюдение нормативных требований

### Малые языковые модели (SLM)

Такие SLM, как Phi-4, Mistral-7B и Gemma, представляют собой оптимизированные версии более крупных LLM, обученные или дистиллированные для:
- **Сокращения занимаемой памяти**: Эффективного использования ограниченной памяти периферийных устройств
- **Снижения вычислительной нагрузки**: Оптимизации для процессоров и периферийных графических процессоров
- **Ускорения запуска**: Быстрой инициализации для отзывчивых приложений

Они обеспечивают широкие возможности обработки естественного языка, учитывая ограничения:
- **Встроенных систем**: Устройств IoT и промышленных контроллеров
- **Мобильных устройств**: Смартфонов и планшетов с возможностью работы без подключения к сети
- **Устройств IoT**: Датчиков и интеллектуальных устройств с ограниченными ресурсами
- **Периферийных серверов**: Локальных вычислительных устройств с ограниченными ресурсами графического процессора
- **Персональных компьютеров**: Сценариев развёртывания на настольных компьютерах и ноутбуках

## Модули курса и навигация

| Модуль | Тема | Область изучения | Основное содержание | Уровень | Продолжительность |
|--------|-------|------------|-------------|--------|----------|
| [📖 00 ](./introduction.md) | [Введение в EdgeAI](./introduction.md) | Основы и контекст | Обзор EdgeAI • Применение в отраслях • Введение в SLM • Цели обучения | Начальный | 1–2 ч |
| [📚 01](../../Module01) | [Основы EdgeAI](./Module01/README.md) | Сравнение облачного и периферийного ИИ | Основы EdgeAI • Примеры из реальной жизни • Руководство по реализации • Периферийное развёртывание | Начальный | 3–4 ч |
| [🧠 02](../../Module02) | [Основы моделей SLM](./Module02/README.md) | Семейства моделей и архитектура | Семейство Phi • Семейство Qwen • Семейство Gemma • BitNET • μModel • Phi-Silica | Начальный | 4–5 ч |
| [🚀 03](../../Module03) | [Практика развёртывания SLM](./Module03/README.md) | Локальное и облачное развёртывание | Продвинутое обучение • Локальная среда • Развёртывание в облаке | Средний | 4–5 ч |
| [⚙️ 04](../../Module04) | [Набор инструментов для оптимизации моделей](./Module04/README.md) | Кроссплатформенная оптимизация | Введение • Llama.cpp • Microsoft Olive • OpenVINO • Apple MLX • Обобщение рабочего процесса | Средний | 5–6 ч |
| [🔧 05](../../Module05) | [Промышленная эксплуатация SLMOps](./Module05/README.md) | Эксплуатация в промышленной среде | Введение в SLMOps • Дистилляция моделей • Тонкая настройка • Развёртывание в промышленной среде | Продвинутый | 5–6 ч |
| [🤖 06](../../Module06) | [ИИ-агенты и вызов функций](./Module06/README.md) | Среды разработки агентов и MCP | Введение в агентов • Вызов функций • Протокол контекста модели | Продвинутый | 4–5 ч |
| [💻 07](../../Module07) | [Реализация на платформах](./Module07/README.md) | Примеры для разных платформ | AI Toolkit • Foundry Local • Разработка для Windows | Продвинутый | 3–4 ч |
| [🏭 08](../../Module08) | [Набор инструментов Foundry Local](./Module08/README.md) | Примеры, готовые к промышленному использованию | Примеры приложений (см. подробности ниже) | Экспертный | Различается; см. оценки в разделах |

### 🏭 **Модуль 08: Примеры приложений**

- [01: Быстрый запуск REST-чата](./Module08/samples/01/README.md)
- [02: Интеграция с OpenAI SDK](./Module08/samples/02/README.md)
- [03: Поиск моделей и тестирование производительности](./Module08/samples/03/README.md)
- [04: Приложение RAG на Chainlit](./Module08/samples/04/README.md)
- [05: Оркестрация нескольких агентов](./Module08/samples/05/README.md)
- [06: Маршрутизатор «модели как инструменты»](./Module08/samples/06/README.md)
- [07: Клиент прямого доступа к API](./Module08/samples/07/README.md)
- [08: Приложение чата для Windows 11](./Module08/samples/08/README.md)
- [09: Продвинутая система с несколькими агентами](./Module08/samples/09/README.md)
- [10: Среда Foundry Tools](./Module08/samples/10/README.md)

### 🎓 **Практический семинар: практический учебный план**

Полный комплект материалов для практического семинара с реализациями, готовыми к промышленному использованию:

- **[Руководство к практическому семинару](./Workshop/Readme.md)** — цели и результаты обучения, а также навигация по ресурсам
- **Примеры на Python** (6 занятий) — обновлены с учётом лучших практик, обработки ошибок и подробной документации
- **Блокноты Jupyter** (8 интерактивных блокнотов) — пошаговые руководства с тестированием производительности и её мониторингом
- **Руководства к занятиям** — подробные руководства в формате Markdown для каждого занятия практического семинара
- **Инструменты проверки** — скрипты для проверки качества кода и запуска быстрых тестов

**Что вы создадите:**
- Локальные приложения ИИ-чата с поддержкой потоковой передачи
- Конвейеры RAG с оценкой качества (RAGAS)
- Инструменты для сравнения и тестирования производительности нескольких моделей
- Системы оркестрации нескольких агентов
- Интеллектуальная маршрутизация моделей с выбором по задачам

### 🎙️ **Практикум по агентам: AI Podcast Studio**

Создайте с нуля конвейер производства подкастов на основе ИИ! В этом практическом семинаре вы научитесь создавать полноценную систему с несколькими агентами, которая превращает идеи в профессиональные выпуски подкаста.

**[🎬 Начать практикум AI Podcast Studio](./WorkshopForAgentic/README.md)**

**Ваша задача**: Запустите «Future Bytes» — технический подкаст, полностью созданный ИИ-агентами, которых вы разработаете сами. Без облачных зависимостей и затрат на API — всё работает локально на вашем компьютере.

**Особенности проекта:**
- **🤖 Полноценная оркестрация нескольких агентов** — создайте специализированных ИИ-агентов для исследования, написания текстов и производства аудио
- **🎯 Полный цикл производства** — от выбора темы до готового аудиовыпуска подкаста
- **💻 Полностью локальное развёртывание** — используются Ollama и локальные модели (Qwen-3-8B) для полной конфиденциальности и контроля
- **🎤 Интеграция преобразования текста в речь** - Превращайте сценарии в естественно звучащие диалоги с несколькими участниками
- **✋ Рабочие процессы с участием человека** - Этапы согласования обеспечивают качество, сохраняя автоматизацию

**Обучение в три этапа:**

| Этап | Основная тема | Ключевые навыки | Длительность |
|-----|-------|------------|----------|
| **[Этап 1: знакомство с ИИ-помощниками](./WorkshopForAgentic/md/01.BuildAIAgentWithSLM.md)** | Создайте своего первого ИИ-агента | Интеграция инструментов • Веб-поиск • Решение задач • Агентное рассуждение | 2–3 ч |
| **[Этап 2: соберите команду для продакшена](./WorkshopForAgentic/md/02.AIAgentOrchestrationAndWorkflows.md)** | Оркестрируйте работу нескольких агентов | Координация команды • Рабочие процессы согласования • Интерфейс DevUI • Контроль со стороны человека | 3–4 ч |
| **[Этап 3: оживите свой подкаст](./WorkshopForAgentic/md/03.Multi-SpeakerPodcastGenerationWithVibeVoice.md)** | Создайте аудио для подкаста | Преобразование текста в речь • Синтез речи нескольких участников • Длинные аудиозаписи • Полная автоматизация | 2–3 ч |

**Используемые технологии:**
- **Microsoft Agent Framework** - Оркестрация и координация нескольких агентов
- **Ollama** - Среда выполнения локальных ИИ-моделей (облако не требуется)
- **Qwen-3-8B** - Языковая модель с открытым исходным кодом, оптимизированная для агентных задач
- **API преобразования текста в речь** - Синтез естественной речи для создания подкастов

**Поддержка оборудования:**
- ✅ **Режим CPU** - Работает на любом современном компьютере (Рекомендуется не менее 8 ГБ ОЗУ)
- 🚀 **Ускорение с помощью GPU** - Значительно более быстрый вывод на GPU NVIDIA/и AMD
- ⚡ **Поддержка NPU** - Ускорение с помощью нейропроцессоров нового поколения

**Идеально подходит для:**
- Разработчиков, изучающих системы ИИ с несколькими агентами
- Всех, кто интересуется автоматизацией ИИ и рабочими процессами
- Создателей контента, изучающих производство с помощью ИИ
- Студентов, изучающих практические подходы к оркестрации ИИ

**Начните создавать**: [🎙️ Практический семинар «Студия подкастов на ИИ» →](./WorkshopForAgentic/README.md)

### 📊 **Краткий обзор учебного пути**
- **Начальный уровень**: Модули 01–02: основы Edge AI и семейства моделей SLM
- **Средний уровень**: Модули 03–04: локальное и облачное развертывание, оптимизация моделей
- **Продвинутый уровень**: Модули 05–07: SLMOps, ИИ-агенты и реализация платформы
- **Экспертный уровень**: Модуль 08 с десятью примерами Foundry Local

## Что вы создадите

### 🎯 Основные компетенции
- **Архитектура Edge AI**: Проектирование систем ИИ с приоритетом локальной работы и интеграцией с облаком
- **Оптимизация моделей**: Квантуйте и сжимайте модели для развертывания на периферии, а затем измеряйте качество и производительность на целевом устройстве
- **Развертывание на нескольких платформах**: Windows, мобильные устройства, встроенные системы и гибридные облачно-периферийные системы
- **Эксплуатация в продакшене**: Мониторинг, масштабирование и обслуживание Edge AI в продакшене

### 🏗️ Практические проекты
- **Чат-приложения Foundry Local**: Нативное приложение для Windows 11 с возможностью переключения моделей
- **Системы с несколькими агентами**: Координатор со специализированными агентами для сложных рабочих процессов  
- **Приложения RAG**: Обработка локальных документов с векторным поиском
- **Маршрутизаторы моделей**: Интеллектуальный выбор модели на основе анализа задачи
- **Фреймворки API**: Готовые к продакшену клиенты с потоковой передачей данных и мониторингом работоспособности
- **Кроссплатформенные инструменты**: LangChain/Подходы к интеграции с Semantic Kernel

### 🏢 Применение в отраслях
**Производство** • **Здравоохранение** • **Автономные транспортные средства** • **Умные города** • **Мобильные приложения**

## Быстрый старт

**Рекомендуемый учебный путь** (время зависит от выбранных модулей, примеров и упражнений):

0. **📖 Введение** ([Introduction.md](./introduction.md)): основы EdgeAI + контекст применения в отраслях + структура обучения
1. **📚 Основы** (Модули 01–02): концепции EdgeAI + семейства моделей SLM
2. **⚙️ Оптимизация** (Модули 03–04): развертывание + фреймворки квантования  
3. **🚀 Продакшен** (Модули 05–06): SLMOps + ИИ-агенты + вызов функций
4. **💻 Реализация** (Модули 07–08): примеры платформы + инструментарий Foundry Local

Каждый модуль включает теорию, практические упражнения и готовые к продакшену примеры кода.

## Карьерные перспективы

**Технические должности**: Архитектор решений EdgeAI • Инженер машинного обучения (Edge) • Разработчик ИИ для IoT • Разработчик ИИ для мобильных устройств

**Отрасли**: Производство 4.0 • Медицинские технологии • Автономные системы • Финансовые технологии • Бытовая электроника

**Проекты для портфолио**: Системы с несколькими агентами • Готовые к продакшену приложения RAG • Кроссплатформенное развертывание • Оптимизация производительности

## Структура репозитория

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

## Особенности курса

✅ **Последовательное обучение**: Теория → практика → развертывание в продакшене  
✅ **Реальные примеры**: Microsoft, Japan Airlines, внедрения в корпоративной среде  
✅ **Практические примеры**: 10 примеров Foundry Local, 6 практических занятий по Python и 8 блокнотов
✅ **Особое внимание производительности**: Измеряйте качество модели, задержку и использование ресурсов на целевом устройстве
✅ **Несколько платформ**: Windows, мобильные устройства, встроенные системы, гибридная облачно-периферийная среда  
✅ **Готовность к продакшену**: Мониторинг, масштабирование, безопасность и фреймворки соответствия требованиям

📖 **[Доступно учебное руководство](STUDY_GUIDE.md)**: Структурированные учебные планы и инструменты самооценки; выбирайте занятия с учетом имеющегося времени.

---

**EdgeAI — это будущее развертывания ИИ**: с приоритетом локальной работы, защитой конфиденциальности и высокой эффективностью. Освойте эти навыки, чтобы создавать интеллектуальные приложения нового поколения.

## Другие курсы

Наша команда выпускает и другие курсы! Посмотрите:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j для начинающих](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js для начинающих](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain для начинающих](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Агенты
[![AZD для начинающих](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI для начинающих](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP для начинающих](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![ИИ-агенты для начинающих](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Серия курсов по генеративному ИИ
[![Генеративный ИИ для начинающих](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Генеративный ИИ (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Генеративный ИИ (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Генеративный ИИ (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Основное обучение
[![Машинное обучение для начинающих](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Наука о данных для начинающих](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![ИИ для начинающих](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Кибербезопасность для начинающих](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Веб-разработка для начинающих](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT для начинающих](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![Разработка XR для начинающих](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Серия курсов о Copilot
[![Copilot для парного программирования с ИИ](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot для C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Приключение с Copilot](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

## Получение помощи

Если вы столкнулись с трудностями или у вас есть вопросы о создании приложений на основе ИИ, присоединяйтесь:

[![Discord-сервер Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Если вы хотите оставить отзыв о продукте или сообщить об ошибках, возникших при разработке, посетите:

[![Форум разработчиков Microsoft Foundry](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->