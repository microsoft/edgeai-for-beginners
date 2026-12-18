# Pakeitimų žurnalas

Čia dokumentuojami visi reikšmingi „EdgeAI for Beginners“ pakeitimai. Šiame projekte naudojami datos pagrindu sudaryti įrašai ir „Keep a Changelog“ formatas (Pridėta, Pakeista, Ištaisyta, Pašalinta, Dokumentacija, Perkelta).

## 2026-12-13

### Pakeista
- Perkelti „Azure“ debesijos pavyzdžiai nuo konkrečią datą nurodančio `2024-08-01-preview` pabaigos taško prie visuotinai prieinamos „Microsoft Foundry Models v1“ API, pasiekiamos adresu `/openai/v1/`.
- Atnaujintas minimalus „Python OpenAI SDK“ reikalavimas visame kurso turinyje ir diegimo pavyzdžiuose – iki 3.68.0.
- Dokumentuota, kad „Foundry Local“ yra GA produktas, nors dabartinis jo „Python SDK“ paketas „PyPI“ sistemoje tebėra „Alpha“, o CLI – „Preview“; kurse palikta naujausia „Python“ paketo versija, nes GA „Python SDK“ leidimas nepatvirtintas.
- Atnaujintos „Workshop“ priklausomybių versijos į naujausias, suderinamas su minimaliu kurso „Python 3.11“ reikalavimu: datasets 5.2.0, NumPy 2.4.6, pandas 3.1.2, scikit-learn 1.9.1 ir Rich 15.0.0. NumPy 2.5 ir scikit-learn 1.10 reikalauja Python 3.12.
- Atnaujintas Module08 `requests` versijos reikalavimas į 2.34.2.
- Perkelti „Workshop“ 2-ojo užsiėmimo RAGAS pavyzdys ir užrašinė nuo nebenaudojamų `ragas.metrics` egzempliorių ir `evaluate()` iškvietimo prie `ragas.metrics.collections` su `llm_factory`.
- Atnaujinti Module08 10-ojo pavyzdžio „LangChain“ ir „Semantic Kernel“ pavyzdžiai, kad naudotų „LangChain 1.x“ `create_agent` ir „Semantic Kernel“ `async_client` bei vardinius argumentus `kernel.invoke` , taip pat padidinti atitinkami minimalūs reikalavimai.

### Pašalinta
- Pašalintas nebenaudojamas `asyncio` „PyPI“ atgalinio perkėlimo paketas iš Module08 09-ojo ir 10-ojo pavyzdžių; `asyncio` pateikiamas kartu su Python.
- Pašalinta nenaudojama `langchain-community` priklausomybė iš Module08 10-ojo pavyzdžio.

## 2026-12-12

### Pakeista
- Atnaujinti „Foundry Local“ CLI pavyzdžiai, kad naudotų dabartines `foundry run`, `foundry server`ir modelių/talpyklos komandas.
- Patikslinta, kad „Foundry Local“ priskiria dinaminį prievadą ir pavyzdžiuose reikia naudoti galinį tašką, rodomą komandos `foundry server status`.
- Pašalinti nepagrįsti bendri teiginiai apie kurso trukmę ir „Phi Silica“ našumą.
- Atnaujintos „Gemma“ ir „Qwen“ rekomendacijos, kad būtų atskirtos prieinamos modelių svorių reikšmės nuo licencijos sąlygų ir pateiktos nuorodos į naujausias modelių korteles.

### Ištaisyta
- Pataisyta „Workshop“ tikrinimo scenarijaus importų atitikties paieška ir „Python“ sintaksės klaida.
- Atnaujinta „Workshop“ testavimo programa, kad pavyzdžiai būtų paleidžiami kaip moduliai ir būtų naudojamos dabartinės „Foundry Local“ būsenos komandos.
- Pataisytas „Markdown“ CLI linteris, kad leistų palaikomas `foundry model info`, `download`ir `unload` komandas; atkurti jų pavyzdžiai anglų kalba ir pridėti regresiniai testai.
- Module08 pokalbių pavyzdžio „Chainlit“ priklausomybė atnaujinta į naujausią pataisytą versiją.

## 2025-10-30

