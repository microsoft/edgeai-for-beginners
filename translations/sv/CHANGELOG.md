# Ändringslogg

Alla viktiga ändringar i EdgeAI for Beginners dokumenteras här. Projektet använder datumangivna poster och formatet Keep a Changelog (Tillagt, Ändrat, Åtgärdat, Borttaget, Dokumentation, Flyttat).

## 2026-12-13

### Ändrat
- Migrerade Azure-molnexemplen från den daterade `2024-08-01-preview` slutpunkten till det allmänt tillgängliga Microsoft Foundry Models v1-API:et på `/openai/v1/`.
- Uppdaterade minimiversionen för Python OpenAI SDK till 3.68.0 i kurskraven och installationsexemplen.
- Dokumenterade att Foundry Local är en GA-produkt, medan det aktuella Python SDK-paketet fortfarande är Alpha på PyPI och CLI fortfarande är Preview; kursen behåller den senaste Python-paketversionen eftersom ingen GA-version av Python SDK har verifierats.
- Uppdaterade Workshop-beroendeversionerna till de senaste utgåvorna som stöder kursens minimikrav på Python 3.11: datasets 5.2.0, NumPy 2.4.6, pandas 3.1.2, scikit-learn 1.9.1 och Rich 15.0.0. NumPy 2.5 och scikit-learn 1.10 kräver Python 3.12.
- Uppdaterade Module08 `requests` versionen till 2.34.2.
- Migrerade RAGAS-exemplet och anteckningsboken för Workshop Session 2 från de föråldrade `ragas.metrics` instanserna och `evaluate()` anropet till `ragas.metrics.collections` med `llm_factory`.
- Uppdaterade LangChain- och Semantic Kernel-exemplen i Module08:s exempel 10 till LangChain 1.x `create_agent` och Semantic Kernels `async_client` och nyckelords `kernel.invoke` argument, och höjde minimikraven för motsvarande beroenden.

### Borttaget
- Tog bort den föråldrade `asyncio` PyPI-backporten från Module08:s exempel 09 och 10; `asyncio` ingår i Python.
- Tog bort det oanvända `langchain-community` beroendet från Module08:s exempel 10.

## 2026-12-12

### Ändrat
- Uppdaterade Foundry Local CLI-exemplen så att de använder aktuella `foundry run`, `foundry server`- och modell/cachekommandon.
- Förtydligade att Foundry Local tilldelar en dynamisk port och att exemplen ska använda slutpunkten som visas av `foundry server status`.
- Tog bort obestyrkta påståenden om kursens sammanlagda längd och Phi Silicas prestanda.
- Uppdaterade vägledningen för Gemma och Qwen så att tillgängliga modellvikter skiljs från licensvillkor och hänvisar till aktuella modellkort.

### Åtgärdat
- Korrigerade importmatchningen i Workshop-valideringsskriptet och ett Python-syntaxfel.
- Uppdaterade Workshop-smoketestprogrammet så att exempel körs som moduler och aktuella Foundry Local-statuskommandon används.
- Korrigerade Markdown CLI-lintern så att den tillåter de stödda `foundry model info`, `download`- och `unload` kommandona; återställde deras engelska exempel och lade till regressionstester.
- Uppdaterade Chainlit-beroendet i Module08:s chatexempel till en aktuell korrigerad version.

## 2025-10-30

### Tillagt – omfattande förbättringar av AI-agenter i Module06
- **Microsoft Agent Framework-integration** (`Module06/01.IntroduceAgent.md`):
  - Fullständigt avsnitt om Microsoft Agent Framework för utveckling av produktionsklara agenter
  - Detaljerade integrationsmönster med Foundry Local för edge-distribution
  - Exempel på orkestrering av flera agenter med specialiserade SLM-modeller
  - Mönster för företagsdistribution med resurshantering och övervakning
  - Säkerhets- och efterlevnadsfunktioner för agentsystem i edge-miljöer
  - Exempel på implementering i verkliga miljöer (detaljhandel, sjukvård, kundtjänst)

