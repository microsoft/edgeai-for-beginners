# Workshopnotitieboeken

> **Interactieve Jupyter-notitieboeken voor praktijkgericht leren over Edge AI**
>
> Stapsgewijze tutorials in je eigen tempo, van eenvoudige chatvoltooiingen tot geavanceerde systemen met meerdere agents, met Microsoft Foundry Local en kleine taalmodellen.

---

## 📖 Inleiding

Welkom bij de verzameling **Workshopnotitieboeken EdgeAI voor beginners** . Deze interactieve Jupyter-notitieboeken bieden een praktijkgerichte leerervaring waarin je in realtime code voor Edge AI schrijft, uitvoert en ermee experimenteert.

### Waarom Jupyter-notitieboeken?

In tegenstelling tot traditionele tutorials bieden deze notitieboeken:

- **Interactief leren**: Voer codecellen uit en zie direct de resultaten
- **Experimenteren**: Wijzig parameters en bekijk de veranderingen in realtime
- **Documentatie**: Inline-uitleg en Markdown-cellen begeleiden je door de concepten
- **Reproduceerbaarheid**: Complete werkende voorbeelden die je kunt raadplegen en hergebruiken
- **Visualisatie**: Bekijk prestatiestatistieken, embeddings en resultaten inline

### Wat maakt deze notitieboeken bijzonder?

Elk notitieboek is ontworpen volgens **productierijpe best practices**:

✅ **Uitgebreide foutafhandeling** - Elegante terugvalopties en informatieve foutmeldingen  
✅ **Typehints en documentatie** - Duidelijke functiehandtekeningen en docstrings  
✅ **Prestatiemonitoring** - Registratie van tokengebruik en metingen van latentie  
✅ **Modulair ontwerp** - Herbruikbare patronen die je aan je projecten kunt aanpassen  
✅ **Geleidelijk toenemende complexiteit** - Bouwt stapsgewijs voort op eerdere sessies

---

## 🎯 Leerdoelen

### Kernvaardigheden die je ontwikkelt

Door deze notitieboeken te doorlopen, leer je het volgende beheersen:

1. **Beheer van lokale AI-services**
   - Configureer en beheer Microsoft Foundry Local-services
   - Selecteer en laad geschikte modellen voor je hardware
   - Monitor het resourcegebruik en optimaliseer de prestaties
   - Behandel servicedetectie en statuscontroles

2. **Ontwikkeling van AI-toepassingen**
   - Implementeer lokaal chatvoltooiingen die compatibel zijn met OpenAI
   - Bouw streaminginterfaces voor een betere gebruikerservaring
   - Ontwerp effectieve prompts voor kleine taalmodellen
   - Integreer lokale modellen in toepassingen

3. **Retrieval-augmented generation (RAG)**
   - Maak semantisch zoeken met vector-embeddings
   - Baseer antwoorden van LLM's op domeinspecifieke documenten
   - Evalueer de RAG-kwaliteit met RAGAS-statistieken
   - Schaal op van prototype naar productie

4. **Prestatieoptimalisatie**
   - Benchmark meerdere modellen op systematische wijze
   - Meet latentie, doorvoer en tijd tot het eerste token
   - Vergelijk kleine taalmodellen met grote taalmodellen
   - Selecteer optimale modellen op basis van prestaties/afwegingen rond kwaliteit

5. **Orkestratie van meerdere agents**
   - Ontwerp gespecialiseerde agents voor verschillende taken
   - Implementeer agentgeheugen en contextbeheer
   - Coördineer meerdere agents in complexe workflows
   - Bouw coördinatorpatronen voor samenwerking tussen agents

6. **Intelligente modelroutering**
   - Implementeer intentiedetectie en patroonherkenning
   - Stuur query's automatisch naar geschikte modellen
   - Bouw meerstapspijplijnen (plannen → uitvoeren → verfijnen)
   - Ontwerp schaalbare architecturen waarin modellen als tools fungeren

---

## 🎓 Leerresultaten

### Wat je gaat bouwen

