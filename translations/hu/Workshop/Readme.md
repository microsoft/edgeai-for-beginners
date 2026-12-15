# EdgeAI kezdőknek – workshop

> **Gyakorlati tanulási útvonal éles használatra kész Edge AI-alkalmazások készítéséhez**
>
> Sajátítsd el a helyi AI-telepítést a Microsoft Foundry Local használatával, az első chat completiontől a többügynökös összehangolásig, 6 fokozatos alkalmon keresztül.

---

## 🎯 Bevezetés

Üdvözlünk az **EdgeAI kezdőknek szóló workshopon** – gyakorlati, kézzelfogható útmutatónkon, amely megtanít intelligens alkalmazásokat készíteni, amelyek teljes egészében helyi hardveren futnak. Ez a workshop a Microsoft Foundry Local és a kis nyelvi modellek (SLM-ek).

### Miért érdemes részt venni ezen a workshopon?

**Elérkezett az Edge AI forradalma**

Világszerte a szervezetek három fontos okból térnek át a felhőfüggő AI-ról az élszámítástechnikára:

1. **Adatvédelem és megfelelőség** – Bizalmas adatok helyi feldolgozása felhőbe továbbítás nélkül (HIPAA, GDPR, pénzügyi szabályozások)
2. **Teljesítmény** – A hálózati késleltetés megszüntetése (50–500 ms helyben, szemben a felhő oda-vissza 500–2000 ms-os késleltetésével)
3. **Költségszabályozás** – A tokenenkénti API-költségek kiküszöbölése és skálázás felhőköltségek nélkül

**Az Edge AI azonban más**

Az AI helyszíni futtatásához új készségekre van szükség:
- Modellek kiválasztása és optimalizálása az erőforrás-korlátok figyelembevételével
- Helyi szolgáltatások kezelése és hardveres gyorsítás
- Prompttervezés kisebb modellekhez
- Éles telepítési minták peremhálózati eszközökhöz

**Ezeket a készségeket sajátíthatod el ezen a workshopon**

Hat célzott alkalom során az egyszerű helyi chatpéldától eljutsz a modellek összehasonlításáig, a visszakeresésig és a többügynökös mintákig. A beállításaid és a rendelkezésre álló idő alapján válaszd ki az opcionális gyakorlatokat.

---

## 📚 Tanulási célok

A workshop elvégzése után képes leszel:

### Alapkompetenciák
1. **Helyi AI-szolgáltatások telepítése és kezelése**
   - A Microsoft Foundry Local telepítése és konfigurálása
   - Megfelelő modellek kiválasztása peremhálózati telepítéshez
   - A modellek életciklusának kezelése (letöltés, betöltés, gyorsítótárazás)
   - Az erőforrás-használat figyelése és a teljesítmény optimalizálása

2. **AI-alapú alkalmazások készítése**
   - OpenAI-kompatibilis chat completionök helyi megvalósítása
   - Hatékony promptok tervezése kis nyelvi modellekhez
   - Folyamatosan érkező válaszok kezelése a jobb felhasználói élményért
   - Helyi modellek integrálása meglévő alkalmazásokba

3. **RAG-rendszerek létrehozása (Retrieval Augmented Generation) rendszerek**
   - Szemantikus keresés készítése beágyazásokkal
   - LLM-válaszok megalapozása szakterület-specifikus tudással
   - A RAG minőségének értékelése iparági szabványú mérőszámokkal
   - Skálázás a prototípustól az éles használatig

4. **Modellteljesítmény optimalizálása**
   - Több modell összehasonlító teljesítménymérése a felhasználási esetedhez
   - Késleltetés, áteresztőképesség és az első tokenig eltelt idő mérése
   - Optimális modellek kiválasztása sebesség/és minőség közötti kompromisszumok alapján
   - Az SLM-ek és LLM-ek közötti kompromisszumok összehasonlítása valós helyzetekben

