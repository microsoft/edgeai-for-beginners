# Muudatuste logi

Kõik EdgeAI for Beginnersi märkimisväärsed muudatused on siin dokumenteeritud. Projekt kasutab kuupäevapõhiseid kirjeid ja Keep a Changelog stiili (Lisatud, Muudetud, Parandatud, Eemaldatud, Dokumentatsioon, Teisaldatud).

## 2026-12-13

### Muudetud
- Viidi Azure'i pilvenäited kuupäevapõhiselt `2024-08-01-preview` lõpp-punktilt üle üldiselt kättesaadavale Microsoft Foundry Models v1 API-le aadressil `/openai/v1/`.
- Uuendati Python OpenAI SDK miinimumversiooniks 3.68.0 kogu kursuse nõuetes ja paigaldusnäidetes.
- Dokumenteeriti, et Foundry Local on GA-toode, samas kui selle praegune Pythoni SDK pakett on PyPI-s endiselt Alpha-tasemel ja CLI Preview-tasemel; kursusel säilitatakse uusim Pythoni paketi versioonipiirang, kuna GA Pythoni SDK väljalaset pole kinnitatud.
- Uuendati Workshopi sõltuvuste versioonipiirangud uusimatele väljalasetele, mis toetavad kursuse Python 3.11 miinimumnõuet: datasets 5.2.0, NumPy 2.4.6, pandas 3.1.2, scikit-learn 1.9.1 ja Rich 15.0.0. NumPy 2.5 ja scikit-learn 1.10 nõuavad Python 3.12.
- Uuendati Module08 `requests` versioonipiirang versioonile 2.34.2.
- Viidi Workshopi 2. sessiooni RAGAS-i näidis ja märkmik üle aegunud `ragas.metrics` instantsidelt ja `evaluate()` kutselt `ragas.metrics.collections` -le, kasutades `llm_factory`.
- Uuendati Module08 näidise 10 LangChaini ja Semantic Kerneli näiteid, et need kasutaksid LangChain 1.x-i `create_agent` ja Semantic Kerneli `async_client` ning võtmesõna `kernel.invoke` argumente; ühtlasi tõsteti vastavaid nõuete miinimumversioone.

### Eemaldatud
- Eemaldati aegunud `asyncio` PyPI tagasiteisaldus Module08 näidetest 09 ja 10; `asyncio` on Pythoniga kaasas.
- Eemaldati kasutamata `langchain-community` sõltuvus Module08 näitest 10.

## 2026-12-12

### Muudetud
- Uuendati Foundry Local CLI näiteid, et kasutada praeguseid `foundry run`, `foundry server`, ja mudeli/vahemälu käske.
- Täpsustati, et Foundry Local määrab dünaamilise pordi ning näidetes tuleks kasutada lõpp-punkti, mida kuvab `foundry server status`.
- Eemaldati toetamata väited kursuse koondkestuse ja Phi Silica jõudluse kohta.
- Uuendati Gemma ja Qweni juhiseid, et eristada saadaolevaid mudelikaale litsentsitingimustest ning viidata ajakohastele mudelikaartidele.

### Parandatud
- Parandati Workshopi valideerimisskriptis impordi vastavuse kontrolli ja Pythoni süntaksiviga.
- Uuendati Workshopi suitsutestide käivitajat, et käivitada näidiseid moodulitena ja kasutada Foundry Locali praeguseid olekukäske.
- Parandati Markdowni CLI-linterit, et lubada toetatud `foundry model info`, `download`, ja `unload` käske; taastati nende ingliskeelsed näited ja lisati regressioonitestid.
- Uuendati Module08 vestlusnäidise Chainliti sõltuvus praegusele parandatud väljalaskele.

## 2025-10-30

