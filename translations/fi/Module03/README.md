# Luku 03: Pienten kielimallien käyttöönotto (SLM:t)

Tässä kattavassa luvussa tarkastellaan pienten kielimallien koko elinkaarta (SLM:ien) käyttöönotossa: mukana ovat teoreettiset perusteet, käytännön toteutusstrategiat ja tuotantovalmiit kontitettuihin ympäristöihin perustuvat ratkaisut. Luku jakautuu kolmeen etenevään osioon, jotka johdattavat lukijan peruskäsitteistä edistyneisiin käyttöönottoskenaarioihin.

## Luvun rakenne ja oppimispolku

### **[Osio 1: SLM:ien edistynyt oppiminen – perusteet ja optimointi](./01.SLMAdvancedLearning.md)**
Ensimmäisessä osiossa luodaan teoreettinen perusta pienten kielimallien ja niiden strategisen merkityksen ymmärtämiselle reunalaskennan tekoälysovelluksissa. Osiossa käsitellään seuraavia aiheita:

- **Parametrien luokittelukehys**: SLM-luokkien yksityiskohtainen tarkastelu mikro-SLM:istä (100 miljoonaa–1,4 miljardia parametria) keskikokoisiin SLM:iin (14–30 miljardia parametria), keskittyen erityisesti Phi-4-mini-3.8B-, Qwen3-sarjan ja Google Gemma3 -malleihin sekä kunkin malliluokan laitteistovaatimuksiin ja muistinkulutuksen analysointiin
- **Edistyneet optimointitekniikat**: Kattava katsaus kvantisointimenetelmiin, joissa käytetään Llama.cpp-, Microsoft Olive- ja Apple MLX -kehyksiä. Mukana on myös huippuluokan BitNETin 1-bittinen kvantisointi sekä käytännön koodiesimerkkejä kvantisointiputkista ja vertailutestien tuloksista
- **Mallien hankintastrategiat**: Perusteellinen analyysi Hugging Face -ekosysteemistä ja Azure AI Foundry Model Catalogista yritystason SLM-käyttöönottoa varten sekä koodiesimerkkejä mallien ohjelmalliseen lataamiseen, validointiin ja formaattimuunnoksiin
- **Kehittäjien ohjelmointirajapinnat**: Koodiesimerkkejä Pythonilla, C++:lla ja C:llä# joista käy ilmi, miten malleja ladataan, päättelyä suoritetaan ja malleja integroidaan suosittuihin kehyksiin, kuten PyTorchiin, TensorFlow’hun ja ONNX Runtimeen

Tässä perustavassa osiossa painotetaan toiminnan tehokkuuden, käyttöönoton joustavuuden ja kustannustehokkuuden tasapainoa, jonka ansiosta SLM:t soveltuvat erinomaisesti reunalaskennan skenaarioihin. Mukana on käytännön koodiesimerkkejä, joita kehittäjät voivat ottaa suoraan käyttöön projekteissaan.

### **[Osio 2: Käyttöönotto paikallisessa ympäristössä – yksityisyys etusijalla](./02.DeployingSLMinLocalEnv.md)**
Toisessa osiossa siirrytään teoriasta käytännön toteutukseen ja keskitytään paikallisen käyttöönoton strategioihin, joissa tietojen hallinta ja toiminnan riippumattomuus ovat etusijalla. Keskeisiä aiheita ovat:

- **Ollama – yleiskäyttöinen alusta**: Kattava katsaus eri alustojen väliseen käyttöönottoon. Painopisteenä ovat kehittäjäystävälliset työnkulut, mallien elinkaaren hallinta ja mukauttaminen Modelfiles-tiedostojen avulla. Mukana on täydellisiä REST API -integraatioesimerkkejä ja CLI-automaatioskriptejä
- **Microsoft Foundry Local**: Yritystason käyttöönottoratkaisut, joissa hyödynnetään ONNX-optimointia, Windows ML -integraatiota ja kattavia suojausominaisuuksia sekä C# - ja Python-koodiesimerkkejä sovellusten natiiviin integrointiin
- **Vertaileva analyysi**: Yksityiskohtainen vertailu kehyksistä, niiden teknisestä arkkitehtuurista ja suorituskykyominaisuuksista sekä ohjeet optimointiin eri käyttötapauksissa. Mukana on vertailutestikoodia päättelyn nopeuden ja muistinkäytön arviointiin eri laitteistoilla
- **API-integraatio**: Esimerkkisovelluksia, jotka havainnollistavat verkkopalveluiden, keskustelusovellusten ja tietojenkäsittelyputkien rakentamista paikallisten SLM-käyttöönottojen avulla. Mukana on koodiesimerkkejä Node.js:llä ja Python Flaskilla/sekä FastAPIlla ja ASP.NET Corella
- **Testauskehykset**: Automaattiset testausmenetelmät mallien laadunvarmistukseen, mukaan lukien SLM-toteutusten yksikkö- ja integraatiotestiesimerkit

Tässä osiossa annetaan käytännön ohjeita organisaatioille, jotka haluavat toteuttaa yksityisyyttä suojaavia tekoälyratkaisuja ja säilyttää samalla täyden hallinnan käyttöympäristöönsä. Mukana on valmiita koodiesimerkkejä, joita kehittäjät voivat mukauttaa omiin tarpeisiinsa.

