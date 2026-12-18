# AI Toolkit for Visual Studio Code – veiledning i Edge AI-utvikling

## Innledning

Velkommen til denne omfattende veiledningen i bruk av AI Toolkit for Visual Studio Code til Edge AI-utvikling. Etter hvert som kunstig intelligens flyttes fra sentralisert nettskybasert databehandling til distribuerte edge-enheter, trenger utviklere kraftige, integrerte verktøy som kan håndtere de særegne utfordringene ved edge-distribusjon – fra begrensede ressurser til krav om frakoblet drift.

AI Toolkit for Visual Studio Code bygger bro over dette gapet ved å tilby et komplett utviklingsmiljø som er utformet spesielt for å bygge, teste og optimalisere AI-applikasjoner som kjører effektivt på edge-enheter. Enten du utvikler for IoT-sensorer, mobilenheter, innebygde systemer eller edge-servere, effektiviserer dette verktøysettet hele utviklingsarbeidsflyten i det velkjente VS Code-miljøet.

Denne veiledningen tar deg gjennom de viktigste konseptene, verktøyene og anbefalte fremgangsmåtene for å bruke AI Toolkit i Edge AI-prosjektene dine, fra valg av modell til produksjonsdistribusjon.

## Oversikt

AI Toolkit for Visual Studio Code er en kraftig utvidelse som effektiviserer utvikling av agenter og AI-applikasjoner. Verktøysettet gir omfattende funksjoner for å utforske, evaluere og distribuere AI-modeller fra leverandører som Microsoft Foundry Models, Anthropic, OpenAI og Google, samtidig som det støtter lokal kjøring av modeller ved hjelp av ONNX og Ollama.

Det som skiller AI Toolkit fra andre, er den helhetlige tilnærmingen til hele livssyklusen for AI-utvikling. I motsetning til tradisjonelle AI-utviklingsverktøy som fokuserer på enkeltområder, tilbyr AI Toolkit et integrert miljø som dekker oppdagelse av modeller, eksperimentering, agentutvikling, evaluering og distribusjon – alt i det velkjente VS Code-miljøet.

Plattformen er spesielt utviklet for rask prototyping og produksjonsdistribusjon, med funksjoner som generering av ledetekster, hurtigstartere, sømløse MCP (Model Context Protocol) -verktøyintegrasjoner og omfattende evalueringsfunksjoner. For Edge AI-utvikling betyr dette at du effektivt kan utvikle, teste og optimalisere AI-applikasjoner for edge-distribusjonsscenarioer, samtidig som du beholder hele utviklingsarbeidsflyten i VS Code.

## Læringsmål

Når du har fullført denne veiledningen, kan du:

### Kjernekompetanse
- **Installere og konfigurere** AI Toolkit for Visual Studio Code for arbeidsflyter innen Edge AI-utvikling
- **Navigere i og bruke** AI Toolkit-grensesnittet, inkludert Model Catalog, Playground og Agent Builder
- **Velge og evaluere** AI-modeller som egner seg for edge-distribusjon, basert på ytelse og ressursbegrensninger
- **Konvertere og optimalisere** modeller ved hjelp av ONNX-format og kvantiseringsteknikker for edge-enheter

### Ferdigheter innen Edge AI-utvikling
- **Utforme og implementere** Edge AI-applikasjoner ved hjelp av det integrerte utviklingsmiljøet
- **Utføre modelltesting** under forhold som ligner edge-miljøer, ved hjelp av lokal inferens og ressursovervåking
- **Opprette og tilpasse** AI-agenter som er optimalisert for edge-distribusjonsscenarioer
- **Evaluere modellens ytelse** ved hjelp av måltall som er relevante for edge-databehandling (forsinkelse, minnebruk, nøyaktighet)

### Optimalisering og distribusjon
- **Bruke kvantisering og beskjæring** teknikker for å redusere modellstørrelsen samtidig som akseptabel ytelse opprettholdes
- **Optimalisere modeller** for bestemte edge-maskinvareplattformer, inkludert akselerasjon med CPU, GPU og NPU
- **Implementere anbefalte fremgangsmåter** for Edge AI-utvikling, inkludert ressursstyring og reserveplaner
- **Klargjøre modeller og applikasjoner** for produksjonsdistribusjon på edge-enheter

