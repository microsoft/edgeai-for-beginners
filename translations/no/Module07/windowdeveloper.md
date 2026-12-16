# Veiledning for utvikling av Edge AI for Windows

## Introduksjon

Velkommen til utvikling av Edge AI for Windows – din omfattende veiledning til å bygge intelligente applikasjoner som utnytter kraften i lokal AI ved hjelp av Microsofts Windows AI Foundry-plattform. Denne veiledningen er laget spesielt for Windows-utviklere som vil integrere banebrytende Edge AI-funksjoner i applikasjonene sine, samtidig som de utnytter hele spekteret av maskinvareakselerasjon i Windows.

### Fordelene med Windows AI

Windows AI Foundry er en enhetlig, pålitelig og sikker plattform som støtter hele AI-utviklingslivssyklusen – fra valg og finjustering av modeller til optimalisering og distribusjon på tvers av CPU-, GPU-, NPU- og hybride skyarkitekturer. Plattformen gjør AI-utvikling tilgjengelig for flere ved å tilby:

- **Maskinvareabstraksjon**: Sømløs distribusjon på tvers av silisium fra AMD, Intel, NVIDIA og Qualcomm
- **Intelligens på enheten**: Personvernbevarende AI som kjører helt lokalt på maskinvaren
- **Optimalisert ytelse**: Modeller som er forhåndsoptimalisert for Windows-maskinvarekonfigurasjoner
- **Klar for bedrifter**: Sikkerhets- og samsvarsfunksjoner på produksjonsnivå

### Windows ML 
Windows Machine Learning (ML) gjør det mulig for C#, C++- og Python-utviklere å kjøre ONNX AI-modeller lokalt på Windows-PC-er via ONNX Runtime, med automatisk håndtering av kjøringsleverandører for ulik maskinvare (CPU-er, GPU-er, NPU-er). [ONNX Runtime](https://onnxruntime.ai/docs/) kan brukes med modeller fra PyTorch, Tensorflow/Keras, TFLite, scikit-learn og andre rammeverk.


