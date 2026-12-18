# EdgeAI voor beginners - workshop

> **Praktijkgericht leertraject voor het bouwen van productieklare Edge AI-toepassingen**
>
> Beheers lokale AI-implementatie met Microsoft Foundry Local, van de eerste chatvoltooiing tot orkestratie van meerdere agents in 6 opeenvolgende sessies.

---

## 🎯 Inleiding

Welkom bij de **workshop EdgeAI voor beginners** - je praktische, hands-on handleiding voor het bouwen van intelligente toepassingen die volledig op lokale hardware draaien. Deze workshop zet theoretische Edge AI-concepten om in praktijkvaardigheden met stapsgewijs uitdagendere oefeningen met Microsoft Foundry Local en kleine taalmodellen (SLM's).

### Waarom deze workshop?

**De Edge AI-revolutie is hier**

Organisaties wereldwijd stappen om drie belangrijke redenen over van cloudafhankelijke AI naar edge computing:

1. **Privacy en naleving** - Verwerk gevoelige gegevens lokaal, zonder ze naar de cloud te versturen (HIPAA, AVG, financiële regelgeving)
2. **Prestaties** - Elimineer netwerklatentie (50-500 ms lokaal tegenover 500-2000 ms retour via de cloud)
3. **Kostenbeheersing** - Schrap API-kosten per token en schaal op zonder cloudkosten

**Maar Edge AI is anders**

Voor AI op locatie zijn nieuwe vaardigheden nodig:
- Modelkeuze en -optimalisatie voor beperkte resources
- Beheer van lokale services en hardwareversnelling
- Prompt-engineering voor kleinere modellen
- Productie-implementatiepatronen voor edge-apparaten

**Deze workshop leert je die vaardigheden**

In zes gerichte sessies ga je van een eenvoudig lokaal chatvoorbeeld naar modelvergelijking, retrieval en patronen voor meerdere agents. Kies optionele oefeningen op basis van je configuratie en beschikbare tijd.

---

## 📚 Leerdoelen

Na afloop van deze workshop kun je:

### Kerncompetenties
1. **Lokale AI-services implementeren en beheren**
   - Microsoft Foundry Local installeren en configureren
   - Geschikte modellen kiezen voor implementatie aan de edge
   - De levenscyclus van modellen beheren (downloaden, laden, cachen)
   - Resourcegebruik bewaken en prestaties optimaliseren

2. **AI-toepassingen bouwen**
   - Lokaal OpenAI-compatibele chatvoltooiingen implementeren
   - Effectieve prompts ontwerpen voor kleine taalmodellen
   - Streamingresponsen verwerken voor een betere gebruikerservaring
   - Lokale modellen integreren in bestaande toepassingen

3. **RAG-systemen maken (Retrieval Augmented Generation) -systemen**
   - Semantisch zoeken bouwen met embeddings
   - LLM-responsen baseren op domeinspecifieke kennis
   - RAG-kwaliteit beoordelen met industriestandaardmetriek
   - Opschalen van prototype naar productie

4. **Modelprestaties optimaliseren**
   - Meerdere modellen benchmarken voor jouw gebruikssituatie
   - Latentie, doorvoer en tijd tot het eerste token meten
   - Optimale modellen kiezen op basis van snelheid/kwaliteitsafwegingen
   - Afwegingen tussen SLM en LLM vergelijken in realistische scenario's

5. **Systemen met meerdere agents orkestreren**
   - Gespecialiseerde agents ontwerpen voor verschillende taken
   - Geheugen- en contextbeheer voor agents implementeren
   - Agents coördineren in complexe workflows
   - Aanvragen intelligent routeren naar verschillende modellen

6. **Productieklare oplossingen implementeren**
   - Foutafhandeling en retrylogica implementeren
   - Tokengebruik en systeemresources bewaken
   - Schaalbare architecturen bouwen met patronen waarbij modellen als tools worden gebruikt
   - Migratiepaden van edge naar hybride plannen (edge + cloud)

---

## 🎓 Leerresultaten

### Wat je gaat bouwen

Na afloop van deze workshop heb je het volgende gemaakt:

| Sessie | Op te leveren resultaat | Aangetoonde vaardigheden |
|---------|-------------|---------------------|
| **1** | Chattoepassing met streaming | Serviceconfiguratie, basisvoltooiingen, streaming-UX |
| **2** | RAG-systeem met evaluatie | Embeddings, semantisch zoeken, kwaliteitsmetriek |
| **3** | Benchmarksuite voor meerdere modellen | Prestatiemeting, modelvergelijking |
| **4** | Vergelijker voor SLM's en LLM's | Analyse van afwegingen, optimalisatiestrategieën |
| **5** | Orchestrator voor meerdere agents | Agentontwerp, geheugenbeheer, coördinatie |
| **6** | Intelligent routeringssysteem | Intentiedetectie, modelkeuze, schaalbaarheid |

### Competentiematrix

| Vaardigheidsniveau | Sessie 1-2 | Sessie 3-4 | Sessie 5-6 |
|-------------|-------------|-------------|-------------|
| **Beginner** | ✅ Configuratie en basisbeginselen | ⚠️ Uitdagend | ❌ Te geavanceerd |
| **Gevorderd** | ✅ Snelle herhaling | ✅ Belangrijkste leerstof | ⚠️ Extra uitdaging |
| **Expert** | ✅ Snel doorlopen | ✅ Verfijning | ✅ Productiepatronen |

### Vaardigheden voor je carrière

**Na deze workshop ben je voorbereid om:**

✅ **Privacygerichte toepassingen te bouwen**
- Zorgtoepassingen die PHI verwerken/PII lokaal
- Financiële dienstverlening met nalevingsvereisten
- Overheidssystemen met vereisten voor datasoevereiniteit

✅ **Optimaliseren voor edge-omgevingen**
- IoT-apparaten met beperkte resources
- Mobiele toepassingen die offline werken
- Realtime systemen met lage latentie

✅ **Intelligente architecturen ontwerpen**
- Systemen met meerdere agents voor complexe workflows
- Hybride edge-cloud-implementaties
- Kostengeoptimaliseerde AI-infrastructuur

✅ **Edge AI-initiatieven leiden**
- De haalbaarheid van Edge AI voor projecten beoordelen
- Geschikte modellen en frameworks kiezen
- Schaalbare lokale AI-oplossingen ontwerpen

---

## 🗺️ Workshopstructuur

### Sessieoverzicht (6 sessies × 30 minuten = 3 uur)

| Sessie | Onderwerp | Focus | Duur |
|---------|-------|-------|----------|
| **1** | Aan de slag met Foundry Local | Installeren, valideren, eerste voltooiingen | 30 min |
| **2** | AI-oplossingen bouwen met RAG | Prompt-engineering, embeddings, evaluatie | 30 min |
| **3** | Open-sourcemodellen | Modellen ontdekken, benchmarken en kiezen | 30 min |
| **4** | Geavanceerde modellen | SLM versus LLM, optimalisatie, frameworks | 30 min |
| **5** | AI-agents | Agentontwerp, orkestratie, geheugen | 30 min |
| **6** | Modellen als tools | Routering, chaining, schaalstrategieën | 30 min |

---

## 🚀 Snel aan de slag

### Vereisten

**Systeemvereisten:**
- **Besturingssysteem**: Windows 10/11, macOS 11+ of Linux (Ubuntu 20.04+)
- **RAM**: Minimaal 8 GB, 16 GB+ aanbevolen
- **Opslag**: 10 GB+ vrije ruimte voor modellen
- **CPU**: Moderne processor met AVX2-ondersteuning
- **GPU** (optioneel): CUDA-compatibel of Qualcomm NPU voor versnelling

**Softwarevereisten:**
- **Python 3.11+** ([Downloaden](https://www.python.org/downloads/))
- **Microsoft Foundry Local** ([Installatiehandleiding](#1-install-foundry-local))
- **Git** ([Downloaden](https://git-scm.com/downloads))
- **Visual Studio Code** (aanbevolen) ([Downloaden](https://code.visualstudio.com/))

### Installeren in 3 stappen

#### 1. Foundry Local installeren

**Windows:**
```powershell
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Installatie controleren:**
```bash
foundry --version
foundry server status
```

**Start Foundry Local voor dit voorbeeld met een expliciete poort**

```bash
# Choose a port for this example; Foundry Local may otherwise use a dynamic port.
foundry server start --port 58123

# Or use a different port
foundry server start --port 58000
```

**Controleren of het werkt:**
```bash
# Check service status
foundry server status

# Test the endpoint
curl http://127.0.0.1:58123/v1/models
```
**Beschikbare modellen vinden**
Als je wilt zien welke modellen beschikbaar zijn in je Foundry Local-exemplaar, kun je het modellenendpoint opvragen:

```bash
# cmd/bash/powershell
foundry model list
```

Webendpoint gebruiken 

```bash
# Windows PowerShell
powershell -Command "Invoke-RestMethod -Uri 'http://127.0.0.1:58123/v1/models' -Method Get"

# Or using curl (if available)
curl http://127.0.0.1:58123/v1/models
```

#### 2. Repository klonen en afhankelijkheden installeren

```bash
# Clone repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners/Workshop

# Create virtual environment
python -m venv .venv

# Activate virtual environment
# Windows:
.\.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

#### 3. Je eerste voorbeeld uitvoeren

```bash
# Start Foundry Local and load a model
foundry run phi-4-mini

# Run the chat bootstrap sample
cd samples
python -m session01.chat_bootstrap "What is edge AI?"
```

**✅ Gelukt!** Je zou een streamingrespons over edge AI moeten zien.

---

## 📦 Workshophulpmiddelen

### Python-voorbeelden

Stapsgewijze praktijkvoorbeelden die elk concept demonstreren:

| Sessie | Voorbeeld | Beschrijving | Uitvoertijd |
|---------|--------|-------------|----------|
| 1 | [`chat_bootstrap.py`](../../../Workshop/samples/session01/chat_bootstrap.py) | Basischat en streaming | ~30 s |
| 2 | [`rag_pipeline.py`](../../../Workshop/samples/session02/rag_pipeline.py) | RAG met embeddings | ~45 s |
| 2 | [`rag_eval_ragas.py`](../../../Workshop/samples/session02/rag_eval_ragas.py) | Evaluatie van RAG-kwaliteit | ~60 s |
| 3 | [`benchmark_oss_models.py`](../../../Workshop/samples/session03/benchmark_oss_models.py) | Benchmarking van meerdere modellen | ~2-3 min |
| 4 | [`model_compare.py`](../../../Workshop/samples/session04/model_compare.py) | Vergelijking van SLM's en LLM's | ~45 s |
| 5 | [`agents_orchestrator.py`](../../../Workshop/samples/session05/agents_orchestrator.py) | Systeem met meerdere agents | ~60 s |
| 6 | [`models_router.py`](../../../Workshop/samples/session06/models_router.py) | Routering op basis van intentie | ~45 s |
| 6 | [`models_pipeline.py`](../../../Workshop/samples/session06/models_pipeline.py) | Pipeline met meerdere stappen | ~60 s |

### Jupyter-notebooks

Interactief verkennen met uitleg en visualisaties:

| Sessie | Notebook | Beschrijving | Moeilijkheidsgraad |
|---------|----------|-------------|------------|
| 1 | [`session01_chat_bootstrap.ipynb`](./notebooks/session01_chat_bootstrap.ipynb) | Chatbasis en streaming | ⭐ Beginner |
| 2 | [`session02_rag_pipeline.ipynb`](./notebooks/session02_rag_pipeline.ipynb) | Een RAG-systeem bouwen | ⭐⭐ Gevorderd |
| 2 | [`session02_rag_eval_ragas.ipynb`](./notebooks/session02_rag_eval_ragas.ipynb) | RAG-kwaliteit evalueren | ⭐⭐ Gevorderd |
| 3 | [`session03_benchmark_oss_models.ipynb`](./notebooks/session03_benchmark_oss_models.ipynb) | Modellen benchmarken | ⭐⭐ Gevorderd |
| 4 | [`session04_model_compare.ipynb`](./notebooks/session04_model_compare.ipynb) | Modellen vergelijken | ⭐⭐ Gevorderd |
| 5 | [`session05_agents_orchestrator.ipynb`](./notebooks/session05_agents_orchestrator.ipynb) | Agentorkestratie | ⭐⭐⭐ Expert |
| 6 | [`session06_models_router.ipynb`](./notebooks/session06_models_router.ipynb) | Intentieroutering | ⭐⭐⭐ Expert |
| 6 | [`session06_models_pipeline.ipynb`](./notebooks/session06_models_pipeline.ipynb) | Pipelineorkestratie | ⭐⭐⭐ Expert |

### Documentatie

Uitgebreide handleidingen en naslaginformatie:

| Document | Beschrijving | Te gebruiken wanneer |
|----------|-------------|----------|
| [QUICK_START.md](./QUICK_START.md) | Snelstartgids | Als je helemaal opnieuw begint |
| [QUICK_REFERENCE.md](./QUICK_REFERENCE.md) | Spiekbriefje met opdrachten en API's | Als je snel een antwoord nodig hebt |
| [FOUNDRY_SDK_QUICKREF.md](./FOUNDRY_SDK_QUICKREF.md) | SDK-patronen en voorbeelden | Bij het schrijven van code |
| [ENV_CONFIGURATION.md](./ENV_CONFIGURATION.md) | Handleiding voor omgevingsvariabelen | Bij het configureren van voorbeelden |
| [notebooks/TROUBLESHOOTING.md](./notebooks/TROUBLESHOOTING.md) | Veelvoorkomende problemen en oplossingen | Bij het oplossen van problemen |

---

## 🎓 Aanbevolen leertrajecten

### Voor beginners (3-4 uur)
1. ✅ Sessie 1: Aan de slag (focus op configuratie en basischat)
2. ✅ Sessie 2: RAG-basisbeginselen (sla de evaluatie in eerste instantie over)
3. ✅ Sessie 3: Eenvoudige benchmarking (slechts 2 modellen)
4. ⏭️ Sla sessies 4-6 voorlopig over
5. 🔄 Keer terug naar sessies 4-6 nadat je je eerste toepassing hebt gebouwd

### Voor ontwikkelaars met enige ervaring (3 uur)
1. ⚡ Sessie 1: Configuratie snel controleren
2. ✅ Sessie 2: Volledige RAG-pipeline met evaluatie
3. ✅ Sessie 3: Volledige benchmarksuite
4. ✅ Sessie 4: Modeloptimalisatie
5. ✅ Sessies 5-6: Focus op architectuurpatronen

### Voor ervaren specialisten (2-3 uur)
1. ⚡ Sessies 1-3: Snel herhalen en valideren
2. ✅ Sessie 4: Diepgaande optimalisatie
3. ✅ Sessie 5: Architectuur met meerdere agents
4. ✅ Sessie 6: Productiepatronen en opschaling
5. 🚀 Ga verder: bouw aangepaste routeringslogica en hybride implementaties

---

## Workshop-sessiepakket (Gerichte labs van 30 minuten)

Als je de compacte workshopindeling met 6 sessies volgt, gebruik dan deze speciale handleidingen (elk sluit aan op de bredere moduledocumentatie hierboven en vormt daarop een aanvulling):

| Workshopsessie | Handleiding | Belangrijkste focus |
|------------------|-------|------------|
| 1 | [Session01-GettingStartedFoundryLocal](./Session01-GettingStartedFoundryLocal.md) | Installeren, valideren, phi en GPT-OSS-20B uitvoeren, versnelling |
| 2 | [Session02-BuildAISolutionsRAG](./Session02-BuildAISolutionsRAG.md) | Prompt-engineering, RAG-patronen, onderbouwing met CSV's en documenten, migratie |
| 3 | [Session03-OpenSourceModels](./Session03-OpenSourceModels.md) | Hugging Face-integratie, benchmarking, modelkeuze |
| 4 | [Session04-CuttingEdgeModels](./Session04-CuttingEdgeModels.md) | SLM versus LLM, WebGPU, Chainlit RAG, ONNX-versnelling |
| 5 | [Session05-AIPoweredAgents](./Session05-AIPoweredAgents.md) | Agentrollen, geheugen, tools, orkestratie |
| 6 | [Session06-ModelsAsTools](./Session06-ModelsAsTools.md) | Routering, chaining, opschalingspad naar Azure |

Elk sessiebestand bevat: een samenvatting, leerdoelen, een demoverloop van 30 minuten, een startproject, een validatiechecklist, probleemoplossing en verwijzingen naar de officiële Foundry Local Python SDK.

### Voorbeeldscripts

Installeer de workshopafhankelijkheden (Windows):

```powershell
cd Workshop
py -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
```

macOS / Linux:

```bash
cd Workshop
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Als je de Foundry Local-service uitvoert op een andere (Windows) machine of VM dan macOS, exporteer dan het endpoint:

```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

| Sessie | Script(s) | Beschrijving |
|---------|-----------|-------------|
| 1 | `samples/session01/chat_bootstrap.py` | Service opstarten en chatten via streaming |
| 2 | `samples/session02/rag_pipeline.py` | Minimale RAG (embeddings in het geheugen) |
|   | `samples/session02/rag_eval_ragas.py` | RAG-evaluatie met ragas-metrieken |
| 3 | `samples/session03/benchmark_oss_models.py` | Benchmarking van latentie en doorvoer met meerdere modellen |
| 4 | `samples/session04/model_compare.py` | Vergelijking tussen SLM en LLM (latentie en voorbeeldoutput) |
| 5 | `samples/session05/agents_orchestrator.py` | Onderzoeks- → redactionele pijplijn met twee agents |
| 6 | `samples/session06/models_router.py` | Demo van routering op basis van intentie |
|   | `samples/session06/models_pipeline.py` | Plan in meerdere stappen/uitvoeren/verfijningsketen |

### Omgevingsvariabelen (Gemeenschappelijk voor voorbeelden)

| Variabele | Doel | Voorbeeld |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | Standaardalias voor één model voor basale voorbeelden | `qwen3-0.6b` |
| `SLM_ALIAS` / `LLM_ALIAS` | Expliciet SLM versus groter model ter vergelijking | `qwen3-0.6b` / `qwen2.5-7b` |
| `BENCH_MODELS` | Kommagescheiden lijst met aliassen om te benchmarken | `qwen2.5-0.5b,mistral-7b-v0.2` |
| `BENCH_ROUNDS` | Benchmarkherhalingen per model | `3` |
| `BENCH_PROMPT` | Prompt die bij benchmarking wordt gebruikt | `Explain retrieval augmented generation briefly.` |
| `EMBED_MODEL` | Sentence-transformers-embeddingmodel | `sentence-transformers/all-MiniLM-L6-v2` |
| `RAG_QUESTION` | Overschrijf de testquery voor de RAG-pijplijn | `Why use RAG with local inference?` |
| `AGENT_QUESTION` | Overschrijf de query voor de agentpijplijn | `Explain why edge AI matters for compliance.` |
| `AGENT_MODEL_PRIMARY` | Modelalias voor de onderzoeksagent | `qwen3-0.6b` |
| `AGENT_MODEL_EDITOR` | Modelalias voor de redacteuragent (kan verschillen) | `gpt-oss-20b` |
| `SHOW_USAGE` | Wanneer `1`, wordt het tokengebruik per voltooiing weergegeven | `1` |
| `RETRY_ON_FAIL` | Wanneer `1`, wordt één keer opnieuw geprobeerd bij tijdelijke chatfouten | `1` |
| `RETRY_BACKOFF` | Aantal seconden wachten voordat opnieuw wordt geprobeerd | `1.0` |

Als een variabele niet is ingesteld, gebruiken de scripts redelijke standaardwaarden. Voor demo's met één model heb je doorgaans alleen `FOUNDRY_LOCAL_ALIAS`.

### Hulpmodule

Alle voorbeelden delen nu een hulpfunctie `samples/workshop_utils.py` die het volgende biedt:

* Gecachte `FoundryLocalManager` + OpenAI-client aanmaken
* `chat_once()` hulpfunctie met optionele nieuwe poging + weergave van gebruik
* Eenvoudige rapportage van tokengebruik (inschakelen via `SHOW_USAGE=1`)

Dit vermindert duplicatie en benadrukt best practices voor efficiënte orkestratie van lokale modellen.

## Optionele uitbreidingen (voor meerdere sessies)

| Thema | Uitbreiding | Sessies | Omgevingsvariabele / Schakelaar |
|-------|-------------|----------|--------------|
| Determinisme | Vaste temperatuur + stabiele promptsets | 1–6 | Instellen `temperature=0`, `top_p=1` |
| Inzicht in tokengebruik | Consistente kosten/onderwijs in efficiëntie | 1–6 | `SHOW_USAGE=1` |
| Eerste token streamen | Metriek voor waargenomen latentie | 1,3,4,6 | `BENCH_STREAM=1` (benchmark) |
| Veerkracht bij nieuwe pogingen | Verwerkt tijdelijke vertraging bij koude start | Alle | `RETRY_ON_FAIL=1` + `RETRY_BACKOFF` |
| Agents met meerdere modellen | Specialisatie van verschillende rollen | 5 | `AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR` |
| Adaptieve routering | Heuristieken voor intentie + kosten | 6 | Breid de router uit met escalatielogica |
| Vectorgeheugen | Semantisch geheugen op lange termijn | 2,5,6 | Integreer FAISS/Chroma-embeddingindex |
| Trace-export | Auditing en evaluatie | 2,5,6 | JSON-regels per stap toevoegen |
| Kwaliteitsrubrieken | Kwalitatieve voortgang bijhouden | 3–6 | Secundaire scoreprompts |
| Smoketests | Snelle validatie voorafgaand aan de workshop | Alle | `python Workshop/tests/smoke.py` |

### Deterministische snelle start

```powershell
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
python Workshop\tests\smoke.py
```

Verwacht stabiele aantallen tokens bij herhaalde identieke invoer.

### RAG-evaluatie (Sessie 2)

Gebruik `rag_eval_ragas.py` om antwoordrelevantie, getrouwheid en contextprecisie te berekenen voor een kleine synthetische dataset:

```powershell
cd Workshop/samples
python -m session02.rag_eval_ragas
```

Breid dit uit door een groter JSONL-bestand met vragen, contexten en referentieantwoorden aan te leveren en dit vervolgens om te zetten naar een Hugging Face `Dataset`.

## Bijlage: nauwkeurigheid van CLI-opdrachten

De workshop gebruikt bewust alleen momenteel gedocumenteerde / stabiele Foundry Local CLI-opdrachten.

### Verwezen stabiele opdrachten

| Categorie | Opdracht | Doel |
|----------|---------|---------|
| Kern | `foundry --version` | Geïnstalleerde versie weergeven |
| Service | `foundry server start` | Lokale service starten (indien niet automatisch) |
| Service | `foundry server status` | Servicestatus weergeven |
| Modellen | `foundry model list` | Catalogus weergeven / beschikbare modellen |
| Modellen | `foundry model download <alias>` | Modelgewichten downloaden naar de cache |
| Modellen | `foundry run <alias>` | Een model uitvoeren; de CLI downloadt het indien nodig |
| Modellen | `foundry model unload <alias>` | Een model uit het geheugen verwijderen |
| Modellen | `foundry complete <model> "<prompt>"` | Een eenmalige prompt verzenden |
| Service | `foundry server stop` | De Foundry Local-server stoppen |
| Cache | `foundry cache remove <alias>` | Een model uit de cache verwijderen |
| Cache | `foundry cache list` | Gecachte modellen weergeven (gedownloade) modellen |

### Patroon voor een eenmalige prompt

Gebruik in plaats van een verouderde `model chat` subopdracht het volgende:

```powershell
foundry complete <alias> "Your question here"
```

Hiermee wordt één prompt/en antwoordcyclus uitgevoerd, waarna het programma wordt afgesloten.

### Verwijderde / Te vermijden patronen

| Verouderd / Niet gedocumenteerd | Vervanging / Richtlijnen |
|---------------------------|------------------------|
| `foundry model chat <model> "..."` | `foundry complete <model> "..."` |
| `foundry model list --running` | Gebruik gewone `foundry model list` |
| `foundry model list --cached` | Gebruik `foundry cache list` |
| `foundry model stats <model>` | Gebruik het benchmark-Python-script + OS-hulpmiddelen (Taakbeheer / `nvidia-smi`) |
| `foundry model benchmark ...` | `samples/session03/benchmark_oss_models.py` |

### Benchmarking en telemetrie

- Latentie, p95, tokens/sec: `samples/session03/benchmark_oss_models.py`
- Latentie van het eerste token (streaming): stel in `BENCH_STREAM=1`
- Resourcegebruik: OS-bewaking (Taakbeheer, Activiteitenweergave, `nvidia-smi`).

Zodra nieuwe CLI-telemetrieopdrachten upstream stabiel zijn, kunnen ze met minimale aanpassingen in de Markdown-bestanden van sessies worden opgenomen.

### Geautomatiseerde lintcontrole

Een geautomatiseerde linter voorkomt dat verouderde CLI-patronen opnieuw worden geïntroduceerd in afgebakende codeblokken van Markdown-bestanden:

Script: `Workshop/scripts/lint_markdown_cli.py`

Verouderde patronen zijn verboden binnen codeblokken.

Aanbevolen vervangingen:
| Verouderd | Vervanging |
|------------|-------------|
| `foundry model chat <a> "..."` | `foundry complete <a> "..."` |
| `model list --running` | `model list` |
| `model list --cached` | `cache list` |
| `model stats` | Benchmarkscript + systeemhulpmiddelen |
| `model benchmark` | `samples/session03/benchmark_oss_models.py` |
| `model list --available` | `model list` |

Lokaal uitvoeren:
```powershell
python Workshop\scripts\lint_markdown_cli.py --verbose
```

GitHub Action: `.github/workflows/markdown-cli-lint.yml` wordt uitgevoerd bij elke push en PR.

Optionele pre-commit-hook:
```bash
echo "python Workshop/scripts/lint_markdown_cli.py" > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```

## Snelle migratietabel van CLI naar SDK

| Taak | CLI-opdracht van één regel | SDK (Python) Equivalent | Opmerkingen |
|------|---------------|-------------------------|-------|
| Een model één keer uitvoeren (prompt) | `foundry complete qwen3-0.6b "Hello"` | Initialiseer `FoundryLocalManager` met `Configuration`, gebruik `manager.catalog.get_model("qwen3-0.6b")`, download/laad het, roep `manager.start_web_service()`aan en gebruik vervolgens `manager.urls[0] + "/v1"` | Singleton van SDK 2.5.0 en optioneel patroon voor webservice |
| Downloaden (cache) model | `foundry model download qwen2.5-0.5b` | `model = manager.catalog.get_model("qwen2.5-0.5b"); model.download()` | Het model opzoeken in de SDK-catalogus |
| Catalogus weergeven | `foundry model list` | `# use manager for each alias or maintain known list` | De CLI verzamelt alles; de SDK werkt momenteel met afzonderlijke instanties per alias |
| Gecachte modellen weergeven | `foundry cache list` | Gebruik de Foundry Local CLI om gedownloade modellen te inspecteren | SDK 2.5.0 beheert modellen via de catalogus |
| Endpoint-URL ophalen | (impliciet) | `manager.urls[0] + "/v1"` | Hiervoor moet de optionele webservice worden geconfigureerd |
| Een model opwarmen | `foundry run <alias>` en vervolgens de eerste prompt | `chat_once(alias, messages=[...])` (hulpprogramma) | Hulpprogramma's verwerken de latentie van de eerste koude start |
| Latentie meten | `python -m session03.benchmark_oss_models` | `import benchmark_oss_models` (of een nieuw exportscript) | Gebruik bij voorkeur het script voor consistente metrieken |
| Stoppen / model uitladen | `foundry model unload <alias>` | (Niet beschikbaar – serviceproces opnieuw starten / proces) | Meestal niet nodig voor de workshop |
| Tokengebruik ophalen | (output bekijken) | `resp.usage.total_tokens` | Wordt geleverd als de backend een gebruiksobject retourneert |

## Markdown-export van benchmark

Gebruik het script `Workshop/scripts/export_benchmark_markdown.py` om een nieuwe benchmark uit te voeren (dezelfde logica als `samples/session03/benchmark_oss_models.py`) en een GitHub-vriendelijke Markdown-tabel plus onbewerkte JSON uit te voeren.

### Voorbeeld

```powershell
python Workshop\scripts\export_benchmark_markdown.py --models "qwen2.5-0.5b,mistral-7b-v0.2" --prompt "Explain retrieval augmented generation briefly." --rounds 3 --output benchmark_report.md
```

Gegenereerde bestanden:
| Bestand | Inhoud |
|------|----------|
| `benchmark_report.md` | Markdown-tabel + aanwijzingen voor interpretatie |
| `benchmark_report.json` | Array met ruwe metrieken (voor vergelijking / trendbewaking) |

Stel `BENCH_STREAM=1` in de omgeving in om de latentie van het eerste token op te nemen, indien ondersteund.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->