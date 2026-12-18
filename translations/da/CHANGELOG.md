# Ændringslog

Alle bemærkelsesværdige ændringer i EdgeAI for Beginners dokumenteres her. Projektet bruger datobaserede poster og Keep a Changelog-stilen (Tilføjet, Ændret, Rettet, Fjernet, Dokumentation, Flyttet).

## 2026-12-13

### Ændret
- Migrerede Azure-cloud-eksempler fra det daterede `2024-08-01-preview` slutpunkt til den generelt tilgængelige Microsoft Foundry Models v1-API på `/openai/v1/`.
- Opdaterede minimumsversionen af Python OpenAI SDK til 3.68.0 på tværs af kursuskrav og installationseksempler.
- Dokumenterede, at Foundry Local er et GA-produkt, mens den aktuelle Python SDK-pakke stadig er Alpha på PyPI, og CLI stadig er Preview; kurset fastholder den seneste Python-pakkeversion, fordi der ikke er verificeret nogen GA-version af Python SDK.
- Opdaterede Workshop-afhængighedsversionerne til de nyeste udgivelser, der understøtter kursets minimumskrav på Python 3.11: datasets 5.2.0, NumPy 2.4.6, pandas 3.1.2, scikit-learn 1.9.1 og Rich 15.0.0. NumPy 2.5 og scikit-learn 1.10 kræver Python 3.12.
- Opdaterede Module08 `requests` versionen til 2.34.2.
- Migrerede Workshop Session 2 RAGAS-eksemplet og notesbogen fra de forældede `ragas.metrics` forekomster og `evaluate()` kald til `ragas.metrics.collections` med `llm_factory`.
- Opdaterede Module08-eksempel 10's LangChain- og Semantic Kernel-eksempler til LangChain 1.x `create_agent` og Semantic Kernels `async_client` og nøgleords `kernel.invoke` argumenter og hævede de tilsvarende minimumskrav til versioner.

### Fjernet
- Fjernede den forældede `asyncio` PyPI-backport fra Module08-eksemplerne 09 og 10; `asyncio` følger med Python.
- Fjernede den ubrugte `langchain-community` afhængighed fra Module08-eksempel 10.

## 2026-12-12

### Ændret
- Opdaterede Foundry Local CLI-eksemplerne til at bruge de aktuelle `foundry run`, `foundry server`, og model/cache-kommandoer.
- Præciserede, at Foundry Local tildeler en dynamisk port, og at eksemplerne skal bruge det slutpunkt, der vises af `foundry server status`.
- Fjernede udokumenterede påstande om samlet kursusvarighed og Phi Silicas ydeevne.
- Opdaterede vejledningen om Gemma og Qwen, så tilgængelige modelvægte adskilles fra licensvilkår, og henvisningerne går til de aktuelle modelkort.

### Rettet
- Rettede importmatchningen i Workshop-valideringsscriptet og en Python-syntaksfejl.
- Opdaterede Workshop-smoketestprogrammet, så eksempler køres som moduler, og aktuelle Foundry Local-statuskommandoer anvendes.
- Rettede Markdown CLI-linteren, så den tillader understøttede `foundry model info`, `download`, og `unload` kommandoer; genskabte deres engelske eksempler og tilføjede regressionstest.
- Opdaterede Chainlit-afhængigheden i Module08-chat-eksemplet til en aktuel, patchet udgivelse.

## 2025-10-30

### Tilføjet – omfattende forbedring af Module06 AI Agents
- **Integration af Microsoft Agent Framework** (`Module06/01.IntroduceAgent.md`):
  - Komplet afsnit om Microsoft Agent Framework til udvikling af produktionsklare agenter
  - Detaljerede integrationsmønstre med Foundry Local til edge-implementering
  - Eksempler på orkestrering af flere agenter med specialiserede SLM-modeller
  - Mønstre for virksomhedsimplementering med ressourcestyring og overvågning
  - Sikkerheds- og compliancefunktioner til edge-agentsystemer
  - Eksempler på implementering fra den virkelige verden (detailhandel, sundhedspleje, kundeservice)

