# 06. fejezet: SLM-alapú agentikus rendszerek: átfogó áttekintés

Ez a fejezet bemutatja az AI-ügynököket és a kis nyelvi modelleket (SLM-eket) három leckén keresztül: az ügynökök fogalmi alapjait és egy dokumentált helyi integrációt, a függvényhívást, valamint a Model Context Protocolt (MCP-t). A példák megkülönböztetik a futtatható Python-kódot a fogalmi összehasonlításoktól, így minden API-t ellenőrizhetsz az aktuális dokumentációban.

## [1. szakasz: Az AI-ügynökök és a kis nyelvi modellek alapjai](./01.IntroduceAgent.md)

Az első szakasz bemutatja az ügynökök fogalmait, a kis modelleket és az éles környezetben történő telepítés kompromisszumait. Tartalmaz egy dokumentált Python-példát, amely a Microsoft Agent Frameworköt a Foundry Locallal használja. A más futtatókörnyezetekkel való összehasonlítások fogalmi jellegűek, nem telepítési útmutatók vagy ellenőrzött API-példák.

### Áttekintett alapfogalmak:
- **Az ügynökök alapfogalmai**: A modellek, az eszközök és az alkalmazások együttműködése
- **Az SLM-ek alapjai**: A helyi modell mérete és képességei hogyan befolyásolják az eszközigényt
- **Az éles környezetben történő telepítés kompromisszumai**: A modellformátumokkal, a hardverrel és a helyi következtetéssel kapcsolatos megfontolások
- **Dokumentált integráció**: Python-példa egy ügynök Foundry Localhoz történő csatlakoztatására

A lecke fogalmi szinten ismertet más futtatókörnyezeti megközelítéseket. Nem állítja, hogy önmagában a helyi feldolgozás garantálja az adatvédelmet, a biztonságot vagy az offline működést.

## [2. szakasz: Függvényhívás kis nyelvi modellekben](./02.FunctionCalling.md)

A második szakasz részletesen tárgyalja a **függvényhívási képességeket**, , vagyis azt a mechanizmust, amely a statikus nyelvi modelleket valós interakcióra képes dinamikus AI-ügynökökké alakítja. Ez a technikai részletes áttekintés a teljes munkafolyamatot bemutatja a szándékfelismeréstől a válasz integrálásáig.

### A megvalósítás fő területei:
- **Rendszerezett munkafolyamat**: Az eszközintegráció, a függvénydefiníció, a szándékfelismerés, a JSON-kimenet előállítása és a külső végrehajtás részletes bemutatása
- **Foundry Local-integráció**: Python-példa az aktuális SDK és az OpenAI-kompatibilis eszközhívási kérésformátum használatával
- **Fogalmi minták**: Példák egyéni eszközökre, többlépéses munkafolyamatokra és alkalmazásoldali ellenőrzésre
- **Éles környezeti megfontolások**: Sebességkorlátozás, auditnaplózás, biztonsági intézkedések és teljesítményoptimalizálási stratégiák

A lecke megkülönbözteti a futtatható Foundry Local-példát azoktól a fogalmi vagy külső szolgáltatásokkal működő integrációktól, amelyekhez saját, aktuális csomagra és szolgáltatáskonfigurációra van szükség.

## [3. szakasz: Model Context Protocol (MCP) integrációja](./03.IntroduceMCP.md)

Az utolsó szakasz bemutatja a **Model Context Protocolt (MCP-t)**, — egy nyílt szabványt, amely AI-alkalmazásokat kapcsol össze eszközökkel és adatokkal. A példák a hivatalos Python SDK-t használják `mcp` 2.3.0-s verzióját, és bemutatják a stdio, valamint az aktuális Streamable HTTP átviteli módot.

### Az integráció főbb elemei:
- **Protokollarchitektúra**: Hosztok, kliensek, szerverek, valamint az általuk elérhetővé tett eszközök, erőforrások és promptok
- **Az aktuális protokollfolyamat**: Felderítési metaadatok, állapot nélküli HTTP POST-kérések és kéréshez kötött válaszok
- **Átviteli módok**: stdio helyi alfolyamatokhoz, Streamable HTTP hálózati hozzáféréshez; a régi GET-adatfolyam elavult
- **Biztonság**: Eredetellenőrzés, helyi címhez kötés, hitelesítés, nem megbízható eszközkimenet és sandboxolás

Az MCP független a modell méretétől és szolgáltatójától. Egy szerver csatlakoztatása nem teszi automatikusan biztonságossá az eszközeit; a kimeneteket a gazdaalkalmazásnak kell ellenőriznie, a jogosultságokat pedig szabályoznia.

## Stratégiai következmények

Ez a három szakasz együtt az ügynökök alapjaitól a függvényhíváson át az MCP-együttműködésig építi fel az ismereteket:

- **Modellválasztás** a feladat minőségét az eszköz korlátaival egyensúlyozza ki
- **Az alkalmazás által vezérelt eszközök** bővíthetik a modell képességeit
- **Az MCP** közös protokollt biztosít kliensek és szerverek összekapcsolásához
- **A biztonsági intézkedések** továbbra is az alkalmazás és a szerver felelősségi körébe tartoznak

A leckék ahol lehetséges, dokumentált helyi integrációt használnak, és egyértelműen fogalmi jellegűként jelölik a nem ellenőrzött kódmintákat. Mielőtt a példákat alkalmazásban használnád, ellenőrizd a csomagverziókat, a modell képességeit és a biztonsági működést.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->