| Notitieboek | Op te leveren resultaat | Aangetoonde vaardigheden | Moeilijkheidsgraad |
|----------|-------------|---------------------|------------|
| **Sessie 01** | Chatapp met streaming | Serviceconfiguratie, basisvoltooiingen, streaming-UX | ⭐ Beginner |
| **Sessie 02 (RAG)** | RAG-pijplijn met evaluatie | Embeddings, semantisch zoeken, kwaliteitsstatistieken | ⭐⭐ Gemiddeld |
| **Sessie 02 (Evaluatie)** | RAG-kwaliteitsbeoordelaar | RAGAS-statistieken, systematische evaluatie | ⭐⭐ Gemiddeld |
| **Sessie 03** | Benchmark voor meerdere modellen | Prestatiemeting, modelvergelijking | ⭐⭐ Gemiddeld |
| **Sessie 04** | Vergelijker voor kleine en grote taalmodellen | Analyse van afwegingen, optimalisatiestrategieën | ⭐⭐⭐ Gevorderd |
| **Sessie 05** | Orchestrator voor meerdere agents | Agentontwerp, geheugen, coördinatie | ⭐⭐⭐ Gevorderd |
| **Sessie 06 (Router)** | Intelligent routeringssysteem | Intentiedetectie, modelselectie | ⭐⭐⭐ Gevorderd |
| **Sessie 06 (Pijplijn)** | Meerstapspijplijn | Plannen/uitvoeren/workflows verfijnen | ⭐⭐⭐ Gevorderd |

### Competentieontwikkeling

```
Session 01 ────► Session 02 ────► Session 03 ────► Session 04 ────► Session 05-06
   Basic            RAG             Benchmarking      Comparison      Multi-Agent
   Chat             Systems         & Performance     & Optimization  Orchestration
   
Foundation    │   Intermediate   │   Advanced       │   Expert
──────────────┴──────────────────┴──────────────────┴──────────────►
```

---

## 📅 Workshopschema

### 🚀 Workshop van een halve dag (3,5 uur)

**Ideaal voor: trainingssessies voor teams, hackathons, workshops op conferenties**

| Tijd | Duur | Sessie | Onderwerpen | Activiteiten |
|------|----------|---------|--------|------------|
| **0:00** | 30 min | Installatie en introductie | Omgeving instellen, Foundry Local installeren | Afhankelijkheden installeren, installatie controleren |
| **0:30** | 30 min | Sessie 01 | Eenvoudige chatvoltooiingen, streaming | Notitieboek uitvoeren, prompts aanpassen |
| **1:00** | 45 min | Sessie 02 | RAG-pijplijn, embeddings, evaluatie | RAG-systeem bouwen, query's testen |
| **1:45** | 15 min | Pauze | ☕ Koffie en vragen | — |
| **2:00** | 30 min | Sessie 03 | Benchmarking van meerdere modellen | Vergelijk 3 of meer modellen |
| **2:30** | 30 min | Sessie 04 | Afwegingen tussen kleine en grote taalmodellen | Prestaties analyseren/kwaliteit |
| **3:00** | 30 min | Sessie 05-06 | Systemen met meerdere agents en routering | Geavanceerde patronen verkennen |

**Resultaat**: Deelnemers vertrekken met 6 werkende Edge AI-toepassingen en productierijpe codepatronen.

---

### 🎓 Workshop van een hele dag (6 uur)

**Ideaal voor: diepgaande trainingen, bootcamps, universitaire cursussen**

| Tijd | Duur | Sessie | Onderwerpen | Activiteiten |
|------|----------|---------|--------|------------|
| **0:00** | 45 min | Installatie en theorie | Omgeving instellen, grondbeginselen van Edge AI | Installeren, controleren, toepassingsgebieden bespreken |
| **0:45** | 45 min | Sessie 01 | Diepgaande verkenning van chatvoltooiingen | Eenvoudige chat en streamingchat implementeren |
| **1:30** | 30 min | Pauze | ☕ Koffie en netwerken | — |
| **2:00** | 60 min | Sessie 02 (Beide) | RAG-pijplijn en RAGAS-evaluatie | Compleet RAG-systeem bouwen |
| **3:00** | 30 min | Praktijklab 1 | Aangepaste RAG voor je domein | Toepassen op eigen documenten |
| **3:30** | 30 min | Lunch | 🍽️ | — |
| **4:00** | 45 min | Sessie 03 | Methodologie voor benchmarking | Systematische modelvergelijking |
| **4:45** | 45 min | Sessie 04 | Optimalisatiestrategieën | Analyse van kleine versus grote taalmodellen |
| **5:30** | 60 min | Sessie 05-06 | Geavanceerde orkestratie | Systemen met meerdere agents, routering |
| **6:30** | 30 min | Praktijklab 2 | Aangepast agentsysteem bouwen | Ontwerp je eigen orchestrator |

