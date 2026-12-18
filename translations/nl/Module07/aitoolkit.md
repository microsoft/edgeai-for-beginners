# AI Toolkit voor Visual Studio Code - Handleiding voor Edge AI-ontwikkeling

## Inleiding

Welkom bij deze uitgebreide handleiding voor het gebruik van AI Toolkit voor Visual Studio Code bij Edge AI-ontwikkeling. Nu kunstmatige intelligentie zich verplaatst van gecentraliseerde cloudcomputing naar gedistribueerde edge-apparaten, hebben ontwikkelaars krachtige, geïntegreerde tools nodig die de unieke uitdagingen van edge-implementatie aankunnen — van beperkte resources tot vereisten voor offlinegebruik.

AI Toolkit voor Visual Studio Code overbrugt deze kloof met een complete ontwikkelomgeving die speciaal is ontworpen voor het bouwen, testen en optimaliseren van AI-toepassingen die efficiënt werken op edge-apparaten. Of u nu ontwikkelt voor IoT-sensoren, mobiele apparaten, ingebedde systemen of edge-servers, deze toolkit stroomlijnt uw volledige ontwikkelworkflow binnen de vertrouwde VS Code-omgeving.

Deze handleiding behandelt de essentiële concepten, tools en aanbevolen werkwijzen voor het inzetten van AI Toolkit in uw Edge AI-projecten, van de eerste modelkeuze tot de implementatie in productie.

## Overzicht

AI Toolkit voor Visual Studio Code is een krachtige extensie die de ontwikkeling van agents en AI-toepassingen stroomlijnt. De toolkit biedt uitgebreide mogelijkheden om AI-modellen van providers zoals Microsoft Foundry Models, Anthropic, OpenAI en Google te verkennen, evalueren en implementeren, en ondersteunt daarnaast lokale modeluitvoering met ONNX en Ollama.

Wat AI Toolkit onderscheidt, is de uitgebreide aanpak van de volledige AI-ontwikkelingscyclus. In tegenstelling tot traditionele AI-ontwikkeltools die zich op afzonderlijke aspecten richten, biedt AI Toolkit een geïntegreerde omgeving voor modelontdekking, experimenten, agentontwikkeling, evaluatie en implementatie — alles binnen de vertrouwde VS Code-omgeving.

Het platform is speciaal ontworpen voor snelle prototyping en implementatie in productie, met functies zoals promptgeneratie, snelle starters, naadloze MCP (Model Context Protocol) -toolintegraties en uitgebreide evaluatiemogelijkheden. Voor Edge AI-ontwikkeling betekent dit dat u efficiënt AI-toepassingen voor edge-implementatiescenario's kunt ontwikkelen, testen en optimaliseren, terwijl u de volledige ontwikkelworkflow in VS Code behoudt.

## Leerdoelen

Na afloop van deze handleiding kunt u:

### Kerncompetenties
- **AI Toolkit voor Visual Studio Code installeren en configureren** voor Edge AI-ontwikkelworkflows
- **Navigeren door en werken met** de AI Toolkit-interface, waaronder Model Catalog, Playground en Agent Builder
- **AI-modellen selecteren en evalueren** die geschikt zijn voor edge-implementatie, op basis van prestaties en resourcebeperkingen
- **Modellen converteren en optimaliseren** met de ONNX-indeling en kwantiseringstechnieken voor edge-apparaten

### Vaardigheden voor Edge AI-ontwikkeling
- **Edge AI-toepassingen ontwerpen en implementeren** met de geïntegreerde ontwikkelomgeving
- **Modellen testen** in edge-achtige omstandigheden met lokale inferentie en resourcemonitoring
- **AI-agents maken en aanpassen** die zijn geoptimaliseerd voor edge-implementatiescenario's
- **Modelprestaties evalueren** met meetwaarden die relevant zijn voor edgecomputing (latentie, geheugengebruik, nauwkeurigheid)

### Optimalisatie en implementatie
- **Kwantisering en pruning toepassen** om de modelgrootte te verkleinen en tegelijkertijd acceptabele prestaties te behouden
- **Modellen optimaliseren** voor specifieke edge-hardwareplatforms, waaronder CPU-, GPU- en NPU-versnelling
- **Aanbevolen werkwijzen implementeren** voor Edge AI-ontwikkeling, waaronder resourcebeheer en terugvalstrategieën
- **Modellen en toepassingen voorbereiden** voor implementatie in productie op edge-apparaten

