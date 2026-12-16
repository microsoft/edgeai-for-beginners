# Muutosloki

Kaikki EdgeAI for Beginners -projektin merkittävät muutokset dokumentoidaan täällä. Projektissa käytetään päivämääräkohtaisia merkintöjä ja Keep a Changelog -tyyliä (Lisätty, Muutettu, Korjattu, Poistettu, Dokumentaatio, Siirretty).

## 2026-12-13

### Muutettu
- Siirrettiin Azure-pilviesimerkit päivätystä `2024-08-01-preview` päätepisteestä yleisesti saatavilla olevaan Microsoft Foundry Models v1 -ohjelmointirajapintaan osoitteessa `/openai/v1/`.
- Päivitettiin Python OpenAI SDK:n vähimmäisversioksi 3.68.0 kurssin vaatimuksissa ja asennusesimerkeissä.
- Dokumentoitiin, että Foundry Local on GA-tuote, vaikka sen nykyinen Python SDK -paketti on edelleen Alpha-versio PyPI:ssä ja sen CLI on edelleen Preview-versio; kurssilla säilytetään uusimman Python-paketin versiorajaus, koska GA-tason Python SDK -julkaisua ei ole vahvistettu.
- Workshop-riippuvuuksien versiot päivitettiin uusimpiin julkaisuihin, jotka tukevat kurssin Python 3.11 -vähimmäisversiota: datasets 5.2.0, NumPy 2.4.6, pandas 3.1.2, scikit-learn 1.9.1 ja Rich 15.0.0. NumPy 2.5 ja scikit-learn 1.10 edellyttävät Python 3.12:ta.
- Päivitettiin Module08:n `requests` versioksi 2.34.2.
- Workshopin session 2 RAGAS-esimerkki ja muistikirja siirrettiin pois vanhentuneista `ragas.metrics` instansseista ja `evaluate()` kutsusta käyttämään `ragas.metrics.collections` -toimintoa ja `llm_factory`.
- Module08:n näytteen 10 LangChain- ja Semantic Kernel -esimerkit päivitettiin käyttämään LangChain 1.x:ää `create_agent` ja Semantic Kernelin `async_client` sekä avainsana `kernel.invoke` -argumentteja, ja vastaavien vähimmäisversioiden vaatimuksia nostettiin.

### Poistettu
- Module08:n näytteistä 09 ja 10 poistettiin vanhentunut `asyncio` PyPI-backport; `asyncio` toimitetaan Pythonin mukana.
- Module08:n näytteestä 10 poistettiin käyttämätön `langchain-community` -riippuvuus.

## 2026-12-12

### Muutettu
- Foundry Local CLI -esimerkit päivitettiin käyttämään nykyisiä `foundry run`, `foundry server`, ja mallin/välimuistikomentoja.
- Täsmennettiin, että Foundry Local määrittää dynaamisen portin ja että näytteissä tulee käyttää päätepistettä, jonka `foundry server status`.
- Poistettiin kurssin kokona kestoa ja Phi Silican suorituskykyä koskevat perusteettomat väitteet.
- Gemma- ja Qwen-ohjeistus päivitettiin erottamaan saatavilla olevat mallipainot lisenssiehdoista sekä viittaamaan ajantasaisiin mallikortteihin.

### Korjattu
- Korjattiin Workshopin validointiskriptin tuontien vastaavuuden tarkistus ja Python-syntaksivirhe.
- Workshopin smoke-testaaja päivitettiin suorittamaan näytteet moduuleina ja käyttämään nykyisiä Foundry Local -tilakomentoja.
- Markdown CLI -lintterin sallimaa tuettujen komentojen joukkoa laajennettiin käsittämään `foundry model info`, `download`, sekä `unload` komennot; niiden englanninkieliset esimerkit palautettiin ja lisättiin regressiotestit.
- Module08:n chat-näytteen Chainlit-riippuvuus päivitettiin nykyiseen korjattuun julkaisuun.

## 2025-10-30

