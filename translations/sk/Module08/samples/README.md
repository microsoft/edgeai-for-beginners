# Ukážky modulu 08: Sprievodca vývojom vo Foundry Local

## Prehľad

Táto komplexná kolekcia demonštruje prístupy **Foundry Local SDK** aj **Shell Command** na vytváranie produkčne pripravených aplikácií AI. Každá ukážka predstavuje rôzne aspekty vývoja umelej inteligencie na okraji siete, od základnej integrácie REST až po pokročilé systémy s viacerými agentmi.

Príklady v jazyku Python používajú Foundry Local Python SDK 2.5.0. Inicializujú
`FoundryLocalManager`, výslovne stiahnu/a načítajú model z katalógu, spustia
voliteľnú službu HTTP a používajú `manager.urls[0]` na požiadavky kompatibilné s OpenAI.
Externí klienti môžu použiť koncový bod uvedený v `foundry server status`.

## Prístup k vývoju: SDK verzus príkazy Shell

### Použite Foundry Local SDK, keď:

- **Programové riadenie**: potrebujete plnú kontrolu nad životným cyklom agentov, vyhodnocovaním alebo pracovnými postupmi nasadenia
- **Vlastné nástroje**: vytvárate automatizáciu okolo Foundry Local (CI/Integrácia CD, orchestrácia viacerých agentov)
- **Detailný prístup**: potrebujete podrobné metadáta agentov, správu verzií alebo riadenie nástroja na vyhodnocovanie
- **Integrácia s Pythonom**: pracujete v prostrediach s intenzívnym využitím Pythonu alebo začleňujete logiku Foundry do širších aplikácií
- **Podnikové pracovné postupy**: implementujete modulárne pracovné postupy a reprodukovateľné procesy vyhodnocovania v súlade s referenčnými architektúrami Microsoftu

### Použite príkazy Shell, keď:

- **Rýchle testovanie**: vykonávate rýchle lokálne testovanie, manuálne spúšťate agentov alebo overujete nastavenie
- **Jednoduchosť CLI**: potrebujete jednoduché operácie CLI na spúšťanie/a zastavovanie agentov, kontrolu protokolov alebo základné vyhodnocovanie
- **Nenáročná automatizácia**: skriptujete jednoduchú automatizáciu bez potreby plnej integrácie SDK
- **Rýchle opakovanie**: cykly ladenia a vývoja, najmä v obmedzených prostrediach alebo pri nasadeniach na úrovni skupiny prostriedkov
- **Nastavenie a overenie**: počiatočná konfigurácia prostredia a rýchle úlohy overenia

## Osvedčené postupy a odporúčaný pracovný postup

Na základe princípov správy životného cyklu agentov, sledovania závislostí a reprodukovateľnosti s minimálnymi oprávneniami:

### Fáza 1: Základy a nastavenie
1. **Začnite príkazmi Shell** pri počiatočnom nastavení a rýchlom overení
2. **Overte prostredie** pomocou nástrojov CLI a základného nasadenia modelu
3. **Otestujte pripojenie** pomocou jednoduchých volaní REST a kontrol stavu

### Fáza 2: Vývoj a integrácia
1. **Prejdite na SDK** pre škálovateľné a sledovateľné pracovné postupy
2. **Implementujte programové riadenie** pre zložité interakcie agentov
3. **Vytvorte vlastné nástroje** pre šablóny pripravené pre komunitu a integráciu s Azure OpenAI

### Fáza 3: Produkcia a škálovanie
1. **Hybridný prístup** kombinujúci CLI na prevádzku a SDK na logiku aplikácie
2. **Podniková integrácia** s monitorovaním, zaznamenávaním a kanálmi nasadenia
3. **Príspevky komunity** prostredníctvom opakovane použiteľných šablón a osvedčených postupov

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->