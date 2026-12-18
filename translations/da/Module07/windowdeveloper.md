# Guide til udvikling af Edge AI til Windows

## Introduktion

Velkommen til udvikling af Edge AI til Windows – din omfattende guide til at bygge intelligente applikationer, der udnytter mulighederne i AI på enheden ved hjælp af Microsofts Windows AI Foundry-platform. Denne guide er udviklet specifikt til Windows-udviklere, der vil integrere avancerede Edge AI-funktioner i deres applikationer og samtidig udnytte hele spektret af hardwareacceleration i Windows.

### Fordelene ved Windows AI

Windows AI Foundry er en samlet, pålidelig og sikker platform, der understøtter hele AI-udviklerlivscyklussen – fra valg og finjustering af modeller til optimering og implementering på tværs af CPU-, GPU-, NPU- og hybride cloudarkitekturer. Platformen gør AI-udvikling tilgængelig for alle ved at tilbyde:

- **Hardwareabstraktion**: Problemfri implementering på tværs af AMD-, Intel-, NVIDIA- og Qualcomm-chips
- **Intelligens på enheden**: AI, der beskytter privatlivet og udelukkende kører på lokal hardware
- **Optimeret ydeevne**: Modeller, der er forudoptimeret til Windows-hardwarekonfigurationer
- **Klar til virksomheder**: Sikkerheds- og overholdelsesfunktioner i produktionskvalitet

### Windows ML 
Windows Machine Learning (ML) gør det muligt for C#, C++- og Python-udviklere at køre ONNX AI-modeller lokalt på Windows-pc'er via ONNX Runtime med automatisk administration af eksekveringsudbydere til forskellig hardware (CPU'er, GPU'er, NPU'er). [ONNX Runtime](https://onnxruntime.ai/docs/) kan bruges med modeller fra PyTorch, Tensorflow/Keras, TFLite, scikit-learn og andre frameworks.