### Lisatud – Module06 tehisintellekti agentide põhjalik täiendus
- **Microsoft Agent Frameworki integratsioon** (`Module06/01.IntroduceAgent.md`):
  - Täielik jaotis Microsoft Agent Frameworki kohta, mis käsitleb tootmisvalmis agentide arendamist
  - Üksikasjalikud integratsioonimustrid Foundry Localiga servajuurutuseks
  - Mitme agendi orkestreerimise näited spetsialiseeritud SLM-mudelitega
  - Ettevõtetele mõeldud juurutusmustrid ressursihalduse ja seirega
  - Servaagendisüsteemide turbe- ja vastavusfunktsioonid
  - Praktilise rakendamise näited (jaekaubandus, tervishoid, klienditeenindus)

- **Tootmisvalmis SLM-agentide juurutusstrateegiad**:
  - **Foundry Local**: Põhjalik ettevõttekvaliteediga serva tehisintellekti käituskeskkonna dokumentatsioon, mis hõlmab paigaldamist, seadistamist ja tootmismustreid
  - **Ollama**: Täiustatud kogukonnakeskne juurutus koos põhjaliku seire ja mudelihaldusega
  - **VLLM**: Suure jõudlusega järeldusmootor täiustatud optimeerimisvõtete ja ettevõttefunktsioonidega
  - Tootmiskeskkonda juurutamise kontroll-loendid ja võrdlustabelid kõigi kolme platvormi kohta

- **Serva jaoks optimeeritud SLM-i raamistike täiustused**:
  - **ONNX Runtime**: Uus põhjalik jaotis SLM-agentide platvormideülese juurutamise kohta
  - Universaalsed juurutusmustrid Windowsi, Linuxi, macOS-i, iOS-i ja Androidi jaoks
  - Riistvara kiirendusvõimalused (CPU, GPU, NPU) koos automaatse tuvastamisega
  - Tootmisvalmid funktsioonid ja agendipõhised optimeerimised
  - Täielikud rakendusnäited Microsoft Agent Frameworki integratsiooniga

- **Viited ja lisalugemine**:
  - Põhjalik teegiressurss, mis sisaldab enam kui 100 autoriteetset allikat
  - Tehisintellekti agentide ja väikeste keelemudelite alased olulised teadusartiklid
  - Kõigi peamiste raamistike ja tööriistade ametlik dokumentatsioon
  - Valdkonnaaruanded, turuanalüüs ja tehnilised võrdlustestid
  - Õppematerjalid, konverentsid ja kogukonnafoorumid
  - Standardid, spetsifikatsioonid ja vastavusraamistikud

### Muudetud – Module06 sisu ajakohastamine
- **Täiustatud õpieesmärgid**: Lisati Microsoft Agent Frameworki valdamine ja servajuurutuse võimalused
- **Tootmisele keskendumine**: Liiguti kontseptuaalselt käsitluselt teostusvalmis juhistele koos tootmisnäidetega
- **Koodinäited**: Uuendati kõik näited tänapäevaste SDK-mustrite ja parimate tavade kasutamiseks
- **Arhitektuurimustrid**: Lisati hierarhilised agendiarhitektuurid ning serva ja pilve koordineerimine
- **Jõudluse optimeerimine**: Täiendati ressursihalduse ja automaatse skaleerimise soovitustega

### Dokumentatsioon – Module06 struktuuri täiustamine
- **Agent Frameworki põhjalik käsitlus**: Alates põhikontseptsioonidest kuni ettevõtte juurutuseni
- **Tootmiskeskkonda juurutamise strateegiad**: Täielikud juhendid Foundry Locali, Ollama ja VLLM-i kohta
- **Platvormideülene optimeerimine**: Lisati ONNX Runtime universaalseks juurutuseks
- **Ressursiteek**: Põhjalikud viited edasiseks õppimiseks ja rakendamiseks

