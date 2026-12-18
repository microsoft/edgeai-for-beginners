# Kapitel 07: EdgeAI-eksempler

Edge AI er en sammensmeltning af kunstig intelligens og edge computing, som muliggør intelligent behandling direkte på enheder uden at være afhængig af forbindelse til skyen. Dette kapitel udforsker fem forskellige EdgeAI-implementeringer på tværs af platforme og frameworks og viser alsidigheden og styrken ved at køre AI-modeller på edge-enheder.

## 1. EdgeAI på NVIDIA Jetson Orin Nano

NVIDIA Jetson Orin Nano er et gennembrud inden for tilgængelig edge AI-computing og leverer op til 67 TOPS AI-ydeevne i et kompakt format på størrelse med et kreditkort. Denne kraftfulde edge AI-platform gør udvikling af generativ AI tilgængelig for hobbyister, studerende og professionelle udviklere.

### Nøglefunktioner
- Leverer op til 67 TOPS AI-ydeevne – en forbedring på 1,7 gange i forhold til forgængeren
- 1024 CUDA-kerner og op til 32 Tensor-kerner til AI-behandling
- 6-core Arm Cortex-A78AE v8.2 64-bit CPU med en maksimal frekvens på 1,5 GHz
- Prissat til kun $249, hvilket giver udviklere, studerende og skabere den mest prisvenlige og tilgængelige platform

### Anvendelsesområder
Jetson Orin Nano er særligt velegnet til at køre moderne generative AI-modeller, herunder vision transformers, store sprogmodeller og vision-language-modeller. Den er specifikt designet til GenAI-anvendelser, og nu kan du køre flere LLM'er på en enhed, der kan være i håndfladen. Populære anvendelser omfatter AI-drevet robotteknologi, smarte droner, intelligente kameraer og autonome edge-enheder.

