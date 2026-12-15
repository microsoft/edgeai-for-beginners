# Dnevnik promjena

Sve značajne promjene u projektu EdgeAI for Beginners dokumentirane su ovdje. Ovaj projekt koristi unose prema datumima i stil Keep a Changelog (Dodano, Promijenjeno, Ispravljeno, Uklonjeno, Dokumentacija, Premješteno).

## 2026-12-13

### Promijenjeno
- Primjeri Azure oblaka prebačeni su s datiranog `2024-08-01-preview` krajnjeg sučelja na općenito dostupni API Microsoft Foundry Models v1 na `/openai/v1/`.
- Minimalna verzija Python OpenAI SDK-a ažurirana je na 3.68.0 u zahtjevima kolegija i primjerima instalacije.
- Dokumentirano je da je Foundry Local općenito dostupan proizvod, dok je njegov trenutačni paket Python SDK-a i dalje u fazi Alpha na PyPI-ju, a njegovo sučelje naredbenog retka i dalje u fazi Preview; kolegij zadržava najnoviju verziju paketa Python jer nije potvrđeno izdanje Python SDK-a u općoj dostupnosti.
- Verzije ovisnosti za Workshop ažurirane su na najnovija izdanja koja podržavaju minimalnu verziju Python 3.11 za kolegij: datasets 5.2.0, NumPy 2.4.6, pandas 3.1.2, scikit-learn 1.9.1 i Rich 15.0.0. NumPy 2.5 i scikit-learn 1.10 zahtijevaju Python 3.12.
- Verzija Module08 `requests` ažurirana je na 2.34.2.
- Uzorak RAGAS-a za Session 2 u Workshopu i bilježnica prebačeni su sa zastarjelih `ragas.metrics` instanci i `evaluate()` poziva na `ragas.metrics.collections` s `llm_factory`.
- Primjeri LangChain i Semantic Kernel u uzorku 10 za Module08 ažurirani su na LangChain 1.x `create_agent` i argumente `async_client` ključne riječi za Semantic Kernel `kernel.invoke` , a odgovarajući minimalni zahtjevi povećani.

### Uklonjeno
- Zastarjeli `asyncio` PyPI backport uklonjen je iz uzoraka 09 i 10 za Module08; `asyncio` isporučuje se s Pythonom.
- Neiskorištena ovisnost `langchain-community` uklonjena je iz uzorka 10 za Module08.

## 2026-12-12

### Promijenjeno
- Primjeri CLI-ja za Foundry Local ažurirani su tako da upotrebljavaju aktualne naredbe `foundry run`, `foundry server`i modela/predmemorije.
- Pojašnjeno je da Foundry Local dodjeljuje dinamički priključak te da uzorci trebaju upotrebljavati krajnju točku prikazanu u `foundry server status`.
- Uklonjene su nepotkrijepljene tvrdnje o ukupnom trajanju kolegija i performansama Phi Silica.
- Smjernice za Gemma i Qwen ažurirane su kako bi razlikovale dostupne težine modela od licencnih uvjeta te upućivale na aktualne kartice modela.

### Ispravljeno
- Ispravljeno je podudaranje uvoza u skripti za provjeru valjanosti Workshopa i sintaktička pogreška u Pythonu.
- Pokretač brzih testova Workshopa ažuriran je tako da uzorke poziva kao module i upotrebljava aktualne naredbe za status Foundry Local.
- Linter CLI-ja za Markdown ispravljen je tako da dopušta podržane naredbe `foundry model info`, `download`i `unload` ; vraćeni su njihovi primjeri na engleskom i dodani su regresijski testovi.
- Ovisnost Chainlit za uzorak čavrljanja Module08 ažurirana je na aktualno zakrpano izdanje.

## 2025-10-30

