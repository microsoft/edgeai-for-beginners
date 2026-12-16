# Workshop-notatbøker

> **Interaktive Jupyter-notatbøker for praktisk læring om Edge AI**
>
> Trinnvise veiledninger i eget tempo som bygger fra grunnleggende chat fullførelser til avanserte systemer med flere agenter, ved hjelp av Microsoft Foundry Local og små språkmodeller.

---

## 📖 Introduksjon

Velkommen til samlingen **EdgeAI for Beginners Workshop Notebooks** . Disse interaktive Jupyter-notatbøkene gir en praktisk læringsopplevelse der du skriver, kjører og eksperimenterer med Edge AI-kode i sanntid.

### Hvorfor Jupyter-notatbøker?

I motsetning til tradisjonelle veiledninger tilbyr disse notatbøkene:

- **Interaktiv læring**: Kjør kodeceller og se resultatene umiddelbart
- **Eksperimentering**: Endre parametere og observer endringer i sanntid
- **Dokumentasjon**: Forklaringer og Markdown-celler veileder deg gjennom konseptene
- **Reproduserbarhet**: Komplette, fungerende eksempler som du kan slå opp i og bruke på nytt
- **Visualisering**: Se ytelsesmålinger, innebygginger og resultater direkte i notatboken

### Hva gjør disse notatbøkene spesielle?

Hver notatbok er utformet i tråd med **beste praksis for produksjonsklare løsninger**:

✅ **Omfattende feilhåndtering** – Smidig håndtering av feil og informative feilmeldinger  
✅ **Typehint og dokumentasjon** – Tydelige funksjonssignaturer og docstrings  
✅ **Ytelsesovervåking** – Sporing av tokenbruk og måling av forsinkelse  
✅ **Modulær utforming** – Gjenbrukbare mønstre som du kan tilpasse til prosjektene dine  
✅ **Gradvis økende kompleksitet** – Bygger systematisk videre på tidligere økter

---

## 🎯 Læringsmål

### Kjerneferdigheter du vil utvikle

Ved å arbeide deg gjennom disse notatbøkene vil du mestre:

1. **Administrasjon av lokale AI-tjenester**
   - Konfigurer og administrer Microsoft Foundry Local-tjenester
   - Velg og last inn passende modeller for maskinvaren din
   - Overvåk ressursbruk og optimaliser ytelsen
   - Håndter tjenesteoppdagelse og helsesjekker

2. **Utvikling av AI-applikasjoner**
   - Implementer lokalt chat fullførelser som er kompatible med OpenAI
   - Bygg strømmegrensesnitt for en bedre brukeropplevelse
   - Utform effektive instruksjoner for små språkmodeller
   - Integrer lokale modeller i applikasjoner

3. **Hentingstillegg for generering (RAG)**
   - Opprett semantisk søk med vektorinnekapslinger
   - Forankre LLM-svar i domenespesifikke dokumenter
   - Evaluer RAG-kvalitet med RAGAS-målinger
   - Skaler fra prototype til produksjon

4. **Ytelsesoptimalisering**
   - Referansemål flere modeller på en systematisk måte
   - Mål forsinkelse, gjennomstrømming og tid til første token
   - Sammenlign små språkmodeller med store språkmodeller
   - Velg optimale modeller basert på ytelse/avveininger mellom kvalitet

5. **Orkestrering med flere agenter**
   - Utform spesialiserte agenter for ulike oppgaver
   - Implementer agentminne og kontekstadministrasjon
   - Koordiner flere agenter i komplekse arbeidsflyter
   - Bygg koordinatorstrukturer for samarbeid mellom agenter

6. **Intelligent ruting av modeller**
   - Implementer intensjonsgjenkjenning og mønstermatching
   - Rut forespørsler automatisk til passende modeller
   - Bygg arbeidsflyter med flere trinn (planlegg → utfør → forbedre)
   - Utform skalerbare arkitekturer der modeller brukes som verktøy

---

## 🎓 Læringsutbytte

### Dette skal du bygge