**Læs mere**: [NVIDIA's Jetson Orin Nano SuperComputer: The Next Big Thing in EdgeAI](https://medium.com/data-science-in-your-pocket/nvidias-jetson-orin-nano-supercomputer-the-next-big-thing-in-edgeai-e9eff687ae62)

## 2. EdgeAI i mobilapps med .NET MAUI og ONNX Runtime GenAI

Denne løsning viser, hvordan man integrerer generativ AI og store sprogmodeller (LLM'er) i mobilapps på tværs af platforme ved hjælp af .NET MAUI (Multi-platform App UI) og ONNX Runtime GenAI. Denne tilgang gør det muligt for .NET-udviklere at bygge avancerede AI-drevne mobilapps, der kører indbygget på Android- og iOS-enheder.

### Nøglefunktioner
- Bygget på .NET MAUI-frameworket, som giver én kodebase til både Android- og iOS-apps
- ONNX Runtime GenAI-integration gør det muligt at køre generative AI-modeller direkte på mobilenheder
- Understøtter forskellige hardwareacceleratorer, der er tilpasset mobilenheder, herunder CPU, GPU og specialiserede mobile AI-processorer
- Platformsoptimeringer som CoreML til iOS og NNAPI til Android via ONNX Runtime
- Implementerer hele den generative AI-løkke, herunder for- og efterbehandling, inferens, logits-behandling, søgning og sampling samt håndtering af KV-cache

### Udviklingsfordele
.NET MAUI-tilgangen gør det muligt for udviklere at udnytte deres eksisterende C# - og .NET-færdigheder, mens de bygger AI-apps på tværs af platforme. ONNX Runtime GenAI-frameworket understøtter flere modelarkitekturer, herunder Llama, Mistral, Phi, Gemma og mange andre. Optimerede ARM64-kerner accelererer INT4-kvantiseret matrixmultiplikation og sikrer effektiv ydeevne på mobilhardware, samtidig med at den velkendte .NET-udviklingsoplevelse bevares.

### Anvendelsesområder
Denne løsning er ideel for udviklere, der vil bygge AI-drevne mobilapps med .NET-teknologier, herunder intelligente chatbots, apps til billedgenkendelse, værktøjer til sprogoversættelse og personlige anbefalingssystemer, der udelukkende kører på enheden for at sikre bedre privatliv og mulighed for offlinebrug.

**Læs mere**: [.NET MAUI ONNX Runtime GenAI-eksempel](https://github.com/microsoft/onnxruntime-genai/tree/jialli/genny-maui/examples/csharp/GennyMaui)

## 3. EdgeAI i Azure med Small Language Models Engine

Microsofts Azure-baserede EdgeAI-løsning fokuserer på effektiv implementering af små sprogmodeller (SLM'er) i hybride cloud-edge-miljøer. Denne tilgang bygger bro mellem AI-tjenester i cloud-skala og kravene til edge-implementering.

### Fordele ved arkitekturen
- Problemfri integration med Azure AI-tjenester
- Kør SLM'er/LLM'er og multimodale modeller på enheden og i skyen med ONNX Runtime
- Optimeret til implementering i virksomhedsskala
- Understøttelse af løbende modelopdateringer og -administration

### Anvendelsesområder
Azure EdgeAI-implementeringen er særligt velegnet til situationer, der kræver AI-implementering på virksomhedsniveau med cloud-administrationsfunktioner. Det omfatter intelligent dokumentbehandling, analyser i realtid og hybride AI-arbejdsgange, der udnytter både cloud- og edge-computerressourcer.

**Læs mere**: [Azure EdgeAI SLM Engine](https://github.com/microsoft/onnxruntime-genai/tree/main/examples/slm_engine)

## [4. EdgeAI med Windows ML](./windowdeveloper.md)

Windows ML er Microsofts avancerede runtime, optimeret til effektiv modelinferens på enheden og enkel implementering, og fungerer som fundamentet for Windows AI Foundry. Platformen gør det muligt for udviklere at skabe AI-drevne Windows-apps, der udnytter hele spektret af pc-hardware.

### Platformens funktioner
- Fungerer på alle Windows 11-pc'er med version 24H2 (build 26100) eller nyere
- Fungerer på al x64- og ARM64-pc-hardware, også pc'er uden NPU'er eller GPU'er
- Gør det muligt for udviklere at medbringe egne modeller og implementere dem effektivt på tværs af økosystemet af silicium-partnere, herunder AMD, Intel, NVIDIA og Qualcomm, på CPU, GPU og NPU
- Med infrastruktur-API'er behøver udviklere ikke længere at oprette flere builds af deres app for at understøtte forskellige chips

### Fordele for udviklere
Windows ML abstraherer hardwaren og eksekveringsudbyderne, så du kan fokusere på at skrive din kode. Windows ML opdateres desuden automatisk, så de nyeste NPU'er, GPU'er og CPU'er understøttes, når de lanceres. Platformen tilbyder et samlet framework til AI-udvikling på tværs af det mangfoldige Windows-hardwareøkosystem.

**Læs mere**: 
- [Oversigt over Windows ML](https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/overview)
- [Vejledning til Windows EdgeAI-udvikling](./windowdeveloper.md) - Omfattende vejledning til Windows Edge AI-udvikling

## [5. EdgeAI med Foundry Local-apps](./foundrylocal.md)

Foundry Local gør det muligt for Windows- og Mac-udviklere at bygge Retrieval Augmented Generation (RAG) -apps ved hjælp af lokale ressourcer i .NET, hvor lokale sprogmodeller kombineres med semantisk søgning. Denne tilgang giver privatlivsorienterede AI-løsninger, der udelukkende fungerer på lokal infrastruktur.

### Teknisk arkitektur
- Kombinerer Phi-sprogmodellen, lokale embeddings og Semantic Kernel for at skabe et RAG-scenarie
- Bruger embeddings som vektorer (arrays) af flydende kommatal, der repræsenterer indhold og dets semantiske betydning
- Semantic Kernel fungerer som den primære orkestrator og integrerer Phi og Smart Components for at skabe en problemfri RAG-pipeline
- Understøtter lokale vektordatabaser, herunder SQLite og Qdrant

### Fordele ved implementeringen
RAG, eller Retrieval Augmented Generation, er blot en smart måde at sige "slå noget op, og føj det til prompten" på. Denne lokale implementering sikrer databeskyttelse og giver samtidig intelligente svar baseret på brugerdefinerede vidensbaser. Tilgangen er særligt nyttig i virksomhedsscenarier, der kræver datasuverænitet og mulighed for offlinebrug.

**Læs mere**: 
- [Foundry Local](./foundrylocal.md)
- [Foundry Local RAG-eksempler](https://github.com/microsoft/Foundry-Local/tree/main/samples/dotNET/rag)

### Windows Foundry Local

Microsoft Foundry Local leverer en OpenAI-kompatibel REST-server, der drives af ONNX Runtime, til lokal kørsel af modeller på Windows. Nedenfor finder du en kort, valideret oversigt. Se den officielle dokumentation for alle detaljer.

- Kom godt i gang: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- Arkitektur: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- CLI-reference: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- Komplet Windows-vejledning i dette repo: [foundrylocal.md](./foundrylocal.md)

Installer eller opgrader på Windows (cmd.exe):
```cmd
winget install Microsoft.FoundryLocal
winget upgrade --id Microsoft.FoundryLocal
foundry --version
```

Gennemse CLI-kategorier:
```cmd
foundry model --help
foundry server --help
foundry cache --help
```

Kør en model, og find det dynamiske endpoint:
```cmd
foundry run qwen3-0.6b
foundry server status
```

I eksemplet med Windows Foundry Local v2.5.0 `qwen3-0.6b` er CLI-aliasset. Tilgængeligheden af modeller og varianter kan afhænge af målenheden. Se [Foundry Local-vejledningen](./foundrylocal.md) for detaljer om kataloget.

Hurtig REST-kontrol for at vise modeller (erstat PORT med værdien fra status):
```cmd
curl -s http://localhost:PORT/v1/models
```

Tip:
- SDK-integration: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- Medbring din egen model (kompilér): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## Ressourcer til Windows EdgeAI-udvikling

Til udviklere, der specifikt arbejder med Windows-platformen, har vi udarbejdet en omfattende vejledning, som dækker hele Windows EdgeAI-økosystemet. Denne ressource indeholder detaljerede oplysninger om Windows AI Foundry, herunder API'er, værktøjer og bedste praksis for EdgeAI-udvikling på Windows.

### Windows AI Foundry-platformen
Windows AI Foundry-platformen tilbyder en omfattende samling værktøjer og API'er, der er særligt udviklet til Edge AI-udvikling på Windows-enheder. Det omfatter særlig understøttelse af NPU-accelereret hardware, Windows ML-integration og platformspecifikke optimeringsteknikker.

**Omfattende vejledning**: [Vejledning til Windows EdgeAI-udvikling](./windowdeveloper.md)

Denne vejledning dækker:
- Oversigt over Windows AI Foundry-platformen og dens komponenter
- Phi Silica API til effektiv inferens på NPU-hardware
- Computer Vision-API'er til billedbehandling og OCR
- Integration og optimering af Windows ML-runtime
- Foundry Local CLI til lokal udvikling og test
- Strategier til hardwareoptimering for Windows-enheder
- Praktiske implementeringseksempler og bedste praksis

### [AI Toolkit til Edge AI-udvikling](./aitoolkit.md)
For udviklere, der bruger Visual Studio Code, tilbyder AI Toolkit-udvidelsen et omfattende udviklingsmiljø, der er særligt udviklet til at bygge, teste og implementere Edge AI-apps. Dette værktøjssæt strømliner hele arbejdsgangen for Edge AI-udvikling i VS Code.

**Udviklingsvejledning**: [AI Toolkit til Edge AI-udvikling](./aitoolkit.md)

AI Toolkit-vejledningen dækker:
- Opdagelse og udvælgelse af modeller til edge-implementering
- Arbejdsgange til lokal test og optimering
- Integration af ONNX og Ollama til edge-modeller
- Teknikker til modelkonvertering og -kvantisering
- Udvikling af agenter til edge-scenarier
- Ydeevneevaluering og overvågning
- Forberedelse til implementering og bedste praksis

## Konklusion

Disse fem EdgeAI-implementeringer viser modenheden og mangfoldigheden i de edge AI-løsninger, der findes i dag. Fra hardwareaccelererede edge-enheder som Jetson Orin Nano til softwareframeworks som ONNX Runtime GenAI og Windows ML har udviklere flere muligheder end nogensinde før for at implementere intelligente apps på edge-enheder. 

Fælles for alle disse platforme er demokratiseringen af AI-funktioner, som gør avanceret maskinlæring tilgængelig for udviklere med forskellige færdighedsniveauer og anvendelsesområder. Uanset om man bygger mobilapps, desktopsoftware eller indlejrede systemer, danner disse EdgeAI-løsninger grundlaget for næste generation af intelligente apps, der fungerer effektivt og beskytter privatlivet på edge-enheder.

Hver platform har sine egne fordele: Jetson Orin Nano til hardwareaccelereret edge-computing, ONNX Runtime GenAI til mobiludvikling på tværs af platforme, Azure EdgeAI til integration af cloud og edge i virksomheder, Windows ML til Windows-indbyggede apps og Foundry Local til privatlivsfokuserede RAG-implementeringer. Tilsammen udgør de et omfattende økosystem til EdgeAI-udvikling.

[Næste: AI Toolkit](aitoolkit.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->