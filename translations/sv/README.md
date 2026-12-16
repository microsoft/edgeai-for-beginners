# EdgeAI för nybörjare 


![Bild på kursomslaget](../../translated_images/sv/cover.eb18d1b9605d754b.webp)

[![GitHub-bidragsgivare](https://img.shields.io/github/contributors/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/graphs/contributors)
[![GitHub-ärenden](https://img.shields.io/github/issues/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/issues)
[![GitHub-pullförfrågningar](https://img.shields.io/github/issues-pr/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/pulls)
[![Pullförfrågningar välkomnas](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)

[![GitHub-forkar](https://img.shields.io/github/forks/microsoft/edgeai-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/edgeai-for-beginners/fork)


[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Följ de här stegen för att komma igång med resurserna:

1. **Forka lagringsplatsen**: Klicka på [![GitHub-forkar](https://img.shields.io/github/forks/microsoft/edgeai-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/edgeai-for-beginners/fork)
2. **Klona lagringsplatsen**:   `git clone https://github.com/microsoft/edgeai-for-beginners.git`
3. [**Gå med i Azure AI Foundry Discord och träffa experter och andra utvecklare**](https://discord.com/invite/ByRwuEEgH4)


### 🌐 Stöd för flera språk

#### Översättningar underhålls med [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabiska](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgariska](../bg/README.md) | [Burmesiska (Myanmar)](../my/README.md) | [Kinesiska (Förenklad)](../zh-CN/README.md) | [Kinesiska (Traditionell, Hongkong)](../zh-HK/README.md) | [Kinesiska (Traditionell, Macao)](../zh-MO/README.md) | [Kinesiska (Traditionell, Taiwan)](../zh-TW/README.md) | [Kroatiska](../hr/README.md) | [Tjeckiska](../cs/README.md) | [Danska](../da/README.md) | [Nederländska](../nl/README.md) | [Estniska](../et/README.md) | [Finska](../fi/README.md) | [Franska](../fr/README.md) | [Tyska](../de/README.md) | [Grekiska](../el/README.md) | [Hebreiska](../he/README.md) | [Hindi](../hi/README.md) | [Ungerska](../hu/README.md) | [Indonesiska](../id/README.md) | [Italienska](../it/README.md) | [Japanska](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Koreanska](../ko/README.md) | [Litauiska](../lt/README.md) | [Malajiska](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepali](../ne/README.md) | [Nigeriansk pidgin](../pcm/README.md) | [Norska](../no/README.md) | [Persiska (Farsi)](../fa/README.md) | [Polska](../pl/README.md) | [Portugisiska (Brasilien)](../pt-BR/README.md) | [Portugisiska (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Rumänska](../ro/README.md) | [Ryska](../ru/README.md) | [Serbiska (Kyrilliska)](../sr/README.md) | [Slovakiska](../sk/README.md) | [Slovenska](../sl/README.md) | [Spanska](../es/README.md) | [Swahili](../sw/README.md) | [Svenska](./README.md) | [Tagalog (Filippinska)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thailändska](../th/README.md) | [Turkiska](../tr/README.md) | [Ukrainska](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamesiska](../vi/README.md)

> **Föredrar du att klona lokalt??**
>
> Den här lagringsplatsen innehåller översättningar till över 50 språk, vilket ökar nedladdningsstorleken avsevärt. Klona utan översättningarna genom att använda en gles utcheckning:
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
> Då får du allt du behöver för att slutföra kursen, med en mycket snabbare nedladdning.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

**Om du vill ha stöd för fler översättningsspråk finns de listade [här](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md)**
## Introduktion

Välkommen till **EdgeAI för nybörjare** – din omfattande resa in i Edge Artificiell Intelligens omvälvande värld. Kursen överbryggar klyftan mellan kraftfulla AI-funktioner och praktisk driftsättning i verkligheten på edge-enheter, så att du kan utnyttja AI:s potential direkt där data genereras och beslut behöver fattas.

### Det här kommer du att lära dig

Kursen tar dig från grundläggande koncept till produktionsklara implementeringar och omfattar:
- **Små språkmodeller (SLM:er)** optimerade för driftsättning på edge-enheter
- **Hårdvarumedveten optimering** på olika plattformar
- **Inferens i realtid** med funktioner som bevarar integriteten
- **Driftsättning i produktion** strategier för företagsapplikationer

### Varför EdgeAI är viktigt

Edge AI innebär ett paradigmskifte som hanterar viktiga moderna utmaningar:
- **Integritet och säkerhet**: Behandla känsliga data lokalt utan att exponera dem för molnet
- **Prestanda i realtid**: Eliminera nätverksfördröjning för tidskritiska applikationer
- **Kostnadseffektivitet**: Minska kostnaderna för bandbredd och molnberäkning
- **Motståndskraftig drift**: Behåll funktionaliteten vid nätverksavbrott
- **Regelmässig efterlevnad**: Uppfyll krav på datasuveränitet

### Edge AI

Edge AI innebär att AI-algoritmer och språkmodeller körs lokalt på hårdvara, nära platsen där data genereras, utan att molnresurser används för inferens. Det minskar fördröjningen, stärker integriteten och möjliggör beslutsfattande i realtid.

### Grundprinciper:
- **Inferens på enheten**: AI-modeller körs på edge-enheter (telefoner, routrar, mikrokontroller och industriella datorer)
- **Fungerar offline**: Fungerar utan en ständig internetanslutning
- **Låg fördröjning**: Omedelbara svar som passar för realtidssystem
- **Datasuveränitet**: Behåller känsliga data lokalt och förbättrar säkerheten och regelefterlevnaden

### Små språkmodeller (SLM:er)

SLM:er som Phi-4, Mistral-7B och Gemma är optimerade versioner av större LLM:er – tränade eller destillerade för:
- **Mindre minnesavtryck**: Effektiv användning av edge-enheters begränsade minne
- **Lägre beräkningsbehov**: Optimerade för CPU- och edge-GPU-prestanda
- **Snabbare starttider**: Snabb initiering för responsiva applikationer

De möjliggör kraftfulla NLP-funktioner samtidigt som begränsningarna hos följande enheter uppfylls:
- **Inbyggda system**: IoT-enheter och industriella styrenheter
- **Mobila enheter**: Smarttelefoner och surfplattor med offlinefunktioner
- **IoT-enheter**: Sensorer och smarta enheter med begränsade resurser
- **Edge-servrar**: Lokala bearbetningsenheter med begränsade GPU-resurser
- **Persondatorer**: Driftsättning på stationära och bärbara datorer

## Kursmoduler och navigering

| Modul | Ämne | Fokusområde | Viktigt innehåll | Nivå | Tidsåtgång |
|--------|-------|------------|-------------|--------|----------|
| [📖 00 ](./introduction.md) | [Introduktion till EdgeAI](./introduction.md) | Grund och sammanhang | Översikt över EdgeAI • Branschtillämpningar • Introduktion till SLM • Lärandemål | Nybörjare | 1–2 timmar |
| [📚 01](../../Module01) | [Grunderna i EdgeAI](./Module01/README.md) | Jämförelse mellan moln-AI och edge-AI | Grunderna i EdgeAI • Verkliga fallstudier • Implementeringsguide • Edge-driftsättning | Nybörjare | 3–4 timmar |
| [🧠 02](../../Module02) | [Grunderna i SLM-modeller](./Module02/README.md) | Modellfamiljer och arkitektur | Phi-familjen • Qwen-familjen • Gemma-familjen • BitNET • μModel • Phi-Silica | Nybörjare | 4–5 timmar |
| [🚀 03](../../Module03) | [Praktisk driftsättning av SLM](./Module03/README.md) | Lokal driftsättning och molndriftsättning | Fördjupat lärande • Lokal miljö • Molndriftsättning | Medelnivå | 4–5 timmar |
| [⚙️ 04](../../Module04) | [Verktygslåda för modelloptimering](./Module04/README.md) | Optimering mellan plattformar | Introduktion • Llama.cpp • Microsoft Olive • OpenVINO • Apple MLX • Syntes av arbetsflöden | Medelnivå | 5–6 timmar |
| [🔧 05](../../Module05) | [SLMOps i produktion](./Module05/README.md) | Produktionsdrift | Introduktion till SLMOps • Modelldestillering • Finjustering • Produktionsdriftsättning | Avancerad | 5–6 timmar |
| [🤖 06](../../Module06) | [AI-agenter och funktionsanrop](./Module06/README.md) | Agentramverk och MCP | Introduktion till agenter • Funktionsanrop • Model Context Protocol | Avancerad | 4–5 timmar |
| [💻 07](../../Module07) | [Plattformsimplementering](./Module07/README.md) | Exempel för flera plattformar | AI Toolkit • Foundry Local • Windows-utveckling | Avancerad | 3–4 timmar |
| [🏭 08](../../Module08) | [Foundry Local-verktygslådan](./Module08/README.md) | Produktionsklara exempel | Exempelapplikationer (se detaljer nedan) | Expert | Varierar; se uppskattningarna i avsnitten |

### 🏭 **Modul 08: Exempelapplikationer**

- [01: Snabbstart för REST-chatt](./Module08/samples/01/README.md)
- [02: OpenAI SDK-integrering](./Module08/samples/02/README.md)
- [03: Modellidentifiering och benchmarkning](./Module08/samples/03/README.md)
- [04: Chainlit RAG-applikation](./Module08/samples/04/README.md)
- [05: Orkestrering av flera agenter](./Module08/samples/05/README.md)
- [06: Router för modeller som verktyg](./Module08/samples/06/README.md)
- [07: Direkt API-klient](./Module08/samples/07/README.md)
- [08: Chattapp för Windows 11](./Module08/samples/08/README.md)
- [09: Avancerat system med flera agenter](./Module08/samples/09/README.md)
- [10: Foundry Tools-ramverk](./Module08/samples/10/README.md)

### 🎓 **Workshop: Praktisk inlärningsväg**

Omfattande praktiskt workshopmaterial med produktionsklara implementeringar:

- **[Workshopguide](./Workshop/Readme.md)** - Fullständiga lärandemål, resultat och resursnavigering
- **Python-exempel** (6 sessioner) - Uppdaterat med bästa praxis, felhantering och omfattande dokumentation
- **Jupyter-anteckningsböcker** (8 interaktiva) - Stegvisa handledningar med benchmarktester och prestandaövervakning
- **Sessionsguider** - Detaljerade Markdown-guider för varje workshopsession
- **Valideringsverktyg** - Skript för att verifiera kodkvalitet och köra röktester

**Det här kommer du att bygga:**
- Lokala AI-chattapplikationer med stöd för strömning
- RAG-pipelines med kvalitetsutvärdering (RAGAS)
- Verktyg för benchmarkning och jämförelse av flera modeller
- System för orkestrering av flera agenter
- Intelligent modellroutning med uppgiftsbaserat urval

### 🎙️ **Workshop för agentbaserad AI: Praktiskt arbete – AI Podcast Studio**

Bygg från grunden en AI-driven pipeline för podcastproduktion! I den här engagerande workshopen får du lära dig att skapa ett komplett system med flera agenter som omvandlar idéer till professionella poddavsnitt.

**[🎬 Starta workshopen AI Podcast Studio](./WorkshopForAgentic/README.md)**

**Ditt uppdrag**: Lansera ”Future Bytes” – en teknikpodcast som helt drivs av AI-agenter som du själv bygger. Inga molnberoenden, inga API-kostnader – allt körs lokalt på din dator.

**Det här gör upplägget unikt:**
- **🤖 Verklig orkestrering av flera agenter** - Bygg specialiserade AI-agenter som gör research, skriver och producerar ljud
- **🎯 Komplett produktionspipeline** - Från ämnesval till färdigt podcastljud
- **💻 100 % lokal driftsättning** - Använder Ollama och lokala modeller (Qwen-3-8B) för fullständig integritet och kontroll
- **🎤 Integration av text-till-tal** - Omvandla manus till naturligt klingande samtal med flera talare
- **✋ Arbetsflöden med människan i loopen** - Godkännandesteg säkerställer kvalitet samtidigt som automatiseringen bibehålls

**En läranderesa i tre akter:**

| Akt | Fokus | Viktiga färdigheter | Varaktighet |
|-----|-------|------------|----------|
| **[Akt 1: Möt dina AI-assistenter](./WorkshopForAgentic/md/01.BuildAIAgentWithSLM.md)** | Bygg din första AI-agent | Verktygsintegration • Webbsökning • Problemlösning • Agentiskt resonemang | 2–3 tim |
| **[Akt 2: Sätt ihop ditt produktionsteam](./WorkshopForAgentic/md/02.AIAgentOrchestrationAndWorkflows.md)** | Samordna flera agenter | Teamsamordning • Godkännandearbetsflöden • DevUI-gränssnitt • Mänsklig tillsyn | 3–4 tim |
| **[Akt 3: Ge liv åt din podcast](./WorkshopForAgentic/md/03.Multi-SpeakerPodcastGenerationWithVibeVoice.md)** | Skapa poddljud | Text-till-tal • Syntes med flera talare • Ljud i långt format • Fullständig automatisering | 2–3 tim |

**Tekniker som används:**
- **Microsoft Agent Framework** - Orkestrering och samordning av flera agenter
- **Ollama** - Lokal körmiljö för AI-modeller (ingen molntjänst krävs)
- **Qwen-3-8B** - Språkmodell med öppen källkod, optimerad för agentiska uppgifter
- **API:er för text-till-tal** - Naturlig röstsyntes för att skapa poddar

**Hårdvarustöd:**
- ✅ **CPU-läge** - Fungerar på alla moderna datorer (8 GB+ RAM rekommenderas)
- 🚀 **GPU-acceleration** - Betydligt snabbare inferens med NVIDIA- och/AMD-GPU:er
- ⚡ **NPU-stöd** - Acceleration med nästa generations neurala processorenheter

**Passar perfekt för:**
- Utvecklare som lär sig AI-system med flera agenter
- Alla som är intresserade av AI-automatisering och arbetsflöden
- Innehållsskapare som utforskar AI-assisterad produktion
- Studenter som studerar praktiska mönster för AI-orkestrering

**Börja bygga**: [🎙️ Workshop om AI-poddstudion →](./WorkshopForAgentic/README.md)

### 📊 **Sammanfattning av läranderesan**
- **Nybörjarspår**: Modulerna 01–02, som tar upp grunderna i Edge AI och SLM-modellfamiljer
- **Mellannivåspår**: Modulerna 03–04, som tar upp lokal distribution, molndistribution och modelloptimering
- **Avancerat spår**: Modulerna 05–07, som tar upp SLMOps, AI-agenter och plattformsimplementering
- **Expertspår**: Modul 08, med tio Foundry Local-exempel

## Det här kommer du att bygga

### 🎯 Kärnkompetenser
- **Edge AI-arkitektur**: Utforma lokala AI-system med molnintegration
- **Modelloptimering**: Kvantifiera och komprimera modeller för distribution på edge-enheter och mät sedan kvalitet och prestanda på målenheten
- **Distribution på flera plattformar**: Windows, mobila enheter, inbyggda system och hybrida moln-edge-system
- **Produktionsdrift**: Övervakning, skalning och underhåll av Edge AI i produktion

### 🏗️ Praktiska projekt
- **Chattappar med Foundry Local**: Windows 11-program med modellväxling
- **System med flera agenter**: Samordnare med specialiserade agenter för komplexa arbetsflöden  
- **RAG-appar**: Lokal dokumentbearbetning med vektorsökning
- **Modellrouterar**: Intelligent val mellan modeller utifrån uppgiftsanalys
- **API-ramverk**: Produktionsklara klienter med strömning och hälsokontroll
- **Plattformsoberoende verktyg**: LangChain/Integrationsmönster för Semantic Kernel

### 🏢 Branschtillämpningar
**Tillverkning** • **Hälso- och sjukvård** • **Självkörande fordon** • **Smarta städer** • **Mobilappar**

## Snabbstart

**Rekommenderad lärväg** (tiden beror på vilka moduler, exempel och övningar du väljer):

0. **📖 Introduktion** ([Introduction.md](./introduction.md)): Grunder i EdgeAI + branschkontext + läranderamverk
1. **📚 Grunder** (Modulerna 01–02): EdgeAI-koncept + SLM-modellfamiljer
2. **⚙️ Optimering** (Modulerna 03–04): Distribution + kvantiseringsramverk  
3. **🚀 Produktion** (Modulerna 05–06): SLMOps + AI-agenter + funktionsanrop
4. **💻 Implementering** (Modulerna 07–08): Plattformsexempel + Foundry Local-verktygslåda

Varje modul innehåller teori, praktiska övningar och produktionsklara kodexempel.

## Karriärmöjligheter

**Tekniska roller**: EdgeAI-lösningsarkitekt • ML-ingenjör (Edge) • IoT AI-utvecklare • Mobil AI-utvecklare

**Branscher**: Tillverkning 4.0 • Hälsoteknik • Autonoma system • FinTech • Konsumentelektronik

**Portfolio-projekt**: System med flera agenter • Produktionsklara RAG-appar • Plattformsoberoende distribution • Prestandaoptimering

## Datalagringsstruktur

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

## Kursens höjdpunkter

✅ **Stegvis lärande**: Teori → praktik → produktionsdistribution  
✅ **Verkliga fallstudier**: Microsoft, Japan Airlines, företagsimplementeringar  
✅ **Praktiska exempel**: 10 Foundry Local-exempel, 6 Python-sessioner i workshopformat och 8 notebooks
✅ **Fokus på prestanda**: Mät modellkvalitet, svarstid och resursanvändning på målenheten
✅ **Plattformsoberoende**: Windows, mobila enheter, inbyggda system, hybrida moln-edge-system  
✅ **Produktionsklart**: Övervakning, skalning, säkerhet och ramverk för efterlevnad

📖 **[Studiehandledning finns tillgänglig](STUDY_GUIDE.md)**: Strukturerade lärvägar och verktyg för självbedömning; välj aktiviteter som passar den tid du har tillgänglig.

---

**EdgeAI är framtiden för AI-distribution**: lokal först, integritetsskyddande och effektiv. Bemästra dessa färdigheter för att bygga nästa generations intelligenta appar.

## Andra kurser

Vårt team tar fram andra kurser! Se:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j för nybörjare](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js för nybörjare](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain för nybörjare](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Agenter
[![AZD för nybörjare](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI för nybörjare](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP för nybörjare](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![AI-agenter för nybörjare](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Generativ AI-serien
[![Generativ AI för nybörjare](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Generativ AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Generativ AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Generativ AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Grundläggande lärande
[![Maskininlärning för nybörjare](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Datavetenskap för nybörjare](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![AI för nybörjare](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Cybersäkerhet för nybörjare](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Webbutveckling för nybörjare](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT för nybörjare](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![XR-utveckling för nybörjare](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot-serien
[![Copilot för AI-parprogrammering](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot för C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot-äventyr](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

## Få hjälp

Om du kör fast eller har frågor om att bygga AI-appar kan du gå med i:

[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Om du vill lämna synpunkter på produkten eller rapportera fel när du bygger, besök:

[![Microsoft Foundry-utvecklarforum](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->