### Geavanceerde Edge AI-concepten
- **Integreren met Edge AI-frameworks** waaronder ONNX Runtime, Windows ML en TensorFlow Lite
- **Architecturen met meerdere modellen implementeren** en scenario's voor gefedereerd leren in edge-omgevingen
- **Veelvoorkomende Edge AI-problemen oplossen** waaronder geheugenbeperkingen, inferentiesnelheid en hardwarecompatibiliteit
- **Bewakings- en logboekstrategieën ontwerpen** voor Edge AI-toepassingen in productie

### Praktische toepassing
- **End-to-end Edge AI-oplossingen bouwen** van modelkeuze tot implementatie
- **Vaardigheid aantonen** in edge-specifieke ontwikkelworkflows en optimalisatietechnieken
- **De geleerde concepten toepassen** op praktijkvoorbeelden van Edge AI, waaronder IoT-, mobiele en ingebedde toepassingen
- **Edge AI-implementatiestrategieën evalueren en vergelijken** en de bijbehorende afwegingen

## Belangrijkste functies voor Edge AI-ontwikkeling

### 1. Modelcatalogus en ontdekking
- **Ondersteuning voor meerdere providers**: Blader door AI-modellen van Microsoft Foundry Models, Anthropic, OpenAI, Google en andere providers en krijg er toegang toe
- **Integratie van lokale modellen**: Eenvoudig ONNX- en Ollama-modellen ontdekken voor edge-implementatie
- **Microsoft Foundry Models**: Verbinding maken met geïmplementeerde modellen via een Foundry-projecteindpunt en API-sleutel of Microsoft Entra-verificatie
- **Modellen vergelijken**: Vergelijk modellen naast elkaar om de optimale balans te vinden voor de beperkingen van edge-apparaten

### 2. Interactieve Playground
- **Interactieve testomgeving**: Snel experimenteren met modelmogelijkheden in een gecontroleerde omgeving
- **Ondersteuning voor meerdere modaliteiten**: Testen met afbeeldingen, tekst en andere invoer die gebruikelijk is in edgescenario's
- **Realtime experimenteren**: Directe feedback over modelreacties en prestaties
- **Parameteroptimalisatie**: Modelparameters afstemmen op de vereisten voor edge-implementatie

### 3. Prompt- en (agent-) builder
- **Genereren in natuurlijke taal**: Startprompts genereren op basis van beschrijvingen in natuurlijke taal
- **Iteratieve verfijning**: Prompts verbeteren op basis van modelreacties en prestaties
- **Taakdecompositie**: Complexe taken opsplitsen met promptketens en gestructureerde uitvoer
- **Ondersteuning voor variabelen**: Variabelen in prompts gebruiken voor dynamisch agentgedrag
- **Productieklare code genereren**: Productieklare code genereren voor snelle app-ontwikkeling

### 4. Bulkruns en evaluatie
- **Testen met meerdere modellen**: Meerdere prompts gelijktijdig uitvoeren op geselecteerde modellen
- **Efficiënt testen op schaal**: Verschillende invoerwaarden en configuraties efficiënt testen
- **Aangepaste testgevallen**: Agents uitvoeren met testgevallen om de functionaliteit te valideren
- **Prestaties vergelijken**: Resultaten van verschillende modellen en configuraties vergelijken

### 5. Modelevaluatie met datasets
- **Standaardmeetwaarden**: AI-modellen testen met ingebouwde evaluatoren (F1-score, relevantie, overeenkomst, samenhang)
- **Aangepaste evaluatoren**: Uw eigen evaluatiemeetwaarden maken voor specifieke toepassingen
- **Datasetintegratie**: Modellen testen met uitgebreide datasets
- **Prestatiemeting**: Modelprestaties kwantificeren voor beslissingen over edge-implementatie

### 6. Mogelijkheden voor fine-tuning
- **Modelaanpassing**: Modellen aanpassen voor specifieke toepassingen en domeinen
- **Gespecialiseerde aanpassing**: Modellen aanpassen aan gespecialiseerde domeinen en vereisten
- **Edge-optimalisatie**: Modellen specifiek afstemmen op de beperkingen van edge-implementatie
- **Domeinspecifieke training**: Modellen maken die zijn afgestemd op specifieke Edge AI-toepassingen

