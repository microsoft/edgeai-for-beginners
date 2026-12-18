# Windows 11 vestlusrakenduse näidis – Foundry Local

See Electroni näidis pakub väikest töölauavestluse liidest arvutis töötava mudeli jaoks
Electron ühendab veebiliidese töölauarakendusega.
Alusta siit, et uurida mudeli laadimist, vestluspäringuid ja piiratud silda
liidese ja põhirakenduse protsessi vahel.

Näidis kasutab Foundry Local JavaScripti SDK-d **2.5.0**. See käivitab SDK valikulise
kohaliku HTTP-teenuse ja saadab OpenAI-ga ühilduvaid päringuid, kasutades **lahendatud mudeli
ID-d**, mitte kataloogi aliast. See ei kasuta pilvemudelit ega vaja pilvevõtit.

## Eeltingimused

Kasuta x64- või ARM64-riistvaraga Windows 11 arvutit, millel on vähemalt 8 GB RAM-i ja 10 GB vaba
salvestusruumi. Suuremad mudelid vajavad rohkem mälu. Sõltuvuste installimiseks ja mudeli allalaadimiseks on vaja
Internetiühendust; vastused luuakse kohapeal.

Installi [Node.js 26 LTS](https://nodejs.org/en/download) koos npm-iga **versioon 11.21.3 või uuem**,
ja Git. Allolevate kontrollide tegemisel kasutati Node.js-i versiooni 26.15.0 ja npm-i versiooni 11.21.3. Pakett
toetab Node.js-i versiooni 22.12 või uuemat, kuid kasuta toetatud LTS-versiooni, mitte
elutsükli lõppu jõudnud versiooni. Electron on projekti sõltuvus, seega pole vaja
Electronit globaalselt installida.

Valikuliste käsurea kataloogikontrollide jaoks installi Foundry Local **2.5.0**
järgides juhiseid lehel [Foundry Local](https://foundrylocal.ai).
Rakendus kasutab oma SDK-haldurit; eraldi CLI-serveri käivitamine ei
konfigureeri rakenduse lõpp-punkti.

## Seadistamine ja käivitamine

Ava PowerShell kloonitud hoidlas ja liigu seejärel näidise kataloogi.
Käivita edasised käsud selles kataloogis, et need kasutaksid näidise manifesti.

```powershell
cd Module08\samples\08
npm ci
npm start
```

`npm ci` installib sõltuvuste täpsed versioonid failist `package-lock.json`.
Manifestis on kirjas ka üle vaadatud Foundry Locali natiivse installiskripti heakskiit
npm-i uuemate versioonide jaoks. See näidis loob NSIS-i installiprogramme ja kaasaskantavaid
käivitatavaid faile, seega pole electron-builderi Squirrel-installiprogrammi pakette vaja.
Näidise `.npmrc` määrab `legacy-peer-deps=true`, mis takistab npm-il automaatselt installimast
neid kasutamata kaaslastepakette. Käivita npm-i käsud sellest kataloogist,
et npm kasutaks seda seadet.

Esimesel käivitamisel laaditakse alla ja laaditakse mudel `qwen3-0.6b` enne akna avamist.
Selleks võib kuluda mitu minutit. Kataloogi saadavus sõltub sinu riistvarast
ja võib muutuda; kohalikus mudelikataloogis loetletud mudel ei taga mingit pilve elutsükli
ega aegumise poliitikat.

Vali **Kohalik mudel** ja **Laadi mudel** mudelite vahetamiseks. Sisesta küsimus ja
vali **Saada sõnum**. Vastused ilmuvad, kui genereerimine on lõppenud (see liides
ei kuva märke voogedastusena). **Uus vestlus** tühjendab praeguse vestluse konteksti.
Mudelite vahetamine alustab samuti uut vestlust.

### Sõltuvuste versioonid

Lukufailis on kirjas allpool testitud versioonid (kontrollitud 13. detsembril 2026).
Electroni ja OpenAI versioonivahemikes kasutatakse caret-märgistust, mis võimaldab uuendusi
sama põhiversiooni piires, kui lukufaili teadlikult uuendad. `npm ci`
kasutab jätkuvalt testitud versioone.

| Pakett | Testitud versioon | Kontrollitud uusim GA-versioon |
| --- | --- | --- |
| [Electron](https://github.com/electron/electron/releases) | 45.6.1 | 45.7.0 |
| [OpenAI JavaScripti SDK](https://github.com/openai/openai-node/releases) | 7.71.0 | 7.74.0 |
| [Foundry Locali SDK](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0) | 2.5.0 | 2.5.0 |
| [electron-store](https://www.npmjs.com/package/electron-store) | 12.0.0 | 12.0.0 |
| [electron-window-state](https://www.npmjs.com/package/electron-window-state) | 5.0.3 | 5.0.3 |
| [electron-builder](https://github.com/electron-userland/electron-builder/releases) | 26.18.1 | 26.18.1 |

Electroni uusimaid GA-versioone 45.7.0 ja OpenAI versiooni 7.74.0 pole selle näidisega veel
valideeritud. Eelvaatepakette pole vaja. Rakendus kasutab Node.js-i sisseehitatud
moodulit `crypto.randomUUID()` eraldi UUID-sõltuvuse asemel.

## Kuidas näidis kokku sobib

Renderdaja on veebileht, mida Electronis kuvatakse. Sellel pole otsest juurdepääsu Node.js-ile ega
mudelile. Eellaadimisskript avaldab väikese hulga protsessidevahelise
side (IPC) meetodeid, mille abil leht saab taotleda mudeli laadimist ja vestlust.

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

SDK lahendab kataloogi aliase, laadib alla ja laadib valitud mudeli ning
käivitab oma veebiteenuse. Põhiprotsess edastab `model.id` OpenAI
kliendile. Mudeliobjektid jäävad põhiprotsessi; IPC-silla kaudu liigub ainult järjestatav mudeli
teave.

OpenAI SDK toetab endiselt `chat.completions.create()`i, mis ühildub Foundry
Locali `/v1/chat/completions` lõpp-punktiga. Kliendi uuendamine ei nõua
selle näidise pilve-API-le üleviimist. `electron-store` avaldab nüüd ES-mooduli
vaikimisi ekspordi, millele pääseb CommonJS-i põhiprotsessist ligi nii: `.default` .

## Arendamine ja pakendamine

Kasuta arendusrežiimi, et avada Electroni arendajatööriistad. Ühiktestides kasutatakse Node.js-i
sisseehitatud testikäivitit ja eraldi testimisraamistikku pole vaja.

```powershell
npm run dev
npm test
npm run test:smoke
```

Suitsutest avab päris rakenduse ajutise seadete profiiliga,
laadib natiivse SDK, kontrollib kataloogi ja eellaadimissilda ning sulgeb rakenduse. See
ei laadi alla mudelit ega genereeri vastust ning jätab sinu salvestatud vestlused
muutmata. Ühiktestid saadavad päris OpenAI SDK päringu kohalikku test
serverisse; see kontroll ei testi mudeli järeldamist. Seadistatud
JavaScripti lintimiskäsku pole.

Loo Windowsi sihtvariantide jaoks järgud Windowsis, kasutades sama arhitektuuri nagu
arvutis, kuhu sõltuvused installisid (x64 x64-arvutil, ARM64 ARM64-arvutil). SDK
installimisetapp valmistab selle arvuti jaoks ette natiivteegid; ära kasuta selle
`node_modules` kataloogi teise arhitektuuri jaoks uuesti. Kasutusel on Electroni vaikeikoon;
kohandatud ikooni ega installiprogrammi varasid pole vaja. Selle näidise puhul on Electroni rakenduse arhiiv
(ASAR) keelatud, et SDK natiivteegi teed osutaksid
kettal asuvatele pärisfailidele.

```powershell
# Create an unpacked application in dist/
npm run pack

# Create Windows installers and a portable executable in dist/
npm run dist
```

Installiprogramm pole allkirjastatud ning sellel õppenäidisel pole uuenduste
avaldamise teenust ega automaatse uuendamise sõltuvust. See pole
tootmiskasutuseks valmis rakendus.

Windows 11 x64-s läbisid puhta installi, kõik 10 ühiku/API testi, Electroni suitsu
testi, natiivse HTTP `/v1/models` lõpp-punkti, lahtipakitud järgu ning nii NSIS-i
kui ka kaasaskantava pakendamise kontrollid. Allpool kirjeldatud ehitustööriista sõltuvuse uuendamise järel
läbisid puhta installi, ühiku/API testid, suitsutest, lahtipakitud
järk ning nii NSIS-i kui ka kaasaskantava pakendamise kontrollid uuesti. Lahtipakitud järk
sisaldas samu faile mis enne uuendust. Mudeli allalaadimist ja vestluse
järeldamist, loodud käivitatava faili installimist ning ARM64-kasutust pole
valideeritud.

### Ehitustööriista sõltuvuste ülekirjutused

electron-builder 26.18.1, uusim stabiilne versioon, sõltub versioonidest
`tar`, `glob` ja `minimatch` mille kohta on teadaolevaid turvanõrkuste teateid. Neid pakette
kasutavad ainult ehitustööriistad, mitte töötav rakendus. Väli `overrides` väljal
sõltuvustes `package.json` viib ehitaja üle uuematele versioonidele, mida electron-builderi
järgmine põhiversioon juba kasutab:

| Ülekirjutus | Mõju |
| --- | --- |
| `@electron/asar` `^4.3.4` | Asendab `glob` versiooni 7 versiooniga `glob` 14.0.6 või uuem |
| `@electron/universal` `^3.0.6` | Kasutab ASAR 4; vajalik ainult macOS-i universaalsete järkude jaoks |
| `minimatch` `^11.0.8` jaoks `app-builder-lib` | Asendab ehitaja `minimatch` 10 |
| `tar` `^8.0.2` jaoks `app-builder-lib` | Ehitaja pakib allalaaditud ehitustööriistad lahti, kasutades `tar` |

Värskendus `node-gyp` kirje hoiab `node-gyp` versioonil `tar` 7. node-gyp 12.4.0, mida kasutab
`@electron/rebuild` 4.2.1, ei saa alla laadida Node.js-i päiseid, kui kasutatakse `tar` 8.
node-gyp 13.2.0 lisab `tar` 8 toe. Kui see versioon on saadaval, lisa
`node-gyp` `^13.2.0` ülekirjutus, eemalda `tar` 7 kirje ja suurenda
`engines.node` vahemikku, et see vastaks node-gyp 13-le (`^22.22.2 || ^24.15.0 || >=26.0.0`).
See näidis kasutab eelehitatud natiivteeke, seega ei käivitata pakkimisel node-gyp-i.

Käivita `npm audit` sõltuvuste turvanõuannete kontrollimiseks. 13. detsembril 2026 teatas täielik
audit **ühest kõrge raskusastmega** leiust: `tar` 7.5.24, mida kasutab ainult `node-gyp`
kaudselt, sõltuvuse kaudu `@electron/rebuild`. `npm audit --omit=dev` teatas **nullist**. Ära
käivita `npm audit fix --force` pimesi: see võib muuta testitud tööriistaahelat.

## Tõrkeotsing ja andmete salvestamine

Kui käivitamine nurjub, kuvab rakendus veadialoogi. Kontrolli teadet,
vaba kettaruumi, esialgseks allalaadimiseks vajalikku võrguühendust ja mudeli
kataloogi. Saad saadaolevaid aliaseid vaadata käsuga `foundry model list` kui
valikuline CLI on installitud. Kui vaikealias pole saadaval, muuda
`model` vaikeväärtust failis `electron.js` enne esimest käivitamist.

Seaded ja vestluste ajalugu salvestatakse `electron-store` abil Electroni
kasutajapõhises rakenduseandmete kataloogis. Need andmed pole **krüpteeritud**. Rakenduse sulgemisel
laaditakse praegune mudel maha ja kõrvaldatakse SDK-haldur.
Ära sisesta sellesse õppenäidisesse tundlikku teavet.

Kui oled juba käivitanud vanema versiooni, ei asenda lähtekoodi vaikeväärtuse muutmine
salvestatud mudelivalikut. Kui rakendus on suletud, varunda ja eemalda selle
fail `config.json` asukohast `Foundry Local Chat` või
`foundry-local-chat-windows11` kaustast asukohas `%APPDATA%` seadete
ja ajaloo lähtestamiseks. Täpne kaustanimi sõltub sellest, kuidas Electron käivitati.

See näidis ei rakenda ega seadista pilveteenusele lülitamist, vestluste eksportimist, Mica-efekte, automaatseid uuendusi ega
otsast lõpuni teste. Selle
sisupoliitika blokeerib renderdaja võrguühendused; mudelipäringuid
saadab ainult põhiprotsess.

## Jätka õppimist

Tutvu [näidisega 09](../09/README.md) mitme agendi orkestreerimise kohta või
[näidisega 10](../10/README.md) tööriistade integreerimise kohta. SDK API-de kohta leiad teavet
[Foundry Locali JavaScripti SDK v2 dokumentatsioonist.](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->