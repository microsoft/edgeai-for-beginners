# Workshop-jegyzetfüzetek

> **Interaktív Jupyter-jegyzetfüzetek a gyakorlati Edge AI-tanuláshoz**
>
> Fokozatos, saját tempóban végezhető oktatóanyagok, amelyek az alapvető chatkiegészítésektől a fejlett többügynökös rendszerekig vezetnek a Microsoft Foundry Local és a kis nyelvi modellek használatával.

---

## 📖 Bevezetés

Üdvözlünk az **EdgeAI for Beginners Workshop Notebooks** gyűjteményében. Ezek az interaktív Jupyter-jegyzetfüzetek gyakorlati tanulási élményt nyújtanak, amelynek során valós időben írhatsz, futtathatsz és próbálhatsz ki Edge AI-kódot.

### Miért éppen Jupyter-jegyzetfüzetek?

A hagyományos oktatóanyagoktól eltérően ezek a jegyzetfüzetek a következőket kínálják:

- **Interaktív tanulás**: Futtasd a kódcellákat, és azonnal lásd az eredményeket
- **Kísérletezés**: Módosítsd a paramétereket, és figyeld meg valós időben a változásokat
- **Dokumentáció**: A soron belüli magyarázatok és Markdown-cellák végigvezetnek a fogalmakon
- **Reprodukálhatóság**: Teljes, működő példák, amelyekhez visszanyúlhatsz és amelyeket újra felhasználhatsz
- **Vizualizáció**: Tekintsd meg a teljesítménymutatókat, a beágyazásokat és az eredményeket a jegyzetfüzetben

### Mitől különlegesek ezek a jegyzetfüzetek?

Minden jegyzetfüzet a következő elvek szerint készült: **éles környezetben is alkalmazható bevált gyakorlatok**:

✅ **Átfogó hibakezelés** – Rugalmas visszaesés és informatív hibaüzenetek  
✅ **Típusjelzések és dokumentáció** – Átlátható függvényaláírások és docstringek  
✅ **Teljesítményfigyelés** – Tokenhasználat követése és késleltetésmérés  
✅ **Moduláris felépítés** – Újra felhasználható minták, amelyeket a saját projektjeidhez igazíthatsz  
✅ **Fokozatosan növekvő összetettség** – Szisztematikusan épít az előző alkalmak anyagára

---

## 🎯 Tanulási célok

### Fejlesztendő alapkészségek

A jegyzetfüzetek feldolgozása során elsajátítod a következőket:

1. **Helyi AI-szolgáltatások kezelése**
   - A Microsoft Foundry Local szolgáltatások konfigurálása és kezelése
   - A hardveredhez megfelelő modellek kiválasztása és betöltése
   - Az erőforrás-használat figyelése és a teljesítmény optimalizálása
   - A szolgáltatásfelderítés és az állapotellenőrzés kezelése

2. **AI-alkalmazások fejlesztése**
   - OpenAI-kompatibilis helyi chatkiegészítések megvalósítása
   - Streamelő felületek készítése a jobb felhasználói élményért
   - Hatékony promptok tervezése kis nyelvi modellekhez
   - Helyi modellek integrálása alkalmazásokba

3. **Visszakereséssel bővített generálás (RAG)**
   - Szemantikus keresés létrehozása vektorbeágyazásokkal
   - Az LLM-válaszok megalapozása szakterület-specifikus dokumentumokban
   - A RAG minőségének értékelése RAGAS-mérőszámokkal
   - Skálázás a prototípustól az éles környezetig

4. **Teljesítményoptimalizálás**
   - Több modell szisztematikus összehasonlító tesztelése
   - A késleltetés, az átviteli sebesség és az első tokenig eltelt idő mérése
   - Kis nyelvi modellek összehasonlítása nagy nyelvi modellekkel
   - Optimális modellek kiválasztása a teljesítmény és/a minőség közötti kompromisszumok alapján

5. **Többügynökös összehangolás**
   - Feladatspecifikus ügynökök tervezése
   - Az ügynökök memóriájának és kontextuskezelésének megvalósítása
   - Több ügynök összehangolása összetett munkafolyamatokban
   - Koordinátorminták kialakítása az ügynökök együttműködéséhez

