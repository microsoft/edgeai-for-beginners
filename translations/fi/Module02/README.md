# Luku 02: Pienten kielimallien perusteet 

Tämä kattava perusteisiin keskittyvä luku tarjoaa olennaisen katsauksen pieniin kielimalleihin (SLM-malleihin), käsitellen teoreettisia periaatteita, käytännön toteutusstrategioita ja tuotantokäyttöön valmiita käyttöönoton ratkaisuja. Luku luo keskeisen tietopohjan nykyaikaisten tehokkaiden tekoälyarkkitehtuurien ymmärtämiselle ja niiden strategiselle käyttöönotolle erilaisissa laskentaympäristöissä.

## Luvun rakenne ja vaiheittaisen oppimisen viitekehys

### **[Osio 1: Microsoft Phi -malliperheen perusteet](./01.PhiFamily.md)**
Avausosiossa esitellään Microsoftin uraauurtava Phi-malliperhe ja osoitetaan, miten kompaktit ja tehokkaat mallit voivat saavuttaa huomattavan hyvän suorituskyvyn samalla, kun niiden laskentavaatimukset pysyvät huomattavasti pienempinä. Tässä perustavassa osiossa käsitellään seuraavia aiheita:

- **Suunnittelufilosofian kehitys**: Kattava katsaus Microsoftin Phi-malliperheen kehitykseen Phi-1:stä Phi-4:ään. Painopisteenä on mullistava ”oppikirjalaadun” koulutusmenetelmä ja päättelyajan skaalaus
- **Tehokkuus etusijalla -arkkitehtuuri**: Yksityiskohtainen analyysi parametrien tehokkuuden optimoinnista, multimodaalisista integrointiominaisuuksista sekä suorittimille, näytönohjaimille ja reunalaitteille tehdyistä laitekohtaisista optimoinneista
- **Erikoistuneet ominaisuudet**: Perusteellinen katsaus Phi-mallien muunnelmiin sekä erillinen esittely Phi Silicaan ja sitä tukevaan Windows API:in

Tässä osiossa tuodaan esiin perusperiaate: mallin tehokkuus ja suorituskyky voivat toteutua samanaikaisesti innovatiivisten koulutusmenetelmien ja arkkitehtuurin optimoinnin ansiosta.

### **[Osio 2: Qwen-malliperheen perusteet](./02.QwenFamily.md)**
Toisessa osiossa esitellään Alibaban Qwen-malliperhe ja sen saatavilla olevat painot. Tarkista tietyn mallimuunnelman lisenssi ennen sen käyttöä tai edelleenjakelua. Keskeisiä aihealueita ovat:

- **Malliperheen yleiskatsaus**: Johdatus valittuihin Qwen-sukupolviin ja niiden dokumentoituihin ominaisuuksiin
- **Edistynyt päättelyarkkitehtuuri**: Yksityiskohtainen katsaus Qwen3:n innovatiivisiin ”ajattelutilan” ominaisuuksiin, asiantuntijasekoite-toteutuksiin sekä koodaukseen erikoistuneisiin muunnelmiin (Qwen-Coder) ja matematiikkaan (Qwen-Math)
- **Skaalautuvat käyttöönottovaihtoehdot**: Perusteellinen analyysi parametrimääristä, jotka vaihtelevat 0,5 miljardista 235 miljardiin, ja mahdollistavat käyttöönoton niin mobiililaitteissa kuin yritysklustereissakin

Tässä osiossa painotetaan mallin valintaa ja käyttöönottovaihtoehtoja sekä sitä, että kunkin muunnelman mallikortti ja lisenssi on tärkeää tarkistaa.

### **[Osio 3: Gemma-malliperheen perusteet](./03.GemmaFamily.md)**
Kolmannessa osiossa esitellään Googlen Gemma-mallit, joiden painot ovat avoimesti saatavilla ja joita koskevat Googlen Gemma-ehdot. Osiossa käsitellään seuraavia aiheita:

- **Tutkimuslähtöinen innovaatio**: Kattava katsaus Gemma 3- ja Gemma 3n -arkkitehtuureihin, mukaan lukien uraauurtavat Per-Layer Embeddings (PLE) -tekniikka ja mobiililaitteet etusijalle asettavat optimointistrategiat
- **Multimodaalinen huippuosaaminen**: Yksityiskohtainen katsaus näkö- ja kielimallien integrointiin, äänenkäsittelyominaisuuksiin sekä kattavia tekoälykokemuksia mahdollistaviin funktiokutsutoimintoihin
- **Mobiililaitteille suunnitellut mallit**: Yleiskatsaus Gemma 3n -muunnelmiin ja muistutus ajonaikaisten ympäristöjen mukaisesti vaihtelevien muistivaatimusten tarkistamisesta

