# Sampuli ya Gumzo ya Windows 11 - Foundry Local

Sampuli hii ya Electron hutoa kiolesura kidogo cha gumzo cha kompyuta ya mezani kwa modeli inayoendeshwa
kwenye kompyuta yako. Electron huunganisha kiolesura cha wavuti na programu ya kompyuta ya mezani.
Anza hapa ili kuchunguza upakiaji wa modeli, maombi ya gumzo na daraja lenye vizuizi
kati ya kiolesura na mchakato mkuu wa programu.

Sampuli hii hutumia Foundry Local JavaScript SDK **2.5.0**. Huanzisha
huduma ya HTTP ya ndani ya hiari ya SDK na kutuma maombi yanayooana na OpenAI kwa kutumia **modeli iliyotatuliwa
ID**, si lakabu ya katalogi. Haitumii modeli ya wingu wala kuhitaji ufunguo wa wingu.

## Masharti ya awali

Tumia Windows 11 kwenye maunzi ya x64 au ARM64, yenye angalau GB 8 za RAM na GB 10 za nafasi tupu
ya hifadhi. Modeli kubwa zinahitaji kumbukumbu zaidi. Ufikiaji wa intaneti unahitajika ili kusakinisha
vitegemezi na kupakua modeli; majibu hutengenezwa ndani ya kifaa.