- **Strategier for implementering af produktionsklare SLM-agenter**:
  - **Foundry Local**: Komplet dokumentation af edge-AI-runtime i virksomhedsklasse med installation, konfiguration og produktionsmønstre
  - **Ollama**: Forbedret fællesskabsorienteret implementering med omfattende overvågning og modeladministration
  - **VLLM**: Inferensmotor med høj ydeevne, avancerede optimeringsteknikker og virksomhedsfunktioner
  - Tjeklister til produktionsimplementering og sammenligningstabeller for alle tre platforme

- **Forbedring af edge-optimerede SLM-frameworks**:
  - **ONNX Runtime**: Nyt omfattende afsnit om implementering af SLM-agenter på tværs af platforme
  - Universelle implementeringsmønstre på tværs af Windows, Linux, macOS, iOS og Android
  - Muligheder for hardwareacceleration (CPU, GPU, NPU) med automatisk registrering
  - Produktionsklare funktioner og agentspecifikke optimeringer
  - Komplette implementeringseksempler med integration af Microsoft Agent Framework

- **Referencer og yderligere læsning**:
  - Omfattende ressourcebibliotek med over 100 autoritative kilder
  - Centrale forskningsartikler om AI-agenter og Small Language Models
  - Officiel dokumentation for alle større frameworks og værktøjer
  - Brancherapporter, markedsanalyser og tekniske benchmarks
  - Uddannelsesressourcer, konferencer og fællesskabsfora
  - Standarder, specifikationer og compliance-frameworks

### Ændret – modernisering af Module06-indhold
- **Forbedrede læringsmål**: Tilføjede mestring af Microsoft Agent Framework og muligheder for edge-implementering
- **Fokus på produktion**: Skiftede fra konceptuel vejledning til implementeringsklar vejledning med produktionseksempler
- **Kodeeksempler**: Opdaterede alle eksempler til moderne SDK-mønstre og bedste praksis
- **Arkitekturmønstre**: Tilføjede hierarkiske agentarkitekturer og koordinering mellem edge og cloud
- **Ydeevneoptimering**: Forbedret med anbefalinger til ressourcestyring og automatisk skalering

### Dokumentation – forbedring af Module06-strukturen
- **Omfattende dækning af Agent Framework**: Fra grundlæggende begreber til virksomhedsimplementering
- **Strategier for produktionsimplementering**: Komplette vejledninger til Foundry Local, Ollama og VLLM
- **Optimering på tværs af platforme**: Tilføjede ONNX Runtime til universel implementering
- **Ressourcebibliotek**: Omfattende referencer til videre læring og implementering

### Tilføjet – Module06 Model Context Protocol (MCP) Dokumentationsopdatering
- **Modernisering af MCP-introduktionen** (`Module06/03.IntroduceMCP.md`):
  - Opdateret med de nyeste MCP-specifikationer fra modelcontextprotocol.io (versionen fra 2025-06-18)
  - Tilføjede den officielle USB-C-analogi for standardiserede AI-applikationsforbindelser
  - Opdaterede arkitekturafsnittet med det officielle design i to lag (Datalag + transportlag)
  - Udvidede dokumentationen af grundlæggende primitiver med serverprimitiver (Værktøjer, ressourcer, prompts) og klientprimitiver (Sampling, indhentning af oplysninger, logføring)

