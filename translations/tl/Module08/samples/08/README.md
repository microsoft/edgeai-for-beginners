# Halimbawang Chat para sa Windows 11 - Foundry Local

Nagbibigay ang halimbawang Electron na ito ng maliit na desktop chat interface para sa modelong tumatakbo
sa iyong computer. Pinagsasama ng Electron ang web interface at desktop application.
Magsimula rito upang tuklasin ang pag-load ng modelo, mga kahilingan sa chat, at isang pinaghihigpitang tulay
sa pagitan ng interface at proseso ng pangunahing application.

Gumagamit ang halimbawang ito ng Foundry Local JavaScript SDK **2.5.0**. Sinisimulan nito ang opsyonal na
lokal na HTTP service ng SDK at nagpapadala ng mga kahilingang tugma sa OpenAI gamit ang **nalutas na
ID ng modelo**, hindi ang alyas sa katalogo. Hindi ito gumagamit ng cloud model o nangangailangan ng cloud key.

## Mga Kinakailangan

Gumamit ng Windows 11 sa x64 o ARM64 na hardware, na may hindi bababa sa 8 GB RAM at 10 GB na bakanteng
espasyo sa storage. Mas maraming memory ang kailangan ng mas malalaking modelo. Kailangan ng internet access upang mag-install ng
mga dependency at mag-download ng modelo; lokal na ginagawa ang mga tugon.

