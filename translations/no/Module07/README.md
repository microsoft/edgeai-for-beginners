# Kapittel 07: EdgeAI-eksempler

Edge AI er en sammensmelting av kunstig intelligens og edge computing, som muliggjør intelligent behandling direkte på enheter uten å være avhengig av tilkobling til skyen. Dette kapittelet utforsker fem ulike EdgeAI-implementeringer på forskjellige plattformer og i ulike rammeverk, og viser hvor allsidig og kraftig det er å kjøre KI-modeller ved kanten.

## 1. EdgeAI på NVIDIA Jetson Orin Nano

NVIDIA Jetson Orin Nano er et gjennombrudd innen tilgjengelig edge-KI-databehandling, med opptil 67 TOPS KI-ytelse i en kompakt formfaktor på størrelse med et kredittkort. Denne kraftige edge-KI-plattformen gjør utvikling av generativ KI tilgjengelig for hobbyister, studenter og profesjonelle utviklere.

### Viktige funksjoner
- Leverer opptil 67 TOPS KI-ytelse – en forbedring på 1,7 ganger sammenlignet med forgjengeren
- 1024 CUDA-kjerner og opptil 32 Tensor-kjerner for KI-behandling
- 6-kjerners 64-bits Arm Cortex-A78AE v8.2-CPU med en maksimal frekvens på 1,5 GHz
- Priset til bare $249, noe som gir utviklere, studenter og skapere den rimeligste og mest tilgjengelige plattformen

### Bruksområder
Jetson Orin Nano utmerker seg ved kjøring av moderne generative KI-modeller, inkludert visjonstransformere, store språkmodeller og visuell-språklige modeller. Den er spesielt utviklet for GenAI-bruksområder, og nå kan du kjøre flere LLM-er på en enhet som får plass i håndflaten. Populære bruksområder omfatter KI-drevet robotikk, smarte droner, intelligente kameraer og autonome edge-enheter.

