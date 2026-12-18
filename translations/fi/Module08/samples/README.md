# Moduuli 08: Esimerkit – Foundry Local -kehitysopas

## Yleiskatsaus

Tämä kattava kokoelma esittelee sekä **Foundry Local SDK:n** että **Shell-komentoihin** perustuvat lähestymistavat tuotantovalmiiden tekoälysovellusten rakentamiseen. Jokainen esimerkki havainnollistaa reunalaskennan tekoälykehityksen eri osa-alueita REST-integraation perusteista edistyneisiin moniagenttijärjestelmiin.

Python-esimerkeissä käytetään Foundry Local Python SDK:n versiota 2.5.0. Niissä alustetaan
`FoundryLocalManager`, ladataan nimenomaisesti/luettelomalli, käynnistetään
valinnainen HTTP-palvelu ja käytetään `manager.urls[0]` OpenAI-yhteensopiviin pyyntöihin.
Ulkoiset asiakkaat voivat käyttää päätepistettä, josta ilmoitetaan kohdassa `foundry server status`.

## Kehitystapa: SDK vai komentotulkin komennot

### Käytä Foundry Local SDK:ta, kun:

- **Tarvitset ohjelmallista hallintaa**: Tarvitset agentin elinkaaren, arvioinnin tai käyttöönottotyönkulkujen täyden hallinnan
- **Tarvitset mukautettuja työkaluja**: Rakennat automaatiota Foundry Localin ympärille (CI- ja/CD-integraatioon tai moniagenttien orkestrointiin)
- **Tarvitset tarkkaa käyttöoikeuksien hallintaa**: Tarvitset agenttien yksityiskohtaisia metatietoja, versiointia tai arviointiohjelman hallintaa
- **Python-integraatioon**: Työskentelet vahvasti Python-painotteisissa ympäristöissä tai upotat Foundry-logiikkaa laajempiin sovelluksiin
- **Yrityksen työnkulkuihin**: Toteutat modulaarisia työnkulkuja ja toistettavia arviointiputkia, jotka noudattavat Microsoftin viitearkkitehtuureja

### Käytä komentotulkin komentoja, kun:

- **Tarvitset nopeaa testausta**: Teet nopeita paikallisia testejä, käynnistät agentteja manuaalisesti tai tarkistat asennuksen
- **Haluat yksinkertaisen komentorivikäyttöliittymän**: Tarvitset suoraviivaisia komentorivitoimintoja agenttien käynnistämiseen/ja pysäyttämiseen, lokien tarkistamiseen tai perusarviointeihin
- **Tarvitset kevyttä automaatiota**: Skriptaat yksinkertaista automaatiota ilman täysimittaisen SDK-integraation vaatimuksia
- **Haluat iteroida nopeasti**: Virheenjäljitys- ja kehityssykleihin, erityisesti rajoitetuissa ympäristöissä tai resurssiryhmätason käyttöönotoissa
- **Asennukseen ja validointiin**: Alkuvaiheen ympäristön määritykseen ja nopeisiin tarkistustehtäviin

## Parhaat käytännöt ja suositeltu työnkulku

Agentin elinkaaren hallintaan, riippuvuuksien seurantaan ja vähimpien käyttöoikeuksien periaatteeseen perustuvan toistettavuuden pohjalta:

### Vaihe 1: Perusta ja määritys
1. **Aloita komentotulkin komennoilla** alkumääritystä ja nopeaa validointia varten
2. **Tarkista ympäristö** komentorivityökaluilla ja mallin perustason käyttöönotolla
3. **Testaa yhteydet** yksinkertaisilla REST-kutsuilla ja kuntotarkistuksilla

### Vaihe 2: Kehitys ja integrointi
1. **Siirry SDK:n käyttöön** skaalautuvia ja jäljitettäviä työnkulkuja varten
2. **Toteuta ohjelmallinen hallinta** monimutkaisia agenttien välisiä vuorovaikutuksia varten
3. **Rakenna mukautettuja työkaluja** yhteisön käyttöön soveltuvia malleja ja Azure OpenAI -integraatiota varten

### Vaihe 3: Tuotanto ja skaalaus
1. **Hyödynnä yhdistelmälähestymistapaa** käyttämällä komentoriviä ylläpitoon ja SDK:ta sovelluslogiikkaan
2. **Integroi yritysympäristöön** valvonta-, lokitus- ja käyttöönottoputkien avulla
3. **Osallistu yhteisöön** jakamalla uudelleenkäytettäviä malleja ja parhaita käytäntöjä

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->