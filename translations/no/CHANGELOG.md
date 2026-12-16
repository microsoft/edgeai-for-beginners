# Endringslogg

Alle bemerkelsesverdige endringer i EdgeAI for Beginners dokumenteres her. Dette prosjektet bruker datobaserte oppføringer og Keep a Changelog-stilen (Lagt til, Endret, Rettet, Fjernet, Dokumentasjon, Flyttet).

## 2026-12-13

### Endret
- Migrerte Azure-skyeksempler fra det daterte `2024-08-01-preview` endepunktet til det allment tilgjengelige Microsoft Foundry Models v1-API-et på `/openai/v1/`.
- Oppdaterte minimumsversjonen for Python OpenAI SDK til 3.68.0 i kurskrav og installasjonseksempler.
- Dokumenterte at Foundry Local er et GA-produkt, mens den nåværende Python SDK-pakken fortsatt er Alpha på PyPI og CLI-et fortsatt er Preview; kurset beholder den nyeste Python-pakkeversjonen fordi ingen GA-utgivelse av Python SDK er bekreftet.
- Oppdaterte Workshop-avhengighetene til de nyeste versjonene som støtter kursets minimumskrav Python 3.11: datasets 5.2.0, NumPy 2.4.6, pandas 3.1.2, scikit-learn 1.9.1 og Rich 15.0.0. NumPy 2.5 og scikit-learn 1.10 krever Python 3.12.
- Oppdaterte Module08 `requests` versjonen til 2.34.2.
- Migrerte RAGAS-eksempelet og notatblokken for Workshop Session 2 fra de foreldede `ragas.metrics` instansene og `evaluate()` kallet til `ragas.metrics.collections` med `llm_factory`.
- Oppdaterte LangChain- og Semantic Kernel-eksemplene i Module08-eksempel 10 til LangChain 1.x `create_agent` og Semantic Kernels `async_client` og nøkkelord `kernel.invoke` argumenter, og hevet de tilsvarende minimumskravene.

### Fjernet
- Fjernet den foreldede `asyncio` PyPI-tilbakeporteringen fra Module08-eksempel 09 og 10; `asyncio` følger med Python.
- Fjernet den ubrukte `langchain-community` avhengigheten fra Module08-eksempel 10.

## 2026-12-12

### Endret
- Oppdaterte Foundry Local CLI-eksemplene til å bruke gjeldende `foundry run`, `foundry server`, og kommandoer for modell/hurtigbuffer.
- Presiserte at Foundry Local tildeler en dynamisk port, og at eksemplene bør bruke endepunktet som vises av `foundry server status`.
- Fjernet udokumenterte påstander om samlet kursvarighet og Phi Silica-ytelse.
- Oppdaterte veiledningen for Gemma og Qwen for å skille mellom tilgjengelige modellvekter og lisensvilkår, og for å vise til gjeldende modellkort.

### Rettet
- Korrigerte importtilpasningen i Workshop-valideringsskriptet og en Python-syntaksfeil.
- Oppdaterte Workshop-røyktestkjøreren slik at eksemplene kjøres som moduler og bruker gjeldende Foundry Local-statuskommandoer.
- Korrigerte Markdown CLI-linteren slik at den tillater støttede `foundry model info`, `download`, og `unload` kommandoer; gjenopprettet de engelske eksemplene og lagt til regresjonstester.
- Oppdaterte Chainlit-avhengigheten i Module08-chatteeksempelet til en gjeldende, korrigert utgivelse.

## 2025-10-30

### Lagt til – Omfattende forbedring av Module06 AI Agents
- **Integrering av Microsoft Agent Framework** (`Module06/01.IntroduceAgent.md`):
  - Fullstendig del om Microsoft Agent Framework for produksjonsklar agentutvikling
  - Detaljerte integreringsmønstre med Foundry Local for distribusjon ved kanten
  - Eksempler på orkestrering av flere agenter med spesialiserte SLM-modeller
  - Mønstre for bedriftsdistribusjon med ressursstyring og overvåking
  - Sikkerhets- og samsvarsfunksjoner for agentsystemer ved kanten
  - Eksempler på implementering fra virkeligheten (detaljhandel, helsevesen, kundeservice)

