# Workshopanteckningsböcker

> **Interaktiva Jupyter-anteckningsböcker för praktiskt lärande om Edge AI**
>
> Progressiva självstudiekurser som går från grundläggande chatkompletteringar till avancerade system med flera agenter med hjälp av Microsoft Foundry Local och små språkmodeller.

---

## 📖 Introduktion

Välkommen till samlingen **EdgeAI for Beginners Workshop Notebooks** . Dessa interaktiva Jupyter-anteckningsböcker ger en praktisk inlärningsupplevelse där du skriver, kör och experimenterar med Edge AI-kod i realtid.

### Varför Jupyter-anteckningsböcker?

Till skillnad från traditionella självstudiekurser erbjuder dessa anteckningsböcker:

- **Interaktivt lärande**: Kör kodceller och se resultaten direkt
- **Experimenterande**: Ändra parametrar och observera förändringar i realtid
- **Dokumentation**: Förklaringar och Markdown-celler vägleder dig genom koncepten
- **Reproducerbarhet**: Fullständiga fungerande exempel som du kan använda som referens och återanvända
- **Visualisering**: Visa prestandamått, inbäddningar och resultat direkt i anteckningsboken

### Vad gör dessa anteckningsböcker speciella?

Varje anteckningsbok är utformad enligt **bästa praxis för produktionsklara lösningar**:

✅ **Omfattande felhantering** – Smidig degradering och informativa felmeddelanden  
✅ **Typangivelser och dokumentation** – Tydliga funktionssignaturer och dokumentationssträngar  
✅ **Prestandaövervakning** – Spårning av tokenanvändning och mätning av svarstid  
✅ **Modulär design** – Återanvändbara mönster som du kan anpassa till dina projekt  
✅ **Progressiv komplexitet** – Bygger systematiskt vidare på tidigare sessioner

---

## 🎯 Lärandemål

### Centrala färdigheter du utvecklar

När du har arbetat dig igenom dessa anteckningsböcker kommer du att behärska följande:

1. **Hantering av lokala AI-tjänster**
   - Konfigurera och hantera Microsoft Foundry Local-tjänster
   - Välja och läsa in lämpliga modeller för din maskinvara
   - Övervaka resursanvändning och optimera prestanda
   - Hantera tjänsteidentifiering och hälsokontroller

2. **Utveckling av AI-applikationer**
   - Implementera lokala chatkompletteringar som är kompatibla med OpenAI
   - Bygga strömningsgränssnitt för en bättre användarupplevelse
   - Utforma effektiva promptar för små språkmodeller
   - Integrera lokala modeller i applikationer

3. **Retrieval Augmented Generation (RAG)**
   - Skapa semantisk sökning med vektorinbäddningar
   - Förankra LLM-svar i domänspecifika dokument
   - Utvärdera RAG-kvalitet med RAGAS-mått
   - Skala från prototyp till produktion

4. **Prestandaoptimering**
   - Jämföra flera modeller systematiskt
   - Mäta svarstid, genomströmning och tid till första token
   - Jämföra små språkmodeller med stora språkmodeller
   - Välja optimala modeller utifrån prestanda/och kvalitetsavvägningar

5. **Orkestrering av flera agenter**
   - Utforma specialiserade agenter för olika uppgifter
   - Implementera agentminne och kontexthantering
   - Samordna flera agenter i komplexa arbetsflöden
   - Bygga samordnarmönster för samarbete mellan agenter

6. **Intelligent modellroutning**
   - Implementera avsiktsidentifiering och mönstermatchning
   - Automatiskt dirigera frågor till lämpliga modeller
   - Bygga flerstegspipelines (planera → köra → förfina)
   - Utforma skalbara arkitekturer där modeller används som verktyg

---

## 🎓 Läranderesultat

### Det här kommer du att bygga

