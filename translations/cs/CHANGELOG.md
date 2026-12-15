# Protokol změn

Všechny významné změny v EdgeAI for Beginners jsou zaznamenány zde. Tento projekt používá záznamy podle data a styl Keep a Changelog (Přidáno, změněno, opraveno, odstraněno, dokumentace, přesunuto).

## 2026-12-13

### Změněno
- Převedeny příklady Azure cloudu z datovaného `2024-08-01-preview` koncového bodu na obecně dostupné rozhraní API Microsoft Foundry Models v1 `/openai/v1/`.
- Aktualizována minimální verze Python SDK OpenAI na 3.68.0 v požadavcích kurzu i příkladech instalace.
- Zdokumentováno, že Foundry Local je obecně dostupný produkt, zatímco jeho aktuální balíček Python SDK zůstává na PyPI ve verzi Alpha a jeho CLI ve verzi Preview; kurz zachovává nejnovější verzi balíčku Python, protože nebylo ověřeno žádné obecně dostupné vydání Python SDK.
- Aktualizovány verze závislostí Workshopu na nejnovější vydání podporující minimální verzi Pythonu 3.11 požadovanou kurzem: datasets 5.2.0, NumPy 2.4.6, pandas 3.1.2, scikit-learn 1.9.1 a Rich 15.0.0. NumPy 2.5 a scikit-learn 1.10 vyžadují Python 3.12.
- Aktualizována verze `requests` v Module08 na 2.34.2.
- Převeden ukázkový kód RAGAS a notebook Workshop Session 2 z nepodporovaných `ragas.metrics` instancí a volání `evaluate()` na `ragas.metrics.collections` s `llm_factory`.
- Aktualizovány příklady LangChain a Semantic Kernel v ukázce 10 modulu Module08 na LangChain 1.x `create_agent` a klíčové argumenty Semantic Kernel `async_client` a klíčová slova `kernel.invoke` a zvýšeny odpovídající minimální požadované verze.

### Odstraněno
- Odstraněn zastaralý `asyncio` backport PyPI z ukázek 09 a 10 modulu Module08; `asyncio` je součástí Pythonu.
- Odstraněna nepoužívaná `langchain-community` závislost z ukázky 10 modulu Module08.

## 2026-12-12

### Změněno
- Aktualizovány příklady CLI Foundry Local tak, aby používaly aktuální příkazy `foundry run`, `foundry server`a příkazy pro mezipaměť modelů/.
- Upřesněno, že Foundry Local přiřazuje dynamický port a že ukázky mají používat koncový bod zobrazený příkazem `foundry server status`.
- Odstraněna nepodložená tvrzení o souhrnné délce kurzu a výkonu Phi Silica.
- Aktualizovány pokyny pro Gemma a Qwen tak, aby rozlišovaly dostupné váhy modelů od licenčních podmínek a odkazovaly na aktuální karty modelů.

### Opraveno
- Opraveno párování importů ve validačním skriptu Workshopu a chyba syntaxe Pythonu.
- Aktualizován testovací spouštěč Workshopu tak, aby spouštěl ukázky jako moduly a používal aktuální příkazy stavu Foundry Local.
- Opraven linter CLI pro Markdown tak, aby povoloval podporované příkazy `foundry model info`, `download`a `unload` ; obnoveny jejich anglické příklady a přidány regresní testy.
- Aktualizována závislost Chainlit v ukázce chatu Module08 na aktuální opravené vydání.

## 2025-10-30

### Přidáno – komplexní vylepšení AI agentů v Module06
- **Integrace Microsoft Agent Framework** (`Module06/01.IntroduceAgent.md`):
  - Kompletní část o Microsoft Agent Framework pro vývoj agentů připravených k produkčnímu nasazení
  - Podrobné vzory integrace s Foundry Local pro nasazení na okraji sítě
  - Příklady orchestrace více agentů se specializovanými modely SLM
  - Vzory podnikového nasazení se správou prostředků a monitorováním
  - Funkce zabezpečení a dodržování předpisů pro systémy agentů na okraji sítě
  - Příklady implementace z praxe (maloobchod, zdravotnictví, zákaznický servis)

