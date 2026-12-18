# Johdanto reunatekoälyyn aloittelijoille

![Johdanto reunatekoälyyn](../../translated_images/fi/cover.eb18d1b9605d754b.webp)

Tervetuloa tutustumaan **reunatekoälyyn** – mullistavaan lähestymistapaan, joka tuo tekoälyn tehon suoraan sinne, missä dataa syntyy ja päätöksiä on tehtävä. Tämä johdanto luo perustan sen ymmärtämiselle, miksi reunatekoäly edustaa älykkään tietojenkäsittelyn tulevaisuutta ja miten voit hallita sen käyttöönoton.

## Mitä reunatekoäly on?

Reunatekoäly merkitsee perustavanlaatuista siirtymää perinteisestä pilvipohjaisesta tekoälyn käsittelystä **paikalliseen, laitteessa tapahtuvaan älykkyyteen**. Sen sijaan, että data lähetettäisiin etäpalvelimille, reunatekoäly käsittelee tietoa suoraan reunalaitteissa, kuten älypuhelimissa, IoT-antureissa, teollisuuslaitteissa, autonomisissa ajoneuvoissa ja sulautetuissa järjestelmissä.

### Reunatekoälyn toimintamalli

```
Traditional AI:     Device → Cloud → Processing → Response → Device
Edge AI:           Device → Local Processing → Immediate Response
```

Kun sovellus suorittaa päättelyn paikallisesti pilvipalvelun kutsumisen sijaan, se voi välttää verkkoviiveen:
- **Pienempi viive** kun malli ja tarvittava data ovat käytettävissä paikallisesti; todellinen vasteaika riippuu laitteesta ja työkuormasta
- **Parempi datan hallinta** koska sovellus voi käsitellä datan paikallisesti sen sijaan, että lähettäisi sen pilvipalveluun
- **Toiminta ilman verkkoyhteyttä** kun sovellus, malli ja sen riippuvuudet eivät tarvitse verkkoyhteyttä
- **Vähemmän tiedonsiirtoa** ja mahdollisesti vähemmän pilvipalvelun laskentatehon käyttöä, mutta vastapainona ovat paikallisen laitteiston, energian ja ylläpidon kustannukset

## Miksi reunatekoäly on ajankohtainen juuri nyt

### Innovaatioiden täydellinen yhteensattuma

Kolme teknologista kehityssuuntaa on yhdistynyt ja tehnyt reunatekoälystä paitsi mahdollisen myös välttämättömän:

1. **Laitteistojen vallankumous**: Nykyaikaisissa piirisarjoissa (Apple Silicon, Qualcomm Snapdragon, NVIDIA Jetson) tekoälykiihdytys on nyt saatavilla pienikokoisissa ja energiatehokkaissa paketeissa
2. **Mallien optimointi**: Pienet kielimallit (SLM:t) voivat vähentää käyttöönoton vaatimuksia, mutta laatu ja resurssien käyttö riippuvat mallista, tehtävästä, laitteistosta ja optimointimenetelmästä
3. **Todellisen maailman kysyntä**: Toimialat tarvitsevat välitöntä, yksityistä ja luotettavaa tekoälyä, jota pilviratkaisut eivät pysty tarjoamaan

### Keskeiset liiketoiminnan ajurit

**Tietosuoja ja vaatimustenmukaisuus**
- Terveydenhuolto: Suojaa potilastiedot ja noudata organisaatiota ja käyttöönottoa koskevia vaatimuksia
- Rahoitus: Sovella maksutapahtumien käsittelyyn tiedonhallintaa ja tietojen sijaintia koskevia vaatimuksia
- Valmistusteollisuus: Suojaa toiminta- ja omistusoikeudelliset tiedot luvattomalta käytöltä

**Suorituskykyvaatimukset**
- Autonomiset ajoneuvot: Turvallisuuden kannalta kriittisiä päätöksiä millisekunneissa
- Teollisuusautomaatio: Reaaliaikainen laadunvalvonta ja turvallisuuden seuranta
- Pelit ja AR/VR: Uppouttavat kokemukset edellyttävät, ettei havaittavaa viivettä ole

**Taloudellinen tehokkuus**
- Tietoliikenne: Miljoonien IoT-antureiden lukemien käsittely paikallisesti
- Vähittäiskauppa: Myymäläanalytiikka ilman valtavia kaistanleveyskustannuksia
- Älykaupungit: Hajautettua älykkyyttä tuhansissa laitteissa