5. **Többügynökös rendszerek összehangolása**
   - Feladatspecifikus ügynökök megtervezése
   - Ügynökmemória és kontextuskezelés megvalósítása
   - Ügynökök összehangolása összetett munkafolyamatokban
   - Kérések intelligens irányítása több modell között

6. **Éles használatra kész megoldások telepítése**
   - Hibakezelés és újrapróbálkozási logika megvalósítása
   - A tokenhasználat és a rendszererőforrások figyelése
   - Skálázható architektúrák készítése a modell-eszközként mintával
   - Átállási útvonalak megtervezése a peremhálózattól a hibrid megoldásokig (peremhálózat + felhő)

---

## 🎓 Tanulási eredmények

### Amit elkészítesz

A workshop végére a következőket fogod elkészíteni:

| Alkalom | Eredmény | Bemutatott készségek |
|---------|-------------|---------------------|
| **1** | Chatalkalmazás folyamatos válaszadással | Szolgáltatás beállítása, alapvető completionök, folyamatos válaszadás UX-e |
| **2** | RAG-rendszer kiértékeléssel | Beágyazások, szemantikus keresés, minőségi mérőszámok |
| **3** | Többmodelles teljesítménymérő-csomag | Teljesítménymérés, modellek összehasonlítása |
| **4** | SLM- és LLM-összehasonlító | Kompromisszumok elemzése, optimalizálási stratégiák |
| **5** | Többügynökös koordinátor | Ügynöktervezés, memóriakezelés, összehangolás |
| **6** | Intelligens útválasztási rendszer | Szándékfelismerés, modellválasztás, skálázhatóság |

### Kompetenciamátrix

| Készségszint | 1–2. alkalom | 3–4. alkalom | 5–6. alkalom |
|-------------|-------------|-------------|-------------|
| **Kezdő** | ✅ Beállítás és alapok | ⚠️ Kihívást jelenthet | ❌ Túl haladó |
| **Középhaladó** | ✅ Gyors áttekintés | ✅ Alapvető tananyag | ⚠️ További kihívások |
| **Haladó** | ✅ Könnyedén teljesíthető | ✅ Finomhangolás | ✅ Éles használati minták |

### A karrieredben hasznosítható készségek

**A workshop után felkészült leszel arra, hogy:**

✅ **Adatvédelem-központú alkalmazásokat készíts**
- Egészségügyi alkalmazások, amelyek PHI-adatokat kezelnek/PII-adatok helyben
- Megfelelőségi követelményeknek megfelelő pénzügyi szolgáltatások
- Adatszuverenitási igényű kormányzati rendszerek

✅ **Peremhálózati környezetekre optimalizálj**
- Korlátozott erőforrású IoT-eszközök
- Offline működésre optimalizált mobilalkalmazások
- Kis késleltetésű, valós idejű rendszerek

✅ **Intelligens architektúrákat tervezz**
- Összetett munkafolyamatokhoz készült többügynökös rendszerek
- Hibrid peremhálózati és felhőtelepítések
- Költségoptimalizált AI-infrastruktúra

✅ **Vezesd az Edge AI-kezdeményezéseket**
- Projektek Edge AI-megvalósíthatóságának értékelése
- Megfelelő modellek és keretrendszerek kiválasztása
- Skálázható helyi AI-megoldások tervezése

---

## 🗺️ A workshop felépítése

### Az alkalmak áttekintése (6 alkalom × 30 perc = 3 óra)

| Alkalom | Téma | Fókusz | Időtartam |
|---------|-------|-------|----------|
| **1** | Kezdő lépések a Foundry Local használatával | Telepítés, ellenőrzés, első completionök | 30 perc |
| **2** | AI-megoldások készítése RAG-gal | Prompttervezés, beágyazások, kiértékelés | 30 perc |
| **3** | Nyílt forráskódú modellek | Modellek felfedezése, teljesítménymérés, kiválasztás | 30 perc |
| **4** | Élvonalbeli modellek | SLM és LLM, optimalizálás, keretrendszerek | 30 perc |
| **5** | AI-alapú ügynökök | Ügynöktervezés, összehangolás, memória | 30 perc |
| **6** | Modellek eszközként | Útválasztás, láncolás, skálázási stratégiák | 30 perc |

