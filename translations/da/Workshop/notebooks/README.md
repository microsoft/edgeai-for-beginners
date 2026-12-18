# Workshop-notesbøger

> **Interaktive Jupyter-notesbøger til praktisk læring om Edge AI**
>
> Progressive tutorials i eget tempo, der går fra grundlæggende chat completions til avancerede multiagentsystemer med Microsoft Foundry Local og små sprogmodeller.

---

## 📖 Introduktion

Velkommen til samlingen **EdgeAI for Beginners-workshopnoter** . Disse interaktive Jupyter-notesbøger giver en praktisk læringsoplevelse, hvor du skriver, kører og eksperimenterer med Edge AI-kode i realtid.

### Hvorfor Jupyter-notesbøger?

I modsætning til traditionelle tutorials tilbyder disse notesbøger:

- **Interaktiv læring**: Kør kodeceller, og se resultaterne med det samme
- **Eksperimentering**: Rediger parametre, og se ændringerne i realtid
- **Dokumentation**: Indlejrede forklaringer og Markdown-celler guider dig gennem begreberne
- **Genskabelighed**: Komplette, fungerende eksempler, du kan slå op i og genbruge
- **Visualisering**: Se målinger af ydeevne, embeddings og resultater direkte i notesbogen

### Hvad gør disse notesbøger særlige?

Hver notesbog er udformet efter **bedste praksis, der er klar til produktion**:

✅ **Omfattende fejlhåndtering** – Elegant håndtering af fejl og informative fejlmeddelelser  
✅ **Typeangivelser og dokumentation** – Tydelige funktionssignaturer og docstrings  
✅ **Overvågning af ydeevne** – Sporing af tokenforbrug og måling af latenstid  
✅ **Modulært design** – Genanvendelige mønstre, som du kan tilpasse til dine projekter  
✅ **Progressivt stigende kompleksitet** – Bygger systematisk videre på tidligere sessioner

---

## 🎯 Læringsmål

### Grundlæggende færdigheder, du udvikler

Når du arbejder dig gennem disse notesbøger, bliver du fortrolig med:

1. **Håndtering af lokale AI-tjenester**
   - Konfigurer og administrer Microsoft Foundry Local-tjenester
   - Vælg og indlæs passende modeller til din hardware
   - Overvåg ressourceforbrug, og optimer ydeevnen
   - Håndter tjenesteopdagelse og sundhedstjek

2. **Udvikling af AI-applikationer**
   - Implementer lokalt chat completions, der er kompatible med OpenAI
   - Byg streaminggrænseflader, der giver en bedre brugeroplevelse
   - Udform effektive prompts til små sprogmodeller
   - Integrer lokale modeller i applikationer

3. **Retrieval Augmented Generation (RAG)**
   - Opret semantisk søgning med vektorembeddings
   - Forankr LLM-svar i fagspecifikke dokumenter
   - Evaluer RAG-kvalitet med RAGAS-målinger
   - Skaler fra prototype til produktion

4. **Optimering af ydeevne**
   - Benchmark flere modeller systematisk
   - Mål latenstid, gennemløb og tid til første token
   - Sammenlign små sprogmodeller med store sprogmodeller
   - Vælg optimale modeller baseret på ydeevne/afvejninger i kvalitet

5. **Orkestrering af multiagentsystemer**
   - Design specialiserede agenter til forskellige opgaver
   - Implementer agenthukommelse og konteksthåndtering
   - Koordiner flere agenter i komplekse arbejdsgange
   - Byg koordinator-mønstre til samarbejde mellem agenter

6. **Intelligent modeldirigering**
   - Implementer hensigtsgenkendelse og mønstermatching
   - Diriger automatisk forespørgsler til passende modeller
   - Byg pipelines med flere trin (planlæg → udfør → forfin)
   - Design skalerbare arkitekturer, hvor modeller bruges som værktøjer

---

## 🎓 Læringsudbytte

### Det bygger du