| Notatbok | Leveranse | Demonstrerte ferdigheter | Vanskelighetsgrad |
|----------|-------------|---------------------|------------|
| **Økt 01** | Chatapp med strømming | Tjenesteoppsett, grunnleggende fullførelser, strømmebasert brukeropplevelse | ⭐ Nybegynner |
| **Økt 02 (RAG)** | RAG-arbeidsflyt med evaluering | Innebygginger, semantisk søk, kvalitetsmålinger | ⭐⭐ Middels |
| **Økt 02 (Evaluering)** | RAG-kvalitetsevaluator | RAGAS-målinger, systematisk evaluering | ⭐⭐ Middels |
| **Økt 03** | Referansetest av flere modeller | Ytelsesmåling, sammenligning av modeller | ⭐⭐ Middels |
| **Økt 04** | Sammenligning av SLM og LLM | Analyse av avveininger, optimaliseringsstrategier | ⭐⭐⭐ Avansert |
| **Økt 05** | Orkestrator med flere agenter | Agentutforming, minne, koordinering | ⭐⭐⭐ Avansert |
| **Økt 06 (Ruter)** | Intelligent rutingssystem | Intensjonsgjenkjenning, modellvalg | ⭐⭐⭐ Avansert |
| **Økt 06 (Arbeidsflyt)** | Arbeidsflyt med flere trinn | Planlegg/utfør/forbedre arbeidsflyter | ⭐⭐⭐ Avansert |

### Kompetanseprogresjon

```
Session 01 ────► Session 02 ────► Session 03 ────► Session 04 ────► Session 05-06
   Basic            RAG             Benchmarking      Comparison      Multi-Agent
   Chat             Systems         & Performance     & Optimization  Orchestration
   
Foundation    │   Intermediate   │   Advanced       │   Expert
──────────────┴──────────────────┴──────────────────┴──────────────►
```

---

## 📅 Kursplan

### 🚀 Halvdagskurs (3,5 timer)

**Passer perfekt for: opplæring av team, hackatoner og konferanseworkshoper**

| Tid | Varighet | Økt | Emner | Aktiviteter |
|------|----------|---------|--------|------------|
| **0:00** | 30 min | Oppsett og introduksjon | Oppsett av miljø, installasjon av Foundry Local | Installer avhengigheter, kontroller oppsettet |
| **0:30** | 30 min | Økt 01 | Grunnleggende chat fullførelser, strømming | Kjør notatboken, endre instruksjoner |
| **1:00** | 45 min | Økt 02 | RAG-arbeidsflyt, innebygginger, evaluering | Bygg et RAG-system, test forespørsler |
| **1:45** | 15 min | Pause | ☕ Kaffe og spørsmål | — |
| **2:00** | 30 min | Økt 03 | Referansetesting av flere modeller | Sammenlign minst tre modeller |
| **2:30** | 30 min | Økt 04 | Avveininger mellom SLM og LLM | Analyser ytelsen/kvalitet |
| **3:00** | 30 min | Økt 05–06 | Systemer med flere agenter og ruting | Utforsk avanserte mønstre |

**Resultat**: Deltakerne går hjem med seks fungerende Edge AI-applikasjoner og kodeeksempler som er klare for produksjon.

---

### 🎓 Heldagskurs (6 timer)

**Passer perfekt for: grundig opplæring, intensivkurs og universitetskurs**

| Tid | Varighet | Økt | Emner | Aktiviteter |
|------|----------|---------|--------|------------|
| **0:00** | 45 min | Oppsett og teori | Oppsett av miljø, grunnleggende Edge AI | Installer, kontroller og diskuter bruksområder |
| **0:45** | 45 min | Økt 01 | Grundig gjennomgang av chat fullførelser | Implementer grunnleggende chat og strømming |
| **1:30** | 30 min | Pause | ☕ Kaffe og nettverksbygging | — |
| **2:00** | 60 min | Økt 02 (Begge) | RAG-arbeidsflyt + RAGAS-evaluering | Bygg et komplett RAG-system |
| **3:00** | 30 min | Praktisk lab 1 | Tilpasset RAG for domenet ditt | Bruk egne dokumenter |
| **3:30** | 30 min | Lunsj | 🍽️ | — |
| **4:00** | 45 min | Økt 03 | Metodikk for referansetesting | Systematisk sammenligning av modeller |
| **4:45** | 45 min | Økt 04 | Optimaliseringsstrategier | Analyse av SLM kontra LLM |
| **5:30** | 60 min | Økt 05–06 | Avansert orkestrering | Systemer med flere agenter, ruting |
| **6:30** | 30 min | Praktisk lab 2 | Bygg et tilpasset agentsystem | Utform din egen orkestrator |