### Pridėta – Module06: išsamus AI agentų patobulinimas
- **„Microsoft Agent Framework“ integracija** (`Module06/01.IntroduceAgent.md`):
  - Išsamus „Microsoft Agent Framework“ skyrius, skirtas gamybai paruoštų agentų kūrimui
  - Išsamūs integravimo su „Foundry Local“ šablonai diegimui įrenginiuose
  - Kelių agentų orkestravimo pavyzdžiai su specializuotais SLM modeliais
  - Įmonių diegimo šablonai su išteklių valdymu ir stebėsena
  - Kraštinių agentų sistemų saugos ir atitikties funkcijos
  - Realūs įgyvendinimo pavyzdžiai (mažmeninė prekyba, sveikatos priežiūra, klientų aptarnavimas)

- **Gamybinės SLM agentų diegimo strategijos**:
  - **Foundry Local**: Išsami įmonėms skirta kraštinės AI vykdymo aplinkos dokumentacija su diegimo, konfigūravimo ir gamybos šablonais
  - **Ollama**: Patobulintas, bendruomenės poreikiams skirtas diegimas su išsamia stebėsena ir modelių valdymu
  - **VLLM**: Didelio našumo išvadų variklis su pažangiais optimizavimo metodais ir įmonių funkcijomis
  - Gamybinio diegimo kontroliniai sąrašai ir visų trijų platformų palyginimo lentelės

- **Kraštinei aplinkai optimizuotų SLM karkasų patobulinimas**:
  - **ONNX Runtime**: Naujas išsamus skyrius apie kelių platformų SLM agentų diegimą
  - Universalūs diegimo šablonai, skirti Windows, Linux, macOS, iOS ir Android
  - Aparatinės įrangos spartinimo parinktys (CPU, GPU, NPU) su automatiniu aptikimu
  - Gamybai paruoštos funkcijos ir agentams būdingi optimizavimai
  - Išsamūs įgyvendinimo pavyzdžiai su „Microsoft Agent Framework“ integracija

- **Nuorodos ir papildoma literatūra**:
  - Išsami išteklių biblioteka, kurioje daugiau nei 100 patikimų šaltinių
  - Pagrindiniai AI agentų ir mažųjų kalbos modelių moksliniai darbai
  - Oficiali visų pagrindinių karkasų ir įrankių dokumentacija
  - Pramonės ataskaitos, rinkos analizė ir techniniai našumo etalonai
  - Mokymosi ištekliai, konferencijos ir bendruomenės forumai
  - Standartai, specifikacijos ir atitikties karkasai

### Pakeista – Module06 turinio atnaujinimas
- **Patobulinti mokymosi tikslai**: Pridėtos „Microsoft Agent Framework“ įvaldymo ir diegimo kraštinėje aplinkoje galimybės
- **Dėmesys gamybai**: Nuo koncepcijų pereita prie įgyvendinimui paruoštų gairių su gamybiniais pavyzdžiais
- **Kodo pavyzdžiai**: Visi pavyzdžiai atnaujinti, kad naudotų šiuolaikinius SDK šablonus ir geriausią praktiką
- **Architektūros šablonai**: Pridėtos hierarchinės agentų architektūros ir koordinavimas tarp kraštinės aplinkos bei debesijos
- **Našumo optimizavimas**: Patobulinta išteklių valdymo ir automatinio mastelio keitimo rekomendacijomis

### Dokumentai – patobulinta Module06 struktūra
- **Išsami „Agent Framework“ aprėptis**: Nuo pagrindinių sąvokų iki diegimo įmonėse
- **Gamybinio diegimo strategijos**: Išsamūs „Foundry Local“, „Ollama“ ir „VLLM“ vadovai
- **Kelių platformų optimizavimas**: Pridėtas „ONNX Runtime“ universaliam diegimui
- **Išteklių biblioteka**: Išsamios nuorodos tolesniam mokymuisi ir įgyvendinimui

### Pridėta – Module06 „Model Context Protocol“ (MCP) dokumentacijos atnaujinimas
- **Atnaujinta MCP įžanga** (`Module06/03.IntroduceMCP.md`):
  - Atnaujinta pagal naujausias MCP specifikacijas iš modelcontextprotocol.io (2025-06-18 versija)
  - Pridėta oficiali USB-C analogija, paaiškinanti standartizuotus AI programų ryšius
  - Architektūros skyrius atnaujintas pagal oficialų dviejų sluoksnių projektą (Duomenų sluoksnis + transportavimo sluoksnis)
  - Patobulinta pagrindinių primityvų dokumentacija, įtraukiant serverio primityvus (Įrankiai, ištekliai, raginimai) ir kliento primityvus (Atranka, informacijos gavimas, registravimas)

