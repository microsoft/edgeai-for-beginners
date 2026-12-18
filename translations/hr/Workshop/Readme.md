# EdgeAI za početnike – radionica

> **Praktični put učenja za izradu produkcijski spremnih Edge AI aplikacija**
>
> Ovladavanje lokalnom implementacijom AI-ja uz Microsoft Foundry Local, od prvog dovršetka razgovora do orkestracije više agenata u 6 postupnih sesija.

---

## 🎯 Uvod

Dobro došli na **radionicu EdgeAI za početnike** – praktični vodič s praktičnim vježbama za izradu inteligentnih aplikacija koje u potpunosti rade na lokalnom hardveru. Ova radionica pretvara teorijske koncepte Edge AI-ja u vještine iz stvarnog svijeta kroz postupno sve zahtjevnije vježbe uz Microsoft Foundry Local i male jezične modele (SLM-ovima).

### Zašto ova radionica?

**Revolucija Edge AI-ja je ovdje**

Organizacije diljem svijeta prelaze s AI-ja ovisnog o oblaku na rubno računalstvo iz tri ključna razloga:

1. **Privatnost i usklađenost** – Lokalno obrađujte osjetljive podatke bez prijenosa u oblak (HIPAA, GDPR, financijski propisi)
2. **Performanse** – Uklonite mrežnu latenciju (50–500 ms lokalno naspram 500–2000 ms za povratno putovanje do oblaka)
3. **Kontrola troškova** – Uklonite troškove API-ja po tokenu i skalirajte bez troškova oblaka

**No Edge AI je drukčiji**

Za lokalno pokretanje AI-ja potrebne su nove vještine:
- Odabir i optimizacija modela uz ograničene resurse
- Upravljanje lokalnim uslugama i hardverskim ubrzanjem
- Oblikovanje upita za manje modele
- Obrasci produkcijske implementacije za rubne uređaje

**Ova radionica pruža te vještine**

Tijekom šest usmjerenih sesija napredovat ćete od osnovnog primjera lokalnog razgovora do usporedbe modela, dohvaćanja i obrazaca rada s više agenata. Odaberite neobavezne vježbe prema svojoj konfiguraciji i raspoloživom vremenu.

---

## 📚 Ciljevi učenja

Po završetku ove radionice moći ćete:

### Ključne kompetencije
1. **Implementirati lokalne AI usluge i upravljati njima**
   - Instalirati i konfigurirati Microsoft Foundry Local
   - Odabrati odgovarajuće modele za implementaciju na rubnim uređajima
   - Upravljati životnim ciklusom modela (preuzimanje, učitavanje, predmemoriranje)
   - Pratiti upotrebu resursa i optimizirati performanse

2. **Izrađivati aplikacije pogonjene umjetnom inteligencijom**
   - Lokalno implementirati dovršetke razgovora kompatibilne s OpenAI-jem
   - Oblikovati učinkovite upite za male jezične modele
   - Obrađivati tokovne odgovore radi boljeg korisničkog iskustva
   - Integrirati lokalne modele u postojeće aplikacije

3. **Izraditi RAG (generiranje potpomognuto dohvaćanjem) sustave**
   - Izraditi semantičko pretraživanje pomoću ugrađivanja
   - Utemeljiti odgovore LLM-a na znanju specifičnom za domenu
   - Procijeniti kvalitetu RAG-a pomoću standardnih industrijskih metrika
   - Proširiti prototip do produkcijske primjene

4. **Optimizirati performanse modela**
   - Usporediti više modela za svoj slučaj upotrebe
   - Izmjeriti latenciju, propusnost i vrijeme do prvog tokena
   - Odabrati optimalne modele na temelju brzine/kompromisi u kvaliteti
   - Usporediti kompromise SLM-ova i LLM-ova u stvarnim scenarijima

5. **Orkestrirati sustave s više agenata**
   - Oblikovati specijalizirane agente za različite zadatke
   - Implementirati memoriju agenata i upravljanje kontekstom
   - Koordinirati agente u složenim tijekovima rada
   - Inteligentno usmjeravati zahtjeve kroz više modela

6. **Implementirati produkcijski spremna rješenja**
   - Implementirati obradu pogrešaka i logiku ponovnih pokušaja
   - Pratiti upotrebu tokena i resurse sustava
   - Izgraditi skalabilne arhitekture prema obrascu modeli-kao-alati
   - Planirati putove migracije s rubnih uređaja na hibridnu infrastrukturu (rubni uređaji + oblak)

