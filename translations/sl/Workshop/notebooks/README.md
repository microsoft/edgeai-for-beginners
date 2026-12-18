# Delovni zvezki za delavnico

> **Interaktivni Jupyterjevi zvezki za praktično učenje robne UI**
>
> Postopna, samostojna učna gradiva, ki vodijo od osnovnih dopolnitev klepeta do naprednih večagentnih sistemov z uporabo Microsoft Foundry Local in majhnih jezikovnih modelov.

---

## 📖 Uvod

Dobrodošli v zbirki **Delavniških zvezkov EdgeAI za začetnike** . Ti interaktivni Jupyterjevi zvezki ponujajo praktično učno izkušnjo, v kateri boste v realnem času pisali, izvajali in preizkušali kodo za robno UI.

### Zakaj Jupyterjevi zvezki?

Za razliko od običajnih vadnic ti zvezki ponujajo:

- **Interaktivno učenje**: Izvajajte celice s kodo in takoj si oglejte rezultate
- **Eksperimentiranje**: Spreminjajte parametre in opazujte spremembe v realnem času
- **Dokumentacija**: Vgrajene razlage in celice Markdown vas vodijo skozi koncepte
- **Ponovljivost**: Popolni delujoči primeri, ki jih lahko uporabite kot referenco in znova uporabite
- **Vizualizacija**: Vgrajeno si oglejte meritve zmogljivosti, vdelave in rezultate

### Zakaj so ti zvezki posebni?

Vsak zvezek je zasnovan v skladu z **najboljšimi praksami za produkcijo**:

✅ **Celovita obravnava napak** - Ustrezno delovanje ob napakah in informativna sporočila o napakah  
✅ **Namigi za tipe in dokumentacija** - Jasni podpisi funkcij in docstringi  
✅ **Spremljanje zmogljivosti** - Sledenje porabi žetonov in merjenje zakasnitve  
✅ **Modularna zasnova** - Vzorci za ponovno uporabo, ki jih lahko prilagodite svojim projektom  
✅ **Postopna zahtevnost** - Sistematično nadgrajuje znanje iz prejšnjih srečanj

---

## 🎯 Učni cilji

### Ključna znanja, ki jih boste usvojili

Z delom s temi zvezki boste obvladali:

1. **Upravljanje lokalnih storitev UI**
   - Konfiguriranje in upravljanje storitev Microsoft Foundry Local
   - Izbiro in nalaganje ustreznih modelov za vašo strojno opremo
   - Spremljanje porabe virov in optimizacijo zmogljivosti
   - Upravljanje odkrivanja storitev in preverjanja njihovega stanja

2. **Razvoj aplikacij UI**
   - Lokalno izvajanje dopolnitev klepeta, združljivih z OpenAI
   - Izdelavo pretočnih vmesnikov za boljšo uporabniško izkušnjo
   - Oblikovanje učinkovitih pozivov za majhne jezikovne modele
   - Vključevanje lokalnih modelov v aplikacije

3. **Generiranje z razširitvijo z iskanjem (RAG)**
   - Ustvarjanje semantičnega iskanja z vektorskimi vdelavami
   - Utemeljevanje odgovorov LLM na dokumentih, specifičnih za določeno področje
   - Ocenjevanje kakovosti RAG z metrikami RAGAS
   - Prehod od prototipa do produkcije

4. **Optimizacija zmogljivosti**
   - Sistematično primerjalno vrednotenje več modelov
   - Merjenje zakasnitve, prepustnosti in časa do prvega žetona
   - Primerjavo majhnih jezikovnih modelov z velikimi jezikovnimi modeli
   - Izbiro optimalnih modelov na podlagi zmogljivosti/kompromisov glede kakovosti

5. **Orkestracija več agentov**
   - Načrtovanje specializiranih agentov za različne naloge
   - Izvajanje pomnilnika agentov in upravljanja konteksta
   - Usklajevanje več agentov v zapletenih potekih dela
   - Izdelavo vzorcev koordinatorja za sodelovanje agentov