6. **Intelligens modellirányítás**
   - Szándékfelismerés és mintázatillesztés megvalósítása
   - Lekérdezések automatikus irányítása a megfelelő modellekhez
   - Többlépéses folyamatok kialakítása (tervezés → végrehajtás → finomítás)
   - Skálázható, eszközként használt modellekre épülő architektúrák tervezése

---

## 🎓 Tanulási eredmények

### Mit fogsz létrehozni?

| Jegyzetfüzet | Eredmény | Bemutatott készségek | Nehézség |
|----------|-------------|---------------------|------------|
| **01. alkalom** | Streamelést támogató chatalkalmazás | Szolgáltatás beállítása, alapvető kiegészítések, streamelési felhasználói élmény | ⭐ Kezdő |
| **02. alkalom (RAG)** | RAG-folyamat értékeléssel | Beágyazások, szemantikus keresés, minőségi mérőszámok | ⭐⭐ Középhaladó |
| **02. alkalom (Értékelés)** | RAG-minőségértékelő | RAGAS-mérőszámok, szisztematikus értékelés | ⭐⭐ Középhaladó |
| **03. alkalom** | Többmodelles összehasonlító teszt | Teljesítménymérés, modellek összehasonlítása | ⭐⭐ Középhaladó |
| **04. alkalom** | Kis és nagy nyelvi modellek összehasonlítója | Kompromisszumok elemzése, optimalizálási stratégiák | ⭐⭐⭐ Haladó |
| **05. alkalom** | Többügynökös koordinátor | Ügynöktervezés, memória, koordináció | ⭐⭐⭐ Haladó |
| **06. alkalom (Útválasztó)** | Intelligens útválasztási rendszer | Szándékfelismerés, modellválasztás | ⭐⭐⭐ Haladó |
| **06. alkalom (Folyamat)** | Többlépéses folyamat | Tervezés/végrehajtás/finomítási munkafolyamatok | ⭐⭐⭐ Haladó |

### Kompetenciák fejlődése

```
Session 01 ────► Session 02 ────► Session 03 ────► Session 04 ────► Session 05-06
   Basic            RAG             Benchmarking      Comparison      Multi-Agent
   Chat             Systems         & Performance     & Optimization  Orchestration
   
Foundation    │   Intermediate   │   Advanced       │   Expert
──────────────┴──────────────────┴──────────────────┴──────────────►
```

---

## 📅 Workshopprogram

### 🚀 Félnapos workshop (3,5 óra)

**Ideális: csapatképzésekhez, hackathonokhoz, konferencia-workshopokhoz**

| Időpont | Időtartam | Alkalom | Témák | Tevékenységek |
|------|----------|---------|--------|------------|
| **0:00** | 30 perc | Beállítás és bevezetés | Környezet beállítása, Foundry Local telepítése | Függőségek telepítése, a beállítás ellenőrzése |
| **0:30** | 30 perc | 01. alkalom | Alapvető chatkiegészítések, streamelés | Jegyzetfüzet futtatása, promptok módosítása |
| **1:00** | 45 perc | 02. alkalom | RAG-folyamat, beágyazások, értékelés | RAG-rendszer készítése, lekérdezések tesztelése |
| **1:45** | 15 perc | Szünet | ☕ Kávé és kérdések | — |
| **2:00** | 30 perc | 03. alkalom | Több modell összehasonlító tesztelése | Legalább 3 modell összehasonlítása |
| **2:30** | 30 perc | 04. alkalom | Kis és nagy nyelvi modellek közötti kompromisszumok | Teljesítmény elemzése/minőség |
| **3:00** | 30 perc | 05–06. alkalom | Többügynökös rendszerek és útválasztás | Fejlett minták felfedezése |

**Eredmény**: A résztvevők 6 működő Edge AI-alkalmazással és éles környezetben alkalmazható kódmintákkal távoznak.

---

### 🎓 Egész napos workshop (6 óra)

