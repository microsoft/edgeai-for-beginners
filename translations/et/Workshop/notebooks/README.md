# Töötoa märkmikud

> **Interaktiivsed Jupyteri märkmikud Edge AI praktiliseks õppimiseks**
>
> Järkjärgulised omas tempos läbitavad õpetused, mis viivad lihtsatest vestluse lõpetamistest täiustatud mitme agendiga süsteemideni, kasutades Microsoft Foundry Localit ja väikeseid keelemudeleid.

---

## 📖 Sissejuhatus

Tere tulemast kogusse **EdgeAI for Beginnersi töötoa märkmikud** . Need interaktiivsed Jupyteri märkmikud pakuvad praktilist õpikogemust, kus kirjutate, käivitate ja katsetate Edge AI koodi reaalajas.

### Miks Jupyteri märkmikud?

Erinevalt tavalistest õpetustest pakuvad need märkmikud järgmist:

- **Interaktiivne õpe**: Käivitage koodilahtrid ja vaadake kohe tulemusi
- **Katsetamine**: Muutke parameetreid ja jälgige muutusi reaalajas
- **Dokumentatsioon**: Tekstisisesed selgitused ja Markdowni lahtrid juhatavad teid mõistete juurde
- **Korratavus**: Täielikud töötavad näited, millele saate viidata ja mida taaskasutada
- **Visualiseerimine**: Vaadake jõudlusnäitajaid, manuseid ja tulemusi otse märkmikus

### Mis teeb need märkmikud eriliseks?

Iga märkmik on koostatud, järgides **tootmisvalmis parimaid tavasid**:

✅ **Põhjalik veakäsitlus** – sujuv toimimine tõrgete korral ja informatiivsed veateated  
✅ **Tüübivihjed ja dokumentatsioon** – selged funktsioonide signatuurid ja docstringid  
✅ **Jõudluse jälgimine** – tokenikasutuse jälgimine ja latentsusaja mõõtmine  
✅ **Modulaarne ülesehitus** – korduvkasutatavad mustrid, mida saate oma projektidega kohandada  
✅ **Järkjärguline keerukus** – tugineb süstemaatiliselt eelmistele sessioonidele

---

## 🎯 Õpieesmärgid

### Omandatavad põhioskused

Neid märkmikke läbides omandate järgmised oskused:

1. **Kohalike AI-teenuste haldamine**
   - Microsoft Foundry Locali teenuste konfigureerimine ja haldamine
   - Riistvarale sobivate mudelite valimine ja laadimine
   - Ressursikasutuse jälgimine ja jõudluse optimeerimine
   - Teenuste tuvastamise ja seisundi kontrollimise käsitlemine

2. **AI-rakenduste arendamine**
   - OpenAI-ga ühilduvate vestluse lõpetamiste kohalik rakendamine
   - Parema kasutuskogemuse tagamiseks voogliideste loomine
   - Väikeste keelemudelite jaoks tõhusate viipade kujundamine
   - Kohalike mudelite rakendustesse integreerimine

3. **Otsinguga täiendatud genereerimine (RAG)**
   - Semantilise otsingu loomine vektor-manustega
   - LLM-i vastuste sidumine valdkonnapõhiste dokumentidega
   - RAG-i kvaliteedi hindamine RAGAS-i mõõdikutega
   - Prototüübist tootmiskeskkonnani skaleerimine

4. **Jõudluse optimeerimine**
   - Mitme mudeli süstemaatiline võrdlustestimine
   - Latentsusaja, läbilaskevõime ja esimese tokeni aja mõõtmine
   - Väikeste ja suurte keelemudelite võrdlemine
   - Jõudluse põhjal optimaalsete mudelite valimine/ja kvaliteedi kompromissid

5. **Mitme agendi orkestreerimine**
   - Erinevate ülesannete jaoks spetsialiseeritud agentide kujundamine
   - Agentide mälu ja konteksti haldamise rakendamine
   - Mitme agendi koordineerimine keerukates töövoogudes
   - Agentide koostöö koordinaatorimustrite loomine

