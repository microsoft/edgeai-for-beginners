# Kapitola 06: Agentické systémy SLM: komplexný prehľad

Táto kapitola predstavuje agentov AI a malé jazykové modely (SLM) prostredníctvom troch lekcií: koncepty agentov a zdokumentovanú lokálnu integráciu, volanie funkcií a Model Context Protocol (MCP). Príklady rozlišujú medzi spustiteľným kódom v Pythone a koncepčnými porovnaniami, aby ste mohli každé API overiť podľa jeho aktuálnej dokumentácie.

## [Časť 1: Základy agentov AI a malých jazykových modelov](./01.IntroduceAgent.md)

Prvá časť predstavuje koncepty agentov, malé modely a kompromisy pri nasadzovaní na okrajových zariadeniach. Obsahuje jeden zdokumentovaný príklad v Pythone, ktorý využíva Microsoft Agent Framework s Foundry Local. Porovnania s inými prostrediami sú koncepčné, nejde o pokyny na inštaláciu ani o overené ukážky API.

### Preberané kľúčové koncepty:
- **Koncepty agentov**: Ako modely, nástroje a aplikácie spolupracujú
- **Základy SLM**: Ako veľkosť a schopnosti lokálneho modelu ovplyvňujú požiadavky na zariadenie
- **Kompromisy pri nasadzovaní na okrajových zariadeniach**: Aspekty formátov modelov, hardvéru a lokálneho odvodzovania
- **Zdokumentovaná integrácia**: Príklad v Pythone na pripojenie agenta k Foundry Local

Lekcia opisuje ďalšie prístupy k prostrediam na koncepčnej úrovni. Netvrdí, že samotné lokálne spracovanie zaručuje súkromie, bezpečnosť ani fungovanie bez pripojenia.

## [Časť 2: Volanie funkcií v malých jazykových modeloch](./02.FunctionCalling.md)

Druhá časť sa podrobne venuje **možnostiam volania funkcií**, — mechanizmu, ktorý premieňa statické jazykové modely na dynamických agentov AI schopných interakcie s reálnym svetom. Tento podrobný technický rozbor pokrýva celý pracovný postup od rozpoznania zámeru až po integráciu odpovede.

### Kľúčové oblasti implementácie:
- **Systematický pracovný postup**: Podrobný rozbor integrácie nástrojov, definovania funkcií, rozpoznávania zámeru, generovania výstupu JSON a externého vykonávania
- **Integrácia s Foundry Local**: Príklad v Pythone využívajúci aktuálne SDK a formát požiadavky na volanie nástrojov kompatibilný s OpenAI
- **Koncepčné vzory**: Príklady vlastných nástrojov, viacstupňových pracovných postupov a overovania na strane aplikácie
- **Aspekty produkčného nasadenia**: Obmedzovanie počtu požiadaviek, protokolovanie auditov, bezpečnostné opatrenia a stratégie optimalizácie výkonu

Lekcia rozlišuje spustiteľný príklad s Foundry Local od koncepčných integrácií alebo integrácií hostovaných externe, ktoré si vyžadujú vlastné aktuálne nastavenie balíkov a služieb.

## [Časť 3: Model Context Protocol (MCP) – integrácia](./03.IntroduceMCP.md)

Záverečná časť predstavuje **Model Context Protocol (MCP)**, otvorený štandard na prepájanie aplikácií AI s nástrojmi a údajmi. V príkladoch sa používa oficiálne Python SDK `mcp` vo verzii 2.3.0 a príklady pokrývajú prenosy stdio a aktuálny Streamable HTTP.

### Prehľad integrácie:
- **Architektúra protokolu**: Hostitelia, klienti, servery a nástroje, zdroje a výzvy, ktoré sprístupňujú
- **Aktuálny tok protokolu**: Metadáta zisťovania, bezstavové požiadavky HTTP POST a odpovede viazané na konkrétnu požiadavku
- **Prenosy**: stdio pre lokálne podprocesy a Streamable HTTP na sieťový prístup; starý prenosový prúd GET je zastaraný
- **Bezpečnosť**: Overovanie pôvodu, lokálne viazanie, autentifikácia, nedôveryhodný výstup nástrojov a izolované prostredie

MCP nezávisí od veľkosti modelu ani od poskytovateľa. Pripojenie servera automaticky nezaručuje bezpečnosť jeho nástrojov; hostiteľská aplikácia musí overovať výstupy a riadiť povolenia.

## Strategické dôsledky

Tieto tri časti spolu postupujú od základov agentov cez volanie funkcií až po interoperabilitu prostredníctvom MCP:

- **Výber modelu** vyvažuje kvalitu plnenia úloh a obmedzenia zariadenia
- **Nástroje riadené aplikáciou** môžu rozšíriť schopnosti modelu
- **MCP** poskytuje spoločný protokol na prepájanie klientov a serverov
- **Bezpečnostné opatrenia** zostávajú zodpovednosťou aplikácie a servera

Lekcie využívajú zdokumentovanú lokálnu integráciu tam, kde je k dispozícii, a neoverené vzory kódu jasne označujú ako koncepčné. Pred prispôsobením príkladov aplikácii overte verzie balíkov, schopnosti modelu a bezpečnostné správanie.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->