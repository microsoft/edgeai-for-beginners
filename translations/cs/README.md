# EdgeAI pro začátečníky 


![Obrázek obálky kurzu](../../translated_images/cs/cover.eb18d1b9605d754b.webp)

[![Přispěvatelé na GitHubu](https://img.shields.io/github/contributors/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/graphs/contributors)
[![Problémy na GitHubu](https://img.shields.io/github/issues/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/issues)
[![Žádosti o začlenění změn na GitHubu](https://img.shields.io/github/issues-pr/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/pulls)
[![Příspěvky vítány](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)

[![Forky na GitHubu](https://img.shields.io/github/forks/microsoft/edgeai-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/edgeai-for-beginners/fork)


[![Discord Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Začněte s těmito zdroji podle následujících kroků:

1. **Vytvořte fork repozitáře**: Klikněte na [![forky na GitHubu](https://img.shields.io/github/forks/microsoft/edgeai-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/edgeai-for-beginners/fork)
2. **Naklonujte repozitář**:   `git clone https://github.com/microsoft/edgeai-for-beginners.git`
3. [**Připojte se k Discordu Azure AI Foundry a seznamte se s odborníky a dalšími vývojáři**](https://discord.com/invite/ByRwuEEgH4)


### 🌐 Podpora více jazyků

#### Překlady spravované pomocí [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabština](../ar/README.md) | [Bengálština](../bn/README.md) | [Bulharština](../bg/README.md) | [Barmština (Myanmar)](../my/README.md) | [Čínština (Zjednodušená)](../zh-CN/README.md) | [Čínština (Tradiční, Hongkong)](../zh-HK/README.md) | [Čínština (Tradiční, Macao)](../zh-MO/README.md) | [Čínština (Tradiční, Tchaj-wan)](../zh-TW/README.md) | [Chorvatština](../hr/README.md) | [Čeština](./README.md) | [Dánština](../da/README.md) | [Nizozemština](../nl/README.md) | [Estonština](../et/README.md) | [Finština](../fi/README.md) | [Francouzština](../fr/README.md) | [Němčina](../de/README.md) | [Řečtina](../el/README.md) | [Hebrejština](../he/README.md) | [Hindština](../hi/README.md) | [Maďarština](../hu/README.md) | [Indonéština](../id/README.md) | [Italština](../it/README.md) | [Japonština](../ja/README.md) | [Kannadština](../kn/README.md) | [Khmerština](../km/README.md) | [Korejština](../ko/README.md) | [Litevština](../lt/README.md) | [Malajština](../ms/README.md) | [Malajálamština](../ml/README.md) | [Maráthština](../mr/README.md) | [Nepálština](../ne/README.md) | [Nigerijský pidžin](../pcm/README.md) | [Norština](../no/README.md) | [Perština (Fársí)](../fa/README.md) | [Polština](../pl/README.md) | [Portugalština (Brazílie)](../pt-BR/README.md) | [Portugalština (Portugalsko)](../pt-PT/README.md) | [Paňdžábština (Gurmukhí)](../pa/README.md) | [Rumunština](../ro/README.md) | [Ruština](../ru/README.md) | [Srbština (Cyrilice)](../sr/README.md) | [Slovenština](../sk/README.md) | [Slovinština](../sl/README.md) | [Španělština](../es/README.md) | [Svahilština](../sw/README.md) | [Švédština](../sv/README.md) | [Tagalština (Filipínština)](../tl/README.md) | [Tamilština](../ta/README.md) | [Telugština](../te/README.md) | [Thajština](../th/README.md) | [Turečtina](../tr/README.md) | [Ukrajinština](../uk/README.md) | [Urdština](../ur/README.md) | [Vietnamština](../vi/README.md)

> **Preferujete místní klonování??**
>
> Tento repozitář obsahuje překlady do více než 50 jazyků, což výrazně zvětšuje velikost stahování. Chcete-li klonovat repozitář bez překladů, použijte řídké stažení:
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
> Tím získáte vše potřebné k dokončení kurzu a stahování bude mnohem rychlejší.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

**Chcete-li, aby byly podporovány další překlady, jejich seznam najdete [zde](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md)**
## Úvod

Vítejte v kurzu **EdgeAI pro začátečníky** – komplexní průvodce transformačním světem umělé inteligence na okraji sítě. Tento kurz propojuje výkonné možnosti AI s praktickým nasazením v reálném světě na okrajových zařízeních a umožňuje vám využít potenciál AI přímo tam, kde vznikají data a kde je třeba rozhodovat.

### Co se naučíte

Kurz vás provede od základních konceptů až po implementace připravené pro produkční prostředí a zaměří se na:
- **Malé jazykové modely (SLM)** optimalizované pro nasazení na okrajových zařízeních
- **Optimalizace s ohledem na hardware** napříč různými platformami
- **Odvozování v reálném čase** s možnostmi ochrany soukromí
- **Nasazení do produkčního prostředí** strategie pro podnikové aplikace

### Proč je EdgeAI důležitá

Edge AI představuje změnu paradigmatu, která řeší zásadní moderní výzvy:
- **Ochrana soukromí a zabezpečení**: Zpracovávejte citlivá data lokálně, aniž by byla vystavena cloudu
- **Výkon v reálném čase**: Odstraňte latenci sítě u aplikací citlivých na čas
- **Nákladová efektivita**: Snižte náklady na šířku pásma a cloudové výpočty
- **Odolný provoz**: Zachovejte funkčnost i při výpadcích sítě
- **Soulad s předpisy**: Splňte požadavky na suverenitu dat

### Edge AI

Edge AI označuje spouštění algoritmů umělé inteligence a jazykových modelů lokálně na hardwaru, blízko místa vzniku dat, bez závislosti na cloudových zdrojích pro odvozování. Snižuje latenci, posiluje ochranu soukromí a umožňuje rozhodování v reálném čase.

### Základní principy:
- **Odvozování na zařízení**: Modely AI běží na okrajových zařízeních (telefony, routery, mikrokontroléry, průmyslové počítače)
- **Možnost provozu offline**: Funguje bez trvalého připojení k internetu
- **Nízká latence**: Okamžité odpovědi vhodné pro systémy pracující v reálném čase
- **Suverenita dat**: Citlivá data zůstávají lokálně, což zvyšuje zabezpečení a usnadňuje dodržování předpisů

### Malé jazykové modely (SLM)

Modely SLM, jako jsou Phi-4, Mistral-7B a Gemma, jsou optimalizované verze větších LLM, které byly natrénovány nebo destilovány pro:
- **Menší nároky na paměť**: Efektivní využití omezené paměti okrajových zařízení
- **Nižší výpočetní nároky**: Optimalizace pro výkon procesorů CPU a okrajových GPU
- **Rychlejší spouštění**: Rychlá inicializace pro pohotové aplikace

Umožňují využívat výkonné možnosti NLP a zároveň splňují omezení:
- **Vestavěných systémů**: zařízení IoT a průmyslových řídicích jednotek
- **Mobilních zařízení**: chytrých telefonů a tabletů s možností provozu offline
- **Zařízení IoT**: senzorů a chytrých zařízení s omezenými prostředky
- **Okrajových serverů**: lokálních procesorových jednotek s omezenými prostředky GPU
- **Osobních počítačů**: scénářů nasazení na stolních a přenosných počítačích

## Moduly kurzu a navigace

| Modul | Téma | Oblast zaměření | Klíčový obsah | Úroveň | Délka |
|--------|-------|------------|-------------|--------|----------|
| [📖 00 ](./introduction.md) | [Úvod do EdgeAI](./introduction.md) | Základy a kontext | Přehled EdgeAI • Průmyslové aplikace • Úvod do SLM • Cíle učení | Začátečník | 1–2 hodiny |
| [📚 01](../../Module01) | [Základy EdgeAI](./Module01/README.md) | Srovnání cloudové a okrajové AI | Základy EdgeAI • Případové studie z reálného světa • Průvodce implementací • Nasazení na okrajových zařízeních | Začátečník | 3–4 hodiny |
| [🧠 02](../../Module02) | [Základy modelů SLM](./Module02/README.md) | Rodiny modelů a architektura | Rodina Phi • Rodina Qwen • Rodina Gemma • BitNET • μModel • Phi-Silica | Začátečník | 4–5 hodin |
| [🚀 03](../../Module03) | [Praktické nasazení SLM](./Module03/README.md) | Lokální a cloudové nasazení | Pokročilé vzdělávání • Lokální prostředí • Cloudové nasazení | Středně pokročilý | 4–5 hodin |
| [⚙️ 04](../../Module04) | [Sada nástrojů pro optimalizaci modelů](./Module04/README.md) | Optimalizace napříč platformami | Úvod • Llama.cpp • Microsoft Olive • OpenVINO • Apple MLX • Syntéza pracovního postupu | Středně pokročilý | 5–6 hodin |
| [🔧 05](../../Module05) | [SLMOps v produkčním prostředí](./Module05/README.md) | Provoz v produkčním prostředí | Úvod do SLMOps • Destilace modelů • Doladění • Nasazení do produkčního prostředí | Pokročilý | 5–6 hodin |
| [🤖 06](../../Module06) | [Agenti AI a volání funkcí](./Module06/README.md) | Rámce agentů a MCP | Úvod do agentů • Volání funkcí • Model Context Protocol | Pokročilý | 4–5 hodin |
| [💻 07](../../Module07) | [Implementace na platformách](./Module07/README.md) | Ukázky napříč platformami | AI Toolkit • Foundry Local • Vývoj pro Windows | Pokročilý | 3–4 hodiny |
| [🏭 08](../../Module08) | [Sada nástrojů Foundry Local](./Module08/README.md) | Ukázky připravené pro produkční prostředí | Ukázkové aplikace (podrobnosti viz níže) | Expert | Liší se; odhady najdete v příslušné části |

### 🏭 **Modul 08: Ukázkové aplikace**

- [01: Rychlý start chatu REST](./Module08/samples/01/README.md)
- [02: Integrace OpenAI SDK](./Module08/samples/02/README.md)
- [03: Vyhledávání modelů a srovnávací testy](./Module08/samples/03/README.md)
- [04: Aplikace RAG v Chainlit](./Module08/samples/04/README.md)
- [05: Orchestrace více agentů](./Module08/samples/05/README.md)
- [06: Směrovač modelů jako nástrojů](./Module08/samples/06/README.md)
- [07: Přímý klient API](./Module08/samples/07/README.md)
- [08: Chatovací aplikace pro Windows 11](./Module08/samples/08/README.md)
- [09: Pokročilý systém více agentů](./Module08/samples/09/README.md)
- [10: Framework Foundry Tools](./Module08/samples/10/README.md)

### 🎓 **Workshop: Praktická vzdělávací cesta**

Komplexní materiály praktického workshopu s implementacemi připravenými pro produkční prostředí:

- **[Průvodce workshopem](./Workshop/Readme.md)** - Kompletní cíle učení, výsledky a navigace ke zdrojům
- **Ukázky v Pythonu** (6 lekcí) - Aktualizováno o osvědčené postupy, zpracování chyb a komplexní dokumentaci
- **Notebooky Jupyter** (8 interaktivních) - Návody krok za krokem s benchmarky a sledováním výkonu
- **Průvodce lekcemi** - Podrobné průvodce v Markdownu pro každou lekci workshopu
- **Nástroje pro ověřování** - Skripty k ověření kvality kódu a spouštění rychlých testů

**Co vytvoříte:**
- Lokální chatovací aplikace s AI a podporou streamování
- Potrubí RAG s vyhodnocováním kvality (RAGAS)
- Nástroje pro srovnávání a porovnávání více modelů
- Systémy pro orchestraci více agentů
- Inteligentní směrování modelů s výběrem podle úloh

### 🎙️ **Workshop o agentních systémech: Praktická práce – Podcastové studio AI**

Vytvořte od základů produkční potrubí podcastů využívající AI! V tomto poutavém workshopu se naučíte vytvořit kompletní systém více agentů, který promění nápady v profesionální podcastové epizody.

**[🎬 Spustit workshop Podcastové studio AI](./WorkshopForAgentic/README.md)**

**Vaším úkolem**: Spusťte „Future Bytes“ — technologický podcast poháněný výhradně agenty AI, které si sami vytvoříte. Bez závislosti na cloudu a bez nákladů na API — vše běží lokálně na vašem počítači.

**Čím je to jedinečné:**
- **🤖 Skutečná orchestrace více agentů** - Vytvořte specializované agenty AI, kteří vyhledávají informace, píší a vytvářejí zvuk
- **🎯 Kompletní produkční potrubí** - Od výběru tématu až po výsledný zvukový záznam podcastu
- **💻 100% lokální nasazení** - Využívá Ollama a lokální modely (Qwen-3-8B) pro úplné soukromí a kontrolu
- **🎤 Integrace převodu textu na řeč** - Převádějte scénáře na přirozeně znějící konverzace s více mluvčími
- **✋ Pracovní postupy s člověkem v procesu** - Schvalovací kroky zajišťují kvalitu při zachování automatizace

**Tříaktová vzdělávací cesta:**

| Akt | Zaměření | Klíčové dovednosti | Délka |
|-----|-------|------------|----------|
| **[Akt 1: Seznamte se se svými AI asistenty](./WorkshopForAgentic/md/01.BuildAIAgentWithSLM.md)** | Vytvořte svého prvního AI agenta | Integrace nástrojů • Vyhledávání na webu • Řešení problémů • Agentní uvažování | 2–3 hodiny |
| **[Akt 2: Sestavte svůj produkční tým](./WorkshopForAgentic/md/02.AIAgentOrchestrationAndWorkflows.md)** | Orchestrace více agentů | Koordinace týmu • Schvalovací pracovní postupy • Rozhraní DevUI • Lidský dohled | 3–4 hodiny |
| **[Akt 3: Vdechněte svému podcastu život](./WorkshopForAgentic/md/03.Multi-SpeakerPodcastGenerationWithVibeVoice.md)** | Generování zvuku podcastu | Převod textu na řeč • Syntéza více hlasů • Dlouhé zvukové nahrávky • Plná automatizace | 2–3 hodiny |

**Použité technologie:**
- **Microsoft Agent Framework** - Orchestrace a koordinace více agentů
- **Ollama** - Lokální běhové prostředí pro modely AI (není potřeba cloud)
- **Qwen-3-8B** - Jazykový model s otevřeným zdrojovým kódem optimalizovaný pro agentní úlohy
- **Rozhraní API pro převod textu na řeč** - Syntéza přirozeného hlasu pro generování podcastů

**Podpora hardwaru:**
- ✅ **Režim CPU** - Funguje na každém moderním počítači (doporučeno alespoň 8 GB RAM)
- 🚀 **Akcelerace GPU** - Výrazně rychlejší odvozování s GPU NVIDIA/a AMD
- ⚡ **Podpora NPU** - Akcelerace pomocí neuronových procesorových jednotek nové generace

**Ideální pro:**
- Vývojáře, kteří se učí pracovat se systémy AI s více agenty
- Všechny, které zajímá automatizace a pracovní postupy s AI
- Tvůrce obsahu, kteří zkoumají produkci podporovanou AI
- Studenty studující praktické vzory orchestrace AI

**Začněte tvořit**: [🎙️ Praktický workshop AI Podcast Studio →](./WorkshopForAgentic/README.md)

### 📊 **Shrnutí vzdělávací cesty**
- **Cesta pro začátečníky**: Moduly 01–02, věnované základům Edge AI a rodinám modelů SLM
- **Cesta pro pokročilé začátečníky**: Moduly 03–04, věnované místnímu a cloudovému nasazení a optimalizaci modelů
- **Pokročilá cesta**: Moduly 05–07, věnované SLMOps, agentům AI a implementaci platformy
- **Expertní cesta**: Modul 08 s deseti ukázkami Foundry Local

## Co vytvoříte

### 🎯 Klíčové kompetence
- **Architektura Edge AI**: Navrhujte systémy AI, které upřednostňují lokální zpracování a integrují cloud
- **Optimalizace modelů**: Kvantizujte a komprimujte modely pro nasazení na okrajových zařízeních a poté změřte kvalitu a výkon na cílovém zařízení
- **Nasazení na více platformách**: Windows, mobilní zařízení, vestavěné systémy a hybridní systémy cloud-edge
- **Provoz v produkci**: Monitorování, škálování a údržba Edge AI v produkčním prostředí

### 🏗️ Praktické projekty
- **Chatovací aplikace Foundry Local**: Nativní aplikace pro Windows 11 s možností přepínání modelů
- **Systémy s více agenty**: Koordinátor se specializovanými agenty pro složité pracovní postupy  
- **Aplikace RAG**: Lokální zpracování dokumentů s vektorovým vyhledáváním
- **Směrovače modelů**: Inteligentní výběr modelů na základě analýzy úloh
- **Rámce API**: Klienti připravení pro produkční prostředí se streamováním a monitorováním stavu
- **Nástroje pro více platforem**: LangChain/vzory integrace Semantic Kernel

### 🏢 Aplikace v odvětvích
**Výroba** • **Zdravotnictví** • **Autonomní vozidla** • **Chytrá města** • **Mobilní aplikace**

## Rychlý začátek

**Doporučená vzdělávací cesta** (doba závisí na modulech, ukázkách a cvičeních, které si vyberete):

0. **📖 Úvod** ([Introduction.md](./introduction.md)): Základy EdgeAI + kontext odvětví + rámec vzdělávání
1. **📚 Základy** (Moduly 01–02): Koncepty EdgeAI + rodiny modelů SLM
2. **⚙️ Optimalizace** (Moduly 03–04): Nasazení + rámce kvantizace  
3. **🚀 Produkce** (Moduly 05–06): SLMOps + agenti AI + volání funkcí
4. **💻 Implementace** (Moduly 07–08): Ukázky platformy + sada nástrojů Foundry Local

Každý modul zahrnuje teorii, praktická cvičení a ukázky kódu připravené pro produkční prostředí.

## Dopad na kariéru

**Technické pozice**: Architekt řešení EdgeAI • Inženýr strojového učení (Edge) • Vývojář AI pro IoT • Vývojář mobilní AI

**Odvětví**: Průmysl 4.0 • Zdravotnické technologie • Autonomní systémy • FinTech • Spotřební elektronika

**Projekty do portfolia**: Systémy s více agenty • Produkční aplikace RAG • Nasazení napříč platformami • Optimalizace výkonu

## Struktura úložiště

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

## Přednosti kurzu

✅ **Postupné vzdělávání**: Teorie → Praxe → Nasazení do produkce  
✅ **Skutečné případové studie**: Microsoft, Japan Airlines a podniková nasazení  
✅ **Praktické ukázky**: 10 ukázek Foundry Local, 6 workshopových lekcí Pythonu a 8 notebooků
✅ **Důraz na výkon**: Změřte kvalitu modelu, latenci a využití prostředků na cílovém zařízení
✅ **Více platforem**: Windows, mobilní zařízení, vestavěné systémy, hybridní cloud-edge  
✅ **Připraveno pro produkci**: Monitorování, škálování, zabezpečení a rámce souladu s předpisy

📖 **[K dispozici je studijní příručka](STUDY_GUIDE.md)**: Strukturované vzdělávací cesty a nástroje pro sebehodnocení; vyberte si aktivity podle času, který máte k dispozici.

---

**EdgeAI představuje budoucnost nasazování AI**: s lokálním zpracováním na prvním místě, ochranou soukromí a vysokou efektivitou. Osvojte si tyto dovednosti a vytvářejte novou generaci inteligentních aplikací.

## Další kurzy

Náš tým připravuje další kurzy! Podívejte se na:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j pro začátečníky](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js pro začátečníky](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain pro začátečníky](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Agenti
[![AZD pro začátečníky](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI pro začátečníky](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP pro začátečníky](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Agenti AI pro začátečníky](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Série o generativní AI
[![Generativní AI pro začátečníky](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Generativní AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Generativní AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Generativní AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Základy
[![Strojové učení pro začátečníky](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Datová věda pro začátečníky](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![AI pro začátečníky](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Kybernetická bezpečnost pro začátečníky](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Vývoj webu pro začátečníky](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT pro začátečníky](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![Vývoj XR pro začátečníky](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Série Copilot
[![Copilot pro programování ve dvojici s AI](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot pro C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Dobrodružství s Copilotem](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

## Získejte pomoc

Pokud se zaseknete nebo budete mít otázky ohledně vytváření aplikací AI, připojte se:

[![Discord Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Pokud chcete poskytnout zpětnou vazbu k produktu nebo nahlásit chyby při jeho vytváření, navštivte:

[![Fórum vývojářů Microsoft Foundry](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->