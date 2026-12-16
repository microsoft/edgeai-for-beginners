# Wijzigingslogboek

Alle opmerkelijke wijzigingen in EdgeAI for Beginners worden hier gedocumenteerd. Dit project gebruikt vermeldingen op basis van datums en de stijl van Keep a Changelog (Toegevoegd, Gewijzigd, Opgelost, Verwijderd, Documentatie, Verplaatst).

## 2026-12-13

### Gewijzigd
- De Azure-cloudvoorbeelden gemigreerd van het gedateerde `2024-08-01-preview` -eindpunt naar de algemeen beschikbare Microsoft Foundry Models v1-API op `/openai/v1/`.
- De minimumversie van de Python OpenAI SDK bijgewerkt naar 3.68.0 in de cursusvereisten en installatievoorbeelden.
- Gedocumenteerd dat Foundry Local een GA-product is, terwijl het huidige Python SDK-pakket op PyPI nog Alpha is en de CLI Preview blijft; de cursus behoudt de nieuwste Python-pakketversie omdat er geen GA-versie van de Python-SDK is bevestigd.
- De Workshop-afhankelijkheidsversies bijgewerkt naar de nieuwste releases die de minimale Python-versie 3.11 van de cursus ondersteunen: datasets 5.2.0, NumPy 2.4.6, pandas 3.1.2, scikit-learn 1.9.1 en Rich 15.0.0. NumPy 2.5 en scikit-learn 1.10 vereisen Python 3.12.
- De `requests` -versiepin van Module08 bijgewerkt naar 2.34.2.
- Het RAGAS-voorbeeld en notebook van Workshop-sessie 2 gemigreerd van de verouderde `ragas.metrics` -instanties en de `evaluate()` -aanroep naar `ragas.metrics.collections` met `llm_factory`.
- De voorbeelden van LangChain en Semantic Kernel in sample 10 van Module08 bijgewerkt naar LangChain 1.x `create_agent` en de `async_client` - en keyword `kernel.invoke` -argumenten van Semantic Kernel; ook de overeenkomstige minimale vereiste versies verhoogd.

### Verwijderd
- De verouderde `asyncio` PyPI-backport verwijderd uit samples 09 en 10 van Module08; `asyncio` wordt met Python meegeleverd.
- De ongebruikte `langchain-community` afhankelijkheid verwijderd uit sample 10 van Module08.

## 2026-12-12

### Gewijzigd
- De voorbeelden van de Foundry Local CLI bijgewerkt met de huidige `foundry run`, `foundry server`- en model/cache-opdrachten.
- Verduidelijkt dat Foundry Local een dynamische poort toewijst en dat samples het eindpunt moeten gebruiken dat wordt weergegeven door `foundry server status`.
- Niet-onderbouwde beweringen over de totale cursusduur en de prestaties van Phi Silica verwijderd.
- De richtlijnen voor Gemma en Qwen bijgewerkt om beschikbare modelgewichten te onderscheiden van licentievoorwaarden en te verwijzen naar actuele modelkaarten.

### Opgelost
- De importovereenkomst in het Workshop-validatiescript en een Python-syntaxisfout gecorrigeerd.
- De Workshop-smokerunner bijgewerkt zodat samples als modules worden uitgevoerd en de huidige statusopdrachten van Foundry Local worden gebruikt.
- De Markdown-CLI-linter gecorrigeerd zodat ondersteunde `foundry model info`, `download`- en `unload` -opdrachten worden toegestaan; de Engelse voorbeelden ervan hersteld en regressietests toegevoegd.
- De Chainlit-afhankelijkheid van het Module08-chatvoorbeeld bijgewerkt naar een actuele, gepatchte release.

## 2025-10-30

### Toegevoegd - uitgebreide verbetering van AI-agents in Module06
- **Integratie van Microsoft Agent Framework** (`Module06/01.IntroduceAgent.md`):
  - Volledig onderdeel over Microsoft Agent Framework voor de ontwikkeling van productieklare agents
  - Gedetailleerde integratiepatronen met Foundry Local voor edge-implementatie
  - Voorbeelden van orkestratie met meerdere agents en gespecialiseerde SLM-modellen
  - Patronen voor bedrijfsimplementatie met resourcebeheer en monitoring
  - Beveiligings- en nalevingsfuncties voor edge-agentsystemen
  - Praktijkvoorbeelden van implementaties (detailhandel, gezondheidszorg, klantenservice)