- **Strategier för distribution av SLM-agenter i produktion**:
  - **Foundry Local**: Fullständig dokumentation av en edge AI-körmiljö i företagsklass, med installation, konfiguration och produktionsmönster
  - **Ollama**: Förbättrad communityinriktad distribution med omfattande övervakning och modellhantering
  - **VLLM**: Inferensmotor med hög prestanda, avancerade optimeringstekniker och företagsfunktioner
  - Checklistor för produktionsdistribution och jämförelsetabeller för alla tre plattformar

- **Förbättringar av edge-optimerade SLM-ramverk**:
  - **ONNX Runtime**: Nytt omfattande avsnitt för distribution av SLM-agenter på flera plattformar
  - Universella distributionsmönster för Windows, Linux, macOS, iOS och Android
  - Alternativ för maskinvaruacceleration (CPU, GPU, NPU) med automatisk identifiering
  - Produktionsklara funktioner och agentspecifika optimeringar
  - Fullständiga implementeringsexempel med Microsoft Agent Framework-integration

- **Referenser och vidare läsning**:
  - Omfattande resursbibliotek med över 100 auktoritativa källor
  - Grundläggande forskningsartiklar om AI-agenter och små språkmodeller
  - Officiell dokumentation för alla större ramverk och verktyg
  - Branschrapporter, marknadsanalyser och tekniska prestandajämförelser
  - Utbildningsresurser, konferenser och communityforum
  - Standarder, specifikationer och ramverk för regelefterlevnad

### Ändrat – modernisering av innehållet i Module06
- **Förbättrade lärandemål**: Lade till behärskning av Microsoft Agent Framework och funktioner för edge-distribution
- **Produktionsinriktning**: Gick från konceptuella riktlinjer till implementeringsklara rekommendationer med produktionsexempel
- **Kodexempel**: Uppdaterade alla exempel så att de använder moderna SDK-mönster och bästa praxis
- **Arkitekturmönster**: Lade till hierarkiska agentarkitekturer och samordning mellan edge och moln
- **Prestandaoptimering**: Förbättrade rekommendationer för resurshantering och automatisk skalning

### Dokumentation – förbättrad struktur för Module06
- **Omfattande täckning av Agent Framework**: Från grundläggande koncept till företagsdistribution
- **Strategier för produktionsdistribution**: Fullständiga guider för Foundry Local, Ollama och VLLM
- **Optimering för flera plattformar**: Lade till ONNX Runtime för universell distribution
- **Resursbibliotek**: Omfattande referenser för fortsatt inlärning och implementering

### Tillagt – Model Context Protocol i Module06 (MCP) Dokumentationsuppdatering
- **Modernisering av MCP-introduktionen** (`Module06/03.IntroduceMCP.md`):
  - Uppdaterade med de senaste MCP-specifikationerna från modelcontextprotocol.io (versionen från 2025-06-18)
  - Lade till den officiella USB-C-analogin för standardiserade anslutningar till AI-applikationer
  - Uppdaterade arkitekturavsnittet med den officiella designen i två lager (Datalager + transportlager)
  - Utökade dokumentationen av grundläggande primitiver med serverprimitiver (Verktyg, resurser, promptar) och klientprimitiver (Sampling, elicitering, loggning)