Sakinisha [Node.js 26 LTS](https://nodejs.org/en/download) pamoja na npm **11.21.3 au toleo jipya zaidi**,
na Git. Node.js 26.15.0 na npm 11.21.3 zilitumika kwa ukaguzi ulio hapa chini. Kifurushi
kinaunga mkono Node.js 22.12 au toleo jipya zaidi, lakini tumia toleo la LTS linaloungwa mkono badala ya toleo
ambalo muda wake wa matumizi umekwisha. Electron ni tegemezi la mradi, kwa hiyo huhitaji usakinishaji wa Electron
wa mfumo mzima.

Kwa ukaguzi wa hiari wa katalogi wa mstari wa amri, sakinisha Foundry Local **2.5.0**
kwa kufuata maelekezo ya [Foundry Local](https://foundrylocal.ai).
Programu hii hutumia kidhibiti chake cha SDK; kuanzisha seva tofauti ya CLI
hakusanidi sehemu ya mwisho ya programu.

## Sanidi na uendeshe

Fungua PowerShell katika hazina yako iliyoundwa kwa clone, kisha nenda kwenye saraka ya sampuli.
Endelea kutekeleza amri katika saraka hii ili zitumie faili ya manifest ya sampuli.

```powershell
cd Module08\samples\08
npm ci
npm start
```

`npm ci` husakinisha matoleo mahususi ya vitegemezi katika `package-lock.json`. Faili ya
manifest pia hurekodi idhini iliyokaguliwa ya hati ya usakinishaji asilia ya Foundry Local
kwa matoleo ya hivi karibuni ya npm. Sampuli hii huunda visakinishi vya NSIS na faili
zinazotekelezeka zinazobebeka, kwa hiyo haihitaji vifurushi vya kisakinishi cha Squirrel vya electron-builder.
Sampuli hii ya `.npmrc` huweka `legacy-peer-deps=true`, hali inayozuia npm kusakinisha kiotomatiki vifurushi hivyo vya peer
visivyotumika. Tekeleza amri za npm kutoka saraka hii ili npm itumie mpangilio huo.
ili npm itumie mpangilio huo.

Uzinduzi wa kwanza hupakua na kupakia `qwen3-0.6b` kabla ya kufungua dirisha.
Hii inaweza kuchukua dakika kadhaa. Upatikanaji wa katalogi hutegemea maunzi yako
na unaweza kubadilika; modeli ya ndani iliyoorodheshwa haihakikishi sera yoyote ya muda wa matumizi
au kuacha kutumika kwa huduma za wingu.

Chagua **Modeli ya ndani** na **Pakia modeli** ili kubadilisha modeli. Weka swali na
uchague **Tuma ujumbe**. Majibu huonekana uzalishaji unapokamilika (kiolesura hiki
hakionyeshi tokeni zinapotiririka). **Mazungumzo mapya** hufuta muktadha wa gumzo la sasa.
Kubadilisha modeli pia huanzisha mazungumzo mapya.

### Matoleo ya vitegemezi

Faili ya lock hurekodi matoleo yaliyojaribiwa hapa chini (yaliyokaguliwa tarehe 13 Desemba 2026).
Electron na OpenAI hutumia masafa ya caret katika manifest, hivyo kuruhusu masasisho ndani ya
toleo kuu lilelile unaposasisha faili ya lock kimakusudi. `npm ci`
huendelea kutumia matoleo yaliyojaribiwa.

| Kifurushi | Toleo lililojaribiwa | Toleo la hivi karibuni la GA lililokaguliwa |
| --- | --- | --- |
| [Electron](https://github.com/electron/electron/releases) | 45.6.1 | 45.7.0 |
| [OpenAI JavaScript SDK](https://github.com/openai/openai-node/releases) | 7.71.0 | 7.74.0 |
| [Foundry Local SDK](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0) | 2.5.0 | 2.5.0 |
| [electron-store](https://www.npmjs.com/package/electron-store) | 12.0.0 | 12.0.0 |
| [electron-window-state](https://www.npmjs.com/package/electron-window-state) | 5.0.3 | 5.0.3 |
| [electron-builder](https://github.com/electron-userland/electron-builder/releases) | 26.18.1 | 26.18.1 |

Matoleo ya hivi karibuni ya GA ya Electron 45.7.0 na OpenAI 7.74.0 bado hayajathibitishwa
kwa sampuli hii. Hakuna vifurushi vya toleo la majaribio vinavyohitajika. Programu hii hutumia
ya Node.js iliyojengewa ndani `crypto.randomUUID()` badala ya tegemezi tofauti la UUID.

## Jinsi sampuli hii inavyofanya kazi

Renderer ni ukurasa wa wavuti unaoonyeshwa ndani ya Electron. Hauwezi kufikia Node.js au
modeli moja kwa moja. Hati ya preload hufichua seti ndogo ya mbinu za
mawasiliano kati ya michakato (IPC) ili ukurasa uweze kuomba upakiaji wa modeli na gumzo.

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

SDK hutatua lakabu ya katalogi, hupakua na kupakia modeli iliyochaguliwa, na
huanzisha huduma yake ya wavuti iliyopachikwa. Mchakato mkuu hupitisha `model.id` kwa kiteja cha OpenAI
Vishikio vya modeli hubaki katika mchakato mkuu; taarifa za modeli zinazoweza kusasishwa pekee
ndizo zinazovuka daraja la IPC.

OpenAI SDK bado inaunga mkono `chat.completions.create()`, inayolingana na
sehemu ya mwisho ya Foundry Local `/v1/chat/completions` . Kusasisha kiteja hakuhitaji
kubadilisha sampuli hii itumie API ya wingu. `electron-store` sasa hufichua export chaguomsingi ya moduli ya ES
inayofikiwa kama `.default` kutoka kwenye mchakato mkuu wa CommonJS.

## Uendelezaji na ufungashaji

Tumia hali ya uendelezaji ili kufungua zana za msanidi za Electron. Majaribio ya unit hutumia
kikimbiza-majaribio kilichojengewa ndani cha Node.js na hayahitaji mfumo tofauti wa majaribio.

```powershell
npm run dev
npm test
npm run test:smoke
```

Jaribio la msingi hufungua programu halisi kwa kutumia wasifu wa muda wa mipangilio,
hupakia SDK asilia, hukagua katalogi na daraja la preload, kisha hutoka. Halifanyi
upakuaji wa modeli wala kutengeneza jibu, na huacha gumzo zako zilizohifadhiwa
bila kubadilika. Majaribio ya unit pia hutuma ombi halisi la OpenAI SDK kwa seva ya majaribio ya ndani; ukaguzi huo si jaribio la
uendeshaji wa modeli. Hakuna amri ya lint ya JavaScript iliyosanidiwa.
Hakuna amri ya lint ya JavaScript iliyosanidiwa.

Jenga kwenye Windows kwa malengo ya Windows, ukitumia usanifu uleule wa
mashine uliyosakinishia vitegemezi (x64 kwenye x64, ARM64 kwenye ARM64). Hatua ya
usakinishaji ya SDK huandaa maktaba asilia kwa mashine hiyo; usitumie tena saraka yake
`node_modules` kwa usanifu tofauti. Aikoni chaguomsingi ya Electron hutumika;
hakuna aikoni maalum wala vipengee vya kisakinishi vinavyohitajika. Hifadhi ya programu ya Electron
(ASAR) imezimwa kwa sampuli hii ili njia za maktaba asilia za SDK zielekeze kwenye
faili halisi zilizo kwenye diski.

```powershell
# Create an unpacked application in dist/
npm run pack

# Create Windows installers and a portable executable in dist/
npm run dist
```

Matokeo ya kisakinishi hayajasainiwa na sampuli hii ya kielimu haina huduma ya kuchapisha masasisho
wala tegemezi la kisasishaji kiotomatiki. Hii si programu iliyo tayari kwa
matumizi ya uzalishaji.

Kwenye Windows 11 x64, usakinishaji safi, majaribio yote 10 ya unit/API, jaribio la msingi la Electron,
sehemu ya mwisho ya HTTP asilia, `/v1/models` ujenzi usiofungashwa, na ufungashaji wa NSIS
na wa kubebeka vilifaulu. Baada ya sasisho la tegemezi la zana za ujenzi lililoelezwa
hapa chini, usakinishaji safi, majaribio ya unit/API, jaribio la msingi, ujenzi usiofungashwa
na ufungashaji wa NSIS na wa kubebeka vilifaulu tena. Ujenzi usiofungashwa
ulikuwa na faili zilezile kama kabla ya sasisho. Upakuaji wa modeli na uelekezaji wa
hitimisho la gumzo, usakinishaji wa faili inayotekelezeka iliyotengenezwa na utendaji wa ARM64 havijathibitishwa.
havijathibitishwa.

### Ubatilishaji wa vitegemezi vya zana za ujenzi

electron-builder 26.18.1, toleo thabiti la hivi karibuni, hutegemea matoleo ya
`tar`, `glob` na `minimatch` yenye ushauri unaojulikana wa kiusalama. Vifurushi hivi hutumiwa tu
na zana za ujenzi, si na programu inayoendeshwa. Sehemu ya `overrides` hii
katika `package.json` husasisha builder hadi matoleo mapya zaidi ambayo toleo kuu lijalo la electron-builder
tayari linatumia:

| Ubatilishaji | Athari |
| --- | --- |
| `@electron/asar` `^4.3.4` | Hubadilisha `glob` 7 na kutumia `glob` 14.0.6 au toleo jipya zaidi |
| `@electron/universal` `^3.0.6` | Hutumia ASAR 4; inahitajika tu kwa miundo ya macOS ya ulimwengu wote |
| `minimatch` `^11.0.8` kwa `app-builder-lib` | Hubadilisha ya builder `minimatch` 10 |
| `tar` `^8.0.2` kwa `app-builder-lib` | Builder hufungua zana za ujenzi zilizopakuliwa kwa kutumia `tar` |

Ingizo la `node-gyp` hudumisha `node-gyp` katika `tar` 7. node-gyp 12.4.0, ambayo
`@electron/rebuild` 4.2.1 hutumia, haiwezi kupakua vichwa vya Node.js kwa kutumia `tar` 8.
node-gyp 13.2.0 huongeza usaidizi wa `tar` 8. Toleo hilo likipatikana, ongeza ubatilishaji wa
`node-gyp` `^13.2.0` , ondoa ingizo la `tar` 7, na uongeze masafa ya
`engines.node` ili yalingane na node-gyp 13 (`^22.22.2 || ^24.15.0 || >=26.0.0`).
Sampuli hii hutumia maktaba asilia zilizojengwa awali, kwa hiyo ufungashaji hauendeshi node-gyp.

Tekeleza `npm audit` ili kuangalia ushauri wa vitegemezi. Tarehe 13 Desemba 2026, ukaguzi kamili wa
vitegemezi uliripoti **tokeo 1 la hatari kubwa:** tokeo 1 la hatari kubwa: `tar` 7.5.24, linalotumiwa tu na `node-gyp`
kupitia `@electron/rebuild`. `npm audit --omit=dev` iliripoti **sifuri**. Usiendeshe
bila kufikiria: inaweza kubadilisha msururu wa zana uliojaribiwa. `npm audit fix --force` bila kufikiria: inaweza kubadilisha msururu wa zana uliojaribiwa.

## Utatuzi wa matatizo na uhifadhi wa data

Ikiwa uzinduzi utashindwa, programu huonyesha kisanduku cha mazungumzo cha hitilafu. Kagua ujumbe,
nafasi ya diski iliyopo, ufikiaji wa mtandao kwa upakuaji wa kwanza na katalogi ya
modeli. Unaweza kukagua lakabu zinazopatikana kwa kutumia `foundry model list` ikiwa
CLI ya hiari imesakinishwa. Ikiwa lakabu chaguomsingi haipatikani, sasisha
`model` chaguomsingi katika `electron.js` kabla ya uzinduzi wa kwanza.

Mipangilio na historia ya mazungumzo huhifadhiwa na `electron-store` katika saraka ya data ya programu ya kila mtumiaji ya Electron. Hifadhi hii
haijasimbwa kwa njia fiche **haijasimbwa kwa njia fiche**. Kufunga
programu hupakua modeli ya sasa na kufuta kidhibiti chake cha SDK.
Usiweke taarifa nyeti katika sampuli hii ya kielimu.

Ikiwa tayari ulizindua toleo la awali, kubadilisha chaguomsingi kwenye chanzo hakubadilishi
uteuzi wa modeli uliohifadhiwa. Programu ikiwa imefungwa, hifadhi nakala na uondoe
faili yake ya `config.json` kutoka kwenye `Foundry Local Chat` au
`foundry-local-chat-windows11` folda iliyo chini ya `%APPDATA%` ili kuweka upya mipangilio
na historia. Jina halisi la folda hutegemea jinsi Electron ilivyozinduliwa.

Kubadilisha hadi wingu, kuhamisha mazungumzo, madoido ya Mica, masasisho ya kiotomatiki na
majaribio ya mwisho-hadi-mwisho hayajatekelezwa wala kusanidiwa na sampuli hii. Sera yake ya
Usalama wa Maudhui huzuia miunganisho ya mtandao ya renderer; maombi ya modeli
hufanywa na mchakato mkuu pekee.

## Endelea kujifunza

Chunguza [sampuli ya 09](../09/README.md) kwa uratibu wa mawakala wengi, au
[sampuli ya 10](../10/README.md) kwa ujumuishaji wa zana. Kwa API za SDK, tazama
[hati za Foundry Local JavaScript SDK v2](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->