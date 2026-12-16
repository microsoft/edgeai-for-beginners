# Kapitola 03: Nasadzovanie malých jazykových modelov (SLM)

Táto komplexná kapitola skúma celý životný cyklus malých jazykových modelov (SLM) od teoretických základov cez praktické stratégie implementácie až po kontajnerizované riešenia pripravené na produkčné nasadenie. Kapitola je rozdelená do troch nadväzujúcich častí, ktoré čitateľov prevedú od základných konceptov až po pokročilé scenáre nasadenia.

## Štruktúra kapitoly a plán učenia

### **[Časť 1: Pokročilé učenie SLM – základy a optimalizácia](./01.SLMAdvancedLearning.md)**
Úvodná časť predstavuje teoretické základy potrebné na pochopenie malých jazykových modelov a ich strategického významu pri nasadzovaní umelej inteligencie na okrajových zariadeniach. Zahŕňa tieto témy:

- **Rámec klasifikácie podľa počtu parametrov**: Podrobný prehľad kategórií SLM od mikro SLM (100M – 1,4B parametrov) až po stredne veľké SLM (14B – 30B parametrov), so zameraním na modely ako Phi-4-mini-3.8B, séria Qwen3 a Google Gemma3 vrátane požiadaviek na hardvér a analýzy pamäťovej náročnosti jednotlivých kategórií modelov
- **Pokročilé optimalizačné techniky**: Komplexný prehľad metód kvantizácie s využitím frameworkov Llama.cpp, Microsoft Olive a Apple MLX vrátane najmodernejšej 1-bitovej kvantizácie BitNET, s praktickými príkladmi kódu znázorňujúcimi postupy kvantizácie a výsledky porovnávania výkonnosti
- **Stratégie získavania modelov**: Podrobná analýza ekosystému Hugging Face a katalógu modelov Azure AI Foundry na podnikové nasadzovanie SLM vrátane ukážok kódu na programové sťahovanie modelov, ich overovanie a konverziu formátov
- **Rozhrania API pre vývojárov**: Ukážky kódu v jazykoch Python, C++ a C# znázorňujúce načítanie modelov, vykonávanie inferencie a integráciu s obľúbenými frameworkmi, ako sú PyTorch, TensorFlow a ONNX Runtime

Táto základná časť zdôrazňuje rovnováhu medzi prevádzkovou efektívnosťou, flexibilitou nasadenia a nákladovou efektívnosťou, vďaka ktorej sú SLM ideálne pre scenáre okrajových výpočtov. Obsahuje aj praktické ukážky kódu, ktoré môžu vývojári priamo použiť vo svojich projektoch.

### **[Časť 2: Nasadenie v lokálnom prostredí – riešenia s dôrazom na súkromie](./02.DeployingSLMinLocalEnv.md)**
Druhá časť prechádza od teórie k praktickej implementácii a zameriava sa na stratégie lokálneho nasadenia, ktoré uprednostňujú suverenitu nad dátami a prevádzkovú nezávislosť. Medzi hlavné témy patria:

- **Univerzálna platforma Ollama**: Komplexný prehľad nasadzovania naprieč platformami so zameraním na vývojársky prívetivé pracovné postupy, správu životného cyklu modelov a prispôsobovanie pomocou súborov Modelfile vrátane kompletných ukážok integrácie REST API a skriptov na automatizáciu cez CLI
- **Microsoft Foundry Local**: Podnikové riešenia nasadenia s optimalizáciou založenou na ONNX, integráciou Windows ML a komplexnými bezpečnostnými funkciami, s ukážkami kódu v jazyku C# a Python na integráciu s natívnymi aplikáciami
- **Porovnávacia analýza**: Podrobné porovnanie frameworkov zahŕňajúce technickú architektúru, výkonnostné charakteristiky a odporúčania na optimalizáciu pre konkrétne prípady použitia, s kódom na porovnávanie výkonnosti pri vyhodnocovaní rýchlosti inferencie a využitia pamäte na rôznom hardvéri
- **Integrácia API**: Ukážkové aplikácie znázorňujúce tvorbu webových služieb, četovacích aplikácií a dátových spracovateľských postupov s využitím lokálne nasadených SLM, s ukážkami kódu v Node.js a Python Flask/FastAPI a ASP.NET Core
- **Testovacie frameworky**: Automatizované prístupy k testovaniu na zabezpečenie kvality modelov vrátane ukážok jednotkových a integračných testov implementácií SLM

Táto časť poskytuje praktické usmernenia organizáciám, ktoré chcú implementovať riešenia umelej inteligencie chrániace súkromie a zároveň si zachovať úplnú kontrolu nad prostredím nasadenia. Obsahuje pripravené ukážky kódu, ktoré môžu vývojári prispôsobiť svojim konkrétnym požiadavkám.

