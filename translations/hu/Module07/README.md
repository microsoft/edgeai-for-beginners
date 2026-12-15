# 07. fejezet: EdgeAI-minták

Az Edge AI a mesterséges intelligencia és az edge computing találkozása: lehetővé teszi az intelligens feldolgozást közvetlenül az eszközökön, felhőkapcsolat nélkül. Ez a fejezet öt különböző, eltérő platformokon és keretrendszerekkel megvalósított EdgeAI-megoldást mutat be, szemléltetve az AI peremhálózaton történő futtatásának sokoldalúságát és erejét.

## 1. EdgeAI az NVIDIA Jetson Orin Nano eszközön

Az NVIDIA Jetson Orin Nano áttörést jelent a hozzáférhető edge AI-számítástechnikában: akár 67 TOPS AI-teljesítményt nyújt kompakt, hitelkártya-méretű kivitelben. Ez a nagy teljesítményű edge AI-platform széles körben elérhetővé teszi a generatív AI-fejlesztést a hobbisták, diákok és professzionális fejlesztők számára egyaránt.

### Főbb jellemzők
- Akár 67 TOPS AI-teljesítmény – 1,7-szerese az elődjéének
- 1024 CUDA-mag és akár 32 Tensor Core az AI-feldolgozáshoz
- 6 magos, 64 bites Arm Cortex-A78AE v8.2 CPU, legfeljebb 1,5 GHz-es frekvenciával
- Mindössze $249, így a fejlesztők, diákok és alkotók számára elérhető legolcsóbb és legkönnyebben hozzáférhető platformot kínálja

### Alkalmazások
A Jetson Orin Nano kiválóan alkalmas modern generatív AI-modellek, többek között vision transformer modellek, nagy nyelvi modellek és látás-nyelvi modellek futtatására. Kifejezetten GenAI-használati esetekre tervezték, és most már több LLM is futtatható egy tenyérnyi eszközön. Népszerű felhasználási területei közé tartoznak az AI-alapú robotok, az intelligens drónok és kamerák, valamint az autonóm edge-eszközök.

