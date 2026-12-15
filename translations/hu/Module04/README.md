# 04. fejezet: Modellformátum-konverzió és kvantálás – A fejezet áttekintése

Az EdgeAI megjelenése a modellformátum-konverziót és a kvantálást a kifinomult gépi tanulási képességek korlátozott erőforrású eszközökön való üzembe helyezésének alapvető technológiáivá tette. Ez az átfogó fejezet teljes útmutatót nyújt az éles környezetbe szánt modellek megértéséhez, megvalósításához és optimalizálásához.

## 📚 A fejezet felépítése és a tanulás útvonala

A fejezet hét, egymásra épülő szakaszból áll, amelyek mindegyike az előzőre építve nyújt átfogó ismereteket a modellek peremhálózati számításhoz való optimalizálásáról:

---

## [1. szakasz: A modellformátum-konverzió és a kvantálás alapjai](./01.Introduce.md)

### 🎯 Áttekintés
Ez az alapozó szakasz meghatározza a modellek peremhálózati számítási környezetekben történő optimalizálásának elméleti kereteit, áttekintve az 1 bites és 8 bites pontosság közötti kvantálási határokat és a legfontosabb formátumkonverziós stratégiákat.

**Fő témakörök:**
- Pontossági osztályozási keretrendszer (ultraalacsony, alacsony, közepes pontosság)
- A GGUF és az ONNX formátum előnyei és felhasználási területei
- A kvantálás előnyei az üzemeltetési hatékonyság és az üzembe helyezési rugalmasság szempontjából
- Teljesítménytesztek és memóriahasználati összehasonlítások

**Tanulási eredmények:**
- A kvantálási határok és osztályozások megértése
- A megfelelő formátumkonverziós technikák kiválasztása
- Fejlett optimalizálási stratégiák elsajátítása a peremhálózati üzembe helyezéshez

---

## [2. szakasz: Útmutató a Llama.cpp megvalósításához](./02.Llamacpp.md)

### 🎯 Áttekintés
Átfogó útmutató a Llama.cpp megvalósításához. Ez a hatékony C++-keretrendszer minimális beállítással teszi lehetővé a nagy nyelvi modellek hatékony következtetését különféle hardverkonfigurációkon.

**Fő témakörök:**
- Telepítés Windows, macOS és Linux rendszereken
- GGUF-formátumú konverzió és különféle kvantálási szintek (Q2_K – Q8_0)
- Hardveres gyorsítás CUDA, Metal, OpenCL és Vulkan használatával
- Python-integráció és éles környezetbe történő üzembe helyezési stratégiák

**Tanulási eredmények:**
- Platformfüggetlen telepítés és forráskódból történő összeállítás elsajátítása
- Modellkvantálási és -optimalizálási technikák megvalósítása
- Modellek üzembe helyezése kiszolgáló módban, REST API-integrációval

---

## [3. szakasz: A Microsoft Olive optimalizációs csomagja](./03.MicrosoftOlive.md)

### 🎯 Áttekintés
A Microsoft Olive bemutatása: egy hardvertudatos modelloptimalizáló eszközkészlet több mint 40 beépített optimalizációs összetevővel, amelyet vállalati szintű modellek különféle hardverplatformokon történő üzembe helyezésére terveztek.

**Fő témakörök:**
- Automatikus optimalizálási funkciók dinamikus és statikus kvantálással
- Hardvertudatos optimalizálás CPU-, GPU- és NPU-alapú üzembe helyezéshez
- Népszerű modellek támogatása (Llama, Phi, Qwen, Gemma) beépített
- Vállalati integráció az Azure ML-lel és az éles környezetek munkafolyamataival

**Tanulási eredmények:**
- Automatizált optimalizálás alkalmazása különféle modellarchitektúrákhoz
- Platformok közötti üzembe helyezési stratégiák megvalósítása
- Vállalati használatra kész optimalizálási folyamatok kialakítása

---

## [4. szakasz: Az OpenVINO eszközkészlet optimalizációs csomagja](./04.openvino.md)

### 🎯 Áttekintés
Az Intel OpenVINO eszközkészletének átfogó bemutatása: ez egy nyílt forráskódú platform nagy teljesítményű AI-megoldások felhőben, helyszíni és peremhálózati környezetekben történő üzembe helyezéséhez, fejlett neurális hálózati tömörítési keretrendszerrel (NNCF) képességekkel.

**Fő témakörök:**
- Platformok közötti üzembe helyezés hardveres gyorsítással (CPU, GPU, VPU, AI-gyorsítók)
- Neurális Hálózatok Tömörítési Keretrendszere (NNCF) fejlett kvantáláshoz és ritkításhoz
- Az OpenVINO GenAI használata nagy nyelvi modellek optimalizálására és üzembe helyezésére
- Vállalati szintű modellszerver-képességek és skálázható üzembehelyezési stratégiák

**Tanulási eredmények:**
- Az OpenVINO modellkonverziós és -optimalizálási munkafolyamatainak elsajátítása
- Fejlett kvantálási technikák megvalósítása az NNCF használatával
- Optimalizált modellek üzembe helyezése különféle hardverplatformokon a Model Server segítségével

---

## [5. szakasz: Az Apple MLX-keretrendszer részletes bemutatása](./05.AppleMLX.md)

### 🎯 Áttekintés
Az Apple MLX átfogó bemutatása. Ezt a forradalmi keretrendszert kifejezetten az Apple Silicon eszközökön történő hatékony gépi tanulásra tervezték, különös tekintettel a nagy nyelvi modellek képességeire és a helyi üzembe helyezésre.