6. **Inteligentno usmerjanje modelov**
   - Izvajanje zaznavanja namere in ujemanja vzorcev
   - Samodejno usmerjanje poizvedb k ustreznim modelom
   - Izdelavo večstopenjskih cevovodov (načrtuj → izvedi → izboljšaj)
   - Načrtovanje razširljivih arhitektur, v katerih so modeli orodja

---

## 🎓 Učni rezultati

### Kaj boste izdelali

| Zvezek | Rezultat | Prikazana znanja | Težavnost |
|----------|-------------|---------------------|------------|
| **Srečanje 01** | Klepetalna aplikacija s pretočnim prikazom | Nastavitev storitve, osnovne dopolnitve, pretočna uporabniška izkušnja | ⭐ Začetna |
| **Srečanje 02 (RAG)** | Cevovod RAG z vrednotenjem | Vdelave, semantično iskanje, metrike kakovosti | ⭐⭐ Srednja |
| **Srečanje 02 (Vrednotenje)** | Ocenjevalnik kakovosti RAG | Metrike RAGAS, sistematično vrednotenje | ⭐⭐ Srednja |
| **Srečanje 03** | Primerjalno vrednotenje več modelov | Merjenje zmogljivosti, primerjava modelov | ⭐⭐ Srednja |
| **Srečanje 04** | Primerjalnik SLM in LLM | Analiza kompromisov, strategije optimizacije | ⭐⭐⭐ Napredna |
| **Srečanje 05** | Orkestrator več agentov | Zasnova agentov, pomnilnik, usklajevanje | ⭐⭐⭐ Napredna |
| **Srečanje 06 (Usmerjevalnik)** | Inteligentni sistem usmerjanja | Zaznavanje namere, izbira modela | ⭐⭐⭐ Napredna |
| **Srečanje 06 (Cevovod)** | Večstopenjski cevovod | Načrtovanje/izvajanje/izboljševanje potekov dela | ⭐⭐⭐ Napredna |

### Napredovanje v usposobljenosti

```
Session 01 ────► Session 02 ────► Session 03 ────► Session 04 ────► Session 05-06
   Basic            RAG             Benchmarking      Comparison      Multi-Agent
   Chat             Systems         & Performance     & Optimization  Orchestration
   
Foundation    │   Intermediate   │   Advanced       │   Expert
──────────────┴──────────────────┴──────────────────┴──────────────►
```

---

## 📅 Program delavnice

### 🚀 Poldnevna delavnica (3,5 ure)

**Primerno za: Usposabljanje ekip, hekatone, konferenčne delavnice**

| Čas | Trajanje | Srečanje | Teme | Dejavnosti |
|------|----------|---------|--------|------------|
| **0:00** | 30 min | Nastavitev in uvod | Nastavitev okolja, namestitev Foundry Local | Namestitev odvisnosti, preverjanje nastavitve |
| **0:30** | 30 min | Srečanje 01 | Osnovne dopolnitve klepeta, pretočni prikaz | Zagon zvezka, spreminjanje pozivov |
| **1:00** | 45 min | Srečanje 02 | Cevovod RAG, vdelave, vrednotenje | Izdelava sistema RAG, preizkus poizvedb |
| **1:45** | 15 min | Odmor | ☕ Kava in vprašanja | — |
| **2:00** | 30 min | Srečanje 03 | Primerjalno vrednotenje več modelov | Primerjava vsaj 3 modelov |
| **2:30** | 30 min | Srečanje 04 | Kompromisi med SLM in LLM | Analiza zmogljivosti/kakovost |
| **3:00** | 30 min | Srečanje 05–06 | Večagentni sistemi in usmerjanje | Raziskovanje naprednih vzorcev |

**Rezultat**: Udeleženci bodo odšli s 6 delujočimi aplikacijami robne UI in vzorci kode, pripravljenimi za produkcijo.

