# AI Toolkit för Visual Studio Code – guide till Edge AI-utveckling

## Introduktion

Välkommen till den omfattande guiden för användning av AI Toolkit för Visual Studio Code vid Edge AI-utveckling. När artificiell intelligens flyttas från centraliserad molnberäkning till distribuerade kantenheter behöver utvecklare kraftfulla, integrerade verktyg som kan hantera de unika utmaningarna med edge-distribution – från begränsade resurser till krav på offline-drift.

AI Toolkit för Visual Studio Code överbryggar det här gapet genom att erbjuda en komplett utvecklingsmiljö som är särskilt utformad för att skapa, testa och optimera AI-program som körs effektivt på kantenheter. Oavsett om du utvecklar för IoT-sensorer, mobila enheter, inbäddade system eller edge-servrar effektiviserar verktygslådan hela utvecklingsarbetsflödet i den välbekanta VS Code-miljön.

Den här guiden går igenom de grundläggande begreppen, verktygen och rekommenderade arbetssätten för att använda AI Toolkit i dina Edge AI-projekt, från det första modellvalet till produktionsdistribution.

## Översikt

AI Toolkit för Visual Studio Code är ett kraftfullt tillägg som effektiviserar agentutveckling och skapande av AI-program. Verktygslådan erbjuder omfattande funktioner för att utforska, utvärdera och distribuera AI-modeller från leverantörer som Microsoft Foundry Models, Anthropic, OpenAI och Google, samtidigt som den stöder lokal körning av modeller med ONNX och Ollama.

Det som utmärker AI Toolkit är dess heltäckande angreppssätt för hela AI-utvecklingslivscykeln. Till skillnad från traditionella AI-utvecklingsverktyg som fokuserar på enskilda aspekter erbjuder AI Toolkit en integrerad miljö som omfattar modellsökning, experimentering, agentutveckling, utvärdering och distribution – allt i den välbekanta VS Code-miljön.

Plattformen är särskilt utformad för snabb prototypframtagning och produktionsdistribution, med funktioner som promptgenerering, snabbstarter, smidiga MCP- (Model Context Protocol) verktygsintegreringar och omfattande utvärderingsfunktioner. För Edge AI-utveckling innebär det att du effektivt kan utveckla, testa och optimera AI-program för distributionsscenarier vid nätverkskanten, samtidigt som hela utvecklingsarbetsflödet finns kvar i VS Code.

## Lärandemål

När du har slutfört den här guiden kan du:

### Grundläggande kompetenser
- **Installera och konfigurera** AI Toolkit för Visual Studio Code för Edge AI-utvecklingsarbetsflöden
- **Navigera i och använda** AI Toolkit-gränssnittet, inklusive Model Catalog, Playground och Agent Builder
- **Välja och utvärdera** AI-modeller som lämpar sig för edge-distribution utifrån prestanda och resursbegränsningar
- **Konvertera och optimera** modeller med ONNX-format och kvantiseringstekniker för kantenheter

### Kompetenser inom Edge AI-utveckling
- **Utforma och implementera** Edge AI-program med den integrerade utvecklingsmiljön
- **Utföra modelltester** under förhållanden som liknar edge-miljöer med lokal inferens och resursövervakning
- **Skapa och anpassa** AI-agenter som är optimerade för distributionsscenarier vid nätverkskanten
- **Utvärdera modellprestanda** med mått som är relevanta för edge computing (latens, minnesanvändning, träffsäkerhet)

### Optimering och distribution
- **Tillämpa kvantisering och beskärning** för att minska modellstorleken med bibehållen godtagbar prestanda
- **Optimera modeller** för specifika edge-maskinvaruplattformar, inklusive CPU-, GPU- och NPU-acceleration
- **Tillämpa rekommenderade arbetssätt** för Edge AI-utveckling, inklusive resurshantering och reservstrategier
- **Förbereda modeller och program** för produktionsdistribution på kantenheter