### Dodano – sveobuhvatno poboljšanje AI agenata u Module06
- **Integracija s Microsoft Agent Framework** (`Module06/01.IntroduceAgent.md`):
  - Cjelovit odjeljak o Microsoft Agent Frameworku za razvoj agenata spremnih za produkciju
  - Detaljni obrasci integracije s Foundry Localom za rubnu implementaciju
  - Primjeri orkestracije više agenata sa specijaliziranim SLM modelima
  - Obrasci implementacije u poduzećima s upravljanjem resursima i nadzorom
  - Značajke sigurnosti i usklađenosti za rubne agentske sustave
  - Primjeri implementacije iz stvarnog svijeta (maloprodaja, zdravstvo, korisnička podrška)

- **Strategije produkcijske implementacije SLM agenata**:
  - **Foundry Local**: Cjelovita dokumentacija za rubno AI okruženje na razini poduzeća, s instalacijom, konfiguracijom i obrascima za produkciju
  - **Ollama**: Poboljšana implementacija usmjerena na zajednicu, uz sveobuhvatan nadzor i upravljanje modelima
  - **VLLM**: Modul za zaključivanje visokih performansi s naprednim tehnikama optimizacije i značajkama za poduzeća
  - Kontrolni popisi za produkcijsku implementaciju i usporedne tablice za sve tri platforme

- **Poboljšanje okvira SLM-a optimiziranih za rubne uređaje**:
  - **ONNX Runtime**: Novi sveobuhvatni odjeljak za implementaciju SLM agenata na više platformi
  - Univerzalni obrasci implementacije na sustavima Windows, Linux, macOS, iOS i Android
  - Mogućnosti hardverskog ubrzanja (CPU, GPU, NPU) uz automatsko otkrivanje
  - Značajke spremne za produkciju i optimizacije specifične za agente
  - Cjeloviti primjeri implementacije s integracijom Microsoft Agent Frameworka

- **Reference i dodatna literatura**:
  - Sveobuhvatna zbirka resursa s više od 100 mjerodavnih izvora
  - Ključni istraživački radovi o AI agentima i malim jezičnim modelima
  - Službena dokumentacija za sve glavne okvire i alate
  - Izvješća iz industrije, analiza tržišta i tehnička mjerila
  - Obrazovni resursi, konferencije i forumi zajednice
  - Norme, specifikacije i okviri usklađenosti

### Promijenjeno – modernizacija sadržaja Module06
- **Poboljšani ciljevi učenja**: Dodano ovladavanje Microsoft Agent Frameworkom i mogućnosti rubne implementacije
- **Usmjerenost na produkciju**: Smjernice pomaknute s konceptualnih na one spremne za implementaciju, uz primjere za produkciju
- **Primjeri koda**: Svi su primjeri ažurirani tako da upotrebljavaju suvremene obrasce SDK-a i najbolje prakse
- **Arhitekturni obrasci**: Dodane su hijerarhijske arhitekture agenata i koordinacija između ruba i oblaka
- **Optimizacija performansi**: Poboljšano preporukama za upravljanje resursima i automatsko skaliranje

### Dokumentacija – poboljšanje strukture Module06
- **Sveobuhvatna pokrivenost Agent Frameworka**: Od osnovnih koncepata do implementacije u poduzećima
- **Strategije produkcijske implementacije**: Cjeloviti vodiči za Foundry Local, Ollama i VLLM
- **Optimizacija za više platformi**: Dodan je ONNX Runtime za univerzalnu implementaciju
- **Zbirka resursa**: Opsežne reference za daljnje učenje i implementaciju

### Dodano – Model Context Protocol u Module06 (MCP) Ažuriranje dokumentacije
- **Modernizacija uvoda u MCP** (`Module06/03.IntroduceMCP.md`):
  - Ažurirano prema najnovijim specifikacijama MCP-a s modelcontextprotocol.io (verzija od 2025-06-18)
  - Dodana je službena analogija s USB-C-om za standardizirane veze AI aplikacija
  - Odjeljak o arhitekturi ažuriran je službenim dvoslojnim dizajnom (Sloj podataka + prijenosni sloj)
  - Dokumentacija temeljnih primitiva poboljšana je primitivima poslužitelja (Alati, resursi, upiti) i primitivima klijenta (Uzorkovanje, prikupljanje informacija, zapisivanje)

