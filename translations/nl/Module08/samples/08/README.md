# Windows 11-chatvoorbeeld - Foundry Local

Dit Electron-voorbeeld biedt een kleine desktopchatinterface voor een model dat
op uw computer wordt uitgevoerd. Electron combineert een webinterface met een desktopapplicatie.
Begin hier om het laden van modellen, chatverzoeken en een beperkte brug
tussen de interface en het hoofdproces van de applicatie te verkennen.

Het voorbeeld gebruikt de Foundry Local JavaScript SDK **2.5.0**. Het start de optionele
lokale HTTP-service van de SDK en verstuurt OpenAI-compatibele verzoeken met de **opgeloste model
ID**, en niet de catalogusalias. Er wordt geen cloudmodel gebruikt en een cloudsleutel is niet vereist.

## Vereisten

Gebruik Windows 11 op x64- of ARM64-hardware, met minstens 8 GB RAM en 10 GB vrije
opslagruimte. Grotere modellen hebben meer geheugen nodig. Internettoegang is nodig om
afhankelijkheden te installeren en een model te downloaden; antwoorden worden lokaal gegenereerd.

Installeer [Node.js 26 LTS](https://nodejs.org/en/download) met npm **11.21.3 of nieuwer**,
en Git. Voor de onderstaande controles zijn Node.js 26.15.0 en npm 11.21.3 gebruikt. Het pakket
ondersteunt Node.js 22.12 of nieuwer, maar gebruik een ondersteunde LTS-versie in plaats van een
versie waarvan de ondersteuning is beëindigd. Electron is een projectafhankelijkheid, dus u hebt geen globale
Electron-installatie nodig.

Installeer voor optionele cataloguscontroles via de opdrachtregel Foundry Local **2.5.0**
volgens de instructies op [Foundry Local](https://foundrylocal.ai).
De applicatie gebruikt een eigen SDK-manager; het starten van een afzonderlijke CLI-server
configureert het eindpunt van de applicatie niet.

## Instellen en uitvoeren

Open PowerShell in uw gekloonde repository en ga vervolgens naar de voorbeeldmap.
Voer de volgende opdrachten vanuit deze map uit, zodat ze het manifest van het voorbeeld gebruiken.

```powershell
cd Module08\samples\08
npm ci
npm start
```

`npm ci` installeert de exacte versies van afhankelijkheden in `package-lock.json`. Het
manifest bevat ook de goedkeuring van het beoordeelde native-installatiescript van Foundry Local
voor recente npm-versies. Dit voorbeeld bouwt NSIS-installatieprogramma's en draagbare
uitvoerbare bestanden, dus de Squirrel-installatiepakketten van electron-builder zijn niet nodig.
De `.npmrc` stelt `legacy-peer-deps=true`in, zodat npm deze ongebruikte peerpakketten niet automatisch installeert.
Voer npm-opdrachten vanuit deze map uit, zodat npm deze instelling gebruikt.
zodat npm die instelling gebruikt.

Bij de eerste keer starten worden `qwen3-0.6b` gedownload en geladen voordat het venster wordt geopend.
Dit kan enkele minuten duren. Welke modellen in de catalogus beschikbaar zijn, hangt af van uw hardware
en kan veranderen; een vermeld lokaal model biedt geen garantie voor enig cloudlevenscyclus- of
uitfaseringbeleid.

Selecteer **Lokaal model** en **Model laden** om van model te wisselen. Voer een vraag in en
selecteer **Bericht verzenden**. Antwoorden verschijnen zodra de generatie is voltooid (deze interface
streamt geen tokens). **Nieuw gesprek** wist de huidige chatcontext.
Bij het wisselen van model wordt ook een nieuw gesprek gestart.

### Versies van afhankelijkheden

Het lockbestand bevat de hieronder geteste versies (gecontroleerd op 13 december 2026).
Electron en OpenAI gebruiken caret-bereiken in het manifest, waardoor updates binnen
dezelfde hoofdversie mogelijk zijn wanneer u het lockbestand bewust bijwerkt. `npm ci`
blijft de geteste versies gebruiken.

| Pakket | Geteste versie | Laatst gecontroleerde GA-versie |
| --- | --- | --- |
| [Electron](https://github.com/electron/electron/releases) | 45.6.1 | 45.7.0 |
| [OpenAI JavaScript SDK](https://github.com/openai/openai-node/releases) | 7.71.0 | 7.74.0 |
| [Foundry Local SDK](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0) | 2.5.0 | 2.5.0 |
| [electron-store](https://www.npmjs.com/package/electron-store) | 12.0.0 | 12.0.0 |
| [electron-window-state](https://www.npmjs.com/package/electron-window-state) | 5.0.3 | 5.0.3 |
| [electron-builder](https://github.com/electron-userland/electron-builder/releases) | 26.18.1 | 26.18.1 |

De nieuwste GA-versies, Electron 45.7.0 en OpenAI 7.74.0, zijn nog niet
met dit voorbeeld gevalideerd. Previewpakketten zijn niet vereist. De app gebruikt
de ingebouwde `crypto.randomUUID()` van Node.js in plaats van een afzonderlijke UUID-afhankelijkheid.

## Hoe het voorbeeld in elkaar zit

De renderer is de webpagina die in Electron wordt weergegeven. Deze heeft geen toegang tot Node.js of
het model. Het preload-script stelt een kleine set interprocescommunicatie-
methoden (IPC) beschikbaar, zodat de pagina het laden van modellen en chat kan aanvragen.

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

De SDK lost de catalogusalias op, downloadt en laadt het geselecteerde model en
start de ingebouwde webservice. Het hoofdproces geeft `model.id` door aan de OpenAI
client. Modelhandles blijven in het hoofdproces; alleen serialiseerbare model
informatie gaat via de IPC-brug.

De OpenAI SDK ondersteunt nog steeds `chat.completions.create()`, wat overeenkomt met het
Foundry Local- `/v1/chat/completions` eindpunt. Het bijwerken van de client vereist niet dat u dit voorbeeld
overschakelt naar een cloud-API. `electron-store` biedt nu een ES-module-
standaardexport, die vanuit het CommonJS-hoofdproces wordt benaderd als `.default` .

## Ontwikkeling en verpakking

Gebruik de ontwikkelmodus om de ontwikkelaarstools van Electron te openen. Unit-tests gebruiken de
ingebouwde testrunner van Node.js en vereisen geen afzonderlijk testframework.

```powershell
npm run dev
npm test
npm run test:smoke
```

De rooktest opent de echte applicatie met een tijdelijk instellingenprofiel,
laadt de native SDK, controleert de catalogus en de preload-brug en sluit af. De test
downloadt geen model en genereert geen antwoord; uw opgeslagen chats blijven
ongewijzigd. De unit-tests sturen ook een echt verzoek met de OpenAI SDK naar een lokale test
server; deze controle is geen test van modelinferentie. Er is geen JavaScript-lintopdracht
geconfigureerd.

Bouw op Windows voor de Windows-doelen, met dezelfde architectuur als op de
computer waarop u de afhankelijkheden hebt geïnstalleerd (x64 op x64, ARM64 op ARM64). De
installatiestap van de SDK bereidt native bibliotheken voor die computer voor; hergebruik de
`node_modules` map niet voor een andere architectuur. Het standaardpictogram van Electron wordt gebruikt;
aangepaste pictogrammen of installatiebestanden zijn niet nodig. Het applicatiearchief
(ASAR) is voor dit voorbeeld uitgeschakeld, zodat de paden naar native bibliotheken van de SDK naar
echte bestanden op schijf verwijzen.

```powershell
# Create an unpacked application in dist/
npm run pack

# Create Windows installers and a portable executable in dist/
npm run dist
```

De uitvoer van het installatieprogramma is niet ondertekend en dit educatieve voorbeeld heeft geen
publicatieservice voor updates of afhankelijkheid van een automatische updater. Dit is geen
productieklaar programma.

Op Windows 11 x64 zijn een schone installatie, alle 10 unit-/API-tests, de Electron-rooktest,
het native HTTP- `/v1/models` eindpunt, de uitgepakte build en zowel NSIS-
als draagbare verpakking geslaagd. Na de hieronder beschreven update van buildtoolafhankelijkheden
zijn een schone installatie, de unit-/API-tests, de rooktest, de uitgepakte
build en zowel NSIS- als draagbare verpakking opnieuw geslaagd. De uitgepakte build
bevatte dezelfde bestanden als vóór de update. Het downloaden van modellen, chat
inferentie, het installeren van het gegenereerde uitvoerbare bestand en ARM64-werking zijn niet
gevalideerd.

### Overrides voor buildtoolafhankelijkheden

electron-builder 26.18.1, de nieuwste stabiele versie, is afhankelijk van versies van
`tar`, `glob` en `minimatch` waarvoor bekende beveiligingsadviezen bestaan. Deze pakketten worden alleen
gebruikt door de buildtools, niet door de actieve applicatie. Het `overrides` veld
in `package.json` zet de builder over op de nieuwere versies die de volgende hoofdversie van electron-builder
al gebruikt:

| Override | Effect |
| --- | --- |
| `@electron/asar` `^4.3.4` | Vervangt `glob` 7 door `glob` 14.0.6 of hoger |
| `@electron/universal` `^3.0.6` | Gebruikt ASAR 4; alleen nodig voor universele macOS-builds |
| `minimatch` `^11.0.8` voor `app-builder-lib` | Vervangt de `minimatch` 10 |
| `tar` `^8.0.2` van de builder `app-builder-lib` | De builder pakt gedownloade buildtools uit met `tar` |

De `node-gyp` vermelding houdt `node-gyp` op `tar` 7. node-gyp 12.4.0, dat
`@electron/rebuild` 4.2.1 gebruikt, kan geen Node.js-headers downloaden met `tar` 8.
node-gyp 13.2.0 voegt `tar` 8-ondersteuning toe. Zodra die versie beschikbaar is, voegt u een
`node-gyp` `^13.2.0` override toe, verwijdert u de vermelding `tar` 7 en verhoogt u het
`engines.node` bereik zodat dit overeenkomt met node-gyp 13 (`^22.22.2 || ^24.15.0 || >=26.0.0`).
Dit voorbeeld gebruikt vooraf gebouwde native bibliotheken, dus bij het verpakken wordt node-gyp niet uitgevoerd.

Voer `npm audit` uit om beveiligingsadviezen voor afhankelijkheden te controleren. Op 13 december 2026 meldde de volledige
audit **1 ernstig** probleem: `tar` 7.5.24, uitsluitend gebruikt door `node-gyp`
via `@electron/rebuild`. `npm audit --omit=dev` meldde **nul**. Voer
niet `npm audit fix --force` blindelings uit: dit kan de geteste toolchain wijzigen.

## Probleemoplossing en gegevensopslag

Als het opstarten mislukt, toont de applicatie een foutdialoogvenster. Controleer het bericht,
de beschikbare schijfruimte, de netwerktoegang voor de eerste download en de model
catalogus. U kunt beschikbare aliassen bekijken met `foundry model list` als de
optionele CLI is geïnstalleerd. Als de standaardalias niet beschikbaar is, werkt u de
`model` standaardwaarde in `electron.js` bij voordat u de applicatie voor het eerst start.

Instellingen en gespreksgeschiedenis worden opgeslagen door `electron-store` in de
gebruikersspecifieke applicatiegegevensmap van Electron. Deze opslag is **niet versleuteld**. Bij het sluiten van
de applicatie wordt het huidige model ontladen en wordt de SDK-manager opgeruimd.
Voer geen gevoelige informatie in dit educatieve voorbeeld in.

Als u al een oudere versie hebt gestart, vervangt een wijziging van de standaardwaarde in de broncode
een opgeslagen modelselectie niet. Sluit de applicatie, maak een back-up en verwijder
de `config.json` map uit de `Foundry Local Chat` of
`foundry-local-chat-windows11` map onder `%APPDATA%` om de instellingen
en geschiedenis opnieuw in te stellen. De exacte mapnaam hangt af van hoe Electron is gestart.

Overschakelen naar de cloud, gesprekken exporteren, Mica-effecten, automatische updates en
end-to-endtests zijn niet geïmplementeerd of geconfigureerd in dit voorbeeld. Het
Content Security Policy blokkeert netwerkverbindingen van de renderer; modelverzoeken
worden uitsluitend door het hoofdproces verstuurd.

## Meer ontdekken

Bekijk [voorbeeld 09](../09/README.md) voor orkestratie van meerdere agents, of
[voorbeeld 10](../10/README.md) voor toolintegratie. Raadpleeg voor SDK-API's de
[documentatie van Foundry Local JavaScript SDK v2](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->