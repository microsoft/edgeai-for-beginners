# EdgeAI aloittelijoille: oppimispolut ja opiskeluaikataulu

Kurssi sisältää johdannon ja moduulit 01–08. Käytä alla olevia polkuja
valitaksesi tavoitteisiisi sopivan järjestyksen ja valitse sitten siihen liittyvät harjoitukset ja
esimerkit.

Tietovarasto ei määritä yhtä vahvistettua kokonaiskestoa. Module08 sisältää
osioiden aika-arvioita, mutta joissakin osioissa käytetään samoja esimerkkejä. Pidä näitä
arvioita osioiden ohjeellisina kestoina, älä yksilöllisen
kurssin alusta loppuun vaatimana aikana.

## Johdanto

Tervetuloa EdgeAI-oppaan pariin! Tämän asiakirjan tarkoituksena on auttaa sinua navigoimaan kurssimateriaaleissa tehokkaasti ja maksimoimaan oppimiskokemuksesi. Se sisältää jäsennellyt oppimispolut, ehdotetut opiskeluaikataulut, keskeisten käsitteiden yhteenvedot ja täydentäviä resursseja, joiden avulla syvennät Edge AI -teknologioiden tuntemustasi.

Käytä tätä opasta opiskelusi suunnitteluun, älä kiinteäkestoisena kurssina. Tarvittava
aika riippuu siitä, mitkä moduulit, valinnaiset esimerkit ja harjoitukset
suoritat.

## Kurssin yleiskatsaus

Kurssi sisältää johdannon ja sitä seuraavat kahdeksan moduulia:

0. **Johdatus EdgeAI:hin** - Perusteet ja taustan luominen: alan sovellukset ja oppimistavoitteet
1. **EdgeAI:n perusteet ja murros** - Keskeisten käsitteiden ja teknologisen muutoksen ymmärtäminen
2. **Pienten kielimallien perusteet** - Eri SLM-malliperheiden ja niiden arkkitehtuurien tarkastelu
3. **Pienten kielimallien käyttöönotto** - Käytännön käyttöönottostrategioiden toteuttaminen
4. **Mallimuotojen muuntaminen ja kvantisointi** - Edistynyt optimointi kuudella kehyksellä, mukaan lukien OpenVINO
5. **SLMOps – pienten kielimallien operointi** - Tuotannon elinkaaren hallinta ja käyttöönotto
6. **SLM-agenttijärjestelmät** - Tekoälyagentit, funktiokutsut ja Model Context Protocol
7. **EdgeAI:n toteutusesimerkit** - AI Toolkit, Windows-kehitys ja alustakohtaiset toteutukset
8. **Microsoft Foundry Local – täydellinen kehittäjän työkalupakki** - Paikallislähtöinen kehitys ja hybridi-integrointi Azureen (Moduuli 08)

## Näin käytät opinto-opasta

- **Etenevä oppiminen**: Käy moduulit järjestyksessä läpi, jotta oppimiskokemus on mahdollisimman johdonmukainen
- **Osaamisen tarkistuspisteet**: Käytä itsearviointikysymyksiä jokaisen osion jälkeen
- **Käytännön harjoittelu**: Tee ehdotetut harjoitukset teoreettisten käsitteiden vahvistamiseksi
- **Lisäresurssit**: Tutustu lisämateriaaleihin sinua eniten kiinnostavista aiheista

## Suositellut opiskeluaikataulut

### Tiivis oppimispolku

Käy johdanto ja moduulit 01–08 läpi järjestyksessä. Keskity kunkin
moduulin oppimistavoitteisiin ja valitse sitten omaan
kokemukseesi ja käytettävissä olevaan ympäristöön sopivat harjoitukset.

### Osa-aikainen oppimispolku

| Opiskelujakso | Painopiste |
|-------------|-------|
| 1 | Moduulit 01–02: Edge AI:n perusteet ja SLM-malliperheet |
| 2 | Moduulit 03–04: paikallinen ja pilvikäyttöönotto sekä mallien optimointi |
| 3 | Moduulit 05–07: SLMOps, tekoälyagentit ja alustatoteutukset |
| 4 | Moduuli 08: Foundry Local -esimerkit ja valinnaiset edistyneet aiheet |

## Moduuli 0: Johdatus EdgeAI:hin

### Keskeiset oppimistavoitteet

- Ymmärrä, mitä Edge AI on ja miksi sillä on merkitystä nykyisessä teknologiaympäristössä
- Tunnista Edge AI:n mullistamat keskeiset toimialat ja niiden käyttötapaukset
- Ymmärrä pienten kielimallien (SLM-mallien) edut reunalaskennassa
- Aseta selkeät oppimisodotukset ja tavoitteet koko kurssille
- Tunnista Edge AI -alan uramahdollisuudet ja osaamisvaatimukset

### Opiskelun painopistealueet

#### Osio 1: Edge AI -paradigma ja määritelmä
- **Keskeiset käsitteet**: 
  - Edge AI:n ja perinteisen pilvipohjaisen tekoälyn käsittelyn erot
  - Laitteiston, mallien optimoinnin ja liiketoiminnan tarpeiden lähentyminen
  - Reaaliaikainen, yksityisyyttä suojaava ja kustannustehokas tekoälyn käyttöönotto

#### Osio 2: Toimialasovellukset
- **Keskeiset käsitteet**: 
  - Valmistus ja Teollisuus 4.0: ennakoiva kunnossapito ja laadunvalvonta
  - Terveydenhuolto: diagnostinen kuvantaminen ja potilaiden seuranta
  - Autonomiset järjestelmät: itseohjautuvat ajoneuvot ja liikenne
  - Älykkäät kaupungit: liikenteenhallinta ja yleinen turvallisuus
  - Kuluttajateknologia: älypuhelimet, puettavat laitteet ja älykodit