| Anteckningsbok | Resultat | Demonstrerade färdigheter | Svårighetsgrad |
|----------|-------------|---------------------|------------|
| **Session 01** | Chattapp med strömning | Tjänsteinställning, grundläggande kompletteringar, strömningsbaserad användarupplevelse | ⭐ Nybörjare |
| **Session 02 (RAG)** | RAG-pipeline med utvärdering | Inbäddningar, semantisk sökning, kvalitetsmått | ⭐⭐ Medel |
| **Session 02 (Utvärdering)** | Utvärderare av RAG-kvalitet | RAGAS-mått, systematisk utvärdering | ⭐⭐ Medel |
| **Session 03** | Jämförelse av flera modeller | Prestandamätning, modelljämförelse | ⭐⭐ Medel |
| **Session 04** | Jämförelse av små och stora språkmodeller | Avvägningsanalys, optimeringsstrategier | ⭐⭐⭐ Avancerad |
| **Session 05** | Orkestrering av flera agenter | Agentdesign, minne, samordning | ⭐⭐⭐ Avancerad |
| **Session 06 (Router)** | Intelligent routningssystem | Avsiktsidentifiering, modellval | ⭐⭐⭐ Avancerad |
| **Session 06 (Pipeline)** | Pipeline i flera steg | Planera/köra/förfina arbetsflöden | ⭐⭐⭐ Avancerad |

### Kompetensutveckling

```
Session 01 ────► Session 02 ────► Session 03 ────► Session 04 ────► Session 05-06
   Basic            RAG             Benchmarking      Comparison      Multi-Agent
   Chat             Systems         & Performance     & Optimization  Orchestration
   
Foundation    │   Intermediate   │   Advanced       │   Expert
──────────────┴──────────────────┴──────────────────┴──────────────►
```

---

## 📅 Workshopprogram

### 🚀 Halvdagsworkshop (3,5 timmar)

**Perfekt för: teamutbildningar, hackathoner, konferensworkshoppar**

| Tid | Längd | Session | Ämnen | Aktiviteter |
|------|----------|---------|--------|------------|
| **0:00** | 30 min | Installation och introduktion | Miljöinställning, installation av Foundry Local | Installera beroenden, verifiera installationen |
| **0:30** | 30 min | Session 01 | Grundläggande chatkompletteringar, strömning | Kör anteckningsboken, ändra promptar |
| **1:00** | 45 min | Session 02 | RAG-pipeline, inbäddningar, utvärdering | Bygg ett RAG-system, testa frågor |
| **1:45** | 15 min | Paus | ☕ Kaffe och frågor | — |
| **2:00** | 30 min | Session 03 | Jämförelse av flera modeller | Jämför minst tre modeller |
| **2:30** | 30 min | Session 04 | Avvägningar mellan små och stora språkmodeller | Analysera prestanda/och kvalitet |
| **3:00** | 30 min | Session 05–06 | System med flera agenter och routning | Utforska avancerade mönster |

**Resultat**: Deltagarna går hem med sex fungerande Edge AI-applikationer och produktionsklara kodmönster.

---

### 🎓 Heldagsworkshop (6 timmar)

**Perfekt för: fördjupad utbildning, intensivkurser, universitetskurser**

| Tid | Längd | Session | Ämnen | Aktiviteter |
|------|----------|---------|--------|------------|
| **0:00** | 45 min | Installation och teori | Miljöinställning, grunderna i Edge AI | Installera, verifiera och diskutera användningsfall |
| **0:45** | 45 min | Session 01 | Fördjupning i chatkompletteringar | Implementera grundläggande chatt och chatt med strömning |
| **1:30** | 30 min | Paus | ☕ Kaffe och nätverkande | — |
| **2:00** | 60 min | Session 02 (Båda) | RAG-pipeline och RAGAS-utvärdering | Bygg ett komplett RAG-system |
| **3:00** | 30 min | Praktisk laboration 1 | Anpassad RAG för din domän | Tillämpa på dina egna dokument |
| **3:30** | 30 min | Lunch | 🍽️ | — |
| **4:00** | 45 min | Session 03 | Metodik för jämförelser | Systematisk modelljämförelse |
| **4:45** | 45 min | Session 04 | Optimeringsstrategier | Analys av små och stora språkmodeller |
| **5:30** | 60 min | Session 05–06 | Avancerad orkestrering | System med flera agenter, routning |
| **6:30** | 30 min | Praktisk laboration 2 | Bygg ett anpassat agentsystem | Utforma en egen orkestrerare |

