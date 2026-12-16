# EdgeAI for begyndere – workshop

> **Praktisk læringsforløb i at bygge produktionsklare Edge AI-applikationer**
>
> Bliv fortrolig med lokal AI-implementering med Microsoft Foundry Local – fra den første chat completion til orkestrering af flere agenter på 6 gradvist mere avancerede sessioner.

---

## 🎯 Introduktion

Velkommen til **EdgeAI for begyndere-workshoppen** – din praktiske, hands-on guide til at bygge intelligente applikationer, der udelukkende kører på lokal hardware. Denne workshop omsætter teoretiske Edge AI-koncepter til praktiske færdigheder gennem gradvist mere udfordrende øvelser med Microsoft Foundry Local og små sprogmodeller (SLM'er).

### Hvorfor denne workshop?

**Edge AI-revolutionen er her**

Organisationer over hele verden går fra cloud-afhængig AI til edge computing af tre afgørende årsager:

1. **Privatliv og overholdelse af regler** – Behandl følsomme data lokalt uden at sende dem til skyen (HIPAA, GDPR og finansielle regler)
2. **Ydeevne** – Undgå netværksforsinkelse (50-500 ms lokalt mod 500-2000 ms tur-retur via skyen)
3. **Omkostningskontrol** – Fjern API-omkostninger pr. token, og skaler uden udgifter til cloud

**Men Edge AI er anderledes**

AI, der kører lokalt, kræver nye færdigheder:
- Valg og optimering af modeller med hensyn til begrænsede ressourcer
- Håndtering af lokale tjenester og hardwareacceleration
- Prompt engineering til mindre modeller
- Produktionsmønstre til implementering på edge-enheder

**Denne workshop giver dig disse færdigheder**

Gennem seks fokuserede sessioner går du fra et grundlæggende lokalt chatteeksempel til sammenligning af modeller, informationssøgning og mønstre med flere agenter. Vælg valgfrie øvelser ud fra din opsætning og den tid, du har til rådighed.

---

## 📚 Læringsmål

Når du har gennemført denne workshop, kan du:

### Centrale kompetencer
1. **Implementere og administrere lokale AI-tjenester**
   - Installere og konfigurere Microsoft Foundry Local
   - Vælge passende modeller til implementering på edge-enheder
   - Administrere modellens livscyklus (downloade, indlæse, cachelagre)
   - Overvåge ressourceforbrug og optimere ydeevnen

2. **Bygge AI-drevne applikationer**
   - Implementere lokalt chat completions, der er kompatible med OpenAI
   - Udforme effektive prompts til små sprogmodeller
   - Håndtere streamede svar for en bedre brugeroplevelse
   - Integrere lokale modeller i eksisterende applikationer

3. **Oprette RAG (Retrieval Augmented Generation) systemer**
   - Bygge semantisk søgning med embeddings
   - Forankre LLM-svar i domænespecifik viden
   - Evaluere RAG-kvalitet med branchestandardmålinger
   - Skalere fra prototype til produktion

4. **Optimere modelydeevne**
   - Benchmarke flere modeller til dit anvendelsesområde
   - Måle latenstid, gennemløb og tid til første token
   - Vælge optimale modeller ud fra hastighed/afvejninger mellem kvalitet
   - Sammenligne afvejninger mellem SLM og LLM i virkelige scenarier

5. **Orkestrere systemer med flere agenter**
   - Udforme specialiserede agenter til forskellige opgaver
   - Implementere agenthukommelse og konteksthåndtering
   - Koordinere agenter i komplekse arbejdsgange
   - Ruteanmodninger intelligent på tværs af flere modeller

6. **Implementere produktionsklare løsninger**
   - Implementere fejlhåndtering og logik til nye forsøg
   - Overvåge tokenforbrug og systemressourcer
   - Bygge skalerbare arkitekturer med mønstre, hvor modeller bruges som værktøjer
   - Planlægge overgang fra edge til hybrid (edge + cloud)

---

## 🎓 Læringsudbytte

### Det, du kommer til at bygge

Når workshoppen er slut, har du bygget:

| Session | Resultat | Demonstrerede færdigheder |
|---------|-------------|---------------------|
| **1** | Chatapplikation med streaming | Opsætning af tjeneste, grundlæggende completions, streamingoplevelse |
| **2** | RAG-system med evaluering | Embeddings, semantisk søgning, kvalitetsmålinger |
| **3** | Benchmarkpakke til flere modeller | Ydelsesmåling, sammenligning af modeller |
| **4** | Sammenligning af SLM og LLM | Analyse af afvejninger, optimeringsstrategier |
| **5** | Orkestrering af flere agenter | Agentdesign, hukommelseshåndtering, koordinering |
| **6** | Intelligent routingsystem | Intentsporing, modelvalg, skalerbarhed |

### Kompetencematrix

| Færdighedsniveau | Session 1-2 | Session 3-4 | Session 5-6 |
|-------------|-------------|-------------|-------------|
| **Begynder** | ✅ Opsætning og grundlæggende færdigheder | ⚠️ Udfordrende | ❌ For avanceret |
| **Mellemniveau** | ✅ Hurtig gennemgang | ✅ Grundlæggende læring | ⚠️ Ekstra udfordringer |
| **Avanceret** | ✅ Let gennemgang | ✅ Finpudsning | ✅ Produktionsmønstre |

### Færdigheder, der gør dig klar til arbejdslivet

**Efter denne workshop vil du være klar til at:**

✅ **Bygge applikationer med privatliv i første række**
- Sundhedsapps, der håndterer PHI/PII lokalt
- Finansielle tjenester med krav om overholdelse af regler
- Offentlige systemer med behov for datasuverænitet

✅ **Optimere til edge-miljøer**
- IoT-enheder med begrænsede ressourcer
- Mobilapplikationer, der fungerer offline først
- Realtidssystemer med lav latenstid

✅ **Udforme intelligente arkitekturer**
- Systemer med flere agenter til komplekse arbejdsgange
- Hybride edge-cloud-implementeringer
- Omkostningsoptimeret AI-infrastruktur

✅ **Lede Edge AI-initiativer**
- Vurdere, om Edge AI er egnet til projekter
- Vælge passende modeller og frameworks
- Designe skalerbare lokale AI-løsninger

---

## 🗺️ Workshopstruktur

### Oversigt over sessioner (6 sessioner × 30 minutter = 3 timer)

| Session | Emne | Fokus | Varighed |
|---------|-------|-------|----------|
| **1** | Kom godt i gang med Foundry Local | Installation, validering, første completions | 30 min |
| **2** | Byg AI-løsninger med RAG | Prompt engineering, embeddings, evaluering | 30 min |
| **3** | Open source-modeller | Opdagelse, benchmarking og valg af modeller | 30 min |
| **4** | Banebrydende modeller | SLM kontra LLM, optimering, frameworks | 30 min |
| **5** | AI-drevne agenter | Agentdesign, orkestrering, hukommelse | 30 min |
| **6** | Modeller som værktøjer | Routing, kædning, skaleringsstrategier | 30 min |

---

## 🚀 Hurtig start

### Forudsætninger

**Systemkrav:**
- **Operativsystem**: Windows 10/11, macOS 11+ eller Linux (Ubuntu 20.04+)
- **RAM**: 8 GB minimum, 16 GB+ anbefales
- **Lagerplads**: 10 GB+ ledig plads til modeller
- **CPU**: Moderne processor med AVX2-understøttelse
- **GPU** (valgfrit): CUDA-kompatibel eller Qualcomm NPU til acceleration

**Softwarekrav:**
- **Python 3.11+** ([Download](https://www.python.org/downloads/))
- **Microsoft Foundry Local** ([Installationsvejledning](#1-install-foundry-local))
- **Git** ([Download](https://git-scm.com/downloads))
- **Visual Studio Code** (anbefales) ([Download](https://code.visualstudio.com/))

### Opsætning i 3 trin

#### 1. Installer Foundry Local

**Windows:**
```powershell
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Bekræft installationen:**
```bash
foundry --version
foundry server status
```

**Start Foundry Local til dette eksempel med en eksplicit port**

```bash
# Choose a port for this example; Foundry Local may otherwise use a dynamic port.
foundry server start --port 58123

# Or use a different port
foundry server start --port 58000
```

**Kontrollér, at det fungerer:**
```bash
# Check service status
foundry server status

# Test the endpoint
curl http://127.0.0.1:58123/v1/models
```
**Find tilgængelige modeller**
Hvis du vil se, hvilke modeller der er tilgængelige i din Foundry Local-instans, kan du forespørge på models-slutpunktet:

```bash
# cmd/bash/powershell
foundry model list
```

Brug af webslutpunkt 

```bash
# Windows PowerShell
powershell -Command "Invoke-RestMethod -Uri 'http://127.0.0.1:58123/v1/models' -Method Get"

# Or using curl (if available)
curl http://127.0.0.1:58123/v1/models
```

#### 2. Klon repositoryet, og installer afhængigheder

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

#### 3. Kør dit første eksempel

```bash
# Start Foundry Local and load a model
foundry run phi-4-mini

# Run the chat bootstrap sample
cd samples
python -m session01.chat_bootstrap "What is edge AI?"
```

**✅ Succes!** Du bør se et streamet svar om edge AI.

---

## 📦 Workshopressourcer

### Python-eksempler

Trinvise praktiske eksempler, der demonstrerer hvert koncept:

| Session | Eksempel | Beskrivelse | Køretid |
|---------|--------|-------------|----------|
| 1 | [`chat_bootstrap.py`](../../../Workshop/samples/session01/chat_bootstrap.py) | Grundlæggende chat og streaming | ~30 s |
| 2 | [`rag_pipeline.py`](../../../Workshop/samples/session02/rag_pipeline.py) | RAG med embeddings | ~45 s |
| 2 | [`rag_eval_ragas.py`](../../../Workshop/samples/session02/rag_eval_ragas.py) | Evaluering af RAG-kvalitet | ~60 s |
| 3 | [`benchmark_oss_models.py`](../../../Workshop/samples/session03/benchmark_oss_models.py) | Benchmarking af flere modeller | ~2-3 min |
| 4 | [`model_compare.py`](../../../Workshop/samples/session04/model_compare.py) | Sammenligning af SLM og LLM | ~45 s |
| 5 | [`agents_orchestrator.py`](../../../Workshop/samples/session05/agents_orchestrator.py) | System med flere agenter | ~60 s |
| 6 | [`models_router.py`](../../../Workshop/samples/session06/models_router.py) | Intentbaseret routing | ~45 s |
| 6 | [`models_pipeline.py`](../../../Workshop/samples/session06/models_pipeline.py) | Pipeline med flere trin | ~60 s |

### Jupyter-notebooks

Interaktiv udforskning med forklaringer og visualiseringer:

| Session | Notebook | Beskrivelse | Sværhedsgrad |
|---------|----------|-------------|------------|
| 1 | [`session01_chat_bootstrap.ipynb`](./notebooks/session01_chat_bootstrap.ipynb) | Grundlæggende chat og streaming | ⭐ Begynder |
| 2 | [`session02_rag_pipeline.ipynb`](./notebooks/session02_rag_pipeline.ipynb) | Byg et RAG-system | ⭐⭐ Mellemniveau |
| 2 | [`session02_rag_eval_ragas.ipynb`](./notebooks/session02_rag_eval_ragas.ipynb) | Evaluer RAG-kvalitet | ⭐⭐ Mellemniveau |
| 3 | [`session03_benchmark_oss_models.ipynb`](./notebooks/session03_benchmark_oss_models.ipynb) | Modelbenchmarking | ⭐⭐ Mellemniveau |
| 4 | [`session04_model_compare.ipynb`](./notebooks/session04_model_compare.ipynb) | Sammenligning af modeller | ⭐⭐ Mellemniveau |
| 5 | [`session05_agents_orchestrator.ipynb`](./notebooks/session05_agents_orchestrator.ipynb) | Agentorkestrering | ⭐⭐⭐ Avanceret |
| 6 | [`session06_models_router.ipynb`](./notebooks/session06_models_router.ipynb) | Intentbaseret routing | ⭐⭐⭐ Avanceret |
| 6 | [`session06_models_pipeline.ipynb`](./notebooks/session06_models_pipeline.ipynb) | Pipelineorkestrering | ⭐⭐⭐ Avanceret |

### Dokumentation

Omfattende vejledninger og referencer:

| Dokument | Beskrivelse | Bruges når |
|----------|-------------|----------|
| [QUICK_START.md](./QUICK_START.md) | Hurtig opsætningsvejledning | Du starter helt fra bunden |
| [QUICK_REFERENCE.md](./QUICK_REFERENCE.md) | Oversigt over kommandoer og API | Du har brug for hurtige svar |
| [FOUNDRY_SDK_QUICKREF.md](./FOUNDRY_SDK_QUICKREF.md) | SDK-mønstre og eksempler | Du skriver kode |
| [ENV_CONFIGURATION.md](./ENV_CONFIGURATION.md) | Vejledning til miljøvariabler | Du konfigurerer eksempler |
| [notebooks/TROUBLESHOOTING.md](./notebooks/TROUBLESHOOTING.md) | Almindelige problemer og løsninger | Du fejlsøger problemer |

---

## 🎓 Anbefalinger til læringsforløb

### For begyndere (3-4 timer)
1. ✅ Session 1: Kom godt i gang (fokusér på opsætning og grundlæggende chat)
2. ✅ Session 2: Grundlæggende RAG (spring evalueringen over i første omgang)
3. ✅ Session 3: Enkel benchmarking (kun 2 modeller)
4. ⏭️ Spring session 4-6 over indtil videre
5. 🔄 Vend tilbage til session 4-6, når du har bygget din første applikation

### For udviklere på mellemniveau (3 timer)
1. ⚡ Session 1: Hurtig validering af opsætningen
2. ✅ Session 2: Komplet RAG-pipeline med evaluering
3. ✅ Session 3: Fuld benchmarkpakke
4. ✅ Session 4: Modeloptimering
5. ✅ Session 5-6: Fokus på arkitekturmønstre

### For erfarne praktikere (2-3 timer)
1. ⚡ Session 1-3: Hurtig gennemgang og validering
2. ✅ Session 4: Dybtgående optimering
3. ✅ Session 5: Arkitektur med flere agenter
4. ✅ Session 6: Produktionsmønstre og skalering
5. 🚀 Udvid: Byg tilpasset routingslogik og hybride implementeringer

---

## Workshop-pakke med sessioner (Fokuserede laboratorieøvelser på 30 minutter)

Hvis du følger workshopformatet med 6 komprimerede sessioner, skal du bruge disse dedikerede vejledninger (hver svarer til og supplerer de bredere moduldokumenter ovenfor):

| Workshopsession | Vejledning | Hovedfokus |
|------------------|-------|------------|
| 1 | [Session01-GettingStartedFoundryLocal](./Session01-GettingStartedFoundryLocal.md) | Installation, validering, kørsel af phi og GPT-OSS-20B, acceleration |
| 2 | [Session02-BuildAISolutionsRAG](./Session02-BuildAISolutionsRAG.md) | Prompt engineering, RAG-mønstre, forankring i CSV-filer og dokumenter, migrering |
| 3 | [Session03-OpenSourceModels](./Session03-OpenSourceModels.md) | Hugging Face-integration, benchmarking, modelvalg |
| 4 | [Session04-CuttingEdgeModels](./Session04-CuttingEdgeModels.md) | SLM kontra LLM, WebGPU, Chainlit RAG, ONNX-acceleration |
| 5 | [Session05-AIPoweredAgents](./Session05-AIPoweredAgents.md) | Agentroller, hukommelse, værktøjer, orkestrering |
| 6 | [Session06-ModelsAsTools](./Session06-ModelsAsTools.md) | Routing, kædning, skaleringsvej til Azure |

Hver sessionsfil indeholder: resumé, læringsmål, demo-forløb på 30 minutter, startprojekt, valideringstjekliste, fejlfinding og henvisninger til det officielle Foundry Local Python SDK.

### Eksempelscripts

Installer workshopafhængigheder (Windows):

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

Hvis Foundry Local-tjenesten køres på en anden (Windows) maskine eller VM end macOS, skal du eksportere endpointet:

```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

| Session | Script(scripts) | Beskrivelse |
|---------|-----------|-------------|
| 1 | `samples/session01/chat_bootstrap.py` | Initialisering af tjeneste og streamingchat |
| 2 | `samples/session02/rag_pipeline.py` | Minimal RAG (indlejringer i hukommelsen) |
|   | `samples/session02/rag_eval_ragas.py` | RAG-evaluering med ragas-målinger |
| 3 | `samples/session03/benchmark_oss_models.py` | Benchmarking af latenstid og gennemløb for flere modeller |
| 4 | `samples/session04/model_compare.py` | Sammenligning af SLM og LLM (latenstid og eksempeloutput) |
| 5 | `samples/session05/agents_orchestrator.py` | Forskningspipeline med to agenter → redaktionel pipeline |
| 6 | `samples/session06/models_router.py` | Demo af hensigtsbaseret routing |
|   | `samples/session06/models_pipeline.py` | Planlægning i flere trin/udfør/forfiningskæde |

### Miljøvariabler (Fælles for alle eksempler)

| Variabel | Formål | Eksempel |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | Standardalias for én model til grundlæggende eksempler | `qwen3-0.6b` |
| `SLM_ALIAS` / `LLM_ALIAS` | Eksplicit SLM kontra større model til sammenligning | `qwen3-0.6b` / `qwen2.5-7b` |
| `BENCH_MODELS` | Kommasepareret liste over aliaser til benchmarking | `qwen2.5-0.5b,mistral-7b-v0.2` |
| `BENCH_ROUNDS` | Gentagelser pr. model i benchmarken | `3` |
| `BENCH_PROMPT` | Prompt, der bruges i benchmarken | `Explain retrieval augmented generation briefly.` |
| `EMBED_MODEL` | Sentence-transformers-indlejringsmodel | `sentence-transformers/all-MiniLM-L6-v2` |
| `RAG_QUESTION` | tilsidesæt testforespørgslen til RAG-pipelinen | `Why use RAG with local inference?` |
| `AGENT_QUESTION` | Tilsidesæt forespørgslen til agentpipelinen | `Explain why edge AI matters for compliance.` |
| `AGENT_MODEL_PRIMARY` | Modelalias til researchagenten | `qwen3-0.6b` |
| `AGENT_MODEL_EDITOR` | Modelalias til redaktøragenten (kan være forskellig) | `gpt-oss-20b` |
| `SHOW_USAGE` | Når `1`, udskriver det tokenforbruget for hver fuldførelse | `1` |
| `RETRY_ON_FAIL` | Når `1`, prøves der én gang til ved midlertidige chatfejl | `1` |
| `RETRY_BACKOFF` | Sekunder, der skal ventes før et nyt forsøg | `1.0` |

Hvis en variabel ikke er angivet, bruger scripts fornuftige standardværdier. Til demoer med én model behøver du typisk kun `FOUNDRY_LOCAL_ALIAS`.

### Hjælpemodul

Alle eksempler bruger nu den samme hjælpefunktion `samples/workshop_utils.py` der leverer:

* Cachelagret `FoundryLocalManager` + oprettelse af OpenAI-klient
* `chat_once()` hjælpefunktion med valgfrit nyt forsøg + udskrivning af forbrug
* Enkel rapportering af tokenforbrug (aktivér via `SHOW_USAGE=1`)

Dette mindsker gentagelser og fremhæver bedste praksis for effektiv orkestrering af lokale modeller.

## Valgfrie forbedringer (På tværs af sessioner)

| Tema | Forbedring | Sessioner | Miljøvariabel / Skift |
|-------|-------------|----------|--------------|
| Determinisme | Fast temperatur + stabile prompt-sæt | 1–6 | Angiv `temperature=0`, `top_p=1` |
| Synlighed af tokenforbrug | Konsekvent omkostnings/effektivitet i undervisningen | 1–6 | `SHOW_USAGE=1` |
| Streaming af første token | Måling af oplevet latenstid | 1,3,4,6 | `BENCH_STREAM=1` (benchmark) |
| Robusthed ved nye forsøg | Håndterer midlertidig koldstart | Alle | `RETRY_ON_FAIL=1` + `RETRY_BACKOFF` |
| Agenter med flere modeller | Heterogen specialisering af roller | 5 | `AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR` |
| Adaptiv routing | Hensigt + omkostningsheuristikker | 6 | Udvid routeren med eskaleringslogik |
| Vektorhukommelse | Langsigtet semantisk genkaldelse | 2,5,6 | Integrér FAISS/Chroma-indlejringsindeks |
| Eksport af spor | Revision og evaluering | 2,5,6 | Tilføj JSON-linjer for hvert trin |
| Kvalitetsrubrikker | Kvalitativ sporing | 3–6 | Sekundære scoringsprompts |
| Smoke-tests | Hurtig validering før workshoppen | Alle | `python Workshop/tests/smoke.py` |

### Deterministisk hurtig start

```powershell
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
python Workshop\tests\smoke.py
```

Forvent stabile tokenantal på tværs af gentagne, identiske input.

### RAG-evaluering (Session 2)

Brug `rag_eval_ragas.py` til at beregne svarrelevans, trofasthed og kontekstpræcision på et lille syntetisk datasæt:

```powershell
cd Workshop/samples
python -m session02.rag_eval_ragas
```

Udvid ved at angive en større JSONL-fil med spørgsmål, kontekster og ground truths, og konvertér den derefter til et Hugging Face `Dataset`.

## Appendiks om CLI-kommandoers nøjagtighed

Workshoppen bruger bevidst kun de aktuelt dokumenterede / stabile Foundry Local CLI-kommandoer.

### Henviste stabile kommandoer

| Kategori | Kommando | Formål |
|----------|---------|---------|
| Grundlæggende | `foundry --version` | Vis installeret version |
| Tjeneste | `foundry server start` | Start lokal tjeneste (hvis ikke automatisk) |
| Tjeneste | `foundry server status` | Vis tjenestestatus |
| Modeller | `foundry model list` | Vis katalog / tilgængelige modeller |
| Modeller | `foundry model download <alias>` | Download modelvægte til cachen |
| Modeller | `foundry run <alias>` | Kør en model; CLI'en downloader den om nødvendigt |
| Modeller | `foundry model unload <alias>` | Fjern en model fra hukommelsen |
| Modeller | `foundry complete <model> "<prompt>"` | Send en engangsprompt |
| Tjeneste | `foundry server stop` | Stop Foundry Local-serveren |
| Cache | `foundry cache remove <alias>` | Fjern en cachelagret model |
| Cache | `foundry cache list` | Vis cachelagrede (downloadede) modeller |

### Mønster for engangsprompt

I stedet for den forældede `model chat` underkommando skal du bruge:

```powershell
foundry complete <alias> "Your question here"
```

Dette udfører en enkelt prompt/og afslutter derefter svarcyklussen.

### Fjernede / Mønstre, der bør undgås

| Forældet / Udokumenteret | Erstatning / Vejledning |
|---------------------------|------------------------|
| `foundry model chat <model> "..."` | `foundry complete <model> "..."` |
| `foundry model list --running` | Brug almindelig `foundry model list` |
| `foundry model list --cached` | Brug `foundry cache list` |
| `foundry model stats <model>` | Brug benchmark-Python-script + OS-værktøjer (Jobliste / `nvidia-smi`) |
| `foundry model benchmark ...` | `samples/session03/benchmark_oss_models.py` |

### Benchmarking og telemetri

- Latenstid, p95, tokens/sek.: `samples/session03/benchmark_oss_models.py`
- Latenstid for første token (streaming): angiv `BENCH_STREAM=1`
- Ressourceforbrug: OS-overvågningsværktøjer (Jobliste, Aktivitetsovervågning, `nvidia-smi`).

Når nye CLI-telemetrikommandoer bliver stabile upstream, kan de indarbejdes med minimale ændringer i sessions-Markdownfilerne.

### Automatiseret lint-kontrol

En automatiseret linter forhindrer, at forældede CLI-mønstre genindføres i afgrænsede kodeblokke i Markdown-filer:

Script: `Workshop/scripts/lint_markdown_cli.py`

Forældede mønstre blokeres i kodeafsnit.

Anbefalede erstatninger:
| Forældet | Erstatning |
|------------|-------------|
| `foundry model chat <a> "..."` | `foundry complete <a> "..."` |
| `model list --running` | `model list` |
| `model list --cached` | `cache list` |
| `model stats` | Benchmarkscript + systemværktøjer |
| `model benchmark` | `samples/session03/benchmark_oss_models.py` |
| `model list --available` | `model list` |

Kør lokalt:
```powershell
python Workshop\scripts\lint_markdown_cli.py --verbose
```

GitHub Action: `.github/workflows/markdown-cli-lint.yml` kører ved hver push og PR.

Valgfri pre-commit-hook:
```bash
echo "python Workshop/scripts/lint_markdown_cli.py" > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```

## Hurtig migrationstabel fra CLI til SDK

| Opgave | CLI-engangskommando | SDK (Python) Tilsvarende | Bemærkninger |
|------|---------------|-------------------------|-------|
| Kør en model én gang (prompt) | `foundry complete qwen3-0.6b "Hello"` | Initialisér `FoundryLocalManager` med `Configuration`, brug `manager.catalog.get_model("qwen3-0.6b")`, download/indlæs den, kald `manager.start_web_service()`, og brug derefter `manager.urls[0] + "/v1"` | SDK 2.5.0-singleton og valgfrit mønster med webtjeneste |
| Download (cache) model | `foundry model download qwen2.5-0.5b` | `model = manager.catalog.get_model("qwen2.5-0.5b"); model.download()` | Find modellen i SDK-kataloget |
| Vis katalog | `foundry model list` | `# use manager for each alias or maintain known list` | CLI'en samler resultater; SDK'et instansierer aktuelt modeller pr. alias |
| Vis cachelagrede modeller | `foundry cache list` | Brug Foundry Local CLI til at inspicere downloadede modeller | SDK 2.5.0 håndterer modeller via kataloget |
| Hent endpoint-URL | (implicit) | `manager.urls[0] + "/v1"` | Kræver konfiguration af den valgfrie webtjeneste |
| Indlæs en model på forhånd | `foundry run <alias>` derefter første prompt | `chat_once(alias, messages=[...])` (hjælpefunktion) | Hjælpefunktioner håndterer opvarmning af den indledende koldstartslatenstid |
| Mål latenstid | `python -m session03.benchmark_oss_models` | `import benchmark_oss_models` (eller nyt eksportscript) | Foretræk scriptet for ensartede målinger |
| Stop / fjern modellen fra hukommelsen | `foundry model unload <alias>` | (Ikke tilgængeligt – genstart tjeneste / proces) | Normalt ikke nødvendigt i workshopforløbet |
| Hent tokenforbrug | (vis output) | `resp.usage.total_tokens` | Tilgængeligt, hvis backend'en returnerer et forbrugsobjekt |

## Eksport af benchmark til Markdown

Brug scriptet `Workshop/scripts/export_benchmark_markdown.py` til at køre en ny benchmark (samme logik som `samples/session03/benchmark_oss_models.py`) og generere en GitHub-venlig Markdown-tabel samt rå JSON.

### Eksempel

```powershell
python Workshop\scripts\export_benchmark_markdown.py --models "qwen2.5-0.5b,mistral-7b-v0.2" --prompt "Explain retrieval augmented generation briefly." --rounds 3 --output benchmark_report.md
```

Genererede filer:
| Fil | Indhold |
|------|----------|
| `benchmark_report.md` | Markdown-tabel + fortolkningsforslag |
| `benchmark_report.json` | Rå målingsarray (til sammenligning / sporing af tendenser) |

Angiv `BENCH_STREAM=1` i miljøet for at medtage latenstid for første token, hvis det understøttes.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->