**Fő témakörök:**
- Az egységesített memóriarchitektúra előnyei és a Metal Performance Shaders
- LLaMA, Mistral, Phi-3, Qwen és Code Llama modellek támogatása
- LoRA finomhangolás a modellek hatékony testreszabásához
- Hugging Face-integráció és kvantálástámogatás (4 és 8 bites)

**Tanulási eredmények:**
- Az Apple Silicon optimalizálásának elsajátítása LLM-ek üzembe helyezéséhez
- Finomhangolási és modell-testreszabási technikák megvalósítása
- Vállalati AI-alkalmazások fejlesztése fokozott adatvédelmi funkciókkal

---

## [6. szakasz: Az Edge AI fejlesztési munkafolyamatának összefoglalása](./06.workflow-synthesis.md)

### 🎯 Áttekintés
Az összes optimalizálási keretrendszer egységes munkafolyamatokba, döntési mátrixokba és bevált gyakorlatokba foglaló átfogó szintézis, amely különféle platformokon és felhasználási területeken – például mobil-, asztali és felhőkörnyezetekben – teszi lehetővé az Edge AI éles környezetben való üzembe helyezését.

**Fő témakörök:**
- Több optimalizálási keretrendszert integráló egységes munkafolyamat-architektúra
- A keretrendszer kiválasztását segítő döntési fák és a teljesítménybeli kompromisszumok elemzése
- Az éles környezetre való felkészültség ellenőrzése és átfogó üzembehelyezési stratégiák
- Jövőálló stratégiák a kialakulóban lévő hardverekhez és modellarchitektúrákhoz

**Tanulási eredmények:**
- A követelmények és korlátozások alapján történő szisztematikus keretrendszer-választás elsajátítása
- Éles környezetben használható Edge AI-folyamatok megvalósítása átfogó felügyelettel
- A feltörekvő technológiákkal és követelményekkel együtt fejlődő, alkalmazkodó munkafolyamatok tervezése

---

## [7. szakasz: A Qualcomm QNN optimalizációs csomagja](./07.QualcommQNN.md)

### 🎯 Áttekintés
A Qualcomm QNN átfogó bemutatása (Qualcomm Neural Network), egy egységes AI-következtetési keretrendszer, amely a Qualcomm heterogén számítási architektúráját – többek között a Hexagon NPU-t, az Adreno GPU-t és a Kryo CPU-t – használja ki a maximális teljesítmény és energiahatékonyság érdekében mobil- és peremeszközökön.

**Fő témakörök:**
- Heterogén számítás az NPU, GPU és CPU egységes elérésével
- Hardvertudatos optimalizálás Snapdragon platformokhoz, intelligens munkaterhelés-elosztással
- Fejlett kvantálási technikák (INT8, INT16, vegyes pontosság) mobil eszközökön történő üzembe helyezéshez
- Energiahatékony következtetés akkumulátorról működő eszközökhöz és valós idejű alkalmazásokhoz optimalizálva

**Tanulási eredmények:**
- A Qualcomm hardveres gyorsításának elsajátítása mobil AI üzembe helyezéséhez
- Energiahatékony optimalizálási stratégiák megvalósítása peremhálózati számításhoz
- Éles környezetben használható modellek üzembe helyezése a Qualcomm ökoszisztémájában, optimális teljesítménnyel

---

## 🎯 A fejezet tanulási eredményei

Az átfogó fejezet elvégzésével az olvasók a következőkre lesznek képesek:

### **Technikai jártasság**
- A kvantálási határok és gyakorlati alkalmazásaik alapos megértése
- Gyakorlati tapasztalat több optimalizálási keretrendszer használatában
- Az éles környezetbe történő üzembe helyezéshez szükséges készségek peremhálózati számítási környezetekben

### **Stratégiai ismeretek**
- Hardvertudatos optimalizálási lehetőségek kiválasztásának képessége
- Megalapozott döntéshozatal a teljesítménybeli kompromisszumokról
- Vállalati használatra kész üzembehelyezési és felügyeleti stratégiák

### **Teljesítménytesztek**

| Keretrendszer | Kvantálás | Memóriahasználat | Sebességnövekedés | Felhasználási terület |
|-----------|-------------|--------------|-------------------|----------|
| Llama.cpp | Q4_K_M | ~4 GB | 2–3x | Platformok közötti üzembe helyezés |
| Olive | INT4 | 60–75%-os csökkenés | 2–6x | Vállalati munkafolyamatok |
| OpenVINO | INT8/INT4 | 50–75%-os csökkenés | 2–5x | Intel-hardver optimalizálása |
| QNN | INT8/INT4 | 50–80%-os csökkenés | 5–15x | Qualcomm mobil/peremhálózati |
| MLX | 4 bites | ~4 GB | 2–4x | Apple Silicon optimalizálása |

## 🚀 Következő lépések és fejlett alkalmazások

- [Opcionális labor: Kvantált nyelvi modellek futtatása az NXP FRDM-i.MX95-ön](./examples/frdm-imx95/README.md)
  Futtasson egy kvantált GGUF-modellt az ARM64 CPU-n a llama.cpp segítségével, és próbáljon ki egy
  külön ONNX-teljesítménytesztet a CPU és a Neutron szolgáltató beállításaival.

Ez a fejezet teljes alapot nyújt a következőkhöz:
- Egyedi modellek fejlesztése meghatározott területekre
- Kutatás a peremhálózati AI optimalizálásáról
- Kereskedelmi AI-alkalmazások fejlesztése
- Nagyméretű, vállalati peremhálózati AI-üzembe helyezések

Ez a hét szakasz olyan átfogó eszköztárat biztosít, amely segít eligazodni a peremhálózati AI-modellek optimalizálásának és üzembe helyezésének gyorsan változó világában.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->