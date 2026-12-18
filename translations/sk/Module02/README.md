# Kapitola 02: Základy malých jazykových modelov 

Táto komplexná úvodná kapitola ponúka zásadný prehľad malých jazykových modelov (SLM), venuje sa teoretickým princípom, praktickým stratégiám implementácie a riešeniam pripraveným na nasadenie do produkcie. Kapitola poskytuje kľúčové znalosti potrebné na pochopenie moderných efektívnych architektúr umelej inteligencie a ich strategického nasadzovania v rôznych výpočtových prostrediach.

## Štruktúra kapitoly a postupný rámec učenia

### **[Časť 1: Základy rodiny modelov Microsoft Phi](./01.PhiFamily.md)**
Úvodná časť predstavuje prelomovú rodinu modelov Phi od spoločnosti Microsoft a ukazuje, ako kompaktné a efektívne modely dosahujú pozoruhodný výkon pri podstatne nižších výpočtových nárokoch. Táto základná časť sa venuje:

- **Vývoj filozofie návrhu**: Komplexný prehľad vývoja rodiny Phi od modelu Phi-1 po Phi-4 so zameraním na revolučnú metodiku trénovania pomocou „učebnicovo kvalitných“ dát a škálovanie pri inferencii
- **Architektúra zameraná na efektívnosť**: Podrobný rozbor optimalizácie efektívnosti parametrov, možností multimodálnej integrácie a optimalizácií pre konkrétny hardvér vrátane CPU, GPU a zariadení na okraji siete
- **Špecializované schopnosti**: Podrobný prehľad variantov modelov Phi a samostatné predstavenie modelu Phi Silica a podporovaného rozhrania Windows API

Táto časť objasňuje základný princíp, že efektívnosť modelu a jeho schopnosti môžu ísť ruka v ruke vďaka inovatívnym metodikám trénovania a optimalizácii architektúry.

### **[Časť 2: Základy rodiny Qwen](./02.QwenFamily.md)**
Druhá časť predstavuje rodinu modelov Qwen od spoločnosti Alibaba a jej dostupné váhy. Pred použitím alebo ďalšou distribúciou si overte licenciu konkrétneho variantu modelu. Medzi hlavné oblasti patria:

- **Prehľad rodiny modelov**: Predstavenie vybraných generácií Qwen a ich zdokumentovaných schopností
- **Pokročilá architektúra uvažovania**: Podrobný prehľad inovatívnych možností „režimu uvažovania“ modelu Qwen3, implementácií zmesi expertov a špecializovaných variantov na programovanie (Qwen-Coder) a matematiku (Qwen-Math)
- **Škálovateľné možnosti nasadenia**: Podrobný rozbor rozsahu veľkostí od 0.5B do 235B parametrov, ktorý umožňuje nasadenie od mobilných zariadení až po podnikové klastre

Táto časť zdôrazňuje výber modelu, možnosti nasadenia a dôležitosť kontroly karty modelu a licencie každého variantu.

### **[Časť 3: Základy rodiny Gemma](./03.GemmaFamily.md)**
Tretia časť predstavuje modely Gemma s otvorenými váhami od spoločnosti Google, ktoré sú dostupné na základe podmienok používania Gemma spoločnosti Google. Táto časť sa venuje:

- **Inovácie založené na výskume**: Komplexný prehľad architektúr Gemma 3 a Gemma 3n vrátane prelomovej technológie Per-Layer Embeddings (PLE) a stratégií optimalizácie zameraných predovšetkým na mobilné zariadenia
- **Multimodálna výnimočnosť**: Podrobný rozbor integrácie obrazu a jazyka, možností spracovania zvuku a funkcií volania nástrojov, ktoré umožňujú komplexné zážitky s AI
- **Modely určené pre mobilné zariadenia**: Prehľad variantov Gemma 3n a pripomenutie, že treba overiť požiadavky na pamäť konkrétneho prostredia

