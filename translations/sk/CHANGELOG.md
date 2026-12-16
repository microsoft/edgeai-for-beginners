# Záznam zmien

Všetky významné zmeny v projekte EdgeAI for Beginners sú zdokumentované tu. Tento projekt používa záznamy podľa dátumu a štýl Keep a Changelog (Pridané, Zmenené, Opravené, Odstránené, Dokumentácia, Presunuté).

## 2026-12-13

### Zmenené
- Migrovali sme príklady cloudových služieb Azure z datovaného `2024-08-01-preview` endpointu na všeobecne dostupné rozhranie Microsoft Foundry Models v1 API na `/openai/v1/`.
- Aktualizovali sme minimálnu verziu Python OpenAI SDK na 3.68.0 v požiadavkách kurzu aj v príkladoch inštalácie.
- Zdokumentovali sme, že Foundry Local je všeobecne dostupný produkt, zatiaľ čo jeho aktuálny balík Python SDK je naďalej vo fáze Alpha na PyPI a jeho CLI zostáva vo fáze Preview; kurz si ponecháva pripnutie k najnovšiemu balíku Pythonu, pretože nebolo overené žiadne všeobecne dostupné vydanie Python SDK.
- Aktualizovali sme pripnuté verzie závislostí Workshopu na najnovšie vydania podporujúce minimálnu verziu Pythonu 3.11 kurzu: datasets 5.2.0, NumPy 2.4.6, pandas 3.1.2, scikit-learn 1.9.1 a Rich 15.0.0. NumPy 2.5 a scikit-learn 1.10 vyžadujú Python 3.12.
- Aktualizovali sme `requests` verziu pripnutú v Module08 na 2.34.2.
- Migrovali sme ukážku RAGAS zo Session 2 workshopu a notebook z ukončených `ragas.metrics` inštancií a `evaluate()` volania na `ragas.metrics.collections` s `llm_factory`.
- Aktualizovali sme príklady LangChain a Semantic Kernel v ukážke 10 modulu Module08 na LangChain 1.x `create_agent` a `async_client` a kľúčové argumenty Semantic Kernel `kernel.invoke` a zvýšili zodpovedajúce minimálne požadované verzie.

### Odstránené
- Odstránili sme zastaraný `asyncio` backport PyPI z ukážok 09 a 10 modulu Module08; `asyncio` je súčasťou Pythonu.
- Odstránili sme nepoužívanú závislosť `langchain-community` z ukážky 10 modulu Module08.

## 2026-12-12

### Zmenené
- Aktualizovali sme príklady CLI Foundry Local tak, aby používali aktuálne `foundry run`, `foundry server`, a príkazy vyrovnávacej pamäte modelov/.
- Vysvetlili sme, že Foundry Local prideľuje dynamický port a že ukážky majú používať endpoint zobrazený príkazom `foundry server status`.
- Odstránili sme nepodložené tvrdenia o celkovej dĺžke kurzu a výkone Phi Silica.
- Aktualizovali sme pokyny pre Gemma a Qwen tak, aby rozlišovali medzi dostupnými váhami modelu a licenčnými podmienkami a odkazovali na aktuálne karty modelov.

### Opravené
- Opravili sme párovanie importov vo validačnom skripte Workshopu a chybu syntaxe Pythonu.
- Aktualizovali sme testovací spúšťač Workshopu tak, aby spúšťal ukážky ako moduly a používal aktuálne príkazy na zistenie stavu Foundry Local.
- Opravili sme linter CLI pre Markdown tak, aby povoľoval podporované `foundry model info`, `download`a `unload` príkazy; obnovili sme ich príklady v angličtine a pridali regresné testy.
- Aktualizovali sme závislosť Chainlit v ukážke chatu Module08 na aktuálne opravené vydanie.

## 2025-10-30