**Resultat**: Dyp forståelse av Edge AI-mønstre samt to egne prosjekter.

---

### 📚 Læring i eget tempo (2 uker)

**Passer perfekt for: enkeltpersoner, nettkurs og selvstudium**

#### Uke 1: Grunnlag (6 timer)

| Dag | Fokus | Varighet | Notatbøker | Hjemmeoppgave |
|-----|-------|----------|-----------|----------|
| **Man** | Oppsett og grunnleggende kunnskap | 1,5 t | Økt 01 | Endre instruksjoner, test strømming |
| **Ons** | Grunnleggende RAG | 2 t | Økt 02 (begge) | Legg til egne dokumenter |
| **Fre** | Referansetesting | 1,5 t | Økt 03 | Sammenlign flere modeller |
| **Lør** | Repetisjon og øving | 1 t | Hele uke 1 | Fullfør øvelsene, feilsøk |

#### Uke 2: Avansert (5 timer)

| Dag | Fokus | Varighet | Notatbøker | Hjemmeoppgave |
|-----|-------|----------|-----------|----------|
| **Man** | Optimalisering | 1,5 t | Økt 04 | Dokumenter avveiningene |
| **Ons** | Systemer med flere agenter | 2 t | Økt 05 | Utform egne agenter |
| **Fre** | Intelligent ruting | 1,5 t | Økt 06 (begge) | Bygg rutingslogikk |
| **Lør** | Avsluttende prosjekt | 2 t | Integrering | Kombiner flere mønstre |

**Resultat**: Mestring av Edge AI-mønstre samt et prosjekt til porteføljen.

---

## 📔 Beskrivelser av notatbøkene

### 📘 Økt 01: Oppstart av chat
**Fil**: `session01_chat_bootstrap.ipynb`  
**Varighet**: 20–30 minutter  
**Forutsetninger**: Ingen  
**Vanskelighetsgrad**: ⭐ Nybegynner

**Dette lærer du**:
- Installer og konfigurer Foundry Local Python SDK
- Bruk `FoundryLocalManager` for automatisk tjenesteoppdagelse
- Implementer grunnleggende chat fullførelser med et OpenAI-kompatibelt API
- Bygg strømmeresponser for en bedre brukeropplevelse
- Håndter feil og utilgjengelige tjenester på en smidig måte

**Nøkkelbegreper**: Tjenesteadministrasjon, chat fullførelser, strømming, feilhåndtering

**Dette skal du bygge**: Interaktiv chatapplikasjon med støtte for strømming

---

### 📗 Økt 02: RAG-arbeidsflyt
**Fil**: `session02_rag_pipeline.ipynb`  
**Varighet**: 30–45 minutter  
**Forutsetninger**: Økt 01  
**Vanskelighetsgrad**: ⭐⭐ Middels

**Dette lærer du**:
- Implementer hentingstillegg for generering (RAG) mønster
- Opprett vektorinnekapslinger med sentence-transformers
- Bygg semantisk søk med cosinuslikhet
- Forankre LLM-svar i domenedokumenter
- Håndter valgfrie avhengigheter med importkontroller

**Nøkkelbegreper**: RAG-arkitektur, innebygginger, semantisk søk, vektorlikhet

**Dette skal du bygge**: Spørsmål-og-svar-system forankret i dokumenter

---

### 📗 Økt 02: RAG-evaluering med RAGAS
**Fil**: `session02_rag_eval_ragas.ipynb`  
**Varighet**: 30–45 minutter  
**Forutsetninger**: Økt 02: RAG-arbeidsflyt  
**Vanskelighetsgrad**: ⭐⭐ Middels

**Dette lærer du**:
- Evaluer RAG-kvalitet med bransjestandardens målinger
- Mål kontekstrelevans, svarrelevans og trofasthet
- Bruk RAGAS-rammeverket til systematisk evaluering
- Identifiser og rett opp problemer med RAG-kvaliteten
- Bygg evalueringsdatasett for domenet ditt