Táto časť ukazuje, ako možno špičkový výskum pretaviť do praktických a dostupných riešení AI, ktoré umožňujú nové kategórie aplikácií.

### **[Časť 4: Základy rodiny BitNET](./04.BitNETFamily.md)**
Štvrtá časť predstavuje revolučný prístup spoločnosti Microsoft ku kvantizácii na 1 bit, ktorý posúva hranice mimoriadne efektívneho nasadzovania AI. Táto pokročilá časť sa venuje:

- **Revolučná kvantizácia**: Komplexný prehľad kvantizácie na 1.58 bitu s ternárnymi váhami {-1, 0, +1}, ktorá dosahuje zrýchlenie 1.37x až 6.17x a znižuje spotrebu energie o 55 – 82 %
- **Optimalizovaný inferenčný rámec**: Podrobný prehľad implementácie bitnet.cpp z [https://github.com/microsoft/BitNet](https://github.com/microsoft/BitNet), špecializovaných jadier a multiplatformových optimalizácií, ktoré prinášajú bezprecedentné zvýšenie efektívnosti
- **Udržateľné líderstvo v oblasti AI**: Podrobný rozbor prínosov pre životné prostredie, možností demokratizovaného nasadzovania a nových aplikačných scenárov, ktoré umožňuje mimoriadna efektívnosť

Táto časť ukazuje, ako môžu revolučné techniky kvantizácie výrazne zlepšiť efektívnosť AI pri zachovaní konkurencieschopného výkonu.

### **[Časť 5: Základy modelu Microsoft Mu](./05.mumodel.md)**
Piata časť skúma prelomový model Mu od spoločnosti Microsoft, navrhnutý špeciálne na nasadenie priamo v zariadeniach so systémom Windows. Táto špecializovaná časť sa venuje:

- **Architektúra uprednostňujúca zariadenie**: Komplexný prehľad špecializovaného modelu priamo v zariadeniach so systémom Windows 11 od spoločnosti Microsoft
- **Integrácia so systémom**: Podrobný rozbor hlbokej integrácie so systémom Windows 11, ktorý ukazuje, ako môže AI zlepšiť fungovanie systému prostredníctvom natívnej implementácie
- **Návrh chrániaci súkromie**: Podrobný prehľad fungovania bez pripojenia, lokálneho spracovania a architektúry uprednostňujúcej ochranu súkromia, vďaka ktorej zostávajú používateľské údaje v zariadení

Táto časť predstavuje Phi Silica pre vývoj v systéme Windows. Dostupnosť a hardvérové zrýchlenie závisia od podporovanej verzie Windows a zariadenia; pred výberom cieľového prostredia nasadenia si pozrite oficiálnu dokumentáciu.

### **[Časť 6: Základy Phi Silica](./06.phisilica.md)**
Záverečná časť predstavuje Phi Silica od spoločnosti Microsoft, model určený na používanie priamo v zariadení prostredníctvom rozhraní Windows AI API na podporovaných zariadeniach. Táto časť sa venuje:

- **Podpora zariadení**: Ako overiť aktuálne požiadavky na systém Windows a hardvér
- **Výkon**: Prečo sa namerané výsledky líšia podľa zariadenia, záťaže a toho, či inferencia využíva NPU alebo GPU
- **Integrácia pre vývojárov**: Odkazy na podporované rozhranie Windows AI API a jeho aktuálne príklady

Táto časť odkazuje na aktuálnu dokumentáciu systému Windows a nepredpokladá nemennú rýchlosť, spotrebu ani rozsah rozhraní API.

## Komplexné výsledky vzdelávania

Po dokončení tejto základnej kapitoly čitatelia získajú odborné znalosti v týchto oblastiach:

1. **Pochopenie architektúr**: Hlboké pochopenie rôznych filozofií návrhu SLM a ich dôsledkov pre scenáre nasadenia
2. **Rovnováha medzi výkonom a efektívnosťou**: Schopnosť strategicky vyberať vhodné architektúry modelov na základe výpočtových obmedzení a požiadaviek na výkon
3. **Flexibilita nasadenia**: Porovnávanie schopností modelov, hardvérových požiadaviek a licenčných podmienok rodín Phi, Qwen, Gemma, BitNet a μModel
4. **Pohľad pripravený na budúcnosť**: Poznatky o nových trendoch v efektívnych architektúrach AI a ich dôsledkoch pre stratégie nasadenia novej generácie

## Zameranie na praktickú implementáciu

Kapitola sa počas celého textu výrazne zameriava na prax a obsahuje:

- **Kompletné príklady kódu**: Príklady implementácie pripravené na produkčné použitie pre každú rodinu modelov vrátane postupov dolaďovania, stratégií optimalizácie a konfigurácií nasadenia
- **Komplexné porovnávanie výkonu**: Podrobné porovnania výkonu rôznych architektúr modelov vrátane metrík efektívnosti, hodnotení schopností a optimalizácie pre konkrétne prípady použitia
- **Podniková bezpečnosť**: Bezpečnostné implementácie na produkčnej úrovni, stratégie monitorovania a osvedčené postupy na spoľahlivé nasadenie
- **Integrácia s rámcami**: Praktické usmernenia na integráciu s obľúbenými rámcami vrátane Hugging Face Transformers, vLLM, ONNX Runtime a špecializovaných optimalizačných nástrojov

## Strategický technologický plán

Kapitola sa končí analýzou budúceho vývoja, ktorá sa zameriava na:

- **Vývoj architektúr**: Nové trendy v návrhu a optimalizácii efektívnych modelov
- **Integrácia hardvéru**: Pokroky v špecializovaných akcelerátoroch AI a ich vplyv na stratégie nasadenia
- **Rozvoj ekosystému**: Úsilie o štandardizáciu a zlepšenie interoperability medzi rôznymi rodinami modelov
- **Prijatie v podnikoch**: Strategické aspekty plánovania nasadenia AI v organizáciách

## Scenáre použitia v praxi

Každá časť ponúka komplexný prehľad praktických aplikácií:

- **Mobilné a okrajové výpočty**: Optimalizované stratégie nasadenia v prostrediach s obmedzenými zdrojmi
- **Podnikové aplikácie**: Škálovateľné riešenia pre podnikovú analytiku, automatizáciu a služby zákazníkom
- **Vzdelávacie technológie**: Dostupná AI na personalizované učenie a tvorbu obsahu
- **Globálne nasadenie**: Viacjazyčné a medzikultúrne aplikácie AI

## Technické štandardy excelentnosti

Kapitola kladie dôraz na implementáciu pripravenú na produkčné použitie prostredníctvom:

- **Ovládanie optimalizácie**: Pokročilých techník kvantizácie, optimalizácie inferencie a správy zdrojov
- **Monitorovanie výkonu**: Komplexného zhromažďovania metrík, systémov upozornení a analýzy výkonu
- **Implementácia zabezpečenia**: Bezpečnostných opatrení na podnikovej úrovni, ochrany súkromia a rámcov súladu s predpismi
- **Plánovanie škálovateľnosti**: Stratégií horizontálneho a vertikálneho škálovania podľa rastúcich výpočtových nárokov

Táto základná kapitola je nevyhnutným predpokladom pre pokročilé stratégie nasadzovania SLM a poskytuje teoretické poznatky aj praktické schopnosti potrebné na úspešnú implementáciu. Komplexné spracovanie tém čitateľom umožní robiť informované rozhodnutia o architektúre a implementovať robustné a efektívne riešenia AI, ktoré zodpovedajú konkrétnym požiadavkám ich organizácie a zároveň ich pripravia na budúci technologický vývoj.

Kapitola prepája špičkový výskum AI s realitou praktického nasadzovania a zdôrazňuje, že moderné architektúry SLM dokážu dosahovať výnimočný výkon pri zachovaní prevádzkovej efektívnosti, nákladovej výhodnosti a environmentálnej udržateľnosti.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->