**Resultat**: Djup förståelse för Edge AI-mönster samt två anpassade projekt.

---

### 📚 Självstudier (2 veckor)

**Perfekt för: enskilda deltagare, onlinekurser, självstudier**

#### Vecka 1: Grunderna (6 timmar)

| Dag | Fokus | Längd | Anteckningsböcker | Hemuppgift |
|-----|-------|----------|-----------|----------|
| **Mån** | Installation och grunder | 1,5 tim | Session 01 | Ändra promptar, testa strömning |
| **Ons** | Grunderna i RAG | 2 tim | Session 02 (båda) | Lägg till egna dokument |
| **Fre** | Jämförelser | 1,5 tim | Session 03 | Jämför fler modeller |
| **Lör** | Repetition och övning | 1 tim | Hela vecka 1 | Gör klart övningarna, felsök |

#### Vecka 2: Avancerat (5 timmar)

| Dag | Fokus | Längd | Anteckningsböcker | Hemuppgift |
|-----|-------|----------|-----------|----------|
| **Mån** | Optimering | 1,5 tim | Session 04 | Dokumentera avvägningar |
| **Ons** | System med flera agenter | 2 tim | Session 05 | Utforma anpassade agenter |
| **Fre** | Intelligent routning | 1,5 tim | Session 06 (båda) | Bygg routningslogik |
| **Lör** | Slutprojekt | 2 tim | Integration | Kombinera flera mönster |

**Resultat**: Bemästrade Edge AI-mönster samt ett projekt till din portfolio.

---

## 📔 Beskrivningar av anteckningsböcker

### 📘 Session 01: Kom igång med chatt
**Fil**: `session01_chat_bootstrap.ipynb`  
**Längd**: 20–30 minuter  
**Förkunskaper**: Inga  
**Svårighetsgrad**: ⭐ Nybörjare

**Det här får du lära dig**:
- Installera och konfigurera Foundry Local Python SDK
- Använd `FoundryLocalManager` för automatisk tjänsteidentifiering
- Implementera grundläggande chatkompletteringar med ett OpenAI-kompatibelt API
- Bygg strömningssvar för en bättre användarupplevelse
- Hantera fel och otillgängliga tjänster på ett smidigt sätt

**Viktiga begrepp**: Tjänstehantering, chatkompletteringar, strömning, felhantering

**Det här kommer du att bygga**: Interaktiv chattapplikation med stöd för strömning

---

### 📗 Session 02: RAG-pipeline
**Fil**: `session02_rag_pipeline.ipynb`  
**Längd**: 30–45 minuter  
**Förkunskaper**: Session 01  
**Svårighetsgrad**: ⭐⭐ Medel

**Det här får du lära dig**:
- Implementera Retrieval Augmented Generation (RAG) -mönster
- Skapa vektorinbäddningar med sentence-transformers
- Bygga semantisk sökning med cosinuslikhet
- Förankra LLM-svar i domändokument
- Hantera valfria beroenden med importsäkringar

**Viktiga begrepp**: RAG-arkitektur, inbäddningar, semantisk sökning, vektorlikhet

**Det här kommer du att bygga**: Fråge- och svarssystem förankrat i dokument

---

### 📗 Session 02: RAG-utvärdering med RAGAS
**Fil**: `session02_rag_eval_ragas.ipynb`  
**Längd**: 30–45 minuter  
**Förkunskaper**: Session 02: RAG-pipeline  
**Svårighetsgrad**: ⭐⭐ Medel

**Det här får du lära dig**:
- Utvärdera RAG-kvalitet med branschstandardiserade mått
- Mäta kontextrelevans, svarrelevans och trohet
- Använda RAGAS-ramverket för systematisk utvärdering
- Identifiera och åtgärda problem med RAG-kvalitet
- Bygga utvärderingsdatauppsättningar för din domän

**Viktiga begrepp**: RAG-utvärdering, RAGAS-mått, kvalitetsmätning, systematisk testning

**Det här kommer du att bygga**: Ramverk för utvärdering av RAG-kvalitet