| Notesbog | Leverance | Demonstrerede færdigheder | Sværhedsgrad |
|----------|-------------|---------------------|------------|
| **Session 01** | Chatapp med streaming | Opsætning af tjenester, grundlæggende completions, streaming-UX | ⭐ Begynder |
| **Session 02 (RAG)** | RAG-pipeline med evaluering | Embeddings, semantisk søgning, kvalitetsmålinger | ⭐⭐ Mellemtrin |
| **Session 02 (Evaluering)** | Evaluator af RAG-kvalitet | RAGAS-målinger, systematisk evaluering | ⭐⭐ Mellemtrin |
| **Session 03** | Benchmark af flere modeller | Måling af ydeevne, sammenligning af modeller | ⭐⭐ Mellemtrin |
| **Session 04** | Sammenligning af SLM og LLM | Analyse af afvejninger, optimeringsstrategier | ⭐⭐⭐ Avanceret |
| **Session 05** | Multiagentorkestrator | Agentdesign, hukommelse, koordinering | ⭐⭐⭐ Avanceret |
| **Session 06 (Router)** | Intelligent routingsystem | Hensigtsgenkendelse, modelvalg | ⭐⭐⭐ Avanceret |
| **Session 06 (Pipeline)** | Pipeline med flere trin | Planlæg/udfør/forfin arbejdsgange | ⭐⭐⭐ Avanceret |

### Kompetenceudvikling

```
Session 01 ────► Session 02 ────► Session 03 ────► Session 04 ────► Session 05-06
   Basic            RAG             Benchmarking      Comparison      Multi-Agent
   Chat             Systems         & Performance     & Optimization  Orchestration
   
Foundation    │   Intermediate   │   Advanced       │   Expert
──────────────┴──────────────────┴──────────────────┴──────────────►
```

---

## 📅 Workshopprogram

### 🚀 Halvdagsworkshop (3,5 timer)

**Ideel til: Teammøder med træning, hackathons og konferenceworkshops**

| Tidspunkt | Varighed | Session | Emner | Aktiviteter |
|------|----------|---------|--------|------------|
| **0:00** | 30 min. | Opsætning og introduktion | Opsætning af miljø, installation af Foundry Local | Installer afhængigheder, og kontrollér opsætningen |
| **0:30** | 30 min. | Session 01 | Grundlæggende chat completions, streaming | Kør notesbogen, og rediger prompts |
| **1:00** | 45 min. | Session 02 | RAG-pipeline, embeddings, evaluering | Byg et RAG-system, og test forespørgsler |
| **1:45** | 15 min. | Pause | ☕ Kaffe og spørgsmål | — |
| **2:00** | 30 min. | Session 03 | Benchmarking af flere modeller | Sammenlign mindst 3 modeller |
| **2:30** | 30 min. | Session 04 | Afvejninger mellem SLM og LLM | Analysér ydeevne/kvalitet |
| **3:00** | 30 min. | Session 05-06 | Multiagentsystemer og routing | Udforsk avancerede mønstre |

**Udbytte**: Deltagerne går hjem med 6 fungerende Edge AI-applikationer og kodeeksempler, der er klar til produktion.

---

### 🎓 Heldagsworkshop (6 timer)

**Ideel til: Dybtgående træning, bootcamps og universitetskurser**

| Tidspunkt | Varighed | Session | Emner | Aktiviteter |
|------|----------|---------|--------|------------|
| **0:00** | 45 min. | Opsætning og teori | Opsætning af miljø, grundlæggende Edge AI | Installer, kontrollér, og drøft anvendelsestilfælde |
| **0:45** | 45 min. | Session 01 | Dybdegående gennemgang af chat completions | Implementer grundlæggende chat og streamingchat |
| **1:30** | 30 min. | Pause | ☕ Kaffe og netværk | — |
| **2:00** | 60 min. | Session 02 (Begge) | RAG-pipeline + RAGAS-evaluering | Byg et komplet RAG-system |
| **3:00** | 30 min. | Praktisk øvelse 1 | Tilpasset RAG til dit fagområde | Anvend det på dine egne dokumenter |
| **3:30** | 30 min. | Frokost | 🍽️ | — |
| **4:00** | 45 min. | Session 03 | Metode til benchmarking | Systematisk sammenligning af modeller |
| **4:45** | 45 min. | Session 04 | Optimeringsstrategier | Analyse af SLM kontra LLM |
| **5:30** | 60 min. | Session 05-06 | Avanceret orkestrering | Multiagentsystemer, routing |
| **6:30** | 30 min. | Praktisk øvelse 2 | Byg et tilpasset agentsystem | Design din egen orkestrator |

**Udbytte**: Dyb forståelse af Edge AI-mønstre samt 2 tilpassede projekter.

---

### 📚 Læring i eget tempo (2 uger)