- **Strategier for produksjonsdistribusjon av SLM-agenter**:
  - **Foundry Local**: Fullstendig dokumentasjon av en bedriftsklar kant-AI-kjøretidsplattform, med installasjon, konfigurasjon og produksjonsmønstre
  - **Ollama**: Forbedret fellesskapsorientert distribusjon med omfattende overvåking og modelladministrasjon
  - **VLLM**: Høyytelses inferensmotor med avanserte optimaliseringsteknikker og bedriftsfunksjoner
  - Sjekklister for produksjonsdistribusjon og sammenligningstabeller for alle tre plattformene

- **Forbedring av kantoptimaliserte SLM-rammeverk**:
  - **ONNX Runtime**: Ny, omfattende del om distribusjon av SLM-agenter på tvers av plattformer
  - Universelle distribusjonsmønstre for Windows, Linux, macOS, iOS og Android
  - Alternativer for maskinvareakselerasjon (CPU, GPU, NPU) med automatisk gjenkjenning
  - Produksjonsklare funksjoner og agentspesifikke optimaliseringer
  - Fullstendige implementeringseksempler med integrering av Microsoft Agent Framework

- **Referanser og videre lesning**:
  - Omfattende ressursbibliotek med over 100 autoritative kilder
  - Sentrale forskningsartikler om AI-agenter og små språkmodeller
  - Offisiell dokumentasjon for alle større rammeverk og verktøy
  - Bransjerapporter, markedsanalyser og tekniske referansetester
  - Læringsressurser, konferanser og fellesskapsfora
  - Standarder, spesifikasjoner og rammeverk for samsvar

### Endret – Modernisering av Module06-innhold
- **Forbedrede læringsmål**: La til mestring av Microsoft Agent Framework og funksjoner for kantdistribusjon
- **Produksjonsfokus**: Gikk fra konseptuell veiledning til implementeringsklar veiledning med produksjonseksempler
- **Kodeeksempler**: Oppdaterte alle eksemplene til å bruke moderne SDK-mønstre og anbefalte fremgangsmåter
- **Arkitekturmønstre**: La til hierarkiske agentarkitekturer og koordinering mellom kanten og skyen
- **Ytelsesoptimalisering**: Forbedret med anbefalinger om ressursstyring og automatisk skalering

### Dokumentasjon – Forbedret struktur for Module06
- **Omfattende dekning av Agent Framework**: Fra grunnleggende konsepter til bedriftsdistribusjon
- **Strategier for produksjonsdistribusjon**: Fullstendige veiledninger for Foundry Local, Ollama og VLLM
- **Optimalisering på tvers av plattformer**: La til ONNX Runtime for universell distribusjon
- **Ressursbibliotek**: Omfattende referanser for videre læring og implementering

### Lagt til – Model Context Protocol for Module06 (MCP) Dokumentasjonsoppdatering
- **Modernisering av MCP-introduksjonen** (`Module06/03.IntroduceMCP.md`):
  - Oppdatert med de nyeste MCP-spesifikasjonene fra modelcontextprotocol.io (versjon fra 2025-06-18)
  - La til den offisielle USB-C-analogien for standardiserte tilkoblinger mellom AI-applikasjoner
  - Oppdaterte arkitekturdelen med den offisielle utformingen med to lag (Datalag + transportlag)
  - Utvidet dokumentasjonen av de grunnleggende primitiver med serverprimitiver (Verktøy, ressurser, forespørsler) og klientprimitiver (Sampling, innhenting av informasjon, logging)

