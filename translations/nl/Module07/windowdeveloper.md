# Handleiding voor Edge AI-ontwikkeling op Windows

## Inleiding

Welkom bij Edge AI-ontwikkeling op Windows: uw uitgebreide handleiding voor het bouwen van intelligente toepassingen die de kracht van AI op het apparaat benutten met behulp van het Windows AI Foundry-platform van Microsoft. Deze handleiding is speciaal bedoeld voor Windows-ontwikkelaars die geavanceerde Edge AI-mogelijkheden in hun toepassingen willen integreren en daarbij het volledige scala aan hardwareversnelling van Windows willen benutten.

### De voordelen van Windows AI

Windows AI Foundry is een uniform, betrouwbaar en veilig platform dat de volledige levenscyclus van AI-ontwikkeling ondersteunt: van modelselectie en verfijning tot optimalisatie en implementatie op CPU-, GPU- en NPU-architecturen en hybride cloudarchitecturen. Dit platform maakt AI-ontwikkeling toegankelijker door het volgende te bieden:

- **Hardwareabstractie**: Naadloze implementatie op chips van AMD, Intel, NVIDIA en Qualcomm
- **Intelligentie op het apparaat**: Privacybeschermende AI die volledig op lokale hardware draait
- **Geoptimaliseerde prestaties**: Modellen die vooraf zijn geoptimaliseerd voor Windows-hardwareconfiguraties
- **Klaar voor ondernemingen**: Beveiligings- en nalevingsfuncties op productieniveau

### Windows ML 
Windows Machine Learning (ML) stelt ontwikkelaars van C#, C++ en Python in staat ONNX AI-modellen lokaal op Windows-pc's uit te voeren via de ONNX Runtime, met automatisch beheer van uitvoeringsproviders voor verschillende hardware (CPU's, GPU's, NPU's). [ONNX Runtime](https://onnxruntime.ai/docs/) kan worden gebruikt met modellen uit PyTorch, Tensorflow/Keras, TFLite, scikit-learn en andere frameworks.