**Ideel til: Individuelle kursister, onlinekurser og selvstudium**

#### Uge 1: Grundlæggende (6 timer)

| Dag | Fokus | Varighed | Notesbøger | Hjemmearbejde |
|-----|-------|----------|-----------|----------|
| **Man.** | Opsætning og grundlæggende emner | 1,5 timer | Session 01 | Rediger prompts, og test streaming |
| **Ons.** | Grundlæggende RAG | 2 timer | Session 02 (begge) | Tilføj dine egne dokumenter |
| **Fre.** | Benchmarking | 1,5 timer | Session 03 | Sammenlign flere modeller |
| **Lør.** | Gennemgang og øvelse | 1 time | Hele uge 1 | Gennemfør øvelser, og fejlfind |

#### Uge 2: Avanceret (5 timer)

| Dag | Fokus | Varighed | Notesbøger | Hjemmearbejde |
|-----|-------|----------|-----------|----------|
| **Man.** | Optimering | 1,5 timer | Session 04 | Dokumentér afvejninger |
| **Ons.** | Multiagentsystemer | 2 timer | Session 05 | Design tilpassede agenter |
| **Fre.** | Intelligent routing | 1,5 timer | Session 06 (begge) | Byg routingslogik |
| **Lør.** | Afsluttende projekt | 2 timer | Integration | Kombiner flere mønstre |

**Udbytte**: Beherskelse af Edge AI-mønstre samt et projekt til din portefølje.

---

## 📔 Beskrivelser af notesbøger

### 📘 Session 01: Grundlæggende chat
**Fil**: `session01_chat_bootstrap.ipynb`  
**Varighed**: 20-30 minutter  
**Forudsætninger**: Ingen  
**Sværhedsgrad**: ⭐ Begynder

**Det lærer du**:
- Installer og konfigurer Foundry Local Python SDK
- Brug `FoundryLocalManager` til automatisk tjenesteopdagelse
- Implementer grundlæggende chat completions med en OpenAI-kompatibel API
- Byg streamingresponser for en bedre brugeroplevelse
- Håndter fejl og utilgængelige tjenester på en elegant måde

**Centrale begreber**: Tjenesteadministration, chat completions, streaming, fejlhåndtering

**Det bygger du**: Interaktiv chatapplikation med understøttelse af streaming

---

### 📗 Session 02: RAG-pipeline
**Fil**: `session02_rag_pipeline.ipynb`  
**Varighed**: 30-45 minutter  
**Forudsætninger**: Session 01  
**Sværhedsgrad**: ⭐⭐ Mellemtrin

**Det lærer du**:
- Implementer Retrieval Augmented Generation (RAG) -mønster
- Opret vektorembeddings med sentence-transformers
- Byg semantisk søgning med cosinuslighed
- Forankr LLM-svar i fagdokumenter
- Håndter valgfrie afhængigheder med import guards

**Centrale begreber**: RAG-arkitektur, embeddings, semantisk søgning, vektorlighed

**Det bygger du**: Spørgsmål-og-svar-system baseret på dokumenter

---

### 📗 Session 02: RAG-evaluering med RAGAS
**Fil**: `session02_rag_eval_ragas.ipynb`  
**Varighed**: 30-45 minutter  
**Forudsætninger**: Session 02: RAG-pipeline  
**Sværhedsgrad**: ⭐⭐ Mellemtrin

**Det lærer du**:
- Evaluer RAG-kvalitet med branchestandardens målinger
- Mål konteksternes relevans, svarenes relevans og trofasthed
- Brug RAGAS-rammeværket til systematisk evaluering
- Identificer og afhjælp problemer med RAG-kvaliteten
- Byg evalueringsdatasæt til dit fagområde

**Centrale begreber**: RAG-evaluering, RAGAS-målinger, kvalitetsmåling, systematisk testning

**Det bygger du**: Rammeværk til evaluering af RAG-kvalitet

---

### 📙 Session 03: Benchmark af OSS-modeller
**Fil**: `session03_benchmark_oss_models.ipynb`  
**Varighed**: 30-45 minutter  
**Forudsætninger**: Session 01  
**Sværhedsgrad**: ⭐⭐ Mellemtrin

**Det lærer du**:
- Benchmark flere modeller systematisk
- Mål latenstid, gennemløb og tid til første token
- Implementer elegant håndtering af modelsvigt
- Sammenlign ydeevne på tværs af modelfamilier
- Visualisér og analysér benchmarkresultater