---

## 🎓 Ishodi učenja

### Što ćete izraditi

Do kraja ove radionice izradit ćete:

| Sesija | Rezultat | Prikazane vještine |
|---------|-------------|---------------------|
| **1** | Aplikacija za razgovor s tokovnim odgovorima | Postavljanje usluge, osnovni dovršeci, korisničko iskustvo s tokovnim odgovorima |
| **2** | RAG sustav s evaluacijom | Ugrađivanja, semantičko pretraživanje, metrike kvalitete |
| **3** | Skup alata za usporedbu više modela | Mjerenje performansi, usporedba modela |
| **4** | Usporedba SLM-a i LLM-a | Analiza kompromisa, strategije optimizacije |
| **5** | Orkestrator više agenata | Oblikovanje agenata, upravljanje memorijom, koordinacija |
| **6** | Inteligentni sustav usmjeravanja | Otkrivanje namjere, odabir modela, skalabilnost |

### Matrica kompetencija

| Razina vještine | Sesije 1–2 | Sesije 3–4 | Sesije 5–6 |
|-------------|-------------|-------------|-------------|
| **Početnik** | ✅ Postavljanje i osnove | ⚠️ Zahtjevno | ❌ Prezahtjevno |
| **Srednja razina** | ✅ Brzo ponavljanje | ✅ Ključno učenje | ⚠️ Dodatni izazovi |
| **Napredna razina** | ✅ Prođite bez poteškoća | ✅ Usavršavanje | ✅ Produkcijski obrasci |

### Vještine spremne za karijeru

**Nakon ove radionice bit ćete spremni za:**

✅ **Izradu aplikacija s privatnošću na prvom mjestu**
- Zdravstvene aplikacije koje obrađuju PHI/PII lokalno
- Financijske usluge sa zahtjevima usklađenosti
- Državne sustave kojima je potreban suverenitet podataka

✅ **Optimizaciju za rubna okruženja**
- IoT uređaje s ograničenim resursima
- Mobilne aplikacije koje prvenstveno rade izvan mreže
- Sustave u stvarnom vremenu s niskom latencijom

✅ **Oblikovanje inteligentnih arhitektura**
- Sustave s više agenata za složene tijekove rada
- Hibridne implementacije na rubnim uređajima i u oblaku
- AI infrastrukturu optimiziranu za troškove

✅ **Vođenje inicijativa za Edge AI**
- Procjenu izvedivosti Edge AI-ja za projekte
- Odabir odgovarajućih modela i okvira
- Oblikovanje skalabilnih lokalnih AI rješenja

---

## 🗺️ Struktura radionice

### Pregled sesija (6 sesija × 30 minuta = 3 sata)

| Sesija | Tema | Fokus | Trajanje |
|---------|-------|-------|----------|
| **1** | Početak rada s Foundry Localom | Instalacija, provjera valjanosti, prvi dovršeci | 30 min |
| **2** | Izrada AI rješenja uz RAG | Oblikovanje upita, ugrađivanja, evaluacija | 30 min |
| **3** | Modeli otvorenog koda | Otkrivanje, usporedba i odabir modela | 30 min |
| **4** | Najsuvremeniji modeli | SLM i LLM, optimizacija, okviri | 30 min |
| **5** | Agenti pogonjeni umjetnom inteligencijom | Oblikovanje agenata, orkestracija, memorija | 30 min |
| **6** | Modeli kao alati | Usmjeravanje, povezivanje, strategije skaliranja | 30 min |

---

## 🚀 Brzi početak

### Preduvjeti

**Zahtjevi sustava:**
- **OS**: Windows 10/11, macOS 11+ ili Linux (Ubuntu 20.04+)
- **RAM**: Najmanje 8 GB, preporučuje se 16 GB ili više
- **Pohrana**: Najmanje 10 GB slobodnog prostora za modele
- **CPU**: Moderan procesor s podrškom za AVX2
- **GPU** (neobavezno): kompatibilan s CUDA-om ili Qualcomm NPU za ubrzavanje

