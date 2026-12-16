# Úvod do Edge AI pre začiatočníkov

![Úvod do Edge AI](../../translated_images/sk/cover.eb18d1b9605d754b.webp)

Vitajte na svojej ceste k **umelej inteligencii na okraji siete** – revolučnému prístupu, ktorý prináša možnosti AI priamo tam, kde vznikajú údaje a kde treba prijímať rozhodnutia. Tento úvod vám poskytne základy na pochopenie toho, prečo Edge AI predstavuje budúcnosť inteligentných výpočtov a ako zvládnuť jej implementáciu.

## Čo je Edge AI?

Edge AI predstavuje zásadný posun od tradičného spracovania AI v cloude k **lokálnej inteligencii priamo v zariadení**. Namiesto odosielania údajov na vzdialené servery spracúva Edge AI informácie priamo v zariadeniach na okraji siete – smartfónoch, senzoroch IoT, priemyselných zariadeniach, autonómnych vozidlách a vstavaných systémoch.

### Paradigma Edge AI

```
Traditional AI:     Device → Cloud → Processing → Response → Device
Edge AI:           Device → Local Processing → Immediate Response
```

Keď aplikácia vykonáva inferenciu lokálne namiesto volania cloudovej služby, môže sa vyhnúť spätnému prenosu cez sieť:
- **Nižšia latencia** keď sú model a potrebné údaje dostupné lokálne; skutočný čas odozvy závisí od zariadenia a pracovnej záťaže
- **Väčšia kontrola nad údajmi** pretože aplikácia ich môže spracovať lokálne namiesto odoslania do cloudovej služby
- **Prevádzka bez pripojenia** keď aplikácia, model a jeho závislosti nevyžadujú sieťové pripojenie
- **Menej prenášaných údajov** a potenciálne nižšie využitie cloudových výpočtových zdrojov, ktoré treba zvážiť v súvislosti s nákladmi na miestny hardvér, energiu a údržbu

## Prečo je Edge AI dôležitá práve teraz

### Dokonalá súhra inovácií

Spojením troch technologických trendov sa Edge AI stala nielen možnou, ale aj nevyhnutnou:

1. **Hardvérová revolúcia**: Moderné čipové súpravy (Apple Silicon, Qualcomm Snapdragon, NVIDIA Jetson) dnes prinášajú akceleráciu AI do kompaktných a energeticky úsporných zariadení
2. **Optimalizácia modelov**: Malé jazykové modely (SLM) môžu znížiť nároky na nasadenie, no kvalita a spotreba zdrojov závisia od modelu, úlohy, hardvéru a spôsobu optimalizácie
3. **Potreby reálneho sveta**: Odvetvia potrebujú okamžitú, súkromnú a spoľahlivú AI, ktorú cloudové riešenia nedokážu poskytnúť

### Kľúčové obchodné faktory

**Ochrana súkromia a súlad s predpismi**
- Zdravotníctvo: Chrániť informácie o pacientoch a dodržiavať požiadavky platné pre danú organizáciu a nasadenie
- Financie: Uplatňovať požiadavky na správu a umiestnenie údajov pri spracovaní transakcií
- Výroba: Chrániť prevádzkové a dôverné údaje pred neoprávneným prístupom

**Požiadavky na výkon**
- Autonómne vozidlá: Rozhodnutia dôležité pre život v priebehu milisekúnd
- Priemyselná automatizácia: Kontrola kvality a monitorovanie bezpečnosti v reálnom čase
- Hry a AR/VR: Pohlcujúce zážitky vyžadujú nulovú vnímateľnú latenciu

**Ekonomická efektívnosť**
- Telekomunikácie: Lokálne spracovanie miliónov údajov zo senzorov IoT
- Maloobchod: Analýza priamo v predajni bez vysokých nákladov na prenos dát
- Inteligentné mestá: Distribuovaná inteligencia naprieč tisíckami zariadení

