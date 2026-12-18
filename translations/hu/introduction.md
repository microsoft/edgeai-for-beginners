# Bevezetés az Edge AI-ba kezdőknek

![Bevezetés az Edge AI-ba](../../translated_images/hu/cover.eb18d1b9605d754b.webp)

Üdvözlünk az utadon, amelynek során megismerkedsz a **peremhálózati mesterséges intelligenciával** – egy forradalmi megközelítéssel, amely közvetlenül oda viszi az MI erejét, ahol az adatok keletkeznek, és ahol döntéseket kell hozni. Ez a bevezető megalapozza annak megértését, hogy miért jelenti az Edge AI az intelligens számítástechnika jövőjét, és hogyan sajátíthatod el a megvalósítását.

## Mi az Edge AI?

Az Edge AI alapvető változást jelent a hagyományos, felhőalapú MI-feldolgozáshoz képest: **helyi, eszközön futó intelligenciát**. Ahelyett, hogy az adatokat távoli szerverekre küldené, az Edge AI közvetlenül a peremeszközökön – okostelefonokon, IoT-érzékelőkön, ipari berendezéseken, autonóm járműveken és beágyazott rendszereken – dolgozza fel az információkat.

### Az Edge AI paradigmája

```
Traditional AI:     Device → Cloud → Processing → Response → Device
Edge AI:           Device → Local Processing → Immediate Response
```

Amikor egy alkalmazás felhőszolgáltatás hívása helyett helyben végez következtetést, elkerülheti a hálózati oda-vissza utat:
- **Alacsonyabb késleltetés** ha a modell és a szükséges adatok helyben rendelkezésre állnak; a tényleges válaszidő az eszköztől és a munkaterheléstől függ
- **Nagyobb ellenőrzés az adatok felett** mivel az alkalmazás helyben dolgozhatja fel az adatokat ahelyett, hogy felhőszolgáltatásnak küldené el őket
- **Offline működés** ha az alkalmazás, a modell és annak függőségei nem igényelnek hálózati kapcsolatot
- **Kevesebb adatátvitel** és potenciálisan kisebb felhőalapú számítási igény, a helyi hardver, energiafelhasználás és karbantartás költségeivel mérlegelve

## Miért fontos most az Edge AI?

### Az innováció tökéletes vihara

Három technológiai trend találkozott, amelyeknek köszönhetően az Edge AI nemcsak lehetségessé, hanem nélkülözhetetlenné is vált:

1. **Hardverforradalom**: A modern lapkakészletek (Apple Silicon, Qualcomm Snapdragon, NVIDIA Jetson) most már kompakt, energiahatékony csomagokban kínálnak MI-gyorsítást
2. **Modelloptimalizálás**: A kis nyelvi modellek (az SLM-ek) csökkenthetik a telepítés erőforrásigényét, de a minőség és az erőforrás-felhasználás a modelltől, a feladattól, a hardvertől és az optimalizálási módszertől függ
3. **Valós igények**: Az iparágaknak azonnali, privát és megbízható MI-re van szükségük, amelyet a felhőmegoldások nem tudnak biztosítani

### A legfontosabb üzleti hajtóerők

**Adatvédelem és megfelelőség**
- Egészségügy: A betegek adatainak védelme, valamint a szervezetre és a telepítésre vonatkozó követelmények betartása
- Pénzügy: Az adatkezelési és adatlokalizációs követelmények alkalmazása a tranzakciófeldolgozás során
- Gyártás: Az üzemi és tulajdonosi adatok védelme az illetéktelen hozzáféréstől

**Teljesítménykövetelmények**
- Autonóm járművek: Kritikus, életbevágó döntések ezredmásodpercek alatt
- Ipari automatizálás: Valós idejű minőség-ellenőrzés és biztonsági felügyelet
- Játék és AR/VR: A magával ragadó élményekhez észlelhetetlen késleltetés szükséges