**Softverski zahtjevi:**
- **Python 3.11+** ([Preuzimanje](https://www.python.org/downloads/))
- **Microsoft Foundry Local** ([Vodič za instalaciju](#1-install-foundry-local))
- **Git** ([Preuzimanje](https://git-scm.com/downloads))
- **Visual Studio Code** (preporučeno) ([Preuzimanje](https://code.visualstudio.com/))

### Postavljanje u 3 koraka

#### 1. Instalirajte Foundry Local

**Windows:**
```powershell
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Provjera instalacije:**
```bash
foundry --version
foundry server status
```

**Za ovaj primjer pokrenite Foundry Local na izričito navedenom portu**

```bash
# Choose a port for this example; Foundry Local may otherwise use a dynamic port.
foundry server start --port 58123

# Or use a different port
foundry server start --port 58000
```

**Provjerite radi li:**
```bash
# Check service status
foundry server status

# Test the endpoint
curl http://127.0.0.1:58123/v1/models
```
**Pronalaženje dostupnih modela**
Da biste vidjeli koji su modeli dostupni u vašoj instanci Foundry Local, možete poslati upit krajnjoj točki modela:

```bash
# cmd/bash/powershell
foundry model list
```

Upotreba web-krajnje točke 

```bash
# Windows PowerShell
powershell -Command "Invoke-RestMethod -Uri 'http://127.0.0.1:58123/v1/models' -Method Get"

# Or using curl (if available)
curl http://127.0.0.1:58123/v1/models
```

#### 2. Klonirajte repozitorij i instalirajte ovisnosti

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

#### 3. Pokrenite prvi primjer

```bash
# Start Foundry Local and load a model
foundry run phi-4-mini

# Run the chat bootstrap sample
cd samples
python -m session01.chat_bootstrap "What is edge AI?"
```

**✅ Uspjeh!** Trebali biste vidjeti tokovni odgovor o rubnom AI-ju.

---

## 📦 Resursi radionice

### Primjeri za Python

Postupni praktični primjeri koji prikazuju svaki koncept:

| Sesija | Primjer | Opis | Vrijeme izvođenja |
|---------|--------|-------------|----------|
| 1 | [`chat_bootstrap.py`](../../../Workshop/samples/session01/chat_bootstrap.py) | Osnovni razgovor i tokovni odgovori | ~30 s |
| 2 | [`rag_pipeline.py`](../../../Workshop/samples/session02/rag_pipeline.py) | RAG s ugrađivanjima | ~45 s |
| 2 | [`rag_eval_ragas.py`](../../../Workshop/samples/session02/rag_eval_ragas.py) | Evaluacija kvalitete RAG-a | ~60 s |
| 3 | [`benchmark_oss_models.py`](../../../Workshop/samples/session03/benchmark_oss_models.py) | Usporedba više modela | ~2–3 min |
| 4 | [`model_compare.py`](../../../Workshop/samples/session04/model_compare.py) | Usporedba SLM-a i LLM-a | ~45 s |
| 5 | [`agents_orchestrator.py`](../../../Workshop/samples/session05/agents_orchestrator.py) | Sustav s više agenata | ~60 s |
| 6 | [`models_router.py`](../../../Workshop/samples/session06/models_router.py) | Usmjeravanje na temelju namjere | ~45 s |
| 6 | [`models_pipeline.py`](../../../Workshop/samples/session06/models_pipeline.py) | Višekoračni tijek rada | ~60 s |

### Jupyter bilježnice

Interaktivno istraživanje s objašnjenjima i vizualizacijama:

| Sesija | Bilježnica | Opis | Težina |
|---------|----------|-------------|------------|
| 1 | [`session01_chat_bootstrap.ipynb`](./notebooks/session01_chat_bootstrap.ipynb) | Osnove razgovora i tokovni odgovori | ⭐ Početnik |
| 2 | [`session02_rag_pipeline.ipynb`](./notebooks/session02_rag_pipeline.ipynb) | Izrada RAG sustava | ⭐⭐ Srednja razina |
| 2 | [`session02_rag_eval_ragas.ipynb`](./notebooks/session02_rag_eval_ragas.ipynb) | Evaluacija kvalitete RAG-a | ⭐⭐ Srednja razina |
| 3 | [`session03_benchmark_oss_models.ipynb`](./notebooks/session03_benchmark_oss_models.ipynb) | Usporedba modela | ⭐⭐ Srednja razina |
| 4 | [`session04_model_compare.ipynb`](./notebooks/session04_model_compare.ipynb) | Usporedba modela | ⭐⭐ Srednja razina |
| 5 | [`session05_agents_orchestrator.ipynb`](./notebooks/session05_agents_orchestrator.ipynb) | Orkestracija agenata | ⭐⭐⭐ Napredna razina |
| 6 | [`session06_models_router.ipynb`](./notebooks/session06_models_router.ipynb) | Usmjeravanje prema namjeri | ⭐⭐⭐ Napredna razina |
| 6 | [`session06_models_pipeline.ipynb`](./notebooks/session06_models_pipeline.ipynb) | Orkestracija tijeka rada | ⭐⭐⭐ Napredna razina |

### Dokumentacija

Sveobuhvatni vodiči i referentni materijali:

| Dokument | Opis | Kada koristiti |
|----------|-------------|----------|
| [QUICK_START.md](./QUICK_START.md) | Vodič za brzo postavljanje | Početak od nule |
| [QUICK_REFERENCE.md](./QUICK_REFERENCE.md) | Sažetak naredbi i API-ja | Kad su potrebni brzi odgovori |
| [FOUNDRY_SDK_QUICKREF.md](./FOUNDRY_SDK_QUICKREF.md) | Obrasci i primjeri SDK-a | Pisanje koda |
| [ENV_CONFIGURATION.md](./ENV_CONFIGURATION.md) | Vodič za varijable okruženja | Konfiguriranje primjera |
| [notebooks/TROUBLESHOOTING.md](./notebooks/TROUBLESHOOTING.md) | Uobičajeni problemi i rješenja | Otklanjanje poteškoća |

---

## 🎓 Preporuke za put učenja

### Za početnike (3–4 sata)
1. ✅ Sesija 1: Početak rada (usredotočite se na postavljanje i osnovni razgovor)
2. ✅ Sesija 2: Osnove RAG-a (u početku preskočite evaluaciju)
3. ✅ Sesija 3: Jednostavna usporedba modela (samo 2 modela)
4. ⏭️ Zasad preskočite sesije 4–6
5. 🔄 Vratite se sesijama 4–6 nakon izrade prve aplikacije

### Za programere srednje razine (3 sata)
1. ⚡ Sesija 1: Brza provjera postavljanja
2. ✅ Sesija 2: Potpuni RAG tijek rada s evaluacijom
3. ✅ Sesija 3: Potpuni skup alata za usporedbu modela
4. ✅ Sesija 4: Optimizacija modela
5. ✅ Sesije 5–6: Usredotočite se na arhitekturne obrasce

### Za napredne praktičare (2–3 sata)
1. ⚡ Sesije 1–3: Brzi pregled i provjera valjanosti
2. ✅ Sesija 4: Detaljno proučavanje optimizacije
3. ✅ Sesija 5: Arhitektura s više agenata
4. ✅ Sesija 6: Produkcijski obrasci i skaliranje
5. 🚀 Proširenje: Izradite prilagođenu logiku usmjeravanja i hibridne implementacije

---

## Paket sesija radionice (Usmjereni laboratoriji od 30 minuta)

Ako pratite sažeti format radionice od 6 sesija, koristite ove namjenske vodiče (svaki je povezan s odgovarajućom opsežnijom dokumentacijom modula iznad i nadopunjuje je):

| Sesija radionice | Vodič | Glavni fokus |
|------------------|-------|------------|
| 1 | [Session01-GettingStartedFoundryLocal](./Session01-GettingStartedFoundryLocal.md) | Instalacija, provjera valjanosti, pokretanje phi i GPT-OSS-20B, ubrzavanje |
| 2 | [Session02-BuildAISolutionsRAG](./Session02-BuildAISolutionsRAG.md) | Oblikovanje upita, RAG obrasci, utemeljenje na CSV-u i dokumentima, migracija |
| 3 | [Session03-OpenSourceModels](./Session03-OpenSourceModels.md) | Integracija s Hugging Faceom, usporedba, odabir modela |
| 4 | [Session04-CuttingEdgeModels](./Session04-CuttingEdgeModels.md) | SLM i LLM, WebGPU, Chainlit RAG, ubrzavanje ONNX-om |
| 5 | [Session05-AIPoweredAgents](./Session05-AIPoweredAgents.md) | Uloge agenata, memorija, alati, orkestracija |
| 6 | [Session06-ModelsAsTools](./Session06-ModelsAsTools.md) | Usmjeravanje, povezivanje, put do skaliranja na Azure |

Svaka datoteka sesije sadrži: sažetak, ciljeve učenja, tijek demonstracije od 30 minuta, početni projekt, kontrolni popis za provjeru valjanosti, otklanjanje poteškoća i reference na službeni Foundry Local Python SDK.

### Ogledne skripte

Instalirajte ovisnosti radionice (Windows):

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

Ako pokrećete uslugu Foundry Local na drugom (Windows) računalu ili VM-u s macOS-a, izvezite krajnju točku:

```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

| Sesija | Skript(e) | Opis |
|---------|-----------|-------------|
| 1 | `samples/session01/chat_bootstrap.py` | Početno postavljanje usluge i čavrljanje u strujanju |
| 2 | `samples/session02/rag_pipeline.py` | Minimalni RAG (ugrađivanja u memoriji) |
|   | `samples/session02/rag_eval_ragas.py` | Evaluacija RAG-a s metrikama ragas |
| 3 | `samples/session03/benchmark_oss_models.py` | Usporedno mjerenje latencije i propusnosti više modela |
| 4 | `samples/session04/model_compare.py` | Usporedba SLM-a i LLM-a (latencija i ogledni izlaz) |
| 5 | `samples/session05/agents_orchestrator.py` | Istraživanje s dva agenta → urednički tijek rada |
| 6 | `samples/session06/models_router.py` | Demonstracija usmjeravanja na temelju namjere |
|   | `samples/session06/models_pipeline.py` | Plan u više koraka/izvrši/lanac dorade |

### Varijable okruženja (Zajedničke za primjere)

| Varijabla | Svrha | Primjer |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | Zadani alias jednog modela za osnovne primjere | `qwen3-0.6b` |
| `SLM_ALIAS` / `LLM_ALIAS` | Izričito navedeni SLM i veći model za usporedbu | `qwen3-0.6b` / `qwen2.5-7b` |
| `BENCH_MODELS` | Popis aliasa odvojenih zarezima za usporedno mjerenje | `qwen2.5-0.5b,mistral-7b-v0.2` |
| `BENCH_ROUNDS` | Broj ponavljanja usporednog mjerenja po modelu | `3` |
| `BENCH_PROMPT` | Upit korišten pri usporednom mjerenju | `Explain retrieval augmented generation briefly.` |
| `EMBED_MODEL` | Model ugrađivanja Sentence-transformers | `sentence-transformers/all-MiniLM-L6-v2` |
| `RAG_QUESTION` | Nadjačavanje testnog upita za RAG tijek rada | `Why use RAG with local inference?` |
| `AGENT_QUESTION` | Nadjačavanje upita u tijeku rada agenata | `Explain why edge AI matters for compliance.` |
| `AGENT_MODEL_PRIMARY` | Alias modela istraživačkog agenta | `qwen3-0.6b` |
| `AGENT_MODEL_EDITOR` | Alias modela uredničkog agenta (može se razlikovati) | `gpt-oss-20b` |
| `SHOW_USAGE` | Kada `1`ispisuje korištenje tokena za svaki dovršetak | `1` |
| `RETRY_ON_FAIL` | Kada `1`pokuša još jednom nakon prolaznih pogrešaka pri čavrljanju | `1` |
| `RETRY_BACKOFF` | Sekunde čekanja prije ponovnog pokušaja | `1.0` |

Ako varijabla nije postavljena, skripte koriste razumne zadane vrijednosti. Za demonstracije s jednim modelom obično vam treba samo `FOUNDRY_LOCAL_ALIAS`.

### Pomoćni modul

Svi primjeri sada dijele pomoćnu funkciju `samples/workshop_utils.py` koja pruža:

* Predmemorirani `FoundryLocalManager` + stvaranje OpenAI klijenta
* `chat_once()` pomoćnu funkciju s opcionalnim ponovnim pokušajem i ispisom korištenja
* Jednostavno izvještavanje o korištenju tokena (omogućite putem `SHOW_USAGE=1`)

Time se smanjuje dupliciranje i ističu najbolje prakse za učinkovitu orkestraciju lokalnih modela.

## Neobavezna poboljšanja (među sesijama)

| Tema | Poboljšanje | Sesije | Varijabla okruženja / Prekidač |
|-------|-------------|----------|--------------|
| Determinizam | Fiksna temperatura i stabilni skupovi upita | 1–6 | Postavite `temperature=0`, `top_p=1` |
| Vidljivost korištenja tokena | Dosljedno poučavanje o troškovnoj/učinkovitosti | 1–6 | `SHOW_USAGE=1` |
| Prvi token u strujanju | Metrika percipirane latencije | 1,3,4,6 | `BENCH_STREAM=1` (usporedno mjerenje) |
| Otpornost na ponovne pokušaje | Obrađuje prolazne probleme hladnog pokretanja | Sve | `RETRY_ON_FAIL=1` + `RETRY_BACKOFF` |
| Agenti s više modela | Heterogena specijalizacija uloga | 5 | `AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR` |
| Adaptivno usmjeravanje | Heuristike namjere i troška | 6 | Proširite usmjerivač logikom eskalacije |
| Vektorska memorija | Dugoročno semantičko prisjećanje | 2,5,6 | Integrirajte FAISS/indeks ugrađivanja Chroma |
| Izvoz tragova | Revizija i evaluacija | 2,5,6 | Dodajte JSON retke za svaki korak |
| Rubrike kvalitete | Kvalitativno praćenje | 3–6 | Upiti za sekundarno bodovanje |
| Testovi osnovne funkcionalnosti | Brza provjera prije radionice | Sve | `python Workshop/tests/smoke.py` |

### Brzi deterministički početak

```powershell
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
python Workshop\tests\smoke.py
```

Očekujte stabilan broj tokena pri ponavljanju istih ulaza.

### Evaluacija RAG-a (Sesija 2)

Upotrijebite `rag_eval_ragas.py` za izračun relevantnosti odgovora, vjernosti i preciznosti konteksta na malom sintetičkom skupu podataka:

```powershell
cd Workshop/samples
python -m session02.rag_eval_ragas
```

Proširite tako da navedete veću JSONL datoteku s pitanjima, kontekstima i referentnim odgovorima, a zatim je pretvorite u skup podataka Hugging Face `Dataset`.

## Dodatak o točnosti CLI naredbi

Radionica namjerno upotrebljava samo trenutačno dokumentirane / stabilne naredbe Foundry Local CLI-ja.

### Navedene stabilne naredbe

| Kategorija | Naredba | Svrha |
|----------|---------|---------|
| Osnovno | `foundry --version` | Prikaži instaliranu verziju |
| Usluga | `foundry server start` | Pokreni lokalnu uslugu (ako se ne pokreće automatski) |
| Usluga | `foundry server status` | Prikaži status usluge |
| Modeli | `foundry model list` | Ispiši katalog / dostupnih modela |
| Modeli | `foundry model download <alias>` | Preuzmi težine modela u predmemoriju |
| Modeli | `foundry run <alias>` | Pokreni model; CLI će ga preuzeti ako je potrebno |
| Modeli | `foundry model unload <alias>` | Ukloni model iz memorije |
| Modeli | `foundry complete <model> "<prompt>"` | Pošalji jednokratni upit |
| Usluga | `foundry server stop` | Zaustavi poslužitelj Foundry Local |
| Predmemorija | `foundry cache remove <alias>` | Ukloni predmemorirani model |
| Predmemorija | `foundry cache list` | Ispiši predmemorirane (preuzete) modele |

### Obrazac jednokratnog upita

Umjesto zastarjele `model chat` podnaredbe upotrijebite:

```powershell
foundry complete <alias> "Your question here"
```

Time se izvršava jedan ciklus/odgovora, a zatim se izlazi.

### Uklonjeni / obrasci koje treba izbjegavati

| Zastarjelo / Nedokumentirano | Zamjena / Smjernice |
|---------------------------|------------------------|
| `foundry model chat <model> "..."` | `foundry complete <model> "..."` |
| `foundry model list --running` | Upotrijebite obični `foundry model list` |
| `foundry model list --cached` | Upotrijebite `foundry cache list` |
| `foundry model stats <model>` | Upotrijebite Python skriptu za usporedno mjerenje i alate operacijskog sustava (Upravitelj zadataka / `nvidia-smi`) |
| `foundry model benchmark ...` | `samples/session03/benchmark_oss_models.py` |

### Usporedno mjerenje i telemetrija

- Latencija, p95, tokeni/sek: `samples/session03/benchmark_oss_models.py`
- Latencija do prvog tokena (strujanje): postavite `BENCH_STREAM=1`
- Korištenje resursa: nadzorni alati operacijskog sustava (Upravitelj zadataka, Monitor aktivnosti, `nvidia-smi`).

Kako se nove CLI naredbe za telemetriju budu stabilizirale u upstreamu, moći će se uključiti uz minimalne izmjene markdown datoteka sesija.

### Automatska zaštita linterom

Automatski linter sprječava ponovno uvođenje zastarjelih CLI obrazaca unutar ograđenih blokova koda u markdown datotekama:

Skripta: `Workshop/scripts/lint_markdown_cli.py`

Zastarjeli obrasci blokiraju se unutar blokova koda.

Preporučene zamjene:
| Zastarjelo | Zamjena |
|------------|-------------|
| `foundry model chat <a> "..."` | `foundry complete <a> "..."` |
| `model list --running` | `model list` |
| `model list --cached` | `cache list` |
| `model stats` | Skripta za usporedno mjerenje i sistemski alati |
| `model benchmark` | `samples/session03/benchmark_oss_models.py` |
| `model list --available` | `model list` |

Pokrenite lokalno:
```powershell
python Workshop\scripts\lint_markdown_cli.py --verbose
```

GitHub Action: `.github/workflows/markdown-cli-lint.yml` pokreće se pri svakom slanju i PR-u.

Neobavezna kuka pre-commit:
```bash
echo "python Workshop/scripts/lint_markdown_cli.py" > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```

## Tablica brze migracije s CLI-ja na SDK

| Zadatak | Jednolinijska CLI naredba | SDK (Python) ekvivalent | Napomene |
|------|---------------|-------------------------|-------|
| Pokreni model jednom (upit) | `foundry complete qwen3-0.6b "Hello"` | Inicijaliziraj `FoundryLocalManager` s `Configuration`, upotrijebi `manager.catalog.get_model("qwen3-0.6b")`, preuzmi/učitaj ga, pozovi `manager.start_web_service()`, a zatim upotrijebi `manager.urls[0] + "/v1"` | Singleton SDK-a 2.5.0 i neobavezni obrazac web-usluge |
| Preuzmi (predmemoriju) modela | `foundry model download qwen2.5-0.5b` | `model = manager.catalog.get_model("qwen2.5-0.5b"); model.download()` | Razriješi model iz kataloga SDK-a |
| Ispiši katalog | `foundry model list` | `# use manager for each alias or maintain known list` | CLI objedinjuje; SDK trenutačno instancira svaki alias zasebno |
| Ispiši predmemorirane modele | `foundry cache list` | Upotrijebite Foundry Local CLI za pregled preuzetih modela | SDK 2.5.0 upravlja modelima putem kataloga |
| Dohvati URL krajnje točke | (implicitno) | `manager.urls[0] + "/v1"` | Zahtijeva konfiguriranje neobavezne web-usluge |
| Zagrij model | `foundry run <alias>` zatim prvi upit | `chat_once(alias, messages=[...])` (pomoćni program) | Pomoćni programi ublažavaju početnu latenciju hladnog pokretanja zagrijavanjem modela |
| Izmjeri latenciju | `python -m session03.benchmark_oss_models` | `import benchmark_oss_models` (ili novu skriptu za izvoz) | Za dosljedne metrike prednost dajte skripti |
| Zaustavi / rastereti model | `foundry model unload <alias>` | (Nije dostupno – ponovno pokrenite uslugu / proces) | Obično nije potrebno za tijek radionice |
| Dohvati korištenje tokena | (pregledaj izlaz) | `resp.usage.total_tokens` | Dostupno ako pozadinski sustav vrati objekt usage |

## Izvoz usporednog mjerenja u Markdown

Upotrijebite skriptu `Workshop/scripts/export_benchmark_markdown.py` za pokretanje novog usporednog mjerenja (istu logiku kao `samples/session03/benchmark_oss_models.py`) i generiranje Markdown tablice prilagođene GitHubu te sirovog JSON-a.

### Primjer

```powershell
python Workshop\scripts\export_benchmark_markdown.py --models "qwen2.5-0.5b,mistral-7b-v0.2" --prompt "Explain retrieval augmented generation briefly." --rounds 3 --output benchmark_report.md
```

Generirane datoteke:
| Datoteka | Sadržaj |
|------|----------|
| `benchmark_report.md` | Markdown tablica i napomene za tumačenje |
| `benchmark_report.json` | Polje sirovih metrika (za uspoređivanje / praćenje trendova) |

Postavite `BENCH_STREAM=1` u okruženju da biste uključili latenciju do prvog tokena ako je podržana.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->