**Centrale begreber**: Benchmarking af ydeevne, måling af latenstid, sammenligning af modeller, statistisk analyse

**Det bygger du**: Benchmarkpakke til flere modeller

---

### 📙 Session 04: Sammenligning af modeller (SLM kontra LLM)
**Fil**: `session04_model_compare.ipynb`  
**Varighed**: 30-45 minutter  
**Forudsætninger**: Session 01, 03  
**Sværhedsgrad**: ⭐⭐⭐ Avanceret

**Det lærer du**:
- Sammenlign små sprogmodeller med store sprogmodeller
- Analysér afvejninger mellem ydeevne og kvalitet
- Mål målinger af egnethed til Edge AI
- Vælg optimale modeller ud fra implementeringsbegrænsninger
- Dokumentér beslutningskriterier for modelvalg

**Centrale begreber**: Modelvalg, analyse af afvejninger, optimeringsstrategier, planlægning af implementering

**Det bygger du**: Rammeværk til sammenligning af SLM og LLM

---

### 📕 Session 05: Multiagentorkestrator
**Fil**: `session05_agents_orchestrator.ipynb`  
**Varighed**: 45-60 minutter  
**Forudsætninger**: Session 01-02  
**Sværhedsgrad**: ⭐⭐⭐ Avanceret

**Det lærer du**:
- Design specialiserede agenter til forskellige opgaver
- Implementer agenthukommelse og konteksthåndtering
- Byg koordinator-mønstre til samarbejde mellem agenter
- Håndter kommunikation og overdragelser mellem agenter
- Overvåg ydeevnen for multiagentsystemer

**Centrale begreber**: Agentarkitektur, koordinator-mønstre, hukommelsesadministration, agentorkestrering

**Det bygger du**: Multiagentsystem med koordinator og specialister

---

### 📕 Session 06: Modelrouter
**Fil**: `session06_models_router.ipynb`  
**Varighed**: 30-45 minutter  
**Forudsætninger**: Session 01, 03  
**Sværhedsgrad**: ⭐⭐⭐ Avanceret

**Det lærer du**:
- Implementer hensigtsgenkendelse og mønstermatching
- Byg nøgleordsbaseret modeldirigering
- Diriger automatisk forespørgsler til passende modeller
- Konfigurer registre med flere modeller
- Overvåg routingbeslutninger og ydeevne

**Centrale begreber**: Hensigtsgenkendelse, modeldirigering, mønstermatching, intelligent udvælgelse

**Det bygger du**: Intelligent modeldirigeringssystem

---

### 📕 Session 06: Pipeline med flere trin
**Fil**: `session06_models_pipeline.ipynb`  
**Varighed**: 30-45 minutter  
**Forudsætninger**: Session 01, 06: Router  
**Sværhedsgrad**: ⭐⭐⭐ Avanceret

**Det lærer du**:
- Byg AI-pipelines med flere trin (planlæg → udfør → forfin)
- Integrer en router til intelligent modelvalg
- Implementer fejlhåndtering og gendannelse i pipelinen
- Overvåg pipelineydeevne og -faser
- Design skalerbare arkitekturer, hvor modeller bruges som værktøjer

**Centrale begreber**: Pipelinearkitektur, behandling i flere faser, fejlgendannelse, skalerbarhedsmønstre

**Det bygger du**: Intelligent pipeline med flere trin og routing

---

## 🚀 Kom godt i gang

### Forudsætninger

**Systemkrav**:
- **OS**: Windows 10/11, macOS 11+ eller Linux (Ubuntu 20.04+)
- **RAM**: 8 GB minimum, 16 GB+ anbefales
- **Lagerplads**: 10 GB+ ledig plads til modeller
- **Hardware**: CPU med AVX2; GPU (CUDA, Qualcomm NPU) valgfrit

**Softwarekrav**:
- **Python 3.11+** med pip
- **Jupyter Notebook** eller **VS Code** med Jupyter-udvidelsen
- **Microsoft Foundry Local** installeret og konfigureret
- **Git** (til kloning af repository)

### Installationstrin

#### 1. Installer Foundry Local

**Windows**:
```cmd
winget install Microsoft.FoundryLocal
```

**macOS**:
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Bekræft installationen**:
```bash
foundry --version
```

#### 2. Opsæt Python-miljøet