**Gazdasági hatékonyság**
- Távközlés: IoT-érzékelők milliónyi adatának helyi feldolgozása
- Kiskereskedelem: Bolti elemzés hatalmas sávszélességköltségek nélkül
- Okosvárosok: Elosztott intelligencia több ezer eszközön

## Az Edge AI által átalakított iparágak

### 🏭 **Gyártás és Ipar 4.0**
- **Prediktív karbantartás**: Az ipari berendezéseken futó MI-modellek előre jelzik a meghibásodásokat
- **Minőség-ellenőrzés**: Valós idejű hibafelismerés a gyártósorokon
- **Biztonsági felügyelet**: A veszélyek azonnali észlelése és kezelése
- **Ellátási lánc**: Intelligens készletgazdálkodás minden csomópontban

**Példa a felhasználásra**: Egy helyi modell elemezheti a berendezések érzékelőinek adatait, és segíthet megjelölni a karbantartó csapat által kivizsgálandó állapotokat.

### 🏥 **Egészségügy és orvostechnikai eszközök**
- **Diagnosztikai képalkotás**: MI-alapú röntgen- és MRI-elemzés az ellátás helyszínén
- **Betegmegfigyelés**: Folyamatos állapotfelmérés viselhető eszközökkel
- **Sebészeti segítségnyújtás**: Valós idejű útmutatás a beavatkozások során
- **Gyógyszerkutatás**: Molekuláris szimulációk helyi feldolgozása

**Példa a felhasználásra**: A képalkotási munkafolyamatban az eszköz közelében futó modell segíthet előnyben részesíteni a klinikai felülvizsgálatra váró képeket. Minden klinikai felhasználás megfelelő validálást és felügyeletet igényel.

### 🚗 **Autonóm rendszerek és közlekedés**
- **Önvezető járművek**: Másodperc törtrésze alatt meghozott döntések a navigáció és a biztonság érdekében
- **Forgalomirányítás**: Intelligens kereszteződés-vezérlés és forgalomoptimalizálás
- **Járműflotta-üzemeltetés**: Valós idejű útvonal-optimalizálás és a járművek állapotának felügyelete
- **Logisztika**: Autonóm raktári robotok és kézbesítőrendszerek

**Példa a felhasználásra**: A jármű helyben dolgozhatja fel az érzékelők adatait a navigáció és a vezetéstámogató funkciók segítésére. A biztonságkritikus rendszerek szigorú validálást igényelnek.

### 🏙️ **Okosvárosok és infrastruktúra**
- **Közbiztonság**: Valós idejű fenyegetésészlelés és vészhelyzeti reagálás
- **Energiagazdálkodás**: Az intelligens villamosenergia-hálózat optimalizálása és a megújuló energia integrálása
- **Környezeti megfigyelés**: Levegőminőség, zajszennyezés és éghajlatváltozás követése
- **Várostervezés**: A forgalom elemzése és az infrastruktúra optimalizálása

**Példa a felhasználásra**: A forgalomirányító rendszer helyben dolgozhatja fel a kamerák vagy érzékelők adatait, és csak a forgalomirányításhoz szükséges információkat oszthatja meg.

### 📱 **Fogyasztói technológia és mobil eszközök**
- **Okostelefonos MI**: Továbbfejlesztett fényképezés, hangasszisztensek és személyre szabás
- **Okosotthonok**: Intelligens automatizálási és biztonsági rendszerek
- **Viselhető eszközök**: Egészségügyi megfigyelés és az edzés optimalizálása
- **Játék**: Valós idejű grafikai fejlesztések és a játékmenet optimalizálása

**Példa a felhasználásra**: A telefonok és a PC-k helyben futtathatnak kép- és nyelvi modelleket olyan funkciókhoz, mint a képfeljavítás vagy a fordítás.

## Kis nyelvi modellek: az Edge AI motorjai

### Mik azok a kis nyelvi modellek ((SLM-ek))?

A kis nyelvi modellek ((SLM-ek)) olyan nyelvi modellek, amelyeket úgy terveztek vagy alakítottak át, hogy kevesebb erőforrást igényeljenek, mint sok nagyméretű nyelvi modell. Méretük és képességeik modellenként eltérnek:

- **Phi-4**: Egy 14B paraméteres modellcsalád-tag, amelyet következtetési és nyelvi feladatokra terveztek
- **Gemma 3**: A Google modellcsaládja, amelynek változatai különböző méretűek és képességűek
- **Mistral**: Nyelvimodell-család; ellenőrizd a kiválasztott modell licencét és telepítési követelményeit
- **Qwen**: Többnyelvű modellcsalád, amelynek képességei és licencei verziónként eltérnek

### Az SLM-ek előnyei

| Jellemző | Nagy nyelvi modellek | Kis nyelvi modellek |
|------------|----------------------|----------------------|
| **Méret** | Gyakran nagy, de modellenként eltérő | Gyakran kisebb, de modellenként eltérő |
| **Memória** | A modelltől, a kontextustól és a kiszolgálási beállításoktól függ | A modelltől, a kvantálástól, a kontextustól és a futtatókörnyezettől függ |
| **Következtetési sebesség** | Mérd meg az adott modell és munkaterhelés esetén | Mérd meg a célkészüléken és az adott munkaterhelés mellett |
| **Telepítés** | Jellemzően szervereken üzemeltetik | Futtatható az igényeinek megfelelő PC-ken, telefonokon vagy beágyazott eszközökön |
| **Költség** | Folyamatos üzemeltetési és használati költségekkel járhat | Elkerülhetők bizonyos felhőalapú következtetési költségek, de a helyi hardver és energia továbbra is szükséges |
| **Adatvédelem** | Az adatkezelés a szolgáltatástól és a konfigurációtól függ | Helyi feldolgozással az adatok az eszközön tarthatók, ha az alkalmazás beállítása ezt lehetővé teszi |

### A teljesítmény reális értékelése

Az SLM-ek korlátozott erőforrású hardveren is hasznos feladatokat végezhetnek, de nincs olyan teljesítményadat, amely minden modellre és feladatra érvényes. Hasonlítsd össze a jelölteket reprezentatív promptokkal, és mérd a késleltetést, a minőséget és az erőforrás-felhasználást azon a hardveren, amelyen telepíteni tervezed őket.

A modelltől és a futtatókörnyezettől függően az SLM-alkalmazások támogathatják a párbeszédet, a kódolási segítségnyújtást, a fordítást és a dokumentumok összefoglalását.

## Tanulási célok

A kezdőknek szóló EdgeAI-kurzus elvégzésével képes leszel:

### 🎯 **Alapvető ismeretek**
- Megérteni az Edge AI elterjedése mögött álló műszaki és üzleti hajtóerőket
- Összehasonlítani az edge- és felhőalapú MI-architektúrákat, valamint a megfelelő felhasználási területeiket
- Azonosítani a különböző SLM-családok jellemzőit és képességeit
- Elemezni az Edge AI telepítéséhez szükséges hardverkövetelményeket

### 🛠️ **Műszaki készségek**
- SLM-ek telepítése különféle platformokon (Windows, mobil, beágyazott és hibrid felhő-edge környezetek)
- Modellek optimalizálása az edge korlátaihoz kvantálás, ritkítás és tömörítés segítségével
- Éles környezetre kész Edge AI-alkalmazások megvalósítása felügyelettel és skálázással
- Többügynökös rendszerek és függvényhívási keretrendszerek létrehozása összetett munkafolyamatokhoz

### 🏗️ **Gyakorlati megvalósítás**
- Csevegőalkalmazások létrehozása helyi modellváltással és beszélgetéskezeléssel
- RAG-rendszerek (visszakereséssel kiegészített generálással) fejlesztése helyi dokumentumfeldolgozással
- Olyan modellirányítók létrehozása, amelyek intelligensen választanak a specializált MI-modellek között
- Streaminget, állapotfelügyeletet és hibakezelést biztosító API-keretrendszerek tervezése