**Resultaat**: Diepgaand inzicht in Edge AI-patronen en 2 eigen projecten.

---

### 📚 Leren in eigen tempo (2 weken)

**Ideaal voor: individuele cursisten, online cursussen, zelfstudie**

#### Week 1: Grondbeginselen (6 uur)

| Dag | Focus | Duur | Notitieboeken | Huiswerk |
|-----|-------|----------|-----------|----------|
| **Ma** | Installatie en basisbeginselen | 1,5 uur | Sessie 01 | Pas prompts aan, test streaming |
| **Wo** | Grondbeginselen van RAG | 2 uur | Sessie 02 (beide) | Voeg je eigen documenten toe |
| **Vr** | Benchmarking | 1,5 uur | Sessie 03 | Vergelijk extra modellen |
| **Za** | Herhaling en oefenen | 1 uur | Alle sessies van week 1 | Maak oefeningen af, los fouten op |

#### Week 2: Geavanceerd (5 uur)

| Dag | Focus | Duur | Notitieboeken | Huiswerk |
|-----|-------|----------|-----------|----------|
| **Ma** | Optimalisatie | 1,5 uur | Sessie 04 | Leg afwegingen vast |
| **Wo** | Systemen met meerdere agents | 2 uur | Sessie 05 | Ontwerp aangepaste agents |
| **Vr** | Intelligente routering | 1,5 uur | Sessie 06 (beide) | Bouw routeringslogica |
| **Za** | Eindproject | 2 uur | Integratie | Combineer meerdere patronen |

**Resultaat**: Beheersing van Edge AI-patronen en een portfolio-project.

---

## 📔 Beschrijvingen van de notitieboeken

### 📘 Sessie 01: Chat opstarten
**Bestand**: `session01_chat_bootstrap.ipynb`  
**Duur**: 20-30 minuten  
**Vereisten**: Geen  
**Moeilijkheidsgraad**: ⭐ Beginner

**Wat je leert**:
- Installeer en configureer de Foundry Local Python-SDK
- Gebruik `FoundryLocalManager` voor automatische servicedetectie
- Implementeer eenvoudige chatvoltooiingen met de OpenAI-compatibele API
- Bouw streamingreacties voor een betere gebruikerservaring
- Behandel fouten en onbeschikbaarheid van services op een nette manier

**Belangrijke concepten**: Servicebeheer, chatvoltooiingen, streaming, foutafhandeling

**Wat je gaat bouwen**: Interactieve chattoepassing met ondersteuning voor streaming

---

### 📗 Sessie 02: RAG-pijplijn
**Bestand**: `session02_rag_pipeline.ipynb`  
**Duur**: 30-45 minuten  
**Vereisten**: Sessie 01  
**Moeilijkheidsgraad**: ⭐⭐ Gemiddeld

**Wat je leert**:
- Retrieval-augmented generation implementeren (RAG) patroon
- Vector-embeddings maken met sentence-transformers
- Semantisch zoeken met cosinusovereenkomst bouwen
- Antwoorden van LLM's baseren op domeindocumenten
- Optionele afhankelijkheden afhandelen met importcontroles

**Belangrijke concepten**: RAG-architectuur, embeddings, semantisch zoeken, vectorovereenkomst

**Wat je gaat bouwen**: Vraag-en-antwoordsysteem gebaseerd op documenten

---

### 📗 Sessie 02: RAG-evaluatie met RAGAS
**Bestand**: `session02_rag_eval_ragas.ipynb`  
**Duur**: 30-45 minuten  
**Vereisten**: Sessie 02 RAG-pijplijn  
**Moeilijkheidsgraad**: ⭐⭐ Gemiddeld

**Wat je leert**:
- RAG-kwaliteit evalueren met industriestandaardstatistieken
- Relevantie van context en antwoorden en getrouwheid meten
- Het RAGAS-framework gebruiken voor systematische evaluatie
- RAG-kwaliteitsproblemen opsporen en oplossen
- Evaluatiedatasets voor je domein samenstellen

**Belangrijke concepten**: RAG-evaluatie, RAGAS-statistieken, kwaliteitsmeting, systematisch testen

**Wat je gaat bouwen**: Framework voor RAG-kwaliteitsevaluatie

---