6. **Arukas mudelite suunamine**
   - Kavatsuse tuvastamise ja mustrite sobitamise rakendamine
   - Päringute automaatne suunamine sobivatele mudelitele
   - Mitmeetapiliste töötlusahelate loomine (plaani → teosta → täiusta)
   - Skaleeritavate mudel-tööriistadena arhitektuuride kujundamine

---

## 🎓 Õpitulemused

### Mida te loote

| Märkmik | Tulemus | Näidatavad oskused | Raskusaste |
|----------|-------------|---------------------|------------|
| **Sessioon 01** | Vestlusrakendus voogedastusega | Teenuse seadistamine, lihtsad lõpetamised, voogedastuse kasutuskogemus | ⭐ Algaja |
| **Sessioon 02 (RAG)** | RAG-i töötlusahel hindamisega | Manused, semantiline otsing, kvaliteedimõõdikud | ⭐⭐ Kesktase |
| **Sessioon 02 (Hindamine)** | RAG-i kvaliteedi hindaja | RAGAS-i mõõdikud, süstemaatiline hindamine | ⭐⭐ Kesktase |
| **Sessioon 03** | Mitme mudeli võrdlustest | Jõudluse mõõtmine, mudelite võrdlus | ⭐⭐ Kesktase |
| **Sessioon 04** | Väikeste ja suurte keelemudelite võrdleja | Kompromisside analüüs, optimeerimisstrateegiad | ⭐⭐⭐ Edasijõudnu |
| **Sessioon 05** | Mitme agendi orkestreerija | Agentide kujundamine, mälu, koordineerimine | ⭐⭐⭐ Edasijõudnu |
| **Sessioon 06 (Suunaja)** | Arukas suunamissüsteem | Kavatsuse tuvastamine, mudeli valimine | ⭐⭐⭐ Edasijõudnu |
| **Sessioon 06 (Töötlusahel)** | Mitmeetapiline töötlusahel | Plaan/teosta/täienda töövooge | ⭐⭐⭐ Edasijõudnu |

### Pädevuse järkjärguline areng

```
Session 01 ────► Session 02 ────► Session 03 ────► Session 04 ────► Session 05-06
   Basic            RAG             Benchmarking      Comparison      Multi-Agent
   Chat             Systems         & Performance     & Optimization  Orchestration
   
Foundation    │   Intermediate   │   Advanced       │   Expert
──────────────┴──────────────────┴──────────────────┴──────────────►
```

---

## 📅 Töötoa ajakava

### 🚀 Poolepäevane töötuba (3,5 tundi)

**Sobib suurepäraselt: meeskonnakoolitusteks, häkatonideks, konverentsitöötubadeks**

| Aeg | Kestus | Sessioon | Teemad | Tegevused |
|------|----------|---------|--------|------------|
| **0:00** | 30 min | Seadistamine ja sissejuhatus | Keskkonna seadistamine, Foundry Locali paigaldamine | Sõltuvuste paigaldamine, seadistuse kontrollimine |
| **0:30** | 30 min | Sessioon 01 | Lihtsad vestluse lõpetamised, voogedastus | Märkmiku käivitamine, viipade muutmine |
| **1:00** | 45 min | Sessioon 02 | RAG-i töötlusahel, manused, hindamine | RAG-süsteemi loomine, päringute testimine |
| **1:45** | 15 min | Paus | ☕ Kohv ja küsimused | — |
| **2:00** | 30 min | Sessioon 03 | Mitme mudeli võrdlustestimine | Vähemalt kolme mudeli võrdlemine |
| **2:30** | 30 min | Sessioon 04 | Väikeste ja suurte keelemudelite kompromissid | Jõudluse analüüsimine/kvaliteet |
| **3:00** | 30 min | Sessioonid 05–06 | Mitme agendiga süsteemid ja suunamine | Täiustatud mustrite uurimine |

**Tulemus**: Osalejad lahkuvad kuue töötava Edge AI rakenduse ja tootmisvalmis koodimustritega.

