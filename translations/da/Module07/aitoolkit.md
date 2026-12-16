# AI Toolkit til Visual Studio Code – vejledning i Edge AI-udvikling

## Introduktion

Velkommen til denne omfattende vejledning i brugen af AI Toolkit til Visual Studio Code inden for Edge AI-udvikling. Efterhånden som kunstig intelligens flytter fra centraliseret cloudcomputing til distribuerede edge-enheder, har udviklere brug for effektive, integrerede værktøjer, der kan håndtere de særlige udfordringer ved edge-implementering – fra begrænsede ressourcer til krav om offlinefunktionalitet.

AI Toolkit til Visual Studio Code bygger bro over denne kløft ved at tilbyde et komplet udviklingsmiljø, der er udviklet specifikt til at bygge, teste og optimere AI-programmer, som kører effektivt på edge-enheder. Uanset om du udvikler til IoT-sensorer, mobilenheder, indlejrede systemer eller edge-servere, strømliner dette værktøjssæt hele udviklingsarbejdet i det velkendte VS Code-miljø.

Denne vejledning gennemgår de vigtigste begreber, værktøjer og bedste praksisser for brug af AI Toolkit i dine Edge AI-projekter – fra valg af den første model til produktionsimplementering.

## Oversigt

AI Toolkit til Visual Studio Code er en effektiv udvidelse, der strømliner udvikling af agenter og oprettelse af AI-programmer. Værktøjssættet indeholder omfattende funktioner til at udforske, evaluere og implementere AI-modeller fra udbydere som Microsoft Foundry Models, Anthropic, OpenAI og Google, samtidig med at det understøtter lokal modelafvikling ved hjælp af ONNX og Ollama.

Det, der adskiller AI Toolkit, er den omfattende tilgang til hele AI-udviklingslivscyklussen. I modsætning til traditionelle AI-udviklingsværktøjer, der fokuserer på enkelte områder, tilbyder AI Toolkit et integreret miljø, der dækker modelopdagelse, eksperimentering, agentudvikling, evaluering og implementering – alt sammen i det velkendte VS Code-miljø.

Platformen er udviklet specifikt til hurtig prototyping og produktionsimplementering og har funktioner som promptgenerering, hurtigstart, problemfri MCP (Model Context Protocol) -værktøjsintegrationer og omfattende evalueringsfunktioner. For Edge AI-udvikling betyder det, at du effektivt kan udvikle, teste og optimere AI-programmer til edge-implementeringsscenarier, samtidig med at hele udviklingsarbejdet forbliver i VS Code.

## Læringsmål

Når du har gennemført denne vejledning, vil du kunne:

### Grundlæggende kompetencer
- **Installere og konfigurere** AI Toolkit til Visual Studio Code til Edge AI-udviklingsarbejde
- **Navigere i og bruge** AI Toolkit-grænsefladen, herunder Model Catalog, Playground og Agent Builder
- **Vælge og evaluere** AI-modeller, der egner sig til edge-implementering ud fra ydeevne og ressourcebegrænsninger
- **Konvertere og optimere** modeller ved hjælp af ONNX-format og kvantiseringsteknikker til edge-enheder

### Kompetencer inden for Edge AI-udvikling
- **Designe og implementere** Edge AI-programmer ved hjælp af det integrerede udviklingsmiljø
- **Udføre modeltest** under forhold, der minder om edge, ved hjælp af lokal inferens og ressourcemonitorering
- **Oprette og tilpasse** AI-agenter, der er optimeret til edge-implementeringsscenarier
- **Evaluere modellens ydeevne** ved hjælp af målinger, der er relevante for edgecomputing (forsinkelse, hukommelsesforbrug, nøjagtighed)

### Optimering og implementering
- **Anvende kvantisering og beskæring** for at reducere modelstørrelsen og samtidig bevare en acceptabel ydeevne
- **Optimere modeller** til specifikke edge-hardwareplatforme, herunder CPU-, GPU- og NPU-acceleration
- **Implementere bedste praksisser** for Edge AI-udvikling, herunder ressourcestyring og reservefunktioner
- **Forberede modeller og programmer** til produktionsimplementering på edge-enheder

