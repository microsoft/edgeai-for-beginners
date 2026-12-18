# Változásnapló

Az EdgeAI for Beginners összes jelentős változását itt dokumentáljuk. A projekt dátum szerinti bejegyzéseket és a Keep a Changelog stílust használja (Hozzáadva, Módosítva, Javítva, Eltávolítva, Dokumentáció, Áthelyezve).

## 2026-12-13

### Módosítva
- Az Azure-felhőpéldákat átállítottuk a dátumozott `2024-08-01-preview` végpontról az általánosan elérhető Microsoft Foundry Models v1 API-ra `/openai/v1/`.
- A Python OpenAI SDK minimális verzióját 3.68.0-ra emeltük a kurzuskövetelményekben és a telepítési példákban.
- Dokumentáltuk, hogy a Foundry Local általánosan elérhető termék, miközben a jelenlegi Python SDK-csomagja továbbra is Alpha állapotú a PyPI-n, a CLI-je pedig Preview állapotú; a kurzus a legújabb Python-csomag verzióját rögzíti, mert nem igazolható GA Python SDK-kiadás.
- A Workshop függőségeinek verzióit a Python 3.11-es kurzuskövetelményt támogató legújabb kiadásokra frissítettük: datasets 5.2.0, NumPy 2.4.6, pandas 3.1.2, scikit-learn 1.9.1 és Rich 15.0.0. A NumPy 2.5 és a scikit-learn 1.10 használatához Python 3.12 szükséges.
- Frissítettük a Module08 `requests` verzióját 2.34.2-re.
- A Workshop Session 2 RAGAS-példáját és jegyzetfüzetét átállítottuk az elavult `ragas.metrics` példányokról és a `evaluate()` hívásról a `ragas.metrics.collections` használatára, `llm_factory`.
- Frissítettük a Module08 10. mintájának LangChain- és Semantic Kernel-példáit LangChain 1.x-re `create_agent` és a Semantic Kernel `async_client` , valamint kulcsszó `kernel.invoke` argumentumaira, továbbá megemeltük a hozzájuk tartozó minimális követelményverziókat.

### Eltávolítva
- Eltávolítottuk az elavult `asyncio` PyPI-backportot a Module08 09. és 10. mintájából; a `asyncio` a Pythonnal együtt érkezik.
- Eltávolítottuk a nem használt `langchain-community` függőséget a Module08 10. mintájából.

## 2026-12-12

### Módosítva
- A Foundry Local CLI-példákat a jelenlegi `foundry run`, `foundry server`-, illetve modell/gyorsítótár-parancsok használatára frissítettük.
- Pontosítottuk, hogy a Foundry Local dinamikus portot rendel hozzá, és a mintáknak a következő által megjelenített végpontot kell használniuk: `foundry server status`.
- Eltávolítottuk a kurzus teljes időtartamára és a Phi Silica teljesítményére vonatkozó, nem alátámasztott állításokat.
- Frissítettük a Gemmára és a Qwenre vonatkozó útmutatást, hogy különbséget tegyen az elérhető modell-súlyok és a licencfeltételek között, és az aktuális modellkártyákra hivatkozzon.

### Javítva
- Javítottuk a Workshop validációs szkriptjének importillesztését és egy Python-szintaktikai hibát.
- Frissítettük a Workshop füstteszt-futtatóját, hogy a mintákat modulokként indítsa, és a Foundry Local aktuális állapotparancsait használja.
- Javítottuk a Markdown CLI-lintert, hogy engedélyezze a támogatott `foundry model info`, `download`és `unload` parancsokat; visszaállítottuk azok angol nyelvű példáit, és regressziós tesztekkel egészítettük ki őket.
- A Module08 chatmintájának Chainlit-függőségét aktuális, javításokat tartalmazó kiadásra frissítettük.

## 2025-10-30