**Ideális: elmélyült képzésekhez, intenzív tanfolyamokhoz, egyetemi kurzusokhoz**

| Időpont | Időtartam | Alkalom | Témák | Tevékenységek |
|------|----------|---------|--------|------------|
| **0:00** | 45 perc | Beállítás és elmélet | Környezet beállítása, az Edge AI alapjai | Telepítés, ellenőrzés, felhasználási esetek megbeszélése |
| **0:45** | 45 perc | 01. alkalom | A chatkiegészítések részletes áttekintése | Alapvető és streamelő chat megvalósítása |
| **1:30** | 30 perc | Szünet | ☕ Kávé és kapcsolatépítés | — |
| **2:00** | 60 perc | 02. alkalom (Mindkettő) | RAG-folyamat és RAGAS-értékelés | Teljes RAG-rendszer felépítése |
| **3:00** | 30 perc | 1. gyakorlati labor | Egyedi RAG a saját szakterületedhez | Alkalmazás saját dokumentumokra |
| **3:30** | 30 perc | Ebéd | 🍽️ | — |
| **4:00** | 45 perc | 03. alkalom | Összehasonlító tesztelési módszertan | Szisztematikus modell-összehasonlítás |
| **4:45** | 45 perc | 04. alkalom | Optimalizálási stratégiák | Kis és nagy nyelvi modellek elemzése |
| **5:30** | 60 perc | 05–06. alkalom | Fejlett összehangolás | Többügynökös rendszerek, útválasztás |
| **6:30** | 30 perc | 2. gyakorlati labor | Egyedi ügynökrendszer létrehozása | Saját koordinátor megtervezése |

**Eredmény**: Az Edge AI-minták mélyreható megértése, valamint 2 egyedi projekt.

---

### 📚 Önálló ütemű tanulás (2 hét)

**Ideális: egyéni tanulóknak, online kurzusokhoz, önálló tanuláshoz**

#### 1. hét: Alapok (6 óra)

| Nap | Fókusz | Időtartam | Jegyzetfüzetek | Házi feladat |
|-----|-------|----------|-----------|----------|
| **Hétfő** | Beállítás és alapok | 1,5 óra | 01. alkalom | Promptok módosítása, streamelés tesztelése |
| **Szerda** | A RAG alapjai | 2 óra | 02. alkalom (mindkettő) | Saját dokumentumok hozzáadása |
| **Péntek** | Összehasonlító tesztelés | 1,5 óra | 03. alkalom | További modellek összehasonlítása |
| **Szombat** | Ismétlés és gyakorlás | 1 óra | Az 1. hét összes anyaga | Feladatok elvégzése, hibakeresés |

#### 2. hét: Haladó témák (5 óra)

| Nap | Fókusz | Időtartam | Jegyzetfüzetek | Házi feladat |
|-----|-------|----------|-----------|----------|
| **Hétfő** | Optimalizálás | 1,5 óra | 04. alkalom | A kompromisszumok dokumentálása |
| **Szerda** | Többügynökös rendszerek | 2 óra | 05. alkalom | Egyedi ügynökök tervezése |
| **Péntek** | Intelligens útválasztás | 1,5 óra | 06. alkalom (mindkettő) | Útválasztási logika kialakítása |
| **Szombat** | Záróprojekt | 2 óra | Integráció | Több minta kombinálása |

**Eredmény**: Az Edge AI-minták magabiztos alkalmazása és egy portfólióprojekt.

---

## 📔 A jegyzetfüzetek leírása

### 📘 01. alkalom: Chatindítás
**Fájl**: `session01_chat_bootstrap.ipynb`  
**Időtartam**: 20–30 perc  
**Előfeltételek**: Nincs  
**Nehézség**: ⭐ Kezdő

**Amit megtanulsz**:
- A Foundry Local Python SDK telepítése és konfigurálása
- Használat `FoundryLocalManager` automatikus szolgáltatásfelderítéshez
- Alapvető chatkiegészítések megvalósítása OpenAI-kompatibilis API-val
- Streamelő válaszok létrehozása a jobb felhasználói élményért
- Hibák és a szolgáltatás elérhetetlenségének rugalmas kezelése