### Avancerede Edge AI-begreber
- **Integrere med Edge AI-rammeværk** herunder ONNX Runtime, Windows ML og TensorFlow Lite
- **Implementere arkitekturer med flere modeller** og scenarier for fødereret læring i edge-miljøer
- **Fejlsøge almindelige Edge AI-problemer** herunder hukommelsesbegrænsninger, inferenshastighed og hardwarekompatibilitet
- **Udforme overvågnings- og lognings-** strategier til Edge AI-programmer i produktion

### Praktisk anvendelse
- **Bygge komplette Edge AI-løsninger** fra modelvalg til implementering
- **Demonstrere færdigheder** i edge-specifikke udviklingsarbejdsgange og optimeringsteknikker
- **Anvende indlærte begreber** på praktiske Edge AI-anvendelser, herunder IoT, mobil og indlejrede programmer
- **Evaluere og sammenligne** forskellige strategier for Edge AI-implementering og deres afvejninger

## Vigtige funktioner til Edge AI-udvikling

### 1. Modelkatalog og -opdagelse
- **Understøttelse af flere udbydere**: Gennemse og få adgang til AI-modeller fra Microsoft Foundry Models, Anthropic, OpenAI, Google og andre udbydere
- **Integration af lokale modeller**: Forenklet søgning efter ONNX- og Ollama-modeller til edge-implementering
- **Microsoft Foundry Models**: Opret forbindelse til implementerede modeller ved hjælp af et Foundry-projektslutpunkt og en API-nøgle eller Microsoft Entra-godkendelse
- **Sammenligning af modeller**: Sammenlign modeller side om side for at finde den bedste balance i forhold til edge-enheders begrænsninger

### 2. Interaktivt Playground
- **Interaktivt testmiljø**: Hurtige eksperimenter med modellernes funktioner i et kontrolleret miljø
- **Understøttelse af flere modaliteter**: Test med billeder, tekst og andre input, der er typiske i edge-scenarier
- **Eksperimentering i realtid**: Øjeblikkelig feedback om modellens svar og ydeevne
- **Parameteroptimering**: Finjuster modelparametre til kravene ved edge-implementering

### 3. Prompt- (agent-) bygger
- **Generering med naturligt sprog**: Generer startprompter ved hjælp af beskrivelser på naturligt sprog
- **Iterativ forfining**: Forbedr prompter på baggrund af modellens svar og ydeevne
- **Opgavenedbrydning**: Opdel komplekse opgaver ved hjælp af promptkæder og strukturerede output
- **Variabelunderstøttelse**: Brug variabler i prompter til dynamisk agentadfærd
- **Generering af produktionskode**: Generer produktionsklar kode til hurtig udvikling af programmer

### 4. Massekørsel og evaluering
- **Test af flere modeller**: Kør flere prompter samtidigt på udvalgte modeller
- **Effektiv test i stor skala**: Test forskellige input og konfigurationer effektivt
- **Tilpassede testtilfælde**: Kør agenter med testtilfælde for at validere funktionaliteten
- **Sammenligning af ydeevne**: Sammenlign resultater på tværs af forskellige modeller og konfigurationer

### 5. Modellevaluering med datasæt
- **Standardmålinger**: Test AI-modeller ved hjælp af indbyggede evaluatorer (F1-score, relevans, lighed, sammenhæng)
- **Tilpassede evaluatorer**: Opret dine egne evalueringsmålinger til bestemte anvendelser
- **Datasætintegration**: Test modeller med omfattende datasæt
- **Måling af ydeevne**: Kvantificer modellens ydeevne som grundlag for beslutninger om edge-implementering

### 6. Finjusteringsfunktioner
- **Tilpasning af modeller**: Tilpas modeller til bestemte anvendelser og domæner
- **Tilpasning til specialiserede områder**: Tilpas modeller til specialiserede domæner og krav
- **Edge-optimering**: Finjuster modeller specifikt til begrænsningerne ved edge-implementering
- **Domænespecifik træning**: Opret modeller, der er skræddersyet til bestemte edge-anvendelser

