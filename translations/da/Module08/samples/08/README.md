# Windows 11-chat-eksempel – Foundry Local

Dette Electron-eksempel giver en lille desktop-chatgrænseflade til en model, der kører
på din computer. Electron kombinerer en webgrænseflade med et desktopprogram.
Start her for at udforske indlæsning af modeller, chatforespørgsler og en begrænset bro
mellem grænsefladen og hovedprogrammets proces.

Eksemplet bruger Foundry Local JavaScript SDK **2.5.0**. Det starter SDK'ets valgfrie
lokale HTTP-tjeneste og sender OpenAI-kompatible forespørgsler ved hjælp af det **fundne model
ID**, ikke katalogaliaset. Det bruger ikke en cloudmodel og kræver ingen cloudnøgle.

## Forudsætninger

Brug Windows 11 på x64- eller ARM64-hardware med mindst 8 GB RAM og 10 GB ledig
lagerplads. Større modeller kræver mere hukommelse. Internetadgang er nødvendig for at installere
afhængigheder og downloade en model; svarene genereres lokalt.

Installer [Node.js 26 LTS](https://nodejs.org/en/download) med npm **11.21.3 eller nyere**,
og Git. Node.js 26.15.0 og npm 11.21.3 blev brugt til kontrollerne nedenfor. Pakken
understøtter Node.js 22.12 eller nyere, men brug en understøttet LTS-version i stedet for en
udløbet version. Electron er en projektafhængighed, så du behøver ikke en global
Electron-installation.

Hvis du vil kontrollere kataloget via kommandolinjen, kan du installere Foundry Local **2.5.0**
ved at følge vejledningen på [Foundry Local](https://foundrylocal.ai).
Programmet bruger sin egen SDK-administrator; hvis du starter en separat CLI-server,
konfigurerer det ikke programmets slutpunkt.

## Konfigurer og kør

Åbn PowerShell i dit klonede repository, og gå derefter til eksempelbiblioteket.
Kør de efterfølgende kommandoer i dette bibliotek, så de bruger eksemplets manifest.

```powershell
cd Module08\samples\08
npm ci
npm start
```

`npm ci` installerer de præcise afhængighedsversioner i `package-lock.json`. Manifestet
registrerer også godkendelsen af Foundry Locals oprindelige installationsscript, som er gennemgået
til nyere npm-versioner. Dette eksempel bygger NSIS-installationsprogrammer og portable
eksekverbare filer, så det behøver ikke electron-builders Squirrel-installationspakker.
Eksemplets `.npmrc` indstiller `legacy-peer-deps=true`, så npm ikke automatisk installerer
disse ubrugte peer-pakker. Kør npm-kommandoer fra dette bibliotek,
så npm bruger denne indstilling.

Ved første start downloades og indlæses `qwen3-0.6b` før vinduet åbnes.
Det kan tage flere minutter. Hvilke modeller der er tilgængelige i kataloget afhænger af din hardware
og kan ændre sig; en model på listen er ingen garanti for nogen cloud-livscyklus
eller udfasningspolitik.

Vælg **Lokal model** og **Indlæs model** for at skifte model. Skriv et spørgsmål, og
vælg **Send besked**. Svarene vises, når genereringen er fuldført (denne grænseflade
strømmer ikke tokens). **Ny samtale** rydder den aktuelle samtalekontekst.
Hvis du skifter model, startes der også en ny samtale.

### Afhængighedsversioner

Låsefilen registrerer de testede versioner nedenfor (kontrolleret den 13. december 2026).
Electron og OpenAI bruger caret-intervaller i manifestet, hvilket gør det muligt at opdatere inden for
samme hovedversion, når du bevidst opdaterer låsefilen. `npm ci`
fortsætter med at bruge de testede versioner.

| Pakke | Testet version | Seneste kontrollerede GA-udgivelse |
| --- | --- | --- |
| [Electron](https://github.com/electron/electron/releases) | 45.6.1 | 45.7.0 |
| [OpenAI JavaScript SDK](https://github.com/openai/openai-node/releases) | 7.71.0 | 7.74.0 |
| [Foundry Local SDK](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0) | 2.5.0 | 2.5.0 |
| [electron-store](https://www.npmjs.com/package/electron-store) | 12.0.0 | 12.0.0 |
| [electron-window-state](https://www.npmjs.com/package/electron-window-state) | 5.0.3 | 5.0.3 |
| [electron-builder](https://github.com/electron-userland/electron-builder/releases) | 26.18.1 | 26.18.1 |

De seneste GA-udgivelser af Electron 45.7.0 og OpenAI 7.74.0 er endnu ikke blevet
valideret med dette eksempel. Der kræves ingen forhåndsudgivelsespakker. Appen bruger
Node.js' indbyggede `crypto.randomUUID()` i stedet for en separat UUID-afhængighed.

## Sådan hænger eksemplet sammen

Rendereren er den webside, der vises i Electron. Den har ikke direkte adgang til Node.js eller
modellen. Preload-scriptet viser et lille sæt metoder til kommunikation
mellem processer (IPC) så siden kan anmode om indlæsning af en model og chat.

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

SDK'et finder katalogaliaset, downloader og indlæser den valgte model og
starter sin indbyggede webtjeneste. Hovedprocessen giver `model.id` til OpenAI
klienten. Modelreferencerne forbliver i hovedprocessen; kun serialiserbare modeloplysninger
passerer gennem IPC-broen.

OpenAI SDK understøtter stadig `chat.completions.create()`, hvilket passer til Foundry
Locals `/v1/chat/completions` slutpunkt. En opdatering af klienten kræver ikke, at
dette eksempel skifter til en cloud-API. `electron-store` eksponerer nu en ES-modul-
standardeksport, som tilgås som `.default` fra hovedprocessen, der bruger CommonJS.

## Udvikling og pakning

Brug udviklingstilstand for at åbne Electrons udviklerværktøjer. Enhedstestene bruger Node.js'
indbyggede testrunner og kræver ikke et separat testrammeværk.

```powershell
npm run dev
npm test
npm run test:smoke
```

Smoke-testen åbner det faktiske program med en midlertidig indstillingsprofil,
indlæser det oprindelige SDK, kontrollerer kataloget og preload-broen og afslutter. Den
downloader ikke en model eller genererer et svar, og den ændrer ikke dine gemte chats.
Enhedstestene sender også en rigtig OpenAI SDK-forespørgsel til en lokal testserver;
den kontrol tester ikke modelinferens. Der er ikke konfigureret nogen
JavaScript-lintkommando.

Byg til Windows på Windows, og brug samme arkitektur som på den
maskine, hvor du installerede afhængighederne (x64 på x64, ARM64 på ARM64). SDK'ets
installationstrin klargør oprindelige biblioteker til den pågældende maskine; genbrug ikke dens
`node_modules` mappe til en anden arkitektur. Standardikonet fra Electron bruges;
der kræves ikke noget brugerdefineret ikon eller installationsmateriale. Electrons programarkiv
(ASAR) er deaktiveret i dette eksempel, så SDK'ets stier til oprindelige biblioteker peger på
rigtige filer på disken.

```powershell
# Create an unpacked application in dist/
npm run pack

# Create Windows installers and a portable executable in dist/
npm run dist
```

Installationsprogrammets output er usigneret, og dette undervisningseksempel har ingen tjeneste til
udgivelse af opdateringer eller afhængighed af automatisk opdatering. Det er ikke et
produktionsklart program.

På Windows 11 x64 bestod ren installation, alle 10 enheds-/API-testene, Electron-smoke-
testen, det oprindelige HTTP- `/v1/models` slutpunkt, den udpakkede build samt både NSIS-
og portable pakning. Efter den nedenfor beskrevne opdatering af buildværktøjets afhængigheder
bestod ren installation, enheds-/API-testene, smoke-testen, den udpakkede
build samt både NSIS- og portable pakning igen. Den udpakkede build
indeholdt de samme filer som før opdateringen. Modeldownload og chatinferens,
installation af den genererede eksekverbare fil og brug på ARM64 er ikke
blevet valideret.

### Tilsidesættelser af buildværktøjets afhængigheder

electron-builder 26.18.1, den seneste stabile udgivelse, afhænger af versioner af
`tar`, `glob` og `minimatch` med kendte sikkerhedsadvarsler. Disse pakker bruges kun
af buildværktøjerne, ikke af det kørende program. Feltet `overrides` i
flytter `package.json` builderen til de nyere versioner, som electron-builders
næste hovedversion allerede bruger:

| Tilsidesættelse | Virkning |
| --- | --- |
| `@electron/asar` `^4.3.4` | Erstatter `glob` 7 med `glob` 14.0.6 eller nyere |
| `@electron/universal` `^3.0.6` | Bruger ASAR 4; kun nødvendigt til universelle macOS-builds |
| `minimatch` `^11.0.8` for `app-builder-lib` | Erstatter builderens `minimatch` 10 |
| `tar` `^8.0.2` med `app-builder-lib` | Builderen udpakker downloadede buildværktøjer med `tar` |

Posten `node-gyp` holder `node-gyp` på `tar` 7. node-gyp 12.4.0, som
`@electron/rebuild` 4.2.1 bruger, kan ikke downloade Node.js-headere med `tar` 8.
node-gyp 13.2.0 tilføjer `tar` understøttelse af 8. Når den version er tilgængelig, tilføjes en
`node-gyp` `^13.2.0` tilsidesættelse, posten `tar` 7 fjernes, og
`engines.node` intervallet hæves, så det passer til node-gyp 13 (`^22.22.2 || ^24.15.0 || >=26.0.0`).
Dette eksempel bruger forudbyggede oprindelige biblioteker, så pakningen kører ikke node-gyp.

Kør `npm audit` for at kontrollere sikkerhedsadvarsler for afhængigheder. Den 13. december 2026 viste den fulde
audit **1 alvorligt** fund: `tar` 7.5.24, som kun bruges af `node-gyp`
gennem `@electron/rebuild`. `npm audit --omit=dev` rapporterede **nul**. Kør ikke
blindt: det kan ændre den testede værktøjskæde. `npm audit fix --force` uden omtanke: det kan ændre den testede værktøjskæde.

## Fejlfinding og datalagring

Hvis opstarten mislykkes, viser programmet en fejldialog. Kontrollér meddelelsen,
den ledige diskplads, netværksadgangen til den første download og modelkataloget.
Du kan undersøge tilgængelige aliaser med `foundry model list` hvis den
valgfrie CLI er installeret. Hvis standardaliaset ikke er tilgængeligt, skal du opdatere
`model` standardværdien i `electron.js` før første start.

Indstillinger og samtalehistorik gemmes af `electron-store` i Electrons
datamappe for den enkelte bruger. Disse data er **ikke krypteret**. Når
programmet lukkes, fjernes den aktuelle model fra hukommelsen, og SDK-administratoren frigøres.
Indtast ikke følsomme oplysninger i dette undervisningseksempel.

Hvis du allerede har startet en ældre version, erstatter en ændring af standardværdien i koden ikke
et gemt modelvalg. Luk programmet, sikkerhedskopiér dets
og fjern det `config.json` fra `Foundry Local Chat` eller
`foundry-local-chat-windows11` mappen under `%APPDATA%` for at nulstille indstillinger
og historik. Det præcise mappenavn afhænger af, hvordan Electron blev startet.

Skift til cloud, eksport af samtaler, Mica-effekter, automatiske opdateringer og
ende-til-ende-test er ikke implementeret eller konfigureret i dette eksempel. Dets
Content Security Policy blokerer netværksforbindelser fra renderer-processen; modelanmodninger
sendes kun fra hovedprocessen.

## Læs videre

Udforsk [eksempel 09](../09/README.md) for orkestrering af flere agenter, eller
[eksempel 10](../10/README.md) for værktøjsintegration. Se
[Foundry Local JavaScript SDK v2-dokumentationen for oplysninger om SDK-API'er](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->