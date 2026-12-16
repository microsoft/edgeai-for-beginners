# Hoofdstuk 07: EdgeAI-voorbeelden

Edge AI combineert kunstmatige intelligentie met edge computing, waardoor intelligente verwerking rechtstreeks op apparaten mogelijk is zonder afhankelijk te zijn van cloudverbindingen. In dit hoofdstuk worden vijf verschillende EdgeAI-implementaties op uiteenlopende platforms en frameworks verkend, die de veelzijdigheid en kracht laten zien van AI-modellen uitvoeren aan de edge.

## 1. EdgeAI op NVIDIA Jetson Orin Nano

De NVIDIA Jetson Orin Nano is een doorbraak op het gebied van toegankelijke edge-AI-computing en levert tot 67 TOPS aan AI-prestaties in een compacte behuizing ter grootte van een creditcard. Dit krachtige edge-AI-platform maakt de ontwikkeling van generatieve AI toegankelijk voor hobbyisten, studenten en professionele ontwikkelaars.

### Belangrijkste functies
- Levert tot 67 TOPS aan AI-prestaties: een verbetering van 1,7× ten opzichte van zijn voorganger
- 1024 CUDA-cores en maximaal 32 Tensor Cores voor AI-verwerking
- 6-core 64-bits Arm Cortex-A78AE v8.2-CPU met een maximale frequentie van 1,5 GHz
- Met een prijs van slechts $249 biedt het ontwikkelaars, studenten en makers het meest betaalbare en toegankelijke platform

### Toepassingen
De Jetson Orin Nano is bijzonder geschikt voor het uitvoeren van moderne generatieve AI-modellen, waaronder vision transformers, grote taalmodellen en vision-language-modellen. Het apparaat is specifiek ontworpen voor GenAI-toepassingen, en nu kunt u meerdere LLM's op een apparaat in zakformaat uitvoeren. Populaire toepassingen zijn onder meer robotica met AI, slimme drones, intelligente camera's en autonome edge-apparaten.

