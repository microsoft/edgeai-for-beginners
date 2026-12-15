# 03. fejezet: Kis nyelvi modellek üzembe helyezése (SLM-ek)

Ez az átfogó fejezet a kis nyelvi modellek teljes életciklusát mutatja be (SLM-ek) üzembe helyezését, az elméleti alapoktól és a gyakorlati megvalósítási stratégiáktól kezdve az éles használatra kész, konténerizált megoldásokig. A fejezet három egymásra épülő szakaszból áll, amelyek az alapfogalmaktól a haladó üzembe helyezési forgatókönyvekig vezetik az olvasót.

## A fejezet felépítése és tanulási útvonala

### **[1. szakasz: Az SLM-ek haladó szintű megismerése – alapok és optimalizálás](./01.SLMAdvancedLearning.md)**
A nyitó szakasz megteremti a kis nyelvi modellek és az éles peremhálózati MI-megoldásokban betöltött stratégiai szerepük megértéséhez szükséges elméleti alapokat. A szakasz témái:

- **Paraméterek szerinti osztályozási keretrendszer**: Az SLM-kategóriák részletes bemutatása, a mikro-SLM-ektől (100 millió–1,4 milliárd paraméter) a közepes SLM-ekig (14–30 milliárd paraméter); különös tekintettel az olyan modellekre, mint a Phi-4-mini-3.8B, a Qwen3 sorozat és a Google Gemma3, valamint az egyes modellkategóriák hardverigényére és memóriaigényére
- **Haladó optimalizálási technikák**: A kvantálási módszerek átfogó ismertetése a Llama.cpp, a Microsoft Olive és az Apple MLX keretrendszerek használatával, beleértve a korszerű, 1 bites BitNET-kvantálást is, gyakorlati kódpéldákkal a kvantálási folyamatokról és a teljesítménytesztek eredményeiről
- **Modellbeszerzési stratégiák**: A Hugging Face ökoszisztéma és az Azure AI Foundry Model Catalog részletes elemzése vállalati szintű SLM-ek üzembe helyezéséhez, kódmintákkal a modellek programozott letöltéséhez, ellenőrzéséhez és formátumkonvertálásához
- **Fejlesztői API-k**: Kódpéldák Python, C++ és C nyelven# annak bemutatására, hogyan tölthetők be a modellek, hogyan végezhető következtetés, és hogyan integrálhatók olyan népszerű keretrendszerekkel, mint a PyTorch, a TensorFlow és az ONNX Runtime

Ez az alapozó szakasz a működési hatékonyság, az üzembe helyezési rugalmasság és a költséghatékonyság közötti egyensúlyra helyezi a hangsúlyt, amely az SLM-eket ideálissá teszi a peremhálózati számítástechnikai környezetekben. Gyakorlati kódpéldákat is tartalmaz, amelyeket a fejlesztők közvetlenül felhasználhatnak projektjeikben.

### **[2. szakasz: Üzembe helyezés helyi környezetben – adatvédelem-központú megoldások](./02.DeployingSLMinLocalEnv.md)**
A második szakasz az elmélettől a gyakorlati megvalósítás felé lép tovább, és az adatszuverenitást, valamint a működési önállóságot előtérbe helyező helyi üzembe helyezési stratégiákra összpontosít. Főbb témái:

- **Az Ollama univerzális platform**: A platformfüggetlen üzembe helyezés átfogó bemutatása, különös tekintettel a fejlesztőbarát munkafolyamatokra, a modell életciklusának kezelésére és a Modelfile-okkal történő testreszabásra, teljes REST API-integrációs példákkal és CLI-automatizálási szkriptekkel
- **Microsoft Foundry Local**: Vállalati szintű üzembe helyezési megoldások ONNX-alapú optimalizálással, Windows ML-integrációval és átfogó biztonsági funkciókkal, valamint C-# és Python-kódpéldákkal a natív alkalmazásokba történő integrációhoz
- **Összehasonlító elemzés**: Részletes keretrendszer-összehasonlítás a műszaki architektúra, a teljesítményjellemzők és a felhasználási esetek optimalizálására vonatkozó útmutatás alapján, valamint tesztkóddal a következtetési sebesség és a memóriahasználat különböző hardvereken történő méréséhez
- **API-integráció**: Példaalkalmazások, amelyek bemutatják, hogyan hozhatók létre webszolgáltatások, csevegőalkalmazások és adatfeldolgozási folyamatok helyi SLM-ek használatával, Node.js-, Python Flask-/FastAPI- és ASP.NET Core-példákkal
- **Tesztelési keretrendszerek**: Automatizált tesztelési módszerek a modellek minőségbiztosításához, beleértve az SLM-megvalósítások egység- és integrációs tesztjeit

Ez a szakasz gyakorlati útmutatást nyújt azoknak a szervezeteknek, amelyek az üzembe helyezési környezetük feletti teljes ellenőrzés fenntartása mellett szeretnének adatvédelmet biztosító MI-megoldásokat bevezetni. Az igényekhez igazítható, azonnal használható kódmintákat is tartalmaz.

