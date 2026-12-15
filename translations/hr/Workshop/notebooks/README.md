# Radionice s bilježnicama

> **Interaktivne Jupyter bilježnice za praktično učenje Edge AI-ja**
>
> Postupni vodiči za samostalno učenje koji vas vode od osnovnih dovršetaka razgovora do naprednih sustava s više agenata pomoću alata Microsoft Foundry Local i malih jezičnih modela.

---

## 📖 Uvod

Dobro došli u zbirku **bilježnica za radionice EdgeAI for Beginners** . Ove interaktivne Jupyter bilježnice pružaju praktično iskustvo učenja u kojem ćete pisati, izvršavati i eksperimentirati s kodom za Edge AI u stvarnom vremenu.

### Zašto Jupyter bilježnice?

Za razliku od tradicionalnih vodiča, ove bilježnice nude:

- **Interaktivno učenje**: Pokrenite ćelije koda i odmah vidite rezultate
- **Eksperimentiranje**: Mijenjajte parametre i promatrajte promjene u stvarnom vremenu
- **Dokumentacija**: Objašnjenja u tekstu i ćelije Markdown vode vas kroz koncepte
- **Ponovljivost**: Cjeloviti primjeri koji rade i koje možete proučiti i ponovno upotrijebiti
- **Vizualizacija**: Pregledajte metrike performansi, ugradnje i rezultate izravno u bilježnici

### Po čemu su ove bilježnice posebne?

Svaka je bilježnica izrađena prema **najboljim praksama spremnima za produkciju**:

✅ **Sveobuhvatno rukovanje pogreškama** - Elegantno degradiranje funkcionalnosti i informativne poruke o pogreškama  
✅ **Savjeti za tipove i dokumentacija** - Jasni potpisi funkcija i docstringovi  
✅ **Praćenje performansi** - Praćenje upotrebe tokena i mjerenje latencije  
✅ **Modularni dizajn** - Obrasci za ponovnu uporabu koje možete prilagoditi svojim projektima  
✅ **Postupno povećavanje složenosti** - Sustavno se nadovezuje na prethodne sesije

---

## 🎯 Ciljevi učenja

### Ključne vještine koje ćete razviti

Radeći s ovim bilježnicama, ovladat ćete sljedećim:

1. **Upravljanje lokalnim AI servisima**
   - Konfiguriranje i upravljanje servisima Microsoft Foundry Local
   - Odabir i učitavanje odgovarajućih modela za vaš hardver
   - Praćenje upotrebe resursa i optimiziranje performansi
   - Upravljanje otkrivanjem servisa i provjerom ispravnosti

2. **Razvoj AI aplikacija**
   - Lokalna implementacija dovršetaka razgovora kompatibilnih s OpenAI API-jem
   - Izrada sučelja za strujanje radi boljeg korisničkog iskustva
   - Oblikovanje učinkovitih upita za male jezične modele
   - Integriranje lokalnih modela u aplikacije

3. **Generiranje potpomognuto dohvatom (RAG)**
   - Izrada semantičkog pretraživanja s vektorskim ugradnjama
   - Utemeljenje odgovora LLM-a na dokumentima specifičnima za određenu domenu
   - Procjena kvalitete RAG-a pomoću metrika RAGAS
   - Širenje od prototipa do produkcije

4. **Optimizacija performansi**
   - Sustavno uspoređivanje više modela
   - Mjerenje latencije, propusnosti i vremena do prvog tokena
   - Usporedba malih jezičnih modela i velikih jezičnih modela
   - Odabir optimalnih modela na temelju performansi/i kompromisa u kvaliteti

5. **Orkestracija više agenata**
   - Oblikovanje specijaliziranih agenata za različite zadatke
   - Implementacija memorije agenata i upravljanja kontekstom
   - Koordinacija više agenata u složenim tijekovima rada
   - Izrada obrazaca koordinatora za suradnju agenata

