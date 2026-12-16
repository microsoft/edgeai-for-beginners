# Luku 01: Tekoälyn käyttöönoton uudistaminen reunalaitteissa

EdgeAI edustaa tekoälyn käyttöönoton paradigman muutosta, jossa tekoälyn käsittely siirtyy pilvipohjaisista ratkaisuista paikallisiin reunalaitteisiin. Tässä luvussa käsitellään tämän mullistavan tekoälyn käyttöönottotavan keskeisiä käsitteitä, avainteknologioita ja käytännön sovelluksia.

## Moduulin rakenne

### [Osio 1: EdgeAI:n perusteet](./01.EdgeAIFundamentals.md)
Tässä osiossa luodaan pohja vertailemalla perinteistä pilvipohjaista tekoälyä reunalaitteissa käytettäviin tekoälyratkaisuihin. Tarkastelemme keskeisiä mahdollistavia teknologioita, kuten mallien kvantisointia, pakkausoptimointia ja pieniä kielimalleja (SLM:iä) jotka ylittävät reunalaitteiden laskentatehon rajoitteet. Keskustelussa korostetaan, miten nämä innovaatiot parantavat yksityisyyden suojaa, vähentävät viiveen erittäin pieneksi ja mahdollistavat luotettavan offline-käsittelyn.

### [Osio 2: Käytännön esimerkkitapaukset](./02.RealWorldCaseStudies.md)
Konkreettisten esimerkkien, kuten Microsoftin Phi- ja Mu-malliekosysteemien sekä Japan Airlinesin tekoälyraportointijärjestelmän, avulla tässä osiossa esitellään onnistuneita EdgeAI-toteutuksia eri toimialoilla. Esimerkkitapaukset vahvistavat SLM:ien poikkeuksellisen suorituskyvyn erikoistuneissa tehtävissä ja havainnollistavat reunalaitteisiin perustuvien käyttöönottostrategioiden käytännön hyötyjä.

### [Osio 3: Käytännön toteutusopas](./03.PracticalImplementationGuide.md)
Tässä osiossa annetaan kattavat ohjeet oppimisympäristön valmisteluun. Niissä käsitellään keskeisiä kehitystyökaluja, laitteistovaatimuksia, perusmallien resursseja ja optimointikehyksiä. Osiossa luodaan tekninen perusta, jota oppijat tarvitsevat omien EdgeAI-ratkaisujensa rakentamiseen ja käyttöönottoon.

### [Osio 4: Reunalaitepohjaiset tekoälyn käyttöönottolaitteistoalustat](./04.EdgeDeployment.md)
Tässä osiossa tarkastellaan reunalaitteissa käytettävän tekoälyn mahdollistavaa laitteistoekosysteemiä. Siinä käsitellään Intelin, Qualcommin ja NVIDIAn alustoja sekä Windows AI PC -tietokoneita. Osiossa vertaillaan yksityiskohtaisesti laitteistojen ominaisuuksia ja alustakohtaisia optimointitekniikoita sekä käsitellään käytännön käyttöönottoon liittyviä seikkoja erilaisissa reunalaskennan käyttökohteissa.

## Keskeiset oppimistavoitteet

Tämän luvun päätteeksi lukija ymmärtää:
- Pilvi- ja reunalaskentaan perustuvien tekoälyarkkitehtuurien keskeiset erot
- Reunalaitteissa tapahtuvan käyttöönoton keskeiset optimointitekniikat
- Käytännön sovellukset ja menestystarinat
- EdgeAI-ratkaisujen toteuttamiseen tarvittavat käytännön taidot
- Laitteistoalustan valinta ja alustakohtaiset optimointitavat
- Suorituskyvyn vertailuanalyysi ja käyttöönoton parhaat käytännöt

## Tulevaisuuden vaikutukset

EdgeAI on nousemassa keskeiseksi tekoälyn käyttöönoton tulevaisuutta muovaavaksi trendiksi. Se tasoittaa tietä hajautetuille, tehokkaille ja yksityisyyttä suojaaville tekoälyjärjestelmille, jotka voivat toimia pilviyhteydestä riippumatta ja säilyttää samalla korkean suorituskyvyn.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->