- **Strategie nasazení SLM v produkčním prostředí**:
  - **Foundry Local**: Kompletní dokumentace běhového prostředí edge AI na podnikové úrovni včetně instalace, konfigurace a vzorů pro produkční nasazení
  - **Ollama**: Rozšířené nasazení zaměřené na komunitu s komplexním monitorováním a správou modelů
  - **VLLM**: Vysoce výkonný inferenční engine s pokročilými optimalizačními technikami a podnikovými funkcemi
  - Kontrolní seznamy pro produkční nasazení a srovnávací tabulky pro všechny tři platformy

- **Vylepšení frameworků SLM optimalizovaných pro edge**:
  - **ONNX Runtime**: Nová komplexní část o nasazení agentů SLM napříč platformami
  - Univerzální vzory nasazení napříč Windows, Linuxem, macOS, iOS a Androidem
  - Možnosti hardwarové akcelerace (CPU, GPU, NPU) s automatickou detekcí
  - Funkce připravené pro produkční nasazení a optimalizace specifické pro agenty
  - Kompletní příklady implementace s integrací Microsoft Agent Framework

- **Odkazy a další četba**:
  - Komplexní knihovna zdrojů s více než 100 důvěryhodnými zdroji
  - Základní výzkumné práce o agentech AI a malých jazykových modelech
  - Oficiální dokumentace všech hlavních frameworků a nástrojů
  - Průmyslové zprávy, analýzy trhu a technická srovnání
  - Vzdělávací zdroje, konference a komunitní fóra
  - Standardy, specifikace a rámce pro dodržování předpisů

### Změněno – modernizace obsahu Module06
- **Vylepšené výukové cíle**: Přidány znalosti Microsoft Agent Framework a možnosti nasazení na okraji sítě
- **Zaměření na produkční nasazení**: Přechod od koncepčních pokynů k pokynům připraveným k implementaci s produkčními příklady
- **Ukázky kódu**: Všechny ukázky aktualizovány tak, aby používaly moderní vzory SDK a osvědčené postupy
- **Architektonické vzory**: Přidány hierarchické architektury agentů a koordinace mezi edge a cloudem
- **Optimalizace výkonu**: Rozšířeno o doporučení pro správu prostředků a automatické škálování

### Dokumentace – vylepšení struktury Module06
- **Komplexní pokrytí Agent Framework**: Od základních konceptů až po podnikové nasazení
- **Strategie produkčního nasazení**: Kompletní průvodce pro Foundry Local, Ollama a VLLM
- **Optimalizace napříč platformami**: Přidán ONNX Runtime pro univerzální nasazení
- **Knihovna zdrojů**: Rozsáhlé odkazy pro další studium a implementaci

### Přidáno – aktualizace dokumentace Model Context Protocol v Module06 (MCP) Aktualizace dokumentace
- **Modernizace úvodu do MCP** (`Module06/03.IntroduceMCP.md`):
  - Aktualizováno podle nejnovějších specifikací MCP z webu modelcontextprotocol.io (verze z 2025-06-18)
  - Přidána oficiální analogie USB-C pro standardizované propojení aplikací AI
  - Aktualizována část o architektuře podle oficiálního dvouvrstvého návrhu (Datová vrstva + transportní vrstva)
  - Rozšířena dokumentace základních primitiv o serverová primitiva (Nástroje, zdroje, výzvy) a klientská primitiva (Vzorkování, vyžádání informací, protokolování)