**További információ**: [Az NVIDIA Jetson Orin Nano SuperComputer eszköze: az EdgeAI következő nagy dobása](https://medium.com/data-science-in-your-pocket/nvidias-jetson-orin-nano-supercomputer-the-next-big-thing-in-edgeai-e9eff687ae62)

## 2. EdgeAI mobilalkalmazásokban .NET MAUI és ONNX Runtime GenAI használatával

Ez a megoldás bemutatja, hogyan integrálható a generatív AI és a nagy nyelvi modellek (LLM-ek) platformfüggetlen mobilalkalmazásokba a .NET MAUI segítségével (többplatformos alkalmazásfelület) és az ONNX Runtime GenAI használatával. Ezzel a megközelítéssel a .NET-fejlesztők kifinomult, AI-alapú mobilalkalmazásokat készíthetnek, amelyek natívan futnak Android- és iOS-eszközökön.

### Főbb jellemzők
- A .NET MAUI keretrendszerre épül, így egyetlen kódbázissal készíthetők Android- és iOS-alkalmazások
- Az ONNX Runtime GenAI-integráció lehetővé teszi a generatív AI-modellek közvetlen futtatását mobileszközökön
- Támogatja a mobileszközökhöz igazított hardveres gyorsítók, köztük a CPU, a GPU és a speciális mobil AI-processzorok használatát
- Az ONNX Runtime-on keresztül platformspecifikus optimalizációkat is kínál, például CoreML-t iOS-hez és NNAPI-t Androidhoz
- Megvalósítja a teljes generatív AI-folyamatot, beleértve az elő- és utófeldolgozást, a következtetést, a logits feldolgozását, a keresést és mintavételezést, valamint a KV-gyorsítótár kezelését

### Fejlesztési előnyök
A .NET MAUI megközelítés lehetővé teszi, hogy a fejlesztők a már meglévő C# és .NET-ismereteiket használják fel platformfüggetlen AI-alkalmazások fejlesztésekor. Az ONNX Runtime GenAI keretrendszer számos modellarchitektúrát támogat, többek között a Llama, a Mistral, a Phi és a Gemma modelleket. Az optimalizált ARM64-kernelek felgyorsítják az INT4-kvantált mátrixszorzást, így hatékony teljesítményt biztosítanak a mobilhardvereken, miközben megmarad a megszokott .NET-fejlesztési élmény.

### Felhasználási területek
Ez a megoldás ideális azoknak a fejlesztőknek, akik .NET-technológiákkal szeretnének AI-alapú mobilalkalmazásokat készíteni, például intelligens csevegőrobotokat, képfelismerő alkalmazásokat, nyelvfordító eszközöket és személyre szabott ajánlórendszereket, amelyek fokozott adatvédelem és offline működés érdekében teljes egészében az eszközön futnak.

**További információ**: [.NET MAUI ONNX Runtime GenAI-példa](https://github.com/microsoft/onnxruntime-genai/tree/jialli/genny-maui/examples/csharp/GennyMaui)

## 3. EdgeAI az Azure-ban, Small Language Models Engine használatával

A Microsoft Azure-alapú EdgeAI-megoldása a kis nyelvi modellek (SLM-ek) hatékony telepítésére összpontosít hibrid felhő-edge környezetekben. Ez a megközelítés áthidalja a felhőszintű AI-szolgáltatások és az edge-eszközökön történő telepítés követelményei közötti szakadékot.

### Az architektúra előnyei
- Zökkenőmentes integráció az Azure AI-szolgáltatásokkal
- Futtassa az SLM-eket/LLM-eket és multimodális modelleket az eszközön és a felhőben, az ONNX Runtime használatával
- Nagyvállalati méretű telepítésre optimalizálva
- A modellek folyamatos frissítésének és kezelésének támogatása

### Felhasználási területek
Az Azure EdgeAI-megvalósítás kiválóan alkalmas olyan helyzetekre, amelyek vállalati szintű AI-telepítést igényelnek felhőalapú felügyeleti lehetőségekkel. Ilyen például az intelligens dokumentumfeldolgozás, a valós idejű elemzés, valamint a felhő és az edge számítási erőforrásait egyaránt kihasználó hibrid AI-munkafolyamatok.

**További információ**: [Azure EdgeAI SLM Engine](https://github.com/microsoft/onnxruntime-genai/tree/main/examples/slm_engine)

## [4. EdgeAI Windows ML használatával](./windowdeveloper.md)

A Windows ML a Microsoft legmodernebb, nagy teljesítményű eszközön futó modellkövetkeztetésre és egyszerűsített telepítésre optimalizált futtatókörnyezete, amely a Windows AI Foundry alapjául szolgál. A platform lehetővé teszi, hogy a fejlesztők a számítógépek hardverének teljes képességkészletét kihasználó, AI-alapú Windows-alkalmazásokat készítsenek.

### Platformképességek
- Minden, 24H2-es vagy újabb verziót futtató Windows 11-es PC-n működik (26100-es buildtől) vagy újabb verziótól
- Minden x64 és ARM64 architektúrájú PC-hardveren működik, még az NPU-val vagy GPU-val nem rendelkező számítógépeken is
- Lehetővé teszi a fejlesztők számára, hogy saját modelleket használjanak, és hatékonyan telepítsék azokat a szilíciumipari partnerek – köztük az AMD, az Intel, az NVIDIA és a Qualcomm – CPU-, GPU- és NPU-hardvereire
- Az infrastruktúra-API-k használatával a fejlesztőknek többé nem kell külön alkalmazásverziókat készíteniük a különböző hardverek támogatásához

### Fejlesztői előnyök
A Windows ML elrejti a hardver és a végrehajtási szolgáltatók részleteit, így Ön a kódírásra összpontosíthat. Ráadásul a Windows ML automatikusan frissül, és támogatja a legújabb NPU-kat, GPU-kat és CPU-kat, amint azok megjelennek. A platform egységes keretrendszert kínál az AI-fejlesztéshez a sokféle Windows-hardverkörnyezetben.

**További információ**: 
- [A Windows ML áttekintése](https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/overview)
- [Windows EdgeAI-fejlesztési útmutató](./windowdeveloper.md) – Átfogó útmutató a Windows Edge AI fejlesztéséhez

## [5. EdgeAI Foundry Local-alkalmazásokkal](./foundrylocal.md)

A Foundry Local lehetővé teszi a Windows- és Mac-fejlesztők számára, hogy lokális erőforrásokkal Retrieval Augmented Generation (RAG) alkalmazásokat készítsenek .NET-ben, a helyi nyelvi modelleket szemantikus keresési képességekkel ötvözve. Ez a megközelítés az adatvédelemre összpontosító AI-megoldásokat kínál, amelyek teljes egészében helyi infrastruktúrán működnek.

### Műszaki architektúra
- A Phi nyelvi modellt, a helyi beágyazásokat és a Semantic Kernelt ötvözi egy RAG-forgatókönyv létrehozásához
- A beágyazásokat vektorként használja (tömböket) – lebegőpontos értékekből álló tömböket, amelyek a tartalmat és annak szemantikai jelentését képviselik
- A Semantic Kernel a fő vezérlőként működik, integrálja a Phi-t és a Smart Components összetevőket egy zökkenőmentes RAG-folyamat létrehozásához
- Támogatja a helyi vektoradatbázisokat, köztük az SQLite-ot és a Qdrantot

### A megvalósítás előnyei
A RAG, vagyis a Retrieval Augmented Generation egyszerűen fogalmazva annyit tesz: „keress meg valamit, és tedd bele az utasításba”. Ez a helyi megvalósítás biztosítja az adatok védelmét, miközben egyéni tudásbázisokra támaszkodó, intelligens válaszokat ad. Különösen hasznos olyan nagyvállalati helyzetekben, ahol fontos az adatok feletti rendelkezés és az offline működés.

**További információ**: 
- [Foundry Local](./foundrylocal.md)
- [Foundry Local RAG-minták](https://github.com/microsoft/Foundry-Local/tree/main/samples/dotNET/rag)

### Windows Foundry Local

A Microsoft Foundry Local ONNX Runtime-alapú, OpenAI-kompatibilis REST-kiszolgálót biztosít a modellek helyi, Windows rendszeren történő futtatásához. Az alábbiakban egy rövid, ellenőrzött összefoglaló olvasható; a teljes részletekért tekintse meg a hivatalos dokumentációt.

- Első lépések: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- Architektúra: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- CLI-referencia: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- A teljes Windows-útmutató ebben a repóban: [foundrylocal.md](./foundrylocal.md)

Telepítés vagy frissítés Windows rendszeren (cmd.exe):
```cmd
winget install Microsoft.FoundryLocal
winget upgrade --id Microsoft.FoundryLocal
foundry --version
```

A CLI-kategóriák áttekintése:
```cmd
foundry model --help
foundry server --help
foundry cache --help
```

Modell futtatása és a dinamikus végpont megkeresése:
```cmd
foundry run qwen3-0.6b
foundry server status
```

A Windows Foundry Local v2.5.0 példájában a `qwen3-0.6b` a CLI-aliasként szolgál. A modellek és változatok elérhetősége a céleszköztől függhet; a katalógus részleteiért tekintse meg a [Foundry Local útmutatót](./foundrylocal.md) .

Gyors REST-ellenőrzés a modellek listázásához (a PORT helyére írja be az állapotból kapott értéket):
```cmd
curl -s http://localhost:PORT/v1/models
```

Tippek:
- SDK-integráció: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- Saját modell használata (fordítás): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## Windows EdgeAI-fejlesztési források

A kifejezetten Windows-platformra fejlesztők számára átfogó útmutatót készítettünk, amely a teljes Windows EdgeAI-ökoszisztémát bemutatja. Ez az anyag részletes információkat nyújt a Windows AI Foundryról, többek között az API-król, az eszközökről és a Windows-alapú EdgeAI-fejlesztés bevált módszereiről.

### Windows AI Foundry platform
A Windows AI Foundry platform átfogó eszköz- és API-készletet kínál, amelyet kifejezetten Windows-eszközökön történő Edge AI-fejlesztésre terveztek. Ide tartozik az NPU-gyorsítású hardverek speciális támogatása, a Windows ML-integráció és a platformspecifikus optimalizálási technikák.

**Átfogó útmutató**: [Windows EdgeAI-fejlesztési útmutató](./windowdeveloper.md)

Az útmutató a következőket tartalmazza:
- A Windows AI Foundry platform és összetevőinek áttekintése
- Phi Silica API a hatékony NPU-hardveres következtetéshez
- Számítógépes látási API-k képfeldolgozáshoz és OCR-hez
- A Windows ML futtatókörnyezet integrálása és optimalizálása
- Foundry Local CLI a helyi fejlesztéshez és teszteléshez
- Hardveroptimalizálási stratégiák Windows-eszközökhöz
- Gyakorlati megvalósítási példák és bevált módszerek

### [AI Toolkit az Edge AI fejlesztéséhez](./aitoolkit.md)
A Visual Studio Code-ot használó fejlesztők számára az AI Toolkit bővítmény átfogó fejlesztőkörnyezetet biztosít Edge AI-alkalmazások készítéséhez, teszteléséhez és telepítéséhez. Ez az eszközkészlet egyszerűsíti az Edge AI-fejlesztés teljes munkafolyamatát a VS Code-on belül.

**Fejlesztési útmutató**: [AI Toolkit az Edge AI fejlesztéséhez](./aitoolkit.md)

Az AI Toolkit útmutatója a következőket ismerteti:
- Modellek felkutatása és kiválasztása edge-eszközön történő telepítéshez
- Helyi tesztelési és optimalizálási munkafolyamatok
- ONNX- és Ollama-integráció edge-modellekhez
- Modellkonverziós és kvantálási technikák
- Ügynökök fejlesztése edge-esetekhez
- Teljesítményértékelés és -felügyelet
- Felkészülés a telepítésre és bevált módszerek

## Összegzés

Ez az öt EdgeAI-megvalósítás jól szemlélteti a ma elérhető edge AI-megoldások érettségét és sokféleségét. A Jetson Orin Nano hardveres gyorsítású edge-eszközeitől az olyan szoftveres keretrendszerekig, mint az ONNX Runtime GenAI és a Windows ML, a fejlesztők eddig soha nem látott választékból választhatnak az intelligens alkalmazások peremhálózaton való telepítéséhez. 

E platformok közös jellemzője az AI-képességek széles körű hozzáférhetővé tétele: a kifinomult gépi tanulás így különböző tudásszintű fejlesztők és felhasználási esetek számára is elérhetővé válik. Akár mobilalkalmazásokat, asztali szoftvereket vagy beágyazott rendszereket fejleszt, ezek az EdgeAI-megoldások biztos alapot nyújtanak az intelligens alkalmazások következő generációjához, amelyek hatékonyan és biztonságosan működnek a peremhálózaton.

Mindegyik platform egyedi előnyöket kínál: a Jetson Orin Nano hardveres gyorsítású edge-számítástechnikához, az ONNX Runtime GenAI platformfüggetlen mobilfejlesztéshez, az Azure EdgeAI nagyvállalati felhő-edge integrációhoz, a Windows ML natív Windows-alkalmazásokhoz, a Foundry Local pedig adatvédelem-központú RAG-megvalósításokhoz ideális. Együtt átfogó ökoszisztémát biztosítanak az EdgeAI-fejlesztéshez.

[Következő: AI Toolkit](aitoolkit.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->