**Les mer**: [NVIDIAs Jetson Orin Nano SuperComputer: Det neste store innen EdgeAI](https://medium.com/data-science-in-your-pocket/nvidias-jetson-orin-nano-supercomputer-the-next-big-thing-in-edgeai-e9eff687ae62)

## 2. EdgeAI i mobilapper med .NET MAUI og ONNX Runtime GenAI

Denne løsningen viser hvordan du integrerer generativ KI og store språkmodeller (LLM-er) i mobilapper på tvers av plattformer ved hjelp av .NET MAUI (grensesnitt for apper på flere plattformer) og ONNX Runtime GenAI. Denne tilnærmingen gjør det mulig for .NET-utviklere å bygge avanserte KI-drevne mobilapper som kjører opprinnelig på Android- og iOS-enheter.

### Viktige funksjoner
- Bygget på .NET MAUI-rammeverket, som gir én enkelt kodebase for både Android- og iOS-apper
- Integrasjon med ONNX Runtime GenAI gjør det mulig å kjøre generative KI-modeller direkte på mobilenheter
- Støtter ulike maskinvareakseleratorer tilpasset mobilenheter, inkludert CPU, GPU og spesialiserte mobile KI-prosessorer
- Plattformspesifikke optimaliseringer som CoreML for iOS og NNAPI for Android gjennom ONNX Runtime
- Implementerer hele den generative KI-løkken, inkludert for- og etterbehandling, inferens, logits-behandling, søk og sampling samt administrering av KV-hurtigbuffer

### Fordeler ved utvikling
.NET MAUI-tilnærmingen gjør det mulig for utviklere å utnytte eksisterende C# og .NET-ferdigheter når de bygger KI-apper på tvers av plattformer. ONNX Runtime GenAI-rammeverket støtter flere modellarkitekturer, blant annet Llama, Mistral, Phi, Gemma og mange andre. Optimaliserte ARM64-kjerner akselererer INT4-kvantisert matrisemultiplikasjon og sikrer effektiv ytelse på mobilmaskinvare, samtidig som den velkjente .NET-utviklingsopplevelsen beholdes.

### Bruksområder
Denne løsningen passer perfekt for utviklere som vil bygge KI-drevne mobilapper med .NET-teknologier, blant annet intelligente chatboter, apper for bildegjenkjenning, verktøy for språköversettelse og personlige anbefalingssystemer som kjører fullstendig på enheten for bedre personvern og støtte for bruk uten nett.

**Les mer**: [.NET MAUI ONNX Runtime GenAI-eksempel](https://github.com/microsoft/onnxruntime-genai/tree/jialli/genny-maui/examples/csharp/GennyMaui)

## 3. EdgeAI i Azure med en motor for små språkmodeller

Microsofts Azure-baserte EdgeAI-løsning fokuserer på effektiv utrulling av små språkmodeller (SLM-er) i hybride sky- og edge-miljøer. Denne tilnærmingen bygger bro mellom KI-tjenester i skyen og kravene til utrulling ved kanten.

### Arkitekturfordeler
- Sømløs integrasjon med Azure AI-tjenester
- Kjør SLM-er/LLM-er og multimodale modeller på enheten og i skyen med ONNX Runtime
- Optimalisert for utrulling i bedriftsskala
- Støtte for kontinuerlige modelloppdateringer og -administrasjon

### Bruksområder
Azure EdgeAI-implementeringen utmerker seg i situasjoner som krever KI-utrulling på bedriftsnivå med administrasjonsmuligheter i skyen. Dette omfatter intelligent dokumentbehandling, sanntidsanalyse og hybride KI-arbeidsflyter som utnytter både skyressurser og edge computing.

**Les mer**: [Azure EdgeAI SLM Engine](https://github.com/microsoft/onnxruntime-genai/tree/main/examples/slm_engine)

## [4. EdgeAI med Windows ML](./windowdeveloper.md)

Windows ML er Microsofts banebrytende kjøretidsmiljø, optimalisert for rask inferens av modeller på enheten og forenklet utrulling. Det danner grunnlaget for Windows AI Foundry. Plattformen gjør det mulig for utviklere å lage KI-drevne Windows-apper som utnytter hele bredden av PC-maskinvare.

### Plattformfunksjoner
- Fungerer på alle Windows 11-PC-er med versjon 24H2 (bygg 26100) eller nyere
- Fungerer med all x64- og ARM64-PC-maskinvare, også PC-er uten NPU-er eller GPU-er
- Gjør det mulig for utviklere å ta med egne modeller og distribuere dem effektivt på tvers av økosystemet av silisiumpartnere, inkludert AMD, Intel, NVIDIA og Qualcomm, for CPU, GPU og NPU
- Ved å utnytte infrastruktur-API-er trenger utviklere ikke lenger å lage flere versjoner av appen for ulike typer silisium

### Fordeler for utviklere
Windows ML abstraherer maskinvaren og kjøringsleverandørene, slik at du kan fokusere på å skrive koden. I tillegg oppdateres Windows ML automatisk for å støtte de nyeste NPU-ene, GPU-ene og CPU-ene etter hvert som de blir tilgjengelige. Plattformen tilbyr et enhetlig rammeverk for KI-utvikling på tvers av det mangfoldige maskinvareøkosystemet for Windows.

**Les mer**: 
- [Oversikt over Windows ML](https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/overview)
- [Veiledning for Windows EdgeAI-utvikling](./windowdeveloper.md) – Omfattende veiledning for utvikling av Windows Edge AI

## [5. EdgeAI med Foundry Local-apper](./foundrylocal.md)

Foundry Local gjør det mulig for Windows- og Mac-utviklere å bygge generering med utvidet gjenfinning (RAG) -apper med lokale ressurser i .NET, der lokale språkmodeller kombineres med semantisk søk. Denne tilnærmingen gir KI-løsninger med fokus på personvern som fungerer fullstendig på lokal infrastruktur.

### Teknisk arkitektur
- Kombinerer Phi-språkmodellen, lokale embeddings og Semantic Kernel for å lage et RAG-scenario
- Bruker embeddings som vektorer (matriser) med flyttall som representerer innhold og dets semantiske betydning
- Semantic Kernel fungerer som hovedorkestrator og integrerer Phi og Smart Components for å lage en sømløs RAG-pipeline
- Støtte for lokale vektordatabaser, inkludert SQLite og Qdrant

### Fordeler ved implementering
RAG, eller generering med utvidet gjenfinning, er bare en fancy måte å si «slå opp noe og legg det inn i ledeteksten» på. Denne lokale implementeringen beskytter personvernet samtidig som den gir intelligente svar basert på tilpassede kunnskapsbaser. Tilnærmingen er særlig nyttig i virksomhetsscenarioer som krever datasuverenitet og drift uten nettilkobling.

**Les mer**: 
- [Foundry Local](./foundrylocal.md)
- [Foundry Local RAG-eksempler](https://github.com/microsoft/Foundry-Local/tree/main/samples/dotNET/rag)

### Windows Foundry Local

Microsoft Foundry Local tilbyr en OpenAI-kompatibel REST-server drevet av ONNX Runtime for lokal kjøring av modeller på Windows. Nedenfor finner du en kort, validert oppsummering; se den offisielle dokumentasjonen for fullstendige detaljer.

- Kom i gang: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- Arkitektur: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- CLI-referanse: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- Fullstendig Windows-veiledning i dette repositoriet: [foundrylocal.md](./foundrylocal.md)

Installer eller oppgrader på Windows (cmd.exe):
```cmd
winget install Microsoft.FoundryLocal
winget upgrade --id Microsoft.FoundryLocal
foundry --version
```

Utforsk CLI-kategoriene:
```cmd
foundry model --help
foundry server --help
foundry cache --help
```

Kjør en modell og finn det dynamiske endepunktet:
```cmd
foundry run qwen3-0.6b
foundry server status
```

I Windows Foundry Local v2.5.0-eksempelet `qwen3-0.6b` er CLI-aliaset. Tilgjengeligheten av modeller og varianter kan avhenge av målenheten; se [Foundry Local-veiledningen](./foundrylocal.md) for detaljer om modellkatalogen.

Rask REST-kontroll for å vise modeller (bytt ut PORT med verdien fra status):
```cmd
curl -s http://localhost:PORT/v1/models
```

Tips:
- SDK-integrasjon: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- Ta med din egen modell (kompilere): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## Ressurser for Windows EdgeAI-utvikling

For utviklere som retter seg spesielt mot Windows-plattformen, har vi laget en omfattende veiledning som dekker hele Windows EdgeAI-økosystemet. Denne ressursen gir detaljert informasjon om Windows AI Foundry, inkludert API-er, verktøy og anbefalte fremgangsmåter for EdgeAI-utvikling på Windows.

### Windows AI Foundry-plattformen
Windows AI Foundry-plattformen tilbyr en omfattende samling verktøy og API-er som er spesielt utviklet for Edge AI-utvikling på Windows-enheter. Dette omfatter særskilt støtte for NPU-akselerert maskinvare, integrasjon med Windows ML og plattformspesifikke optimaliseringsteknikker.

**Omfattende veiledning**: [Veiledning for Windows EdgeAI-utvikling](./windowdeveloper.md)

Denne veiledningen dekker:
- Oversikt over Windows AI Foundry-plattformen og komponentene
- Phi Silica API for effektiv inferens på NPU-maskinvare
- API-er for datamaskinsyn for bildebehandling og OCR
- Integrasjon og optimalisering av Windows ML-kjøretidsmiljøet
- Foundry Local CLI for lokal utvikling og testing
- Strategier for maskinvareoptimalisering for Windows-enheter
- Praktiske implementeringseksempler og anbefalte fremgangsmåter

### [AI Toolkit for Edge AI-utvikling](./aitoolkit.md)
For utviklere som bruker Visual Studio Code, tilbyr AI Toolkit-utvidelsen et omfattende utviklingsmiljø som er spesielt utviklet for å bygge, teste og distribuere Edge AI-apper. Dette verktøysettet effektiviserer hele arbeidsflyten for Edge AI-utvikling i VS Code.

**Utviklingsveiledning**: [AI Toolkit for Edge AI-utvikling](./aitoolkit.md)

AI Toolkit-veiledningen dekker:
- Oppdagelse og valg av modeller for utrulling ved kanten
- Arbeidsflyter for lokal testing og optimalisering
- Integrasjon med ONNX og Ollama for edge-modeller
- Teknikker for modellkonvertering og -kvantisering
- Agentutvikling for edge-scenarioer
- Ytelsesevaluering og -overvåking
- Forberedelser til utrulling og anbefalte fremgangsmåter

## Konklusjon

Disse fem EdgeAI-implementeringene viser hvor modne og mangfoldige edge-KI-løsningene som er tilgjengelige i dag, har blitt. Fra maskinvareakselererte edge-enheter som Jetson Orin Nano til programvarerammeverk som ONNX Runtime GenAI og Windows ML har utviklere et enestående utvalg av alternativer for å distribuere intelligente apper ved kanten. 

Felles for alle disse plattformene er at KI-funksjonalitet blir tilgjengelig for flere, slik at avansert maskinlæring blir tilgjengelig for utviklere med ulike ferdighetsnivåer og bruksområder. Enten du bygger mobilapper, skrivebordsprogramvare eller innebygde systemer, gir disse EdgeAI-løsningene grunnlaget for neste generasjon intelligente apper som fungerer effektivt og ivaretar personvernet ved kanten.

Hver plattform har sine unike fordeler: Jetson Orin Nano for maskinvareakselerert edge computing, ONNX Runtime GenAI for mobilutvikling på tvers av plattformer, Azure EdgeAI for integrasjon mellom skyen og kanten i virksomheter, Windows ML for Windows-apper og Foundry Local for personvernorienterte RAG-implementeringer. Til sammen utgjør de et omfattende økosystem for EdgeAI-utvikling.

[Neste: AI Toolkit](aitoolkit.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->