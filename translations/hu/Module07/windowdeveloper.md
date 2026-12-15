# Windows Edge AI-fejlesztési útmutató

## Bevezetés

Üdvözlünk a Windows Edge AI-fejlesztés világában – ez az átfogó útmutató bemutatja, hogyan készíthetsz intelligens alkalmazásokat, amelyek kihasználják az eszközön futó mesterséges intelligencia előnyeit a Microsoft Windows AI Foundry platformjával. Az útmutató kifejezetten azoknak a Windows-fejlesztőknek készült, akik korszerű Edge AI-képességeket szeretnének integrálni alkalmazásaikba, kihasználva a Windows-hardverek teljes gyorsítási lehetőségeit.

### A Windows AI előnyei

A Windows AI Foundry egységes, megbízható és biztonságos platformot kínál, amely az AI-fejlesztés teljes életciklusát támogatja – a modellválasztástól és finomhangolástól kezdve az optimalizáláson át a CPU-, GPU-, NPU- és hibrid felhőarchitektúrákon történő üzembe helyezésig. A platform az alábbiakkal teszi mindenki számára elérhetővé az AI-fejlesztést:

- **Hardverabsztrakció**: Zökkenőmentes üzembe helyezés AMD, Intel, NVIDIA és Qualcomm chipeken
- **Eszközön futó intelligencia**: Adatvédelmet biztosító AI, amely teljes egészében helyi hardveren fut
- **Optimalizált teljesítmény**: Windows-hardverkonfigurációkra előzetesen optimalizált modellek
- **Vállalati használatra kész**: Éles környezetbe szánt biztonsági és megfelelőségi funkciók

### Windows ML 
Windows Machine Learning (ML) lehetővé teszi, hogy a C#, C++- és Python-fejlesztők helyben, Windows rendszerű PC-ken futtassanak ONNX AI-modelleket az ONNX Runtime segítségével, amely automatikusan kezeli a különböző hardverek végrehajtási szolgáltatóit (CPU-kon, GPU-kon és NPU-kon). [ONNX Runtime](https://onnxruntime.ai/docs/) használható PyTorch, Tensorflow/Keras, TFLite, scikit-learn és más keretrendszerek modelljeivel.