6. **Inteligentno usmjeravanje modela**
   - Implementacija prepoznavanja namjere i podudaranja uzoraka
   - Automatsko usmjeravanje upita odgovarajućim modelima
   - Izrada višestupanjskih cjevovoda (plan → izvrši → doradi)
   - Oblikovanje skalabilnih arhitektura koje modele koriste kao alate

---

## 🎓 Ishodi učenja

### Što ćete izraditi

| Bilježnica | Ishod | Prikazane vještine | Težina |
|----------|-------------|---------------------|------------|
| **Sesija 01** | Aplikacija za razgovor sa strujanjem | Postavljanje servisa, osnovni dovršeci, korisničko iskustvo strujanja | ⭐ Početna razina |
| **Sesija 02 (RAG)** | RAG cjevovod s evaluacijom | Ugradnje, semantičko pretraživanje, metrike kvalitete | ⭐⭐ Srednja razina |
| **Sesija 02 (Evaluacija)** | Evaluator kvalitete RAG-a | Metrike RAGAS, sustavna evaluacija | ⭐⭐ Srednja razina |
| **Sesija 03** | Usporedno testiranje više modela | Mjerenje performansi, usporedba modela | ⭐⭐ Srednja razina |
| **Sesija 04** | Usporedba SLM-a i LLM-a | Analiza kompromisa, strategije optimizacije | ⭐⭐⭐ Napredna razina |
| **Sesija 05** | Orkestrator s više agenata | Dizajn agenata, memorija, koordinacija | ⭐⭐⭐ Napredna razina |
| **Sesija 06 (Usmjerivač)** | Inteligentni sustav usmjeravanja | Prepoznavanje namjere, odabir modela | ⭐⭐⭐ Napredna razina |
| **Sesija 06 (Cjevovod)** | Višestupanjski cjevovod | Plan/izvrši/doradi tijekove rada | ⭐⭐⭐ Napredna razina |

### Napredovanje u ovladavanju vještinama

```
Session 01 ────► Session 02 ────► Session 03 ────► Session 04 ────► Session 05-06
   Basic            RAG             Benchmarking      Comparison      Multi-Agent
   Chat             Systems         & Performance     & Optimization  Orchestration
   
Foundation    │   Intermediate   │   Advanced       │   Expert
──────────────┴──────────────────┴──────────────────┴──────────────►
```

---

## 📅 Raspored radionice

### 🚀 Poludnevna radionica (3,5 sata)

**Idealno za: timske edukacije, hackathone, konferencijske radionice**

| Vrijeme | Trajanje | Sesija | Teme | Aktivnosti |
|------|----------|---------|--------|------------|
| **0:00** | 30 min | Postavljanje i uvod | Postavljanje okruženja, instalacija alata Foundry Local | Instalirajte ovisnosti, provjerite postavljanje |
| **0:30** | 30 min | Sesija 01 | Osnovni dovršeci razgovora, strujanje | Pokrenite bilježnicu, izmijenite upite |
| **1:00** | 45 min | Sesija 02 | RAG cjevovod, ugradnje, evaluacija | Izradite RAG sustav, testirajte upite |
| **1:45** | 15 min | Pauza | ☕ Kava i pitanja | — |
| **2:00** | 30 min | Sesija 03 | Usporedno testiranje više modela | Usporedite 3 ili više modela |
| **2:30** | 30 min | Sesija 04 | Kompromisi između SLM-a i LLM-a | Analizirajte performanse/i kvalitetu |
| **3:00** | 30 min | Sesije 05–06 | Sustavi s više agenata i usmjeravanje | Istražite napredne obrasce |

**Ishod**: Polaznici će završiti radionicu sa 6 funkcionalnih Edge AI aplikacija i obrascima koda spremnima za produkciju.

---

### 🎓 Cjelodnevna radionica (6 sati)

**Idealno za: detaljnu edukaciju, intenzivne tečajeve, sveučilišne kolegije**