### 7. MCP-værktøjsintegration
- **Forbindelse til eksterne værktøjer**: Opret forbindelse mellem agenter og eksterne værktøjer via Model Context Protocol-servere
- **Handlinger i den virkelige verden**: Gør det muligt for agenter at forespørge databaser, få adgang til API'er eller udføre brugerdefineret logik
- **Eksisterende MCP-servere**: Brug værktøjer via (stdio) eller HTTP (server-sendte hændelses-) protokoller
- **Udvikling af brugerdefineret MCP**: Byg og opret grundstrukturen for nye MCP-servere med test i Agent Builder

### 8. Agentudvikling og -test
- **Understøttelse af funktionskald**: Gør det muligt for agenter dynamisk at kalde eksterne funktioner
- **Integrationstest i realtid**: Test integrationer med kørsler i realtid og brug af værktøjer
- **Agentversionering**: Versionsstyring af agenter med mulighed for at sammenligne evalueringsresultater
- **Fejlfinding og sporing**: Lokal sporing og fejlfinding i forbindelse med agentudvikling

## Arbejdsgang for Edge AI-udvikling

### Fase 1: Opdagelse og valg af model
1. **Udforsk modelkataloget**: Brug modelkataloget til at finde modeller, der egner sig til edge-implementering
2. **Sammenlign ydeevne**: Evaluer modeller ud fra størrelse, nøjagtighed og inferenshastighed
3. **Test lokalt**: Brug Ollama- eller ONNX-modeller til lokal test før edge-implementering
4. **Vurder ressourcekrav**: Fastslå hukommelses- og beregningsbehov for målenhederne

### Fase 2: Modeloptimering
1. **Konverter til ONNX**: Konverter udvalgte modeller til ONNX-format for at sikre kompatibilitet med edge
2. **Anvend kvantisering**: Reducer modelstørrelsen gennem INT8- eller INT4-kvantisering
3. **Hardwareoptimering**: Optimer til målhardwaren (ARM, x86, specialiserede acceleratorer)
4. **Validering af ydeevne**: Kontrollér, at optimerede modeller bevarer en acceptabel nøjagtighed

### Fase 3: Programudvikling
1. **Agentdesign**: Brug Agent Builder til at oprette AI-agenter, der er optimeret til edge
2. **Promptudvikling**: Udvikl prompter, der fungerer effektivt med mindre edge-modeller
3. **Integrationstest**: Test agenter under simulerede edge-forhold
4. **Kodegenerering**: Generer produktionskode, der er optimeret til edge-implementering

### Fase 4: Evaluering og test
1. **Batch-evaluering**: Test flere konfigurationer for at finde de optimale edge-indstillinger
2. **Ydeevneprofilering**: Analyser inferenshastighed, hukommelsesforbrug og nøjagtighed
3. **Edge-simulering**: Test under forhold, der ligner miljøet for den planlagte edge-implementering
4. **Belastningstest**: Evaluer ydeevnen under forskellige belastningsforhold

### Fase 5: Forberedelse af implementering
1. **Endelig optimering**: Anvend de sidste optimeringer på baggrund af testresultaterne
2. **Implementeringspakning**: Pak modeller og kode til edge-implementering
3. **Dokumentation**: Dokumenter krav til implementering og konfiguration
4. **Opsætning af overvågning**: Forbered overvågning og logning til edge-implementering

## Målgruppe for Edge AI-udvikling

### Edge AI-udviklere
- Programudviklere, der bygger AI-drevne edge-enheder og IoT-løsninger
- Udviklere af indlejrede systemer, der integrerer AI-funktioner i enheder med begrænsede ressourcer
- Mobiludviklere, der laver AI-programmer, som kører direkte på smartphones og tablets

### Edge AI-teknikere
- AI-teknikere, der optimerer modeller til edge-implementering og administrerer inferenspipelines
- DevOps-teknikere, der implementerer og administrerer AI-modeller på tværs af distribueret edge-infrastruktur
- Ydeevneteknikere, der optimerer AI-arbejdsbelastninger til edge-hardwarens begrænsninger

