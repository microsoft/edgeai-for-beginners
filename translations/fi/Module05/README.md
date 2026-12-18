# Luku 05: SLMOps – kattava opas pienten kielimallien operointiin

## Yleiskatsaus

SLMOps (pienten kielimallien operointi) kuvaa mullistavaa lähestymistapaa tekoälyn käyttöönottoon, jossa etusijalla ovat tehokkuus, kustannustehokkuus ja reunalaskennan valmiudet. Tämä kattava opas käsittelee SLM-operaatioiden koko elinkaarta peruskäsitteiden ymmärtämisestä tuotantovalmiiden käyttöönottojen toteuttamiseen.

---

## [Osio 1: SLMOpsin esittely](./01.IntroduceSLMOps.md)

**Tekoälyoperaatioiden mullistaminen reunalla**

Tässä perustavanlaatuisessa luvussa esitellään paradigman muutos perinteisistä laajamittaisista tekoälyoperaatioista pieniin kielimalleihin perustuviin operaatioihin (SLMOps). Opit, miten SLMOps vastaa tekoälyn laajamittaisen käyttöönoton keskeisiin haasteisiin ja pitää samalla kustannukset hallinnassa sekä noudattaa tietosuojavaatimuksia.

**Mitä opit:**
- SLMOpsin synty ja merkitys nykyaikaisessa tekoälystrategiassa
- Miten pienet kielimallit kuromat umpeen suorituskyvyn ja resurssitehokkuuden välistä kuilua
- Keskeiset operatiiviset periaatteet, kuten älykäs resurssienhallinta ja tietosuoja etusijalla -arkkitehtuuri
- Käytännön toteutuksen haasteet ja niiden ratkaisut
- Strategiset liiketoimintavaikutukset ja kilpailuedut

**Keskeinen huomio:** SLMOps demokratisoi tekoälyn käyttöönottoa tekemällä edistyneistä kielenkäsittelyominaisuuksista sellaisten organisaatioiden saatavilla olevia, joilla on rajallinen tekninen infrastruktuuri. Tämä mahdollistaa nopeammat kehityssyklit ja ennakoitavammat käyttökustannukset.

---

## [Osio 2: Mallin tislaus – teoriasta käytäntöön](./02.SLMOps-Distillation.md)

**Tehokkaiden mallien luominen tiedonsiirron avulla**

Mallin tislaus on keskeinen tekniikka, jolla luodaan pienempiä ja tehokkaampia malleja, jotka säilyttävät suurempien vastineidensa suorituskyvyn. Tässä luvussa annetaan kattavat ohjeet tislausprosessien toteuttamiseen, jotta tietoa voidaan siirtää suurista opettajamalleista pieniin oppilasmalleihin.

**Mitä opit:**
- Mallin tislauksen peruskäsitteet ja hyödyt
- Kaksivaiheinen tislausprosessi: synteettisen datan luominen ja oppilasmallin kouluttaminen
- Käytännön toteutusstrategiat huippumallien, kuten DeepSeek V3:n ja Phi-4-minin, avulla
- Azure ML:n tislausprosessit käytännön esimerkein
- Parhaat käytännöt hyperparametrien säätämiseen ja arviointistrategioihin
- Käytännön tapaustutkimukset, joissa osoitetaan huomattavia kustannus- ja suorituskykyparannuksia

**Keskeinen huomio:** Mallin tislauksen avulla organisaatiot voivat lyhentää päättelyaikaa 85 % ja vähentää muistivaatimuksia 95 % säilyttäen samalla 92 % alkuperäisen mallin tarkkuudesta, mikä tekee edistyneistä tekoälyominaisuuksista käytännössä käyttökelpoisia.

---

## [Osio 3: Hienosäätö – mallien mukauttaminen tiettyihin tehtäviin](./03.SLMOps-Finetuing.md)

**Esikoulutettujen mallien mukauttaminen yksilöllisiin tarpeisiisi**