### 7. MCP-toolintegratie
- **Verbinding met externe tools**: Agents verbinden met externe tools via Model Context Protocol-servers
- **Acties in de praktijk**: Agents in staat stellen databases te doorzoeken, API's te gebruiken of aangepaste logica uit te voeren
- **Bestaande MCP-servers**: Tools gebruiken via (stdio) of HTTP- (door de server verzonden gebeurtenissen-) protocollen
- **Aangepaste MCP-ontwikkeling**: Nieuwe MCP-servers bouwen en genereren, en deze testen in Agent Builder

### 8. Agentontwikkeling en testen
- **Ondersteuning voor functieaanroepen**: Agents in staat stellen dynamisch externe functies aan te roepen
- **Integraties in realtime testen**: Integraties testen met realtime-uitvoeringen en toolgebruik
- **Agentversiebeheer**: Versiebeheer voor agents, met mogelijkheden om evaluatieresultaten te vergelijken
- **Foutopsporing en tracering**: Mogelijkheden voor lokale tracering en foutopsporing bij agentontwikkeling

## Workflow voor Edge AI-ontwikkeling

### Fase 1: Modellen ontdekken en selecteren
1. **Modelcatalogus verkennen**: De modelcatalogus gebruiken om modellen te vinden die geschikt zijn voor edge-implementatie
2. **Prestaties vergelijken**: Modellen evalueren op basis van grootte, nauwkeurigheid en inferentiesnelheid
3. **Lokaal testen**: Ollama- of ONNX-modellen gebruiken om lokaal te testen voordat u ze op edge implementeert
4. **Resourcevereisten beoordelen**: Geheugen- en rekenbehoeften voor doel-edge-apparaten bepalen

### Fase 2: Modeloptimalisatie
1. **Converteren naar ONNX**: Geselecteerde modellen converteren naar ONNX-indeling voor edge-compatibiliteit
2. **Kwantisering toepassen**: De modelgrootte verkleinen met INT8- of INT4-kwantisering
3. **Optimalisatie voor hardware**: Optimaliseren voor doel-edge-hardware (ARM, x86, gespecialiseerde versnellers)
4. **Prestatievalidatie**: Valideren dat geoptimaliseerde modellen een acceptabele nauwkeurigheid behouden

### Fase 3: Toepassingsontwikkeling
1. **Agentontwerp**: Agent Builder gebruiken om voor edge geoptimaliseerde AI-agents te maken
2. **Promptengineering**: Prompts ontwikkelen die goed werken met kleinere edgemodellen
3. **Integratietests**: Agents testen in gesimuleerde edge-omstandigheden
4. **Codegeneratie**: Productiecode genereren die is geoptimaliseerd voor edge-implementatie

### Fase 4: Evaluatie en testen
1. **Batchevaluatie**: Meerdere configuraties testen om de optimale edge-instellingen te vinden
2. **Prestatieprofilering**: Inferentiesnelheid, geheugengebruik en nauwkeurigheid analyseren
3. **Edgesimulatie**: Testen in omstandigheden die lijken op de beoogde edge-implementatieomgeving
4. **Stresstests**: Prestaties beoordelen onder verschillende belastingsomstandigheden

### Fase 5: Voorbereiding op implementatie
1. **Laatste optimalisatie**: Laatste optimalisaties toepassen op basis van de testresultaten
2. **Implementatieverpakking**: Modellen en code verpakken voor edge-implementatie
3. **Documentatie**: Implementatievereisten en configuratie documenteren
4. **Bewaking instellen**: Bewaking en logboekregistratie voorbereiden voor edge-implementatie

## Doelgroep voor Edge AI-ontwikkeling

### Edge AI-ontwikkelaars
- Applicatieontwikkelaars die AI-aangedreven edge-apparaten en IoT-oplossingen bouwen
- Ontwikkelaars van ingebedde systemen die AI-mogelijkheden integreren in apparaten met beperkte resources
- Mobiele ontwikkelaars die AI-toepassingen voor smartphones en tablets maken die op het apparaat zelf werken

### Edge AI-engineers
- AI-engineers die modellen optimaliseren voor edge-implementatie en inferentiepijplijnen beheren
- DevOps-engineers die AI-modellen implementeren en beheren in gedistribueerde edge-infrastructuur
- Prestatie-engineers die AI-workloads optimaliseren voor de beperkingen van edge-hardware

### Onderzoekers en docenten
- AI-onderzoekers die efficiënte modellen en algoritmen voor edgecomputing ontwikkelen
- Docenten die Edge AI-concepten onderwijzen en optimalisatietechnieken demonstreren
- Studenten die leren over de uitdagingen en oplossingen bij Edge AI-implementatie