#### Osio 3: Pienten kielimallien perusteet
- **Keskeiset käsitteet**: 
  - SLM-mallien ominaisuudet ja suorituskyvyn vertailu
  - Parametrien tehokkuuden ja kyvykkyyden väliset kompromissit
  - Reunakäyttöönoton rajoitteet ja optimointistrategiat

#### Osio 4: Oppimisen rakenne ja urapolku
- **Keskeiset käsitteet**: 
  - Kurssin rakenne ja asteittain syvenevä osaamisen kehittäminen
  - Tekniset taidot ja käytännön toteutustavoitteet
  - Uran etenemismahdollisuudet ja toimialasovellukset

### Itsearviointikysymykset

1. Mitkä kolme keskeistä teknologiatrendiä ovat mahdollistaneet Edge AI:n?
2. Vertaa Edge AI:n etuja ja haasteita pilvipohjaiseen tekoälyyn.
3. Nimeä kolme toimialaa, joilla Edge AI tuottaa merkittävää liiketoiminta-arvoa, ja selitä miksi.
4. Miten pienet kielimallit tekevät Edge AI:n käytännölliseksi todellisissa käyttöönotoissa?
5. Mitä keskeisiä teknisiä taitoja kehität tämän kurssin aikana?
6. Kuvaile kurssilla käytettävää nelivaiheista oppimistapaa.

### Käytännön harjoitukset

1. **Toimialatutkimus**: Valitse yksi toimialasovellus ja tutki tosielämän Edge AI -toteutusta (30 minuuttia)
2. **Malleihin tutustuminen**: Selaa Hugging Facen saatavilla olevia pieniä kielimalleja ja vertaa niiden parametrimääriä ja kyvykkyyksiä (30 minuuttia)
3. **Opiskelun suunnittelu**: Tutustu kurssin koko rakenteeseen ja laadi henkilökohtainen opiskeluaikataulusi (15 minuuttia)

### Lisämateriaalit

