# EdgeAI for begyndere 


![Billede af kursusforsiden](../../translated_images/da/cover.eb18d1b9605d754b.webp)

[![Bidragydere på GitHub](https://img.shields.io/github/contributors/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/graphs/contributors)
[![GitHub-problemer](https://img.shields.io/github/issues/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/issues)
[![GitHub-pullanmodninger](https://img.shields.io/github/issues-pr/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/pulls)
[![Pullanmodninger er velkomne](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)

[![GitHub-forgreninger](https://img.shields.io/github/forks/microsoft/edgeai-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/edgeai-for-beginners/fork)


[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Følg disse trin for at komme i gang med at bruge disse ressourcer:

1. **Opret en fork af lageret**: Klik på [![GitHub-forgreninger](https://img.shields.io/github/forks/microsoft/edgeai-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/edgeai-for-beginners/fork)
2. **Klon lageret**:   `git clone https://github.com/microsoft/edgeai-for-beginners.git`
3. [**Deltag i Azure AI Foundry Discord, og mød eksperter og andre udviklere**](https://discord.com/invite/ByRwuEEgH4)


### 🌐 Flersproget support

#### Oversættelser vedligeholdes med [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabisk](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgarsk](../bg/README.md) | [Burmesisk (Myanmar)](../my/README.md) | [Kinesisk (Forenklet)](../zh-CN/README.md) | [Kinesisk (Traditionelt, Hongkong)](../zh-HK/README.md) | [Kinesisk (Traditionelt, Macao)](../zh-MO/README.md) | [Kinesisk (Traditionelt, Taiwan)](../zh-TW/README.md) | [Kroatisk](../hr/README.md) | [Tjekkisk](../cs/README.md) | [Dansk](./README.md) | [Hollandsk](../nl/README.md) | [Estisk](../et/README.md) | [Finsk](../fi/README.md) | [Fransk](../fr/README.md) | [Tysk](../de/README.md) | [Græsk](../el/README.md) | [Hebraisk](../he/README.md) | [Hindi](../hi/README.md) | [Ungarsk](../hu/README.md) | [Indonesisk](../id/README.md) | [Italiensk](../it/README.md) | [Japansk](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Koreansk](../ko/README.md) | [Litauisk](../lt/README.md) | [Malajisk](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepalesisk](../ne/README.md) | [Nigeriansk pidgin](../pcm/README.md) | [Norsk](../no/README.md) | [Persisk (Farsi)](../fa/README.md) | [Polsk](../pl/README.md) | [Portugisisk (Brasilien)](../pt-BR/README.md) | [Portugisisk (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Rumænsk](../ro/README.md) | [Russisk](../ru/README.md) | [Serbisk (Kyrillisk)](../sr/README.md) | [Slovakisk](../sk/README.md) | [Slovensk](../sl/README.md) | [Spansk](../es/README.md) | [Swahili](../sw/README.md) | [Svensk](../sv/README.md) | [Tagalog (Filippinsk)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Tyrkisk](../tr/README.md) | [Ukrainsk](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamesisk](../vi/README.md)

> **Foretrækker du at klone lokalt??**
>
> Dette lager indeholder oversættelser til mere end 50 sprog, hvilket øger downloadstørrelsen betydeligt. Hvis du vil klone uden oversættelserne, skal du bruge sparse checkout:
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
> Så får du alt, hvad du behøver for at gennemføre kurset, med en meget hurtigere download.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

**Hvis du ønsker understøttelse af flere oversættelser, er de understøttede sprog angivet [her](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md)**
## Introduktion

Velkommen til **EdgeAI for begyndere** – din omfattende rejse ind i den transformerende verden af edge-kunstig intelligens. Dette kursus bygger bro mellem kraftfulde AI-funktioner og praktisk implementering i den virkelige verden på edge-enheder, så du kan udnytte AI's potentiale direkte dér, hvor data genereres, og beslutninger skal træffes.

### Det lærer du

Dette kursus fører dig fra grundlæggende begreber til implementeringer, der er klar til produktion, og dækker:
- **Små sprogmodeller (SLM'er)** optimeret til implementering på edge-enheder
- **Hardwarebevidst optimering** på tværs af forskellige platforme
- **Inferens i realtid** med funktioner, der beskytter privatlivet
- **Produktionsimplementering** strategier til virksomhedsprogrammer

### Derfor er EdgeAI vigtigt

Edge AI markerer et paradigmeskift, der løser centrale moderne udfordringer:
- **Privatliv og sikkerhed**: Behandl følsomme data lokalt uden at eksponere dem for skyen
- **Ydeevne i realtid**: Fjern netværksforsinkelse for tidskritiske programmer
- **Omkostningseffektivitet**: Reducer udgifterne til båndbredde og cloud computing
- **Robust drift**: Bevar funktionaliteten under netværksafbrydelser
- **Overholdelse af regler**: Opfyld kravene til datasuverænitet

### Edge AI

Edge AI betyder, at AI-algoritmer og sprogmodeller køres lokalt på hardware tæt på det sted, hvor data genereres, uden at inferens er afhængig af cloudressourcer. Det reducerer latenstiden, øger privatlivsbeskyttelsen og muliggør beslutningstagning i realtid.

### Grundprincipper:
- **Inferens på enheden**: AI-modeller kører på edge-enheder (telefoner, routere, mikrokontrollere, industrielle pc'er)
- **Offlinefunktion**: Fungerer uden vedvarende internetforbindelse
- **Lav latenstid**: Øjeblikkelige svar, der egner sig til realtidssystemer
- **Datasuverænitet**: Holder følsomme data lokalt og forbedrer dermed sikkerheden og overholdelsen af regler

### Små sprogmodeller (SLM'er)

SLM'er som Phi-4, Mistral-7B og Gemma er optimerede versioner af større LLM'er, der er trænet eller destilleret med henblik på:
- **Mindre hukommelsesforbrug**: Effektiv udnyttelse af den begrænsede hukommelse på edge-enheder
- **Lavere beregningsbehov**: Optimeret til CPU- og edge-GPU-ydeevne
- **Hurtigere opstart**: Hurtig initialisering af responsive programmer

De muliggør avancerede NLP-funktioner og overholder samtidig begrænsningerne for:
- **Indlejrede systemer**: IoT-enheder og industrielle styreenheder
- **Mobilenheder**: Smartphones og tablets med offlinefunktioner
- **IoT-enheder**: Sensorer og smarte enheder med begrænsede ressourcer
- **Edgeservere**: Lokale behandlingsenheder med begrænsede GPU-ressourcer
- **Personlige computere**: Implementering på stationære og bærbare computere

## Kursusmoduler og navigation

| Modul | Emne | Fokusområde | Vigtigt indhold | Niveau | Varighed |
|--------|-------|------------|-------------|--------|----------|
| [📖 00 ](./introduction.md) | [Introduktion til EdgeAI](./introduction.md) | Grundlag og kontekst | Oversigt over EdgeAI • Brancheanvendelser • Introduktion til SLM'er • Læringsmål | Begynder | 1-2 timer |
| [📚 01](../../Module01) | [Grundlæggende EdgeAI](./Module01/README.md) | Sammenligning af cloud- og edge-AI | Grundlæggende EdgeAI • Virkelige casestudier • Implementeringsvejledning • Edge-implementering | Begynder | 3-4 timer |
| [🧠 02](../../Module02) | [Grundlæggende SLM-modeller](./Module02/README.md) | Modelfamilier og arkitektur | Phi-familien • Qwen-familien • Gemma-familien • BitNET • μModel • Phi-Silica | Begynder | 4-5 timer |
| [🚀 03](../../Module03) | [Praktisk implementering af SLM'er](./Module03/README.md) | Lokal implementering og cloudimplementering | Videregående læring • Lokalt miljø • Cloudimplementering | Mellemniveau | 4-5 timer |
| [⚙️ 04](../../Module04) | [Værktøjssæt til modeloptimering](./Module04/README.md) | Optimering på tværs af platforme | Introduktion • Llama.cpp • Microsoft Olive • OpenVINO • Apple MLX • Arbejdsgangssyntese | Mellemniveau | 5-6 timer |
| [🔧 05](../../Module05) | [SLMOps i produktion](./Module05/README.md) | Drift i produktion | Introduktion til SLMOps • Modeldestillering • Finjustering • Produktionsimplementering | Avanceret | 5-6 timer |
| [🤖 06](../../Module06) | [AI-agenter og funktionskald](./Module06/README.md) | Agentrammer og MCP | Introduktion til agenter • Funktionskald • Model Context Protocol | Avanceret | 4-5 timer |
| [💻 07](../../Module07) | [Platformimplementering](./Module07/README.md) | Eksempler på tværs af platforme | AI Toolkit • Foundry Local • Windows-udvikling | Avanceret | 3-4 timer |
| [🏭 08](../../Module08) | [Foundry Local-værktøjssæt](./Module08/README.md) | Eksempler, der er klar til produktion | Eksempelprogrammer (se detaljer nedenfor) | Ekspert | Varierer; se estimater i afsnittet |

### 🏭 **Modul 08: Eksempelprogrammer**

- [01: Hurtigstart til REST-chat](./Module08/samples/01/README.md)
- [02: OpenAI SDK-integration](./Module08/samples/02/README.md)
- [03: Modelopdagelse og benchmarking](./Module08/samples/03/README.md)
- [04: Chainlit RAG-program](./Module08/samples/04/README.md)
- [05: Orkestrering af flere agenter](./Module08/samples/05/README.md)
- [06: Router til modeller som værktøjer](./Module08/samples/06/README.md)
- [07: Direkte API-klient](./Module08/samples/07/README.md)
- [08: Chatprogram til Windows 11](./Module08/samples/08/README.md)
- [09: Avanceret system med flere agenter](./Module08/samples/09/README.md)
- [10: Foundry-værktøjsramme](./Module08/samples/10/README.md)

### 🎓 **Workshop: Praktisk læringsforløb**

Omfattende praktisk workshopmateriale med implementeringer, der er klar til produktion:

- **[Workshopvejledning](./Workshop/Readme.md)** - Komplette læringsmål, resultater og ressourcenavigation
- **Python-eksempler** (6 sessioner) - Opdateret med bedste praksis, fejlhåndtering og omfattende dokumentation
- **Jupyter-notesbøger** (8 interaktive) - Trinvis vejledning med benchmarks og overvågning af ydeevne
- **Sessionsvejledninger** - Detaljerede Markdown-vejledninger til hver workshopsession
- **Valideringsværktøjer** - Scripts til at kontrollere kodekvalitet og køre smoke tests

**Det kommer du til at bygge:**
- Lokale AI-chatprogrammer med understøttelse af streaming
- RAG-pipelines med kvalitetsevaluering (RAGAS)
- Værktøjer til benchmarking og sammenligning af flere modeller
- Orkestreringssystemer med flere agenter
- Intelligent modelrouting med opgavebaseret udvælgelse

### 🎙️ **Workshop om agentisk AI: Praktisk arbejde – AI-podcaststudiet**

Byg fra bunden en AI-drevet pipeline til podcastproduktion! Denne medrivende workshop lærer dig at skabe et komplet system med flere agenter, der omdanner idéer til professionelle podcastepisoder.

**[🎬 Start workshoppen om AI-podcaststudiet](./WorkshopForAgentic/README.md)**

**Din mission**: Lancér "Future Bytes" — en teknologipodcast, der udelukkende drives af AI-agenter, som du selv bygger. Ingen afhængighed af skyen, ingen API-omkostninger — alt kører lokalt på din computer.

**Det særlige ved dette:**
- **🤖 Ægte orkestrering af flere agenter** - Byg specialiserede AI-agenter, der undersøger, skriver og producerer lyd
- **🎯 Komplet produktionspipeline** - Fra valg af emne til færdig podcastlyd
- **💻 100 % lokal implementering** - Bruger Ollama og lokale modeller (Qwen-3-8B) for fuld privatlivsbeskyttelse og kontrol
- **🎤 Integration af tekst-til-tale** - Omdan manuskripter til naturligt klingende samtaler med flere talere
- **✋ Arbejdsgange med menneskelig involvering** - Godkendelsesporte sikrer kvaliteten, samtidig med at automatiseringen bevares

**Læringsforløb i tre akter:**

| Akt | Fokus | Nøglefærdigheder | Varighed |
|-----|-------|------------|----------|
| **[Akt 1: Mød dine AI-assistenter](./WorkshopForAgentic/md/01.BuildAIAgentWithSLM.md)** | Byg din første AI-agent | Værktøjsintegration • Websøgning • Problemløsning • Agentisk ræsonnering | 2-3 timer |
| **[Akt 2: Sammensæt dit produktionsteam](./WorkshopForAgentic/md/02.AIAgentOrchestrationAndWorkflows.md)** | Orkestrer flere agenter | Teamkoordinering • Godkendelsesarbejdsgange • DevUI-grænseflade • Menneskeligt tilsyn | 3-4 timer |
| **[Akt 3: Giv din podcast liv](./WorkshopForAgentic/md/03.Multi-SpeakerPodcastGenerationWithVibeVoice.md)** | Generér podcastlyd | Tekst-til-tale • Syntese med flere talere • Lyd i langt format • Fuld automatisering | 2-3 timer |

**Anvendte teknologier:**
- **Microsoft Agent Framework** - Orkestrering og koordinering af flere agenter
- **Ollama** - Lokal kørsel af AI-modeller (ingen sky kræves)
- **Qwen-3-8B** - Open source-sprogmodel optimeret til agentiske opgaver
- **API'er til tekst-til-tale** - Naturlig talesyntese til generering af podcasts

**Hardwareunderstøttelse:**
- ✅ **CPU-tilstand** - Fungerer på alle moderne computere (8 GB+ RAM anbefales)
- 🚀 **GPU-acceleration** - Markant hurtigere inferens med NVIDIA-/og AMD-GPU'er
- ⚡ **NPU-understøttelse** - Acceleration med næste generations neurale processorenhed

**Perfekt til:**
- Udviklere, der lærer om AI-systemer med flere agenter
- Alle, der interesserer sig for AI-automatisering og arbejdsgange
- Indholdsskabere, der udforsker AI-assisteret produktion
- Studerende, der undersøger praktiske mønstre for AI-orkestrering

**Kom i gang med at bygge**: [🎙️ Workshoppen AI Podcast Studio →](./WorkshopForAgentic/README.md)

### 📊 **Opsummering af læringsforløbet**
- **Begynderniveau**: Modul 01-02, der dækker grundlæggende Edge AI og SLM-modelserier
- **Mellemniveau**: Modul 03-04, der dækker lokal udrulning og cloud-udrulning samt modeloptimering
- **Avanceret niveau**: Modul 05-07, der dækker SLMOps, AI-agenter og platformimplementering
- **Ekspertniveau**: Modul 08 med ti Foundry Local-eksempler

## Det skal du bygge

### 🎯 Kernekompetencer
- **Edge AI-arkitektur**: Design AI-systemer med lokal behandling som udgangspunkt og integration med skyen
- **Modeloptimering**: Kvantisér og komprimér modeller til edge-udrulning, og mål derefter kvalitet og ydeevne på målenheden
- **Udrulning på flere platforme**: Windows-, mobil- og indlejrede systemer samt hybride cloud-edge-systemer
- **Drift i produktion**: Overvågning, skalering og vedligeholdelse af Edge AI i produktion

### 🏗️ Praktiske projekter
- **Foundry Local-chatapps**: Windows 11-native applikation med mulighed for at skifte model
- **Systemer med flere agenter**: Koordinator med specialiserede agenter til komplekse arbejdsgange  
- **RAG-applikationer**: Lokal dokumentbehandling med vektorsøgning
- **Modelroutere**: Intelligent valg mellem modeller baseret på opgaveanalyse
- **API-frameworks**: Produktionsklare klienter med streaming og sundhedsovervågning
- **Værktøjer på tværs af platforme**: LangChain/Integrationsmønstre for Semantic Kernel

### 🏢 Anvendelser i branchen
**Produktion** • **Sundhedspleje** • **Autonome køretøjer** • **Smarte byer** • **Mobilapps**

## Hurtig start

**Anbefalet læringsforløb** (tiden afhænger af de moduler, eksempler og øvelser, du vælger):

0. **📖 Introduktion** ([Introduction.md](./introduction.md)): Grundlag for EdgeAI + branchekontekst + læringsramme
1. **📚 Grundlag** (Modul 01-02): EdgeAI-koncepter + SLM-modelserier
2. **⚙️ Optimering** (Modul 03-04): Udrulning + kvantiseringsframeworks  
3. **🚀 Produktion** (Modul 05-06): SLMOps + AI-agenter + funktionskald
4. **💻 Implementering** (Modul 07-08): Platformseksempler + Foundry Local-værktøjssæt

Hvert modul indeholder teori, praktiske øvelser og produktionsklare kodeeksempler.

## Karrieremuligheder

**Tekniske roller**: EdgeAI-løsningsarkitekt • ML-ingeniør (Edge) • IoT AI-udvikler • Mobil AI-udvikler

**Brancher**: Produktion 4.0 • Sundhedsteknologi • Autonome systemer • FinTech • Forbrugerelektronik

**Portfolio-projekter**: Systemer med flere agenter • Produktionsklare RAG-apps • Udrulning på tværs af platforme • Ydeevneoptimering

## Lagerstruktur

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

## Kursets højdepunkter

✅ **Trinvis læring**: Teori → Praksis → Udrulning i produktion  
✅ **Virkelige casestudier**: Microsoft, Japan Airlines og virksomhedsimplementeringer  
✅ **Praktiske eksempler**: 10 Foundry Local-eksempler, 6 Python-sessioner fra workshoppen og 8 notesbøger
✅ **Fokus på ydeevne**: Mål modelkvalitet, latenstid og ressourceforbrug på din målenhed
✅ **Flere platforme**: Windows, mobil, indlejrede systemer og hybrid cloud-edge  
✅ **Klar til produktion**: Overvågning, skalering, sikkerhed og compliance-frameworks

📖 **[Studievejledning tilgængelig](STUDY_GUIDE.md)**: Strukturerede læringsforløb og værktøjer til selvevaluering; vælg aktiviteter, der passer til den tid, du har til rådighed.

---

**EdgeAI repræsenterer fremtidens AI-udrulning**: lokal behandling som udgangspunkt, beskyttelse af privatlivet og effektivitet. Behersk disse færdigheder for at bygge næste generation af intelligente applikationer.

## Andre kurser

Vores team udgiver andre kurser! Se:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j for begyndere](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js for begyndere](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain for begyndere](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Agenter
[![AZD for begyndere](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI for begyndere](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP for begyndere](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![AI-agenter for begyndere](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Generativ AI-serie
[![Generativ AI for begyndere](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Generativ AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Generativ AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Generativ AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Grundlæggende læring
[![Maskinlæring for begyndere](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Datavidenskab for begyndere](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![AI for begyndere](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Cybersikkerhed for begyndere](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Webudvikling for begyndere](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT for begyndere](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![XR-udvikling for begyndere](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot-serie
[![Copilot til AI-parprogrammering](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot for C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot-eventyr](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

## Få hjælp

Hvis du går i stå eller har spørgsmål om at bygge AI-apps, kan du deltage i:

[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Hvis du har produktfeedback eller støder på fejl under udviklingen, kan du besøge:

[![Microsoft Foundry Developer Forum](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->