---

### 📙 Session 03: Jämför OSS-modeller
**Fil**: `session03_benchmark_oss_models.ipynb`  
**Längd**: 30–45 minuter  
**Förkunskaper**: Session 01  
**Svårighetsgrad**: ⭐⭐ Medel

**Det här får du lära dig**:
- Jämföra flera modeller systematiskt
- Mäta svarstid, genomströmning och tid till första token
- Implementera smidig degradering vid modellfel
- Jämföra prestanda mellan modellfamiljer
- Visualisera och analysera jämförelseresultat

**Viktiga begrepp**: Prestandajämförelser, svarstidsmätning, modelljämförelse, statistisk analys

**Det här kommer du att bygga**: Verktygssvit för jämförelse av flera modeller

---

### 📙 Session 04: Modelljämförelse (Små språkmodeller jämfört med stora språkmodeller)
**Fil**: `session04_model_compare.ipynb`  
**Längd**: 30–45 minuter  
**Förkunskaper**: Session 01 och 03  
**Svårighetsgrad**: ⭐⭐⭐ Avancerad

**Det här får du lära dig**:
- Jämföra små språkmodeller med stora språkmodeller
- Analysera avvägningar mellan prestanda och kvalitet
- Mäta mått på lämplighet för Edge AI
- Välja optimala modeller utifrån driftsättningsbegränsningar
- Dokumentera kriterier för modellval

**Viktiga begrepp**: Modellval, avvägningsanalys, optimeringsstrategier, driftsättningsplanering

**Det här kommer du att bygga**: Ramverk för jämförelse av små och stora språkmodeller

---

### 📕 Session 05: Orkestrerare för flera agenter
**Fil**: `session05_agents_orchestrator.ipynb`  
**Längd**: 45–60 minuter  
**Förkunskaper**: Session 01–02  
**Svårighetsgrad**: ⭐⭐⭐ Avancerad

**Det här får du lära dig**:
- Utforma specialiserade agenter för olika uppgifter
- Implementera agentminne och kontexthantering
- Bygga samordnarmönster för samarbete mellan agenter
- Hantera agentkommunikation och överlämningar
- Övervaka prestanda för system med flera agenter

**Viktiga begrepp**: Agentarkitektur, samordnarmönster, minneshantering, agentorkestrering

**Det här kommer du att bygga**: System med flera agenter, en samordnare och specialister

---

### 📕 Session 06: Modellrouter
**Fil**: `session06_models_router.ipynb`  
**Längd**: 30–45 minuter  
**Förkunskaper**: Session 01 och 03  
**Svårighetsgrad**: ⭐⭐⭐ Avancerad

**Det här får du lära dig**:
- Implementera avsiktsidentifiering och mönstermatchning
- Bygga nyckelordsbaserad modellroutning
- Automatiskt dirigera frågor till lämpliga modeller
- Konfigurera register med flera modeller
- Övervaka routningsbeslut och prestanda

**Viktiga begrepp**: Avsiktsidentifiering, modellroutning, mönstermatchning, intelligent val

**Det här kommer du att bygga**: Intelligent modellroutningssystem

---

### 📕 Session 06: Pipeline i flera steg
**Fil**: `session06_models_pipeline.ipynb`  
**Längd**: 30–45 minuter  
**Förkunskaper**: Session 01 och 06: Router  
**Svårighetsgrad**: ⭐⭐⭐ Avancerad

**Det här får du lära dig**:
- Bygga AI-pipelines i flera steg (planera → köra → förfina)
- Integrera en router för intelligent modellval
- Implementera felhantering och återhämtning i pipelinen
- Övervaka pipelinens prestanda och steg
- Utforma skalbara arkitekturer där modeller används som verktyg

**Viktiga begrepp**: Pipelinearkitektur, bearbetning i flera steg, felåterhämtning, skalbarhetsmönster

**Det här kommer du att bygga**: Intelligent pipeline i flera steg med routning

---

## 🚀 Kom igång

### Förkunskaper