| Vrijeme | Trajanje | Sesija | Teme | Aktivnosti |
|------|----------|---------|--------|------------|
| **0:00** | 45 min | Postavljanje i teorija | Postavljanje okruženja, osnove Edge AI-ja | Instalirajte, provjerite, raspravite o slučajevima uporabe |
| **0:45** | 45 min | Sesija 01 | Detaljno o dovršecima razgovora | Implementirajte osnovni razgovor i razgovor sa strujanjem |
| **1:30** | 30 min | Pauza | ☕ Kava i druženje | — |
| **2:00** | 60 min | Sesija 02 (Oboje) | RAG cjevovod i evaluacija RAGAS-om | Izradite cjelovit RAG sustav |
| **3:00** | 30 min | Praktična vježba 1 | Prilagođeni RAG za vašu domenu | Primijenite ga na vlastite dokumente |
| **3:30** | 30 min | Ručak | 🍽️ | — |
| **4:00** | 45 min | Sesija 03 | Metodologija usporednog testiranja | Sustavna usporedba modela |
| **4:45** | 45 min | Sesija 04 | Strategije optimizacije | Analiza SLM-a i LLM-a |
| **5:30** | 60 min | Sesije 05–06 | Napredna orkestracija | Sustavi s više agenata, usmjeravanje |
| **6:30** | 30 min | Praktična vježba 2 | Izradite prilagođeni sustav agenata | Osmislite vlastiti orkestrator |

**Ishod**: Temeljito razumijevanje obrazaca Edge AI-ja i 2 prilagođena projekta.

---

### 📚 Učenje vlastitim tempom (2 tjedna)

**Idealno za: pojedinačne polaznike, online tečajeve, samostalno učenje**

#### 1. tjedan: Temelji (6 sati)

| Dan | Fokus | Trajanje | Bilježnice | Zadaća |
|-----|-------|----------|-----------|----------|
| **Pon** | Postavljanje i osnove | 1,5 h | Sesija 01 | Izmijenite upite, testirajte strujanje |
| **Sri** | Osnove RAG-a | 2 h | Sesija 02 (oboje) | Dodajte vlastite dokumente |
| **Pet** | Usporedno testiranje | 1,5 h | Sesija 03 | Usporedite dodatne modele |
| **Sub** | Ponavljanje i vježba | 1 h | Cijeli 1. tjedan | Dovršite vježbe, otklonite pogreške |

#### 2. tjedan: Napredne teme (5 sati)

| Dan | Fokus | Trajanje | Bilježnice | Zadaća |
|-----|-------|----------|-----------|----------|
| **Pon** | Optimizacija | 1,5 h | Sesija 04 | Dokumentirajte kompromise |
| **Sri** | Sustavi s više agenata | 2 h | Sesija 05 | Osmislite prilagođene agente |
| **Pet** | Inteligentno usmjeravanje | 1,5 h | Sesija 06 (oboje) | Izradite logiku usmjeravanja |
| **Sub** | Završni projekt | 2 h | Integracija | Kombinirajte više obrazaca |

**Ishod**: Ovladavanje obrascima Edge AI-ja i projekt za portfelj.

---

## 📔 Opisi bilježnica

### 📘 Sesija 01: Pokretanje razgovora
**Datoteka**: `session01_chat_bootstrap.ipynb`  
**Trajanje**: 20–30 minuta  
**Preduvjeti**: Nema  
**Težina**: ⭐ Početna razina

**Što ćete naučiti**:
- Instalirati i konfigurirati Python SDK za Foundry Local
- Koristiti `FoundryLocalManager` za automatsko otkrivanje servisa
- Implementirati osnovne dovršetke razgovora pomoću API-ja kompatibilnog s OpenAI-jem
- Izraditi odgovore sa strujanjem radi boljeg korisničkog iskustva
- Elegantno obraditi pogreške i nedostupnost servisa