### Lisatud – Module06 Model Context Protocol (MCP) dokumentatsiooni uuendus
- **MCP tutvustuse ajakohastamine** (`Module06/03.IntroduceMCP.md`):
  - Uuendati saidi modelcontextprotocol.io uusimate MCP spetsifikatsioonidega (2025-06-18 versioon)
  - Lisati ametlik USB-C analoogia standardiseeritud tehisintellektirakenduste ühenduste kohta
  - Uuendati arhitektuuriosa ametliku kahekihilise ülesehitusega (Andmekiht + transpordikiht)
  - Täiustati põhiliste primitiivide dokumentatsiooni serveri primitiividega (Tööriistad, ressursid, viibad) ja kliendi primitiividega (Valim, esilekutsumine, logimine)

- **Põhjalikud MCP viited ja ressursid**:
  - Lisati **MCP algajatele** link (https://aka.ms/mcp-for-beginners) 
  - Ametlik MCP dokumentatsioon ja spetsifikatsioonid (modelcontextprotocol.io)
  - Arendusressursid, sealhulgas MCP Inspector ja võrdlusrakendused
  - Tehnilised standardid (JSON-RPC 2.0, JSON Schema, OpenAPI, Server-Sent Events)


### Lisatud – Module04 Qualcomm QNN-i integratsioon
- **Uus 7. jaotis: Qualcomm QNN-i optimeerimiskomplekt** (`Module04/05.QualcommQNN.md`):
  - Põhjalik, üle 400-realise juhend Qualcommi ühtse tehisintellekti järeldusraamistiku kohta
  - Heterogeense andmetöötluse üksikasjalik käsitlus (Hexagon NPU, Adreno GPU, Kryo CPU)
  - Snapdragoni platvormide riistvarateadlik optimeerimine intelligentse töökoormuse jaotusega
  - Täiustatud kvantimistehnikad (INT8, INT16, segatäpsus) mobiilseadmetes juurutamiseks
  - Energiatõhus järelduste optimeerimine akutoitel seadmetele ja reaalajarakendustele
  - Täielik paigaldusjuhend koos QNN SDK seadistamise ja keskkonna konfigureerimisega
  - Praktilised näited: PyTorchi teisendamine QNN-iks, mitme taustaprogrammi optimeerimine, konteksti kahendfailide genereerimine
  - Täiustatud kasutusmustrid: kohandatud taustaprogrammi seadistamine, dünaamiline kvantimine, jõudluse profileerimine
  - Põhjalik tõrkeotsingu jaotis ja kogukonnaressursid

- **Täiustatud Module04 struktuur**:
  - Uuendati faili README.md, et see hõlmaks 7 järk-järgulist jaotist (varem 6)
  - Lisati Qualcomm QNN jõudlusvõrdluste tabelisse (5–15-kordne kiiruse kasv, 50–80% väiksem mälukasutus)
  - Põhjalikud õpitulemused mobiilse tehisintellekti juurutamise ja energiatarbe optimeerimise kohta

### Muudetud – Module04 dokumentatsiooni uuendused
- **Microsoft Olive'i dokumentatsiooni täiustamine** (`Module04/03.MicrosoftOlive.md`):
  - Lisati põhjalik jaotis „Olive Recipes Repository“, mis hõlmab enam kui 100 valmis optimeerimisretsepti
  - Toetatud mudeliperede üksikasjalik käsitlus (Phi, Llama, Qwen, Gemma, Mistral, DeepSeek)
  - Praktilised näited retseptide kohandamise ja kogukonna panuse kohta
  - Täiendati jõudlusvõrdluste ja integratsioonijuhistega

- **Module04 jaotiste ümberjärjestamine**:
  - Apple MLX viidi 5. jaotisse (oli 6. jaotis)
  - Töövoo süntees viidi 6. jaotisse (oli 7. jaotis)  
  - Qualcomm QNN paigutati 7. jaotisse (spetsialiseeritud mobiilse/servaarvutuse fookusega)
  - Uuendati vastavalt kõiki failiviiteid ja navigeerimislinke

### Parandatud – Workshopi näidiste valideerimine
- **chat_bootstrap.py valideerimine ja parandamine**:
  - Parandati rikutud impordilauset (`util.util.workshop_utils` → `util.workshop_utils`)
  - Loodi puuduv `__init__.py` util-paketis Pythoni moodulite korrektseks lahendamiseks
  - Paigaldati vajalikud sõltuvused (openai, foundry-local-sdk) conda keskkonda
  - Näidise käivitamine valideeriti edukalt nii vaike- kui ka kohandatud viipadega
  - Kinnitati integratsioon Foundry Locali teenuse ja mudeli laadimisega (phi-4-mini CUDA optimeerimisega)

### Dokumentatsioon – juhendite põhjalik uuendamine
- **Module04 README.md täielik ümberkorraldamine**:
  - Lisati Qualcomm QNN olulise optimeerimisraamistikuna kõrvuti OpenVINO, Olive'i ja MLX-iga
  - Uuendati peatüki õpitulemusi, lisades mobiilse tehisintellekti juurutamise ja energiatarbe optimeerimise
  - Täiendati jõudluse võrdlustabelit QNN-i näitajate ning mobiilsete/servakasutuse juhtudega
  - Säilitati loogiline edenemine ettevõttelahendustest platvormipõhiste optimeerimisteni

- **Ristviited ja navigeerimine**:
  - Uuendati kõiki siselinke ja failiviiteid uue jaotiste numeratsiooni järgi
  - Täiendati töövoo sünteesi kirjeldust, et see hõlmaks mobiili-, töölaua- ja pilvekeskkondi
  - Lisati põhjalikud ressursilingid Qualcommi arendajate ökosüsteemile

## 2025-10-08

### Lisatud – Workshopi põhjalik uuendus
- **Workshopi README.md täielik ümberkirjutamine**:
  - Lisati põhjalik sissejuhatus, mis selgitab serva tehisintellekti väärtuspakkumist (privaatsus, jõudlus, maksumus)
  - Loodi 6 põhilist õpieesmärki koos üksikasjalike pädevustega
  - Lisati õpitulemuste tabel väljundite ja pädevuste maatriksiga
  - Lisati karjääriks vajalikud oskused valdkonna jaoks olulises jaotises
  - Lisati kiirjuhend koos eeltingimuste ja kolmeastmelise seadistusega
  - Loodi ressursitabelid Pythoni näidiste jaoks (8 faili koos käitusaegadega)
  - Lisati Jupyteri märkmike tabel (8 märkmikku raskusastmetega)
  - Loodi dokumentatsiooni tabel (7 olulist dokumenti koos juhistega „Millal kasutada“)
  - Lisati eri oskustasemetele sobivad õpitee soovitused

- **Workshopi valideerimis- ja testimistaristu**:
  - Loodi `scripts/validate_samples.py` – põhjalik valideerimistööriist süntaksi, importide ja parimate tavade kontrollimiseks
  - Loodi `scripts/test_samples.py` – kõigi Pythoni näidiste suitsutestide käivitaja
  - Lisati valideerimisdokumentatsioon faili `scripts/README.md`

- **Põhjalik dokumentatsioon**:
  - Loodi `SAMPLES_UPDATE_SUMMARY.md` – üle 400-realise üksikasjaliku juhendi kõigi täiustuste kohta
  - Loodi `UPDATE_COMPLETE.md` – uuenduse valmimise kokkuvõte juhtkonnale
  - Loodi `QUICK_REFERENCE.md` – Workshopi kiirviitekaart

### Muudetud – Workshopi Pythoni näidiste ajakohastamine
- **Kõiki 8 Pythoni näidist uuendati parimate tavade järgi**:
  - Täiustati veakäsitlust, lisades kõigi I/O toimingute ümber try-except plokid
  - Lisati tüübivihjed ja põhjalikud dokstringid
  - Rakendati ühtne [INFO]/[ERROR]/[RESULT] logimismuster
  - Kaitsti valikulisi importe paigaldusjuhistega
  - Parandati kasutajale antavat tagasisidet kõigis näidistes

- **session01/chat_bootstrap.py**:
  - Täiustati kliendi lähtestamist põhjalike veateadetega
  - Parandati voogedastuse veakäsitlust tükkide valideerimisega
  - Lisati parem erindite käsitlemine teenuse kättesaamatuse korral

- **session02/rag_pipeline.py**:
  - Lisati sentence-transformersile impordikontrollid koos paigaldusjuhistega
  - Täiustati manustamise ja genereerimise toimingute veakäsitlust
  - Parandati väljundi vormindamist struktureeritud tulemustega

- **session02/rag_eval_ragas.py**:
  - Kaitsti valikulisi importe (ragas, datasets) kasutajasõbralike veateadetega
  - Lisati hindamismõõdikute veakäsitlus
  - Täiustati hindamistulemuste väljundi vormindamist

- **session03/benchmark_oss_models.py**:
  - Rakendati sujuv halvenemine (jätkab mudeli tõrgete korral)
  - Lisati üksikasjalikud edenemisteated ja iga mudeli veakäsitlus
  - Täiustati statistika arvutamist põhjaliku tõrgetest taastumisega

- **session04/model_compare.py**:
  - Lisati tüübivihjed (Tuple-tagastustüübid)
  - Täiustati väljundi vormindamist struktureeritud JSON-tulemustega
  - Rakendati iga mudeli veakäsitlus koos taastumisega

- **session05/agents_orchestrator.py**:
  - Täiustati Agent.act() põhjalike dokstringidega
  - Lisati torujuhtme veakäsitlus koos etappide kaupa logimisega
  - Parandati mäluhaldust ja oleku jälgimist

- **session06/models_router.py**:
  - Täiustati kõigi marsruutimise komponentide funktsioonidokumentatsiooni
  - Lisati üksikasjalik logimine funktsioonis route() funktsioon
  - Parandati testiväljundit struktureeritud tulemustega

- **session06/models_pipeline.py**:
  - Lisati vestluse veakäsitlus() abifunktsioonile
  - Täiustati torujuhet() etappide logimise ja edenemisaruandlusega
  - Täiustati põhifunktsiooni() põhjaliku tõrgetest taastumisega

### Dokumentatsioon – Workshopi dokumentatsiooni täiustamine
- Uuendati peamist README.md faili Workshopi jaotisega, mis tutvustab praktilist õpiteed
- Täiustati faili STUDY_GUIDE.md põhjaliku Workshopi jaotisega, mis sisaldab järgmist:
  - Õpieesmärgid ja õppimise fookusvaldkonnad
  - Enesehindamise küsimused
  - Praktilised harjutused koos ajahinnangutega
  - Aja jaotus intensiivseks ja osalise koormusega õppimiseks
  - Lisati Workshop edusammude jälgimise mallile
- Uuendati ajajaotuse juhendit: 20 tunnilt 30 tunnile (koos Workshopiga)
- Lisati README faili Workshopi näidiste kirjeldused ja õpitulemused

### Parandatud
- Ühtlustati Workshopi näidiste ebaühtlased veakäsitluse mustrid
- Parandati valikuliste sõltuvuste importimise vead nõuetekohaste kontrollidega
- Parandati oluliste funktsioonide puuduvad tüübivihjed
- Lahendati ebapiisava kasutajale antava tagasiside probleemid veajuhtumite korral
- Parandati valideerimisprobleemid põhjaliku testimistaristuga

---

## 2025-09-23

### Peamooduli 08 oluline kaasajastamine
- **Põhjalik vastavusse viimine Microsoft Foundry-Locali hoidla tavadega**
  - Kõik koodinäited on uuendatud, et kasutada tänapäevast `FoundryLocalManager` ning OpenAI SDK integratsiooni
  - Aegunud käsitsi `requests` kutsed asendati korrektse SDK kasutamisega
  - Rakendusmustrid viidi kooskõlla Microsofti ametliku dokumentatsiooni ja näidetega

- **05.AIPoweredAgents.md kaasajastamine**:
  - Mitme agendi orkestreerimine kasutab nüüd tänapäevaseid SDK mustreid
  - Koordinaatori teostust on täiustatud lisafunktsioonidega (tagasisideahelad, jõudluse jälgimine)
  - Lisati põhjalik veakäsitlus ja teenuse seisundi kontroll
  - Lisati korrektsed viited kohalikele näidetele (`samples/05/multi_agent_orchestration.ipynb`)
  - Funktsioonikutsete näited kasutavad nüüd tänapäevast `tools` parameetrit aegunud asemel `functions`
  - Lisati tootmiskeskkonnaks valmis mustrid koos jälgimise ja statistika kogumisega

- **06.ModelsAsTools.md täielik ümberkirjutus**:
  - Lihtne tööriistaregister asendati intelligentse mudelisuunaja teostusega
  - Lisati märksõnapõhine mudelivalik eri ülesandetüüpide jaoks (üldine, arutlus, kood, loov)
  - Lisati keskkonnapõhine konfiguratsioon paindliku mudelite määramisega
  - Täiustati põhjaliku teenuse seisundi jälgimise ja veakäsitlusega
  - Lisati tootmiskeskkonda juurutamise mustrid päringute jälgimise ja jõudluse seirega
  - Viidi kooskõlla kohaliku teostusega failis `samples/06/router.py` ja `samples/06/model_router.ipynb`

- **Dokumentatsiooni struktuuri täiustused**:
  - Lisati ülevaatejaotised, mis rõhutavad kaasajastamist ja SDK-ga kooskõlastamist
  - Lugemise hõlbustamiseks lisati emotikone ja parandati vormindust
  - Dokumentatsiooni lisati läbivalt korrektsed viited kohalikele näidisfailidele
  - Lisati tootmiskeskkonnaks valmis teostusjuhised ja head tavad

### Lisati
- Mooduli 08 failidesse põhjalikud ülevaatejaotised, mis tõstavad esile tänapäevase SDK integratsiooni
- Arhitektuuri ülevaade, mis tutvustab täiustatud funktsioone (mitme agendiga süsteemid, intelligentne suunamine)
- Otselingid kohalikele näidisteostustele praktiliseks tutvumiseks
- Tootmiskeskkonda juurutamise juhised koos jälgimise ja veakäsitluse mustritega
- Interaktiivsed Jupyter Notebooki näited täiustatud funktsioonide ja võrdlustestidega

### Parandati
- lahknevused dokumentatsiooni ja tegelike näidisteostuste vahel
- Aegunud SDK kasutusmustrid kogu moodulis 08
- Puuduvad viited põhjalikule kohalike näidete kogule
- Erinevates jaotistes kasutatud ebaühtlased teostusviisid

---

## 2025-09-18

### Lisati
- Moodul 08: Microsoft Foundry Local – täielik arendaja tööriistakomplekt
  - Kuus sessiooni: seadistamine, Azure AI Foundry integratsioon, avatud lähtekoodiga mudelid, tipptasemel demod, agendid ja mudelid tööriistadena
  - Käivitatavad näited asuvad asukohas `Module08/samples/01`–`06` koos Windowsi cmd-käskude juhistega
    - `01` REST-i kiirvestlus (`chat_quickstart.py`)
    - `02` SDK kiirjuhend OpenAI-ga/Foundry Locali ja Azure OpenAI tugi (`sdk_quickstart.py`)
    - `03` CLI loetelu ja jõudlustest (`list_and_bench.cmd`)
    - `04` Chainliti demo (`app.py`)
    - `05` Mitme agendi orkestreerimine (`python -m samples.05.agents.coordinator`)
    - `06` Mudelid tööriistadena suunaja (`router.py`)
- Azure OpenAI tugi 2. sessiooni SDK näites koos keskkonnamuutujate seadistamisega
- `.vscode/settings.json` selle suunamiseks `Module08/.venv` ja Pythoni analüüsi eraldusvõime parandamiseks
- `.env` koos `PYTHONPATH` VS Code'i vihjega/Pylance'i toe jaoks

### Muudeti
- Vaikemudeliks määrati `phi-4-mini` kogu mooduli 08 dokumentatsioonis ja näidetes; eemaldati ülejäänud `phi-3.5` mainimised moodulis 08
- Suunaja (`Module08/samples/06/router.py`) täiustused:
  - Lõpp-punkti tuvastamine mooduli kaudu `foundry service status` koos regexi parsimisega
  - `/v1/models` käivitamisel tehtav seisundikontroll
  - Keskkonnamuutujatega seadistatav mudeliregister (`GENERAL_MODEL`, `REASONING_MODEL`, `CODE_MODEL`, `TOOL_REGISTRY` JSON)
- Nõudeid uuendati: `Module08/requirements.txt` sisaldab nüüd `openai` (kõrval `requests`, `chainlit`)
- Chainliti näite juhiseid täpsustati ja lisati tõrkeotsing; impordi lahendamine toimub tööruumi seadete kaudu

### Parandati
- Lahendati impordiprobleemid:
  - Suunaja ei sõltu enam olematust `utils` moodulist; funktsioonid on lisatud otse koodi
  - Koordinaator kasutab suhtelist importi (`from .specialists import ...`) ja käivitatakse mooduli tee kaudu
  - VS Code'i/Pylance'i konfiguratsioon, et lahendada `chainlit` ja paketi impordid
- Parandati väike kirjaviga failis `STUDY_GUIDE.md` ja lisati mooduli 08 katvus

### Eemaldati
- Kustutati kasutamata `Module08/infra/obs.py` ja eemaldati tühi `infra/` kataloog; jälgitavuse mustrid jäeti dokumentatsioonis alles valikulistena

### Teisaldati
- Mooduli 08 demod koondati asukohta `Module08/samples` sessiooninumbritega kaustadesse
  - Chainliti rakendus teisaldati asukohta `samples/04`
  - Agendid teisaldati asukohta `samples/05` ja lisati `__init__.py` failid paketi lahendamiseks

### Dokumentatsioon
- Mooduli 08 sessioonide dokumentatsiooni ja kõigi näidiste README-failide sisu täiendati Microsoft Learn'i ja usaldusväärsete tarnijate viidetega
- `Module08/README.md` uuendati näidete ülevaate, suunaja konfiguratsiooni ja valideerimisnõuannetega
- `Module07/README.md` Windowsi Foundry Locali jaotis kontrolliti Learn'i dokumentatsiooni põhjal üle
- `STUDY_GUIDE.md` uuendati:
  - Moodul 08 lisati ülevaatesse, ajakavadesse ja edenemise jälgijasse
  - Lisati põhjalik viidete jaotis (Foundry Local, Azure AI, Olive, ONNX Runtime, OpenVINO, MLX, Llama.cpp, vLLM, Ollama, AI Toolkit, Windows ML)

---

## Ajalooline (kokkuvõte)
- Kursuse ülesehitus ja moodulid pandi paika (Moodulid 01–07)
- Sisu järkjärguline kaasajastamine, vormingu ühtlustamine ja juhtumiuuringute lisamine
- Optimeerimisraamistike käsitlust laiendati (Llama.cpp, Olive, OpenVINO, Apple MLX)

## Väljalaskmata / Mahajäämus (ettepanekud)
- Valikulised näidispõhised suitsutestid Foundry Locali saadavuse valideerimiseks
- Vaadata tõlked üle, et mudeliviited oleksid kooskõlas (nt `phi-4-mini`) vajaduse korral
- Lisada minimaalne pyrighti konfiguratsioon, kui meeskonnad eelistavad kogu tööruumi ranget tüübikontrolli

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->