**Systemkrav**:
- **Operativsystem**: Windows 10/11, macOS 11+ eller Linux (Ubuntu 20.04+)
- **RAM**: minst 8 GB, 16 GB+ rekommenderas
- **Lagring**: minst 10 GB ledigt utrymme för modeller
- **Maskinvara**: CPU med AVX2; GPU (CUDA, Qualcomm NPU) valfritt

**Programvarukrav**:
- **Python 3.11+** med pip
- **Jupyter Notebook** eller **VS Code** med Jupyter-tillägget
- **Microsoft Foundry Local** installerat och konfigurerat
- **Git** (för att klona lagringsplatsen)

### Installationssteg

#### 1. Installera Foundry Local

**Windows**:
```cmd
winget install Microsoft.FoundryLocal
```

**macOS**:
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Verifiera installationen**:
```bash
foundry --version
```

#### 2. Konfigurera Python-miljön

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

#### 3. Starta Foundry Local

```bash
# Load a model (auto-downloads if needed)
foundry run phi-4-mini

# Verify service is running
foundry server status
```

#### 4. Starta Jupyter

```bash
# Start Jupyter Notebook
jupyter notebook notebooks/

# Or use VS Code with Jupyter extension
code notebooks/
```

### Snabb verifiering

Kör detta i en Python-cell för att verifiera konfigurationen:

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

**Förväntat resultat**: En hälsningsrespons från den lokala modellen.

---

## 📝 Bästa praxis för workshopen

### För workshopledare

**Före workshopen**:
- ✅ Skicka installationsanvisningar en vecka i förväg
- ✅ Testa alla anteckningsböcker på målhårdvaran
- ✅ Förbered en felsökningsguide för vanliga problem
- ✅ Ha reservmodeller redo (phi-3.5-mini om phi-4-mini inte fungerar)
- ✅ Skapa en gemensam chattkanal för frågor

**Under workshopen**:
- ✅ Börja med en snabb kontroll av miljön (5 minuter)
- ✅ Dela felsökningsresurser direkt
- ✅ Uppmuntra experimenterande och ändringar
- ✅ Använd pauser strategiskt (efter varannan session)
- ✅ Se till att assistenter finns tillgängliga för individuell hjälp

**Efter workshopen**:
- ✅ Dela kompletta, fungerande anteckningsböcker och lösningar
- ✅ Tillhandahåll länkar till ytterligare resurser
- ✅ Skapa en enkät för återkoppling och förbättringar
- ✅ Erbjud öppna frågestunder för uppföljningsfrågor

### För deltagare

**Få ut så mycket som möjligt av lärandet**:
- ✅ Slutför konfigurationen innan workshopen börjar
- ✅ Kör varje kodcell själv (läs inte bara)
- ✅ Experimentera med parametrar och instruktioner
- ✅ Anteckna insikter och fallgropar
- ✅ Ställ frågor när du kör fast (andra har troligen samma fråga)

**Vanliga fallgropar att undvika**:
- ❌ Hoppa över ordningen för cellkörning (kör i ordningsföljd)
- ❌ Läsa felmeddelanden slarvigt
- ❌ Stressa igenom utan att förstå
- ❌ Ignorera förklaringar i Markdown
- ❌ Inte spara dina ändrade anteckningsböcker

**Felsökningstips**:
1. **Tjänsten körs inte**: Kontrollera `foundry server status`
2. **Importfel**: Kontrollera att den virtuella miljön är aktiverad
3. **Modellen hittas inte**: Kör `foundry model list` för att visa inlästa modeller
4. **Långsam prestanda**: Kontrollera RAM-användningen och stäng andra program
5. **Oväntade resultat**: Starta om kärnan och kör alla celler från början

---

## 🔗 Ytterligare resurser

### Workshopmaterial

- **[Workshopens huvudguide](../Readme.md)** - Översikt, lärandemål och karriärmöjligheter
- **[Python-exempel](../../../../Workshop/samples)** - Tillhörande Python-skript för varje session
- **[Sessionsguider](../../../../Workshop)** - Detaljerade Markdown-guider (Session01-06)
- **[Skript](../../../../Workshop/scripts)** - Verktyg för validering och testning
- **[Felsökning](./TROUBLESHOOTING.md)** - Vanliga problem och lösningar
- **[Snabbstart](./quickstart.md)** - Guide för att snabbt komma igång