### 📙 Sessie 03: OSS-modellen benchmarken
**Bestand**: `session03_benchmark_oss_models.ipynb`  
**Duur**: 30-45 minuten  
**Vereisten**: Sessie 01  
**Moeilijkheidsgraad**: ⭐⭐ Gemiddeld

**Wat je leert**:
- Meerdere modellen systematisch benchmarken
- Latentie, doorvoer en tijd tot het eerste token meten
- Elegante terugvalopties implementeren voor modelstoringen
- Prestaties van verschillende modelfamilies vergelijken
- Benchmarkresultaten visualiseren en analyseren

**Belangrijke concepten**: Prestatiebenchmarking, latentiemeting, modelvergelijking, statistische analyse

**Wat je gaat bouwen**: Suite voor benchmarking van meerdere modellen

---

### 📙 Sessie 04: Modellen vergelijken (Kleine versus grote taalmodellen)
**Bestand**: `session04_model_compare.ipynb`  
**Duur**: 30-45 minuten  
**Vereisten**: Sessies 01, 03  
**Moeilijkheidsgraad**: ⭐⭐⭐ Gevorderd

**Wat je leert**:
- Kleine taalmodellen vergelijken met grote taalmodellen
- Afwegingen tussen prestaties en kwaliteit analyseren
- Statistieken voor geschiktheid voor edge-apparaten meten
- Optimale modellen selecteren op basis van implementatiebeperkingen
- Beslissingscriteria voor modelselectie documenteren

**Belangrijke concepten**: Modelselectie, analyse van afwegingen, optimalisatiestrategieën, implementatieplanning

**Wat je gaat bouwen**: Framework voor vergelijking van kleine en grote taalmodellen

---

### 📕 Sessie 05: Orchestrator voor meerdere agents
**Bestand**: `session05_agents_orchestrator.ipynb`  
**Duur**: 45-60 minuten  
**Vereisten**: Sessies 01-02  
**Moeilijkheidsgraad**: ⭐⭐⭐ Gevorderd

**Wat je leert**:
- Gespecialiseerde agents voor verschillende taken ontwerpen
- Agentgeheugen en contextbeheer implementeren
- Coördinatorpatronen voor samenwerking tussen agents bouwen
- Communicatie en overdracht tussen agents afhandelen
- De prestaties van systemen met meerdere agents monitoren

**Belangrijke concepten**: Agentarchitectuur, coördinatorpatronen, geheugenbeheer, agentorkestratie

**Wat je gaat bouwen**: Systeem met meerdere agents, een coördinator en gespecialiseerde agents

---

### 📕 Sessie 06: Modelrouter
**Bestand**: `session06_models_router.ipynb`  
**Duur**: 30-45 minuten  
**Vereisten**: Sessies 01, 03  
**Moeilijkheidsgraad**: ⭐⭐⭐ Gevorderd

**Wat je leert**:
- Intentiedetectie en patroonherkenning implementeren
- Modelroutering op basis van trefwoorden bouwen
- Query's automatisch naar geschikte modellen routeren
- Registers voor meerdere modellen configureren
- Routeringsbeslissingen en prestaties monitoren

**Belangrijke concepten**: Intentiedetectie, modelroutering, patroonherkenning, intelligente selectie

**Wat je gaat bouwen**: Intelligent modelrouteringssysteem

---

### 📕 Sessie 06: Meerstapspijplijn
**Bestand**: `session06_models_pipeline.ipynb`  
**Duur**: 30-45 minuten  
**Vereisten**: Sessies 01, 06 Router  
**Moeilijkheidsgraad**: ⭐⭐⭐ Gevorderd

**Wat je leert**:
- Meerstaps-AI-pijplijnen bouwen (plannen → uitvoeren → verfijnen)
- Een router integreren voor intelligente modelselectie
- Foutafhandeling en herstel in pijplijnen implementeren
- Prestaties en fasen van pijplijnen monitoren
- Schaalbare architecturen ontwerpen waarin modellen als tools fungeren

**Belangrijke concepten**: Pijplijnarchitectuur, verwerking in meerdere fasen, foutherstel, schaalbaarheidspatronen

**Wat je gaat bouwen**: Intelligente meerstapspijplijn met routering

---

## 🚀 Aan de slag

### Vereisten