- **Komplexní reference a zdroje MCP**:
  - Přidán odkaz na **MCP pro začátečníky** zde (https://aka.ms/mcp-for-beginners) 
  - Oficiální dokumentace a specifikace MCP (modelcontextprotocol.io)
  - Zdroje pro vývoj včetně MCP Inspector a referenčních implementací
  - Technické standardy (JSON-RPC 2.0, JSON Schema, OpenAPI, Server-Sent Events)


### Přidáno – integrace Qualcomm QNN v Module04
- **Nová část 7: Sada nástrojů Qualcomm QNN Optimization Suite** (`Module04/05.QualcommQNN.md`):
  - Komplexní průvodce o více než 400 řádcích, který pokrývá jednotný inferenční framework AI společnosti Qualcomm
  - Podrobné pokrytí heterogenního výpočtu (NPU Hexagon, GPU Adreno, CPU Kryo)
  - Optimalizace zohledňující hardware pro platformy Snapdragon s inteligentním rozdělováním úloh
  - Pokročilé techniky kvantizace (INT8, INT16, smíšená přesnost) pro mobilní nasazení
  - Optimalizace energeticky úsporné inference pro zařízení napájená bateriemi a aplikace v reálném čase
  - Kompletní průvodce instalací s nastavením QNN SDK a konfigurací prostředí
  - Praktické příklady: převod PyTorch na QNN, optimalizace více backendů, generování binárních souborů kontextu
  - Pokročilé vzory použití: konfigurace vlastního backendu, dynamická kvantizace, profilování výkonu
  - Komplexní část věnovaná řešení problémů a komunitním zdrojům

- **Vylepšená struktura Module04**:
  - Aktualizován README.md tak, aby obsahoval 7 postupně navazujících částí (dříve 6)
  - Přidán Qualcomm QNN do tabulky výkonnostních testů (Zrychlení 5–15×, snížení využití paměti o 50–80 %)
  - Komplexní studijní výstupy pro nasazení AI v mobilních zařízeních a optimalizaci spotřeby

### Změněno – aktualizace dokumentace Module04
- **Vylepšení dokumentace Microsoft Olive** (`Module04/03.MicrosoftOlive.md`):
  - Přidána komplexní část „Úložiště receptů Olive“ pokrývající více než 100 předpřipravených optimalizačních receptů
  - Podrobné pokrytí podporovaných rodin modelů (Phi, Llama, Qwen, Gemma, Mistral, DeepSeek)
  - Praktické příklady přizpůsobení receptů a příspěvků komunity
  - Rozšířeno o výkonnostní srovnání a pokyny k integraci

- **Změna pořadí částí v Module04**:
  - Apple MLX přesunut do části 5 (dříve část 6)
  - Syntéza pracovního postupu přesunuta do části 6 (dříve část 7)  
  - Qualcomm QNN zařazen do části 7 (specializované mobilní/zaměření na edge)
  - Odpovídajícím způsobem aktualizovány všechny odkazy na soubory a navigační odkazy

### Opraveno – ověřování ukázek Workshopu
- **chat_bootstrapověření a oprava .py**:
  - Opraven poškozený příkaz import (`util.util.workshop_utils` → `util.workshop_utils`)
  - Vytvořen chybějící soubor `__init__.py` v balíčku util pro správné rozlišení modulu Pythonu
  - Nainstalovány požadované závislosti (openai, foundry-local-sdk) v prostředí conda
  - Úspěšně ověřeno spouštění ukázek s výchozími i vlastními výzvami
  - Potvrzena integrace se službou Foundry Local a načítání modelů (phi-4-mini s optimalizací CUDA)

### Dokumentace – aktualizace komplexního průvodce
- **Kompletní restrukturalizace README.md modulu Module04**:
  - Přidán Qualcomm QNN jako hlavní optimalizační framework vedle OpenVINO, Olive a MLX
  - Aktualizovány studijní výstupy kapitol o nasazení AI v mobilních zařízeních a optimalizaci spotřeby
  - Vylepšena srovnávací tabulka výkonu o metriky QNN a mobilní/případy použití na edge zařízeních
  - Zachován logický postup od podnikových řešení k optimalizacím specifickým pro platformy

- **Křížové odkazy a navigace**:
  - Aktualizovány všechny interní odkazy a odkazy na soubory podle nového číslování částí
  - Vylepšen popis syntézy pracovního postupu tak, aby zahrnoval mobilní, desktopová a cloudová prostředí
  - Přidány komplexní odkazy na zdroje pro ekosystém vývojářů Qualcomm

## 2025-10-08

### Přidáno – komplexní aktualizace Workshopu
- **Kompletně přepsán README.md Workshopu**:
  - Přidán komplexní úvod vysvětlující přínosy Edge AI (soukromí, výkon, náklady)
  - Vytvořeno 6 hlavních výukových cílů s podrobnými kompetencemi
  - Přidána tabulka studijních výstupů s výstupy a maticí kompetencí
  - Zařazena část s dovednostmi využitelnými v kariéře, relevantními pro obor
  - Přidána příručka rychlého spuštění s předpoklady a nastavením ve 3 krocích
  - Vytvořeny tabulky zdrojů pro ukázky Pythonu (8 souborů s dobou běhu)
  - Přidána tabulka notebooků Jupyter (8 notebooků s hodnocením obtížnosti)
  - Vytvořena tabulka dokumentace (7 klíčových dokumentů s pokyny „Kdy použít“)
  - Přidána doporučení studijních cest pro různé úrovně znalostí

- **Infrastruktura pro ověřování a testování Workshopu**:
  - Vytvořen soubor `scripts/validate_samples.py` – komplexní nástroj pro ověřování syntaxe, importů a osvědčených postupů
  - Vytvořen soubor `scripts/test_samples.py` – spouštěč testů všech ukázek Pythonu
  - Přidána dokumentace ověřování do souboru `scripts/README.md`

- **Komplexní dokumentace**:
  - Vytvořen soubor `SAMPLES_UPDATE_SUMMARY.md` – podrobný průvodce o více než 400 řádcích pokrývající všechna vylepšení
  - Vytvořen soubor `UPDATE_COMPLETE.md` – shrnutí dokončení aktualizace pro vedení
  - Vytvořen soubor `QUICK_REFERENCE.md` – stručná referenční příručka pro Workshop

### Změněno – modernizace ukázek Pythonu ve Workshopu
- **Všech 8 ukázek Pythonu aktualizováno podle osvědčených postupů**:
  - Vylepšeno zpracování chyb pomocí bloků try-except kolem všech I/a operací O
  - Přidány typové anotace a komplexní docstringy
  - Zavedeno konzistentní schéma [INFO]/[ERROR]/[RESULT] protokolování
  - Volitelné importy chráněny pokyny k instalaci
  - Vylepšena zpětná vazba pro uživatele ve všech ukázkách

- **session01/chat_bootstrap.py**:
  - Vylepšena inicializace klienta o komplexní chybová hlášení
  - Vylepšeno zpracování chyb při streamování pomocí ověřování částí
  - Přidáno lepší zpracování výjimek při nedostupnosti služby

- **session02/rag_pipeline.py**:
  - Přidány ochranné podmínky pro import sentence-transformers s pokyny k instalaci
  - Vylepšeno zpracování chyb při operacích vkládání a generování
  - Vylepšeno formátování výstupu pomocí strukturovaných výsledků

- **session02/rag_eval_ragas.py**:
  - Ochráněny volitelné importy (ragas, datasets) pomocí chybových hlášení srozumitelných pro uživatele
  - Přidáno zpracování chyb pro hodnoticí metriky
  - Vylepšeno formátování výstupu pro výsledky hodnocení

- **session03/benchmark_oss_models.py**:
  - Zavedeno elegantní snížení funkčnosti (pokračuje i při selhání modelů)
  - Přidáno podrobné hlášení průběhu a zpracování chyb pro jednotlivé modely
  - Vylepšen výpočet statistik o komplexní zotavení po chybách

- **session04/model_compare.py**:
  - Přidány typové anotace (návratové typy Tuple)
  - Vylepšeno formátování výstupu pomocí strukturovaných výsledků JSON
  - Zavedeno zpracování chyb pro jednotlivé modely včetně zotavení

- **session05/agents_orchestrator.py**:
  - Vylepšena metoda Agent.act() o komplexní docstringy
  - Přidáno zpracování chyb pipeline s protokolováním jednotlivých fází
  - Vylepšena správa paměti a sledování stavu

- **session06/models_router.py**:
  - Vylepšena dokumentace funkcí pro všechny komponenty směrování
  - Přidáno podrobné protokolování do funkce() route
  - Vylepšen výstup testů pomocí strukturovaných výsledků

- **session06/models_pipeline.py**:
  - Přidáno zpracování chyb do funkce chat() pomocná funkce
  - Vylepšena pipeline() protokolováním jednotlivých fází a hlášením průběhu
  - Vylepšena hlavní funkce() o komplexní zotavení po chybách

### Dokumentace – vylepšení dokumentace Workshopu
- Aktualizován hlavní README.md o část věnovanou Workshopu, která zdůrazňuje praktickou studijní cestu
- Rozšířen soubor STUDY_GUIDE.md o komplexní část Workshopu zahrnující:
  - Studijní cíle a oblasti zaměření
  - Otázky k sebehodnocení
  - Praktická cvičení s odhadem času
  - Časové rozvržení intenzivního i částečného studia
  - Přidán Workshop do šablony sledování pokroku
- Aktualizován průvodce časovým rozvržením z 20 na 30 hodin (včetně Workshopu)
- Přidány popisy ukázek Workshopu a studijní výstupy do README

### Opraveno
- Vyřešeny nesrovnalosti ve vzorech zpracování chyb napříč ukázkami Workshopu
- Opraveny chyby při importu volitelných závislostí pomocí správných ochranných podmínek
- Opraveny chybějící typové anotace v důležitých funkcích
- Vyřešena nedostatečná zpětná vazba pro uživatele v případě chyb
- Opraveny problémy s ověřováním pomocí komplexní testovací infrastruktury

---

## 2025-09-23

### Změněno – zásadní modernizace modulu 08
- **Komplexní sladění se vzory repozitáře Microsoft Foundry-Local**
  - Aktualizovány všechny ukázky kódu tak, aby používaly moderní `FoundryLocalManager` a integraci OpenAI SDK
  - Nahrazeny zastaralé ruční `requests` volání správným použitím SDK
  - Implementační vzory sladěny s oficiální dokumentací a ukázkami Microsoftu

- **Modernizace souboru 05.AIPoweredAgents.md**:
  - Aktualizována orchestrace více agentů podle moderních vzorů SDK
  - Vylepšena implementace koordinátoru o pokročilé funkce (zpětnovazební smyčky, sledování výkonu)
  - Přidáno komplexní zpracování chyb a kontrola stavu služby
  - Začleněny správné odkazy na místní ukázky (`samples/05/multi_agent_orchestration.ipynb`)
  - Aktualizovány ukázky volání funkcí, aby používaly moderní `tools` parametr namísto zastaralého `functions`
  - Přidány vzory připravené pro produkční prostředí se sledováním a statistikami

- **Soubor 06.ModelsAsTools.md kompletně přepsán**:
  - Základní registr nástrojů nahrazen inteligentní implementací směrovače modelů
  - Přidán výběr modelu podle klíčových slov pro různé typy úloh (obecné, uvažování, kód, kreativní)
  - Integrovaná konfigurace založená na prostředí s flexibilním přiřazováním modelů
  - Rozšířeno o komplexní sledování stavu služby a zpracování chyb
  - Přidány vzory nasazení do produkce se sledováním požadavků a výkonu
  - Sladěno s místní implementací v `samples/06/router.py` a `samples/06/model_router.ipynb`

- **Vylepšení struktury dokumentace**:
  - Přidány úvodní přehledy zdůrazňující modernizaci a sladění SDK
  - Vylepšeno pomocí emoji a lepšího formátování pro vyšší čitelnost
  - V celé dokumentaci přidány správné odkazy na místní ukázkové soubory
  - Zahrnuty pokyny k implementaci připravené pro produkční prostředí a osvědčené postupy

### Přidáno
- Komplexní úvodní přehledy v souborech modulu 08 zdůrazňující integraci moderního SDK
- Přehledy architektury představující pokročilé funkce (systémy s více agenty, inteligentní směrování)
- Přímé odkazy na místní ukázkové implementace pro praktické vyzkoušení
- Pokyny k nasazení do produkčního prostředí se vzory monitorování a zpracování chyb
- Interaktivní ukázky notebooků Jupyter s pokročilými funkcemi a benchmarky

### Opraveno
- Nesrovnalosti mezi dokumentací a skutečnými ukázkovými implementacemi
- Zastaralé vzory používání SDK v celém modulu 08
- Chybějící odkazy na rozsáhlou knihovnu místních ukázek
- Nekonzistentní přístupy k implementaci v různých částech

---

## 2025-09-18

### Přidáno
- Modul 08: Microsoft Foundry Local – kompletní sada nástrojů pro vývojáře
  - Šest lekcí: nastavení, integrace Azure AI Foundry, modely s otevřeným zdrojovým kódem, špičkové ukázky, agenti a modely jako nástroje
  - Spustitelné ukázky v `Module08/samples/01`–`06` s pokyny pro Windows cmd
    - `01` Rychlý chat přes REST (`chat_quickstart.py`)
    - `02` Rychlý start SDK s OpenAI/podpora Foundry Local a Azure OpenAI (`sdk_quickstart.py`)
    - `03` Výpis a benchmark přes CLI (`list_and_bench.cmd`)
    - `04` Ukázka Chainlit (`app.py`)
    - `05` Orchestrace více agentů (`python -m samples.05.agents.coordinator`)
    - `06` Směrovač modelů jako nástrojů (`router.py`)
- Podpora Azure OpenAI v ukázce SDK lekce 2 s konfigurací pomocí proměnných prostředí
- `.vscode/settings.json` k odkazování na `Module08/.venv` a vylepšení rozpoznávání analýzy Pythonu
- `.env` s `PYTHONPATH` nápovědou pro VS Code/s ohledem na Pylance

### Změněno
- Výchozí model aktualizován na `phi-4-mini` v dokumentaci a ukázkách modulu 08; odstraněny zbývající `phi-3.5` zmínky v modulu 08
- Směrovač (`Module08/samples/06/router.py`) vylepšení:
  - Zjišťování endpointu prostřednictvím `foundry service status` s parsováním regulárními výrazy
  - `/v1/models` kontrola stavu při spuštění
  - Registr modelů konfigurovatelný prostřednictvím prostředí (`GENERAL_MODEL`, `REASONING_MODEL`, `CODE_MODEL`, `TOOL_REGISTRY` JSON)
- Aktualizovány požadavky: `Module08/requirements.txt` nyní zahrnuje `openai` (vedle `requests`, `chainlit`)
- Upřesněny pokyny k ukázce Chainlit a doplněno řešení potíží; rozlišení importů prostřednictvím nastavení pracovního prostoru

### Opraveno
- Vyřešeny problémy s importy:
  - Směrovač již nezávisí na neexistujícím `utils` modulu; funkce jsou vloženy přímo
  - Koordinátor používá relativní import (`from .specialists import ...`) a spouští se pomocí cesty modulu
  - VS Code/Konfigurace Pylance pro rozlišení `chainlit` a importů balíčků
- Opravena drobná chyba v `STUDY_GUIDE.md` a doplněno pokrytí modulu 08

### Odebráno
- Odstraněno nepoužívané `Module08/infra/obs.py` a odstraněn prázdný `infra/` adresář; vzory observability ponechány v dokumentaci jako volitelné

### Přesunuto
- Ukázky modulu 08 sjednoceny pod `Module08/samples` do složek označených číslem lekce
  - Aplikace Chainlit přesunuta do `samples/04`
  - Agenti přesunuti do `samples/05` a přidány `__init__.py` soubory pro rozlišení balíčku

### Dokumentace
- Dokumentace lekcí modulu 08 a všechny soubory README ukázek rozšířeny o odkazy na Microsoft Learn a důvěryhodné dodavatele
- `Module08/README.md` aktualizováno o přehled ukázek, konfiguraci směrovače a tipy k ověření
- `Module07/README.md` Část Foundry Local pro Windows ověřena podle dokumentace Learn
- `STUDY_GUIDE.md` aktualizováno:
  - Přidán modul 08 do přehledu, rozvrhů a sledování postupu
  - Přidána komplexní sekce Odkazy (Foundry Local, Azure AI, Olive, ONNX Runtime, OpenVINO, MLX, Llama.cpp, vLLM, Ollama, AI Toolkit, Windows ML)

---

## Historické (shrnutí)
- Byla stanovena architektura kurzu a moduly (Moduly 01–07)
- Průběžná modernizace obsahu, sjednocení formátování a doplnění případových studií
- Rozšířeno pokrytí frameworků pro optimalizaci (Llama.cpp, Olive, OpenVINO, Apple MLX)

## Nevydáno / Nevyřízené položky (návrhy)
- Volitelné testy kouřové zkoušky pro jednotlivé ukázky k ověření dostupnosti Foundry Local
- Zkontrolovat překlady a sladit odkazy na modely (např. `phi-4-mini`) tam, kde je to vhodné
- Přidat minimální konfiguraci pyright, pokud týmy upřednostňují striktní nastavení pro celý pracovní prostor

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->