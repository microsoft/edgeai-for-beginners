# Windows 11 -keskusteluesimerkki – Foundry Local

Tämä Electron-esimerkki tarjoaa pienen työpöytäkeskusteluliittymän mallille, joka toimii
tietokoneellasi. Electron yhdistää verkkokäyttöliittymän työpöytäsovellukseen.
Aloita tästä ja tutustu mallin lataamiseen, keskustelupyyntöihin sekä rajattuun siltaan
käyttöliittymän ja pääsovellusprosessin välillä.

Esimerkissä käytetään Foundry Localin JavaScript SDK:ta **2.5.0**. Se käynnistää SDK:n valinnaisen
paikallisen HTTP-palvelun ja lähettää OpenAI-yhteensopivia pyyntöjä käyttäen **selvitetyn mallin
tunnusta**, luettelon aliaksen sijaan. Esimerkki ei käytä pilvimallia eikä vaadi pilviavainta.

## Edellytykset

Käytä Windows 11:tä x64- tai ARM64-laitteistolla, jossa on vähintään 8 Gt RAM-muistia ja 10 Gt vapaata
tallennustilaa. Suuremmat mallit tarvitsevat enemmän muistia. Riippuvuuksien asentamiseen ja mallin
lataamiseen tarvitaan internetyhteys; vastaukset luodaan paikallisesti.

