# EdgeAI for nybegynnere 


![Bilde av kursforsiden](../../translated_images/no/cover.eb18d1b9605d754b.webp)

[![Bidragsytere på GitHub](https://img.shields.io/github/contributors/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/graphs/contributors)
[![GitHub-issues](https://img.shields.io/github/issues/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/issues)
[![GitHub-pullforespørsler](https://img.shields.io/github/issues-pr/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/pulls)
[![Pullforespørsler ønskes velkommen](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)

[![GitHub-forgreininger](https://img.shields.io/github/forks/microsoft/edgeai-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/edgeai-for-beginners/fork)


[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Følg disse trinnene for å komme i gang med disse ressursene:

1. **Lag en forgreining av repositoriet**: Klikk på [![GitHub-forgreininger](https://img.shields.io/github/forks/microsoft/edgeai-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/edgeai-for-beginners/fork)
2. **Klon repositoriet**:   `git clone https://github.com/microsoft/edgeai-for-beginners.git`
3. [**Bli med i Azure AI Foundry Discord, og møt eksperter og andre utviklere**](https://discord.com/invite/ByRwuEEgH4)


### 🌐 Støtte for flere språk

#### Oversettelser vedlikeholdes av [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabisk](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgarsk](../bg/README.md) | [Burmesisk (Myanmar)](../my/README.md) | [Kinesisk (Forenklet)](../zh-CN/README.md) | [Kinesisk (Tradisjonell, Hongkong)](../zh-HK/README.md) | [Kinesisk (Tradisjonell, Macao)](../zh-MO/README.md) | [Kinesisk (Tradisjonell, Taiwan)](../zh-TW/README.md) | [Kroatisk](../hr/README.md) | [Tsjekkisk](../cs/README.md) | [Dansk](../da/README.md) | [Nederlandsk](../nl/README.md) | [Estisk](../et/README.md) | [Finsk](../fi/README.md) | [Fransk](../fr/README.md) | [Tysk](../de/README.md) | [Gresk](../el/README.md) | [Hebraisk](../he/README.md) | [Hindi](../hi/README.md) | [Ungarsk](../hu/README.md) | [Indonesisk](../id/README.md) | [Italiensk](../it/README.md) | [Japansk](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Koreansk](../ko/README.md) | [Litauisk](../lt/README.md) | [Malayisk](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepali](../ne/README.md) | [Nigeriansk pidgin](../pcm/README.md) | [Norsk](./README.md) | [Persisk (Farsi)](../fa/README.md) | [Polsk](../pl/README.md) | [Portugisisk (Brasil)](../pt-BR/README.md) | [Portugisisk (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Rumensk](../ro/README.md) | [Russisk](../ru/README.md) | [Serbisk (Kyrillisk)](../sr/README.md) | [Slovakisk](../sk/README.md) | [Slovensk](../sl/README.md) | [Spansk](../es/README.md) | [Swahili](../sw/README.md) | [Svensk](../sv/README.md) | [Tagalog (Filipino)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Tyrkisk](../tr/README.md) | [Ukrainsk](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamesisk](../vi/README.md)

> **Foretrekker du å klone lokalt??**
>
> Dette repositoriet inneholder oversettelser til over 50 språk, noe som øker nedlastingsstørrelsen betydelig. Hvis du vil klone uten oversettelsene, bruker du sparse checkout:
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
> Da får du alt du trenger for å fullføre kurset, med en mye raskere nedlasting.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

**Hvis du ønsker støtte for flere oversettelser, finner du språkene som støttes [her](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md)**
## Introduksjon

Velkommen til **EdgeAI for nybegynnere** – din omfattende reise inn i den transformative verdenen av kunstig intelligens på kanten. Dette kurset bygger bro mellom kraftige AI-funksjoner og praktisk distribusjon i den virkelige verden på kantenheter, slik at du kan utnytte potensialet i AI direkte der data genereres og beslutninger må tas.

### Dette vil du lære

Dette kurset tar deg fra grunnleggende konsepter til implementeringer klare for produksjon, og dekker:
- **Små språkmodeller (SLM-er)** optimalisert for distribusjon på kantenheter
- **Maskinvarebevisst optimalisering** på tvers av ulike plattformer
- **Sanntidsinferens** med funksjoner som ivaretar personvernet
- **Produksjonsdistribusjon** strategier for virksomhetsapplikasjoner

### Hvorfor EdgeAI er viktig

Edge AI representerer et paradigmeskifte som tar tak i sentrale moderne utfordringer:
- **Personvern og sikkerhet**: Behandle sensitive data lokalt uten å eksponere dem for skyen
- **Sanntidsytelse**: Unngå nettverksforsinkelser i tidssensitive applikasjoner
- **Kostnadseffektivitet**: Reduser utgifter til båndbredde og skybasert databehandling
- **Robust drift**: Oppretthold funksjonaliteten ved nettverksbrudd
- **Overholdelse av regelverk**: Oppfyll krav til datasuverenitet

### Edge AI

Edge AI innebærer å kjøre AI-algoritmer og språkmodeller lokalt på maskinvare, nær stedet der dataene genereres, uten å være avhengig av skyressurser for inferens. Dette reduserer forsinkelsen, styrker personvernet og muliggjør beslutningstaking i sanntid.

### Grunnprinsipper:
- **Inferens på enheten**: AI-modeller kjøres på kantenheter (telefoner, rutere, mikrokontrollere, industrielle PC-er)
- **Frakoblet funksjonalitet**: Fungerer uten vedvarende internettilkobling
- **Lav forsinkelse**: Umiddelbare svar som passer for sanntidssystemer
- **Datasuverenitet**: Holder sensitive data lokalt og forbedrer sikkerhet og regelverksetterlevelse

### Små språkmodeller (SLM-er)

SLM-er som Phi-4, Mistral-7B og Gemma er optimaliserte versjoner av større LLM-er – trent eller destillert for å gi:
- **Mindre minnebehov**: Effektiv bruk av det begrensede minnet på kantenheter
- **Lavere beregningsbehov**: Optimalisert for CPU- og edge-GPU-ytelse
- **Raskere oppstart**: Rask initialisering for responsiv funksjonalitet

De muliggjør avanserte NLP-funksjoner samtidig som de oppfyller begrensningene til:
- **Innebygde systemer**: IoT-enheter og industrielle kontrollere
- **Mobilenheter**: Smarttelefoner og nettbrett med frakoblede funksjoner
- **IoT-enheter**: Sensorer og smarte enheter med begrensede ressurser
- **Kantservere**: Lokale prosesseringsenheter med begrensede GPU-ressurser
- **Personlige datamaskiner**: Distribusjon på stasjonære og bærbare datamaskiner

## Kursmoduler og navigasjon

| Modul | Emne | Fokusområde | Viktig innhold | Nivå | Varighet |
|--------|-------|------------|-------------|--------|----------|
| [📖 00 ](./introduction.md) | [Introduksjon til EdgeAI](./introduction.md) | Grunnlag og kontekst | Oversikt over EdgeAI • Bruksområder i industrien • Introduksjon til SLM-er • Læringsmål | Nybegynner | 1–2 timer |
| [📚 01](../../Module01) | [Grunnleggende om EdgeAI](./Module01/README.md) | Sammenligning av skybasert AI og Edge AI | Grunnleggende om EdgeAI • Kasusstudier fra virkeligheten • Implementeringsveiledning • Distribusjon på kantenheter | Nybegynner | 3–4 timer |
| [🧠 02](../../Module02) | [Grunnleggende om SLM-modeller](./Module02/README.md) | Modellfamilier og arkitektur | Phi-familien • Qwen-familien • Gemma-familien • BitNET • μModel • Phi-Silica | Nybegynner | 4–5 timer |
| [🚀 03](../../Module03) | [Praktisk distribusjon av SLM-er](./Module03/README.md) | Lokal distribusjon og skydistribusjon | Videre læring • Lokalt miljø • Skydistribusjon | Middels | 4–5 timer |
| [⚙️ 04](../../Module04) | [Verktøykasse for modelloptimalisering](./Module04/README.md) | Optimalisering på tvers av plattformer | Introduksjon • Llama.cpp • Microsoft Olive • OpenVINO • Apple MLX • Syntese av arbeidsflyt | Middels | 5–6 timer |
| [🔧 05](../../Module05) | [SLMOps i produksjon](./Module05/README.md) | Drift i produksjon | Introduksjon til SLMOps • Modelldestillering • Finjustering • Distribusjon i produksjon | Avansert | 5–6 timer |
| [🤖 06](../../Module06) | [AI-agenter og funksjonskall](./Module06/README.md) | Agentrammeverk og MCP | Introduksjon til agenter • Funksjonskall • Model Context Protocol | Avansert | 4–5 timer |
| [💻 07](../../Module07) | [Plattformimplementering](./Module07/README.md) | Eksempler på tvers av plattformer | AI Toolkit • Foundry Local • Windows-utvikling | Avansert | 3–4 timer |
| [🏭 08](../../Module08) | [Foundry Local-verktøykasse](./Module08/README.md) | Eksempler klare for produksjon | Eksempelapplikasjoner (se detaljer nedenfor) | Ekspert | Varierer; se anslagene for hver del |

### 🏭 **Modul 08: Eksempelapplikasjoner**

- [01: Hurtigstart for REST-chat](./Module08/samples/01/README.md)
- [02: Integrasjon med OpenAI SDK](./Module08/samples/02/README.md)
- [03: Modelloppdagelse og referansemåling](./Module08/samples/03/README.md)
- [04: Chainlit RAG-applikasjon](./Module08/samples/04/README.md)
- [05: Orkestrering av flere agenter](./Module08/samples/05/README.md)
- [06: Ruter for modeller som verktøy](./Module08/samples/06/README.md)
- [07: Direkte API-klient](./Module08/samples/07/README.md)
- [08: Chatapp for Windows 11](./Module08/samples/08/README.md)
- [09: Avansert system med flere agenter](./Module08/samples/09/README.md)
- [10: Foundry Tools-rammeverk](./Module08/samples/10/README.md)

### 🎓 **Workshop: Praktisk læringsløp**

Omfattende praktisk workshopmateriell med implementeringer klare for produksjon:

- **[Workshopveiledning](./Workshop/Readme.md)** - Fullstendige læringsmål, resultater og navigasjon i ressursene
- **Python-eksempler** (6 økter) - Oppdatert med anbefalt praksis, feilhåndtering og omfattende dokumentasjon
- **Jupyter-notatbøker** (8 interaktive) - Trinnvise veiledninger med referansemålinger og ytelsesovervåking
- **Øktveiledninger** - Detaljerte Markdown-veiledninger for hver workshopøkt
- **Valideringsverktøy** - Skript for å kontrollere kodekvaliteten og kjøre røykprøver

**Dette skal du lage:**
- Lokale AI-chatapplikasjoner med støtte for strømming
- RAG-pipelines med kvalitetsvurdering (RAGAS)
- Verktøy for referansemåling og sammenligning av flere modeller
- Systemer for orkestrering av flere agenter
- Intelligent modellruting med oppgavebasert valg

### 🎙️ **Workshop for agenter: Praktisk arbeid – AI-podcaststudioet**

Bygg en AI-drevet pipeline for podkastproduksjon fra grunnen av! I denne engasjerende workshopen lærer du å lage et komplett system med flere agenter som gjør ideer om til profesjonelle podkastepisoder.

**[🎬 Start workshopen om AI-podcaststudioet](./WorkshopForAgentic/README.md)**

**Oppdraget ditt**: Start «Future Bytes» – en teknologipodkast som drives utelukkende av AI-agenter du bygger selv. Ingen skyavhengigheter, ingen API-kostnader – alt kjører lokalt på maskinen din.

**Dette gjør løsningen unik:**
- **🤖 Orkestrering av ekte multiagentsystemer** - Bygg spesialiserte AI-agenter som undersøker, skriver og produserer lyd
- **🎯 Komplett produksjonspipeline** - Fra valg av tema til ferdig podkastlyd
- **💻 100 % lokal distribusjon** - Bruker Ollama og lokale modeller (Qwen-3-8B) for fullt personvern og full kontroll
- **🎤 Tekst-til-tale-integrering** - Gjør skript om til naturlig klingende samtaler med flere talere
- **✋ Arbeidsflyter med menneskelig involvering** - Godkjenningsporter sikrer kvalitet samtidig som automatiseringen opprettholdes

**Læringsreise i tre akter:**

| Akt | Fokus | Nøkkelferdigheter | Varighet |
|-----|-------|------------|----------|
| **[Akt 1: Møt AI-assistentene dine](./WorkshopForAgentic/md/01.BuildAIAgentWithSLM.md)** | Bygg din første AI-agent | Verktøyintegrering • Nettsøk • Problemløsing • Agentisk resonnering | 2–3 timer |
| **[Akt 2: Sett sammen produksjonsteamet ditt](./WorkshopForAgentic/md/02.AIAgentOrchestrationAndWorkflows.md)** | Orkestrer flere agenter | Teamkoordinering • Godkjenningsarbeidsflyter • DevUI-grensesnitt • Menneskelig tilsyn | 3–4 timer |
| **[Akt 3: Gi podkasten liv](./WorkshopForAgentic/md/03.Multi-SpeakerPodcastGenerationWithVibeVoice.md)** | Generer podkastlyd | Tekst-til-tale • Syntese med flere talere • Langformatlyd • Full automatisering | 2–3 timer |

**Teknologier som brukes:**
- **Microsoft Agent Framework** - Orkestrering og koordinering av flere agenter
- **Ollama** - Lokal kjøretid for AI-modeller (ingen sky nødvendig)
- **Qwen-3-8B** - Åpen språkmodell optimalisert for agentiske oppgaver
- **Tekst-til-tale-API-er** - Naturlig stemmesyntese for podkastgenerering

**Maskinvarestøtte:**
- ✅ **CPU-modus** - Fungerer på alle moderne datamaskiner (8 GB+ RAM anbefales)
- 🚀 **GPU-akselerasjon** - Betydelig raskere inferens med NVIDIA-/og AMD-GPU-er
- ⚡ **NPU-støtte** - Akselerasjon med neste generasjons nevralprosessor

**Passer perfekt for:**
- Utviklere som lærer om AI-systemer med flere agenter
- Alle som er interessert i AI-automatisering og arbeidsflyter
- Innholdsskapere som utforsker AI-assistert produksjon
- Studenter som lærer om praktiske mønstre for AI-orkestrering

**Kom i gang med byggingen**: [🎙️ Verkstedet AI Podcast Studio →](./WorkshopForAgentic/README.md)

### 📊 **Sammendrag av læringsløpet**
- **Nybegynnerløp**: Modul 01–02, med grunnleggende Edge AI og modellfamilier for SLM
- **Viderekomment løp**: Modul 03–04, med lokal distribusjon og skydistribusjon samt modelloptimalisering
- **Avansert løp**: Modul 05–07, med SLMOps, AI-agenter og plattformimplementering
- **Ekspertløp**: Modul 08, med ti Foundry Local-eksempler

## Dette skal du bygge

### 🎯 Kjernekompetanser
- **Edge AI-arkitektur**: Utform lokale AI-systemer med integrering mot skyen
- **Modelloptimalisering**: Kvantiser og komprimer modeller for distribusjon på kanten, og mål deretter kvalitet og ytelse på målenheten
- **Distribusjon på flere plattformer**: Windows, mobil, innebygde systemer og hybride sky-/kantløsninger
- **Produksjonsdrift**: Overvåking, skalering og vedlikehold av Edge AI i produksjon

### 🏗️ Praktiske prosjekter
- **Foundry Local-chatapper**: Opprinnelig Windows 11-applikasjon med bytte mellom modeller
- **Systemer med flere agenter**: Koordinator med spesialistagenter for komplekse arbeidsflyter  
- **RAG-applikasjoner**: Lokal dokumentbehandling med vektorsøk
- **Modellrutere**: Intelligent valg mellom modeller basert på oppgaveanalyse
- **API-rammeverk**: Produksjonsklare klienter med strømming og tilstandsovervåking
- **Verktøy på tvers av plattformer**: LangChain/integrasjonsmønstre for Semantic Kernel

### 🏢 Bruksområder i ulike bransjer
**Produksjon** • **Helsevesen** • **Autonome kjøretøy** • **Smarte byer** • **Mobilapper**

## Hurtigstart

**Anbefalt læringsløp** (tiden avhenger av modulene, eksemplene og øvelsene du velger):

0. **📖 Introduksjon** ([Introduction.md](./introduction.md)): Grunnlag for EdgeAI + bransjekontekst + læringsrammeverk
1. **📚 Grunnlag** (Modul 01–02): EdgeAI-konsepter + SLM-modellfamilier
2. **⚙️ Optimalisering** (Modul 03–04): Distribusjon + kvantiseringsrammeverk  
3. **🚀 Produksjon** (Modul 05–06): SLMOps + AI-agenter + funksjonskall
4. **💻 Implementering** (Modul 07–08): Plattformeksempler + Foundry Local-verktøysett

Hver modul inneholder teori, praktiske øvelser og produksjonsklare kodeeksempler.

## Karrierepåvirkning

**Tekniske roller**: EdgeAI-løsningsarkitekt • ML-ingeniør (Edge) • IoT AI-utvikler • Mobil AI-utvikler

**Bransjer**: Produksjon 4.0 • Helseteknologi • Autonome systemer • FinTech • Forbrukerelektronikk

**Porteføljeprosjekter**: Systemer med flere agenter • Produksjonsklare RAG-apper • Distribusjon på tvers av plattformer • Ytelsesoptimalisering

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

## Høydepunkter fra kurset

✅ **Trinnvis læring**: Teori → praksis → produksjonsdistribusjon  
✅ **Virkelige casestudier**: Microsoft, Japan Airlines, virksomhetsimplementeringer  
✅ **Praktiske eksempler**: 10 Foundry Local-eksempler, 6 Python-økter i verkstedet og 8 notatbøker
✅ **Fokus på ytelse**: Mål modellkvalitet, latenstid og ressursbruk på målenheten din
✅ **Flere plattformer**: Windows, mobil, innebygde systemer, hybride sky-/kantløsninger  
✅ **Klar for produksjon**: Overvåking, skalering, sikkerhet og rammeverk for samsvar

📖 **[Studieveiledning tilgjengelig](STUDY_GUIDE.md)**: Strukturerte læringsløp og verktøy for egenevaluering; velg aktiviteter som passer tiden du har til rådighet.

---

**EdgeAI representerer fremtiden for AI-distribusjon**: lokal først, personvernbevarende og effektiv. Mestre disse ferdighetene for å bygge neste generasjons intelligente applikasjoner.

## Andre kurs

Teamet vårt lager andre kurs! Ta en titt:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j for nybegynnere](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js for nybegynnere](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain for nybegynnere](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Agenter
[![AZD for nybegynnere](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI for nybegynnere](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP for nybegynnere](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![AI-agenter for nybegynnere](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Generativ AI-serien
[![Generativ AI for nybegynnere](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Generativ AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Generativ AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Generativ AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Grunnleggende læring
[![Maskinlæring for nybegynnere](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Datavitenskap for nybegynnere](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![AI for nybegynnere](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Cybersikkerhet for nybegynnere](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Webutvikling for nybegynnere](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT for nybegynnere](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![XR-utvikling for nybegynnere](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot-serien
[![Copilot for AI-parprogrammering](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot for C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot-eventyr](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

## Få hjelp

Hvis du står fast eller har spørsmål om å bygge AI-apper, kan du bli med:

[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Hvis du har tilbakemeldinger om produktet eller støter på feil under byggingen, kan du besøke:

[![Microsoft Foundry Developer Forum](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->