![WindowsML Een diagram dat laat zien hoe een ONNX-model via Windows ML wordt verwerkt en vervolgens NPU's, GPU's en CPU's bereikt.l](https://learn.microsoft.com/en-us/windows/ai/images/winml-diagram.png)

Windows ML biedt een gedeelde Windows-brede kopie van de ONNX Runtime en de mogelijkheid om uitvoeringsproviders dynamisch te downloaden (EP's).

### Waarom Windows voor Edge AI?

**Universele hardwareondersteuning**
Windows ML biedt automatische hardwareoptimalisatie voor het gehele Windows-ecosysteem, zodat uw AI-toepassingen optimaal presteren, ongeacht de onderliggende chiparchitectuur.

**Geïntegreerde AI-runtime**
De ingebouwde inferentie-engine van Windows ML maakt een complexe installatie overbodig, zodat ontwikkelaars zich kunnen richten op toepassingslogica in plaats van infrastructuurkwesties.

**Optimalisatie voor Copilot+ PC**
Doelgerichte API's die speciaal zijn ontworpen voor Windows-apparaten van de volgende generatie met speciale neurale verwerkingseenheden (NPU's) met uitzonderlijke prestaties per watt.

**Ontwikkelaarsecosysteem**
Uitgebreide hulpmiddelen, waaronder integratie met Visual Studio, volledige documentatie en voorbeeldtoepassingen die ontwikkelcycli versnellen.

## Leerdoelen

Na het voltooien van deze handleiding voor Edge AI-ontwikkeling op Windows beheerst u de essentiële vaardigheden voor het bouwen van AI-toepassingen die klaar zijn voor productie op het Windows-platform.

### Kerncompetenties op technisch gebied

**Windows AI Foundry beheersen**
- De architectuur en onderdelen van het Windows AI Foundry-platform begrijpen
- De volledige levenscyclus van AI-ontwikkeling binnen het Windows-ecosysteem doorlopen
- Beveiligingsaanbevelingen toepassen voor AI-toepassingen op het apparaat
- Toepassingen optimaliseren voor verschillende Windows-hardwareconfiguraties

**Expertise in API-integratie**
- Windows AI-API's voor tekst-, beeld- en multimodale toepassingen beheersen
- Phi Silica-taalmodelintegratie toepassen voor tekstgeneratie en redeneren
- Computervisiemogelijkheden implementeren met ingebouwde API's voor beeldverwerking
- Voorgetrainde modellen aanpassen met LoRA (Low-Rank Adaptation) technieken

**Foundry Local implementeren**
- Open-sourcetaalmodellen bekijken, evalueren en implementeren met de Foundry Local CLI
- Modeloptimalisatie en kwantisering voor lokale implementatie begrijpen
- Offline AI-mogelijkheden implementeren die zonder internetverbinding werken
- Modellevenscycli en updates in productieomgevingen beheren

**Windows ML-implementatie**
- Aangepaste ONNX-modellen met Windows ML naar Windows-toepassingen overbrengen
- Automatische hardwareversnelling benutten op CPU-, GPU- en NPU-architecturen
- Realtime-inferentie implementeren met optimaal gebruik van bronnen
- Schaalbare AI-toepassingen ontwerpen voor uiteenlopende categorieën Windows-apparaten

### Vaardigheden in toepassingsontwikkeling

**Windows-ontwikkeling voor meerdere platforms**
- AI-toepassingen bouwen met .NET MAUI voor universele Windows-implementatie
- AI-mogelijkheden integreren in Win32-, UWP- en Progressive Web Applications
- Responsieve UI-ontwerpen implementeren die zich aanpassen aan AI-verwerkingsstatussen
- Asynchrone AI-bewerkingen afhandelen met passende patronen voor de gebruikerservaring

**Prestatieoptimalisatie**
- De prestaties van AI-inferentie op verschillende hardwareconfiguraties profileren en optimaliseren
- Efficiënt geheugenbeheer implementeren voor grote taalmodellen
- Toepassingen ontwerpen die soepel terugschakelen op basis van de beschikbare hardwaremogelijkheden
- Cachestrategieën toepassen voor veelgebruikte AI-bewerkingen

**Klaar voor productie**
- Uitgebreide foutafhandeling en terugvalmechanismen implementeren
- Telemetrie en bewaking ontwerpen voor de prestaties van AI-toepassingen
- Beveiligingsaanbevelingen toepassen voor lokale opslag en uitvoering van AI-modellen
- Implementatiestrategieën plannen voor ondernemings- en consumententoepassingen

### Zakelijk en strategisch inzicht

**Architectuur van AI-toepassingen**
- Hybride architecturen ontwerpen die de verwerking van AI lokaal en in de cloud optimaal combineren
- Afwegingen tussen modelgrootte, nauwkeurigheid en inferentiesnelheid beoordelen
- Architecturen voor gegevensstromen plannen die privacy waarborgen en tegelijkertijd intelligente functies mogelijk maken
- Kosteneffectieve AI-oplossingen implementeren die meegroeien met de behoeften van gebruikers

**Marktpositionering**
- De concurrentievoordelen van AI-toepassingen die eigen zijn aan Windows begrijpen
- Toepassingen identificeren waarbij AI op het apparaat een betere gebruikerservaring biedt
- Go-to-marketstrategieën ontwikkelen voor AI-verbeterde Windows-toepassingen
- Toepassingen positioneren om de voordelen van het Windows-ecosysteem te benutten

## Voorbeelden van AI in Windows App SDK

De Windows App SDK biedt uitgebreide voorbeelden die AI-integratie demonstreren in meerdere frameworks en implementatiescenario's. Deze voorbeelden zijn onmisbare referenties om patronen voor Windows AI-ontwikkeling te begrijpen.

### Voorbeelden van Windows AI Foundry

| Voorbeeld | Framework | Aandachtsgebied | Belangrijkste functies |
|--------|-----------|------------|-------------|
| [cs-winui](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsAIFoundry/cs-winui) | C# WinUI 3 | Integratie van Windows AI-API's | Complete WinUI-app die Windows AI-API's, ARM64-optimalisatie en pakketimplementatie demonstreert |

**Belangrijke technologieën:**
- Windows AI-API's
- WinUI 3-framework
- ARM64-platformoptimalisatie
- Compatibiliteit met Copilot+ PC
- Implementatie van apps als pakket

**Vereisten:**
- Windows 11; Copilot+ PC aanbevolen
- Visual Studio 2022
- ARM64-buildconfiguratie
- Windows App SDK 1.8.1+

### Voorbeelden van Windows ML

#### C++-voorbeelden

| Voorbeeld | Type | Aandachtsgebied | Belangrijkste functies |
|--------|------|------------|-------------|
| [CppConsoleDesktop](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Console-app | Basisprincipes van Windows ML | EP-detectie, opdrachtregelopties, modelcompilatie |
| [CppConsoleDesktop.FrameworkDependent](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Console-app | Frameworkimplementatie | Gedeelde runtime, kleinere implementatiegrootte |
| [CppConsoleDesktop.SelfContained](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Console-app | Zelfstandige implementatie | Zelfstandige implementatie, geen runtimeafhankelijkheden |
| [CppConsoleDll](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | DLL | Bibliotheekgebruik | WindowsML in gedeelde bibliotheek, geheugenbeheer |
| [CppResnetBuildDemo](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Demo | ResNet-zelfstudie | Modelconversie, EP-compilatie, Build 2025-zelfstudie |

#### C# Voorbeelden

**Consoletoepassingen**

| Voorbeeld | Type | Aandachtsgebied | Belangrijkste functies |
|--------|------|------------|-------------|
| [CSharpConsoleDesktop](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs) | Console-app | Basisintegratie van C# Integratie | Gebruik van gedeelde hulpfuncties, opdrachtregelinterface |
| [ResnetBuildDemoCS](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs) | Demo | ResNet-zelfstudie | Modelconversie, EP-compilatie, Build 2025-zelfstudie |

**GUI-toepassingen**

| Voorbeeld | Framework | Aandachtsgebied | Belangrijkste functies |
|--------|-----------|------------|-------------|
| [cs-wpf](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-wpf) | WPF | Desktop-GUI | Beeldclassificatie met WPF-interface |
| [cs-winforms](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-winforms) | Windows Forms | Traditionele GUI | Beeldclassificatie met Windows Forms |
| [cs-winui](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-winui) | WinUI 3 | Moderne GUI | Beeldclassificatie met WinUI 3-interface |

#### Python-voorbeelden

| Voorbeeld | Taal | Aandachtsgebied | Belangrijkste functies |
|--------|----------|------------|-------------|
| [SqueezeNetPython](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/python) | Python | Beeldclassificatie | WinML Python-bindingen, batchgewijze beeldverwerking |

### Vereisten voor voorbeelden

**Systeemvereisten:**
- Windows 11-pc met versie 24H2 (build 26100) of hoger
- Visual Studio 2022 met C++- en .NET-workloads
- Windows App SDK 1.8.1 of hoger
- Python 3.10-3.13 voor Python-voorbeelden op x64- en ARM64-apparaten

**Specifiek voor Windows AI Foundry:**
- Copilot+ PC aanbevolen voor optimale prestaties
- ARM64-buildconfiguratie voor Windows AI-voorbeelden
- Pakketidentiteit vereist (apps zonder pakket worden niet langer ondersteund)

### Veelgebruikte workflow voor voorbeelden

De meeste Windows ML-voorbeelden volgen dit standaardpatroon:

1. **Omgeving initialiseren** - ONNX Runtime-omgeving maken
2. **Uitvoeringsproviders registreren** - Beschikbare hardwareversnellers detecteren en registreren (CPU, GPU, NPU)
3. **Model laden** - ONNX-model laden en eventueel compileren voor de doelhardware
4. **Invoer voorbewerken** - Afbeeldings/gegevens omzetten naar de invoerindeling van het model
5. **Inferentie uitvoeren** - Model uitvoeren en voorspellingen ophalen
6. **Resultaten verwerken** - Softmax toepassen en de beste voorspellingen weergeven

### Gebruikte modelbestanden

| Model | Doel | Inbegrepen | Opmerkingen |
|-------|---------|----------|-------|
| SqueezeNet | Lichtgewicht beeldclassificatie | ✅ Inbegrepen | Voorgetraind, direct te gebruiken |
| ResNet-50 | Beeldclassificatie met hoge nauwkeurigheid | ❌ Conversie vereist | Gebruik [AI Toolkit](https://code.visualstudio.com/docs/intelligentapps/modelconversion) voor conversie |

### Hardwareondersteuning

Alle voorbeelden detecteren en gebruiken automatisch de beschikbare hardware:
- **CPU** - Universele ondersteuning op alle Windows-apparaten
- **GPU** - Automatische detectie en optimalisatie voor beschikbare grafische hardware
- **NPU** - Maakt gebruik van neurale verwerkingseenheden op ondersteunde apparaten (Copilot+ pc's)

## Onderdelen van het Windows AI Foundry-platform

### 1. Windows AI-API's

Windows AI-API's bieden kant-en-klare AI-mogelijkheden die worden aangedreven door modellen op het apparaat en zijn geoptimaliseerd voor efficiëntie en prestaties op Copilot+ PC-apparaten, met minimale installatie.

#### Categorieën van kern-API's

**Phi Silica-taalmodel**
- Klein maar krachtig taalmodel voor tekstgeneratie en redeneren
- Geoptimaliseerd voor realtime-inferentie met minimaal energieverbruik
- Ondersteuning voor aangepaste verfijning met LoRA-technieken
- Integratie met semantisch zoeken en kennisopvraging van Windows

**API's voor computervisie**
- **Tekstherkenning (OCR)**: Tekst met hoge nauwkeurigheid uit afbeeldingen halen
- **Superresolutie van afbeeldingen**: Afbeeldingen opschalen met lokale AI-modellen
- **Beeldsegmentatie**: Specifieke objecten in afbeeldingen identificeren en isoleren
- **Afbeeldingsbeschrijving**: Gedetailleerde tekstbeschrijvingen voor visuele inhoud genereren
- **Objecten wissen**: Ongewenste objecten uit afbeeldingen verwijderen met AI-inpainting

**Multimodale mogelijkheden**
- **Integratie van visie en taal**: Tekst- en beeldbegrip combineren
- **Semantisch zoeken**: Zoekopdrachten in natuurlijke taal voor multimedia-inhoud mogelijk maken
- **Kennisopvraging**: Intelligente zoekervaringen met lokale gegevens bouwen

### 2. Foundry Local

Foundry Local biedt ontwikkelaars snel toegang tot kant-en-klare opensourcetaalmodellen op Windows Silicon, met de mogelijkheid om modellen te bekijken, testen, gebruiken en implementeren in lokale toepassingen.

#### Voorbeeldtoepassingen van Foundry Local

De [Foundry Local-opslagplaats](https://github.com/microsoft/Foundry-Local/tree/main/samples) biedt uitgebreide voorbeelden voor meerdere programmeertalen en frameworks, waarin verschillende integratiepatronen en gebruiksscenario's worden gedemonstreerd.

| Voorbeeld | Taal/Framework | Aandachtsgebied | Belangrijkste functies |
|--------|-------------------|------------|-------------|
| [dotNET/rag](https://github.com/microsoft/Foundry-Local/tree/main/samples/dotNET/rag) | C# / .NET | RAG-implementatie | Integratie met Semantic Kernel, Qdrant-vectoropslag, JINA-embeddings, documentinvoer, streamingchat |
| [electron/foundry-chat](https://github.com/microsoft/Foundry-Local/tree/main/samples/electron/foundry-chat) | JavaScript / Electron | Desktopchat-app | Platformoverschrijdende chat, lokaal/overschakelen tussen cloudmodellen, OpenAI SDK-integratie, realtime streaming |
| [js/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/js/hello-foundry-local) | JavaScript / Node.js | Basisintegratie | Eenvoudig SDK-gebruik, modelinitialisatie, basisfunctionaliteit voor chat |
| [python/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/python/hello-foundry-local) | Python | Basisintegratie | Python SDK-gebruik, streamingreacties, OpenAI-compatibele API |
| [rust/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/rust/hello-foundry-local) | Rust | Systeemintegratie | Laag-niveau-SDK-gebruik, asynchrone bewerkingen, reqwest HTTP-client |

#### Voorbeeldcategorieën per gebruiksscenario

**RAG (Retrieval-Augmented Generation)**
- **dotNET/rag**: Complete RAG-implementatie met Semantic Kernel, de Qdrant-vector database en JINA-embeddings
- **Architectuur**: Documentinvoer → Tekst opsplitsen → Vector-embeddings → Gelijkenis zoeken → Contextbewuste antwoorden
- **Technologieën**: Microsoft.SemanticKernel, Qdrant.Client, BERT ONNX-embeddings, streaming van chatvoltooiingen

**Desktoptoepassingen**
- **electron/foundry-chat**: Productieklaar chatprogramma met lokaal/schakelen tussen cloudmodellen
- **Functies**: Modelselectie, streamingreacties, foutafhandeling, platformoverschrijdende implementatie
- **Architectuur**: Electron-hoofdproces, IPC-communicatie, beveiligde preload-scripts

**Voorbeelden van SDK-integratie**
- **JavaScript (Node.js)**: Basisinteractie met modellen en streamingreacties
- **Python**: OpenAI-compatibel API-gebruik met asynchrone streaming
- **Rust**: Laagniveau-integratie met reqwest en tokio voor asynchrone bewerkingen

#### Vereisten voor Foundry Local-voorbeelden

**Systeemvereisten:**
- Windows 11 met Foundry Local geïnstalleerd
- Node.js v16+ voor JavaScript/Electron-voorbeelden
- .NET 8.0+ voor C# voorbeelden
- Python 3.10+ voor Python-voorbeelden
- Rust 1.70+ voor Rust-voorbeelden

**Installatie:**
```powershell
# Install Foundry Local
winget install Microsoft.FoundryLocal

# Verify installation
foundry --version
foundry model list
```

#### Specifieke configuratie van voorbeelden

**.NET RAG-voorbeeld:**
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

**Electron-chatvoorbeeld:**
```powershell
# Set environment variables for cloud fallback
$env:YOUR_API_KEY="your-cloud-api-key"
$env:YOUR_ENDPOINT="your-cloud-endpoint"
$env:YOUR_MODEL_NAME="your-cloud-model"

# Install dependencies and run
npm install
npm start
```

**JavaScript/Python/Rust-voorbeelden:**
```powershell
# Download model (confirmed Windows v2.5.0 small-chat alias)
foundry run qwen3-0.6b

# Run respective sample
node src/app.js          # JavaScript
python src/app.py        # Python
cargo run               # Rust
```

#### Belangrijkste functies

**Modelcatalogus**
- Uitgebreide verzameling vooraf geoptimaliseerde opensourcemodellen
- Modellen geoptimaliseerd voor CPU's, GPU's en NPU's, klaar voor directe implementatie
- Ondersteuning voor populaire modelfamilies, waaronder Llama, Mistral, Phi en gespecialiseerde domeinmodellen

**CLI-integratie**
- Opdrachtregelinterface voor modelbeheer en implementatie
- Geautomatiseerde optimalisatie- en kwantiseringsworkflows
- Integratie met populaire ontwikkelomgevingen en CI/CD-pijplijnen

**Lokale implementatie**
- Volledig offline gebruik zonder afhankelijkheden van de cloud
- Ondersteuning voor aangepaste modelformaten en configuraties
- Efficiënte modelservice met automatische hardwareoptimalisatie

### 3. Windows ML

Windows ML fungeert als het centrale AI-platform en de geïntegreerde inferentieruntime in Windows, zodat ontwikkelaars aangepaste modellen efficiënt kunnen implementeren op het brede Windows-hardware-ecosysteem.

#### Voordelen van de architectuur

**Universele hardwareondersteuning**
- Automatische optimalisatie voor AMD-, Intel-, NVIDIA- en Qualcomm-chips
- Ondersteuning voor uitvoering op CPU, GPU en NPU met naadloze omschakeling
- Hardwareabstractie die platformspecifiek optimalisatiewerk overbodig maakt

**Flexibiliteit van modellen**
- Ondersteuning voor de ONNX-modelformaat met automatische conversie vanuit populaire frameworks
- Implementatie van aangepaste modellen met prestaties van productiekwaliteit
- Integratie met bestaande Windows-toepassingsarchitecturen

**Integratie in ondernemingen**
- Compatibel met Windows-beveiligings- en complianceframeworks
- Ondersteuning voor implementatie- en beheertools voor ondernemingen
- Integratie met Windows-apparaatbeheer- en bewakingssystemen

## Ontwikkelworkflow

### Fase 1: Omgeving instellen en hulpprogramma's configureren

**Ontwikkelomgeving voorbereiden**
1. Installeer Visual Studio 2022 met de C++- en .NET-workloads
2. Installeer Windows App SDK 1.8.1 of hoger
3. Configureer de Windows AI Foundry CLI-hulpprogramma's
4. Installeer de AI Toolkit-extensie voor Visual Studio Code
5. Stel hulpprogramma's voor prestatieprofilering en -bewaking in
6. Zorg voor een ARM64-buildconfiguratie voor optimalisatie van Copilot+ PC's

**Voorbeeldrepository instellen**
1. Kloon de [Windows App SDK Samples-repository](https://github.com/microsoft/WindowsAppSDK-Samples)
2. Ga naar `Samples/WindowsAIFoundry/cs-winui` voor voorbeelden van de Windows AI API
3. Ga naar `Samples/WindowsML` voor uitgebreide Windows ML-voorbeelden
4. Bekijk de [buildvereisten](https://learn.microsoft.com/windows/apps/windows-app-sdk/system-requirements) voor uw doelplatforms

**De AI Dev Gallery verkennen**
- Verken voorbeeldtoepassingen en referentie-implementaties
- Test Windows AI API's met interactieve demonstraties
- Bekijk de broncode voor aanbevolen werkwijzen en patronen
- Zoek voorbeelden die relevant zijn voor uw specifieke gebruikssituatie

### Fase 2: Modellen selecteren en integreren

**Vereisten analyseren**
- Bepaal de functionele vereisten voor AI-mogelijkheden
- Stel prestatiebeperkingen en optimalisatiedoelen vast
- Evalueer privacy- en beveiligingsvereisten
- Plan de implementatiearchitectuur en schaalstrategieën

**Modellen evalueren**
- Gebruik Foundry Local om opensourcemodellen voor uw gebruikssituatie te testen
- Vergelijk Windows AI API's met de vereisten voor aangepaste modellen
- Evalueer de afwegingen tussen modelgrootte, nauwkeurigheid en inferentiesnelheid
- Maak prototypes van integratiebenaderingen met geselecteerde modellen

### Fase 3: Toepassingen ontwikkelen

**Kernintegratie**
- Implementeer de integratie met Windows AI API's met de juiste foutafhandeling
- Ontwerp gebruikersinterfaces die AI-verwerkingsworkflows ondersteunen
- Implementeer strategieën voor caching en optimalisatie van modelinferentie
- Voeg telemetrie en bewaking toe voor de prestaties van AI-bewerkingen

**Testen en valideren**
- Test toepassingen op verschillende Windows-hardwareconfiguraties
- Valideer prestatiestatistieken onder uiteenlopende belastingsomstandigheden
- Implementeer geautomatiseerde tests om de betrouwbaarheid van AI-functionaliteit te waarborgen
- Voer gebruikservaringstests uit met functies die door AI worden verbeterd

### Fase 4: Optimaliseren en implementeren

**Prestatieoptimalisatie**
- Profileer de toepassingsprestaties op de beoogde hardwareconfiguraties
- Optimaliseer geheugengebruik en strategieën voor het laden van modellen
- Implementeer adaptief gedrag op basis van de beschikbare hardwaremogelijkheden
- Stem de gebruikerservaring af op verschillende prestatiescenario's

**Implementatie in productie**
- Verpak toepassingen met de juiste AI-modelafhankelijkheden
- Implementeer mechanismen voor het bijwerken van modellen en toepassingslogica
- Configureer bewaking en analyse voor productieomgevingen
- Plan implementatiestrategieën voor bedrijfs- en consumententoepassingen

## Praktische implementatievoorbeelden

### Voorbeeld 1: Intelligente toepassing voor documentverwerking

Bouw een Windows-toepassing die documenten verwerkt met behulp van meerdere AI-mogelijkheden:

**Gebruikte technologieën:**
- Phi Silica voor documentsamenvattingen en vraagbeantwoording
- OCR-API's voor tekstextractie uit gescande documenten
- API's voor afbeeldingsbeschrijvingen voor analyse van grafieken en diagrammen
- Aangepaste ONNX-modellen voor documentclassificatie

**Implementatieaanpak:**
- Ontwerp een modulaire architectuur met verwisselbare AI-componenten
- Implementeer asynchrone verwerking voor grote batches documenten
- Voeg voortgangsindicatoren en annuleringsondersteuning toe voor langdurige bewerkingen
- Voeg offline mogelijkheden toe voor de verwerking van gevoelige documenten

### Voorbeeld 2: Systeem voor voorraadbeheer in de detailhandel

Maak een AI-gestuurd voorraadsysteem voor toepassingen in de detailhandel:

**Gebruikte technologieën:**
- Beeldsegmentatie voor productidentificatie
- Aangepaste visiemodellen voor merk- en categorieclassificatie
- Implementatie van gespecialiseerde taalmodellen voor de detailhandel via Foundry Local
- Integratie met bestaande kassasystemen en voorraadsystemen

**Implementatieaanpak:**
- Bouw camera-integratie voor realtime productscanning
- Implementeer barcode- en visuele productherkenning
- Voeg natuurlijke-taalvragen over voorraad toe met behulp van lokale taalmodellen
- Ontwerp een schaalbare architectuur voor implementatie in meerdere winkels

### Voorbeeld 3: Assistent voor zorgdocumentatie

Ontwikkel een privacybeschermend hulpmiddel voor zorgdocumentatie:

**Gebruikte technologieën:**
- Phi Silica voor het genereren van medische aantekeningen en klinische beslissingsondersteuning
- OCR voor het digitaliseren van handgeschreven medische dossiers
- Aangepaste medische taalmodellen die via Windows ML worden geïmplementeerd
- Lokale vectoropslag voor het ophalen van medische kennis

**Implementatieaanpak:**
- Zorg voor volledig offline gebruik ter bescherming van patiëntprivacy
- Implementeer validatie en suggesties voor medische terminologie
- Voeg auditregistratie toe voor naleving van regelgeving
- Ontwerp integratie met bestaande elektronische patiëntendossiersystemen

## Strategieën voor prestatieoptimalisatie

### Hardwarebewuste ontwikkeling

**NPU-optimalisatie**
- Ontwerp toepassingen die gebruikmaken van NPU-mogelijkheden op Copilot+ PC's
- Implementeer een soepele terugval naar de GPU/en CPU op apparaten zonder NPU
- Optimaliseer modelformaten voor NPU-specifieke versnelling
- Bewaak NPU-gebruik en thermische kenmerken

**Geheugenbeheer**
- Implementeer efficiënte strategieën voor het laden en cachen van modellen
- Gebruik geheugentoewijzing om grote modellen te laden en de opstarttijd te verkorten
- Ontwerp geheugenefficiënte toepassingen voor apparaten met beperkte middelen
- Implementeer modelkwantisering voor geheugenoptimalisatie

**Batterijefficiëntie**
- Optimaliseer AI-bewerkingen voor minimaal energieverbruik
- Implementeer adaptieve verwerking op basis van de batterijstatus
- Ontwerp efficiënte achtergrondverwerking voor doorlopende AI-bewerkingen
- Gebruik hulpmiddelen voor energieprofilering om het energieverbruik te optimaliseren

### Schaalbaarheidsoverwegingen

**Multithreading**
- Ontwerp threadveilige AI-bewerkingen voor gelijktijdige verwerking
- Implementeer een efficiënte werkverdeling over de beschikbare kernen
- Gebruik async/await-patronen voor niet-blokkerende AI-bewerkingen
- Plan optimalisatie van de threadpool voor verschillende hardwareconfiguraties

**Strategieën voor caching**
- Implementeer intelligente caching voor veelgebruikte AI-bewerkingen
- Ontwerp strategieën voor cache-invalidatie bij modelupdates
- Gebruik permanente caching voor kostbare voorbewerkingen
- Implementeer gedistribueerde caching voor scenario's met meerdere gebruikers

## Aanbevolen werkwijzen voor beveiliging en privacy

### Gegevensbescherming

**Lokale verwerking**
- Zorg ervoor dat gevoelige gegevens het lokale apparaat nooit verlaten
- Implementeer beveiligde opslag voor AI-modellen en tijdelijke gegevens
- Gebruik Windows-beveiligingsfuncties om toepassingen in een sandbox uit te voeren
- Pas versleuteling toe op opgeslagen modellen en tussenresultaten van verwerking

**Modelbeveiliging**
- Valideer de integriteit van modellen vóór het laden en uitvoeren
- Implementeer veilige mechanismen voor modelupdates
- Gebruik ondertekende modellen om manipulatie te voorkomen
- Pas toegangsbeheer toe voor modelbestanden en configuratie

### Overwegingen rond naleving

**Afstemming op regelgeving**
- Ontwerp toepassingen die voldoen aan de AVG, HIPAA en andere wettelijke vereisten
- Implementeer auditregistratie voor AI-besluitvormingsprocessen
- Bied transparantiefuncties voor door AI gegenereerde resultaten
- Geef gebruikers controle over de verwerking van AI-gegevens

**Beveiliging voor ondernemingen**
- Integreer met het beveiligingsbeleid voor ondernemingen van Windows
- Ondersteun beheerde implementatie via beheerhulpprogramma's voor ondernemingen
- Implementeer op rollen gebaseerd toegangsbeheer voor AI-functies
- Bied beheerders controle over AI-functionaliteit

## Probleemoplossing en foutopsporing

### Veelvoorkomende ontwikkeluitdagingen

**Problemen met de buildconfiguratie**
- Zorg voor een ARM64-platformconfiguratie voor Windows AI API-voorbeelden
- Controleer de compatibiliteit van de Windows App SDK-versie (1.8.1+ vereist)
- Controleer of de pakketidentiteit correct is geconfigureerd (vereist voor Windows AI API's)
- Controleer of de buildhulpprogramma's de doelversie van het framework ondersteunen

**Problemen met het laden van modellen**
- Valideer de compatibiliteit van ONNX-modellen met Windows ML
- Controleer de integriteit van modelbestanden en de formaatvereisten
- Controleer de hardwarevereisten voor specifieke modellen
- Spoor problemen met geheugentoewijzing tijdens het laden van modellen op
- Zorg dat de uitvoeringsprovider is geregistreerd voor hardwareversnelling

**Overwegingen voor de implementatiemodus**
- **Zelfstandige modus**: Volledig ondersteund, maar met een grotere implementatieomvang
- **Frameworkafhankelijke modus**: Kleinere omvang, maar vereist een gedeelde runtime
- **Niet-verpakte toepassingen**: Wordt niet langer ondersteund voor Windows AI API's
- Gebruik `dotnet run -p:Platform=ARM64 -p:SelfContained=true` voor zelfstandige ARM64-implementatie

**Prestatieproblemen**
- Profileer toepassingsprestaties op verschillende hardwareconfiguraties
- Identificeer knelpunten in AI-verwerkingspijplijnen
- Optimaliseer voor- en nabewerkingen van gegevens
- Implementeer prestatiebewaking en waarschuwingen

**Integratieproblemen**
- Spoor problemen met API-integratie op met behulp van de juiste foutafhandeling
- Valideer invoergegevensformaten en vereisten voor voorbewerking
- Test randgevallen en foutomstandigheden grondig
- Implementeer uitgebreide logboekregistratie om productieproblemen op te sporen

### Hulpmiddelen en technieken voor foutopsporing

**Integratie met Visual Studio**
- Gebruik de AI Toolkit-debugger om de modeluitvoering te analyseren
- Implementeer prestatieprofilering voor AI-bewerkingen
- Spoor asynchrone AI-bewerkingen op met de juiste uitzonderingsafhandeling
- Gebruik hulpmiddelen voor geheugenprofilering voor optimalisatie

**Windows AI Foundry-hulpprogramma's**
- Gebruik de Foundry Local CLI om modellen te testen en valideren
- Gebruik Windows AI API-testhulpprogramma's om de integratie te controleren
- Implementeer aangepaste logboekregistratie om AI-bewerkingen te bewaken
- Maak geautomatiseerde tests om de betrouwbaarheid van AI-functionaliteit te waarborgen

## Uw toepassingen toekomstbestendig maken

### Opkomende technologieën

**Hardware van de volgende generatie**
- Ontwerp toepassingen die gebruikmaken van toekomstige NPU-mogelijkheden
- Houd rekening met grotere en complexere modellen
- Implementeer adaptieve architecturen voor zich ontwikkelende hardware
- Overweeg kwantumgeschikte algoritmen voor toekomstige compatibiliteit

**Geavanceerde AI-mogelijkheden**
- Bereid u voor op multimodale AI-integratie met meer gegevenstypen
- Plan realtime, gezamenlijke AI tussen meerdere apparaten
- Ontwerp voor mogelijkheden voor federatief leren
- Overweeg hybride architecturen voor intelligentie aan de rand en in de cloud

### Doorlopend leren en aanpassen

**Modelupdates**
- Implementeer naadloze mechanismen voor modelupdates
- Ontwerp toepassingen die zich aanpassen aan verbeterde modelmogelijkheden
- Plan achterwaartse compatibiliteit met bestaande modellen
- Implementeer A/B-tests om modelprestaties te evalueren

**Functieontwikkeling**
- Ontwerp modulaire architecturen die ruimte bieden aan nieuwe AI-mogelijkheden
- Plan integratie van opkomende Windows AI API's
- Implementeer functievlaggen om mogelijkheden geleidelijk uit te rollen
- Ontwerp gebruikersinterfaces die zich aanpassen aan verbeterde AI-functies

## Conclusie

Windows Edge AI-ontwikkeling brengt krachtige AI-mogelijkheden samen met het robuuste, veilige en schaalbare Windows-platform. Door het Windows AI Foundry-ecosysteem te beheersen, kunnen ontwikkelaars intelligente toepassingen maken die uitzonderlijke gebruikerservaringen bieden en tegelijkertijd de hoogste normen voor privacy, beveiliging en prestaties handhaven.

De combinatie van Windows AI API's, Foundry Local en Windows ML biedt een ongeëvenaarde basis voor het bouwen van de volgende generatie intelligente Windows-toepassingen. Naarmate AI zich verder ontwikkelt, zorgt het Windows-platform ervoor dat uw toepassingen meegroeien met opkomende technologieën en compatibel en performant blijven binnen het diverse Windows-hardware-ecosysteem.

Of u nu consumententoepassingen, bedrijfsoplossingen of gespecialiseerde branchehulpmiddelen bouwt, met Windows Edge AI-ontwikkeling kunt u intelligente, responsieve en diep geïntegreerde ervaringen creëren die het volledige potentieel van moderne Windows-apparaten benutten.

## Aanvullende bronnen

### Documentatie en leren
- [Documentatie over Windows AI Foundry](https://learn.microsoft.com/windows/ai/)
- [Referentie voor Windows AI API's](https://learn.microsoft.com/windows/ai/apis/)
- [Aan de slag met het bouwen van een app met Windows AI API's](https://learn.microsoft.com/windows/ai/apis/model-setup)
- [Aan de slag met Foundry Local](https://learn.microsoft.com/windows/ai/foundry-local/get-started/)
- [Overzicht van Windows ML](https://learn.microsoft.com/windows/ai/new-windows-ml/overview/)
- [Systeemvereisten voor Windows App SDK](https://docs.microsoft.com/windows/apps/windows-app-sdk/system-requirements)
- [De ontwikkelomgeving voor Windows App SDK instellen](https://docs.microsoft.com/windows/apps/windows-app-sdk/set-up-your-development-environment)
- 

### Voorbeeldrepositories en code
- [Windows App SDK Samples - Windows AI Foundry](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsAIFoundry)
- [Windows App SDK Samples - Windows ML](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML)
- [Voorbeelden van ONNX Runtime-inferentie](https://github.com/microsoft/onnxruntime-inference-examples)
- [Windows App SDK Samples-repository](https://github.com/microsoft/WindowsAppSDK-Samples)

### Ontwikkelhulpprogramma's
- [AI Toolkit voor Visual Studio Code](https://learn.microsoft.com/windows/ai/toolkit/)
- [AI Dev Gallery](https://learn.microsoft.com/windows/ai/ai-dev-gallery/)
- [Windows AI-voorbeelden](https://learn.microsoft.com/windows/ai/samples/)
- [Hulpprogramma's voor modelconversie](https://code.visualstudio.com/docs/intelligentapps/modelconversion)

### Technische ondersteuning
- [Documentatie over Windows ML](https://learn.microsoft.com/windows/ai/new-windows-ml/overview)
- [Documentatie over ONNX Runtime](https://onnxruntime.ai/docs/)
- [Documentatie over Windows App SDK](https://docs.microsoft.com/windows/apps/windows-app-sdk/)
- [Problemen melden - Windows App SDK Samples](https://github.com/microsoft/WindowsAppSDK-Samples/issues)

### Community en ondersteuning
- [Windows Developer Community](https://developer.microsoft.com/en-us/windows/)
- [Windows AI Foundry-blog](https://blogs.windows.com/windowsdeveloper/)
- [AI-training van Microsoft Learn](https://learn.microsoft.com/training/browse/?products=windows&subjects=artificial-intelligence)

---

*Deze handleiding is bedoeld om mee te evolueren met het snel voortschrijdende Windows AI-ecosysteem. Regelmatige updates zorgen ervoor dat de inhoud aansluit op de nieuwste platformmogelijkheden en aanbevolen ontwikkelmethoden.*

[08. Praktisch aan de slag met Microsoft Foundry Local - complete toolkit voor ontwikkelaars](../Module08/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->