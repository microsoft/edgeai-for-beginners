# EdgeAI za začetnike – delavnica

> **Praktična učna pot za izdelavo produkcijsko pripravljenih aplikacij Edge AI**
>
> Osvojite lokalno uvajanje umetne inteligence z Microsoft Foundry Local, od prvega klepetalnega dokončanja do orkestracije več agentov v šestih postopnih srečanjih.

---

## 🎯 Uvod

Dobrodošli na **delavnici EdgeAI za začetnike** – praktičnem vodniku z vajami za izdelavo inteligentnih aplikacij, ki v celoti delujejo na lokalni strojni opremi. Na tej delavnici boste teoretične koncepte Edge AI pretvorili v praktične veščine z vajami, ki postajajo postopoma zahtevnejše ter uporabljajo Microsoft Foundry Local in majhne jezikovne modele (SLM-i).

### Zakaj ta delavnica?

**Revolucija Edge AI je tu**

Organizacije po vsem svetu prehajajo od umetne inteligence, odvisne od oblaka, k robnemu računalništvu iz treh ključnih razlogov:

1. **Zasebnost in skladnost** – občutljive podatke obdelujte lokalno, ne da bi jih pošiljali v oblak (HIPAA, GDPR, finančni predpisi)
2. **Zmogljivost** – odpravite zakasnitev omrežja (50–500 ms lokalno v primerjavi s 500–2000 ms za povratno pot prek oblaka)
3. **Nadzor stroškov** – odpravite stroške API-ja na žeton in povečujte obseg brez stroškov oblaka

**Toda Edge AI je drugačen**

Za lokalno izvajanje umetne inteligence potrebujete nova znanja:
- Izbiranje in optimizacija modelov glede na omejene vire
- Upravljanje lokalnih storitev in strojno pospeševanje
- Oblikovanje pozivov za manjše modele
- Vzorci za produkcijsko uvajanje v robnih napravah

**Na tej delavnici boste pridobili ta znanja**

V šestih osredotočenih srečanjih boste napredovali od osnovnega lokalnega klepetalnega primera do primerjave modelov, pridobivanja informacij in vzorcev za več agentov. Izbirne vaje prilagodite svoji konfiguraciji in razpoložljivemu času.

---

## 🎓 Učni cilji

Po koncu te delavnice boste znali:

### Ključne kompetence
1. **Uvajati in upravljati lokalne storitve umetne inteligence**
   - Namestiti in konfigurirati Microsoft Foundry Local
   - Izbirati ustrezne modele za uvajanje na robnih napravah
   - Upravljati življenjski cikel modela (prenos, nalaganje, predpomnjenje)
   - Spremljati porabo virov in optimizirati zmogljivost

2. **Izdelovati aplikacije, ki uporabljajo umetno inteligenco**
   - Lokalno izvajati klepetalne dokončitve, združljive z OpenAI
   - Oblikovati učinkovite pozive za majhne jezikovne modele
   - Obravnavati pretočne odzive za boljšo uporabniško izkušnjo
   - Vključevati lokalne modele v obstoječe aplikacije

3. **Ustvarjati sisteme RAG (generiranje z dopolnjevanjem s priklicem) informacij**
   - Izdelovati semantično iskanje z vdelavami
   - Utemeljevati odzive LLM na znanju, specifičnem za domeno
   - Ocenjevati kakovost RAG z metriko, ki je uveljavljena v panogi
   - Razširiti rešitev od prototipa do produkcije

4. **Optimizirati zmogljivost modelov**
   - Primerjati več modelov glede na svoj primer uporabe
   - Meriti zakasnitev, prepustnost in čas do prvega žetona
   - Izbirati optimalne modele glede na hitrost/in kakovost
   - Primerjati kompromise med SLM in LLM v resničnih okoliščinah

5. **Orkestrirati sisteme z več agenti**
   - Oblikovati specializirane agente za različne naloge
   - Uvajati pomnilnik agentov in upravljanje konteksta
   - Usklajevati agente v zapletenih potekih dela
   - Pametno usmerjati zahteve med več modeli

6. **Uvajati produkcijsko pripravljene rešitve**
   - Uvajati obravnavo napak in logiko ponovnih poskusov
   - Spremljati porabo žetonov in sistemskih virov
   - Izdelovati razširljive arhitekture z vzorci modelov kot orodij
   - Načrtovati poti prehoda z robnih naprav na hibridno okolje (rob in oblak)