**Kulcsfogalmak**: Szolgáltatáskezelés, chatkiegészítések, streamelés, hibakezelés

**Amit elkészítesz**: Interaktív chatalkalmazás streamelési támogatással

---

### 📗 02. alkalom: RAG-folyamat
**Fájl**: `session02_rag_pipeline.ipynb`  
**Időtartam**: 30–45 perc  
**Előfeltételek**: 01. alkalom  
**Nehézség**: ⭐⭐ Középhaladó

**Amit megtanulsz**:
- A visszakereséssel bővített generálás megvalósítása (RAG) minta
- Vektorbeágyazások létrehozása a sentence-transformers használatával
- Szemantikus keresés kialakítása koszinuszhasonlósággal
- Az LLM-válaszok megalapozása szakterületi dokumentumokkal
- Opcionális függőségek kezelése importvédelmekkel

**Kulcsfogalmak**: RAG-architektúra, beágyazások, szemantikus keresés, vektorhasonlóság

**Amit elkészítesz**: Dokumentumokon alapuló kérdés-válasz rendszer

---

### 📗 02. alkalom: RAG-értékelés RAGAS használatával
**Fájl**: `session02_rag_eval_ragas.ipynb`  
**Időtartam**: 30–45 perc  
**Előfeltételek**: 02. alkalom: RAG-folyamat  
**Nehézség**: ⭐⭐ Középhaladó

**Amit megtanulsz**:
- A RAG minőségének értékelése iparági szabványnak számító mérőszámokkal
- A kontextus relevanciájának, a válasz relevanciájának és a hűségnek a mérése
- A RAGAS-keretrendszer használata szisztematikus értékeléshez
- A RAG minőségi problémáinak azonosítása és javítása
- Értékelési adathalmazok létrehozása a saját szakterületedhez

**Kulcsfogalmak**: RAG-értékelés, RAGAS-mérőszámok, minőségmérés, szisztematikus tesztelés

**Amit elkészítesz**: RAG-minőségértékelési keretrendszer

---

### 📙 03. alkalom: Nyílt forráskódú modellek összehasonlító tesztelése
**Fájl**: `session03_benchmark_oss_models.ipynb`  
**Időtartam**: 30–45 perc  
**Előfeltételek**: 01. alkalom  
**Nehézség**: ⭐⭐ Középhaladó

**Amit megtanulsz**:
- Több modell szisztematikus összehasonlító tesztelése
- A késleltetés, az átviteli sebesség és az első tokenig eltelt idő mérése
- Rugalmas visszaesés megvalósítása modellekkel kapcsolatos hibák esetén
- Teljesítmény összehasonlítása különböző modellcsaládok között
- Az összehasonlító tesztek eredményeinek vizualizálása és elemzése

**Kulcsfogalmak**: Teljesítménytesztelés, késleltetésmérés, modellek összehasonlítása, statisztikai elemzés

**Amit elkészítesz**: Többmodelles összehasonlító tesztcsomag

---

### 📙 04. alkalom: Modell-összehasonlítás (Kis és nagy nyelvi modellek)
**Fájl**: `session04_model_compare.ipynb`  
**Időtartam**: 30–45 perc  
**Előfeltételek**: 01. és 03. alkalom  
**Nehézség**: ⭐⭐⭐ Haladó

**Amit megtanulsz**:
- Kis nyelvi modellek összehasonlítása nagy nyelvi modellekkel
- A teljesítmény és a minőség közötti kompromisszumok elemzése
- Az eszközön futtathatóság szempontjából fontos mérőszámok mérése
- Optimális modellek kiválasztása a telepítési korlátok figyelembevételével
- A modellválasztási szempontok dokumentálása

**Kulcsfogalmak**: Modellválasztás, kompromisszumok elemzése, optimalizálási stratégiák, telepítés tervezése

**Amit elkészítesz**: Kis és nagy nyelvi modellek összehasonlítására szolgáló keretrendszer

---