Tässä osiossa osoitetaan, miten huippututkimusta voidaan soveltaa käytännöllisiin ja helposti saatavilla oleviin tekoälyratkaisuihin, jotka mahdollistavat uudenlaisia sovelluksia.

### **[Osio 4: BitNET-malliperheen perusteet](./04.BitNETFamily.md)**
Neljännessä osiossa esitellään Microsoftin mullistava lähestymistapa 1-bittiseen kvantisointiin, joka edustaa erittäin tehokkaan tekoälyn käyttöönoton kärkeä. Tässä edistyneessä osiossa käsitellään seuraavia aiheita:

- **Mullistava kvantisointi**: Kattava katsaus 1,58-bittiseen kvantisointiin, jossa käytetään ternäärisiä painoja {-1, 0, +1}, mikä mahdollistaa 1,37–6,17-kertaisen nopeuden ja 55–82 % pienemmän energiankulutuksen
- **Optimoitu päättelykehys**: Yksityiskohtainen katsaus bitnet.cpp-toteutukseen, joka on saatavilla osoitteesta [https://github.com/microsoft/BitNet](https://github.com/microsoft/BitNet), erikoistuneisiin ytimiin ja eri alustojen optimointeihin, jotka tuottavat ennennäkemättömiä tehokkuusparannuksia
- **Kestävän tekoälyn edelläkävijyys**: Perusteellinen analyysi ympäristöhyödyistä, tekoälyn laajempaa saatavuutta edistävistä käyttöönottomahdollisuuksista ja äärimmäisen tehokkuuden mahdollistamista uusista sovellusskenaarioista

Tässä osiossa osoitetaan, miten mullistavat kvantisointitekniikat voivat parantaa tekoälyn tehokkuutta huomattavasti säilyttäen samalla kilpailukykyisen suorituskyvyn.

### **[Osio 5: Microsoft Mu -mallin perusteet](./05.mumodel.md)**
Viidennessä osiossa tarkastellaan Microsoftin uraauurtavaa Mu-mallia, joka on suunniteltu erityisesti käytettäväksi Windows-laitteissa. Tässä erikoistuneessa osiossa käsitellään seuraavia aiheita:

- **Laite ensisijaisena arkkitehtuurina**: Kattava katsaus Microsoftin erikoistuneeseen laitteessa toimivaan malliin, joka on sisäänrakennettu Windows 11 -laitteisiin
- **Järjestelmäintegraatio**: Yksityiskohtainen analyysi syvästä Windows 11 -integraatiosta ja siitä, miten tekoäly voi parantaa järjestelmän toimintoja natiivin toteutuksen avulla
- **Yksityisyyttä suojaava suunnittelu**: Perusteellinen katsaus offline-toimintaan, paikalliseen käsittelyyn ja yksityisyyden etusijalle asettavaan arkkitehtuuriin, joka pitää käyttäjätiedot laitteessa

Tässä osiossa esitellään Phi Silica Windows-kehitystä varten. Saatavuus ja kiihdytys riippuvat tuetusta Windows-versiosta ja laitteesta. Tarkista virallinen dokumentaatio ennen käyttöönottokohteen valintaa.

### **[Osio 6: Phi Silican perusteet](./06.phisilica.md)**
Päätösosiossa esitellään Microsoftin Phi Silica, tuetuissa laitteissa Windows AI API -rajapintojen kautta saatavilla oleva laitteessa toimiva malli. Osiossa käsitellään seuraavia aiheita:

- **Laitetuki**: Näin tarkistat Windowsin ja laitteiston ajantasaiset vaatimukset
- **Suorituskyky**: Miksi mittaustulokset riippuvat laitteesta, kuormituksesta sekä siitä, käytetäänkö päättelyyn NPU:ta vai GPU:ta
- **Integrointi kehittäjille**: Linkit tuettuun Windows AI API -rajapintaan ja sen ajantasaisiin esimerkkeihin

Tässä osiossa viitataan ajantasaiseen Windows-dokumentaatioon sen sijaan, että oletettaisiin nopeuden, virrankulutuksen tai API-rajapinnan olevan pysyvä.

## Kattavat oppimistavoitteet

Tämän perustavan luvun suoritettuaan lukija hallitsee seuraavat asiat:

1. **Arkkitehtuurin ymmärtäminen**: Syvällinen ymmärrys erilaisten SLM-mallien suunnittelufilosofioista ja niiden vaikutuksista käyttöönottoskenaarioihin
2. **Suorituskyvyn ja tehokkuuden tasapaino**: Strateginen päätöksentekokyky, jonka avulla voidaan valita sopivat malliarkkitehtuurit laskentaresurssien rajoitteiden ja suorituskykyvaatimusten perusteella
3. **Käyttöönoton joustavuus**: Phi-, Qwen-, Gemma-, BitNet- ja μModel-malliperheiden ominaisuuksien, laitteistovaatimusten ja lisenssiehtojen vertailu
4. **Tulevaisuuteen suuntautuva näkökulma**: Näkemyksiä tehokkaan tekoälyarkkitehtuurin uusista suuntauksista ja niiden vaikutuksista seuraavan sukupolven käyttöönottostrategioihin

## Käytännön toteutukseen keskittyminen

Luku on kauttaaltaan vahvasti käytäntöpainotteinen, ja siinä käsitellään seuraavia aiheita:

- **Kattavat koodiesimerkit**: Tuotantokäyttöön valmiit toteutusesimerkit jokaisesta malliperheestä, mukaan lukien hienosäätömenettelyt, optimointistrategiat ja käyttöönoton kokoonpanot
- **Kattava vertailuanalyysi**: Yksityiskohtaiset suorituskykyvertailut eri malliarkkitehtuurien välillä, mukaan lukien tehokkuusmittarit, ominaisuuksien arvioinnit ja käyttötapausten optimointi
- **Yritystason tietoturva**: Tuotantotason tietoturvatoteutukset, valvontastrategiat ja luotettavan käyttöönoton parhaat käytännöt
- **Kehysintegraatio**: Käytännön ohjeita suosittuihin kehyksiin integroimiseen, mukaan lukien Hugging Face Transformers, vLLM, ONNX Runtime ja erikoistuneet optimointityökalut

## Teknologian strateginen tiekartta

Luvun lopuksi esitetään tulevaisuuteen suuntautuva analyysi seuraavista aiheista:

- **Arkkitehtuurin kehitys**: Tehokkaan mallisuunnittelun ja optimoinnin uudet suuntaukset
- **Laitteistointegraatio**: Erikoistuneiden tekoälykiihdyttimien kehitys ja sen vaikutus käyttöönottostrategioihin
- **Ekosysteemin kehittäminen**: Standardointipyrkimykset ja yhteentoimivuuden parantaminen eri malliperheiden välillä
- **Yritysten käyttöönotto**: Strategiset näkökohdat organisaation tekoälyn käyttöönoton suunnittelussa

## Käytännön sovellusskenaariot

Kussakin osiossa käsitellään kattavasti käytännön sovelluksia:

- **Mobiili- ja reunalaskenta**: Optimoidut käyttöönottostrategiat niukkojen resurssien ympäristöihin
- **Yrityssovellukset**: Skaalautuvat ratkaisut liiketoimintatiedon hallintaan, automaatioon ja asiakaspalveluun
- **Koulutusteknologia**: Helposti saatavilla oleva tekoäly yksilölliseen oppimiseen ja sisällöntuotantoon
- **Maailmanlaajuinen käyttöönotto**: Monikieliset ja kulttuurienväliset tekoälysovellukset

## Teknisen huippuosaamisen standardit

Luvussa painotetaan tuotantokäyttöön valmista toteutusta seuraavien avulla:

- **Optimoinnin hallinta**: Edistyneet kvantisointitekniikat, päättelyn optimointi ja resurssienhallinta
- **Suorituskyvyn seuranta**: Kattava mittaritietojen keruu, hälytysjärjestelmät ja suorituskykyanalytiikka
- **Tietoturvan toteutus**: Yritystason tietoturvatoimet, yksityisyyden suoja ja vaatimustenmukaisuuden viitekehykset
- **Skaalautuvuuden suunnittelu**: Horisontaaliset ja vertikaaliset skaalausstrategiat kasvaviin laskentatarpeisiin

Tämä perustava luku toimii välttämättömänä pohjana edistyneille SLM-mallien käyttöönottostrategioille ja luo sekä teoreettisen ymmärryksen että onnistuneeseen toteutukseen tarvittavat käytännön valmiudet. Kattavan käsittelyn ansiosta lukijalla on hyvät valmiudet tehdä perusteltuja arkkitehtuuripäätöksiä ja toteuttaa vankkoja, tehokkaita tekoälyratkaisuja, jotka vastaavat organisaation erityistarpeisiin ja valmistavat samalla tulevaan teknologiseen kehitykseen.

Luku kuro umpeen kuilun huipputason tekoälytutkimuksen ja käytännön käyttöönoton todellisuuden välillä ja korostaa, että nykyaikaiset SLM-arkkitehtuurit voivat tarjota poikkeuksellista suorituskykyä säilyttäen samalla toiminnan tehokkuuden, kustannustehokkuuden ja ympäristökestävyyden.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->