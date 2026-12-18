# Kapitel 07: EdgeAI-exempel

Edge AI innebär en sammansmältning av artificiell intelligens och edge computing, vilket möjliggör intelligent bearbetning direkt på enheter utan att vara beroende av molnanslutning. I det här kapitlet utforskas fem olika EdgeAI-implementeringar på olika plattformar och i olika ramverk, som visar mångsidigheten och kraften i att köra AI-modeller vid kanten.

## 1. EdgeAI i NVIDIA Jetson Orin Nano

NVIDIA Jetson Orin Nano är ett genombrott inom tillgänglig edge AI-databehandling och levererar upp till 67 TOPS AI-prestanda i ett kompakt format stort som ett kreditkort. Denna kraftfulla edge AI-plattform gör utveckling av generativ AI tillgänglig för hobbyister, studenter och professionella utvecklare.

### Viktiga funktioner
- Levererar upp till 67 TOPS AI-prestanda – en förbättring på 1,7 gånger jämfört med föregångaren
- 1024 CUDA-kärnor och upp till 32 Tensor-kärnor för AI-bearbetning
- 6-kärnig 64-bitars Arm Cortex-A78AE v8.2-CPU med en maximal frekvens på 1,5 GHz
- Prissatt till bara $249, vilket ger utvecklare, studenter och skapare den mest prisvärda och tillgängliga plattformen

### Användningsområden
Jetson Orin Nano är utmärkt för att köra moderna generativa AI-modeller, inklusive vision transformers, stora språkmodeller och vision-language-modeller. Den är särskilt utformad för GenAI-användningsfall, och nu kan du köra flera LLM:er på en enhet som ryms i handflatan. Populära användningsområden är AI-driven robotik, smarta drönare, intelligenta kameror och autonoma edge-enheter.

