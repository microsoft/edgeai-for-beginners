# Windows 11 pokalbių pavyzdys – Foundry Local

Šiame „Electron“ pavyzdyje pateikiama nedidelė darbalaukio pokalbių sąsaja modeliui, veikiančiam
jūsų kompiuteryje. „Electron“ sujungia žiniatinklio sąsają su darbalaukio programa.
Pradėkite čia, kad susipažintumėte su modelio įkėlimu, pokalbių užklausomis ir apribotu tiltu
tarp sąsajos ir pagrindinio programos proceso.

Šiame pavyzdyje naudojamas „Foundry Local“ „JavaScript“ SDK **2.5.0**. Jis paleidžia pasirenkamą SDK
vietinę HTTP paslaugą ir siunčia su „OpenAI“ suderinamas užklausas naudodamas **išspręstą modelio
ID**, o ne katalogo pseudonimą. Nenaudojamas debesijos modelis ir nereikia debesijos rakto.

## Būtinosios sąlygos

Naudokite „Windows 11“ x64 arba ARM64 aparatinėje įrangoje, turinčioje bent 8 GB RAM ir 10 GB laisvos
vietos diske. Didesniems modeliams reikia daugiau atminties. Norint įdiegti
priklausomybes ir atsisiųsti modelį, reikalinga interneto prieiga; atsakymai generuojami vietoje.