### Hozzáadva – Module06 AI Agents átfogó fejlesztése
- **Microsoft Agent Framework-integráció** (`Module06/01.IntroduceAgent.md`):
  - Teljes fejezet a Microsoft Agent Frameworkről éles használatra kész ügynökök fejlesztéséhez
  - Részletes integrációs minták a Foundry Local használatához peremhálózati telepítéshez
  - Többügynökös vezénylési példák specializált SLM-modellekkel
  - Vállalati telepítési minták erőforrás-kezeléssel és felügyelettel
  - Biztonsági és megfelelőségi funkciók peremhálózati ügynökrendszerekhez
  - Valós megvalósítási példák (kiskereskedelem, egészségügy, ügyfélszolgálat)

- **Éles SLM-ügynökök telepítési stratégiái**:
  - **Foundry Local**: A vállalati szintű peremhálózati AI-futtatókörnyezet teljes dokumentációja telepítéssel, konfigurációval és éles használati mintákkal
  - **Ollama**: Közösségközpontú telepítés továbbfejlesztve átfogó felügyelettel és modellkezeléssel
  - **VLLM**: Nagy teljesítményű következtetési motor fejlett optimalizálási technikákkal és vállalati funkciókkal
  - Éles telepítési ellenőrzőlisták és összehasonlító táblázatok mindhárom platformhoz

- **Peremhálózatra optimalizált SLM-keretrendszerek fejlesztése**:
  - **ONNX Runtime**: Új, átfogó fejezet a többplatformos SLM-ügynökök telepítéséről
  - Univerzális telepítési minták Windows, Linux, macOS, iOS és Android rendszerekhez
  - Hardveres gyorsítási lehetőségek (CPU, GPU, NPU) automatikus felismeréssel
  - Éles használatra kész funkciók és ügynökspecifikus optimalizálások
  - Teljes megvalósítási példák Microsoft Agent Framework-integrációval

- **Hivatkozások és további olvasnivalók**:
  - Átfogó forrásgyűjtemény több mint 100 hiteles hivatkozással
  - Alapvető kutatási publikációk az AI-ügynökökről és a kis nyelvi modellekről
  - Hivatalos dokumentáció az összes jelentős keretrendszerhez és eszközhöz
  - Iparági jelentések, piaci elemzések és technikai teljesítménymérések
  - Oktatási anyagok, konferenciák és közösségi fórumok
  - Szabványok, specifikációk és megfelelőségi keretrendszerek

### Módosítva – Module06 tartalmának korszerűsítése
- **Fejlesztett tanulási célok**: Kiegészítve a Microsoft Agent Framework magas szintű ismeretével és a peremhálózati telepítési képességekkel
- **Éles használatra összpontosítva**: A hangsúlyt az elméleti ismertetésről a megvalósításra kész útmutatásra és éles használati példákra helyeztük át
- **Kódpéldák**: Minden példát korszerű SDK-minták és bevált gyakorlatok használatára frissítettünk
- **Architektúraminták**: Hierarchikus ügynökarchitektúrákkal és peremhálózati–felhő-koordinációval bővítettük
- **Teljesítményoptimalizálás**: Erőforrás-kezelési és automatikus skálázási javaslatokkal bővítettük

### Dokumentáció – a Module06 szerkezetének fejlesztése
- **Átfogó Agent Framework-ismertetés**: Az alapfogalmaktól a vállalati telepítésig
- **Éles telepítési stratégiák**: Teljes útmutatók a Foundry Localhoz, az Ollamához és a VLLM-hez
- **Többplatformos optimalizálás**: Az univerzális telepítés támogatására hozzáadtuk az ONNX Runtime-ot
- **Forrásgyűjtemény**: Bőséges hivatkozások a további tanuláshoz és megvalósításhoz

### Hozzáadva – Module06 Model Context Protocol (MCP) dokumentációfrissítés
- **Az MCP bevezetőjének korszerűsítése** (`Module06/03.IntroduceMCP.md`):
  - Frissítve a modelcontextprotocol.io legújabb MCP-specifikációival (2025-06-18-as verzió)
  - Hozzáadtuk a hivatalos USB-C-hasonlatot a szabványosított AI-alkalmazáskapcsolatok szemléltetéséhez
  - A hivatalos, kétrétegű kialakítással frissítettük az architektúráról szóló fejezetet (Adatréteg + átviteli réteg)
  - Kiegészítettük az alapvető primitívek dokumentációját a szerverprimitívekkel (Eszközök, erőforrások, promptok) és kliensprimitívekkel (mintavételezés, információkérés, naplózás)