**Meer informatie**: [NVIDIA's Jetson Orin Nano SuperComputer: het volgende grote ding in EdgeAI](https://medium.com/data-science-in-your-pocket/nvidias-jetson-orin-nano-supercomputer-the-next-big-thing-in-edgeai-e9eff687ae62)

## 2. EdgeAI in mobiele toepassingen met .NET MAUI en ONNX Runtime GenAI

Deze oplossing laat zien hoe u generatieve AI en grote taalmodellen (LLM's) kunt integreren in platformoverschrijdende mobiele toepassingen met .NET MAUI (Multi-platform App UI) en ONNX Runtime GenAI. Met deze aanpak kunnen .NET-ontwikkelaars geavanceerde mobiele toepassingen met AI bouwen die native draaien op Android- en iOS-apparaten.

### Belangrijkste functies
- Gebouwd op het .NET MAUI-framework, met één codebasis voor zowel Android- als iOS-toepassingen
- Dankzij de integratie van ONNX Runtime GenAI kunnen generatieve AI-modellen rechtstreeks op mobiele apparaten worden uitgevoerd
- Ondersteunt diverse hardwareversnellers voor mobiele apparaten, waaronder CPU's, GPU's en gespecialiseerde mobiele AI-processors
- Platformspecificieke optimalisaties zoals CoreML voor iOS en NNAPI voor Android via ONNX Runtime
- Implementeert de volledige generatieve AI-cyclus, inclusief voor- en nabewerking, inferentie, logits-verwerking, zoeken en samplen, en beheer van de KV-cache

### Voordelen voor ontwikkeling
Met de .NET MAUI-aanpak kunnen ontwikkelaars hun bestaande C# - en .NET-vaardigheden inzetten om platformoverschrijdende AI-toepassingen te bouwen. Het ONNX Runtime GenAI-framework ondersteunt meerdere modelarchitecturen, waaronder Llama, Mistral, Phi, Gemma en vele andere. Geoptimaliseerde ARM64-kernels versnellen INT4-gekwantiseerde matrixvermenigvuldiging, zodat mobiele hardware efficiënt presteert en de vertrouwde .NET-ontwikkelervaring behouden blijft.

### Toepassingen
Deze oplossing is ideaal voor ontwikkelaars die met .NET-technologieën mobiele toepassingen met AI willen bouwen, zoals intelligente chatbots, apps voor beeldherkenning, hulpmiddelen voor taalvertaling en gepersonaliseerde aanbevelingssystemen. Deze toepassingen draaien volledig op het apparaat, wat de privacy en offline mogelijkheden ten goede komt.

**Meer informatie**: [.NET MAUI ONNX Runtime GenAI-voorbeeld](https://github.com/microsoft/onnxruntime-genai/tree/jialli/genny-maui/examples/csharp/GennyMaui)

## 3. EdgeAI in Azure met de Small Language Models Engine

De op Azure gebaseerde EdgeAI-oplossing van Microsoft richt zich op het efficiënt implementeren van kleine taalmodellen (SLM's) in hybride cloud-edge-omgevingen. Deze aanpak overbrugt de kloof tussen AI-services op cloudschaal en de vereisten voor implementatie aan de edge.

### Architectuurvoordelen
- Naadloze integratie met Azure AI-services
- Voer SLM's uit/LLM's en multimodale modellen op het apparaat en in de cloud met ONNX Runtime
- Geoptimaliseerd voor implementatie op ondernemingsschaal
- Ondersteuning voor doorlopende modelupdates en -beheer

### Toepassingen
De Azure EdgeAI-implementatie is bijzonder geschikt voor scenario's waarin AI op ondernemingsniveau moet worden geïmplementeerd en vanuit de cloud moet kunnen worden beheerd. Denk hierbij aan intelligente documentverwerking, realtime analyses en hybride AI-workflows die zowel cloud- als edge-computing gebruiken.

**Meer informatie**: [Azure EdgeAI SLM Engine](https://github.com/microsoft/onnxruntime-genai/tree/main/examples/slm_engine)

## [4. EdgeAI met Windows ML](./windowdeveloper.md)

Windows ML is de geavanceerde runtime van Microsoft, geoptimaliseerd voor snelle inferentie van modellen op het apparaat en vereenvoudigde implementatie. Het vormt de basis van Windows AI Foundry. Met dit platform kunnen ontwikkelaars Windows-toepassingen met AI bouwen die het volledige spectrum aan pc-hardware benutten.

### Platformmogelijkheden
- Werkt op alle Windows 11-pc's met versie 24H2 (build 26100) of hoger
- Werkt op alle x64- en ARM64-pc-hardware, ook op pc's zonder NPU of GPU
- Hiermee kunnen ontwikkelaars hun eigen modellen gebruiken en efficiënt implementeren binnen het ecosysteem van siliciumpartners, waaronder AMD, Intel, NVIDIA en Qualcomm, voor CPU, GPU en NPU
- Dankzij infrastructuur-API's hoeven ontwikkelaars niet langer meerdere versies van hun app te bouwen voor verschillende siliciumplatforms

### Voordelen voor ontwikkelaars
Windows ML abstraheert de hardware en uitvoeringsproviders, zodat u zich kunt richten op het schrijven van uw code. Bovendien wordt Windows ML automatisch bijgewerkt ter ondersteuning van de nieuwste NPU's, GPU's en CPU's zodra deze beschikbaar komen. Het platform biedt een uniform framework voor AI-ontwikkeling binnen het diverse Windows-hardware-ecosysteem.

**Meer informatie**: 
- [Overzicht van Windows ML](https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/overview)
- [Handleiding voor Windows EdgeAI-ontwikkeling](./windowdeveloper.md) - Uitgebreide handleiding voor Windows Edge AI-ontwikkeling

## [5. EdgeAI met Foundry Local-toepassingen](./foundrylocal.md)

Met Foundry Local kunnen Windows- en Mac-ontwikkelaars Retrieval Augmented Generation (RAG) -toepassingen bouwen met lokale bronnen in .NET, waarbij lokale taalmodellen worden gecombineerd met semantisch zoeken. Deze aanpak biedt privacygerichte AI-oplossingen die volledig op lokale infrastructuur draaien.

### Technische architectuur
- Combineert het Phi-taalmodel, lokale embeddings en Semantic Kernel om een RAG-scenario te creëren
- Gebruikt embeddings als vector (arrays) van floatingpointwaarden die inhoud en de semantische betekenis ervan weergeven
- Semantic Kernel fungeert als de belangrijkste orkestrator en integreert Phi en Smart Components tot een naadloze RAG-pijplijn
- Ondersteuning voor lokale vectordatabases, waaronder SQLite en Qdrant

### Voordelen van de implementatie
RAG, oftewel Retrieval Augmented Generation, is gewoon een ingewikkelde manier om te zeggen: "zoek wat informatie op en zet die in de prompt". Deze lokale implementatie waarborgt de privacy van gegevens en levert tegelijk intelligente antwoorden op basis van aangepaste kennisbanken. Deze aanpak is vooral waardevol voor ondernemingen die gegevenssoevereiniteit en offline werking nodig hebben.

**Meer informatie**: 
- [Foundry Local](./foundrylocal.md)
- [Foundry Local RAG-voorbeelden](https://github.com/microsoft/Foundry-Local/tree/main/samples/dotNET/rag)

### Windows Foundry Local

Microsoft Foundry Local biedt een OpenAI-compatibele REST-server die wordt aangedreven door ONNX Runtime en waarmee modellen lokaal op Windows kunnen worden uitgevoerd. Hieronder vindt u een beknopt, gevalideerd overzicht; raadpleeg de officiële documentatie voor alle details.

- Aan de slag: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- Architectuur: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- CLI-referentie: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- Volledige Windows-handleiding in deze repo: [foundrylocal.md](./foundrylocal.md)

Installeren of bijwerken op Windows (cmd.exe):
```cmd
winget install Microsoft.FoundryLocal
winget upgrade --id Microsoft.FoundryLocal
foundry --version
```

CLI-categorieën verkennen:
```cmd
foundry model --help
foundry server --help
foundry cache --help
```

Een model uitvoeren en het dynamische eindpunt ontdekken:
```cmd
foundry run qwen3-0.6b
foundry server status
```

Voor het voorbeeld van Windows Foundry Local v2.5.0 is `qwen3-0.6b` de CLI-alias. Welke modellen en varianten beschikbaar zijn, kan afhangen van het doelapparaat; raadpleeg de [Foundry Local-handleiding](./foundrylocal.md) voor catalogusdetails.

Snelle REST-controle om modellen weer te geven (vervang PORT door de waarde uit status):
```cmd
curl -s http://localhost:PORT/v1/models
```

Tips:
- SDK-integratie: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- Uw eigen model gebruiken (compileren): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## Windows-resources voor EdgeAI-ontwikkeling

Voor ontwikkelaars die zich specifiek richten op het Windows-platform hebben we een uitgebreide handleiding samengesteld die het volledige Windows EdgeAI-ecosysteem behandelt. Deze bron bevat gedetailleerde informatie over Windows AI Foundry, waaronder API's, hulpmiddelen en aanbevolen werkwijzen voor EdgeAI-ontwikkeling op Windows.

### Windows AI Foundry-platform
Het Windows AI Foundry-platform biedt een uitgebreide reeks hulpmiddelen en API's die speciaal zijn ontworpen voor Edge AI-ontwikkeling op Windows-apparaten. Dit omvat specifieke ondersteuning voor hardware met NPU-versnelling, integratie met Windows ML en platformspecifieke optimalisatietechnieken.

**Uitgebreide handleiding**: [Handleiding voor Windows EdgeAI-ontwikkeling](./windowdeveloper.md)

Deze handleiding behandelt:
- Overzicht en onderdelen van het Windows AI Foundry-platform
- Phi Silica API voor efficiënte inferentie op NPU-hardware
- Computer Vision-API's voor beeldverwerking en OCR
- Integratie en optimalisatie van de Windows ML-runtime
- Foundry Local CLI voor lokale ontwikkeling en tests
- Strategieën voor hardwareoptimalisatie op Windows-apparaten
- Praktische implementatievoorbeelden en aanbevolen werkwijzen

### [AI Toolkit voor Edge AI-ontwikkeling](./aitoolkit.md)
Voor ontwikkelaars die Visual Studio Code gebruiken, biedt de AI Toolkit-extensie een uitgebreide ontwikkelomgeving die speciaal is ontworpen voor het bouwen, testen en implementeren van Edge AI-toepassingen. Deze toolkit stroomlijnt de volledige Edge AI-ontwikkelworkflow in VS Code.

**Ontwikkelhandleiding**: [AI Toolkit voor Edge AI-ontwikkeling](./aitoolkit.md)

De AI Toolkit-handleiding behandelt:
- Modellen ontdekken en selecteren voor implementatie aan de edge
- Workflows voor lokaal testen en optimaliseren
- Integratie van ONNX en Ollama voor edgemodellen
- Technieken voor modelconversie en kwantisering
- Agentontwikkeling voor edge-scenario's
- Prestatie-evaluatie en -bewaking
- Voorbereiding op implementatie en aanbevolen werkwijzen

## Conclusie

Deze vijf EdgeAI-implementaties laten zien hoe volwassen en veelzijdig de edge-AI-oplossingen van vandaag zijn. Van hardwareversnelde edge-apparaten zoals de Jetson Orin Nano tot softwareframeworks zoals ONNX Runtime GenAI en Windows ML: ontwikkelaars hebben ongekende mogelijkheden om intelligente toepassingen aan de edge te implementeren. 

Al deze platforms hebben gemeen dat AI-mogelijkheden voor iedereen toegankelijker worden, zodat ontwikkelaars van uiteenlopende vaardigheidsniveaus en met verschillende toepassingen geavanceerde machine learning kunnen inzetten. Of u nu mobiele toepassingen, desktopsoftware of ingebedde systemen bouwt, deze EdgeAI-oplossingen bieden de basis voor de volgende generatie intelligente toepassingen die efficiënt en met behoud van privacy aan de edge werken.

Elk platform biedt unieke voordelen: Jetson Orin Nano voor hardwareversnelde edge-computing, ONNX Runtime GenAI voor platformoverschrijdende mobiele ontwikkeling, Azure EdgeAI voor integratie van cloud en edge op ondernemingsniveau, Windows ML voor Windows-native toepassingen en Foundry Local voor privacygerichte RAG-implementaties. Samen vormen ze een compleet ecosysteem voor EdgeAI-ontwikkeling.

[Volgende: AI Toolkit](aitoolkit.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->