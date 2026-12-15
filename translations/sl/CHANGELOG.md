# Dnevnik sprememb

Vse pomembne spremembe v EdgeAI for Beginners so dokumentirane tukaj. Ta projekt uporablja zapise po datumih in slog Keep a Changelog (Dodano, Spremenjeno, Popravljeno, Odstranjeno, Dokumentacija, Premaknjeno).

## 2026-12-13

### Spremenjeno
- Primeri za Microsoftov oblak Azure so bili z datiranega `2024-08-01-preview` končne točke preseljeni na splošno dostopni API Microsoft Foundry Models v1 na `/openai/v1/`.
- Najnižja zahtevana različica paketa Python OpenAI SDK je bila v zahtevah za tečaj in primerih namestitve posodobljena na 3.68.0.
- Dokumentirano je, da je Foundry Local splošno dostopen izdelek, medtem ko je njegov trenutni paket Python SDK v PyPI še vedno v različici Alpha, njegov CLI pa v različici Preview; tečaj ohranja najnovejšo različico paketa Python, ker ni potrjena izdaja Python SDK, ki bi bila splošno dostopna.
- Različice odvisnosti za Workshop so posodobljene na najnovejše izdaje, ki podpirajo najmanjšo zahtevano različico Python 3.11 za tečaj: datasets 5.2.0, NumPy 2.4.6, pandas 3.1.2, scikit-learn 1.9.1 in Rich 15.0.0. NumPy 2.5 in scikit-learn 1.10 zahtevata Python 3.12.
- Različica za Module08 `requests` je bila posodobljena na 2.34.2.
- Vzorec RAGAS in zvezek za Workshop Session 2 sta bila iz zastarelih `ragas.metrics` primerkov in `evaluate()` klica `ragas.metrics.collections` preseljena na `llm_factory`.
- Primeri 10 v Module08 za LangChain in Semantic Kernel so bili posodobljeni na LangChain 1.x `create_agent` ter na argumente `async_client` in ključne besede `kernel.invoke` za Semantic Kernel, ustrezne najnižje zahtevane različice pa so bile zvišane.

### Odstranjeno
- Zastareli `asyncio` backport PyPI je bil odstranjen iz vzorcev 09 in 10 v Module08; `asyncio` je priložen Pythonu.
- Neuporabljena odvisnost `langchain-community` je bila odstranjena iz vzorca 10 v Module08.

## 2026-12-12

### Spremenjeno
- Primeri CLI za Foundry Local so bili posodobljeni tako, da uporabljajo trenutne ukaze `foundry run`, `foundry server`, ter ukaze za/predpomnilnik modelov.
- Pojasnjeno je, da Foundry Local dodeli dinamična vrata in da morajo vzorci uporabljati končno točko, ki jo prikaže `foundry server status`.
- Odstranjene so nepodprte trditve o skupnem trajanju tečaja in zmogljivosti Phi Silica.
- Navodila za Gemma in Qwen so bila posodobljena, da razlikujejo med razpoložljivimi utežmi modelov in licenčnimi pogoji ter se sklicujejo na aktualne kartice modelov.

### Popravljeno
- Popravljeno ujemanje uvozov v validacijskem skriptu Workshop in napaka v sintaksi Python.
- Izvajalnik hitrih testov za Workshop je bil posodobljen tako, da vzorce zaganja kot module in uporablja trenutne ukaze stanja Foundry Local.
- Linter CLI za Markdown je bil popravljen, tako da dovoljuje podprte ukaze `foundry model info`, `download`, in `unload` ; angleški primeri zanje so bili obnovljeni, dodani pa so bili tudi regresijski testi.
- Odvisnost Chainlit v vzorcu klepeta Module08 je bila posodobljena na aktualno popravljeno izdajo.

## 2025-10-30

