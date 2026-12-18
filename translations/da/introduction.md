# Introduktion til Edge AI for begyndere

![Introduktion til Edge AI](../../translated_images/da/cover.eb18d1b9605d754b.webp)

Velkommen til din rejse ind i **kunstig intelligens på kanten** – en revolutionerende tilgang, der bringer AI's kraft direkte hen, hvor data skabes, og beslutninger skal træffes. Denne introduktion giver dig grundlaget for at forstå, hvorfor Edge AI er fremtiden inden for intelligent databehandling, og hvordan du kan mestre implementeringen.

## Hvad er Edge AI?

Edge AI er et grundlæggende skift fra traditionel cloudbaseret AI-behandling til **lokal intelligens på enheden**. I stedet for at sende data til fjerne servere behandler Edge AI oplysninger direkte på edge-enheder – smartphones, IoT-sensorer, industrielt udstyr, autonome køretøjer og indlejrede systemer.

### Edge AI-paradigmet

```
Traditional AI:     Device → Cloud → Processing → Response → Device
Edge AI:           Device → Local Processing → Immediate Response
```

Når en applikation udfører inferens lokalt i stedet for at kalde en cloudtjeneste, kan den undgå netværksrundturen:
- **Lavere latenstid** når modellen og de nødvendige data er tilgængelige lokalt; den faktiske svartid afhænger af enheden og arbejdsbelastningen
- **Større kontrol over data** fordi en applikation kan behandle dem lokalt i stedet for at sende dem til en cloudtjeneste
- **Offlinefunktion** når applikationen, modellen og dens afhængigheder ikke kræver en netværksforbindelse
- **Mindre dataoverførsel** og potentielt mindre brug af cloudbaseret databehandling, afvejet mod lokale omkostninger til hardware, energi og vedligeholdelse

## Derfor er Edge AI vigtig nu

### Den perfekte storm af innovation

Tre teknologiske tendenser er smeltet sammen og har gjort Edge AI ikke bare mulig, men nødvendig:

1. **Hardware-revolution**: Moderne chipsets (Apple Silicon, Qualcomm Snapdragon, NVIDIA Jetson) indeholder nu AI-acceleration i kompakte, energieffektive pakker
2. **Modeloptimering**: Små sprogmodeller (SLM'er) kan reducere kravene til implementering, men kvalitet og ressourceforbrug afhænger af modellen, opgaven, hardwaren og optimeringsmetoden
3. **Efterspørgsel fra virkeligheden**: Brancher har brug for øjeblikkelig, privat og pålidelig AI, som cloudløsninger ikke kan levere

### Vigtige forretningsdrivere

**Privatliv og overholdelse af regler**
- Sundhedsvæsenet: Beskyt patientoplysninger, og følg de krav, der gælder for organisationen og implementeringen
- Finans: Anvend krav til datastyring og datalokalitet ved behandling af transaktioner
- Produktion: Beskyt driftsdata og fortrolige data mod uautoriseret adgang

**Krav til ydeevne**
- Autonome køretøjer: Beslutninger på millisekunder, der er afgørende for liv og sikkerhed
- Industriel automatisering: Kvalitetskontrol og sikkerhedsovervågning i realtid
- Spil og AR/VR: Fordybende oplevelser kræver nul mærkbar latenstid

**Økonomisk effektivitet**
- Telekommunikation: Lokal behandling af millioner af IoT-sensoraflæsninger
- Detailhandel: Analyse i butikken uden enorme omkostninger til båndbredde
- Smarte byer: Distribueret intelligens på tværs af tusindvis af enheder

## Brancher, som Edge AI forandrer

### 🏭 **Produktion og Industri 4.0**
- **Forudsigende vedligeholdelse**: AI-modeller på industrielt udstyr forudsiger fejl, før de opstår
- **Kvalitetskontrol**: Registrering af fejl på produktionslinjer i realtid
- **Sikkerhedsovervågning**: Øjeblikkelig registrering af farer og reaktion på dem
- **Forsyningskæde**: Intelligent lagerstyring i hvert led

**Eksempel på anvendelse**: En lokal model kan analysere sensordata fra udstyr og hjælpe med at markere forhold, som et vedligeholdelsesteam bør undersøge.

### 🏥 **Sundhedsvæsen og medicinsk udstyr**
- **Diagnostisk billeddannelse**: AI-drevet analyse af røntgen- og MR-billeder dér, hvor patienten behandles
- **Patientovervågning**: Løbende vurdering af helbredet via bærbare enheder
- **Kirurgisk assistance**: Vejledning i realtid under indgreb
- **Lægemiddeludvikling**: Lokal behandling af molekylære simuleringer

**Eksempel på anvendelse**: En billedbehandlingsproces kan køre en model tæt på enheden for at hjælpe med at prioritere billeder til klinisk gennemgang. Klinisk brug kræver passende validering og tilsyn.

### 🚗 **Autonome systemer og transport**
- **Selvkørende køretøjer**: Beslutningstagning på et splitsekund til navigation og sikkerhed
- **Trafikstyring**: Intelligent styring af kryds og trafikflowoptimering
- **Flådedrift**: Ruteoptimering og overvågning af køretøjers tilstand i realtid
- **Logistik**: Autonome lagerrobotter og leveringssystemer

**Eksempel på anvendelse**: Et køretøj kan behandle sensordata lokalt for at understøtte navigation og førerassistentfunktioner. Sikkerhedskritiske systemer kræver grundig validering.

### 🏙️ **Smarte byer og infrastruktur**
- **Offentlig sikkerhed**: Registrering af trusler og indsats ved nødsituationer i realtid
- **Energistyring**: Optimering af intelligente elnet og integration af vedvarende energi
- **Miljøovervågning**: Overvågning af luftkvalitet, støjforurening og klima
- **Byplanlægning**: Analyse af trafikflow og optimering af infrastruktur

**Eksempel på anvendelse**: Et trafiksystem kan behandle data fra kameraer eller sensorer lokalt og kun dele de oplysninger, der er nødvendige for trafikstyringen.

### 📱 **Forbrugerteknologi og mobil**
- **Smartphone-AI**: Forbedret fotografering, stemmeassistenter og personalisering
- **Smarte hjem**: Intelligent automatisering og sikkerhedssystemer
- **Bærbare enheder**: Sundhedsovervågning og optimering af træning
- **Spil**: Forbedring af grafik og optimering af gameplay i realtid

**Eksempel på anvendelse**: Telefoner og pc'er kan køre billed- og sprogmodeller lokalt til funktioner som billedforbedring eller oversættelse.

## Små sprogmodeller: Edge AI's drivkraft

### Hvad er små sprogmodeller (SLM'er)?

Små sprogmodeller (SLM'er) er sprogmodeller, der er designet eller tilpasset til at bruge færre ressourcer end mange store sprogmodeller. Størrelse og funktioner varierer fra model til model:

- **Phi-4**: Et medlem af en modelserie med 14B parametre, designet til ræsonnering og sprogopgaver
- **Gemma 3**: Googles modelserie med forskellige størrelser og funktioner på tværs af varianterne
- **Mistral**: En serie af sprogmodeller; undersøg licensen og kravene til implementering for den valgte model
- **Qwen**: En flersproget modelserie med funktioner og licenser, der varierer efter version

### Fordelene ved SLM'er

| Egenskab | Store sprogmodeller | Små sprogmodeller |
|------------|----------------------|----------------------|
| **Størrelse** | Ofte store, men varierer efter model | Ofte mindre, men varierer efter model |
| **Hukommelse** | Afhænger af modellen, konteksten og opsætningen til betjening | Afhænger af modellen, kvantiseringen, konteksten og runtime-miljøet |
| **Inferenshastighed** | Mål den for den konkrete model og arbejdsbelastning | Mål den på målenheden og for den konkrete arbejdsbelastning |
| **Implementering** | Hostes typisk på servere | Kan køre på pc'er, telefoner eller indlejrede enheder, der opfylder kravene |
| **Omkostninger** | Kan omfatte løbende omkostninger til hosting og brug | Undgår nogle omkostninger til cloudinferens, men bruger stadig lokal hardware og energi |
| **Privatliv** | Databehandlingen afhænger af tjenesten og konfigurationen | Lokal behandling kan holde data på enheden, når applikationen er konfigureret til det |

### Realitetstjek af ydeevnen

SLM'er kan udføre nyttigt arbejde på hardware med begrænsede ressourcer, men der findes ikke ét enkelt ydeevnetal, der gælder for alle modeller og opgaver. Sammenlign kandidater med repræsentative prompts, og mål latenstid, kvalitet og ressourceforbrug på den hardware, du planlægger at implementere på.

Afhængigt af modellen og runtime-miljøet kan SLM-applikationer understøtte samtaler, kodeassistance, oversættelse og dokumentopsummering.

## Læringsmål

Når du har gennemført dette EdgeAI for Beginners-kursus, kan du:

### 🎯 **Grundlæggende viden**
- Forstå de tekniske og forretningsmæssige drivkræfter bag udbredelsen af Edge AI
- Sammenligne edge- og cloudbaserede AI-arkitekturer og deres relevante anvendelsesområder
- Identificere kendetegn og funktioner ved forskellige SLM-serier
- Analysere hardwarekravene til implementering af edge-AI

### 🛠️ **Tekniske færdigheder**
- Implementere SLM'er på forskellige platforme (Windows, mobil, indlejret, hybrid edge-cloud)
- Optimere modeller til edge-begrænsninger ved hjælp af kvantisering, beskæring og komprimering
- Implementere produktionsklare Edge AI-applikationer med overvågning og skalering
- Bygge multiagentsystemer og rammeværk til funktionskald til komplekse arbejdsgange

### 🏗️ **Praktisk implementering**
- Oprette chatapplikationer med lokal udskiftning af modeller og samtalestyring
- Udvikle RAG (Retrieval-Augmented Generation) systemer med lokal dokumentbehandling
- Bygge modelroutere, der intelligent vælger mellem specialiserede AI-modeller
- Designe API-rammeværk med streaming, tilstandsovervågning og fejlhåndtering

### 🚀 **Produktionsimplementering**
- Etablere SLMOps-pipelines til versionsstyring, test og implementering af modeller
- Implementere bedste praksis for sikkerhed i edge-AI-applikationer
- Designe skalerbare arkitekturer, der afbalancerer edge- og cloudbehandling
- Udarbejde strategier til overvågning og vedligeholdelse af edge-AI-systemer i produktion

## Læringsudbytte

Når du har gennemført kurset, vil du kunne:

### **Teknisk mestring**
✅ **Implementere produktionsklare Edge AI-løsninger** på tværs af Windows-, mobil- og indlejrede platforme  
✅ **Evaluere modeloptimering til edge-begrænsninger**, herunder dens indvirkning på størrelse, latenstid og opgavekvalitet
✅ **Bygge intelligente agentsystemer** med funktionskald og orkestrering af flere modeller  
✅ **Skabe skalerbare hybride edge-cloud-arkitekturer** til virksomhedsapplikationer

### **Anvendelser i branchen**
✅ **Designe produktionsløsninger** til forudsigende vedligeholdelse og kvalitetskontrol  
✅ **Udvikle sundhedsapplikationer** med behandling af patientdata, der overholder kravene til privatliv  
✅ **Bygge bilsystemer** til beslutningstagning og sikkerhed i realtid  
✅ **Skabe infrastruktur til smarte byer** til overvågning af trafik, sikkerhed og miljø

### **Karriereudvikling**
✅ **EdgeAI-løsningsarkitekt**: Designe omfattende Edge AI-strategier  
✅ **ML-ingeniør (Specialisering i edge)**: Optimere og implementere modeller til edge-miljøer  
✅ **IoT AI-udvikler**: Skabe intelligente IoT-systemer med lokal behandling  
✅ **Mobil AI-udvikler**: Bygge AI-drevne mobilapplikationer med lokal inferens

## Kursusstruktur

Dette kursus følger en **trinvist opbygget læringstilgang**:

### **Fase 1: Grundlag** (Moduler 01-02)
Opbyg en begrebsmæssig forståelse, og udforsk modelserier

### **Fase 2: Implementering** (Moduler 03-04) 
Bliv fortrolig med implementerings- og optimeringsteknikker

### **Fase 3: Produktion** (Moduler 05-06)
Lær om SLMOps og avancerede agentrammeværk

### **Fase 4: Specialisering** (Moduler 07-08)
Platformspecificeret implementering og omfattende eksempler

## Succesmålinger

Følg dine fremskridt med disse konkrete resultater:

- **Portfolio-projekter**: Færdiggør og dokumentér en eller flere eksempelapplikationer
- **Ydeevnebenchmarks**: Mål modellens latenstid og ressourceforbrug på din valgte edge-enhed
- **Implementeringsmål**: Applikationer, der kører på Windows-, mobil- og indlejrede platforme
- **Klar til virksomheder**: Løsninger med rammeværk til overvågning, skalering og sikkerhed

## Kom godt i gang

Klar til at ændre din forståelse af AI-implementering? Din rejse begynder med **[Modul 01: Grundlæggende EdgeAI](./Module01/README.md)**, hvor du udforsker det tekniske grundlag, der gør Edge AI mulig, og undersøger virkelige eksempler fra førende virksomheder i branchen.

**Næste skridt**: [📚 Modul 01 - Grundlæggende EdgeAI →](./Module01/README.md)

---

**Fremtidens AI er lokal, øjeblikkelig og privat. Bliv mester i Edge AI, og byg den næste generation af intelligente applikationer.**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->