### Avanserte Edge AI-konsepter
- **Integrere med Edge AI-rammeverk** inkludert ONNX Runtime, Windows ML og TensorFlow Lite
- **Implementere arkitekturer med flere modeller** og scenarier for føderert læring i edge-miljøer
- **Feilsøke vanlige Edge AI-problemer** inkludert minnebegrensninger, inferenshastighet og maskinvarekompatibilitet
- **Utforme strategier for overvåking og logging** for Edge AI-applikasjoner i produksjon

### Praktisk bruk
- **Bygge komplette Edge AI-løsninger** fra modellvalg til distribusjon
- **Demonstrere ferdigheter** i utviklingsarbeidsflyter og optimaliseringsteknikker som er spesifikke for edge
- **Bruke lærte konsepter** på virkelige bruksområder for Edge AI, inkludert IoT, mobil og innebygde applikasjoner
- **Evaluere og sammenligne** ulike strategier for Edge AI-distribusjon og avveiningene mellom dem

## Viktige funksjoner for Edge AI-utvikling

### 1. Modellkatalog og oppdagelse
- **Støtte for flere leverandører**: Bla gjennom og få tilgang til AI-modeller fra Microsoft Foundry Models, Anthropic, OpenAI, Google og andre leverandører
- **Integrering av lokale modeller**: Forenklet oppdagelse av ONNX- og Ollama-modeller for edge-distribusjon
- **Microsoft Foundry Models**: Koble til distribuerte modeller ved hjelp av et Foundry-prosjektendepunkt og en API-nøkkel eller Microsoft Entra-godkjenning
- **Sammenligning av modeller**: Sammenlign modeller side om side for å finne den beste balansen innenfor begrensningene til edge-enheten

### 2. Interaktiv Playground
- **Interaktivt testmiljø**: Rask eksperimentering med modellfunksjoner i et kontrollert miljø
- **Støtte for flere modaliteter**: Test med bilder, tekst og andre inndata som er typiske i edge-scenarioer
- **Eksperimentering i sanntid**: Umiddelbar tilbakemelding om modellresponser og ytelse
- **Parameteroptimalisering**: Finjuster modellparametere for kravene til edge-distribusjon

### 3. Bygging av (agent) er
- **Generering med naturlig språk**: Generer startledetekster ved hjelp av beskrivelser på naturlig språk
- **Trinnvis forbedring**: Forbedre ledetekster basert på modellresponser og ytelse
- **Oppdeling av oppgaver**: Del opp komplekse oppgaver ved hjelp av kjeding av ledetekster og strukturerte utdata
- **Støtte for variabler**: Bruk variabler i ledetekster for dynamisk agentatferd
- **Generering av produksjonskode**: Generer produksjonsklar kode for rask apputvikling

### 4. Massekjøring og evaluering
- **Testing av flere modeller**: Kjør flere ledetekster samtidig på tvers av valgte modeller
- **Effektiv testing i stor skala**: Test ulike inndata og konfigurasjoner effektivt
- **Egendefinerte testtilfeller**: Kjør agenter med testtilfeller for å validere funksjonalitet
- **Ytelsessammenligning**: Sammenlign resultater på tvers av ulike modeller og konfigurasjoner

### 5. Modellevaluering med datasett
- **Standardmåltall**: Test AI-modeller med innebygde evaluatorer (F1-skår, relevans, likhet, sammenheng)
- **Egendefinerte evaluatorer**: Opprett egne evalueringsmåltall for bestemte bruksområder
- **Datasettintegrering**: Test modeller mot omfattende datasett
- **Ytelsesmåling**: Kvantifiser modellens ytelse for beslutninger om edge-distribusjon

### 6. Finjusteringsfunksjoner
- **Tilpasning av modeller**: Tilpass modeller for bestemte bruksområder og fagområder
- **Spesialisert tilpasning**: Tilpass modeller til spesialiserte fagområder og krav
- **Edge-optimalisering**: Finjuster modeller spesielt med tanke på begrensningene ved edge-distribusjon
- **Fagområdespesifikk trening**: Opprett modeller som er skreddersydd for bestemte edge-bruksområder