### Dodano – obsežna izboljšava AI-agentov v Module06
- **Integracija Microsoft Agent Framework** (`Module06/01.IntroduceAgent.md`):
  - Celovit razdelek o Microsoft Agent Framework za razvoj agentov, pripravljenih za produkcijsko rabo
  - Podrobni vzorci integracije s Foundry Local za robno uvajanje
  - Primeri orkestracije več agentov s specializiranimi modeli SLM
  - Vzorci uvajanja v podjetjih z upravljanjem virov in nadzorom
  - Varnostne funkcije in funkcije skladnosti za robne agentske sisteme
  - Primeri izvedb iz resničnega sveta (maloprodaja, zdravstvo, podpora strankam)

- **Strategije uvajanja produkcijskih agentov SLM**:
  - **Foundry Local**: Celovita dokumentacija izvajalnega okolja za robno umetno inteligenco na ravni podjetij, z namestitvijo, konfiguracijo in produkcijskimi vzorci
  - **Ollama**: Izboljšano uvajanje s poudarkom na skupnosti, z obsežnim nadzorom in upravljanjem modelov
  - **VLLM**: Visokozmogljiv mehanizem za sklepanje z naprednimi tehnikami optimizacije in funkcijami za podjetja
  - Kontrolni seznami za produkcijsko uvajanje in primerjalne tabele za vse tri platforme

- **Izboljšava ogrodij SLM, optimiziranih za robne naprave**:
  - **ONNX Runtime**: Nov obsežen razdelek za uvajanje agentov SLM na različnih platformah
  - Univerzalni vzorci uvajanja za Windows, Linux, macOS, iOS in Android
  - Možnosti strojnega pospeševanja (CPU, GPU, NPU) s samodejnim zaznavanjem
  - Funkcije, pripravljene za produkcijsko rabo, in optimizacije, namenjene agentom
  - Celoviti primeri izvedbe z integracijo Microsoft Agent Framework

- **Viri in dodatno branje**:
  - Obsežna knjižnica virov z več kot 100 verodostojnimi viri
  - Ključni raziskovalni članki o agentih umetne inteligence in majhnih jezikovnih modelih
  - Uradna dokumentacija za vsa glavna ogrodja in orodja
  - Poročila iz panoge, analiza trga in tehnična merila uspešnosti
  - Izobraževalni viri, konference in forumi skupnosti
  - Standardi, specifikacije in ogrodja za skladnost

### Spremenjeno – posodobitev vsebine Module06
- **Izboljšani učni cilji**: Dodana sta obvladovanje Microsoft Agent Framework in zmožnost robnega uvajanja
- **Osredotočenost na produkcijsko rabo**: Usmeritev se je od konceptov premaknila k navodilom za izvedbo s produkcijskimi primeri
- **Primeri kode**: Vsi primeri so bili posodobljeni za uporabo sodobnih vzorcev SDK in najboljših praks
- **Arhitekturni vzorci**: Dodane so bile hierarhične arhitekture agentov in usklajevanje med robom in oblakom
- **Optimizacija zmogljivosti**: Dopolnjeno s priporočili za upravljanje virov in samodejno prilagajanje obsega

### Dokumentacija – izboljšava strukture Module06
- **Celovita pokritost Agent Framework**: Od osnovnih konceptov do uvajanja v podjetjih
- **Strategije produkcijskega uvajanja**: Celovita navodila za Foundry Local, Ollama in VLLM
- **Optimizacija za različne platforme**: Dodan je ONNX Runtime za univerzalno uvajanje
- **Knjižnica virov**: Obsežni viri za nadaljnje učenje in izvedbo