---

### 🎓 Terve päeva töötuba (6 tundi)

**Sobib suurepäraselt: põhjalikuks koolituseks, intensiivkursusteks, ülikoolikursusteks**

| Aeg | Kestus | Sessioon | Teemad | Tegevused |
|------|----------|---------|--------|------------|
| **0:00** | 45 min | Seadistamine ja teooria | Keskkonna seadistamine, Edge AI põhialused | Paigaldamine, kontrollimine, kasutusjuhtude arutelu |
| **0:45** | 45 min | Sessioon 01 | Vestluse lõpetamiste põhjalik käsitlus | Lihtsa ja voogedastusega vestluse rakendamine |
| **1:30** | 30 min | Paus | ☕ Kohv ja suhtlusvõrgustumine | — |
| **2:00** | 60 min | Sessioon 02 (Mõlemad) | RAG-i töötlusahel ja RAGAS-i hindamine | Täieliku RAG-süsteemi loomine |
| **3:00** | 30 min | Praktiline labor 1 | Teie valdkonna kohandatud RAG | Rakendamine oma dokumentidele |
| **3:30** | 30 min | Lõuna | 🍽️ | — |
| **4:00** | 45 min | Sessioon 03 | Võrdlustestimise metoodika | Süstemaatiline mudelite võrdlus |
| **4:45** | 45 min | Sessioon 04 | Optimeerimisstrateegiad | Väikeste ja suurte keelemudelite analüüs |
| **5:30** | 60 min | Sessioonid 05–06 | Täiustatud orkestreerimine | Mitme agendiga süsteemid, suunamine |
| **6:30** | 30 min | Praktiline labor 2 | Kohandatud agendisüsteemi loomine | Oma orkestreerija kujundamine |

**Tulemus**: Edge AI mustrite põhjalik mõistmine ja kaks kohandatud projekti.

---

### 📚 Omas tempos õppimine (2 nädalat)

**Sobib suurepäraselt: üksikõppijatele, veebikursustele, iseseisvaks õppimiseks**

#### 1. nädal: põhialused (6 tundi)

| Päev | Fookus | Kestus | Märkmikud | Kodutöö |
|-----|-------|----------|-----------|----------|
| **E** | Seadistamine ja alused | 1,5 tundi | Sessioon 01 | Viipade muutmine, voogedastuse testimine |
| **K** | RAG-i põhialused | 2 tundi | Sessioon 02 (mõlemad) | Oma dokumentide lisamine |
| **R** | Võrdlustestimine | 1,5 tundi | Sessioon 03 | Lisamudelite võrdlemine |
| **L** | Kordamine ja harjutamine | 1 tund | Kõik 1. nädala teemad | Harjutuste lahendamine, vigade silumine |

#### 2. nädal: edasijõudnutele (5 tundi)

| Päev | Fookus | Kestus | Märkmikud | Kodutöö |
|-----|-------|----------|-----------|----------|
| **E** | Optimeerimine | 1,5 tundi | Sessioon 04 | Kompromisside dokumenteerimine |
| **K** | Mitme agendiga süsteemid | 2 tundi | Sessioon 05 | Kohandatud agentide kujundamine |
| **R** | Arukas suunamine | 1,5 tundi | Sessioon 06 (mõlemad) | Suunamisloogika loomine |
| **L** | Lõputöö | 2 tundi | Integreerimine | Mitme mustri ühendamine |

**Tulemus**: Edge AI mustrite valdamine ja portfooliosse sobiv projekt.

---

## 📔 Märkmike kirjeldused

### 📘 Sessioon 01: Vestluse algseadistus
**Fail**: `session01_chat_bootstrap.ipynb`  
**Kestus**: 20–30 minutit  
**Eeltingimused**: Puuduvad  
**Raskusaste**: ⭐ Algaja