---

### 🎓 Celodnevna delavnica (6 ur)

**Primerno za: Poglobljeno usposabljanje, intenzivne tečaje, univerzitetne predmete**

| Čas | Trajanje | Srečanje | Teme | Dejavnosti |
|------|----------|---------|--------|------------|
| **0:00** | 45 min | Nastavitev in teorija | Nastavitev okolja, osnove robne UI | Namestitev, preverjanje, pogovor o primerih uporabe |
| **0:45** | 45 min | Srečanje 01 | Poglobljen pregled dopolnitev klepeta | Izvedba osnovnega in pretočnega klepeta |
| **1:30** | 30 min | Odmor | ☕ Kava in mreženje | — |
| **2:00** | 60 min | Srečanje 02 (Oboje) | Cevovod RAG in vrednotenje RAGAS | Izdelava celotnega sistema RAG |
| **3:00** | 30 min | Praktična vaja 1 | RAG po meri za vaše področje | Uporaba na lastnih dokumentih |
| **3:30** | 30 min | Kosilo | 🍽️ | — |
| **4:00** | 45 min | Srečanje 03 | Metodologija primerjalnega vrednotenja | Sistematična primerjava modelov |
| **4:45** | 45 min | Srečanje 04 | Strategije optimizacije | Analiza SLM in LLM |
| **5:30** | 60 min | Srečanje 05–06 | Napredna orkestracija | Večagentni sistemi, usmerjanje |
| **6:30** | 30 min | Praktična vaja 2 | Izdelava sistema agentov po meri | Zasnova lastnega orkestratorja |

**Rezultat**: Poglobljeno razumevanje vzorcev robne UI in 2 projekta po meri.

---

### 📚 Samostojno učenje (2 tedna)

**Primerno za: Posamezne udeležence, spletne tečaje, samostojno učenje**

#### 1. teden: Osnove (6 ur)

| Dan | Področje | Trajanje | Zvezki | Domača naloga |
|-----|-------|----------|-----------|----------|
| **Pon** | Nastavitev in osnove | 1,5 ure | Srečanje 01 | Spreminjanje pozivov, preizkušanje pretočnega prikaza |
| **Sre** | Osnove RAG | 2 uri | Srečanje 02 (oboje) | Dodajanje lastnih dokumentov |
| **Pet** | Primerjalno vrednotenje | 1,5 ure | Srečanje 03 | Primerjava dodatnih modelov |
| **Sob** | Pregled in vaja | 1 ura | Ves 1. teden | Dokončanje vaj, odpravljanje napak |

#### 2. teden: Napredne teme (5 ur)

| Dan | Področje | Trajanje | Zvezki | Domača naloga |
|-----|-------|----------|-----------|----------|
| **Pon** | Optimizacija | 1,5 ure | Srečanje 04 | Dokumentiranje kompromisov |
| **Sre** | Večagentni sistemi | 2 uri | Srečanje 05 | Zasnova agentov po meri |
| **Pet** | Inteligentno usmerjanje | 1,5 ure | Srečanje 06 (oboje) | Izdelava logike usmerjanja |
| **Sob** | Zaključni projekt | 2 uri | Integracija | Kombiniranje več vzorcev |

**Rezultat**: Obvladovanje vzorcev robne UI in projekt za portfelj.

---

## 📔 Opisi zvezkov

### 📘 Srečanje 01: Zagon klepeta
**Datoteka**: `session01_chat_bootstrap.ipynb`  
**Trajanje**: 20–30 minut  
**Predpogoji**: Noben  
**Težavnost**: ⭐ Začetna

**Kaj se boste naučili**:
- Namestiti in konfigurirati Foundry Local Python SDK
- Uporabiti `FoundryLocalManager` za samodejno odkrivanje storitev
- Izvesti osnovne dopolnitve klepeta z API-jem, združljivim z OpenAI
- Izdelati pretočne odgovore za boljšo uporabniško izkušnjo
- Ustrezno obravnavati napake in nedostopnost storitve