**Systeemvereisten**:
- **Besturingssysteem**: Windows 10/11, macOS 11+ of Linux (Ubuntu 20.04+)
- **RAM**: minimaal 8 GB, 16 GB+ aanbevolen
- **Opslag**: 10 GB+ vrije ruimte voor modellen
- **Hardware**: CPU met AVX2; GPU (CUDA, Qualcomm NPU) optioneel

**Softwarevereisten**:
- **Python 3.11+** met pip
- **Jupyter Notebook** of **VS Code** met Jupyter-extensie
- **Microsoft Foundry Local** geïnstalleerd en geconfigureerd
- **Git** (om de repository te klonen)

### Installatiestappen

#### 1. Foundry Local installeren

**Windows**:
```cmd
winget install Microsoft.FoundryLocal
```

**macOS**:
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Installatie controleren**:
```bash
foundry --version
```

#### 2. Python-omgeving instellen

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

#### 3. Foundry Local starten

```bash
# Load a model (auto-downloads if needed)
foundry run phi-4-mini

# Verify service is running
foundry server status
```

#### 4. Jupyter starten

```bash
# Start Jupyter Notebook
jupyter notebook notebooks/

# Or use VS Code with Jupyter extension
code notebooks/
```

### Snelle controle

Voer dit uit in een Python-cel om de installatie te controleren:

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

**Verwachte uitvoer**: Een begroetingsreactie van het lokale model.

---

## 📝 Aanbevolen werkwijzen voor workshops

### Voor docenten

**Vóór de workshop**:
- ✅ Verstuur de installatie-instructies 1 week van tevoren
- ✅ Test alle notebooks op de doelhardware
- ✅ Bereid een gids voor probleemoplossing voor veelvoorkomende problemen voor
- ✅ Zorg voor back-upmodellen (phi-3.5-mini als phi-4-mini niet werkt)
- ✅ Richt een gedeeld chatkanaal in voor vragen

**Tijdens de workshop**:
- ✅ Begin met een snelle controle van de omgeving (5 minuten)
- ✅ Deel meteen hulpmiddelen voor probleemoplossing
- ✅ Moedig experimenteren en aanpassingen aan
- ✅ Plan pauzes strategisch in (na elke 2 sessies)
- ✅ Zorg dat assistenten beschikbaar zijn voor individuele hulp

**Na de workshop**:
- ✅ Deel complete werkende notebooks en oplossingen
- ✅ Geef links naar aanvullende bronnen
- ✅ Maak een enquête om feedback te verzamelen en verbeteringen aan te brengen
- ✅ Bied spreekuren aan voor vervolgvragen

### Voor cursisten

**Haal het meeste uit je leerervaring**:
- ✅ Rond de installatie af voordat de workshop begint
- ✅ Voer elke codecel zelf uit (lees ze niet alleen)
- ✅ Experimenteer met parameters en prompts
- ✅ Noteer inzichten en aandachtspunten
- ✅ Stel vragen als je vastloopt (anderen hebben waarschijnlijk dezelfde vraag)

**Veelvoorkomende valkuilen om te vermijden**:
- ❌ De uitvoervolgorde van cellen overslaan (voer ze in volgorde uit)
- ❌ Foutmeldingen niet zorgvuldig lezen
- ❌ Erdoorheen haasten zonder het te begrijpen
- ❌ Markdown-uitleg negeren
- ❌ Je aangepaste notebooks niet opslaan

**Tips voor foutopsporing**:
1. **Service is niet actief**: Controleer `foundry server status`
2. **Importfouten**: Controleer of de virtuele omgeving is geactiveerd
3. **Model niet gevonden**: Voer uit `foundry model list` om de geladen modellen weer te geven
4. **Trage prestaties**: Controleer het RAM-gebruik en sluit andere toepassingen
5. **Onverwachte resultaten**: Start de kernel opnieuw en voer alle cellen vanaf het begin uit

---

## 🔗 Aanvullende bronnen

### Workshopmateriaal

- **[Hoofdgids van de workshop](../Readme.md)** - Overzicht, leerdoelen en loopbaanresultaten
- **[Python-voorbeelden](../../../../Workshop/samples)** - Bijbehorende Python-scripts voor elke sessie
- **[Sessiehandleidingen](../../../../Workshop)** - Gedetailleerde Markdown-handleidingen (Session01-06)
- **[Scripts](../../../../Workshop/scripts)** - Hulpmiddelen voor validatie en testen
- **[Probleemoplossing](./TROUBLESHOOTING.md)** - Veelvoorkomende problemen en oplossingen
- **[Snel aan de slag](./quickstart.md)** - Gids om snel aan de slag te gaan