---

## 🚀 Gyors kezdés

### Előfeltételek

**Rendszerkövetelmények:**
- **Operációs rendszer**: Windows 10/11, macOS 11+ vagy Linux (Ubuntu 20.04+)
- **RAM**: Legalább 8 GB, 16 GB vagy több ajánlott
- **Tárhely**: Legalább 10 GB szabad hely a modellek számára
- **CPU**: Modern processzor AVX2-támogatással
- **GPU** (opcionális): gyorsításhoz CUDA-kompatibilis vagy Qualcomm NPU

**Szoftverkövetelmények:**
- **Python 3.11+** ([Letöltés](https://www.python.org/downloads/))
- **Microsoft Foundry Local** ([Telepítési útmutató](#1-install-foundry-local))
- **Git** ([Letöltés](https://git-scm.com/downloads))
- **Visual Studio Code** (ajánlott) ([Letöltés](https://code.visualstudio.com/))

### Beállítás 3 lépésben

#### 1. A Foundry Local telepítése

**Windows:**
```powershell
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Telepítés ellenőrzése:**
```bash
foundry --version
foundry server status
```

**Ehhez a példához indítsd el a Foundry Local szolgáltatást egy explicit porttal**

```bash
# Choose a port for this example; Foundry Local may otherwise use a dynamic port.
foundry server start --port 58123

# Or use a different port
foundry server start --port 58000
```

**Ellenőrizd, hogy működik-e:**
```bash
# Check service status
foundry server status

# Test the endpoint
curl http://127.0.0.1:58123/v1/models
```
**Elérhető modellek keresése**
Ha meg szeretnéd nézni, mely modellek érhetők el a Foundry Local-példányodban, lekérdezheted a modellek végpontját:

```bash
# cmd/bash/powershell
foundry model list
```

Webes végpont használata 

```bash
# Windows PowerShell
powershell -Command "Invoke-RestMethod -Uri 'http://127.0.0.1:58123/v1/models' -Method Get"

# Or using curl (if available)
curl http://127.0.0.1:58123/v1/models
```

#### 2. A tárház klónozása és a függőségek telepítése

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

#### 3. Az első példa futtatása

```bash
# Start Foundry Local and load a model
foundry run phi-4-mini

# Run the chat bootstrap sample
cd samples
python -m session01.chat_bootstrap "What is edge AI?"
```

**✅ Siker!** Folyamatosan érkező választ kell látnod az Edge AI-ról.

---

## 📦 Workshop-erőforrások

### Python-példák

Fokozatosan felépített gyakorlati példák, amelyek bemutatják az egyes fogalmakat:

| Alkalom | Példa | Leírás | Futási idő |
|---------|--------|-------------|----------|
| 1 | [`chat_bootstrap.py`](../../../Workshop/samples/session01/chat_bootstrap.py) | Alapvető és folyamatos válaszadású chat | ~30 mp |
| 2 | [`rag_pipeline.py`](../../../Workshop/samples/session02/rag_pipeline.py) | RAG beágyazásokkal | ~45 mp |
| 2 | [`rag_eval_ragas.py`](../../../Workshop/samples/session02/rag_eval_ragas.py) | RAG-minőség kiértékelése | ~60 mp |
| 3 | [`benchmark_oss_models.py`](../../../Workshop/samples/session03/benchmark_oss_models.py) | Több modell teljesítményének mérése | ~2–3 perc |
| 4 | [`model_compare.py`](../../../Workshop/samples/session04/model_compare.py) | SLM és LLM összehasonlítása | ~45 mp |
| 5 | [`agents_orchestrator.py`](../../../Workshop/samples/session05/agents_orchestrator.py) | Többügynökös rendszer | ~60 mp |
| 6 | [`models_router.py`](../../../Workshop/samples/session06/models_router.py) | Szándékalapú útválasztás | ~45 mp |
| 6 | [`models_pipeline.py`](../../../Workshop/samples/session06/models_pipeline.py) | Többlépéses folyamat | ~60 mp |

### Jupyter-jegyzetfüzetek

Interaktív felfedezés magyarázatokkal és vizualizációkkal:

| Alkalom | Jegyzetfüzet | Leírás | Nehézségi szint |
|---------|----------|-------------|------------|
| 1 | [`session01_chat_bootstrap.ipynb`](./notebooks/session01_chat_bootstrap.ipynb) | Alapvető chat és folyamatos válaszadás | ⭐ Kezdő |
| 2 | [`session02_rag_pipeline.ipynb`](./notebooks/session02_rag_pipeline.ipynb) | RAG-rendszer készítése | ⭐⭐ Középhaladó |
| 2 | [`session02_rag_eval_ragas.ipynb`](./notebooks/session02_rag_eval_ragas.ipynb) | RAG minőségének kiértékelése | ⭐⭐ Középhaladó |
| 3 | [`session03_benchmark_oss_models.ipynb`](./notebooks/session03_benchmark_oss_models.ipynb) | Modellek teljesítményének mérése | ⭐⭐ Középhaladó |
| 4 | [`session04_model_compare.ipynb`](./notebooks/session04_model_compare.ipynb) | Modellek összehasonlítása | ⭐⭐ Középhaladó |
| 5 | [`session05_agents_orchestrator.ipynb`](./notebooks/session05_agents_orchestrator.ipynb) | Ügynökök összehangolása | ⭐⭐⭐ Haladó |
| 6 | [`session06_models_router.ipynb`](./notebooks/session06_models_router.ipynb) | Szándékalapú útválasztás | ⭐⭐⭐ Haladó |
| 6 | [`session06_models_pipeline.ipynb`](./notebooks/session06_models_pipeline.ipynb) | Folyamatok összehangolása | ⭐⭐⭐ Haladó |

### Dokumentáció

Átfogó útmutatók és referenciák:

| Dokumentum | Leírás | Mikor használd |
|----------|-------------|----------|
| [QUICK_START.md](./QUICK_START.md) | Gyorsított beállítási útmutató | Ha a nulláról indulsz |
| [QUICK_REFERENCE.md](./QUICK_REFERENCE.md) | Parancs- és API-puskázó | Ha gyors válaszokra van szükséged |
| [FOUNDRY_SDK_QUICKREF.md](./FOUNDRY_SDK_QUICKREF.md) | SDK-minták és példák | Kódíráshoz |
| [ENV_CONFIGURATION.md](./ENV_CONFIGURATION.md) | Környezeti változók útmutatója | Példák konfigurálásához |
| [notebooks/TROUBLESHOOTING.md](./notebooks/TROUBLESHOOTING.md) | Gyakori problémák és megoldásuk | Hibakereséshez |

---

## 🎓 Javasolt tanulási útvonalak

### Kezdőknek (3–4 óra)
1. ✅ 1. alkalom: Kezdő lépések (összpontosíts a beállításokra és az alapvető chatre)
2. ✅ 2. alkalom: A RAG alapjai (kezdetben hagyd ki a kiértékelést)
3. ✅ 3. alkalom: Egyszerű teljesítménymérés (csak 2 modellel)
4. ⏭️ Egyelőre hagyd ki a 4–6. alkalmat
5. 🔄 Térj vissza a 4–6. alkalomra, miután elkészítetted az első alkalmazásodat

### Középhaladó fejlesztőknek (3 óra)
1. ⚡ 1. alkalom: A beállítás gyors ellenőrzése
2. ✅ 2. alkalom: Teljes RAG-folyamat kiértékeléssel
3. ✅ 3. alkalom: Teljes teljesítménymérő-csomag
4. ✅ 4. alkalom: Modelloptimalizálás
5. ✅ 5–6. alkalom: Összpontosíts az architekturális mintákra

### Haladó szakembereknek (2–3 óra)
1. ⚡ 1–3. alkalom: Gyors áttekintés és ellenőrzés
2. ✅ 4. alkalom: Optimalizálás részletesen
3. ✅ 5. alkalom: Többügynökös architektúra
4. ✅ 6. alkalom: Éles használati minták és skálázás
5. 🚀 Továbbfejlesztés: Készíts egyéni útválasztási logikát és hibrid telepítéseket

---

## Workshop-alkalmak csomagja (Célzott, 30 perces laborok)

Ha a tömörített, 6 alkalmas workshopformátumot követed, használd ezeket a külön útmutatókat (mindegyik a fenti, átfogóbb moduldokumentáció megfelelő részéhez kapcsolódik, és kiegészíti azt):

| Workshopalkalom | Útmutató | Fő fókusz |
|------------------|-------|------------|
| 1 | [Session01-GettingStartedFoundryLocal](./Session01-GettingStartedFoundryLocal.md) | Telepítés, ellenőrzés, phi és GPT-OSS-20B futtatása, gyorsítás |
| 2 | [Session02-BuildAISolutionsRAG](./Session02-BuildAISolutionsRAG.md) | Prompttervezés, RAG-minták, CSV- és dokumentumalapú megalapozás, átállás |
| 3 | [Session03-OpenSourceModels](./Session03-OpenSourceModels.md) | Hugging Face-integráció, teljesítménymérés, modellválasztás |
| 4 | [Session04-CuttingEdgeModels](./Session04-CuttingEdgeModels.md) | SLM és LLM, WebGPU, Chainlit RAG, ONNX-gyorsítás |
| 5 | [Session05-AIPoweredAgents](./Session05-AIPoweredAgents.md) | Ügynökszerepek, memória, eszközök, összehangolás |
| 6 | [Session06-ModelsAsTools](./Session06-ModelsAsTools.md) | Útválasztás, láncolás, skálázási útvonal az Azure-ig |

Minden munkamenetfájl tartalmazza az absztraktot, a tanulási célokat, a 30 perces bemutató menetét, a kezdő projektet, az ellenőrzőlistát, a hibaelhárítást, valamint hivatkozásokat a hivatalos Foundry Local Python SDK-ra.

### Példaszkriptek

A workshop függőségeinek telepítése (Windows):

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

Ha a Foundry Local szolgáltatás egy másik (Windows) gépen vagy virtuális gépen fut macOS-ről, exportáld a végpontot:

```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

| Munkamenet | Szkript(ek) | Leírás |
|---------|-----------|-------------|
| 1 | `samples/session01/chat_bootstrap.py` | Szolgáltatás indítása és folyamatos adatfolyamú csevegés |
| 2 | `samples/session02/rag_pipeline.py` | Minimális RAG (memóriabeli beágyazások) |
|   | `samples/session02/rag_eval_ragas.py` | RAG-értékelés ragas-metrikákkal |
| 3 | `samples/session03/benchmark_oss_models.py` | Több modell késleltetésének és átviteli sebességének összehasonlító mérése |
| 4 | `samples/session04/model_compare.py` | SLM és LLM összehasonlítása (késleltetés és mintakimenet) |
| 5 | `samples/session05/agents_orchestrator.py` | Kétügynökös kutatási → szerkesztőségi folyamat |
| 6 | `samples/session06/models_router.py` | Szándékalapú útválasztási bemutató |
|   | `samples/session06/models_pipeline.py` | Többlépéses terv/végrehajtási/finomítási lánc |

### Környezeti változók (A példákban közös)

| Változó | Rendeltetés | Példa |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | Alapértelmezett, egyetlen modellalias az egyszerű példákhoz | `qwen3-0.6b` |
| `SLM_ALIAS` / `LLM_ALIAS` | Kifejezett SLM és nagyobb modell az összehasonlításhoz | `qwen3-0.6b` / `qwen2.5-7b` |
| `BENCH_MODELS` | Aliasok vesszővel elválasztott listája az összehasonlító méréshez | `qwen2.5-0.5b,mistral-7b-v0.2` |
| `BENCH_ROUNDS` | Modellenkénti mérési ismétlések száma | `3` |
| `BENCH_PROMPT` | Az összehasonlító mérésben használt prompt | `Explain retrieval augmented generation briefly.` |
| `EMBED_MODEL` | Sentence-transformers beágyazási modell | `sentence-transformers/all-MiniLM-L6-v2` |
| `RAG_QUESTION` | A RAG-folyamat tesztlekérdezésének felülbírálása | `Why use RAG with local inference?` |
| `AGENT_QUESTION` | Az ügynökfolyamat lekérdezésének felülbírálása | `Explain why edge AI matters for compliance.` |
| `AGENT_MODEL_PRIMARY` | A kutatóügynök modellaliasa | `qwen3-0.6b` |
| `AGENT_MODEL_EDITOR` | A szerkesztőügynök modellaliasa (eltérhet) | `gpt-oss-20b` |
| `SHOW_USAGE` | Ha `1`, befejezésenként kiírja a tokenhasználatot | `1` |
| `RETRY_ON_FAIL` | Ha `1`, átmeneti csevegési hibák esetén egyszer újrapróbálkozik | `1` |
| `RETRY_BACKOFF` | Az újrapróbálkozás előtti várakozás másodpercben | `1.0` |

Ha egy változó nincs beállítva, a szkriptek ésszerű alapértelmezett értékeket használnak. Egyetlen modellt bemutató példákhoz általában csak erre van szükség: `FOUNDRY_LOCAL_ALIAS`.

### Segédmodul

Mostantól minden példa közös segédet használ `samples/workshop_utils.py` amely a következőket biztosítja:

* Gyorsítótárazott `FoundryLocalManager` + OpenAI-ügyfél létrehozása
* `chat_once()` segéd opcionális újrapróbálkozással és használati adatok kiírásával
* Egyszerű tokenhasználati jelentés (engedélyezése ezzel: `SHOW_USAGE=1`)

Ez csökkenti a kódismétlést, és kiemeli a helyi modellek hatékony összehangolásának bevált módszereit.

## Opcionális továbbfejlesztések (Munkameneteken átívelő)

| Téma | Továbbfejlesztés | Munkamenetek | Környezeti változó / Kapcsoló |
|-------|-------------|----------|--------------|
| Determinizmus | Rögzített hőmérséklet és stabil promptkészletek | 1–6 | Beállítás `temperature=0`, `top_p=1` |
| A tokenhasználat láthatósága | Következetes költség-/hatékonyságra tanítás | 1–6 | `SHOW_USAGE=1` |
| Az első token folyamatos adatfolyama | Az észlelt késleltetés mérőszáma | 1,3,4,6 | `BENCH_STREAM=1` (összehasonlító mérés) |
| Újrapróbálkozási ellenálló képesség | Kezeli az átmeneti, hidegindításból eredő hibákat | Mind | `RETRY_ON_FAIL=1` + `RETRY_BACKOFF` |
| Többmodelles ügynökök | Különböző szerepkörökre specializálódás | 5 | `AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR` |
| Adaptív útválasztás | Szándék- és költségalapú heurisztikák | 6 | Az útválasztó továbbfejlesztése eszkalációs logikával |
| Vektormemória | Hosszú távú szemantikus felidézés | 2,5,6 | FAISS integrálása/Chroma beágyazási index |
| Nyomkövetési adatok exportálása | Auditálás és értékelés | 2,5,6 | Lépésenkénti JSON-sorok hozzáfűzése |
| Minőségi értékelési szempontok | Minőségi nyomon követés | 3–6 | Másodlagos pontozási promptok |
| Füsttesztek | Gyors, workshop előtti ellenőrzés | Mind | `python Workshop/tests/smoke.py` |

### Determinisztikus gyors kezdés

```powershell
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
python Workshop\tests\smoke.py
```

Azonos bemenetek ismételt megadásakor stabil tokenszámokra számíts.

### RAG-értékelés (2. munkamenet)

Használd a `rag_eval_ragas.py` eszközt a válasz relevanciájának, hűségének és a kontextus pontosságának kiszámításához egy kis méretű, szintetikus adathalmazon:

```powershell
cd Workshop/samples
python -m session02.rag_eval_ragas
```

Bővítsd ki egy nagyobb, kérdéseket, kontextusokat és helyes válaszokat tartalmazó JSONL-fájl megadásával, majd alakítsd át Hugging Face- `Dataset`.

## CLI-parancsok pontosságának függeléke

A workshop szándékosan kizárólag a jelenleg dokumentált, / stabil Foundry Local CLI-parancsokat használja.

### Hivatkozott stabil parancsok

| Kategória | Parancs | Rendeltetés |
|----------|---------|---------|
| Alapvető | `foundry --version` | Telepített verzió megjelenítése |
| Szolgáltatás | `foundry server start` | Helyi szolgáltatás indítása (ha nem indul el automatikusan) |
| Szolgáltatás | `foundry server status` | A szolgáltatás állapotának megjelenítése |
| Modellek | `foundry model list` | Katalógusban szereplő modellek listázása / elérhető modellek |
| Modellek | `foundry model download <alias>` | Modell súlyainak letöltése a gyorsítótárba |
| Modellek | `foundry run <alias>` | Modell futtatása; a CLI szükség esetén letölti |
| Modellek | `foundry model unload <alias>` | Modell eltávolítása a memóriából |
| Modellek | `foundry complete <model> "<prompt>"` | Egyszeri prompt küldése |
| Szolgáltatás | `foundry server stop` | A Foundry Local-kiszolgáló leállítása |
| Gyorsítótár | `foundry cache remove <alias>` | Gyorsítótárazott modell eltávolítása |
| Gyorsítótár | `foundry cache list` | Gyorsítótárazott modellek listázása (letöltött) modellek |

### Egyszeri prompt mintája

Egy elavult `model chat` alparancs helyett használd ezt:

```powershell
foundry complete <alias> "Your question here"
```

Ez végrehajt egyetlen prompt-/válaszciklust, majd kilép.

### Eltávolított / Kerülendő minták

| Elavult / Nem dokumentált | Helyettesítő megoldás / Útmutató |
|---------------------------|------------------------|
| `foundry model chat <model> "..."` | `foundry complete <model> "..."` |
| `foundry model list --running` | Használj egyszerű `foundry model list` |
| `foundry model list --cached` | Használd a `foundry cache list` |
| `foundry model stats <model>` | Használd az összehasonlító méréshez készült Python-szkriptet és az operációs rendszer eszközeit (Feladatkezelő / `nvidia-smi`) |
| `foundry model benchmark ...` | `samples/session03/benchmark_oss_models.py` |

### Összehasonlító mérés és telemetria

- Késleltetés, p95, tokenek/másodperc: `samples/session03/benchmark_oss_models.py`
- Az első tokenig eltelt idő (adatfolyam esetén): állítsd be ezt: `BENCH_STREAM=1`
- Erőforrás-használat: operációsrendszer-monitorok (Feladatkezelő, Tevékenységfigyelő, `nvidia-smi`).

Amint a CLI telemetriai parancsai stabilizálódnak a projektben, minimális módosításokkal beilleszthetők a munkamenetek Markdown-fájljába.

### Automatizált lintelési védelem

Egy automatizált lintelő megakadályozza, hogy az elavult CLI-minták ismét megjelenjenek a Markdown-fájlok bekeretezett kódblokkjain belül:

Szkript: `Workshop/scripts/lint_markdown_cli.py`

Az elavult minták használata a kódblokkokon belül tiltott.

Javasolt helyettesítő megoldások:
| Elavult | Helyettesítő megoldás |
|------------|-------------|
| `foundry model chat <a> "..."` | `foundry complete <a> "..."` |
| `model list --running` | `model list` |
| `model list --cached` | `cache list` |
| `model stats` | Összehasonlító mérési szkript és rendszereszközök |
| `model benchmark` | `samples/session03/benchmark_oss_models.py` |
| `model list --available` | `model list` |

Futtatás helyben:
```powershell
python Workshop\scripts\lint_markdown_cli.py --verbose
```

GitHub-művelet: `.github/workflows/markdown-cli-lint.yml` minden push és PR esetén lefut.

Opcionális pre-commit hook:
```bash
echo "python Workshop/scripts/lint_markdown_cli.py" > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```

## Gyors áttérési táblázat a CLI-ről az SDK-ra

| Feladat | Egysoros CLI-parancs | SDK (Python) megfelelője | Megjegyzések |
|------|---------------|-------------------------|-------|
| Modell egyszeri futtatása (prompt) | `foundry complete qwen3-0.6b "Hello"` | Inicializálás `FoundryLocalManager` ezzel: `Configuration`, használd a `manager.catalog.get_model("qwen3-0.6b")`eszközt a letöltéshez,/majd töltsd be és hívd meg, `manager.start_web_service()`végül használd a következőt: `manager.urls[0] + "/v1"` | SDK 2.5.0 singleton és opcionális webszolgáltatási minta |
| Letöltés (gyorsítótárba) modell | `foundry model download qwen2.5-0.5b` | `model = manager.catalog.get_model("qwen2.5-0.5b"); model.download()` | A modell feloldása az SDK-katalógusból |
| Katalógusban szereplő modellek listázása | `foundry model list` | `# use manager for each alias or maintain known list` | A CLI összesíti; az SDK jelenleg aliasok szerint példányosít |
| Gyorsítótárazott modellek listázása | `foundry cache list` | A letöltött modellek vizsgálatához használd a Foundry Local CLI-t | Az SDK 2.5.0 a modelleket a katalóguson keresztül kezeli |
| Végpont URL-jének lekérése | (implicit) | `manager.urls[0] + "/v1"` | Az opcionális webszolgáltatás konfigurálása szükséges |
| Modell bemelegítése | `foundry run <alias>` majd az első prompt | `chat_once(alias, messages=[...])` (segédprogram) | A segédprogramok gondoskodnak a kezdeti hidegindítási késleltetés bemelegítéséről |
| Késleltetés mérése | `python -m session03.benchmark_oss_models` | `import benchmark_oss_models` (vagy új exportáló szkript) | Az egységes mérőszámok érdekében részesítsd előnyben a szkriptet |
| Leállítás / modell eltávolítása a memóriából | `foundry model unload <alias>` | (Nincs kitéve – indítsd újra a szolgáltatást / folyamatot) | A workshop menetéhez általában nincs rá szükség |
| Tokenhasználat lekérése | (kimenet megtekintése) | `resp.usage.total_tokens` | Akkor érhető el, ha a háttérrendszer használati objektumot ad vissza |

## Összehasonlító mérés exportálása Markdown-formátumba

Használd a szkriptet `Workshop/scripts/export_benchmark_markdown.py` új összehasonlító mérés futtatásához (ugyanazzal a logikával, mint a `samples/session03/benchmark_oss_models.py`) és egy GitHub-kompatibilis Markdown-táblázat, valamint a nyers JSON előállításához.

### Példa

```powershell
python Workshop\scripts\export_benchmark_markdown.py --models "qwen2.5-0.5b,mistral-7b-v0.2" --prompt "Explain retrieval augmented generation briefly." --rounds 3 --output benchmark_report.md
```

Létrehozott fájlok:
| Fájl | Tartalom |
|------|----------|
| `benchmark_report.md` | Markdown-táblázat és értelmezési útmutató |
| `benchmark_report.json` | Nyers mérőszámokat tartalmazó tömb (összehasonlításhoz / a trendek nyomon követéséhez) |

Állítsd be a `BENCH_STREAM=1` környezeti változót az első tokenig eltelt idő megjelenítéséhez, ha ez támogatott.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->