- **Omfattende MCP-referencer og -ressourcer**:
  - Tilføjede **MCP for Beginners** link (https://aka.ms/mcp-for-beginners) 
  - Officiel MCP-dokumentation og -specifikationer (modelcontextprotocol.io)
  - Udviklingsressourcer, herunder MCP Inspector og referenceimplementeringer
  - Tekniske standarder (JSON-RPC 2.0, JSON Schema, OpenAPI, Server-Sent Events)


### Tilføjet – Module04 Qualcomm QNN-integration
- **Nyt afsnit 7: Qualcomm QNN Optimization Suite** (`Module04/05.QualcommQNN.md`):
  - Omfattende vejledning på over 400 linjer om Qualcomms samlede AI-inferensframework
  - Detaljeret gennemgang af heterogen databehandling (Hexagon NPU, Adreno GPU, Kryo CPU)
  - Hardwarebevidst optimering til Snapdragon-platforme med intelligent fordeling af arbejdsbelastning
  - Avancerede kvantiseringsmetoder (INT8, INT16, blandet præcision) til mobilimplementering
  - Strømeffektiv inferensoptimering til batteridrevne enheder og realtidsapplikationer
  - Komplet installationsvejledning med opsætning af QNN SDK og miljøkonfiguration
  - Praktiske eksempler: konvertering fra PyTorch til QNN, optimering med flere backends, generering af kontekstbinærfiler
  - Avancerede brugsmønstre: konfiguration af brugerdefinerede backends, dynamisk kvantisering, ydeevneprofilering
  - Omfattende afsnit om fejlfinding og ressourcer fra fællesskabet

- **Forbedret Module04-struktur**:
  - Opdaterede README.md til at omfatte 7 trinvise afsnit (var 6)
  - Tilføjede Qualcomm QNN til tabellen over ydeevnebenchmarks (5-15 gange højere hastighed, 50-80 % mindre hukommelsesforbrug)
  - Omfattende læringsudbytte for mobil AI-implementering og strømoptimering

### Ændret – dokumentationsopdateringer for Module04
- **Forbedring af Microsoft Olive-dokumentationen** (`Module04/03.MicrosoftOlive.md`):
  - Tilføjede det omfattende afsnit "Olive Recipes Repository" med over 100 forudbyggede optimeringsopskrifter
  - Detaljeret gennemgang af understøttede modelfamilier (Phi, Llama, Qwen, Gemma, Mistral, DeepSeek)
  - Praktiske brugseksempler på tilpasning af opskrifter og bidrag fra fællesskabet
  - Udvidet med ydeevnebenchmarks og integrationsvejledning

- **Omrokering af afsnit i Module04**:
  - Apple MLX flyttet til afsnit 5 (var afsnit 6)
  - Workflow Synthesis flyttet til afsnit 6 (var afsnit 7)  
  - Qualcomm QNN placeret som afsnit 7 (specialiseret til mobil/fokus på edge)
  - Opdaterede alle filreferencer og navigationslinks i overensstemmelse hermed

### Rettet – validering af Workshop-eksempler
- **chat_bootstrap.py-validering og -reparation**:
  - Rettede en ødelagt importinstruktion (`util.util.workshop_utils` → `util.workshop_utils`)
  - Oprettede den manglende `__init__.py` i util-pakken for korrekt Python-modulopløsning
  - Installerede de nødvendige afhængigheder (openai, foundry-local-sdk) i conda-miljøet
  - Validerede eksekvering af eksemplerne med både standardprompts og brugerdefinerede prompts
  - Bekræftede integration med Foundry Local-tjenesten og indlæsning af modeller (phi-4-mini med CUDA-optimering)

### Dokumentation – omfattende vejledningsopdateringer
- **Fuldstændig omstrukturering af Module04 README.md**:
  - Tilføjede Qualcomm QNN som vigtigt optimeringsframework på linje med OpenVINO, Olive og MLX
  - Opdaterede kapitlets læringsudbytte med mobil AI-implementering og strømoptimering
  - Forbedrede tabellen over ydeevnesammenligninger med QNN-målinger og mobile/edge-brugsscenarier
  - Bevarede en logisk rækkefølge fra virksomhedsløsninger til platformspecifikke optimeringer

- **Krydshenvisninger og navigation**:
  - Opdaterede alle interne links og filreferencer til de nye afsnitsnumre
  - Udvidede beskrivelsen af workflow-syntese, så den omfatter mobile miljøer, desktopmiljøer og cloudmiljøer
  - Tilføjede omfattende resourcelinks til Qualcomms udviklerøkosystem

## 2025-10-08

### Tilføjet – omfattende Workshop-opdatering
- **Fuldstændig omskrivning af Workshop README.md**:
  - Tilføjede en omfattende introduktion, der forklarer værdien af Edge AI (beskyttelse af personlige oplysninger, ydeevne, omkostninger)
  - Oprettede 6 centrale læringsmål med detaljerede kompetencer
  - Tilføjede en tabel over læringsudbytte med leverancer og kompetencematrix
  - Inkluderede et afsnit om karriereparate færdigheder med relevans for branchen
  - Tilføjede en hurtigstartvejledning med forudsætninger og opsætning i 3 trin
  - Oprettede ressourcetabeller til Python-eksempler (8 filer med køretider)
  - Tilføjede en tabel over Jupyter-notesbøger (8 notesbøger med sværhedsgrader)
  - Oprettede en dokumentationstabel (7 centrale dokumenter med vejledning om, hvornår de skal bruges)
  - Tilføjede anbefalinger til læringsforløb for forskellige færdighedsniveauer

- **Workshop-infrastruktur til validering og test**:
  - Oprettede `scripts/validate_samples.py` – omfattende valideringsværktøj til syntaks, importer og bedste praksis
  - Oprettede `scripts/test_samples.py` – smoketestprogram til alle Python-eksempler
  - Tilføjede valideringsdokumentation til `scripts/README.md`

- **Omfattende dokumentation**:
  - Oprettede `SAMPLES_UPDATE_SUMMARY.md` – detaljeret vejledning på over 400 linjer, der gennemgår alle forbedringer
  - Oprettede `UPDATE_COMPLETE.md` – ledelsesresumé af gennemførelsen af opdateringen
  - Oprettede `QUICK_REFERENCE.md` – hurtigreferencekort til Workshop

### Ændret – modernisering af Workshop-Python-eksempler
- **Opdaterede alle 8 Python-eksempler med bedste praksis**:
  - Forbedrede fejlhåndtering med try-except-blokke omkring alle I/O-operationer
  - Tilføjede typeangivelser og omfattende docstrings
  - Implementerede et ensartet [INFO]/[ERROR]/[RESULT] logningsmønster
  - Beskyttede valgfrie importer med installationsvejledning
  - Forbedrede brugerfeedbacken i alle eksempler

- **session01/chat_bootstrap.py**:
  - Forbedrede klientinitialisering med omfattende fejlmeddelelser
  - Forbedrede fejlhåndtering ved streaming med validering af chunks
  - Tilføjede bedre undtagelseshåndtering ved utilgængelige tjenester

- **session02/rag_pipeline.py**:
  - Tilføjede importbeskyttelser for sentence-transformers med installationsvejledning
  - Forbedrede fejlhåndtering for indlejrings- og genereringshandlinger
  - Forbedrede outputformatering med strukturerede resultater

- **session02/rag_eval_ragas.py**:
  - Beskyttede valgfrie importer (ragas, datasets) med brugervenlige fejlmeddelelser
  - Tilføjede fejlhåndtering for evalueringsmålinger
  - Forbedrede outputformateringen af evalueringsresultater

- **session03/benchmark_oss_models.py**:
  - Implementerede trinvis forringelse (fortsætter ved modelfejl)
  - Tilføjede detaljeret statusrapportering og fejlhåndtering for hver model
  - Forbedrede statistikberegning med omfattende fejlgendannelse

- **session04/model_compare.py**:
  - Tilføjede typeangivelser (Tuple-returtyper)
  - Forbedrede outputformatering med strukturerede JSON-resultater
  - Implementerede fejlhåndtering og gendannelse for hver model

- **session05/agents_orchestrator.py**:
  - Forbedrede Agent.act() med omfattende docstrings
  - Tilføjede fejlhåndtering i pipelinen med logføring for hvert trin
  - Forbedrede hukommelsesstyring og tilstandssporing

- **session06/models_router.py**:
  - Forbedrede funktionsdokumentation for alle routingkomponenter
  - Tilføjede detaljeret logføring i route() funktionen
  - Forbedrede testoutput med strukturerede resultater

- **session06/models_pipeline.py**:
  - Tilføjede fejlhåndtering til chat-() hjælpefunktionen
  - Forbedrede pipeline() med logføring af trin og statusrapportering
  - Forbedrede main() med omfattende fejlgendannelse

### Dokumentation – forbedring af Workshop-dokumentationen
- Opdaterede hovedfilen README.md med et Workshop-afsnit, der fremhæver et praktisk læringsforløb
- Udvidede STUDY_GUIDE.md med et omfattende Workshop-afsnit, der indeholder:
  - Læringsmål og fokusområder for studiet
  - Spørgsmål til selvevaluering
  - Praktiske øvelser med tidsestimater
  - Tidsfordeling til koncentrerede studier og deltidsstudier
  - Tilføjede Workshop til skabelonen til fremskridtssporing
- Opdaterede vejledningen om tidsfordeling fra 20 timer til 30 timer (inklusive Workshop)
- Tilføjede beskrivelser af Workshop-eksempler og læringsudbytte til README

### Rettet
- Løste uensartede mønstre for fejlhåndtering på tværs af Workshop-eksemplerne
- Rettede importfejl for valgfrie afhængigheder med korrekte beskyttelser
- Rettede manglende typeangivelser i kritiske funktioner
- Afhjælpede utilstrækkelig brugerfeedback i fejlsituationer
- Rettede valideringsproblemer med omfattende testinfrastruktur

---

## 2025-09-23

### Ændret – større modernisering af modul 08
- **Omfattende tilpasning til repository-mønstre for Microsoft Foundry-Local**
  - Opdaterede alle kodeeksempler til at bruge moderne `FoundryLocalManager` og OpenAI SDK-integration
  - Erstattede forældede manuelle `requests` kald med korrekt brug af SDK'et
  - Tilpassede implementeringsmønstre til officiel Microsoft-dokumentation og eksempler

- **Modernisering af 05.AIPoweredAgents.md**:
  - Opdaterede orkestrering af flere agenter til moderne SDK-mønstre
  - Forbedrede koordinatorimplementeringen med avancerede funktioner (feedbacksløjfer, ydeevneovervågning)
  - Tilføjede omfattende fejlhåndtering og kontrol af tjenestetilstand
  - Integrerede korrekte referencer til lokale eksempler (`samples/05/multi_agent_orchestration.ipynb`)
  - Opdaterede eksempler på funktionskald til at bruge moderne `tools` parameter i stedet for forældet `functions`
  - Tilføjede produktionsklare mønstre med overvågning og statistiksporing

- **06.ModelsAsTools.md fuldstændig omskrivning**:
  - Erstattede grundlæggende værktøjsregister med intelligent modelrouterimplementering
  - Tilføjede nøgleordsbaseret modelvalg til forskellige opgavetyper (generelt, ræsonnement, kode, kreativt)
  - Integrerede miljøbaseret konfiguration med fleksibel modeltilknytning
  - Forbedrede med omfattende overvågning af tjenestetilstand og fejlhåndtering
  - Tilføjede mønstre for produktionsudrulning med anmodningsovervågning og ydeevnesporing
  - Tilpassede til den lokale implementering i `samples/06/router.py` og `samples/06/model_router.ipynb`

- **Forbedringer af dokumentationsstrukturen**:
  - Tilføjede oversigtsafsnit, der fremhæver modernisering og SDK-tilpasning
  - Forbedrede med emojis og bedre formatering for øget læsbarhed
  - Tilføjede korrekte referencer til lokale eksempelfiler i hele dokumentationen
  - Inkluderede produktionsklar implementeringsvejledning og bedste praksis

### Tilføjet
- Omfattende oversigtsafsnit i modul 08-filer, der fremhæver moderne SDK-integration
- Arkitekturhøjdepunkter, der viser avancerede funktioner (systemer med flere agenter, intelligent routing)
- Direkte referencer til lokale eksempelimplementeringer til praktisk afprøvning
- Vejledning til produktionsudrulning med mønstre for overvågning og fejlhåndtering
- Interaktive Jupyter Notebook-eksempler med avancerede funktioner og benchmarks

### Rettet
- Uoverensstemmelser mellem dokumentationen og de faktiske eksempelimplementeringer
- Forældede mønstre for brug af SDK'et i hele modul 08
- Manglende referencer til det omfattende lokale eksempelbibliotek
- Uensartede implementeringstilgange på tværs af forskellige afsnit

---

## 2025-09-18

### Tilføjet
- Modul 08: Microsoft Foundry Local – komplet værktøjssæt til udviklere
  - Seks sessioner: opsætning, Azure AI Foundry-integration, open source-modeller, banebrydende demoer, agenter og modeller som værktøjer
  - Kørbare eksempler under `Module08/samples/01`–`06` med Windows cmd-instruktioner
    - `01` Hurtig REST-chat (`chat_quickstart.py`)
    - `02` Hurtigstart med SDK'et og OpenAI/Understøttelse af Foundry Local og Azure OpenAI (`sdk_quickstart.py`)
    - `03` CLI-liste og benchmark (`list_and_bench.cmd`)
    - `04` Chainlit-demo (`app.py`)
    - `05` Orkestrering af flere agenter (`python -m samples.05.agents.coordinator`)
    - `06` Router til modeller som værktøjer (`router.py`)
- Understøttelse af Azure OpenAI i SDK-eksemplet fra session 2 med konfiguration af miljøvariabler
- `.vscode/settings.json` til at pege på `Module08/.venv` og forbedre løsning af Python-analyse
- `.env` med `PYTHONPATH` tip til VS Code/Pylance-bevidsthed

### Ændret
- Standardmodellen opdateret til `phi-4-mini` på tværs af dokumenter og eksempler for modul 08; resterende `phi-3.5` omtaler i modul 08 fjernet
- Router (`Module08/samples/06/router.py`) forbedringer:
  - Opdagelse af endpoint via `foundry service status` med regex-parsing
  - `/v1/models` sundhedskontrol ved opstart
  - Miljøkonfigurerbart modelregister (`GENERAL_MODEL`, `REASONING_MODEL`, `CODE_MODEL`, `TOOL_REGISTRY` JSON)
- Afhængigheder opdateret: `Module08/requirements.txt` indeholder nu `openai` (sammen med `requests`, `chainlit`)
- Vejledningen til Chainlit-eksemplet præciseret, og der er tilføjet fejlfinding; importopløsning via arbejdsområdeindstillinger

### Rettet
- Løste importproblemer:
  - Routeren afhænger ikke længere af et ikke-eksisterende `utils` modul; funktionerne er indlejret
  - Koordinatoren bruger relativ import (`from .specialists import ...`) og startes via modulsti
  - VS Code/Pylance-konfiguration til at løse `chainlit` og pakkeimporter
- Rettede en mindre slåfejl i `STUDY_GUIDE.md` og tilføjede dækning af modul 08

### Fjernet
- Slettede ubenyttet `Module08/infra/obs.py` og fjernede den tomme `infra/` mappe; observabilitetsmønstre er bevaret som valgfrit indhold i dokumentationen

### Flyttet
- Samlede modul 08-demoer under `Module08/samples` med mapper nummereret efter session
  - Flyttede Chainlit-appen til `samples/04`
  - Flyttede agenter til `samples/05` og tilføjede `__init__.py` filer til pakkeopløsning

### Dokumenter
- Sessionsdokumentation for modul 08 og alle README-filer til eksempler beriget med Microsoft Learn- og betroede leverandørreferencer
- `Module08/README.md` opdateret med oversigt over eksempler, routerkonfiguration og valideringstips
- `Module07/README.md` Afsnittet om Windows Foundry Local valideret mod Learn-dokumentationen
- `STUDY_GUIDE.md` opdateret:
  - Tilføjede modul 08 til oversigt, tidsplaner og fremdriftssporing
  - Tilføjede omfattende afsnit med referencer (Foundry Local, Azure AI, Olive, ONNX Runtime, OpenVINO, MLX, Llama.cpp, vLLM, Ollama, AI Toolkit, Windows ML)

---

## Historisk (oversigt)
- Kursusarkitektur og moduler etableret (Moduler 01–07)
- Iterativ modernisering af indhold, standardisering af formatering og tilføjelse af casestudier
- Udvidet dækning af optimeringsrammer (Llama.cpp, Olive, OpenVINO, Apple MLX)

## Ikke udgivet / Backlog (forslag)
- Valgfrie smoke-tests pr. eksempel for at validere tilgængeligheden af Foundry Local
- Gennemgå oversættelserne, så de stemmer overens med modelreferencer (f.eks. `phi-4-mini`) hvor det er relevant
- Tilføj minimal pyright-konfiguration, hvis teams foretrækker strenghed på tværs af hele arbejdsområdet

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->