```bash
# Navigate to Workshop directory
cd Workshop

# Create virtual environment
python -m venv .venv

# Activate virtual environment
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

#### 3. Start Foundry Local

```bash
# Load a model (auto-downloads if needed)
foundry run phi-4-mini

# Verify service is running
foundry server status
```

#### 4. Start Jupyter

```bash
# Start Jupyter Notebook
jupyter notebook notebooks/

# Or use VS Code with Jupyter extension
code notebooks/
```

### Hurtig kontrol

Kør dette i en Python-celle for at kontrollere opsætningen:

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
import openai

# Initialize SDK and the optional OpenAI-compatible web service.
config = Configuration(
    app_name="edgeai-for-beginners-workshop",
    web=Configuration.WebService(urls="http://127.0.0.1:0"),
)
FoundryLocalManager.initialize(config)
manager = FoundryLocalManager.instance

# Resolve and load the catalog model.
model = manager.catalog.get_model("phi-4-mini")
if model is None:
    raise ValueError("Model 'phi-4-mini' was not found in the catalog")
model.download()
model.load()
manager.start_web_service()

# Configure OpenAI client
client = openai.OpenAI(
    base_url=f"{manager.urls[0].rstrip('/')}/v1",
    api_key="none"
)

# Test chat completion
response = client.chat.completions.create(
    model=model.id,
    messages=[{"role": "user", "content": "Hello!"}]
)

print(response.choices[0].message.content)
```

**Forventet output**: Et svar med en hilsen fra den lokale model.

---

## 📝 Bedste praksis for workshoppen

### For undervisere

**Før workshoppen**:
- ✅ Send installationsvejledningen 1 uge i forvejen
- ✅ Afprøv alle notebooks på målhardwaren
- ✅ Forbered en fejlfindingsvejledning til almindelige problemer
- ✅ Hav reservemodeller klar (phi-3.5-mini, hvis phi-4-mini ikke virker)
- ✅ Opret en fælles chatkanal til spørgsmål

**Under workshoppen**:
- ✅ Start med et hurtigt tjek af miljøet (5 minutter)
- ✅ Del fejlfindingsressourcer med det samme
- ✅ Tilskynd til eksperimenter og ændringer
- ✅ Planlæg pauserne strategisk (efter hver 2. session)
- ✅ Sørg for, at TA'er er til rådighed for individuel hjælp

**Efter workshoppen**:
- ✅ Del komplette, fungerende notebooks og løsninger
- ✅ Giv links til yderligere ressourcer
- ✅ Opret en feedbackundersøgelse med henblik på forbedringer
- ✅ Tilbyd træffetider til opfølgende spørgsmål

### For deltagere

**Få mest muligt ud af din læring**:
- ✅ Gør opsætningen færdig, før workshoppen starter
- ✅ Kør selv hver eneste kodecelle (læs dem ikke bare)
- ✅ Eksperimentér med parametre og prompts
- ✅ Tag noter om indsigter og faldgruber
- ✅ Stil spørgsmål, når du sidder fast (andre har sandsynligvis det samme spørgsmål)

**Almindelige faldgruber, du bør undgå**:
- ❌ Springe over rækkefølgen for afvikling af celler (kør dem i rækkefølge)
- ❌ Ikke læse fejlmeddelelser grundigt
- ❌ Skynde sig igennem uden at forstå
- ❌ Ignorere forklaringerne i Markdown
- ❌ Ikke gemme dine ændrede notebooks

**Fejlfindingstip**:
1. **Tjenesten kører ikke**: Kontrollér `foundry server status`
2. **Importfejl**: Kontrollér, at det virtuelle miljø er aktiveret
3. **Modellen blev ikke fundet**: Kør `foundry model list` for at få vist indlæste modeller
4. **Langsom ydeevne**: Kontrollér RAM-forbruget, og luk andre programmer
5. **Uventede resultater**: Genstart kernen, og kør alle celler fra toppen

---

## 🔗 Yderligere ressourcer

### Workshopmaterialer

- **[Workshopens hovedvejledning](../Readme.md)** - Oversigt, læringsmål, karrieremuligheder
- **[Python-eksempler](../../../../Workshop/samples)** - Tilsvarende Python-scripts for hver session
- **[Sessionsvejledninger](../../../../Workshop)** - Detaljerede Markdown-vejledninger (Session01-06)
- **[Scripts](../../../../Workshop/scripts)** - Hjælpeværktøjer til validering og test
- **[Fejlfinding](./TROUBLESHOOTING.md)** - Almindelige problemer og løsninger
- **[Hurtig start](./quickstart.md)** - Hurtig vejledning til at komme i gang