**Ključni koncepti**: Upravljanje servisima, dovršeci razgovora, strujanje, obrada pogrešaka

**Što ćete izraditi**: Interaktivna aplikacija za razgovor s podrškom za strujanje

---

### 📗 Sesija 02: RAG cjevovod
**Datoteka**: `session02_rag_pipeline.ipynb`  
**Trajanje**: 30–45 minuta  
**Preduvjeti**: Sesija 01  
**Težina**: ⭐⭐ Srednja razina

**Što ćete naučiti**:
- Implementirati generiranje potpomognuto dohvatom (RAG) obrazac
- Izraditi vektorske ugradnje pomoću sentence-transformers
- Izraditi semantičko pretraživanje s kosinusnom sličnošću
- Utemeljiti odgovore LLM-a na dokumentima iz određene domene
- Obraditi izborne ovisnosti pomoću zaštitnih provjera pri uvozu

**Ključni koncepti**: Arhitektura RAG-a, ugradnje, semantičko pretraživanje, vektorska sličnost

**Što ćete izraditi**: Sustav za odgovaranje na pitanja utemeljen na dokumentima

---

### 📗 Sesija 02: Evaluacija RAG-a pomoću RAGAS-a
**Datoteka**: `session02_rag_eval_ragas.ipynb`  
**Trajanje**: 30–45 minuta  
**Preduvjeti**: Sesija 02: RAG cjevovod  
**Težina**: ⭐⭐ Srednja razina

**Što ćete naučiti**:
- Procijeniti kvalitetu RAG-a pomoću industrijskih standardnih metrika
- Mjeriti relevantnost konteksta, relevantnost odgovora i vjernost
- Koristiti okvir RAGAS za sustavnu evaluaciju
- Prepoznati i otkloniti probleme s kvalitetom RAG-a
- Izraditi skupove podataka za evaluaciju prilagođene vašoj domeni

**Ključni koncepti**: Evaluacija RAG-a, metrike RAGAS, mjerenje kvalitete, sustavno testiranje

**Što ćete izraditi**: Okvir za evaluaciju kvalitete RAG-a

---

### 📙 Sesija 03: Usporedno testiranje OSS modela
**Datoteka**: `session03_benchmark_oss_models.ipynb`  
**Trajanje**: 30–45 minuta  
**Preduvjeti**: Sesija 01  
**Težina**: ⭐⭐ Srednja razina

**Što ćete naučiti**:
- Sustavno uspoređivati više modela
- Mjeriti latenciju, propusnost i vrijeme do prvog tokena
- Implementirati elegantno degradiranje funkcionalnosti u slučaju pogrešaka modela
- Uspoređivati performanse različitih obitelji modela
- Vizualizirati i analizirati rezultate usporednog testiranja

**Ključni koncepti**: Usporedno testiranje performansi, mjerenje latencije, usporedba modela, statistička analiza

**Što ćete izraditi**: Skup alata za usporedno testiranje više modela

---

### 📙 Sesija 04: Usporedba modela (SLM i LLM)
**Datoteka**: `session04_model_compare.ipynb`  
**Trajanje**: 30–45 minuta  
**Preduvjeti**: Sesije 01, 03  
**Težina**: ⭐⭐⭐ Napredna razina

**Što ćete naučiti**:
- Uspoređivati male jezične modele i velike jezične modele
- Analizirati kompromise između performansi i kvalitete
- Mjeriti metrike prikladnosti za rubne uređaje
- Odabrati optimalne modele s obzirom na ograničenja implementacije
- Dokumentirati kriterije za odabir modela

**Ključni koncepti**: Odabir modela, analiza kompromisa, strategije optimizacije, planiranje implementacije

**Što ćete izraditi**: Okvir za usporedbu SLM-a i LLM-a

---

### 📕 Sesija 05: Orkestrator s više agenata
**Datoteka**: `session05_agents_orchestrator.ipynb`  
**Trajanje**: 45–60 minuta  
**Preduvjeti**: Sesije 01–02  
**Težina**: ⭐⭐⭐ Napredna razina