![WindowsML Diagram, amely azt szemlélteti, hogyan halad át egy ONNX-modell a Windows ML-en, majd jut el az NPU-khoz, GPU-khoz és CPU-khoz.l](https://learn.microsoft.com/en-us/windows/ai/images/winml-diagram.png)

A Windows ML a Windows egészére kiterjedően megosztott ONNX Runtime-példányt biztosít, valamint lehetőséget a végrehajtási szolgáltatók dinamikus letöltésére (EP-k).

### Miért a Windows az Edge AI-hoz?

**Univerzális hardvertámogatás**
A Windows ML automatikusan optimalizálja a hardverhasználatot a teljes Windows-ökoszisztémában, így biztosítva, hogy AI-alkalmazásaid az alapul szolgáló chiparchitektúrától függetlenül optimálisan működjenek.

**Integrált AI-futtatókörnyezet**
A Windows beépített ML-következtetési motorja megszünteti az összetett beállítási követelményeket, így a fejlesztők az infrastruktúra helyett az alkalmazáslogikára összpontosíthatnak.

**Copilot+ PC-kre optimalizálva**
Kifejezetten az új generációs Windows-eszközökhöz tervezett API-k, amelyek dedikált neurális feldolgozóegységekkel rendelkeznek (NPU-k) kivételes wattonkénti teljesítményt nyújtva.

**Fejlesztői ökoszisztéma**
Gazdag eszköztár, többek között Visual Studio-integrációval, átfogó dokumentációval és a fejlesztési ciklusokat felgyorsító mintalkalmazásokkal.

## Tanulási célok

A Windows Edge AI-fejlesztési útmutató elvégzésével elsajátíthatod az éles használatra kész AI-alkalmazások Windows-platformon történő fejlesztéséhez szükséges alapvető készségeket.

### Alapvető műszaki kompetenciák

**A Windows AI Foundry magabiztos használata**
- A Windows AI Foundry platform felépítésének és összetevőinek megértése
- Az AI-fejlesztés teljes életciklusának végigkövetése a Windows-ökoszisztémában
- Biztonsági bevált módszerek alkalmazása eszközön futó AI-alkalmazásokhoz
- Alkalmazások optimalizálása különböző Windows-hardverkonfigurációkhoz

**API-integrációs szakértelem**
- A Windows AI API-k használata szöveges, képi és multimodális alkalmazásokhoz
- A Phi Silica nyelvi modell integrálása szöveggeneráláshoz és következtetéshez
- Számítógépes látási képességek üzembe helyezése a beépített képfeldolgozó API-kkal
- Előtanított modellek testreszabása LoRA (Low-Rank Adaptation) technikákkal

**A Foundry Local megvalósítása**
- Nyílt forráskódú nyelvi modellek böngészése, értékelése és üzembe helyezése a Foundry Local CLI használatával
- A modellek optimalizálásának és kvantálásának megértése helyi üzembe helyezéshez
- Internetkapcsolat nélkül működő offline AI-képességek megvalósítása
- Modellek életciklusának és frissítéseinek kezelése éles környezetben

**Windows ML-üzembe helyezés**
- Egyéni ONNX-modellek használata Windows-alkalmazásokban a Windows ML segítségével
- Automatikus hardveres gyorsítás kihasználása CPU-, GPU- és NPU-architektúrákon
- Valós idejű következtetés megvalósítása az erőforrások optimális kihasználásával
- Skálázható AI-alkalmazások tervezése különféle Windows-eszközkategóriákhoz

### Alkalmazásfejlesztési készségek

**Platformfüggetlen Windows-fejlesztés**
- AI-alapú alkalmazások fejlesztése .NET MAUI használatával univerzális Windows-üzembe helyezéshez
- AI-képességek integrálása Win32-, UWP- és progresszív webalkalmazásokba
- A mesterséges intelligencia feldolgozási állapotaihoz alkalmazkodó, reszponzív felhasználói felületek megvalósítása
- Aszinkron AI-műveletek kezelése megfelelő felhasználóiélmény-mintákkal

**Teljesítményoptimalizálás**
- Az AI-következtetés teljesítményének profilozása és optimalizálása különböző hardverkonfigurációkon
- Hatékony memóriakezelés megvalósítása nagy nyelvi modellekhez
- Az elérhető hardverképességekhez alkalmazkodva fokozatosan korlátozottan működő alkalmazások tervezése
- Gyakran használt AI-műveletek gyorsítótárazási stratégiáinak alkalmazása

**Éles környezetre való felkészítés**
- Átfogó hibakezelés és tartalékmegoldások megvalósítása
- Az AI-alkalmazások teljesítményének mérésére szolgáló telemetria és felügyelet megtervezése
- Biztonsági bevált módszerek alkalmazása a helyi AI-modellek tárolásához és futtatásához
- Üzembehelyezési stratégiák tervezése vállalati és fogyasztói alkalmazásokhoz

### Üzleti és stratégiai ismeretek

**AI-alkalmazások architektúrája**
- Hibrid architektúrák tervezése a helyi és felhőalapú AI-feldolgozás optimális kombinálására
- A modellméret, a pontosság és a következtetési sebesség közötti kompromisszumok értékelése
- Az adatvédelmet megőrző, ugyanakkor intelligens működést lehetővé tevő adatáramlási architektúrák tervezése
- Költséghatékony, a felhasználói igényekkel együtt skálázódó AI-megoldások megvalósítása

**Piaci pozicionálás**
- A natív Windows AI-alkalmazások versenyelőnyeinek megértése
- Azon felhasználási esetek azonosítása, amelyekben az eszközön futó AI jobb felhasználói élményt nyújt
- Piacra lépési stratégiák kidolgozása AI-val továbbfejlesztett Windows-alkalmazásokhoz
- Az alkalmazások pozicionálása a Windows-ökoszisztéma előnyeinek kihasználására

## Windows App SDK AI-minták

A Windows App SDK átfogó mintákat kínál, amelyek több keretrendszeren és üzembehelyezési forgatókönyvön keresztül mutatják be az AI integrálását. Ezek a minták alapvető referenciaként szolgálnak a Windows AI-fejlesztési módszereinek megismeréséhez.

### Windows AI Foundry-minták

| Minta | Keretrendszer | Fókuszterület | Főbb funkciók |
|--------|-----------|------------|-------------|
| [cs-winui](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsAIFoundry/cs-winui) | C# WinUI 3 | A Windows AI API-k integrációja | Teljes WinUI-alkalmazás, amely bemutatja a Windows AI API-kat, az ARM64-optimalizálást és a csomagolt üzembe helyezést |

**Főbb technológiák:**
- Windows AI API-k
- WinUI 3-keretrendszer
- ARM64-platformoptimalizálás
- Copilot+ PC-kompatibilitás
- Csomagolt alkalmazások üzembe helyezése

**Előfeltételek:**
- Windows 11; Copilot+ PC ajánlott
- Visual Studio 2022
- ARM64 buildkonfiguráció
- Windows App SDK 1.8.1 vagy újabb

### Windows ML-minták

#### C++-minták

| Minta | Típus | Fókuszterület | Főbb funkciók |
|--------|------|------------|-------------|
| [CppConsoleDesktop](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Konzolalkalmazás | Alapvető Windows ML | EP-felderítés, parancssori beállítások, modellfordítás |
| [CppConsoleDesktop.FrameworkDependent](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Konzolalkalmazás | Keretrendszer-telepítés | Megosztott futtatókörnyezet, kisebb üzembehelyezési méret |
| [CppConsoleDesktop.SelfContained](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Konzolalkalmazás | Önálló üzembe helyezés | Önálló üzembe helyezés, futtatókörnyezeti függőségek nélkül |
| [CppConsoleDll](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | DLL | Könyvtárhasználat | WindowsML megosztott könyvtárban, memóriakezelés |
| [CppResnetBuildDemo](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Bemutató | ResNet-oktatóanyag | Modellkonverzió, EP-fordítás, Build 2025-oktatóanyag |

#### C# minták

**Konzolalkalmazások**

| Minta | Típus | Fókuszterület | Főbb funkciók |
|--------|------|------------|-------------|
| [CSharpConsoleDesktop](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs) | Konzolalkalmazás | Alapvető C# integráció | Megosztott segédprogramok használata, parancssori felület |
| [ResnetBuildDemoCS](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs) | Bemutató | ResNet-oktatóanyag | Modellkonverzió, EP-fordítás, Build 2025-oktatóanyag |

**Grafikus felhasználói felületű alkalmazások**

| Minta | Keretrendszer | Fókuszterület | Főbb funkciók |
|--------|-----------|------------|-------------|
| [cs-wpf](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-wpf) | WPF | Asztali grafikus felület | Képosztályozás WPF-felülettel |
| [cs-winforms](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-winforms) | Windows Forms | Hagyományos grafikus felület | Képosztályozás Windows Forms használatával |
| [cs-winui](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-winui) | WinUI 3 | Modern grafikus felület | Képosztályozás WinUI 3-felülettel |

#### Python-minták

| Minta | Nyelv | Fókuszterület | Főbb funkciók |
|--------|----------|------------|-------------|
| [SqueezeNetPython](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/python) | Python | Képosztályozás | WinML Python-kötések, kötegelt képfeldolgozás |

### Minták előfeltételei

**Rendszerkövetelmények:**
- Windows 11-es PC, 24H2-es verzióval (26100-as build) vagy újabb
- Visual Studio 2022 C++- és .NET-munkaterhelésekkel
- Windows App SDK 1.8.1 vagy újabb
- Python 3.10–3.13 Python-mintákhoz x64- és ARM64-eszközökön

**A Windows AI Foundryra vonatkozó követelmények:**
- Az optimális teljesítményhez Copilot+ PC ajánlott
- ARM64 buildkonfiguráció a Windows AI-mintákhoz
- Csomagazonosság szükséges (a nem csomagolt alkalmazások támogatása megszűnt)

### A minták általános munkafolyamata

A legtöbb Windows ML-minta ezt a szabványos mintát követi:

1. **Környezet inicializálása** - ONNX Runtime-környezet létrehozása
2. **Végrehajtási szolgáltatók regisztrálása** - Elérhető hardveres gyorsítók felderítése és regisztrálása (CPU, GPU, NPU)
3. **Modell betöltése** - ONNX-modell betöltése, szükség esetén fordítása a célhardverhez
4. **Bemenet előfeldolgozása** - Képadatok/átalakítása a modell bemeneti formátumára
5. **Következtetés futtatása** - Modell futtatása és előrejelzések lekérése
6. **Eredmények feldolgozása** - Softmax alkalmazása és a legjobb előrejelzések megjelenítése

### Használt modellfájlok

| Modell | Cél | Mellékelve | Megjegyzések |
|-------|---------|----------|-------|
| SqueezeNet | Könnyű képosztályozás | ✅ Mellékelve | Előtanított, azonnal használható |
| ResNet-50 | Nagy pontosságú képosztályozás | ❌ Konvertálást igényel | Használd az [AI Toolkit](https://code.visualstudio.com/docs/intelligentapps/modelconversion) eszközt a konvertáláshoz |

### Hardvertámogatás

Minden minta automatikusan felismeri és használja az elérhető hardvereket:
- **CPU** - Univerzális támogatás minden Windows-eszközön
- **GPU** - Az elérhető grafikus hardver automatikus felismerése és optimalizálása
- **NPU** - A támogatott eszközök neurális feldolgozóegységeinek kihasználása (Copilot+ PC-k)

## A Windows AI Foundry platformösszetevői

### 1. Windows AI API-k

A Windows AI API-k az eszközön futó modellek által biztosított, azonnal használható AI-képességeket kínálnak, minimális beállítás mellett, a Copilot+ PC-k hatékony és nagy teljesítményű működésére optimalizálva.

#### Alapvető API-kategóriák

**Phi Silica nyelvi modell**
- Kisméretű, mégis nagy teljesítményű nyelvi modell szöveggeneráláshoz és következtetéshez
- Valós idejű következtetésre optimalizálva, minimális energiafogyasztás mellett
- Egyéni finomhangolás támogatása LoRA-technikákkal
- Integráció a Windows szemantikus keresési és tudáslekérdezési funkcióival

**Számítógépes látási API-k**
- **Szövegfelismerés (OCR)**: Szöveg nagy pontosságú kinyerése képekből
- **Képek szuperfelbontású nagyítása**: Képek felnagyítása helyi AI-modellek használatával
- **Képszegmentálás**: Képek meghatározott objektumainak felismerése és elkülönítése
- **Képleírás**: Részletes szöveges leírások készítése vizuális tartalomról
- **Objektumeltávolítás**: Nem kívánt objektumok eltávolítása képekről AI-alapú kitöltéssel

**Multimodális képességek**
- **Látás és nyelv integrációja**: Szöveg- és képfeldolgozás kombinálása
- **Szemantikus keresés**: Természetes nyelvű lekérdezések engedélyezése multimédiás tartalmakban
- **Tudáslekérdezés**: Intelligens keresési élmények létrehozása helyi adatokkal

### 2. Foundry Local

A Foundry Local gyors hozzáférést biztosít a fejlesztők számára azonnal használható, nyílt forráskódú nyelvi modellekhez Windows-chipeken, lehetővé téve a modellek böngészését, tesztelését, használatát és helyi alkalmazásokban történő üzembe helyezését.

#### Foundry Local-mintalkalmazások

A [Foundry Local-adattár](https://github.com/microsoft/Foundry-Local/tree/main/samples) átfogó mintákat tartalmaz több programozási nyelvhez és keretrendszerhez, különféle integrációs módszereket és felhasználási eseteket bemutatva.

| Minta | Nyelv/Keretrendszer | Fókuszterület | Főbb funkciók |
|--------|-------------------|------------|-------------|
| [dotNET/rag](https://github.com/microsoft/Foundry-Local/tree/main/samples/dotNET/rag) | C# / .NET | RAG-megvalósítás | Semantic Kernel-integráció, Qdrant vektortár, JINA-beágyazások, dokumentumok betöltése, folyamatos csevegés |
| [electron/foundry-chat](https://github.com/microsoft/Foundry-Local/tree/main/samples/electron/foundry-chat) | JavaScript / Electron | Asztali csevegőalkalmazás | Platformfüggetlen csevegés, helyi és/felhőalapú modellek közötti váltás, OpenAI SDK-integráció, valós idejű adatfolyam |
| [js/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/js/hello-foundry-local) | JavaScript / Node.js | Alapvető integráció | Egyszerű SDK-használat, modellinicializálás, alapvető csevegési funkciók |
| [python/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/python/hello-foundry-local) | Python | Alapvető integráció | Python SDK használata, adatfolyam-válaszok, OpenAI-kompatibilis API |
| [rust/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/rust/hello-foundry-local) | Rust | Rendszerintegráció | Alacsony szintű SDK-használat, aszinkron műveletek, reqwest HTTP-kliens |

#### Mintakategóriák felhasználási esetek szerint

**RAG (Visszakereséssel kiegészített generálás)**
- **dotNET/rag**: Teljes RAG-megvalósítás Semantic Kernel, Qdrant vektoradatbázis és JINA-beágyazások használatával
- **Architektúra**: Dokumentumok betöltése → Szövegrészekre bontás → Vektorbeágyazások → Hasonlósági keresés → Kontextusfüggő válaszok
- **Technológiák**: Microsoft.SemanticKernel, Qdrant.Client, BERT ONNX-beágyazások, adatfolyamos csevegéskiegészítés

**Asztali alkalmazások**
- **electron/foundry-chat**: Éles használatra kész csevegőalkalmazás, helyi és/felhőalapú modellek közötti váltással
- **Funkciók**: Modellválasztó, adatfolyam-válaszok, hibakezelés, platformfüggetlen üzembe helyezés
- **Architektúra**: Electron főfolyamat, IPC-kommunikáció, biztonságos előtöltő szkriptek

**SDK-integrációs példák**
- **JavaScript (Node.js)**: Alapvető modellinterakció és adatfolyam-válaszok
- **Python**: OpenAI-kompatibilis API használata aszinkron adatfolyam-kezeléssel
- **Rust**: Alacsony szintű integráció reqwest és tokio használatával aszinkron műveletekhez

#### A Foundry Local-minták előfeltételei

**Rendszerkövetelmények:**
- Windows 11 telepített Foundry Local alkalmazással
- Node.js v16+ JavaScripthez/Electron-minták
- .NET 8.0+ C-mintákhoz# minták
- Python 3.10+ Python-mintákhoz
- Rust 1.70+ Rust-mintákhoz

**Telepítés:**
```powershell
# Install Foundry Local
winget install Microsoft.FoundryLocal

# Verify installation
foundry --version
foundry model list
```

#### Mintaspecifikus beállítás

**dotNET RAG-minta:**
```powershell
# Install required packages via NuGet
# Microsoft.SemanticKernel.Connectors.Onnx
# Microsoft.SemanticKernel.Connectors.Qdrant
# Qdrant.Client

# Start Qdrant vector database
docker run -p 6333:6333 qdrant/qdrant

# Run Jupyter notebook
jupyter notebook rag_foundrylocal_demo.ipynb
```

**Electron csevegési minta:**
```powershell
# Set environment variables for cloud fallback
$env:YOUR_API_KEY="your-cloud-api-key"
$env:YOUR_ENDPOINT="your-cloud-endpoint"
$env:YOUR_MODEL_NAME="your-cloud-model"

# Install dependencies and run
npm install
npm start
```

**JavaScript/Python/Rust-minták:**
```powershell
# Download model (confirmed Windows v2.5.0 small-chat alias)
foundry run qwen3-0.6b

# Run respective sample
node src/app.js          # JavaScript
python src/app.py        # Python
cargo run               # Rust
```

#### Főbb funkciók

**Modellkatalógus**
- Előre optimalizált nyílt forráskódú modellek átfogó gyűjteménye
- CPU-kra, GPU-kra és NPU-kra optimalizált modellek az azonnali üzembe helyezéshez
- Népszerű modellcsaládok – köztük a Llama, a Mistral és a Phi –, valamint speciális szakterületi modellek támogatása

**CLI-integráció**
- Parancssori felület a modellek kezeléséhez és üzembe helyezéséhez
- Automatizált optimalizálási és kvantálási munkafolyamatok
- Integráció népszerű fejlesztői környezetekkel és CI/CD-folyamatokkal

**Helyi üzembe helyezés**
- Teljesen offline működés felhőfüggőségek nélkül
- Egyéni modellformátumok és konfigurációk támogatása
- Hatékony modellkiszolgálás automatikus hardveroptimalizálással

### 3. Windows ML

A Windows ML a Windows alapvető AI-platformjaként és integrált következtetési futtatókörnyezeteként szolgál, lehetővé téve a fejlesztők számára az egyéni modellek hatékony üzembe helyezését a Windows-eszközök széles hardverkínálatán.

#### Az architektúra előnyei

**Univerzális hardvertámogatás**
- Automatikus optimalizálás AMD, Intel, NVIDIA és Qualcomm lapkákhoz
- CPU-, GPU- és NPU-végrehajtás támogatása átlátható váltással
- Hardverabsztrakció, amely szükségtelenné teszi a platformspecifikus optimalizálási munkát

**Rugalmas modellek**
- ONNX-modellformátum támogatása népszerű keretrendszerekből történő automatikus konvertálással
- Egyéni modellek üzembe helyezése éles környezetre jellemző teljesítménnyel
- Integráció a meglévő Windows-alkalmazás-architektúrákkal

**Vállalati integráció**
- Kompatibilis a Windows biztonsági és megfelelőségi keretrendszereivel
- Vállalati üzembe helyezési és felügyeleti eszközök támogatása
- Integráció a Windows eszközfelügyeleti és -monitorozási rendszereivel

## Fejlesztési munkafolyamat

### 1. fázis: A környezet beállítása és az eszközök konfigurálása

**A fejlesztői környezet előkészítése**
1. Telepítse a Visual Studio 2022-t a C++ és .NET munkaterhelésekkel
2. Telepítse a Windows App SDK 1.8.1-es vagy újabb verzióját
3. Konfigurálja a Windows AI Foundry CLI-eszközöket
4. Állítsa be az AI Toolkit bővítményt a Visual Studio Code-hoz
5. Állítson be teljesítményprofilozó és -monitorozó eszközöket
6. Gondoskodjon ARM64 buildkonfigurációról a Copilot+ PC-optimalizáláshoz

**Mintatároló beállítása**
1. Klónozza a [Windows App SDK Samples tárolót](https://github.com/microsoft/WindowsAppSDK-Samples)
2. Lépjen a következő helyre: `Samples/WindowsAIFoundry/cs-winui` a Windows AI API-példákért
3. Lépjen a következő helyre: `Samples/WindowsML` az átfogó Windows ML-példákért
4. Tekintse át a következőket: [buildkövetelmények](https://learn.microsoft.com/windows/apps/windows-app-sdk/system-requirements) a célplatformokhoz

**Az AI Dev Gallery felfedezése**
- Fedezze fel a mintaalkalmazásokat és referenciamegvalósításokat
- Próbálja ki a Windows AI API-kat interaktív bemutatókkal
- Tekintse át a forráskódot a bevált módszerek és minták megismeréséhez
- Keresse meg az adott felhasználási esethez kapcsolódó mintákat

### 2. fázis: Modellválasztás és integráció

**A követelmények elemzése**
- Határozza meg az AI-képességek funkcionális követelményeit
- Állapítsa meg a teljesítménykorlátokat és optimalizálási célokat
- Mérje fel az adatvédelmi és biztonsági követelményeket
- Tervezze meg az üzembe helyezési architektúrát és a skálázási stratégiákat

**Modellértékelés**
- A Foundry Local segítségével tesztelje a felhasználási esetnek megfelelő nyílt forráskódú modelleket
- Hasonlítsa össze a Windows AI API-k teljesítményét az egyéni modellekkel szemben támasztott követelményekkel
- Értékelje a modellméret, a pontosság és a következtetési sebesség közötti kompromisszumokat
- Készítsen prototípust a kiválasztott modellekkel alkalmazható integrációs módszerekről

### 3. fázis: Alkalmazásfejlesztés

**Alapvető integráció**
- Valósítsa meg a Windows AI API-integrációt megfelelő hibakezeléssel
- Tervezzen olyan felhasználói felületeket, amelyek illeszkednek az AI-feldolgozási munkafolyamatokhoz
- Valósítson meg gyorsítótárazási és optimalizálási stratégiákat a modellkövetkeztetéshez
- Adjon hozzá telemetriát és monitorozást az AI-műveletek teljesítményének követéséhez

**Tesztelés és ellenőrzés**
- Tesztelje az alkalmazásokat különböző Windows-hardverkonfigurációkon
- Ellenőrizze a teljesítménymutatókat különféle terhelési feltételek mellett
- Valósítson meg automatizált tesztelést az AI-funkciók megbízhatóságának biztosítására
- Tesztelje az AI-alapú funkciók felhasználói élményét

### 4. fázis: Optimalizálás és üzembe helyezés

**Teljesítményoptimalizálás**
- Profilozza az alkalmazás teljesítményét a célhardver-konfigurációkon
- Optimalizálja a memóriahasználatot és a modellbetöltési stratégiákat
- Valósítson meg adaptív működést a rendelkezésre álló hardverképességek alapján
- Finomhangolja a felhasználói élményt a különböző teljesítményhelyzetekhez

**Éles üzembe helyezés**
- Csomagolja az alkalmazásokat a szükséges AI-modellfüggőségekkel
- Valósítson meg frissítési mechanizmusokat a modellekhez és az alkalmazáslogikához
- Konfigurálja az éles környezetek monitorozását és elemzését
- Tervezze meg a vállalati és fogyasztói üzembe helyezések bevezetési stratégiáit

## Gyakorlati megvalósítási példák

### 1. példa: Intelligens dokumentumfeldolgozó alkalmazás

Készítsen Windows-alkalmazást, amely több AI-képességgel dolgozza fel a dokumentumokat:

**Felhasznált technológiák:**
- Phi Silica dokumentumösszefoglaláshoz és kérdések megválaszolásához
- OCR API-k a beolvasott dokumentumok szövegének kinyeréséhez
- Képleíró API-k diagramok és ábrák elemzéséhez
- Egyéni ONNX-modellek dokumentumosztályozáshoz

**Megvalósítási megközelítés:**
- Tervezzen moduláris architektúrát cserélhető AI-összetevőkkel
- Valósítson meg aszinkron feldolgozást nagy dokumentumkötegekhez
- Adjon hozzá folyamatjelzőket és megszakítási lehetőséget a hosszan futó műveletekhez
- Biztosítson offline működést az érzékeny dokumentumok feldolgozásához

### 2. példa: Kiskereskedelmi készletkezelő rendszer

Hozzon létre AI-alapú készletkezelő rendszert kiskereskedelmi alkalmazásokhoz:

**Felhasznált technológiák:**
- Képszegmentálás a termékek azonosításához
- Egyéni képfelismerő modellek a márka és a kategória osztályozásához
- A Foundry Local használata speciális kiskereskedelmi nyelvi modellek üzembe helyezéséhez
- Integráció a meglévő POS- és készletkezelő rendszerekkel

**Megvalósítási megközelítés:**
- Kameraintegráció kialakítása a termékek valós idejű beolvasásához
- Vonalkód- és vizuális termékfelismerés megvalósítása
- Természetes nyelvű készletlekérdezések hozzáadása helyi nyelvi modellek használatával
- Skálázható architektúra kialakítása több üzletben történő üzembe helyezéshez

### 3. példa: Egészségügyi dokumentációs asszisztens

Fejlesszen adatvédelmet biztosító egészségügyi dokumentációs eszközt:

**Felhasznált technológiák:**
- Phi Silica orvosi jegyzetek készítéséhez és klinikai döntéstámogatáshoz
- OCR a kézzel írt egészségügyi dokumentumok digitalizálásához
- Windows ML-en keresztül üzembe helyezett egyéni orvosi nyelvi modellek
- Helyi vektortároló az orvosi ismeretek visszakereséséhez

**Megvalósítási megközelítés:**
- Biztosítsa a teljesen offline működést a betegek adatainak védelméért
- Valósítson meg orvosi terminológia-ellenőrzést és javaslatokat
- Adjon hozzá naplózást a szabályozási megfelelőség érdekében
- Tervezze meg az integrációt a meglévő elektronikus egészségügyi nyilvántartási rendszerekkel

## Teljesítményoptimalizálási stratégiák

### Hardvertudatos fejlesztés

**NPU-optimalizálás**
- Tervezze úgy az alkalmazásokat, hogy kihasználják a Copilot+ PC-k NPU-képességeit
- Valósítson meg zökkenőmentes visszaállást GPU-ra/NPU nélküli eszközökön CPU-ra
- Optimalizálja a modellformátumokat az NPU-specifikus gyorsításhoz
- Kövesse nyomon az NPU kihasználtságát és hőmérsékleti jellemzőit

**Memóriakezelés**
- Valósítson meg hatékony modellbetöltési és gyorsítótárazási stratégiákat
- Használjon memóriatérképezést a nagy modellek indítási idejének csökkentésére
- Tervezzen memóriahatékony alkalmazásokat korlátozott erőforrású eszközökhöz
- Alkalmazzon modellkvantálást a memóriahasználat optimalizálására

**Energiahatékonyság**
- Optimalizálja az AI-műveleteket az energiafogyasztás minimalizálására
- Valósítson meg adaptív feldolgozást az akkumulátor állapota alapján
- Tervezzen hatékony háttérfeldolgozást a folyamatos AI-műveletekhez
- Használjon energiafogyasztás-profilozó eszközöket az energiafelhasználás optimalizálására

### Skálázhatósági szempontok

**Többszálúság**
- Tervezzen szálbiztos AI-műveleteket a párhuzamos feldolgozáshoz
- Valósítson meg hatékony munkamegosztást a rendelkezésre álló magok között
- Használjon async/await mintákat a nem blokkoló AI-műveletekhez
- Tervezze meg a szálkészlet optimalizálását a különböző hardverkonfigurációkhoz

**Gyorsítótárazási stratégiák**
- Valósítson meg intelligens gyorsítótárazást a gyakran használt AI-műveletekhez
- Tervezzen gyorsítótár-érvénytelenítési stratégiákat a modellfrissítésekhez
- Használjon tartós gyorsítótárazást a költséges előfeldolgozási műveletekhez
- Valósítson meg elosztott gyorsítótárazást többfelhasználós esetekhez

## Biztonsági és adatvédelmi bevált módszerek

### Adatvédelem

**Helyi feldolgozás**
- Gondoskodjon róla, hogy az érzékeny adatok soha ne hagyják el a helyi eszközt
- Valósítson meg biztonságos tárolást az AI-modellek és az ideiglenes adatok számára
- Használja a Windows biztonsági funkcióit az alkalmazások elkülönítéséhez
- Titkosítsa a tárolt modelleket és a köztes feldolgozási eredményeket

**Modellbiztonság**
- Betöltés és végrehajtás előtt ellenőrizze a modell sértetlenségét
- Valósítson meg biztonságos modellfrissítési mechanizmusokat
- Használjon aláírt modelleket a manipuláció megelőzésére
- Alkalmazzon hozzáférés-vezérlést a modellfájlokhoz és konfigurációkhoz

### Megfelelőségi szempontok

**Szabályozási megfelelőség**
- Úgy tervezze meg az alkalmazásokat, hogy megfeleljenek a GDPR, a HIPAA és más szabályozási követelményeknek
- Valósítson meg naplózást az AI döntéshozatali folyamataihoz
- Biztosítson átláthatósági funkciókat az AI által létrehozott eredményekhez
- Tegye lehetővé a felhasználóknak az AI-adatfeldolgozás szabályozását

**Vállalati biztonság**
- Integrálja a Windows vállalati biztonsági házirendjeit
- Támogassa a felügyelt üzembe helyezést vállalati felügyeleti eszközökkel
- Valósítson meg szerepköralapú hozzáférés-vezérlést az AI-funkciókhoz
- Biztosítson felügyeleti vezérlőket az AI-funkciókhoz

## Hibaelhárítás és hibakeresés

### Gyakori fejlesztési kihívások

**Buildkonfigurációs problémák**
- Gondoskodjon az ARM64 platformkonfigurációról a Windows AI API-mintákhoz
- Ellenőrizze a Windows App SDK verziókompatibilitását (Az 1.8.1-es vagy újabb verzió szükséges)
- Ellenőrizze, hogy a csomagidentitás megfelelően van-e konfigurálva (a Windows AI API-khoz szükséges)
- Ellenőrizze, hogy a buildeszközök támogatják-e a célkeretrendszer verzióját

**Modellbetöltési problémák**
- Ellenőrizze az ONNX-modellek Windows ML-lel való kompatibilitását
- Ellenőrizze a modellfájlok sértetlenségét és a formátumkövetelményeket
- Ellenőrizze az adott modellek hardverkövetelményeit
- Hibakereséssel tárja fel a modellbetöltés közbeni memóriafoglalási problémákat
- Gondoskodjon a hardveres gyorsításhoz szükséges végrehajtásszolgáltató regisztrálásáról

**Az üzembe helyezési mód szempontjai**
- **Önálló mód**: Teljes mértékben támogatott, nagyobb üzembe helyezési mérettel
- **Keretrendszerfüggő mód**: Kisebb méretű, de megosztott futtatókörnyezetet igényel
- **Csomagolatlan alkalmazások**: A Windows AI API-k már nem támogatják
- Használja a `dotnet run -p:Platform=ARM64 -p:SelfContained=true` önálló ARM64-üzembe helyezéshez

**Teljesítményproblémák**
- Profilozza az alkalmazás teljesítményét különböző hardverkonfigurációkon
- Azonosítsa az AI-feldolgozási folyamatok szűk keresztmetszeteit
- Optimalizálja az adat-előfeldolgozási és -utófeldolgozási műveleteket
- Valósítson meg teljesítményfigyelést és riasztásokat

**Integrációs nehézségek**
- A megfelelő hibakezeléssel hárítsa el az API-integrációs problémákat
- Ellenőrizze a bemeneti adatformátumokat és az előfeldolgozási követelményeket
- Alaposan tesztelje a szélső eseteket és a hibafeltételeket
- Valósítson meg átfogó naplózást az éles környezetbeli problémák hibakereséséhez

### Hibakeresési eszközök és módszerek

**Visual Studio-integráció**
- Használja az AI Toolkit hibakeresőjét a modellvégrehajtás elemzéséhez
- Valósítson meg teljesítményprofilozást az AI-műveletekhez
- Hibakeresse az aszinkron AI-műveleteket megfelelő kivételkezeléssel
- Használjon memóriaprofilozó eszközöket az optimalizáláshoz

**Windows AI Foundry-eszközök**
- Használja a Foundry Local CLI-t a modellek teszteléséhez és ellenőrzéséhez
- Használja a Windows AI API-tesztelő eszközeit az integráció ellenőrzéséhez
- Valósítson meg egyéni naplózást az AI-műveletek monitorozásához
- Készítsen automatizált teszteket az AI-funkciók megbízhatóságának biztosítására

## Alkalmazásai jövőbiztossá tétele

### Új technológiák

**Következő generációs hardver**
- Tervezzen olyan alkalmazásokat, amelyek kihasználják a jövőbeli NPU-képességeket
- Készüljön fel a nagyobb méretű és összetettebb modellekre
- Valósítson meg a fejlődő hardverhez alkalmazkodó architektúrákat
- A jövőbeli kompatibilitás érdekében vegye fontolóra kvantumszámításhoz előkészített algoritmusok használatát

**Fejlett AI-képességek**
- Készüljön fel a többféle adattípusra kiterjedő multimodális AI-integrációra
- Tervezzen valós idejű, több eszköz közötti együttműködő AI-t
- Tervezzen a föderált tanulási képességekhez
- Vegye fontolóra a peremhálózati és felhőalapú intelligencia hibrid architektúráit

### Folyamatos tanulás és alkalmazkodás

**Modellfrissítések**
- Valósítson meg zökkenőmentes modellfrissítési mechanizmusokat
- Tervezze meg az alkalmazásokat úgy, hogy alkalmazkodjanak a fejlettebb modellképességekhez
- Tervezze meg a visszamenőleges kompatibilitást a meglévő modellekkel
- Valósítson meg A/B tesztelést a modellek teljesítményének értékeléséhez

**Funkciók továbbfejlesztése**
- Tervezzen moduláris architektúrákat, amelyek támogatják az új AI-képességeket
- Tervezze meg a fejlődő Windows AI API-k integrálását
- Valósítson meg funkciókapcsolókat a képességek fokozatos bevezetéséhez
- Tervezzen olyan felhasználói felületeket, amelyek alkalmazkodnak a továbbfejlesztett AI-funkciókhoz

## Összegzés

A Windows Edge AI fejlesztése a nagy teljesítményű AI-képességek és a robusztus, biztonságos, skálázható Windows-platform találkozását jelenti. A Windows AI Foundry ökoszisztémájának elsajátításával a fejlesztők kivételes felhasználói élményt nyújtó intelligens alkalmazásokat készíthetnek, miközben a lehető legmagasabb szintű adatvédelmet, biztonságot és teljesítményt biztosítják.

A Windows AI API-k, a Foundry Local és a Windows ML együtt páratlan alapot biztosítanak az intelligens Windows-alkalmazások következő generációjának létrehozásához. Az AI folyamatos fejlődésével a Windows-platform gondoskodik róla, hogy alkalmazásai együtt fejlődjenek az új technológiákkal, miközben megőrzik kompatibilitásukat és teljesítményüket a Windows-hardverek sokféleségén.

Akár fogyasztói alkalmazásokat, vállalati megoldásokat vagy speciális iparági eszközöket készít, a Windows Edge AI fejlesztése lehetővé teszi, hogy intelligens, reszponzív és mélyen integrált élményeket hozzon létre, amelyek kihasználják a modern Windows-eszközökben rejlő teljes lehetőséget.

## További források

### Dokumentáció és tananyagok
- [Windows AI Foundry dokumentáció](https://learn.microsoft.com/windows/ai/)
- [Windows AI API-k referenciája](https://learn.microsoft.com/windows/ai/apis/)
- [Kezdje el alkalmazások fejlesztését a Windows AI API-kkal](https://learn.microsoft.com/windows/ai/apis/model-setup)
- [Bevezetés a Foundry Local használatába](https://learn.microsoft.com/windows/ai/foundry-local/get-started/)
- [A Windows ML áttekintése](https://learn.microsoft.com/windows/ai/new-windows-ml/overview/)
- [A Windows App SDK rendszerkövetelményei](https://docs.microsoft.com/windows/apps/windows-app-sdk/system-requirements)
- [A Windows App SDK fejlesztői környezetének beállítása](https://docs.microsoft.com/windows/apps/windows-app-sdk/set-up-your-development-environment)
- 

### Mintatárolók és kód
- [Windows App SDK Samples – Windows AI Foundry](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsAIFoundry)
- [Windows App SDK Samples – Windows ML](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML)
- [ONNX Runtime-következtetési példák](https://github.com/microsoft/onnxruntime-inference-examples)
- [Windows App SDK Samples-tároló](https://github.com/microsoft/WindowsAppSDK-Samples)

### Fejlesztői eszközök
- [AI Toolkit a Visual Studio Code-hoz](https://learn.microsoft.com/windows/ai/toolkit/)
- [AI Dev Gallery](https://learn.microsoft.com/windows/ai/ai-dev-gallery/)
- [Windows AI-minták](https://learn.microsoft.com/windows/ai/samples/)
- [Modellkonvertáló eszközök](https://code.visualstudio.com/docs/intelligentapps/modelconversion)

### Technikai támogatás
- [Windows ML-dokumentáció](https://learn.microsoft.com/windows/ai/new-windows-ml/overview)
- [ONNX Runtime-dokumentáció](https://onnxruntime.ai/docs/)
- [Windows App SDK-dokumentáció](https://docs.microsoft.com/windows/apps/windows-app-sdk/)
- [Hibák jelentése – Windows App SDK Samples](https://github.com/microsoft/WindowsAppSDK-Samples/issues)

### Közösség és támogatás
- [Windows-fejlesztői közösség](https://developer.microsoft.com/en-us/windows/)
- [Windows AI Foundry blog](https://blogs.windows.com/windowsdeveloper/)
- [Microsoft Learn AI-képzés](https://learn.microsoft.com/training/browse/?products=windows&subjects=artificial-intelligence)

---

*Ez az útmutató a Windows AI ökoszisztémájának gyors fejlődésével együtt folyamatosan frissül. A rendszeres frissítések biztosítják, hogy összhangban maradjon a platform legújabb képességeivel és a fejlesztés bevált módszereivel.*

[08. Gyakorlati útmutató a Microsoft Foundry Local használatához – teljes fejlesztői eszköztár](../Module08/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->