Hienosäätö muuntaa yleiskäyttöiset mallit erikoistuneiksi ratkaisuiksi, jotka on räätälöity tiettyihin käyttötapauksiisi ja toimialoihisi. Tässä luvussa käsitellään kaikkea perusparametrien säätämisestä edistyneisiin tekniikoihin, kuten LoRAan ja QLoRAan, mallien tehokkaaksi mukauttamiseksi.

**Mitä opit:**
- Kattava katsaus hienosäätömenetelmiin ja niiden sovelluksiin
- Erilaiset hienosäätötyypit: täysi hienosäätö ja parametrien suhteen tehokas hienosäätö (PEFT), sekä tehtäväkohtaiset lähestymistavat
- Käytännön toteutus Microsoft Olivella esimerkkien avulla
- Edistyneet tekniikat, kuten usean sovittimen koulutus ja hyperparametrien optimointi
- Parhaat käytännöt datan valmisteluun, koulutuksen määrittämiseen ja resurssienhallintaan
- Yleiset haasteet ja hyväksi todetut ratkaisut onnistuneisiin hienosäätöprojekteihin

**Keskeinen huomio:** Hienosäätö esimerkiksi Microsoft Oliven kaltaisilla työkaluilla auttaa organisaatioita mukauttamaan esikoulutettuja malleja tehokkaasti tiettyihin tarpeisiin ja optimoimaan samalla suorituskykyä ja resurssirajoitteita. Näin huipputason tekoäly saadaan käyttöön monenlaisissa sovelluksissa.

---

## [Osio 4: Käyttöönotto – mallien tuotantovalmis toteutus](./04.SLMOps.Deployment.md)

**Hienosäädettyjen mallien vieminen tuotantoon Foundry Localilla**

Viimeisessä luvussa keskitytään käyttöönoton kriittiseen vaiheeseen ja käsitellään mallien muuntamista, kvantisointia ja tuotantomäärityksiä. Opit ottamaan käyttöön kvantisoituja hienosäädettyjä malleja Foundry Localin avulla suorituskyvyn ja resurssien käytön optimoimiseksi.

**Mitä opit:**
- Kattavat ympäristön määritys- ja työkalujen asennusohjeet
- Mallien muuntamis- ja kvantisointitekniikat eri käyttöönottotilanteisiin
- Foundry Localin käyttöönoton määritys mallikohtaisine optimointeineen
- Suorituskyvyn vertailu- ja laadunvarmistusmenetelmät
- Yleisten käyttöönotto-ongelmien vianmääritys ja optimointistrategiat
- Tuotantoympäristön valvonnan ja ylläpidon parhaat käytännöt

**Keskeinen huomio:** Asianmukaisella käyttöönottomäärityksellä ja kvantisointitekniikoilla mallin kokoa voidaan pienentää jopa 75 % laadun säilyessä hyväksyttävänä. Näin käyttöönotto tuotantoon on tehokasta erilaisissa laitteistokokoonpanoissa.

---

## Näin pääset alkuun

Tämä opas johdattaa sinut SLMOpsin koko matkan läpi perustavanlaatuisten käsitteiden ymmärtämisestä tuotantovalmiiden käyttöönottojen toteuttamiseen. Jokainen luku rakentuu edellisen varaan ja tarjoaa sekä teoreettista ymmärrystä että käytännön toteutustaitoja.

Olitpa datatieteilijä, joka haluaa optimoida mallien käyttöönottoa, tekoälyoperaatioita toteuttava DevOps-insinööri tai tekninen johtaja, joka arvioi SLMOpsin soveltuvuutta organisaatiolleen, tämä kattava opas tarjoaa tiedot ja työkalut pienten kielimallien operoinnin onnistuneeseen toteutukseen.

**Oletko valmis aloittamaan?** Aloita luvusta 1, jossa opit SLMOpsin perusperiaatteet ja luot pohjan seuraavissa luvuissa käsiteltäville edistyneille toteutustekniikoille.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->