### Avancerade Edge AI-begrepp
- **Integrera med Edge AI-ramverk** inklusive ONNX Runtime, Windows ML och TensorFlow Lite
- **Implementera arkitekturer med flera modeller** och scenarier för federerad inlärning i edge-miljöer
- **Felsöka vanliga Edge AI-problem** inklusive minnesbegränsningar, inferenshastighet och maskinvarukompatibilitet
- **Utforma övervaknings- och loggningsstrategier** för Edge AI-program i produktion

### Praktisk tillämpning
- **Skapa heltäckande Edge AI-lösningar** från modellval till distribution
- **Visa färdigheter** i utvecklingsarbetsflöden och optimeringstekniker som är specifika för edge
- **Tillämpa inlärda begrepp** på verkliga Edge AI-användningsfall, däribland IoT, mobila enheter och inbäddade program
- **Utvärdera och jämföra** olika distributionsstrategier för Edge AI och deras avvägningar

## Viktiga funktioner för Edge AI-utveckling

### 1. Modellkatalog och sökning
- **Stöd för flera leverantörer**: Bläddra bland och få åtkomst till AI-modeller från Microsoft Foundry Models, Anthropic, OpenAI, Google och andra leverantörer
- **Integrering av lokala modeller**: Förenklad sökning efter ONNX- och Ollama-modeller för edge-distribution
- **Microsoft Foundry Models**: Anslut till distribuerade modeller med en Foundry-projektslutpunkt och API-nyckel eller Microsoft Entra-autentisering
- **Modelljämförelse**: Jämför modeller sida vid sida för att hitta den bästa balansen för kantenheters begränsningar

### 2. Interaktiv Playground
- **Interaktiv testmiljö**: Snabba experiment med modellfunktioner i en kontrollerad miljö
- **Stöd för flera modaliteter**: Testa med bilder, text och andra typiska indata för edge-scenarier
- **Experimentering i realtid**: Omedelbar återkoppling om modellsvar och prestanda
- **Parameteroptimering**: Finjustera modellparametrar för krav vid edge-distribution

### Prompt (Agent) Builder
- **Generering med naturligt språk**: Generera startprompter med beskrivningar på naturligt språk
- **Upprepad förfining**: Förbättra prompter utifrån modellsvar och prestanda
- **Uppgiftsuppdelning**: Dela upp komplexa uppgifter med promptkedjor och strukturerade utdata
- **Variabelstöd**: Använd variabler i prompter för dynamiskt agentbeteende
- **Generering av produktionskod**: Generera produktionsklar kod för snabb utveckling av appar

### 4. Masskörning och utvärdering
- **Testning med flera modeller**: Kör flera prompter samtidigt med utvalda modeller
- **Effektiv testning i stor skala**: Testa olika indata och konfigurationer effektivt
- **Anpassade testfall**: Kör agenter med testfall för att verifiera funktionaliteten
- **Prestandajämförelse**: Jämför resultat mellan olika modeller och konfigurationer

### 5. Modellutvärdering med datauppsättningar
- **Standardmått**: Testa AI-modeller med inbyggda utvärderare (F1-poäng, relevans, likhet, koherens)
- **Anpassade utvärderare**: Skapa egna utvärderingsmått för specifika användningsfall
- **Integrering av datauppsättningar**: Testa modeller mot omfattande datauppsättningar
- **Prestandamätning**: Kvantifiera modellprestanda som underlag för beslut om edge-distribution

### 6. Funktioner för finjustering
- **Modelanpassning**: Anpassa modeller för specifika användningsfall och domäner
- **Specialiserad anpassning**: Anpassa modeller till specialiserade domäner och krav
- **Edge-optimering**: Finjustera modeller specifikt för begränsningar vid edge-distribution
- **Domänspecifik träning**: Skapa modeller som är anpassade för specifika edge-användningsfall

### 7. MCP-verktygsintegrering
- **Anslutning till externa verktyg**: Anslut agenter till externa verktyg via Model Context Protocol-servrar
- **Verkliga åtgärder**: Gör det möjligt för agenter att fråga databaser, komma åt API:er eller köra anpassad logik
- **Befintliga MCP-servrar**: Använd verktyg via (stdio) eller HTTP (server-sent event) protokoll
- **Anpassad MCP-utveckling**: Skapa och ställ in nya MCP-servrar med testning i Agent Builder