### Lisätty – Module06:n AI Agents -kokonaisuuden kattava parannus
- **Microsoft Agent Framework -integraatio** (`Module06/01.IntroduceAgent.md`):
  - Kattava osio Microsoft Agent Frameworkista tuotantovalmiiden agenttien kehittämiseen
  - Yksityiskohtaiset integraatiomallit Foundry Localin kanssa reunalaskentaan
  - Moniagenttisen orkestroinnin esimerkkejä erikoistuneilla SLM-malleilla
  - Yrityskäyttöönoton mallit resurssienhallinnalla ja valvonnalla
  - Reuna-alueiden agenttijärjestelmien tietoturva- ja vaatimustenmukaisuusominaisuudet
  - Käytännön toteutusesimerkkejä (vähittäiskauppa, terveydenhuolto, asiakaspalvelu)

- **Tuotantokäyttöön tarkoitettujen SLM-agenttien käyttöönottostrategiat**:
  - **Foundry Local**: Kattava yritystason reunatekoälyn suoritusympäristön dokumentaatio, joka kattaa asennuksen, määrityksen ja tuotantokäytännöt
  - **Ollama**: Parannettu yhteisölähtöinen käyttöönotto kattavalla valvonnalla ja mallien hallinnalla
  - **VLLM**: Tehokas päättelymoottori edistyneillä optimointitekniikoilla ja yritysominaisuuksilla
  - Tuotantokäyttöönoton tarkistuslistat ja vertailutaulukot kaikille kolmelle alustalle

- **Reunalle optimoitujen SLM-kehysten parannukset**:
  - **ONNX Runtime**: Uusi kattava osio SLM-agenttien alustariippumattomasta käyttöönotosta
  - Yleiset käyttöönottomallit Windowsissa, Linuxissa, macOS:ssä, iOS:ssä ja Androidissa
  - Laitteistokiihdytyksen vaihtoehdot (CPU, GPU, NPU) automaattisella tunnistuksella
  - Tuotantovalmiit ominaisuudet ja agenteille suunnatut optimoinnit
  - Kattavat toteutusesimerkit Microsoft Agent Framework -integraatiolla

- **Viitteet ja lisälukemisto**:
  - Kattava resurssikirjasto, jossa on yli 100 luotettavaa lähdettä
  - Keskeiset tutkimusjulkaisut tekoälyagenteista ja pienistä kielimalleista
  - Kaikkien merkittävien kehysten ja työkalujen virallinen dokumentaatio
  - Toimialaraportit, markkina-analyysit ja tekniset vertailutestit
  - Oppimateriaalit, konferenssit ja yhteisöfoorumit
  - Standardit, määritykset ja vaatimustenmukaisuuskehykset

### Muutettu – Module06:n sisällön ajantasaistaminen
- **Parannetut oppimistavoitteet**: Lisättiin Microsoft Agent Frameworkin hallinta ja reunalaskennan käyttöönottovalmiudet
- **Tuotantopainotus**: Siirryttiin käsitteellisistä ohjeista toteutusvalmiisiin ohjeisiin ja tuotantoesimerkkeihin
- **Koodiesimerkit**: Kaikki esimerkit päivitettiin käyttämään moderneja SDK-malleja ja parhaita käytäntöjä
- **Arkkitehtuurimallit**: Lisättiin hierarkkisia agenttiarkkitehtuureja sekä reunalaskennan ja pilven välistä koordinointia
- **Suorituskyvyn optimointi**: Parannettiin resurssienhallinnalla ja automaattisen skaalauksen suosituksilla

### Dokumentaatio – Module06:n rakenteen parannukset
- **Agent Frameworkin kattava käsittely**: Peruskäsitteistä yrityskäyttöönottoon
- **Tuotantokäyttöönoton strategiat**: Kattavat oppaat Foundry Localille, Ollamalle ja VLLM:lle
- **Alustojen välinen optimointi**: Lisättiin ONNX Runtime yleiskäyttöistä käyttöönottoa varten
- **Resurssikirjasto**: Laajat viitteet jatko-opiskeluun ja toteutukseen