- **Sveobuhvatne reference i resursi za MCP**:
  - Dodano **MCP za početnike** poveznica (https://aka.ms/mcp-for-beginners) 
  - Službena dokumentacija i specifikacije MCP-a (modelcontextprotocol.io)
  - Resursi za razvoj, uključujući MCP Inspector i referentne implementacije
  - Tehničke norme (JSON-RPC 2.0, JSON Schema, OpenAPI, Server-Sent Events)


### Dodano – integracija Qualcomm QNN-a u Module04
- **Novi odjeljak 7: paket za optimizaciju Qualcomm QNN** (`Module04/05.QualcommQNN.md`):
  - Sveobuhvatan vodič od više od 400 redaka o Qualcommovu objedinjenom okviru za AI zaključivanje
  - Detaljna obrada heterogenog računalstva (Hexagon NPU, Adreno GPU, Kryo CPU)
  - Optimizacija prilagođena hardveru za platforme Snapdragon uz inteligentnu raspodjelu radnih opterećenja
  - Napredne tehnike kvantizacije (INT8, INT16, miješana preciznost) za mobilnu implementaciju
  - Optimizacija zaključivanja s niskom potrošnjom energije za uređaje na baterije i aplikacije u stvarnom vremenu
  - Cjelovit vodič za instalaciju, uključujući postavljanje QNN SDK-a i konfiguraciju okruženja
  - Praktični primjeri: pretvorba PyTorcha u QNN, optimizacija više pozadinskih sustava, generiranje kontekstnih binarnih datoteka
  - Napredni obrasci upotrebe: prilagođena konfiguracija pozadinskog sustava, dinamička kvantizacija, profiliranje performansi
  - Sveobuhvatan odjeljak za rješavanje problema i resursi zajednice

- **Poboljšana struktura Module04**:
  - README.md ažuriran je tako da uključuje 7 progresivnih odjeljaka (bilo ih je 6)
  - Qualcomm QNN dodan je u tablicu mjerila performansi (5–15 puta veća brzina, 50–80 % manje memorije)
  - Sveobuhvatni ishodi učenja za mobilnu implementaciju AI-ja i optimizaciju potrošnje energije

### Promijenjeno – ažuriranja dokumentacije Module04
- **Poboljšanje dokumentacije Microsoft Olive** (`Module04/03.MicrosoftOlive.md`):
  - Dodano je sveobuhvatno poglavlje „Repozitorij recepata Olive” koje obuhvaća više od 100 unaprijed izrađenih recepata za optimizaciju
  - Detaljan prikaz podržanih obitelji modela (Phi, Llama, Qwen, Gemma, Mistral, DeepSeek)
  - Praktični primjeri prilagodbe recepata i doprinosa zajednice
  - Poboljšano mjerilima performansi i smjernicama za integraciju

- **Promjena redoslijeda odjeljaka u Module04**:
  - Apple MLX premješten je u odjeljak 5 (bio je u odjeljku 6)
  - Sinteza tijeka rada premještena je u odjeljak 6 (bila je u odjeljku 7)  
  - Qualcomm QNN postavljen je kao odjeljak 7 (specijalizirana mobilna/usmjerenost na rubne uređaje)
  - Sve reference na datoteke i navigacijske poveznice ažurirane su u skladu s tim

### Ispravljeno – provjera valjanosti uzoraka za Workshop
- **chat_bootstrap.py provjera valjanosti i popravak**:
  - Ispravljena je oštećena naredba za uvoz (`util.util.workshop_utils` → `util.workshop_utils`)
  - Izrađena nedostajuća datoteka `__init__.py` u paketu util radi ispravnog razrješavanja Pythonovih modula
  - Instalirane su potrebne ovisnosti (openai, foundry-local-sdk) u conda okruženju
  - Uspješno je provjereno izvršavanje uzorka sa zadanim i prilagođenim upitima
  - Potvrđena je integracija s uslugom Foundry Local i učitavanjem modela (phi-4-mini s optimizacijom za CUDA)

### Dokumentacija – sveobuhvatna ažuriranja vodiča
- **Potpuno restrukturiran README.md za Module04**:
  - Qualcomm QNN dodan je kao glavni okvir za optimizaciju uz OpenVINO, Olive i MLX
  - Ishodi učenja poglavlja ažurirani su tako da obuhvaćaju mobilnu implementaciju AI-ja i optimizaciju potrošnje energije
  - Tablica za usporedbu performansi poboljšana je mjerilima QNN-a i mobilnim slučajevima/upotrebe na rubnim uređajima
  - Zadržan je logičan slijed od rješenja za poduzeća do optimizacija specifičnih za platforme

- **Unakrsne reference i navigacija**:
  - Sve interne poveznice i reference na datoteke ažurirane su prema novom numeriranju odjeljaka
  - Opis sinteze tijeka rada proširen je tako da uključuje mobilna, stolna i oblačna okruženja
  - Dodane su sveobuhvatne poveznice na resurse za Qualcommov razvojni ekosustav

## 2025-10-08

### Dodano – sveobuhvatno ažuriranje Workshopa
- **Potpuno prepisan README.md za Workshop**:
  - Dodano je sveobuhvatno uvodno objašnjenje vrijednosti rubnog AI-ja (privatnost, performanse, trošak)
  - Definirano je 6 temeljnih ciljeva učenja s detaljnim kompetencijama
  - Dodana je tablica ishoda učenja s rezultatima i matricom kompetencija
  - Uključen je odjeljak o vještinama relevantnima za karijeru u industriji
  - Dodan je vodič za brzi početak s preduvjetima i postavljanjem u 3 koraka
  - Izrađene su tablice resursa za Pythonove uzorke (8 datoteka s vremenima izvođenja)
  - Dodana je tablica Jupyterovih bilježnica (8 bilježnica s ocjenama težine)
  - Izrađena je tablica dokumentacije (7 ključnih dokumenata sa smjernicama „Kada upotrijebiti”)
  - Dodane su preporuke za put učenja za različite razine znanja

- **Infrastruktura za provjeru valjanosti i testiranje Workshopa**:
  - Izrađen `scripts/validate_samples.py` – sveobuhvatan alat za provjeru sintakse, uvoza i najboljih praksi
  - Izrađen `scripts/test_samples.py` – pokretač brzih testova za sve Pythonove uzorke
  - Dokumentacija za provjeru valjanosti dodana je u `scripts/README.md`

- **Sveobuhvatna dokumentacija**:
  - Izrađen `SAMPLES_UPDATE_SUMMARY.md` – detaljan vodič od više od 400 redaka koji obuhvaća sva poboljšanja
  - Izrađen `UPDATE_COMPLETE.md` – sažetak za rukovodstvo o dovršetku ažuriranja
  - Izrađen `QUICK_REFERENCE.md` – kartica s brzim referencama za Workshop

### Promijenjeno – modernizacija Pythonovih uzoraka za Workshop
- **Svih 8 Pythonovih uzoraka ažurirano je prema najboljim praksama**:
  - Poboljšana obrada pogrešaka s blokovima try-except oko svih I/O operacija
  - Dodane su naznake tipova i sveobuhvatni docstringovi
  - Uveden je dosljedan obrazac [INFO]/[ERROR]/[RESULT] zapisivanja
  - Neobvezni uvozi zaštićeni su uputama za instalaciju
  - Poboljšane su povratne informacije za korisnike u svim uzorcima

- **session01/chat_bootstrap.py**:
  - Inicijalizacija klijenta poboljšana je sveobuhvatnim porukama o pogreškama
  - Poboljšana je obrada pogrešaka pri strujanju, uz provjeru dijelova
  - Dodana je bolja obrada iznimki za slučajeve nedostupnosti usluge

- **session02/rag_pipeline.py**:
  - Dodane su zaštite pri uvozu za sentence-transformers, uz upute za instalaciju
  - Poboljšana je obrada pogrešaka za operacije ugradnje i generiranja
  - Poboljšano je oblikovanje izlaza strukturiranim rezultatima

- **session02/rag_eval_ragas.py**:
  - Zaštićeni su neobvezni uvozi (ragas, datasets) uz poruke o pogreškama prilagođene korisnicima
  - Dodana je obrada pogrešaka za metrike evaluacije
  - Poboljšano je oblikovanje izlaza za rezultate evaluacije

- **session03/benchmark_oss_models.py**:
  - Uvedeno je postupno smanjivanje funkcionalnosti (nastavlja se i kad modeli zakažu)
  - Dodano je detaljno izvješćivanje o napretku i obrada pogrešaka za svaki model
  - Izračun statistike poboljšan je sveobuhvatnim oporavkom od pogrešaka

- **session04/model_compare.py**:
  - Dodane su naznake tipova (Vrste povratnih vrijednosti Tuple)
  - Poboljšano je oblikovanje izlaza strukturiranim JSON rezultatima
  - Uvedena je obrada pogrešaka za svaki model uz oporavak

- **session05/agents_orchestrator.py**:
  - Poboljšan Agent.act() sveobuhvatnim docstringovima
  - Dodana je obrada pogrešaka cjevovoda sa zapisivanjem po fazama
  - Poboljšano je upravljanje memorijom i praćenje stanja

- **session06/models_router.py**:
  - Poboljšana je dokumentacija funkcija za sve komponente usmjeravanja
  - Dodano je detaljno zapisivanje u funkciju() route
  - Poboljšan je rezultat testiranja strukturiranim rezultatima

- **session06/models_pipeline.py**:
  - Dodana je obrada pogrešaka funkciji chat() pomoćna funkcija
  - Cjevovod je poboljšan() zapisivanjem po fazama i izvješćivanjem o napretku
  - Poboljšana glavna funkcija() sveobuhvatnim oporavkom od pogrešaka

### Dokumentacija – poboljšanje dokumentacije Workshopa
- Glavni README.md ažuriran je odjeljkom Workshop koji ističe praktičan put učenja
- Poboljšan STUDY_GUIDE.md sveobuhvatnim odjeljkom Workshop koji uključuje:
  - Ciljevi učenja i područja za usredotočeno učenje
  - Pitanja za samoprocjenu
  - Praktične vježbe s procjenama vremena
  - Raspodjela vremena za intenzivno učenje i učenje uz druge obveze
  - Workshop je dodan u predložak za praćenje napretka
- Vodič za raspodjelu vremena ažuriran je s 20 na 30 sati (uključujući Workshop)
- Opisi uzoraka za Workshop i ishodi učenja dodani su u README

### Ispravljeno
- Ujednačeni su obrasci obrade pogrešaka u uzorcima Workshopa
- Ispravljene su pogreške pri uvozu neobveznih ovisnosti odgovarajućim zaštitama
- Ispravljene su nedostajuće naznake tipova u ključnim funkcijama
- Otklonjene su nedostatne povratne informacije za korisnike u scenarijima pogrešaka
- Ispravljeni su problemi provjere valjanosti sveobuhvatnom testnom infrastrukturom

---

## 2025-09-23

### Izmijenjeno – velika modernizacija modula 08
- **Sveobuhvatno usklađivanje s obrascima repozitorija Microsoft Foundry Local**
  - Ažurirani su svi primjeri koda kako bi koristili suvremeni `FoundryLocalManager` i integraciju s OpenAI SDK-om
  - Zamijenjeni su zastarjeli ručni `requests` pozivi pravilnom upotrebom SDK-a
  - Obrasci implementacije usklađeni su sa službenom Microsoftovom dokumentacijom i primjerima

- **Modernizacija datoteke 05.AIPoweredAgents.md**:
  - Orkestracija više agenata ažurirana je tako da koristi suvremene obrasce SDK-a
  - Implementacija koordinatora poboljšana je naprednim značajkama (povratne petlje, nadzor performansi)
  - Dodano je sveobuhvatno rukovanje pogreškama i provjera ispravnosti servisa
  - Dodane su odgovarajuće poveznice na lokalne primjere (`samples/05/multi_agent_orchestration.ipynb`)
  - Primjeri pozivanja funkcija ažurirani su tako da koriste suvremeni `tools` parametar umjesto zastarjelog `functions`
  - Dodani su obrasci spremni za produkciju s nadzorom i praćenjem statistike

- **Potpuno prerađena datoteka 06.ModelsAsTools.md**:
  - Osnovni registar alata zamijenjen je inteligentnom implementacijom usmjerivača modela
  - Dodana je selekcija modela na temelju ključnih riječi za različite vrste zadataka (općenito, zaključivanje, kodiranje, kreativni zadaci)
  - Integrirana je konfiguracija utemeljena na okruženju s fleksibilnom dodjelom modela
  - Poboljšano sveobuhvatnim nadzorom ispravnosti servisa i rukovanjem pogreškama
  - Dodani su obrasci za produkcijsku implementaciju s nadzorom zahtjeva i praćenjem performansi
  - Usklađeno s lokalnom implementacijom u `samples/06/router.py` i `samples/06/model_router.ipynb`

- **Poboljšanja strukture dokumentacije**:
  - Dodani su odjeljci s pregledom koji ističu modernizaciju i usklađenost sa SDK-om
  - Poboljšano emojijima i boljim oblikovanjem radi veće čitljivosti
  - Kroz dokumentaciju dodane su odgovarajuće poveznice na lokalne ogledne datoteke
  - Uključene su smjernice za implementaciju spremnu za produkciju i najbolje prakse

### Dodano
- Sveobuhvatni odjeljci s pregledom u datotekama modula 08 koji ističu integraciju sa suvremenim SDK-om
- Istaknuta je arhitektura s naprednim značajkama (sustavi s više agenata, inteligentno usmjeravanje)
- Izravne poveznice na lokalne ogledne implementacije za praktično isprobavanje
- Smjernice za produkcijsku implementaciju s obrascima nadzora i rukovanja pogreškama
- Interaktivni primjeri bilježnica Jupyter s naprednim značajkama i usporednim testovima

### Ispravljeno
- Nedosljednosti između dokumentacije i stvarnih oglednih implementacija
- Zastarjeli obrasci upotrebe SDK-a u cijelom modulu 08
- Nedostajuće poveznice na sveobuhvatnu lokalnu biblioteku primjera
- Nedosljedni pristupi implementaciji u različitim odjeljcima

---

## 2025-09-18

### Dodano
- Modul 08: Microsoft Foundry Local – cjelovit komplet alata za razvojne inženjere
  - Šest sesija: postavljanje, integracija s Azure AI Foundryjem, modeli otvorenog koda, vrhunske demonstracije, agenti i modeli kao alati
  - Primjeri koji se mogu pokrenuti nalaze se u `Module08/samples/01`–`06` s uputama za Windows cmd
    - `01` Brzi REST razgovor (`chat_quickstart.py`)
    - `02` Brzi početak rada sa SDK-om OpenAI/Podrška za Foundry Local i Azure OpenAI (`sdk_quickstart.py`)
    - `03` CLI za popisivanje i usporedno testiranje (`list_and_bench.cmd`)
    - `04` Demonstracija Chainlita (`app.py`)
    - `05` Orkestracija više agenata (`python -m samples.05.agents.coordinator`)
    - `06` Usmjerivač modela kao alata (`router.py`)
- Podrška za Azure OpenAI u primjeru SDK-a sesije 2 s konfiguracijom varijabli okruženja
- `.vscode/settings.json` za upućivanje na `Module08/.venv` i poboljšanje razrješavanja analize Python koda
- `.env` s `PYTHONPATH` naznakom za VS Code/podrška za Pylance

### Izmijenjeno
- Zadani je model promijenjen u `phi-4-mini` u dokumentaciji i oglednim datotekama modula 08; uklonjena su preostala spominjanja `phi-3.5` unutar modula 08
- Usmjerivač (`Module08/samples/06/router.py`) poboljšanja:
  - Otkrivanje krajnje točke putem `foundry service status` uz raščlanjivanje regularnim izrazima
  - `/v1/models` provjera ispravnosti pri pokretanju
  - Registar modela koji se može konfigurirati putem varijabli okruženja (`GENERAL_MODEL`, `REASONING_MODEL`, `CODE_MODEL`, `TOOL_REGISTRY` JSON)
- Ažurirani su zahtjevi: `Module08/requirements.txt` sada uključuje `openai` (uz `requests`, `chainlit`)
- Pojasnjene su smjernice za ogledni primjer Chainlit i dodano je rješavanje problema; razrješavanje uvoza putem postavki radnog prostora

### Ispravljeno
- Riješeni su problemi s uvozom:
  - Usmjerivač više ne ovisi o nepostojećem modulu `utils` ; funkcije su ugrađene izravno
  - Koordinator koristi relativni uvoz (`from .specialists import ...`) i poziva se putem putanje modula
  - VS Code/Konfiguracija Pylancea za razrješavanje `chainlit` i uvoza paketa
- Ispravljena je manja tipografska pogreška u `STUDY_GUIDE.md` i dodana je podrška za modul 08

### Uklonjeno
- Izbrisano je nekorišteno `Module08/infra/obs.py` i uklonjen je prazan `infra/` direktorij; obrasci observabilnosti zadržani su kao neobavezni u dokumentaciji

### Premješteno
- Objedinjene su demonstracije modula 08 u `Module08/samples` s mapama označenima brojevima sesija
  - Aplikacija Chainlit premještena je u `samples/04`
  - Agenti su premješteni u `samples/05` i dodane su `__init__.py` datoteke za razrješavanje paketa

### Dokumentacija
- Dokumentacija sesija modula 08 i sve datoteke README s primjerima obogaćene su poveznicama na Microsoft Learn i pouzdane dobavljače
- `Module08/README.md` ažurirano pregledom primjera, konfiguracijom usmjerivača i savjetima za provjeru valjanosti
- `Module07/README.md` Odjeljak o Windows Foundry Localu provjeren je u odnosu na dokumentaciju Learn
- `STUDY_GUIDE.md` ažurirano:
  - Modul 08 dodan je pregledu, rasporedima i alatu za praćenje napretka
  - Dodan je sveobuhvatan odjeljak s referencama (Foundry Local, Azure AI, Olive, ONNX Runtime, OpenVINO, MLX, Llama.cpp, vLLM, Ollama, AI Toolkit, Windows ML)

---

## Povijesni (sažetak)
- Uspostavljena je arhitektura tečaja i moduli (Moduli 01–07)
- Postupna modernizacija sadržaja, standardizacija oblikovanja i dodane studije slučaja
- Proširena je pokrivenost okvira za optimizaciju (Llama.cpp, Olive, OpenVINO, Apple MLX)

## Neobjavljeno / Zaostatak (prijedlozi)
- Neobavezni testovi osnovnog funkcioniranja za svaki primjer radi provjere dostupnosti Foundry Locala
- Pregledajte prijevode kako bi bili usklađeni s referencama na modele (npr. `phi-4-mini`) gdje je primjereno
- Dodajte minimalnu konfiguraciju pyrighta ako timovi žele strogu provjeru na razini cijelog radnog prostora

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->