### 7. MCP-verktøyintegrering
- **Tilkobling til eksterne verktøy**: Koble agenter til eksterne verktøy gjennom Model Context Protocol-servere
- **Handlinger i den virkelige verden**: La agenter spørre databaser, få tilgang til API-er eller utføre egendefinert logikk
- **Eksisterende MCP-servere**: Bruk verktøy fra kommandoprotokollene (stdio) eller HTTP (server-sent event) protokoller
- **Utvikling av egendefinerte MCP-servere**: Bygg og generer skjeletter for nye MCP-servere med testing i Agent Builder

### 8. Agentutvikling og -testing
- **Støtte for funksjonskall**: La agenter kalle eksterne funksjoner dynamisk
- **Integrasjonstesting i sanntid**: Test integrasjoner med sanntidskjøringer og bruk av verktøy
- **Versjonskontroll for agenter**: Versjonskontroll for agenter med mulighet til å sammenligne evalueringsresultater
- **Feilsøking og sporing**: Lokal sporing og feilsøkingsfunksjoner for agentutvikling

## Arbeidsflyt for Edge AI-utvikling

### Fase 1: Oppdagelse og valg av modell
1. **Utforsk modellkatalogen**: Bruk modellkatalogen til å finne modeller som egner seg for edge-distribusjon
2. **Sammenlign ytelse**: Evaluer modeller ut fra størrelse, nøyaktighet og inferenshastighet
3. **Test lokalt**: Bruk Ollama- eller ONNX-modeller til å teste lokalt før edge-distribusjon
4. **Vurder ressursbehov**: Fastslå behovet for minne og beregningskapasitet på målenhetene for edge

### Fase 2: Modelloptimalisering
1. **Konverter til ONNX**: Konverter valgte modeller til ONNX-format for kompatibilitet med edge
2. **Bruk kvantisering**: Reduser modellstørrelsen med INT8- eller INT4-kvantisering
3. **Maskinvareoptimalisering**: Optimaliser for målhardware for edge (ARM, x86, spesialiserte akseleratorer)
4. **Ytelsesvalidering**: Valider at optimaliserte modeller opprettholder akseptabel nøyaktighet

### Fase 3: Applikasjonsutvikling
1. **Agentutforming**: Bruk Agent Builder til å opprette AI-agenter som er optimalisert for edge
2. **Utforming av ledetekster**: Utvikle ledetekster som fungerer godt med mindre edge-modeller
3. **Integrasjonstesting**: Test agenter under simulerte edge-forhold
4. **Kodegenerering**: Generer produksjonskode som er optimalisert for edge-distribusjon

### Fase 4: Evaluering og testing
1. **Gruppeevaluering**: Test flere konfigurasjoner for å finne optimale edge-innstillinger
2. **Ytelsesprofilering**: Analyser inferenshastighet, minnebruk og nøyaktighet
3. **Edgesimulering**: Test under forhold som ligner målmiljøet for edge-distribusjonen
4. **Belastningstesting**: Evaluer ytelsen under ulike belastningsforhold

### Fase 5: Klargjøring for distribusjon
1. **Endelig optimalisering**: Utfør de siste optimaliseringene basert på testresultatene
2. **Distribusjonspakking**: Pakk modeller og kode for edge-distribusjon
3. **Dokumentasjon**: Dokumenter kravene til distribusjon og konfigurasjon
4. **Konfigurasjon av overvåking**: Klargjør overvåking og logging for edge-distribusjon

## Målgruppe for Edge AI-utvikling

### Edge AI-utviklere
- Applikasjonsutviklere som bygger AI-drevne edge-enheter og IoT-løsninger
- Utviklere av innebygde systemer som integrerer AI-funksjoner i enheter med begrensede ressurser
- Mobilutviklere som lager AI-applikasjoner på enheten for smarttelefoner og nettbrett

### Edge AI-ingeniører
- AI-ingeniører som optimaliserer modeller for edge-distribusjon og administrerer inferenspipelines
- DevOps-ingeniører som distribuerer og administrerer AI-modeller på tvers av distribuert edge-infrastruktur
- Ytelsesingeniører som optimaliserer AI-arbeidsbelastninger for begrensningene til edge-maskinvare

### Forskere og undervisere
- AI-forskere som utvikler effektive modeller og algoritmer for edge-databehandling
- Undervisere som lærer bort Edge AI-konsepter og demonstrerer optimaliseringsteknikker
- Studenter som lærer om utfordringene og løsningene knyttet til Edge AI-distribusjon

