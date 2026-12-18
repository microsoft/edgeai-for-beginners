# Luku 06: Agenttiset SLM-järjestelmät: kattava yleiskatsaus

Tässä luvussa esitellään tekoälyagentit ja pienet kielimallit (SLM:t) kolmen oppitunnin kautta: agenttien käsitteet ja dokumentoitu paikallinen integraatio, funktiokutsut sekä Model Context Protocol (MCP). Esimerkeissä erotetaan suoritettava Python-koodi käsitteellisistä vertailuista, jotta voit tarkistaa kunkin API:n ajantasaisesta dokumentaatiosta.

## [Osio 1: Tekoälyagenttien ja pienten kielimallien perusteet](./01.IntroduceAgent.md)

Ensimmäisessä osiossa esitellään agenttien käsitteitä, pieniä malleja ja reunalaskennan käyttöönottoon liittyviä kompromisseja. Osio sisältää yhden dokumentoidun Python-esimerkin, jossa Microsoft Agent Framework yhdistetään Foundry Local -palveluun. Vertailut muihin suoritusympäristöihin ovat käsitteellisiä, eivätkä ne ole asennusohjeita tai vahvistettuja API-esimerkkejä.

### Käsiteltävät keskeiset käsitteet:
- **Agenttien käsitteet**: Miten mallit, työkalut ja sovellukset toimivat yhdessä
- **SLM-perusteet**: Miten paikallisen mallin koko ja ominaisuudet vaikuttavat laitteen vaatimuksiin
- **Reunalaskennan käyttöönoton kompromissit**: Mallimuotoihin, laitteistoon ja paikalliseen päättelyyn liittyvät seikat
- **Dokumentoitu integraatio**: Python-esimerkki agentin yhdistämisestä Foundry Local -palveluun

Oppitunnilla kuvataan muita suoritusympäristötapoja käsitteellisellä tasolla. Siinä ei väitetä, että pelkkä paikallinen käsittely takaisi yksityisyyden, tietoturvan tai verkkoyhteydettömän toiminnan.

## [Osio 2: Funktiokutsut pienissä kielimalleissa](./02.FunctionCalling.md)

Toisessa osiossa perehdytään syvällisesti **funktiokutsujen ominaisuuksiin**, mekanismiin, joka muuntaa staattiset kielimallit dynaamisiksi tekoälyagenteiksi, jotka pystyvät toimimaan vuorovaikutuksessa todellisen maailman kanssa. Tässä teknisessä syväluotauksessa käsitellään koko työnkulkua tarkoitteen tunnistamisesta vastauksen integrointiin.

### Keskeiset toteutusalueet:
- **Järjestelmällinen työnkulku**: Työkalujen integroinnin, funktioiden määrittelyn, tarkoitteen tunnistamisen, JSON-tulosteen muodostamisen ja ulkoisen suorituksen yksityiskohtainen tarkastelu
- **Foundry Local -integraatio**: Python-esimerkki, jossa käytetään nykyistä SDK:ta ja OpenAI-yhteensopivaa työkalukutsupyyntömuotoa
- **Käsitteelliset mallit**: Esimerkkejä mukautetuista työkaluista, monivaiheisista työnkuluista ja sovelluksen puolella tehtävästä validoinnista
- **Tuotantokäyttöön liittyvät seikat**: Nopeusrajoitus, auditointilokikirjaus, turvatoimet ja suorituskyvyn optimointistrategiat

Oppitunnilla erotetaan suoritettava Foundry Local -esimerkki käsitteellisistä tai ulkoisesti isännöidyistä integraatioista, jotka edellyttävät oman ajantasaisen paketti- ja palveluasetuksensa.

## [Osio 3: Model Context Protocol (MCP) -integraatio](./03.IntroduceMCP.md)

Viimeisessä osiossa esitellään **Model Context Protocol (MCP)**, avoin standardi tekoälysovellusten yhdistämiseen työkaluihin ja dataan. Esimerkeissä käytetään virallista Python SDK:ta `mcp` versiota 2.3.0, ja niissä käsitellään stdio- ja nykyistä Streamable HTTP -siirtotapaa.

### Integraation keskeiset kohdat:
- **Protokollan arkkitehtuuri**: Isännät, asiakkaat, palvelimet sekä niiden tarjoamat työkalut, resurssit ja kehotteet
- **Nykyinen protokollavirta**: Löytämisen metatiedot, tilattomat HTTP POST -pyynnöt ja pyyntökohtaiset vastaukset
- **Siirtotavat**: stdio paikallisille aliprosesseille ja Streamable HTTP verkkokäyttöön; vanha GET-virta on vanhentunut
- **Tietoturva**: Alkuperän validointi, paikallinen sidonta, todennus, epäluotettavien työkalujen tulosteet ja eristys

MCP ei ole riippuvainen mallin koosta tai tarjoajasta. Palvelimen yhdistäminen ei tee sen työkaluista automaattisesti turvallisia; isäntäsovelluksen on validoitava tulosteet ja hallittava käyttöoikeuksia.

## Strategiset vaikutukset

Nämä kolme osiota etenevät yhdessä agenttien perusteista funktiokutsujen kautta MCP-yhteentoimivuuteen:

- **Mallin valinta** tasapainottaa tehtävien laadun ja laitteen rajoitteet
- **Sovelluksen hallitsemat työkalut** voivat laajentaa mallin ominaisuuksia
- **MCP** tarjoaa yhteisen protokollan asiakkaiden ja palvelinten yhdistämiseen
- **Tietoturvakontrollit** ovat edelleen sovelluksen ja palvelimen vastuulla

Oppitunneilla käytetään dokumentoitua paikallista integraatiota silloin, kun sellainen on saatavilla, ja vahvistamattomat koodimallit merkitään selkeästi käsitteellisiksi. Tarkista pakettiversiot, mallin ominaisuudet ja tietoturvakäyttäytyminen ennen esimerkkien mukauttamista sovellukseen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->