---

## 🎓 Učni rezultati

### Kaj boste izdelali

Do konca delavnice boste izdelali:

| Srečanje | Rezultat | Prikazane veščine |
|---------|-------------|---------------------|
| **1** | Klepetalna aplikacija s pretočnim odzivanjem | Nastavitev storitve, osnovna dokončanja, pretočna uporabniška izkušnja |
| **2** | Sistem RAG z vrednotenjem | Vdelave, semantično iskanje, metrike kakovosti |
| **3** | Zbirka primerjalnih testov za več modelov | Merjenje zmogljivosti, primerjava modelov |
| **4** | Primerjalnik SLM in LLM | Analiza kompromisov, strategije optimizacije |
| **5** | Orkestrator več agentov | Zasnova agentov, upravljanje pomnilnika, usklajevanje |
| **6** | Sistem za inteligentno usmerjanje | Zaznavanje namere, izbira modela, razširljivost |

### Matrika kompetenc

| Raven znanja | Srečanje 1–2 | Srečanje 3–4 | Srečanje 5–6 |
|-------------|-------------|-------------|-------------|
| **Začetnik** | ✅ Nastavitev in osnove | ⚠️ Zahtevno | ❌ Prezahtevno |
| **Srednje napredno** | ✅ Hiter pregled | ✅ Ključno učenje | ⚠️ Dodatni izzivi |
| **Napredno** | ✅ Zlahka opravite | ✅ Izpopolnjevanje | ✅ Produkcijski vzorci |

### Veščine za kariero

**Po tej delavnici boste pripravljeni na:**

✅ **Izdelavo aplikacij, ki dajejo prednost zasebnosti**
- Zdravstvene aplikacije za obdelavo PHI/in PII lokalno
- Finančne storitve z zahtevami glede skladnosti
- Vladne sisteme, ki potrebujejo suverenost podatkov

✅ **Optimizacijo za robna okolja**
- Naprave IoT z omejenimi viri
- Mobilne aplikacije, zasnovane za delovanje brez povezave
- Sisteme v realnem času z majhno zakasnitvijo

✅ **Zasnovo inteligentnih arhitektur**
- Sisteme z več agenti za zapletene poteke dela
- Hibridne uvedbe na robu in v oblaku
- Infrastrukturo umetne inteligence z optimiziranimi stroški

✅ **Vodenje pobud Edge AI**
- Oceniti izvedljivost Edge AI za projekte
- Izbrati ustrezne modele in ogrodja
- Načrtovati razširljive lokalne rešitve umetne inteligence

---

## 🗺️ Zgradba delavnice

### Pregled srečanj (6 srečanj × 30 minut = 3 ure)

| Srečanje | Tema | Vsebina | Trajanje |
|---------|-------|-------|----------|
| **1** | Uvod v Foundry Local | Namestitev, preverjanje, prva dokončanja | 30 min |
| **2** | Izdelava rešitev umetne inteligence z RAG | Oblikovanje pozivov, vdelave, vrednotenje | 30 min |
| **3** | Odprtokodni modeli | Odkrivanje, primerjalno testiranje in izbiranje modelov | 30 min |
| **4** | Najsodobnejši modeli | SLM in LLM, optimizacija, ogrodja | 30 min |
| **5** | Agenti, ki uporabljajo umetno inteligenco | Zasnova agentov, orkestracija, pomnilnik | 30 min |
| **6** | Modeli kot orodja | Usmerjanje, povezovanje, strategije za povečanje obsega | 30 min |

---

## 🚀 Hiter začetek

### Pogoji

**Sistemske zahteve:**
- **Operacijski sistem**: Windows 10/11, macOS 11+ ali Linux (Ubuntu 20.04+)
- **Pomnilnik RAM**: Najmanj 8 GB, priporočeno 16 GB ali več
- **Prostor na disku**: Vsaj 10 GB prostega prostora za modele
- **Procesor**: Sodoben procesor s podporo za AVX2
- **GPE** (izbirno): združljiva s CUDA ali NPE Qualcomm za pospeševanje