**Što ćete naučiti**:
- Oblikovati specijalizirane agente za različite zadatke
- Implementirati memoriju agenata i upravljanje kontekstom
- Izraditi obrasce koordinatora za suradnju agenata
- Upravljati komunikacijom i prijenosom kontrole između agenata
- Pratiti performanse sustava s više agenata

**Ključni koncepti**: Arhitektura agenata, obrasci koordinatora, upravljanje memorijom, orkestracija agenata

**Što ćete izraditi**: Sustav s više agenata, koordinatorom i specijaliziranim agentima

---

### 📕 Sesija 06: Usmjerivač modela
**Datoteka**: `session06_models_router.ipynb`  
**Trajanje**: 30–45 minuta  
**Preduvjeti**: Sesije 01, 03  
**Težina**: ⭐⭐⭐ Napredna razina

**Što ćete naučiti**:
- Implementirati prepoznavanje namjere i podudaranje uzoraka
- Izraditi usmjeravanje modela na temelju ključnih riječi
- Automatski usmjeravati upite odgovarajućim modelima
- Konfigurirati registre s više modela
- Pratiti odluke o usmjeravanju i performanse

**Ključni koncepti**: Prepoznavanje namjere, usmjeravanje modela, podudaranje uzoraka, inteligentan odabir

**Što ćete izraditi**: Inteligentni sustav usmjeravanja modela

---

### 📕 Sesija 06: Višestupanjski cjevovod
**Datoteka**: `session06_models_pipeline.ipynb`  
**Trajanje**: 30–45 minuta  
**Preduvjeti**: Sesije 01, 06: Usmjerivač  
**Težina**: ⭐⭐⭐ Napredna razina

**Što ćete naučiti**:
- Izraditi višestupanjske AI cjevovode (plan → izvrši → doradi)
- Integrirati usmjerivač za inteligentan odabir modela
- Implementirati obradu pogrešaka i oporavak cjevovoda
- Pratiti performanse i faze cjevovoda
- Oblikovati skalabilne arhitekture koje modele koriste kao alate

**Ključni koncepti**: Arhitektura cjevovoda, višestupanjska obrada, oporavak od pogrešaka, obrasci skalabilnosti

**Što ćete izraditi**: Višestupanjski inteligentni cjevovod s usmjeravanjem

---

## 🚀 Početak rada

### Preduvjeti

**Zahtjevi sustava**:
- **Operacijski sustav**: Windows 10/11, macOS 11+ ili Linux (Ubuntu 20.04+)
- **RAM**: najmanje 8 GB, preporučuje se 16 GB ili više
- **Prostor za pohranu**: više od 10 GB slobodnog prostora za modele
- **Hardver**: CPU s AVX2; GPU (CUDA, Qualcomm NPU) nije obavezno

**Softverski zahtjevi**:
- **Python 3.11+** s pipom
- **Jupyter Notebook** ili **VS Code** s proširenjem Jupyter
- **Microsoft Foundry Local** instaliran i konfiguriran
- **Git** (za kloniranje repozitorija)

### Koraci instalacije

#### 1. Instalirajte Foundry Local

**Windows**:
```cmd
winget install Microsoft.FoundryLocal
```

**macOS**:
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Provjera instalacije**:
```bash
foundry --version
```

#### 2. Postavite Python okruženje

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

#### 3. Pokrenite Foundry Local

```bash
# Load a model (auto-downloads if needed)
foundry run phi-4-mini

# Verify service is running
foundry server status
```

#### 4. Pokrenite Jupyter

```bash
# Start Jupyter Notebook
jupyter notebook notebooks/

# Or use VS Code with Jupyter extension
code notebooks/
```

### Brza provjera

Pokrenite ovo u Python ćeliji kako biste provjerili postavljanje:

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