## Toepassingen van Edge AI

### Slimme IoT-apparaten
- **Realtime beeldherkenning**: Visiemodellen implementeren op IoT-camera's en sensoren
- **Spraakverwerking**: Spraakherkenning en natuurlijke taalverwerking implementeren op slimme luidsprekers
- **Voorspellend onderhoud**: Modellen voor anomaliedetectie uitvoeren op industriële edge-apparaten
- **Omgevingsbewaking**: Modellen voor sensorgegevensanalyse implementeren voor toepassingen op milieugebied

### Mobiele en ingebedde toepassingen
- **Vertalen op het apparaat**: Vertaalmodellen implementeren die offline werken
- **Augmented reality**: Realtime objectherkenning en -tracking implementeren voor AR-toepassingen
- **Gezondheidsbewaking**: Gezondheidsanalysem modellen uitvoeren op draagbare apparaten en medische apparatuur
- **Autonome systemen**: Besluitvormingsmodellen implementeren voor drones, robots en voertuigen

### Edgecomputinginfrastructuur
- **Edge-datacenters**: AI-modellen implementeren in edge-datacenters voor toepassingen met lage latentie
- **CDN-integratie**: AI-verwerkingsmogelijkheden integreren in netwerken voor contentlevering
- **5G-edge**: 5G-edgecomputing benutten voor AI-aangedreven toepassingen
- **Fogcomputing**: AI-verwerking implementeren in fogcomputingomgevingen

## Installatie en configuratie

### De extensie installeren
Installeer de AI Toolkit-extensie rechtstreeks vanuit de Visual Studio Code Marketplace:

**Extensie-ID**: `ms-windows-ai-studio.windows-ai-studio`