### **[Osio 3: Kontitettu käyttöönotto pilvessä – tuotantomittakaavan ratkaisut](./03.DeployingSLMinCloud.md)**
Viimeisessä osiossa esitellään edistyneitä kontitettuja käyttöönottostrategioita, joiden keskeisenä tapaustutkimuksena on Microsoftin Phi-4-mini-instruct. Osiossa käsitellään seuraavia aiheita:

- **vLLM-käyttöönotto**: Suorituskykyinen päättelyn optimointi OpenAI-yhteensopivilla ohjelmointirajapinnoilla, edistyneellä GPU-kiihdytyksellä ja tuotantotason määrityksillä. Mukana ovat täydelliset Dockerfile-tiedostot, Kubernetes-manifestit ja suorituskyvyn viritysparametrit
- **Ollama-konttien orkestrointi**: Yksinkertaistetut käyttöönottotyönkulut Docker Composella, mallien optimointivariaatiot ja verkkokäyttöliittymän integrointi sekä CI/- ja CD-putkien esimerkit automaattista käyttöönottoa ja testausta varten
- **ONNX Runtime -toteutus**: Reunalaitteille optimoitu käyttöönotto, jossa käsitellään kattavasti mallien muuntamista, kvantisointistrategioita ja alustojen välistä yhteensopivuutta. Mukana on yksityiskohtaisia koodiesimerkkejä mallien optimointiin ja käyttöönottoon
- **Valvonta ja havainnoitavuus**: Prometheuksen käyttöönotto/Grafana-koontinäytöt SLM:ien suorituskyvyn valvontaan tarkoitetuilla mukautetuilla mittareilla sekä hälytysmääritykset ja lokien koostaminen
- **Kuormantasaus ja skaalautuvuus**: Käytännön esimerkkejä vaaka- ja pystysuuntaisista skaalausstrategioista sekä automaattisesta skaalauksesta, jonka määritykset perustuvat suorittimen/ja GPU:n käyttöasteeseen sekä pyyntökuvioihin
- **Suojauksen vahvistaminen**: Konttien suojauksen parhaat käytännöt, mukaan lukien käyttöoikeuksien rajoittaminen, verkkokäytännöt sekä API-avainten ja mallien käyttöoikeustunnusten salaisuuksien hallinta

Kukin käyttöönottotapa esitellään täydellisten määritysesimerkkien, testausmenettelyjen, tuotantovalmiuden tarkistuslistojen ja infrastruktuurin koodina hallintaan tarkoitettujen mallipohjien avulla. Kehittäjät voivat ottaa ne suoraan käyttöön omissa käyttöönottotyönkuluissaan.

## Keskeiset oppimistulokset

Luvun suoritettuaan lukija hallitsee seuraavat asiat:

1. **Strateginen mallien valinta**: Parametrirajojen ymmärtäminen ja sopivien SLM:ien valinta resurssirajoitteiden ja suorituskykyvaatimusten perusteella
2. **Optimoinnin hallinta**: Edistyneiden kvantisointitekniikoiden toteuttaminen eri kehyksissä, jotta suorituskyvyn ja tehokkuuden tasapaino olisi mahdollisimman hyvä
3. **Joustava käyttöönotto**: Valinta paikallisten, yksityisyyttä painottavien ratkaisujen ja skaalautuvien kontitettujen käyttöönottojen välillä organisaation tarpeiden perusteella
4. **Tuotantovalmius**: Valvonta-, suojaus- ja skaalausjärjestelmien määrittäminen yritystason SLM-käyttöönottoja varten

## Käytännönläheisyys ja tosielämän sovellukset

Luku on kauttaaltaan vahvasti käytännönläheinen ja sisältää muun muassa seuraavaa:

- **Käytännön esimerkit**: Täydelliset määritystiedostot, API-testauksen menettelyt ja käyttöönottoskriptit
- **Suorituskyvyn vertailutestaus**: Yksityiskohtaiset vertailut päättelyn nopeudesta, muistinkäytöstä ja resurssivaatimuksista
- **Tietoturvanäkökohdat**: Yritystason tietoturvakäytännöt, vaatimustenmukaisuuskehykset ja tietosuojastrategiat
- **Parhaat käytännöt**: Tuotannossa hyväksi todetut ohjeet valvontaan, skaalaukseen ja ylläpitoon

## Katse tulevaisuuteen

Luvun päätteeksi tarkastellaan tulevaisuuteen suuntautuvia näkemyksiä nousevista suuntauksista, kuten seuraavista:

- Edistyneet malliarkkitehtuurit, joiden tehokkuussuhde on entistä parempi
- Syvempi laitteistointegraatio erikoistuneiden tekoälykiihdyttimien kanssa
- Ekosysteemin kehitys kohti standardointia ja yhteentoimivuutta
- Yksityisyyden ja vaatimustenmukaisuuden tarpeiden vauhdittamat yritysten omaksumiskäytännöt

Tämä kattava lähestymistapa varmistaa, että lukijoilla on hyvät valmiudet vastata sekä nykyisiin SLM-käyttöönoton haasteisiin että tulevaan teknologiseen kehitykseen ja tehdä tietoon perustuvia päätöksiä, jotka vastaavat heidän organisaatioidensa tarpeita ja rajoitteita.

Luku toimii sekä käytännön oppaana välittömään käyttöönottoon että strategisena resurssina tekoälyn pitkän aikavälin käyttöönottosuunnitteluun. Siinä korostetaan kyvykkyyden, tehokkuuden ja toiminnan erinomaisuuden kriittistä tasapainoa, joka on onnistuneiden SLM-käyttöönottojen perusta.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->