# Guide till utveckling av Edge AI för Windows

## Introduktion

Välkommen till utveckling av Edge AI för Windows – din heltäckande guide till att skapa intelligenta program som utnyttjar kraften i AI på enheten med hjälp av Microsofts Windows AI Foundry-plattform. Den här guiden är särskilt utformad för Windows-utvecklare som vill integrera banbrytande Edge AI-funktioner i sina program och samtidigt dra nytta av hela utbudet av maskinvaruacceleration i Windows.

### Fördelarna med Windows AI

Windows AI Foundry är en enhetlig, tillförlitlig och säker plattform som stöder hela AI-utvecklingscykeln – från modellval och finjustering till optimering och distribution över CPU-, GPU-, NPU- och hybridmolnarkitekturer. Plattformen gör AI-utveckling tillgänglig för fler genom att erbjuda:

- **Abstraktion av maskinvara**: Smidig distribution på AMD-, Intel-, NVIDIA- och Qualcomm-kretsar
- **Intelligens på enheten**: Integritetsbevarande AI som körs helt på lokal maskinvara
- **Optimerad prestanda**: Modeller som är föroptimerade för Windows-maskinvarukonfigurationer
- **Redo för företag**: Säkerhets- och efterlevnadsfunktioner av produktionsklass

### Windows ML 
Windows Machine Learning (ML) gör det möjligt för#, C++- och Python-utvecklare att köra ONNX AI-modeller lokalt på Windows-datorer via ONNX Runtime, med automatisk hantering av körningsprovidrar för olika typer av maskinvara (CPU:er, GPU:er, NPU:er). [ONNX Runtime](https://onnxruntime.ai/docs/) kan användas med modeller från PyTorch, Tensorflow/Keras, TFLite, scikit-learn och andra ramverk.