### Forskere og undervisere
- AI-forskere, der udvikler effektive modeller og algoritmer til edgecomputing
- Undervisere, der underviser i Edge AI-begreber og demonstrerer optimeringsteknikker
- Studerende, der lærer om udfordringerne ved og løsningerne på Edge AI-implementering

## Anvendelser af Edge AI

### Smarte IoT-enheder
- **Billedgenkendelse i realtid**: Implementer computervisionsmodeller på IoT-kameraer og -sensorer
- **Talebehandling**: Implementer talegenkendelse og naturlig sprogbehandling på smarte højttalere
- **Forudsigende vedligeholdelse**: Kør modeller til anomalidetektion på industrielle edge-enheder
- **Miljøovervågning**: Implementer modeller til analyse af sensordata i miljøanvendelser

### Mobil- og indlejrede programmer
- **Oversættelse på enheden**: Implementer sprogoversættelsesmodeller, der fungerer offline
- **Augmented reality**: Implementer objektgenkendelse og -sporing i realtid til AR-programmer
- **Sundhedsovervågning**: Kør sundhedsanalysemodeller på bærbare enheder og medicinsk udstyr
- **Autonome systemer**: Implementer beslutningsmodeller til droner, robotter og køretøjer

### Edge-computinginfrastruktur
- **Edge-datacentre**: Implementer AI-modeller i edge-datacentre til programmer med lav forsinkelse
- **CDN-integration**: Integrer AI-behandlingsfunktioner i indholdsleveringsnetværk
- **5G-edge**: Udnyt 5G-edgecomputing til AI-drevne programmer
- **Tågecomputing**: Implementer AI-behandling i tågecomputermiljøer

## Installation og konfiguration

### Installation af udvidelsen
Installer AI Toolkit-udvidelsen direkte fra Visual Studio Code Marketplace:

**Udvidelses-id**: `ms-windows-ai-studio.windows-ai-studio`