**Mida õpite**:
- Foundry Locali Python SDK paigaldamine ja konfigureerimine
- Kasutage `FoundryLocalManager` teenuse automaatseks tuvastamiseks
- Lihtsate vestluse lõpetamiste rakendamine OpenAI-ga ühilduva API abil
- Voogvastuste loomine parema kasutuskogemuse tagamiseks
- Vigade ja teenuse kättesaamatuse sujuv käsitlemine

**Põhimõisted**: Teenusehaldus, vestluse lõpetamised, voogedastus, veakäsitlus

**Mida loote**: Interaktiivne vestlusrakendus voogedastuse toega

---

### 📗 Sessioon 02: RAG-i töötlusahel
**Fail**: `session02_rag_pipeline.ipynb`  
**Kestus**: 30–45 minutit  
**Eeltingimused**: Sessioon 01  
**Raskusaste**: ⭐⭐ Kesktase

**Mida õpite**:
- Otsinguga täiendatud genereerimise rakendamine (RAG) muster
- Vektormanuste loomine sentence-transformersiga
- Semantilise otsingu loomine koosinus-sarnasuse abil
- LLM-i vastuste sidumine valdkonna dokumentidega
- Valikuliste sõltuvuste käsitlemine impordikontrollidega

**Põhimõisted**: RAG-i arhitektuur, manused, semantiline otsing, vektorite sarnasus

**Mida loote**: Dokumentidele tuginev küsimuste-vastuste süsteem

---

### 📗 Sessioon 02: RAG-i hindamine RAGAS-iga
**Fail**: `session02_rag_eval_ragas.ipynb`  
**Kestus**: 30–45 minutit  
**Eeltingimused**: Sessioon 02: RAG-i töötlusahel  
**Raskusaste**: ⭐⭐ Kesktase

**Mida õpite**:
- RAG-i kvaliteedi hindamine valdkonna standardmõõdikutega
- Konteksti asjakohasuse, vastuse asjakohasuse ja tõepärasuse mõõtmine
- RAGAS-i raamistiku kasutamine süstemaatiliseks hindamiseks
- RAG-i kvaliteediprobleemide tuvastamine ja parandamine
- Oma valdkonna hindamisandmestike loomine

**Põhimõisted**: RAG-i hindamine, RAGAS-i mõõdikud, kvaliteedi mõõtmine, süstemaatiline testimine

**Mida loote**: RAG-i kvaliteedi hindamise raamistik

---

### 📙 Sessioon 03: Avatud lähtekoodiga mudelite võrdlustestimine
**Fail**: `session03_benchmark_oss_models.ipynb`  
**Kestus**: 30–45 minutit  
**Eeltingimused**: Sessioon 01  
**Raskusaste**: ⭐⭐ Kesktase

**Mida õpite**:
- Mitme mudeli süstemaatiline võrdlustestimine
- Latentsusaja, läbilaskevõime ja esimese tokeni aja mõõtmine
- Mudelitõrgete korral sujuva toimimise rakendamine
- Jõudluse võrdlemine eri mudeliperede vahel
- Võrdlustesti tulemuste visualiseerimine ja analüüsimine

**Põhimõisted**: Jõudluse võrdlustestimine, latentsusaja mõõtmine, mudelite võrdlemine, statistiline analüüs

**Mida loote**: Mitme mudeli võrdlustestide komplekt

---

### 📙 Sessioon 04: Mudelite võrdlus (Väike ja suur keelemudel)
**Fail**: `session04_model_compare.ipynb`  
**Kestus**: 30–45 minutit  
**Eeltingimused**: Sessioonid 01 ja 03  
**Raskusaste**: ⭐⭐⭐ Edasijõudnu

**Mida õpite**:
- Väikeste ja suurte keelemudelite võrdlemine
- Jõudluse ja kvaliteedi kompromisside analüüsimine
- Servas kasutamiseks sobivuse mõõdikute mõõtmine
- Juurutuspiirangutele optimaalsete mudelite valimine
- Mudeli valiku kriteeriumide dokumenteerimine

**Põhimõisted**: Mudeli valik, kompromisside analüüs, optimeerimisstrateegiad, juurutuse kavandamine

**Mida loote**: Väikeste ja suurte keelemudelite võrdlusraamistik