- **Strategieën voor de implementatie van SLM-agents in productie**:
  - **Foundry Local**: Volledige documentatie van een edge-AI-runtime op bedrijfsniveau, met installatie, configuratie en productiepatronen
  - **Ollama**: Verbeterde, op de community gerichte implementatie met uitgebreide monitoring en modelbeheer
  - **VLLM**: Inferentie-engine met hoge prestaties, geavanceerde optimalisatietechnieken en bedrijfsfuncties
  - Checklists voor productie-implementaties en vergelijkingstabellen voor alle drie platforms

- **Verbeteringen aan edge-geoptimaliseerde SLM-frameworks**:
  - **ONNX Runtime**: Nieuw, uitgebreid onderdeel voor cross-platformimplementatie van SLM-agents
  - Universele implementatiepatronen voor Windows, Linux, macOS, iOS en Android
  - Opties voor hardwareversnelling (CPU, GPU, NPU) met automatische detectie
  - Productieklare functies en agentspecifieke optimalisaties
  - Volledige implementatievoorbeelden met integratie van Microsoft Agent Framework

- **Referenties en verdere lectuur**:
  - Uitgebreide bronnenbibliotheek met meer dan 100 gezaghebbende bronnen
  - Belangrijke onderzoeksartikelen over AI-agents en Small Language Models
  - Officiële documentatie voor alle belangrijke frameworks en tools
  - Industrieverslagen, marktanalyse en technische benchmarks
  - Educatieve bronnen, conferenties en communityforums
  - Normen, specificaties en nalevingsframeworks

### Gewijzigd - modernisering van Module06-inhoud
- **Verbeterde leerdoelen**: Beheersing van Microsoft Agent Framework en mogelijkheden voor edge-implementatie toegevoegd
- **Focus op productie**: De focus verschoven van conceptuele uitleg naar implementatieklare richtlijnen met productievoorbeelden
- **Codevoorbeelden**: Alle voorbeelden bijgewerkt met moderne SDK-patronen en aanbevolen werkwijzen
- **Architectuurpatronen**: Hiërarchische agentarchitecturen en coördinatie tussen edge en cloud toegevoegd
- **Prestatieoptimalisatie**: Uitgebreid met aanbevelingen voor resourcebeheer en automatisch schalen

### Documentatie - verbeterde structuur van Module06
- **Uitgebreide dekking van Agent Framework**: Van basisbegrippen tot bedrijfsimplementatie
- **Strategieën voor productie-implementatie**: Volledige handleidingen voor Foundry Local, Ollama en VLLM
- **Cross-platformoptimalisatie**: ONNX Runtime toegevoegd voor universele implementatie
- **Bronnenbibliotheek**: Uitgebreide referenties om verder te leren en implementeren

### Toegevoegd - Model Context Protocol van Module06 (MCP) documentatie-update
- **Modernisering van de MCP-introductie** (`Module06/03.IntroduceMCP.md`):
  - Bijgewerkt met de nieuwste MCP-specificaties van modelcontextprotocol.io (versie van 2025-06-18)
  - Officiële USB-C-analogie toegevoegd voor gestandaardiseerde verbindingen tussen AI-applicaties
  - Architectuurgedeelte bijgewerkt met het officiële ontwerp met twee lagen (Gegevenslaag + transportlaag)
  - Documentatie van kernprimitieven uitgebreid met serverprimitieven (Tools, Resources, Prompts) en clientprimitieven (Sampling, Elicitation, Logging)