### Documentatie

- **[Foundry Local-documentatie](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)** - Officiële Microsoft-documentatie
- **[OpenAI Python SDK](https://github.com/openai/openai-python)** - Naslaginformatie voor de OpenAI SDK
- **[Sentence Transformers](https://www.sbert.net/)** - Documentatie over embeddingmodellen
- **[RAGAS Framework](https://docs.ragas.io/)** - Metrieken voor RAG-evaluatie

### Community

- **[GitHub Discussions](https://github.com/microsoft/edgeai-for-beginners/discussions)** - Stel vragen en deel projecten
- **[Azure AI Foundry Discord](https://discord.com/invite/ByRwuEEgH4)** - Realtime ondersteuning vanuit de community
- **[Stack Overflow](https://stackoverflow.com/questions/tagged/foundry-local)** - Technische vragen en antwoorden

---

## 🎯 Aanbevolen leertrajecten

### Traject voor beginners (Begin hier)

1. **Sessie 01** - Chat opzetten
2. **Sessie 02** - RAG-pijplijn
3. **Sessie 03** - Modellen benchmarken

**Duur**: ~2 uur | **Focus**: Fundamentele patronen

---

### Traject voor halfgevorderden

1. Voltooi het traject voor beginners
2. **Sessie 02** - RAG-evaluatie
3. **Sessie 04** - Modellen vergelijken

**Duur**: ~4 uur | **Focus**: Kwaliteit en optimalisatie

---

### Gevorderd traject (Volledige workshop)

1. Voltooi het traject voor halfgevorderden
2. **Sessie 05** - Orchestrator voor meerdere agents
3. **Sessie 06** - Modelrouter
4. **Sessie 06** - Pijplijn met meerdere stappen

**Duur**: ~6 uur | **Focus**: Productiepatronen

---

### Traject voor een eigen project

1. Voltooi het traject voor beginners (Sessies 01-03)
2. Kies ÉÉN gevorderde sessie op basis van je doel:
   - **Een RAG-app bouwen?** → Sessie 02 Evaluatie
   - **Prestaties optimaliseren?** → Sessie 04 Vergelijking
   - **Complexe workflows?** → Sessie 05 Orchestrator
   - **Schaalbare architectuur?** → Sessie 06 Router + pijplijn

**Duur**: ~3 uur | **Focus**: Projectspecifieke vaardigheden

---

## 📊 Succescriteria

Houd je voortgang bij aan de hand van deze mijlpalen:

- [ ] **Installatie voltooid** - Foundry Local actief, alle afhankelijkheden geïnstalleerd
- [ ] **Eerste chat** - Sessie 01 voltooid, streamingchat werkt
- [ ] **RAG gebouwd** - Sessie 02 voltooid, systeem voor documentvragen en antwoorden werkt
- [ ] **Modellen gebenchmarkt** - Sessie 03 voltooid, prestatiegegevens verzameld
- [ ] **Afwegingen geanalyseerd** - Sessie 04 voltooid, criteria voor modelselectie vastgelegd
- [ ] **Agents georkestreerd** - Sessie 05 voltooid, systeem met meerdere agents werkt
- [ ] **Routering geïmplementeerd** - Sessie 06 voltooid, intelligente modelselectie werkt
- [ ] **Eigen project** - Pas de patronen uit de workshop toe op je eigen toepassing

---

## 🤝 Bijdragen

Een probleem gevonden of een suggestie? Bijdragen zijn welkom!

- **Problemen melden**: [GitHub Issues](https://github.com/microsoft/edgeai-for-beginners/issues)
- **Verbeteringen voorstellen**: [GitHub Discussions](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **Pull requests indienen**: Volg de [Richtlijnen voor bijdragen](../../AGENTS.md)

---

## 📄 Licentie

Deze workshop maakt deel uit van de [EdgeAI for Beginners](https://github.com/microsoft/edgeai-for-beginners) repository en is gelicentieerd onder de [MIT-licentie](../../../../LICENSE).

---

**Klaar om productieklare Edge AI-toepassingen te bouwen?**  
**Begin met [Sessie 01: Chat opzetten](./session01_chat_bootstrap.ipynb) →**

---

*Laatst bijgewerkt: 8 oktober 2025 | Workshopversie: 2.0*

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->