### 🚀 **Éles környezetbe telepítés**
- SLMOps-folyamatok kialakítása a modellek verziókezeléséhez, teszteléséhez és telepítéséhez
- Biztonsági bevált gyakorlatok alkalmazása Edge AI-alkalmazásoknál
- Skálázható architektúrák tervezése az edge- és felhőalapú feldolgozás egyensúlyba hozására
- Éles Edge AI-rendszerek felügyeleti és karbantartási stratégiáinak kidolgozása

## Tanulási eredmények

A kurzus elvégzése után képes leszel:

### **Műszaki jártasság**
✅ **Éles környezetre kész Edge AI-megoldások telepítésére** Windows-, mobil- és beágyazott platformokon  
✅ **Az edge korlátaihoz igazított modelloptimalizálás értékelésére**, beleértve a méretre, a késleltetésre és a feladatminőségre gyakorolt hatásait
✅ **Intelligens ügynökrendszerek létrehozására** függvényhívással és többmodellű vezérléssel  
✅ **Skálázható, edge és felhő közötti hibrid architektúrák létrehozására** nagyvállalati alkalmazásokhoz

### **Iparági alkalmazások**
✅ **Gyártási megoldások tervezésére** prediktív karbantartáshoz és minőség-ellenőrzéshez  
✅ **Egészségügyi alkalmazások fejlesztésére** a betegek adatainak adatvédelmi előírásoknak megfelelő feldolgozásával  
✅ **Autóipari rendszerek létrehozására** valós idejű döntéshozatalhoz és biztonsághoz  
✅ **Okosvárosi infrastruktúra létrehozására** forgalom-, közbiztonsági és környezeti megfigyeléshez

### **Karrierépítés**
✅ **Edge AI-megoldástervező**: Átfogó Edge AI-stratégiák tervezése  
✅ **Gépi tanulási mérnök (Edge-specializáció)**: Modellek optimalizálása és telepítése peremkörnyezetekben  
✅ **IoT MI-fejlesztő**: Intelligens, helyi feldolgozást végző IoT-rendszerek létrehozása  
✅ **Mobil MI-fejlesztő**: MI-alapú mobilalkalmazások létrehozása helyi következtetéssel

## A kurzus felépítése

A kurzus egy **fokozatos tudáselsajátítási megközelítést**:

### **1. szakasz: Alapok** (01–02. modul)
A fogalmi alapok megteremtése és a modellcsaládok megismerése

### **2. szakasz: Megvalósítás** (03–04. modul) 
A telepítési és optimalizálási technikák elsajátítása

### **3. szakasz: Éles környezet** (05–06. modul)
Az SLMOps és a fejlett ügynök-keretrendszerek megismerése

### **4. szakasz: Specializáció** (07–08. modul)
Platformspecifikus megvalósítás és átfogó példák

## Sikermutatók

Kövesd a haladásodat az alábbi konkrét eredményekkel:

- **Portfólióprojektek**: Készíts el és dokumentálj egy vagy több mintalkalmazást
- **Teljesítménytesztek**: Mérd meg a modell késleltetését és erőforrás-felhasználását a választott edge-eszközön
- **Telepítési célplatformok**: Windows-, mobil- és beágyazott platformokon futó alkalmazások
- **Nagyvállalati használatra való felkészültség**: Felügyelettel, skálázással és biztonsági keretrendszerekkel rendelkező megoldások

## Kezdés

Készen állsz arra, hogy átalakítsd az MI-telepítésről alkotott ismereteidet? Az utad itt kezdődik: **[01. modul: Az EdgeAI alapjai](./Module01/README.md)**, ahol megismered az Edge AI-t lehetővé tevő műszaki alapokat, és az iparág vezető szereplőinek valós esettanulmányait vizsgálod meg.

**Következő lépés**: [📚 01. modul – Az EdgeAI alapjai →](./Module01/README.md)

---

**Az MI jövője helyi, azonnali és privát. Sajátítsd el az Edge AI-t, hogy megépíthesd az intelligens alkalmazások következő generációját..**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->