**Programske zahteve:**
- **Python 3.11+** ([Prenos](https://www.python.org/downloads/))
- **Microsoft Foundry Local** ([Navodila za namestitev](#1-install-foundry-local))
- **Git** ([Prenos](https://git-scm.com/downloads))
- **Visual Studio Code** (priporočeno) ([Prenos](https://code.visualstudio.com/))

### Nastavitev v 3 korakih

#### 1. Namestite Foundry Local

**Windows:**
```powershell
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Preverite namestitev:**
```bash
foundry --version
foundry server status
```

**Za ta primer zaženite Foundry Local z izrecno določenimi vrati**

```bash
# Choose a port for this example; Foundry Local may otherwise use a dynamic port.
foundry server start --port 58123

# Or use a different port
foundry server start --port 58000
```

**Preverite delovanje:**
```bash
# Check service status
foundry server status

# Test the endpoint
curl http://127.0.0.1:58123/v1/models
```
**Iskanje razpoložljivih modelov**
Če želite preveriti, kateri modeli so na voljo v vašem primerku Foundry Local, lahko poizvedujete po končni točki za modele:

```bash
# cmd/bash/powershell
foundry model list
```

Uporaba spletne končne točke 

```bash
# Windows PowerShell
powershell -Command "Invoke-RestMethod -Uri 'http://127.0.0.1:58123/v1/models' -Method Get"

# Or using curl (if available)
curl http://127.0.0.1:58123/v1/models
```

#### 2. Klonirajte repozitorij in namestite odvisnosti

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

#### 3. Zaženite prvi primer

```bash
# Start Foundry Local and load a model
foundry run phi-4-mini

# Run the chat bootstrap sample
cd samples
python -m session01.chat_bootstrap "What is edge AI?"
```

**✅ Uspeh!** Prikazati bi se moral pretočni odziv o robni umetni inteligenci.

---

## 📦 Viri za delavnico

### Primeri v Pythonu

Postopni praktični primeri, ki prikazujejo vsak koncept:

| Srečanje | Primer | Opis | Čas izvajanja |
|---------|--------|-------------|----------|
| 1 | [`chat_bootstrap.py`](../../../Workshop/samples/session01/chat_bootstrap.py) | Osnovni klepet in pretočni odzivi | ~30 s |
| 2 | [`rag_pipeline.py`](../../../Workshop/samples/session02/rag_pipeline.py) | RAG z vdelavami | ~45 s |
| 2 | [`rag_eval_ragas.py`](../../../Workshop/samples/session02/rag_eval_ragas.py) | Vrednotenje kakovosti RAG | ~60 s |
| 3 | [`benchmark_oss_models.py`](../../../Workshop/samples/session03/benchmark_oss_models.py) | Primerjalno testiranje več modelov | ~2–3 min |
| 4 | [`model_compare.py`](../../../Workshop/samples/session04/model_compare.py) | Primerjava SLM in LLM | ~45 s |
| 5 | [`agents_orchestrator.py`](../../../Workshop/samples/session05/agents_orchestrator.py) | Sistem z več agenti | ~60 s |
| 6 | [`models_router.py`](../../../Workshop/samples/session06/models_router.py) | Usmerjanje na podlagi namere | ~45 s |
| 6 | [`models_pipeline.py`](../../../Workshop/samples/session06/models_pipeline.py) | Večstopenjski cevovod | ~60 s |

### Zvezki Jupyter

Interaktivno raziskovanje z razlagami in vizualizacijami:

| Srečanje | Zvezek | Opis | Zahtevnost |
|---------|----------|-------------|------------|
| 1 | [`session01_chat_bootstrap.ipynb`](./notebooks/session01_chat_bootstrap.ipynb) | Osnove klepeta in pretočni odzivi | ⭐ Začetno |
| 2 | [`session02_rag_pipeline.ipynb`](./notebooks/session02_rag_pipeline.ipynb) | Izdelava sistema RAG | ⭐⭐ Srednje zahtevno |
| 2 | [`session02_rag_eval_ragas.ipynb`](./notebooks/session02_rag_eval_ragas.ipynb) | Vrednotenje kakovosti RAG | ⭐⭐ Srednje zahtevno |
| 3 | [`session03_benchmark_oss_models.ipynb`](./notebooks/session03_benchmark_oss_models.ipynb) | Primerjalno testiranje modelov | ⭐⭐ Srednje zahtevno |
| 4 | [`session04_model_compare.ipynb`](./notebooks/session04_model_compare.ipynb) | Primerjava modelov | ⭐⭐ Srednje zahtevno |
| 5 | [`session05_agents_orchestrator.ipynb`](./notebooks/session05_agents_orchestrator.ipynb) | Orkestracija agentov | ⭐⭐⭐ Napredno |
| 6 | [`session06_models_router.ipynb`](./notebooks/session06_models_router.ipynb) | Usmerjanje namer | ⭐⭐⭐ Napredno |
| 6 | [`session06_models_pipeline.ipynb`](./notebooks/session06_models_pipeline.ipynb) | Orkestracija cevovodov | ⭐⭐⭐ Napredno |

### Dokumentacija

Izčrpni vodniki in referenčni dokumenti:

| Dokument | Opis | Kdaj uporabiti |
|----------|-------------|----------|
| [QUICK_START.md](./QUICK_START.md) | Vodnik za hitro nastavitev | Začetek od začetka |
| [QUICK_REFERENCE.md](./QUICK_REFERENCE.md) | Pregled ukazov in API-ja | Ko potrebujete hitre odgovore |
| [FOUNDRY_SDK_QUICKREF.md](./FOUNDRY_SDK_QUICKREF.md) | Vzorci SDK-ja in primeri | Pri pisanju kode |
| [ENV_CONFIGURATION.md](./ENV_CONFIGURATION.md) | Vodnik po spremenljivkah okolja | Pri konfiguriranju primerov |
| [notebooks/TROUBLESHOOTING.md](./notebooks/TROUBLESHOOTING.md) | Pogoste težave in rešitve | Odpravljanje napak |

---

## 🎓 Priporočila za učno pot

### Za začetnike (3–4 ure)
1. ✅ Srečanje 1: Uvod (osredotočite se na nastavitev in osnovni klepet)
2. ✅ Srečanje 2: Osnove RAG (vrednotenje sprva izpustite)
3. ✅ Srečanje 3: Preprosto primerjalno testiranje (samo 2 modela)
4. ⏭️ Srečanja 4–6 za zdaj izpustite
5. 🔄 K srečanjem 4–6 se vrnite, ko izdelate prvo aplikacijo

### Za srednje izkušene razvijalce (3 ure)
1. ⚡ Srečanje 1: Hitro preverjanje nastavitve
2. ✅ Srečanje 2: Celoten cevovod RAG z vrednotenjem
3. ✅ Srečanje 3: Celovita zbirka primerjalnih testov
4. ✅ Srečanje 4: Optimizacija modelov
5. ✅ Srečanji 5–6: Osredotočite se na arhitekturne vzorce

### Za napredne strokovnjake (2–3 ure)
1. ⚡ Srečanja 1–3: Hiter pregled in preverjanje
2. ✅ Srečanje 4: Poglobljena optimizacija
3. ✅ Srečanje 5: Arhitektura z več agenti
4. ✅ Srečanje 6: Produkcijski vzorci in povečanje obsega
5. 🚀 Nadgradnja: Izdelajte lastno logiko usmerjanja in hibridne uvedbe

---

## Paket srečanj delavnice (Osredotočene 30-minutne praktične vaje)

Če sledite zgoščeni obliki delavnice s šestimi srečanji, uporabite te namenske vodnike (vsak je povezan s širšo dokumentacijo modulov zgoraj in jo dopolnjuje):

| Srečanje delavnice | Vodnik | Glavna vsebina |
|------------------|-------|------------|
| 1 | [Session01-GettingStartedFoundryLocal](./Session01-GettingStartedFoundryLocal.md) | Namestitev, preverjanje, zagon phi in GPT-OSS-20B, pospeševanje |
| 2 | [Session02-BuildAISolutionsRAG](./Session02-BuildAISolutionsRAG.md) | Oblikovanje pozivov, vzorci RAG, utemeljevanje z datotekami CSV in dokumenti, migracija |
| 3 | [Session03-OpenSourceModels](./Session03-OpenSourceModels.md) | Integracija Hugging Face, primerjalno testiranje, izbiranje modelov |
| 4 | [Session04-CuttingEdgeModels](./Session04-CuttingEdgeModels.md) | SLM in LLM, WebGPU, RAG s Chainlit, pospeševanje ONNX |
| 5 | [Session05-AIPoweredAgents](./Session05-AIPoweredAgents.md) | Vloge agentov, pomnilnik, orodja, orkestracija |
| 6 | [Session06-ModelsAsTools](./Session06-ModelsAsTools.md) | Usmerjanje, povezovanje, pot do povečanja obsega v Azure |

Vsaka datoteka seje vključuje: povzetek, učne cilje, 30-minutni potek predstavitve, začetni projekt, kontrolni seznam za preverjanje, odpravljanje težav in sklice na uradni Foundry Local Python SDK.

### Vzorčni skripti

Namestite odvisnosti delavnice (Windows):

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

Če storitev Foundry Local izvajate na drugem (Windows) računalniku ali navideznem računalniku z macOS, izvozite končno točko:

```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

| Seja | Skript(i) | Opis |
|---------|-----------|-------------|
| 1 | `samples/session01/chat_bootstrap.py` | Zagon storitve in pretočni klepet |
| 2 | `samples/session02/rag_pipeline.py` | Minimalni RAG (vgnezditve v pomnilniku) |
|   | `samples/session02/rag_eval_ragas.py` | Vrednotenje RAG z metrikami ragas |
| 3 | `samples/session03/benchmark_oss_models.py` | Primerjava zakasnitev in prepustnosti več modelov |
| 4 | `samples/session04/model_compare.py` | Primerjava SLM in LLM (zakasnitev in vzorčni izhod) |
| 5 | `samples/session05/agents_orchestrator.py` | Raziskovalni cevovod z dvema agentoma → uredniški cevovod |
| 6 | `samples/session06/models_router.py` | Predstavitev usmerjanja na podlagi namena |
|   | `samples/session06/models_pipeline.py` | Večstopenjski načrt/izvedi/izpopolni verigo |

### Spremenljivke okolja (Skupne za vzorce)

| Spremenljivka | Namen | Primer |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | Privzeti vzdevek enega modela za osnovne vzorce | `qwen3-0.6b` |
| `SLM_ALIAS` / `LLM_ALIAS` | Izrecna izbira manjšega ali večjega modela za primerjavo | `qwen3-0.6b` / `qwen2.5-7b` |
| `BENCH_MODELS` | Z vejicami ločen seznam vzdevkov za primerjalno testiranje | `qwen2.5-0.5b,mistral-7b-v0.2` |
| `BENCH_ROUNDS` | Ponovitve primerjalnega testiranja na model | `3` |
| `BENCH_PROMPT` | Poziv, uporabljen pri primerjalnem testiranju | `Explain retrieval augmented generation briefly.` |
| `EMBED_MODEL` | Model vdelav sentence-transformers | `sentence-transformers/all-MiniLM-L6-v2` |
| `RAG_QUESTION` | Preglasitev testne poizvedbe za cevovod RAG | `Why use RAG with local inference?` |
| `AGENT_QUESTION` | Preglasitev poizvedbe za cevovod agentov | `Explain why edge AI matters for compliance.` |
| `AGENT_MODEL_PRIMARY` | Vzdevek modela za raziskovalnega agenta | `qwen3-0.6b` |
| `AGENT_MODEL_EDITOR` | Vzdevek modela za uredniškega agenta (se lahko razlikujeta) | `gpt-oss-20b` |
| `SHOW_USAGE` | Ko `1`, izpiše porabo žetonov za vsak zaključek | `1` |
| `RETRY_ON_FAIL` | Ko `1`, enkrat ponovi poskus ob prehodnih napakah klepeta | `1` |
| `RETRY_BACKOFF` | Število sekund čakanja pred ponovnim poskusom | `1.0` |

Če spremenljivka ni nastavljena, skripti uporabijo smiselne privzete vrednosti. Za predstavitve z enim modelom običajno potrebujete samo `FOUNDRY_LOCAL_ALIAS`.

### Pomožni modul

Vsi vzorci zdaj uporabljajo skupni pomožni modul `samples/workshop_utils.py` ki zagotavlja:

* Predpomnjeno `FoundryLocalManager` + ustvarjanje odjemalca OpenAI
* `chat_once()` pomožni modul z izbirnim ponovnim poskusom in izpisom porabe
* Preprosto poročanje o porabi žetonov (omogočite z `SHOW_USAGE=1`)

S tem se zmanjša podvajanje in poudarijo najboljše prakse za učinkovito usklajevanje lokalnih modelov.

## Izbirne izboljšave (med sejami)

| Tema | Izboljšava | Seje | Preklop / okoljske spremenljivke |
|-------|-------------|----------|--------------|
| Determinističnost | Fiksna temperatura in stabilni nabori pozivov | 1–6 | Nastavite `temperature=0`, `top_p=1` |
| Vidnost porabe žetonov | Dosledno učenje o/stroškovni učinkovitosti | 1–6 | `SHOW_USAGE=1` |
| Pretakanje prvega žetona | Merilo zaznane zakasnitve | 1,3,4,6 | `BENCH_STREAM=1` (primerjalno testiranje) |
| Odpornost pri ponovnih poskusih | Obravnava prehodnega hladnega zagona | Vse | `RETRY_ON_FAIL=1` + `RETRY_BACKOFF` |
| Agenti z več modeli | Specializacija različnih vlog | 5 | `AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR` |
| Prilagodljivo usmerjanje | Hevristike namena in stroškov | 6 | Razširite usmerjevalnik z logiko stopnjevanja |
| Vektorski pomnilnik | Dolgoročni semantični priklic | 2,5,6 | Vključite FAISS/indeks vdelav Chroma |
| Izvoz sledi | Revizija in vrednotenje | 2,5,6 | Dodajanje vrstic JSON za vsak korak |
| Rubrike kakovosti | Kvalitativno spremljanje | 3–6 | Pozivi za sekundarno ocenjevanje |
| Preizkusi delovanja | Hitro preverjanje pred delavnico | Vse | `python Workshop/tests/smoke.py` |

### Hiter deterministični začetek

```powershell
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
python Workshop\tests\smoke.py
```

Pri ponavljajočih se enakih vhodih pričakujte stabilno število žetonov.

### Vrednotenje RAG (Seja 2)

Uporabite `rag_eval_ragas.py` za izračun ustreznosti odgovora, zvestobe in natančnosti konteksta na majhnem sintetičnem naboru podatkov:

```powershell
cd Workshop/samples
python -m session02.rag_eval_ragas
```

Razširite tako, da podate večjo datoteko JSONL z vprašanji, konteksti in pravilnimi odgovori, nato pa jo pretvorite v obliko Hugging Face `Dataset`.

## Dodatek o pravilnosti ukazov CLI

Delavnica namenoma uporablja samo trenutno dokumentirane / stabilne ukaze Foundry Local CLI.

### Uporabljeni stabilni ukazi

| Kategorija | Ukaz | Namen |
|----------|---------|---------|
| Osnovno | `foundry --version` | Prikaz nameščene različice |
| Storitev | `foundry server start` | Zagon lokalne storitve (če ni zagnana samodejno) |
| Storitev | `foundry server status` | Prikaz stanja storitve |
| Modeli | `foundry model list` | Seznam kataloga / razpoložljivi modeli |
| Modeli | `foundry model download <alias>` | Prenos uteži modela v predpomnilnik |
| Modeli | `foundry run <alias>` | Zagon modela; CLI ga po potrebi prenese |
| Modeli | `foundry model unload <alias>` | Odstranitev modela iz pomnilnika |
| Modeli | `foundry complete <model> "<prompt>"` | Pošiljanje enkratnega poziva |
| Storitev | `foundry server stop` | Ustavitev strežnika Foundry Local |
| Predpomnilnik | `foundry cache remove <alias>` | Odstranitev modela iz predpomnilnika |
| Predpomnilnik | `foundry cache list` | Seznam predpomnjenih (prenesenih) modelov |

### Vzorec enkratnega poziva

Namesto opuščenega `model chat` podukaza uporabite:

```powershell
foundry complete <alias> "Your question here"
```

S tem se izvede en cikel odgovora na en poziv/in nato program konča.

### Odstranjeni / Izogibajte se vzorcem

| Opuščeno / Nedokumentirano | Zamenjava / Smernice |
|---------------------------|------------------------|
| `foundry model chat <model> "..."` | `foundry complete <model> "..."` |
| `foundry model list --running` | Uporabite navadni `foundry model list` |
| `foundry model list --cached` | Uporabite `foundry cache list` |
| `foundry model stats <model>` | Uporabite skript za primerjalno testiranje v Pythonu in orodja OS (Upravitelj opravil / `nvidia-smi`) |
| `foundry model benchmark ...` | `samples/session03/benchmark_oss_models.py` |

### Primerjalno testiranje in telemetrija

- Zakasnitev, p95, žetoni/na sekundo: `samples/session03/benchmark_oss_models.py`
- Zakasnitev do prvega žetona (pretakanje): nastavite `BENCH_STREAM=1`
- Poraba virov: sistemski nadzorniki (Upravitelj opravil, Nadzornik dejavnosti, `nvidia-smi`).

Ko se novi ukazi telemetrije CLI ustalijo v izvorni kodi, jih je mogoče vključiti z minimalnimi spremembami v datoteke Markdown za seje.

### Samodejno preverjanje z linterjem

Samodejni linter preprečuje ponovno uvedbo opuščenih vzorcev CLI v blokih kode z omejitvami v datotekah Markdown:

Skript: `Workshop/scripts/lint_markdown_cli.py`

Opuščeni vzorci so v blokih kode z omejitvami prepovedani.

Priporočene zamenjave:
| Opuščeno | Zamenjava |
|------------|-------------|
| `foundry model chat <a> "..."` | `foundry complete <a> "..."` |
| `model list --running` | `model list` |
| `model list --cached` | `cache list` |
| `model stats` | Skript za primerjalno testiranje in sistemska orodja |
| `model benchmark` | `samples/session03/benchmark_oss_models.py` |
| `model list --available` | `model list` |

Zaženite lokalno:
```powershell
python Workshop\scripts\lint_markdown_cli.py --verbose
```

Dejanje GitHub: `.github/workflows/markdown-cli-lint.yml` se zažene ob vsakem potisku in zahtevku za vključitev sprememb.

Izbirni kavelj pre-commit:
```bash
echo "python Workshop/scripts/lint_markdown_cli.py" > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```

## Hitra primerjalna tabela za prehod s CLI na SDK

| Opravilo | Enovrstični ukaz CLI | Enakovredno v (SDK za Python) SDK | Opombe |
|------|---------------|-------------------------|-------|
| Enkratni zagon modela (poziv) | `foundry complete qwen3-0.6b "Hello"` | Inicializirajte `FoundryLocalManager` z `Configuration`, uporabite `manager.catalog.get_model("qwen3-0.6b")`, prenesite/ga, pokličite `manager.start_web_service()`in nato uporabite `manager.urls[0] + "/v1"` | Vzorec za singleton v SDK 2.5.0 in izbirno spletno storitev |
| Prenos (predpomnilnik) modela | `foundry model download qwen2.5-0.5b` | `model = manager.catalog.get_model("qwen2.5-0.5b"); model.download()` | Razrešite model iz kataloga SDK |
| Seznam kataloga | `foundry model list` | `# use manager for each alias or maintain known list` | CLI združuje; SDK trenutno ustvari instanco za vsak vzdevek posebej |
| Seznam predpomnjenih modelov | `foundry cache list` | Z orodjem Foundry Local CLI preglejte prenesene modele | SDK 2.5.0 upravlja modele prek kataloga |
| Pridobitev URL-ja končne točke | (implicitno) | `manager.urls[0] + "/v1"` | Zahteva konfiguracijo izbirne spletne storitve |
| Ogrevanje modela | `foundry run <alias>` nato prvi poziv | `chat_once(alias, messages=[...])` (pripomoček) | Pripomočki poskrbijo za začetno ogrevanje ob hladni zakasnitvi |
| Merjenje zakasnitve | `python -m session03.benchmark_oss_models` | `import benchmark_oss_models` (ali nov skript za izvoz) | Za dosledne meritve raje uporabite skript |
| Ustavitev / odstranitev modela iz pomnilnika | `foundry model unload <alias>` | (Ni na voljo – znova zaženite storitev / postopek) | Običajno ni potrebno za potek delavnice |
| Pridobitev porabe žetonov | (ogled izhoda) | `resp.usage.total_tokens` | Na voljo, če zaledni sistem vrne objekt porabe |

## Izvoz primerjalnega preizkusa v Markdown

Uporabite skript `Workshop/scripts/export_benchmark_markdown.py` za izvedbo novega primerjalnega preizkusa (enaka logika kot pri `samples/session03/benchmark_oss_models.py`) in ustvarjanje tabele Markdown, primerne za GitHub, ter neobdelanega JSON-a.

### Primer

```powershell
python Workshop\scripts\export_benchmark_markdown.py --models "qwen2.5-0.5b,mistral-7b-v0.2" --prompt "Explain retrieval augmented generation briefly." --rounds 3 --output benchmark_report.md
```

Ustvarjene datoteke:
| Datoteka | Vsebina |
|------|----------|
| `benchmark_report.md` | Tabela Markdown in namigi za razlago |
| `benchmark_report.json` | Neobdelana matrika meritev (za primerjanje razlik / spremljanje trendov) |

Nastavite `BENCH_STREAM=1` v okolju, da vključite zakasnitev do prvega žetona, če je podprta.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->