### **[3. szakasz: Üzembe helyezés felhőben, konténerek használatával – megoldások éles környezetekhez](./03.DeployingSLMinCloud.md)**
A záró szakasz a haladó, konténerizált üzembe helyezési stratégiák bemutatásával teljesedik ki, elsődleges esettanulmányként a Microsoft Phi-4-mini-instruct modellt használva. A szakasz témái:

- **Üzembe helyezés vLLM-mel**: Nagy teljesítményű következtetésoptimalizálás OpenAI-kompatibilis API-kkal, haladó GPU-gyorsítással és éles környezetekhez megfelelő konfigurációval, teljes Dockerfile-okkal, Kubernetes-manifesztekkel és teljesítményhangolási paraméterekkel
- **Ollama-konténerek vezénylése**: Egyszerűsített üzembe helyezési munkafolyamatok Docker Compose használatával, modelloptimalizálási változatokkal és webes felületi integrációval, CI-/CD-folyamat-példákkal az automatizált üzembe helyezéshez és teszteléshez
- **Megvalósítás ONNX Runtime-mal**: Peremhálózati használatra optimalizált üzembe helyezés átfogó modellkonverzióval, kvantálási stratégiákkal és platformfüggetlen kompatibilitással, a modelloptimalizáláshoz és -üzembe helyezéshez szükséges részletes kódmintákkal
- **Felügyelet és megfigyelhetőség**: Prometheus-megvalósítás/Grafana-irányítópultok egyéni metrikákkal az SLM-ek teljesítményének felügyeletéhez, riasztási konfigurációkkal és napló-összesítéssel
- **Terheléselosztás és skálázás**: Gyakorlati példák a horizontális és vertikális skálázási stratégiákra, CPU-/és GPU-kihasználtság, valamint a kérések mintázatai alapján meghatározott automatikus skálázási konfigurációkkal
- **Biztonsági megerősítés**: A konténerek biztonságának bevált gyakorlatai, többek között a jogosultságok csökkentése, a hálózati szabályzatok és az API-kulcsokhoz, valamint a modellek eléréséhez szükséges hitelesítő adatok kezelése

Minden üzembe helyezési módszert teljes konfigurációs példák, tesztelési eljárások, éles használatra való felkészültséget ellenőrző listák és infrastruktúra-kódsablonok kísérnek, amelyeket a fejlesztők közvetlenül felhasználhatnak az üzembe helyezési munkafolyamataikban.

## A legfontosabb tanulási eredmények

A fejezet elvégzésével az olvasók elsajátítják a következőket:

1. **Stratégiai modellválasztás**: A paraméterhatárok megértése, valamint a megfelelő SLM-ek kiválasztása az erőforrás-korlátok és a teljesítményigények alapján
2. **Az optimalizálás mesterfokon**: Haladó kvantálási technikák alkalmazása különböző keretrendszerekben a teljesítmény és a hatékonyság közötti optimális egyensúly eléréséhez
3. **Rugalmas üzembe helyezés**: A szervezeti igények alapján választás a helyi, adatvédelem-központú megoldások és a skálázható, konténerizált üzembe helyezések között
4. **Felkészültség az éles használatra**: Felügyeleti, biztonsági és skálázási rendszerek konfigurálása vállalati szintű SLM-üzembe helyezésekhez

## Gyakorlati szemlélet és valós alkalmazások

A fejezet végig erősen gyakorlatorientált megközelítést követ, és többek között az alábbiakat mutatja be:

- **Gyakorlati példák**: Teljes konfigurációs fájlok, API-tesztelési eljárások és üzembe helyezési szkriptek
- **Teljesítménytesztelés**: A következtetési sebesség, a memóriahasználat és az erőforrásigény részletes összehasonlítása
- **Biztonsági szempontok**: Vállalati szintű biztonsági gyakorlatok, megfelelőségi keretrendszerek és adatvédelmi stratégiák
- **Bevált gyakorlatok**: Éles környezetben igazolt irányelvek a felügyelethez, a skálázáshoz és a karbantartáshoz

## Jövőbe mutató szemlélet

A fejezet a kibontakozó trendekkel kapcsolatos előretekintő gondolatokkal zárul, többek között az alábbi témákban:

- Hatékonyabb architektúrájú, fejlettebb modellek
- Szorosabb hardverintegráció speciális MI-gyorsítókkal
- Az ökoszisztéma fejlődése a szabványosítás és az együttműködési képesség irányába
- Az adatvédelmi és megfelelőségi követelmények által vezérelt vállalati bevezetési minták

Ez az átfogó megközelítés biztosítja, hogy az olvasók felkészülten nézhessenek szembe mind az SLM-ek üzembe helyezésének jelenlegi kihívásaival, mind a jövő technológiai fejleményeivel, és a szervezetük saját igényeihez és korlátaihoz igazodó, megalapozott döntéseket hozhassanak.

A fejezet egyszerre szolgál gyakorlati útmutatóként az azonnali megvalósításhoz és stratégiai forrásként a hosszú távú MI-üzembe helyezés megtervezéséhez. Hangsúlyozza a képességek, a hatékonyság és a működési kiválóság közötti kritikus egyensúlyt, amely meghatározza az SLM-ek sikeres üzembe helyezését.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->