**Nøkkelbegreper**: RAG-evaluering, RAGAS-målinger, kvalitetsmåling, systematisk testing

**Dette skal du bygge**: Rammeverk for evaluering av RAG-kvalitet

---

### 📙 Økt 03: Referansetesting av OSS-modeller
**Fil**: `session03_benchmark_oss_models.ipynb`  
**Varighet**: 30–45 minutter  
**Forutsetninger**: Økt 01  
**Vanskelighetsgrad**: ⭐⭐ Middels

**Dette lærer du**:
- Referansetest flere modeller på en systematisk måte
- Mål forsinkelse, gjennomstrømming og tid til første token
- Implementer smidig håndtering av modellfeil
- Sammenlign ytelse på tvers av modelfamilier
- Visualiser og analyser resultatene fra referansetesten

**Nøkkelbegreper**: Ytelsesreferansetesting, måling av forsinkelse, sammenligning av modeller, statistisk analyse

**Dette skal du bygge**: Pakke for referansetesting av flere modeller

---

### 📙 Økt 04: Sammenligning av modeller (SLM kontra LLM)
**Fil**: `session04_model_compare.ipynb`  
**Varighet**: 30–45 minutter  
**Forutsetninger**: Økt 01 og 03  
**Vanskelighetsgrad**: ⭐⭐⭐ Avansert

**Dette lærer du**:
- Sammenlign små språkmodeller med store språkmodeller
- Analyser avveininger mellom ytelse og kvalitet
- Mål beregninger for egnethet på kantenheter
- Velg optimale modeller ut fra begrensninger for utrulling
- Dokumenter kriterier for valg av modell

**Nøkkelbegreper**: Modellvalg, avveiningsanalyse, optimaliseringsstrategier, planlegging av utrulling

**Dette skal du bygge**: Rammeverk for sammenligning av SLM og LLM

---

### 📕 Økt 05: Orkestrator med flere agenter
**Fil**: `session05_agents_orchestrator.ipynb`  
**Varighet**: 45–60 minutter  
**Forutsetninger**: Økt 01–02  
**Vanskelighetsgrad**: ⭐⭐⭐ Avansert

**Dette lærer du**:
- Utform spesialiserte agenter for ulike oppgaver
- Implementer agentminne og kontekstadministrasjon
- Bygg koordinatorstrukturer for samarbeid mellom agenter
- Håndter kommunikasjon og overleveringer mellom agenter
- Overvåk ytelsen til systemer med flere agenter

**Nøkkelbegreper**: Agentarkitektur, koordinatorstrukturer, minneadministrasjon, agentorkestrering

**Dette skal du bygge**: Agentsystem med en koordinator og spesialister

---

### 📕 Økt 06: Modellruter
**Fil**: `session06_models_router.ipynb`  
**Varighet**: 30–45 minutter  
**Forutsetninger**: Økt 01 og 03  
**Vanskelighetsgrad**: ⭐⭐⭐ Avansert

**Dette lærer du**:
- Implementer intensjonsgjenkjenning og mønstermatching
- Bygg nøkkelordbasert ruting av modeller
- Rut forespørsler automatisk til passende modeller
- Konfigurer registre med flere modeller
- Overvåk rutingsbeslutninger og ytelse

**Nøkkelbegreper**: Intensjonsgjenkjenning, modellruting, mønstermatching, intelligent utvelgelse

**Dette skal du bygge**: Intelligent rutingssystem for modeller

---

### 📕 Økt 06: Arbeidsflyt med flere trinn
**Fil**: `session06_models_pipeline.ipynb`  
**Varighet**: 30–45 minutter  
**Forutsetninger**: Økt 01 og 06: Ruter  
**Vanskelighetsgrad**: ⭐⭐⭐ Avansert

**Dette lærer du**:
- Bygg AI-arbeidsflyter med flere trinn (planlegg → utfør → forbedre)
- Integrer ruteren for intelligent modellvalg
- Implementer feilhåndtering og gjenoppretting i arbeidsflyter
- Overvåk ytelsen og trinnene i arbeidsflyten
- Utform skalerbare arkitekturer der modeller brukes som verktøy