## Reunatekoälyn mullistamat toimialat

### 🏭 **Valmistusteollisuus ja Teollisuus 4.0**
- **Ennakoiva kunnossapito**: Teollisuuslaitteissa käytettävät tekoälymallit ennustavat viat ennen niiden ilmenemistä
- **Laadunvalvonta**: Tuotantolinjojen reaaliaikainen virheiden tunnistus
- **Turvallisuuden seuranta**: Vaarojen välitön tunnistus ja niihin reagointi
- **Toimitusketju**: Älykäs varastonhallinta ketjun jokaisessa solmukohdassa

**Esimerkkikäyttötapaus**: Paikallinen malli voi analysoida laitteiden anturidataa ja auttaa havaitsemaan olosuhteita, jotka kunnossapitotiimin kannattaa tutkia.

### 🏥 **Terveydenhuolto ja lääkinnälliset laitteet**
- **Diagnostinen kuvantaminen**: Tekoälyavusteinen röntgen- ja magneettikuva-analyysi hoitopaikassa
- **Potilasseuranta**: Jatkuva terveydentilan arviointi puettavien laitteiden avulla
- **Kirurginen avustaminen**: Reaaliaikainen ohjaus toimenpiteiden aikana
- **Lääkekehitys**: Molekyylisimulaatioiden paikallinen käsittely

**Esimerkkikäyttötapaus**: Kuvantamisen työnkulussa malli voidaan suorittaa laitteen lähellä, jolloin se auttaa asettamaan kuvat kliinisen tarkastelun tärkeysjärjestykseen. Kliininen käyttö edellyttää asianmukaista validointia ja valvontaa.

### 🚗 **Autonomiset järjestelmät ja liikenne**
- **Itseohjautuvat ajoneuvot**: Navigointiin ja turvallisuuteen liittyvät päätökset sekunnin murto-osissa
- **Liikenteen hallinta**: Älykäs risteysten ohjaus ja liikennevirtojen optimointi
- **Ajoneuvokannan toiminta**: Reittien reaaliaikainen optimointi ja ajoneuvojen kunnon seuranta
- **Logistiikka**: Autonomiset varastorobotit ja jakelujärjestelmät

**Esimerkkikäyttötapaus**: Ajoneuvo voi käsitellä anturidataa paikallisesti navigoinnin ja kuljettajaa avustavien ominaisuuksien tukemiseksi. Turvallisuuden kannalta kriittiset järjestelmät edellyttävät perusteellista validointia.

### 🏙️ **Älykaupungit ja infrastruktuuri**
- **Yleinen turvallisuus**: Uhkatilanteiden reaaliaikainen tunnistus ja hätätilanteisiin reagointi
- **Energiankäytön hallinta**: Älyverkon optimointi ja uusiutuvan energian integrointi
- **Ympäristön seuranta**: Ilmanlaadun, melusaasteen ja ilmaston seuranta
- **Kaupunkisuunnittelu**: Liikennevirtojen analysointi ja infrastruktuurin optimointi

**Esimerkkikäyttötapaus**: Liikennejärjestelmä voi käsitellä kamera- tai anturidataa paikallisesti ja jakaa vain liikenteenhallinnassa tarvittavat tiedot.

### 📱 **Kuluttajateknologia ja mobiililaitteet**
- **Älypuhelinten tekoäly**: Parempi valokuvaus, ääniavustajat ja personointi
- **Älykodit**: Älykäs automaatio ja turvajärjestelmät
- **Puettavat laitteet**: Terveyden seuranta ja kuntoilun optimointi
- **Pelaaminen**: Grafiikan parantaminen ja pelin optimointi reaaliajassa

**Esimerkkikäyttötapaus**: Puhelimet ja tietokoneet voivat suorittaa kuva- ja kielimalleja paikallisesti esimerkiksi kuvien parantamista tai kääntämistä varten.

## Pienet kielimallit: reunatekoälyn moottori

### Mitä pienet kielimallit ovat (SLM:t)?

Pienet kielimallit (SLM:t) ovat kielimalleja, jotka on suunniteltu tai mukautettu käyttämään vähemmän resursseja kuin monet suuret kielimallit. Niiden koko ja ominaisuudet vaihtelevat mallikohtaisesti:

- **Phi-4**: 14 miljardin parametrin malliperheen jäsen, joka on suunniteltu päättely- ja kielitehtäviin
- **Gemma 3**: Googlen malliperhe, jonka eri versioiden koko ja ominaisuudet vaihtelevat
- **Mistral**: Kielimalliperhe; tarkista valitun mallin lisenssi ja käyttöönoton vaatimukset
- **Qwen**: Monikielinen malliperhe, jonka ominaisuudet ja lisenssit vaihtelevat versiosta toiseen

### SLM-mallien edut

| Ominaisuus | Suuret kielimallit | Pienet kielimallit |
|------------|----------------------|----------------------|
| **Koko** | Usein suuri, mutta vaihtelee mallin mukaan | Usein pienempi, mutta vaihtelee mallin mukaan |
| **Muisti** | Riippuu mallista, kontekstista ja palvelun kokoonpanosta | Riippuu mallista, kvantisoinnista, kontekstista ja suoritusympäristöstä |
| **Päättelynopeus** | Mittaa se kyseisellä mallilla ja työkuormalla | Mittaa se kohdelaitteella ja kyseisellä työkuormalla |
| **Käyttöönotto** | Yleensä palvelimilla isännöity | Voi toimia vaatimukset täyttävillä tietokoneilla, puhelimilla tai sulautetuissa laitteissa |
| **Kustannukset** | Voi sisältää jatkuvia isännöinti- ja käyttökustannuksia | Välttää osan pilvipäättelyn kustannuksista, mutta kuluttaa silti paikallisen laitteiston resursseja ja energiaa |
| **Tietosuoja** | Tietojen käsittely riippuu palvelusta ja sen kokoonpanosta | Paikallinen käsittely voi pitää tiedot laitteessa, kun sovellus on määritetty toimimaan näin |

### Suorituskyvyn realistinen arviointi

SLM-mallit voivat suorittaa hyödyllisiä tehtäviä rajallisilla laitteistoresursseilla, mutta yhtä kaikkiin malleihin ja tehtäviin soveltuvaa suorituskykylukua ei ole. Vertaa vaihtoehtoja edustavilla kehotteilla ja mittaa viive, laatu ja resurssien käyttö laitteistolla, johon aiot ottaa mallin käyttöön.

Mallista ja suoritusympäristöstä riippuen SLM-sovellukset voivat tukea keskustelua, koodiavustusta, kääntämistä ja asiakirjojen tiivistämistä.

## Oppimistavoitteet

Suoritettuasi tämän EdgeAI aloittelijoille -kurssin osaat:

### 🎯 **Perustiedot**
- Ymmärtää reunatekoälyn käyttöönoton tekniset ja liiketoiminnalliset ajurit
- Vertailla reuna- ja pilvipohjaisia tekoälyarkkitehtuureja ja niiden sopivia käyttötapauksia
- Tunnistaa eri SLM-perheiden ominaisuudet ja kyvykkyydet
- Analysoida reunatekoälyn käyttöönoton laitteistovaatimuksia

### 🛠️ **Tekniset taidot**
- Ottaa SLM-malleja käyttöön erilaisilla alustoilla (Windows, mobiililaitteet, sulautetut järjestelmät ja pilven ja reunan yhdistelmät)
- Optimoida malleja reunalaitteiden rajoitteisiin kvantisoinnin, karsinnan ja pakkauksen avulla
- Toteuttaa tuotantovalmiita reunatekoälysovelluksia, joissa on seuranta- ja skaalaustoiminnot
- Rakentaa monen agentin järjestelmiä ja funktiokutsukehyksiä monimutkaisiin työnkulkuihin

### 🏗️ **Käytännön toteutus**
- Luoda keskustelusovelluksia, joissa voi vaihtaa paikallista mallia ja hallita keskusteluja
- Kehittää RAG- (hakuavusteisen generoinnin) järjestelmiä paikalliseen asiakirjojen käsittelyyn
- Rakentaa mallireitittimiä, jotka valitsevat älykkäästi erikoistuneiden tekoälymallien välillä
- Suunnitella API-kehyksiä, joissa on suoratoisto, kunnon seuranta ja virheenkäsittely