- **Omfattande MCP-referenser och resurser**:
  - Lade till **MCP för nybörjare** länk (https://aka.ms/mcp-for-beginners) 
  - Officiell MCP-dokumentation och specifikationer (modelcontextprotocol.io)
  - Utvecklingsresurser, inklusive MCP Inspector och referensimplementeringar
  - Tekniska standarder (JSON-RPC 2.0, JSON Schema, OpenAPI, Server-Sent Events)


### Tillagt – Qualcomm QNN-integration i Module04
- **Nytt avsnitt 7: Qualcomm QNN Optimization Suite** (`Module04/05.QualcommQNN.md`):
  - Omfattande guide på över 400 rader som beskriver Qualcomms enhetliga ramverk för AI-inferens
  - Detaljerad genomgång av heterogen beräkning (Hexagon NPU, Adreno GPU, Kryo CPU)
  - Maskinvarumedveten optimering för Snapdragon-plattformar med intelligent arbetslastfördelning
  - Avancerade kvantiseringstekniker (INT8, INT16, blandad precision) för mobil distribution
  - Energieffektiv inferensoptimering för batteridrivna enheter och realtidsapplikationer
  - Fullständig installationsguide med konfiguration av QNN SDK och miljö
  - Praktiska exempel: konvertering från PyTorch till QNN, optimering med flera bakändar och generering av kontextbinärfiler
  - Avancerade användningsmönster: anpassad konfiguration av bakändar, dynamisk kvantisering och prestandaprofilering
  - Omfattande felsökningsavsnitt och communityresurser

- **Förbättrad struktur för Module04**:
  - Uppdaterade README.md så att den innehåller sju avsnitt i en stegvis ordning (var 6)
  - Lade till Qualcomm QNN i tabellen över prestandajämförelser (5–15 gånger högre hastighet, 50–80 % mindre minnesanvändning)
  - Omfattande läranderesultat för mobil AI-distribution och energieffektivisering

### Ändrat – dokumentationsuppdateringar för Module04
- **Förbättrad dokumentation av Microsoft Olive** (`Module04/03.MicrosoftOlive.md`):
  - Lade till ett omfattande avsnitt om ”Olive Recipes Repository” med över 100 färdiga optimeringsrecept
  - Detaljerad genomgång av modellfamiljer som stöds (Phi, Llama, Qwen, Gemma, Mistral, DeepSeek)
  - Praktiska exempel på anpassning av recept och bidrag från communityn
  - Utökade med prestandajämförelser och integreringsvägledning

- **Omordning av avsnitten i Module04**:
  - Apple MLX flyttades till avsnitt 5 (var avsnitt 6)
  - Syntes av arbetsflöde flyttades till avsnitt 6 (var avsnitt 7)  
  - Qualcomm QNN placerades i avsnitt 7 (specialiserad mobil/inriktning på edge)
  - Uppdaterade alla filreferenser och navigeringslänkar i enlighet med detta

### Åtgärdat – validering av Workshop-exempel
- **chat_bootstrapvalidering och reparation av .py**:
  - Åtgärdade en skadad importsats (`util.util.workshop_utils` → `util.workshop_utils`)
  - Skapade den saknade `__init__.py` i util-paketet för korrekt Python-modulupplösning
  - Installerade nödvändiga beroenden (openai, foundry-local-sdk) i conda-miljön
  - Validerade exempel körningar utan problem med både standardpromptar och anpassade promptar
  - Bekräftade integrationen med Foundry Local-tjänsten och inläsning av modeller (phi-4-mini med CUDA-optimering)

### Dokumentation – omfattande guideuppdateringar
- **Fullständig omstrukturering av Module04 README.md**:
  - Lade till Qualcomm QNN som ett viktigt optimeringsramverk vid sidan av OpenVINO, Olive och MLX
  - Uppdaterade kapitlets läranderesultat med mobil AI-distribution och energieffektivisering
  - Förbättrade prestandajämförelsetabellen med QNN-mätvärden och mobila/edge-användningsfall
  - Behöll en logisk progression från företagslösningar till plattformsspecifika optimeringar

- **Korsreferenser och navigering**:
  - Uppdaterade alla interna länkar och filreferenser för den nya avsnittsnumreringen
  - Utökade beskrivningen av arbetsflödessyntesen till att omfatta mobil-, dator- och molnmiljöer
  - Lade till omfattande resurslänkar till Qualcomms utvecklarekosystem

## 2025-10-08

### Tillagt – omfattande uppdatering av Workshop
- **Fullständig omskrivning av Workshop README.md**:
  - Lade till en omfattande introduktion som förklarar värdet med Edge AI (integritet, prestanda, kostnad)
  - Tog fram sex centrala lärandemål med detaljerade kompetenser
  - Lade till en tabell över läranderesultat med leveranser och kompetensmatris
  - Tog med ett avsnitt om karriärfärdigheter som är relevanta för branschen
  - Lade till en snabbstartsguide med förkunskapskrav och konfiguration i tre steg
  - Skapade resurstabeller för Python-exempel (8 filer med körtider)
  - Lade till en tabell över Jupyter-anteckningsböcker (8 anteckningsböcker med svårighetsgrader)
  - Skapade en dokumentationstabell (7 viktiga dokument med vägledning om när de ska användas)
  - Lade till rekommendationer för inlärningsvägar på olika kompetensnivåer

- **Infrastruktur för validering och testning av Workshop**:
  - Skapade `scripts/validate_samples.py` – omfattande valideringsverktyg för syntax, importer och bästa praxis
  - Skapade `scripts/test_samples.py` – smoketestprogram för alla Python-exempel
  - Lade till valideringsdokumentation i `scripts/README.md`

- **Omfattande dokumentation**:
  - Skapade `SAMPLES_UPDATE_SUMMARY.md` – detaljerad guide på över 400 rader som beskriver alla förbättringar
  - Skapade `UPDATE_COMPLETE.md` – sammanfattning av uppdateringens genomförande för ledningen
  - Skapade `QUICK_REFERENCE.md` – snabbguide för Workshop

### Ändrat – modernisering av Workshop-exempel i Python
- **Alla åtta Python-exempel uppdaterades med bästa praxis**:
  - Förbättrad felhantering med try-except-block runt alla I/O-operationer
  - Lade till typhintar och omfattande docstrings
  - Implementerade ett enhetligt [INFO]/[ERROR]/[RESULT] loggningsmönster
  - Skyddade valfria importer med installationsanvisningar
  - Förbättrade återkopplingen till användaren i alla exempel

- **session01/chat_bootstrap.py**:
  - Förbättrade klientinitieringen med omfattande felmeddelanden
  - Förbättrade felhanteringen för strömning med validering av segment
  - Lade till bättre undantagshantering när tjänsten inte är tillgänglig

- **session02/rag_pipeline.py**:
  - Lade till importskydd för sentence-transformers med installationsanvisningar
  - Förbättrade felhanteringen för inbäddnings- och genereringsåtgärder
  - Förbättrade utdataformateringen med strukturerade resultat

- **session02/rag_eval_ragas.py**:
  - Skyddade valfria importer (ragas, datasets) med användarvänliga felmeddelanden
  - Lade till felhantering för utvärderingsmått
  - Förbättrade utdataformateringen för utvärderingsresultat

- **session03/benchmark_oss_models.py**:
  - Implementerade smidig degradering (fortsätter vid modellfel)
  - Lade till detaljerad lägesrapportering och felhantering per modell
  - Förbättrade beräkningen av statistik med omfattande felåterställning

- **session04/model_compare.py**:
  - Lade till typhintar (Tuples-returtyper)
  - Förbättrade utdataformateringen med strukturerade JSON-resultat
  - Implementerade felhantering per modell med återställning

- **session05/agents_orchestrator.py**:
  - Förbättrade Agent.act() med omfattande docstrings
  - Lade till felhantering i pipelinen med loggning steg för steg
  - Förbättrade minneshantering och tillståndsspårning

- **session06/models_router.py**:
  - Förbättrade funktionsdokumentationen för alla routningskomponenter
  - Lade till detaljerad loggning i route() funktionen
  - Förbättrade testutdata med strukturerade resultat

- **session06/models_pipeline.py**:
  - Lade till felhantering i chatts() hjälpfunktion
  - Förbättrade pipelinen() med loggning av steg och lägesrapportering
  - Förbättrade main() med omfattande felåterställning

### Dokumentation – förbättrad Workshop-dokumentation
- Uppdaterade huvudfilen README.md med ett Workshop-avsnitt som lyfter fram den praktiska inlärningsvägen
- Utökade STUDY_GUIDE.md med ett omfattande Workshop-avsnitt som innehåller:
  - Lärandemål och fokusområden för studierna
  - Frågor för självbedömning
  - Praktiska övningar med tidsuppskattningar
  - Tidsfördelning för koncentrerade studier och deltidsstudier
  - Lade till Workshop i mallen för uppföljning av framsteg
- Uppdaterade guiden för tidsfördelning från 20 till 30 timmar (inklusive Workshop)
- Lade till beskrivningar av Workshop-exempel och läranderesultat i README

### Åtgärdat
- Åtgärdade inkonsekventa mönster för felhantering i Workshop-exemplen
- Åtgärdade importfel för valfria beroenden med korrekta skydd
- Korrigerade saknade typhintar i kritiska funktioner
- Åtgärdade bristande återkoppling till användaren i felsituationer
- Åtgärdade valideringsproblem med omfattande testinfrastruktur

---

## 2025-09-23

### Ändrat – omfattande modernisering av modul 08
- **Omfattande anpassning till mönstren i Microsoft Foundry-Local-lagringsplatsen**
  - Uppdaterade alla kodexempel så att de använder moderna `FoundryLocalManager` och OpenAI SDK-integrering
  - Ersatte föråldrade manuella `requests` anrop med korrekt SDK-användning
  - Anpassade implementeringsmönstren till officiell Microsoft-dokumentation och exempel

- **Modernisering av 05.AIPoweredAgents.md**:
  - Uppdaterade orkestreringen av flera agenter så att den använder moderna SDK-mönster
  - Förbättrade koordinatorimplementeringen med avancerade funktioner (återkopplingsloopar, prestandaövervakning)
  - Lade till omfattande felhantering och hälsokontroller för tjänster
  - Integrerade korrekta hänvisningar till lokala exempel (`samples/05/multi_agent_orchestration.ipynb`)
  - Uppdaterade exemplen på funktionsanrop så att de använder modern `tools` parameter i stället för föråldrad `functions`
  - Lade till produktionsklara mönster med övervakning och statistikspårning

- **06.ModelsAsTools.md helt omskriven**:
  - Ersatte det grundläggande verktygsregistret med en intelligent modellrouterimplementering
  - Lade till nyckelordsbaserat modellval för olika uppgiftstyper (allmänna, resonemang, kod, kreativitet)
  - Integrerade miljöbaserad konfiguration med flexibel modelltilldelning
  - Förbättrade med omfattande hälsokontroller av tjänster och felhantering
  - Lade till mönster för produktionsdistribution med begärandeövervakning och prestandaspårning
  - Anpassade till den lokala implementeringen i `samples/06/router.py` och `samples/06/model_router.ipynb`

- **Förbättringar av dokumentationsstrukturen**:
  - Lade till översiktsavsnitt som lyfter fram moderniseringen och SDK-anpassningen
  - Förbättrade med emojis och bättre formatering för ökad läsbarhet
  - Lade till korrekta hänvisningar till lokala exempelfiler i hela dokumentationen
  - Tog med produktionsklara implementeringsriktlinjer och bästa praxis

### Lade till
- Omfattande översiktsavsnitt i Module 08-filerna som lyfter fram modern SDK-integrering
- Arkitekturhöjdpunkter som visar avancerade funktioner (system med flera agenter, intelligent routning)
- Direkta hänvisningar till lokala implementeringsexempel för praktisk erfarenhet
- Riktlinjer för produktionsdistribution med mönster för övervakning och felhantering
- Interaktiva Jupyter-notebook-exempel med avancerade funktioner och prestandamätningar

### Åtgärdade
- Avvikelser mellan dokumentationen och de faktiska exempelimplementeringarna
- Föråldrade SDK-användningsmönster i hela Module 08
- Saknade hänvisningar till det omfattande lokala exempelbiblioteket
- Inkonsekventa implementeringsmetoder mellan olika avsnitt

---

## 2025-09-18

### Lade till
- Module 08: Microsoft Foundry Local – komplett verktygslåda för utvecklare
  - Sex sessioner: konfiguration, Azure AI Foundry-integrering, modeller med öppen källkod, banbrytande demonstrationer, agenter och modeller som verktyg
  - Körbara exempel under `Module08/samples/01`–`06` med instruktioner för Windows cmd
    - `01` Snabbchatt med REST (`chat_quickstart.py`)
    - `02` Snabbstart för SDK med OpenAI/stöd för Foundry Local och Azure OpenAI (`sdk_quickstart.py`)
    - `03` CLI-listning och prestandamätning (`list_and_bench.cmd`)
    - `04` Chainlit-demonstration (`app.py`)
    - `05` Orkestrering av flera agenter (`python -m samples.05.agents.coordinator`)
    - `06` Router för modeller som verktyg (`router.py`)
- Stöd för Azure OpenAI i SDK-exemplet för session 2 med konfiguration via miljövariabler
- `.vscode/settings.json` för att peka på `Module08/.venv` och förbättra Python-analysens upplösning
- `.env` med `PYTHONPATH` tips för VS Code/med Pylance-stöd i åtanke

### Ändrat
- Standardmodellen uppdaterad till `phi-4-mini` i dokumentationen och exemplen för Module 08; tog bort kvarvarande `phi-3.5` omnämnanden i Module 08
- Router (`Module08/samples/06/router.py`) förbättringar:
  - Identifiering av slutpunkt via `foundry service status` med regex-parsning
  - `/v1/models` hälsokontroll vid start
  - Miljökonfigurerbart modellregister (`GENERAL_MODEL`, `REASONING_MODEL`, `CODE_MODEL`, `TOOL_REGISTRY` JSON)
- Krav uppdaterade: `Module08/requirements.txt` inkluderar nu `openai` (tillsammans med `requests`, `chainlit`)
- Vägledningen för Chainlit-exemplet förtydligad och felsökningsinformation tillagd; importupplösning via arbetsyteinställningar

### Åtgärdade
- Löste importproblem:
  - Routern är inte längre beroende av en icke-existerande `utils` modul; funktionerna är infogade direkt
  - Koordinatorn använder relativ import (`from .specialists import ...`) och anropas via modulsökväg
  - VS Code/Pylance-konfiguration för att lösa `chainlit` och paketimporter
- Korrigerade ett mindre stavfel i `STUDY_GUIDE.md` och lade till täckning för Module 08

### Tog bort
- Raderade oanvända `Module08/infra/obs.py` och tog bort den tomma `infra/` katalogen; observabilitetsmönster behålls som valfria i dokumentationen

### Flyttade
- Samlade demonstrationerna för Module 08 under `Module08/samples` med mappar numrerade efter session
  - Flyttade Chainlit-appen till `samples/04`
  - Flyttade agenter till `samples/05` och lade till `__init__.py` filer för paketupplösning

### Dokumentation
- Dokumentationen för sessionerna i Module 08 och alla README-filer för exempel har kompletterats med Microsoft Learn- och betrodda leverantörsreferenser
- `Module08/README.md` uppdaterad med översikt över exempel, routerkonfiguration och valideringstips
- `Module07/README.md` Windows-avsnittet om Foundry Local validerat mot Learn-dokumentationen
- `STUDY_GUIDE.md` uppdaterad:
  - Lade till Module 08 i översikten, scheman och förloppsspåraren
  - Lade till ett omfattande referensavsnitt (Foundry Local, Azure AI, Olive, ONNX Runtime, OpenVINO, MLX, Llama.cpp, vLLM, Ollama, AI Toolkit, Windows ML)

---

## Historisk (sammanfattning)
- Kursarkitektur och moduler fastställda (Moduler 01–07)
- Iterativ modernisering av innehåll, standardisering av formatering och tillägg av fallstudier
- Utökad täckning av optimeringsramverk (Llama.cpp, Olive, OpenVINO, Apple MLX)

## Ej publicerat / Att göra (förslag)
- Valfria rökningstester per exempel för att verifiera tillgängligheten för Foundry Local
- Granska översättningarna så att de överensstämmer med modellreferenser (t.ex. `phi-4-mini`) där så är lämpligt
- Lägg till en minimal pyright-konfiguration om team föredrar strikt kontroll för hela arbetsytan

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->