## Odvetvia, ktoré mení Edge AI

### 🏭 **Výroba a Priemysel 4.0**
- **Prediktívna údržba**: Modely AI v priemyselných zariadeniach predpovedajú poruchy skôr, než nastanú
- **Kontrola kvality**: Detekcia chýb na výrobných linkách v reálnom čase
- **Monitorovanie bezpečnosti**: Okamžitá detekcia nebezpečenstva a reakcia naň
- **Dodávateľský reťazec**: Inteligentné riadenie zásob v každom uzle

**Príklad použitia**: Lokálny model môže analyzovať údaje zo senzorov zariadenia a pomôcť upozorniť na stavy, ktoré má preveriť tím údržby.

### 🏥 **Zdravotníctvo a zdravotnícke pomôcky**
- **Diagnostické zobrazovanie**: Analýza röntgenových a MRI snímok pomocou AI priamo v mieste poskytovania zdravotnej starostlivosti
- **Monitorovanie pacientov**: Priebežné hodnotenie zdravotného stavu prostredníctvom nositeľných zariadení
- **Pomoc pri chirurgických zákrokoch**: Navádzanie v reálnom čase počas zákrokov
- **Objavovanie liekov**: Lokálne spracovanie molekulárnych simulácií

**Príklad použitia**: Zobrazovací proces môže spúšťať model v blízkosti zariadenia a pomôcť uprednostniť snímky na klinické posúdenie. Každé klinické použitie vyžaduje primerané overenie a dohľad.

### 🚗 **Autonómne systémy a doprava**
- **Samojazdiace vozidlá**: Rozhodovanie v zlomkoch sekundy pri navigácii a zaistení bezpečnosti
- **Riadenie dopravy**: Inteligentné riadenie križovatiek a dopravného toku
- **Prevádzka vozového parku**: Optimalizácia trás a monitorovanie stavu vozidiel v reálnom čase
- **Logistika**: Autonómne skladové roboty a doručovacie systémy

**Príklad použitia**: Vozidlo môže lokálne spracúvať údaje zo senzorov na podporu navigácie a funkcií asistencie vodiča. Bezpečnostne kritické systémy vyžadujú dôkladné overenie.

### 🏙️ **Inteligentné mestá a infraštruktúra**
- **Verejná bezpečnosť**: Detekcia hrozieb a reakcia na núdzové situácie v reálnom čase
- **Riadenie energetiky**: Optimalizácia inteligentných sietí a integrácia obnoviteľných zdrojov energie
- **Monitorovanie životného prostredia**: Sledovanie kvality ovzdušia, hluku a klímy
- **Územné plánovanie**: Analýza dopravného toku a optimalizácia infraštruktúry

**Príklad použitia**: Dopravný systém môže lokálne spracúvať údaje z kamier alebo senzorov a zdieľať iba informácie potrebné na riadenie dopravy.

### 📱 **Spotrebiteľské technológie a mobilné zariadenia**
- **AI v smartfónoch**: Vylepšená fotografia, hlasoví asistenti a prispôsobenie používateľovi
- **Inteligentná domácnosť**: Inteligentná automatizácia a bezpečnostné systémy
- **Nositeľné zariadenia**: Monitorovanie zdravia a optimalizácia kondície
- **Hry**: Vylepšovanie grafiky a optimalizácia hrania v reálnom čase

**Príklad použitia**: Telefóny a počítače môžu lokálne spúšťať obrazové a jazykové modely pre funkcie, ako sú vylepšovanie obrázkov alebo preklad.

## Malé jazykové modely: motor Edge AI

### Čo sú malé jazykové modely (SLM)?

Malé jazykové modely (SLM) sú jazykové modely navrhnuté alebo upravené tak, aby využívali menej zdrojov než mnohé veľké jazykové modely. Ich veľkosť a možnosti sa líšia podľa modelu:

- **Phi-4**: Člen rodiny modelov s 14 miliardami parametrov, určený na uvažovanie a jazykové úlohy
- **Gemma 3**: Rodina modelov od spoločnosti Google s rôznymi veľkosťami a možnosťami jednotlivých variantov
- **Mistral**: Rodina jazykových modelov; overte si licenciu a požiadavky na nasadenie vybraného modelu
- **Qwen**: Viacjazyčná rodina modelov, ktorej možnosti a licencie sa líšia podľa verzie

### Výhody SLM

| Vlastnosť | Veľké jazykové modely | Malé jazykové modely |
|------------|----------------------|----------------------|
| **Veľkosť** | Často veľké, ale líši sa podľa modelu | Často menšie, ale líši sa podľa modelu |
| **Pamäť** | Závisí od modelu, kontextu a konfigurácie obsluhy | Závisí od modelu, kvantizácie, kontextu a behového prostredia |
| **Rýchlosť inferencie** | Zmerajte ju pre daný model a pracovnú záťaž | Zmerajte ju na cieľovom zariadení a pri cieľovej pracovnej záťaži |
| **Nasadenie** | Zvyčajne sa hostujú na serveroch | Môžu bežať na počítačoch, telefónoch alebo vstavaných zariadeniach, ktoré spĺňajú ich požiadavky |
| **Náklady** | Môžu zahŕňať priebežné náklady na hosting a používanie | Odpadá časť nákladov na cloudovú inferenciu, stále sa však využíva miestny hardvér a energia |
| **Ochrana súkromia** | Spôsob spracovania údajov závisí od služby a konfigurácie | Pri lokálnom spracovaní môžu údaje zostať v zariadení, ak je aplikácia takto nakonfigurovaná |

### Overenie skutočného výkonu

SLM dokážu vykonávať užitočné úlohy aj na zariadeniach s obmedzenými zdrojmi, no neexistuje jediný údaj o výkone, ktorý by platil pre všetky modely a úlohy. Porovnávajte kandidátov na reprezentatívnych vstupoch a merajte latenciu, kvalitu a spotrebu zdrojov na hardvéri, na ktorom plánujete nasadenie.

V závislosti od modelu a behového prostredia môžu aplikácie SLM podporovať konverzáciu, pomoc s kódom, preklad a sumarizáciu dokumentov.

## Ciele vzdelávania

Po absolvovaní kurzu EdgeAI pre začiatočníkov budete vedieť:

### 🎯 **Základné znalosti**
- Porozumieť technickým a obchodným faktorom, ktoré podporujú zavádzanie Edge AI
- Porovnať architektúry AI na okraji siete a v cloude a ich vhodné prípady použitia
- Určiť vlastnosti a možnosti rôznych rodín SLM
- Analyzovať hardvérové požiadavky na nasadenie Edge AI

### 🛠️ **Technické zručnosti**
- Nasadzovať SLM na rôzne platformy (Windows, mobilné zariadenia, vstavané systémy, hybridné riešenia cloud–okraj siete)
- Optimalizovať modely s ohľadom na obmedzenia zariadení na okraji siete pomocou kvantizácie, prerezávania a kompresie
- Implementovať produkčné aplikácie Edge AI s monitorovaním a škálovaním
- Vytvárať viacagentové systémy a rámce na volanie funkcií pre zložité pracovné postupy

### 🏗️ **Praktická implementácia**
- Vytvárať chatovacie aplikácie s lokálnym prepínaním modelov a správou konverzácií
- Vyvíjať systémy RAG (generovania rozšíreného vyhľadávaním) s lokálnym spracovaním dokumentov
- Vytvárať smerovače modelov, ktoré inteligentne vyberajú medzi špecializovanými modelmi AI
- Navrhovať rámce API so streamovaním, monitorovaním stavu a spracovaním chýb

