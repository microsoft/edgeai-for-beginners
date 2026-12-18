# EdgeAI for nybegynnere – workshop

> **Praktisk læringsløp for å bygge Edge AI-applikasjoner klare for produksjon**
>
> Bli trygg på lokal AI-distribusjon med Microsoft Foundry Local, fra den første chat completion til orkestrering av flere agenter gjennom 6 progressive økter.

---

## 🎯 Introduksjon

Velkommen til **workshopen EdgeAI for nybegynnere** – din praktiske, interaktive veiledning i å bygge intelligente applikasjoner som kjører utelukkende på lokal maskinvare. Denne workshopen gjør teoretiske Edge AI-konsepter om til praktiske ferdigheter gjennom stadig mer utfordrende øvelser med Microsoft Foundry Local og små språkmodeller (SLM-er).

### Hvorfor denne workshopen?

**Edge AI-revolusjonen er her**

Organisasjoner over hele verden går fra skybasert AI til edge computing av tre viktige grunner:

1. **Personvern og etterlevelse** – Behandle sensitive data lokalt uten å sende dem til skyen (HIPAA, GDPR, finansreguleringer)
2. **Ytelse** – Fjern nettverksforsinkelse (50–500 ms lokalt mot 500–2000 ms tur-retur via skyen)
3. **Kostnadskontroll** – Fjern API-kostnader per token og skaler uten skyutgifter

**Men Edge AI er annerledes**

Å kjøre AI lokalt krever nye ferdigheter:
- Valg og optimalisering av modeller med tanke på begrensede ressurser
- Lokal tjenesteadministrasjon og maskinvareakselerasjon
- Promptutforming for mindre modeller
- Mønstre for produksjonsdistribusjon på edge-enheter

**Denne workshopen gir deg disse ferdighetene**

Gjennom seks fokuserte økter går du fra et enkelt lokalt chatteeksempel til sammenligning av modeller, gjenfinning og mønstre for flere agenter. Velg valgfrie øvelser ut fra oppsettet ditt og hvor mye tid du har.

---

## 📚 Læringsmål

Når du har fullført denne workshopen, vil du kunne:

### Kjernekompetanse
1. **Distribuere og administrere lokale AI-tjenester**
   - Installere og konfigurere Microsoft Foundry Local
   - Velge egnede modeller for edge-distribusjon
   - Administrere modellens livssyklus (nedlasting, innlasting, hurtigbufring)
   - Overvåke ressursbruk og optimalisere ytelsen

2. **Bygge AI-drevne applikasjoner**
   - Implementere lokalt kompatible chat completions med OpenAI
   - Utforme effektive prompter for små språkmodeller
   - Håndtere strømmede svar for bedre brukeropplevelse
   - Integrere lokale modeller i eksisterende applikasjoner

3. **Opprette RAG (retrieval-augmented generation) systemer**
   - Bygge semantisk søk med embeddings
   - Forankre LLM-svar i domenespesifikk kunnskap
   - Evaluere RAG-kvalitet med bransjestandardiserte måltall
   - Skalere fra prototype til produksjon

4. **Optimalisere modellens ytelse**
   - Måle flere modeller for ditt bruksområde
   - Måle latenstid, gjennomstrømning og tid til første token
   - Velge optimale modeller basert på hastighet/avveininger knyttet til kvalitet
   - Sammenligne avveiningene mellom SLM og LLM i reelle situasjoner

5. **Orkestrere systemer med flere agenter**
   - Utforme spesialiserte agenter for ulike oppgaver
   - Implementere agentminne og konteksthåndtering
   - Koordinere agenter i komplekse arbeidsflyter
   - Rute forespørsler intelligent mellom flere modeller

6. **Distribuere løsninger klare for produksjon**
   - Implementere feilhåndtering og logikk for nye forsøk
   - Overvåke tokenbruk og systemressurser
   - Bygge skalerbare arkitekturer med mønstre der modeller brukes som verktøy
   - Planlegge migreringsløp fra edge til hybrid (edge + sky)

---

## 🎓 Læringsutbytte

### Dette skal du bygge

Når workshopen er ferdig, har du laget:

| Økt | Leveranse | Demonstrerte ferdigheter |
|---------|-------------|---------------------|
| **1** | Chatapplikasjon med strømming | Tjenesteoppsett, grunnleggende completions, strømmet brukeropplevelse |
| **2** | RAG-system med evaluering | Embeddings, semantisk søk, kvalitetsmålinger |
| **3** | Testpakke for flere modeller | Ytelsesmåling, sammenligning av modeller |
| **4** | Sammenligning av SLM og LLM | Analyse av avveininger, optimaliseringsstrategier |
| **5** | Orkestrator for flere agenter | Agentutforming, minnebehandling, koordinering |
| **6** | Intelligent rutingssystem | Intensjonsdeteksjon, modellvalg, skalerbarhet |

### Kompetansematrise

| Ferdighetsnivå | Økt 1–2 | Økt 3–4 | Økt 5–6 |
|-------------|-------------|-------------|-------------|
| **Nybegynner** | ✅ Oppsett og grunnleggende kunnskap | ⚠️ Utfordrende | ❌ For avansert |
| **Middels nivå** | ✅ Rask repetisjon | ✅ Kjerneopplæring | ⚠️ Ekstra utfordringer |
| **Avansert** | ✅ Gå raskt gjennom | ✅ Finpussing | ✅ Produksjonsmønstre |

### Ferdigheter som gjør deg klar for arbeidslivet

**Etter denne workshopen vil du være forberedt på å:**

✅ **Bygge applikasjoner med personvern først**
- helseapper som håndterer PHI/PII lokalt
- finanstjenester med krav til etterlevelse
- offentlige systemer med behov for datasuverenitet

✅ **Optimalisere for edge-miljøer**
- IoT-enheter med begrensede ressurser
- mobilapplikasjoner som fungerer uten nett
- sanntidssystemer med lav latenstid

✅ **Utforme intelligente arkitekturer**
- systemer med flere agenter for komplekse arbeidsflyter
- hybride edge-sky-distribusjoner
- kostnadsoptimalisert AI-infrastruktur

✅ **Lede Edge AI-initiativer**
- Vurdere om Edge AI er egnet for prosjekter
- Velge passende modeller og rammeverk
- Utforme skalerbare lokale AI-løsninger

---

## 🗺️ Workshopens oppbygning

### Oversikt over øktene (6 økter × 30 minutter = 3 timer)

| Økt | Emne | Fokus | Varighet |
|---------|-------|-------|----------|
| **1** | Kom i gang med Foundry Local | Installering, validering, første completions | 30 min |
| **2** | Bygg AI-løsninger med RAG | Promptutforming, embeddings, evaluering | 30 min |
| **3** | Modeller med åpen kildekode | Oppdagelse, måling og valg av modeller | 30 min |
| **4** | Banebrytende modeller | SLM mot LLM, optimalisering, rammeverk | 30 min |
| **5** | AI-drevne agenter | Agentutforming, orkestrering, minne | 30 min |
| **6** | Modeller som verktøy | Ruting, kjeding, skaleringsstrategier | 30 min |

---

## 🚀 Hurtigstart

### Forutsetninger

**Systemkrav:**
- **Operativsystem**: Windows 10/11, macOS 11+ eller Linux (Ubuntu 20.04+)
- **RAM**: 8 GB minimum, 16 GB+ anbefales
- **Lagring**: Minst 10 GB ledig plass til modeller
- **CPU**: Moderne prosessor med støtte for AVX2
- **GPU** (valgfritt): CUDA-kompatibel eller Qualcomm NPU for akselerasjon