### 📕 05. alkalom: Többügynökös koordinátor
**Fájl**: `session05_agents_orchestrator.ipynb`  
**Időtartam**: 45–60 perc  
**Előfeltételek**: 01–02. alkalom  
**Nehézség**: ⭐⭐⭐ Haladó

**Amit megtanulsz**:
- Feladatspecifikus ügynökök tervezése
- Az ügynökök memóriájának és kontextuskezelésének megvalósítása
- Koordinátorminták kialakítása az ügynökök együttműködéséhez
- Az ügynökök közötti kommunikáció és átadás kezelése
- A többügynökös rendszer teljesítményének figyelése

**Kulcsfogalmak**: Ügynökarchitektúra, koordinátorminták, memóriakezelés, ügynökök összehangolása

**Amit elkészítesz**: Többügynökös rendszer koordinátorral és specializált ügynökökkel

---

### 📕 06. alkalom: Modellútválasztó
**Fájl**: `session06_models_router.ipynb`  
**Időtartam**: 30–45 perc  
**Előfeltételek**: 01. és 03. alkalom  
**Nehézség**: ⭐⭐⭐ Haladó

**Amit megtanulsz**:
- Szándékfelismerés és mintázatillesztés megvalósítása
- Kulcsszóalapú modellútválasztás kialakítása
- Lekérdezések automatikus irányítása a megfelelő modellekhez
- Többmodelles nyilvántartások konfigurálása
- Az útválasztási döntések és a teljesítmény figyelése

**Kulcsfogalmak**: Szándékfelismerés, modellútválasztás, mintázatillesztés, intelligens kiválasztás

**Amit elkészítesz**: Intelligens modellútválasztó rendszer

---

### 📕 06. alkalom: Többlépéses folyamat
**Fájl**: `session06_models_pipeline.ipynb`  
**Időtartam**: 30–45 perc  
**Előfeltételek**: 01. alkalom, 06. alkalom: Útválasztó  
**Nehézség**: ⭐⭐⭐ Haladó

**Amit megtanulsz**:
- Többlépéses AI-folyamatok kialakítása (tervezés → végrehajtás → finomítás)
- Útválasztó integrálása az intelligens modellválasztáshoz
- Folyamathibák kezelése és helyreállítás megvalósítása
- A folyamat teljesítményének és lépéseinek figyelése
- Skálázható, eszközként használt modellekre épülő architektúrák tervezése

**Kulcsfogalmak**: Folyamatarchitektúra, többlépcsős feldolgozás, hibakezelés, skálázhatósági minták

**Amit elkészítesz**: Többlépéses, intelligens útválasztást alkalmazó folyamat

---

## 🚀 Első lépések

### Előfeltételek

**Rendszerkövetelmények**:
- **Operációs rendszer**: Windows 10/11, macOS 11+ vagy Linux (Ubuntu 20.04+)
- **RAM**: legalább 8 GB, ajánlott 16 GB vagy több
- **Tárhely**: legalább 10 GB szabad hely a modellek számára
- **Hardver**: AVX2-t támogató CPU; GPU (CUDA, Qualcomm NPU) opcionális

**Szoftverkövetelmények**:
- **Python 3.11+** pippel
- **Jupyter Notebook** vagy **VS Code** Jupyter-bővítménnyel
- **Microsoft Foundry Local** telepítve és konfigurálva
- **Git** (a repository klónozásához)

### Telepítési lépések

#### 1. A Foundry Local telepítése

**Windows**:
```cmd
winget install Microsoft.FoundryLocal
```

**macOS**:
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**A telepítés ellenőrzése**:
```bash
foundry --version
```

#### 2. A Python-környezet beállítása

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

#### 3. A Foundry Local elindítása

```bash
# Load a model (auto-downloads if needed)
foundry run phi-4-mini

# Verify service is running
foundry server status
```

#### 4. A Jupyter indítása

```bash
# Start Jupyter Notebook
jupyter notebook notebooks/

# Or use VS Code with Jupyter extension
code notebooks/
```

### Gyors ellenőrzés

A beállítás ellenőrzéséhez futtasd ezt egy Python-cellában:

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