### Dokumentation

- **[Foundry Local-dokumentation](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)** - Officiell Microsoft-dokumentation
- **[OpenAI Python SDK](https://github.com/openai/openai-python)** - Referens för OpenAI SDK
- **[Sentence Transformers](https://www.sbert.net/)** - Dokumentation för inbäddningsmodeller
- **[RAGAS Framework](https://docs.ragas.io/)** - Mätvärden för RAG-utvärdering

### Community

- **[GitHub Discussions](https://github.com/microsoft/edgeai-for-beginners/discussions)** - Ställ frågor och dela projekt
- **[Azure AI Foundry Discord](https://discord.com/invite/ByRwuEEgH4)** - Support i realtid från communityn
- **[Stack Overflow](https://stackoverflow.com/questions/tagged/foundry-local)** - Tekniska frågor och svar

---

## 🎯 Rekommendationer för lärandespår

### Nybörjarspår (Börja här)

1. **Session 01** - Kom igång med chatt
2. **Session 02** - RAG-pipeline
3. **Session 03** - Jämför riktmärken för modeller

**Tid**: ~2 timmar | **Fokus**: Grundläggande mönster

---

### Spår för medelnivå

1. Slutför nybörjarspåret
2. **Session 02** - RAG-utvärdering
3. **Session 04** - Modelljämförelse

**Tid**: ~4 timmar | **Fokus**: Kvalitet och optimering

---

### Avancerat spår (Hela workshopen)

1. Slutför spåret för medelnivå
2. **Session 05** - Orkestrering av flera agenter
3. **Session 06** - Modellrouter
4. **Session 06** - Pipeline med flera steg

**Tid**: ~6 timmar | **Fokus**: Produktionsmönster

---

### Spår för egna projekt

1. Slutför nybörjarspåret (Sessionerna 01–03)
2. Välj EN avancerad session utifrån ditt mål:
   - **Bygga en RAG-app?** → Utvärdering i session 02
   - **Optimera prestanda?** → Jämförelse i session 04
   - **Komplexa arbetsflöden?** → Orkestrering i session 05
   - **Skalbar arkitektur?** → Router + pipeline i session 06

**Tid**: ~3 timmar | **Fokus**: Projektanpassade färdigheter

---

## 📊 Framgångsmått

Följ dina framsteg med dessa delmål:

- [ ] **Konfiguration klar** - Foundry Local körs och alla beroenden är installerade
- [ ] **Första chatten** - Session 01 slutförd, chattströmning fungerar
- [ ] **RAG byggd** - Session 02 slutförd, systemet för dokumentfrågor och svar fungerar
- [ ] **Modeller utvärderade** - Session 03 slutförd, prestandadata insamlade
- [ ] **Avvägningar analyserade** - Session 04 slutförd, kriterier för modellval dokumenterade
- [ ] **Agenter orkestrerade** - Session 05 slutförd, system med flera agenter fungerar
- [ ] **Routing implementerad** - Session 06 slutförd, intelligent modellval fungerar
- [ ] **Eget projekt** - Tillämpat workshopens mönster på ditt eget användningsfall

---

## 🤝 Bidra

Hittat ett problem eller har du ett förslag? Vi välkomnar bidrag!

- **Rapportera problem**: [GitHub Issues](https://github.com/microsoft/edgeai-for-beginners/issues)
- **Föreslå förbättringar**: [GitHub Discussions](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **Skicka in PR:er**: Följ [Riktlinjer för bidrag](../../AGENTS.md)

---

## 📄 Licens

Den här workshopen ingår i [EdgeAI for Beginners](https://github.com/microsoft/edgeai-for-beginners) -lagringsplatsen och är licensierad under [MIT-licensen](../../../../LICENSE).

---

**Redo att bygga produktionsklara Edge AI-applikationer?**  
**Börja med [Session 01: Kom igång med chatt](./session01_chat_bootstrap.ipynb) →**

---

*Senast uppdaterad: 8 oktober 2025 | Workshopversion: 2.0*

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->