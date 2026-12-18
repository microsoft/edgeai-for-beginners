# EdgeAI pre začiatočníkov 


![Obrázok obálky kurzu](../../translated_images/sk/cover.eb18d1b9605d754b.webp)

[![Prispievatelia na GitHube](https://img.shields.io/github/contributors/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/graphs/contributors)
[![Problémy na GitHube](https://img.shields.io/github/issues/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/issues)
[![Žiadosti o zlúčenie na GitHube](https://img.shields.io/github/issues-pr/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/pulls)
[![Uvítame žiadosti o zlúčenie](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)

[![Forky na GitHube](https://img.shields.io/github/forks/microsoft/edgeai-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/edgeai-for-beginners/fork)


[![Discord Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Ak chcete začať využívať tieto zdroje, postupujte podľa nasledujúcich krokov:

1. **Vytvorte fork repozitára**: Kliknite na [![Forky na GitHube](https://img.shields.io/github/forks/microsoft/edgeai-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/edgeai-for-beginners/fork)
2. **Naklonujte repozitár**:   `git clone https://github.com/microsoft/edgeai-for-beginners.git`
3. [**Pridajte sa na Discord Azure AI Foundry a spoznajte odborníkov a ďalších vývojárov**](https://discord.com/invite/ByRwuEEgH4)


### 🌐 Podpora viacerých jazykov

#### Preklady spravuje [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[arabčina](../ar/README.md) | [bengálčina](../bn/README.md) | [bulharčina](../bg/README.md) | [barmčina (Mjanmarsko)](../my/README.md) | [čínština (zjednodušená)](../zh-CN/README.md) | [čínština (tradičná, Hongkong)](../zh-HK/README.md) | [čínština (tradičná, Macao)](../zh-MO/README.md) | [čínština (tradičná, Taiwan)](../zh-TW/README.md) | [chorvátčina](../hr/README.md) | [čeština](../cs/README.md) | [dánčina](../da/README.md) | [holandčina](../nl/README.md) | [estónčina](../et/README.md) | [fínčina](../fi/README.md) | [francúzština](../fr/README.md) | [nemčina](../de/README.md) | [gréčtina](../el/README.md) | [hebrejčina](../he/README.md) | [hindčina](../hi/README.md) | [maďarčina](../hu/README.md) | [indonézština](../id/README.md) | [taliančina](../it/README.md) | [japončina](../ja/README.md) | [kannadčina](../kn/README.md) | [khmérčina](../km/README.md) | [kórejčina](../ko/README.md) | [litovčina](../lt/README.md) | [malajčina](../ms/README.md) | [malajálamčina](../ml/README.md) | [maráthčina](../mr/README.md) | [nepálčina](../ne/README.md) | [nigerijský pidžin](../pcm/README.md) | [nórčina](../no/README.md) | [perzština (fársí)](../fa/README.md) | [poľština](../pl/README.md) | [portugalčina (Brazília)](../pt-BR/README.md) | [portugalčina (Portugalsko)](../pt-PT/README.md) | [pandžábčina (gurmukhí)](../pa/README.md) | [rumunčina](../ro/README.md) | [ruština](../ru/README.md) | [srbčina (cyrilika)](../sr/README.md) | [slovenčina](./README.md) | [slovinčina](../sl/README.md) | [španielčina](../es/README.md) | [svahilčina](../sw/README.md) | [švédčina](../sv/README.md) | [tagalčina (filipínčina)](../tl/README.md) | [tamilčina](../ta/README.md) | [telugčina](../te/README.md) | [thajčina](../th/README.md) | [turečtina](../tr/README.md) | [ukrajinčina](../uk/README.md) | [urdčina](../ur/README.md) | [vietnamčina](../vi/README.md)

> **Chcete radšej klonovať lokálne??**
>
> Tento repozitár obsahuje preklady do viac než 50 jazykov, čo výrazne zväčšuje objem sťahovaných dát. Ak chcete klonovať bez prekladov, použite čiastočné stiahnutie:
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
> Takto získate všetko potrebné na absolvovanie kurzu a stiahnutie bude oveľa rýchlejšie.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

**Ak chcete podporiť ďalšie jazyky, ich zoznam nájdete [tu](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md)**
## Úvod

Vitajte v kurze **EdgeAI pre začiatočníkov** – vašej komplexnej ceste do transformačného sveta umelej inteligencie na okraji siete. Tento kurz prepája výkonné možnosti AI s praktickým nasadením v reálnom svete na okrajových zariadeniach a umožňuje vám využiť potenciál AI priamo tam, kde vznikajú dáta a kde treba prijímať rozhodnutia.

### Čo sa naučíte

Kurz vás prevedie od základných konceptov až po implementácie pripravené na produkčné nasadenie. Zameriava sa na:
- **Malé jazykové modely (SLM)** optimalizované na nasadenie na okrajových zariadeniach
- **Optimalizáciu zohľadňujúcu hardvér** na rôznych platformách
- **Inferenciu v reálnom čase** s funkciami na ochranu súkromia
- **Produkčné nasadenie** stratégie pre podnikové aplikácie

### Prečo je EdgeAI dôležitá

Edge AI predstavuje zmenu paradigmy, ktorá rieši zásadné výzvy súčasnosti:
- **Súkromie a bezpečnosť**: Spracúvajte citlivé údaje lokálne bez ich vystavenia cloudu
- **Výkon v reálnom čase**: Odstráňte oneskorenie siete pri časovo kritických aplikáciách
- **Nákladová efektívnosť**: Znížte náklady na šírku pásma a cloudové výpočty
- **Odolná prevádzka**: Zachovajte funkčnosť aj počas výpadkov siete
- **Súlad s predpismi**: Splňte požiadavky na suverenitu údajov

### Edge AI

Edge AI označuje spúšťanie algoritmov umelej inteligencie a jazykových modelov lokálne na hardvéri, v blízkosti miesta vzniku dát, bez využívania cloudových zdrojov na inferenciu. Znižuje latenciu, zvyšuje súkromie a umožňuje rozhodovanie v reálnom čase.

### Základné princípy:
- **Inferencia priamo v zariadení**: Modely AI bežia na okrajových zariadeniach (telefónoch, smerovačoch, mikrokontroléroch a priemyselných počítačoch)
- **Možnosť práce offline**: Funguje bez trvalého pripojenia na internet
- **Nízka latencia**: Okamžité odpovede vhodné pre systémy v reálnom čase
- **Suverenita údajov**: Citlivé údaje zostávajú lokálne, čím sa zvyšuje bezpečnosť a súlad s predpismi

### Malé jazykové modely (SLM)

Modely SLM, ako sú Phi-4, Mistral-7B a Gemma, sú optimalizované verzie väčších modelov LLM – trénované alebo destilované s cieľom dosiahnuť:
- **Menšie nároky na pamäť**: Efektívne využitie obmedzenej pamäte okrajových zariadení
- **Nižšie výpočtové nároky**: Optimalizáciu pre výkon CPU a okrajových GPU
- **Rýchlejšie spúšťanie**: Rýchlu inicializáciu pre pohotové aplikácie

Umožňujú využívať výkonné funkcie NLP pri dodržaní obmedzení:
- **Vstavaných systémov**: zariadení IoT a priemyselných riadiacich jednotiek
- **Mobilných zariadení**: smartfónov a tabletov s možnosťou práce offline
- **Zariadení IoT**: senzorov a inteligentných zariadení s obmedzenými zdrojmi
- **Okrajových serverov**: lokálnych procesorových jednotiek s obmedzenými zdrojmi GPU
- **Osobných počítačov**: scenárov nasadenia na stolových a prenosných počítačoch

## Moduly kurzu a navigácia

| Modul | Téma | Oblasť zamerania | Kľúčový obsah | Úroveň | Trvanie |
|--------|-------|------------|-------------|--------|----------|
| [📖 00 ](./introduction.md) | [Úvod do EdgeAI](./introduction.md) | Základy a kontext | Prehľad EdgeAI • Priemyselné aplikácie • Úvod do SLM • Ciele vzdelávania | Začiatočník | 1 – 2 hod. |
| [📚 01](../../Module01) | [Základy EdgeAI](./Module01/README.md) | Porovnanie cloudovej AI a Edge AI | Základy EdgeAI • Prípadové štúdie z praxe • Návod na implementáciu • Nasadenie na okrajových zariadeniach | Začiatočník | 3 – 4 hod. |
| [🧠 02](../../Module02) | [Základy modelov SLM](./Module02/README.md) | Rodiny modelov a architektúra | Rodina Phi • Rodina Qwen • Rodina Gemma • BitNET • μModel • Phi-Silica | Začiatočník | 4 – 5 hod. |
| [🚀 03](../../Module03) | [Prax s nasadzovaním SLM](./Module03/README.md) | Lokálne a cloudové nasadenie | Pokročilé učenie • Lokálne prostredie • Cloudové nasadenie | Stredne pokročilý | 4 – 5 hod. |
| [⚙️ 04](../../Module04) | [Súprava nástrojov na optimalizáciu modelov](./Module04/README.md) | Optimalizácia naprieč platformami | Úvod • Llama.cpp • Microsoft Olive • OpenVINO • Apple MLX • Syntéza pracovného postupu | Stredne pokročilý | 5 – 6 hod. |
| [🔧 05](../../Module05) | [Produkčné operácie SLMOps](./Module05/README.md) | Prevádzka v produkčnom prostredí | Úvod do SLMOps • Destilácia modelov • Doladenie • Produkčné nasadenie | Pokročilý | 5 – 6 hod. |
| [🤖 06](../../Module06) | [Agenti AI a volanie funkcií](./Module06/README.md) | Rámce agentov a MCP | Úvod do agentov • Volanie funkcií • Model Context Protocol | Pokročilý | 4 – 5 hod. |
| [💻 07](../../Module07) | [Implementácia na platformách](./Module07/README.md) | Ukážky naprieč platformami | Súprava nástrojov AI • Foundry Local • Vývoj pre Windows | Pokročilý | 3 – 4 hod. |
| [🏭 08](../../Module08) | [Súprava nástrojov Foundry Local](./Module08/README.md) | Ukážky pripravené na produkčné nasadenie | Ukážkové aplikácie (podrobnosti nižšie) | Expert | Líši sa; odhady nájdete v príslušných častiach |

### 🏭 **Modul 08: Ukážkové aplikácie**

- [01: Rýchly začiatok s chatom REST](./Module08/samples/01/README.md)
- [02: Integrácia súpravy OpenAI SDK](./Module08/samples/02/README.md)
- [03: Vyhľadávanie modelov a porovnávanie výkonu](./Module08/samples/03/README.md)
- [04: Aplikácia RAG s Chainlit](./Module08/samples/04/README.md)
- [05: Orchestrácia viacerých agentov](./Module08/samples/05/README.md)
- [06: Smerovač modelov ako nástrojov](./Module08/samples/06/README.md)
- [07: Priamy klient API](./Module08/samples/07/README.md)
- [08: Chatovacia aplikácia pre Windows 11](./Module08/samples/08/README.md)
- [09: Pokročilý systém viacerých agentov](./Module08/samples/09/README.md)
- [10: Rámec Foundry Tools](./Module08/samples/10/README.md)

### 🎓 **Workshop: Praktická vzdelávacia cesta**

Komplexné materiály praktického workshopu s implementáciami pripravenými na produkčné nasadenie:

- **[Sprievodca workshopom](./Workshop/Readme.md)** - Kompletné ciele a výsledky vzdelávania a navigácia v zdrojoch
- **Ukážky v Pythone** (6 lekcií) - Aktualizované o osvedčené postupy, spracovanie chýb a komplexnú dokumentáciu
- **Poznámkové bloky Jupyter** (8 interaktívnych) - Návody krok za krokom s testami výkonu a jeho monitorovaním
- **Sprievodcovia lekciami** - Podrobné návody v Markdown formáte pre každú lekciu workshopu
- **Nástroje na overenie** - Skripty na kontrolu kvality kódu a spúšťanie základných testov

**Čo vytvoríte:**
- Lokálne chatovacie aplikácie s podporou streamovania
- Pipelines RAG s hodnotením kvality (RAGAS)
- Nástroje na porovnávanie výkonu viacerých modelov
- Systémy na orchestráciu viacerých agentov
- Inteligentné smerovanie modelov s výberom podľa úlohy

### 🎙️ **Workshop pre agentov: Praktická tvorba – AI Podcast Studio**

Vytvorte od základov produkčný proces podcastov s podporou AI! V tomto pútavom workshope sa naučíte vytvoriť kompletný systém viacerých agentov, ktorý premení nápady na profesionálne podcastové epizódy.

**[🎬 Začať workshop AI Podcast Studio](./WorkshopForAgentic/README.md)**

**Vaša úloha**: Spustite technologický podcast „Future Bytes“, ktorý bude fungovať výhradne vďaka agentom AI, ktorých si sami vytvoríte. Bez závislosti od cloudu a nákladov na API – všetko beží lokálne na vašom počítači.

**Čím je tento workshop výnimočný:**
- **🤖 Skutočná orchestrácia viacerých agentov** - Vytvorte špecializovaných agentov AI, ktorí vyhľadávajú informácie, píšu a pripravujú zvukový obsah
- **🎯 Kompletný produkčný proces** - Od výberu témy až po výsledný zvukový záznam podcastu
- **💻 100 % lokálne nasadenie** - Využíva Ollama a lokálne modely (Qwen-3-8B) pre úplné súkromie a kontrolu
- **🎤 Integrácia prevodu textu na reč** - Premeňte scenáre na prirodzene znejúce rozhovory viacerých hovoriacich
- **✋ Pracovné postupy s účasťou človeka** - Schvaľovacie kroky zabezpečujú kvalitu a zároveň zachovávajú automatizáciu

**Vzdelávacia cesta v troch dejstvách:**

| Dejstvo | Zameranie | Kľúčové zručnosti | Trvanie |
|-----|-------|------------|----------|
| **[Dejstvo 1: Zoznámte sa so svojimi AI asistentmi](./WorkshopForAgentic/md/01.BuildAIAgentWithSLM.md)** | Vytvorte svojho prvého AI agenta | Integrácia nástrojov • Vyhľadávanie na webe • Riešenie problémov • Agentové uvažovanie | 2 – 3 hod. |
| **[Dejstvo 2: Zostavte svoj produkčný tím](./WorkshopForAgentic/md/02.AIAgentOrchestrationAndWorkflows.md)** | Orchestrujte viacerých agentov | Koordinácia tímu • Schvaľovacie pracovné postupy • Rozhranie DevUI • Ľudský dohľad | 3 – 4 hod. |
| **[Dejstvo 3: Oživte svoj podcast](./WorkshopForAgentic/md/03.Multi-SpeakerPodcastGenerationWithVibeVoice.md)** | Generujte zvuk podcastu | Prevod textu na reč • Syntéza hlasov viacerých hovoriacich • Dlhé zvukové nahrávky • Úplná automatizácia | 2 – 3 hod. |

**Použité technológie:**
- **Microsoft Agent Framework** - Orchestrácia a koordinácia viacerých agentov
- **Ollama** - Lokálne prostredie na spúšťanie modelov AI (nevyžaduje cloud)
- **Qwen-3-8B** - Jazykový model s otvoreným zdrojovým kódom optimalizovaný na agentové úlohy
- **Rozhrania API na prevod textu na reč** - Syntéza prirodzeného hlasu na generovanie podcastov

**Podpora hardvéru:**
- ✅ **Režim CPU** - Funguje na každom modernom počítači (Odporúča sa aspoň 8 GB RAM)
- 🚀 **Akcelerácia GPU** - Výrazne rýchlejšie odvodzovanie s GPU NVIDIA/a AMD
- ⚡ **Podpora NPU** - Akcelerácia pomocou neurónovej procesorovej jednotky novej generácie

**Ideálne pre:**
- Vývojárov, ktorí sa učia pracovať so systémami AI s viacerými agentmi
- Každého, koho zaujíma automatizácia a pracovné postupy s AI
- Tvorcov obsahu, ktorí skúmajú produkciu s podporou AI
- Študentov, ktorí sa venujú praktickým vzorom orchestrácie AI

**Začnite tvoriť**: [🎙️ Workshop AI Podcast Studio →](./WorkshopForAgentic/README.md)

### 📊 **Prehľad vzdelávacej cesty**
- **Začiatočnícka cesta**: Moduly 01 – 02, ktoré sa venujú základom Edge AI a rodinám modelov SLM
- **Stredne pokročilá cesta**: Moduly 03 – 04, ktoré sa venujú lokálnemu a cloudovému nasadeniu a optimalizácii modelov
- **Pokročilá cesta**: Moduly 05 – 07, ktoré sa venujú SLMOps, AI agentom a implementácii platformy
- **Expertná cesta**: Modul 08 s desiatimi ukážkami Foundry Local

## Čo vytvoríte

### 🎯 Kľúčové kompetencie
- **Architektúra Edge AI**: Navrhujte systémy AI, ktoré uprednostňujú lokálne spracovanie a integrujú cloud
- **Optimalizácia modelov**: Kvantizujte a komprimujte modely na nasadenie na okrajových zariadeniach a potom zmerajte kvalitu a výkon na cieľovom zariadení
- **Nasadenie na viacerých platformách**: Windows, mobilné zariadenia, vstavané systémy a hybridné systémy cloud-edge
- **Prevádzka v produkčnom prostredí**: Monitorovanie, škálovanie a údržba Edge AI v produkčnom prostredí

### 🏗️ Praktické projekty
- **Chatovacie aplikácie Foundry Local**: Natívna aplikácia pre Windows 11 s možnosťou prepínania modelov
- **Systémy s viacerými agentmi**: Koordinátor so špecializovanými agentmi pre zložité pracovné postupy  
- **Aplikácie RAG**: Lokálne spracovanie dokumentov s vektorovým vyhľadávaním
- **Smerovače modelov**: Inteligentný výber modelov na základe analýzy úlohy
- **Rámce API**: Klienti pripravení na produkčné nasadenie so streamovaním a monitorovaním stavu
- **Nástroje pre rôzne platformy**: LangChain/vzory integrácie Semantic Kernel

### 🏢 Odvetvové aplikácie
**Výroba** • **Zdravotníctvo** • **Autonómne vozidlá** • **Inteligentné mestá** • **Mobilné aplikácie**

## Rýchly štart

**Odporúčaná vzdelávacia cesta** (čas závisí od modulov, ukážok a cvičení, ktoré si vyberiete):

0. **📖 Úvod** ([Introduction.md](./introduction.md)): Základy EdgeAI + kontext odvetvia + rámec vzdelávania
1. **📚 Základy** (Moduly 01 – 02): Koncepty EdgeAI + rodiny modelov SLM
2. **⚙️ Optimalizácia** (Moduly 03 – 04): Nasadenie + rámce kvantizácie  
3. **🚀 Produkcia** (Moduly 05 – 06): SLMOps + AI agenti + volanie funkcií
4. **💻 Implementácia** (Moduly 07 – 08): Ukážky platformy + súprava nástrojov Foundry Local

Každý modul obsahuje teóriu, praktické cvičenia a ukážky kódu pripravené na produkčné nasadenie.

## Vplyv na kariéru

**Technické pozície**: Architekt riešení EdgeAI • Inžinier strojového učenia (Edge) • Vývojár AI pre IoT • Vývojár mobilných aplikácií s AI

**Odvetvia**: Priemysel 4.0 • Zdravotnícke technológie • Autonómne systémy • FinTech • Spotrebná elektronika

**Projekty do portfólia**: Systémy s viacerými agentmi • Produkčné aplikácie RAG • Nasadenie na rôznych platformách • Optimalizácia výkonu

## Štruktúra repozitára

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

## Hlavné prednosti kurzu

✅ **Postupné vzdelávanie**: Teória → prax → nasadenie do produkčného prostredia  
✅ **Skutočné prípadové štúdie**: Implementácie spoločností Microsoft, Japan Airlines a ďalších podnikov  
✅ **Praktické ukážky**: 10 ukážok Foundry Local, 6 praktických lekcií Pythonu a 8 poznámkových blokov
✅ **Zameranie na výkon**: Zmerajte kvalitu modelu, latenciu a spotrebu zdrojov na cieľovom zariadení
✅ **Viacero platforiem**: Windows, mobilné zariadenia, vstavané systémy, hybridné prostredia cloud-edge  
✅ **Pripravené na produkčné nasadenie**: Monitorovanie, škálovanie, zabezpečenie a rámce na dodržiavanie predpisov

📖 **[K dispozícii je študijná príručka](STUDY_GUIDE.md)**: Štruktúrované vzdelávacie cesty a nástroje na sebahodnotenie; vyberte si aktivity podľa toho, koľko času máte k dispozícii.

---

**EdgeAI predstavuje budúcnosť nasadzovania AI**: s lokálnym spracovaním na prvom mieste, dôrazom na ochranu súkromia a vysokou efektivitou. Osvojte si tieto zručnosti a vytvárajte ďalšiu generáciu inteligentných aplikácií.

## Ďalšie kurzy

Náš tím pripravuje aj ďalšie kurzy! Pozrite si:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j pre začiatočníkov](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js pre začiatočníkov](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain pre začiatočníkov](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Agenti
[![AZD pre začiatočníkov](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI pre začiatočníkov](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP pre začiatočníkov](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![AI agenti pre začiatočníkov](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Séria o generatívnej AI
[![Generatívna AI pre začiatočníkov](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Generatívna AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Generatívna AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Generatívna AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Základné vzdelávanie
[![Strojové učenie pre začiatočníkov](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Dátová veda pre začiatočníkov](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![AI pre začiatočníkov](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Kybernetická bezpečnosť pre začiatočníkov](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Tvorba webových stránok pre začiatočníkov](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT pre začiatočníkov](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![Vývoj XR pre začiatočníkov](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Séria Copilot
[![Copilot na párové programovanie s AI](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot pre C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Dobrodružstvo s Copilotom](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

## Pomoc

Ak sa zaseknete alebo máte otázky o tvorbe aplikácií AI, pridajte sa:

[![Discord Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Ak chcete poskytnúť spätnú väzbu k produktu alebo nahlásiť chyby, navštívte:

[![Fórum vývojárov Microsoft Foundry](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->