I-install ang [Node.js 26 LTS](https://nodejs.org/en/download) gamit ang npm **11.21.3 o mas bago**,
at Git. Ginamit ang Node.js 26.15.0 at npm 11.21.3 para sa mga pagsusuring nasa ibaba. Sinusuportahan ng package
ang Node.js 22.12 o mas bago, ngunit gumamit ng suportadong LTS release sa halip na isang
release na end-of-life na. Dependency ng proyekto ang Electron, kaya hindi mo kailangan ng pandaigdigang
pag-install ng Electron.

Para sa opsyonal na mga pagsusuri sa katalogo gamit ang command line, i-install ang Foundry Local **2.5.0**
gamit ang mga tagubilin sa [Foundry Local](https://foundrylocal.ai).
Sariling SDK manager ang ginagamit ng application; hindi nito kino-configure ang endpoint ng application
ang pagsisimula ng hiwalay na CLI server.

## I-set up at patakbuhin

Buksan ang PowerShell sa iyong na-clone na repository, pagkatapos ay pumunta sa direktoryo ng sample.
Gawin ang mga susunod na command sa direktoryong ito upang gamitin ng mga ito ang manifest ng sample.

```powershell
cd Module08\samples\08
npm ci
npm start
```

`npm ci` ini-install ang mga eksaktong bersyon ng dependency sa `package-lock.json`. Itinatala rin ng
manifest ang pag-apruba sa nasuring Foundry Local native-install script
para sa mga kamakailang release ng npm. Gumagawa ang sample na ito ng mga NSIS installer at portable
executable, kaya hindi nito kailangan ang mga Squirrel installer package ng electron-builder.
Itinatakda ng `.npmrc` sample `legacy-peer-deps=true`, na pumipigil sa npm na awtomatikong mag-install ng
mga hindi ginagamit na peer package na iyon. Patakbuhin ang mga npm command mula sa direktoryong ito
upang magamit ng npm ang setting na iyon.

Sa unang paglunsad, ida-download at ilo-load ang `qwen3-0.6b` bago buksan ang window.
Maaaring tumagal ito nang ilang minuto. Nakadepende sa iyong hardware ang availability ng katalogo
at maaari itong magbago; hindi garantiya ng anumang patakaran sa lifecycle o paghinto ng suporta sa cloud
ang pagkakalista ng lokal na modelo.

Piliin ang **Lokal na modelo** at **I-load ang modelo** upang magpalit ng mga modelo. Maglagay ng tanong at
piliin ang **Ipadala ang mensahe**. Lilitaw ang mga tugon kapag nakumpleto na ang pagbuo (hindi
nagpapakita nang paisa-isa ang interface na ito ng mga token habang binubuo ang tugon). **Bagong pag-uusap** aalisin nito ang kasalukuyang konteksto ng chat.
Nagsisimula rin ng bagong pag-uusap ang pagpapalit ng modelo.

### Mga bersyon ng dependency

Itinatala sa lockfile ang mga bersyong sinubukan sa ibaba (sinuri noong 13 Disyembre 2026).
Gumagamit ang Electron at OpenAI ng mga caret range sa manifest, na nagpapahintulot ng mga update sa loob
ng parehong major version kapag sinadya mong i-update ang lockfile. `npm ci`
patuloy na gagamit ng mga bersyong sinubukan.

| Package | Sinubukang bersyon | Pinakabagong GA release na sinuri |
| --- | --- | --- |
| [Electron](https://github.com/electron/electron/releases) | 45.6.1 | 45.7.0 |
| [OpenAI JavaScript SDK](https://github.com/openai/openai-node/releases) | 7.71.0 | 7.74.0 |
| [Foundry Local SDK](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0) | 2.5.0 | 2.5.0 |
| [electron-store](https://www.npmjs.com/package/electron-store) | 12.0.0 | 12.0.0 |
| [electron-window-state](https://www.npmjs.com/package/electron-window-state) | 5.0.3 | 5.0.3 |
| [electron-builder](https://github.com/electron-userland/electron-builder/releases) | 26.18.1 | 26.18.1 |

Hindi pa nasusubukan sa sample na ito ang pinakabagong GA release na Electron 45.7.0 at OpenAI 7.74.0.
Hindi kailangan ang mga preview package. Ginagamit ng app ang
built-in na `crypto.randomUUID()` ng Node.js sa halip na hiwalay na UUID dependency.

## Paano magkakaugnay ang mga bahagi ng sample

Ang renderer ay ang web page na ipinapakita sa loob ng Electron. Hindi nito direktang maa-access ang Node.js o
ang modelo. Naglalantad ang preload script ng maliit na hanay ng mga paraan para sa inter-process
komunikasyon ((IPC)) upang makahiling ang page ng pag-load ng modelo at chat.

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

Nilulutas ng SDK ang alyas sa katalogo, dina-download at nilo-load ang napiling modelo, at
sinisimulan ang naka-embed nitong web service. Ipinapasa ng pangunahing proseso ang `model.id` sa OpenAI
client. Nananatili ang mga model handle sa pangunahing proseso; tanging impormasyong maaaring i-serialize ang dumaraan sa tulay ng IPC.
impormasyon ng modelo ang dumaraan sa tulay ng IPC.

Sinusuportahan pa rin ng OpenAI SDK ang `chat.completions.create()`, na tumutugma sa endpoint ng
Foundry `/v1/chat/completions` Local. Hindi kailangang
ilipat ang sample na ito sa cloud API kapag ina-update ang client. `electron-store` naglalantad na ngayon ng ES module
default export, na ina-access bilang `.default` mula sa CommonJS na pangunahing proseso.

## Pagbuo at pag-package

Gamitin ang development mode upang buksan ang mga developer tool ng Electron. Gumagamit ang mga unit test ng
built-in na test runner ng Node.js at hindi nangangailangan ng hiwalay na test framework.

```powershell
npm run dev
npm test
npm run test:smoke
```

Binubuksan ng smoke test ang aktuwal na application gamit ang pansamantalang profile ng mga setting,
nilo-load ang native SDK, sinusuri ang katalogo at preload bridge, at saka nagsasara. Hindi ito
nagda-download ng modelo o bumubuo ng tugon, at hindi nito binabago ang mga naka-save mong chat.
Nagpapadala rin ang mga unit test ng tunay na kahilingan mula sa OpenAI SDK sa lokal na test
server; hindi ito pagsubok sa inference ng modelo. Walang naka-configure na
JavaScript lint command.

Mag-build sa Windows para sa mga target ng Windows, gamit ang kaparehong arkitektura ng
machine kung saan mo inilagay ang mga dependency (x64 sa x64, ARM64 sa ARM64). Inihahanda ng
hakbang ng pag-install ng SDK ang mga native library para sa machine na iyon; huwag gamitin muli ang
`node_modules` direktoryo nito para sa ibang arkitektura. Ginagamit ang default na icon ng Electron;
hindi kailangan ng custom na icon o mga asset ng installer. Naka-disable ang application archive ng Electron na
(ASAR) para sa sample na ito upang tumukoy ang mga native library path ng SDK sa
mga aktuwal na file sa disk.

```powershell
# Create an unpacked application in dist/
npm run pack

# Create Windows installers and a portable executable in dist/
npm run dist
```

Unsigned ang output ng installer at walang serbisyo para sa pag-publish ng update o dependency sa awtomatikong updater ang pang-edukasyong sample na ito.
Hindi ito
application na handa para sa produksyon.

Sa Windows 11 x64, matagumpay ang malinis na pag-install, lahat ng 10 unit/API test, ang Electron smoke
test, ang native HTTP `/v1/models` endpoint, ang hindi pa naka-package na build, at ang parehong NSIS
at portable na pag-package. Pagkatapos ng update sa dependency ng build tool na inilalarawan
sa ibaba, matagumpay muli ang malinis na pag-install, mga unit/API test, smoke test, ang hindi pa naka-package na
build, at parehong NSIS at portable na pag-package. Naglalaman ang hindi pa naka-package na build
ng parehong mga file gaya noong bago ang update. Hindi pa nasusubukan ang pag-download ng modelo at inference ng chat,
pag-install ng ginawang executable, at pagpapatakbo sa ARM64.
Hindi pa napatutunayan ang mga ito.

### Mga override sa dependency ng build tool

Nakadepende ang electron-builder 26.18.1, ang pinakabagong stable release, sa mga bersyon ng
`tar`, `glob` at `minimatch` na may mga kilalang advisory. Ginagamit lamang ang mga package na ito ng
mga build tool, hindi ng tumatakbong application. Inililipat ng `overrides` field
sa `package.json` ang builder sa mas bagong mga bersyong ginagamit na ng susunod na major version ng electron-builder:
ang mga bersyong ito:

| Override | Epekto |
| --- | --- |
| `@electron/asar` `^4.3.4` | Pinapalitan ang `glob` 7 ng `glob` 14.0.6 o mas bago |
| `@electron/universal` `^3.0.6` | Gumagamit ng ASAR 4; kailangan lamang para sa mga macOS universal build |
| `minimatch` `^11.0.8` para sa `app-builder-lib` | Pinapalitan ang `minimatch` 10 |
| `tar` `^8.0.2` ng builder para sa `app-builder-lib` | Kinukuha ng builder ang mga na-download na build tool gamit ang `tar` |

Pinananatili ng `node-gyp` entry ang `node-gyp` sa `tar` 7. Hindi kayang mag-download ng mga Node.js header ang node-gyp 12.4.0, na ginagamit ng
`@electron/rebuild` 4.2.1, kapag may `tar` 8.
Nagdaragdag ang node-gyp 13.2.0 ng suporta para sa `tar` 8. Kapag available na ang bersyong iyon, magdagdag ng
`node-gyp` `^13.2.0` override, alisin ang entry na `tar` 7, at itaas ang
`engines.node` range upang tumugma sa node-gyp 13 (`^22.22.2 || ^24.15.0 || >=26.0.0`).
Gumagamit ang sample na ito ng mga prebuilt native library, kaya hindi nagpapatakbo ng node-gyp ang pag-package.

Patakbuhin ang `npm audit` upang suriin ang mga advisory ng dependency. Noong 13 Disyembre 2026, iniulat ng buong
audit ang **1 mataas na** finding: `tar` 7.5.24, na ginagamit lamang ng `node-gyp`
sa pamamagitan ng `@electron/rebuild`. `npm audit --omit=dev` iniulat na **sero**. Huwag
patakbuhin ang `npm audit fix --force` nang basta-basta: maaari nitong baguhin ang toolchain na nasubukan na.

## Pag-troubleshoot at pag-iimbak ng data

Kung mabigo ang pagsisimula, magpapakita ang application ng dialog ng error. Suriin ang mensahe,
bakanteng espasyo sa disk, access sa network para sa unang pag-download, at ang
katalogo ng modelo. Maaari mong siyasatin ang mga available na alyas gamit ang `foundry model list` kung naka-install ang
opsyonal na CLI. Kung hindi available ang default na alyas, i-update ang
`model` default sa `electron.js` bago ang unang paglunsad.

Iniimbak ang mga setting at kasaysayan ng pag-uusap ng `electron-store` sa direktoryo ng
data ng application ng bawat user sa Electron. Ang storage na ito ay **hindi naka-encrypt**. Kapag isinara ang
application, inaalis sa memorya ang kasalukuyang modelo at isinasara ang SDK manager nito.
Huwag maglagay ng sensitibong impormasyon sa pang-edukasyong sample na ito.

Kung naglunsad ka na ng mas lumang bersyon, hindi papalitan ng pagbabago sa default sa source code
ang naka-save na pagpili ng modelo. Kapag nakasara ang application, mag-backup at alisin ang
file nitong `config.json` mula sa `Foundry Local Chat` o
`foundry-local-chat-windows11` folder sa ilalim ng `%APPDATA%` upang i-reset ang mga setting
at kasaysayan. Nakadepende ang eksaktong pangalan ng folder sa paraan ng paglunsad sa Electron.

Hindi ipinapatupad o kino-configure ng sample na ito ang paglipat sa cloud, pag-export ng pag-uusap, mga Mica effect, awtomatikong update, at
mga end-to-end test. Hinaharangan ng
Content Security Policy nito ang mga koneksyon ng renderer sa network;
ang pangunahing proseso lamang ang nagpapadala ng mga kahilingan sa modelo.

## Magpatuloy sa pag-aaral

Tingnan ang [sample 09](../09/README.md) para sa orkestrasyon ng maraming ahente, o ang
[sample 10](../10/README.md) para sa integrasyon ng tool. Para sa mga API ng SDK, tingnan ang
[dokumentasyon ng Foundry Local JavaScript SDK v2](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->