- **Átfogó MCP-hivatkozások és források**:
  - Hozzáadtuk a **Kezdő útmutató az MCP-hez** hivatkozást (https://aka.ms/mcp-for-beginners) 
  - Hivatalos MCP-dokumentáció és -specifikációk (modelcontextprotocol.io)
  - Fejlesztési források, többek között az MCP Inspector és a referenciamegvalósítások
  - Technikai szabványok (JSON-RPC 2.0, JSON Schema, OpenAPI, Server-Sent Events)


### Hozzáadva – Module04 Qualcomm QNN-integráció
- **Új 7. fejezet: Qualcomm QNN optimalizálási csomag** (`Module04/05.QualcommQNN.md`):
  - Átfogó, több mint 400 soros útmutató a Qualcomm egységes AI-következtetési keretrendszeréről
  - A heterogén számítástechnika részletes ismertetése (Hexagon NPU, Adreno GPU, Kryo CPU)
  - Snapdragon-platformok hardvertudatos optimalizálása intelligens munkaterhelés-elosztással
  - Fejlett kvantálási technikák (INT8, INT16, vegyes pontosság) mobilos telepítéshez
  - Energiahatékony következtetésoptimalizálás akkumulátorról működő eszközökhöz és valós idejű alkalmazásokhoz
  - Teljes telepítési útmutató a QNN SDK beállításával és a környezet konfigurálásával
  - Gyakorlati példák: PyTorch–QNN-konverzió, több háttérmotoros optimalizálás, környezetifájl-generálás
  - Fejlett használati minták: egyéni háttérmotor-konfiguráció, dinamikus kvantálás, teljesítményprofilozás
  - Átfogó hibaelhárítási fejezet és közösségi források

- **A Module04 szerkezetének fejlesztése**:
  - A README.md frissítése 7 fokozatosan felépülő fejezetre (korábban 6 volt)
  - A Qualcomm QNN hozzáadása a teljesítmény-összehasonlító táblázathoz (5–15-szörös sebességnövekedés, 50–80%-os memóriacsökkenés)
  - Átfogó tanulási eredmények a mobilos AI-telepítésről és az energiaoptimalizálásról

### Módosítva – Module04 dokumentációfrissítések
- **A Microsoft Olive dokumentációjának bővítése** (`Module04/03.MicrosoftOlive.md`):
  - Hozzáadtuk az átfogó „Olive Recipes Repository” fejezetet, amely több mint 100 előre elkészített optimalizálási receptet mutat be
  - A támogatott modellcsaládok részletes ismertetése (Phi, Llama, Qwen, Gemma, Mistral, DeepSeek)
  - Gyakorlati példák a receptek testreszabására és a közösségi közreműködésre
  - Teljesítménymérésekkel és integrációs útmutatással bővítve

- **A Module04 fejezeteinek átrendezése**:
  - Az Apple MLX áthelyezése az 5. fejezetbe (korábban a 6. fejezetben volt)
  - A munkafolyamatok szintézisének áthelyezése a 6. fejezetbe (korábban a 7. fejezetben volt)  
  - A Qualcomm QNN a 7. fejezetbe került (specializált mobilos/peremhálózati fókusz)
  - Ennek megfelelően frissítettük az összes fájlhivatkozást és navigációs hivatkozást

### Javítva – Workshop-minták ellenőrzése
- **chat_bootstrap.py ellenőrzése és javítása**:
  - Javítottunk egy sérült importutasítást (`util.util.workshop_utils` → `util.workshop_utils`)
  - Létrehoztuk a hiányzó `__init__.py` elemet a util csomagban a Python-modulok megfelelő feloldásához
  - Telepítettük a szükséges függőségeket (openai, foundry-local-sdk) a conda-környezetbe
  - Sikeresen ellenőriztük a minták futását alapértelmezett és egyéni promptokkal is
  - Megerősítettük az integrációt a Foundry Local szolgáltatással és a modellbetöltéssel (phi-4-mini CUDA-optimalizálással)

### Dokumentáció – átfogó útmutató frissítései
- **A Module04 README.md teljes átszervezése**:
  - A Qualcomm QNN-t jelentős optimalizálási keretrendszerként adtuk hozzá az OpenVINO, az Olive és az MLX mellé
  - A fejezet tanulási eredményeit kibővítettük a mobilos AI-telepítéssel és az energiaoptimalizálással
  - A teljesítmény-összehasonlító táblázat bővítése QNN-mutatókkal és mobilos/peremhálózati felhasználási esetekkel
  - Megőriztük a logikus haladást a vállalati megoldásoktól a platformspecifikus optimalizálásig

- **Kereszthivatkozások és navigáció**:
  - Frissítettük az összes belső hivatkozást és fájlhivatkozást az új fejezetszámozáshoz
  - Kibővítettük a munkafolyamatok szintéziséről szóló leírást, hogy a mobilos, asztali és felhőkörnyezeteket is lefedje
  - Átfogó forráshivatkozásokat adtunk hozzá a Qualcomm fejlesztői ökoszisztémájához

## 2025-10-08

### Hozzáadva – Workshop átfogó frissítése
- **A Workshop README.md teljes újraírása**:
  - Átfogó bevezetővel ismertettük az Edge AI értékajánlatát (adatvédelem, teljesítmény, költség)
  - Létrehoztunk 6 alapvető tanulási célt részletes kompetencialeírásokkal
  - Hozzáadtunk egy tanulási eredményeket bemutató táblázatot a teljesítendő feladatokkal és a kompetenciamátrixszal
  - Az iparági relevancia érdekében hozzáadtunk egy karrierre felkészítő készségekről szóló fejezetet
  - Hozzáadtunk egy gyors üzembe helyezési útmutatót az előfeltételekkel és a háromlépéses beállítással
  - Erőforrástáblázatokat készítettünk a Python-mintákhoz (8 fájl futásidőkkel)
  - Hozzáadtunk egy Jupyter-jegyzetfüzeteket felsoroló táblázatot (8 jegyzetfüzet nehézségi besorolással)
  - Dokumentációs táblázatot készítettünk (7 fontos dokumentum „Mikor használd” útmutatással)
  - Tanulási útvonalakat javasoltunk a különböző tudásszintekhez

- **Workshop-validációs és tesztelési infrastruktúra**:
  - Létrehoztuk a következőt: `scripts/validate_samples.py` – átfogó eszköz a szintaxis, az importok és a bevált gyakorlatok ellenőrzéséhez
  - Létrehoztuk a következőt: `scripts/test_samples.py` – füstteszt-futtató az összes Python-mintához
  - Hozzáadtuk a validáció dokumentációját a `scripts/README.md`

- **Átfogó dokumentáció**:
  - Létrehoztuk a következőt: `SAMPLES_UPDATE_SUMMARY.md` – több mint 400 soros, részletes útmutató az összes fejlesztésről
  - Létrehoztuk a következőt: `UPDATE_COMPLETE.md` – a frissítés befejezésének vezetői összefoglalója
  - Létrehoztuk a következőt: `QUICK_REFERENCE.md` – gyorsreferencia-kártya a Workshophoz

### Módosítva – a Workshop Python-mintáinak korszerűsítése
- **Mind a 8 Python-mintát frissítettük a bevált gyakorlatoknak megfelelően**:
  - Fejlesztett hibakezelés try-except blokkokkal az összes I/O-művelet körül
  - Típusannotációkat és átfogó docstringeket adtunk hozzá
  - Egységes [INFO]/[ERROR]/[RESULT] naplózási mintát vezettünk be
  - A nem kötelező importokat telepítési útmutatással védtük
  - A mintákban mindenütt javítottuk a felhasználói visszajelzéseket

- **session01/chat_bootstrap.py**:
  - Továbbfejlesztettük a kliens inicializálását átfogó hibaüzenetekkel
  - Javítottuk a streamelés hibakezelését a darabok ellenőrzésével
  - Jobb kivételkezelést adtunk hozzá a szolgáltatás elérhetetlensége esetére

- **session02/rag_pipeline.py**:
  - Importvédelmet adtunk a sentence-transformers csomaghoz telepítési útmutatással
  - Fejlesztettük a beágyazási és generálási műveletek hibakezelését
  - Javítottuk a kimenet formázását strukturált eredményekkel

- **session02/rag_eval_ragas.py**:
  - Védelmet adtunk a nem kötelező importokhoz (ragas, datasets) felhasználóbarát hibaüzenetekkel
  - Hibakezelést adtunk hozzá az értékelési metrikákhoz
  - Fejlesztettük az értékelési eredmények kimenetének formázását

- **session03/benchmark_oss_models.py**:
  - Bevezettük a működés elegáns visszafogását (modellhiba esetén is folytatódik)
  - Részletes folyamatjelentést és modellenkénti hibakezelést adtunk hozzá
  - Fejlesztettük a statisztikák számítását átfogó helyreállítási mechanizmussal

- **session04/model_compare.py**:
  - Típusannotációkat adtunk hozzá (Tuple visszatérési típusok)
  - Fejlesztettük a kimenet formázását strukturált JSON-eredményekkel
  - Modellenkénti hibakezelést és helyreállítást vezettünk be

- **session05/agents_orchestrator.py**:
  - Fejlesztettük az Agent.act metódust() átfogó docstringekkel
  - Folyamatábránkénti naplózással bővítettük a folyamat hibakezelését
  - Javítottuk a memóriakezelést és az állapotkövetést

- **session06/models_router.py**:
  - Fejlesztettük az összes útválasztási összetevő függvénydokumentációját
  - Részletes naplózást adtunk a route() függvényhez
  - Javítottuk a tesztkimenetet strukturált eredményekkel

- **session06/models_pipeline.py**:
  - Hibakezelést adtunk a chat() segédfüggvényhez
  - Fejlesztettük a folyamatot() szakaszonkénti naplózással és folyamatjelentéssel
  - Fejlesztettük a fő() függvényt átfogó hibakezeléssel

### Dokumentáció – a Workshop dokumentációjának fejlesztése
- Frissítettük a fő README.md fájlt a Workshop szekcióval, amely kiemeli a gyakorlati tanulási útvonalat
- Bővítettük a STUDY_GUIDE.md fájlt átfogó Workshop-szekcióval, amely a következőket tartalmazza:
  - Tanulási célok és tanulmányi fókuszterületek
  - Önértékelő kérdések
  - Gyakorlati feladatok becsült időtartammal
  - A koncentrált és részmunkaidős tanulásra fordítandó idő
  - Hozzáadtuk a Workshopot az előrehaladást követő sablonhoz
- A javasolt időkeretet 20 óráról 30 órára módosítottuk (a Workshoppal együtt)
- Workshop-mintaleírásokkal és tanulási eredményekkel bővítettük a README-t

### Javítva
- Megszüntettük a Workshop-minták közötti következetlen hibakezelési mintákat
- Megjavítottuk a nem kötelező függőségek importálási hibáit megfelelő védelmekkel
- Pótoltuk a kritikus függvények hiányzó típusannotációit
- Javítottuk a felhasználói visszajelzés hiányosságait a hibás esetekben
- Átfogó tesztelési infrastruktúrával javítottuk a validációs problémákat

---

## 2025-09-23

### Módosítások – a 08-as modul jelentős modernizálása
- **Átfogó összehangolás a Microsoft Foundry-Local tárház mintáival**
  - Az összes kódpélda frissítése a korszerű `FoundryLocalManager` és az OpenAI SDK-integráció használatára
  - Az elavult, kézi `requests` hívások lecserélése az SDK megfelelő használatára
  - A megvalósítási minták összehangolása a Microsoft hivatalos dokumentációjával és példáival

- **A 05.AIPoweredAgents.md korszerűsítése**:
  - A többügynökös vezénylés frissítése a korszerű SDK-minták használatára
  - A koordinátor megvalósításának továbbfejlesztése fejlett funkciókkal (visszacsatolási ciklusok, teljesítményfigyelés)
  - Átfogó hibakezelés és szolgáltatásállapot-ellenőrzés hozzáadása
  - Megfelelő hivatkozások beépítése a helyi példákra (`samples/05/multi_agent_orchestration.ipynb`)
  - A függvényhívási példák frissítése a korszerű `tools` paraméter használatára az elavult helyett `functions`
  - Éles környezetben használatra kész minták hozzáadása figyeléssel és statisztikakövetéssel

- **A 06.ModelsAsTools.md teljes átdolgozása**:
  - Az alapvető eszközregiszter lecserélése intelligens modellirányító megvalósítására
  - Kulcsszóalapú modellválasztás hozzáadása különböző feladattípusokhoz (általános, érvelési, kódolási, kreatív)
  - Környezeti változókon alapuló konfiguráció beépítése rugalmas modellhozzárendeléssel
  - Kiegészítés átfogó szolgáltatásállapot-figyeléssel és hibakezeléssel
  - Éles környezetbe történő telepítési minták hozzáadása kérések figyelésével és teljesítménykövetéssel
  - Összehangolás a helyi megvalósítással a következőben: `samples/06/router.py` és `samples/06/model_router.ipynb`

- **A dokumentáció szerkezetének fejlesztése**:
  - Áttekintő szakaszok hozzáadása, amelyek kiemelik a korszerűsítést és az SDK-hoz való igazodást
  - Emojikkal és jobb formázással való kiegészítés az olvashatóság javítása érdekében
  - Megfelelő hivatkozások hozzáadása a helyi mintafájlokra a dokumentáció egészében
  - Éles környezetben használatra kész megvalósítási útmutatás és bevált módszerek beillesztése

### Hozzáadva
- Átfogó áttekintő szakaszok a 08-as modul fájljaiban, amelyek kiemelik a korszerű SDK-integrációt
- Az architektúra főbb jellemzői, köztük a fejlett funkciók (többügynökös rendszerek, intelligens útválasztás)
- Közvetlen hivatkozások a helyi mintamegvalósításokra a gyakorlati kipróbáláshoz
- Éles környezetbe történő telepítési útmutató figyelési és hibakezelési mintákkal
- Interaktív Jupyter-notebook-példák fejlett funkciókkal és teljesítménytesztekkel

### Javítva
- A dokumentáció és a tényleges mintamegvalósítások közötti eltérések
- Elavult SDK-használati minták a 08-as modulban
- Az átfogó helyi mintakönyvtárra mutató hivatkozások hiánya
- Következetlen megvalósítási módszerek a különböző szakaszokban

---

## 2025-09-18

### Hozzáadva
- 08-as modul: Microsoft Foundry Local – teljes fejlesztői eszköztár
  - Hat alkalom: beállítás, Azure AI Foundry-integráció, nyílt forráskódú modellek, élvonalbeli bemutatók, ügynökök és eszközként használt modellek
  - Futtatható példák itt: `Module08/samples/01`–`06` Windows cmd-utasításokkal
    - `01` Gyors REST-csevegés (`chat_quickstart.py`)
    - `02` Gyors SDK-kezdőútmutató az OpenAI-val/Foundry Local- és Azure OpenAI-támogatás (`sdk_quickstart.py`)
    - `03` CLI-listázás és teljesítményteszt (`list_and_bench.cmd`)
    - `04` Chainlit-bemutató (`app.py`)
    - `05` Többügynökös vezénylés (`python -m samples.05.agents.coordinator`)
    - `06` Eszközként használt modellek irányítója (`router.py`)
- Azure OpenAI-támogatás a 2. alkalom SDK-példájában, környezeti változókon alapuló konfigurációval
- `.vscode/settings.json` hogy erre mutasson `Module08/.venv` és javítsa a Python-elemzés feloldását
- `.env` a következővel: `PYTHONPATH` útmutatás a VS Code-hoz/a Pylance felismeréséhez

### Módosítva
- Az alapértelmezett modell frissítve erre: `phi-4-mini` a 08-as modul dokumentációjában és példáiban; a fennmaradó `phi-3.5` említések eltávolítva a 08-as modulból
- Az irányító (`Module08/samples/06/router.py`) fejlesztései:
  - Végpontok felderítése a következőn keresztül: `foundry service status` reguláris kifejezésekkel végzett elemzéssel
  - `/v1/models` indításkori állapotellenőrzés
  - Környezeti változókkal konfigurálható modellregiszter (`GENERAL_MODEL`, `REASONING_MODEL`, `CODE_MODEL`, `TOOL_REGISTRY` JSON)
- A követelmények frissítve: `Module08/requirements.txt` most már tartalmazza a következőt: `openai` (a következő mellett: `requests`, `chainlit`)
- A Chainlit-minta útmutatójának pontosítása és hibaelhárítás hozzáadása; az importok feloldása munkaterület-beállításokon keresztül

### Javítva
- Importálási problémák megoldva:
  - Az irányító többé nem függ egy nem létező `utils` modultól; a függvények közvetlenül szerepelnek benne
  - A koordinátor relatív importot használ (`from .specialists import ...`) és modulkénti útvonalon keresztül futtatható
  - VS Code/Pylance-konfiguráció a következők feloldásához: `chainlit` és csomagimportok
- Kisebb elírás javítása ebben: `STUDY_GUIDE.md` és a 08-as modul lefedettségének hozzáadása

### Eltávolítva
- A nem használt `Module08/infra/obs.py` törlése és az üres `infra/` könyvtár eltávolítása; a megfigyelhetőségi minták opcionálisként megmaradtak a dokumentációban

### Áthelyezve
- A 08-as modul bemutatóinak összevonása ide: `Module08/samples` alkalomszámokkal ellátott mappákkal
  - A Chainlit-alkalmazás áthelyezve ide: `samples/04`
  - Az ügynökök áthelyezve ide: `samples/05` és hozzáadva a következő: `__init__.py` fájlokat a csomagok feloldásához

### Dokumentáció
- A 08-as modul alkalmaihoz tartozó dokumentáció és az összes minta README-fájlja bővült Microsoft Learn- és megbízható gyártói hivatkozásokkal
- `Module08/README.md` frissítve: minták áttekintése, irányítókonfiguráció és ellenőrzési tippek
- `Module07/README.md` A Windows Foundry Local című szakasz ellenőrizve a Learn dokumentációja alapján
- `STUDY_GUIDE.md` frissítve:
  - A 08-as modul hozzáadva az áttekintéshez, az ütemtervekhez és a haladáskövetőhöz
  - Átfogó Hivatkozások szakasz hozzáadva (Foundry Local, Azure AI, Olive, ONNX Runtime, OpenVINO, MLX, Llama.cpp, vLLM, Ollama, AI Toolkit, Windows ML)

---

## Korábbi (összefoglaló)
- A kurzus felépítésének és moduljainak kialakítása (01–07. modul)
- A tartalom fokozatos korszerűsítése, a formázás egységesítése és esettanulmányok hozzáadása
- Az optimalizálási keretrendszerek ismertetésének bővítése (Llama.cpp, Olive, OpenVINO, Apple MLX)

## Még ki nem adott / Teendők (javaslatok)
- Opcionális, mintánkénti gyorsellenőrzések a Foundry Local elérhetőségének ellenőrzésére
- A fordítások áttekintése a modellhivatkozások összehangolása érdekében (például `phi-4-mini`) ahol indokolt
- Minimális pyright-konfiguráció hozzáadása, ha a csapatok a teljes munkaterületre érvényes szigorú ellenőrzést részesítik előnyben

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->