**Očekivani izlaz**: Pozdravni odgovor lokalnog modela.

---

## 📝 Najbolje prakse za radionicu

### Za predavače

**Prije radionice**:
- ✅ Pošaljite upute za instalaciju tjedan dana unaprijed
- ✅ Testirajte sve bilježnice na ciljnom hardveru
- ✅ Pripremite vodič za rješavanje uobičajenih problema
- ✅ Pripremite rezervne modele (phi-3.5-mini ako phi-4-mini ne radi)
- ✅ Postavite zajednički kanal za pitanja

**Tijekom radionice**:
- ✅ Započnite brzom provjerom okruženja (5 minuta)
- ✅ Odmah podijelite resurse za rješavanje problema
- ✅ Potaknite eksperimentiranje i izmjene
- ✅ Strateški rasporedite stanke (nakon svake 2 sesije)
- ✅ Osigurajte dostupnost asistenata za individualnu pomoć

**Nakon radionice**:
- ✅ Podijelite potpuno funkcionalne bilježnice i rješenja
- ✅ Navedite poveznice na dodatne resurse
- ✅ Izradite anketu za povratne informacije i poboljšanja
- ✅ Ponudite termine za konzultacije za naknadna pitanja

### Za polaznike

**Maksimalno iskoristite učenje**:
- ✅ Dovršite postavljanje prije početka radionice
- ✅ Sami pokrenite svaku ćeliju koda (nemojte ih samo čitati)
- ✅ Eksperimentirajte s parametrima i upitima
- ✅ Zabilježite uvide i važne napomene
- ✅ Postavljajte pitanja kad zapnete (vjerojatno i drugi imaju isto pitanje)

**Uobičajene zamke koje treba izbjeći**:
- ❌ Preskakanje redoslijeda izvršavanja ćelija (pokrećite ih redom)
- ❌ Nepažljivo čitanje poruka o pogreškama
- ❌ Žurba bez razumijevanja
- ❌ Zanemarivanje objašnjenja u Markdownu
- ❌ Nepohranjivanje izmijenjenih bilježnica

**Savjeti za otklanjanje pogrešaka**:
1. **Usluga nije pokrenuta**: Provjerite `foundry server status`
2. **Pogreške pri uvozu**: Provjerite je li virtualno okruženje aktivirano
3. **Model nije pronađen**: Pokrenite `foundry model list` kako biste izlistali učitane modele
4. **Spor rad**: Provjerite upotrebu RAM-a i zatvorite druge aplikacije
5. **Neočekivani rezultati**: Ponovno pokrenite kernel i pokrenite sve ćelije od početka

---

## 🔗 Dodatni resursi

### Materijali radionice

- **[Glavni vodič radionice](../Readme.md)** - Pregled, ciljevi učenja, ishodi za karijeru
- **[Primjeri za Python](../../../../Workshop/samples)** - Odgovarajuće Python skripte za svaku sesiju
- **[Vodiči za sesije](../../../../Workshop)** - Detaljni vodiči u Markdownu (Session01-06)
- **[Skripte](../../../../Workshop/scripts)** - Pomoćni alati za provjeru i testiranje
- **[Rješavanje problema](./TROUBLESHOOTING.md)** - Uobičajeni problemi i rješenja
- **[Brzi početak](./quickstart.md)** - Vodič za brzo započinjanje

### Dokumentacija