- [Edge AI -markkinoiden yleiskatsaus – McKinsey](https://www.mckinsey.com/capabilities/mckinsey-digital/our-insights/the-age-of-ai)
- [Pienet kielimallit – yleiskatsaus – Hugging Face](https://huggingface.co/blog/small-language-models)
- [Edge Computing Foundation](https://www.edgecomputing.org/)

## Moduuli 1: EdgeAI:n perusteet ja murros

### Keskeiset oppimistavoitteet

- Ymmärrä pilvipohjaisen ja reunalaskentaan perustuvan tekoälyn erot
- Hallitse keskeiset optimointitekniikat resurssirajoitteisiin ympäristöihin
- Analysoi EdgeAI-teknologioiden tosielämän sovelluksia
- Määritä EdgeAI-projektien kehitysympäristö

### Opiskelun painopistealueet

#### Osio 1: EdgeAI:n perusteet
- **Keskeiset käsitteet**: 
  - Reuna- ja pilvilaskennan toimintamallit
  - Mallien kvantisointitekniikat
  - Laitteistokiihdytyksen vaihtoehdot (NPU:t, GPU:t, CPU:t)
  - Yksityisyyden ja tietoturvan edut

- **Lisämateriaalit**:
  - [TensorFlow Lite -dokumentaatio](https://www.tensorflow.org/lite)
  - [ONNX Runtime GitHub](https://github.com/microsoft/onnxruntime)
  - [Edge Impulse -dokumentaatio](https://docs.edgeimpulse.com)

#### Osio 2: Tosielämän tapaustutkimukset
- **Keskeiset käsitteet**: 
  - Microsoft Phi- ja Mu-mallien ekosysteemi
  - Käytännön toteutukset eri toimialoilla
  - Käyttöönottoon liittyvät näkökohdat

#### Osio 3: Käytännön toteutusopas
- **Keskeiset käsitteet**: 
  - Kehitysympäristön määritys
  - Kvantisointi- ja optimointityökalut
  - EdgeAI-toteutusten arviointimenetelmät

#### Osio 4: Reunalaskennan käyttöönottolaitteisto
- **Keskeiset käsitteet**: 
  - Laitteistoalustojen vertailu
  - Tietylle laitteistolle tarkoitetut optimointistrategiat
  - Käyttöönottoon liittyvät näkökohdat

### Itsearviointikysymykset

1. Vertaa pilvipohjaisia ja reunalaskentaan perustuvia tekoälytoteutuksia.
2. Selitä kolme keskeistä tekniikkaa mallien optimointiin reunakäyttöönottoa varten.
3. Mitkä ovat tekoälymallien reunasuorituksen tärkeimmät edut?
4. Kuvaile mallin kvantisointiprosessi ja sen vaikutus suorituskykyyn.
5. Selitä, miten erilaiset laitteistokiihdyttimet (NPU:t, GPU:t, CPU:t) vaikuttavat EdgeAI:n käyttöönottoon.

### Käytännön harjoitukset

1. **Ympäristön nopea määritys**: Määritä minimaalinen kehitysympäristö keskeisillä paketeilla (30 minuuttia)
2. **Malleihin tutustuminen**: Lataa pieni esikoulutettu kielimalli ja tutki sitä (1 tunti)
3. **Peruskvantisointi**: Kokeile yksinkertaista kvantisointia pienelle mallille (1 tunti)

## Moduuli 2: Pienten kielimallien perusteet

### Keskeiset oppimistavoitteet

- Ymmärrä eri SLM-malliperheiden arkkitehtoniset periaatteet
- Vertaa mallien kyvykkyyksiä eri parametrimäärillä
- Arvioi malleja tehokkuuden, kyvykkyyksien ja käyttöönottovaatimusten perusteella
- Tunnista eri malliperheille sopivat käyttötapaukset

### Opiskelun painopistealueet

#### Osio 1: Microsoft Phi -malliperhe
- **Keskeiset käsitteet**: 
  - Suunnittelufilosofian kehitys
  - Tehokkuuslähtöinen arkkitehtuuri
  - Erityiskyvykkyydet

#### Osio 2: Qwen-malliperhe
- **Keskeiset käsitteet**: 
  - Avoimen lähdekoodin panokset
  - Skaalautuvat käyttöönottovaihtoehdot
  - Edistynyt päättelyarkkitehtuuri

#### Osio 3: Gemma-malliperhe
- **Keskeiset käsitteet**: 
  - Tutkimuslähtöinen innovointi
  - Multimodaaliset kyvykkyydet
  - Mobiilioptimointi

#### Osio 4: BitNET-malliperhe
- **Keskeiset käsitteet**: 
  - 1-bittinen kvantisointiteknologia
  - Päättelyn optimointikehys
  - Kestävyyteen liittyvät näkökohdat

#### Osio 5: Microsoft Mu -malli
- **Keskeiset käsitteet**: 
  - Laitekeskeinen arkkitehtuuri
  - Järjestelmäintegraatio Windowsiin
  - Yksityisyyttä suojaava toiminta

#### Osio 6: Phi-Silica
- **Keskeiset käsitteet**: 
  - NPU:lle optimoitu arkkitehtuuri
  - Suorituskykymittarit
  - Integrointi kehittäjille

### Itsearviointikysymykset

1. Vertaa Phi- ja Qwen-malliperheiden arkkitehtonisia lähestymistapoja.
2. Selitä, miten BitNETin kvantisointiteknologia eroaa perinteisestä kvantisoinnista.
3. Mitä ainutlaatuisia etuja Mu-malli tarjoaa Windows-integraatioon?
4. Kuvaile, miten Phi-Silica hyödyntää NPU-laitteistoa suorituskyvyn optimoinnissa.
5. Mikä malliperhe sopisi parhaiten mobiilisovellukseen, jonka verkkoyhteys on rajallinen, ja miksi?

### Käytännön harjoitukset

1. **Mallien vertailu**: Kahden eri SLM-mallin nopea vertailutesti (1 tunti)
2. **Yksinkertainen tekstin generointi**: Tekstin generoinnin perusratkaisu pienellä mallilla (1 tunti)
3. **Nopea optimointi**: Käytä yhtä optimointitekniikkaa päättelynopeuden parantamiseen (1 tunti)

## Moduuli 3: Pienten kielimallien käyttöönotto

### Keskeiset oppimistavoitteet

- Valitse sopivat mallit käyttöönottorajoitteiden perusteella
- Hallitse eri käyttöönottotilanteisiin sopivat optimointitekniikat
- Toteuta SLM-malleja sekä paikallisissa että pilviympäristöissä
- Suunnittele EdgeAI-sovelluksille tuotantovalmiit määritykset

### Opiskelun painopistealueet

#### Osio 1: SLM-mallien edistynyt opiskelu
- **Keskeiset käsitteet**: 
  - Parametrien luokittelukehys
  - Edistyneet optimointitekniikat
  - Mallien hankintastrategiat

#### Osio 2: Käyttöönotto paikallisessa ympäristössä
- **Keskeiset käsitteet**: 
  - Käyttöönotto Ollama-alustalla
  - Microsoft Foundry Local -ratkaisut
  - Kehysten vertaileva analyysi

#### Osio 3: Kontitettuun pilviympäristöön käyttöönotto
- **Keskeiset käsitteet**: 
  - vLLM:n suorituskykyinen päättely
  - Konttien orkestrointi
  - ONNX Runtime -toteutus

### Itsearviointikysymykset

1. Mitä tekijöitä tulisi huomioida valittaessa paikallisen ja pilvipohjaisen käyttöönoton välillä?
2. Vertaa Ollamaa ja Microsoft Foundry Localia käyttöönottovaihtoehtoina.
3. Selitä kontituksen edut SLM-mallien käyttöönotossa.
4. Mitä keskeisiä suorituskykymittareita tulisi seurata reunalle käyttöönotetussa SLM-mallissa?
5. Kuvaile koko käyttöönottotyönkulku mallin valinnasta tuotantototeutukseen.

### Käytännön harjoitukset

1. **Paikallisen käyttöönoton perusteet**: Ota yksinkertainen SLM-malli käyttöön Ollamalla (1 tunti)
2. **Suorituskyvyn tarkistus**: Suorita nopea vertailutesti käyttöönottamallasi mallilla (30 minuuttia)
3. **Yksinkertainen integrointi**: Luo minimaalinen sovellus, joka käyttää käyttöönottamaasi mallia (1 tunti)

## Moduuli 4: Mallimuotojen muuntaminen ja kvantisointi

### Keskeiset oppimistavoitteet

- Hallitse edistyneet kvantisointitekniikat 1-bittisestä 8-bittiseen tarkkuuteen
- Ymmärrä muotojen muuntamisstrategiat (GGUF, ONNX)
- Toteuta optimointia kuudella kehyksellä (Llama.cpp, Olive, OpenVINO, MLX, työnkulun yhdistäminen)
- Ota optimoidut mallit käyttöön tuotantovalmiissa reunaympäristöissä Intelin, Applen ja alustariippumattomalla laitteistolla

### Opiskelun painopistealueet

#### Osio 1: Kvantisoinnin perusteet
- **Keskeiset käsitteet**: 
  - Tarkkuustasojen luokittelukehys
  - Suorituskyvyn ja tarkkuuden väliset kompromissit
  - Muistijalanjäljen optimointi

#### Osio 2: Llama.cpp-toteutus
- **Keskeiset käsitteet**: 
  - Alustariippumaton käyttöönotto
  - GGUF-muodon optimointi
  - Laitteistokiihdytyksen tekniikat

#### Osio 3: Microsoft Olive -ohjelmistopaketti
- **Keskeiset käsitteet**: 
  - Laitteistotietoinen optimointi
  - Yritystason käyttöönotto
  - Automatisoidut optimointityönkulut

#### Osio 4: OpenVINO Toolkit
- **Keskeiset käsitteet**: 
  - Intel-laitteiston optimointi
  - Neuroverkkojen pakkauskehys (NNCF)
  - Alustariippumaton päättelyn käyttöönotto
  - OpenVINO GenAI LLM-mallien käyttöönottoon

#### Osio 5: Applen MLX-kehys
- **Keskeiset käsitteet**: 
  - Apple Silicon -optimointi
  - Yhtenäinen muistirakenne
  - LoRA-hienosäätöominaisuudet

#### Osio 6: Edge AI -kehitystyönkulun yhdistäminen
- **Keskeiset käsitteet**: 
  - Yhtenäinen työnkulkuarkkitehtuuri
  - Kehyksen valinnan päätöspuut
  - Tuotantovalmiuden validointi
  - Tulevaisuuden vaatimuksiin varautuvat strategiat

### Itsearviointikysymykset

1. Vertaa kvantisointistrategioita eri tarkkuustasoilla (1-bittisestä 8-bittiseen).
2. Selitä GGUF-muodon edut reunakäyttöönotossa.
3. Miten Microsoft Oliven laitteistotietoinen optimointi parantaa käyttöönoton tehokkuutta?
4. Mitä keskeisiä etuja OpenVINOn NNCF tarjoaa mallien pakkauksessa?
5. Kuvaile, miten Apple MLX hyödyntää yhtenäistä muistirakennetta optimoinnissa.
6. Miten työnkulun yhdistäminen auttaa valitsemaan optimaaliset optimointikehykset?

### Käytännön harjoitukset

1. **Mallin kvantisointi**: Käytä malliin eri kvantisointitasoja ja vertaa tuloksia (1 tunti)
2. **OpenVINO-optimointi**: Pakkaa malli Intel-laitteistoa varten NNCF:n avulla (1 tunti)
3. **Kehysten vertailu**: Testaa samaa mallia kolmessa eri optimointikehyksessä (1 tunti)
4. **Suorituskyvyn vertailuanalyysi**: Mittaa optimoinnin vaikutusta päättelynopeuteen ja muistin käyttöön (1 tunti)

## Moduuli 5: SLMOps – pienten kielimallien operointi

### Keskeiset oppimistavoitteet

- Ymmärrä SLMOps-elinkaaren hallinnan periaatteet
- Hallitse tislaus- ja hienosäätötekniikat reunalaitteille käyttöönottoa varten
- Toteuta tuotantokäyttöönoton strategioita valvonnan avulla
- Rakenna yritystason SLM-toiminnan ja ylläpidon työnkulkuja

### Opiskelun painopistealueet

#### Osio 1: SLMOpsin esittely
- **Keskeiset käsitteet**: 
  - SLMOpsin käynnistämä paradigman muutos tekoälytoiminnassa
  - Kustannustehokkuus ja tietosuoja ensin -arkkitehtuuri
  - Strategiset liiketoimintavaikutukset ja kilpailuedut

#### Osio 2: Mallin tislaus
- **Keskeiset käsitteet**: 
  - Tiedon siirtämisen tekniikat
  - Kaksivaiheisen tislausprosessin toteutus
  - Azure ML -tislaustyönkulut

#### Osio 3: Hienosäätöstrategiat
- **Keskeiset käsitteet**: 
  - Parametritehokas hienosäätö (PEFT)
  - Edistyneet LoRA- ja QLoRA-menetelmät
  - Usean sovittimen koulutus ja hyperparametrien optimointi

#### Osio 4: Tuotantokäyttöönotto
- **Keskeiset käsitteet**: 
  - Mallin muuntaminen ja kvantisointi tuotantokäyttöä varten
  - Foundry Local -käyttöönoton määritys
  - Suorituskyvyn vertailuanalyysi ja laadun validointi

### Itsearviointikysymykset

1. Miten SLMOps eroaa perinteisestä MLOpsista?
2. Selitä mallin tislauksen hyödyt reunalaitteille käyttöönotossa.
3. Mitkä ovat keskeiset seikat, jotka on otettava huomioon hienosäädettäessä SLM:iä resursseiltaan rajallisissa ympäristöissä?
4. Kuvaile reunalaitteiden tekoälysovellusten täydellinen tuotantokäyttöönoton työnkulku.

### Käytännön harjoitukset

1. **Perustason tislaus**: Luo pienempi malli suuremmasta opettajamallista (1 tunti)
2. **Hienosäätökoe**: Hienosäädä malli tiettyä toimialaa varten (1 tunti)
3. **Käyttöönoton työnkulku**: Määritä yksinkertainen CI/CD-työnkulku mallin käyttöönottoa varten (1 tunti)

## Moduuli 6: SLM-agenttijärjestelmät – tekoälyagentit ja funktiokutsut

### Keskeiset oppimistavoitteet

- Rakenna älykkäitä tekoälyagentteja reunaympäristöihin pienten kielimallien avulla
- Toteuta funktiokutsuominaisuuksia järjestelmällisillä työnkuluilla
- Hallitse Model Context Protocol (MCP) -integrointi työkalujen vakioituun käyttöön
- Luo kehittyneitä agenttijärjestelmiä mahdollisimman vähäisellä ihmisen väliintulolla

### Opiskelun painopistealueet

#### Osio 1: Tekoälyagentit ja SLM-perusteet
- **Keskeiset käsitteet**: 
  - Agenttien luokittelukehys (refleksi-, mallipohjaiset, tavoitepohjaiset ja oppivat agentit)
  - SLM- ja LLM-mallien kompromissien analyysi
  - Reunaympäristöjen agenttien suunnittelumallit
  - Agenttien resurssien optimointi

#### Osio 2: Pienten kielimallien funktiokutsut
- **Keskeiset käsitteet**: 
  - Järjestelmällisen työnkulun toteutus (aikomuksen tunnistus, JSON-tuloste, ulkoinen suoritus)
  - Alustakohtaiset toteutukset (Phi-4-mini, valitut Qwen-mallit, Microsoft Foundry Local)
  - Edistyneet esimerkit (moniagenttiyhteistyö, dynaaminen työkalujen valinta)
  - Tuotantokäytön huomioitavat seikat (rajoituspyynnöt, tarkastuslokit, turvatoimet)

#### Osio 3: Model Context Protocol (MCP) -integrointi
- **Keskeiset käsitteet**: 
  - Protokollan arkkitehtuuri ja kerroksittainen järjestelmäsuunnittelu
  - Tuki useille taustajärjestelmille (Ollama kehitykseen, vLLM tuotantokäyttöön)
  - Yhteysprotokollat (STDIO- ja SSE-tilat)
  - Käytännön sovellukset (verkon automaatio, tietojenkäsittely, API-integrointi)

### Itsearviointikysymykset

1. Mitkä ovat reunalaitteiden tekoälyagenttien keskeiset arkkitehtuurinäkökohdat?
2. Miten funktiokutsut parantavat agenttien ominaisuuksia?
3. Selitä Model Context Protocolin rooli agenttien välisessä viestinnässä.

### Käytännön harjoitukset

1. **Yksinkertainen agentti**: Rakenna perusmuotoinen tekoälyagentti, jossa on funktiokutsut (1 tunti)
2. **MCP-integrointi**: Toteuta MCP agenttisovelluksessa (30 minuuttia)

## Työpaja: Käytännön oppimispolku

### Keskeiset oppimistavoitteet

- Rakenna tuotantovalmiita tekoälysovelluksia Foundry Local SDK:n ja parhaiden käytäntöjen avulla
- Toteuta kattava virheenkäsittely ja käyttäjäpalautteen mallit
- Luo RAG-työnkulkuja laadunarvioinnin ja suorituskyvyn valvonnan avulla
- Kehitä moniagenttijärjestelmiä koordinaattorimallien avulla
- Hallitse älykäs mallien reititys tehtäväkohtaisen mallivalinnan toteuttamiseksi
- Ota käyttöön paikallisuutta painottavia tekoälyratkaisuja tietosuojaa turvaavilla arkkitehtuureilla

### Opiskelun painopistealueet

#### Istunto 01: Aloittaminen Foundry Localilla
- **Keskeiset käsitteet**:
  - FoundryLocalManager SDK:n integrointi ja automaattinen palveluiden etsintä
  - Perustason ja suoratoistavat keskustelutoteutukset
  - Virheenkäsittelyn mallit ja käyttäjäpalaute
  - Ympäristöön perustuva määritys

#### Istunto 02: Tekoälyratkaisujen rakentaminen RAG:n avulla
- **Keskeiset käsitteet**:
  - Muistissa olevat vektoriupotukset sentence-transformers-kirjastolla
  - RAG-työnkulun toteutus (haku → generointi)
  - Laadun arviointi RAGAS-mittareilla
  - Valinnaisten riippuvuuksien tuonnin turvallisuus

#### Istunto 03: Avoimen lähdekoodin mallit
- **Keskeiset käsitteet**:
  - Usean mallin vertailustrategiat
  - Viiveen ja läpimenon mittaaminen
  - Hallittu toiminnan heikkeneminen ja virheistä palautuminen
  - Suorituskyvyn vertailu malliperheiden välillä

#### Istunto 04: Huippumodernit mallit
- **Keskeiset käsitteet**:
  - SLM- ja LLM-mallien vertailumenetelmä
  - Tyyppivihjeet ja kattava tulosteen muotoilu
  - Mallikohtainen virheenkäsittely
  - Jäsennellyt tulokset analysointia varten

#### Istunto 05: Tekoälypohjaiset agentit
- **Keskeiset käsitteet**:
  - Moniagenttien orkestrointi koordinaattorimallilla
  - Agenttien muistin hallinta ja tilan seuranta
  - Työnkulun virheenkäsittely ja vaiheiden lokikirjaus
  - Suorituskyvyn valvonta ja tilastot

#### Istunto 06: Mallit työkaluina
- **Keskeiset käsitteet**:
  - Aikomuksen tunnistus ja hahmontunnistus
  - Avainsanoihin perustuvat mallien reititysalgoritmit
  - Monivaiheiset työnkulut (suunnittele → suorita → tarkenna)
  - Kattava funktioiden dokumentointi

### Itsearviointikysymykset

1. Miten FoundryLocalManager yksinkertaistaa palveluiden hallintaa manuaalisiin REST-kutsuihin verrattuna?
2. Selitä tuontiehtojen merkitys valinnaisille riippuvuuksille, kuten sentence-transformers-kirjastolle.
3. Millä strategioilla varmistetaan hallittu toiminnan heikkeneminen usean mallin vertailussa?
4. Miten koordinaattorimalli orkestroi useita erikoistuneita agentteja?
5. Kuvaile älykkään mallireitittimen osat.
6. Mitkä ovat tuotantovalmiin virheenkäsittelyn keskeiset elementit?

### Käytännön harjoitukset

1. **Keskustelusovellus**: Toteuta suoratoistava keskustelu virheenkäsittelyllä (45 minuuttia)
2. **RAG-työnkulku**: Rakenna minimaalinen RAG laadunarvioinnilla (1 tunti)
3. **Mallien vertailuanalyysi**: Vertaa vähintään kolmen mallin suorituskykyä (1 tunti)
4. **Moniagenttijärjestelmä**: Luo koordinaattori, jolla on kaksi erikoistunutta agenttia (1,5 tuntia)
5. **Älykäs reititin**: Rakenna tehtäväpohjainen mallivalinta (1 tunti)
6. **Tuotantokäyttöönotto**: Lisää valvonta ja kattava virheenkäsittely (45 minuuttia)

### Ajankäyttö

**Tiivistahtinen opiskelu (1 viikko)**:
- Päivä 1: Istunnot 01–02 (Keskustelu + RAG) - 3 tuntia
- Päivä 2: Istunnot 03–04 (Vertailuanalyysi + vertailu) - 3 tuntia
- Päivä 3: Istunnot 05–06 (Agentit + reititys) - 3 tuntia
- Päivä 4: Käytännön harjoitukset ja validointi – 2 tuntia

**Osa-aikainen opiskelu (2 viikkoa)**:
- Viikko 1: Istunnot 01–03
- Viikko 2: Istunnot 04–06 ja valitut harjoitukset

## Moduuli 7: EdgeAI-toteutusesimerkit

### Keskeiset oppimistavoitteet

- Hallitse Visual Studio Coden AI Toolkit kattavien EdgeAI-kehitystyönkulkujen toteuttamiseen
- Hanki asiantuntemusta Windows AI Foundry -alustasta ja NPU-optimointistrategioista
- Toteuta EdgeAI-ratkaisuja useilla laitteistoalustoilla ja käyttöönottotavoilla
- Rakenna tuotantovalmiita EdgeAI-sovelluksia alustakohtaisilla optimoinneilla

### Opiskelun painopistealueet

#### Osio 1: Visual Studio Coden AI Toolkit
- **Keskeiset käsitteet**: 
  - Kattava Edge AI -kehitysympäristö VS Codessa
  - Malliluettelo ja mallien etsintä reunalaitteille käyttöönottoa varten
  - Paikallisen testauksen, optimoinnin ja agenttien kehityksen työnkulut
  - Reunaympäristöjen suorituskyvyn valvonta ja arviointi

#### Osio 2: Windowsin EdgeAI-kehitysopas
- **Keskeiset käsitteet**: 
  - Kattava yleiskatsaus Windows AI Foundry -alustaan
  - Phi Silica API tehokkaaseen NPU-päättelyyn
  - Computer Vision API:t kuvankäsittelyyn ja OCR:ään
  - Foundry Local CLI paikalliseen kehitykseen ja testaukseen

#### Osio 3: Alustakohtaiset toteutukset
- **Keskeiset käsitteet**: 
  - Käyttöönotto NVIDIA Jetson Orin Nanolla (67 TOPS:n tekoälysuorituskyky)
  - Mobiilisovellukset .NET MAUIlla ja ONNX Runtime GenAIlla
  - Azure EdgeAI -ratkaisut pilvi- ja reunaympäristön hybridiarkkitehtuurilla
  - Windows ML -optimointi yleisellä laitetuella
  - Foundry Local -sovellukset tietosuojaa painottavalla RAG-toteutuksella

### Itsearviointikysymykset

1. Miten AI Toolkit tehostaa EdgeAI-kehitystyönkulkua?
2. Vertaa käyttöönottostrategioita eri laitteistoalustoilla.
3. Mitä etuja Windows AI Foundry tarjoaa reunalaitteiden kehitykseen?
4. Selitä NPU-optimoinnin rooli nykyaikaisissa reunalaitteiden tekoälysovelluksissa.
5. Miten Phi Silica API hyödyntää NPU-laitteistoa suorituskyvyn optimoinnissa?
6. Vertaa paikallisen ja pilvipohjaisen käyttöönoton hyötyjä tietosuojan kannalta arkaluonteisissa sovelluksissa.

### Käytännön harjoitukset

1. **AI Toolkitin käyttöönotto**: Määritä AI Toolkit ja optimoi malli (1 tunti)
2. **Windows AI Foundry**: Rakenna yksinkertainen Windows-tekoälysovellus Phi Silica APIlla (1 tunti)
3. **Monialustainen käyttöönotto**: Ota sama malli käyttöön kahdella eri alustalla (1 tunti)
4. **NPU-optimointi**: Testaa NPU-suorituskykyä Windows AI Foundry -työkaluilla (30 minuuttia)

## Moduuli 8: Microsoft Foundry Local – täydellinen kehittäjän työkalupakki (Modernisoitu)

### Keskeiset oppimistavoitteet

- Asenna ja määritä Foundry Local modernilla SDK-integroinnilla
- Toteuta edistyneitä moniagenttijärjestelmiä koordinaattorimallien avulla
- Rakenna älykkäitä mallireitittimiä automaattiseen, tehtäväpohjaiseen valintaan
- Ota käyttöön tuotantovalmiita tekoälyratkaisuja kattavalla valvonnalla
- Integroi Azure AI Foundryyn hybridiympäristöjen käyttöönottoskenaarioissa
- Hallitse moderneja SDK-malleja FoundryLocalManagerin ja OpenAI-asiakasohjelman avulla

### Opiskelun painopistealueet

#### Osio 1: Moderni asennus ja määritys
- **Keskeiset käsitteet**: 
  - FoundryLocalManager SDK:n integrointi
  - Automaattinen palveluiden etsintä ja kunnonvalvonta
  - Ympäristöön perustuvat määritysmallit
  - Tuotantokäyttöönoton huomioitavat seikat

#### Osio 2: Edistyneet moniagenttijärjestelmät
- **Keskeiset käsitteet**: 
  - Koordinaattorimalli erikoistuneine agentteineen
  - Hakuun, päättelyyn ja suorittamiseen erikoistuneet agentit
  - Palautesilmukan mekanismit tarkentamista varten
  - Suorituskyvyn valvonta ja tilastojen seuranta

#### Osio 3: Älykäs mallien reititys
- **Keskeiset käsitteet**: 
  - Avainsanapohjaiset mallinvalinta-algoritmit
  - Useiden mallien tuki (yleiskäyttö, päättely, koodi, luova työ)
  - Ympäristömuuttujien määritys joustavuutta varten
  - Palvelun kunnon tarkistus ja virheenkäsittely

#### Osio 4: Tuotantovalmis toteutus
- **Keskeiset käsitteet**: 
  - Kattava virheenkäsittely ja varamekanismit
  - Pyyntöjen valvonta ja suorituskyvyn seuranta
  - Vuorovaikutteiset Jupyter Notebook -esimerkit vertailuanalyyseineen
  - Integrointimallit olemassa olevien sovellusten kanssa

### Itsearviointikysymykset

1. Miten moderni FoundryLocalManager-lähestymistapa eroaa manuaalisista REST-kutsuista?
2. Selitä koordinaattorimalli ja sen tapa orkestroida erikoistuneita agentteja.
3. Miten älykäs reititin valitsee sopivat mallit kyselyn sisällön perusteella?
4. Mitkä ovat tuotantovalmiin tekoälyagenttijärjestelmän keskeiset osat?
5. Miten Foundry Local -palveluille toteutetaan kattava kunnonvalvonta?
6. Vertaa modernisoidun lähestymistavan etuja perinteisiin toteutusmalleihin.

### Käytännön harjoitukset

1. **Modernin SDK:n käyttöönotto**: Määritä FoundryLocalManager automaattisella palveluiden etsinnällä (30 minuuttia)
2. **Moniagenttijärjestelmä**: Suorita edistynyt koordinaattori erikoistuneine agentteineen (30 minuuttia)
3. **Älykäs reititys**: Testaa mallireititintä erityyppisillä kyselyillä (30 minuuttia)
4. **Vuorovaikutteinen tutustuminen**: Tutustu edistyneisiin ominaisuuksiin Jupyter Notebookien avulla (45 minuuttia)
5. **Tuotantokäyttöönotto**: Toteuta valvonta- ja virheenkäsittelymalleja (30 minuuttia)
6. **Hybridi-integrointi**: Määritä Azure AI Foundryn varakäyttöskenaariot (30 minuuttia)


## Ajankäytön opas

Suunnittele ajankäyttö valitsemiesi aiheiden ja käytännön harjoitusten mukaan. Säilö ei
tarjoa vahvistettua kokonaistuntimäärää kurssille ja työpajalle yhdessä.

| Aktiviteetti | Suositeltu painopiste |
|----------|-----------------|
| Keskeiset materiaalit | Lue oppimistavoitteitasi vastaavat moduulit. |
| Käytännön harjoitukset | Valitse käytettävissäsi oleville suoritusympäristöille ja laitteistoille sopivia harjoituksia. |
| Itsearviointi | Tarkista osaamisesi kunkin osion jälkeisillä kysymyksillä. |
| Pienoishanke | Sovella yhtä tai useampaa kurssin käsitettä pieneen käytännön projektiin. |

### Valitse oppimisen laajuus

**Lyhyeen johdantoon:**
- Lue johdanto ja valitse keskeisiä käsitteitä moduuleista 01–03.
- Tee yksi harjoitus, joka toimii käytettävissäsi olevassa ympäristössä.

**Kurssin yleiskatsaukseen:**
- Käy läpi moduulien 01–08 oppimistavoitteet.
- Valitse kiinnostuksesi mukaan käytännön harjoituksia ja pienoishanke.

**Syvällisempään harjoitteluun:**
- Tee oppituntien lisäksi valinnaisia esimerkkejä ja Notebook-harjoituksia.
- Sisällytä tarvittaessa työpaja tai WorkshopForAgentic-materiaalit.

## Keskeiset resurssit

Nämä huolellisesti valitut resurssit tarjoavat eniten hyötyä, kun opiskeluaikasi on rajallinen:

### Pakollinen dokumentaatio
- [ONNX Runtime -aloitusopas](https://onnxruntime.ai/docs/get-started/with-python.html) - Tehokkain mallin optimointityökalu
- [Ollama-pikaopas](https://github.com/ollama/ollama#get-started) - Nopein tapa ottaa SLM:t käyttöön paikallisesti
- [Microsoft Phi -mallit](https://ai.azure.com/explore/models?q=phi) - Selaa nykyistä Phi-malliluetteloa
- [OpenVINO-dokumentaatio](https://docs.openvino.ai/2025/index.html) - Intelin kattava optimointityökalupaketti
- [AI Toolkit for VS Code](https://code.visualstudio.com/docs/intelligentapps/overview) - Integroitu EdgeAI-kehitysympäristö
- [Windows AI Foundry](https://docs.microsoft.com/en-us/windows/ai/) - Windows-kohtainen EdgeAI-kehitysalusta

### Aikaa säästävät työkalut
- [Hugging Face Transformers](https://huggingface.co/docs/transformers/index) - Mallien nopea käyttö ja käyttöönotto
- [Gradio](https://www.gradio.app/docs/interface) - Tekoälydemojen käyttöliittymien nopea kehitys
- [Microsoft Olive](https://github.com/microsoft/Olive) - Mallien optimoinnin yksinkertaistaminen
- [Llama.cpp](https://github.com/ggml-ai/llama.cpp) - Tehokas päättely CPU:lla
- [OpenVINO NNCF](https://github.com/openvinotoolkit/nncf) - Neuroverkkojen pakkauskehys
- [OpenVINO GenAI](https://github.com/openvinotoolkit/openvino.genai) - Suurten kielimallien käyttöönottotyökalupaketti

## Pohja edistymisen seurantaan

Seuraa oppimisesi edistymistä tämän pohjan avulla:

| Moduuli | Suorituspäivä | Käytetyt tunnit | Tärkeimmät opit |
|--------|----------------|-------------|---------------|
| Moduuli 0: EdgeAI:n esittely | | | |
| Moduuli 1: EdgeAI:n perusteet | | | |
| Moduuli 2: SLM-mallien perusteet | | | |
| Moduuli 3: SLM-mallien käyttöönotto | | | |
| Moduuli 4: Mallien optimointi | | | |
| Moduuli 5: SLMOps | | | |
| Moduuli 6: Tekoälyagentit | | | |
| Moduuli 7: Kehitystyökalut | | | |
| Työpaja: Käytännön harjoittelu | | | |
| Moduuli 8: Foundry Local -työkalupaketti | | | |
| Käytännön harjoitukset | | | |
| Miniprojekti | | | |

## Miniprojekti-ideoita

Toteuta jokin näistä projekteista harjoitellaksesi EdgeAI-konsepteja (kukin kestää arviolta 2–4 tuntia):

### Aloittelijaprojektit (kukin kestää 2–3 tuntia)
1. **Edge-tekstin avustaja**: Luo yksinkertainen offline-tekstintäydennystyökalu pienellä kielimallilla
2. **Mallien vertailunäkymä**: Luo yksinkertainen visualisointi eri SLM-mallien suorituskykymittareista
3. **Optimointikoe**: Mittaa eri kvantisointitasojen vaikutus samaan perusmalliin

### Keskitason projektit (kukin kestää 3–4 tuntia)
4. **AI Toolkit -työnkulku**: Optimoi ja ota malli käyttöön alusta loppuun VS Code AI Toolkitin avulla
5. **Windows AI Foundry -sovellus**: Luo Windows-sovellus Phi Silica API:n ja NPU-optimoinnin avulla
6. **Monialustainen käyttöönotto**: Ota sama optimoitu malli käyttöön Windowsissa (OpenVINOlla) ja mobiilissa (.NET MAUIlla)
7. **Funktiokutsuja käyttävä agentti**: Luo edge-käyttötapauksiin tekoälyagentti, joka pystyy kutsumaan funktioita

### Edistyneet integraatioprojektit (kukin kestää 4–5 tuntia)
8. **OpenVINO-optimointiputki**: Toteuta mallin täydellinen optimointi NNCF:n ja GenAI-työkalupaketin avulla
9. **SLMOps-putki**: Toteuta mallin koko elinkaari koulutuksesta edge-käyttöönottoon
10. **Monimallinen edge-järjestelmä**: Ota edge-laitteistossa käyttöön useita erikoistuneita malleja, jotka toimivat yhdessä
11. **MCP-integraatiojärjestelmä**: Luo työkalujen kanssa vuorovaikuttava agenttijärjestelmä Model Context Protocolin avulla

## Viitteet

- Microsoft Learn (Foundry Local)
  - Yleiskatsaus: https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/
  - Aloitusopas: https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/get-started
  - CLI-viite: https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/reference/reference-cli
  - Integrointi päättely-SDK:ihin: https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
  - Open WebUI -ohje: https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/how-to/how-to-chat-application-with-open-web-ui
  - Hugging Face -mallien kääntäminen: https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models
- Azure AI Foundry
  - Yleiskatsaus: https://learn.microsoft.com/en-us/azure/ai-foundry/
  - Agenttien (yleiskatsaus): https://learn.microsoft.com/en-us/azure/ai-services/agents/overview
- Optimointi- ja päättelytyökalut
  - Microsoft Olive (dokumentaatio): https://microsoft.github.io/Olive/
  - Microsoft Olive (GitHub): https://github.com/microsoft/Olive
  - ONNX Runtime (aloitusopas): https://onnxruntime.ai/docs/get-started/with-python.html
  - ONNX Runtime Olive -integraatio: https://onnxruntime.ai/docs/performance/olive.html
  - OpenVINO (dokumentaatio): https://docs.openvino.ai/2025/index.html
  - Apple MLX (dokumentaatio): https://ml-explore.github.io/mlx/build/html/index.html
- Käyttöönottokehykset ja mallit
  - Llama.cpp: https://github.com/ggml-ai/llama.cpp
  - Hugging Face Transformers: https://huggingface.co/docs/transformers/index
  - vLLM (dokumentaatio): https://docs.vllm.ai/
  - Ollama (pika-aloitus): https://github.com/ollama/ollama#get-started
- Kehittäjän työkalut (Windows ja VS Code)
  - AI Toolkit for VS Code: https://learn.microsoft.com/en-us/azure/ai-toolkit/overview
  - Windows ML (yleiskatsaus): https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/overview

## Oppimisyhteisö

Osallistu keskusteluun ja tutustu muihin oppijoihin:
- GitHub-keskustelut [EdgeAI for Beginners -tietovarastossa](https://github.com/microsoft/edgeai-for-beginners/discussions)
- [Microsoft Tech Community](https://techcommunity.microsoft.com/)
- [Stack Overflow](https://stackoverflow.com/questions/tagged/edge-ai)

## Yhteenveto

EdgeAI tuo tekoälyominaisuudet lähemmäs niitä käyttäviä laitteita ja palveluita. Tämä opas auttaa sinua luomaan perustan, harjoittelemaan valikoitujen esimerkkien avulla ja tutustumaan edistyneisiin aiheisiin omaan tahtiisi.

Kurssi on tarkoituksella tiivis ja keskittyy tärkeimpiin käsitteisiin, jotta voit hankkia arvokasta osaamista nopeasti ilman kohtuuttoman suurta ajallista panostusta. Muista, että käytännön harjoittelu, myös yksinkertaisten esimerkkien avulla, on avain oppimasi vahvistamiseen.

Mukavia oppimishetkiä!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->