### Pridané – komplexné vylepšenie AI agentov modulu Module06
- **Integrácia Microsoft Agent Framework** (`Module06/01.IntroduceAgent.md`):
  - Kompletná sekcia o Microsoft Agent Framework pre vývoj agentov pripravených na produkčné nasadenie
  - Podrobné vzory integrácie s Foundry Local na nasadenie na okraji siete
  - Príklady orchestrácie viacerých agentov so špecializovanými modelmi SLM
  - Vzory podnikových nasadení so správou zdrojov a monitorovaním
  - Funkcie zabezpečenia a súladu pre agentové systémy na okraji siete
  - Príklady implementácií z praxe (maloobchod, zdravotníctvo, zákaznícka podpora)

- **Stratégie nasadzovania SLM agentov do produkcie**:
  - **Foundry Local**: Kompletná dokumentácia podnikového runtime prostredia edge AI vrátane inštalácie, konfigurácie a vzorov pre produkčné nasadenie
  - **Ollama**: Vylepšené nasadzovanie zamerané na komunitu s komplexným monitorovaním a správou modelov
  - **VLLM**: Vysokovýkonný inferenčný engine s pokročilými optimalizačnými technikami a podnikovými funkciami
  - Kontrolné zoznamy pre produkčné nasadenie a porovnávacie tabuľky pre všetky tri platformy

- **Vylepšenie rámcov SLM optimalizovaných pre edge**:
  - **ONNX Runtime**: Nová komplexná sekcia pre nasadzovanie SLM agentov naprieč platformami
  - Univerzálne vzory nasadzovania v systémoch Windows, Linux, macOS, iOS a Android
  - Možnosti hardvérovej akcelerácie (CPU, GPU, NPU) s automatickou detekciou
  - Funkcie pripravené na produkčné nasadenie a optimalizácie špecifické pre agentov
  - Kompletné príklady implementácie s integráciou Microsoft Agent Framework

- **Referencie a ďalšie čítanie**:
  - Komplexná knižnica zdrojov s viac než 100 dôveryhodnými zdrojmi
  - Kľúčové výskumné práce o AI agentoch a malých jazykových modeloch
  - Oficiálna dokumentácia všetkých hlavných rámcov a nástrojov
  - Odvetvové správy, analýzy trhu a technické benchmarky
  - Vzdelávacie zdroje, konferencie a komunitné fóra
  - Normy, špecifikácie a rámce súladu

### Zmenené – modernizácia obsahu modulu Module06
- **Vylepšené vzdelávacie ciele**: Pridané zvládnutie Microsoft Agent Framework a schopnosti nasadzovania na okraji siete
- **Zameranie na produkčné nasadenie**: Posun od koncepčných pokynov k pokynom pripraveným na implementáciu s príkladmi z produkcie
- **Príklady kódu**: Aktualizované všetky príklady, aby používali moderné vzory SDK a osvedčené postupy
- **Architektonické vzory**: Pridané hierarchické architektúry agentov a koordinácia medzi okrajom siete a cloudom
- **Optimalizácia výkonu**: Vylepšené odporúčaniami na správu zdrojov a automatické škálovanie

### Dokumentácia – vylepšenie štruktúry modulu Module06
- **Komplexné pokrytie Agent Framework**: Od základných konceptov po podnikové nasadenie
- **Stratégie produkčného nasadzovania**: Kompletné príručky pre Foundry Local, Ollama a VLLM
- **Optimalizácia naprieč platformami**: Pridaný ONNX Runtime na univerzálne nasadzovanie
- **Knižnica zdrojov**: Rozsiahle referencie na ďalšie vzdelávanie a implementáciu

