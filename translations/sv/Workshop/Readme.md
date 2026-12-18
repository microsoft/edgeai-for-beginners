# EdgeAI för nybörjare – workshop

> **Praktisk lärstig för att bygga produktionsklara Edge AI-applikationer**
>
> Lär dig lokal AI-distribution med Microsoft Foundry Local, från den första chattkompletteringen till orkestrering av flera agenter i 6 stegvisa sessioner.

---

## 🎯 Introduktion

Välkommen till **workshopen EdgeAI för nybörjare** – din praktiska, handfasta guide till att bygga intelligenta applikationer som körs helt på lokal hårdvara. Den här workshopen omvandlar teoretiska Edge AI-koncept till färdigheter för verkliga tillämpningar genom alltmer utmanande övningar med Microsoft Foundry Local och små språkmodeller (SLM:er).

### Varför den här workshopen?

**Edge AI-revolutionen är här**

Organisationer över hela världen går från molnberoende AI till edge computing av tre viktiga skäl:

1. **Integritet och efterlevnad** – Bearbeta känsliga data lokalt utan att överföra dem till molnet (HIPAA, GDPR, finansiella regelverk)
2. **Prestanda** – Eliminera nätverksfördröjning (50–500 ms lokalt jämfört med 500–2 000 ms tur och retur via molnet)
3. **Kostnadskontroll** – Slipp API-kostnader per token och skala utan molnutgifter

**Men Edge AI fungerar annorlunda**

Att köra AI lokalt kräver nya färdigheter:
- Val och optimering av modeller för begränsade resurser
- Hantering av lokala tjänster och hårdvaruacceleration
- Promptutformning för mindre modeller
- Mönster för produktionsdistribution på kantenheter

**Den här workshopen ger dig dessa färdigheter**

Under sex fokuserade sessioner går du från ett enkelt lokalt chatt-exempel till jämförelse av modeller, hämtning och mönster för flera agenter. Välj valfria övningar utifrån din konfiguration och tillgängliga tid.

---

## 📚 Lärandemål

När du har slutfört workshopen kommer du att kunna:

### Grundläggande kompetenser
1. **Distribuera och hantera lokala AI-tjänster**
   - Installera och konfigurera Microsoft Foundry Local
   - Välja lämpliga modeller för edge-distribution
   - Hantera modellens livscykel (nedladdning, inläsning, cachelagring)
   - Övervaka resursanvändning och optimera prestanda

2. **Bygga AI-drivna applikationer**
   - Implementera lokalt chattkomplettering som är kompatibel med OpenAI
   - Utforma effektiva prompter för små språkmodeller
   - Hantera strömmande svar för bättre användarupplevelse
   - Integrera lokala modeller i befintliga applikationer

3. **Skapa RAG- (generering med förstärkt hämtning) system**
   - Bygga semantisk sökning med inbäddningar
   - Förankra LLM-svar i domänspecifik kunskap
   - Utvärdera RAG-kvalitet med branschstandardiserade mätvärden
   - Skala från prototyp till produktion

4. **Optimera modellprestanda**
   - Jämföra flera modeller för ditt användningsfall
   - Mäta fördröjning, genomströmning och tid till första token
   - Välja optimala modeller utifrån hastighet/kvalitetsavvägningar
   - Jämföra avvägningarna mellan SLM och LLM i verkliga scenarier

5. **Orkestrera system med flera agenter**
   - Utforma specialiserade agenter för olika uppgifter
   - Implementera agentminne och kontexthantering
   - Samordna agenter i komplexa arbetsflöden
   - Dirigera förfrågningar på ett intelligent sätt mellan flera modeller

6. **Distribuera produktionsklara lösningar**
   - Implementera felhantering och återförsökslogik
   - Övervaka tokenanvändning och systemresurser
   - Bygga skalbara arkitekturer med mönster där modeller används som verktyg
   - Planera migreringsvägar från edge till hybrid (edge + moln)

---

## 🎓 Läranderesultat

### Det här kommer du att bygga

När workshopen är slut har du skapat:

| Session | Leverans | Demonstrerade färdigheter |
|---------|-------------|---------------------|
| **1** | Chattapplikation med strömmande svar | Konfiguration av tjänst, grundläggande kompletteringar, användarupplevelse för strömning |
| **2** | RAG-system med utvärdering | Inbäddningar, semantisk sökning, kvalitetsmått |
| **3** | Testsvit för flera modeller | Prestandamätning, modelljämförelse |
| **4** | Jämförelse av SLM och LLM | Avvägningsanalys, optimeringsstrategier |
| **5** | Orkestrerare för flera agenter | Agentutformning, minneshantering, samordning |
| **6** | Intelligent routningssystem | Avsiktsidentifiering, modellval, skalbarhet |

### Kompetensmatris

| Kompetensnivå | Session 1–2 | Session 3–4 | Session 5–6 |
|-------------|-------------|-------------|-------------|
| **Nybörjare** | ✅ Konfiguration och grunder | ⚠️ Utmanande | ❌ För avancerat |
| **Medelnivå** | ✅ Snabb repetition | ✅ Centralt lärande | ⚠️ Utmanande mål |
| **Avancerad** | ✅ Gå igenom utan problem | ✅ Fördjupning | ✅ Produktionsmönster |

### Färdigheter för arbetslivet

**Efter den här workshopen är du redo att:**

✅ **Bygga applikationer med integritet i första rummet**
- Vårdapplikationer som hanterar PHI/PII lokalt
- Finansiella tjänster med krav på regelefterlevnad
- Offentliga system med krav på datasuveränitet

✅ **Optimera för edge-miljöer**
- IoT-enheter med begränsade resurser
- Mobilapplikationer som fungerar offline i första hand
- Realtidssystem med låg fördröjning

✅ **Utforma intelligenta arkitekturer**
- System med flera agenter för komplexa arbetsflöden
- Hybrida edge-moln-distributioner
- Kostnadsoptimerad AI-infrastruktur

✅ **Leda Edge AI-initiativ**
- Utvärdera om Edge AI är lämpligt för projekt
- Välja lämpliga modeller och ramverk
- Utforma skalbara lokala AI-lösningar

---

## 🗺️ Workshopens upplägg

### Översikt över sessionerna (6 sessioner × 30 minuter = 3 timmar)

| Session | Ämne | Fokus | Längd |
|---------|-------|-------|----------|
| **1** | Kom igång med Foundry Local | Installera, verifiera, första kompletteringarna | 30 min |
| **2** | Bygga AI-lösningar med RAG | Promptutformning, inbäddningar, utvärdering | 30 min |
| **3** | Modeller med öppen källkod | Upptäckt, jämförelse och val av modeller | 30 min |
| **4** | Banbrytande modeller | SLM jämfört med LLM, optimering, ramverk | 30 min |
| **5** | AI-drivna agenter | Agentutformning, orkestrering, minne | 30 min |
| **6** | Modeller som verktyg | Routning, kedjning, skalningsstrategier | 30 min |

---

## 🚀 Snabbstart

### Förutsättningar

**Systemkrav:**
- **Operativsystem**: Windows 10/11, macOS 11+ eller Linux (Ubuntu 20.04+)
- **RAM**: Minst 8 GB, 16 GB eller mer rekommenderas
- **Lagring**: Minst 10 GB ledigt utrymme för modeller
- **Processor**: Modern processor med stöd för AVX2
- **GPU** (valfritt): CUDA-kompatibel eller Qualcomm NPU för acceleration