## Bruksområder for Edge AI

### Smarte IoT-enheter
- **Bildegjenkjenning i sanntid**: Distribuer datavisjonsmodeller på IoT-kameraer og -sensorer
- **Talebehandling**: Implementer talegjenkjenning og behandling av naturlig språk på smarthøyttalere
- **Prediktivt vedlikehold**: Kjør modeller for avviksdeteksjon på industrielle edge-enheter
- **Miljøovervåking**: Distribuer modeller for analyse av sensordata til miljørelaterte bruksområder

### Mobil- og innebygde applikasjoner
- **Oversettelse på enheten**: Implementer språkoversettelsesmodeller som fungerer uten nett
- **Utvidet virkelighet**: Distribuer objektgjenkjenning og -sporing i sanntid for AR-applikasjoner
- **Helseovervåking**: Kjør helseanalysemodeller på bærbare enheter og medisinsk utstyr
- **Autonome systemer**: Implementer beslutningsmodeller for droner, roboter og kjøretøy

### Edge-databehandlingsinfrastruktur
- **Edge-datasentre**: Distribuer AI-modeller i edge-datasentre for applikasjoner med lav forsinkelse
- **CDN-integrering**: Integrer AI-behandlingsfunksjoner i innholdsleveringsnettverk
- **5G-edge**: Utnytt 5G-edge-databehandling for AI-drevne applikasjoner
- **Tåke-databehandling**: Implementer AI-behandling i tåke-databehandlingsmiljøer

## Installasjon og konfigurasjon

### Installasjon av utvidelsen
Installer AI Toolkit-utvidelsen direkte fra Visual Studio Code Marketplace:

**Utvidelses-ID**: `ms-windows-ai-studio.windows-ai-studio`