**Ključni koncepti**: Upravljanje storitev, dopolnitve klepeta, pretočni prikaz, obravnava napak

**Kaj boste izdelali**: Interaktivno klepetalno aplikacijo s podporo za pretočni prikaz

---

### 📗 Srečanje 02: Cevovod RAG
**Datoteka**: `session02_rag_pipeline.ipynb`  
**Trajanje**: 30–45 minut  
**Predpogoji**: Srečanje 01  
**Težavnost**: ⭐⭐ Srednja

**Kaj se boste naučili**:
- Izvesti generiranje z razširitvijo z iskanjem (RAG) vzorec
- Ustvariti vektorske vdelave s sentence-transformers
- Izdelati semantično iskanje s kosinusno podobnostjo
- Utemeljiti odgovore LLM na dokumentih s posameznega področja
- Upravljati neobvezne odvisnosti z zaščitnimi pogoji pri uvozu

**Ključni koncepti**: Arhitektura RAG, vdelave, semantično iskanje, vektorska podobnost

**Kaj boste izdelali**: Sistem za odgovarjanje na vprašanja na podlagi dokumentov

---

### 📗 Srečanje 02: Vrednotenje RAG z RAGAS
**Datoteka**: `session02_rag_eval_ragas.ipynb`  
**Trajanje**: 30–45 minut  
**Predpogoji**: Srečanje 02: Cevovod RAG  
**Težavnost**: ⭐⭐ Srednja

**Kaj se boste naučili**:
- Oceniti kakovost RAG z industrijskimi standardnimi metrikami
- Meriti relevantnost konteksta in odgovora ter zvestobo
- Uporabiti ogrodje RAGAS za sistematično vrednotenje
- Prepoznati in odpraviti težave s kakovostjo RAG
- Izdelati zbirke podatkov za vrednotenje za svoje področje

**Ključni koncepti**: Vrednotenje RAG, metrike RAGAS, merjenje kakovosti, sistematično preizkušanje

**Kaj boste izdelali**: Ogrodje za vrednotenje kakovosti RAG

---

### 📙 Srečanje 03: Primerjalno vrednotenje odprtokodnih modelov
**Datoteka**: `session03_benchmark_oss_models.ipynb`  
**Trajanje**: 30–45 minut  
**Predpogoji**: Srečanje 01  
**Težavnost**: ⭐⭐ Srednja

**Kaj se boste naučili**:
- Sistematično primerjalno vrednotiti več modelov
- Meriti zakasnitev, prepustnost in čas do prvega žetona
- Uvesti ustrezno delovanje ob napakah modela
- Primerjati zmogljivost med družinami modelov
- Vizualizirati in analizirati rezultate primerjalnega vrednotenja

**Ključni koncepti**: Primerjalno vrednotenje zmogljivosti, merjenje zakasnitve, primerjava modelov, statistična analiza

**Kaj boste izdelali**: Zbirko orodij za primerjalno vrednotenje več modelov

---

### 📙 Srečanje 04: Primerjava modelov (SLM in LLM)
**Datoteka**: `session04_model_compare.ipynb`  
**Trajanje**: 30–45 minut  
**Predpogoji**: Srečanja 01, 03  
**Težavnost**: ⭐⭐⭐ Napredna

**Kaj se boste naučili**:
- Primerjati majhne jezikovne modele z velikimi jezikovnimi modeli
- Analizirati kompromise med zmogljivostjo in kakovostjo
- Meriti metrike primernosti za robno okolje
- Izbrati optimalne modele glede na omejitve uvedbe
- Dokumentirati merila za odločanje pri izbiri modela

**Ključni koncepti**: Izbira modela, analiza kompromisov, strategije optimizacije, načrtovanje uvedbe

**Kaj boste izdelali**: Ogrodje za primerjavo SLM in LLM

---