### 8. Agentutveckling och testning
- **Stöd för funktionsanrop**: Gör det möjligt för agenter att anropa externa funktioner dynamiskt
- **Integreringstestning i realtid**: Testa integreringar med körningar i realtid och verktygsanvändning
- **Agentversionshantering**: Versionshantering för agenter med möjlighet att jämföra utvärderingsresultat
- **Felsökning och spårning**: Lokal spårning och felsökning vid agentutveckling

## Arbetsflöde för Edge AI-utveckling

### Fas 1: Sökning efter och val av modell
1. **Utforska modellkatalogen**: Använd modellkatalogen för att hitta modeller som lämpar sig för edge-distribution
2. **Jämför prestanda**: Utvärdera modeller utifrån storlek, träffsäkerhet och inferenshastighet
3. **Testa lokalt**: Använd Ollama- eller ONNX-modeller för att testa lokalt före edge-distribution
4. **Bedöm resurskraven**: Fastställ minnes- och beräkningsbehoven för målenheterna vid nätverkskanten

### Fas 2: Modelloptimering
1. **Konvertera till ONNX**: Konvertera valda modeller till ONNX-format för kompatibilitet med edge
2. **Tillämpa kvantisering**: Minska modellstorleken med INT8- eller INT4-kvantisering
3. **Maskinvaruoptimering**: Optimera för målmaskinvaran vid nätverkskanten (ARM, x86, specialiserade acceleratorer)
4. **Prestandavalidering**: Verifiera att optimerade modeller bibehåller godtagbar träffsäkerhet

### Fas 3: Programutveckling
1. **Agentutformning**: Använd Agent Builder för att skapa AI-agenter som är optimerade för edge
2. **Promptutformning**: Ta fram prompter som fungerar effektivt med mindre edge-modeller
3. **Integreringstestning**: Testa agenter under simulerade edge-förhållanden
4. **Kodgenerering**: Generera produktionskod som är optimerad för edge-distribution

### Fas 4: Utvärdering och testning
1. **Batchutvärdering**: Testa flera konfigurationer för att hitta optimala edge-inställningar
2. **Prestandaprofilerning**: Analysera inferenshastighet, minnesanvändning och träffsäkerhet
3. **Edge-simulering**: Testa under förhållanden som liknar målmiljön för edge-distribution
4. **Belastningstestning**: Utvärdera prestanda under olika belastningsförhållanden

### Fas 5: Förberedelser inför distribution
1. **Slutlig optimering**: Tillämpa slutliga optimeringar utifrån testresultaten
2. **Distributionspaketering**: Paketera modeller och kod för edge-distribution
3. **Dokumentation**: Dokumentera distributionskrav och konfiguration
4. **Konfigurering av övervakning**: Förbered övervakning och loggning för edge-distribution

## Målgrupp för Edge AI-utveckling

### Edge AI-utvecklare
- Programutvecklare som skapar AI-drivna kantenheter och IoT-lösningar
- Utvecklare av inbäddade system som integrerar AI-funktioner i resursbegränsade enheter
- Mobilutvecklare som skapar AI-program för körning på smartphones och surfplattor

### Edge AI-ingenjörer
- AI-ingenjörer som optimerar modeller för edge-distribution och hanterar inferenspipelines
- DevOps-ingenjörer som distribuerar och hanterar AI-modeller i distribuerad edge-infrastruktur
- Prestandaingenjörer som optimerar AI-arbetsbelastningar för begränsningar i edge-maskinvara

### Forskare och lärare
- AI-forskare som utvecklar effektiva modeller och algoritmer för edge computing
- Lärare som undervisar i Edge AI-koncept och demonstrerar optimeringstekniker
- Studenter som lär sig om utmaningar och lösningar vid distribution av Edge AI

## Användningsfall för Edge AI