![WindowsML Et diagram som viser en ONNX-modell som går gjennom Windows ML og deretter når NPU-er, GPU-er og CPU-er.l](https://learn.microsoft.com/en-us/windows/ai/images/winml-diagram.png)

Windows ML tilbyr en delt, Windows-omfattende kopi av ONNX Runtime, samt muligheten til å laste ned kjøringsleverandører dynamisk (EP-er).

### Hvorfor Windows for Edge AI?

**Universell maskinvarestøtte**
Windows ML sørger for automatisk maskinvareoptimalisering i hele Windows-økosystemet, slik at AI-applikasjonene dine yter optimalt uavhengig av den underliggende silisiumarkitekturen.

**Integrert AI-kjøremiljø**
Den innebygde inferensmotoren i Windows ML fjerner behovet for komplisert konfigurering, slik at utviklere kan fokusere på applikasjonslogikk i stedet for infrastruktur.

**Optimalisering for Copilot+ PC**
Spesialbygde API-er utviklet spesielt for neste generasjons Windows-enheter med dedikerte nevrale prosessorenheter (NPU-er) som gir eksepsjonell ytelse per watt.

**Utviklerøkosystem**
Omfattende verktøy, blant annet Visual Studio-integrasjon, fyldig dokumentasjon og eksempelapplikasjoner som forkorter utviklingssyklusene.

## Læringsmål

Når du har fullført denne veiledningen for utvikling av Edge AI for Windows, behersker du de viktigste ferdighetene for å bygge produksjonsklare AI-applikasjoner på Windows-plattformen.

### Kjernekompetanse innen teknologi

**Beherske Windows AI Foundry**
- Forstå arkitekturen og komponentene i Windows AI Foundry-plattformen
- Navigere gjennom hele AI-utviklingslivssyklusen i Windows-økosystemet
- Implementere beste praksis for sikkerhet i AI-applikasjoner som kjører på enheten
- Optimalisere applikasjoner for ulike Windows-maskinvarekonfigurasjoner

**Ekspertise innen API-integrasjon**
- Beherske Windows AI-API-er for tekst-, bilde- og multimodale applikasjoner
- Implementere Phi Silica-språkmodellintegrasjon for tekstgenerering og resonnering
- Ta i bruk datasynfunksjoner ved hjelp av innebygde API-er for bildebehandling
- Tilpasse forhåndstrente modeller ved hjelp av LoRA (Low-Rank Adaptation) teknikker

**Implementering av Foundry Local**
- Bla gjennom, evaluere og distribuere språkmodeller med åpen kildekode ved hjelp av Foundry Local CLI
- Forstå modelloptimalisering og kvantisering for lokal distribusjon
- Implementere frakoblede AI-funksjoner som virker uten internettilkobling
- Administrere modellens livssyklus og oppdateringer i produksjonsmiljøer

**Distribusjon med Windows ML**
- Ta i bruk egendefinerte ONNX-modeller i Windows-applikasjoner ved hjelp av Windows ML
- Utnytte automatisk maskinvareakselerasjon på tvers av CPU-, GPU- og NPU-arkitekturer
- Implementere inferens i sanntid med optimal ressursutnyttelse
- Utforme skalerbare AI-applikasjoner for ulike kategorier av Windows-enheter

### Ferdigheter innen applikasjonsutvikling

**Utvikling av Windows-applikasjoner på tvers av plattformer**
- Bygge AI-drevne applikasjoner med .NET MAUI for universell distribusjon på Windows
- Integrere AI-funksjoner i Win32-, UWP- og progressive webapplikasjoner
- Implementere responsive brukergrensesnitt som tilpasser seg AI-behandlingstilstander
- Håndtere asynkrone AI-operasjoner med gode mønstre for brukeropplevelse

**Ytelsesoptimalisering**
- Profilere og optimalisere ytelsen til AI-inferens på tvers av ulike maskinvarekonfigurasjoner
- Implementere effektiv minneadministrasjon for store språkmodeller
- Utforme applikasjoner som tilpasser seg tilgjengelige maskinvarefunksjoner på en smidig måte
- Ta i bruk hurtigbufring for AI-operasjoner som brukes ofte

**Klargjøring for produksjon**
- Implementere omfattende feilhåndtering og reservefunksjoner
- Utforme telemetri og overvåking av AI-applikasjoners ytelse
- Bruke beste praksis for sikker lagring og kjøring av lokale AI-modeller
- Planlegge distribusjonsstrategier for bedrifts- og forbrukerapplikasjoner

### Forretningsmessig og strategisk forståelse

**Arkitektur for AI-applikasjoner**
- Utforme hybride arkitekturer som balanserer lokal AI-behandling og skybasert AI-behandling
- Vurdere avveininger mellom modellstørrelse, nøyaktighet og inferenshastighet
- Planlegge dataflytarkitekturer som ivaretar personvernet samtidig som de muliggjør intelligens
- Implementere kostnadseffektive AI-løsninger som kan skaleres i takt med brukernes behov

**Markedsposisjonering**
- Forstå konkurransefordelene ved AI-applikasjoner som er utviklet for Windows
- Identifisere bruksområder der AI på enheten gir en bedre brukeropplevelse
- Utvikle strategier for markedsintroduksjon av AI-forbedrede Windows-applikasjoner
- Posisjonere applikasjoner slik at de utnytter fordelene ved Windows-økosystemet

## Eksempler på Windows App SDK AI

Windows App SDK tilbyr omfattende eksempler som viser AI-integrasjon på tvers av flere rammeverk og distribusjonsscenarioer. Disse eksemplene er viktige referanser for å forstå mønstre for Windows AI-utvikling.

### Eksempler på Windows AI Foundry

| Eksempel | Rammeverk | Fokusområde | Viktige funksjoner |
|--------|-----------|------------|-------------|
| [cs-winui](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsAIFoundry/cs-winui) | C# WinUI 3 | Integrasjon av Windows AI-API-er | Komplett WinUI-app som demonstrerer Windows AI-API-er, ARM64-optimalisering og pakkeinstallert distribusjon |

**Nøkkelteknologier:**
- Windows AI-API-er
- WinUI 3-rammeverk
- Optimalisering for ARM64-plattformen
- Kompatibilitet med Copilot+ PC
- Distribusjon av pakkeinstallert app

**Forutsetninger:**
- Windows 11; Copilot+ PC anbefales
- Visual Studio 2022
- ARM64-byggkonfigurasjon
- Windows App SDK 1.8.1 eller nyere

### Windows ML-eksempler

#### C++-eksempler

| Eksempel | Type | Fokusområde | Viktige funksjoner |
|--------|------|------------|-------------|
| [CppConsoleDesktop](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Konsollapp | Grunnleggende Windows ML | Oppdagelse av EP-er, kommandolinjealternativer, modellkompilering |
| [CppConsoleDesktop.FrameworkDependent](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Konsollapp | Rammeverksdistribusjon | Delt kjøremiljø, mindre distribusjonsfotavtrykk |
| [CppConsoleDesktop.SelfContained](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Konsollapp | Selvstendig distribusjon | Frittstående distribusjon, ingen avhengigheter til kjøremiljø |
| [CppConsoleDll](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | DLL | Bruk av bibliotek | WindowsML i delt bibliotek, minneadministrasjon |
| [CppResnetBuildDemo](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Demo | ResNet-veiledning | Modellkonvertering, EP-kompilering, Build 2025-veiledning |

#### C# eksempler

**Konsollapplikasjoner**

| Eksempel | Type | Fokusområde | Viktige funksjoner |
|--------|------|------------|-------------|
| [CSharpConsoleDesktop](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs) | Konsollapp | Grunnleggende C# integrasjon | Bruk av delte hjelpefunksjoner, kommandolinjegrensesnitt |
| [ResnetBuildDemoCS](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs) | Demo | ResNet-veiledning | Modellkonvertering, EP-kompilering, Build 2025-veiledning |

**Applikasjoner med grafisk brukergrensesnitt**

| Eksempel | Rammeverk | Fokusområde | Viktige funksjoner |
|--------|-----------|------------|-------------|
| [cs-wpf](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-wpf) | WPF | Grafisk brukergrensesnitt for skrivebord | Bildeklassifisering med WPF-grensesnitt |
| [cs-winforms](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-winforms) | Windows Forms | Tradisjonelt grafisk brukergrensesnitt | Bildeklassifisering med Windows Forms |
| [cs-winui](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-winui) | WinUI 3 | Moderne grafisk brukergrensesnitt | Bildeklassifisering med WinUI 3-grensesnitt |

#### Python-eksempler

| Eksempel | Språk | Fokusområde | Viktige funksjoner |
|--------|----------|------------|-------------|
| [SqueezeNetPython](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/python) | Python | Bildeklassifisering | WinML Python-bindinger, behandling av bilder i grupper |

### Forutsetninger for eksemplene

**Systemkrav:**
- Windows 11-PC med versjon 24H2 (bygg 26100) eller nyere
- Visual Studio 2022 med C++- og .NET-arbeidsbelastninger
- Windows App SDK 1.8.1 eller nyere
- Python 3.10–3.13 for Python-eksempler på x64- og ARM64-enheter

**Spesifikt for Windows AI Foundry:**
- Copilot+ PC anbefales for optimal ytelse
- ARM64-byggkonfigurasjon for Windows AI-eksempler
- Pakkeidentitet kreves (apper uten pakke støttes ikke lenger)

### Vanlig arbeidsflyt for eksempler

De fleste Windows ML-eksemplene følger dette standardmønsteret:

1. **Initialiser miljøet** – Opprett ONNX Runtime-miljø
2. **Registrer kjøringsleverandører** – Oppdag og registrer tilgjengelige maskinvareakseleratorer (CPU, GPU, NPU)
3. **Last inn modellen** – Last inn ONNX-modellen, og kompiler den eventuelt for målmaskinvaren
4. **Forbehandle inndata** – Konverter bilder/data til modellens inndataformat
5. **Kjør inferens** – Kjør modellen og hent prediksjoner
6. **Behandle resultatene** – Bruk softmax og vis de øverste prediksjonene

### Modellfiler som brukes

| Modell | Formål | Inkludert | Merknader |
|-------|---------|----------|-------|
| SqueezeNet | Lettvekts bildeklassifisering | ✅ Inkludert | Forhåndstrent, klar til bruk |
| ResNet-50 | Bildeklassifisering med høy nøyaktighet | ❌ Krever konvertering | Bruk [AI Toolkit](https://code.visualstudio.com/docs/intelligentapps/modelconversion) til konvertering |

### Maskinvarestøtte

Alle eksemplene oppdager og bruker tilgjengelig maskinvare automatisk:
- **CPU** – Universell støtte på tvers av alle Windows-enheter
- **GPU** – Automatisk oppdagelse og optimalisering for tilgjengelig grafikkmaskinvare
- **NPU** – Utnytter nevrale prosessorenheter på støttede enheter (Copilot+ PC-er)

## Komponenter i Windows AI Foundry-plattformen

### 1. Windows AI-API-er

Windows AI-API-ene tilbyr AI-funksjoner som er klare til bruk og drives av lokale modeller, optimalisert for effektivitet og ytelse på Copilot+ PC-enheter med minimalt oppsett.

#### Kjerneområder for API-er

**Phi Silica-språkmodell**
- Liten, men kraftig språkmodell for tekstgenerering og resonnering
- Optimalisert for inferens i sanntid med minimalt strømforbruk
- Støtte for egendefinert finjustering med LoRA-teknikker
- Integrasjon med Windows semantiske søk og kunnskapshenting

**API-er for datasyn**
- **Tekstgjenkjenning (OCR)**: Trekk ut tekst fra bilder med høy nøyaktighet
- **Oppskalering av bilder**: Oppskaler bilder ved hjelp av lokale AI-modeller
- **Bildesegmentering**: Identifiser og isoler bestemte objekter i bilder
- **Bildebeskrivelse**: Generer detaljerte tekstbeskrivelser av visuelt innhold
- **Objektfjerning**: Fjern uønskede objekter fra bilder med AI-drevet innmaling

**Multimodale funksjoner**
- **Integrasjon av syn og språk**: Kombiner forståelse av tekst og bilder
- **Semantisk søk**: Gjør det mulig å søke i multimediainnhold med naturlige språkspørringer
- **Kunnskapshenting**: Bygg intelligente søkeopplevelser med lokale data

### 2. Foundry Local

Foundry Local gir utviklere rask tilgang til språkmodeller med åpen kildekode som er klare til bruk på Windows-silisium, med mulighet til å bla gjennom, teste, samhandle med og distribuere modeller i lokale applikasjoner.

#### Eksempelapplikasjoner for Foundry Local

Det [Foundry Local-repositoriet](https://github.com/microsoft/Foundry-Local/tree/main/samples) tilbyr omfattende eksempler på flere programmeringsspråk og rammeverk, som demonstrerer ulike integrasjonsmønstre og bruksområder.

| Eksempel | Språk/Rammeverk | Fokusområde | Viktige funksjoner |
|--------|-------------------|------------|-------------|
| [dotNET/rag](https://github.com/microsoft/Foundry-Local/tree/main/samples/dotNET/rag) | C# / .NET | RAG-implementering | Semantic Kernel-integrasjon, Qdrant-vektorlager, JINA-embeddings, dokumentinnlesing, strømmende chat |
| [electron/foundry-chat](https://github.com/microsoft/Foundry-Local/tree/main/samples/electron/foundry-chat) | JavaScript / Electron | Chatapp for skrivebord | Chat på tvers av plattformer, bytte mellom lokale/og skybaserte modeller, OpenAI SDK-integrasjon, strømming i sanntid |
| [js/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/js/hello-foundry-local) | JavaScript / Node.js | Grunnleggende integrasjon | Enkel SDK-bruk, modellinitialisering, grunnleggende chatfunksjonalitet |
| [python/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/python/hello-foundry-local) | Python | Grunnleggende integrasjon | Bruk av Python SDK, strømmende svar, OpenAI-kompatibelt API |
| [rust/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/rust/hello-foundry-local) | Rust | Systemintegrasjon | SDK-bruk på lavt nivå, asynkrone operasjoner, reqwest HTTP-klient |

#### Eksempelkategorier etter bruksområde

**RAG (Retrieval-Augmented Generation)**
- **dotNET/rag**: Komplett RAG-implementering med Semantic Kernel, Qdrant-vektordatabase og JINA-embeddings
- **Arkitektur**: Dokumentinnlesing → tekstoppdeling → vektorembeddings → likhetssøk → kontekstbevisste svar
- **Teknologier**: Microsoft.SemanticKernel, Qdrant.Client, BERT ONNX-embeddings, strømmende chatfullføring

**Skrivebordsapplikasjoner**
- **electron/foundry-chat**: Produksjonsklar chatapplikasjon med bytte mellom lokale/og skybaserte modeller
- **Funksjoner**: Modellvelger, strømmende svar, feilhåndtering, distribusjon på tvers av plattformer
- **Arkitektur**: Electron-hovedprosess, IPC-kommunikasjon, sikre forhåndsinnlastingsskript

**Eksempler på SDK-integrasjon**
- **JavaScript (Node.js)**: Grunnleggende modellinteraksjon og strømmende svar
- **Python**: Bruk av OpenAI-kompatibelt API med asynkron strømming
- **Rust**: Integrasjon på lavt nivå med reqwest og tokio for asynkrone operasjoner

#### Forutsetninger for Foundry Local-eksempler

**Systemkrav:**
- Windows 11 med Foundry Local installert
- Node.js v16+ for JavaScript/Electron-eksempler
- .NET 8.0+ for C# eksempler
- Python 3.10+ for Python-eksempler
- Rust 1.70+ for Rust-eksempler

**Installasjon:**
```powershell
# Install Foundry Local
winget install Microsoft.FoundryLocal

# Verify installation
foundry --version
foundry model list
```

#### Oppsett for bestemte eksempler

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

**Electron-chatteeksempel:**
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

#### Viktige funksjoner

**Modellkatalog**
- Omfattende samling av forhåndsoptimaliserte modeller med åpen kildekode
- Modeller optimalisert for CPU-er, GPU-er og NPU-er, klare til umiddelbar distribusjon
- Støtte for populære modelfamilier, inkludert Llama, Mistral, Phi og spesialiserte domenemodeller

**CLI-integrasjon**
- Kommandolinjegrensesnitt for modelladministrasjon og distribusjon
- Automatiserte arbeidsflyter for optimalisering og kvantisering
- Integrasjon med populære utviklingsmiljøer og/CI/CD-pipelines

**Lokal distribusjon**
- Fullstendig frakoblet drift uten skyavhengigheter
- Støtte for egendefinerte modellformater og konfigurasjoner
- Effektiv modellservering med automatisk maskinvareoptimalisering

### 3. Windows ML

Windows ML fungerer som den sentrale AI-plattformen og integrerte inferenskjøretiden i Windows, slik at utviklere effektivt kan distribuere tilpassede modeller på tvers av det omfattende Windows-maskinvareøkosystemet.

#### Fordeler med arkitekturen

**Universell maskinvarestøtte**
- Automatisk optimalisering for AMD-, Intel-, NVIDIA- og Qualcomm-brikker
- Støtte for kjøring på CPU, GPU og NPU med sømløs veksling
- Maskinvareabstraksjon som eliminerer behovet for plattformspesifikt optimaliseringsarbeid

**Modellfleksibilitet**
- Støtte for ONNX-modellformat med automatisk konvertering fra populære rammeverk
- Distribusjon av tilpassede modeller med ytelse på produksjonsnivå
- Integrasjon med eksisterende Windows-programarkitekturer

**Virksomhetsintegrasjon**
- Kompatibel med Windows-rammeverk for sikkerhet og samsvar
- Støtte for verktøy for distribusjon og administrasjon i virksomheter
- Integrasjon med systemer for administrasjon og overvåking av Windows-enheter

## Utviklingsarbeidsflyt

### Fase 1: Klargjøring av miljø og konfigurasjon av verktøy

**Klargjøring av utviklingsmiljø**
1. Installer Visual Studio 2022 med arbeidsbelastningene for C++ og .NET
2. Installer Windows App SDK 1.8.1 eller nyere
3. Konfigurer CLI-verktøyene for Windows AI Foundry
4. Konfigurer AI Toolkit-utvidelsen for Visual Studio Code
5. Sett opp verktøy for ytelsesprofilering og overvåking
6. Sørg for ARM64-byggkonfigurasjon for optimalisering på Copilot+ PC

**Klargjøring av eksempellager**
1. Klone [Windows App SDK Samples-lageret](https://github.com/microsoft/WindowsAppSDK-Samples)
2. Gå til `Samples/WindowsAIFoundry/cs-winui` for eksempler på Windows AI API-er
3. Gå til `Samples/WindowsML` for omfattende eksempler på Windows ML
4. Se gjennom [byggekravene](https://learn.microsoft.com/windows/apps/windows-app-sdk/system-requirements) for målplattformene dine

**Utforsking av AI Dev Gallery**
- Utforsk eksempelprogrammer og referanseimplementeringer
- Test Windows AI API-er med interaktive demonstrasjoner
- Se gjennom kildekoden for anbefalte fremgangsmåter og mønstre
- Finn relevante eksempler for ditt spesifikke bruksområde

### Fase 2: Valg og integrering av modeller

**Kravsanalyse**
- Definer funksjonelle krav til AI-funksjoner
- Fastsett ytelsesbegrensninger og optimaliseringsmål
- Vurder krav til personvern og sikkerhet
- Planlegg distribusjonsarkitektur og skaleringsstrategier

**Evaluering av modeller**
- Bruk Foundry Local til å teste modeller med åpen kildekode for bruksområdet ditt
- Sammenlign Windows AI API-er med kravene til tilpassede modeller
- Vurder avveininger mellom modellstørrelse, nøyaktighet og inferenshastighet
- Lag prototyper av integreringstilnærminger med utvalgte modeller

### Fase 3: Programutvikling

**Kjerneintegrasjon**
- Implementer integrasjon med Windows AI API med riktig feilhåndtering
- Utform brukergrensesnitt som tar høyde for arbeidsflyter for AI-behandling
- Implementer strategier for bufring og optimalisering av modellinferens
- Legg til telemetri og overvåking av ytelsen til AI-operasjoner

**Testing og validering**
- Test programmer på ulike Windows-maskinvarekonfigurasjoner
- Valider ytelsesmålinger under ulike belastningsforhold
- Implementer automatisert testing for å sikre pålitelig AI-funksjonalitet
- Gjennomfør brukervennlighetstesting av AI-forbedrede funksjoner

### Fase 4: Optimalisering og distribusjon

**Ytelsesoptimalisering**
- Profiler programytelsen på tvers av målrettede maskinvarekonfigurasjoner
- Optimaliser minnebruk og strategier for modellinnlasting
- Implementer adaptiv atferd basert på tilgjengelige maskinvarefunksjoner
- Finjuster brukeropplevelsen for ulike ytelsesscenarioer

**Produksjonsdistribusjon**
- Pakk programmer med nødvendige AI-modellavhengigheter
- Implementer oppdateringsmekanismer for modeller og programlogikk
- Konfigurer overvåking og analyse for produksjonsmiljøer
- Planlegg utrullingsstrategier for virksomheter og forbrukere

## Praktiske implementeringseksempler

### Eksempel 1: Program for intelligent dokumentbehandling

Bygg et Windows-program som behandler dokumenter ved hjelp av flere AI-funksjoner:

**Teknologier som brukes:**
- Phi Silica for dokumentsammendrag og svar på spørsmål
- OCR-API-er for tekstekstraksjon fra skannede dokumenter
- API-er for bildeforklaring til analyse av diagrammer og figurer
- Egendefinerte ONNX-modeller for dokumentklassifisering

**Implementeringstilnærming:**
- Utform en modulær arkitektur med utbyttbare AI-komponenter
- Implementer asynkron behandling av store dokumentgrupper
- Legg til fremdriftsindikatorer og støtte for avbryting av langvarige operasjoner
- Inkluder frakoblet funksjonalitet for behandling av sensitive dokumenter

### Eksempel 2: System for lagerstyring i detaljhandel

Opprett et AI-drevet lagersystem for detaljhandel:

**Teknologier som brukes:**
- Bildesegmentering for produktidentifikasjon
- Tilpassede synsmodeller for klassifisering av merker og kategorier
- Distribusjon av spesialiserte språkmodeller for detaljhandel med Foundry Local
- Integrasjon med eksisterende POS- og lagersystemer

**Implementeringstilnærming:**
- Bygg kameraintegrasjon for skanning av produkter i sanntid
- Implementer strekkode- og visuell produktgjenkjenning
- Legg til naturlige språkspørringer om lageret ved hjelp av lokale språkmodeller
- Utform en skalerbar arkitektur for distribusjon på tvers av flere butikker

### Eksempel 3: Assistent for helsedokumentasjon

Utvikle et personvernbevarende verktøy for helsedokumentasjon:

**Teknologier som brukes:**
- Phi Silica for generering av medisinske notater og klinisk beslutningsstøtte
- OCR for digitalisering av håndskrevne pasientjournaler
- Tilpassede medisinske språkmodeller distribuert via Windows ML
- Lokal vektorlagring for innhenting av medisinsk kunnskap

**Implementeringstilnærming:**
- Sørg for fullstendig frakoblet drift for å beskytte pasientenes personvern
- Implementer validering og forslag til medisinsk terminologi
- Legg til revisjonslogging for å sikre samsvar med regelverk
- Utform integrasjon med eksisterende elektroniske pasientjournalsystemer

## Strategier for ytelsesoptimalisering

### Maskinvarebevisst utvikling

**NPU-optimalisering**
- Utform programmer slik at de utnytter NPU-funksjonene på Copilot+ PC-er
- Implementer sømløs reservekjøring på GPU/og CPU på enheter uten NPU
- Optimaliser modellformater for NPU-spesifikk akselerasjon
- Overvåk NPU-utnyttelse og termiske egenskaper

**Minneadministrasjon**
- Implementer effektive strategier for modellinnlasting og bufring
- Bruk minnekartlegging for store modeller for å redusere oppstartstiden
- Utform minnebevisste programmer for enheter med begrensede ressurser
- Implementer modellkvantisering for minneoptimalisering

**Batterieffektivitet**
- Optimaliser AI-operasjoner for minimalt strømforbruk
- Implementer adaptiv behandling basert på batteristatus
- Utform effektiv bakgrunnsbehandling for kontinuerlige AI-operasjoner
- Bruk verktøy for strømprofilering til å optimalisere energibruken

### Skalerbarhetshensyn

**Flertråding**
- Utform trådsikre AI-operasjoner for samtidig behandling
- Implementer effektiv arbeidsfordeling på tvers av tilgjengelige kjerner
- Bruk async/await-mønstre for ikke-blokkerende AI-operasjoner
- Planlegg optimalisering av trådpooler for ulike maskinvarekonfigurasjoner

**Bufringsstrategier**
- Implementer intelligent bufring for ofte brukte AI-operasjoner
- Utform strategier for ugyldiggjøring av hurtigbufferen ved modelloppdateringer
- Bruk vedvarende bufring for kostbare forhåndsbehandlingsoperasjoner
- Implementer distribuert bufring for scenarioer med flere brukere

## Beste praksis for sikkerhet og personvern

### Databeskyttelse

**Lokal behandling**
- Sørg for at sensitive data aldri forlater den lokale enheten
- Implementer sikker lagring av AI-modeller og midlertidige data
- Bruk Windows-sikkerhetsfunksjoner til å isolere programmer
- Bruk kryptering på lagrede modeller og mellomliggende behandlingsresultater

**Modellsikkerhet**
- Valider modellintegriteten før innlasting og kjøring
- Implementer sikre mekanismer for modelloppdatering
- Bruk signerte modeller for å forhindre manipulering
- Bruk tilgangskontroller for modellfiler og konfigurasjon

### Hensyn til samsvar

**Samsvar med regelverk**
- Utform programmer slik at de oppfyller kravene i GDPR, HIPAA og andre regelverk
- Implementer revisjonslogging for AI-beslutningsprosesser
- Tilby funksjoner som gir innsyn i AI-genererte resultater
- Gi brukerne kontroll over databehandling med AI

**Virksomhetssikkerhet**
- Integrer med Windows-retningslinjer for virksomhetssikkerhet
- Støtt administrert distribusjon via administrasjonsverktøy for virksomheter
- Implementer rollebaserte tilgangskontroller for AI-funksjoner
- Tilby administratorkontroller for AI-funksjonalitet

## Feilsøking og feilretting

### Vanlige utviklingsutfordringer

**Problemer med byggkonfigurasjon**
- Sørg for ARM64-plattformkonfigurasjon for Windows AI API-eksempler
- Kontroller kompatibiliteten med Windows App SDK-versjonen (Krever 1.8.1 eller nyere)
- Kontroller at pakkeidentiteten er riktig konfigurert (kreves for Windows AI API-er)
- Valider at byggverktøyene støtter målrammeversjonen

**Problemer med modellinnlasting**
- Valider at ONNX-modellen er kompatibel med Windows ML
- Kontroller modellfilens integritet og formatkrav
- Kontroller kravene til maskinvarefunksjoner for bestemte modeller
- Feilsøk problemer med minneallokering under modellinnlasting
- Sørg for registrering av kjøringsleverandør for maskinvareakselerasjon

**Hensyn ved distribusjonsmodus**
- **Selvstendig modus**: Fullt støttet, men gir større distribusjonsstørrelse
- **Rammeverksavhengig modus**: Mindre plassbehov, men krever delt kjøretid
- **Upakkede programmer**: Støttes ikke lenger for Windows AI API-er
- Bruk `dotnet run -p:Platform=ARM64 -p:SelfContained=true` for selvstendig ARM64-distribusjon

**Ytelsesproblemer**
- Profiler programytelsen på tvers av ulike maskinvarekonfigurasjoner
- Identifiser flaskehalser i AI-behandlingspipeliner
- Optimaliser operasjoner for forhånds- og etterbehandling av data
- Implementer ytelsesovervåking og varsling

**Integrasjonsproblemer**
- Feilsøk problemer med API-integrasjon ved hjelp av riktig feilhåndtering
- Valider inndataformater og krav til forhåndsbehandling
- Test grenseverdier og feiltilstander grundig
- Implementer omfattende logging for feilsøking av problemer i produksjon

### Feilsøkingsverktøy og -teknikker

**Visual Studio-integrasjon**
- Bruk AI Toolkit-feilsøkingsverktøyet til å analysere modellkjøring
- Implementer ytelsesprofilering for AI-operasjoner
- Feilsøk asynkrone AI-operasjoner med riktig unntakshåndtering
- Bruk verktøy for minneprofilering til optimalisering

**Windows AI Foundry-verktøy**
- Bruk Foundry Local CLI til testing og validering av modeller
- Bruk testverktøy for Windows AI API til å verifisere integrasjonen
- Implementer egendefinert logging for overvåking av AI-operasjoner
- Opprett automatiserte tester for å sikre pålitelig AI-funksjonalitet

## Fremtidssikring av programmene dine

### Fremvoksende teknologier

**Neste generasjons maskinvare**
- Utform programmer slik at de kan utnytte fremtidige NPU-funksjoner
- Planlegg for større og mer komplekse modeller
- Implementer adaptive arkitekturer for maskinvare i utvikling
- Vurder kvanteklare algoritmer for fremtidig kompatibilitet

**Avanserte AI-funksjoner**
- Forbered deg på multimodal AI-integrasjon med flere datatyper
- Planlegg for AI-samarbeid i sanntid mellom flere enheter
- Utform løsninger med støtte for føderert læring
- Vurder hybride arkitekturer for intelligens på kanten og i skyen

### Kontinuerlig læring og tilpasning

**Modelloppdateringer**
- Implementer sømløse mekanismer for modelloppdatering
- Utform programmer slik at de tilpasser seg forbedrede modellfunksjoner
- Planlegg for bakoverkompatibilitet med eksisterende modeller
- Implementer A/B-testing for evaluering av modellens ytelse

**Videreutvikling av funksjoner**
- Utform modulære arkitekturer som kan ta i bruk nye AI-funksjoner
- Planlegg integrasjon av nye Windows AI API-er
- Implementer funksjonsflagg for gradvis utrulling av funksjonalitet
- Utform brukergrensesnitt som tilpasser seg forbedrede AI-funksjoner

## Konklusjon

Utvikling av Windows Edge AI representerer møtet mellom kraftige AI-funksjoner og den robuste, sikre og skalerbare Windows-plattformen. Ved å mestre Windows AI Foundry-økosystemet kan utviklere lage intelligente programmer som gir enestående brukeropplevelser, samtidig som de opprettholder de høyeste standardene for personvern, sikkerhet og ytelse.

Kombinasjonen av Windows AI API-er, Foundry Local og Windows ML gir et enestående grunnlag for å bygge neste generasjons intelligente Windows-programmer. Etter hvert som AI fortsetter å utvikle seg, sørger Windows-plattformen for at programmene dine kan skaleres i takt med ny teknologi, samtidig som kompatibilitet og ytelse opprettholdes på tvers av det mangfoldige Windows-maskinvareøkosystemet.

Enten du bygger forbrukerprogrammer, virksomhetsløsninger eller spesialiserte bransjeverktøy, gjør utvikling av Windows Edge AI det mulig å skape intelligente, responsive og tett integrerte opplevelser som utnytter det fulle potensialet i moderne Windows-enheter.

## Flere ressurser

### Dokumentasjon og læring
- [Dokumentasjon for Windows AI Foundry](https://learn.microsoft.com/windows/ai/)
- [Referanse for Windows AI API-er](https://learn.microsoft.com/windows/ai/apis/)
- [Kom i gang med å bygge et program ved hjelp av Windows AI API-er](https://learn.microsoft.com/windows/ai/apis/model-setup)
- [Kom i gang med Foundry Local](https://learn.microsoft.com/windows/ai/foundry-local/get-started/)
- [Oversikt over Windows ML](https://learn.microsoft.com/windows/ai/new-windows-ml/overview/)
- [Systemkrav for Windows App SDK](https://docs.microsoft.com/windows/apps/windows-app-sdk/system-requirements)
- [Konfigurering av utviklingsmiljø for Windows App SDK](https://docs.microsoft.com/windows/apps/windows-app-sdk/set-up-your-development-environment)
- 

### Eksempellagre og kode
- [Windows App SDK Samples – Windows AI Foundry](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsAIFoundry)
- [Windows App SDK Samples – Windows ML](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML)
- [Eksempler på inferens med ONNX Runtime](https://github.com/microsoft/onnxruntime-inference-examples)
- [Windows App SDK Samples-lageret](https://github.com/microsoft/WindowsAppSDK-Samples)

### Utviklingsverktøy
- [AI Toolkit for Visual Studio Code](https://learn.microsoft.com/windows/ai/toolkit/)
- [AI Dev Gallery](https://learn.microsoft.com/windows/ai/ai-dev-gallery/)
- [Windows AI-eksempler](https://learn.microsoft.com/windows/ai/samples/)
- [Verktøy for modellkonvertering](https://code.visualstudio.com/docs/intelligentapps/modelconversion)

### Teknisk støtte
- [Dokumentasjon for Windows ML](https://learn.microsoft.com/windows/ai/new-windows-ml/overview)
- [Dokumentasjon for ONNX Runtime](https://onnxruntime.ai/docs/)
- [Dokumentasjon for Windows App SDK](https://docs.microsoft.com/windows/apps/windows-app-sdk/)
- [Rapporter problemer – Windows App SDK Samples](https://github.com/microsoft/WindowsAppSDK-Samples/issues)

### Fellesskap og støtte
- [Windows-utviklerfellesskapet](https://developer.microsoft.com/en-us/windows/)
- [Windows AI Foundry-bloggen](https://blogs.windows.com/windowsdeveloper/)
- [AI-opplæring på Microsoft Learn](https://learn.microsoft.com/training/browse/?products=windows&subjects=artificial-intelligence)

---

*Denne veiledningen er laget for å utvikle seg sammen med det raskt voksende Windows AI-økosystemet. Regelmessige oppdateringer sikrer samsvar med de nyeste plattformfunksjonene og beste praksis for utvikling.*

[08. Praktisk bruk av Microsoft Foundry Local – komplett utviklerverktøysett](../Module08/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->