### 🚀 **Tuotantokäyttöönotto**
- Luoda SLMOps-prosessiketjuja mallien versiointiin, testaukseen ja käyttöönottoon
- Toteuttaa reunatekoälysovellusten tietoturvan parhaita käytäntöjä
- Suunnitella skaalautuvia arkkitehtuureja, joissa reuna- ja pilvipohjainen käsittely ovat tasapainossa
- Luoda tuotantokäytössä olevien reunatekoälyjärjestelmien seuranta- ja ylläpitostrategioita

## Oppimistulokset

Kurssin suoritettuasi sinulla on valmiudet:

### **Tekninen osaaminen**
✅ **Ottaa käyttöön tuotantovalmiita reunatekoälyratkaisuja** Windows-, mobiili- ja sulautetuilla alustoilla  
✅ **Arvioida mallien optimointia reunalaitteiden rajoitteisiin**, mukaan lukien vaikutukset kokoon, viiveeseen ja tehtävän laatuun
✅ **Rakentaa älykkäitä agenttijärjestelmiä** funktiokutsuilla ja usean mallin orkestroinnilla  
✅ **Luoda skaalautuvia reunan ja pilven yhdistäviä arkkitehtuureja** yrityssovelluksiin

### **Toimialakohtaiset sovellukset**
✅ **Suunnitella valmistusteollisuuden ratkaisuja** ennakoivaan kunnossapitoon ja laadunvalvontaan  
✅ **Kehittää terveydenhuollon sovelluksia** potilastietojen tietosuojavaatimukset täyttävään käsittelyyn  
✅ **Rakentaa ajoneuvojärjestelmiä** reaaliaikaiseen päätöksentekoon ja turvallisuuteen  
✅ **Luoda älykaupunkien infrastruktuuria** liikenteen, turvallisuuden ja ympäristön seurantaan

### **Uramahdollisuudet**
✅ **Reunatekoälyratkaisujen arkkitehti**: Suunnitella kattavia reunatekoälystrategioita  
✅ **Koneoppimisinsinööri (reunatekoälyn erikoistumisalue)**: Optimoida ja ottaa malleja käyttöön reunaympäristöissä  
✅ **IoT-tekoälykehittäjä**: Luoda älykkäitä IoT-järjestelmiä, joissa käsittely tapahtuu paikallisesti  
✅ **Mobiilitekoälyn kehittäjä**: Rakentaa tekoälypohjaisia mobiilisovelluksia, joissa päättely tapahtuu paikallisesti

## Kurssin rakenne

Kurssilla edetään **askel askeleelta kohti syvällistä osaamista**:

### **Vaihe 1: Perusteet** (Moduulit 01–02)
Muodosta käsitteellinen ymmärrys ja tutustu malliperheisiin

### **Vaihe 2: Toteutus** (Moduulit 03–04) 
Opi käyttöönotto- ja optimointitekniikat

### **Vaihe 3: Tuotantokäyttö** (Moduulit 05–06)
Tutustu SLMOps-toimintaan ja edistyneisiin agenttikehyksiin

### **Vaihe 4: Erikoistuminen** (Moduulit 07–08)
Alustakohtainen toteutus ja kattavat esimerkit

## Menestyksen mittarit

Seuraa edistymistäsi näiden konkreettisten tulosten avulla:

- **Portfolioprojektit**: Suorita ja dokumentoi yksi tai useampi esimerkkisovellus
- **Suorituskyvyn vertailuarvot**: Mittaa mallin viive ja resurssien käyttö valitsemallasi reunalaitteella
- **Käyttöönottoympäristöt**: Sovellukset toimivat Windows-, mobiili- ja sulautetuilla alustoilla
- **Yritysvalmius**: Ratkaisut, joissa on seuranta-, skaalaus- ja tietoturvakehykset

## Aloittaminen

Haluatko syventää ymmärrystäsi tekoälyn käyttöönotosta? Matkasi alkaa moduulista **[Moduuli 01: Reunatekoälyn perusteet](./Module01/README.md)**, jossa tutustut reunatekoälyn mahdollistaviin teknisiin perusteisiin ja tarkastelet alan johtavien yritysten tosielämän tapaustutkimuksia.

**Seuraava vaihe**: [📚 Moduuli 01 – Reunatekoälyn perusteet →](./Module01/README.md)

---

**Tekoälyn tulevaisuus on paikallinen, välitön ja yksityinen. Ota reunatekoäly haltuun ja rakenna älykkäiden sovellusten seuraava sukupolvi..**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->