### Smarta IoT-enheter
- **Bildigenkänning i realtid**: Distribuera datorseendemodeller på IoT-kameror och sensorer
- **Röstbearbetning**: Implementera taligenkänning och naturlig språkbehandling på smarta högtalare
- **Prediktivt underhåll**: Köra anomalidetekteringsmodeller på industriella kantenheter
- **Miljöövervakning**: Distribuera modeller för analys av sensordata i miljötillämpningar

### Mobila och inbäddade program
- **Översättning på enheten**: Implementera språköversättningsmodeller som fungerar offline
- **Förstärkt verklighet**: Distribuera objektigenkänning och -spårning i realtid för AR-program
- **Hälsoövervakning**: Köra hälsoanalysmodeller på bärbara enheter och medicinsk utrustning
- **Autonoma system**: Implementera beslutsmodeller för drönare, robotar och fordon

### Edge computing-infrastruktur
- **Edge-datacenter**: Distribuera AI-modeller i edge-datacenter för tillämpningar med låg latens
- **CDN-integrering**: Integrera AI-bearbetningsfunktioner i innehållsleveransnätverk
- **5G-edge**: Utnyttja 5G-edge computing för AI-drivna program
- **Fog computing**: Implementera AI-bearbetning i fog computing-miljöer

## Installation och konfiguration

### Installation av tillägg
Installera AI Toolkit-tillägget direkt från Visual Studio Code Marketplace:

**Tilläggs-ID**: `ms-windows-ai-studio.windows-ai-studio`

