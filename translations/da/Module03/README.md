# Kapitel 03: Implementering af små sprogmodeller (SLM'er)

Dette omfattende kapitel gennemgår hele livscyklussen for små sprogmodeller (SLM'er) implementering, fra teoretiske grundlag og praktiske implementeringsstrategier til containeriserede løsninger, der er klar til produktion. Kapitlet er struktureret i tre gradvist mere avancerede afsnit, der fører læserne fra grundlæggende begreber til avancerede implementeringsscenarier.

## Kapitelstruktur og læringsforløb

### **[Afsnit 1: Avanceret læring om SLM'er – grundlag og optimering](./01.SLMAdvancedLearning.md)**
Det indledende afsnit etablerer det teoretiske grundlag for forståelsen af små sprogmodeller og deres strategiske betydning for implementering af edge-AI. Afsnittet omhandler:

- **Ramme for parameterklassifikation**: Detaljeret gennemgang af SLM-kategorier fra mikro-SLM'er (100 mio.–1,4 mia. parametre) til mellemstore SLM'er (14–30 mia. parametre), med særligt fokus på modeller som Phi-4-mini-3.8B, Qwen3-serien og Google Gemma3, herunder analyse af hardwarekrav og hukommelsesforbrug for hvert modelniveau
- **Avancerede optimeringsteknikker**: Omfattende gennemgang af kvantiseringsmetoder med Llama.cpp-, Microsoft Olive- og Apple MLX-frameworks, herunder den banebrydende 1-bit-kvantisering med BitNET og praktiske kodeeksempler, der viser kvantiseringsforløb og benchmarkresultater
- **Strategier for anskaffelse af modeller**: Dybdegående analyse af Hugging Face-økosystemet og Azure AI Foundry Model Catalog til implementering af SLM'er i virksomhedsklassen, med kodeeksempler på programmatisk download af modeller, validering og formatkonvertering
- **API'er til udviklere**: Kodeeksempler i Python, C++ og C# der viser, hvordan man indlæser modeller, udfører inferens og integrerer med populære frameworks som PyTorch, TensorFlow og ONNX Runtime

Dette grundlæggende afsnit fremhæver balancen mellem driftseffektivitet, fleksibel implementering og omkostningseffektivitet, som gør SLM'er ideelle til edge computing-scenarier, med praktiske kodeeksempler, som udviklere kan bruge direkte i deres projekter.

### **[Afsnit 2: Implementering i et lokalt miljø – løsninger med fokus på privatliv](./02.DeployingSLMinLocalEnv.md)**
Det andet afsnit går fra teori til praktisk implementering og fokuserer på lokale implementeringsstrategier, der prioriterer datasuverænitet og driftsmæssig uafhængighed. De vigtigste områder omfatter:

- **Ollama – universel platform**: Omfattende gennemgang af implementering på tværs af platforme med vægt på udviklervenlige arbejdsgange, styring af modellens livscyklus og tilpasning via Modelfiles, herunder komplette eksempler på REST API-integration og CLI-automatiseringsscripts
- **Microsoft Foundry Local**: Implementeringsløsninger i virksomhedsklassen med ONNX-baseret optimering, Windows ML-integration og omfattende sikkerhedsfunktioner samt eksempler på C# og Python-kode til integration med native applikationer
- **Sammenlignende analyse**: Detaljeret sammenligning af frameworks, der dækker teknisk arkitektur, ydeevne og retningslinjer for optimering til forskellige anvendelsestilfælde, med benchmarkkode til evaluering af inferenshastighed og hukommelsesforbrug på forskellig hardware
- **API-integration**: Eksempelapplikationer, der viser, hvordan man bygger webtjenester, chatapplikationer og databehandlingspipelines med lokale SLM-implementeringer, med kodeeksempler i Node.js og Python Flask/FastAPI og ASP.NET Core
- **Testframeworks**: Automatiserede testmetoder til kvalitetssikring af modeller, herunder eksempler på enheds- og integrationstest af SLM-implementeringer

Dette afsnit giver praktisk vejledning til organisationer, der ønsker at implementere AI-løsninger, der beskytter privatlivet, samtidig med at de bevarer fuld kontrol over deres implementeringsmiljø, med færdige kodeeksempler, som udviklere kan tilpasse til deres specifikke behov.

### **[Afsnit 3: Containeriseret cloudimplementering – løsninger i produktionsskala](./03.DeployingSLMinCloud.md)**
Det afsluttende afsnit samler trådene i avancerede strategier for containeriseret implementering med Microsofts Phi-4-mini-instruct som det primære casestudie. Afsnittet omhandler:

- **Implementering af vLLM**: Højtydende optimering af inferens med OpenAI-kompatible API'er, avanceret GPU-acceleration og konfiguration til produktionsmiljøer, herunder komplette Dockerfiles, Kubernetes-manifester og parametre til optimering af ydeevnen
- **Orkestrering af Ollama-containere**: Forenklede implementeringsarbejdsgange med Docker Compose, varianter til modeloptimering og integration af webbrugerflade, med eksempler på CI/CD-pipelines til automatiseret implementering og test
- **Implementering med ONNX Runtime**: Edge-optimeret implementering med omfattende modelkonvertering, kvantiseringsstrategier og kompatibilitet på tværs af platforme, herunder detaljerede kodeeksempler på optimering og implementering af modeller
- **Overvågning og observerbarhed**: Implementering af Prometheus/Grafana-dashboards med brugerdefinerede målinger til overvågning af SLM-ydeevne, herunder konfiguration af alarmer og aggregering af logfiler
- **Belastningsfordeling og skalering**: Praktiske eksempler på horisontale og vertikale skaleringsstrategier med konfiguration af automatisk skalering baseret på CPU/GPU-udnyttelse og anmodningsmønstre
- **Sikkerhedshærdning**: Bedste praksis for containersikkerhed, herunder begrænsning af privilegier, netværkspolitikker og håndtering af hemmeligheder til API-nøgler og adgangsoplysninger til modeller

Hver implementeringsmetode præsenteres med komplette konfigurationseksempler, testprocedurer, tjeklister for produktionsparathed og skabeloner til infrastruktur som kode, som udviklere kan anvende direkte i deres implementeringsarbejdsgange.

## Vigtige læringsmål

Når læserne har gennemført dette kapitel, vil de beherske:

1. **Strategisk valg af modeller**: Forståelse af parametergrænser og valg af passende SLM'er ud fra ressourcebegrænsninger og krav til ydeevne
2. **Ekspertise i optimering**: Implementering af avancerede kvantiseringsteknikker på tværs af forskellige frameworks for at opnå den bedst mulige balance mellem ydeevne og effektivitet
3. **Fleksibel implementering**: Valg mellem lokale løsninger med fokus på privatliv og skalerbare containeriserede implementeringer ud fra organisationens behov
4. **Produktionsparathed**: Konfiguration af systemer til overvågning, sikkerhed og skalering af SLM-implementeringer i virksomhedsklassen

## Praktisk fokus og anvendelser fra den virkelige verden

Kapitlet har et stærkt praktisk fokus hele vejen igennem og indeholder:

- **Praktiske eksempler**: Komplette konfigurationsfiler, procedurer til API-test og implementeringsscripts
- **Benchmarking af ydeevne**: Detaljerede sammenligninger af inferenshastighed, hukommelsesforbrug og ressourcekrav
- **Sikkerhedshensyn**: Sikkerhedspraksis i virksomhedsklassen, compliance-frameworks og strategier til databeskyttelse
- **Bedste praksis**: Retningslinjer, der er afprøvet i produktionsmiljøer, for overvågning, skalering og vedligeholdelse

## Fremtidssikret perspektiv

Kapitlet afsluttes med fremadskuende indblik i nye tendenser, herunder:

- Avancerede modelarkitekturer med forbedrede effektivitetsforhold
- Tættere integration med specialiserede AI-acceleratorer
- Økosystemets udvikling i retning af standardisering og interoperabilitet
- Mønstre for virksomheders indførelse, drevet af krav til privatliv og compliance

Denne omfattende tilgang sikrer, at læserne er godt rustet til at håndtere både aktuelle udfordringer ved implementering af SLM'er og fremtidig teknologisk udvikling, så de kan træffe velinformerede beslutninger, der passer til deres specifikke organisatoriske behov og begrænsninger.

Kapitlet fungerer både som en praktisk vejledning til øjeblikkelig implementering og som en strategisk ressource til langsigtet planlægning af AI-implementering. Det fremhæver den afgørende balance mellem kapacitet, effektivitet og driftsmæssig kvalitet, som kendetegner vellykkede SLM-implementeringer.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->