### Pridané – aktualizácia dokumentácie Model Context Protocol modulu Module06 (MCP) Aktualizácia dokumentácie
- **Modernizácia úvodu do MCP** (`Module06/03.IntroduceMCP.md`):
  - Aktualizované podľa najnovších špecifikácií MCP zo stránky modelcontextprotocol.io (verzia z 2025-06-18)
  - Pridaná oficiálna analógia s USB-C pre štandardizované prepojenia aplikácií umelej inteligencie
  - Aktualizovaná sekcia architektúry podľa oficiálneho dvojvrstvového návrhu (Dátová vrstva + transportná vrstva)
  - Vylepšená dokumentácia základných primitív o primitívy servera (Nástroje, zdroje, výzvy) a primitívy klienta (Vzorkovanie, vyžiadanie informácií, zaznamenávanie)

- **Komplexné referencie a zdroje MCP**:
  - Pridaný odkaz na **MCP pre začiatočníkov** odkaz (https://aka.ms/mcp-for-beginners) 
  - Oficiálna dokumentácia a špecifikácie MCP (modelcontextprotocol.io)
  - Zdroje pre vývoj vrátane MCP Inspector a referenčných implementácií
  - Technické štandardy (JSON-RPC 2.0, JSON Schema, OpenAPI, Server-Sent Events)


### Pridané – integrácia Qualcomm QNN do modulu Module04
- **Nová sekcia 7: Qualcomm QNN Optimization Suite** (`Module04/05.QualcommQNN.md`):
  - Komplexná príručka s viac než 400 riadkami o zjednotenom inferenčnom rámci AI od Qualcommu
  - Podrobné pokrytie heterogénnych výpočtov (Hexagon NPU, Adreno GPU, Kryo CPU)
  - Hardvérovo orientovaná optimalizácia pre platformy Snapdragon s inteligentným rozdeľovaním úloh
  - Pokročilé techniky kvantizácie (INT8, INT16, zmiešaná presnosť) pre nasadenie v mobilných zariadeniach
  - Optimalizácia energeticky úspornej inferencie pre zariadenia napájané batériou a aplikácie v reálnom čase
  - Kompletná príručka inštalácie s nastavením QNN SDK a konfiguráciou prostredia
  - Praktické príklady: konverzia PyTorch na QNN, optimalizácia viacerých backendov, generovanie kontextových binárnych súborov
  - Pokročilé vzory používania: vlastná konfigurácia backendu, dynamická kvantizácia, profilovanie výkonu
  - Komplexná sekcia riešenia problémov a komunitné zdroje

- **Vylepšená štruktúra modulu Module04**:
  - Aktualizovaný súbor README.md so 7 postupne nadväzujúcimi sekciami (predtým 6)
  - Pridaný Qualcomm QNN do tabuľky výkonnostných benchmarkov (Zrýchlenie výkonu 5- až 15-násobne, zníženie využitia pamäte o 50 až 80 %)
  - Komplexné vzdelávacie výsledky pre nasadzovanie AI v mobilných zariadeniach a optimalizáciu spotreby energie

### Zmenené – aktualizácie dokumentácie modulu Module04
- **Vylepšenie dokumentácie Microsoft Olive** (`Module04/03.MicrosoftOlive.md`):
  - Pridaná komplexná sekcia „Olive Recipes Repository“ s viac než 100 vopred pripravenými optimalizačnými receptami
  - Podrobné pokrytie podporovaných rodín modelov (Phi, Llama, Qwen, Gemma, Mistral, DeepSeek)
  - Praktické príklady prispôsobovania receptov a príspevkov komunity
  - Vylepšené benchmarkmi výkonu a pokynmi na integráciu

- **Zmena poradia sekcií v module Module04**:
  - Apple MLX presunutý do sekcie 5 (predtým sekcia 6)
  - Syntéza pracovných postupov presunutá do sekcie 6 (predtým sekcia 7)  
  - Qualcomm QNN zaradený ako sekcia 7 (špecializované mobilné/zameranie na edge)
  - Zodpovedajúcim spôsobom aktualizované všetky odkazy na súbory a navigačné odkazy

### Opravené – overovanie ukážok Workshopu
- **chat_bootstrapoverovanie a oprava súboru .py**:
  - Opravený poškodený príkaz import (`util.util.workshop_utils` → `util.workshop_utils`)
  - Vytvorený chýbajúci súbor `__init__.py` v balíku util na správne rozpoznávanie modulov Pythonu
  - Nainštalované požadované závislosti (openai, foundry-local-sdk) v prostredí conda
  - Úspešne overené spustenie ukážky s predvolenými aj vlastnými výzvami
  - Potvrdená integrácia so službou Foundry Local a načítavaním modelov (phi-4-mini s optimalizáciou CUDA)

### Dokumentácia – aktualizácie komplexnej príručky
- **Kompletná reštrukturalizácia súboru README.md modulu Module04**:
  - Pridaný Qualcomm QNN ako hlavný optimalizačný rámec popri OpenVINO, Olive a MLX
  - Aktualizované vzdelávacie výsledky kapitoly o nasadzovaní AI v mobilných zariadeniach a optimalizácii spotreby energie
  - Vylepšená tabuľka porovnania výkonu o metriky QNN a mobilné/prípady použitia na okraji siete
  - Zachovaný logický postup od podnikových riešení po optimalizácie špecifické pre platformy

- **Krížové odkazy a navigácia**:
  - Aktualizované všetky interné odkazy a odkazy na súbory podľa nového číslovania sekcií
  - Vylepšený opis syntézy pracovných postupov, ktorý zahŕňa mobilné, desktopové a cloudové prostredia
  - Pridané komplexné odkazy na zdroje ekosystému pre vývojárov Qualcommu

## 2025-10-08

### Pridané – komplexná aktualizácia Workshopu
- **Kompletné prepísanie súboru README.md Workshopu**:
  - Pridaný komplexný úvod vysvetľujúci prínosy Edge AI (súkromie, výkon, náklady)
  - Vytvorených 6 hlavných vzdelávacích cieľov s podrobnými kompetenciami
  - Pridaná tabuľka vzdelávacích výsledkov s výstupmi a maticou kompetencií
  - Zahrnutá sekcia zručností relevantných pre pracovné uplatnenie
  - Pridaná stručná úvodná príručka s predpokladmi a nastavením v 3 krokoch
  - Vytvorené tabuľky zdrojov pre ukážky v Pythone (8 súborov s časmi spustenia)
  - Pridaná tabuľka notebookov Jupyter (8 notebookov s hodnotením náročnosti)
  - Vytvorená tabuľka dokumentácie (7 kľúčových dokumentov s pokynmi „Kedy použiť“)
  - Pridané odporúčania pre vzdelávacie cesty s rôznou úrovňou náročnosti

- **Infraštruktúra na overovanie a testovanie Workshopu**:
  - Vytvorený súbor `scripts/validate_samples.py` – komplexný nástroj na overovanie syntaxe, importov a osvedčených postupov
  - Vytvorený súbor `scripts/test_samples.py` – spúšťač testov všetkých ukážok v Pythone
  - Pridaná dokumentácia overovania do súboru `scripts/README.md`

- **Komplexná dokumentácia**:
  - Vytvorený súbor `SAMPLES_UPDATE_SUMMARY.md` – podrobná príručka s viac než 400 riadkami, ktorá pokrýva všetky vylepšenia
  - Vytvorený súbor `UPDATE_COMPLETE.md` – súhrn aktualizácie pre vedenie
  - Vytvorený súbor `QUICK_REFERENCE.md` – stručná referenčná karta Workshopu

### Zmenené – modernizácia ukážok Pythonu Workshopu
- **Všetkých 8 ukážok v Pythone aktualizovaných podľa osvedčených postupov**:
  - Vylepšené spracovanie chýb pomocou blokov try-except okolo všetkých operácií I/O
  - Pridané typové anotácie a komplexné docstringy
  - Implementovaný jednotný vzor [INFO]/[ERROR]/[RESULT] zaznamenávania INFO/ERROR/RESULT
  - Voliteľné importy zabezpečené upozorneniami na inštaláciu
  - Vylepšená spätná väzba pre používateľa vo všetkých ukážkach

- **session01/chat_bootstrap.py**:
  - Vylepšená inicializácia klienta s komplexnými chybovými hláseniami
  - Vylepšené spracovanie chýb pri streamovaní s overovaním častí
  - Pridané lepšie spracovanie výnimiek pri nedostupnosti služby

- **session02/rag_pipeline.py**:
  - Pridaná ochrana importov pre sentence-transformers s pokynmi na inštaláciu
  - Vylepšené spracovanie chýb pri operáciách vkladania a generovania
  - Vylepšené formátovanie výstupu pomocou štruktúrovaných výsledkov

- **session02/rag_eval_ragas.py**:
  - Zabezpečené voliteľné importy (ragas, datasets) pomocou používateľsky zrozumiteľných chybových hlásení
  - Pridané spracovanie chýb pre metriky vyhodnocovania
  - Vylepšené formátovanie výstupu pre výsledky vyhodnotenia

- **session03/benchmark_oss_models.py**:
  - Implementované plynulé zníženie úrovne funkčnosti (pokračuje aj pri zlyhaní modelu)
  - Pridané podrobné informovanie o priebehu a spracovanie chýb pre jednotlivé modely
  - Vylepšený výpočet štatistík komplexným zotavením po chybách

- **session04/model_compare.py**:
  - Pridané typové anotácie (Návratové typy Tuple)
  - Vylepšené formátovanie výstupu pomocou štruktúrovaných výsledkov JSON
  - Implementované spracovanie chýb a zotavenie pre jednotlivé modely

- **session05/agents_orchestrator.py**:
  - Vylepšený Agent.act() o komplexné docstringy
  - Pridané spracovanie chýb v pipeline so zaznamenávaním jednotlivých fáz
  - Vylepšená správa pamäte a sledovanie stavu

- **session06/models_router.py**:
  - Vylepšená dokumentácia funkcií všetkých komponentov smerovania
  - Pridané podrobné zaznamenávanie do funkcie route() funkcia
  - Vylepšený výstup testov pomocou štruktúrovaných výsledkov

- **session06/models_pipeline.py**:
  - Pridané spracovanie chýb do funkcie chat() pomocná funkcia
  - Vylepšená pipeline() o zaznamenávanie jednotlivých fáz a informovanie o priebehu
  - Vylepšená hlavná funkcia() o komplexné zotavenie po chybách

### Dokumentácia – vylepšenie dokumentácie Workshopu
- Aktualizovaný hlavný súbor README.md o sekciu Workshopu zdôrazňujúcu praktickú vzdelávaciu cestu
- Vylepšený súbor STUDY_GUIDE.md o komplexnú sekciu Workshopu, ktorá zahŕňa:
  - Vzdelávacie ciele a oblasti štúdia
  - Otázky na sebahodnotenie
  - Praktické cvičenia s odhadovaným časom
  - Rozvrhnutie času na sústredené aj čiastočné štúdium
  - Pridaný Workshop do šablóny sledovania pokroku
- Aktualizovaná príručka časového rozvrhnutia z 20 hodín na 30 hodín (vrátane Workshopu)
- Do súboru README pridané opisy ukážok Workshopu a vzdelávacie výsledky

### Opravené
- Vyriešené nejednotné vzory spracovania chýb v ukážkach Workshopu
- Opravené chyby importu voliteľných závislostí pomocou správnych ochranných kontrol
- Opravené chýbajúce typové anotácie v kľúčových funkciách
- Vyriešená nedostatočná spätná väzba pre používateľa pri chybových situáciách
- Opravené problémy s overovaním pomocou komplexnej testovacej infraštruktúry

---

## 2025-09-23

### Zmenené – modernizácia hlavného modulu 08
- **Komplexné zosúladenie so vzormi repozitára Microsoft Foundry-Local**
  - Aktualizované všetky ukážky kódu tak, aby používali moderné `FoundryLocalManager` a integráciu OpenAI SDK
  - Nahradené zastarané manuálne `requests` volania správnym používaním SDK
  - Implementačné vzory zosúladené s oficiálnou dokumentáciou a ukážkami spoločnosti Microsoft

- **Modernizácia súboru 05.AIPoweredAgents.md**:
  - Orchestrácia viacerých agentov aktualizovaná tak, aby používala moderné vzory SDK
  - Implementácia koordinátora vylepšená o pokročilé funkcie (spätnoväzbové slučky, monitorovanie výkonu)
  - Pridané komplexné spracovanie chýb a kontroly stavu služieb
  - Integrované správne odkazy na lokálne ukážky (`samples/05/multi_agent_orchestration.ipynb`)
  - Aktualizované ukážky volania funkcií tak, aby používali moderný `tools` parameter namiesto zastaraného `functions`
  - Pridané vzory pripravené na produkčné nasadenie s monitorovaním a sledovaním štatistík

- **Kompletné prepracovanie súboru 06.ModelsAsTools.md**:
  - Základný register nástrojov nahradený inteligentným smerovačom modelov
  - Pridaný výber modelu na základe kľúčových slov pre rôzne typy úloh (všeobecné, uvažovanie, kód, tvorivé úlohy)
  - Integrovaná konfigurácia založená na prostredí s flexibilným priraďovaním modelov
  - Vylepšené o komplexné monitorovanie stavu služieb a spracovanie chýb
  - Pridané vzory pre produkčné nasadenie s monitorovaním požiadaviek a sledovaním výkonu
  - Zosúladené s lokálnou implementáciou v `samples/06/router.py` a `samples/06/model_router.ipynb`

- **Vylepšenia štruktúry dokumentácie**:
  - Pridané úvodné časti, ktoré zdôrazňujú modernizáciu a zosúladenie s SDK
  - Vylepšené o emotikony a prehľadnejšie formátovanie na zvýšenie čitateľnosti
  - V celej dokumentácii pridané správne odkazy na lokálne ukážkové súbory
  - Zahrnuté pokyny a osvedčené postupy pre implementáciu pripravenú na produkčné nasadenie

### Pridané
- Komplexné úvodné časti v súboroch modulu 08, ktoré zdôrazňujú integráciu moderného SDK
- Prehľad architektúry s pokročilými funkciami (systémy s viacerými agentmi, inteligentné smerovanie)
- Priame odkazy na lokálne ukážkové implementácie na praktické vyskúšanie
- Pokyny pre produkčné nasadenie so vzormi monitorovania a spracovania chýb
- Interaktívne ukážky poznámkových blokov Jupyter s pokročilými funkciami a porovnávacími testami

### Opravené
- Nesúlady medzi dokumentáciou a skutočnými ukážkovými implementáciami
- Zastarané vzory používania SDK v celom module 08
- Chýbajúce odkazy na rozsiahlu knižnicu lokálnych ukážok
- Nejednotné prístupy k implementácii v rôznych častiach

---

## 2025-09-18

### Pridané
- Modul 08: Microsoft Foundry Local – kompletná súprava nástrojov pre vývojárov
  - Šesť lekcií: nastavenie, integrácia Azure AI Foundry, modely s otvoreným zdrojovým kódom, špičkové ukážky, agenti a modely ako nástroje
  - Spustiteľné ukážky v `Module08/samples/01`–`06` s pokynmi pre Windows cmd
    - `01` Rýchly chat cez REST (`chat_quickstart.py`)
    - `02` Rýchly štart SDK s OpenAI/Podpora Foundry Local a Azure OpenAI (`sdk_quickstart.py`)
    - `03` Zoznamovanie a porovnávanie výkonu cez CLI (`list_and_bench.cmd`)
    - `04` Ukážka Chainlit (`app.py`)
    - `05` Orchestrácia viacerých agentov (`python -m samples.05.agents.coordinator`)
    - `06` Smerovač modelov ako nástrojov (`router.py`)
- Podpora Azure OpenAI v ukážke SDK z lekcie 2 s konfiguráciou premenných prostredia
- `.vscode/settings.json` na nastavenie odkazu na `Module08/.venv` a zlepšenie rozpoznávania Pythonu pri analýze
- `.env` s `PYTHONPATH` tipom pre VS Code/s ohľadom na Pylance

### Zmenené
- Predvolený model aktualizovaný na `phi-4-mini` v dokumentácii a ukážkach modulu 08; odstránené zostávajúce `phi-3.5` zmienky v module 08
- Vylepšenia smerovača (`Module08/samples/06/router.py`) vylepšenia:
  - Zisťovanie koncových bodov cez `foundry service status` s analýzou regulárnym výrazom
  - `/v1/models` kontrola stavu pri spustení
  - Register modelov konfigurovateľný cez premenné prostredia (`GENERAL_MODEL`, `REASONING_MODEL`, `CODE_MODEL`, `TOOL_REGISTRY` JSON)
- Aktualizované požiadavky: `Module08/requirements.txt` teraz zahŕňa `openai` (popri `requests`, `chainlit`)
- Pokyny k ukážke Chainlit spresnené a doplnené o riešenie problémov; rozpoznávanie importov cez nastavenia pracovného priestoru

### Opravené
- Vyriešené problémy s importmi:
  - Smerovač už nezávisí od neexistujúceho modulu `utils` ; funkcie sú vložené priamo
  - Koordinátor používa relatívny import (`from .specialists import ...`) a spúšťa sa cez cestu k modulu
  - VS Code/Konfigurácia Pylance na rozpoznávanie `chainlit` a importov balíkov
- Opravený drobný preklep v `STUDY_GUIDE.md` a pridané pokrytie modulu 08

### Odstránené
- Odstránený nepoužívaný `Module08/infra/obs.py` a prázdny adresár odstránený `infra/` ; vzory observability zostali v dokumentácii ako voliteľné

### Presunuté
- Ukážky modulu 08 zlúčené pod `Module08/samples` s priečinkami označenými číslami lekcií
  - Aplikácia Chainlit presunutá do `samples/04`
  - Agenti presunutí do `samples/05` a pridané `__init__.py` súbory na rozpoznávanie balíkov

### Dokumentácia
- Dokumentácia lekcií modulu 08 a všetky súbory README k ukážkam doplnené o odkazy na Microsoft Learn a dôveryhodných dodávateľov
- `Module08/README.md` aktualizované o prehľad ukážok, konfiguráciu smerovača a tipy na overenie
- `Module07/README.md` Časť Foundry Local pre Windows overená podľa dokumentácie Learn
- `STUDY_GUIDE.md` aktualizované:
  - Modul 08 pridaný do prehľadu, harmonogramov a nástroja na sledovanie pokroku
  - Pridaná komplexná časť Referencie (Foundry Local, Azure AI, Olive, ONNX Runtime, OpenVINO, MLX, Llama.cpp, vLLM, Ollama, AI Toolkit, Windows ML)

---

## Historický (prehľad)
- Stanovená architektúra kurzu a moduly (Moduly 01–07)
- Postupná modernizácia obsahu, štandardizácia formátovania a pridané prípadové štúdie
- Rozšírené pokrytie optimalizačných rámcov (Llama.cpp, Olive, OpenVINO, Apple MLX)

## Nevydané / Nevybavené úlohy (návrhy)
- Voliteľné testy dymovej skúšky pre jednotlivé ukážky na overenie dostupnosti Foundry Local
- Skontrolovať preklady a zosúladiť odkazy na modely (napr. `phi-4-mini`) tam, kde je to vhodné
- Pridať minimálnu konfiguráciu pyright, ak tímy uprednostňujú prísne kontroly v celom pracovnom priestore

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->