**Installasjonsmetoder**:
1. **VS Code Marketplace**: Søk etter «AI Toolkit» i visningen Utvidelser
2. **Kommandolinje**: `code --install-extension ms-windows-ai-studio.windows-ai-studio`
3. **Installer direkte**: Last ned fra [VS Code Marketplace](https://marketplace.visualstudio.com/items?itemName=ms-windows-ai-studio.windows-ai-studio)

### Forutsetninger for Edge AI-utvikling
- **Visual Studio Code**: Vi anbefaler den nyeste versjonen
- **Python-miljø**: Python 3.8+ med nødvendige AI-biblioteker
- **ONNX Runtime** (Valgfritt): For inferens med ONNX-modeller
- **Ollama** (Valgfritt): For lokal kjøring av modeller
- **Verktøy for maskinvareakselerasjon**: CUDA, OpenVINO eller plattformspesifikke akseleratorer

### Førstegangskonfigurasjon
1. **Aktivering av utvidelsen**: Åpne VS Code og kontroller at AI Toolkit vises på aktivitetslinjen
2. **Konfigurasjon av modellleverandører**: Konfigurer tilgang til Microsoft Foundry Models, OpenAI, Anthropic eller andre modellleverandører
3. **Lokalt miljø**: Sett opp Python-miljøet og installer nødvendige pakker
4. **Maskinvareakselerasjon**: Konfigurer GPU-/eller NPU-akselerasjon hvis tilgjengelig
5. **MCP-integrering**: Sett opp Model Context Protocol-servere ved behov

### Sjekkliste for førstegangsoppsett
- [ ] AI Toolkit-utvidelsen er installert og aktivert
- [ ] Modellkatalogen er tilgjengelig, og modeller kan oppdages
- [ ] Playground fungerer for modelltesting
- [ ] Agent Builder er tilgjengelig for utvikling av ledetekster
- [ ] Det lokale utviklingsmiljøet er konfigurert
- [ ] Maskinvareakselerasjon (hvis tilgjengelig,) er konfigurert på riktig måte

## Kom i gang med AI Toolkit

### Hurtigstartveiledning

Microsoft Foundry Models er den anbefalte skybaserte modelløsningen for denne veiledningen. GitHub Models ble avviklet 30. juli 2026, så Playground, katalogen og inferens-API-et er ikke lenger tilgjengelige. Bruk i stedet Foundry-prosjektendepunktet og en API-nøkkel eller Microsoft Entra-godkjenning.

1. **Installasjon**: Følg [installasjonsveiledningen](https://code.visualstudio.com/docs/intelligentapps/overview#_install-and-setup) for å konfigurere AI Toolkit for enheten din
2. **Modelloppdagelse**: Velg **KATALOG > Modeller** i utvidelsens trevisning for å utforske tilgjengelige modeller
3. **Koble til Foundry**: Velg **Administrer språkmodeller**, i Chat-visningen, og velg **Legg til modeller** > **Azure**, og angi Foundry-prosjektendepunktet og API-nøkkelen som beskrevet i migreringsveiledningen.
4. **Testing i Playground**: Velg **Prøv i Playground** på et modellkort for å begynne å eksperimentere med modellens funksjoner

Foundry-prosjektendepunktet og det OpenAI-kompatible ressurssendepunktet er forskjellige URL-er. Et prosjektendepunkt har formatet `https://<resource>.services.ai.azure.com/api/projects/<project>` og brukes med Foundry-prosjekt-SDK-en. OpenAI-SDK-en kobler seg i stedet til `https://<resource>.openai.azure.com/openai/v1/`.

For eksempel kan Foundry-prosjekt-SDK-en bruke Microsoft Entra-godkjenning:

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

For applikasjoner som bruker OpenAI SDK direkte, angir du `model` til distribusjonsnavnet. Angi `AZURE_INFERENCE_CREDENTIAL` til Foundry API-nøkkelen, eller bruk en Microsoft Entra-tokenleverandør i stedet.

**Gjennomgangspolicy for distribusjon:** Denne gjennomgangen krever minst åtte måneders økonomisk handlingsrom fra 12. desember 2026. Distribuer bare en eksakt GA-modell fra Microsoft Foundry/versjon/tilbud/region når offisielle livssyklusopplysninger viser at den ikke blir avviklet før 12. august 2027. Sjekk den gjeldende [tidsplanen for avvikling av Microsoft Foundry-modeller](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) og [regiontilgjengeligheten](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability). En avviklingsdato etter skjæringsdatoen dokumenterer ikke en senere dato for foreldelse. Hvis kildene ikke beviser den nødvendige perioden, lar du distribusjonen stå som en plassholder og hevder ikke at kravene er oppfylt.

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

Dette viderefører den velkjente arbeidsflyten i OpenAI SDK: ressursendepunktet identifiserer Foundry-ressursen, miljøvariabelen angir nøkkelen, og `model` angir distribusjonen. Du finner mer informasjon om migrering i [Migrer fra GitHub Models til Microsoft Foundry Models](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/quickstart-github-models), [Kom i gang med Microsoft Foundry SDK](https://learn.microsoft.com/en-us/azure/foundry/quickstarts/get-started-code)og [Migrer til OpenAI SDK](https://learn.microsoft.com/en-us/azure/foundry/how-to/model-inference-to-openai-migration).

### Trinnvis utvikling av Edge AI

#### Trinn 1: Utforsk og velg modell
1. Åpne AI Toolkit-visningen i aktivitetsfeltet i VS Code
2. Bla gjennom modellkatalogen etter modeller som egner seg for Edge-distribusjon
3. Filtrer etter leverandør (Microsoft Foundry Models, ONNX, Ollama) ut fra kravene til Edge-løsningen
4. Bruk **Prøv i Playground** for å teste modellfunksjonene med en gang

#### Trinn 2: Agentutvikling
1. Bruk **Prompt (Agent) Builder** til å opprette Edge-optimaliserte AI-agenter
2. Generer startprompter ved hjelp av beskrivelser på naturlig språk
3. Gjenta og finjuster prompter basert på modellens svar
4. Integrer MCP-verktøy for å utvide agentfunksjonene

#### Trinn 3: Testing og evaluering
1. Bruk **Kjør flere** for å teste flere prompter på tvers av valgte modeller
2. Kjør agenter med testtilfeller for å validere funksjonaliteten
3. Evaluer nøyaktighet og ytelse ved hjelp av innebygde eller egendefinerte måleverdier
4. Sammenlign ulike modeller og konfigurasjoner

#### Trinn 4: Finjustering og optimalisering
1. Tilpass modeller til bestemte Edge-bruksområder
2. Bruk domenespesifikk finjustering
3. Optimaliser for begrensningene ved Edge-distribusjon
4. Versjoner og sammenlign ulike agentkonfigurasjoner

#### Trinn 5: Forberedelse av distribusjon
1. Generer produksjonsklar kode ved hjelp av Agent Builder
2. Konfigurer MCP-servertilkoblinger for produksjonsbruk
3. Klargjør distribusjonspakker for Edge-enheter
4. Konfigurer overvåkings- og evalueringsmåleverdier

## Eksempler for AI Toolkit 

Prøv eksemplene våre
De [AI Toolkit-eksemplene](https://github.com/Azure-Samples/AI_Toolkit_Samples) er laget for å hjelpe utviklere og forskere med å utforske og implementere AI-løsninger på en effektiv måte. 

Eksemplene våre omfatter:

Eksempelkode: Ferdigbygde eksempler som viser AI-funksjoner, for eksempel opplæring, distribusjon eller integrering av modeller i applikasjoner.
Dokumentasjon: Veiledninger og opplæringsprogrammer som hjelper brukerne med å forstå funksjonene i AI Toolkit og hvordan de brukes.
Forutsetninger

- Visual Studio Code
- AI Toolkit for Visual Studio Code
- Microsoft Foundry-prosjektets endepunkt
- Foundry API-nøkkel eller Microsoft Entra-godkjenning
- Foundry Local

## Anbefalte fremgangsmåter for utvikling av Edge AI

### Modellvalg
- **Størrelsesbegrensninger**: Velg modeller som får plass innenfor minnebegrensningene på målenhetene
- **Slutningshastighet**: Prioriter modeller med rask slutning for sanntidsapplikasjoner
- **Avveininger for nøyaktighet**: Avvei modellnøyaktighet mot ressursbegrensninger
- **Formatkompatibilitet**: Foretrekk ONNX eller maskinvareoptimaliserte formater for Edge-distribusjon

### Optimaliseringsteknikker
- **Kvantisering**: Bruk INT8- eller INT4-kvantisering for å redusere modellstørrelsen og øke hastigheten
- **Beskjæring**: Fjern unødvendige modellparametere for å redusere beregningskravene
- **Kunnskapsdestillering**: Lag mindre modeller som opprettholder ytelsen til større modeller
- **Maskinvareakselerasjon**: Utnytt NPU-er, GPU-er eller spesialiserte akseleratorer når de er tilgjengelige

### Utviklingsarbeidsflyt
- **Iterativ testing**: Test ofte under forhold som ligner på Edge-miljøer under utviklingen
- **Ytelsesovervåking**: Overvåk ressursbruk og slutningshastighet kontinuerlig
- **Versjonskontroll**: Spor modellversjoner og optimaliseringsinnstillinger
- **Dokumentasjon**: Dokumenter alle optimaliseringsvalg og avveininger for ytelse

### Hensyn ved distribusjon
- **Ressursovervåking**: Overvåk minne-, CPU- og strømforbruk i produksjon
- **Reserveplaner**: Implementer reserveordninger ved modellfeil
- **Oppdateringsmekanismer**: Planlegg modelloppdateringer og versjonsbehandling
- **Sikkerhet**: Implementer egnede sikkerhetstiltak for Edge AI-applikasjoner

## Integrering med Edge AI-rammeverk

### ONNX Runtime
- **Distribusjon på tvers av plattformer**: Distribuer ONNX-modeller på ulike Edge-plattformer
- **Maskinvareoptimalisering**: Utnytt de maskinvarespesifikke optimaliseringene i ONNX Runtime
- **Mobilstøtte**: Bruk ONNX Runtime Mobile for applikasjoner på smarttelefoner og nettbrett
- **IoT-integrering**: Distribuer på IoT-enheter ved hjelp av de lettvektsdistribusjonene som finnes for ONNX Runtime

### Windows ML
- **Windows-enheter**: Optimaliser for Windows-baserte Edge-enheter og PC-er
- **NPU-akselerasjon**: Utnytt nevrale prosesseringsenheter på Windows-enheter
- **DirectML**: Bruk DirectML for GPU-akselerasjon på Windows-plattformer
- **UWP-integrering**: Integrer med Universal Windows Platform-applikasjoner

### TensorFlow Lite
- **Mobiloptimalisering**: Distribuer TensorFlow Lite-modeller på mobile og innebygde enheter
- **Maskinvaredelegeringer**: Bruk spesialiserte maskinvaredelegeringer for akselerasjon
- **Mikrokontrollere**: Distribuer på mikrokontrollere ved hjelp av TensorFlow Lite Micro
- **Støtte på tvers av plattformer**: Distribuer på Android, iOS og innebygde Linux-systemer

### Azure IoT Edge
- **Hybrid sky og Edge**: Kombiner opplæring i skyen med slutning på Edge
- **Moduldistribusjon**: Distribuer AI-modeller som IoT Edge-moduler
- **Enhetsadministrasjon**: Administrer Edge-enheter og modelloppdateringer eksternt
- **Telemetri**: Samle inn ytelsesdata og modellmåleverdier fra Edge-distribusjoner

## Avanserte Edge AI-scenarioer

### Distribusjon av flere modeller
- **Modellsamlinger**: Distribuer flere modeller for bedre nøyaktighet eller redundans
- **A/B-testing**: Test ulike modeller samtidig på Edge-enheter
- **Dynamisk valg**: Velg modeller basert på gjeldende enhetsforhold
- **Ressursdeling**: Optimaliser ressursbruken på tvers av flere distribuerte modeller

### Føderert læring
- **Distribuert opplæring**: Tren modeller på tvers av flere Edge-enheter
- **Personvern**: Behold opplæringsdataene lokalt mens modellforbedringer deles
- **Samarbeidsbasert læring**: Gjør det mulig for enheter å lære av felles erfaringer
- **Koordinering mellom Edge og sky**: Koordiner læring mellom Edge-enheter og skyinfrastruktur

### Sanntidsbehandling
- **Strømbehandling**: Behandle kontinuerlige datastrømmer på Edge-enheter
- **Slutning med lav forsinkelse**: Optimaliser for minst mulig forsinkelse ved slutning
- **Batchbehandling**: Behandle databatcher effektivt på Edge-enheter
- **Adaptiv behandling**: Tilpass behandlingen etter enhetens gjeldende kapasitet

## Feilsøking i Edge AI-utvikling

### Vanlige problemer
- **Minnebegrensninger**: Modellen er for stor for minnet på målenheten
- **Slutningshastighet**: Modellens slutning går for sakte for sanntidskravene
- **Redusert nøyaktighet**: Optimaliseringen reduserer modellens nøyaktighet uakseptabelt mye
- **Maskinvarekompatibilitet**: Modellen er ikke kompatibel med målm maskinvaren

### Feilsøkingsstrategier
- **Ytelsesprofilering**: Bruk sporingsfunksjonene i AI Toolkit til å identifisere flaskehalser
- **Ressursovervåking**: Overvåk minne- og CPU-bruk under utviklingen
- **Inkrementell testing**: Test optimaliseringer trinnvis for å isolere problemer
- **Maskinvaresimulering**: Bruk utviklingsverktøy til å simulere målhardwaren

### Optimaliseringsløsninger
- **Ytterligere kvantisering**: Bruk mer aggressive kvantiseringsteknikker
- **Modellarkitektur**: Vurder andre modellarkitekturer som er optimalisert for Edge
- **Optimalisering av forbehandling**: Optimaliser dataforbehandlingen for Edge-begrensninger
- **Optimalisering av slutning**: Bruk maskinvarespesifikke optimaliseringer for slutning

## Ressurser og neste trinn

### Offisiell dokumentasjon
- [Utviklerdokumentasjon for AI Toolkit](https://aka.ms/AIToolkit/doc)
- [Veiledning for installasjon og oppsett](https://code.visualstudio.com/docs/intelligentapps/overview#_install-and-setup)
- [Dokumentasjon for intelligente apper i VS Code](https://code.visualstudio.com/docs/intelligentapps)
- [Migrer fra GitHub Models til Microsoft Foundry Models](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/quickstart-github-models)
- [Endepunkter for Microsoft Foundry Models](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/endpoints)
- [Tidsplan for avvikling av Microsoft Foundry-modeller](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule)
- [Migrer fra Azure AI Inference SDK til OpenAI SDK](https://learn.microsoft.com/en-us/azure/foundry/how-to/model-inference-to-openai-migration)
- [Kom i gang med Microsoft Foundry SDK](https://learn.microsoft.com/en-us/azure/foundry/quickstarts/get-started-code)
- [Model Context Protocol (MCP) dokumentasjon](https://modelcontextprotocol.io/)

### Fellesskap og støtte
- [AI Toolkit GitHub-arkiv](https://github.com/microsoft/vscode-ai-toolkit)
- [GitHub-saker og funksjonsforespørsler](https://aka.ms/AIToolkit/feedback)
- [Azure AI Foundry Discord-fellesskap](https://aka.ms/azureaifoundry/discord)
- [Markedsplass for VS Code-utvidelser](https://marketplace.visualstudio.com/items?itemName=ms-windows-ai-studio.windows-ai-studio)

### Tekniske ressurser
- [Dokumentasjon for ONNX Runtime](https://onnxruntime.ai/)
- [Ollama-dokumentasjon](https://ollama.ai/)
- [Dokumentasjon for Windows ML](https://docs.microsoft.com/en-us/windows/ai/)
- [Dokumentasjon for Azure AI Foundry](https://learn.microsoft.com/en-us/azure/ai-foundry/)

### Læringsløp
- [Kurs i grunnleggende Edge AI](../Module01/README.md)
- [Veiledning for små språkmodeller](../Module02/README.md)
- [Strategier for Edge-distribusjon](../Module03/README.md)
- [Utvikling av Edge AI for Windows](./windowdeveloper.md)

### Flere ressurser
- **Statistikk for repositoriet**: over 1,8k stjerner, over 150 forgreininger, over 18 bidragsytere
- **Lisens**: MIT-lisens
- **Sikkerhet**: Microsofts sikkerhetspolicyer gjelder
- **Telemetri**: Respekterer telemetriinnstillingene i VS Code

## Konklusjon

AI Toolkit for Visual Studio Code er en omfattende plattform for moderne AI-utvikling. Den tilbyr effektiviserte funksjoner for agentutvikling som er særlig nyttige for Edge AI-applikasjoner. Med en modellkatalog som støtter leverandører som Microsoft Foundry Models, Anthropic, OpenAI og Google, kombinert med lokal kjøring via ONNX og Ollama, gir verktøysettet den fleksibiliteten som trengs for ulike Edge-distribusjonsscenarioer.

Verktøysettets styrke ligger i den integrerte tilnærmingen – fra oppdagelse og eksperimentering med modeller i Playground til avansert agentutvikling med Prompt Builder, omfattende evalueringsfunksjoner og sømløs integrering av MCP-verktøy. For Edge AI-utviklere betyr dette rask prototyping og testing av AI-agenter før Edge-distribusjon, med mulighet til å gjenta raskt og optimalisere for miljøer med begrensede ressurser.

Viktige fordeler ved utvikling av Edge AI omfatter:
- **Rask eksperimentering**: Test modeller og agenter raskt før du bestemmer deg for Edge-distribusjon
- **Fleksibilitet med flere leverandører**: Få tilgang til modeller fra ulike kilder for å finne optimale Edge-løsninger
- **Lokal utvikling**: Test med ONNX og Ollama for frakoblet utvikling som ivaretar personvernet
- **Klar for produksjon**: Generer produksjonsklar kode og integrer med eksterne verktøy via MCP
- **Omfattende evaluering**: Bruk innebygde og egendefinerte måleverdier for å validere ytelsen til Edge AI

Etter hvert som AI i økende grad flyttes ut til Edge-distribusjonsscenarioer, gir AI Toolkit for VS Code utviklingsmiljøet og arbeidsflyten som trengs for å bygge, teste og optimalisere intelligente applikasjoner i miljøer med begrensede ressurser. Enten du utvikler IoT-løsninger, mobile AI-applikasjoner eller innebygde intelligenssystemer, støtter verktøysettets omfattende funksjoner og integrerte arbeidsflyt hele livssyklusen for utvikling av Edge AI.

Med kontinuerlig utvikling og et aktivt fellesskap (over 1,8k GitHub-stjerner)er AI Toolkit fortsatt blant de fremste verktøyene for AI-utvikling og videreutvikles kontinuerlig for å møte behovene til moderne AI-utviklere som lager løsninger for Edge-distribusjonsscenarioer.

[Neste: Foundry Local](./foundrylocal.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->