**Installationsmetoder**:
1. **VS Code Marketplace**: Sök efter ”AI Toolkit” i vyn Tillägg
2. **Kommandorad**: `code --install-extension ms-windows-ai-studio.windows-ai-studio`
3. **Direktinstallation**: Hämta från [VS Code Marketplace](https://marketplace.visualstudio.com/items?itemName=ms-windows-ai-studio.windows-ai-studio)

### Förutsättningar för Edge AI-utveckling
- **Visual Studio Code**: Vi rekommenderar den senaste versionen
- **Python-miljö**: Python 3.8+ med nödvändiga AI-bibliotek
- **ONNX Runtime** (Valfritt): För inferens med ONNX-modeller
- **Ollama** (Valfritt): För lokal modellbetjäning
- **Verktyg för maskinvaruacceleration**: CUDA, OpenVINO eller plattformsspecifika acceleratorer

### Inledande konfiguration
1. **Aktivering av tillägget**: Öppna VS Code och kontrollera att AI Toolkit visas i aktivitetsfältet
2. **Konfiguration av modellleverantörer**: Konfigurera åtkomst till Microsoft Foundry Models, OpenAI, Anthropic eller andra modellleverantörer
3. **Lokal miljö**: Konfigurera Python-miljön och installera nödvändiga paket
4. **Maskinvaruacceleration**: Konfigurera GPU-/eller NPU-acceleration om sådan finns tillgänglig
5. **MCP-integrering**: Konfigurera Model Context Protocol-servrar vid behov

### Checklista för den första konfigurationen
- [ ] AI Toolkit-tillägget är installerat och aktiverat
- [ ] Modellkatalogen är tillgänglig och modeller kan hittas
- [ ] Playground fungerar för modelltestning
- [ ] Agent Builder är tillgängligt för promptutveckling
- [ ] Den lokala utvecklingsmiljön är konfigurerad
- [ ] Maskinvaruacceleration (om tillgänglig) är korrekt konfigurerad

## Kom igång med AI Toolkit

### Snabbstartsguide

Microsoft Foundry Models är den rekommenderade molnmodellsmetoden i den här guiden. GitHub Models avvecklades den 30 juli 2026, så dess Playground, katalog och inferens-API är inte längre tillgängliga. Använd i stället Foundry-projektslutpunkten och en API-nyckel eller Microsoft Entra-autentisering.

1. **Installation**: Följ [installationsguiden](https://code.visualstudio.com/docs/intelligentapps/overview#_install-and-setup) för att konfigurera AI Toolkit för din enhet
2. **Modellsökning**: Välj i tilläggsträdvyn **KATALOG > Modeller** för att utforska tillgängliga modeller
3. **Anslut till Foundry**: Välj i chattvyn **Hantera språkmodeller**, välj **Lägg till modeller** > **Azure**, och ange Foundry-projektslutpunkten och API-nyckeln enligt beskrivningen i migreringsguiden.
4. **Testning i Playground**: Välj på valfritt modellkort **Prova i Playground** för att börja experimentera med modellfunktionerna

Foundry-projektslutpunkten och den OpenAI-kompatibla resursslutpunkten är olika URL:er. En projektslutpunkt har formatet `https://<resource>.services.ai.azure.com/api/projects/<project>` och används med Foundry-projekts-SDK:t. OpenAI SDK ansluter i stället till `https://<resource>.openai.azure.com/openai/v1/`.

Till exempel kan Foundry-projekts-SDK:t använda Microsoft Entra-autentisering:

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

För program som använder OpenAI SDK direkt anger du `model` till distributionsnamnet. Ange `AZURE_INFERENCE_CREDENTIAL` till Foundry API-nyckeln, eller använd i stället en Microsoft Entra-tokenprovider.

**Granskningspolicy för distribution:** Den här granskningen kräver minst åtta månaders återstående drifttid från och med den 12 december 2026. Distribuera endast en exakt GA-version av en Microsoft Foundry-modell/version/erbjudande/region när officiella livscykeluppgifter visar att den inte kommer att fasas ut före den 12 augusti 2027. Kontrollera den aktuella [tidsplanen för avveckling av Microsoft Foundry-modeller](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) och [regionala tillgängligheten](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability). Ett avvecklingsdatum efter slutdatumet fastställer inte ett senare utfasningsdatum. Om källorna inte styrker den nödvändiga återstående drifttiden lämnar du distributionen som en platshållare och hävdar inte att kraven är uppfyllda.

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

Det här bevarar det välbekanta arbetsflödet med OpenAI SDK: resursens slutpunkt identifierar Foundry-resursen, miljövariabeln tillhandahåller nyckeln och `model` anger distributionen. Information om migrering finns i [Migrera från GitHub Models till Microsoft Foundry Models](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/quickstart-github-models), [Kom igång med Microsoft Foundry SDK](https://learn.microsoft.com/en-us/azure/foundry/quickstarts/get-started-code), och [Migrera till OpenAI SDK](https://learn.microsoft.com/en-us/azure/foundry/how-to/model-inference-to-openai-migration).

### Stegvis utveckling av Edge AI

#### Steg 1: Utforska och välja modell
1. Öppna vyn AI Toolkit i aktivitetsfältet i VS Code
2. Bläddra i modellkatalogen efter modeller som lämpar sig för distribution på edge-enheter
3. Filtrera efter leverantör (Microsoft Foundry Models, ONNX, Ollama) utifrån dina krav för edge-enheter
4. Använd **Prova i Playground** för att omedelbart testa modellens funktioner

#### Steg 2: Utveckla agenter
1. Använd **Prompt Agent Builder (Agent) Builder** för att skapa AI-agenter optimerade för edge-enheter
2. Skapa startprompter med hjälp av beskrivningar på naturligt språk
3. Iterera och finslipa prompter utifrån modellsvaren
4. Integrera MCP-verktyg för att utöka agenternas funktioner

#### Steg 3: Testa och utvärdera
1. Använd **Bulk Run** för att testa flera prompter för utvalda modeller
2. Kör agenter med testfall för att validera funktionaliteten
3. Utvärdera precision och prestanda med inbyggda eller anpassade mätvärden
4. Jämför olika modeller och konfigurationer

#### Steg 4: Finjustera och optimera
1. Anpassa modeller för specifika användningsfall på edge-enheter
2. Tillämpa domänspecifik finjustering
3. Optimera för begränsningar vid distribution på edge-enheter
4. Versionshantera och jämför olika agentkonfigurationer

#### Steg 5: Förbered distribution
1. Generera produktionsklar kod med Agent Builder
2. Konfigurera MCP-serveranslutningar för produktionsanvändning
3. Förbered distributionspaket för edge-enheter
4. Konfigurera övervaknings- och utvärderingsmått

## Exempel för AI Toolkit 

Prova våra exempel
De [AI Toolkit-exemplen](https://github.com/Azure-Samples/AI_Toolkit_Samples) är utformade för att hjälpa utvecklare och forskare att utforska och implementera AI-lösningar på ett effektivt sätt. 

Våra exempel omfattar:

Exempelkod: Förbyggda exempel som demonstrerar AI-funktioner, till exempel träning, distribution eller integrering av modeller i program.
Dokumentation: Guider och självstudiekurser som hjälper användare att förstå AI Toolkits funktioner och hur de används.
Förutsättningar

- Visual Studio Code
- AI Toolkit för Visual Studio Code
- Microsoft Foundry-projektets slutpunkt
- Foundry API-nyckel eller Microsoft Entra-autentisering
- Foundry Local

## Metodtips för utveckling av Edge AI

### Modellval
- **Storleksbegränsningar**: Välj modeller som ryms inom minnesbegränsningarna för målenheterna
- **Inferenshastighet**: Prioritera modeller med kort inferenstid för realtidsprogram
- **Avvägningar kring precision**: Balansera modellens precision mot resursbegränsningar
- **Formatkompatibilitet**: Föredra ONNX-format eller maskinvaruoptimerade format för distribution på edge-enheter

### Optimeringstekniker
- **Kvantisering**: Använd INT8- eller INT4-kvantisering för att minska modellstorleken och öka hastigheten
- **Beskärning**: Ta bort onödiga modellparametrar för att minska beräkningskraven
- **Kunskapsdestillering**: Skapa mindre modeller som bibehåller de större modellernas prestanda
- **Maskinvaruacceleration**: Utnyttja NPU:er, GPU:er eller särskilda acceleratorer när de finns tillgängliga

### Utvecklingsarbetsflöde
- **Iterativ testning**: Testa ofta under utvecklingen i förhållanden som liknar edge-miljöer
- **Prestandaövervakning**: Övervaka kontinuerligt resursanvändning och inferenshastighet
- **Versionshantering**: Spåra modellversioner och optimeringsinställningar
- **Dokumentation**: Dokumentera alla optimeringsbeslut och avvägningar kring prestanda

### Att tänka på vid distribution
- **Resursövervakning**: Övervaka minnes-, CPU- och strömförbrukning i produktion
- **Reservstrategier**: Implementera reservmekanismer för modellfel
- **Uppdateringsmekanismer**: Planera för modelluppdateringar och versionshantering
- **Säkerhet**: Implementera lämpliga säkerhetsåtgärder för Edge AI-program

## Integrering med Edge AI-ramverk

### ONNX Runtime
- **Plattformsoberoende distribution**: Distribuera ONNX-modeller på olika edge-plattformar
- **Maskinvaruoptimering**: Utnyttja maskinvaruspecifika optimeringar i ONNX Runtime
- **Stöd för mobila enheter**: Använd ONNX Runtime Mobile för program på smarttelefoner och surfplattor
- **IoT-integrering**: Distribuera på IoT-enheter med ONNX Runtimes resurslätta distributioner

### Windows ML
- **Windows-enheter**: Optimera för Windows-baserade edge-enheter och datorer
- **NPU-acceleration**: Utnyttja neurala processorenheter på Windows-enheter
- **DirectML**: Använd DirectML för GPU-acceleration på Windows-plattformar
- **UWP-integrering**: Integrera med program för Universal Windows Platform

### TensorFlow Lite
- **Optimering för mobila enheter**: Distribuera TensorFlow Lite-modeller på mobila och inbyggda enheter
- **Maskinvarudelegater**: Använd särskilda maskinvarudelegater för acceleration
- **Mikrokontroller**: Distribuera på mikrokontroller med TensorFlow Lite Micro
- **Plattformsoberoende stöd**: Distribuera på Android, iOS och inbyggda Linux-system

### Azure IoT Edge
- **Hybridlösning för moln och edge**: Kombinera träning i molnet med inferens på edge-enheter
- **Distribution av moduler**: Distribuera AI-modeller som IoT Edge-moduler
- **Enhetshantering**: Hantera edge-enheter och modelluppdateringar på distans
- **Telemetri**: Samla in prestandadata och modellmått från edge-distributioner

## Avancerade Edge AI-scenarier

### Distribution av flera modeller
- **Modellensembler**: Distribuera flera modeller för förbättrad precision eller redundans
- **A/B-testning**: Testa olika modeller samtidigt på edge-enheter
- **Dynamiskt val**: Välj modeller utifrån aktuella enhetsförhållanden
- **Resursdelning**: Optimera resursanvändningen mellan flera distribuerade modeller

### Federerad inlärning
- **Distribuerad träning**: Träna modeller på flera edge-enheter
- **Skydd av integritet**: Behåll träningsdata lokalt medan modellförbättringar delas
- **Samarbetsinlärning**: Gör det möjligt för enheter att lära av gemensamma erfarenheter
- **Samordning mellan edge och moln**: Samordna inlärning mellan edge-enheter och molninfrastruktur

### Realtidsbearbetning
- **Strömbearbetning**: Bearbeta kontinuerliga dataströmmar på edge-enheter
- **Inferens med låg latens**: Optimera för minimal inferenslatens
- **Batchbearbetning**: Bearbeta databatcher effektivt på edge-enheter
- **Adaptiv bearbetning**: Anpassa bearbetningen efter enhetens aktuella kapacitet

## Felsökning vid utveckling av Edge AI

### Vanliga problem
- **Minnesbegränsningar**: Modellen är för stor för målenhetens minne
- **Inferenshastighet**: Modellinferensen är för långsam för realtidskraven
- **Försämrad precision**: Optimeringen försämrar modellens precision oacceptabelt mycket
- **Maskinvarukompatibilitet**: Modellen är inte kompatibel med målenhetens maskinvara

### Felsökningsstrategier
- **Prestandaprofilerering**: Använd AI Toolkits spårningsfunktioner för att identifiera flaskhalsar
- **Resursövervakning**: Övervaka minnes- och CPU-användning under utvecklingen
- **Inkrementell testning**: Testa optimeringar stegvis för att isolera problem
- **Maskinvarusimulering**: Använd utvecklingsverktyg för att simulera målenhetens maskinvara

### Optimeringslösningar
- **Ytterligare kvantisering**: Tillämpa mer aggressiva kvantiseringstekniker
- **Modellarkitektur**: Överväg andra modellarkitekturer som är optimerade för edge-enheter
- **Optimering av förbehandling**: Optimera databearbetningen före inferens för begränsningar på edge-enheter
- **Inferensoptimering**: Använd maskinvaruspecifika inferensoptimeringar

## Resurser och nästa steg

### Officiell dokumentation
- [Utvecklardokumentation för AI Toolkit](https://aka.ms/AIToolkit/doc)
- [Installations- och konfigurationsguide](https://code.visualstudio.com/docs/intelligentapps/overview#_install-and-setup)
- [Dokumentation för intelligenta appar i VS Code](https://code.visualstudio.com/docs/intelligentapps)
- [Migrera från GitHub Models till Microsoft Foundry Models](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/quickstart-github-models)
- [Slutpunkter för Microsoft Foundry Models](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/endpoints)
- [Tidsplan för avveckling av Microsoft Foundry-modeller](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule)
- [Migrera från Azure AI Inference SDK till OpenAI SDK](https://learn.microsoft.com/en-us/azure/foundry/how-to/model-inference-to-openai-migration)
- [Kom igång med Microsoft Foundry SDK](https://learn.microsoft.com/en-us/azure/foundry/quickstarts/get-started-code)
- [Model Context Protocol (MCP) dokumentation](https://modelcontextprotocol.io/)

### Community och support
- [AI Toolkits GitHub-lagringsplats](https://github.com/microsoft/vscode-ai-toolkit)
- [GitHub-problem och funktionsförfrågningar](https://aka.ms/AIToolkit/feedback)
- [Azure AI Foundry-community på Discord](https://aka.ms/azureaifoundry/discord)
- [Marknadsplatsen för VS Code-tillägg](https://marketplace.visualstudio.com/items?itemName=ms-windows-ai-studio.windows-ai-studio)

### Tekniska resurser
- [Dokumentation för ONNX Runtime](https://onnxruntime.ai/)
- [Dokumentation för Ollama](https://ollama.ai/)
- [Dokumentation för Windows ML](https://docs.microsoft.com/en-us/windows/ai/)
- [Dokumentation för Azure AI Foundry](https://learn.microsoft.com/en-us/azure/ai-foundry/)

### Utbildningsvägar
- [Kurs i grunderna för Edge AI](../Module01/README.md)
- [Guide till små språkmodeller](../Module02/README.md)
- [Strategier för edge-distribution](../Module03/README.md)
- [Utveckling av Edge AI för Windows](./windowdeveloper.md)

### Ytterligare resurser
- **Lagringsplatsens statistik**: Över 1,8 tn stjärnor, över 150 grenar, över 18 medarbetare
- **Licens**: MIT-licens
- **Säkerhet**: Microsofts säkerhetspolicyer gäller
- **Telemetri**: Följer telemetriinställningarna i VS Code

## Slutsats

AI Toolkit för Visual Studio Code är en heltäckande plattform för modern AI-utveckling och erbjuder smidiga funktioner för agentutveckling som är särskilt värdefulla för Edge AI-program. Med en modellkatalog som stöder leverantörer som Microsoft Foundry Models, Anthropic, OpenAI och Google, i kombination med lokal körning via ONNX och Ollama, erbjuder verktygslådan den flexibilitet som krävs för olika distributionsscenarier på edge-enheter.

Verktygslådans styrka ligger i dess integrerade arbetssätt – från modellupptäckt och experimentering i Playground till avancerad agentutveckling med Prompt Builder, omfattande utvärderingsfunktioner och smidig integrering av MCP-verktyg. För Edge AI-utvecklare innebär det här snabb prototyputveckling och testning av AI-agenter före distribution på edge-enheter, med möjlighet att snabbt iterera och optimera för resursbegränsade miljöer.

Viktiga fördelar för utveckling av Edge AI är bland annat:
- **Snabba experiment**: Testa modeller och agenter snabbt innan du bestämmer dig för distribution på edge-enheter
- **Flexibilitet med flera leverantörer**: Få åtkomst till modeller från olika källor för att hitta de bästa edge-lösningarna
- **Lokal utveckling**: Testa med ONNX och Ollama för utveckling utan nätverksanslutning och med integritetsskydd
- **Produktionsberedskap**: Generera produktionsklar kod och integrera med externa verktyg via MCP
- **Omfattande utvärdering**: Använd inbyggda och anpassade mått för att validera Edge AI-prestanda

I takt med att AI i allt större utsträckning flyttar ut till edge-enheter tillhandahåller AI Toolkit för VS Code den utvecklingsmiljö och det arbetsflöde som behövs för att bygga, testa och optimera intelligenta program för resursbegränsade miljöer. Oavsett om du utvecklar IoT-lösningar, AI-program för mobila enheter eller inbyggda intelligenta system stöder verktygslådans omfattande funktionsuppsättning och integrerade arbetsflöde hela livscykeln för Edge AI-utveckling.

Med pågående utveckling och en aktiv community (över 1,8 tn GitHub-stjärnor)är AI Toolkit fortfarande ett av de främsta verktygen för AI-utveckling och utvecklas kontinuerligt för att möta behoven hos moderna AI-utvecklare som skapar lösningar för distribution på edge-enheter.

[Nästa: Foundry Local](./foundrylocal.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->