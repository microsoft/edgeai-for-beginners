# Windows 11 Chat-eksempel – Foundry Local

Dette Electron-eksemplet gir et lite skrivebordsgrensesnitt for chat med en modell som kjører
på datamaskinen din. Electron kombinerer et webgrensesnitt med et skrivebordsprogram.
Begynn her for å utforske innlasting av modeller, chatforespørsler og en begrenset bro
mellom grensesnittet og hovedprogrammets prosess.

Eksemplet bruker Foundry Local JavaScript SDK **2.5.0**. Det starter SDK-ens valgfrie
lokale HTTP-tjeneste og sender OpenAI-kompatible forespørsler med den **løste modellen
ID**, ikke katalogaliaset. Det bruker ikke en skymodell og krever ingen sky-nøkkel.

## Forutsetninger

Bruk Windows 11 på x64- eller ARM64-maskinvare, med minst 8 GB RAM og 10 GB ledig
lagringsplass. Større modeller trenger mer minne. Internett-tilgang kreves for å installere
avhengigheter og laste ned en modell; svarene genereres lokalt.

Installer [Node.js 26 LTS](https://nodejs.org/en/download) med npm **11.21.3 eller nyere**,
og Git. Node.js 26.15.0 og npm 11.21.3 ble brukt til kontrollene nedenfor. Pakken
støtter Node.js 22.12 eller nyere, men bruk en støttet LTS-versjon i stedet for en
versjon som har nådd slutten av levetiden. Electron er en prosjektavhengighet, så du trenger ikke en global
Electron-installasjon.

For valgfrie kommandolinjekontroller av katalogen installerer du Foundry Local **2.5.0**
ved å følge instruksjonene på [Foundry Local](https://foundrylocal.ai).
Programmet bruker sin egen SDK-behandler; det å starte en separat CLI-server
konfigurerer ikke programmets endepunkt.

## Konfigurer og kjør

Åpne PowerShell i det klonede repositoriet, og gå deretter til eksempelbiblioteket.
Kjør de påfølgende kommandoene fra denne katalogen, slik at de bruker manifestet til eksemplet.

```powershell
cd Module08\samples\08
npm ci
npm start
```

`npm ci` installerer de nøyaktige avhengighetsversjonene i `package-lock.json`. Manifestet
registrerer også godkjenningen av Foundry Locals opprinnelige installasjonsskript, gjennomgått
for nyere npm-versjoner. Dette eksemplet bygger NSIS-installasjonsprogrammer og bærbare
kjørbare filer, så det trenger ikke electron-builders Squirrel-installasjonspakker.
Innstillingen `.npmrc` angir `legacy-peer-deps=true`, slik at npm ikke installerer
disse ubrukte peer-pakkene automatisk. Kjør npm-kommandoer fra denne katalogen
slik at npm bruker denne innstillingen.

Første gang programmet startes, lastes `qwen3-0.6b` ned og inn før vinduet åpnes.
Dette kan ta flere minutter. Hvilke modeller som er tilgjengelige i katalogen, avhenger av maskinvaren din
og kan endres; en oppført lokal modell er ingen garanti for noen retningslinjer for levetid
eller avvikling i skyen.

Velg **Lokal modell** og **Last inn modell** for å bytte modell. Skriv inn et spørsmål og
velg **Send melding**. Svarene vises når genereringen er fullført (dette grensesnittet
strømmer ikke tokener). **Ny samtale** tømmer den gjeldende samtalekonteksten.
Når du bytter modell, starter også en ny samtale.

### Avhengighetsversjoner

Låsefilen registrerer de testede versjonene nedenfor (kontrollert 13. desember 2026).
Electron og OpenAI bruker caret-intervaller i manifestet, noe som tillater oppdateringer innenfor
samme hovedversjon når du oppdaterer låsefilen med hensikt. `npm ci`
fortsetter å bruke de testede versjonene.

| Pakke | Testet versjon | Siste kontrollerte GA-versjon |
| --- | --- | --- |
| [Electron](https://github.com/electron/electron/releases) | 45.6.1 | 45.7.0 |
| [OpenAI JavaScript SDK](https://github.com/openai/openai-node/releases) | 7.71.0 | 7.74.0 |
| [Foundry Local SDK](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0) | 2.5.0 | 2.5.0 |
| [electron-store](https://www.npmjs.com/package/electron-store) | 12.0.0 | 12.0.0 |
| [electron-window-state](https://www.npmjs.com/package/electron-window-state) | 5.0.3 | 5.0.3 |
| [electron-builder](https://github.com/electron-userland/electron-builder/releases) | 26.18.1 | 26.18.1 |

De nyeste GA-versjonene Electron 45.7.0 og OpenAI 7.74.0 er ennå ikke
validert med dette eksemplet. Ingen forhåndsversjoner er nødvendige. Appen bruker
den innebygde `crypto.randomUUID()` i Node.js i stedet for en separat UUID-avhengighet.

## Slik henger eksemplet sammen

Rendereren er nettsiden som vises inne i Electron. Den har ikke direkte tilgang til Node.js eller
modellen. Preload-skriptet gjør et lite sett med metoder for kommunikasjon mellom prosesser
tilgjengelig (IPC) slik at siden kan be om innlasting av modeller og chat.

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

SDK-en løser katalogaliaset, laster ned og laster inn den valgte modellen, og
starter den innebygde webtjenesten. Hovedprosessen sender `model.id` videre til OpenAI
klienten. Modellreferanser blir værende i hovedprosessen; bare serialiserbar modell
informasjon går gjennom IPC-broen.

OpenAI SDK støtter fortsatt `chat.completions.create()`, noe som passer med Foundry
Locals `/v1/chat/completions` endepunkt. Oppdatering av klienten krever ikke at
dette eksemplet byttes over til et sky-API. `electron-store` eksporterer nå en ES-modul
standardeksport, som åpnes som `.default` fra CommonJS-hovedprosessen.

## Utvikling og pakking

Bruk utviklingsmodus for å åpne utviklerverktøyene i Electron. Enhetstestene bruker Node.js sin
innebygde testrunner og krever ikke et separat testrammeverk.

```powershell
npm run dev
npm test
npm run test:smoke
```

Røyktesten åpner det faktiske programmet med en midlertidig profil for innstillinger,
laster den opprinnelige SDK-en, kontrollerer katalogen og preload-broen og avslutter. Den
laster ikke ned en modell eller genererer et svar, og den lar lagrede chatter
være uendret. Enhetstestene sender også en faktisk OpenAI SDK-forespørsel til en lokal test
server; denne kontrollen tester ikke modellinferens. Det finnes ingen konfigurert
kommando for JavaScript-linting.

Bygg Windows-mål på Windows, med samme arkitektur som
maskinen der du installerte avhengighetene (x64 på x64, ARM64 på ARM64). SDK-ens
installasjonstrinn klargjør opprinnelige biblioteker for den maskinen; ikke bruk om igjen SDK-ens
`node_modules` katalog for en annen arkitektur. Standardikonet i Electron brukes;
det kreves ikke egne ikoner eller installasjonsressurser. Electron sitt programarkiv
(ASAR) er deaktivert i dette eksemplet, slik at SDK-ens opprinnelige biblioteksstier peker til
faktiske filer på disken.

```powershell
# Create an unpacked application in dist/
npm run pack

# Create Windows installers and a portable executable in dist/
npm run dist
```

Installasjonsprogrammet er usignert, og dette undervisningseksemplet har ingen tjeneste for
publisering av oppdateringer eller avhengighet av automatisk oppdatering. Dette er ikke et
produksjonsklart program.

På Windows 11 x64 bestod ren installasjon, alle 10 enhetstestene for/API-et, Electron-røyktesten, det opprinnelige
HTTP-endepunktet, den utpakkede versjonen `/v1/models` og både NSIS- og portable-pakking. Etter verktøyavhengighetsoppdateringen som beskrives
nedenfor, bestod ren installasjon, enhetstestene for
API-et, røyktesten, den utpakkede/versjonen og både NSIS- og portable-pakking på nytt. Den utpakkede versjonen
inneholdt de samme filene som før oppdateringen. Nedlasting av modeller og inferens i chat,
installering av den genererte kjørbare filen og bruk på ARM64 er ikke
validert.
på ARM64 er ikke validert.

### Overstyringer av byggeverktøyavhengigheter

electron-builder 26.18.1, den nyeste stabile versjonen, er avhengig av versjoner av
`tar`, `glob` og `minimatch` som har kjente sikkerhetsadvarsler. Disse pakkene brukes bare
av byggeverktøyene, ikke av programmet når det kjører. Feltet `overrides` i
flytter builderen til de nyere versjonene som electron-builders `package.json` neste hovedversjon allerede bruker:
Overstyring

| Virkning | Erstatter |
| --- | --- |
| `@electron/asar` `^4.3.4` | 7 med `glob` 14.0.6 eller nyere `glob` Bruker ASAR 4; trengs bare for universelle macOS-bygg |
| `@electron/universal` `^3.0.6` | for |
| `minimatch` `^11.0.8` Erstatter builderens `app-builder-lib` | for `minimatch` 10 |
| `tar` `^8.0.2` Builderen pakker ut nedlastede byggeverktøy med `app-builder-lib` | Innstillingen `tar` |

oppføringen beholder `node-gyp` på `node-gyp` 7. node-gyp 12.4.0, som `tar` 4.2.1 bruker, kan ikke laste ned Node.js-headere med
`@electron/rebuild` node-gyp 13.2.0 legger til `tar` 8.
støtte for 8. Når den versjonen blir tilgjengelig, legger du til en `tar` overstyring, fjerner
`node-gyp` `^13.2.0` 7-oppføringen og øker `tar` intervallet slik at det samsvarer med node-gyp 13
`engines.node` Dette eksemplet bruker forhåndsbygde opprinnelige biblioteker, så pakkingen kjører ikke node-gyp. (`^22.22.2 || ^24.15.0 || >=26.0.0`).
Kjør

for å kontrollere sikkerhetsadvarsler for avhengigheter. 13. desember 2026 rapporterte den fullstendige `npm audit` revisjonen
ett høyrisikofunn **funn:** 7.5.24, som bare brukes av `tar` via `node-gyp`
rapporterte `@electron/rebuild`. `npm audit --omit=dev` null **Ikke**. kjør
ukritisk: det kan endre den testede verktøykjeden. `npm audit fix --force` Feilsøking og datalagring

## Hvis oppstarten mislykkes, viser programmet en feildialog. Kontroller meldingen,

ledig diskplass, nettverkstilgang for den første nedlastingen og modellkatalogen.
Du kan undersøke tilgjengelige aliaser med
hvis den `foundry model list` valgfrie CLI-en er installert. Hvis standardaliaset ikke er tilgjengelig, oppdater
standardverdien i
`model` før første oppstart. `electron.js` Innstillinger og samtalehistorikk lagres av

i Electron sin `electron-store` brukerspesifikke katalog for programdata. Disse dataene er
ikke kryptert **Når du lukker**. programmet, lastes den gjeldende modellen ut og SDK-behandleren frigjøres.
Ikke skriv inn sensitiv informasjon i dette undervisningseksemplet.
Hvis du allerede har startet en eldre versjon, erstatter ikke en endring av standardverdien i kildekoden et

lagret modellvalg. Lukk programmet, ta sikkerhetskopi og fjern
programmets
fra `config.json` eller `Foundry Local Chat` mappen under
`foundry-local-chat-windows11` for å tilbakestille innstillingene `%APPDATA%` og historikken. Det nøyaktige mappenavnet avhenger av hvordan Electron ble startet.
Eksemplet implementerer eller konfigurerer ikke bytte til skyen, eksport av samtaler, Mica-effekter, automatiske

oppdateringer eller ende-til-ende-tester. Eksemplets
Content Security Policy blokkerer nettverkstilkoblinger fra rendererprosessen; modellforespørsler
utføres bare av hovedprosessen.
Fortsett å lære

## Utforsk

eksempel 09 [for orkestrering av flere agenter, eller](../09/README.md) eksempel 10
[for integrering av verktøy. Du finner API-ene i](../10/README.md) dokumentasjonen for Foundry Local JavaScript SDK v2
[.](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->