**Installatiemethoden**:
1. **VS Code Marketplace**: Zoek naar "AI Toolkit" in de weergave Extensies
2. **Opdrachtregel**: `code --install-extension ms-windows-ai-studio.windows-ai-studio`
3. **Rechtstreeks installeren**: Downloaden via de [VS Code Marketplace](https://marketplace.visualstudio.com/items?itemName=ms-windows-ai-studio.windows-ai-studio)

### Vereisten voor Edge AI-ontwikkeling
- **Visual Studio Code**: De nieuwste versie wordt aanbevolen
- **Python-omgeving**: Python 3.8+ met de vereiste AI-bibliotheken
- **ONNX Runtime** (Optioneel): Voor inferentie met ONNX-modellen
- **Ollama** (Optioneel): Voor het lokaal aanbieden van modellen
- **Hardwareversnellingstools**: CUDA, OpenVINO of platformspecifieke versnellers

### Eerste configuratie
1. **Extensie activeren**: Open VS Code en controleer of AI Toolkit in de activiteitenbalk verschijnt
2. **Modelproviders instellen**: Toegang configureren tot Microsoft Foundry Models, OpenAI, Anthropic of andere modelproviders
3. **Lokale omgeving**: Een Python-omgeving instellen en de vereiste pakketten installeren
4. **Hardwareversnelling**: GPU-/en NPU-versnelling configureren, indien beschikbaar
5. **MCP-integratie**: Indien nodig Model Context Protocol-servers instellen

### Checklist voor de eerste configuratie
- [ ] AI Toolkit-extensie geïnstalleerd en geactiveerd
- [ ] Modelcatalogus toegankelijk en modellen vindbaar
- [ ] Playground werkt voor het testen van modellen
- [ ] Agent Builder toegankelijk voor promptontwikkeling
- [ ] Lokale ontwikkelomgeving geconfigureerd
- [ ] Hardwareversnelling (indien beschikbaar) correct geconfigureerd

## Aan de slag met AI Toolkit

### Snelstartgids

Microsoft Foundry Models is voor deze handleiding de aanbevolen route voor cloudmodellen. GitHub Models is op 30 juli 2026 buiten gebruik gesteld; de Playground, catalogus en inferentie-API zijn daarom niet langer beschikbaar. Gebruik in plaats daarvan het Foundry-projecteindpunt en een API-sleutel of Microsoft Entra-verificatie.

1. **Installatie**: Volg de [installatiehandleiding](https://code.visualstudio.com/docs/intelligentapps/overview#_install-and-setup) om AI Toolkit voor uw apparaat in te stellen
2. **Modellen ontdekken**: Selecteer in de structuuroverzichtweergave van de extensie **CATALOG > Models** om de beschikbare modellen te verkennen
3. **Verbinding maken met Foundry**: Selecteer in de Chat-weergave **Manage Language Models**, kies **Add Models** > **Azure**, en voer het Foundry-projecteindpunt en de API-sleutel in zoals beschreven in de migratiehandleiding.
4. **Testen in Playground**: Selecteer op een modelkaart **Try in Playground** om te experimenteren met de modelmogelijkheden

Het Foundry-projecteindpunt en het OpenAI-compatibele resource-eindpunt zijn verschillende URL's. Een projecteindpunt heeft de vorm `https://<resource>.services.ai.azure.com/api/projects/<project>` en wordt gebruikt met de Foundry-project-SDK. De OpenAI-SDK maakt daarentegen verbinding met `https://<resource>.openai.azure.com/openai/v1/`.

De Foundry-project-SDK kan bijvoorbeeld Microsoft Entra-verificatie gebruiken:

```python
import os
from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential

project = AIProjectClient(
    endpoint=os.environ["PROJECT_ENDPOINT"],
    credential=DefaultAzureCredential(),
)
openai = project.get_openai_client()
```

Stel voor toepassingen die de OpenAI SDK rechtstreeks gebruiken `model` in op de implementatienaam. Stel `AZURE_INFERENCE_CREDENTIAL` in op de Foundry API-sleutel, of gebruik in plaats daarvan een Microsoft Entra-tokenprovider.

**Beleid voor implementatiebeoordeling:** Deze beoordeling vereist vanaf 12 december 2026 een resterende looptijd van ten minste acht maanden. Implementeer alleen een exact GA-model van Microsoft Foundry/versie/aanbod/regio als officieel lifecycle-bewijs aantoont dat het model niet vóór 12 augustus 2027 wordt afgeschaft. Raadpleeg het actuele [schema voor uitfasering van Microsoft Foundry-modellen](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) en [regionale beschikbaarheid](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability). Een afschaffingsdatum na de uiterste datum bewijst niet dat de uitfasering later plaatsvindt. Als de bronnen niet aantonen dat aan de vereiste looptijd wordt voldaan, laat de implementatie dan als tijdelijke aanduiding staan en claim geen naleving.

```python
import os
from openai import OpenAI

client = OpenAI(
    base_url="https://<resource>.openai.azure.com/openai/v1/",
    api_key=os.environ["AZURE_INFERENCE_CREDENTIAL"],
)

response = client.chat.completions.create(
    model="<deployment-name>",
    messages=[{"role": "user", "content": "Hello!"}],
)
print(response.choices[0].message.content)
```

Zo behoud je de vertrouwde OpenAI SDK-werkwijze: het resource-eindpunt identificeert de Foundry-resource, de omgevingsvariabele levert de sleutel en `model` geeft de implementatie een naam. Zie voor migratiedetails [Migreren van GitHub Models naar Microsoft Foundry Models](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/quickstart-github-models), [Aan de slag met de Microsoft Foundry SDK](https://learn.microsoft.com/en-us/azure/foundry/quickstarts/get-started-code)en [Migreren naar de OpenAI SDK](https://learn.microsoft.com/en-us/azure/foundry/how-to/model-inference-to-openai-migration).

### Stapsgewijze ontwikkeling van Edge AI

#### Stap 1: modellen verkennen en selecteren
1. Open de AI Toolkit-weergave in de activiteitenbalk van VS Code
2. Blader door de modelcatalogus naar modellen die geschikt zijn voor implementatie aan de edge
3. Filter op provider (Microsoft Foundry Models, ONNX, Ollama) op basis van je edgevereisten
4. Gebruik **Uitproberen in Playground** om modelmogelijkheden direct te testen

#### Stap 2: agentontwikkeling
1. Gebruik de **Prompt (Agent) Builder** om voor de edge geoptimaliseerde AI-agents te maken
2. Genereer startprompts met beschrijvingen in natuurlijke taal
3. Herhaal en verfijn prompts op basis van modelreacties
4. Integreer MCP-hulpmiddelen voor uitgebreidere agentmogelijkheden

#### Stap 3: testen en evalueren
1. Gebruik **Bulk Run** om meerdere prompts te testen met geselecteerde modellen
2. Voer agents uit met testgevallen om de functionaliteit te valideren
3. Evalueer nauwkeurigheid en prestaties met ingebouwde of aangepaste meetwaarden
4. Vergelijk verschillende modellen en configuraties

#### Stap 4: afstemmen en optimaliseren
1. Pas modellen aan voor specifieke edgegebruiksscenario's
2. Pas domeinspecifieke fijnafstemming toe
3. Optimaliseer voor beperkingen van edge-implementaties
4. Versiebeheer en vergelijk verschillende agentconfiguraties

#### Stap 5: implementatie voorbereiden
1. Genereer productieklare code met Agent Builder
2. Stel MCP-serververbindingen in voor productiegebruik
3. Bereid implementatiepakketten voor edgeapparaten voor
4. Configureer bewakings- en evaluatiemeetwaarden

## Voorbeelden voor AI Toolkit 

Probeer onze voorbeelden
De [AI Toolkit-voorbeelden](https://github.com/Azure-Samples/AI_Toolkit_Samples) zijn bedoeld om ontwikkelaars en onderzoekers te helpen AI-oplossingen effectief te verkennen en te implementeren. 

Onze voorbeelden omvatten:

Voorbeeldcode: kant-en-klare voorbeelden die AI-functionaliteit demonstreren, zoals het trainen en implementeren van modellen of de integratie ervan in toepassingen.
Documentatie: handleidingen en zelfstudies waarmee gebruikers de functies van AI Toolkit begrijpen en leren hoe ze deze kunnen gebruiken.
Vereisten

- Visual Studio Code
- AI Toolkit voor Visual Studio Code
- Eindpunt van het Microsoft Foundry-project
- Foundry API-sleutel of Microsoft Entra-verificatie
- Foundry Local

## Aanbevolen werkwijzen voor de ontwikkeling van Edge AI

### Modelselectie
- **Groottebeperkingen**: Kies modellen die binnen de geheugenbeperkingen van doelapparaten passen
- **Inferentiesnelheid**: Geef voorrang aan modellen met een snelle inferentiesnelheid voor realtime toepassingen
- **Afwegingen rond nauwkeurigheid**: Breng de nauwkeurigheid van het model in evenwicht met de beperkingen van de beschikbare resources
- **Formaatcompatibiliteit**: Geef de voorkeur aan ONNX- of hardwaregeoptimaliseerde indelingen voor edge-implementaties

### Optimalisatietechnieken
- **Kwantisering**: Gebruik INT8- of INT4-kwantisering om de modelgrootte te verkleinen en de snelheid te verhogen
- **Pruning**: Verwijder onnodige modelparameters om de rekenvereisten te verlagen
- **Kennisdistillatie**: Maak kleinere modellen die de prestaties van grotere modellen behouden
- **Hardwareversnelling**: Benut NPU's, GPU's of gespecialiseerde versnellers wanneer deze beschikbaar zijn

### Ontwikkelworkflow
- **Iteratief testen**: Test tijdens de ontwikkeling regelmatig in omstandigheden die vergelijkbaar zijn met die aan de edge
- **Prestatiebewaking**: Bewaak voortdurend het resourcegebruik en de inferentiesnelheid
- **Versiebeheer**: Houd modelversies en optimalisatie-instellingen bij
- **Documentatie**: Documenteer alle optimalisatiebeslissingen en afwegingen rond prestaties

### Overwegingen bij implementatie
- **Resourcebewaking**: Bewaak in productie het geheugengebruik, CPU-gebruik en energieverbruik
- **Terugvalstrategieën**: Implementeer terugvalmechanismen voor modelstoringen
- **Updatemechanismen**: Plan modelupdates en versiebeheer
- **Beveiliging**: Implementeer passende beveiligingsmaatregelen voor Edge AI-toepassingen

## Integratie met Edge AI-frameworks

### ONNX Runtime
- **Platformoverschrijdende implementatie**: Implementeer ONNX-modellen op verschillende edgeplatforms
- **Hardwareoptimalisatie**: Benut de hardwarespecifieke optimalisaties van ONNX Runtime
- **Mobiele ondersteuning**: Gebruik ONNX Runtime Mobile voor toepassingen op smartphones en tablets
- **IoT-integratie**: Implementeer op IoT-apparaten met de lichtgewicht distributies van ONNX Runtime

### Windows ML
- **Windows-apparaten**: Optimaliseer voor Windows-gebaseerde edgeapparaten en pc's
- **NPU-versnelling**: Benut neurale verwerkingseenheden op Windows-apparaten
- **DirectML**: Gebruik DirectML voor GPU-versnelling op Windows-platforms
- **UWP-integratie**: Integreer met Universal Windows Platform-toepassingen

### TensorFlow Lite
- **Optimalisatie voor mobiele apparaten**: Implementeer TensorFlow Lite-modellen op mobiele en ingebedde apparaten
- **Hardwaredelegates**: Gebruik gespecialiseerde hardwaredelegates voor versnelling
- **Microcontrollers**: Implementeer op microcontrollers met TensorFlow Lite Micro
- **Platformoverschrijdende ondersteuning**: Implementeer op Android, iOS en ingebedde Linux-systemen

### Azure IoT Edge
- **Hybride cloud-edge**: Combineer training in de cloud met inferentie aan de edge
- **Module-implementatie**: Implementeer AI-modellen als IoT Edge-modules
- **Apparaatbeheer**: Beheer edgeapparaten en modelupdates op afstand
- **Telemetrie**: Verzamel prestatiegegevens en modelmeetwaarden van edge-implementaties

## Geavanceerde Edge AI-scenario's

### Implementatie van meerdere modellen
- **Modelensembles**: Implementeer meerdere modellen voor een hogere nauwkeurigheid of redundantie
- **A/B-testen**: Test verschillende modellen tegelijkertijd op edgeapparaten
- **Dynamische selectie**: Kies modellen op basis van de actuele apparaatcondities
- **Delen van resources**: Optimaliseer het resourcegebruik van meerdere geïmplementeerde modellen

### Gefedereerd leren
- **Gedistribueerde training**: Train modellen op meerdere edgeapparaten
- **Privacybehoud**: Houd trainingsgegevens lokaal en deel tegelijkertijd modelverbeteringen
- **Gezamenlijk leren**: Stel apparaten in staat te leren van gezamenlijke ervaringen
- **Coördinatie tussen edge en cloud**: Coördineer het leren tussen edgeapparaten en de cloudinfrastructuur

### Realtimeverwerking
- **Streamverwerking**: Verwerk continue gegevensstromen op edgeapparaten
- **Inferentie met lage latentie**: Optimaliseer voor een minimale inferentielatentie
- **Batchverwerking**: Verwerk batches met gegevens efficiënt op edgeapparaten
- **Adaptieve verwerking**: Pas de verwerking aan de actuele mogelijkheden van het apparaat aan

## Probleemoplossing bij de ontwikkeling van Edge AI

### Veelvoorkomende problemen
- **Geheugenbeperkingen**: Model is te groot voor het geheugen van het doelapparaat
- **Inferentiesnelheid**: Modelinferentie is te traag voor realtimevereisten
- **Afname van nauwkeurigheid**: Optimalisatie verlaagt de nauwkeurigheid van het model onaanvaardbaar
- **Hardwarecompatibiliteit**: Model is niet compatibel met de doelhardware

### Foutopsporingsstrategieën
- **Prestatieprofilering**: Gebruik de traceerfuncties van AI Toolkit om knelpunten te identificeren
- **Resourcebewaking**: Bewaak tijdens de ontwikkeling het geheugen- en CPU-gebruik
- **Incrementeel testen**: Test optimalisaties stapsgewijs om problemen te isoleren
- **Hardwaresimulatie**: Gebruik ontwikkelhulpmiddelen om doelhardware te simuleren

### Optimalisatieoplossingen
- **Verdere kwantisering**: Pas agressievere kwantiseringstechnieken toe
- **Modelarchitectuur**: Overweeg verschillende modelarchitecturen die voor edge zijn geoptimaliseerd
- **Optimalisatie van voorverwerking**: Optimaliseer de voorverwerking van gegevens voor edgebeperkingen
- **Inferentieoptimalisatie**: Gebruik hardwarespecifieke inferentieoptimalisaties

## Resources en vervolgstappen

### Officiële documentatie
- [AI Toolkit-documentatie voor ontwikkelaars](https://aka.ms/AIToolkit/doc)
- [Installatie- en configuratiehandleiding](https://code.visualstudio.com/docs/intelligentapps/overview#_install-and-setup)
- [Documentatie voor intelligente apps in VS Code](https://code.visualstudio.com/docs/intelligentapps)
- [Migreren van GitHub Models naar Microsoft Foundry Models](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/quickstart-github-models)
- [Eindpunten van Microsoft Foundry Models](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/endpoints)
- [Schema voor uitfasering van Microsoft Foundry-modellen](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule)
- [Migreren van de Azure AI Inference SDK naar de OpenAI SDK](https://learn.microsoft.com/en-us/azure/foundry/how-to/model-inference-to-openai-migration)
- [Aan de slag met de Microsoft Foundry SDK](https://learn.microsoft.com/en-us/azure/foundry/quickstarts/get-started-code)
- [Model Context Protocol (MCP) documentatie](https://modelcontextprotocol.io/)

### Community en ondersteuning
- [AI Toolkit GitHub-opslagplaats](https://github.com/microsoft/vscode-ai-toolkit)
- [GitHub-problemen en functieverzoeken](https://aka.ms/AIToolkit/feedback)
- [Azure AI Foundry Discord-community](https://aka.ms/azureaifoundry/discord)
- [VS Code Extension Marketplace](https://marketplace.visualstudio.com/items?itemName=ms-windows-ai-studio.windows-ai-studio)

### Technische resources
- [Documentatie van ONNX Runtime](https://onnxruntime.ai/)
- [Ollama-documentatie](https://ollama.ai/)
- [Documentatie van Windows ML](https://docs.microsoft.com/en-us/windows/ai/)
- [Azure AI Foundry-documentatie](https://learn.microsoft.com/en-us/azure/ai-foundry/)

### Leertrajecten
- [Cursus over de basisprincipes van Edge AI](../Module01/README.md)
- [Handleiding voor kleine taalmodellen](../Module02/README.md)
- [Strategieën voor edge-implementatie](../Module03/README.md)
- [Ontwikkeling van Windows Edge AI](./windowdeveloper.md)

### Aanvullende resources
- **Statistieken van de opslagplaats**: Meer dan 1,8k sterren, meer dan 150 forks, meer dan 18 bijdragers
- **Licentie**: MIT-licentie
- **Beveiliging**: Het beveiligingsbeleid van Microsoft is van toepassing
- **Telemetrie**: Respecteert de telemetrie-instellingen van VS Code

## Conclusie

AI Toolkit voor Visual Studio Code is een uitgebreid platform voor moderne AI-ontwikkeling. Het biedt gestroomlijnde mogelijkheden voor agentontwikkeling die bijzonder waardevol zijn voor Edge AI-toepassingen. Dankzij de modelcatalogus met providers zoals Microsoft Foundry Models, Anthropic, OpenAI en Google, in combinatie met lokale uitvoering via ONNX en Ollama, biedt de toolkit de flexibiliteit die nodig is voor uiteenlopende edge-implementatiescenario's.

De kracht van de toolkit ligt in de geïntegreerde aanpak: van het ontdekken en uitproberen van modellen in Playground tot geavanceerde agentontwikkeling met Prompt Builder, uitgebreide evaluatiemogelijkheden en naadloze integratie van MCP-hulpmiddelen. Voor Edge AI-ontwikkelaars betekent dit dat ze AI-agents snel kunnen prototypen en testen voordat ze deze aan de edge implementeren, en ze snel kunnen aanpassen en optimaliseren voor omgevingen met beperkte resources.

De belangrijkste voordelen voor de ontwikkeling van Edge AI zijn:
- **Snel experimenteren**: Test modellen en agents snel voordat je overgaat tot implementatie aan de edge
- **Flexibiliteit met meerdere providers**: Gebruik modellen uit verschillende bronnen om optimale edge-oplossingen te vinden
- **Lokale ontwikkeling**: Test met ONNX en Ollama voor offline ontwikkeling waarbij de privacy behouden blijft
- **Klaar voor productie**: Genereer productieklare code en integreer externe hulpmiddelen via MCP
- **Uitgebreide evaluatie**: Gebruik ingebouwde en aangepaste meetwaarden om de prestaties van Edge AI te valideren

Nu AI steeds vaker wordt ingezet in scenario's voor edge-implementatie, biedt AI Toolkit voor VS Code de ontwikkelomgeving en workflow die nodig zijn om intelligente toepassingen te bouwen, testen en optimaliseren voor omgevingen met beperkte resources. Of je nu IoT-oplossingen, mobiele AI-toepassingen of ingebedde intelligente systemen ontwikkelt, de uitgebreide functies en geïntegreerde workflow van de toolkit ondersteunen de volledige ontwikkelingscyclus van Edge AI.

Dankzij de voortdurende ontwikkeling en een actieve community (meer dan 1,8k GitHub-sterren)blijft AI Toolkit toonaangevend op het gebied van AI-ontwikkelhulpmiddelen en evolueert het voortdurend om te voldoen aan de behoeften van moderne AI-ontwikkelaars die oplossingen voor edge-implementatie bouwen.

[Volgende: Foundry Local](./foundrylocal.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->