---

### 📕 Sessioon 05: Mitme agendi orkestreerija
**Fail**: `session05_agents_orchestrator.ipynb`  
**Kestus**: 45–60 minutit  
**Eeltingimused**: Sessioonid 01–02  
**Raskusaste**: ⭐⭐⭐ Edasijõudnu

**Mida õpite**:
- Erinevate ülesannete jaoks spetsialiseeritud agentide kujundamine
- Agentide mälu ja konteksti haldamise rakendamine
- Agentide koostöö koordinaatorimustrite loomine
- Agentidevahelise suhtluse ja üleandmiste käsitlemine
- Mitme agendiga süsteemi jõudluse jälgimine

**Põhimõisted**: Agendi arhitektuur, koordinaatorimustrid, mäluhaldus, agentide orkestreerimine

**Mida loote**: Mitme agendiga süsteem koordinaatori ja spetsialistidega

---

### 📕 Sessioon 06: Mudelite suunaja
**Fail**: `session06_models_router.ipynb`  
**Kestus**: 30–45 minutit  
**Eeltingimused**: Sessioonid 01 ja 03  
**Raskusaste**: ⭐⭐⭐ Edasijõudnu

**Mida õpite**:
- Kavatsuse tuvastamise ja mustrite sobitamise rakendamine
- Märksõnapõhise mudelite suunamise loomine
- Päringute automaatne suunamine sobivatele mudelitele
- Mitme mudeliga registrite konfigureerimine
- Suunamisotsuste ja jõudluse jälgimine

**Põhimõisted**: Kavatsuse tuvastamine, mudelite suunamine, mustrite sobitamine, arukas valimine

**Mida loote**: Arukas mudelite suunamissüsteem

---

### 📕 Sessioon 06: Mitmeetapiline töötlusahel
**Fail**: `session06_models_pipeline.ipynb`  
**Kestus**: 30–45 minutit  
**Eeltingimused**: Sessioonid 01 ja 06: suunaja  
**Raskusaste**: ⭐⭐⭐ Edasijõudnu

**Mida õpite**:
- Mitmeetapiliste AI töötlusahelate loomine (plaani → teosta → täiusta)
- Suunaja integreerimine arukaks mudelivalikuks
- Töötlusahela veakäsitluse ja taastumise rakendamine
- Töötlusahela jõudluse ja etappide jälgimine
- Skaleeritavate mudel-tööriistadena arhitektuuride kujundamine

**Põhimõisted**: Töötlusahela arhitektuur, mitmeetapiline töötlus, veast taastumine, skaleeritavuse mustrid

**Mida loote**: Arukas mitmeetapiline suunamisega töötlusahel

---

## 🚀 Alustamine

### Eeltingimused

**Süsteeminõuded**:
- **Operatsioonisüsteem**: Windows 10/11, macOS 11+ või Linux (Ubuntu 20.04+)
- **RAM**: vähemalt 8 GB, soovitatavalt 16 GB või rohkem
- **Salvestusruum**: mudelite jaoks vähemalt 10 GB vaba ruumi
- **Riistvara**: AVX2-ga protsessor; GPU (CUDA, Qualcomm NPU) valikuline

**Tarkvaranõuded**:
- **Python 3.11+** koos pipiga
- **Jupyter Notebook** või **VS Code** Jupyteri laiendusega
- **Microsoft Foundry Local** paigaldatud ja konfigureeritud
- **Git** (hoidla kloonimiseks)

### Paigaldamise juhised

#### 1. Paigalda Foundry Local

**Windows**:
```cmd
winget install Microsoft.FoundryLocal
```

**macOS**:
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Paigalduse kontrollimine**:
```bash
foundry --version
```

#### 2. Seadista Pythoni keskkond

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

#### 3. Käivita Foundry Local

```bash
# Load a model (auto-downloads if needed)
foundry run phi-4-mini

# Verify service is running
foundry server status
```

#### 4. Käivita Jupyter