![WindowsML Ett diagram som illustrerar hur en ONNX-modell passerar genom Windows ML för att sedan nå NPU:er, GPU:er och CPU:er.](https://learn.microsoft.com/en-us/windows/ai/images/winml-diagram.png)

Windows ML tillhandahåller en delad Windows-omfattande kopia av ONNX Runtime samt möjlighet att dynamiskt hämta körningsprovidrar (EP:er).

### Varför Windows för Edge AI?

**Universellt stöd för maskinvara**
Windows ML optimerar automatiskt maskinvaran i hela Windows-ekosystemet och ser till att dina AI-program presterar optimalt oavsett den underliggande kretsarkitekturen.

**Integrerad AI-körningsmiljö**
Den inbyggda inferensmotorn i Windows ML eliminerar behovet av komplicerade konfigurationer, så att utvecklare kan fokusera på programlogik i stället för infrastrukturfrågor.

**Optimering för Copilot+ PC**
Specialutvecklade API:er för nästa generations Windows-enheter med dedikerade neurala processorenheter (NPU:er) som ger enastående prestanda per watt.

**Utvecklarekosystem**
Omfattande verktyg, bland annat Visual Studio-integrering, utförlig dokumentation och exempelprogram som påskyndar utvecklingscyklerna.

## Lärandemål

När du har slutfört den här guiden till utveckling av Edge AI för Windows kommer du att behärska de grundläggande färdigheterna för att skapa produktionsklara AI-program på Windows-plattformen.

### Grundläggande tekniska färdigheter

**Behärska Windows AI Foundry**
- Förstå arkitekturen och komponenterna i Windows AI Foundry-plattformen
- Navigera genom hela AI-utvecklingscykeln i Windows-ekosystemet
- Implementera bästa säkerhetspraxis för AI-program på enheten
- Optimera program för olika Windows-maskinvarukonfigurationer

**Expertis inom API-integrering**
- Behärska Windows AI API:er för text-, bild- och multimodala program
- Implementera Phi Silica-språkmodellintegrering för textgenerering och resonemang
- Distribuera datorseendefunktioner med hjälp av inbyggda API:er för bildbehandling
- Anpassa förtränade modeller med LoRA (Low-Rank Adaptation) tekniker

**Implementering av Foundry Local**
- Bläddra bland, utvärdera och distribuera språkmodeller med öppen källkod med CLI-verktyget Foundry Local
- Förstå modelloptimering och kvantisering för lokal distribution
- Implementera AI-funktioner som fungerar offline utan internetanslutning
- Hantera modellernas livscykler och uppdateringar i produktionsmiljöer

**Distribution med Windows ML**
- Integrera anpassade ONNX-modeller i Windows-program med Windows ML
- Utnyttja automatisk maskinvaruacceleration i CPU-, GPU- och NPU-arkitekturer
- Implementera inferens i realtid med optimalt resursutnyttjande
- Utforma skalbara AI-program för olika kategorier av Windows-enheter

### Färdigheter inom programutveckling

**Plattformsoberoende Windows-utveckling**
- Skapa AI-drivna program med .NET MAUI för universell distribution på Windows
- Integrera AI-funktioner i Win32-, UWP- och progressiva webbprogram
- Implementera responsiva användargränssnitt som anpassar sig efter AI-bearbetningens status
- Hantera asynkrona AI-åtgärder med lämpliga mönster för användarupplevelsen

**Prestandaoptimering**
- Profilera och optimera AI-inferensens prestanda i olika maskinvarukonfigurationer
- Implementera effektiv minneshantering för stora språkmodeller
- Utforma program som smidigt anpassar sig efter tillgängliga maskinvarufunktioner
- Använda cachelagringsstrategier för AI-åtgärder som utförs ofta

**Produktionsberedskap**
- Implementera omfattande felhantering och reservlösningar
- Utforma telemetri och övervakning av AI-programmens prestanda
- Tillämpa bästa säkerhetspraxis för lokal lagring och körning av AI-modeller
- Planera distributionsstrategier för företags- och konsumentprogram

### Affärsmässig och strategisk förståelse

**Arkitektur för AI-program**
- Utforma hybridarkitekturer som optimerar fördelningen mellan lokal AI-bearbetning och molnbaserad AI-bearbetning
- Utvärdera avvägningar mellan modellstorlek, noggrannhet och inferenshastighet
- Planera dataflödesarkitekturer som skyddar integriteten och samtidigt möjliggör intelligenta funktioner
- Implementera kostnadseffektiva AI-lösningar som kan skalas efter användarnas behov

**Marknadspositionering**
- Förstå konkurrensfördelarna med Windows-inbyggda AI-program
- Identifiera användningsområden där AI på enheten ger en bättre användarupplevelse
- Utveckla strategier för marknadsintroduktion av AI-förbättrade Windows-program
- Positionera program så att de drar nytta av fördelarna med Windows-ekosystemet

## Exempel på AI i Windows App SDK

Windows App SDK innehåller omfattande exempel som demonstrerar AI-integrering med flera ramverk och distributionsscenarier. Dessa exempel är viktiga referenser för att förstå mönster för Windows AI-utveckling.

### Exempel på Windows AI Foundry

| Exempel | Ramverk | Fokusområde | Viktiga funktioner |
|--------|-----------|------------|-------------|
| [cs-winui](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsAIFoundry/cs-winui) | C# WinUI 3 | Integrering av Windows AI API:er | Komplett WinUI-app som demonstrerar Windows AI API:er, ARM64-optimering och paketerad distribution |

**Viktig teknik:**
- Windows AI API:er
- WinUI 3-ramverket
- Optimering för ARM64-plattformen
- Kompatibilitet med Copilot+ PC
- Distribution av paketerade appar

**Förkunskaper:**
- Windows 11; Copilot+ PC rekommenderas
- Visual Studio 2022
- ARM64-byggkonfiguration
- Windows App SDK 1.8.1 eller senare

### Exempel på Windows ML

#### C++-exempel

| Exempel | Typ | Fokusområde | Viktiga funktioner |
|--------|------|------------|-------------|
| [CppConsoleDesktop](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Konsolapp | Grundläggande Windows ML | Identifiering av EP:er, kommandoradsalternativ, modellkompilering |
| [CppConsoleDesktop.FrameworkDependent](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Konsolapp | Ramverksdistribution | Delad körningsmiljö, mindre distributionsavtryck |
| [CppConsoleDesktop.SelfContained](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Konsolapp | Fristående distribution | Fristående distribution utan beroenden till körningsmiljö |
| [CppConsoleDll](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | DLL | Biblioteksanvändning | WindowsML i delat bibliotek, minneshantering |
| [CppResnetBuildDemo](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Demo | ResNet-handledning | Modellkonvertering, EP-kompilering, Build 2025-handledning |

#### C# exempel

**Konsolprogram**

| Exempel | Typ | Fokusområde | Viktiga funktioner |
|--------|------|------------|-------------|
| [CSharpConsoleDesktop](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs) | Konsolapp | Grundläggande C# integrering | Användning av delade hjälpfunktioner, kommandoradsgränssnitt |
| [ResnetBuildDemoCS](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs) | Demo | ResNet-handledning | Modellkonvertering, EP-kompilering, Build 2025-handledning |

**Program med grafiskt användargränssnitt**

| Exempel | Ramverk | Fokusområde | Viktiga funktioner |
|--------|-----------|------------|-------------|
| [cs-wpf](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-wpf) | WPF | Grafiskt skrivbordsgränssnitt | Bildklassificering med WPF-gränssnitt |
| [cs-winforms](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-winforms) | Windows Forms | Traditionellt grafiskt gränssnitt | Bildklassificering med Windows Forms |
| [cs-winui](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-winui) | WinUI 3 | Modernt grafiskt gränssnitt | Bildklassificering med WinUI 3-gränssnitt |

#### Python-exempel

| Exempel | Språk | Fokusområde | Viktiga funktioner |
|--------|----------|------------|-------------|
| [SqueezeNetPython](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/python) | Python | Bildklassificering | WinML-bindningar för Python, batchbearbetning av bilder |

### Förkunskaper för exemplen

**Systemkrav:**
- Windows 11-dator med version 24H2 (version 26100) eller senare
- Visual Studio 2022 med arbetsbelastningarna C++ och .NET
- Windows App SDK 1.8.1 eller senare
- Python 3.10–3.13 för Python-exempel på x64- och ARM64-enheter

**Specifikt för Windows AI Foundry:**
- Copilot+ PC rekommenderas för optimal prestanda
- ARM64-byggkonfiguration för Windows AI-exempel
- Paketidentitet krävs (opakerade appar stöds inte längre)

### Vanligt arbetsflöde för exempel

De flesta Windows ML-exempel följer det här standardmönstret:

1. **Initiera miljön** - Skapa ONNX Runtime-miljö
2. **Registrera körningsprovidrar** - Identifiera och registrera tillgängliga maskinvaruacceleratorer (CPU, GPU, NPU)
3. **Läs in modell** - Läs in ONNX-modellen och kompilera den eventuellt för målhårdvaran
4. **Förbearbeta indata** - Konvertera bild/data till modellens indatasformat
5. **Kör inferens** - Kör modellen och hämta förutsägelser
6. **Bearbeta resultat** - Tillämpa softmax och visa de främsta förutsägelserna

### Modellfiler som används

| Modell | Syfte | Ingår | Kommentarer |
|-------|---------|----------|-------|
| SqueezeNet | Lättviktsklassificering av bilder | ✅ Ingår | Förtränad och klar att använda |
| ResNet-50 | Bildklassificering med hög noggrannhet | ❌ Kräver konvertering | Använd [AI Toolkit](https://code.visualstudio.com/docs/intelligentapps/modelconversion) för konvertering |

### Stöd för maskinvara

Alla exempel identifierar och använder automatiskt tillgänglig maskinvara:
- **CPU** - Universellt stöd på alla Windows-enheter
- **GPU** - Automatisk identifiering och optimering för tillgänglig grafikmaskinvara
- **NPU** - Utnyttjar neurala processorenheter på enheter som stöds (Copilot+ PC:er)

## Komponenter i Windows AI Foundry-plattformen

### 1. Windows AI API:er

Windows AI API:er erbjuder färdiga AI-funktioner som drivs av modeller på enheten och är optimerade för effektivitet och prestanda på Copilot+ PC-enheter med minimala konfigurationskrav.

#### Viktiga API-kategorier

**Phi Silica-språkmodell**
- Liten men kraftfull språkmodell för textgenerering och resonemang
- Optimerad för inferens i realtid med minimal strömförbrukning
- Stöd för anpassad finjustering med LoRA-tekniker
- Integrering med Windows semantiska sökning och kunskapshämtning

**API:er för datorseende**
- **Textigenkänning (OCR)**: Extrahera text ur bilder med hög noggrannhet
- **Bild med superupplösning**: Skala upp bilder med lokala AI-modeller
- **Bildsegmentering**: Identifiera och isolera specifika objekt i bilder
- **Bildbeskrivning**: Skapa detaljerade textbeskrivningar av visuellt innehåll
- **Objektborttagning**: Ta bort oönskade objekt från bilder med AI-baserad ifyllning

**Multimodala funktioner**
- **Integrering av syn och språk**: Kombinera förståelse av text och bilder
- **Semantisk sökning**: Möjliggör sökningar på naturligt språk i multimediainnehåll
- **Kunskapshämtning**: Skapa intelligenta sökupplevelser med lokala data

### 2. Foundry Local

Foundry Local ger utvecklare snabb åtkomst till färdiga språkmodeller med öppen källkod på Windows-kisel och möjlighet att bläddra bland, testa, interagera med och distribuera modeller i lokala program.

#### Exempelprogram för Foundry Local

Datalagret [Foundry Local repository](https://github.com/microsoft/Foundry-Local/tree/main/samples) innehåller omfattande exempel för flera programmeringsspråk och ramverk som demonstrerar olika integreringsmönster och användningsområden.

| Exempel | Språk/Ramverk | Fokusområde | Viktiga funktioner |
|--------|-------------------|------------|-------------|
| [dotNET/rag](https://github.com/microsoft/Foundry-Local/tree/main/samples/dotNET/rag) | C# / .NET | RAG-implementering | Integrering med Semantic Kernel, Qdrant-vektorlager, JINA-inbäddningar, dokumentinläsning, strömmande chatt |
| [electron/foundry-chat](https://github.com/microsoft/Foundry-Local/tree/main/samples/electron/foundry-chat) | JavaScript / Electron | Chattapp för datorer | Plattformsoberoende chatt, lokal/växling mellan molnmodeller, integrering med OpenAI SDK, strömning i realtid |
| [js/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/js/hello-foundry-local) | JavaScript / Node.js | Grundläggande integrering | Enkel SDK-användning, modellinitiering, grundläggande chattfunktioner |
| [python/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/python/hello-foundry-local) | Python | Grundläggande integrering | Användning av Python SDK, strömmande svar, OpenAI-kompatibelt API |
| [rust/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/rust/hello-foundry-local) | Rust | Systemintegrering | Lågnivåanvändning av SDK, asynkrona åtgärder, HTTP-klienten reqwest |

#### Exempelkategorier efter användningsområde

**RAG (Retrieval-Augmented Generation)**
- **dotNET/rag**: Komplett RAG-implementering med Semantic Kernel, Qdrant-vektordatabas och JINA-inbäddningar
- **Arkitektur**: Dokumentinläsning → Textuppdelning → Vektorinbäddningar → Likhetssökning → Kontextmedvetna svar
- **Tekniker**: Microsoft.SemanticKernel, Qdrant.Client, BERT ONNX-inbäddningar, strömmande slutförande av chatt

**Skrivbordsprogram**
- **electron/foundry-chat**: Produktionsklar chattapp med växling mellan/lokala och molnbaserade modeller
- **Funktioner**: Modellväljare, strömmande svar, felhantering, plattformsoberoende distribution
- **Arkitektur**: Electron-huvudprocess, IPC-kommunikation, säkra förinläsningsskript

**Exempel på SDK-integrering**
- **JavaScript (Node.js)**: Grundläggande modellinteraktion och strömmande svar
- **Python**: Användning av OpenAI-kompatibelt API med asynkron strömning
- **Rust**: Lågnivåintegrering med reqwest och tokio för asynkrona åtgärder

#### Förkunskaper för Foundry Local-exempel

**Systemkrav:**
- Windows 11 med Foundry Local installerat
- Node.js v16+ för JavaScript/Electron-exempel
- .NET 8.0+ för C-exempel# exempel
- Python 3.10+ för Python-exempel
- Rust 1.70+ för Rust-exempel

**Installation:**
```powershell
# Install Foundry Local
winget install Microsoft.FoundryLocal

# Verify installation
foundry --version
foundry model list
```

#### Konfiguration för specifika exempel

**dotNET RAG-exempel:**
```powershell
# Install required packages via NuGet
# Microsoft.SemanticKernel.Connectors.Onnx
# Microsoft.SemanticKernel.Connectors.Qdrant
# Qdrant.Client

# Start Qdrant vector database
docker run -p 6333:6333 qdrant/qdrant

# Run Jupyter notebook
jupyter notebook rag_foundrylocal_demo.ipynb
```

**Electron-chatexempel:**
```powershell
# Set environment variables for cloud fallback
$env:YOUR_API_KEY="your-cloud-api-key"
$env:YOUR_ENDPOINT="your-cloud-endpoint"
$env:YOUR_MODEL_NAME="your-cloud-model"

# Install dependencies and run
npm install
npm start
```

**JavaScript/Python/Rust-exempel:**
```powershell
# Download model (confirmed Windows v2.5.0 small-chat alias)
foundry run qwen3-0.6b

# Run respective sample
node src/app.js          # JavaScript
python src/app.py        # Python
cargo run               # Rust
```

#### Viktiga funktioner

**Modellkatalog**
- Omfattande samling föroptimerade modeller med öppen källkod
- Modeller optimerade för processorer, grafikprocessorer och NPU:er, redo för omedelbar distribution
- Stöd för populära modelfamiljer, inklusive Llama, Mistral, Phi och specialiserade domänmodeller

**CLI-integrering**
- Kommandoradsgränssnitt för modellhantering och distribution
- Automatiserade arbetsflöden för optimering och kvantisering
- Integrering med populära utvecklingsmiljöer och CI/CD-pipelines

**Lokal distribution**
- Fullständig offlinefunktion utan beroenden av molnet
- Stöd för anpassade modellformat och konfigurationer
- Effektiv modellhantering med automatisk maskinvaruoptimering

### 3. Windows ML

Windows ML fungerar som den centrala AI-plattformen och integrerade inferenskörningsmiljön i Windows, vilket gör det möjligt för utvecklare att distribuera anpassade modeller effektivt över det breda Windows-maskinvaruekosystemet.

#### Arkitekturfördelar

**Universellt maskinvarustöd**
- Automatisk optimering för AMD-, Intel-, NVIDIA- och Qualcomm-kretsar
- Stöd för körning på processor, grafikprocessor och NPU med transparent växling
- Maskinvaruabstraktion som eliminerar plattformsspecifikt optimeringsarbete

**Flexibla modeller**
- Stöd för ONNX-modellformat med automatisk konvertering från populära ramverk
- Distribution av anpassade modeller med prestanda i produktionsklass
- Integrering med befintliga Windows-programarkitekturer

**Företagsintegrering**
- Kompatibilitet med Windows säkerhets- och efterlevnadsramverk
- Stöd för verktyg för företagsdistribution och hantering
- Integrering med system för hantering och övervakning av Windows-enheter

## Utvecklingsarbetsflöde

### Fas 1: Miljökonfiguration och verktygsinställningar

**Förbered utvecklingsmiljön**
1. Installera Visual Studio 2022 med arbetsbelastningarna för C++ och .NET
2. Installera Windows App SDK 1.8.1 eller senare
3. Konfigurera kommandoradsverktygen för Windows AI Foundry
4. Konfigurera AI Toolkit-tillägget för Visual Studio Code
5. Konfigurera verktyg för prestandaprofiler och övervakning
6. Säkerställ ARM64-byggkonfiguration för Copilot+ PC-optimering

**Konfiguration av exempeldatabasen**
1. Klona [Windows App SDK-exempeldatabasen](https://github.com/microsoft/WindowsAppSDK-Samples)
2. Gå till `Samples/WindowsAIFoundry/cs-winui` för exempel på Windows AI API
3. Gå till `Samples/WindowsML` för omfattande exempel på Windows ML
4. Granska [byggkraven](https://learn.microsoft.com/windows/apps/windows-app-sdk/system-requirements) för dina målplattformar

**Utforska AI Dev Gallery**
- Utforska exempelprogram och referensimplementationer
- Testa Windows AI API:er med interaktiva demonstrationer
- Granska källkoden för att lära dig om bästa praxis och mönster
- Identifiera relevanta exempel för ditt specifika användningsfall

### Fas 2: Modellval och integrering

**Kravanalys**
- Definiera funktionskraven för AI-funktionerna
- Fastställ prestandabegränsningar och optimeringsmål
- Utvärdera krav på sekretess och säkerhet
- Planera distributionsarkitektur och skalningsstrategier

**Modellutvärdering**
- Använd Foundry Local för att testa modeller med öppen källkod för ditt användningsfall
- Jämför Windows AI API:er med kraven för anpassade modeller
- Utvärdera avvägningarna mellan modellstorlek, precision och inferenshastighet
- Ta fram prototyper för integreringsmetoder med valda modeller

### Fas 3: Programutveckling

**Kärnintegrering**
- Implementera integrering med Windows AI API med lämplig felhantering
- Utforma användargränssnitt som passar arbetsflöden för AI-bearbetning
- Implementera strategier för cachelagring och optimering av modellinferens
- Lägg till telemetri och övervakning av AI-funktionernas prestanda

**Testning och validering**
- Testa program på olika Windows-maskinvarukonfigurationer
- Validera prestandamått under olika belastningsförhållanden
- Implementera automatiserade tester för att säkerställa AI-funktionernas tillförlitlighet
- Genomför användarupplevelsestester med AI-förbättrade funktioner

### Fas 4: Optimering och distribution

**Prestandaoptimering**
- Profilera programmets prestanda på olika avsedda maskinvarukonfigurationer
- Optimera minnesanvändning och strategier för modellinläsning
- Implementera anpassat beteende utifrån tillgängliga maskinvarufunktioner
- Finjustera användarupplevelsen för olika prestandascenarier

**Produktionsdistribution**
- Paketera program med lämpliga AI-modellberoenden
- Implementera uppdateringsmekanismer för modeller och programlogik
- Konfigurera övervakning och analys för produktionsmiljöer
- Planera utrullningsstrategier för företags- och konsumentdistributioner

## Praktiska implementeringsexempel

### Exempel 1: Program för intelligent dokumentbearbetning

Skapa ett Windows-program som bearbetar dokument med flera AI-funktioner:

**Tekniker som används:**
- Phi Silica för dokumentsammanfattning och frågesvar
- OCR-API:er för textextrahering från skannade dokument
- API:er för bildbeskrivning för analys av diagram och illustrationer
- Anpassade ONNX-modeller för dokumentklassificering

**Implementeringsmetod:**
- Utforma en modulär arkitektur med utbytbara AI-komponenter
- Implementera asynkron bearbetning av stora dokumentbatcher
- Lägg till förloppsindikatorer och stöd för avbrytning vid långvariga åtgärder
- Inkludera offlinefunktion för känslig dokumentbearbetning

### Exempel 2: System för lagerhantering inom detaljhandeln

Skapa ett AI-drivet lagersystem för detaljhandelsprogram:

**Tekniker som används:**
- Bildsegmentering för produktidentifiering
- Anpassade synmodeller för klassificering av varumärken och kategorier
- Distribution av specialiserade språkmodeller för detaljhandel med Foundry Local
- Integrering med befintliga POS- och lagersystem

**Implementeringsmetod:**
- Skapa kameraintegrering för produktavläsning i realtid
- Implementera streckkodsavläsning och visuell produktigenkänning
- Lägg till naturliga språkfrågor om lager med lokala språkmodeller
- Utforma skalbar arkitektur för distribution i flera butiker

### Exempel 3: Assistent för vårddokumentation

Utveckla ett integritetsbevarande verktyg för vårddokumentation:

**Tekniker som används:**
- Phi Silica för generering av medicinska anteckningar och kliniskt beslutsstöd
- OCR för digitalisering av handskrivna journaler
- Anpassade medicinska språkmodeller distribuerade via Windows ML
- Lokal vektorlagring för hämtning av medicinsk kunskap

**Implementeringsmetod:**
- Säkerställ fullständig offlinefunktion för att skydda patienternas integritet
- Implementera validering och förslag för medicinsk terminologi
- Lägg till granskningsloggning för regelefterlevnad
- Utforma integrering med befintliga elektroniska journalsystem

## Strategier för prestandaoptimering

### Maskinvarumedveten utveckling

**NPU-optimering**
- Utforma program så att de utnyttjar NPU-funktionerna i Copilot+ PC-datorer
- Implementera smidig reservväxling till grafikprocessor/och processor på enheter utan NPU
- Optimera modellformat för NPU-specifik acceleration
- Övervaka NPU-användning och termiska egenskaper

**Minneshantering**
- Implementera effektiva strategier för modellinläsning och cachelagring
- Använd minnesmappning för stora modeller för att minska starttiden
- Utforma minnessnåla program för enheter med begränsade resurser
- Implementera modellkvantisering för minnesoptimering

**Batterieffektivitet**
- Optimera AI-åtgärder för minimal strömförbrukning
- Implementera anpassad bearbetning utifrån batteristatus
- Utforma effektiv bakgrundsbearbetning för kontinuerliga AI-åtgärder
- Använd verktyg för strömprofilering för att optimera energianvändningen

### Skalbarhet

**Flertrådning**
- Utforma trådsäkra AI-åtgärder för samtidig bearbetning
- Implementera effektiv arbetsfördelning mellan tillgängliga kärnor
- Använd async/await-mönster för icke-blockerande AI-åtgärder
- Planera optimering av trådpooler för olika maskinvarukonfigurationer

**Cachelagringsstrategier**
- Implementera intelligent cachelagring för ofta använda AI-åtgärder
- Utforma strategier för ogiltigförklaring av cache vid modelluppdateringar
- Använd beständig cachelagring för kostsamma förbehandlingsåtgärder
- Implementera distribuerad cachelagring för scenarier med flera användare

## Bästa praxis för säkerhet och sekretess

### Dataskydd

**Lokal bearbetning**
- Säkerställ att känsliga data aldrig lämnar den lokala enheten
- Implementera säker lagring för AI-modeller och tillfälliga data
- Använd Windows säkerhetsfunktioner för programsandlådor
- Kryptera lagrade modeller och mellanliggande bearbetningsresultat

**Modellsäkerhet**
- Validera modellens integritet före inläsning och körning
- Implementera säkra mekanismer för modelluppdatering
- Använd signerade modeller för att förhindra manipulering
- Tillämpa åtkomstkontroller för modellfiler och konfiguration

### Efterlevnad

**Anpassning till regelverk**
- Utforma program så att de uppfyller kraven i GDPR, HIPAA och andra regelverk
- Implementera granskningsloggning för AI-beslutsprocesser
- Tillhandahåll transparensfunktioner för AI-genererade resultat
- Ge användarna kontroll över AI-bearbetning av data

**Företagssäkerhet**
- Integrera med Windows säkerhetsprinciper för företag
- Stöd hanterad distribution via verktyg för företagshantering
- Implementera rollbaserade åtkomstkontroller för AI-funktioner
- Tillhandahåll administrativa kontroller för AI-funktioner

## Felsökning och avlusning

### Vanliga utvecklingsutmaningar

**Problem med byggkonfiguration**
- Säkerställ ARM64-plattformskonfiguration för Windows AI API-exempel
- Kontrollera kompatibiliteten med Windows App SDK-versionen (1.8.1 eller senare krävs)
- Kontrollera att paketidentiteten är korrekt konfigurerad (krävs för Windows AI API:er)
- Verifiera att byggverktygen stöder målramverkets version

**Problem med modellinläsning**
- Validera ONNX-modellens kompatibilitet med Windows ML
- Kontrollera modellfilens integritet och formatkrav
- Verifiera maskinvarukraven för specifika modeller
- Felsök problem med minnesallokering under modellinläsning
- Säkerställ registrering av körningsleverantör för maskinvaruacceleration

**Överväganden kring distributionsläge**
- **Fristående läge**: Fullt stöd, men större distributionsstorlek
- **Ramverksberoende läge**: Mindre omfattning, men kräver en delad körningsmiljö
- **Ej paketerade program**: Stöds inte längre för Windows AI API:er
- Använd `dotnet run -p:Platform=ARM64 -p:SelfContained=true` för fristående ARM64-distribution

**Prestandaproblem**
- Profilera programmets prestanda på olika maskinvarukonfigurationer
- Identifiera flaskhalsar i AI-bearbetningspipelines
- Optimera åtgärder för dataför- och efterbearbetning
- Implementera prestandaövervakning och aviseringar

**Integreringsproblem**
- Felsök problem med API-integrering med lämplig felhantering
- Validera indataformat och krav på förbehandling
- Testa randfall och feltillstånd noggrant
- Implementera omfattande loggning för felsökning av produktionsproblem

### Felsökningsverktyg och tekniker

**Visual Studio-integrering**
- Använd AI Toolkit-felsökaren för analys av modellexekvering
- Implementera prestandaprofiler för AI-åtgärder
- Felsök asynkrona AI-åtgärder med lämplig undantagshantering
- Använd minnesprofileringsverktyg för optimering

**Windows AI Foundry-verktyg**
- Använd Foundry Local CLI för modelltestning och validering
- Använd testverktyg för Windows AI API för att verifiera integreringen
- Implementera anpassad loggning för övervakning av AI-åtgärder
- Skapa automatiserade tester för att säkerställa AI-funktionernas tillförlitlighet

## Framtidssäkra dina program

### Ny teknik

**Nästa generations maskinvara**
- Utforma program så att de kan utnyttja framtida NPU-funktioner
- Planera för större och mer komplexa modeller
- Implementera anpassningsbara arkitekturer för maskinvara under utveckling
- Överväg kvantberäkningsredo algoritmer för framtida kompatibilitet

**Avancerade AI-funktioner**
- Förbered för multimodal AI-integrering med fler datatyper
- Planera för AI-samarbete i realtid mellan flera enheter
- Utforma stöd för federerad inlärning
- Överväg hybridarkitekturer för intelligens vid kanten och i molnet

### Kontinuerligt lärande och anpassning

**Modelluppdateringar**
- Implementera smidiga mekanismer för modelluppdatering
- Utforma program så att de kan anpassas till förbättrade modellfunktioner
- Planera för bakåtkompatibilitet med befintliga modeller
- Implementera A/B-testning för utvärdering av modellprestanda

**Funktionsutveckling**
- Utforma modulära arkitekturer som kan hantera nya AI-funktioner
- Planera för integrering av nya Windows AI API:er
- Implementera funktionsflaggor för gradvis utrullning av funktioner
- Utforma användargränssnitt som anpassas till förbättrade AI-funktioner

## Slutsats

Utveckling av Edge AI för Windows innebär att kraftfulla AI-funktioner förenas med den robusta, säkra och skalbara Windows-plattformen. Genom att behärska ekosystemet Windows AI Foundry kan utvecklare skapa intelligenta program som ger enastående användarupplevelser och samtidigt upprätthåller högsta standard för sekretess, säkerhet och prestanda.

Kombinationen av Windows AI API:er, Foundry Local och Windows ML utgör en oöverträffad grund för att bygga nästa generations intelligenta Windows-program. I takt med att AI fortsätter att utvecklas säkerställer Windows-plattformen att dina program kan utvecklas med ny teknik och samtidigt behålla kompatibilitet och prestanda i det mångsidiga Windows-maskinvaruekosystemet.

Oavsett om du utvecklar konsumentprogram, företagslösningar eller specialiserade branschverktyg ger utveckling av Edge AI för Windows dig möjlighet att skapa intelligenta, responsiva och djupt integrerade upplevelser som utnyttjar den moderna Windows-enhetens fulla potential.

## Ytterligare resurser

### Dokumentation och utbildning
- [Dokumentation för Windows AI Foundry](https://learn.microsoft.com/windows/ai/)
- [Referens för Windows AI API:er](https://learn.microsoft.com/windows/ai/apis/)
- [Kom igång med att skapa ett program med Windows AI API:er](https://learn.microsoft.com/windows/ai/apis/model-setup)
- [Kom igång med Foundry Local](https://learn.microsoft.com/windows/ai/foundry-local/get-started/)
- [Översikt över Windows ML](https://learn.microsoft.com/windows/ai/new-windows-ml/overview/)
- [Systemkrav för Windows App SDK](https://docs.microsoft.com/windows/apps/windows-app-sdk/system-requirements)
- [Konfigurera utvecklingsmiljön för Windows App SDK](https://docs.microsoft.com/windows/apps/windows-app-sdk/set-up-your-development-environment)
- 

### Exempeldatabaser och kod
- [Windows App SDK-exempel – Windows AI Foundry](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsAIFoundry)
- [Windows App SDK-exempel – Windows ML](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML)
- [Exempel på inferens med ONNX Runtime](https://github.com/microsoft/onnxruntime-inference-examples)
- [Windows App SDK-exempeldatabas](https://github.com/microsoft/WindowsAppSDK-Samples)

### Utvecklingsverktyg
- [AI Toolkit för Visual Studio Code](https://learn.microsoft.com/windows/ai/toolkit/)
- [AI Dev Gallery](https://learn.microsoft.com/windows/ai/ai-dev-gallery/)
- [Windows AI-exempel](https://learn.microsoft.com/windows/ai/samples/)
- [Verktyg för modellkonvertering](https://code.visualstudio.com/docs/intelligentapps/modelconversion)

### Teknisk support
- [Dokumentation för Windows ML](https://learn.microsoft.com/windows/ai/new-windows-ml/overview)
- [Dokumentation för ONNX Runtime](https://onnxruntime.ai/docs/)
- [Dokumentation för Windows App SDK](https://docs.microsoft.com/windows/apps/windows-app-sdk/)
- [Rapportera problem – Windows App SDK-exempel](https://github.com/microsoft/WindowsAppSDK-Samples/issues)

### Community och support
- [Windows-utvecklarcommunity](https://developer.microsoft.com/en-us/windows/)
- [Windows AI Foundry-bloggen](https://blogs.windows.com/windowsdeveloper/)
- [Microsoft Learn-utbildning i AI](https://learn.microsoft.com/training/browse/?products=windows&subjects=artificial-intelligence)

---

*Den här guiden är utformad för att utvecklas i takt med det snabbt föränderliga Windows AI-ekosystemet. Regelbundna uppdateringar säkerställer att den följer de senaste plattformsfunktionerna och bästa praxis för utveckling.*

[08. Praktiskt arbete med Microsoft Foundry Local – komplett utvecklarverktygslåda](../Module08/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->