- **Uitgebreide MCP-referenties en -bronnen**:
  - Toegevoegd: **MCP voor beginners** koppeling (https://aka.ms/mcp-for-beginners) 
  - Officiële MCP-documentatie en -specificaties (modelcontextprotocol.io)
  - Ontwikkelbronnen, waaronder MCP Inspector en referentie-implementaties
  - Technische standaarden (JSON-RPC 2.0, JSON Schema, OpenAPI, Server-Sent Events)


### Toegevoegd - Qualcomm QNN-integratie in Module04
- **Nieuwe sectie 7: Qualcomm QNN Optimization Suite** (`Module04/05.QualcommQNN.md`):
  - Uitgebreide handleiding van meer dan 400 regels over Qualcomms uniforme AI-inferentieframework
  - Gedetailleerde uitleg over heterogeen computergebruik (Hexagon NPU, Adreno GPU, Kryo CPU)
  - Hardwarebewuste optimalisatie voor Snapdragon-platforms met intelligente verdeling van werklasten
  - Geavanceerde kwantisatietechnieken (INT8, INT16, mixed precision) voor mobiele implementatie
  - Energiezuinige inferentieoptimalisatie voor apparaten op batterijen en realtime toepassingen
  - Volledige installatiehandleiding met configuratie van de QNN SDK en de omgeving
  - Praktische voorbeelden: conversie van PyTorch naar QNN, optimalisatie voor meerdere back-ends en generatie van contextbinaire bestanden
  - Geavanceerde gebruikspatronen: aangepaste back-endconfiguratie, dynamische kwantisatie en prestatieprofilering
  - Uitgebreid gedeelte over probleemoplossing en communitybronnen

- **Structuur van Module04 verbeterd**:
  - README.md bijgewerkt met 7 opeenvolgende secties (waren er 6)
  - Qualcomm QNN toegevoegd aan de tabel met prestatiebenchmarks (5-15x hogere snelheid, 50-80% minder geheugengebruik)
  - Uitgebreide leerresultaten voor mobiele AI-implementatie en energieoptimalisatie

### Gewijzigd - documentatie-updates voor Module04
- **Documentatie over Microsoft Olive uitgebreid** (`Module04/03.MicrosoftOlive.md`):
  - Uitgebreid onderdeel "Olive Recipes Repository" toegevoegd over meer dan 100 vooraf gemaakte optimalisatierecepten
  - Gedetailleerde uitleg over ondersteunde modelfamilies (Phi, Llama, Qwen, Gemma, Mistral, DeepSeek)
  - Praktische voorbeelden voor het aanpassen van recepten en bijdragen van de community
  - Uitgebreid met prestatiebenchmarks en integratierichtlijnen

- **Secties in Module04 opnieuw gerangschikt**:
  - Apple MLX verplaatst naar sectie 5 (was sectie 6)
  - Workflow Synthesis verplaatst naar sectie 6 (was sectie 7)  
  - Qualcomm QNN geplaatst als sectie 7 (gespecialiseerde mobiele/focus op edge)
  - Alle bestandsverwijzingen en navigatiekoppelingen dienovereenkomstig bijgewerkt

### Opgelost - validatie van Workshop-samples
- **chat_bootstrap.py-validatie en -reparatie**:
  - Beschadigde importinstructie hersteld (`util.util.workshop_utils` → `util.workshop_utils`)
  - Ontbrekende `__init__.py` aangemaakt in het util-pakket voor correcte resolutie van Python-modules
  - Vereiste afhankelijkheden geïnstalleerd (openai, foundry-local-sdk) in de conda-omgeving
  - De uitvoering van samples met zowel standaardprompts als aangepaste prompts succesvol gevalideerd
  - Integratie met Foundry Local-service en het laden van modellen bevestigd (phi-4-mini met CUDA-optimalisatie)

### Documentatie - uitgebreide gids bijgewerkt
- **README.md van Module04 volledig herstructureerd**:
  - Qualcomm QNN toegevoegd als belangrijk optimalisatieframework naast OpenVINO, Olive en MLX
  - Leerresultaten van het hoofdstuk bijgewerkt met mobiele AI-implementatie en energieoptimalisatie
  - Prestatievergelijkingstabel uitgebreid met QNN-statistieken en mobiele/edge-toepassingen
  - Logische opbouw behouden van bedrijfsoplossingen naar platformspecifieke optimalisaties

- **Kruisverwijzingen en navigatie**:
  - Alle interne koppelingen en bestandsverwijzingen bijgewerkt voor de nieuwe nummering van secties
  - Beschrijving van Workflow Synthesis uitgebreid met mobiele, desktop- en cloudomgevingen
  - Uitgebreide koppelingen naar bronnen voor het Qualcomm-ontwikkelaarsecosysteem toegevoegd

## 2025-10-08

### Toegevoegd - uitgebreide Workshop-update
- **README.md van Workshop volledig herschreven**:
  - Uitgebreide introductie toegevoegd met uitleg over de waardepropositie van Edge AI (privacy, prestaties, kosten)
  - 6 kerndoelen voor het leren opgesteld, met gedetailleerde competenties
  - Tabel met leerresultaten toegevoegd, met eindproducten en een competentiematrix
  - Onderdeel over loopbaangerichte vaardigheden toegevoegd om de relevantie voor de sector te benadrukken
  - Snelstartgids toegevoegd met vereisten en een installatie in 3 stappen
  - Brontabellen voor Python-samples gemaakt (8 bestanden met uitvoertijden)
  - Tabel met Jupyter-notebooks toegevoegd (8 notebooks met moeilijkheidsbeoordelingen)
  - Documentatietabel gemaakt (7 belangrijke documenten met richtlijnen voor wanneer u ze gebruikt)
  - Aanbevelingen voor leertrajecten voor verschillende vaardigheidsniveaus toegevoegd

- **Validatie- en testinfrastructuur voor Workshop**:
  - Gemaakt: `scripts/validate_samples.py` - uitgebreide validatietool voor syntaxis, imports en aanbevolen werkwijzen
  - Gemaakt: `scripts/test_samples.py` - smokerunner voor alle Python-samples
  - Validatiedocumentatie toegevoegd aan `scripts/README.md`

- **Uitgebreide documentatie**:
  - Gemaakt: `SAMPLES_UPDATE_SUMMARY.md` - gedetailleerde handleiding van meer dan 400 regels over alle verbeteringen
  - Gemaakt: `UPDATE_COMPLETE.md` - samenvatting voor leidinggevenden van de voltooide update
  - Gemaakt: `QUICK_REFERENCE.md` - beknopt naslagblad voor Workshop

### Gewijzigd - modernisering van Python-samples voor Workshop
- **Alle 8 Python-samples bijgewerkt met aanbevolen werkwijzen**:
  - Foutafhandeling verbeterd met try-except-blokken rond alle I/O-bewerkingen
  - Typehints en uitgebreide docstrings toegevoegd
  - Consistent [INFO]/[ERROR]/[RESULT] logboekregistratiepatroon geïmplementeerd
  - Optionele imports beveiligd met installatieaanwijzingen
  - Gebruikersfeedback in alle samples verbeterd

- **session01/chat_bootstrap.py**:
  - Initialisatie van de client verbeterd met uitgebreide foutmeldingen
  - Foutafhandeling voor streaming verbeterd met validatie van chunks
  - Betere afhandeling van uitzonderingen bij onbeschikbare services toegevoegd

- **session02/rag_pipeline.py**:
  - Importbeveiligingen toegevoegd voor sentence-transformers, met installatieaanwijzingen
  - Foutafhandeling voor embedding- en generatietaken verbeterd
  - Uitvoeropmaak verbeterd met gestructureerde resultaten

- **session02/rag_eval_ragas.py**:
  - Optionele imports beveiligd (ragas, datasets) met gebruiksvriendelijke foutmeldingen
  - Foutafhandeling voor evaluatiestatistieken toegevoegd
  - Uitvoeropmaak voor evaluatieresultaten verbeterd

- **session03/benchmark_oss_models.py**:
  - Geleidelijke degradatie geïmplementeerd (gaat door als modellen uitvallen)
  - Gedetailleerde voortgangsrapportage en foutafhandeling per model toegevoegd
  - Berekening van statistieken verbeterd met uitgebreide foutherstelmechanismen

- **session04/model_compare.py**:
  - Typehints toegevoegd (Tuple-retourtypen)
  - Uitvoeropmaak verbeterd met gestructureerde JSON-resultaten
  - Foutafhandeling per model met herstel geïmplementeerd

- **session05/agents_orchestrator.py**:
  - Agent.act uitgebreid() met uitgebreide docstrings
  - Foutafhandeling in de pipeline toegevoegd, met logboekregistratie per fase
  - Geheugenbeheer en statusregistratie verbeterd

- **session06/models_router.py**:
  - Functiedocumentatie voor alle routeringsonderdelen uitgebreid
  - Gedetailleerde logboekregistratie toegevoegd aan de route() functie
  - Testuitvoer verbeterd met gestructureerde resultaten

- **session06/models_pipeline.py**:
  - Foutafhandeling toegevoegd aan de chat() hulpfunctie
  - Pipeline uitgebreid() met logboekregistratie per fase en voortgangsrapportage
  - Hoofdfunctie verbeterd() met uitgebreid foutherstel

### Documentatie - documentatie voor Workshop uitgebreid
- Hoofd-README.md bijgewerkt met een Workshop-sectie die het praktijkgerichte leertraject belicht
- Uitgebreid STUDY_GUIDE.md met een uitgebreide Workshop-sectie, met onder andere:
  - Leerdoelen en studieaandachtspunten
  - Vragen voor zelfevaluatie
  - Praktische oefeningen met tijdsinschattingen
  - Tijdsbesteding voor intensieve en deeltijdstudie
  - Workshop toegevoegd aan de voortgangssjabloon
- Richtlijn voor de tijdsbesteding bijgewerkt van 20 naar 30 uur (inclusief Workshop)
- Beschrijving van Workshop-samples en leerresultaten toegevoegd aan README

### Opgelost
- Inconsistente patronen voor foutafhandeling in Workshop-samples verholpen
- Fouten bij het importeren van optionele afhankelijkheden verholpen met de juiste beveiligingen
- Ontbrekende typehints in kritieke functies gecorrigeerd
- Onvoldoende feedback voor gebruikers in foutscenario's aangepakt
- Validatieproblemen verholpen met een uitgebreide testinfrastructuur

---

## 2025-09-23

### Gewijzigd - Grote modernisering van module 08
- **Uitgebreide afstemming op repositorypatronen van Microsoft Foundry-Local**
  - Alle codevoorbeelden bijgewerkt voor gebruik van moderne `FoundryLocalManager` en OpenAI SDK-integratie
  - Verouderde handmatige `requests` aanroepen vervangen door correct SDK-gebruik
  - Implementatiepatronen afgestemd op officiële documentatie en voorbeelden van Microsoft

- **Modernisering van 05.AIPoweredAgents.md**:
  - Orchestratie van meerdere agents bijgewerkt naar moderne SDK-patronen
  - Coordinator-implementatie uitgebreid met geavanceerde functies (feedbacklussen, prestatiebewaking)
  - Uitgebreide foutafhandeling en controle van servicestatus toegevoegd
  - Correcte verwijzingen naar lokale voorbeelden geïntegreerd (`samples/05/multi_agent_orchestration.ipynb`)
  - Voorbeelden van functieaanroepen bijgewerkt voor gebruik van moderne `tools` parameter in plaats van verouderde `functions`
  - Productierijpe patronen toegevoegd met bewaking en statistiekregistratie

- **06.ModelsAsTools.md volledig herschreven**:
  - Basale toolregistry vervangen door intelligente modelrouter-implementatie
  - Op trefwoorden gebaseerde modelselectie toegevoegd voor verschillende taaktypen (algemeen, redenering, code, creatief)
  - Configuratie op basis van omgevingsvariabelen geïntegreerd met flexibele modeltoewijzing
  - Uitgebreid met uitgebreide bewaking van servicestatus en foutafhandeling
  - Patronen voor productiedeployment toegevoegd met verzoekbewaking en prestatieregistratie
  - Afgestemd op de lokale implementatie in `samples/06/router.py` en `samples/06/model_router.ipynb`

- **Verbeteringen in de documentatiestructuur**:
  - Overzichtssecties toegevoegd die modernisering en SDK-afstemming benadrukken
  - Uitgebreid met emoji's en betere opmaak voor een betere leesbaarheid
  - Correcte verwijzingen naar lokale voorbeeldbestanden in de hele documentatie toegevoegd
  - Richtlijnen voor productierijpe implementatie en best practices opgenomen

### Toegevoegd
- Uitgebreide overzichtssecties in Module 08-bestanden die moderne SDK-integratie benadrukken
- Architectuurhighlights die geavanceerde functies tonen (systemen met meerdere agents, intelligente routering)
- Directe verwijzingen naar lokale voorbeeldimplementaties voor praktische ervaring
- Richtlijnen voor productiedeployment met patronen voor bewaking en foutafhandeling
- Interactieve Jupyter-notebookvoorbeelden met geavanceerde functies en benchmarks

### Opgelost
- Afwijkingen tussen documentatie en daadwerkelijke voorbeeldimplementaties
- Verouderde SDK-gebruikspatronen in heel Module 08
- Ontbrekende verwijzingen naar de uitgebreide lokale voorbeeldbibliotheek
- Inconsistente implementatiebenaderingen in verschillende secties

---

## 2025-09-18

### Toegevoegd
- Module 08: Microsoft Foundry Local – complete toolkit voor ontwikkelaars
  - Zes sessies: installatie, integratie met Azure AI Foundry, opensourcemodellen, geavanceerde demo's, agents en modellen als tools
  - Uitvoerbare voorbeelden onder `Module08/samples/01`–`06` met Windows-cmd-instructies
    - `01` REST-snelchat (`chat_quickstart.py`)
    - `02` SDK-snelstart met OpenAI/ondersteuning voor Foundry Local en Azure OpenAI (`sdk_quickstart.py`)
    - `03` CLI-lijst en benchmark (`list_and_bench.cmd`)
    - `04` Chainlit-demo (`app.py`)
    - `05` Orchestratie van meerdere agents (`python -m samples.05.agents.coordinator`)
    - `06` Router voor modellen als tools (`router.py`)
- Ondersteuning voor Azure OpenAI toegevoegd aan het SDK-voorbeeld in sessie 2, met configuratie via omgevingsvariabelen
- `.vscode/settings.json` om te verwijzen naar `Module08/.venv` en de resolutie van Python-analyse te verbeteren
- `.env` met `PYTHONPATH` hint voor VS Code/Pylance-ondersteuning

### Gewijzigd
- Standaardmodel bijgewerkt naar `phi-4-mini` in documentatie en voorbeelden van Module 08; resterende vermeldingen van `phi-3.5` binnen Module 08 verwijderd
- Router (`Module08/samples/06/router.py`) verbeteringen:
  - Endpointdetectie via `foundry service status` met regex-parsing
  - `/v1/models` statuscontrole bij het opstarten
  - Modelregistry configureerbaar via omgevingsvariabelen (`GENERAL_MODEL`, `REASONING_MODEL`, `CODE_MODEL`, `TOOL_REGISTRY` JSON)
- Vereisten bijgewerkt: `Module08/requirements.txt` bevat nu `openai` (naast `requests`, `chainlit`)
- Richtlijnen voor Chainlit-voorbeelden verduidelijkt en probleemoplossing toegevoegd; importresolutie via werkruimte-instellingen

### Opgelost
- Importproblemen opgelost:
  - Router is niet langer afhankelijk van een niet-bestaande `utils` module; functies zijn inline opgenomen
  - Coordinator gebruikt relatieve import (`from .specialists import ...`) en wordt aangeroepen via het modulepad
  - VS Code/Pylance-configuratie om `chainlit` en pakketimports op te lossen
- Kleine typefout in `STUDY_GUIDE.md` gecorrigeerd en dekking voor Module 08 toegevoegd

### Verwijderd
- Ongebruikte `Module08/infra/obs.py` en de lege `infra/` map verwijderd; observability-patronen behouden als optioneel in de documentatie

### Verplaatst
- Demo's van Module 08 samengebracht onder `Module08/samples` met mappen die per sessie zijn genummerd
  - Chainlit-app verplaatst naar `samples/04`
  - Agents verplaatst naar `samples/05` en `__init__.py` bestanden toegevoegd voor pakketresolutie

### Documentatie
- Documentatie voor Module 08-sessies en alle README's van voorbeelden uitgebreid met Microsoft Learn- en betrouwbare leveranciersreferenties
- `Module08/README.md` bijgewerkt met een overzicht van voorbeelden, routerconfiguratie en validatietips
- `Module07/README.md` Windows-sectie over Foundry Local gevalideerd aan de hand van Learn-documentatie
- `STUDY_GUIDE.md` bijgewerkt:
  - Module 08 toegevoegd aan het overzicht, de planningen en de voortgangstracker
  - Uitgebreide sectie met referenties toegevoegd (Foundry Local, Azure AI, Olive, ONNX Runtime, OpenVINO, MLX, Llama.cpp, vLLM, Ollama, AI Toolkit, Windows ML)

---

## Historisch (overzicht)
- Cursusarchitectuur en modules vastgesteld (Modules 01–07)
- Inhoud iteratief gemoderniseerd, opmaak gestandaardiseerd en casestudy's toegevoegd
- Dekking van optimalisatieframeworks uitgebreid (Llama.cpp, Olive, OpenVINO, Apple MLX)

## Niet uitgebracht / Backlog (voorstellen)
- Optionele rooktests per voorbeeld om de beschikbaarheid van Foundry Local te valideren
- Vertalingen controleren zodat modelverwijzingen op elkaar aansluiten (bijv. `phi-4-mini`) waar van toepassing
- Minimale pyright-configuratie toevoegen als teams de voorkeur geven aan strikte controles voor de hele werkruimte

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->