### 📕 Srečanje 05: Orkestrator več agentov
**Datoteka**: `session05_agents_orchestrator.ipynb`  
**Trajanje**: 45–60 minut  
**Predpogoji**: Srečanja 01–02  
**Težavnost**: ⭐⭐⭐ Napredna

**Kaj se boste naučili**:
- Načrtovati specializirane agente za različne naloge
- Izvesti pomnilnik agentov in upravljanje konteksta
- Izdelati vzorce koordinatorja za sodelovanje agentov
- Upravljati komunikacijo in predajo med agenti
- Spremljati zmogljivost večagentnega sistema

**Ključni koncepti**: Arhitektura agentov, vzorci koordinatorja, upravljanje pomnilnika, orkestracija agentov

**Kaj boste izdelali**: Večagentni sistem s koordinatorjem in specialisti

---

### 📕 Srečanje 06: Usmerjevalnik modelov
**Datoteka**: `session06_models_router.ipynb`  
**Trajanje**: 30–45 minut  
**Predpogoji**: Srečanja 01, 03  
**Težavnost**: ⭐⭐⭐ Napredna

**Kaj se boste naučili**:
- Izvesti zaznavanje namere in ujemanje vzorcev
- Izdelati usmerjanje modelov na podlagi ključnih besed
- Samodejno usmerjati poizvedbe k ustreznim modelom
- Konfigurirati večmodelne registre
- Spremljati odločitve o usmerjanju in zmogljivost

**Ključni koncepti**: Zaznavanje namere, usmerjanje modelov, ujemanje vzorcev, inteligentna izbira

**Kaj boste izdelali**: Inteligentni sistem za usmerjanje modelov

---

### 📕 Srečanje 06: Večstopenjski cevovod
**Datoteka**: `session06_models_pipeline.ipynb`  
**Trajanje**: 30–45 minut  
**Predpogoji**: Srečanja 01, 06: Usmerjevalnik  
**Težavnost**: ⭐⭐⭐ Napredna

**Kaj se boste naučili**:
- Izdelati večstopenjske cevovode UI (načrtuj → izvedi → izboljšaj)
- Vključiti usmerjevalnik za inteligentno izbiro modelov
- Izvesti obravnavo napak in obnovitev cevovoda
- Spremljati zmogljivost in stopnje cevovoda
- Načrtovati razširljive arhitekture, v katerih so modeli orodja

**Ključni koncepti**: Arhitektura cevovoda, večstopenjska obdelava, obnova po napakah, vzorci razširljivosti

**Kaj boste izdelali**: Večstopenjski inteligentni cevovod z usmerjanjem

---

## 🚀 Začetek

### Predpogoji

**Sistemske zahteve**:
- **Operacijski sistem**: Windows 10/11, macOS 11+ ali Linux (Ubuntu 20.04+)
- **RAM**: najmanj 8 GB, priporočeno 16 GB ali več
- **Prostor za shranjevanje**: 10 GB ali več prostega prostora za modele
- **Strojna oprema**: CPE z AVX2; GPE (CUDA, Qualcomm NPU) neobvezno

**Programske zahteve**:
- **Python 3.11+** s pip
- **Jupyter Notebook** ali **VS Code** z razširitvijo Jupyter
- **Microsoft Foundry Local** nameščen in konfiguriran
- **Git** (za kloniranje repozitorija)

### Koraki namestitve

#### 1. Namestite Foundry Local

**Windows**:
```cmd
winget install Microsoft.FoundryLocal
```

**macOS**:
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Preverite namestitev**:
```bash
foundry --version
```

#### 2. Nastavite okolje Python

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

#### 3. Zaženite Foundry Local

```bash
# Load a model (auto-downloads if needed)
foundry run phi-4-mini

# Verify service is running
foundry server status
```

#### 4. Zaženite Jupyter

```bash
# Start Jupyter Notebook
jupyter notebook notebooks/

# Or use VS Code with Jupyter extension
code notebooks/
```