![WindowsML Et diagram, der illustrerer, hvordan en ONNX-model går gennem Windows ML og derefter når NPU'er, GPU'er og CPU'er.l](https://learn.microsoft.com/en-us/windows/ai/images/winml-diagram.png)

Windows ML leverer en fælles, Windows-dækkende kopi af ONNX Runtime samt muligheden for dynamisk at hente eksekveringsudbydere (EP'er).

### Hvorfor vælge Windows til Edge AI?

**Universel hardwaresupport**
Windows ML optimerer automatisk hardware på tværs af hele Windows-økosystemet, så dine AI-applikationer yder optimalt uanset den underliggende chiparkitektur.

**Integreret AI-runtime**
Den indbyggede Windows ML-inferensmotor fjerner behovet for kompleks opsætning, så udviklere kan fokusere på applikationslogik frem for infrastruktur.

**Optimering til Copilot+ pc'er**
Specialbyggede API'er, der er udviklet specifikt til næste generation af Windows-enheder med dedikerede neurale processorenheder (NPU'er) og leverer enestående ydeevne pr. watt.

**Udviklerøkosystem**
Omfattende værktøjer, herunder Visual Studio-integration, grundig dokumentation og eksempelapplikationer, der fremskynder udviklingscyklusserne.

## Læringsmål

Når du har gennemført denne guide til udvikling af Edge AI til Windows, har du styr på de nødvendige færdigheder til at bygge AI-applikationer i produktionskvalitet på Windows-platformen.

### Centrale tekniske kompetencer

**Ekspertise i Windows AI Foundry**
- Forstå arkitekturen og komponenterne i Windows AI Foundry-platformen
- Naviger gennem hele AI-udviklingslivscyklussen i Windows-økosystemet
- Implementer bedste praksis for sikkerhed i AI-applikationer på enheden
- Optimer applikationer til forskellige Windows-hardwarekonfigurationer

**Ekspertise i API-integration**
- Bliv fortrolig med Windows AI-API'er til tekst-, billed- og multimodale applikationer
- Implementer integration af Phi Silica-sprogmodellen til tekstgenerering og ræsonnering
- Implementer computer vision-funktioner ved hjælp af indbyggede API'er til billedbehandling
- Tilpas fortrænede modeller ved hjælp af LoRA (Low-Rank Adaptation) -teknikker

**Implementering med Foundry Local**
- Gennemse, evaluér og implementer open source-sprogmodeller ved hjælp af Foundry Local CLI
- Forstå modeloptimering og kvantisering til lokal implementering
- Implementer offline-AI-funktioner, der virker uden internetforbindelse
- Administrer modellivscyklusser og opdateringer i produktionsmiljøer

**Implementering med Windows ML**
- Få brugerdefinerede ONNX-modeller ind i Windows-applikationer ved hjælp af Windows ML
- Udnyt automatisk hardwareacceleration på tværs af CPU-, GPU- og NPU-arkitekturer
- Implementer inferens i realtid med optimal ressourceudnyttelse
- Design skalerbare AI-applikationer til forskellige kategorier af Windows-enheder

### Færdigheder inden for applikationsudvikling

**Windows-udvikling på tværs af platforme**
- Byg AI-drevne applikationer med .NET MAUI til universel implementering på Windows
- Integrer AI-funktioner i Win32-, UWP- og Progressive Web Applications
- Implementer responsivt UI-design, der tilpasser sig AI-behandlingens tilstand
- Håndter asynkrone AI-operationer med passende mønstre for brugeroplevelsen

**Ydeevneoptimering**
- Profilér og optimér AI-inferensens ydeevne på tværs af forskellige hardwarekonfigurationer
- Implementer effektiv hukommelsesstyring for store sprogmodeller
- Design applikationer, der tilpasser sig elegant efter de tilgængelige hardwarefunktioner
- Anvend cachingstrategier til ofte brugte AI-operationer

**Klar til produktion**
- Implementer omfattende fejlhåndtering og reservefunktioner
- Design telemetri og overvågning af AI-applikationers ydeevne
- Anvend bedste praksis for sikker opbevaring og kørsel af lokale AI-modeller
- Planlæg implementeringsstrategier for virksomheds- og forbrugerapplikationer

### Forretningsmæssig og strategisk forståelse

**Arkitektur for AI-applikationer**
- Design hybride arkitekturer, der optimerer balancen mellem lokal AI-behandling og cloudbaseret AI-behandling
- Vurdér afvejninger mellem modelstørrelse, nøjagtighed og inferenshastighed
- Planlæg dataflowarkitekturer, der beskytter privatlivet og samtidig muliggør intelligens
- Implementer omkostningseffektive AI-løsninger, der skalerer med brugernes behov

**Markedspositionering**
- Forstå konkurrencefordelene ved Windows-native AI-applikationer
- Identificér anvendelsestilfælde, hvor AI på enheden giver en bedre brugeroplevelse
- Udvikl markedsstrategier for AI-forbedrede Windows-applikationer
- Positionér applikationer, så de udnytter fordelene ved Windows-økosystemet

## AI-eksempler til Windows App SDK

Windows App SDK indeholder omfattende eksempler, der demonstrerer AI-integration på tværs af flere frameworks og implementeringsscenarier. Disse eksempler er vigtige referencer til forståelse af mønstre inden for Windows AI-udvikling.

### Eksempler på Windows AI Foundry

| Eksempel | Framework | Fokusområde | Vigtigste funktioner |
|--------|-----------|------------|-------------|
| [cs-winui](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsAIFoundry/cs-winui) | C# WinUI 3 | Integration af Windows AI-API'er | Komplet WinUI-app, der demonstrerer Windows AI-API'er, ARM64-optimering og pakkeimplementering |

**Nøgleteknologier:**
- Windows AI-API'er
- WinUI 3-framework
- ARM64-platformoptimering
- Kompatibilitet med Copilot+ pc'er
- Implementering af pakkede apps

**Forudsætninger:**
- Windows 11; Copilot+ pc anbefales
- Visual Studio 2022
- ARM64-buildkonfiguration
- Windows App SDK 1.8.1+

### Windows ML-eksempler

#### C++-eksempler

| Eksempel | Type | Fokusområde | Vigtigste funktioner |
|--------|------|------------|-------------|
| [CppConsoleDesktop](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Konsolapp | Grundlæggende Windows ML | EP-registrering, kommandolinjeindstillinger, modelkompilering |
| [CppConsoleDesktop.FrameworkDependent](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Konsolapp | Framework-implementering | Delt runtime, mindre implementeringsaftryk |
| [CppConsoleDesktop.SelfContained](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Konsolapp | Selvstændig implementering | Selvstændig implementering uden runtime-afhængigheder |
| [CppConsoleDll](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | DLL | Biblioteksbrug | WindowsML i delt bibliotek, hukommelsesstyring |
| [CppResnetBuildDemo](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Demo | ResNet-vejledning | Modelkonvertering, EP-kompilering, Build 2025-vejledning |

#### C# -eksempler

**Konsolapplikationer**

| Eksempel | Type | Fokusområde | Vigtigste funktioner |
|--------|------|------------|-------------|
| [CSharpConsoleDesktop](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs) | Konsolapp | Grundlæggende C# -integration | Brug af delte hjælpefunktioner, kommandolinjegrænseflade |
| [ResnetBuildDemoCS](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs) | Demo | ResNet-vejledning | Modelkonvertering, EP-kompilering, Build 2025-vejledning |

**GUI-applikationer**

| Eksempel | Framework | Fokusområde | Vigtigste funktioner |
|--------|-----------|------------|-------------|
| [cs-wpf](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-wpf) | WPF | Desktop-GUI | Billedklassificering med WPF-grænseflade |
| [cs-winforms](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-winforms) | Windows Forms | Traditionel GUI | Billedklassificering med Windows Forms |
| [cs-winui](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-winui) | WinUI 3 | Moderne GUI | Billedklassificering med WinUI 3-grænseflade |

#### Python-eksempler

| Eksempel | Sprog | Fokusområde | Vigtigste funktioner |
|--------|----------|------------|-------------|
| [SqueezeNetPython](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/python) | Python | Billedklassificering | WinML Python-bindinger, batchbehandling af billeder |

### Forudsætninger for eksemplerne

**Systemkrav:**
- Windows 11-pc med version 24H2 (build 26100) eller nyere
- Visual Studio 2022 med C++- og .NET-arbejdsbelastninger
- Windows App SDK 1.8.1 eller nyere
- Python 3.10-3.13 til Python-eksempler på x64- og ARM64-enheder

**Specifikt for Windows AI Foundry:**
- Copilot+ pc anbefales for optimal ydeevne
- ARM64-buildkonfiguration til Windows AI-eksempler
- Pakkeidentitet påkrævet (upakkede apps understøttes ikke længere)

### Almindeligt arbejdsgangsmønster for eksempler

De fleste Windows ML-eksempler følger dette standardmønster:

1. **Initialisér miljøet** - Opret ONNX Runtime-miljø
2. **Registrér eksekveringsudbydere** - Find og registrér tilgængelige hardwareacceleratorer (CPU, GPU, NPU)
3. **Indlæs model** - Indlæs ONNX-model, og kompilér eventuelt til målhardwaren
4. **Forbehandl input** - Konvertér billed/data til modellens inputformat
5. **Kør inferens** - Kør modellen, og hent forudsigelser
6. **Behandl resultater** - Anvend softmax, og vis de bedste forudsigelser

### Anvendte modelfiler

| Model | Formål | Medfølger | Bemærkninger |
|-------|---------|----------|-------|
| SqueezeNet | Letvægtsbilledklassificering | ✅ Medfølger | Fortrænet og klar til brug |
| ResNet-50 | Billedklassificering med høj nøjagtighed | ❌ Kræver konvertering | Brug [AI Toolkit](https://code.visualstudio.com/docs/intelligentapps/modelconversion) til konvertering |

### Hardwaresupport

Alle eksempler registrerer og anvender automatisk tilgængelig hardware:
- **CPU** - Universel understøttelse på alle Windows-enheder
- **GPU** - Automatisk registrering og optimering til tilgængelig grafikhardware
- **NPU** - Udnytter neurale processorenheder på understøttede enheder (Copilot+ pc'er)

## Komponenter i Windows AI Foundry-platformen

### 1. Windows AI-API'er

Windows AI-API'er leverer AI-funktioner, der er klar til brug og drevet af modeller på enheden, optimeret til effektivitet og ydeevne på Copilot+ pc-enheder med minimal nødvendig opsætning.

#### Centrale API-kategorier

**Phi Silica-sprogmodel**
- Lille, men kraftfuld sprogmodel til tekstgenerering og ræsonnering
- Optimeret til inferens i realtid med minimalt strømforbrug
- Understøttelse af brugerdefineret finjustering med LoRA-teknikker
- Integration med Windows-semantisk søgning og videnshentning

**Computer vision-API'er**
- **Tekstgenkendelse (OCR)**: Udtræk tekst fra billeder med høj nøjagtighed
- **Billedsuperopløsning**: Opskalér billeder ved hjælp af lokale AI-modeller
- **Billedsegmentering**: Identificér og isolér bestemte objekter i billeder
- **Billedbeskrivelse**: Generér detaljerede tekstbeskrivelser af visuelt indhold
- **Objektfjernelse**: Fjern uønskede objekter fra billeder med AI-drevet udfyldning

**Multimodale funktioner**
- **Integration af syn og sprog**: Kombinér tekst- og billedforståelse
- **Semantisk søgning**: Muliggør forespørgsler i naturligt sprog på tværs af multimedieindhold
- **Videnshentning**: Skab intelligente søgeoplevelser med lokale data

### 2. Foundry Local

Foundry Local giver udviklere hurtig adgang til open source-sprogmodeller, der er klar til brug på Windows Silicon, og gør det muligt at gennemse, teste, interagere med og implementere modeller i lokale applikationer.

#### Eksempelapplikationer til Foundry Local

Det [Foundry Local-lager](https://github.com/microsoft/Foundry-Local/tree/main/samples) indeholder omfattende eksempler på flere programmeringssprog og frameworks, der demonstrerer forskellige integrationsmønstre og anvendelsestilfælde.

| Eksempel | Sprog/Framework | Fokusområde | Vigtigste funktioner |
|--------|-------------------|------------|-------------|
| [dotNET/rag](https://github.com/microsoft/Foundry-Local/tree/main/samples/dotNET/rag) | C# / .NET | RAG-implementering | Semantic Kernel-integration, Qdrant-vektorlager, JINA-indlejringer, dokumentindlæsning, chatstreaming |
| [electron/foundry-chat](https://github.com/microsoft/Foundry-Local/tree/main/samples/electron/foundry-chat) | JavaScript / Electron | Desktopchatapp | Chat på tværs af platforme, lokal-/cloudmodelswitching, OpenAI SDK-integration, streaming i realtid |
| [js/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/js/hello-foundry-local) | JavaScript / Node.js | Grundlæggende integration | Enkel brug af SDK, initialisering af model, grundlæggende chatfunktionalitet |
| [python/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/python/hello-foundry-local) | Python | Grundlæggende integration | Brug af Python SDK, streaming af svar, OpenAI-kompatibelt API |
| [rust/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/rust/hello-foundry-local) | Rust | Systemintegration | SDK-brug på lavt niveau, asynkrone operationer, reqwest HTTP-klient |

#### Eksempelkategorier efter anvendelsestilfælde

**RAG (Retrieval-Augmented Generation)**
- **dotNET/rag**: Komplet RAG-implementering med Semantic Kernel, Qdrant-vektordatabase og JINA-indlejringer
- **Arkitektur**: Dokumentindlæsning → Tekstopdeling → Vektorindlejringer → Lighedssøgning → Kontekstbevidste svar
- **Teknologier**: Microsoft.SemanticKernel, Qdrant.Client, BERT ONNX-indlejringer, streaming af chatfuldførelser

**Desktopapplikationer**
- **electron/foundry-chat**: Produktionsklar chatapplikation med skift mellem lokale og/cloudmodeller
- **Funktioner**: Modelvælger, streaming af svar, fejlhåndtering, implementering på tværs af platforme
- **Arkitektur**: Electron-hovedproces, IPC-kommunikation, sikre preload-scripts

**Eksempler på SDK-integration**
- **JavaScript (Node.js)**: Grundlæggende modelinteraktion og streaming af svar
- **Python**: Brug af OpenAI-kompatibelt API med asynkron streaming
- **Rust**: Integration på lavt niveau med reqwest og tokio til asynkrone operationer

#### Forudsætninger for Foundry Local-eksempler

**Systemkrav:**
- Windows 11 med Foundry Local installeret
- Node.js v16+ til JavaScript/Electron-eksempler
- .NET 8.0+ til C# eksempler
- Python 3.10+ til Python-eksempler
- Rust 1.70+ til Rust-eksempler

**Installation:**
```powershell
# Install Foundry Local
winget install Microsoft.FoundryLocal

# Verify installation
foundry --version
foundry model list
```

#### Opsætning for specifikke eksempler

**dotNET RAG-eksempel:**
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

**Electron-chat-eksempel:**
```powershell
# Set environment variables for cloud fallback
$env:YOUR_API_KEY="your-cloud-api-key"
$env:YOUR_ENDPOINT="your-cloud-endpoint"
$env:YOUR_MODEL_NAME="your-cloud-model"

# Install dependencies and run
npm install
npm start
```

**JavaScript/Python/Rust-eksempler:**
```powershell
# Download model (confirmed Windows v2.5.0 small-chat alias)
foundry run qwen3-0.6b

# Run respective sample
node src/app.js          # JavaScript
python src/app.py        # Python
cargo run               # Rust
```

#### Vigtigste funktioner

**Modelkatalog**
- Omfattende samling af optimerede open source-modeller
- Modeller optimeret til CPU'er, GPU'er og NPU'er, klar til øjeblikkelig implementering
- Understøttelse af populære modelfamilier, herunder Llama, Mistral, Phi og specialiserede domænemodeller

**CLI-integration**
- Kommandolinjegrænseflade til modeladministration og -implementering
- Automatiserede arbejdsgange til optimering og kvantisering
- Integration med populære udviklingsmiljøer og CI/CD-pipelines

**Lokal implementering**
- Fuldstændig offlinefunktion uden afhængighed af skyen
- Understøttelse af brugerdefinerede modelformater og konfigurationer
- Effektiv modelbetjening med automatisk hardwareoptimering

### 3. Windows ML

Windows ML fungerer som den centrale AI-platform og integrerede inferensruntime i Windows, så udviklere effektivt kan implementere brugerdefinerede modeller på tværs af det brede Windows-hardwareøkosystem.

#### Arkitekturfordele

**Universel hardwaresupport**
- Automatisk optimering til AMD-, Intel-, NVIDIA- og Qualcomm-chips
- Understøttelse af CPU-, GPU- og NPU-kørsel med transparent skift
- Hardwareabstraktion, der eliminerer behovet for platformspecifikt optimeringsarbejde

**Fleksible modeller**
- Understøttelse af ONNX-modelformat med automatisk konvertering fra populære frameworks
- Implementering af brugerdefinerede modeller med ydeevne i produktionsklasse
- Integration med eksisterende Windows-applikationsarkitekturer

**Virksomhedsintegration**
- Kompatibel med Windows-sikkerheds- og complianceframeworks
- Understøttelse af værktøjer til virksomhedsinstallation og -administration
- Integration med Windows-systemer til enhedsadministration og -overvågning

## Udviklingsarbejdsgang

### Fase 1: Miljøopsætning og værktøjskonfiguration

**Klargøring af udviklingsmiljø**
1. Installer Visual Studio 2022 med C++- og .NET-arbejdsbelastninger
2. Installer Windows App SDK 1.8.1 eller nyere
3. Konfigurer Windows AI Foundry CLI-værktøjer
4. Konfigurer AI Toolkit-udvidelsen til Visual Studio Code
5. Opsæt værktøjer til profilering og overvågning af ydeevne
6. Sørg for ARM64-buildkonfiguration med henblik på Copilot+ PC-optimering

**Opsætning af eksempelarkiv**
1. Klon [Windows App SDK-eksempelarkivet](https://github.com/microsoft/WindowsAppSDK-Samples)
2. Gå til `Samples/WindowsAIFoundry/cs-winui` for eksempler på Windows AI API
3. Gå til `Samples/WindowsML` for omfattende eksempler på Windows ML
4. Gennemgå [buildkravene](https://learn.microsoft.com/windows/apps/windows-app-sdk/system-requirements) for dine målplatforme

**Udforskning af AI Dev Gallery**
- Udforsk eksempelprogrammer og referenceimplementeringer
- Afprøv Windows AI API'er med interaktive demonstrationer
- Gennemgå kildekoden for bedste praksis og mønstre
- Find relevante eksempler til dit specifikke anvendelsestilfælde

### Fase 2: Valg og integration af modeller

**Analyse af krav**
- Definer de funktionelle krav til AI-funktionerne
- Fastlæg ydeevnebegrænsninger og optimeringsmål
- Vurder krav til beskyttelse af personlige oplysninger og sikkerhed
- Planlæg implementeringsarkitektur og skaleringsstrategier

**Evaluering af modeller**
- Brug Foundry Local til at afprøve open source-modeller til dit anvendelsestilfælde
- Sammenlign Windows AI API'er med kravene til brugerdefinerede modeller
- Vurder afvejningen mellem modelstørrelse, nøjagtighed og inferenshastighed
- Lav prototyper af integrationsmetoder med udvalgte modeller

### Fase 3: Applikationsudvikling

**Kerneintegration**
- Implementer integration med Windows AI API med korrekt fejlhåndtering
- Design brugergrænseflader, der understøtter arbejdsgange for AI-behandling
- Implementer strategier til caching og optimering af modelinferens
- Tilføj telemetri og overvågning af AI-operationers ydeevne

**Test og validering**
- Test applikationer på forskellige Windows-hardwarekonfigurationer
- Valider ydeevnemålinger under forskellige belastningsforhold
- Implementer automatiseret test af AI-funktionernes pålidelighed
- Udfør brugeroplevelsestest af AI-forbedrede funktioner

### Fase 4: Optimering og implementering

**Optimering af ydeevne**
- Profiler applikationens ydeevne på tværs af de relevante hardwarekonfigurationer
- Optimer hukommelsesforbrug og strategier for indlæsning af modeller
- Implementer adaptiv adfærd baseret på tilgængelige hardwarefunktioner
- Finjuster brugeroplevelsen til forskellige ydeevnescenarier

**Produktionsimplementering**
- Pak applikationer med de nødvendige AI-modelafhængigheder
- Implementer opdateringsmekanismer for modeller og applikationslogik
- Konfigurer overvågning og analyse til produktionsmiljøer
- Planlæg udrulningsstrategier for virksomheds- og forbrugerimplementeringer

## Praktiske implementeringseksempler

### Eksempel 1: Applikation til intelligent dokumentbehandling

Byg en Windows-applikation, der behandler dokumenter ved hjælp af flere AI-funktioner:

**Anvendte teknologier:**
- Phi Silica til opsummering af dokumenter og besvarelse af spørgsmål
- OCR-API'er til udtrækning af tekst fra scannede dokumenter
- API'er til billedbeskrivelse til analyse af diagrammer og illustrationer
- Brugerdefinerede ONNX-modeller til dokumentklassifikation

**Implementeringsmetode:**
- Design en modulær arkitektur med udskiftelige AI-komponenter
- Implementer asynkron behandling af store dokumentbatcher
- Tilføj statusindikatorer og mulighed for annullering af langvarige handlinger
- Medtag offlinefunktion til behandling af følsomme dokumenter

### Eksempel 2: System til lagerstyring i detailhandlen

Opret et AI-drevet lagersystem til detailhandelsapplikationer:

**Anvendte teknologier:**
- Billedsegmentering til produktidentifikation
- Brugerdefinerede synsmodeller til klassifikation af mærker og kategorier
- Implementering af specialiserede sprogmodeller til detailhandel med Foundry Local
- Integration med eksisterende POS- og lagersystemer

**Implementeringsmetode:**
- Byg kameraintegration til produktscanning i realtid
- Implementer stregkode- og visuel produktgenkendelse
- Tilføj forespørgsler på naturligt sprog til lageret ved hjælp af lokale sprogmodeller
- Design en skalerbar arkitektur til implementering i flere butikker

### Eksempel 3: Assistent til sundhedsdokumentation

Udvikl et værktøj til sundhedsdokumentation, der beskytter personlige oplysninger:

**Anvendte teknologier:**
- Phi Silica til generering af medicinske notater og klinisk beslutningsstøtte
- OCR til digitalisering af håndskrevne patientjournaler
- Brugerdefinerede medicinske sprogmodeller implementeret via Windows ML
- Lokal vektorlagring til søgning i medicinsk viden

**Implementeringsmetode:**
- Sørg for fuld offlinefunktion af hensyn til patienternes privatliv
- Implementer validering og forslag til medicinsk terminologi
- Tilføj revisionslogning for at sikre overholdelse af lovkrav
- Design integration med eksisterende elektroniske patientjournalsystemer

## Strategier til optimering af ydeevne

### Hardwarebevidst udvikling

**NPU-optimering**
- Design applikationer, så de udnytter NPU-funktionerne på Copilot+ pc'er
- Implementer problemfri reservefunktion til GPU/CPU på enheder uden NPU
- Optimer modelformater til NPU-specifik acceleration
- Overvåg NPU-udnyttelse og termiske egenskaber

**Hukommelsesadministration**
- Implementer effektive strategier til indlæsning og caching af modeller
- Brug hukommelseskortlægning til store modeller for at reducere opstartstiden
- Design applikationer med lavt hukommelsesforbrug til enheder med begrænsede ressourcer
- Implementer modelkvantisering for at optimere hukommelsesforbruget

**Batterieffektivitet**
- Optimer AI-operationer, så strømforbruget bliver så lavt som muligt
- Implementer adaptiv behandling baseret på batteristatus
- Design effektiv baggrundsbehandling til kontinuerlige AI-operationer
- Brug værktøjer til effektprofilering for at optimere energiforbruget

### Skalerbarhedsovervejelser

**Multitrådning**
- Design trådsikre AI-operationer til samtidig behandling
- Implementer effektiv fordeling af arbejde på tværs af tilgængelige kerner
- Brug async/await-mønstre til ikke-blokerende AI-operationer
- Planlæg optimering af trådpuljer til forskellige hardwarekonfigurationer

**Cachingstrategier**
- Implementer intelligent caching af hyppigt anvendte AI-operationer
- Design strategier for ugyldiggørelse af cache ved modelopdateringer
- Brug vedvarende caching til ressourcekrævende forbehandlingsoperationer
- Implementer distribueret caching til scenarier med flere brugere

## Bedste praksis for sikkerhed og beskyttelse af personlige oplysninger

### Databeskyttelse

**Lokal behandling**
- Sørg for, at følsomme data aldrig forlader den lokale enhed
- Implementer sikker lagring af AI-modeller og midlertidige data
- Brug Windows-sikkerhedsfunktioner til applikationssandkasser
- Krypter lagrede modeller og mellemliggende behandlingsresultater

**Modelsikkerhed**
- Valider modellens integritet før indlæsning og kørsel
- Implementer sikre mekanismer til modelopdatering
- Brug signerede modeller for at forhindre manipulation
- Anvend adgangskontrol på modelfiler og konfiguration

### Overholdelseshensyn

**Overensstemmelse med regler**
- Design applikationer, så de opfylder kravene i GDPR, HIPAA og andre regler
- Implementer revisionslogning af AI-beslutningsprocesser
- Giv mulighed for gennemsigtighed i AI-genererede resultater
- Giv brugerne kontrol over AI-databehandling

**Virksomhedssikkerhed**
- Integrer med Windows' virksomhedssikkerhedspolitikker
- Understøt administreret implementering via værktøjer til virksomhedsadministration
- Implementer rollebaseret adgangskontrol til AI-funktioner
- Giv administratorer kontrol over AI-funktioner

## Fejlfinding og debugging

### Almindelige udviklingsudfordringer

**Problemer med buildkonfiguration**
- Sørg for ARM64-platformkonfiguration til eksempler på Windows AI API
- Kontrollér, at versionen af Windows App SDK er kompatibel (Kræver 1.8.1 eller nyere)
- Kontrollér, at pakkeidentiteten er konfigureret korrekt (kræves til Windows AI API'er)
- Kontrollér, at buildværktøjerne understøtter målframeworkversionen

**Problemer med indlæsning af modeller**
- Valider ONNX-modellens kompatibilitet med Windows ML
- Kontrollér modelfilens integritet og formatkrav
- Kontrollér kravene til hardwarefunktioner for bestemte modeller
- Fejlfind problemer med hukommelsesallokering under indlæsning af modeller
- Sørg for, at eksekveringsudbyderen er registreret til hardwareacceleration

**Overvejelser om implementeringstilstand**
- **Selvstændig tilstand**: Fuldt understøttet, men med større implementeringsstørrelse
- **Frameworkafhængig tilstand**: Mindre pladsforbrug, men kræver delt runtime
- **Udpakkede applikationer**: Understøttes ikke længere til Windows AI API'er
- Brug `dotnet run -p:Platform=ARM64 -p:SelfContained=true` til selvstændig ARM64-implementering

**Ydeevneproblemer**
- Profiler applikationens ydeevne på tværs af forskellige hardwarekonfigurationer
- Find flaskehalse i AI-behandlingspipelines
- Optimer forbehandling og efterbehandling af data
- Implementer overvågning af ydeevne og alarmer

**Integrationsproblemer**
- Fejlfind problemer med API-integration ved hjælp af korrekt fejlhåndtering
- Valider inputdataformater og krav til forbehandling
- Test grundigt grænsetilfælde og fejlsituationer
- Implementer omfattende logning til fejlfinding af problemer i produktion

### Værktøjer og teknikker til debugging

**Visual Studio-integration**
- Brug AI Toolkit-debuggeren til analyse af modelkørsel
- Profiler ydeevnen for AI-operationer
- Fejlfind asynkrone AI-operationer med korrekt undtagelseshåndtering
- Brug værktøjer til hukommelsesprofilering med henblik på optimering

**Windows AI Foundry-værktøjer**
- Brug Foundry Local CLI til afprøvning og validering af modeller
- Brug testværktøjer til Windows AI API til at kontrollere integrationen
- Implementer brugerdefineret logning til overvågning af AI-operationer
- Opret automatiserede test af AI-funktionernes pålidelighed

## Fremtidssikring af dine applikationer

### Nye teknologier

**Næste generations hardware**
- Design applikationer, så de udnytter fremtidige NPU-funktioner
- Planlæg efter større modeller og øget kompleksitet
- Implementer adaptive arkitekturer til hardware i udvikling
- Overvej kvanteklare algoritmer for at sikre fremtidig kompatibilitet

**Avancerede AI-funktioner**
- Forbered dig på multimodal AI-integration på tværs af flere datatyper
- Planlæg samarbejde i realtid mellem AI på flere enheder
- Design med henblik på muligheder for fødereret læring
- Overvej hybride arkitekturer med intelligens på kanten og i skyen

### Kontinuerlig læring og tilpasning

**Modelopdateringer**
- Implementer problemfri mekanismer til modelopdatering
- Design applikationer, så de kan tilpasse sig forbedrede modelfunktioner
- Planlæg bagudkompatibilitet med eksisterende modeller
- Implementer A/B-test af modelevaluering af ydeevne

**Udvikling af funktioner**
- Design modulære arkitekturer, der kan rumme nye AI-funktioner
- Planlæg integration af nye Windows AI API'er
- Implementer funktionsflag til gradvis udrulning af funktioner
- Design brugergrænseflader, der tilpasser sig forbedrede AI-funktioner

## Konklusion

Udvikling af Windows Edge AI forener kraftfulde AI-funktioner med den robuste, sikre og skalerbare Windows-platform. Ved at mestre Windows AI Foundry-økosystemet kan udviklere skabe intelligente applikationer, der giver enestående brugeroplevelser og samtidig opretholder de højeste standarder for beskyttelse af personlige oplysninger, sikkerhed og ydeevne.

Kombinationen af Windows AI API'er, Foundry Local og Windows ML giver et enestående grundlag for at bygge den næste generation af intelligente Windows-applikationer. I takt med at AI fortsat udvikler sig, sikrer Windows-platformen, at dine applikationer kan følge med nye teknologier, samtidig med at kompatibilitet og ydeevne bevares på tværs af det mangfoldige Windows-hardwareøkosystem.

Uanset om du bygger forbrugerapplikationer, virksomhedsløsninger eller specialiserede brancheværktøjer, giver udvikling af Windows Edge AI dig mulighed for at skabe intelligente, responsive og tæt integrerede oplevelser, der udnytter moderne Windows-enheders fulde potentiale.

## Yderligere ressourcer

### Dokumentation og læring
- [Dokumentation til Windows AI Foundry](https://learn.microsoft.com/windows/ai/)
- [Reference til Windows AI API'er](https://learn.microsoft.com/windows/ai/apis/)
- [Kom godt i gang med at bygge en app med Windows AI API'er](https://learn.microsoft.com/windows/ai/apis/model-setup)
- [Kom godt i gang med Foundry Local](https://learn.microsoft.com/windows/ai/foundry-local/get-started/)
- [Oversigt over Windows ML](https://learn.microsoft.com/windows/ai/new-windows-ml/overview/)
- [Systemkrav til Windows App SDK](https://docs.microsoft.com/windows/apps/windows-app-sdk/system-requirements)
- [Opsætning af udviklingsmiljø til Windows App SDK](https://docs.microsoft.com/windows/apps/windows-app-sdk/set-up-your-development-environment)
- 

### Eksempelarkiver og kode
- [Windows App SDK-eksempler – Windows AI Foundry](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsAIFoundry)
- [Windows App SDK-eksempler – Windows ML](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML)
- [Eksempler på inferens med ONNX Runtime](https://github.com/microsoft/onnxruntime-inference-examples)
- [Windows App SDK-eksempelarkiv](https://github.com/microsoft/WindowsAppSDK-Samples)

### Udviklingsværktøjer
- [AI Toolkit til Visual Studio Code](https://learn.microsoft.com/windows/ai/toolkit/)
- [AI Dev Gallery](https://learn.microsoft.com/windows/ai/ai-dev-gallery/)
- [Windows AI-eksempler](https://learn.microsoft.com/windows/ai/samples/)
- [Værktøjer til modelkonvertering](https://code.visualstudio.com/docs/intelligentapps/modelconversion)

### Teknisk support
- [Dokumentation til Windows ML](https://learn.microsoft.com/windows/ai/new-windows-ml/overview)
- [Dokumentation til ONNX Runtime](https://onnxruntime.ai/docs/)
- [Dokumentation til Windows App SDK](https://docs.microsoft.com/windows/apps/windows-app-sdk/)
- [Rapportér problemer – Windows App SDK-eksempler](https://github.com/microsoft/WindowsAppSDK-Samples/issues)

### Fællesskab og support
- [Windows-udviklerfællesskabet](https://developer.microsoft.com/en-us/windows/)
- [Windows AI Foundry-bloggen](https://blogs.windows.com/windowsdeveloper/)
- [AI-undervisning på Microsoft Learn](https://learn.microsoft.com/training/browse/?products=windows&subjects=artificial-intelligence)

---

*Denne vejledning er beregnet til at udvikle sig sammen med det hurtigt fremadskridende Windows AI-økosystem. Regelmæssige opdateringer sikrer, at den følger med de nyeste platformfunktioner og den bedste udviklingspraksis.*

[08. Praktisk arbejde med Microsoft Foundry Local – komplet værktøjskasse til udviklere](../Module08/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->