**Programvarukrav:**
- **Python 3.11+** ([Ladda ned](https://www.python.org/downloads/))
- **Microsoft Foundry Local** ([Installationsguide](#1-install-foundry-local))
- **Git** ([Ladda ned](https://git-scm.com/downloads))
- **Visual Studio Code** (rekommenderas) ([Ladda ned](https://code.visualstudio.com/))

### Konfiguration i 3 steg

#### 1. Installera Foundry Local

**Windows:**
```powershell
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Verifiera installationen:**
```bash
foundry --version
foundry server status
```

**Starta Foundry Local för det här exemplet med en uttryckligt angiven port**

```bash
# Choose a port for this example; Foundry Local may otherwise use a dynamic port.
foundry server start --port 58123

# Or use a different port
foundry server start --port 58000
```

**Verifiera att det fungerar:**
```bash
# Check service status
foundry server status

# Test the endpoint
curl http://127.0.0.1:58123/v1/models
```
**Hitta tillgängliga modeller**
Om du vill se vilka modeller som är tillgängliga i din Foundry Local-instans kan du fråga modellernas slutpunkt:

```bash
# cmd/bash/powershell
foundry model list
```

Använda webbslutpunkten 

```bash
# Windows PowerShell
powershell -Command "Invoke-RestMethod -Uri 'http://127.0.0.1:58123/v1/models' -Method Get"

# Or using curl (if available)
curl http://127.0.0.1:58123/v1/models
```

#### 2. Klona databasen och installera beroenden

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

#### 3. Kör ditt första exempel

```bash
# Start Foundry Local and load a model
foundry run phi-4-mini

# Run the chat bootstrap sample
cd samples
python -m session01.chat_bootstrap "What is edge AI?"
```

**✅ Klart!** Du bör se ett strömmande svar om Edge AI.

---

## 📦 Workshopresurser

### Python-exempel

Stegvisa praktiska exempel som demonstrerar varje koncept:

| Session | Exempel | Beskrivning | Körtid |
|---------|--------|-------------|----------|
| 1 | [`chat_bootstrap.py`](../../../Workshop/samples/session01/chat_bootstrap.py) | Grundläggande chatt och strömning | ~30s |
| 2 | [`rag_pipeline.py`](../../../Workshop/samples/session02/rag_pipeline.py) | RAG med inbäddningar | ~45s |
| 2 | [`rag_eval_ragas.py`](../../../Workshop/samples/session02/rag_eval_ragas.py) | Utvärdering av RAG-kvalitet | ~60s |
| 3 | [`benchmark_oss_models.py`](../../../Workshop/samples/session03/benchmark_oss_models.py) | Jämförelse av flera modeller | ~2–3 min |
| 4 | [`model_compare.py`](../../../Workshop/samples/session04/model_compare.py) | Jämförelse av SLM och LLM | ~45s |
| 5 | [`agents_orchestrator.py`](../../../Workshop/samples/session05/agents_orchestrator.py) | System med flera agenter | ~60s |
| 6 | [`models_router.py`](../../../Workshop/samples/session06/models_router.py) | Avsiktsbaserad routning | ~45s |
| 6 | [`models_pipeline.py`](../../../Workshop/samples/session06/models_pipeline.py) | Arbetsflöde i flera steg | ~60s |

### Jupyter-anteckningsböcker

Interaktiv utforskning med förklaringar och visualiseringar:

| Session | Anteckningsbok | Beskrivning | Svårighetsgrad |
|---------|----------|-------------|------------|
| 1 | [`session01_chat_bootstrap.ipynb`](./notebooks/session01_chat_bootstrap.ipynb) | Grunder i chatt och strömning | ⭐ Nybörjare |
| 2 | [`session02_rag_pipeline.ipynb`](./notebooks/session02_rag_pipeline.ipynb) | Bygg ett RAG-system | ⭐⭐ Medelnivå |
| 2 | [`session02_rag_eval_ragas.ipynb`](./notebooks/session02_rag_eval_ragas.ipynb) | Utvärdera RAG-kvalitet | ⭐⭐ Medelnivå |
| 3 | [`session03_benchmark_oss_models.ipynb`](./notebooks/session03_benchmark_oss_models.ipynb) | Jämförelse av modeller | ⭐⭐ Medelnivå |
| 4 | [`session04_model_compare.ipynb`](./notebooks/session04_model_compare.ipynb) | Modelljämförelse | ⭐⭐ Medelnivå |
| 5 | [`session05_agents_orchestrator.ipynb`](./notebooks/session05_agents_orchestrator.ipynb) | Agentorkestrering | ⭐⭐⭐ Avancerad |
| 6 | [`session06_models_router.ipynb`](./notebooks/session06_models_router.ipynb) | Avsiktsroutning | ⭐⭐⭐ Avancerad |
| 6 | [`session06_models_pipeline.ipynb`](./notebooks/session06_models_pipeline.ipynb) | Arbetsflödesorkestrering | ⭐⭐⭐ Avancerad |

### Dokumentation

Omfattande guider och referensmaterial:

| Dokument | Beskrivning | Använd när |
|----------|-------------|----------|
| [QUICK_START.md](./QUICK_START.md) | Snabbguide för konfiguration | Börjar från början |
| [QUICK_REFERENCE.md](./QUICK_REFERENCE.md) | Lathund för kommandon och API:er | Behöver snabba svar |
| [FOUNDRY_SDK_QUICKREF.md](./FOUNDRY_SDK_QUICKREF.md) | SDK-mönster och exempel | Skriver kod |
| [ENV_CONFIGURATION.md](./ENV_CONFIGURATION.md) | Guide till miljövariabler | Konfigurerar exempel |
| [anteckningsböcker/TROUBLESHOOTING.md](./notebooks/TROUBLESHOOTING.md) | Vanliga problem och lösningar | Felsöker problem |

---

## 🎓 Rekommendationer för lärstigen

### För nybörjare (3–4 timmar)
1. ✅ Session 1: Kom igång (fokusera på konfiguration och grundläggande chatt)
2. ✅ Session 2: Grunderna i RAG (hoppa över utvärdering till en början)
3. ✅ Session 3: Enkel jämförelse (endast 2 modeller)
4. ⏭️ Hoppa över session 4–6 tills vidare
5. 🔄 Återvänd till session 4–6 när du har byggt din första applikation

### För utvecklare på medelnivå (3 timmar)
1. ⚡ Session 1: Snabb kontroll av konfigurationen
2. ✅ Session 2: Komplett RAG-pipeline med utvärdering
3. ✅ Session 3: Fullständig jämförelsesvit
4. ✅ Session 4: Modelloptimering
5. ✅ Session 5–6: Fokusera på arkitekturmönster

### För avancerade användare (2–3 timmar)
1. ⚡ Session 1–3: Snabb repetition och verifiering
2. ✅ Session 4: Fördjupning i optimering
3. ✅ Session 5: Arkitektur med flera agenter
4. ✅ Session 6: Produktionsmönster och skalning
5. 🚀 Utöka: Bygg anpassad routningslogik och hybrida distributioner

---

## Workshopens sessionspaket (Fokuserade 30-minuterslabb)

Om du följer den komprimerade workshopen med 6 sessioner kan du använda de här särskilda guiderna (var och en motsvarar och kompletterar de övergripande moduldokumenten ovan):

| Workshopsession | Guide | Huvudfokus |
|------------------|-------|------------|
| 1 | [Session01-GettingStartedFoundryLocal](./Session01-GettingStartedFoundryLocal.md) | Installera, verifiera, köra phi och GPT-OSS-20B, acceleration |
| 2 | [Session02-BuildAISolutionsRAG](./Session02-BuildAISolutionsRAG.md) | Promptutformning, RAG-mönster, förankring i CSV och dokument, migrering |
| 3 | [Session03-OpenSourceModels](./Session03-OpenSourceModels.md) | Hugging Face-integrering, jämförelse, modellval |
| 4 | [Session04-CuttingEdgeModels](./Session04-CuttingEdgeModels.md) | SLM jämfört med LLM, WebGPU, Chainlit RAG, ONNX-acceleration |
| 5 | [Session05-AIPoweredAgents](./Session05-AIPoweredAgents.md) | Agentroller, minne, verktyg, orkestrering |
| 6 | [Session06-ModelsAsTools](./Session06-ModelsAsTools.md) | Routning, kedjning, skalningsväg till Azure |

Varje sessionsfil innehåller: sammanfattning, lärandemål, demoagenda på 30 minuter, startprojekt, valideringschecklista, felsökning och referenser till det officiella Foundry Local Python SDK.

### Exempelskript

Installera workshopens beroenden (Windows):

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

Om du kör Foundry Local-tjänsten på en annan (Windows) dator eller virtuell maskin än macOS exporterar du slutpunkten:

```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

| Session | Skript(er) | Beskrivning |
|---------|-----------|-------------|
| 1 | `samples/session01/chat_bootstrap.py` | Starta tjänsten och chatta med strömmande svar |
| 2 | `samples/session02/rag_pipeline.py` | Minimal RAG (inbäddningar i minnet) |
|   | `samples/session02/rag_eval_ragas.py` | RAG-utvärdering med ragas-mått |
| 3 | `samples/session03/benchmark_oss_models.py` | Jämförelse av fördröjning och genomströmning för flera modeller |
| 4 | `samples/session04/model_compare.py` | Jämförelse mellan SLM och LLM (fördröjning och exempelutdata) |
| 5 | `samples/session05/agents_orchestrator.py` | Forskningspipeline med två agenter → redaktionell pipeline |
| 6 | `samples/session06/models_router.py` | Demo av avsiktsbaserad dirigering |
|   | `samples/session06/models_pipeline.py` | Plan i flera steg/utför/förfina kedjan |

### Miljövariabler (Gemensamma för exemplen)

| Variabel | Syfte | Exempel |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | Standardalias för en enda modell i grundläggande exempel | `qwen3-0.6b` |
| `SLM_ALIAS` / `LLM_ALIAS` | Uttryckligt val av SLM jämfört med en större modell | `qwen3-0.6b` / `qwen2.5-7b` |
| `BENCH_MODELS` | Kommaseparerad lista över alias att jämföra | `qwen2.5-0.5b,mistral-7b-v0.2` |
| `BENCH_ROUNDS` | Antal upprepningar per modell i riktmärket | `3` |
| `BENCH_PROMPT` | Prompt som används vid riktmärkesmätning | `Explain retrieval augmented generation briefly.` |
| `EMBED_MODEL` | Inbäddningsmodell för Sentence Transformers | `sentence-transformers/all-MiniLM-L6-v2` |
| `RAG_QUESTION` | Åsidosätt testfrågan för RAG-pipelinen | `Why use RAG with local inference?` |
| `AGENT_QUESTION` | Åsidosätt frågan för agentpipelinen | `Explain why edge AI matters for compliance.` |
| `AGENT_MODEL_PRIMARY` | Modellalias för forskningsagenten | `qwen3-0.6b` |
| `AGENT_MODEL_EDITOR` | Modellalias för redigeringsagenten (kan skilja sig åt) | `gpt-oss-20b` |
| `SHOW_USAGE` | När `1`, skrivs tokenanvändningen ut för varje slutförd körning | `1` |
| `RETRY_ON_FAIL` | När `1`, görs ett nytt försök vid tillfälliga chattfel | `1` |
| `RETRY_BACKOFF` | Sekunder att vänta före nytt försök | `1.0` |

Om en variabel inte har angetts använder skripten lämpliga standardvärden. För demonstrationer med en enda modell behöver du vanligtvis bara `FOUNDRY_LOCAL_ALIAS`.

### Hjälpmodul

Alla exempel delar nu en hjälpfunktion `samples/workshop_utils.py` som tillhandahåller:

* Cachelagrad `FoundryLocalManager` + skapande av OpenAI-klient
* `chat_once()` hjälpfunktion med valfria återförsök och utskrift av användning
* Enkel rapportering av tokenanvändning (aktivera med `SHOW_USAGE=1`)

Detta minskar duplicering och lyfter fram bästa praxis för effektiv orkestrering av lokala modeller.

## Valfria förbättringar (Gemensamma för sessionerna)

| Tema | Förbättring | Sessioner | Miljövariabel / Växel |
|-------|-------------|----------|--------------|
| Determinism | Fast temperatur och stabila promptuppsättningar | 1–6 | Ange `temperature=0`, `top_p=1` |
| Synlighet för tokenanvändning | Konsekvent kostnads-/effektivitetsundervisning | 1–6 | `SHOW_USAGE=1` |
| Första token vid strömning | Mått på upplevd fördröjning | 1,3,4,6 | `BENCH_STREAM=1` (riktmärke) |
| Tålighet mot återförsök | Hanterar tillfälliga problem vid kallstart | Alla | `RETRY_ON_FAIL=1` + `RETRY_BACKOFF` |
| Agenter med flera modeller | Specialisering av olika roller | 5 | `AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR` |
| Adaptiv dirigering | Heuristik för avsikt och kostnad | 6 | Utöka dirigeringen med eskaleringslogik |
| Vektorminne | Långsiktig semantisk återkallning | 2,5,6 | Integrera FAISS/Chroma-inbäddningsindex |
| Spårningsexport | Granskning och utvärdering | 2,5,6 | Lägg till JSON-rader för varje steg |
| Kvalitetsrubriker | Kvalitativ uppföljning | 3–6 | Sekundära bedömningsprompter |
| Snabbtester | Snabb validering före workshopen | Alla | `python Workshop/tests/smoke.py` |

### Deterministisk snabbstart

```powershell
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
python Workshop\tests\smoke.py
```

Förvänta dig stabila tokenantal för identiska indata som upprepas.

### RAG-utvärdering (Session 2)

Använd `rag_eval_ragas.py` för att beräkna svarens relevans, trohet och kontextprecision för en liten syntetisk datamängd:

```powershell
cd Workshop/samples
python -m session02.rag_eval_ragas
```

Utöka genom att tillhandahålla en större JSONL-fil med frågor, kontexter och referenssvar och sedan konvertera den till ett Hugging Face `Dataset`.

## Bilaga: korrekthet för CLI-kommandon

Workshopen använder medvetet endast / stabila Foundry Local CLI-kommandon som för närvarande är dokumenterade.

### Dokumenterade stabila kommandon

| Kategori | Kommando | Syfte |
|----------|---------|---------|
| Grundläggande | `foundry --version` | Visa installerad version |
| Tjänst | `foundry server start` | Starta den lokala tjänsten (om den inte startas automatiskt) |
| Tjänst | `foundry server status` | Visa tjänstens status |
| Modeller | `foundry model list` | Visa katalog / tillgängliga modeller |
| Modeller | `foundry model download <alias>` | Hämta modellvikter till cacheminnet |
| Modeller | `foundry run <alias>` | Kör en modell; CLI laddar ned den vid behov |
| Modeller | `foundry model unload <alias>` | Lossa en modell från minnet |
| Modeller | `foundry complete <model> "<prompt>"` | Skicka en prompt som körs en gång |
| Tjänst | `foundry server stop` | Stoppa Foundry Local-servern |
| Cacheminne | `foundry cache remove <alias>` | Ta bort en cachelagrad modell |
| Cacheminne | `foundry cache list` | Visa cachelagrade (nedladdade) modeller |

### Mönster för prompt som körs en gång

I stället för det föråldrade `model chat` underkommandot använder du:

```powershell
foundry complete <alias> "Your question here"
```

Detta kör en enda prompt/och avslutar sedan svarscykeln.

### Borttagna / Mönster att undvika

| Föråldrat / Odokumenterat | Ersättning / Vägledning |
|---------------------------|------------------------|
| `foundry model chat <model> "..."` | `foundry complete <model> "..."` |
| `foundry model list --running` | Använd vanlig `foundry model list` |
| `foundry model list --cached` | Använd `foundry cache list` |
| `foundry model stats <model>` | Använd riktmärkesskriptet i Python tillsammans med OS-verktyg (Aktivitetshanteraren / `nvidia-smi`) |
| `foundry model benchmark ...` | `samples/session03/benchmark_oss_models.py` |

### Riktmärkesmätning och telemetri

- Fördröjning, p95, token/sek: `samples/session03/benchmark_oss_models.py`
- Fördröjning till första token (strömning): ange `BENCH_STREAM=1`
- Resursanvändning: OS-övervakningsverktyg (Aktivitetshanteraren, Aktivitetskontroll, `nvidia-smi`).

När nya CLI-telemetrikommandon blir stabila uppströms kan de införas med minimala ändringar i sessionsfilerna i Markdown.

### Automatiserad lintkontroll

En automatiserad linter förhindrar att föråldrade CLI-mönster återinförs i kodblock i Markdown-filer:

Skript: `Workshop/scripts/lint_markdown_cli.py`

Föråldrade mönster blockeras i kodblock.

Rekommenderade ersättningar:
| Föråldrat | Ersättning |
|------------|-------------|
| `foundry model chat <a> "..."` | `foundry complete <a> "..."` |
| `model list --running` | `model list` |
| `model list --cached` | `cache list` |
| `model stats` | Riktmärkeskript + systemverktyg |
| `model benchmark` | `samples/session03/benchmark_oss_models.py` |
| `model list --available` | `model list` |

Kör lokalt:
```powershell
python Workshop\scripts\lint_markdown_cli.py --verbose
```

GitHub-åtgärd: `.github/workflows/markdown-cli-lint.yml` körs vid varje push och pull request.

Valfri pre-commit-hook:
```bash
echo "python Workshop/scripts/lint_markdown_cli.py" > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```

## Snabbtabell för migrering från CLI till SDK

| Uppgift | CLI-kommando på en rad | SDK (Python) motsvarighet | Anteckningar |
|------|---------------|-------------------------|-------|
| Kör en modell en gång (prompt) | `foundry complete qwen3-0.6b "Hello"` | Initiera `FoundryLocalManager` med `Configuration`, använd `manager.catalog.get_model("qwen3-0.6b")`, ladda ned/den, anropa `manager.start_web_service()`och använd sedan `manager.urls[0] + "/v1"` | SDK 2.5.0:s singleton och valfria webbservicemönster |
| Ladda ned (cacheminne) modell | `foundry model download qwen2.5-0.5b` | `model = manager.catalog.get_model("qwen2.5-0.5b"); model.download()` | Hämta modellen från SDK-katalogen |
| Visa katalog | `foundry model list` | `# use manager for each alias or maintain known list` | CLI samlar resultaten; SDK-instansiering sker för närvarande per alias |
| Visa cachelagrade modeller | `foundry cache list` | Använd Foundry Local CLI för att granska nedladdade modeller | SDK 2.5.0 hanterar modeller via katalogen |
| Hämta slutpunkts-URL | (implicit) | `manager.urls[0] + "/v1"` | Kräver konfiguration av den valfria webbservicen |
| Värm upp en modell | `foundry run <alias>` och sedan den första prompten | `chat_once(alias, messages=[...])` (verktyg) | Verktygen hanterar uppvärmning av den initiala kallstartsfördröjningen |
| Mät fördröjning | `python -m session03.benchmark_oss_models` | `import benchmark_oss_models` (eller nytt exportskript) | Använd helst skript för konsekventa mätvärden |
| Stoppa / lossa modellen | `foundry model unload <alias>` | (Exponeras inte – starta om tjänsteprocessen / process) | Vanligtvis inte nödvändigt för workshopflödet |
| Hämta tokenanvändning | (visa utdata) | `resp.usage.total_tokens` | Tillhandahålls om serverdelen returnerar ett användningsobjekt |

## Export av riktmärken till Markdown

Använd skriptet `Workshop/scripts/export_benchmark_markdown.py` för att köra en ny riktmärkesmätning (samma logik som `samples/session03/benchmark_oss_models.py`) och generera en GitHub-vänlig Markdown-tabell samt rå JSON.

### Exempel

```powershell
python Workshop\scripts\export_benchmark_markdown.py --models "qwen2.5-0.5b,mistral-7b-v0.2" --prompt "Explain retrieval augmented generation briefly." --rounds 3 --output benchmark_report.md
```

Genererade filer:
| Fil | Innehåll |
|------|----------|
| `benchmark_report.md` | Markdown-tabell + tolkningsanvisningar |
| `benchmark_report.json` | Matris med råa mätvärden (för jämförelser / uppföljning av trender) |

Ange `BENCH_STREAM=1` i miljön för att inkludera fördröjning till första token om det stöds.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->