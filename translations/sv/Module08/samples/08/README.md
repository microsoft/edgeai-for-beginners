# Windows 11 Chat Sample – Foundry Local

Det här Electron-exemplet innehåller ett enkelt skrivbordsgränssnitt för chatt med en modell som körs
på din dator. Electron kombinerar ett webbgränssnitt med ett skrivbordsprogram.
Börja här om du vill utforska hur modeller läses in, chattförfrågningar skickas och en begränsad brygga
mellan gränssnittet och huvudprocessen i programmet fungerar.

Exemplet använder Foundry Local JavaScript SDK **2.5.0**. Den startar SDK:ts valfria
lokala HTTP-tjänst och skickar OpenAI-kompatibla förfrågningar med det **lösta modell-
ID:t**, , inte katalogaliaset. Ingen molnmodell används och ingen molnnyckel krävs.

## Förutsättningar

Använd Windows 11 på x64- eller ARM64-maskinvara, med minst 8 GB RAM och 10 GB ledigt
lagringsutrymme. Större modeller kräver mer minne. Internetåtkomst behövs för att installera
beroenden och ladda ned en modell; svaren genereras lokalt.

Installera [Node.js 26 LTS](https://nodejs.org/en/download) med npm **11.21.3 eller senare**,
samt Git. Node.js 26.15.0 och npm 11.21.3 användes för kontrollerna nedan. Paketet
stöder Node.js 22.12 eller senare, men använd en LTS-version som fortfarande stöds i stället för en
version som nått slutet av sin livscykel. Electron är ett projektberoende, så du behöver inte
installera Electron globalt.

Om du vill kontrollera katalogen via kommandoraden kan du installera Foundry Local **2.5.0**
med instruktionerna på [Foundry Local](https://foundrylocal.ai).
Programmet använder sin egen SDK-hanterare; om du startar en separat CLI-server
konfigureras inte programmets slutpunkt.

## Konfigurera och kör

Öppna PowerShell i den klonade databaskopian och gå sedan till exempelkatalogen.
Kör de efterföljande kommandona i den här katalogen så att de använder exempelmanifestet.

```powershell
cd Module08\samples\08
npm ci
npm start
```

`npm ci` installerar de exakta versionerna av beroendena i `package-lock.json`. Manifestet
registrerar också godkännandet av Foundry Locals ursprungliga installationsskript, som granskats för senare npm-versioner.
Exemplet skapar NSIS-installationsprogram och portabla körbara filer, så det behöver inte electron-builders Squirrel-installationspaket.
-builderns Squirrel-installationspaket.
Exemplets `.npmrc` ställer in `legacy-peer-deps=true`, vilket hindrar npm från att automatiskt installera
de oanvända peer-beroendena. Kör npm-kommandon från den här katalogen
så att npm använder den inställningen.

Vid första starten laddas `qwen3-0.6b` ned och läses in innan fönstret öppnas.
Det kan ta flera minuter. Vilka modeller som finns i katalogen beror på din maskinvara
och kan förändras; att en lokal modell finns i listan garanterar inte att den följer någon molnbaserad livscykel-
eller avvecklingspolicy.

Välj **Lokal modell** och **Läs in modellen** för att byta modell. Skriv en fråga och
välj **Skicka meddelande**. Svaren visas när genereringen är klar (det här gränssnittet
strömma inte token). **Ny konversation** raderar den aktuella chattkontexten.
Ett modellbyte startar också en ny konversation.

### Beroendeversioner

Låsfilen innehåller de testade versionerna nedan (kontrollerade den 13 december 2026).
Electron och OpenAI använder caret-intervall i manifestet, vilket gör det möjligt att uppdatera inom
samma huvudversion när du uttryckligen uppdaterar låsfilen. `npm ci`
fortsätter att använda de testade versionerna.

| Paket | Testad version | Senaste kontrollerade GA-version |
| --- | --- | --- |
| [Electron](https://github.com/electron/electron/releases) | 45.6.1 | 45.7.0 |
| [OpenAI JavaScript SDK](https://github.com/openai/openai-node/releases) | 7.71.0 | 7.74.0 |
| [Foundry Local SDK](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0) | 2.5.0 | 2.5.0 |
| [electron-store](https://www.npmjs.com/package/electron-store) | 12.0.0 | 12.0.0 |
| [electron-window-state](https://www.npmjs.com/package/electron-window-state) | 5.0.3 | 5.0.3 |
| [electron-builder](https://github.com/electron-userland/electron-builder/releases) | 26.18.1 | 26.18.1 |

De senaste GA-versionerna av Electron 45.7.0 och OpenAI 7.74.0 har ännu inte
validerats med det här exemplet. Inga förhandsversionspaket krävs. Appen använder
Node.js inbyggda `crypto.randomUUID()` i stället för ett separat UUID-beroende.

## Så hänger exemplet ihop

Renderaren är webbsidan som visas inuti Electron. Den har inte direktåtkomst till Node.js eller
modellen. Preload-skriptet exponerar ett begränsat antal metoder för interprocesskommunikation
kommunikation (IPC) så att sidan kan begära att modeller läses in och chattar skickas.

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

SDK:t löser katalogaliaset, laddar ned och läser in den valda modellen och
startar dess inbäddade webbtjänst. Huvudprocessen skickar `model.id` till OpenAI-
klienten. Modellreferenserna stannar i huvudprocessen; bara serialiserbar modellinformation
passerar IPC-bryggan.

OpenAI SDK stöder fortfarande `chat.completions.create()`, vilket passar Foundry
Locals `/v1/chat/completions` slutpunkt. Om klienten uppdateras behöver du inte
byta det här exemplet till ett moln-API. `electron-store` exponerar nu en ES-modul-
standardexport, som nås som `.default` från CommonJS-huvudprocessen.

## Utveckling och paketering

Använd utvecklingsläget om du vill öppna Electrons utvecklarverktyg. Enhetstesterna använder Node.js
inbyggda testramverk och kräver inget separat testramverk.

```powershell
npm run dev
npm test
npm run test:smoke
```

Röktestet öppnar det riktiga programmet med en tillfällig profil för inställningar,
läser in det ursprungliga SDK:t, kontrollerar katalogen och preload-bryggan och avslutas. Det
laddar inte ned en modell eller genererar ett svar, och sparade chattar lämnas
orörda. Enhetstesterna skickar också en riktig förfrågan med OpenAI SDK till en lokal testserver;
det testet provar inte modellinferens. Det finns inget konfigurerat
lint-kommando för JavaScript.

Bygg för Windows på Windows, med samma arkitektur som den
dator där du installerade beroendena (x64 på x64, ARM64 på ARM64). SDK:ts
installationssteg förbereder inbyggda bibliotek för den datorn; återanvänd inte dess
`node_modules` katalog för en annan arkitektur. Electrons standardikon används;
ingen egen ikon eller några installationsresurser krävs. Electrons programarkiv
(ASAR) är inaktiverat i det här exemplet så att SDK:ts sökvägar till inbyggda bibliotek pekar på
riktiga filer på disken.

```powershell
# Create an unpacked application in dist/
npm run pack

# Create Windows installers and a portable executable in dist/
npm run dist
```

Installationsprogrammets utdata är osignerade, och det här utbildningsexemplet har ingen tjänst för publicering av uppdateringar
eller något automatiskt uppdateringsberoende. Det här är inte ett
produktionsklart program.

På Windows 11 x64 klarade en ren installation, alla 10 enhets-/API-tester, Electron-röktestet
testet, den inbyggda HTTP- `/v1/models` slutpunkten, den opaketerade versionen samt både NSIS-
och portabel paketering. Efter verktygsberoendeuppdateringen som beskrivs
nedan klarade en ren installation, enhets-/API-testerna, röktestet, den opaketerade
versionen samt både NSIS- och portabel paketering på nytt. Den opaketerade versionen
innehöll samma filer som före uppdateringen. Nedladdning av modeller och chattinferens,
installation av den genererade körbara filen och användning på ARM64 har inte
validerats.

### Åsidosättningar av byggverktygsberoenden

electron-builder 26.18.1, den senaste stabila versionen, är beroende av versioner av
`tar`, `glob` och `minimatch` med kända säkerhetsråd. Dessa paket används bara
av byggverktygen, inte av programmet när det körs. Fältet `overrides` fältet
i `package.json` flyttar byggverktyget till de nyare versioner som nästa huvudversion av electron-builder redan använder:
följande:

| Åsidosättning | Effekt |
| --- | --- |
| `@electron/asar` `^4.3.4` | Ersätter `glob` 7 med `glob` 14.0.6 eller senare |
| `@electron/universal` `^3.0.6` | Använder ASAR 4; behövs bara för universella macOS-byggen |
| `minimatch` `^11.0.8` för `app-builder-lib` | Ersätter byggverktygets `minimatch` 10 |
| `tar` `^8.0.2` för `app-builder-lib` | Byggverktyget packar upp nedladdade byggverktyg med `tar` |

Posten `node-gyp` håller `node-gyp` kvar på `tar` 7. node-gyp 12.4.0, som
`@electron/rebuild` 4.2.1 använder, kan inte ladda ned Node.js-huvudfiler med `tar` 8.
node-gyp 13.2.0 lägger till stöd för `tar` 8. När den versionen är tillgänglig lägger du till en
`node-gyp` `^13.2.0` åsidosättning, tar bort posten `tar` 7 och höjer
`engines.node` intervallet så att det matchar node-gyp 13 (`^22.22.2 || ^24.15.0 || >=26.0.0`).
Det här exemplet använder förbyggda inbyggda bibliotek, så paketeringen kör inte node-gyp.

Kör `npm audit` för att kontrollera säkerhetsråd för beroenden. Den 13 december 2026 rapporterade den fullständiga
granskningen **1 allvarligt** problem: `tar` 7.5.24, som endast används av `node-gyp`
genom `@electron/rebuild`. `npm audit --omit=dev` rapporterade **noll**. Kör inte
blint: `npm audit fix --force` det kan ändra den testade verktygskedjan.

## Felsökning och datalagring

Om starten misslyckas visar programmet en felruta. Kontrollera meddelandet,
tillgängligt diskutrymme, nätverksåtkomst för den första nedladdningen och modell-
katalogen. Du kan granska tillgängliga alias med `foundry model list` om den
valfria CLI:n är installerad. Om standardaliaset inte är tillgängligt uppdaterar du
`model` standardvärdet i `electron.js` innan den första starten.

Inställningar och konversationshistorik lagras av `electron-store` i Electrons
programdatakatalog för användaren. Den här lagringen är **inte krypterad**. När
programmet stängs läses den aktuella modellen ur minnet och dess SDK-hanterare avvecklas.
Ange inte känslig information i det här utbildningsexemplet.

Om du redan har startat en äldre version ersätter en ändring av standardvärdet i källkoden inte
ett sparat modellval. Stäng programmet och säkerhetskopiera och ta bort dess
fil `config.json` från `Foundry Local Chat` eller
`foundry-local-chat-windows11` mappen under `%APPDATA%` för att återställa inställningar
och historik. Mappens exakta namn beror på hur Electron startades.

Molnväxling, export av konversationer, Mica-effekter, automatiska uppdateringar och
heltäckande tester har inte implementerats eller konfigurerats i det här exemplet. Dess
Content Security Policy blockerar nätverksanslutningar från renderaren; modellförfrågningar
görs enbart av huvudprocessen.

## Fortsätt utforska

Utforska [exempel 09](../09/README.md) för orkestrering med flera agenter, eller
[exempel 10](../10/README.md) för verktygsintegrering. Information om SDK-API:er finns i dokumentationen för
[Foundry Local JavaScript SDK v2](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->