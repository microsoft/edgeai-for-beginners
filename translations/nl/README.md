# EdgeAI voor beginners 


![Omslagafbeelding van de cursus](../../translated_images/nl/cover.eb18d1b9605d754b.webp)

[![Bijdragers aan GitHub](https://img.shields.io/github/contributors/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/graphs/contributors)
[![GitHub-issues](https://img.shields.io/github/issues/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/issues)
[![GitHub-pullaanvragen](https://img.shields.io/github/issues-pr/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/pulls)
[![Pullaanvragen zijn welkom](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)

[![GitHub-forks](https://img.shields.io/github/forks/microsoft/edgeai-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/edgeai-for-beginners/fork)


[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Volg deze stappen om met deze bronnen aan de slag te gaan:

1. **Fork de repository**: Klik op [![GitHub-forks](https://img.shields.io/github/forks/microsoft/edgeai-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/edgeai-for-beginners/fork)
2. **Kloon de repository**:   `git clone https://github.com/microsoft/edgeai-for-beginners.git`
3. [**Word lid van de Azure AI Foundry Discord en ontmoet experts en andere ontwikkelaars**](https://discord.com/invite/ByRwuEEgH4)


### 🌐 Meertalige ondersteuning

#### Vertalingen worden onderhouden met [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabisch](../ar/README.md) | [Bengaals](../bn/README.md) | [Bulgaars](../bg/README.md) | [Birmaans (Myanmar)](../my/README.md) | [Chinees (Vereenvoudigd)](../zh-CN/README.md) | [Chinees (Traditioneel, Hongkong)](../zh-HK/README.md) | [Chinees (Traditioneel, Macau)](../zh-MO/README.md) | [Chinees (Traditioneel, Taiwan)](../zh-TW/README.md) | [Kroatisch](../hr/README.md) | [Tsjechisch](../cs/README.md) | [Deens](../da/README.md) | [Nederlands](./README.md) | [Ests](../et/README.md) | [Fins](../fi/README.md) | [Frans](../fr/README.md) | [Duits](../de/README.md) | [Grieks](../el/README.md) | [Hebreeuws](../he/README.md) | [Hindi](../hi/README.md) | [Hongaars](../hu/README.md) | [Indonesisch](../id/README.md) | [Italiaans](../it/README.md) | [Japans](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Koreaans](../ko/README.md) | [Litouws](../lt/README.md) | [Maleis](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepalees](../ne/README.md) | [Nigeriaans Pidgin](../pcm/README.md) | [Noors](../no/README.md) | [Perzisch (Farsi)](../fa/README.md) | [Pools](../pl/README.md) | [Portugees (Brazilië)](../pt-BR/README.md) | [Portugees (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Roemeens](../ro/README.md) | [Russisch](../ru/README.md) | [Servisch (Cyrillisch)](../sr/README.md) | [Slowaaks](../sk/README.md) | [Sloveens](../sl/README.md) | [Spaans](../es/README.md) | [Swahili](../sw/README.md) | [Zweeds](../sv/README.md) | [Tagalog (Filipijns)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thais](../th/README.md) | [Turks](../tr/README.md) | [Oekraïens](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamees](../vi/README.md)

> **Liever lokaal klonen??**
>
> Deze repository bevat vertalingen in meer dan 50 talen, waardoor de download aanzienlijk groter wordt. Gebruik sparse checkout om zonder vertalingen te klonen:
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
> Zo krijgt u alles wat u nodig hebt om de cursus te voltooien, met een veel snellere download.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

**Als u aanvullende vertalingen wilt, vindt u de ondersteunde talen [hier](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md)**
## Inleiding

Welkom bij **EdgeAI voor beginners** – uw uitgebreide kennismaking met de transformerende wereld van Edge Artificial Intelligence. Deze cursus overbrugt de kloof tussen krachtige AI-mogelijkheden en praktische implementatie in de echte wereld op edge-apparaten, zodat u het potentieel van AI kunt benutten op de plek waar gegevens worden gegenereerd en beslissingen moeten worden genomen.

### Wat u leert

Deze cursus voert u van basisconcepten naar implementaties die klaar zijn voor productie en behandelt:
- **Kleine taalmodellen (SLM's)** geoptimaliseerd voor implementatie op edge-apparaten
- **Hardwarebewuste optimalisatie** op uiteenlopende platforms
- **Realtime-inferentie** met mogelijkheden voor privacybescherming
- **Implementatie in productie** strategieën voor bedrijfstoepassingen

### Waarom EdgeAI belangrijk is

Edge AI betekent een paradigmaverschuiving die belangrijke hedendaagse uitdagingen aanpakt:
- **Privacy en beveiliging**: Verwerk gevoelige gegevens lokaal, zonder blootstelling aan de cloud
- **Realtimeprestaties**: Elimineer netwerklatentie voor tijdkritische toepassingen
- **Kostenefficiëntie**: Beperk bandbreedte- en cloudcomputingkosten
- **Bedrijfscontinuïteit**: Behoud functionaliteit tijdens netwerkstoringen
- **Naleving van regelgeving**: Voldoe aan vereisten voor datasoevereiniteit

### Edge AI

Edge AI houdt in dat AI-algoritmen en taalmodellen lokaal op hardware worden uitgevoerd, dicht bij de plek waar gegevens worden gegenereerd, zonder voor inferentie afhankelijk te zijn van cloudbronnen. Dit verlaagt de latentie, verbetert de privacy en maakt realtime besluitvorming mogelijk.

### Kernprincipes:
- **Inferentie op het apparaat**: AI-modellen worden uitgevoerd op edge-apparaten (telefoons, routers, microcontrollers en industriële pc's)
- **Offlinefunctionaliteit**: Werkt zonder permanente internetverbinding
- **Lage latentie**: Directe reacties, geschikt voor realtime systemen
- **Datasoevereiniteit**: Houdt gevoelige gegevens lokaal en verbetert zo de beveiliging en naleving

### Kleine taalmodellen (SLM's)

SLM's zoals Phi-4, Mistral-7B en Gemma zijn geoptimaliseerde versies van grotere LLM's—getraind of gedistilleerd voor:
- **Kleinere geheugengrootte**: Efficiënt gebruik van het beperkte geheugen van edge-apparaten
- **Lagere rekenvereisten**: Geoptimaliseerd voor CPU- en edge-GPU-prestaties
- **Kortere opstarttijden**: Snelle initialisatie voor responsieve toepassingen

Ze bieden krachtige NLP-mogelijkheden en voldoen tegelijkertijd aan de beperkingen van:
- **Ingebedde systemen**: IoT-apparaten en industriële besturingseenheden
- **Mobiele apparaten**: Smartphones en tablets met offlinefunctionaliteit
- **IoT-apparaten**: Sensoren en slimme apparaten met beperkte middelen
- **Edgeservers**: Lokale verwerkingseenheden met beperkte GPU-bronnen
- **Personal computers**: Implementatiescenario's voor desktops en laptops

## Cursusmodules en navigatie

| Module | Onderwerp | Aandachtsgebied | Belangrijkste inhoud | Niveau | Duur |
|--------|-------|------------|-------------|--------|----------|
| [📖 00 ](./introduction.md) | [Inleiding tot EdgeAI](./introduction.md) | Basis en context | Overzicht van EdgeAI • Toepassingen in de sector • Inleiding tot SLM's • Leerdoelen | Beginner | 1-2 uur |
| [📚 01](../../Module01) | [Basisprincipes van EdgeAI](./Module01/README.md) | Vergelijking tussen cloud-AI en edge-AI | Basisprincipes van EdgeAI • Praktijkvoorbeelden • Implementatiehandleiding • Implementatie op edge-apparaten | Beginner | 3-4 uur |
| [🧠 02](../../Module02) | [Basisprincipes van SLM-modellen](./Module02/README.md) | Modelfamilies en architectuur | Phi-familie • Qwen-familie • Gemma-familie • BitNET • μModel • Phi-Silica | Beginner | 4-5 uur |
| [🚀 03](../../Module03) | [Oefenen met SLM-implementatie](./Module03/README.md) | Lokale implementatie en cloudimplementatie | Geavanceerd leren • Lokale omgeving • Cloudimplementatie | Gemiddeld | 4-5 uur |
| [⚙️ 04](../../Module04) | [Toolkit voor modeloptimalisatie](./Module04/README.md) | Platformoverstijgende optimalisatie | Inleiding • Llama.cpp • Microsoft Olive • OpenVINO • Apple MLX • Synthese van workflows | Gemiddeld | 5-6 uur |
| [🔧 05](../../Module05) | [SLMOps in productie](./Module05/README.md) | Productiebeheer | Inleiding tot SLMOps • Modeldistillatie • Fine-tuning • Implementatie in productie | Gevorderd | 5-6 uur |
| [🤖 06](../../Module06) | [AI-agents en functieaanroepen](./Module06/README.md) | Agentframeworks en MCP | Inleiding tot agents • Functieaanroepen • Model Context Protocol | Gevorderd | 4-5 uur |
| [💻 07](../../Module07) | [Platformimplementatie](./Module07/README.md) | Platformoverstijgende voorbeelden | AI Toolkit • Foundry Local • Windows-ontwikkeling | Gevorderd | 3-4 uur |
| [🏭 08](../../Module08) | [Foundry Local Toolkit](./Module08/README.md) | Voorbeelden die klaar zijn voor productie | Voorbeeldtoepassingen (zie hieronder voor meer informatie) | Expert | Variabel; zie de schattingen per onderdeel |

### 🏭 **Module 08: Voorbeeldtoepassingen**

- [01: Snel aan de slag met REST Chat](./Module08/samples/01/README.md)
- [02: Integratie met OpenAI SDK](./Module08/samples/02/README.md)
- [03: Modellen ontdekken en benchmarken](./Module08/samples/03/README.md)
- [04: Chainlit RAG-toepassing](./Module08/samples/04/README.md)
- [05: Orchestratie van meerdere agents](./Module08/samples/05/README.md)
- [06: Router voor modellen als tools](./Module08/samples/06/README.md)
- [07: Directe API-client](./Module08/samples/07/README.md)
- [08: Chatapp voor Windows 11](./Module08/samples/08/README.md)
- [09: Geavanceerd systeem met meerdere agents](./Module08/samples/09/README.md)
- [10: Foundry Tools Framework](./Module08/samples/10/README.md)

### 🎓 **Workshop: Praktijkgericht leertraject**

Uitgebreid praktijkgericht workshopmateriaal met implementaties die klaar zijn voor productie:

- **[Workshophandleiding](./Workshop/Readme.md)** - Volledige leerdoelen, resultaten en navigatie door bronnen
- **Python-voorbeelden** (6 sessies) - Bijgewerkt met best practices, foutafhandeling en uitgebreide documentatie
- **Jupyter-notebooks** (8 interactieve notebooks) - Stapsgewijze zelfstudies met benchmarks en prestatiebewaking
- **Sessiehandleidingen** - Uitgebreide Markdown-handleidingen voor elke workshopsessie
- **Validatietools** - Scripts om de codekwaliteit te controleren en rooktests uit te voeren

**Wat u gaat bouwen:**
- Lokale AI-chattoepassingen met ondersteuning voor streaming
- RAG-pipelines met kwaliteitsevaluatie (RAGAS)
- Tools voor benchmarking en vergelijking van meerdere modellen
- Orchestratiesystemen met meerdere agents
- Intelligente modelroutering met taakgebaseerde selectie

### 🎙️ **Workshop voor agentische AI: Praktijkgericht - De AI Podcast Studio**

Bouw vanaf nul een AI-gestuurde productiepipeline voor podcasts! In deze meeslepende workshop leert u een compleet systeem met meerdere agents maken dat ideeën omzet in professionele podcastafleveringen.

**[🎬 Start de workshop De AI Podcast Studio](./WorkshopForAgentic/README.md)**

**Uw missie**: Start "Future Bytes" — een technologiepodcast die volledig wordt aangedreven door AI-agents die u zelf bouwt. Geen cloudafhankelijkheden en geen API-kosten — alles draait lokaal op uw machine.

**Wat dit uniek maakt:**
- **🤖 Echte orchestratie van meerdere agents** - Bouw gespecialiseerde AI-agents die onderzoek doen, schrijven en audio produceren
- **🎯 Compleet productieproces** - Van onderwerpkeuze tot het uiteindelijke podcastgeluid
- **💻 100% lokale implementatie** - Maakt gebruik van Ollama en lokale modellen (Qwen-3-8B) voor volledige privacy en controle
- **🎤 Integratie van tekst-naar-spraak** - Zet scripts om in natuurlijk klinkende gesprekken met meerdere sprekers
- **✋ Workflows met menselijke tussenkomst** - Goedkeuringsmomenten waarborgen de kwaliteit met behoud van automatisering

**Leertraject in drie bedrijven:**

| Bedrijf | Focus | Belangrijke vaardigheden | Duur |
|-----|-------|------------|----------|
| **[Bedrijf 1: Maak kennis met je AI-assistenten](./WorkshopForAgentic/md/01.BuildAIAgentWithSLM.md)** | Bouw je eerste AI-agent | Toolintegratie • Web zoeken • Problemen oplossen • Agentisch redeneren | 2-3 uur |
| **[Bedrijf 2: Stel je productieteam samen](./WorkshopForAgentic/md/02.AIAgentOrchestrationAndWorkflows.md)** | Orkestreer meerdere agents | Teamcoördinatie • Goedkeuringsworkflows • DevUI-interface • Menselijk toezicht | 3-4 uur |
| **[Bedrijf 3: Breng je podcast tot leven](./WorkshopForAgentic/md/03.Multi-SpeakerPodcastGenerationWithVibeVoice.md)** | Genereer podcastaudio | Tekst-naar-spraak • Synthese met meerdere sprekers • Lang audioformaat • Volledige automatisering | 2-3 uur |

**Gebruikte technologieën:**
- **Microsoft Agent Framework** - Orkestratie en coördinatie van meerdere agents
- **Ollama** - Lokale runtime voor AI-modellen (geen cloud vereist)
- **Qwen-3-8B** - Open-sourcetaalmodel geoptimaliseerd voor agentische taken
- **Tekst-naar-spraak-API's** - Natuurlijke spraaksynthese voor het genereren van podcasts

**Hardwareondersteuning:**
- ✅ **CPU-modus** - Werkt op elke moderne computer (8 GB of meer RAM aanbevolen)
- 🚀 **GPU-versnelling** - Aanzienlijk snellere inferentie met NVIDIA-/en AMD-GPU's
- ⚡ **NPU-ondersteuning** - Versnelling met neurale verwerkingseenheden van de volgende generatie

**Ideaal voor:**
- Ontwikkelaars die multi-agent-AI-systemen willen leren kennen
- Iedereen die geïnteresseerd is in AI-automatisering en workflows
- Contentmakers die AI-ondersteunde productie willen verkennen
- Studenten die praktische AI-orkestratiepatronen bestuderen

**Begin met bouwen**: [🎙️ Workshop AI Podcast Studio →](./WorkshopForAgentic/README.md)

### 📊 **Samenvatting van het leertraject**
- **Beginnerstraject**: Modules 01-02, over de basisprincipes van Edge AI en modelreeksen van SLM's
- **Gevorderd traject**: Modules 03-04, over lokale en cloudimplementatie en modeloptimalisatie
- **Experttraject**: Modules 05-07, over SLMOps, AI-agents en platformimplementatie
- **Specialistentraject**: Module 08, met tien Foundry Local-voorbeelden

## Wat je gaat bouwen

### 🎯 Kerncompetenties
- **Edge-AI-architectuur**: Ontwerp AI-systemen die lokaal werken en met de cloud integreren
- **Modeloptimalisatie**: Kwantiseer en comprimeer modellen voor implementatie aan de rand; meet daarna de kwaliteit en prestaties op het doelapparaat
- **Implementatie op meerdere platforms**: Windows-, mobiele en embedded systemen, en hybride cloud-edge-systemen
- **Productieactiviteiten**: Edge-AI in productie bewaken, schalen en onderhouden

### 🏗️ Praktische projecten
- **Foundry Local-chatapps**: Een native Windows 11-applicatie met modelwisselmogelijkheid
- **Multi-agentsystemen**: Coördinator met gespecialiseerde agents voor complexe workflows  
- **RAG-applicaties**: Lokale documentverwerking met zoeken op basis van vectoren
- **Modelrouters**: Intelligente modelkeuze op basis van taakanalyse
- **API-frameworks**: Productieklaar clientprogramma met streaming en statusbewaking
- **Multiplatformtools**: LangChain/Integratiepatronen voor Semantic Kernel

### 🏢 Toepassingen in verschillende sectoren
**Productie** • **Gezondheidszorg** • **Autonome voertuigen** • **Slimme steden** • **Mobiele apps**

## Snel aan de slag

**Aanbevolen leertraject** (de benodigde tijd hangt af van de modules, voorbeelden en oefeningen die je kiest):

0. **📖 Inleiding** ([Introduction.md](./introduction.md)): basis van EdgeAI + context van de sector + leerraamwerk
1. **📚 Fundamenten** (Modules 01-02): EdgeAI-concepten + modelreeksen van SLM's
2. **⚙️ Optimalisatie** (Modules 03-04): implementatie + kwantiseringsframeworks  
3. **🚀 Productie** (Modules 05-06): SLMOps + AI-agents + functieaanroepen
4. **💻 Implementatie** (Modules 07-08): platformvoorbeelden + Foundry Local-toolkit

Elke module bevat theorie, praktische oefeningen en productieklaar codevoorbeeldmateriaal.

## Impact op je carrière

**Technische functies**: EdgeAI-oplossingsarchitect • ML-engineer (Edge) • IoT AI-ontwikkelaar • Mobiele AI-ontwikkelaar

**Sectoren**: Productie 4.0 • Gezondheidstechnologie • Autonome systemen • FinTech • Consumentenelektronica

**Portfolio-projecten**: Multi-agentsystemen • Productieklare RAG-apps • Multiplatformimplementatie • Prestatieoptimalisatie

## Structuur van de repository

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

## Hoogtepunten van de cursus

✅ **Stapsgewijs leren**: Theorie → Praktijk → Implementatie in productie  
✅ **Praktijkvoorbeelden**: Microsoft, Japan Airlines en implementaties bij bedrijven  
✅ **Praktische voorbeelden**: 10 Foundry Local-voorbeelden, 6 Python-sessies in de workshop en 8 notebooks
✅ **Focus op prestaties**: Meet de modelkwaliteit, latentie en het resourcegebruik op je doelapparaat
✅ **Meerdere platforms**: Windows, mobiel, embedded en hybride cloud-edge  
✅ **Klaar voor productie**: Bewaking, schaling, beveiliging en nalevingsframeworks

📖 **[Studiegids beschikbaar](STUDY_GUIDE.md)**: Gestructureerde leertrajecten en zelfbeoordelingstools; kies activiteiten die passen bij de tijd die je beschikbaar hebt.

---

**EdgeAI is de toekomst van AI-implementatie**: lokaal, privacybeschermend en efficiënt. Beheers deze vaardigheden om de volgende generatie intelligente applicaties te bouwen.

## Andere cursussen

Ons team maakt ook andere cursussen! Bekijk:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j voor beginners](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js voor beginners](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain voor beginners](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Agents
[![AZD voor beginners](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI voor beginners](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP voor beginners](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![AI-agents voor beginners](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Generatieve-AI-reeks
[![Generatieve AI voor beginners](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Generatieve AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Generatieve AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Generatieve AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Kernonderwerpen
[![Machine learning voor beginners](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Datawetenschap voor beginners](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![AI voor beginners](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Cyberbeveiliging voor beginners](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Webontwikkeling voor beginners](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT voor beginners](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![XR-ontwikkeling voor beginners](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot-reeks
[![Copilot voor AI-ondersteund programmeren](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot voor C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot-avontuur](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

## Hulp krijgen

Loop je vast of heb je vragen over het bouwen van AI-apps? Word lid van:

[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Ga voor productfeedback of om fouten tijdens het bouwen te melden naar:

[![Microsoft Foundry Developer Forum](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->