### Hitro preverjanje

To zaženite v celici Python, da preverite nastavitev:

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

**Pričakovani rezultat**: Pozdravni odgovor lokalnega modela.

---

## 📝 Najboljše prakse za delavnico

### Za inštruktorje

**Pred delavnico**:
- ✅ Navodila za namestitev pošljite en teden vnaprej
- ✅ Preizkusite vse zvezke na ciljni strojni opremi
- ✅ Pripravite vodič za odpravljanje pogostih težav
- ✅ Pripravite rezervne modele (phi-3.5-mini, če phi-4-mini ne deluje)
- ✅ Ustvarite skupni kanal za vprašanja

**Med delavnico**:
- ✅ Začnite s hitrim preverjanjem okolja (5 minut)
- ✅ Takoj delite vire za odpravljanje težav
- ✅ Spodbujajte eksperimentiranje in prilagajanje
- ✅ Premore izkoristite premišljeno (po vsakih dveh srečanjih)
- ✅ Zagotovite pomoč asistentov ena na ena

**Po delavnici**:
- ✅ Delite celotne delujoče zvezke in rešitve
- ✅ Posredujte povezave do dodatnih virov
- ✅ Ustvarite anketo za povratne informacije in izboljšave
- ✅ Organizirajte uradne ure za naknadna vprašanja

### Za udeležence

**Izkoristite učenje v največji meri**:
- ✅ Dokončajte nastavitev pred začetkom delavnice
- ✅ Sami zaženite vsako celico kode (ne le preberite)
- ✅ Eksperimentirajte s parametri in pozivi
- ✅ Zapisujte si spoznanja in pasti
- ✅ Vprašajte, ko se zatakne (verjetno se isto sprašujejo tudi drugi)

**Pogoste napake, ki se jim je treba izogniti**:
- ❌ Preskakovanje zaporedja izvajanja celic (izvajajte jih po vrsti)
- ❌ Nepazljivo branje sporočil o napakah
- ❌ Hitenje brez razumevanja
- ❌ Spregledovanje razlag v Markdownu
- ❌ Ne shranjujete spremenjenih zvezkov

**Nasveti za odpravljanje napak**:
1. **Storitev se ne izvaja**: Preverite `foundry server status`
2. **Napake pri uvozu**: Preverite, ali je aktivirano navidezno okolje
3. **Modela ni mogoče najti**: Zaženite `foundry model list` za prikaz naloženih modelov
4. **Počasno delovanje**: Preverite porabo RAM-a in zaprite druge aplikacije
5. **Nepričakovani rezultati**: Znova zaženite jedro in zaženite vse celice od začetka

---

## 🔗 Dodatni viri

### Gradiva za delavnico

- **[Glavni vodič za delavnico](../Readme.md)** – pregled, učni cilji, karierni izidi
- **[Primeri Python](../../../../Workshop/samples)** – ustrezni skripti Python za vsako srečanje
- **[Vodiči za srečanja](../../../../Workshop)** – podrobni vodiči v Markdownu (Session01-06)
- **[Skripti](../../../../Workshop/scripts)** – pripomočki za preverjanje in testiranje
- **[Odpravljanje težav](./TROUBLESHOOTING.md)** – pogoste težave in rešitve
- **[Hitri začetek](./quickstart.md)** – vodič za hiter začetek

### Dokumentacija