```bash
# Start Jupyter Notebook
jupyter notebook notebooks/

# Or use VS Code with Jupyter extension
code notebooks/
```

### Kiirkontroll

Käivita seadistuse kontrollimiseks see Pythoni lahtris:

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

**Oodatav väljund**: Kohaliku mudeli tervitav vastus.

---

## 📝 Töötoa head tavad

### Juhendajatele

**Enne töötuba**:
- ✅ Saada paigaldusjuhised nädal aega ette
- ✅ Testi kõiki märkmikke sihtriistvaral
- ✅ Koosta levinud probleemide tõrkeotsingu juhend
- ✅ Hoia varumudelid valmis (phi-3.5-mini juhuks, kui phi-4-mini ei tööta)
- ✅ Loo küsimuste jaoks ühine vestluskanal

**Töötoa ajal**:
- ✅ Alusta keskkonna kiire kontrolliga (5 minutit)
- ✅ Jaga tõrkeotsingu materjale kohe
- ✅ Julgusta katsetama ja muudatusi tegema
- ✅ Kasuta pause läbimõeldult (iga 2 sessiooni järel)
- ✅ Võimalda juhendajate abi individuaalselt

**Pärast töötuba**:
- ✅ Jaga täielikke töökorras märkmikke ja lahendusi
- ✅ Jaga linke lisamaterjalidele
- ✅ Koosta täiustamiseks tagasisideküsitlus
- ✅ Paku järelküsimuste jaoks konsultatsiooniaegu

### Õppijatele

**Õpi võimalikult palju**:
- ✅ Tee seadistus enne töötoa algust lõpuni
- ✅ Käivita iga koodilahter ise (ära piirdu lugemisega)
- ✅ Katseta parameetrite ja viipadega
- ✅ Tee märkmeid tähelepanekute ja probleemide kohta
- ✅ Küsi abi, kui jääd hätta (tõenäoliselt on teistel sama küsimus)

**Levinud vead, mida vältida**:
- ❌ Koodilahtrite käivitamine vales järjekorras (käivita järjest)
- ❌ Veateadete hooletu lugemine
- ❌ Kiirustamine ilma sisust aru saamata
- ❌ Markdown-selgituste eiramine
- ❌ Muudetud märkmike salvestamata jätmine

**Silumisnõuanded**:
1. **Teenus ei tööta**: Kontrolli `foundry server status`
2. **Impordivead**: Veendu, et virtuaalkeskkond on aktiveeritud
3. **Mudel puudub**: Käivita `foundry model list` laaditud mudelite loetlemiseks
4. **Aeglane jõudlus**: Kontrolli RAM-i kasutust ja sulge muud rakendused
5. **Ootamatud tulemused**: Taaskäivita kernel ja käivita kõik lahtrid algusest peale

---

## 🔗 Lisamaterjalid

### Töötoa materjalid

- **[Töötoa põhijuhend](../Readme.md)** - Ülevaade, õpieesmärgid, karjäärivõimalused
- **[Pythoni näited](../../../../Workshop/samples)** - Iga sessiooni vastavad Pythoni skriptid
- **[Sessioonide juhendid](../../../../Workshop)** - Üksikasjalikud Markdown-juhendid (Session01-06)
- **[Skriptid](../../../../Workshop/scripts)** - Kontrollimis- ja testimisutiliidid
- **[Tõrkeotsing](./TROUBLESHOOTING.md)** - Levinud probleemid ja lahendused
- **[Kiirstart](./quickstart.md)** - Kiirjuhend alustamiseks

### Dokumentatsioon