Asenna [Node.js 26 LTS](https://nodejs.org/en/download) ja npm **11.21.3 tai uudempi**,
sekä Git. Alla olevissa tarkistuksissa käytettiin Node.js-versiota 26.15.0 ja npm-versiota 11.21.3. Paketti
tukee Node.js-versiota 22.12 tai uudempaa, mutta käytä tuettua LTS-versiota elinkaarensa päättäneen
version sijaan. Electron on projektin riippuvuus, joten sinun ei tarvitse asentaa Electronia
globaalisti.

Asenna valinnaisia komentorivin luettelotarkistuksia varten Foundry Local **2.5.0**
seuraamalla ohjeita osoitteessa [Foundry Local](https://foundrylocal.ai).
Sovellus käyttää omaa SDK-hallintaansa; erillisen CLI-palvelimen käynnistäminen ei
määritä sovelluksen päätepistettä.

## Määritä ja käynnistä

Avaa PowerShell kloonatussa repositoriossa ja siirry sitten esimerkkihakemistoon.
Suorita seuraavat komennot tässä hakemistossa, jotta ne käyttävät esimerkin manifestia.

```powershell
cd Module08\samples\08
npm ci
npm start
```

`npm ci` asentaa tiedostossa määritetyt tarkat riippuvuusversiot `package-lock.json`.
Manifestiin on merkitty myös tarkistetun Foundry Localin natiiviasennuskomentosarjan hyväksyntä
npm:n uusille versioille. Tämä esimerkki luo NSIS-asennusohjelmia ja kannettavia
suoritettavia tiedostoja, joten se ei tarvitse electron-builderin Squirrel-asennuspaketteja.
Esimerkin `.npmrc` asettaa arvoksi `legacy-peer-deps=true`, mikä estää npm:ää asentamasta
näitä käyttämättömiä vertaisriippuvuuksia automaattisesti. Suorita npm-komennot tästä hakemistosta,
jotta npm käyttää tätä asetusta.

Ensimmäisellä käynnistyskerralla ladataan ja ladataan muistiin `qwen3-0.6b` ennen ikkunan avaamista.
Tämä voi kestää useita minuutteja. Luettelon saatavuus riippuu laitteistostasi
ja voi muuttua; paikallisen mallin näkyminen luettelossa ei takaa mitään pilvipalvelun elinkaareen
tai käytöstäpoistokäytäntöön liittyvää.

Valitse **Paikallinen malli** ja **Lataa malli** vaihtaaksesi mallia. Kirjoita kysymys ja
valitse **Lähetä viesti**. Vastaukset näkyvät, kun generointi on valmis (Tämä käyttöliittymä
ei näytä tokeneita virran mukana). **Uusi keskustelu** tyhjentää nykyisen keskustelun kontekstin.
Mallin vaihtaminen aloittaa myös uuden keskustelun.

### Riippuvuuksien versiot

Lukitustiedostoon on merkitty alla testatut versiot (tarkistettu 13. joulukuuta 2026).
Electron ja OpenAI käyttävät manifestissa caret-versiovälejä, joiden ansiosta päivitykset ovat mahdollisia
saman pääversion sisällä, kun päivität lukitustiedoston tarkoituksella. `npm ci`
käyttää edelleen testattuja versioita.

| Paketti | Testattu versio | Tarkistettu uusin vakaa GA-versio |
| --- | --- | --- |
| [Electron](https://github.com/electron/electron/releases) | 45.6.1 | 45.7.0 |
| [OpenAI JavaScript SDK](https://github.com/openai/openai-node/releases) | 7.71.0 | 7.74.0 |
| [Foundry Local SDK](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0) | 2.5.0 | 2.5.0 |
| [electron-store](https://www.npmjs.com/package/electron-store) | 12.0.0 | 12.0.0 |
| [electron-window-state](https://www.npmjs.com/package/electron-window-state) | 5.0.3 | 5.0.3 |
| [electron-builder](https://github.com/electron-userland/electron-builder/releases) | 26.18.1 | 26.18.1 |

Uusimpia vakaita Electron 45.7.0- ja OpenAI 7.74.0 -versioita ei ole vielä
vahvistettu tässä esimerkissä. Esikatselupaketteja ei tarvita. Sovellus käyttää
Node.js:n sisäänrakennettua `crypto.randomUUID()` erillisen UUID-riippuvuuden sijaan.

## Esimerkin toimintaperiaate

Renderer on Electronin sisällä näytettävä verkkosivu. Se ei pääse suoraan käsiksi Node.js:ään eikä
malliin. Preload-skripti tarjoaa rajatun joukon prosessien välisen
viestinnän (IPC) menetelmiä, joiden avulla sivu voi pyytää mallin lataamista ja keskustelua.

```text
08/
|-- README.md
|-- .npmrc                      Skips unused Squirrel peer packages
|-- package.json
|-- package-lock.json           Exact dependency versions and integrity hashes
|-- electron.js                 Main process, SDK manager, chat and local storage
|-- preload.js                  Restricted IPC bridge
|-- src/
|   |-- index.html              Chat form and model selector
|   |-- styles.css              System-font light/dark styling
|   `-- app.js                  Renderer events and conversation context
|-- scripts/
|   `-- smoke.cjs               Isolated Electron and native SDK startup check
`-- __tests__/
    |-- external-links.test.js  External-link policy regression tests
    `-- setup.test.js           Setup and preload contract checks
```

SDK selvittää luettelon aliaksen, lataa ja ottaa valitun mallin käyttöön sekä
käynnistää siihen sisältyvän verkkopalvelun. Pääprosessi välittää `model.id` OpenAI-asiakasohjelmalle.
Mallitunnisteet pysyvät pääprosessissa; IPC-sillan kautta siirretään vain sarjoitettavia mallitietoja.
vain sarjoitettavat mallitiedot kulkevat IPC-sillan kautta.

OpenAI SDK tukee edelleen `chat.completions.create()`, joka sopii yhteen Foundry
Localin `/v1/chat/completions` päätepisteen kanssa. Asiakasohjelman päivittäminen ei edellytä
tämän esimerkin siirtämistä pilvi-API:n käyttöön. `electron-store` tarjoaa nyt ES-moduulin
oletusviennin, jota CommonJS-pääprosessi käyttää muodossa `.default` .

## Kehitys ja paketoiminen

Käytä kehitystilaa avataksesi Electronin kehittäjätyökalut. Yksikkötestit käyttävät Node.js:n
sisäänrakennettua testiajuria eivätkä tarvitse erillistä testauskehystä.

```powershell
npm run dev
npm test
npm run test:smoke
```

Savukoe avaa varsinaisen sovelluksen väliaikaisella asetusten profiililla,
lataa natiivin SDK:n, tarkistaa luettelon ja preload-sillan ja sulkee sovelluksen. Se
ei lataa mallia eikä luo vastausta, eikä se muuta tallennettuja keskustelujasi.
Yksikkötestit lähettävät myös oikean OpenAI SDK -pyynnön paikalliselle testipalvelimelle;
tämä tarkistus ei testaa mallin päättelyä. JavaScriptin lint-komentoa ei ole
määritetty.

Luo Windows-koontiversio Windowsissa Windows-kohteita varten ja käytä samaa arkkitehtuuria kuin
riippuvuuksien asennuksessa käytetyssä koneessa (x64 x64-koneessa, ARM64 ARM64-koneessa). SDK:n
asennusvaihe valmistelee kyseisen koneen natiivikirjastot; älä käytä sen
`node_modules` hakemistoa toisella arkkitehtuurilla. Käytössä on Electronin oletuskuvake;
mukautettua kuvaketta tai asennusohjelman aineistoja ei tarvita. Tässä esimerkissä Electronin sovellusarkisto
(ASAR) ei ole käytössä, jotta SDK:n natiivikirjastopolut osoittavat
levyllä oleviin oikeisiin tiedostoihin.

```powershell
# Create an unpacked application in dist/
npm run pack

# Create Windows installers and a portable executable in dist/
npm run dist
```

Asennusohjelman tulostiedostoa ei ole allekirjoitettu, eikä tässä opetus-esimerkissä ole päivitysten
julkaisupalvelua tai automaattisen päivityksen riippuvuutta. Tämä ei ole
tuotantokäyttöön valmis sovellus.

Windows 11 x64:ssä puhdas asennus, kaikki 10 yksikkö-/API-testiä, Electronin savukoe,
natiivi HTTP- `/v1/models` päätepiste, purkamaton koontiversio sekä NSIS-
ja kannettava paketointi onnistuivat. Alla kuvatun koontityökalun riippuvuuspäivityksen
jälkeen puhdas asennus, yksikkö-/API-testit, savukoe, purettu
koontiversio sekä NSIS- ja kannettava paketointi onnistuivat uudelleen. Purettu koontiversio
sisälsi samat tiedostot kuin ennen päivitystä. Mallin lataamista ja keskustelun
päättelyä, luodun suoritettavan tiedoston asentamista ja ARM64-toimintaa ei ole
vahvistettu.

### Koontityökalun riippuvuuksien ohitukset

electron-builder 26.18.1, uusin vakaa versio, käyttää riippuvuuksinaan versioita
`tar`, `glob` ja `minimatch` joihin liittyy tunnettuja tietoturvaohjeita. Näitä paketteja
käyttävät vain koontityökalut, eivät käynnissä oleva sovellus. Kenttä `overrides` kenttä
tiedostossa `package.json` päivittää builderin uudempiin versioihin, joita electron-builderin
seuraava pääversio jo käyttää:

| Ohitus | Vaikutus |
| --- | --- |
| `@electron/asar` `^4.3.4` | Korvaa `glob` version 7 versiolla `glob` 14.0.6 tai uudemmalla |
| `@electron/universal` `^3.0.6` | Käyttää ASAR 4:ää; tarvitaan vain macOS:n universaalikoontiversioihin |
| `minimatch` `^11.0.8` versiolle `app-builder-lib` | Korvaa builderin käyttämän `minimatch` 10 |
| `tar` `^8.0.2` versiolle `app-builder-lib` | Builder purkaa ladatut koontityökalut käyttämällä `tar` |

Kohteen `node-gyp` merkintä pitää `node-gyp` versiossa `tar` 7. node-gyp 12.4.0, jota
`@electron/rebuild` 4.2.1 käyttää, ei pysty lataamaan Node.js-otsaketiedostoja, kun käytössä on `tar` 8.
node-gyp 13.2.0 lisää `tar` 8-tuen. Kun kyseinen versio on saatavilla, lisää
`node-gyp` `^13.2.0` ohitus, poista `tar` 7-merkintä ja nosta
`engines.node` versioalue vastaamaan node-gyp 13:a (`^22.22.2 || ^24.15.0 || >=26.0.0`).
Tässä esimerkissä käytetään valmiiksi koottuja natiivikirjastoja, joten paketointi ei suorita node-gypiä.

Suorita `npm audit` tarkistaaksesi riippuvuuksien tietoturvaohjeet. 13. joulukuuta 2026 koko
auditointi ilmoitti **yhden vakavan** havainnon: `tar` 7.5.24, jota käyttää vain `node-gyp`
versioon `@electron/rebuild`. `npm audit --omit=dev` ilmoitti **nolla**. Älä
suorita `npm audit fix --force` sokeasti: se voi muuttaa testattua työkaluketjua.

## Vianmääritys ja tietojen tallennus

Jos käynnistys epäonnistuu, sovellus näyttää virheilmoituksen. Tarkista viesti,
vapaa levytila, alkuperäisen latauksen edellyttämä verkkoyhteys sekä mallin
luettelo. Voit tarkastella käytettävissä olevia aliaksia komennolla `foundry model list` jos
valinnainen CLI on asennettu. Jos oletusalias ei ole saatavilla, päivitä oletusarvo
`model` tiedostossa `electron.js` ennen ensimmäistä käynnistystä.

Asetukset ja keskusteluhistoria tallentaa `electron-store` Electronin
käyttäjäkohtaisen sovellusdatakansioon. Tallennustila **ei ole salattu**. Sovelluksen sulkeminen
poistaa nykyisen mallin muistista ja hävittää sen SDK-hallinnan.
Älä syötä arkaluonteisia tietoja tähän opetus-esimerkkiin.

Jos olet jo käynnistänyt vanhemman version, lähdekoodin oletusarvon muuttaminen ei
korvaa tallennettua mallivalintaa. Sulje sovellus, varmuuskopioi sen tiedosto ja poista
tiedosto `config.json` kansiosta `Foundry Local Chat` tai
`foundry-local-chat-windows11` kansion alta `%APPDATA%` palauttaaksesi asetukset
ja historian. Kansion tarkka nimi riippuu siitä, miten Electron käynnistettiin.

Pilvipalveluun vaihtamista, keskustelujen vientiä, Mica-tehosteita, automaattisia päivityksiä ja
päästä päähän -testejä ei ole toteutettu tai määritetty tässä esimerkissä. Sen
sisällön suojauskäytäntö estää verkkoyhteydet rendereriltä; mallipyynnöt
lähetetään vain pääprosessista.

## Jatka tutustumista

Tutustu [esimerkkiin 09](../09/README.md) moniagenttiorkestroinnista tai
[esimerkkiin 10](../10/README.md) työkalujen integroinnista. SDK:n API-rajapintoja käsitellään
[Foundry Local JavaScript SDK v2 -dokumentaatiossa.](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->