- **[Dokumentacija za Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)** – uradna Microsoftova dokumentacija
- **[OpenAI Python SDK](https://github.com/openai/openai-python)** – referenca za OpenAI SDK
- **[Sentence Transformers](https://www.sbert.net/)** – dokumentacija modelov za vdelave
- **[Ogrodje RAGAS](https://docs.ragas.io/)** – metrike za vrednotenje RAG

### Skupnost

- **[Razprave na GitHubu](https://github.com/microsoft/edgeai-for-beginners/discussions)** – zastavljajte vprašanja in delite projekte
- **[Discord Azure AI Foundry](https://discord.com/invite/ByRwuEEgH4)** – podpora skupnosti v realnem času
- **[Stack Overflow](https://stackoverflow.com/questions/tagged/foundry-local)** – tehnična vprašanja in odgovori

---

## 🎯 Priporočene učne poti

### Začetna pot (Začnite tukaj)

1. **Srečanje 01** – Osnove klepetalnega sistema
2. **Srečanje 02** – Cevovod RAG
3. **Srečanje 03** – Primerjalno preizkušanje modelov

**Čas**: ~2 uri | **Poudarek**: Temeljni vzorci

---

### Srednje zahtevna pot

1. Dokončajte začetno pot
2. **Srečanje 02** – Vrednotenje RAG
3. **Srečanje 04** – Primerjava modelov

**Čas**: ~4 ure | **Poudarek**: Kakovost in optimizacija

---

### Napredna pot (Celotna delavnica)

1. Dokončajte srednje zahtevno pot
2. **Srečanje 05** – Orkestrator več agentov
3. **Srečanje 06** – Usmerjevalnik modelov
4. **Srečanje 06** – Večstopenjski cevovod

**Čas**: ~6 ur | **Poudarek**: Vzorci za produkcijo

---

### Pot za prilagojeni projekt

1. Dokončajte začetno pot (Srečanja 01–03)
2. Izberite ENO napredno srečanje glede na svoj cilj:
   - **Izdelava aplikacije RAG?** → Srečanje 02: vrednotenje
   - **Optimizacija zmogljivosti?** → Srečanje 04: primerjava
   - **Kompleksni poteki dela?** → Srečanje 05: orkestrator
   - **Razširljiva arhitektura?** → Srečanje 06: usmerjevalnik + cevovod

**Čas**: ~3 ure | **Poudarek**: Spretnosti za konkretni projekt

---

## 📊 Merila uspešnosti

Spremljajte napredek s temi mejniki:

- [ ] **Nastavitev je dokončana** – Foundry Local deluje, vse odvisnosti so nameščene
- [ ] **Prvi klepet** – srečanje 01 je zaključeno, pretočni klepet deluje
- [ ] **RAG je vzpostavljen** – srečanje 02 je zaključeno, sistem za vprašanja in odgovore o dokumentih deluje
- [ ] **Modeli so primerjalno preizkušeni** – srečanje 03 je zaključeno, podatki o zmogljivosti so zbrani
- [ ] **Kompenzacije so analizirane** – srečanje 04 je zaključeno, merila za izbiro modela so dokumentirana
- [ ] **Agenti so orkestrirani** – srečanje 05 je zaključeno, sistem več agentov deluje
- [ ] **Usmerjanje je implementirano** – srečanje 06 je zaključeno, inteligentna izbira modela deluje
- [ ] **Prilagojeni projekt** – vzorce z delavnice ste uporabili za svoj primer uporabe

---

## 🤝 Prispevanje

Ste našli težavo ali imate predlog? Veseli bomo vaših prispevkov!

- **Prijava težav**: [GitHub Issues](https://github.com/microsoft/edgeai-for-beginners/issues)
- **Predlaganje izboljšav**: [GitHub Discussions](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **Pošiljanje zahtevkov za združitev**: Upoštevajte [Smernice za prispevanje](../../AGENTS.md)

---

## 📄 Licenca

Ta delavnica je del repozitorija [EdgeAI for Beginners](https://github.com/microsoft/edgeai-for-beginners) in je licencirana pod licenco [MIT](../../../../LICENSE).

---

**Ste pripravljeni izdelovati produkcijsko pripravljene aplikacije Edge AI?**  
**Začnite s [Srečanje 01: Osnove klepetalnega sistema](./session01_chat_bootstrap.ipynb) →**

---

*Zadnja posodobitev: 8. oktober 2025 | Različica delavnice: 2.0*

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->