# Vzorčna aplikacija za klepet v sistemu Windows 11 – Foundry Local

Ta vzorčna aplikacija Electron ponuja majhen namizni vmesnik za klepet z modelom, ki se izvaja
v vašem računalniku. Electron združuje spletni vmesnik z namizno aplikacijo.
Začnite tukaj in raziščite nalaganje modela, zahteve za klepet ter omejeni most
med vmesnikom in glavnim procesom aplikacije.

V vzorčni aplikaciji je uporabljen JavaScript SDK za Foundry Local **2.5.0**. Zažene izbirno
lokalno storitev HTTP in pošilja zahteve, združljive z OpenAI, z uporabo **razrešenega modela
ID**, ne pa vzdevka iz kataloga. Ne uporablja modela v oblaku in ne zahteva ključa za oblak.

## Predpogoji

Uporabite Windows 11 na strojni opremi x64 ali ARM64 z vsaj 8 GB RAM-a in 10 GB prostega
prostora za shranjevanje. Večji modeli potrebujejo več pomnilnika. Za namestitev
odvisnosti in prenos modela potrebujete internetno povezavo; odgovori se ustvarijo lokalno.

Namestite [Node.js 26 LTS](https://nodejs.org/en/download) z npm **11.21.3 ali novejšo različico**,
ter Git. Pri spodnjih preverjanjih sta bila uporabljena Node.js 26.15.0 in npm 11.21.3. Paket
podpira Node.js 22.12 ali novejši, vendar uporabite podprto izdajo LTS, ne pa izdaje,
ki je dosegla konec življenjske dobe. Electron je odvisnost projekta, zato vam ga ni treba
namestiti globalno.

Če želite izbirno preverjati katalog z ukazno vrstico, namestite Foundry Local **2.5.0**
po navodilih na strani [Foundry Local](https://foundrylocal.ai).
Aplikacija uporablja svoj upravljalnik SDK-ja; zagon ločenega strežnika CLI
ne nastavi končne točke aplikacije.

## Nastavitev in zagon

V kloniranem skladišču odprite PowerShell in se pomaknite v mapo z vzorčno aplikacijo.
Nadaljnje ukaze izvajajte v tej mapi, da bodo uporabljali manifest vzorčne aplikacije.

```powershell
cd Module08\samples\08
npm ci
npm start
```

`npm ci` namesti natančne različice odvisnosti, navedene v `package-lock.json`. Datoteka
manifesta beleži tudi odobritev pregledanega izvornega namestitvenega skripta za Foundry Local
za novejše izdaje npm. Ta vzorčna aplikacija izdela namestitvene programe NSIS in prenosne
izvedljive datoteke, zato ne potrebuje namestitvenih paketov Squirrel za electron-builder.
Vzorčna aplikacija `.npmrc` nastavi `legacy-peer-deps=true`, kar npm prepreči samodejno nameščanje
teh neuporabljenih odvisnosti enakovrednih paketov. Ukaze npm izvajajte iz te mape,
da bo npm uporabil to nastavitev.

Ob prvem zagonu se prenese in naloži `qwen3-0.6b` preden se odpre okno.
To lahko traja več minut. Razpoložljivost kataloga je odvisna od vaše strojne opreme
in se lahko spremeni; naveden lokalni model ni zagotovilo glede pravilnika za življenjsko dobo
ali opustitev katere koli storitve v oblaku.

Izberite **Lokalni model** in **Naloži model** za zamenjavo modelov. Vnesite vprašanje in
izberite **Pošlji sporočilo**. Odgovori se prikažejo, ko je ustvarjanje končano (ta vmesnik
ne prikazuje žetonov sproti). **Nov pogovor** počisti trenutni kontekst klepeta.
Zamenjava modela prav tako začne nov pogovor.

### Različice odvisnosti

Zaklenitvena datoteka beleži spodnje preizkušene različice (preverjene 13. decembra 2026).
Electron in OpenAI v manifestu uporabljata razpone s strešico, ki omogočajo posodobitve znotraj
iste glavne različice, ko namensko posodobite zaklenitveno datoteko. `npm ci`
še naprej uporablja preizkušene različice.

| Paket | Preizkušena različica | Preverjena najnovejša stabilna izdaja |
| --- | --- | --- |
| [Electron](https://github.com/electron/electron/releases) | 45.6.1 | 45.7.0 |
| [JavaScript SDK za OpenAI](https://github.com/openai/openai-node/releases) | 7.71.0 | 7.74.0 |
| [SDK za Foundry Local](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0) | 2.5.0 | 2.5.0 |
| [electron-store](https://www.npmjs.com/package/electron-store) | 12.0.0 | 12.0.0 |
| [electron-window-state](https://www.npmjs.com/package/electron-window-state) | 5.0.3 | 5.0.3 |
| [electron-builder](https://github.com/electron-userland/electron-builder/releases) | 26.18.1 | 26.18.1 |

Najnovejši stabilni izdaji Electron 45.7.0 in OpenAI 7.74.0 še nista bili
preverjeni s to vzorčno aplikacijo. Predizdajni paketi niso potrebni. Aplikacija uporablja
vgrajeno funkcijo Node.js `crypto.randomUUID()` namesto ločene odvisnosti UUID.

## Kako je sestavljena vzorčna aplikacija

Renderer je spletna stran, prikazana znotraj Electrona. Ne more dostopati do Node.js ali
neposredno do modela. Skript preload izpostavi majhen nabor metod za medprocesno
komunikacijo (IPC) da lahko stran zahteva nalaganje modela in klepet.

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

SDK razreši vzdevek kataloga, prenese in naloži izbrani model ter
zažene vdelano spletno storitev. Glavni proces posreduje `model.id` odjemalcu OpenAI
Odjemalec OpenAI. Ročaji modelov ostanejo v glavnem procesu; prek mostu IPC se prenašajo samo
serializirani podatki o modelu.

SDK OpenAI še vedno podpira `chat.completions.create()`, kar se ujema s končno točko
Foundry Local `/v1/chat/completions` . Posodobitev odjemalca ne zahteva
preklopa te vzorčne aplikacije na API v oblaku. `electron-store` zdaj izpostavlja privzeti izvoz
, do katerega glavni proces CommonJS dostopa kot do `.default` .

## Razvoj in pakiranje

V razvojnem načinu se odprejo Electronova orodja za razvijalce. Enotski testi uporabljajo
vgrajeni izvajalnik testov Node.js in ne potrebujejo ločenega ogrodja za testiranje.

```powershell
npm run dev
npm test
npm run test:smoke
```

Preizkus delovanja odpre pravo aplikacijo z začasnim profilom nastavitev,
naloži izvorni SDK, preveri katalog in most preload ter se zaključi. Ne
prenese modela ali ustvari odgovora, shranjeni klepeti pa ostanejo
nespremenjeni. Enotski testi prav tako pošljejo resnično zahtevo SDK-ja OpenAI lokalnemu preizkusnemu
strežniku; to preverjanje ni preizkus sklepanja modela. Ukaz za preverjanje
kode JavaScript s slogovnimi pravili ni nastavljen.

Za ciljne različice sistema Windows gradite v sistemu Windows, in sicer z isto arhitekturo kot na
računalniku, na katerem ste namestili odvisnosti (x64 v sistemu x64, ARM64 v sistemu ARM64). Korak namestitve SDK-ja
pripravi izvorne knjižnice za ta računalnik; njegove mape ne uporabite znova za
`node_modules` drugo arhitekturo. Uporabi se privzeta ikona Electrona;
ikona po meri in sredstva namestitvenega programa niso potrebni. Arhiv aplikacije Electron
(ASAR) je za to vzorčno aplikacijo onemogočen, zato poti do izvornih knjižnic SDK-ja kažejo na
prave datoteke na disku.

```powershell
# Create an unpacked application in dist/
npm run pack

# Create Windows installers and a portable executable in dist/
npm run dist
```

Izhod namestitvenega programa ni podpisan, ta izobraževalna vzorčna aplikacija pa nima
storitve za objavljanje posodobitev ali odvisnosti od samodejnega posodabljalnika. To ni
aplikacija, pripravljena za produkcijsko uporabo.

V sistemu Windows 11 x64 so uspešno prestali čisto namestitev, vseh 10 enotnih/preizkusov API-ja, preizkus Electron
in domače končne točke HTTP, `/v1/models` razpakirana različica ter pakiranje NSIS
in prenosne različice. Po spodaj opisani posodobitvi odvisnosti orodja za gradnjo so čista namestitev, enotni
preizkusi API-ja, preizkus delovanja, razpakirana/gradnja ter pakiranje NSIS in prenosne različice znova uspešno prestali preizkuse. Razpakirana gradnja
je vsebovala enake datoteke kot pred posodobitvijo. Prenos modela in sklepanje v klepetu,
namestitev ustvarjene izvedljive datoteke in delovanje v načinu ARM64 niso bili
preverjeni.
Preglasitve odvisnosti orodij za gradnjo

### electron-builder 26.18.1, najnovejša stabilna izdaja, je odvisen od različic

paketov, za katere veljajo znana varnostna opozorila. Ti paketi se uporabljajo samo
`tar`, `glob` in `minimatch` za orodja za gradnjo, ne pa za delujočo aplikacijo. Polje
v `overrides` premakne graditelj na novejše različice, ki jih že uporablja naslednja glavna
različica electron-builderja: `package.json` Preglasitev
Učinek

| Zamenja | 7 z |
| --- | --- |
| `@electron/asar` `^4.3.4` | 14.0.6 ali novejšo različico `glob` Uporablja ASAR 4; potrebno samo za univerzalne gradnje za macOS `glob` za |
| `@electron/universal` `^3.0.6` | Zamenja graditeljjev |
| `minimatch` `^11.0.8` za `app-builder-lib` | Graditelj prenesena orodja za gradnjo razširi z uporabo `minimatch` 10 |
| `tar` `^8.0.2` Orodje `app-builder-lib` | vnos ohrani `tar` |

na `node-gyp` 7. node-gyp 12.4.0, ki ga uporablja `node-gyp` 4.2.1, ne more prenesti glav Node.js z `tar` node-gyp 13.2.0 dodaja podporo za
`@electron/rebuild` 8. Ko bo ta različica na voljo, dodajte preglasitev `tar` 8.
, odstranite vnos `tar` 7 in zvišajte razpon
`node-gyp` `^13.2.0` tako, da se ujema z node-gyp 13 `tar` Ta vzorčna aplikacija uporablja vnaprej zgrajene izvorne knjižnice, zato se pri pakiranju node-gyp ne zažene.
`engines.node` Za preverjanje varnostnih opozoril odvisnosti zaženite (`^22.22.2 || ^24.15.0 || >=26.0.0`).
. 13. decembra 2026 je popolna

revizija poročala o `npm audit` eni resni
ugotovitvi: **7.5.24, ki ga uporablja samo** prek `tar` je poročal o `node-gyp`
nič `@electron/rebuild`. `npm audit --omit=dev` Ne **zaženite**. nepremišljeno: lahko spremeni preizkušeni nabor orodij.
Odpravljanje težav in shranjevanje podatkov `npm audit fix --force` Če zagon ne uspe, aplikacija prikaže pogovorno okno z napako. Preverite sporočilo,

## razpoložljivi prostor na disku, omrežno povezavo za začetni prenos in katalog modelov.

Razpoložljive vzdevke si lahko ogledate z ukazom
, če je nameščen
izbirni CLI. Če privzeti vzdevek ni na voljo, pred prvim zagonom spremenite `foundry model list` privzeto vrednost v
.
`model` Nastavitve in zgodovino pogovorov shranjuje `electron.js` v uporabniško mapo

za podatke aplikacije Electron. Ti podatki `electron-store` niso šifrirani
Ko zaprete **aplikacijo, se trenutni model razloži, upravljalnik SDK-ja pa sprosti.**. V to izobraževalno vzorčno aplikacijo ne vnašajte občutljivih podatkov.
Če ste že zagnali starejšo različico, sprememba privzete vrednosti v izvorni kodi ne
zamenja shranjene izbire modela. Ko je aplikacija zaprta, varnostno kopirajte in odstranite

njeno mapo
iz mape
ali `config.json` v mapi `Foundry Local Chat` , da ponastavite nastavitve
`foundry-local-chat-windows11` in zgodovino. Natančno ime mape je odvisno od načina zagona Electrona. `%APPDATA%` Preklapljanje na oblak, izvoz pogovorov, učinki Mica, samodejne posodobitve in
preskusi od začetka do konca v tej vzorčni aplikaciji niso implementirani ali nastavljeni. Njena

pravilnik CSP blokira omrežne povezave rendererja; zahteve za model
pošilja samo glavni proces.
Nadaljujte z učenjem
Raziščite

## vzorčno aplikacijo 09

za orkestracijo več agentov ali [vzorčno aplikacijo 10](../09/README.md) za integracijo orodij. Za API-je SDK-ja glejte
[dokumentacijo za Foundry Local JavaScript SDK v2](../10/README.md) .
[Dokumentacija](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->