**Várt kimenet**: Üdvözlő válasz a helyi modelltől.

---

## 📝 A workshop bevált gyakorlatai

### Oktatóknak

**A workshop előtt**:
- ✅ Küldd el a telepítési útmutatót 1 héttel korábban
- ✅ Teszteld az összes notebookot a célhardveren
- ✅ Készíts hibaelhárítási útmutatót a gyakori problémákhoz
- ✅ Készíts elő tartalék modelleket (phi-3.5-mini, ha a phi-4-mini nem működik)
- ✅ Hozz létre közös csevegőcsatornát a kérdésekhez

**A workshop alatt**:
- ✅ Kezdj egy gyors környezet-ellenőrzéssel (5 perc)
- ✅ Azonnal oszd meg a hibaelhárítási forrásokat
- ✅ Bátorítsd a kísérletezést és a módosításokat
- ✅ Használd ki tudatosan a szüneteket (minden 2. alkalom után)
- ✅ Legyenek elérhetők oktatási asszisztensek az egyéni segítségnyújtáshoz

**A workshop után**:
- ✅ Oszd meg a teljes, működő notebookokat és megoldásokat
- ✅ Adj meg további forrásokra mutató hivatkozásokat
- ✅ Készíts visszajelzési kérdőívet a fejlődés érdekében
- ✅ Tarts fogadóórát az utólagos kérdések megválaszolására

### Tanulóknak

**Hozd ki a legtöbbet a tanulásból**:
- ✅ Fejezd be a beállítást a workshop kezdete előtt
- ✅ Futtass le minden kódcellát saját magad (ne csak olvasd őket)
- ✅ Kísérletezz a paraméterekkel és az utasításokkal
- ✅ Jegyezd fel a felismeréseidet és a buktatókat
- ✅ Kérdezz, ha elakadsz (valószínűleg másokban is felmerült ugyanez a kérdés)

**Gyakori elkerülendő buktatók**:
- ❌ A cellák végrehajtási sorrendjének kihagyása (futtasd őket sorban)
- ❌ A hibaüzenetek figyelmes elolvasásának elmulasztása
- ❌ Átrohanás az anyagon a megértés nélkül
- ❌ A Markdown-magyarázatok figyelmen kívül hagyása
- ❌ A módosított notebookok mentésének elmulasztása

**Hibakeresési tippek**:
1. **A szolgáltatás nem fut**: Ellenőrizd `foundry server status`
2. **Importálási hibák**: Ellenőrizd, hogy aktiválva van-e a virtuális környezet
3. **A modell nem található**: Futtasd `foundry model list` a betöltött modellek listázásához
4. **Lassú teljesítmény**: Ellenőrizd a RAM-használatot, és zárj be más alkalmazásokat
5. **Váratlan eredmények**: Indítsd újra a kernelt, majd futtasd az összes cellát az elejétől

---

## 🔗 További források

### A workshop anyagai

- **[A workshop fő útmutatója](../Readme.md)** - Áttekintés, tanulási célok, karrierlehetőségek
- **[Python-példák](../../../../Workshop/samples)** - Az egyes alkalmakhoz tartozó Python-szkriptek
- **[Alkalom-útmutatók](../../../../Workshop)** - Részletes Markdown-útmutatók (Session01-06)
- **[Szkriptek](../../../../Workshop/scripts)** - Ellenőrzési és tesztelési segédprogramok
- **[Hibaelhárítás](./TROUBLESHOOTING.md)** - Gyakori problémák és megoldások
- **[Gyors kezdés](./quickstart.md)** - Gyorsított útmutató az induláshoz

### Dokumentáció