- **Omfattende MCP-referanser og ressurser**:
  - La til **MCP for Beginners** lenke (https://aka.ms/mcp-for-beginners) 
  - Offisiell MCP-dokumentasjon og spesifikasjoner (modelcontextprotocol.io)
  - Utviklingsressurser, inkludert MCP Inspector og referanseimplementeringer
  - Tekniske standarder (JSON-RPC 2.0, JSON Schema, OpenAPI, Server-Sent Events)


### Lagt til – Qualcomm QNN-integrering i Module04
- **Ny del 7: Qualcomm QNN Optimization Suite** (`Module04/05.QualcommQNN.md`):
  - Omfattende veiledning på over 400 linjer om Qualcomms enhetlige rammeverk for AI-inferens
  - Detaljert dekning av heterogen databehandling (Hexagon NPU, Adreno GPU, Kryo CPU)
  - Maskinvarebevisst optimalisering for Snapdragon-plattformer med intelligent arbeidsfordeling
  - Avanserte kvantiseringsteknikker (INT8, INT16, blandet presisjon) for mobilutrulling
  - Strømeffektiv optimalisering av inferens for batteridrevne enheter og sanntidsapplikasjoner
  - Fullstendig installasjonsveiledning med oppsett av QNN SDK og konfigurasjon av miljøet
  - Praktiske eksempler: konvertering fra PyTorch til QNN, optimalisering med flere bakender, generering av kontekstbinærfiler
  - Avanserte bruksmønstre: egendefinert konfigurasjon av bakender, dynamisk kvantisering, ytelsesprofilering
  - Omfattende feilsøkingsdel og ressurser fra fellesskapet

- **Forbedret struktur for Module04**:
  - Oppdaterte README.md til å omfatte 7 trinnvise deler (var 6)
  - La til Qualcomm QNN i ytelsesreferansetabellen (5–15 ganger høyere hastighet, 50–80 % mindre minnebruk)
  - Omfattende læringsutbytte for distribusjon av mobil-AI og optimalisering av strømforbruk

### Endret – Dokumentasjonsoppdateringer for Module04
- **Forbedring av Microsoft Olive-dokumentasjonen** (`Module04/03.MicrosoftOlive.md`):
  - La til en omfattende del om «Olive Recipes Repository» med over 100 forhåndsbygde optimaliseringsoppskrifter
  - Detaljert dekning av støttede modellfamilier (Phi, Llama, Qwen, Gemma, Mistral, DeepSeek)
  - Praktiske brukseksempler for tilpasning av oppskrifter og bidrag fra fellesskapet
  - Utvidet med ytelsesreferansetester og veiledning for integrering

- **Omorganisering av delene i Module04**:
  - Apple MLX flyttet til del 5 (var del 6)
  - Workflow Synthesis flyttet til del 6 (var del 7)  
  - Qualcomm QNN plassert som del 7 (spesialisert for mobil/fokus på kantmiljøer)
  - Oppdaterte alle filreferanser og navigasjonslenker tilsvarende

### Rettet – Validering av Workshop-eksempler
- **chat_bootstrapvalidering og reparasjon av .py**:
  - Rettet en ødelagt importsetning (`util.util.workshop_utils` → `util.workshop_utils`)
  - Opprettet manglende `__init__.py` i util-pakken for korrekt oppløsning av Python-moduler
  - Installerte nødvendige avhengigheter (openai, foundry-local-sdk) i conda-miljøet
  - Validerte kjøring av eksemplene med både standardforespørsler og egendefinerte forespørsler
  - Bekreftet integrering med Foundry Local-tjenesten og lasting av modeller (phi-4-mini med CUDA-optimalisering)

### Dokumentasjon – Omfattende veiledningsoppdateringer
- **Fullstendig omstrukturering av README.md for Module04**:
  - La til Qualcomm QNN som et viktig optimaliseringsrammeverk ved siden av OpenVINO, Olive og MLX
  - Oppdaterte læringsutbyttet for kapitlet med mobil AI-distribusjon og optimalisering av strømforbruk
  - Forbedret ytelsessammenligningstabell med QNN-målinger og/bruksområder ved kanten
  - Beholdt en logisk progresjon fra bedriftsløsninger til plattformspesifikke optimaliseringer

- **Kryssreferanser og navigasjon**:
  - Oppdaterte alle interne lenker og filreferanser i henhold til den nye nummereringen av delene
  - Utvidet beskrivelsen av Workflow Synthesis til å omfatte mobil-, skrivebords- og skymiljøer
  - La til omfattende ressurslenker for Qualcomms utviklerøkosystem

## 2025-10-08

### Lagt til – Omfattende oppdatering av Workshop
- **Fullstendig omskriving av Workshop README.md**:
  - La til en omfattende introduksjon som forklarer verdiforslaget til Edge AI (personvern, ytelse, kostnader)
  - Utarbeidet 6 sentrale læringsmål med detaljerte kompetansebeskrivelser
  - La til en tabell over læringsutbytte med leveranser og kompetansematrise
  - Inkluderte en del om karriereklare ferdigheter for relevans i bransjen
  - La til en hurtigstartveiledning med forutsetninger og oppsett i tre trinn
  - Opprettet ressurstabeller for Python-eksempler (8 filer med kjøretider)
  - La til en tabell over Jupyter-notatbøker (8 notatbøker med vanskelighetsgrader)
  - Opprettet en dokumentasjonstabell (7 viktige dokumenter med veiledning om når de bør brukes)
  - La til anbefalinger for læringsløp på ulike ferdighetsnivåer

- **Infrastruktur for validering og testing av Workshop**:
  - Opprettet `scripts/validate_samples.py` – Omfattende valideringsverktøy for syntaks, importer og anbefalte fremgangsmåter
  - Opprettet `scripts/test_samples.py` – Røyktestkjører for alle Python-eksemplene
  - La til valideringsdokumentasjon i `scripts/README.md`

- **Omfattende dokumentasjon**:
  - Opprettet `SAMPLES_UPDATE_SUMMARY.md` – Detaljert veiledning på over 400 linjer som dekker alle forbedringene
  - Opprettet `UPDATE_COMPLETE.md` – Sammendrag for ledelsen av fullførte oppdateringer
  - Opprettet `QUICK_REFERENCE.md` – Hurtigreferansekort for Workshop

### Endret – Modernisering av Python-eksemplene i Workshop
- **Alle de 8 Python-eksemplene oppdatert med anbefalte fremgangsmåter**:
  - Forbedret feilhåndtering med try-except-blokker rundt alle I/O-operasjoner/O-operasjoner
  - La til typehint og omfattende docstringer
  - Implementerte et konsekvent [INFO]/[ERROR]/[RESULT] loggingsmønster
  - Beskyttet valgfrie importer med installasjonstips
  - Forbedret tilbakemelding til brukeren i alle eksemplene

- **session01/chat_bootstrap.py**:
  - Forbedret klientinitialisering med omfattende feilmeldinger
  - Forbedret feilhåndtering for strømming med validering av deler
  - La til bedre unntakshåndtering når tjenesten ikke er tilgjengelig

- **session02/rag_pipeline.py**:
  - La til importkontroller for sentence-transformers med installasjonstips
  - Forbedret feilhåndtering for operasjoner med innebygginger og generering
  - Forbedret formatering av utdata med strukturerte resultater

- **session02/rag_eval_ragas.py**:
  - Beskyttet valgfrie importer (ragas, datasets) med brukervennlige feilmeldinger
  - La til feilhåndtering for evalueringsmålinger
  - Forbedret formatering av utdata for evalueringsresultater

- **session03/benchmark_oss_models.py**:
  - Implementerte elegant degradering (fortsetter ved modellfeil)
  - La til detaljert fremdriftsrapportering og feilhåndtering per modell
  - Forbedret beregning av statistikk med omfattende gjenoppretting etter feil

- **session04/model_compare.py**:
  - La til typehint (returtyper av typen Tuple)
  - Forbedret formatering av utdata med strukturerte JSON-resultater
  - Implementerte feilhåndtering per modell med gjenoppretting

- **session05/agents_orchestrator.py**:
  - Forbedret Agent.act() med omfattende docstringer
  - La til feilhåndtering i pipelinen med logging for hvert trinn
  - Forbedret minneadministrasjon og tilstandssporing

- **session06/models_router.py**:
  - Forbedret funksjonsdokumentasjonen for alle rutingskomponenter
  - La til detaljert logging i route() funksjonen
  - Forbedret testutdata med strukturerte resultater

- **session06/models_pipeline.py**:
  - La til feilhåndtering i chat-() hjelpefunksjonen
  - Forbedret pipeline() med logging av trinn og fremdriftsrapportering
  - Forbedret main() med omfattende gjenoppretting etter feil

### Dokumentasjon – Forbedring av Workshop-dokumentasjonen
- Oppdaterte hovedfilen README.md med en Workshop-del som fremhever en praktisk læringssti
- Forbedret STUDY_GUIDE.md med en omfattende Workshop-del som omfatter:
  - Læringsmål og fokusområder for studiene
  - Spørsmål til egenvurdering
  - Praktiske øvelser med tidsanslag
  - Tidsfordeling for konsentrert studium og deltidsstudium
  - La til Workshop i malen for fremdriftssporing
- Oppdaterte veiledningen for tidsfordeling fra 20 timer til 30 timer (inkludert Workshop)
- La til beskrivelser av Workshop-eksemplene og læringsutbytte i README

### Rettet
- Løste inkonsekvente mønstre for feilhåndtering på tvers av Workshop-eksemplene
- Rettet importfeil for valgfrie avhengigheter med riktige kontroller
- Korrigerte manglende typehint i kritiske funksjoner
- Løste mangelfull tilbakemelding til brukeren i feilsituasjoner
- Rettet valideringsproblemer med en omfattende testinfrastruktur

---

## 2025-09-23

### Endret – større modernisering av modul 08
- **Omfattende tilpasning til mønstrene i Microsoft Foundry-Local-repositoriet**
  - Oppdaterte alle kodeeksempler til å bruke moderne `FoundryLocalManager` og OpenAI SDK-integrasjon
  - Erstattet utdaterte manuelle `requests` kall med korrekt bruk av SDK-et
  - Tilpasset implementasjonsmønstre til offisiell Microsoft-dokumentasjon og eksempler

- **Modernisering av 05.AIPoweredAgents.md**:
  - Oppdaterte orkestrering av flere agenter til å bruke moderne SDK-mønstre
  - Forbedret koordinatorimplementasjonen med avanserte funksjoner (tilbakemeldingssløyfer, ytelsesovervåking)
  - La til omfattende feilhåndtering og kontroll av tjenestetilstand
  - Integrerte relevante referanser til lokale eksempler (`samples/05/multi_agent_orchestration.ipynb`)
  - Oppdaterte eksempler på funksjonskall til å bruke moderne `tools` parameter i stedet for den utdaterte `functions`
  - La til produksjonsklare mønstre med overvåking og statistikksporing

- **Fullstendig omskriving av 06.ModelsAsTools.md**:
  - Erstattet grunnleggende verktøyregister med en intelligent modellruter
  - La til nøkkelordbasert modellvalg for ulike oppgavetyper (generelt, resonnering, kode, kreativt)
  - Integrerte miljøbasert konfigurasjon med fleksibel modelltilordning
  - Forbedret med omfattende overvåking av tjenestetilstand og feilhåndtering
  - La til mønstre for produksjonsutrulling med forespørselsovervåking og ytelsessporing
  - Tilpasset den lokale implementasjonen i `samples/06/router.py` og `samples/06/model_router.ipynb`

- **Forbedringer av dokumentasjonsstrukturen**:
  - La til oversiktsavsnitt som fremhever modernisering og tilpasning til SDK-et
  - Forbedret med emojier og bedre formatering for økt lesbarhet
  - La til relevante referanser til lokale eksempelfiler i hele dokumentasjonen
  - La til veiledning og anbefalte fremgangsmåter for produksjonsklare implementasjoner

### La til
- omfattende oversiktsavsnitt i modul 08-filene som fremhever moderne SDK-integrasjon
- arkitekturhøydepunkter som viser avanserte funksjoner (systemer med flere agenter, intelligent ruting)
- Direkte referanser til lokale eksempelimplementasjoner for praktisk utprøving
- Veiledning for produksjonsutrulling med mønstre for overvåking og feilhåndtering
- Interaktive Jupyter-notebook-eksempler med avanserte funksjoner og ytelsesmålinger

### Rettet
- avvik mellom dokumentasjonen og de faktiske eksempelimplementasjonene
- Utdaterte bruksmønstre for SDK-et i hele modul 08
- Manglende referanser til det omfattende lokale eksempelbiblioteket
- Ulike implementasjonstilnærminger på tvers av seksjonene

---

## 2025-09-18

### La til
- Modul 08: Microsoft Foundry Local – komplett utviklerverktøykasse
  - Seks økter: oppsett, integrasjon med Azure AI Foundry, åpen kildekode-modeller, banebrytende demoer, agenter og modeller som verktøy
  - Kjørbare eksempler under `Module08/samples/01`–`06` med instruksjoner for Windows cmd
    - `01` rask REST-chat (`chat_quickstart.py`)
    - `02` hurtigstart for SDK med OpenAI/støtte for Foundry Local og Azure OpenAI (`sdk_quickstart.py`)
    - `03` CLI-kommandoer for listevisning og ytelsesmåling (`list_and_bench.cmd`)
    - `04` Chainlit-demo (`app.py`)
    - `05` orkestrering av flere agenter (`python -m samples.05.agents.coordinator`)
    - `06` ruter for modeller som verktøy (`router.py`)
- Støtte for Azure OpenAI i SDK-eksempelet for økt 2, med konfigurasjon av miljøvariabler
- `.vscode/settings.json` for å peke på `Module08/.venv` og forbedre oppløsningen av Python-analyse
- `.env` med `PYTHONPATH` hint for VS Code/støtte for Pylance

### Endret
- Standardmodellen er endret til `phi-4-mini` i dokumentasjonen og eksemplene for modul 08; fjernet gjenværende `phi-3.5` omtaler i modul 08
- Forbedringer av ruteren (`Module08/samples/06/router.py`) forbedringer:
  - Oppdagelse av endepunkter via `foundry service status` med parsing av regulære uttrykk
  - `/v1/models` helsesjekk ved oppstart
  - Miljøkonfigurerbart modellregister (`GENERAL_MODEL`, `REASONING_MODEL`, `CODE_MODEL`, `TOOL_REGISTRY` JSON)
- Kravene er oppdatert: `Module08/requirements.txt` inneholder nå `openai` (i tillegg til `requests`, `chainlit`)
- Veiledningen for Chainlit-eksempelet er tydeliggjort, og feilsøking er lagt til; importoppløsning via arbeidsområdeinnstillinger

### Rettet
- Løste importproblemer:
  - Ruteren er ikke lenger avhengig av en ikke-eksisterende `utils` modul; funksjonene er lagt inn direkte
  - Koordinatoren bruker relativ import (`from .specialists import ...`) og startes via modulbanen
  - VS Code/Pylance-konfigurasjon for å løse `chainlit` og pakkeimporter
- Rettet en mindre skrivefeil i `STUDY_GUIDE.md` og la til dekning for modul 08

### Fjernet
- Slettet ubrukt `Module08/infra/obs.py` og fjernet den tomme `infra/` katalogen; mønstre for observerbarhet er fortsatt med som valgfrie i dokumentasjonen

### Flyttet
- Samlet modul 08-demoene under `Module08/samples` med mapper nummerert etter økt
  - Flyttet Chainlit-appen til `samples/04`
  - Flyttet agentene til `samples/05` og la til `__init__.py` filer for pakkeoppløsning

### Dokumentasjon
- Dokumentasjonen for modul 08-øktene og alle eksemplenes README-filer er utvidet med Microsoft Learn og referanser fra pålitelige leverandører
- `Module08/README.md` oppdatert med en oversikt over eksemplene, ruterkonfigurasjon og valideringstips
- `Module07/README.md` Windows-delen om Foundry Local er kontrollert mot Learn-dokumentasjonen
- `STUDY_GUIDE.md` oppdatert:
  - La til modul 08 i oversikten, tidsplanene og fremdriftssporingen
  - La til en omfattende referansedel (Foundry Local, Azure AI, Olive, ONNX Runtime, OpenVINO, MLX, Llama.cpp, vLLM, Ollama, AI Toolkit, Windows ML)

---

## Historisk (sammendrag)
- Kursarkitektur og moduler etablert (Modul 01–07)
- Iterativ modernisering av innhold, standardisering av formatering og nye casestudier
- Utvidet dekning av optimaliseringsrammeverk (Llama.cpp, Olive, OpenVINO, Apple MLX)

## Ikke utgitt / Etterslep (forslag)
- Valgfrie røyktester per eksempel for å validere tilgjengeligheten til Foundry Local
- Gjennomgå oversettelsene for å tilpasse modellreferansene (f.eks. `phi-4-mini`) der det er relevant
- Legg til minimal pyright-konfigurasjon hvis team foretrekker streng kontroll for hele arbeidsområdet

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->