### 🚀 **Nasadenie do produkcie**
- Zavádzať procesy SLMOps na správu verzií, testovanie a nasadzovanie modelov
- Uplatňovať osvedčené bezpečnostné postupy v aplikáciách Edge AI
- Navrhovať škálovateľné architektúry, ktoré vyvažujú spracovanie na okraji siete a v cloude
- Vytvárať stratégie monitorovania a údržby produkčných systémov Edge AI

## Výsledky vzdelávania

Po absolvovaní kurzu budete pripravení:

### **Technická odbornosť**
✅ **Nasadzovať produkčné riešenia Edge AI** na platformách Windows, mobilných a vstavaných platformách  
✅ **Vyhodnocovať optimalizáciu modelov s ohľadom na obmedzenia zariadení na okraji siete**, vrátane jej vplyvu na veľkosť, latenciu a kvalitu úloh
✅ **Vytvárať inteligentné agentové systémy** s volaním funkcií a orchestráciou viacerých modelov  
✅ **Vytvárať škálovateľné hybridné architektúry na okraji siete a v cloude** pre podnikové aplikácie

### **Priemyselné aplikácie**
✅ **Navrhovať výrobné riešenia** na prediktívnu údržbu a kontrolu kvality  
✅ **Vyvíjať zdravotnícke aplikácie** so spracovaním údajov o pacientoch v súlade s požiadavkami na ochranu súkromia  
✅ **Vytvárať automobilové systémy** na rozhodovanie v reálnom čase a zaistenie bezpečnosti  
✅ **Vytvárať infraštruktúru inteligentných miest** na monitorovanie dopravy, bezpečnosti a životného prostredia

### **Kariérny rast**
✅ **Architekt riešení EdgeAI**: Navrhovať komplexné stratégie Edge AI  
✅ **Inžinier strojového učenia (špecializácia na Edge AI)**: Optimalizovať a nasadzovať modely v prostrediach na okraji siete  
✅ **Vývojár AI pre IoT**: Vytvárať inteligentné systémy IoT s lokálnym spracovaním  
✅ **Vývojár mobilnej AI**: Vytvárať mobilné aplikácie s AI a lokálnou inferenciou

## Štruktúra kurzu

Tento kurz využíva **postupný prístup k osvojovaniu zručností**:

### **Fáza 1: Základy** (Moduly 01 – 02)
Vybudujte si koncepčné porozumenie a preskúmajte rodiny modelov

### **Fáza 2: Implementácia** (Moduly 03 – 04) 
Osvojte si techniky nasadzovania a optimalizácie

### **Fáza 3: Produkcia** (Moduly 05 – 06)
Naučte sa SLMOps a pokročilé agentové rámce

### **Fáza 4: Špecializácia** (Moduly 07 – 08)
Implementácia špecifická pre platformy a komplexné ukážky

## Kritériá úspechu

Sledujte svoj pokrok pomocou týchto konkrétnych výsledkov:

- **Projekty do portfólia**: Dokončite a zdokumentujte jednu alebo viac ukážkových aplikácií
- **Výkonnostné testy**: Zmerajte latenciu modelu a spotrebu zdrojov na zvolenom zariadení na okraji siete
- **Cieľové platformy**: Aplikácie fungujúce na platformách Windows, mobilných a vstavaných platformách
- **Pripravenosť na podnikové nasadenie**: Riešenia s rámcami na monitorovanie, škálovanie a zabezpečenie

## Ako začať

Ste pripravení zmeniť svoje chápanie nasadzovania AI? Vaša cesta sa začína modulom **[01: Základy EdgeAI](./Module01/README.md)**, v ktorom preskúmate technické základy umožňujúce Edge AI a prípadové štúdie z praxe od popredných spoločností v odvetví.

**Ďalší krok**: [📚 Modul 01 – Základy EdgeAI →](./Module01/README.md)

---

**Budúcnosť AI je lokálna, okamžitá a súkromná. Osvojte si Edge AI a vytvárajte ďalšiu generáciu inteligentných aplikácií.**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->