- **[Foundry Local dokumentáció](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)** - Hivatalos Microsoft-dokumentáció
- **[OpenAI Python SDK](https://github.com/openai/openai-python)** - Az OpenAI SDK referenciája
- **[Sentence Transformers](https://www.sbert.net/)** - Beágyazási modellek dokumentációja
- **[RAGAS-keretrendszer](https://docs.ragas.io/)** - RAG-értékelési metrikák

### Közösség

- **[GitHub-beszélgetések](https://github.com/microsoft/edgeai-for-beginners/discussions)** - Tegyél fel kérdéseket, és oszd meg a projektjeidet
- **[Azure AI Foundry Discord](https://discord.com/invite/ByRwuEEgH4)** - Valós idejű közösségi támogatás
- **[Stack Overflow](https://stackoverflow.com/questions/tagged/foundry-local)** - Technikai kérdések és válaszok

---

## 🎯 Ajánlott tanulási útvonalak

### Kezdő útvonal (Kezdd itt)

1. **01. alkalom** - Csevegés alapjai
2. **02. alkalom** - RAG-folyamat
3. **03. alkalom** - Modellek összehasonlító tesztelése

**Idő**: ~2 óra | **Fókusz**: Alapvető minták

---

### Középhaladó útvonal

1. Végezd el a kezdő útvonalat
2. **02. alkalom** - RAG-értékelés
3. **04. alkalom** - Modellek összehasonlítása

**Idő**: ~4 óra | **Fókusz**: Minőség és optimalizálás

---

### Haladó útvonal (Teljes workshop)

1. Végezd el a középhaladó útvonalat
2. **05. alkalom** - Többügynökös vezénylő
3. **06. alkalom** - Modell-útválasztó
4. **06. alkalom** - Többlépéses folyamat

**Idő**: ~6 óra | **Fókusz**: Éles környezetre jellemző minták

---

### Egyéni projekt útvonal

1. Végezd el a kezdő útvonalat (01–03. alkalom)
2. Válassz EGY haladó alkalmat a célod alapján:
   - **RAG-alkalmazás készítése?** → 02. alkalom: értékelés
   - **Teljesítmény optimalizálása?** → 04. alkalom: összehasonlítás
   - **Összetett munkafolyamatok?** → 05. alkalom: vezénylő
   - **Skálázható architektúra?** → 06. alkalom: útválasztó + folyamat

**Idő**: ~3 óra | **Fókusz**: Projekt-specifikus készségek

---

## 📊 Sikermutatók

Kövesd a haladásodat ezekkel a mérföldkövekkel:

- [ ] **A beállítás kész** - A Foundry Local fut, minden függőség telepítve
- [ ] **Első csevegés** - Az 01. alkalom befejezve, a folyamatos csevegés működik
- [ ] **A RAG elkészült** - A 02. alkalom befejezve, a dokumentumokon alapuló kérdés-válasz rendszer működik
- [ ] **A modellek összehasonlító tesztelése kész** - A 03. alkalom befejezve, a teljesítményadatok összegyűjtve
- [ ] **Az átváltások elemzése kész** - A 04. alkalom befejezve, a modellválasztási szempontok dokumentálva
- [ ] **Az ügynökök vezénylése kész** - Az 05. alkalom befejezve, a többügynökös rendszer működik
- [ ] **Az útválasztás megvalósítva** - A 06. alkalom befejezve, az intelligens modellválasztás működik
- [ ] **Egyéni projekt** - A workshop mintáinak alkalmazása a saját felhasználási esetedre

---

## 🤝 Közreműködés

Hibát találtál, vagy van javaslatod? Örömmel fogadjuk a közreműködéseket!

- **Hibák jelentése**: [GitHub-problémák](https://github.com/microsoft/edgeai-for-beginners/issues)
- **Fejlesztési javaslatok**: [GitHub-beszélgetések](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **PR-ek beküldése**: Kövesd a [Közreműködési irányelveket](../../AGENTS.md)

---

## 📄 Licenc

Ez a workshop a [EdgeAI for Beginners](https://github.com/microsoft/edgeai-for-beginners) repository része, és a [MIT License](../../../../LICENSE).

---

**Készen állsz éles környezetben használható Edge AI-alkalmazások készítésére?**  
**Kezdd ezzel: [01. alkalom: Csevegés alapjai](./session01_chat_bootstrap.ipynb) →**

---

*Utolsó frissítés: 2025. október 8. | Workshop-verzió: 2.0*

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->