**Programvarekrav:**
- **Python 3.11+** ([Nedlasting](https://www.python.org/downloads/))
- **Microsoft Foundry Local** ([Installasjonsveiledning](#1-install-foundry-local))
- **Git** ([Nedlasting](https://git-scm.com/downloads))
- **Visual Studio Code** (anbefales) ([Nedlasting](https://code.visualstudio.com/))

### Oppsett i 3 trinn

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

**Bekreft installasjonen:**
```bash
foundry --version
foundry server status
```

**Start Foundry Local for dette eksemplet med en eksplisitt port**

```bash
# Choose a port for this example; Foundry Local may otherwise use a dynamic port.
foundry server start --port 58123

# Or use a different port
foundry server start --port 58000
```

**Bekreft at det fungerer:**
```bash
# Check service status
foundry server status

# Test the endpoint
curl http://127.0.0.1:58123/v1/models
```
**Finne tilgjengelige modeller**
Hvis du vil se hvilke modeller som er tilgjengelige i Foundry Local-forekomsten din, kan du spørre modellendepunktet:

```bash
# cmd/bash/powershell
foundry model list
```

Bruke et webendepunkt 

```bash
# Windows PowerShell
powershell -Command "Invoke-RestMethod -Uri 'http://127.0.0.1:58123/v1/models' -Method Get"

# Or using curl (if available)
curl http://127.0.0.1:58123/v1/models
```

#### 2. Klon repositoryet og installer avhengighetene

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

#### 3. Kjør det første eksemplet

```bash
# Start Foundry Local and load a model
foundry run phi-4-mini

# Run the chat bootstrap sample
cd samples
python -m session01.chat_bootstrap "What is edge AI?"
```

**✅ Vellykket!** Du skal se et strømmet svar om edge AI.

---

## 📦 Workshopressurser

### Python-eksempler

Trinnvise, praktiske eksempler som demonstrerer hvert konsept:

| Økt | Eksempel | Beskrivelse | Kjøretid |
|---------|--------|-------------|----------|
| 1 | [`chat_bootstrap.py`](../../../Workshop/samples/session01/chat_bootstrap.py) | Grunnleggende chat og strømming | ~30 s |
| 2 | [`rag_pipeline.py`](../../../Workshop/samples/session02/rag_pipeline.py) | RAG med embeddings | ~45 s |
| 2 | [`rag_eval_ragas.py`](../../../Workshop/samples/session02/rag_eval_ragas.py) | Evaluering av RAG-kvalitet | ~60 s |
| 3 | [`benchmark_oss_models.py`](../../../Workshop/samples/session03/benchmark_oss_models.py) | Måling av flere modeller | ~2–3 min |
| 4 | [`model_compare.py`](../../../Workshop/samples/session04/model_compare.py) | Sammenligning av SLM og LLM | ~45 s |
| 5 | [`agents_orchestrator.py`](../../../Workshop/samples/session05/agents_orchestrator.py) | System med flere agenter | ~60 s |
| 6 | [`models_router.py`](../../../Workshop/samples/session06/models_router.py) | Intensjonsbasert ruting | ~45 s |
| 6 | [`models_pipeline.py`](../../../Workshop/samples/session06/models_pipeline.py) | Flertrinnspipeline | ~60 s |

### Jupyter-notatbøker

Interaktiv utforsking med forklaringer og visualiseringer:

| Økt | Notatbok | Beskrivelse | Vanskelighetsgrad |
|---------|----------|-------------|------------|
| 1 | [`session01_chat_bootstrap.ipynb`](./notebooks/session01_chat_bootstrap.ipynb) | Grunnleggende chat og strømming | ⭐ Nybegynner |
| 2 | [`session02_rag_pipeline.ipynb`](./notebooks/session02_rag_pipeline.ipynb) | Bygg et RAG-system | ⭐⭐ Middels nivå |
| 2 | [`session02_rag_eval_ragas.ipynb`](./notebooks/session02_rag_eval_ragas.ipynb) | Evaluer RAG-kvalitet | ⭐⭐ Middels nivå |
| 3 | [`session03_benchmark_oss_models.ipynb`](./notebooks/session03_benchmark_oss_models.ipynb) | Måling av modeller | ⭐⭐ Middels nivå |
| 4 | [`session04_model_compare.ipynb`](./notebooks/session04_model_compare.ipynb) | Sammenligning av modeller | ⭐⭐ Middels nivå |
| 5 | [`session05_agents_orchestrator.ipynb`](./notebooks/session05_agents_orchestrator.ipynb) | Agentorkestrering | ⭐⭐⭐ Avansert |
| 6 | [`session06_models_router.ipynb`](./notebooks/session06_models_router.ipynb) | Intensjonsruting | ⭐⭐⭐ Avansert |
| 6 | [`session06_models_pipeline.ipynb`](./notebooks/session06_models_pipeline.ipynb) | Pipelineorkestrering | ⭐⭐⭐ Avansert |

### Dokumentasjon

Omfattende veiledninger og referanser:

| Dokument | Beskrivelse | Brukes når |
|----------|-------------|----------|
| [QUICK_START.md](./QUICK_START.md) | Veiledning for raskt oppsett | Du starter fra grunnen av |
| [QUICK_REFERENCE.md](./QUICK_REFERENCE.md) | Hurtigreferanse for kommandoer og API | Du trenger raske svar |
| [FOUNDRY_SDK_QUICKREF.md](./FOUNDRY_SDK_QUICKREF.md) | SDK-mønstre og eksempler | Du skriver kode |
| [ENV_CONFIGURATION.md](./ENV_CONFIGURATION.md) | Veiledning for miljøvariabler | Du konfigurerer eksempler |
| [notatbøker/TROUBLESHOOTING.md](./notebooks/TROUBLESHOOTING.md) | Vanlige problemer og løsninger | Feilsøking |

---

## 🎓 Anbefalte læringsløp

### For nybegynnere (3–4 timer)
1. ✅ Økt 1: Kom i gang (fokuser på oppsett og grunnleggende chat)
2. ✅ Økt 2: Grunnleggende RAG (hopp over evalueringen til å begynne med)
3. ✅ Økt 3: Enkel måling (bare 2 modeller)
4. ⏭️ Hopp over økt 4–6 foreløpig
5. 🔄 Gå tilbake til økt 4–6 når du har bygget den første applikasjonen

### For utviklere på middels nivå (3 timer)
1. ⚡ Økt 1: Rask validering av oppsettet
2. ✅ Økt 2: Komplett RAG-pipeline med evaluering
3. ✅ Økt 3: Full testpakke for måling
4. ✅ Økt 4: Modelloptimalisering
5. ✅ Økt 5–6: Fokuser på arkitekturmønstre

### For erfarne fagfolk (2–3 timer)
1. ⚡ Økt 1–3: Rask gjennomgang og validering
2. ✅ Økt 4: Grundig fordypning i optimalisering
3. ✅ Økt 5: Arkitektur med flere agenter
4. ✅ Økt 6: Produksjonsmønstre og skalering
5. 🚀 Utvid: Bygg egendefinert rutingslogikk og hybride distribusjoner

---

## Workshopens øktpakke (Fokuserte laboratorieøkter på 30 minutter)

Hvis du følger det komprimerte workshopformatet med 6 økter, kan du bruke disse dedikerte veiledningene (hver av dem samsvarer med og supplerer de mer omfattende modulene ovenfor):

| Workshopøkt | Veiledning | Hovedfokus |
|------------------|-------|------------|
| 1 | [Session01-GettingStartedFoundryLocal](./Session01-GettingStartedFoundryLocal.md) | Installer, valider, kjør phi og GPT-OSS-20B, akselerasjon |
| 2 | [Session02-BuildAISolutionsRAG](./Session02-BuildAISolutionsRAG.md) | Promptutforming, RAG-mønstre, forankring i CSV og dokumenter, migrering |
| 3 | [Session03-OpenSourceModels](./Session03-OpenSourceModels.md) | Hugging Face-integrasjon, måling, modellvalg |
| 4 | [Session04-CuttingEdgeModels](./Session04-CuttingEdgeModels.md) | SLM mot LLM, WebGPU, Chainlit RAG, ONNX-akselerasjon |
| 5 | [Session05-AIPoweredAgents](./Session05-AIPoweredAgents.md) | Agentroller, minne, verktøy, orkestrering |
| 6 | [Session06-ModelsAsTools](./Session06-ModelsAsTools.md) | Ruting, kjeding, skaleringsløp til Azure |

Hver øktfil inneholder: sammendrag, læringsmål, demoopplegg på 30 minutter, startprosjekt, valideringssjekkliste, feilsøking og henvisninger til det offisielle Foundry Local Python SDK.

### Eksempelskript

Installer avhengighetene for workshopen (Windows):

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

Hvis du kjører Foundry Local-tjenesten på en annen (Windows) maskin eller VM enn macOS, eksporter endepunktet:

```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

| Økt | Skript(er) | Beskrivelse |
|---------|-----------|-------------|
| 1 | `samples/session01/chat_bootstrap.py` | Oppstart av tjeneste og strømmende chat |
| 2 | `samples/session02/rag_pipeline.py` | Minimal RAG (innebygde embedding-er) |
|   | `samples/session02/rag_eval_ragas.py` | RAG-evaluering med ragas-måltall |
| 3 | `samples/session03/benchmark_oss_models.py` | Ytelsesmåling av forsinkelse og gjennomstrømming for flere modeller |
| 4 | `samples/session04/model_compare.py` | Sammenligning av SLM og LLM (forsinkelse og eksempelutdata) |
| 5 | `samples/session05/agents_orchestrator.py` | Forskningsarbeidsflyt med to agenter → redaksjonell arbeidsflyt |
| 6 | `samples/session06/models_router.py` | Demo av intensjonsbasert ruting |
|   | `samples/session06/models_pipeline.py` | Plan med flere trinn/utfør/forbedringskjede |

### Miljøvariabler (Felles for eksemplene)

| Variabel | Formål | Eksempel |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | Standardalias for én modell i grunnleggende eksempler | `qwen3-0.6b` |
| `SLM_ALIAS` / `LLM_ALIAS` | Eksplisitt SLM kontra større modell for sammenligning | `qwen3-0.6b` / `qwen2.5-7b` |
| `BENCH_MODELS` | Kommaseparert liste over aliaser som skal ytelsesmåles | `qwen2.5-0.5b,mistral-7b-v0.2` |
| `BENCH_ROUNDS` | Antall ytelsesmålinger per modell | `3` |
| `BENCH_PROMPT` | Spørsmål brukt i ytelsesmålingen | `Explain retrieval augmented generation briefly.` |
| `EMBED_MODEL` | Embedding-modell fra Sentence Transformers | `sentence-transformers/all-MiniLM-L6-v2` |
| `RAG_QUESTION` | Overstyr testspørringen for RAG-arbeidsflyten | `Why use RAG with local inference?` |
| `AGENT_QUESTION` | Overstyr spørringen for agentarbeidsflyten | `Explain why edge AI matters for compliance.` |
| `AGENT_MODEL_PRIMARY` | Modellalias for forskningsagenten | `qwen3-0.6b` |
| `AGENT_MODEL_EDITOR` | Modellalias for redaktøragenten (kan være forskjellig) | `gpt-oss-20b` |
| `SHOW_USAGE` | Når `1`, skrives tokenbruk ut for hver fullføring | `1` |
| `RETRY_ON_FAIL` | Når `1`, prøv på nytt én gang ved forbigående chatfeil | `1` |
| `RETRY_BACKOFF` | Antall sekunder å vente før nytt forsøk | `1.0` |

Hvis en variabel ikke er angitt, bruker skriptene fornuftige standardverdier. For demoer med én modell trenger du vanligvis bare `FOUNDRY_LOCAL_ALIAS`.

### Hjelpemodul

Alle eksemplene bruker nå en felles hjelpefunksjon `samples/workshop_utils.py` som tilbyr:

* Bufret `FoundryLocalManager` + oppretting av OpenAI-klient
* `chat_once()` hjelpefunksjon med valgfritt nytt forsøk og utskrift av bruk
* Enkel rapportering av tokenbruk (aktiveres via `SHOW_USAGE=1`)

Dette reduserer duplisering og fremhever anbefalte fremgangsmåter for effektiv orkestrering av lokale modeller.

## Valgfrie forbedringer (på tvers av økter)

| Tema | Forbedring | Økter | Miljøvariabel / Bryter |
|-------|-------------|----------|--------------|
| Determinisme | Fast temperatur og stabile spørsmålsett | 1–6 | Angi `temperature=0`, `top_p=1` |
| Synlighet for tokenbruk | Konsekvent kostnad/undervisning i effektivitet | 1–6 | `SHOW_USAGE=1` |
| Første token i strømming | Mål på opplevd forsinkelse | 1,3,4,6 | `BENCH_STREAM=1` (ytelsesmåling) |
| Robusthet ved nye forsøk | Håndterer forbigående forsinkelser ved kaldstart | Alle | `RETRY_ON_FAIL=1` + `RETRY_BACKOFF` |
| Agenter med flere modeller | Heterogen spesialisering av roller | 5 | `AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR` |
| Adaptiv ruting | Heuristikker for intensjon og kostnad | 6 | Utvid ruteren med eskaleringslogikk |
| Vektorminne | Langsiktig semantisk gjenkalling | 2,5,6 | Integrer FAISS/Chroma-embedding-indeks |
| Eksport av sporingsdata | Revisjon og evaluering | 2,5,6 | Legg til JSON-linjer for hvert trinn |
| Kvalitetsrubrikker | Kvalitativ sporing | 3–6 | Spørsmål for sekundær vurdering |
| Røyktester | Rask validering før workshopen | Alle | `python Workshop/tests/smoke.py` |

### Rask deterministisk oppstart

```powershell
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
python Workshop\tests\smoke.py
```

Forvent stabile tokenantall ved gjentatte, identiske inndata.

### RAG-evaluering (Økt 2)

Bruk `rag_eval_ragas.py` til å beregne svarrelevans, trofasthet og kontekstpresisjon på et lite syntetisk datasett:

```powershell
cd Workshop/samples
python -m session02.rag_eval_ragas
```

Utvid ved å oppgi en større JSONL-fil med spørsmål, kontekster og fasitsvar, og konverter den deretter til et Hugging Face `Dataset`.

## Vedlegg: nøyaktighet for CLI-kommandoer

Workshopen bruker bevisst bare de / stabile Foundry Local CLI-kommandoene som er dokumentert for øyeblikket.

### Refererte stabile kommandoer

| Kategori | Kommando | Formål |
|----------|---------|---------|
| Kjerne | `foundry --version` | Vis installert versjon |
| Tjeneste | `foundry server start` | Start den lokale tjenesten (hvis den ikke starter automatisk) |
| Tjeneste | `foundry server status` | Vis tjenestestatus |
| Modeller | `foundry model list` | Vis katalogen / med tilgjengelige modeller |
| Modeller | `foundry model download <alias>` | Last ned modellvekter til hurtigbufferen |
| Modeller | `foundry run <alias>` | Kjør en modell; CLI laster den ned om nødvendig |
| Modeller | `foundry model unload <alias>` | Last ut en modell fra minnet |
| Modeller | `foundry complete <model> "<prompt>"` | Send en engangsspørring |
| Tjeneste | `foundry server stop` | Stopp Foundry Local-serveren |
| Hurtigbuffer | `foundry cache remove <alias>` | Fjern en modell fra hurtigbufferen |
| Hurtigbuffer | `foundry cache list` | Vis bufrede (nedlastede) modeller |

### Mønster for engangsspørring

Bruk følgende i stedet for den avviklede `model chat` underkommandoen:

```powershell
foundry complete <alias> "Your question here"
```

Dette kjører én enkelt spørsmåls- og/svarrunde og avslutter deretter.

### Fjernede / mønstre du bør unngå

| Avviklet / Udokumentert | Erstatning / Veiledning |
|---------------------------|------------------------|
| `foundry model chat <model> "..."` | `foundry complete <model> "..."` |
| `foundry model list --running` | Bruk vanlig `foundry model list` |
| `foundry model list --cached` | Bruk `foundry cache list` |
| `foundry model stats <model>` | Bruk Python-skriptet for ytelsesmåling sammen med OS-verktøy (Oppgavebehandling / `nvidia-smi`) |
| `foundry model benchmark ...` | `samples/session03/benchmark_oss_models.py` |

### Ytelsesmåling og telemetri

- Forsinkelse, p95, token/per sekund: `samples/session03/benchmark_oss_models.py`
- Forsinkelse for første token (strømming): angi `BENCH_STREAM=1`
- Ressursbruk: OS-overvåkingsverktøy (Oppgavebehandling, Aktivitetsmonitor, `nvidia-smi`).

Når nye CLI-kommandoer for telemetri stabiliseres oppstrøms, kan de innarbeides med minimale endringer i Markdown-filene for øktene.

### Automatisert lint-kontroll

En automatisert lint-kontroll hindrer at avviklede CLI-mønstre gjeninnføres i kodeblokker i Markdown-filer:

Skript: `Workshop/scripts/lint_markdown_cli.py`

Avviklede mønstre blokkeres i kodeblokker.

Anbefalte erstatninger:
| Avviklet | Erstatning |
|------------|-------------|
| `foundry model chat <a> "..."` | `foundry complete <a> "..."` |
| `model list --running` | `model list` |
| `model list --cached` | `cache list` |
| `model stats` | Skript for ytelsesmåling og systemverktøy |
| `model benchmark` | `samples/session03/benchmark_oss_models.py` |
| `model list --available` | `model list` |

Kjør lokalt:
```powershell
python Workshop\scripts\lint_markdown_cli.py --verbose
```

GitHub-handling: `.github/workflows/markdown-cli-lint.yml` kjøres ved hver push og PR.

Valgfri pre-commit-krok:
```bash
echo "python Workshop/scripts/lint_markdown_cli.py" > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```

## Rask migreringstabell fra CLI til SDK

| Oppgave | CLI-kommando på én linje | SDK-ekvivalent (Python) ekvivalent | Merknader |
|------|---------------|-------------------------|-------|
| Kjør en modell én gang (spørring) | `foundry complete qwen3-0.6b "Hello"` | Initialiser `FoundryLocalManager` med `Configuration`, bruk `manager.catalog.get_model("qwen3-0.6b")`, last ned/den, kall `manager.start_web_service()`og bruk deretter `manager.urls[0] + "/v1"` | Singleton i SDK 2.5.0 og valgfritt mønster med webtjeneste |
| Last ned (hurtigbuffer) modell | `foundry model download qwen2.5-0.5b` | `model = manager.catalog.get_model("qwen2.5-0.5b"); model.download()` | Hent modellen fra SDK-katalogen |
| Vis katalogen | `foundry model list` | `# use manager for each alias or maintain known list` | CLI samler resultatene; SDK oppretter for øyeblikket instanser per alias |
| Vis bufrede modeller | `foundry cache list` | Bruk Foundry Local CLI til å undersøke nedlastede modeller | SDK 2.5.0 håndterer modeller gjennom katalogen |
| Hent endepunkt-URL | (implisitt) | `manager.urls[0] + "/v1"` | Krever konfigurering av den valgfrie webtjenesten |
| Varm opp en modell | `foundry run <alias>` deretter første spørring | `chat_once(alias, messages=[...])` (verktøy) | Verktøyene håndterer oppvarming etter den innledende kaldstartforsinkelsen |
| Mål forsinkelse | `python -m session03.benchmark_oss_models` | `import benchmark_oss_models` (eller nytt eksportskript) | Foretrekk skriptet for konsekvente målinger |
| Stopp / last ut modell | `foundry model unload <alias>` | (Ikke tilgjengelig – start tjenesteprosessen på nytt / prosess) | Vanligvis ikke nødvendig i arbeidsflyten for workshopen |
| Hent tokenbruk | (vis utdata) | `resp.usage.total_tokens` | Tilgjengelig hvis backend-systemet returnerer et bruksobjekt |

## Eksport av ytelsesmåling til Markdown

Bruk skriptet `Workshop/scripts/export_benchmark_markdown.py` til å kjøre en ny ytelsesmåling (samme logikk som `samples/session03/benchmark_oss_models.py`) og generere en GitHub-vennlig Markdown-tabell samt rå JSON.

### Eksempel

```powershell
python Workshop\scripts\export_benchmark_markdown.py --models "qwen2.5-0.5b,mistral-7b-v0.2" --prompt "Explain retrieval augmented generation briefly." --rounds 3 --output benchmark_report.md
```

Genererte filer:
| Fil | Innhold |
|------|----------|
| `benchmark_report.md` | Markdown-tabell og tolkningshint |
| `benchmark_report.json` | Ubehandlet målingsmatrise (for sammenligning / sporing av trender) |

Angi `BENCH_STREAM=1` i miljøet for å inkludere forsinkelse for første token hvis dette støttes.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->