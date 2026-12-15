# EdgeAI kezdőknek 


![A kurzus borítóképe](../../translated_images/hu/cover.eb18d1b9605d754b.webp)

[![GitHub-közreműködők](https://img.shields.io/github/contributors/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/graphs/contributors)
[![GitHub-problémák](https://img.shields.io/github/issues/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/issues)
[![GitHub-pull requestek](https://img.shields.io/github/issues-pr/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/pulls)
[![Várjuk a pull requesteket](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)

[![GitHub-forkok](https://img.shields.io/github/forks/microsoft/edgeai-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/edgeai-for-beginners/fork)


[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Az erőforrások használatának megkezdéséhez kövesse az alábbi lépéseket:

1. **Forkolja a tárolót**: Kattintson a [![GitHub-forkok](https://img.shields.io/github/forks/microsoft/edgeai-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/edgeai-for-beginners/fork)
2. **Klónozza a tárolót**:   `git clone https://github.com/microsoft/edgeai-for-beginners.git`
3. [**Csatlakozzon az Azure AI Foundry Discord-közösségéhez, és ismerkedjen meg szakértőkkel és fejlesztőtársaival**](https://discord.com/invite/ByRwuEEgH4)


### 🌐 Többnyelvű támogatás

#### A fordításokat karbantartja a [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arab](../ar/README.md) | [Bengáli](../bn/README.md) | [Bolgár](../bg/README.md) | [Burmai (Mianmari)](../my/README.md) | [Kínai (Egyszerűsített)](../zh-CN/README.md) | [Kínai (Hagyományos, Hongkong)](../zh-HK/README.md) | [Kínai (Hagyományos, Makaó)](../zh-MO/README.md) | [Kínai (Hagyományos, Tajvan)](../zh-TW/README.md) | [Horvát](../hr/README.md) | [Cseh](../cs/README.md) | [Dán](../da/README.md) | [Holland](../nl/README.md) | [Észt](../et/README.md) | [Finn](../fi/README.md) | [Francia](../fr/README.md) | [Német](../de/README.md) | [Görög](../el/README.md) | [Héber](../he/README.md) | [Hindi](../hi/README.md) | [Magyar](./README.md) | [Indonéz](../id/README.md) | [Olasz](../it/README.md) | [Japán](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Koreai](../ko/README.md) | [Litván](../lt/README.md) | [Maláj](../ms/README.md) | [Malajálam](../ml/README.md) | [Maráthi](../mr/README.md) | [Nepáli](../ne/README.md) | [Nigériai pidzsin](../pcm/README.md) | [Norvég](../no/README.md) | [Perzsa (Fárszi)](../fa/README.md) | [Lengyel](../pl/README.md) | [Portugál (Brazília)](../pt-BR/README.md) | [Portugál (Portugália)](../pt-PT/README.md) | [Pandzsábi (Gurmukhi)](../pa/README.md) | [Román](../ro/README.md) | [Orosz](../ru/README.md) | [Szerb (Cirill)](../sr/README.md) | [Szlovák](../sk/README.md) | [Szlovén](../sl/README.md) | [Spanyol](../es/README.md) | [Szuahéli](../sw/README.md) | [Svéd](../sv/README.md) | [Tagalog (Filippínó)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Török](../tr/README.md) | [Ukrán](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnámi](../vi/README.md)

> **Klónozás helyben?**
>
> Ez a tároló több mint 50 nyelvi fordítást tartalmaz, ami jelentősen növeli a letöltés méretét. A fordítások nélküli klónozáshoz használja a ritka checkoutot:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/edgeai-for-beginners.git
> cd edgeai-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/edgeai-for-beginners.git
> cd edgeai-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> Így mindent megkap, ami a kurzus elvégzéséhez szükséges, jóval gyorsabb letöltéssel.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

**Ha további fordításokat szeretne, a támogatott nyelvek listáját megtalálja [itt](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md)**
## Bevezetés

Üdvözöljük az **EdgeAI kezdőknek** kurzuson – átfogó utazásra hívjuk az Edge mesterséges intelligencia átalakító világába. Ez a kurzus áthidalja a nagy teljesítményű AI-képességek és azok szélső eszközökön történő gyakorlati, valós környezetben való alkalmazása közötti szakadékot, és lehetővé teszi, hogy közvetlenül ott hasznosítsa az AI-ban rejlő lehetőségeket, ahol az adatok keletkeznek, és ahol döntéseket kell hozni.

### Amit elsajátíthat

A kurzus az alapfogalmaktól a gyártásra kész megvalósításokig vezeti Önt, és az alábbiakat mutatja be:
- **Kis nyelvi modellek (SLM-ek)** szélső eszközökön történő alkalmazásra optimalizálva
- **Hardverre szabott optimalizálás** különféle platformokon
- **Valós idejű következtetés** adatvédelmet biztosító képességekkel
- **Éles környezetbe telepítés** nagyvállalati alkalmazásokhoz való stratégiák

### Miért fontos az EdgeAI?

Az Edge AI paradigmaváltást jelent, amely a modern kor kulcsfontosságú kihívásaira kínál megoldást:
- **Adatvédelem és biztonság**: Az érzékeny adatok feldolgozása helyben, felhőbe küldés nélkül
- **Valós idejű teljesítmény**: A hálózati késleltetés megszüntetése az időkritikus alkalmazásoknál
- **Költséghatékonyság**: A sávszélesség- és felhőalapú számítási költségek csökkentése
- **Megbízható működés**: A működés fenntartása hálózati kimaradások idején is
- **Szabályozási megfelelőség**: Az adatszuverenitási követelmények teljesítése

### Edge AI

Az Edge AI azt jelenti, hogy AI-algoritmusokat és nyelvi modelleket helyben, az adatkeletkezés helyéhez közel futtatunk hardveren, anélkül, hogy a következtetéshez felhőerőforrásokra támaszkodnánk. Csökkenti a késleltetést, fokozza az adatvédelmet, és valós idejű döntéshozatalt tesz lehetővé.

### Alapelvek:
- **Következtetés az eszközön**: Az AI-modellek szélső eszközökön futnak (telefonokon, útválasztókon, mikrokontrollereken és ipari számítógépeken)
- **Offline működés**: Állandó internetkapcsolat nélkül is működik
- **Alacsony késleltetés**: Azonnali válaszok valós idejű rendszerekhez
- **Adatszuverenitás**: Az érzékeny adatokat helyben tartja, javítva a biztonságot és a megfelelőséget

### Kis nyelvi modellek (SLM-ek)

Az olyan SLM-ek, mint a Phi-4, a Mistral-7B és a Gemma, a nagyobb LLM-ek optimalizált változatai – betanításuk vagy desztillációjuk célja:
- **Kisebb memóriaigény**: A szélső eszközök korlátozott memóriájának hatékony kihasználása
- **Alacsonyabb számítási igény**: CPU- és szélső GPU-teljesítményre optimalizálva
- **Gyorsabb indítás**: Gyors inicializálás a válaszkész alkalmazásokért

Hatékony NLP-képességeket tesznek elérhetővé az alábbiak korlátainak betartása mellett:
- **Beágyazott rendszerek**: IoT-eszközök és ipari vezérlők
- **Mobileszközök**: Okostelefonok és táblagépek offline képességekkel
- **IoT-eszközök**: Korlátozott erőforrású érzékelők és okoseszközök
- **Szélső szerverek**: Korlátozott GPU-erőforrásokkal rendelkező helyi feldolgozóegységek
- **Személyi számítógépek**: Asztali és hordozható számítógépes alkalmazási esetek

## Kurzusmodulok és navigáció

| Modul | Téma | Fókuszterület | Főbb tartalom | Szint | Időtartam |
|--------|-------|------------|-------------|--------|----------|
| [📖 00 ](./introduction.md) | [Bevezetés az EdgeAI-ba](./introduction.md) | Alapok és kontextus | EdgeAI-áttekintés • Iparági alkalmazások • Bevezetés az SLM-ekbe • Tanulási célok | Kezdő | 1–2 óra |
| [📚 01](../../Module01) | [Az EdgeAI alapjai](./Module01/README.md) | A felhőalapú és az Edge AI összehasonlítása | EdgeAI-alapok • Valós esettanulmányok • Megvalósítási útmutató • Edge-telepítés | Kezdő | 3–4 óra |
| [🧠 02](../../Module02) | [Az SLM-modellek alapjai](./Module02/README.md) | Modellcsaládok és architektúra | Phi család • Qwen család • Gemma család • BitNET • μModel • Phi-Silica | Kezdő | 4–5 óra |
| [🚀 03](../../Module03) | [SLM-telepítési gyakorlat](./Module03/README.md) | Helyi és felhőalapú telepítés | Haladó tananyag • Helyi környezet • Felhőalapú telepítés | Középhaladó | 4–5 óra |
| [⚙️ 04](../../Module04) | [Modelloptimalizálási eszköztár](./Module04/README.md) | Platformok közötti optimalizálás | Bevezetés • Llama.cpp • Microsoft Olive • OpenVINO • Apple MLX • Munkafolyamat-összeállítás | Középhaladó | 5–6 óra |
| [🔧 05](../../Module05) | [SLMOps éles környezetben](./Module05/README.md) | Éles környezetbeli üzemeltetés | Bevezetés az SLMOpsba • Modell-desztilláció • Finomhangolás • Éles környezetbe telepítés | Haladó | 5–6 óra |
| [🤖 06](../../Module06) | [AI-ügynökök és függvényhívás](./Module06/README.md) | Ügynökkeretrendszerek és MCP | Bevezetés az ügynökökbe • Függvényhívás • Model Context Protocol | Haladó | 4–5 óra |
| [💻 07](../../Module07) | [Platformmegvalósítás](./Module07/README.md) | Platformok közötti minták | AI Toolkit • Foundry Local • Windows-fejlesztés | Haladó | 3–4 óra |
| [🏭 08](../../Module08) | [Foundry Local eszköztár](./Module08/README.md) | Éles környezetre kész minták | Mintalkalmazások (lásd az alábbi részleteket) | Szakértő | Változó; lásd a becsléseket a szakaszoknál |

### 🏭 **08. modul: Mintalkalmazások**

- [01: REST-csevegés – gyorsútmutató](./Module08/samples/01/README.md)
- [02: OpenAI SDK-integráció](./Module08/samples/02/README.md)
- [03: Modellfelderítés és teljesítménytesztelés](./Module08/samples/03/README.md)
- [04: Chainlit RAG-alkalmazás](./Module08/samples/04/README.md)
- [05: Többügynökös összehangolás](./Module08/samples/05/README.md)
- [06: Modellek mint eszközök útválasztója](./Module08/samples/06/README.md)
- [07: Közvetlen API-ügyfél](./Module08/samples/07/README.md)
- [08: Windows 11 csevegőalkalmazás](./Module08/samples/08/README.md)
- [09: Fejlett többügynökös rendszer](./Module08/samples/09/README.md)
- [10: Foundry Tools-keretrendszer](./Module08/samples/10/README.md)

### 🎓 **Műhelymunka: gyakorlati tanulási útvonal**

Átfogó, gyakorlati műhelymunka-anyagok, éles környezetre kész megvalósításokkal:

- **[Műhelymunka-útmutató](./Workshop/Readme.md)** - Teljes tanulási célok, eredmények és navigáció az erőforrások között
- **Python-példák** (6 alkalom) - Frissítve a bevált gyakorlatokkal, hibakezeléssel és átfogó dokumentációval
- **Jupyter-notebookok** (8 interaktív) - Lépésenkénti oktatóanyagok teljesítménytesztekkel és teljesítményfigyeléssel
- **Foglalkozási útmutatók** - Részletes Markdown-útmutatók a műhelymunka minden egyes alkalmához
- **Ellenőrző eszközök** - Parancsfájlok a kódminőség ellenőrzéséhez és gyors tesztek futtatásához

**Amit elkészít:**
- Helyi AI-csevegőalkalmazások adatfolyam-támogatással
- RAG-folyamatok minőségértékeléssel (RAGAS)
- Többmodelles teljesítménytesztelő és összehasonlító eszközök
- Többügynökös összehangoló rendszerek
- Intelligens modell-útválasztás feladat szerinti kiválasztással

### 🎙️ **Gyakorlati ügynökalapú műhelymunka – Az AI Podcast Stúdió**

Hozzon létre a nulláról egy AI-alapú podcastkészítő folyamatot! Ez az élményközpontú műhelymunka megtanít egy teljes többügynökös rendszer létrehozására, amely az ötleteket professzionális podcastepizódokká alakítja.

**[🎬 Kezdje el az AI Podcast Stúdió műhelymunkát](./WorkshopForAgentic/README.md)**

**Küldetése**: Indítsa el a „Future Bytes” című technológiai podcastot, amelyet teljes egészében az Ön által létrehozott AI-ügynökök működtetnek. Nincsenek felhőfüggőségek, nincsenek API-költségek – minden helyben, az Ön gépén fut.

**Mitől egyedi?:**
- **🤖 Valódi többügynökös összehangolás** - Hozzon létre specializált AI-ügynököket kutatáshoz, íráshoz és hanganyag-készítéshez
- **🎯 Teljes gyártási folyamat** - A témaválasztástól a végleges podcast-hanganyagig
- **💻 100%-ban helyi telepítés** - Ollama és helyi modellek használata (Qwen-3-8B) a teljes adatvédelem és irányítás érdekében
- **🎤 Szövegfelolvasás-integráció** - A szkriptek természetes hangzású, több beszélős párbeszédekké alakítása
- **✋ Ember a folyamatban munkafolyamatok** - A jóváhagyási pontok automatizálás mellett is biztosítják a minőséget

**Háromfelvonásos tanulási út:**

| Felvonás | Fókusz | Fő készségek | Időtartam |
|-----|-------|------------|----------|
| **[1. felvonás: Ismerd meg AI-asszisztenseidet](./WorkshopForAgentic/md/01.BuildAIAgentWithSLM.md)** | Készítsd el első AI-ügynöködet | Eszközintegráció • Webes keresés • Problémamegoldás • Ügynöki gondolkodás | 2–3 óra |
| **[2. felvonás: Állítsd össze a produkciós csapatodat](./WorkshopForAgentic/md/02.AIAgentOrchestrationAndWorkflows.md)** | Több ügynök összehangolása | Csapatkoordináció • Jóváhagyási munkafolyamatok • DevUI-felület • Emberi felügyelet | 3–4 óra |
| **[3. felvonás: Keltsd életre podcastodat](./WorkshopForAgentic/md/03.Multi-SpeakerPodcastGenerationWithVibeVoice.md)** | Podcast hanganyagának létrehozása | Szövegfelolvasás • Több beszélős szintézis • Hosszú hanganyag • Teljes automatizálás | 2–3 óra |

**Felhasznált technológiák:**
- **Microsoft Agent Framework** - Többügynökös összehangolás és koordináció
- **Ollama** - Helyi AI-modellfuttató környezet (felhő nélkül is használható)
- **Qwen-3-8B** - Nyílt forráskódú, ügynöki feladatokra optimalizált nyelvi modell
- **Szövegfelolvasó API-k** - Természetes hangszintézis podcastok létrehozásához

**Hardvertámogatás:**
- ✅ **CPU-mód** - Bármely modern számítógépen működik (8 GB vagy nagyobb memória ajánlott)
- 🚀 **GPU-gyorsítás** - Jelentősen gyorsabb következtetés NVIDIA- és/AMD GPU-kkal
- ⚡ **NPU-támogatás** - Következő generációs neurális feldolgozóegység-gyorsítás

**Kinek ajánljuk?:**
- Többügynökös AI-rendszereket tanuló fejlesztőknek
- Mindazoknak, akiket érdekel az AI-alapú automatizálás és a munkafolyamatok
- AI-támogatott tartalomkészítést felfedező alkotóknak
- Gyakorlati AI-koordinációs mintákat tanulmányozó diákoknak

**Kezdd el az építést**: [🎙️ Az AI Podcast Studio Workshop →](./WorkshopForAgentic/README.md)

### 📊 **A tanulási út összefoglalója**
- **Kezdő útvonal**: 01–02. modul: az Edge AI alapjai és az SLM-modellcsaládok
- **Középhaladó útvonal**: 03–04. modul: helyi és felhőalapú üzembe helyezés, valamint modelloptimalizálás
- **Haladó útvonal**: 05–07. modul: SLMOps, AI-ügynökök és platformmegvalósítás
- **Szakértői útvonal**: 08. modul, tíz Foundry Local-példával

## Amit létrehozol

### 🎯 Alapkompetenciák
- **Edge AI-architektúra**: Helyi működést előtérbe helyező AI-rendszerek tervezése felhőintegrációval
- **Modelloptimalizálás**: Modellek kvantálása és tömörítése peremhálózati üzembe helyezéshez, majd a minőség és a teljesítmény mérése a célkészüléken
- **Többplatformos üzembe helyezés**: Windows-, mobil-, beágyazott és felhő-peremhálózati hibrid rendszerek
- **Éles környezetben végzett üzemeltetés**: Az Edge AI felügyelete, skálázása és karbantartása éles környezetben

### 🏗️ Gyakorlati projektek
- **Foundry Local csevegőalkalmazások**: Natív Windows 11-alkalmazás modellváltási lehetőséggel
- **Többügynökös rendszerek**: Koordinátor speciális ügynökökkel az összetett munkafolyamatokhoz  
- **RAG-alkalmazások**: Helyi dokumentumfeldolgozás vektorkereséssel
- **Modellútválasztók**: Intelligens modellválasztás a feladat elemzése alapján
- **API-keretrendszerek**: Éles használatra kész kliensek adatfolyam-kezeléssel és állapotfelügyelettel
- **Platformfüggetlen eszközök**: LangChain/Semantic Kernel-integrációs minták

### 🏢 Iparági alkalmazások
**Gyártás** • **Egészségügy** • **Önvezető járművek** • **Okosvárosok** • **Mobilalkalmazások**

## Gyors kezdés

**Ajánlott tanulási útvonal** (az időigény az általad választott moduloktól, példáktól és gyakorlatoktól függ):

0. **📖 Bevezetés** ([Introduction.md](./introduction.md)): EdgeAI-alapok + iparági háttér + tanulási keretrendszer
1. **📚 Alapok** (01–02. modul): EdgeAI-fogalmak + SLM-modellcsaládok
2. **⚙️ Optimalizálás** (03–04. modul): Üzembe helyezés + kvantálási keretrendszerek  
3. **🚀 Éles használat** (05–06. modul): SLMOps + AI-ügynökök + függvényhívás
4. **💻 Megvalósítás** (07–08. modul): Platformminták + Foundry Local eszközkészlet

Minden modul elméletet, gyakorlati feladatokat és éles használatra kész kódmintákat tartalmaz.

## Karrierlehetőségek

**Technikai munkakörök**: EdgeAI-megoldástervező • ML-mérnök (Edge) • IoT AI-fejlesztő • Mobil-AI-fejlesztő

**Iparági területek**: Ipar 4.0 • Egészségügyi technológia • Autonóm rendszerek • FinTech • Szórakoztatóelektronika

**Portfólióprojektek**: Többügynökös rendszerek • Éles használatra kész RAG-alkalmazások • Platformfüggetlen üzembe helyezés • Teljesítményoptimalizálás

## A tárház felépítése

```
edgeai-for-beginners/
├── 📖 introduction.md  # Foundation: EdgeAI Overview & Learning Framework
├── 📚 Module01-04/     # Fundamentals → SLMs → Deployment → Optimization  
├── 🔧 Module05-06/     # SLMOps → AI Agents → Function Calling
├── 💻 Module07/        # Platform Samples (VS Code, Windows, Jetson, Mobile)
├── 🏭 Module08/        # Foundry Local Toolkit + 10 Comprehensive Samples
│   ├── samples/01-06/  # Foundation: REST, SDK, RAG, Agents, Routing
│   └── samples/07-10/  # Advanced: API Client, Windows App, Enterprise Agents, Tools
├── 🌐 translations/    # Multi-language support (50+ languages)
└── 📋 STUDY_GUIDE.md   # Structured learning paths & time allocation
```

## A kurzus főbb jellemzői

✅ **Fokozatos tanulás**: Elmélet → Gyakorlat → Üzembe helyezés éles környezetben  
✅ **Valós esettanulmányok**: Microsoft, Japan Airlines, vállalati megvalósítások  
✅ **Gyakorlati példák**: 10 Foundry Local-példa, 6 Workshop Python-munkamenet és 8 jegyzetfüzet
✅ **Teljesítményközpontú szemlélet**: Mérd meg a modell minőségét, késleltetését és erőforrás-használatát a célkészüléken
✅ **Többplatformos**: Windows, mobil, beágyazott rendszerek, felhő-peremhálózati hibrid megoldások  
✅ **Éles használatra kész**: Felügyelet, skálázás, biztonság, megfelelőségi keretrendszerek

📖 **[Tanulási útmutató elérhető](STUDY_GUIDE.md)**: Strukturált tanulási útvonalak és önértékelő eszközök; válassz a rendelkezésedre álló időhöz illő tevékenységeket.

---

**Az EdgeAI jelenti az AI-üzembe helyezés jövőjét**: a helyi működést, az adatvédelmet és a hatékonyságot előtérbe helyezve. Sajátítsd el ezeket a készségeket, és építsd meg az intelligens alkalmazások következő generációját.

## További kurzusok

Csapatunk további kurzusokat készít! Nézd meg ezeket:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j kezdőknek](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js kezdőknek](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain kezdőknek](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Ügynökök
[![AZD kezdőknek](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI kezdőknek](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP kezdőknek](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![AI-ügynökök kezdőknek](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Generatív AI-sorozat
[![Generatív AI kezdőknek](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Generatív AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Generatív AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Generatív AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Alapozó tananyagok
[![Gépi tanulás kezdőknek](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Adattudomány kezdőknek](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![AI kezdőknek](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Kiberbiztonság kezdőknek](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Webfejlesztés kezdőknek](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT kezdőknek](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![XR-fejlesztés kezdőknek](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot-sorozat
[![Copilot AI-alapú páros programozáshoz](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot C-hez#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot-kaland](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

## Segítség kérése

Ha elakadsz, vagy kérdésed van az AI-alkalmazások készítésével kapcsolatban, csatlakozz:

[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Ha visszajelzést szeretnél adni a termékről, vagy hibát találsz az építés során, látogass el ide:

[![Microsoft Foundry Developer Forum](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->