### **[Časť 3: Kontajnerizované nasadenie v cloude – riešenia pre produkčné nasadenie vo veľkom rozsahu](./03.DeployingSLMinCloud.md)**
Záverečná časť vyúsťuje do pokročilých stratégií kontajnerizovaného nasadenia a ako hlavnú prípadovú štúdiu predstavuje Microsoft Phi-4-mini-instruct. Zahŕňa tieto témy:

- **Nasadenie vLLM**: Optimalizácia vysokovýkonnej inferencie pomocou API kompatibilných s OpenAI, pokročilej akcelerácie GPU a konfigurácie na produkčnej úrovni vrátane kompletných súborov Dockerfile, manifestov Kubernetes a parametrov na ladenie výkonu
- **Orchestrácia kontajnerov Ollama**: Zjednodušené pracovné postupy nasadenia pomocou Docker Compose, varianty optimalizácie modelov a integrácia webového rozhrania, s ukážkami kanála CI/CD na automatizované nasadzovanie a testovanie
- **Implementácia ONNX Runtime**: Nasadenie optimalizované pre okrajové zariadenia s komplexnou konverziou modelov, stratégiami kvantizácie a kompatibilitou naprieč platformami vrátane podrobných ukážok kódu na optimalizáciu a nasadenie modelov
- **Monitorovanie a pozorovateľnosť**: Implementácia nástroja Prometheus/a dashboardov Grafana s vlastnými metrikami na monitorovanie výkonnosti SLM vrátane konfigurácie upozornení a agregácie protokolov
- **Vyvažovanie záťaže a škálovanie**: Praktické príklady horizontálneho a vertikálneho škálovania s konfiguráciami automatického škálovania založenými na využití CPU/a GPU a vzoroch požiadaviek
- **Posilnenie zabezpečenia**: Osvedčené postupy zabezpečenia kontajnerov vrátane obmedzenia oprávnení, sieťových politík a správy tajomstiev, ako sú kľúče API a prihlasovacie údaje na prístup k modelom

Každý prístup k nasadeniu je predstavený pomocou kompletných príkladov konfigurácie, testovacích postupov, kontrolných zoznamov pripravenosti na produkčné nasadenie a šablón infraštruktúry ako kódu, ktoré môžu vývojári priamo začleniť do svojich pracovných postupov nasadzovania.

## Hlavné výsledky učenia

Po absolvovaní tejto kapitoly budú čitatelia ovládať:

1. **Strategický výber modelov**: Pochopenie hraníc počtu parametrov a výber vhodných SLM na základe obmedzení zdrojov a výkonnostných požiadaviek
2. **Pokročilá optimalizácia**: Implementáciu pokročilých kvantizačných techník v rôznych frameworkoch s cieľom dosiahnuť optimálnu rovnováhu medzi výkonom a efektívnosťou
3. **Flexibilitu nasadenia**: Výber medzi lokálnymi riešeniami so zameraním na súkromie a škálovateľným kontajnerizovaným nasadením podľa potrieb organizácie
4. **Pripravenosť na produkčné nasadenie**: Konfiguráciu systémov monitorovania, zabezpečenia a škálovania pre podnikové nasadenia SLM

## Praktické zameranie a reálne aplikácie

Kapitola sa priebežne výrazne zameriava na praktické využitie a obsahuje:

- **Praktické ukážky**: Kompletné konfiguračné súbory, postupy testovania API a skripty na nasadenie
- **Porovnávanie výkonnosti**: Podrobné porovnania rýchlosti inferencie, využitia pamäte a požiadaviek na zdroje
- **Bezpečnostné aspekty**: Bezpečnostné postupy na podnikovej úrovni, rámce súladu s predpismi a stratégie ochrany údajov
- **Osvedčené postupy**: Postupy overené v produkčnom prostredí na monitorovanie, škálovanie a údržbu

## Perspektíva pripravená na budúcnosť

Kapitola sa končí výhľadom na vznikajúce trendy vrátane:

- pokročilých architektúr modelov s lepším pomerom efektívnosti
- hlbšej integrácie špecializovaných akcelerátorov umelej inteligencie s hardvérom
- vývoja ekosystému smerom k štandardizácii a interoperabilite
- vzorcov podnikového prijímania technológií, ktoré určujú požiadavky na súkromie a súlad s predpismi

Tento komplexný prístup zaručuje, že čitatelia budú dobre pripravení zvládať súčasné výzvy pri nasadzovaní SLM aj budúci technologický vývoj a prijímať informované rozhodnutia v súlade s konkrétnymi požiadavkami a obmedzeniami svojej organizácie.

Kapitola slúži ako praktická príručka na okamžitú implementáciu aj ako strategický zdroj na dlhodobé plánovanie nasadzovania umelej inteligencie. Zdôrazňuje kľúčovú rovnováhu medzi schopnosťami, efektívnosťou a prevádzkovou excelentnosťou, ktorá je základom úspešného nasadzovania SLM.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->