**Installationsmetoder**:
1. **VS Code Marketplace**: Søg efter "AI Toolkit" i visningen Udvidelser
2. **Kommandolinje**: `code --install-extension ms-windows-ai-studio.windows-ai-studio`
3. **Direkte installation**: Download fra [VS Code Marketplace](https://marketplace.visualstudio.com/items?itemName=ms-windows-ai-studio.windows-ai-studio)

### Forudsætninger for Edge AI-udvikling
- **Visual Studio Code**: Den nyeste version anbefales
- **Python-miljø**: Python 3.8+ med de nødvendige AI-biblioteker
- **ONNX Runtime** (Valgfrit): Til inferens med ONNX-modeller
- **Ollama** (Valgfrit): Til lokal modelservering
- **Værktøjer til hardwareacceleration**: CUDA, OpenVINO eller platformspecifikke acceleratorer

### Indledende konfiguration
1. **Aktivering af udvidelsen**: Åbn VS Code, og kontrollér, at AI Toolkit vises på aktivitetslinjen
2. **Konfiguration af modeludbyder**: Konfigurer adgang til Microsoft Foundry Models, OpenAI, Anthropic eller andre modeludbydere
3. **Lokalt miljø**: Konfigurer Python-miljøet, og installer de nødvendige pakker
4. **Hardwareacceleration**: Konfigurer GPU-/eller NPU-acceleration, hvis den er tilgængelig
5. **MCP-integration**: Konfigurer Model Context Protocol-servere efter behov

### Tjekliste til førstegangsopsætning
- [ ] AI Toolkit-udvidelsen er installeret og aktiveret
- [ ] Der er adgang til modelkataloget, og modeller kan findes
- [ ] Playground fungerer til test af modeller
- [ ] Der er adgang til Agent Builder til promptudvikling
- [ ] Det lokale udviklingsmiljø er konfigureret
- [ ] Hardwareacceleration (hvis tilgængelig) er konfigureret korrekt

## Kom godt i gang med AI Toolkit

### Hurtigstartvejledning

Microsoft Foundry Models er den anbefalede cloudmodelmulighed i denne vejledning. GitHub Models blev udfaset den 30. juli 2026, så Playground, kataloget og inferens-API'en er ikke længere tilgængelige. Brug i stedet Foundry-projektslutpunktet og en API-nøgle eller Microsoft Entra-godkendelse.

1. **Installation**: Følg [installationsvejledningen](https://code.visualstudio.com/docs/intelligentapps/overview#_install-and-setup) for at konfigurere AI Toolkit til din enhed
2. **Modelopdagelse**: Vælg i udvidelsens trævisning **KATALOG > Modeller** for at udforske de tilgængelige modeller
3. **Opret forbindelse til Foundry**: Vælg i chatvisningen **Administrer sprogmodeller**, vælg **Tilføj modeller** > **Azure**, og angiv Foundry-projektslutpunktet og API-nøglen som beskrevet i migreringsvejledningen.
4. **Test i Playground**: Vælg på et vilkårligt modelkort **Prøv i Playground** for at begynde at eksperimentere med modellens funktioner

Foundry-projektslutpunktet og det OpenAI-kompatible ressourceslutpunkt er forskellige URL-adresser. Et projektslutpunkt har formatet `https://<resource>.services.ai.azure.com/api/projects/<project>` og bruges sammen med Foundry-projektets SDK. OpenAI SDK opretter i stedet forbindelse til `https://<resource>.openai.azure.com/openai/v1/`.

Foundry-projektets SDK kan for eksempel bruge Microsoft Entra-godkendelse:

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

For programmer, der bruger OpenAI SDK direkte, skal du angive `model` til deploymentnavnet. Angiv `AZURE_INFERENCE_CREDENTIAL` Foundry API-nøglen, eller brug i stedet en Microsoft Entra-tokenudbyder.

**Politik for gennemgang af deployment:** Denne gennemgang kræver mindst otte måneders økonomisk råderum fra den 12. december 2026. Udrul kun en præcis GA Microsoft Foundry-model/version/tilbud/region, når officiel dokumentation for livscyklussen viser, at den ikke udfases før den 12. august 2027. Se den aktuelle [tidsplan for udfasning af Microsoft Foundry-modeller](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) og [regional tilgængelighed](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability). En udfasningsdato efter skæringsdatoen fastslår ikke en senere dato for afskrivning. Hvis kilderne ikke dokumenterer det krævede råderum, skal deploymenten forblive en pladsholder, og du må ikke hævde, at kravene er opfyldt.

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

Dette bevarer den velkendte arbejdsgang med OpenAI SDK: ressourceendepunktet identificerer Foundry-ressourcen, miljøvariablen angiver nøglen, og `model` angiver deploymenten. Du kan finde oplysninger om migrering i [Migrér fra GitHub Models til Microsoft Foundry Models](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/quickstart-github-models), [Kom godt i gang med Microsoft Foundry SDK](https://learn.microsoft.com/en-us/azure/foundry/quickstarts/get-started-code)samt [Migrér til OpenAI SDK](https://learn.microsoft.com/en-us/azure/foundry/how-to/model-inference-to-openai-migration).

### Trinvis udvikling af Edge AI

#### Trin 1: Udforskning og valg af model
1. Åbn visningen AI Toolkit i VS Code-aktivitetslinjen
2. Gennemse modelkataloget efter modeller, der egner sig til edge-deployment
3. Filtrér efter udbyder (Microsoft Foundry Models, ONNX, Ollama) baseret på dine edge-krav
4. Brug **Prøv i Playground** for straks at teste modellernes funktioner

#### Trin 2: Udvikling af agenter
1. Brug **Prompt (Agent) Builder** til at oprette edge-optimerede AI-agenter
2. Generér startprompter ved hjælp af beskrivelser i naturligt sprog
3. Gentag og finpuds prompter baseret på modellernes svar
4. Integrér MCP-værktøjer for at udvide agenternes funktioner

#### Trin 3: Test og evaluering
1. Brug **Bulk Run** til at teste flere prompter på tværs af udvalgte modeller
2. Kør agenter med testtilfælde for at validere funktionaliteten
3. Evaluér nøjagtighed og ydeevne med indbyggede eller tilpassede målinger
4. Sammenlign forskellige modeller og konfigurationer

#### Trin 4: Finjustering og optimering
1. Tilpas modeller til specifikke edge-anvendelser
2. Anvend domænespecifik finjustering
3. Optimér i forhold til begrænsningerne ved edge-deployment
4. Opret versioner af og sammenlign forskellige agentkonfigurationer

#### Trin 5: Forberedelse af deployment
1. Generér produktionsklar kode ved hjælp af Agent Builder
2. Konfigurér MCP-serverforbindelser til produktionsbrug
3. Klargør deploymentpakker til edge-enheder
4. Konfigurér overvågnings- og evalueringsmålinger

## Eksempler til AI Toolkit 

Prøv vores eksempler
De [AI Toolkit-eksempler](https://github.com/Azure-Samples/AI_Toolkit_Samples) er udviklet til at hjælpe udviklere og forskere med effektivt at udforske og implementere AI-løsninger. 

Vores eksempler omfatter:

Eksempelkode: Færdige eksempler, der demonstrerer AI-funktioner såsom træning, deployment eller integration af modeller i programmer.
Dokumentation: Vejledninger og selvstudier, der hjælper brugerne med at forstå AI Toolkit-funktionerne og bruge dem.
Forudsætninger

- Visual Studio Code
- AI Toolkit til Visual Studio Code
- Microsoft Foundry-projektets endepunkt
- Foundry API-nøgle eller Microsoft Entra-godkendelse
- Foundry Local

## Bedste praksis for udvikling af Edge AI

### Valg af model
- **Størrelsesbegrænsninger**: Vælg modeller, der passer inden for målenhedernes hukommelsesbegrænsninger
- **Inferenshastighed**: Prioritér modeller med hurtig inferens til programmer i realtid
- **Kompromiser med nøjagtigheden**: Afvej modellens nøjagtighed mod ressourcebegrænsninger
- **Formatkompatibilitet**: Foretræk ONNX- eller hardwareoptimerede formater til edge-deployment

### Optimeringsteknikker
- **Kvantisering**: Brug INT8- eller INT4-kvantisering til at reducere modellens størrelse og øge hastigheden
- **Beskæring**: Fjern unødvendige modelparametre for at mindske beregningskravene
- **Kendskabsdestillering**: Opret mindre modeller, der bevarer de større modellers ydeevne
- **Hardwareacceleration**: Udnyt NPU'er, GPU'er eller specialiserede acceleratorer, når de er tilgængelige

### Udviklingsarbejdsgang
- **Iterativ test**: Test ofte under forhold, der minder om edge-miljøet, under udviklingen
- **Ydeevneovervågning**: Overvåg løbende ressourceforbrug og inferenshastighed
- **Versionsstyring**: Spor modelversioner og optimeringsindstillinger
- **Dokumentation**: Dokumentér alle optimeringsbeslutninger og kompromiser med ydeevnen

### Overvejelser ved deployment
- **Ressourceovervågning**: Overvåg hukommelses-, CPU- og strømforbrug i produktion
- **Reserveplaner**: Implementér reservefunktioner ved modelfejl
- **Opdateringsmekanismer**: Planlæg modelopdateringer og versionsstyring
- **Sikkerhed**: Implementér passende sikkerhedsforanstaltninger for Edge AI-programmer

## Integration med Edge AI-rammer

### ONNX Runtime
- **Deployment på tværs af platforme**: Udrul ONNX-modeller på forskellige edge-platforme
- **Hardwareoptimering**: Udnyt ONNX Runtimes hardwarespecifikke optimeringer
- **Mobilunderstøttelse**: Brug ONNX Runtime Mobile til programmer på smartphones og tablets
- **IoT-integration**: Udrul på IoT-enheder ved hjælp af ONNX Runtimes letvægtsdistributioner

### Windows ML
- **Windows-enheder**: Optimér til Windows-baserede edge-enheder og pc'er
- **NPU-acceleration**: Udnyt neurale processorenheder på Windows-enheder
- **DirectML**: Brug DirectML til GPU-acceleration på Windows-platforme
- **UWP-integration**: Integrér med Universal Windows Platform-programmer

### TensorFlow Lite
- **Mobiloptimering**: Udrul TensorFlow Lite-modeller på mobile og indlejrede enheder
- **Hardwaredelegeringer**: Brug specialiserede hardwaredelegeringer til acceleration
- **Mikrocontrollere**: Udrul på mikrocontrollere ved hjælp af TensorFlow Lite Micro
- **Understøttelse på tværs af platforme**: Udrul på Android, iOS og indlejrede Linux-systemer

### Azure IoT Edge
- **Hybrid mellem sky og edge**: Kombinér træning i skyen med inferens på edge-enheder
- **Moduldeployment**: Udrul AI-modeller som IoT Edge-moduler
- **Enhedsadministration**: Administrér edge-enheder og modelopdateringer eksternt
- **Telemetri**: Indsaml ydeevnedata og modelmålinger fra edge-deployments

## Avancerede Edge AI-scenarier

### Deployment af flere modeller
- **Modelensembler**: Udrul flere modeller for at opnå bedre nøjagtighed eller redundans
- **A/B-test**: Test forskellige modeller samtidigt på edge-enheder
- **Dynamisk valg**: Vælg modeller ud fra enhedens aktuelle forhold
- **Ressourcedeling**: Optimér ressourceforbruget på tværs af flere udrullede modeller

### Fødereret læring
- **Distribueret træning**: Træn modeller på tværs af flere edge-enheder
- **Beskyttelse af privatliv**: Behold træningsdata lokalt, mens forbedringer af modellen deles
- **Samarbejdende læring**: Gør det muligt for enheder at lære af fælles erfaringer
- **Koordinering mellem edge og sky**: Koordinér læring mellem edge-enheder og skyinfrastruktur

### Behandling i realtid
- **Streambehandling**: Behandl kontinuerlige datastrømme på edge-enheder
- **Inferens med lav latenstid**: Optimér for minimal inferenslatenstid
- **Batchbehandling**: Behandl databatches effektivt på edge-enheder
- **Adaptiv behandling**: Tilpas behandlingen efter enhedens aktuelle kapacitet

## Fejlfinding ved udvikling af Edge AI

### Almindelige problemer
- **Hukommelsesbegrænsninger**: Modellen er for stor til målenhedens hukommelse
- **Inferenshastighed**: Modellens inferens er for langsom til kravene om realtid
- **Forringet nøjagtighed**: Optimeringen reducerer modellens nøjagtighed uacceptabelt meget
- **Hardwarekompatibilitet**: Modellen er ikke kompatibel med målhardwaren

### Fejlfindingsstrategier
- **Ydeevneprofilering**: Brug AI Toolkits sporingsfunktioner til at finde flaskehalse
- **Ressourceovervågning**: Overvåg hukommelses- og CPU-forbrug under udviklingen
- **Trinvis test**: Test optimeringer trinvist for at isolere problemer
- **Hardwaresimulering**: Brug udviklingsværktøjer til at simulere målhardwaren

### Optimeringsløsninger
- **Yderligere kvantisering**: Anvend mere aggressive kvantiseringsteknikker
- **Modelarkitektur**: Overvej forskellige modelarkitekturer, der er optimeret til edge
- **Optimering af forbehandling**: Optimér dataforbehandlingen til edge-begrænsninger
- **Inferensoptimering**: Brug hardwarespecifikke inferensoptimeringer

## Ressourcer og næste trin

### Officiel dokumentation
- [Udviklerdokumentation til AI Toolkit](https://aka.ms/AIToolkit/doc)
- [Installations- og konfigurationsvejledning](https://code.visualstudio.com/docs/intelligentapps/overview#_install-and-setup)
- [Dokumentation til intelligente programmer i VS Code](https://code.visualstudio.com/docs/intelligentapps)
- [Migrér fra GitHub Models til Microsoft Foundry Models](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/quickstart-github-models)
- [Microsoft Foundry Models-endepunkter](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/endpoints)
- [Tidsplan for udfasning af Microsoft Foundry-modeller](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule)
- [Migrér fra Azure AI Inference SDK til OpenAI SDK](https://learn.microsoft.com/en-us/azure/foundry/how-to/model-inference-to-openai-migration)
- [Kom godt i gang med Microsoft Foundry SDK](https://learn.microsoft.com/en-us/azure/foundry/quickstarts/get-started-code)
- [Model Context Protocol (MCP) dokumentation](https://modelcontextprotocol.io/)

### Fællesskab og support
- [AI Toolkit GitHub-arkiv](https://github.com/microsoft/vscode-ai-toolkit)
- [GitHub-problemer og funktionsønsker](https://aka.ms/AIToolkit/feedback)
- [Azure AI Foundry Discord-fællesskab](https://aka.ms/azureaifoundry/discord)
- [Markedspladsen for VS Code-udvidelser](https://marketplace.visualstudio.com/items?itemName=ms-windows-ai-studio.windows-ai-studio)

### Tekniske ressourcer
- [Dokumentation til ONNX Runtime](https://onnxruntime.ai/)
- [Dokumentation til Ollama](https://ollama.ai/)
- [Dokumentation til Windows ML](https://docs.microsoft.com/en-us/windows/ai/)
- [Dokumentation til Azure AI Foundry](https://learn.microsoft.com/en-us/azure/ai-foundry/)

### Læringsforløb
- [Kursus i grundlæggende Edge AI](../Module01/README.md)
- [Vejledning til små sprogmodeller](../Module02/README.md)
- [Strategier for edge-deployment](../Module03/README.md)
- [Udvikling af Windows Edge AI](./windowdeveloper.md)

### Yderligere ressourcer
- **Arkivstatistik**: Over 1,8.000 stjerner, over 150 forks, over 18 bidragydere
- **Licens**: MIT-licens
- **Sikkerhed**: Microsofts sikkerhedspolitikker gælder
- **Telemetri**: Følger telemetriindstillingerne i VS Code

## Konklusion

AI Toolkit til Visual Studio Code er en omfattende platform til moderne AI-udvikling, der giver strømlinede funktioner til udvikling af agenter, som er særligt værdifulde til Edge AI-programmer. Med et modelkatalog, der understøtter udbydere som Microsoft Foundry Models, Anthropic, OpenAI og Google, kombineret med lokal afvikling via ONNX og Ollama, tilbyder værktøjssættet den fleksibilitet, der er nødvendig til forskellige edge-deploymentscenarier.

Værktøjssættets styrke ligger i den integrerede tilgang – fra modelopdagelse og eksperimentering i Playground til avanceret agentudvikling med Prompt Builder, omfattende evalueringsfunktioner og problemfri integration af MCP-værktøjer. For Edge AI-udviklere betyder det hurtig prototyping og test af AI-agenter før edge-deployment samt mulighed for hurtigt at gentage og optimere til miljøer med begrænsede ressourcer.

De vigtigste fordele ved udvikling af Edge AI omfatter:
- **Hurtig eksperimentering**: Test hurtigt modeller og agenter, før du beslutter dig for edge-deployment
- **Fleksibilitet med flere udbydere**: Få adgang til modeller fra forskellige kilder for at finde optimale edge-løsninger
- **Lokal udvikling**: Test med ONNX og Ollama for offlineudvikling, der beskytter privatlivet
- **Klar til produktion**: Generér produktionsklar kode, og integrér med eksterne værktøjer via MCP
- **Omfattende evaluering**: Brug indbyggede og tilpassede målinger til at validere Edge AI-ydeevnen

Efterhånden som AI i stigende grad flyttes ud til edge-deploymentscenarier, leverer AI Toolkit til VS Code det udviklingsmiljø og den arbejdsgang, der er nødvendig for at bygge, teste og optimere intelligente programmer til miljøer med begrænsede ressourcer. Uanset om du udvikler IoT-løsninger, mobile AI-programmer eller indlejrede intelligenssystemer, understøtter værktøjssættets omfattende funktionssæt og integrerede arbejdsgang hele livscyklussen for udvikling af Edge AI.

Med løbende udvikling og et aktivt fællesskab (over 1,8.000 GitHub-stjerner), er AI Toolkit fortsat blandt de førende værktøjer til AI-udvikling og udvikler sig løbende for at imødekomme behovene hos moderne AI-udviklere, der bygger løsninger til edge-deploymentscenarier.

[Næste: Foundry Local](./foundrylocal.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->