**Nøkkelbegreper**: Arbeidsflytarkitektur, behandling i flere trinn, feilgjenoppretting, skalerbarhetsmønstre

**Dette skal du bygge**: Intelligent arbeidsflyt med flere trinn og ruting

---

## 🚀 Kom i gang

### Forutsetninger

**Systemkrav**:
- **Operativsystem**: Windows 10/11, macOS 11+ eller Linux (Ubuntu 20.04+)
- **RAM**: 8 GB minimum, 16 GB+ anbefales
- **Lagring**: 10 GB+ ledig plass til modeller
- **Maskinvare**: CPU med AVX2; GPU (CUDA, Qualcomm NPU) valgfritt

**Programvarekrav**:
- **Python 3.11+** med pip
- **Jupyter Notebook** eller **VS Code** med Jupyter-utvidelsen
- **Microsoft Foundry Local** installert og konfigurert
- **Git** (for å klone repositoriet)

### Installasjonstrinn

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

**Bekreft installasjonen**:
```bash
foundry --version
```

#### 2. Konfigurer Python-miljøet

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

### Rask kontroll

Kjør dette i en Python-celle for å kontrollere oppsettet:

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

**Forventet resultat**: Et hilsensvar fra den lokale modellen.

---

## 📝 Beste praksis for workshopen

### For instruktører

**Før workshopen**:
- ✅ Send installasjonsinstruksjoner én uke i forveien
- ✅ Test alle notatbøkene på målmaskinvaren
- ✅ Forbered en feilsøkingsveiledning for vanlige problemer
- ✅ Ha reservemodeller klare (phi-3.5-mini hvis phi-4-mini ikke fungerer)
- ✅ Opprett en felles chattekanal for spørsmål

**Under workshopen**:
- ✅ Start med en rask kontroll av miljøet (5 minutter)
- ✅ Del feilsøkingsressurser med en gang
- ✅ Oppmuntre til eksperimentering og endringer
- ✅ Planlegg pausene strategisk (etter hver andre økt)
- ✅ Sørg for at TA-er er tilgjengelige for individuell hjelp

**Etter workshopen**:
- ✅ Del komplette, fungerende notatbøker og løsninger
- ✅ Oppgi lenker til flere ressurser
- ✅ Lag en tilbakemeldingsundersøkelse for å forbedre workshopen
- ✅ Tilby kontortid for oppfølgingsspørsmål

### For deltakere

**Få mest mulig ut av læringen**:
- ✅ Fullfør oppsettet før workshopen starter
- ✅ Kjør hver kodecelle selv (ikke bare les)
- ✅ Eksperimenter med parametere og instruksjoner
- ✅ Noter innsikter og fallgruver
- ✅ Still spørsmål når du står fast (andre lurer sannsynligvis på det samme)

**Vanlige fallgruver du bør unngå**:
- ❌ Hopp over rekkefølgen for kjøring av celler (kjør dem sekvensielt)
- ❌ Ikke lese feilmeldinger nøye
- ❌ Stresse gjennom uten å forstå
- ❌ Ignorere forklaringene i Markdown
- ❌ Ikke lagre de endrede notatbøkene dine

**Tips til feilsøking**:
1. **Tjenesten kjører ikke**: Kontroller `foundry server status`
2. **Importfeil**: Bekreft at det virtuelle miljøet er aktivert
3. **Modellen ble ikke funnet**: Kjør `foundry model list` for å vise innlastede modeller
4. **Treg ytelse**: Kontroller RAM-bruken, og lukk andre programmer
5. **Uventede resultater**: Start kjernen på nytt, og kjør alle cellene fra toppen

---

## 🔗 Flere ressurser

### Workshopmateriell

- **[Hovedveiledning for workshopen](../Readme.md)** - Oversikt, læringsmål, karrieremuligheter
- **[Python-eksempler](../../../../Workshop/samples)** - Tilhørende Python-skript for hver økt
- **[Øktveiledninger](../../../../Workshop)** - Detaljerte veiledninger i Markdown (Økt01-06)
- **[Skript](../../../../Workshop/scripts)** - Verktøy for validering og testing
- **[Feilsøking](./TROUBLESHOOTING.md)** - Vanlige problemer og løsninger
- **[Hurtigstart](./quickstart.md)** - Veiledning for å komme raskt i gang

