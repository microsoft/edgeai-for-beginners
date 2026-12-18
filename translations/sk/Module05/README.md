# Kapitola 05: SLMOps – komplexný sprievodca prevádzkou malých jazykových modelov

## Prehľad

SLMOps (prevádzka malých jazykových modelov) predstavuje revolučný prístup k nasadzovaniu umelej inteligencie, ktorý uprednostňuje efektívnosť, nákladovú efektívnosť a možnosti edge computingu. Tento komplexný sprievodca pokrýva celý životný cyklus prevádzky SLM, od pochopenia základných konceptov až po nasadenie pripravené na produkčné prostredie.

---

## [Sekcia 1: Úvod do SLMOps](./01.IntroduceSLMOps.md)

**Revolúcia v prevádzke umelej inteligencie na okraji siete**

Táto základná kapitola predstavuje posun paradigmy od tradičnej prevádzky rozsiahlych systémov umelej inteligencie k prevádzke malých jazykových modelov (SLMOps). Zistíte, ako SLMOps rieši zásadné problémy pri nasadzovaní umelej inteligencie vo veľkom rozsahu a zároveň zachováva nákladovú efektívnosť a súlad s požiadavkami na ochranu súkromia.

**Čo sa naučíte:**
- Vznik a význam SLMOps v modernej stratégii umelej inteligencie
- Ako SLM vypĺňajú medzeru medzi výkonom a efektívnym využívaním zdrojov
- Základné prevádzkové princípy vrátane inteligentnej správy zdrojov a architektúry, ktorá kladie súkromie na prvé miesto
- Výzvy pri implementácii v praxi a ich riešenia
- Strategický vplyv na podnikanie a konkurenčné výhody

**Kľúčové zhrnutie:** SLMOps demokratizuje nasadzovanie umelej inteligencie tým, že sprístupňuje pokročilé možnosti spracovania jazyka organizáciám s obmedzenou technickou infraštruktúrou, čo umožňuje rýchlejšie vývojové cykly a predvídateľnejšie prevádzkové náklady.

---

## [Sekcia 2: Destilácia modelov – od teórie k praxi](./02.SLMOps-Distillation.md)

**Tvorba efektívnych modelov prenosom znalostí**

Destilácia modelov je základnou technikou na tvorbu menších a efektívnejších modelov, ktoré si zachovávajú výkon svojich väčších náprotivkov. Táto kapitola poskytuje komplexný návod na implementáciu pracovných postupov destilácie, ktoré prenášajú znalosti z veľkých učiteľských modelov do kompaktných študentských modelov.

**Čo sa naučíte:**
- Základné koncepty a výhody destilácie modelov
- Dvojfázový proces destilácie: generovanie syntetických údajov a trénovanie študentského modelu
- Praktické stratégie implementácie s využitím najmodernejších modelov, ako sú DeepSeek V3 a Phi-4-mini
- Pracovné postupy destilácie v Azure ML s praktickými príkladmi
- Osvedčené postupy ladenia hyperparametrov a stratégie vyhodnocovania
- Prípadové štúdie z praxe, ktoré demonštrujú výrazné zlepšenie nákladov a výkonu

**Kľúčové zhrnutie:** Destilácia modelov umožňuje organizáciám skrátiť čas inferencie o 85 % a znížiť nároky na pamäť o 95 % pri zachovaní 92 % pôvodnej presnosti modelu, vďaka čomu možno pokročilé možnosti umelej inteligencie nasadiť aj v praxi.

---

## [Sekcia 3: Doladenie – prispôsobenie modelov konkrétnym úlohám](./03.SLMOps-Finetuing.md)

**Prispôsobenie predtrénovaných modelov vašim jedinečným požiadavkám**

Doladenie premieňa univerzálne modely na špecializované riešenia prispôsobené vašim konkrétnym prípadom použitia a oblastiam. Táto kapitola sa venuje všetkému od základných úprav parametrov až po pokročilé techniky, ako sú LoRA a QLoRA, na efektívne prispôsobenie modelov.

**Čo sa naučíte:**
- Komplexný prehľad metodík dolaďovania a ich využitia
- Rôzne typy dolaďovania: úplné dolaďovanie, dolaďovanie s efektívnym využitím parametrov (PEFT), a prístupy špecifické pre jednotlivé úlohy
- Praktická implementácia pomocou Microsoft Olive s konkrétnymi príkladmi
- Pokročilé techniky vrátane trénovania s viacerými adaptérmi a optimalizácie hyperparametrov
- Osvedčené postupy prípravy údajov, konfigurácie trénovania a správy zdrojov
- Časté problémy a overené riešenia pre úspešné projekty dolaďovania

**Kľúčové zhrnutie:** Dolaďovanie pomocou nástrojov, ako je Microsoft Olive, umožňuje organizáciám efektívne prispôsobovať predtrénované modely konkrétnym potrebám a zároveň optimalizovať výkon a nároky na zdroje, vďaka čomu je najmodernejšia umelá inteligencia dostupná pre rozmanité aplikácie.

---

## [Sekcia 4: Nasadenie – implementácia modelov pripravených na produkčné prostredie](./04.SLMOps.Deployment.md)

**Nasadenie doladených modelov do produkcie pomocou Foundry Local**

Záverečná kapitola sa zameriava na kľúčovú fázu nasadenia a zaoberá sa konverziou modelov, kvantizáciou a konfiguráciou produkčného prostredia. Naučíte sa nasadzovať doladené kvantizované modely pomocou Foundry Local, aby ste dosiahli optimálny výkon a využitie zdrojov.

**Čo sa naučíte:**
- Kompletné nastavenie prostredia a postupy inštalácie nástrojov
- Techniky konverzie a kvantizácie modelov pre rôzne scenáre nasadenia
- Konfigurácia nasadenia Foundry Local s optimalizáciami pre konkrétne modely
- Metodiky porovnávania výkonu a overovania kvality
- Riešenie bežných problémov pri nasadzovaní a stratégie optimalizácie
- Osvedčené postupy monitorovania a údržby produkčného prostredia

**Kľúčové zhrnutie:** Správna konfigurácia nasadenia s využitím kvantizačných techník môže zmenšiť model až o 75 % pri zachovaní prijateľnej kvality, čo umožňuje efektívne nasadzovanie do produkcie na rôznych hardvérových konfiguráciách.

---

## Začíname

Tento sprievodca vás prevedie celou cestou SLMOps, od pochopenia základných konceptov až po implementáciu nasadení pripravených na produkčné prostredie. Každá kapitola nadväzuje na predchádzajúcu a prináša teoretické znalosti aj praktické implementačné zručnosti.

Či už ste dátový vedec, ktorý chce optimalizovať nasadzovanie modelov, inžinier DevOps zavádzajúci prevádzku umelej inteligencie alebo technický vedúci zvažujúci SLMOps pre svoju organizáciu, tento komplexný sprievodca vám poskytne znalosti a nástroje potrebné na úspešné zavedenie prevádzky malých jazykových modelov.

**Ste pripravení začať?** Začnite kapitolou 1, v ktorej sa oboznámite so základnými princípmi SLMOps a získate pevné základy pre pokročilé techniky implementácie, ktorým sa venujú nasledujúce kapitoly.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->