- **[Dokumentacija za Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)** - Službena Microsoftova dokumentacija
- **[OpenAI Python SDK](https://github.com/openai/openai-python)** - Referentna dokumentacija za OpenAI SDK
- **[Sentence Transformers](https://www.sbert.net/)** - Dokumentacija za modele za ugradnju
- **[RAGAS Framework](https://docs.ragas.io/)** - Mjerne vrijednosti za evaluaciju RAG-a

### Zajednica

- **[Rasprave na GitHubu](https://github.com/microsoft/edgeai-for-beginners/discussions)** - Postavljajte pitanja i dijelite projekte
- **[Discord poslužitelj Azure AI Foundry](https://discord.com/invite/ByRwuEEgH4)** - Podrška zajednice u stvarnom vremenu
- **[Stack Overflow](https://stackoverflow.com/questions/tagged/foundry-local)** - Tehnička pitanja i odgovori

---

## 🎯 Preporučeni planovi učenja

### Početni plan (Započnite ovdje)

1. **Sesija 01** - Početno postavljanje čavrljanja
2. **Sesija 02** - RAG cjevovod
3. **Sesija 03** - Usporedba modela

**Trajanje**: ~2 sata | **Fokus**: Temeljni obrasci

---

### Srednji plan

1. Dovršite početni plan
2. **Sesija 02** - Evaluacija RAG-a
3. **Sesija 04** - Usporedba modela

**Trajanje**: ~4 sata | **Fokus**: Kvaliteta i optimizacija

---

### Napredni plan (Cijela radionica)

1. Dovršite srednji plan
2. **Sesija 05** - Orkestrator više agenata
3. **Sesija 06** - Usmjerivač modela
4. **Sesija 06** - Višekoračni cjevovod

**Trajanje**: ~6 sati | **Fokus**: Obrasci za produkciju

---

### Plan za prilagođeni projekt

1. Dovršite početni plan (Sesije 01–03)
2. Odaberite JEDNU naprednu sesiju prema svom cilju:
   - **Izrada RAG aplikacije?** → Sesija 02 Evaluacija
   - **Optimizacija performansi?** → Sesija 04 Usporedba
   - **Složeni tijekovi rada?** → Sesija 05 Orkestrator
   - **Skalabilna arhitektura?** → Sesija 06 Usmjerivač + cjevovod

**Trajanje**: ~3 sata | **Fokus**: Vještine specifične za projekt

---

## 📊 Mjerila uspjeha

Pratite svoj napredak pomoću ovih ključnih prekretnica:

- [ ] **Postavljanje dovršeno** - Foundry Local je pokrenut, sve ovisnosti su instalirane
- [ ] **Prvo čavrljanje** - Sesija 01 dovršena, čavrljanje u strujanju radi
- [ ] **RAG izrađen** - Sesija 02 dovršena, sustav za pitanja i odgovore o dokumentima radi
- [ ] **Modeli uspoređeni** - Sesija 03 dovršena, prikupljeni su podaci o performansama
- [ ] **Analizirani kompromisi** - Sesija 04 dovršena, dokumentirani su kriteriji za odabir modela
- [ ] **Agenti orkestrirani** - Sesija 05 dovršena, sustav s više agenata radi
- [ ] **Usmjeravanje implementirano** - Sesija 06 dovršena, inteligentan odabir modela radi
- [ ] **Prilagođeni projekt** - Primijenjeni obrasci s radionice na vlastiti slučaj upotrebe

---

## 🤝 Doprinosi

Pronašli ste problem ili imate prijedlog? Dobrodošli su vaši doprinosi!

- **Prijavite probleme**: [GitHub Issues](https://github.com/microsoft/edgeai-for-beginners/issues)
- **Predložite poboljšanja**: [GitHub Discussions](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **Pošaljite zahtjeve za povlačenje**: Slijedite [Smjernice za doprinošenje](../../AGENTS.md)

---

## 📄 Licenca

Ova je radionica dio repozitorija [EdgeAI for Beginners](https://github.com/microsoft/edgeai-for-beginners) i izdana je pod licencom [MIT License](../../../../LICENSE).

---

**Spremni ste izrađivati produkcijske aplikacije Edge AI?**  
**Započnite sa sesijom [Sesija 01: Početno postavljanje čavrljanja](./session01_chat_bootstrap.ipynb) →**

---

*Posljednje ažuriranje: 8. listopada 2025. | Verzija radionice: 2.0*

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->