- **Išsamios MCP nuorodos ir ištekliai**:
  - Pridėta **MCP pradedantiesiems** nuoroda (https://aka.ms/mcp-for-beginners) 
  - Oficiali MCP dokumentacija ir specifikacijos (modelcontextprotocol.io)
  - Kūrimo ištekliai, įskaitant MCP Inspector ir etaloninius įgyvendinimus
  - Techniniai standartai (JSON-RPC 2.0, JSON Schema, OpenAPI, Server-Sent Events)


### Pridėta – Module04 integracija su Qualcomm QNN
- **Naujas 7 skyrius: „Qualcomm QNN Optimization Suite“** (`Module04/05.QualcommQNN.md`):
  - Išsamus, daugiau nei 400 eilučių vadovas apie vieningą „Qualcomm“ AI išvadų karkasą
  - Išsamiai aptariamas heterogeninis skaičiavimas (Hexagon NPU, Adreno GPU, Kryo CPU)
  - Aparatinei įrangai pritaikytas „Snapdragon“ platformų optimizavimas su išmaniuoju darbo krūvio paskirstymu
  - Pažangūs kvantavimo metodai (INT8, INT16, mišrus tikslumas) diegimui mobiliuosiuose įrenginiuose
  - Energiją taupantis išvadų optimizavimas baterija maitinamiems įrenginiams ir realiojo laiko programoms
  - Išsamus diegimo vadovas su QNN SDK sąranka ir aplinkos konfigūravimu
  - Praktiniai pavyzdžiai: „PyTorch“ konvertavimas į QNN, kelių posistemių optimizavimas, konteksto dvejetainio failo generavimas
  - Pažangūs naudojimo šablonai: pasirinktinė posistemės konfigūracija, dinaminis kvantavimas, našumo profiliavimas
  - Išsamus trikčių šalinimo skyrius ir bendruomenės ištekliai

- **Patobulinta Module04 struktūra**:
  - README.md atnaujintas, įtraukiant 7 nuoseklius skyrius (anksčiau buvo 6)
  - Į našumo etalonų lentelę įtrauktas „Qualcomm QNN“ (5–15 kartų didesnis greitis, 50–80 % mažesnis atminties naudojimas)
  - Išsamūs mokymosi rezultatai apie AI diegimą mobiliuosiuose įrenginiuose ir energijos optimizavimą

### Pakeista – Module04 dokumentacijos atnaujinimai
- **Patobulinta „Microsoft Olive“ dokumentacija** (`Module04/03.MicrosoftOlive.md`):
  - Pridėtas išsamus skyrius „Olive Recipes Repository“, apimantis daugiau nei 100 iš anksto paruoštų optimizavimo receptų
  - Išsamiai aptariamos palaikomos modelių šeimos (Phi, Llama, Qwen, Gemma, Mistral, DeepSeek)
  - Praktiniai receptų pritaikymo ir bendruomenės indėlio pavyzdžiai
  - Papildyta našumo etalonais ir integravimo gairėmis

- **Pakeista Module04 skyrių tvarka**:
  - Apple MLX perkeltas į 5 skyrių (anksčiau buvo 6 skyrius)
  - Darbo eigos sintezė perkelta į 6 skyrių (anksčiau buvo 7 skyrius)  
  - „Qualcomm QNN“ priskirtas 7 skyriui (specializuotoms mobiliosioms/kraštinės aplinkos taikymo sritims)
  - Atitinkamai atnaujintos visos nuorodos į failus ir naršymo nuorodos

### Ištaisyta – „Workshop“ pavyzdžių tikrinimas
- **chat_bootstrap.py tikrinimas ir taisymas**:
  - Pataisytas sugadintas importo sakinys (`util.util.workshop_utils` → `util.workshop_utils`)
  - Sukurtas trūkstamas `__init__.py` failas util pakete, kad „Python“ moduliai būtų tinkamai išsprendžiami
  - Įdiegtos reikalingos priklausomybės (openai, foundry-local-sdk) conda aplinkoje
  - Sėkmingai patikrintas pavyzdžių vykdymas naudojant numatytuosius ir pasirinktinius raginimus
  - Patvirtinta integracija su „Foundry Local“ paslauga ir modelių įkėlimas (phi-4-mini su CUDA optimizavimu)

### Dokumentai – išsamių vadovų atnaujinimai
- **Visiškai pertvarkytas Module04 README.md**:
  - „Qualcomm QNN“ įtrauktas kaip pagrindinis optimizavimo karkasas greta „OpenVINO“, „Olive“ ir MLX
  - Atnaujinti skyriaus mokymosi rezultatai, įtraukiant AI diegimą mobiliuosiuose įrenginiuose ir energijos optimizavimą
  - Patobulinta našumo palyginimo lentelė, įtraukiant QNN rodiklius ir mobiliųjų/kraštinių įrenginių naudojimo atvejus
  - Išlaikyta logiška eiga nuo įmonių sprendimų iki konkrečioms platformoms skirtų optimizavimų

- **Kryžminės nuorodos ir naršymas**:
  - Atnaujintos visos vidinės nuorodos ir nuorodos į failus pagal naują skyrių numeraciją
  - Patobulintas darbo eigos sintezės aprašas, įtraukiant mobiliąją, stalinę ir debesijos aplinkas
  - Pridėtos išsamios nuorodos į „Qualcomm“ kūrėjų ekosistemos išteklius

## 2025-10-08

### Pridėta – išsamus „Workshop“ atnaujinimas
- **Visiškai perrašytas „Workshop“ README.md**:
  - Pridėta išsami įžanga, paaiškinanti „Edge AI“ vertę (privatumas, našumas, kaina)
  - Sukurti 6 pagrindiniai mokymosi tikslai su išsamiais gebėjimų aprašais
  - Pridėta mokymosi rezultatų lentelė su rezultatais ir gebėjimų matrica
  - Įtrauktas karjerai reikalingų įgūdžių skyrius, aktualus pramonei
  - Pridėtas trumpas pradžios vadovas su būtinomis sąlygomis ir 3 žingsnių sąranka
  - Sukurtos „Python“ pavyzdžių išteklių lentelės (8 failai su vykdymo trukme)
  - Pridėta „Jupyter“ užrašinių lentelė (8 užrašinės su sudėtingumo įvertinimais)
  - Sukurta dokumentacijos lentelė (7 pagrindiniai dokumentai su gairėmis „Kada naudoti“)
  - Pridėtos mokymosi kelio rekomendacijos skirtingo pasirengimo besimokantiesiems

- **„Workshop“ tikrinimo ir testavimo infrastruktūra**:
  - Sukurta `scripts/validate_samples.py` – išsamus tikrinimo įrankis, skirtas sintaksei, importams ir gerajai praktikai
  - Sukurta `scripts/test_samples.py` – visų „Python“ pavyzdžių greitųjų testų vykdymo programa
  - Pridėta tikrinimo dokumentacija į `scripts/README.md`

- **Išsami dokumentacija**:
  - Sukurta `SAMPLES_UPDATE_SUMMARY.md` – daugiau nei 400 eilučių išsamus vadovas, apimantis visus patobulinimus
  - Sukurta `UPDATE_COMPLETE.md` – atnaujinimų įgyvendinimo suvestinė vadovams
  - Sukurta `QUICK_REFERENCE.md` – trumpa „Workshop“ atmintinė

### Pakeista – „Workshop“ „Python“ pavyzdžių modernizavimas
- **Visi 8 „Python“ pavyzdžiai atnaujinti pagal geriausią praktiką**:
  - Patobulintas klaidų apdorojimas, aplink visas I/O operacijas įtraukiant try-except blokus/O operacijos
  - Pridėti tipų aprašai ir išsamios docstring eilutės
  - Įdiegtas nuoseklus [INFO]/[ERROR]/[RESULT] registravimo šablonas
  - Pasirinktiniai importai apsaugoti pateikiant diegimo nurodymus
  - Visuose pavyzdžiuose patobulinti naudotojui teikiami pranešimai

- **session01/chat_bootstrap.py**:
  - Patobulintas kliento inicijavimas ir išsamūs klaidų pranešimai
  - Patobulintas srautinio perdavimo klaidų apdorojimas ir dalių tikrinimas
  - Pridėtas patikimesnis išimčių apdorojimas, kai paslauga nepasiekiama

- **session02/rag_pipeline.py**:
  - Pridėtos sentence-transformers importų apsaugos ir diegimo nurodymai
  - Patobulintas įterpinių ir generavimo operacijų klaidų apdorojimas
  - Patobulintas išvesties formatavimas naudojant struktūrizuotus rezultatus

- **session02/rag_eval_ragas.py**:
  - Apsaugoti pasirinktiniai importai (ragas, datasets) pateikiant naudotojui suprantamus klaidų pranešimus
  - Pridėtas vertinimo metrikų klaidų apdorojimas
  - Patobulintas vertinimo rezultatų išvesties formatavimas

- **session03/benchmark_oss_models.py**:
  - Įdiegtas sklandus funkcijų apribojimas (tęsiama, jei modeliai sugenda)
  - Pridėtos išsamios eigos ataskaitos ir kiekvieno modelio klaidų apdorojimas
  - Patobulintas statistikos skaičiavimas ir išsamus klaidų atkūrimas

- **session04/model_compare.py**:
  - Pridėti tipų aprašai (Tuple grąžinimo tipai)
  - Patobulintas išvesties formatavimas naudojant struktūrizuotus JSON rezultatus
  - Įdiegtas kiekvieno modelio klaidų apdorojimas su atkūrimu

- **session05/agents_orchestrator.py**:
  - Patobulintas Agent.act() pateikiant išsamias docstring eilutes
  - Pridėtas dujotiekio klaidų apdorojimas ir etapų registravimas
  - Patobulintas atminties valdymas ir būsenos sekimas

- **session06/models_router.py**:
  - Patobulinta visų maršrutizavimo komponentų funkcijų dokumentacija
  - Pridėtas išsamus registravimas funkcijoje route() funkcija
  - Patobulinta testų išvestis naudojant struktūrizuotus rezultatus

- **session06/models_pipeline.py**:
  - Pridėtas klaidų apdorojimas chat() pagalbinei funkcijai
  - Patobulintas dujotiekis() įtraukiant etapų registravimą ir eigos ataskaitas
  - Patobulinta pagrindinė funkcija() su išsamiu klaidų atkūrimu

### Dokumentai – patobulinta „Workshop“ dokumentacija
- Atnaujintas pagrindinis README.md, įtraukiant „Workshop“ skyrių, kuriame pristatomas praktinio mokymosi kelias
- Patobulintas STUDY_GUIDE.md – įtrauktas išsamus „Workshop“ skyrius, kuriame pateikiama:
  - mokymosi tikslai ir studijų sritys
  - savęs vertinimo klausimai
  - praktinės užduotys ir numatyta jų trukmė
  - laiko paskirstymas intensyvioms ir ne visos dienos studijoms
  - Į „pažangos stebėjimo“ šabloną įtrauktas „Workshop“
- Laiko paskirstymo vadove trukmė pakeista iš 20 į 30 valandų (įskaitant „Workshop“)
- Į README įtraukti „Workshop“ pavyzdžių aprašai ir mokymosi rezultatai

### Ištaisyta
- Suvienodinti nenuoseklūs klaidų apdorojimo šablonai „Workshop“ pavyzdžiuose
- Ištaisytos pasirinktinės priklausomybės importavimo klaidos, įtraukiant tinkamas apsaugas
- Pataisyti trūkstami kritinių funkcijų tipų aprašai
- Išspręsta nepakankamo naudotojo informavimo apie klaidas problema
- Tikrinimo problemos ištaisytos įdiegus išsamią testavimo infrastruktūrą

---

## 2025-09-23

### Pakeista – pagrindinio modulio 08 modernizavimas
- **Išsamus suderinimas su „Microsoft Foundry Local“ saugyklos šablonais**
  - Atnaujinti visi kodo pavyzdžiai, kad būtų naudojamas šiuolaikinis `FoundryLocalManager` ir integracija su OpenAI SDK
  - Pasenę rankiniai `requests` kvietimai pakeisti tinkamu SDK naudojimu
  - Įgyvendinimo šablonai suderinti su oficialia „Microsoft“ dokumentacija ir pavyzdžiais

- **05.AIPoweredAgents.md modernizavimas**:
  - Kelių agentų orkestravimas atnaujintas, kad būtų naudojami šiuolaikiniai SDK šablonai
  - Koordinatoriaus įgyvendinimas papildytas pažangiomis funkcijomis (grįžtamojo ryšio ciklai, našumo stebėjimas)
  - Pridėtas išsamus klaidų apdorojimas ir paslaugos būklės tikrinimas
  - Integruotos tinkamos nuorodos į vietinius pavyzdžius (`samples/05/multi_agent_orchestration.ipynb`)
  - Funkcijų iškvietimo pavyzdžiai atnaujinti, kad būtų naudojamas šiuolaikinis `tools` parametras, o ne pasenęs `functions`
  - Pridėti gamybai paruošti šablonai su stebėjimo ir statistikos sekimo funkcijomis

- **06.ModelsAsTools.md visiškai perrašytas**:
  - Paprastas įrankių registras pakeistas išmaniuoju modelių maršrutizatoriumi
  - Pridėtas raktiniais žodžiais pagrįstas modelio parinkimas skirtingų tipų užduotims (bendrosios, samprotavimo, programavimo, kūrybinės)
  - Integruota aplinkos kintamaisiais pagrįsta konfigūracija, leidžianti lanksčiai priskirti modelius
  - Papildyta išsamiu paslaugos būklės stebėjimu ir klaidų apdorojimu
  - Pridėti gamybinio diegimo šablonai su užklausų stebėjimu ir našumo sekimu
  - Suderinta su vietiniu įgyvendinimu, esančiu `samples/06/router.py` ir `samples/06/model_router.ipynb`

- **Dokumentacijos struktūros patobulinimai**:
  - Pridėtos apžvalgos dalys, pabrėžiančios modernizavimą ir suderinimą su SDK
  - Pridėta jaustukų ir patobulintas formatavimas, kad būtų lengviau skaityti
  - Visoje dokumentacijoje pateiktos tinkamos nuorodos į vietinių pavyzdžių failus
  - Pateiktos gamybai paruošto įgyvendinimo gairės ir geriausios praktikos

### Pridėta
- Išsamios apžvalgos dalys 08 modulio failuose, išryškinančios integraciją su šiuolaikiniu SDK
- Architektūros akcentai, pristatantys pažangias funkcijas (kelių agentų sistemos, išmanusis maršrutizavimas)
- Tiesioginės nuorodos į vietinius pavyzdžius, kad būtų galima išbandyti praktiškai
- Gamybinio diegimo gairės su stebėjimo ir klaidų apdorojimo šablonais
- Interaktyvūs „Jupyter“ bloknoto pavyzdžiai su pažangiomis funkcijomis ir našumo testais

### Pataisyta
- Dokumentacijos ir faktinių pavyzdžių įgyvendinimų neatitiktis
- Pasenę SDK naudojimo šablonai visame 08 modulyje
- Trūkstamos nuorodos į išsamią vietinių pavyzdžių biblioteką
- Nenuoseklūs įgyvendinimo būdai skirtinguose skyriuose

---

## 2025-09-18

### Pridėta
- 08 modulis: „Microsoft Foundry Local“ – išsamus kūrėjo įrankių rinkinys
  - Šeši užsiėmimai: sąranka, integracija su „Azure AI Foundry“, atvirojo kodo modeliai, pažangiausios demonstracijos, agentai ir modeliai kaip įrankiai
  - Paleidžiami pavyzdžiai kataloge `Module08/samples/01`–`06` su „Windows cmd“ instrukcijomis
    - `01` Greitas REST pokalbio pavyzdys (`chat_quickstart.py`)
    - `02` Greitosios pradžios SDK pavyzdys su OpenAI/„Foundry Local“ ir „Azure OpenAI“ palaikymas (`sdk_quickstart.py`)
    - `03` CLI sąrašo ir našumo testavimo pavyzdys (`list_and_bench.cmd`)
    - `04` „Chainlit“ demonstracija (`app.py`)
    - `05` Kelių agentų orkestravimas (`python -m samples.05.agents.coordinator`)
    - `06` Modelių kaip įrankių maršrutizatorius (`router.py`)
- „Azure OpenAI“ palaikymas 2 užsiėmimo SDK pavyzdyje su aplinkos kintamųjų konfigūracija
- `.vscode/settings.json` nurodyti į `Module08/.venv` ir pagerinti Python analizės sprendimą
- `.env` su `PYTHONPATH` patarimu, skirtu VS Code/Pylance atpažinimui

### Pakeista
- Numatytasis modelis pakeistas į `phi-4-mini` visoje 08 modulio dokumentacijoje ir pavyzdžiuose; pašalintos likusios `phi-3.5` nuorodos 08 modulyje
- Maršrutizatoriaus (`Module08/samples/06/router.py`) patobulinimai:
  - Galinio taško aptikimas naudojant `foundry service status` su reguliariųjų išraiškų analizavimu
  - `/v1/models` būklės patikra paleidžiant
  - Aplinkos kintamaisiais konfigūruojamas modelių registras (`GENERAL_MODEL`, `REASONING_MODEL`, `CODE_MODEL`, `TOOL_REGISTRY` JSON)
- Priklausomybių reikalavimai atnaujinti: `Module08/requirements.txt` dabar įtrauktas `openai` (kartu su `requests`, `chainlit`)
- Patikslintos „Chainlit“ pavyzdžio gairės ir pridėtas trikčių šalinimas; importų sprendimas naudojant darbo srities nustatymus

### Pataisyta
- Išspręstos importų problemos:
  - Maršrutizatorius nebepriklauso nuo neegzistuojančio `utils` modulio; funkcijos įterptos tiesiogiai
  - Koordinatorius naudoja santykinį importą (`from .specialists import ...`) ir paleidžiamas nurodant modulio kelią
  - VS Code/Pylance konfigūracija, skirta išspręsti `chainlit` ir paketų importavimo problemas
- Pataisyta nedidelė rašybos klaida faile `STUDY_GUIDE.md` ir įtrauktas 08 modulio aprėpties testavimas

### Pašalinta
- Ištrintas nenaudojamas `Module08/infra/obs.py` ir pašalintas tuščias `infra/` katalogas; stebimumo šablonai palikti dokumentacijoje kaip pasirenkami

### Perkelta
- 08 modulio demonstracijos sutelktos kataloge `Module08/samples` su aplankais, sunumeruotais pagal užsiėmimus
  - „Chainlit“ programa perkelta į `samples/04`
  - Agentai perkelti į `samples/05` ir pridėti `__init__.py` failai paketų importams išspręsti

### Dokumentai
- 08 modulio užsiėmimų dokumentai ir visų pavyzdžių README failai papildyti nuorodomis į „Microsoft Learn“ ir patikimų tiekėjų išteklius
- `Module08/README.md` atnaujintas: pridėta pavyzdžių apžvalga, maršrutizatoriaus konfigūracija ir tikrinimo patarimai
- `Module07/README.md` „Windows Foundry Local“ skyrius patikrintas pagal „Learn“ dokumentaciją
- `STUDY_GUIDE.md` atnaujinta:
  - Į apžvalgą, tvarkaraščius ir pažangos stebėjimo priemonę įtrauktas 08 modulis
  - Pridėtas išsamus nuorodų skyrius („Foundry Local“, „Azure AI“, „Olive“, „ONNX Runtime“, „OpenVINO“, „MLX“, „Llama.cpp“, „vLLM“, „Ollama“, „AI Toolkit“, „Windows ML“)

---

## Istorinė (suvestinė)
- Sukurta kurso architektūra ir moduliai (01–07 moduliai)
- Turinys nuosekliai modernizuotas, standartizuotas formatavimas ir pridėtos atvejų analizės
- Išplėsta optimizavimo karkasų aprėptis („Llama.cpp“, „Olive“, „OpenVINO“, „Apple MLX“)

## Dar neišleista / Neatliktų darbų (pasiūlymai)
- Pasirenkami kiekvieno pavyzdžio greitieji testai, skirti patikrinti „Foundry Local“ pasiekiamumą
- Peržiūrėti vertimus, kad jie atitiktų modelių nuorodas (pvz., `phi-4-mini`) kai tinka
- Pridėti minimalią „pyright“ konfigūraciją, jei komandos pageidauja visos darbo srities griežto tikrinimo

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->