### Dodano – dokumentacija Model Context Protocol za Module06 (MCP) Posodobitev dokumentacije
- **Posodobitev uvoda v MCP** (`Module06/03.IntroduceMCP.md`):
  - Posodobljeno z najnovejšimi specifikacijami MCP na modelcontextprotocol.io (različica z dne 2025-06-18)
  - Dodana je uradna analogija USB-C za standardizirane povezave z aplikacijami umetne inteligence
  - Arhitekturni razdelek je posodobljen z uradno dvoslojno zasnovo (Podatkovni sloj + transportni sloj)
  - Dokumentacija osnovnih gradnikov je dopolnjena s strežniškimi gradniki (Orodja, viri, pozivi) in odjemalskimi gradniki (Vzorčenje, pridobivanje informacij, beleženje)

- **Celoviti viri in literatura o MCP**:
  - Dodana je povezava do **MCP za začetnike** povezava (https://aka.ms/mcp-for-beginners) 
  - Uradna dokumentacija in specifikacije MCP (modelcontextprotocol.io)
  - Viri za razvoj, vključno z MCP Inspector in referenčnimi izvedbami
  - Tehnični standardi (JSON-RPC 2.0, JSON Schema, OpenAPI, Server-Sent Events)


### Dodano – integracija Qualcomm QNN za Module04
- **Nov razdelek 7: zbirka orodij za optimizacijo Qualcomm QNN** (`Module04/05.QualcommQNN.md`):
  - Obsežen vodnik z več kot 400 vrsticami o enotnem ogrodju za sklepanje z umetno inteligenco podjetja Qualcomm
  - Podrobna obravnava heterogenega računalništva (Hexagon NPU, Adreno GPU, Kryo CPU)
  - Optimizacija za strojno opremo na platformah Snapdragon z inteligentno porazdelitvijo delovne obremenitve
  - Napredne tehnike kvantizacije (INT8, INT16, mešana natančnost) za uvajanje v mobilnih napravah
  - Optimizacija sklepanja z nizko porabo energije za naprave z baterijskim napajanjem in aplikacije v realnem času
  - Celovit vodnik za namestitev, vključno z nastavitvijo QNN SDK in konfiguracijo okolja
  - Praktični primeri: pretvorba PyTorch v QNN, optimizacija več zalednih sistemov, ustvarjanje binarnih datotek konteksta
  - Napredni vzorci uporabe: konfiguracija zaledja po meri, dinamična kvantizacija, profiliranje zmogljivosti
  - Obsežen razdelek za odpravljanje težav in viri skupnosti

- **Izboljšana struktura Module04**:
  - README.md je posodobljen tako, da vključuje 7 postopnih razdelkov (prej 6)
  - Qualcomm QNN je dodan v tabelo meril zmogljivosti (5–15-kratno izboljšanje hitrosti, 50–80-odstotno zmanjšanje porabe pomnilnika)
  - Celoviti učni izidi za uvajanje mobilne umetne inteligence in optimizacijo porabe energije

### Spremenjeno – posodobitve dokumentacije Module04
- **Izboljšava dokumentacije Microsoft Olive** (`Module04/03.MicrosoftOlive.md`):
  - Dodan je obsežen razdelek »Repozitorij receptov Olive« z več kot 100 vnaprej pripravljenimi recepti za optimizacijo
  - Podrobna obravnava podprtih družin modelov (Phi, Llama, Qwen, Gemma, Mistral, DeepSeek)
  - Praktični primeri prilagajanja receptov in prispevkov skupnosti
  - Dopolnjeno z merili zmogljivosti in navodili za integracijo

- **Preurejanje razdelkov v Module04**:
  - Apple MLX je premaknjen v razdelek 5 (prej razdelek 6)
  - Sinteza poteka dela je premaknjena v razdelek 6 (prej razdelek 7)  
  - Qualcomm QNN je umeščen v razdelek 7 (specializirana mobilna/osredotočenost na robne naprave)
  - Vsa sklicevanja na datoteke in navigacijske povezave so ustrezno posodobljeni

### Popravljeno – preverjanje vzorcev Workshop
- **chat_bootstrappreverjanje in popravilo datotek .py**:
  - Popravljen je bil poškodovan stavek za uvoz (`util.util.workshop_utils` → `util.workshop_utils`)
  - Ustvarjen je bil manjkajoči modul `__init__.py` v paketu util za pravilno razreševanje modulov Python
  - Nameščene so bile zahtevane odvisnosti (openai, foundry-local-sdk) v okolju conda
  - Uspešno je bilo preverjeno izvajanje vzorca s privzetimi pozivi in pozivi po meri
  - Potrjena je bila integracija s storitvijo Foundry Local in nalaganje modela (phi-4-mini z optimizacijo CUDA)

### Dokumentacija – posodobitve obsežnega vodnika
- **Popolna prenova datoteke README.md za Module04**:
  - Qualcomm QNN je dodan kot glavno ogrodje za optimizacijo ob OpenVINO, Olive in MLX
  - Učni izidi poglavja so posodobljeni tako, da vključujejo uvajanje mobilne umetne inteligence in optimizacijo porabe energije
  - Primerjalna tabela zmogljivosti je dopolnjena z meritvami QNN in primeri uporabe za mobilne/robne naprave
  - Ohranjeno je logično zaporedje od rešitev za podjetja do optimizacij za posamezne platforme

- **Navzkrižne reference in navigacija**:
  - Vse notranje povezave in sklici na datoteke so posodobljeni glede na novo oštevilčenje razdelkov
  - Opis sinteze poteka dela je dopolnjen tako, da vključuje mobilna, namizna in oblačna okolja
  - Dodane so obsežne povezave do virov za ekosistem razvijalcev Qualcomm

## 2025-10-08

### Dodano – celovita posodobitev Workshop
- **Popolna preobrazba datoteke README.md za Workshop**:
  - Dodana je obsežna uvodna razlaga vrednosti robne umetne inteligence (zasebnost, zmogljivost, stroški)
  - Ustvarjenih je 6 ključnih učnih ciljev s podrobnimi kompetencami
  - Dodana je tabela učnih izidov z izdelki in matriko kompetenc
  - Vključen je razdelek o spretnostih za uspešen začetek kariere in njihovi uporabnosti v panogi
  - Dodan je vodnik za hiter začetek s predpogoji in tristopenjsko nastavitvijo
  - Ustvarjene so tabele virov za vzorce Python (8 datotek s časi izvajanja)
  - Dodana je tabela zvezkov Jupyter (8 zvezkov z ocenami zahtevnosti)
  - Ustvarjena je tabela dokumentacije (7 ključnih dokumentov z navodili »Kdaj uporabiti«)
  - Dodana so priporočila za učno pot za različne ravni znanja

- **Infrastruktura za preverjanje in testiranje Workshop**:
  - Ustvarjeno `scripts/validate_samples.py` – celovito orodje za preverjanje sintakse, uvozov in najboljših praks
  - Ustvarjeno `scripts/test_samples.py` – izvajalnik hitrih testov za vse vzorce Python
  - Dokumentacija za preverjanje je dodana v `scripts/README.md`

- **Celovita dokumentacija**:
  - Ustvarjeno `SAMPLES_UPDATE_SUMMARY.md` – podroben vodnik z več kot 400 vrsticami, ki zajema vse izboljšave
  - Ustvarjeno `UPDATE_COMPLETE.md` – povzetek za vodstvo o zaključku posodobitve
  - Ustvarjeno `QUICK_REFERENCE.md` – referenčna kartica za Workshop

### Spremenjeno – posodobitev vzorcev Python za Workshop
- **Vseh 8 vzorcev Python je posodobljenih v skladu z najboljšimi praksami**:
  - Izboljšano je obravnavanje napak z bloki try-except okoli vseh operacij I/O
  - Dodani so namigi za tipe in izčrpni docstringi
  - Uveden je dosleden vzorec [INFO]/[ERROR]/[RESULT] beleženja
  - Neobvezni uvozi so zaščiteni z navodili za namestitev
  - Povratne informacije za uporabnike so izboljšane v vseh vzorcih

- **session01/chat_bootstrap.py**:
  - Inicializacija odjemalca je izboljšana z izčrpnimi sporočili o napakah
  - Obravnavanje napak pri pretočnem prenosu je izboljšano s preverjanjem kosov podatkov
  - Dodano je izboljšano obravnavanje izjem ob nedostopnosti storitve

- **session02/rag_pipeline.py**:
  - Dodane so varovalke pri uvozu sentence-transformers z navodili za namestitev
  - Izboljšano je obravnavanje napak pri operacijah vdelave in generiranja
  - Oblikovanje izhoda je izboljšano z strukturiranimi rezultati

- **session02/rag_eval_ragas.py**:
  - Neobvezni uvozi so zaščiteni (ragas, datasets) z uporabniku prijaznimi sporočili o napakah
  - Dodano je obravnavanje napak pri metrikah vrednotenja
  - Oblikovanje izhoda za rezultate vrednotenja je izboljšano

- **session03/benchmark_oss_models.py**:
  - Uvedeno je elegantno zmanjšanje funkcionalnosti (izvajanje se nadaljuje tudi ob napakah modela)
  - Dodano je podrobno poročanje o napredku in obravnavanje napak za vsak model posebej
  - Izračun statistike je izboljšan z izčrpno obnovitvijo po napakah

- **session04/model_compare.py**:
  - Dodani so namigi za tipe (povratni tipi Tuple)
  - Oblikovanje izhoda je izboljšano z strukturiranimi rezultati JSON
  - Uvedeno je obravnavanje napak za vsak model posebej z obnovitvijo

- **session05/agents_orchestrator.py**:
  - Izboljšana je metoda Agent.act() z izčrpnimi docstringi
  - Dodano je obravnavanje napak v cevovodu z beleženjem po posameznih stopnjah
  - Izboljšano je upravljanje pomnilnika in sledenje stanju

- **session06/models_router.py**:
  - Izboljšana je dokumentacija funkcij za vse komponente usmerjanja
  - Dodano je podrobno beleženje v funkcijo route() funkcija
  - Izhod testov je izboljšan s strukturiranimi rezultati

- **session06/models_pipeline.py**:
  - Dodano je obravnavanje napak v pomožno funkcijo chat() pomožna funkcija
  - Cevovod je izboljšan() z beleženjem po stopnjah in poročanjem o napredku
  - Glavna funkcija je izboljšana() z izčrpno obnovitvijo po napakah

### Dokumentacija – izboljšava dokumentacije Workshop
- Glavna datoteka README.md je posodobljena z razdelkom Workshop, ki izpostavlja praktično učno pot
- Dopolnjen STUDY_GUIDE.md z obsežnim razdelkom Workshop, ki vključuje:
  - Učne cilje in področja za osredotočen študij
  - Vprašanja za samoocenjevanje
  - Praktične vaje z oceno trajanja
  - Razporeditev časa za intenzivni študij in študij ob delu
  - Workshop je dodan v predlogo za spremljanje napredka
- Vodnik za razporeditev časa je posodobljen z 20 na 30 ur (vključno z Workshop)
- V README so dodani opisi vzorcev Workshop in učni izidi

### Popravljeno
- Odpravljeni so nedosledni vzorci obravnavanja napak v vzorcih Workshop
- Napake pri uvozu neobveznih odvisnosti so odpravljene z ustreznimi varovalkami
- Popravljeni so manjkajoči namigi za tipe v ključnih funkcijah
- Odpravljene so pomanjkljive povratne informacije za uporabnike v primerih napak
- Težave pri preverjanju so odpravljene z izčrpno infrastrukturo za testiranje

---

## 2025-09-23

### Spremenjeno – obsežna posodobitev Modula 08
- **Celovita uskladitev z vzorci repozitorija Microsoft Foundry-Local**
  - Posodobljeni vsi primeri kode za uporabo sodobnega `FoundryLocalManager` in integracijo OpenAI SDK
  - Zamenjani zastareli ročni `requests` klici z ustrezno uporabo SDK-ja
  - Vzorci implementacije usklajeni z uradno Microsoftovo dokumentacijo in primeri

- **Posodobitev datoteke 05.AIPoweredAgents.md**:
  - Orkestracija več agentov posodobljena za uporabo sodobnih vzorcev SDK-ja
  - Implementacija koordinatorja izboljšana z naprednimi funkcijami (povratne zanke, spremljanje učinkovitosti)
  - Dodani celovito obravnavanje napak in preverjanje zdravja storitev
  - Dodane ustrezne povezave do lokalnih primerov (`samples/05/multi_agent_orchestration.ipynb`)
  - Primeri klicanja funkcij posodobljeni za uporabo sodobnega `tools` parametra namesto zastarelega `functions`
  - Dodani vzorci, pripravljeni za produkcijo, s spremljanjem in beleženjem statistike

- **Popoln prepis datoteke 06.ModelsAsTools.md**:
  - Osnovni register orodij zamenjan z inteligentnim usmerjevalnikom modelov
  - Dodana izbira modelov na podlagi ključnih besed za različne vrste opravil (splošno, sklepanje, koda, ustvarjalno)
  - Dodana konfiguracija na podlagi okolja s prilagodljivo dodelitvijo modelov
  - Izboljšano s celovitim spremljanjem zdravja storitev in obravnavanjem napak
  - Dodani vzorci za produkcijsko uvajanje s spremljanjem zahtev in učinkovitosti
  - Usklajeno z lokalno implementacijo v `samples/06/router.py` in `samples/06/model_router.ipynb`

- **Izboljšave strukture dokumentacije**:
  - Dodani uvodni razdelki s poudarkom na posodobitvi in uskladitvi SDK-ja
  - Izboljšana berljivost z emodžiji in boljšim oblikovanjem
  - Po vsej dokumentaciji dodane ustrezne povezave do lokalnih vzorčnih datotek
  - Dodane smernice in najboljše prakse za implementacijo, pripravljeno za produkcijo

### Dodano
- Celoviti uvodni razdelki v datotekah Modula 08, ki poudarjajo integracijo sodobnega SDK-ja
- Poudarki arhitekture z naprednimi funkcijami (sistemi z več agenti, inteligentno usmerjanje)
- Neposredne povezave do lokalnih vzorčnih implementacij za praktično preizkušanje
- Smernice za produkcijsko uvajanje z vzorci spremljanja in obravnavanja napak
- Interaktivni primeri zvezkov Jupyter z naprednimi funkcijami in merili učinkovitosti

### Popravljeno
- Neskladja med dokumentacijo in dejanskimi vzorčnimi implementacijami
- Zastareli vzorci uporabe SDK-ja v celotnem Modulu 08
- Manjkajoče povezave do obsežne zbirke lokalnih primerov
- Nedosledni pristopi k implementaciji v različnih razdelkih

---

## 2025-09-18

### Dodano
- Modul 08: Microsoft Foundry Local – celovit nabor orodij za razvijalce
  - Šest srečanj: nastavitev, integracija Azure AI Foundry, odprtokodni modeli, najsodobnejši predstavitveni primeri, agenti in modeli kot orodja
  - Izvedljivi primeri v `Module08/samples/01`–`06` z navodili za Windows cmd
    - `01` hiter klepet prek REST (`chat_quickstart.py`)
    - `02` hiter začetek uporabe SDK-ja z OpenAI/podpora za Foundry Local in Azure OpenAI (`sdk_quickstart.py`)
    - `03` izpis seznama in primerjalno testiranje CLI (`list_and_bench.cmd`)
    - `04` predstavitveni primer Chainlit (`app.py`)
    - `05` orkestracija več agentov (`python -m samples.05.agents.coordinator`)
    - `06` usmerjevalnik Models-as-Tools (`router.py`)
- Podpora za Azure OpenAI v vzorcu SDK-ja za 2. srečanje s konfiguracijo spremenljivk okolja
- `.vscode/settings.json` za sklicevanje na `Module08/.venv` in izboljšanje razreševanja analiz v Pythonu
- `.env` z `PYTHONPATH` namigom za VS Code/upoštevanjem Pylance

### Spremenjeno
- Privzeti model posodobljen na `phi-4-mini` v dokumentaciji in primerih Modula 08; odstranjene preostale `phi-3.5` omembe v Modulu 08
- Izboljšave usmerjevalnika (`Module08/samples/06/router.py`) :
  - Iskanje končne točke prek `foundry service status` z razčlenjevanjem regularnih izrazov
  - `/v1/models` preverjanje zdravja ob zagonu
  - Register modelov s konfiguracijo prek okolja (`GENERAL_MODEL`, `REASONING_MODEL`, `CODE_MODEL`, `TOOL_REGISTRY` JSON)
- Posodobljene zahteve: `Module08/requirements.txt` zdaj vključuje `openai` (poleg `requests`, `chainlit`)
- Pojasnjene smernice za vzorec Chainlit in dodano odpravljanje težav; razreševanje uvozov prek nastavitev delovnega prostora

### Popravljeno
- Odpravljene težave z uvozi:
  - Usmerjevalnik ni več odvisen od neobstoječega `utils` modula; funkcije so vključene neposredno
  - Koordinator uporablja relativni uvoz (`from .specialists import ...`) in se prikliče prek poti modula
  - Konfiguracija VS Code/Pylance za razreševanje `chainlit` in uvozov paketov
- Popravljena manjša tipkarska napaka v `STUDY_GUIDE.md` in dodana pokritost za Modul 08

### Odstranjeno
- Izbrisano neuporabljeno `Module08/infra/obs.py` in odstranjena prazna mapa `infra/` vzorci opazljivosti so v dokumentaciji ohranjeni kot neobvezni

### Premaknjeno
- Predstavitveni primeri Modula 08 združeni v `Module08/samples` z mapami, oštevilčenimi po srečanjih
  - Aplikacija Chainlit premaknjena v `samples/04`
  - Agenti premaknjeni v `samples/05` in dodane datoteke `__init__.py` za razreševanje paketov

### Dokumentacija
- Dokumentacija srečanj Modula 08 in vsi README-ji primerov so dopolnjeni s povezavami do Microsoft Learn in zaupanja vrednih ponudnikov
- `Module08/README.md` posodobljen z pregledom primerov, konfiguracijo usmerjevalnika in nasveti za preverjanje
- `Module07/README.md` Razdelek Windows Foundry Local preverjen glede na dokumentacijo Learn
- `STUDY_GUIDE.md` posodobljeno:
  - Modul 08 dodan v pregled, urnike in sledilnik napredka
  - Dodano obsežno poglavje Viri (Foundry Local, Azure AI, Olive, ONNX Runtime, OpenVINO, MLX, Llama.cpp, vLLM, Ollama, AI Toolkit, Windows ML)

---

## Zgodovinski (povzetek)
- Vzpostavljena arhitektura tečaja in moduli (Moduli 01–07)
- Postopna posodobitev vsebine, standardizacija oblikovanja in dodane študije primerov
- Razširjena pokritost ogrodij za optimizacijo (Llama.cpp, Olive, OpenVINO, Apple MLX)

## Neobjavljeno / Zaostanek (predlogi)
- Neobvezni preizkusi vsakega primera za preverjanje razpoložljivosti Foundry Local
- Preglejte prevode in uskladite sklice na modele (npr. `phi-4-mini`) kjer je to primerno
- Dodajte minimalno konfiguracijo pyright, če imajo ekipe raje strogo preverjanje za celoten delovni prostor

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->