### Dokumentation

- **[Foundry Local-dokumentation](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)** - Officiel Microsoft-dokumentation
- **[OpenAI Python SDK](https://github.com/openai/openai-python)** - Referencemateriale til OpenAI SDK
- **[Sentence Transformers](https://www.sbert.net/)** - Dokumentation for indlejringsmodeller
- **[RAGAS Framework](https://docs.ragas.io/)** - Målinger til evaluering af RAG

### Fællesskab

- **[GitHub Discussions](https://github.com/microsoft/edgeai-for-beginners/discussions)** - Stil spørgsmål, og del projekter
- **[Azure AI Foundry Discord](https://discord.com/invite/ByRwuEEgH4)** - Support fra fællesskabet i realtid
- **[Stack Overflow](https://stackoverflow.com/questions/tagged/foundry-local)** - Tekniske spørgsmål og svar

---

## 🎯 Anbefalinger til læringsforløb

### Begynderforløb (Start her)

1. **Session 01** - Chat-bootstrap
2. **Session 02** - RAG-pipeline
3. **Session 03** - Benchmark modeller

**Tid**: ~2 timer | **Fokus**: Grundlæggende mønstre

---

### Mellemniveauforløb

1. Gennemfør begynderforløbet
2. **Session 02** - RAG-evaluering
3. **Session 04** - Sammenligning af modeller

**Tid**: ~4 timer | **Fokus**: Kvalitet og optimering

---

### Avanceret forløb (Hele workshoppen)

1. Gennemfør mellemniveauforløbet
2. **Session 05** - Orkestrering af multiagenter
3. **Session 06** - Modelrouter
4. **Session 06** - Pipeline i flere trin

**Tid**: ~6 timer | **Fokus**: Produktionsmønstre

---

### Forløb med eget projekt

1. Gennemfør begynderforløbet (Sessionerne 01-03)
2. Vælg ÉN avanceret session ud fra dit mål:
   - **Byg en RAG-app?** → Evaluering i Session 02
   - **Optimer ydeevnen?** → Sammenligning i Session 04
   - **Komplekse arbejdsgange?** → Orkestrering i Session 05
   - **Skalerbar arkitektur?** → Router + pipeline i Session 06

**Tid**: ~3 timer | **Fokus**: Projektspecifikke færdigheder

---

## 📊 Succeskriterier

Følg dine fremskridt med disse milepæle:

- [ ] **Opsætning fuldført** - Foundry Local kører, og alle afhængigheder er installeret
- [ ] **Første chat** - Session 01 gennemført, streaming-chat fungerer
- [ ] **RAG opbygget** - Session 02 gennemført, dokument-QA-systemet fungerer
- [ ] **Modeller benchmarket** - Session 03 gennemført, ydeevnedata indsamlet
- [ ] **Afvejninger analyseret** - Session 04 gennemført, kriterier for modelvalg dokumenteret
- [ ] **Agenter orkestreret** - Session 05 gennemført, multiagentsystemet fungerer
- [ ] **Routing implementeret** - Session 06 gennemført, intelligent modelvalg fungerer
- [ ] **Eget projekt** - Anvendt workshopmønstrene på dit eget brugsscenarie

---

## 🤝 Bidrag

Har du fundet et problem eller et forslag? Vi tager gerne imod bidrag!

- **Rapportér problemer**: [GitHub Issues](https://github.com/microsoft/edgeai-for-beginners/issues)
- **Foreslå forbedringer**: [GitHub Discussions](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **Indsend PR'er**: Følg [Retningslinjer for bidrag](../../AGENTS.md)

---

## 📄 Licens

Denne workshop er en del af repositoryet [EdgeAI for Beginners](https://github.com/microsoft/edgeai-for-beginners) og er udgivet under [MIT-licensen](../../../../LICENSE).

---

**Klar til at bygge Edge AI-applikationer, der er klar til produktion?**  
**Start med [Session 01: Chat-bootstrap](./session01_chat_bootstrap.ipynb) →**

---

*Sidst opdateret: 8. oktober 2025 | Workshopversion: 2.0*

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->