- **[Foundry Locali dokumentatsioon](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)** - Microsofti ametlik dokumentatsioon
- **[OpenAI Pythoni SDK](https://github.com/openai/openai-python)** - OpenAI SDK viitedokumentatsioon
- **[Sentence Transformers](https://www.sbert.net/)** - Manustamismudelite dokumentatsioon
- **[RAGAS Framework](https://docs.ragas.io/)** - RAG-i hindamismõõdikud

### Kogukond

- **[GitHubi arutelud](https://github.com/microsoft/edgeai-for-beginners/discussions)** - Esita küsimusi ja jaga projekte
- **[Azure AI Foundry Discord](https://discord.com/invite/ByRwuEEgH4)** - Kogukonna reaalajas tugi
- **[Stack Overflow](https://stackoverflow.com/questions/tagged/foundry-local)** - Tehnilised küsimused ja vastused

---

## 🎯 Soovituslik õpitee

### Algajate õpitee (Alusta siit)

1. **Sessioon 01** - Vestluse alglaadimine
2. **Sessioon 02** - RAG-töövoog
3. **Sessioon 03** - Mudelite võrdluskatse

**Aeg**: ~2 tundi | **Fookus**: Põhimustrid

---

### Kesktaseme õpitee

1. Läbi algajate õpitee
2. **Sessioon 02** - RAG-i hindamine
3. **Sessioon 04** - Mudelite võrdlus

**Aeg**: ~4 tundi | **Fookus**: Kvaliteet ja optimeerimine

---

### Edasijõudnute õpitee (Kogu töötuba)

1. Läbi kesktaseme õpitee
2. **Sessioon 05** - Mitme agendiga orkestraator
3. **Sessioon 06** - Mudelisuunaja
4. **Sessioon 06** - Mitmeastmeline töövoog

**Aeg**: ~6 tundi | **Fookus**: Tootmiskeskkonna mustrid

---

### Kohandatud projekti õpitee

1. Läbi algajate õpitee (Sessioonid 01–03)
2. Vali oma eesmärgi põhjal ÜKS edasijõudnute sessioon:
   - **RAG-rakenduse loomine?** → Sessioon 02: hindamine
   - **Jõudluse optimeerimine?** → Sessioon 04: võrdlus
   - **Keerukad töövood?** → Sessioon 05: orkestraator
   - **Skaleeritav arhitektuur?** → Sessioon 06: suunaja + töövoog

**Aeg**: ~3 tundi | **Fookus**: Projektipõhised oskused

---

## 📊 Edu mõõdikud

Jälgi oma edusamme järgmiste verstapostide abil:

- [ ] **Seadistus valmis** - Foundry Local töötab ja kõik sõltuvused on paigaldatud
- [ ] **Esimene vestlus** - Sessioon 01 läbitud, voogedastusega vestlus töötab
- [ ] **RAG loodud** - Sessioon 02 läbitud, dokumentide küsimuste-vastuste süsteem töötab
- [ ] **Mudelid võrdlustestitud** - Sessioon 03 läbitud, jõudlusandmed kogutud
- [ ] **Kompromissid analüüsitud** - Sessioon 04 läbitud, mudeli valikukriteeriumid dokumenteeritud
- [ ] **Agendid orkestreeritud** - Sessioon 05 läbitud, mitme agendiga süsteem töötab
- [ ] **Suunamine rakendatud** - Sessioon 06 läbitud, nutikas mudelivalik töötab
- [ ] **Kohandatud projekt** - Rakendasid töötoa mustreid enda kasutusjuhul

---

## 🤝 Kaasaitamine

Leidsid probleemi või soovid midagi soovitada? Ootame kaastööd!

- **Teata probleemist**: [GitHubi probleemid](https://github.com/microsoft/edgeai-for-beginners/issues)
- **Soovita täiustusi**: [GitHubi arutelud](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **Esita PR-e**: Järgi [Kaasaitamise juhised](../../AGENTS.md)

---

## 📄 Litsents

See töötuba on osa hoidlast [EdgeAI for Beginners](https://github.com/microsoft/edgeai-for-beginners) ja seda levitatakse litsentsi alusel [MIT License](../../../../LICENSE).

---

**Kas oled valmis looma tootmiskeskkonnaks sobivaid Edge AI rakendusi?**  
**Alusta siit: [Sessioon 01: vestluse alglaadimine](./session01_chat_bootstrap.ipynb) →**

---

*Viimati uuendatud: 8. oktoober 2025 | Töötoa versioon: 2.0*

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->