### Dokumentasjon

- **[Foundry Local-dokumentasjon](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)** - Offisiell Microsoft-dokumentasjon
- **[OpenAI Python SDK](https://github.com/openai/openai-python)** - Referanse for OpenAI SDK
- **[Sentence Transformers](https://www.sbert.net/)** - Dokumentasjon for embedding-modeller
- **[RAGAS-rammeverket](https://docs.ragas.io/)** - Måleparametere for RAG-evaluering

### Fellesskap

- **[GitHub Discussions](https://github.com/microsoft/edgeai-for-beginners/discussions)** - Still spørsmål, del prosjekter
- **[Azure AI Foundry Discord](https://discord.com/invite/ByRwuEEgH4)** - Sanntidsstøtte fra fellesskapet
- **[Stack Overflow](https://stackoverflow.com/questions/tagged/foundry-local)** - Tekniske spørsmål og svar

---

## 🎯 Anbefalte læringsløp

### Nybegynnerløp (Start her)

1. **Økt 01** - Oppstart av chat
2. **Økt 02** - RAG-pipeline
3. **Økt 03** - Referansemåling av modeller

**Tid**: ~2 timer | **Fokus**: Grunnleggende mønstre

---

### Mellomnivåløp

1. Fullfør nybegynnerløpet
2. **Økt 02** - RAG-evaluering
3. **Økt 04** - Sammenligning av modeller

**Tid**: ~4 timer | **Fokus**: Kvalitet og optimalisering

---

### Avansert løp (Hele workshopen)

1. Fullfør mellomnivåløpet
2. **Økt 05** - Orkestrering av flere agenter
3. **Økt 06** - Model Router
4. **Økt 06** - Pipeline med flere trinn

**Tid**: ~6 timer | **Fokus**: Mønstre for produksjonsmiljøer

---

### Egendefinert prosjektløp

1. Fullfør nybegynnerløpet (Økt 01–03)
2. Velg ÉN avansert økt ut fra målet ditt:
   - **Bygge en RAG-app?** → Økt 02-evaluering
   - **Optimalisere ytelsen?** → Økt 04-sammenligning
   - **Komplekse arbeidsflyter?** → Økt 05-orkestrering
   - **Skalerbar arkitektur?** → Økt 06 Router + Pipeline

**Tid**: ~3 timer | **Fokus**: Prosjektspesifikke ferdigheter

---

## 📊 Suksessmålinger

Følg fremgangen din med disse milepælene:

- [ ] **Oppsett fullført** - Foundry Local kjører, alle avhengigheter er installert
- [ ] **Første chat** - Økt 01 fullført, strømmende chat fungerer
- [ ] **RAG bygget** - Økt 02 fullført, systemet for spørsmål og svar om dokumenter fungerer
- [ ] **Modeller sammenlignet** - Økt 03 fullført, ytelsesdata samlet inn
- [ ] **Avveininger analysert** - Økt 04 fullført, kriterier for modellvalg dokumentert
- [ ] **Agenter orkestrert** - Økt 05 fullført, system med flere agenter fungerer
- [ ] **Ruting implementert** - Økt 06 fullført, intelligent modellvalg fungerer
- [ ] **Egendefinert prosjekt** - Bruk mønstrene fra workshopen på ditt eget bruksområde

---

## 🤝 Bidra

Har du funnet et problem eller har et forslag? Vi tar gjerne imot bidrag!

- **Rapporter problemer**: [GitHub Issues](https://github.com/microsoft/edgeai-for-beginners/issues)
- **Foreslå forbedringer**: [GitHub Discussions](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **Send inn PR-er**: Følg [Retningslinjer for bidrag](../../AGENTS.md)

---

## 📄 Lisens

Denne workshopen er en del av [EdgeAI for Beginners](https://github.com/microsoft/edgeai-for-beginners) -repositoriet og er lisensiert under [MIT-lisensen](../../../../LICENSE).

---

**Klar til å bygge produksjonsklare Edge AI-applikasjoner?**  
**Start med [Økt 01: Oppstart av chat](./session01_chat_bootstrap.ipynb) →**

---

*Sist oppdatert: 8. oktober 2025 | Workshopversjon: 2.0*

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->