Įdiekite [Node.js 26 LTS](https://nodejs.org/en/download) su npm **11.21.3 arba naujesne versija**,
ir Git. Toliau nurodytiems patikrinimams naudotos Node.js 26.15.0 ir npm 11.21.3. Paketas
palaiko Node.js 22.12 ar naujesnę versiją, tačiau naudokite palaikomą LTS laidą, o ne
nebepalaikomą laidą. „Electron“ yra projekto priklausomybė, todėl nereikia visuotinai įdiegti
„Electron“.

Jei norite pasirinktinai tikrinti katalogą komandų eilutėje, įdiekite „Foundry Local“ **2.5.0**
vadovaudamiesi instrukcijomis, pateiktomis [„Foundry Local“](https://foundrylocal.ai).
Programa naudoja atskirą SDK tvarkytuvę; paleidus atskirą CLI serverį programos
galinis taškas nesukonfigūruojamas.

## Paruošimas ir paleidimas

Atidarykite „PowerShell“ klonuotoje saugykloje, tada pereikite į pavyzdžio katalogą.
Toliau vykdykite komandas šiame kataloge, kad jos naudotų pavyzdžio manifestą.

```powershell
cd Module08\samples\08
npm ci
npm start
```

`npm ci` įdiegia tikslias priklausomybių versijas iš `package-lock.json`. Manifeste
taip pat įrašytas patvirtinimas dėl „Foundry Local“ savųjų komponentų diegimo scenarijaus, skirtas naujesnėms npm laidoms.
Šis pavyzdys kuria NSIS diegimo programas ir nešiojamuosius vykdomuosius failus, todėl jam nereikia „electron-builder“ Squirrel diegimo programos paketų.
Šis pavyzdys
nustato `.npmrc` reikšmę `legacy-peer-deps=true`, kuri neleidžia npm automatiškai įdiegti
šių nenaudojamų papildomų priklausomybių paketų. npm komandas vykdykite iš šio katalogo,
kad npm naudotų šį nustatymą.

Pirmą kartą paleidus atsisiunčiamas ir įkeliamas `qwen3-0.6b` modelis, o tada atidaromas langas.
Tai gali užtrukti kelias minutes. Katalogo pasiūla priklauso nuo jūsų aparatinės įrangos
ir gali keistis; vietinio modelio sąraše pateikimas negarantuoja jokios debesijos modelio gyvavimo ciklo
arba nebenaudojimo strategijos.

Pasirinkite **Vietinis modelis** ir **Įkelti modelį** norėdami pakeisti modelius. Įveskite klausimą ir
pasirinkite **Siųsti pranešimą**. Atsakymai rodomi, kai generavimas baigiamas (ši sąsaja
nerodo žetonų srautu). **Naujas pokalbis** išvalo dabartinio pokalbio kontekstą.
Pakeitus modelį taip pat pradedamas naujas pokalbis.

### Priklausomybių versijos

Užrakto faile įrašytos toliau pateiktos patikrintos versijos (patikrinta 2026 m. gruodžio 13 d.).
„Electron“ ir „OpenAI“ manifeste nurodytos su caret diapazonais, todėl atnaujinus užrakto failą leidžiami
atnaujinimai tos pačios pagrindinės versijos ribose. `npm ci`
ir toliau naudojamos patikrintos versijos.

| Paketas | Patikrinta versija | Patikrinta naujausia GA laida |
| --- | --- | --- |
| [„Electron“](https://github.com/electron/electron/releases) | 45.6.1 | 45.7.0 |
| [„OpenAI“ „JavaScript“ SDK](https://github.com/openai/openai-node/releases) | 7.71.0 | 7.74.0 |
| [„Foundry Local“ SDK](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0) | 2.5.0 | 2.5.0 |
| [electron-store](https://www.npmjs.com/package/electron-store) | 12.0.0 | 12.0.0 |
| [electron-window-state](https://www.npmjs.com/package/electron-window-state) | 5.0.3 | 5.0.3 |
| [electron-builder](https://github.com/electron-userland/electron-builder/releases) | 26.18.1 | 26.18.1 |

Naujausios GA „Electron“ 45.7.0 ir „OpenAI“ 7.74.0 laidos dar nebuvo
patikrintos su šiuo pavyzdžiu. Peržiūros paketų nereikia. Programa naudoja
„Node.js“ integruotą `crypto.randomUUID()` o ne atskirą UUID priklausomybę.

## Kaip veikia šis pavyzdys

Atvaizdavimo procesas yra „Electron“ rodomas tinklalapis. Jis negali tiesiogiai pasiekti „Node.js“ ar
modelio. Išankstinio įkėlimo scenarijus pateikia nedidelį tarpprocesinio
ryšio ((IPC)) metodų rinkinį, kad puslapis galėtų prašyti įkelti modelį ir vykdyti pokalbį.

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

SDK išsprendžia katalogo pseudonimą, atsisiunčia ir įkelia pasirinktą modelį bei
paleidžia įtaisytąją žiniatinklio paslaugą. Pagrindinis procesas perduoda `model.id` „OpenAI“ klientui.
Modelių nuorodos lieka pagrindiniame procese; per IPC tiltą perduodama tik nuoseklinama modelio
informacija.

„OpenAI“ SDK ir toliau palaiko `chat.completions.create()`, kuri atitinka „Foundry
Local“ `/v1/chat/completions` galinį tašką. Atnaujinus klientą nereikia
šio pavyzdžio perjungti prie debesijos API. `electron-store` dabar pateikia ES modulio
numatytąjį eksportą, pasiekiamą iš CommonJS pagrindinio proceso kaip `.default` .

## Kūrimas ir pakavimas

Naudokite kūrimo režimą, kad atidarytumėte „Electron“ kūrėjo įrankius. Vienetų testams naudojama „Node.js“
integruota testų vykdymo priemonė, todėl nereikia atskiros testavimo sistemos.

```powershell
npm run dev
npm test
npm run test:smoke
```

Dūmų testas paleidžia tikrą programą su laikinu nustatymų profiliu,
įkelia savąjį SDK, patikrina katalogą ir išankstinio įkėlimo tiltą, tada užbaigia darbą. Jis
neatsisiunčia modelio ir negeneruoja atsakymo, taip pat nepakeičia išsaugotų pokalbių.
Vienetų testai taip pat siunčia tikrą „OpenAI“ SDK užklausą vietiniam testavimo
serveriui; tai nėra modelio išvadų generavimo testas. Nėra sukonfigūruotos
„JavaScript“ kodo analizės komandos.

Kurkite „Windows“ versiją sistemoje „Windows“, naudodami tą pačią architektūrą kaip
kompiuterio, kuriame įdiegėte priklausomybes (x64 sistemoje x64, ARM64 sistemoje ARM64). SDK
diegimo veiksmas paruošia tai mašinai skirtas savąsias bibliotekas; nenaudokite jo
`node_modules` katalogo kitoje architektūroje. Naudojama numatytoji „Electron“ piktograma;
nereikia tinkintos piktogramos ar diegimo programos išteklių. „Electron“ programos archyvas
((ASAR)) šiame pavyzdyje išjungtas, kad SDK savųjų bibliotekų keliai rodytų į
tikrus failus diske.

```powershell
# Create an unpacked application in dist/
npm run pack

# Create Windows installers and a portable executable in dist/
npm run dist
```

Diegimo programos nep pasirašytos, o šis mokomasis pavyzdys neturi naujinimų
publikavimo paslaugos ar automatinio naujinimo priklausomybės. Tai nėra
gamybai paruošta programa.

Švarus diegimas sistemoje „Windows 11“ x64, visi 10 vienetų/API testų, „Electron“ dūmų
testas, savasis HTTP `/v1/models` galinis taškas, nesupakuota versija ir NSIS
bei nešiojamosios versijos pakavimas pavyko. Atnaujinus kūrimo įrankio priklausomybę, kaip aprašyta
toliau, švarus diegimas, vienetų/API testai, dūmų testas, nesupakuotos versijos
kūrimas ir NSIS bei nešiojamosios versijos pakavimas vėl pavyko. Nesupakuotoje versijoje
buvo tie patys failai kaip ir prieš atnaujinimą. Modelio atsisiuntimas ir pokalbio
išvadų generavimas, sugeneruoto vykdomojo failo diegimas ir ARM64 veikimas nebuvo
patikrinti.

### Kūrimo įrankių priklausomybių perrašymai

„electron-builder“ 26.18.1, naujausia stabili laida, priklauso nuo versijų
`tar`, `glob` ir `minimatch` kurios turi žinomų saugumo įspėjimų. Šie paketai naudojami tik
kūrimo įrankių, o ne veikiančios programos. Laukas `overrides` manifeste
nurodo `package.json` naudoti naujesnes versijas, kurias jau naudoja kita pagrindinė „electron-builder“
versija:

| Perrašymas | Poveikis |
| --- | --- |
| `@electron/asar` `^4.3.4` | Pakeičia `glob` 7 į `glob` 14.0.6 arba naujesnę versiją |
| `@electron/universal` `^3.0.6` | Naudoja ASAR 4; reikalinga tik universalioms „macOS“ versijoms kurti |
| `minimatch` `^11.0.8` vietoje `app-builder-lib` | Pakeičia „builder“ naudojamą `minimatch` 10 |
| `tar` `^8.0.2` versiją `app-builder-lib` | „builder“ ištraukia atsisiųstus kūrimo įrankius naudodamas `tar` |

Įrašas `node-gyp` išlaiko `node-gyp` ties `tar` 7. „node-gyp“ 12.4.0, kurį naudoja
`@electron/rebuild` 4.2.1, negali atsisiųsti „Node.js“ antraščių su `tar` 8.
„node-gyp“ 13.2.0 prideda `tar` 8 palaikymą. Kai ši versija bus pasiekiama, pridėkite
`node-gyp` `^13.2.0` perrašymą, pašalinkite `tar` 7 įrašą ir padidinkite
`engines.node` diapazoną, kad jis atitiktų „node-gyp“ 13 (`^22.22.2 || ^24.15.0 || >=26.0.0`).
Šiame pavyzdyje naudojamos iš anksto sukurtos savosios bibliotekos, todėl pakuojant „node-gyp“ nevykdomas.

Paleiskite `npm audit` ir patikrinkite priklausomybių saugumo įspėjimus. 2026 m. gruodžio 13 d. atliktas visas
auditas nurodė **1 aukšto lygio** radinį: `tar` 7.5.24, naudojamą tik per `node-gyp`
kurį `@electron/rebuild`. `npm audit --omit=dev` pranešta apie **nulį**. Ne
paleiskite `npm audit fix --force` aklai: tai gali pakeisti patikrintų įrankių grandinę.

## Trikčių šalinimas ir duomenų saugojimas

Jei paleisti nepavyksta, programa parodo klaidos dialogą. Patikrinkite pranešimą,
laisvą vietą diske, tinklo prieigą pradiniam atsisiuntimui ir modelių
katalogą. Galimus pseudonimus galite peržiūrėti naudodami `foundry model list` jei
įdiegtas pasirenkamas CLI. Jei numatytasis pseudonimas nepasiekiamas, prieš pirmą paleidimą
`model` pakeiskite numatytąją reikšmę faile `electron.js` .

Nustatymus ir pokalbių istoriją saugo `electron-store` „Electron“
naudotojo programos duomenų kataloge. Ši saugykla **nešifruojama**. Uždarius
programą, dabartinis modelis iškeliamas, o jo SDK tvarkytuvė sunaikinama.
Šiame mokomajame pavyzdyje neįveskite neskelbtinos informacijos.

Jei jau paleidote senesnę versiją, pakeitus pradinį kodą išsaugotas modelio pasirinkimas nepakeičiamas. Kai programa uždaryta, sukurkite atsarginę kopiją ir pašalinkite
jos
failą iš `config.json` arba `Foundry Local Chat` katalogo, esančio po
`foundry-local-chat-windows11` katalogu, `%APPDATA%` kad atkurtumėte nustatymus
ir istoriją. Tikslus katalogo pavadinimas priklauso nuo to, kaip buvo paleista „Electron“.

Perjungimas į debesiją, pokalbių eksportavimas, „Mica“ efektai, automatiniai naujinimai ir
galiniai testai šiame pavyzdyje neįgyvendinti ir nesukonfigūruoti. Jo
turinio saugumo politika blokuoja atvaizdavimo proceso tinklo ryšius; modelio užklausas
siunčia tik pagrindinis procesas.

## Tęskite mokymąsi

Peržiūrėkite [09 pavyzdį](../09/README.md) kelių agentų orkestravimui arba
[10 pavyzdį](../10/README.md) įrankių integravimui. SDK API aprašymą rasite
[„Foundry Local“ „JavaScript“ SDK v2 dokumentacijoje.](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->