### Lisätty – Module06:n Model Context Protocol (MCP) dokumentaation päivitys
- **MCP-esittelyn uudistaminen** (`Module06/03.IntroduceMCP.md`):
  - Päivitettiin uusimpien MCP-määritysten mukaiseksi osoitteesta modelcontextprotocol.io (versio 2025-06-18)
  - Lisättiin virallinen USB-C-vertaus standardoiduille tekoälysovellusten yhteyksille
  - Arkkitehtuuriosio päivitettiin viralliseen kaksikerroksiseen rakenteeseen (Datakerros + siirtokerros)
  - Ydintoimintojen dokumentaatiota laajennettiin palvelimen perustoiminnoilla (Työkalut, resurssit, kehotteet) ja asiakkaan perustoiminnoilla (Näytteistys, tiedonkeruu, lokitus)

- **Kattavat MCP-viitteet ja -resurssit**:
  - Lisättiin **MCP for Beginners** -linkki (https://aka.ms/mcp-for-beginners) 
  - Virallinen MCP-dokumentaatio ja määritykset (modelcontextprotocol.io)
  - Kehitysresurssit, kuten MCP Inspector ja viitetoteutukset
  - Tekniset standardit (JSON-RPC 2.0, JSON Schema, OpenAPI, Server-Sent Events)


### Lisätty – Module04:n Qualcomm QNN -integraatio
- **Uusi osio 7: Qualcomm QNN Optimization Suite** (`Module04/05.QualcommQNN.md`):
  - Kattava yli 400-rivinen opas, joka käsittelee Qualcommin yhtenäistä tekoälyn päättelykehystä
  - Heterogeenisen laskennan yksityiskohtainen käsittely (Hexagon NPU, Adreno GPU, Kryo CPU)
  - Snapdragon-alustoille suunnattu laitteistotietoinen optimointi älykkäällä työkuormien jaolla
  - Edistyneet kvantisointitekniikat (INT8, INT16, sekatarkkuus) mobiilikäyttöönottoon
  - Virrankulutusta säästävä päättelyn optimointi akkukäyttöisille laitteille ja reaaliaikaisiin sovelluksiin
  - Kattava asennusopas, joka sisältää QNN SDK:n määrityksen ja ympäristön asetukset
  - Käytännön esimerkkejä: PyTorch-muunnos QNN:ksi, usean taustajärjestelmän optimointi, kontekstibinäärin luonti
  - Edistyneet käyttötavat: mukautettu taustajärjestelmän määritys, dynaaminen kvantisointi, suorituskyvyn profilointi
  - Kattava vianmääritysosio ja yhteisöresurssit

- **Module04:n rakennetta parannettiin**:
  - README.md päivitettiin sisältämään 7 etenevää osiota (aiemmin 6)
  - Qualcomm QNN lisättiin suorituskyvyn vertailutaulukkoon (5–15-kertainen nopeuden parannus, 50–80 % vähemmän muistia)
  - Kattavat oppimistulokset mobiilin tekoälyn käyttöönotosta ja virrankulutuksen optimoinnista

### Muutettu – Module04:n dokumentaatiopäivitykset
- **Microsoft Olive -dokumentaation parannus** (`Module04/03.MicrosoftOlive.md`):
  - Lisättiin kattava ”Olive Recipes Repository” -osio, joka käsittelee yli 100 valmista optimointireseptiä
  - Tuettujen malliperheiden yksityiskohtainen käsittely (Phi, Llama, Qwen, Gemma, Mistral, DeepSeek)
  - Käytännön esimerkkejä reseptien mukauttamisesta ja yhteisön osallistumisesta
  - Täydennettiin suorituskyvyn vertailutesteillä ja integraatio-ohjeilla

- **Module04:n osioiden järjestystä muutettiin**:
  - Apple MLX siirrettiin osioon 5 (oli osio 6)
  - Työnkulun synteesi siirrettiin osioon 6 (oli osio 7)  
  - Qualcomm QNN sijoitettiin osioksi 7 (erikoistunut mobiili-/ja reunalaskentapainotus)
  - Kaikki tiedostoviittaukset ja navigointilinkit päivitettiin vastaavasti

### Korjattu – Workshop-näytteiden validointi
- **chat_bootstrap.py-validointi ja korjaus**:
  - Korjattiin virheellinen import-lause (`util.util.workshop_utils` → `util.workshop_utils`)
  - Luotiin puuttuva `__init__.py` util-pakettiin Python-moduulin oikean resoluution varmistamiseksi
  - Asennettiin tarvittavat riippuvuudet (openai, foundry-local-sdk) conda-ympäristöön
  - Näytteen suoritus validoitiin onnistuneesti sekä oletus- että mukautetuilla kehotteilla
  - Vahvistettiin integraatio Foundry Local -palvelun ja mallin latauksen kanssa (phi-4-mini CUDA-optimoinnilla)

### Dokumentaatio – kattavien oppaiden päivitykset
- **Module04 README.md:n täydellinen uudelleenjärjestely**:
  - Qualcomm QNN lisättiin merkittäväksi optimointikehykseksi OpenVINO:n, Oliven ja MLX:n rinnalle
  - Luvun oppimistuloksiin lisättiin mobiilin tekoälyn käyttöönotto ja virrankulutuksen optimointi
  - Suorituskyvyn vertailutaulukkoa täydennettiin QNN-mittareilla ja mobiili-/reunalaskennan käyttötapauksilla
  - Säilytettiin looginen eteneminen yritysratkaisuista alustakohtaisiin optimointeihin

- **Ristiviittaukset ja navigointi**:
  - Kaikki sisäiset linkit ja tiedostoviittaukset päivitettiin uusia osionumeroita varten
  - Työnkulun synteesin kuvausta laajennettiin kattamaan mobiili-, työpöytä- ja pilviympäristöt
  - Lisättiin kattavat resurssilinkit Qualcommin kehittäjäekosysteemiin

## 2025-10-08

### Lisätty – Workshopin kattava päivitys
- **Workshop README.md kirjoitettiin kokonaan uudelleen**:
  - Lisättiin kattava johdanto, jossa selitetään Edge AI:n hyödyt (tietosuoja, suorituskyky, kustannukset)
  - Luotiin 6 keskeistä oppimistavoitetta yksityiskohtaisine osaamisalueineen
  - Lisättiin oppimistulostaulukko, jossa on tuotokset ja osaamismatriisi
  - Lisättiin alan tarpeisiin soveltuvat, työelämävalmiuksia kehittävät taidot
  - Lisättiin pika-aloitusopas, jossa on edellytykset ja kolmivaiheiset käyttöönotto-ohjeet
  - Luotiin resurssitaulukot Python-näytteille (8 tiedostoa suoritusajoilla)
  - Lisättiin Jupyter-muistikirjojen taulukko (8 muistikirjaa vaikeustasoineen)
  - Luotiin dokumentaatiotaulukko (7 keskeistä dokumenttia ja ohjeet niiden käyttöön)
  - Lisättiin oppimispolkusuositukset eri taitotasoille

- **Workshopin validointi- ja testausinfrastruktuuri**:
  - Luotiin `scripts/validate_samples.py` - kattava validointityökalu syntaksin, tuontien ja parhaiden käytäntöjen tarkistamiseen
  - Luotiin `scripts/test_samples.py` - kaikkien Python-näytteiden smoke-testien suorittaja
  - Validointidokumentaatio lisättiin tiedostoon `scripts/README.md`

- **Kattava dokumentaatio**:
  - Luotiin `SAMPLES_UPDATE_SUMMARY.md` - yli 400-rivinen yksityiskohtainen opas, joka käsittelee kaikkia parannuksia
  - Luotiin `UPDATE_COMPLETE.md` - päivityksen valmistumista koskeva tiivistelmä johdolle
  - Luotiin `QUICK_REFERENCE.md` - Workshopin pikaopas

### Muutettu – Workshopin Python-näytteiden nykyaikaistaminen
- **Kaikki 8 Python-näytettä päivitettiin parhaiden käytäntöjen mukaisiksi**:
  - Virheenkäsittelyä parannettiin try-except-lohkoilla kaikkien I/O-/operaatioiden ympärillä
  - Lisättiin tyyppivihjeet ja kattavat dokumenttimerkkijonot
  - Toteutettiin yhdenmukainen [INFO]/[ERROR]/[RESULT] lokituskäytäntö
  - Valinnaiset tuonnit suojattiin asennusohjeilla
  - Käyttäjälle annettavaa palautetta parannettiin kaikissa näytteissä

- **session01/chat_bootstrap.py**:
  - Asiakkaan alustus parannettiin kattavilla virheilmoituksilla
  - Virheenkäsittelyä suoratoistossa parannettiin lohkojen validoinnilla
  - Poikkeusten käsittelyä parannettiin palvelun saatavuusongelmien varalta

- **session02/rag_pipeline.py**:
  - sentence-transformers-tuonnille lisättiin tarkistukset ja asennusohjeet
  - Virheenkäsittelyä parannettiin upotus- ja generointitoiminnoissa
  - Tulosteen muotoilua parannettiin rakenteisilla tuloksilla

- **session02/rag_eval_ragas.py**:
  - Valinnaiset tuonnit suojattiin (ragas, datasets) käyttäjäystävällisillä virheilmoituksilla
  - Arviointimittareille lisättiin virheenkäsittely
  - Arviointitulosten tulosteen muotoilua parannettiin

- **session03/benchmark_oss_models.py**:
  - Toteutettiin hallittu toiminnan heikentäminen (jatkaa mallivirheistä huolimatta)
  - Lisättiin yksityiskohtainen edistymisen raportointi ja mallikohtainen virheenkäsittely
  - Tilastojen laskentaa parannettiin kattavalla virheistä palautumisella

- **session04/model_compare.py**:
  - Lisättiin tyyppivihjeet (Tuple-palautustyypit)
  - Tulosteen muotoilua parannettiin rakenteisilla JSON-tuloksilla
  - Toteutettiin mallikohtainen virheenkäsittely ja palautuminen

- **session05/agents_orchestrator.py**:
  - Agent.act-toimintoa parannettiin() kattavilla dokumenttimerkkijonoilla
  - Putken virheenkäsittelyyn lisättiin vaiheittainen lokitus
  - Muistinhallintaa ja tilan seurantaa parannettiin

- **session06/models_router.py**:
  - Kaikkien reitityskomponenttien funktiodokumentaatiota parannettiin
  - route() -funktioon lisättiin yksityiskohtainen lokitus
  - Testitulosteita parannettiin rakenteisilla tuloksilla

- **session06/models_pipeline.py**:
  - Chatille lisättiin virheenkäsittely() apufunktio
  - Putkea parannettiin() vaihekohtaisella lokituksella ja edistymisen raportoinnilla
  - main() -funktiota parannettiin kattavalla virheistä palautumisella

### Dokumentaatio – Workshopin dokumentaation parannukset
- Päivitettiin README.md:n pääsivu lisäämällä Workshop-osio, jossa esitellään käytännönläheinen oppimispolku
- Täydennettiin STUDY_GUIDE.md:tä kattavalla Workshop-osiolla, joka sisältää:
  - Oppimistavoitteet ja opiskelun painopistealueet
  - Itsearviointikysymykset
  - Käytännön harjoitukset aika-arvioineen
  - Ajankäytön suunnittelu intensiiviseen ja osa-aikaiseen opiskeluun
  - Workshop lisättiin edistymisen seurannan mallipohjaan
- Ajankäyttöopasta päivitettiin 20 tunnista 30 tuntiin (Workshop mukaan lukien)
- README-tiedostoon lisättiin Workshop-näytteiden kuvaukset ja oppimistulokset

### Korjattu
- Workshop-näytteiden epäyhtenäiset virheenkäsittelykäytännöt yhdenmukaistettiin
- Valinnaisten riippuvuuksien tuontivirheet korjattiin asianmukaisilla tarkistuksilla
- Kriittisistä funktioista puuttuneet tyyppivihjeet lisättiin
- Virhetilanteissa annettavan käyttäjäpalautteen puutteet korjattiin
- Validointiongelmat korjattiin kattavalla testausinfrastruktuurilla

---

## 2025-09-23

### Muutettu – moduulin 08 laajamittainen modernisointi
- **Kattava yhdenmukaistaminen Microsoft Foundry-Local -repositorioiden käytäntöjen kanssa**
  - Kaikki koodiesimerkit päivitettiin käyttämään nykyaikaista `FoundryLocalManager` ja OpenAI SDK -integraatiota
  - Vanhentuneet manuaaliset `requests` kutsut korvattiin asianmukaisella SDK:n käytöllä
  - Toteutusmallit yhdenmukaistettiin virallisen Microsoft-dokumentaation ja esimerkkien kanssa

- **05.AIPoweredAgents.md-tiedoston modernisointi**:
  - Moniagenttior orkestrointi päivitettiin käyttämään nykyaikaisia SDK-malleja
  - Koordinaattorin toteutusta laajennettiin edistyneillä ominaisuuksilla (palautesilmukat, suorituskyvyn seuranta)
  - Lisättiin kattava virheenkäsittely ja palvelun kunnon tarkistus
  - Paikallisiin esimerkkeihin lisättiin asianmukaiset viittaukset (`samples/05/multi_agent_orchestration.ipynb`)
  - Funktiokutsuesimerkit päivitettiin käyttämään nykyaikaista `tools` parametria vanhentuneen sijaan `functions`
  - Lisättiin tuotantokäyttöön valmiita malleja, joissa on seuranta ja tilastojen keruu

- **06.ModelsAsTools.md-tiedoston täydellinen uudelleenkirjoitus**:
  - Perustyökalurekisteri korvattiin älykkäällä mallireitittimen toteutuksella
  - Lisättiin avainsanoihin perustuva mallin valinta eri tehtävätyypeille (yleinen, päättely, koodi, luova)
  - Integroitiin ympäristöön perustuva määritys joustavalla mallien kohdistuksella
  - Laajennettiin kattavalla palvelun kunnon valvonnalla ja virheenkäsittelyllä
  - Lisättiin tuotantoonvientimallit pyyntöjen seurannalla ja suorituskyvyn tarkkailulla
  - Yhdenmukaistettiin paikallisen toteutuksen kanssa tiedostossa `samples/06/router.py` ja `samples/06/model_router.ipynb`

- **Dokumentaation rakenteen parannukset**:
  - Lisättiin yleiskatsausosiot, joissa korostetaan modernisointia ja SDK-yhdenmukaisuutta
  - Luettavuutta parannettiin emojeilla ja selkeämmällä muotoilulla
  - Dokumentaatioon lisättiin asianmukaiset viittaukset paikallisiin esimerkkitiedostoihin
  - Lisättiin tuotantokäyttöön sopivia toteutusohjeita ja parhaita käytäntöjä

### Lisättiin
- Moduulin 08 tiedostoihin kattavat yleiskatsausosiot, joissa nostetaan esiin moderni SDK-integraatio
- Arkkitehtuurin kohokohdat, joissa esitellään edistyneitä ominaisuuksia (moniagenttijärjestelmät, älykäs reititys)
- Suorat viittaukset paikallisiin esimerkkitoteutuksiin käytännön kokeilua varten
- Tuotantoonviennin ohjeet sekä seuranta- ja virheenkäsittelymallit
- Interaktiiviset Jupyter-muistikirjaesimerkit edistyneillä ominaisuuksilla ja vertailutesteillä

### Korjattiin
- Dokumentaation ja todellisten esimerkkitoteutusten väliset yhdenmukaisuusongelmat
- Vanhentuneet SDK:n käyttötavat moduulissa 08
- Kattavan paikallisen esimerkkikirjaston puuttuvat viittaukset
- Epäjohdonmukaiset toteutustavat eri osioissa

---

## 2025-09-18

### Lisättiin
- Moduuli 08: Microsoft Foundry Local – täydellinen kehittäjän työkalupakki
  - Kuusi osiota: käyttöönotto, Azure AI Foundry -integraatio, avoimen lähdekoodin mallit, huippuluokan demot, agentit ja mallit työkaluina
  - Suoritettavat esimerkit kansiossa `Module08/samples/01`–`06` sekä Windowsin cmd-ohjeet
    - `01` REST-pikakeskustelu (`chat_quickstart.py`)
    - `02` SDK-pika-aloitus OpenAI:lla/Foundry Local- ja Azure OpenAI -tuki (`sdk_quickstart.py`)
    - `03` CLI-luettelointi ja vertailutesti (`list_and_bench.cmd`)
    - `04` Chainlit-demo (`app.py`)
    - `05` Moniagenttior orkestrointi (`python -m samples.05.agents.coordinator`)
    - `06` Mallit työkaluna -reititin (`router.py`)
- Azure OpenAI -tuki Session 2:n SDK-esimerkissä ympäristömuuttujamäärityksellä
- `.vscode/settings.json` osoittamaan kohteeseen `Module08/.venv` ja parantamaan Python-analyysin ratkaisua
- `.env` kanssa `PYTHONPATH` VS Coden vihje/Pylance-tietoisuus

### Muutettiin
- Oletusmalliksi vaihdettiin `phi-4-mini` kaikkialla moduulin 08 dokumentaatiossa ja esimerkeissä; jäljellä olevat `phi-3.5` maininnat poistettiin moduulista 08
- Reitittimen (`Module08/samples/06/router.py`) parannukset:
  - Päätepisteiden haku käyttäen `foundry service status` säännöllisten lausekkeiden jäsennystä
  - `/v1/models` käynnistyksen yhteydessä tehtävä kuntotarkistus
  - Ympäristömuuttujilla määritettävä mallirekisteri (`GENERAL_MODEL`, `REASONING_MODEL`, `CODE_MODEL`, `TOOL_REGISTRY` JSON)
- Vaatimukset päivitettiin: `Module08/requirements.txt` sisältää nyt `openai` (rinnalla `requests`, `chainlit`)
- Chainlit-esimerkin ohjeita selkeytettiin ja vianmääritystä lisättiin; tuontien ratkaiseminen työtilan asetusten avulla

### Korjattiin
- Tuontiongelmat ratkaistiin:
  - Reititin ei enää ole riippuvainen olemattomasta `utils` moduulista; funktiot on sisällytetty suoraan
  - Koordinaattori käyttää suhteellista tuontia (`from .specialists import ...`) ja se käynnistetään moduulipolun kautta
  - VS Coden/Pylance-määritys, jolla ratkaistaan `chainlit` ja pakettien tuonnit
- Korjattiin pieni kirjoitusvirhe tiedostossa `STUDY_GUIDE.md` ja lisättiin moduulin 08 kattavuus

### Poistettiin
- Poistettiin käyttämätön `Module08/infra/obs.py` ja tyhjä `infra/` hakemisto; havainnoitavuusmallit säilytettiin dokumentaatiossa valinnaisina

### Siirrettiin
- Moduulin 08 demot koottiin kansioon `Module08/samples` istuntokohtaisiin kansioihin
  - Chainlit-sovellus siirrettiin kansioon `samples/04`
  - Agentit siirrettiin kansioon `samples/05` ja lisättiin `__init__.py` tiedostot pakettien tuontien ratkaisemista varten

### Dokumentaatio
- Moduulin 08 istuntojen dokumentaatioon ja kaikkien esimerkkien README-tiedostoihin lisättiin Microsoft Learnin ja luotettavien toimittajien viitteitä
- `Module08/README.md` päivitettiin: siihen lisättiin esimerkkien yleiskatsaus, reitittimen määritys ja validointivinkkejä
- `Module07/README.md` Windowsin Foundry Local -osio tarkistettiin Learn-dokumentaation perusteella
- `STUDY_GUIDE.md` päivitettiin:
  - Moduuli 08 lisättiin yleiskatsaukseen, aikatauluihin ja edistymisen seurantaan
  - Lisättiin kattava Viitteet-osio (Foundry Local, Azure AI, Olive, ONNX Runtime, OpenVINO, MLX, Llama.cpp, vLLM, Ollama, AI Toolkit, Windows ML)

---

## Historiallinen (yhteenveto)
- Kurssin rakenne ja moduulit määritettiin (Moduulit 01–07)
- Sisällön iteratiivinen modernisointi, muotoilun yhdenmukaistaminen ja tapaustutkimusten lisääminen
- Optimointikehysten kattavuutta laajennettiin (Llama.cpp, Olive, OpenVINO, Apple MLX)

## Julkaisematon / Kehitysjono (ehdotukset)
- Valinnaiset näytekohtaiset savutestit Foundry Localin saatavuuden tarkistamiseen
- Tarkista käännökset malliviittausten yhdenmukaistamiseksi (esim. `phi-4-mini`) tarvittaessa
- Lisää minimaalinen pyright-määritys, jos tiimit haluavat tiukan tarkistuksen koko työtilassa

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->