**Läs mer**: [NVIDIA:s Jetson Orin Nano SuperComputer: Nästa stora grej inom EdgeAI](https://medium.com/data-science-in-your-pocket/nvidias-jetson-orin-nano-supercomputer-the-next-big-thing-in-edgeai-e9eff687ae62)

## 2. EdgeAI i mobilappar med .NET MAUI och ONNX Runtime GenAI

Den här lösningen visar hur generativ AI och stora språkmodeller (LLM:er) kan integreras i plattformsoberoende mobilappar med .NET MAUI (Multi-platform App UI) och ONNX Runtime GenAI. Med det här tillvägagångssättet kan .NET-utvecklare skapa avancerade AI-drivna mobilappar som körs inbyggt på Android- och iOS-enheter.

### Viktiga funktioner
- Bygger på .NET MAUI-ramverket, vilket ger en gemensam kodbas för både Android- och iOS-appar
- Integrering med ONNX Runtime GenAI gör det möjligt att köra generativa AI-modeller direkt på mobila enheter
- Stöder olika hårdvaruacceleratorer anpassade för mobila enheter, inklusive CPU, GPU och specialiserade mobila AI-processorer
- Plattformsspecifika optimeringar som CoreML för iOS och NNAPI för Android via ONNX Runtime
- Implementerar hela den generativa AI-processen, inklusive för- och efterbearbetning, inferens, logits-bearbetning, sökning och sampling samt hantering av KV-cache

### Fördelar för utvecklare
Med .NET MAUI kan utvecklare använda sina befintliga C# - och .NET-kunskaper för att skapa plattformsoberoende AI-appar. ONNX Runtime GenAI-ramverket stöder flera modellarkitekturer, inklusive Llama, Mistral, Phi, Gemma och många andra. Optimerade ARM64-kärnor snabbar upp INT4-kvantiseringens matrismultiplikation, vilket ger effektiv prestanda på mobil hårdvara samtidigt som den välbekanta .NET-utvecklingsupplevelsen bevaras.

### Användningsområden
Den här lösningen passar utvecklare som vill skapa AI-drivna mobilappar med .NET-teknik, till exempel intelligenta chattbotar, appar för bildigenkänning, verktyg för språköversättning och personliga rekommendationssystem. Appar som körs helt på enheten ger bättre integritet och fungerar även offline.

**Läs mer**: [.NET MAUI ONNX Runtime GenAI-exempel](https://github.com/microsoft/onnxruntime-genai/tree/jialli/genny-maui/examples/csharp/GennyMaui)

## 3. EdgeAI i Azure med Small Language Models Engine

Microsofts Azure-baserade EdgeAI-lösning fokuserar på effektiv driftsättning av små språkmodeller (SLM:er) i hybrida moln- och edge-miljöer. Detta tillvägagångssätt överbryggar klyftan mellan AI-tjänster i molnskala och kraven för edge-driftsättning.

### Arkitekturfördelar
- Sömlös integrering med Azure AI-tjänster
- Kör SLM:er/LLM:er och multimodala modeller på enheten och i molnet med ONNX Runtime
- Optimerad för driftsättning i företagsskala
- Stöd för kontinuerliga modelluppdateringar och hantering

### Användningsområden
Azure EdgeAI-implementeringen passar utmärkt för scenarier som kräver AI-driftsättning på företagsnivå med molnbaserade hanteringsfunktioner. Det omfattar intelligent dokumentbearbetning, realtidsanalys och hybrida AI-arbetsflöden som använder både moln- och edge-resurser.

**Läs mer**: [Azure EdgeAI SLM Engine](https://github.com/microsoft/onnxruntime-genai/tree/main/examples/slm_engine)

## [4. EdgeAI med Windows ML](./windowdeveloper.md)

Windows ML är Microsofts toppmoderna körmiljö, optimerad för effektiv inferens av modeller på enheten och enklare driftsättning. Den utgör grunden för Windows AI Foundry. Plattformen gör det möjligt för utvecklare att skapa AI-drivna Windows-appar som utnyttjar hela bredden av PC-hårdvara.

### Plattformens funktioner
- Fungerar på alla Windows 11-datorer med version 24H2 (version 26100) eller senare
- Fungerar på all x64- och ARM64-PC-hårdvara, även datorer utan NPU:er eller GPU:er
- Gör det möjligt för utvecklare att ta med egna modeller och driftsätta dem effektivt i hela ekosystemet av kiselpartner, inklusive AMD, Intel, NVIDIA och Qualcomm, på CPU, GPU och NPU
- Tack vare infrastruktur-API:er behöver utvecklare inte längre skapa flera versioner av appen för olika typer av kisel

### Fördelar för utvecklare
Windows ML abstraherar hårdvaran och körningsleverantörerna, så att du kan fokusera på att skriva din kod. Dessutom uppdateras Windows ML automatiskt för att stödja de senaste NPU:erna, GPU:erna och CPU:erna när de släpps. Plattformen erbjuder ett enhetligt ramverk för AI-utveckling i det mångsidiga Windows-hårdvaruekosystemet.

**Läs mer**: 
- [Översikt över Windows ML](https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/overview)
- [Utvecklingsguide för Windows EdgeAI](./windowdeveloper.md) – En omfattande guide till utveckling av Windows Edge AI

## [5. EdgeAI med Foundry Local-appar](./foundrylocal.md)

Foundry Local gör det möjligt för Windows- och Mac-utvecklare att skapa appar för generering med utökad hämtning (RAG) med lokala resurser i .NET, genom att kombinera lokala språkmodeller med semantisk sökning. Detta tillvägagångssätt ger integritetsfokuserade AI-lösningar som fungerar helt och hållet på lokal infrastruktur.

### Teknisk arkitektur
- Kombinerar språkmodellen Phi, lokala inbäddningar och Semantic Kernel för att skapa ett RAG-scenario
- Använder inbäddningar som vektor (arrayer) med flyttal som representerar innehåll och dess semantiska betydelse
- Semantic Kernel fungerar som den huvudsakliga orkestratorn och integrerar Phi och Smart Components för att skapa ett smidigt RAG-arbetsflöde
- Stöd för lokala vektordatabaser, inklusive SQLite och Qdrant

### Fördelar med implementeringen
RAG, eller generering med utökad hämtning, är bara ett krångligt sätt att säga ”leta upp lite information och lägg in den i prompten”. Den här lokala implementeringen skyddar data samtidigt som den ger intelligenta svar som grundas i anpassade kunskapsbaser. Tillvägagångssättet är särskilt värdefullt i företagsscenarier som kräver datasuveränitet och möjlighet att arbeta offline.

**Läs mer**: 
- [Foundry Local](./foundrylocal.md)
- [Foundry Local RAG-exempel](https://github.com/microsoft/Foundry-Local/tree/main/samples/dotNET/rag)

### Windows Foundry Local

Microsoft Foundry Local tillhandahåller en OpenAI-kompatibel REST-server som drivs av ONNX Runtime för att köra modeller lokalt i Windows. Nedan följer en kort, verifierad sammanfattning. Se den officiella dokumentationen för fullständig information.

- Kom igång: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- Arkitektur: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- CLI-referens: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- Fullständig Windows-guide i det här kodförrådet: [foundrylocal.md](./foundrylocal.md)

Installera eller uppgradera i Windows (cmd.exe):
```cmd
winget install Microsoft.FoundryLocal
winget upgrade --id Microsoft.FoundryLocal
foundry --version
```

Utforska CLI-kategorier:
```cmd
foundry model --help
foundry server --help
foundry cache --help
```

Kör en modell och hitta den dynamiska slutpunkten:
```cmd
foundry run qwen3-0.6b
foundry server status
```

För exemplet med Windows Foundry Local v2.5.0 `qwen3-0.6b` är CLI-aliaset. Vilka modeller och varianter som är tillgängliga kan bero på målenheten. Se [Foundry Local-guiden](./foundrylocal.md) för information om katalogen.

Snabb REST-kontroll för att lista modeller (ersätt PORT med värdet från status):
```cmd
curl -s http://localhost:PORT/v1/models
```

Tips:
- SDK-integrering: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- Ta med din egen modell (kompilera): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## Utvecklingsresurser för Windows EdgeAI

För utvecklare som särskilt riktar sig till Windows-plattformen har vi skapat en omfattande guide som täcker hela Windows EdgeAI-ekosystemet. Resursen innehåller detaljerad information om Windows AI Foundry, inklusive API:er, verktyg och bästa praxis för EdgeAI-utveckling i Windows.

### Windows AI Foundry-plattformen
Windows AI Foundry-plattformen erbjuder en omfattande uppsättning verktyg och API:er som är särskilt utformade för Edge AI-utveckling på Windows-enheter. Det omfattar särskilt stöd för NPU-accelererad hårdvara, integrering med Windows ML och plattformsspecifika optimeringstekniker.

**Omfattande guide**: [Utvecklingsguide för Windows EdgeAI](./windowdeveloper.md)

Den här guiden tar upp:
- Översikt över Windows AI Foundry-plattformen och dess komponenter
- Phi Silica API för effektiv inferens på NPU-hårdvara
- API:er för datorseende för bildbearbetning och OCR
- Integrering och optimering av Windows ML-körmiljön
- Foundry Local CLI för lokal utveckling och testning
- Strategier för hårdvaruoptimering på Windows-enheter
- Praktiska implementeringsexempel och bästa praxis

### [AI Toolkit för utveckling av Edge AI](./aitoolkit.md)
För utvecklare som använder Visual Studio Code erbjuder AI Toolkit-tillägget en omfattande utvecklingsmiljö som är särskilt utformad för att skapa, testa och driftsätta Edge AI-appar. Verktygslådan effektiviserar hela arbetsflödet för Edge AI-utveckling i VS Code.

**Utvecklingsguide**: [AI Toolkit för utveckling av Edge AI](./aitoolkit.md)

AI Toolkit-guiden tar upp:
- Hitta och välja modeller för edge-driftsättning
- Arbetsflöden för lokal testning och optimering
- Integrering av ONNX och Ollama för edge-modeller
- Tekniker för modellkonvertering och kvantisering
- Agentutveckling för edge-scenarier
- Prestandautvärdering och övervakning
- Förberedelser inför driftsättning och bästa praxis

## Slutsats

De här fem EdgeAI-implementeringarna visar hur mogna och mångsidiga edge AI-lösningar har blivit. Från hårdvaruaccelererade edge-enheter som Jetson Orin Nano till programvaruramverk som ONNX Runtime GenAI och Windows ML har utvecklare fler möjligheter än någonsin att driftsätta intelligenta appar vid kanten. 

Gemensamt för alla dessa plattformar är att AI-funktioner görs tillgängliga för fler, så att utvecklare med olika kunskapsnivåer och användningsområden kan använda avancerad maskininlärning. Oavsett om du bygger mobilappar, skrivbordsprogram eller inbyggda system utgör dessa EdgeAI-lösningar grunden för nästa generation intelligenta appar som fungerar effektivt och skyddar integriteten vid kanten.

Varje plattform har sina egna fördelar: Jetson Orin Nano för hårdvaruaccelererad edge computing, ONNX Runtime GenAI för plattformsoberoende mobilutveckling, Azure EdgeAI för integrering mellan företagets moln och edge, Windows ML för Windows-appar och Foundry Local för integritetsfokuserade RAG-implementeringar. Tillsammans utgör de ett komplett ekosystem för EdgeAI-utveckling.

[Nästa: AI Toolkit](aitoolkit.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->