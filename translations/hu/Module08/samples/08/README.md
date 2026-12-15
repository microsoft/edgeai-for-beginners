# Windows 11-es csevegési példa – Foundry Local

Ez az Electron-minta egy kis asztali csevegőfelületet biztosít egy olyan modellhez, amely
az Ön számítógépén fut. Az Electron egyesíti a webes felületet az asztali alkalmazással.
Kezdje itt a modellbetöltés, a csevegési kérések és a felület, valamint a fő alkalmazásfolyamat közötti
korlátozott híd megismerését.

A minta a Foundry Local JavaScript SDK-t használja **2.5.0**. Elindítja az SDK opcionális
helyi HTTP-szolgáltatását, és OpenAI-kompatibilis kéréseket küld a **feloldott modell
azonosítójával**, nem pedig a katalógusbeli aliasszal. Nem használ felhőmodellt, és nincs szükség felhőkulcsra.

## Előfeltételek

Használjon x64-es vagy ARM64-es hardverű Windows 11-et, legalább 8 GB RAM-mal és 10 GB szabad
tárhellyel. A nagyobb modellek több memóriát igényelnek. A függőségek telepítéséhez és egy modell
letöltéséhez internetkapcsolat szükséges; a válaszok helyben készülnek.

Telepítse a [Node.js 26 LTS-t](https://nodejs.org/en/download) az npm-mel együtt **legalább 11.21.3-as verzióban**,
és a Gitet. Az alábbi ellenőrzésekhez a Node.js 26.15.0-t és az npm 11.21.3-at használtuk. A csomag
a Node.js 22.12-es vagy újabb verzióját támogatja, de az életciklusának végére ért kiadás helyett
használjon támogatott LTS-kiadást. Az Electron a projekt függősége, ezért nincs szükség az Electron
globális telepítésére.

Az opcionális parancssori katalógus-ellenőrzésekhez telepítse a Foundry Localt **2.5.0**
az itt található útmutató szerint: [Foundry Local](https://foundrylocal.ai).
Az alkalmazás a saját SDK-kezelőjét használja; egy külön CLI-kiszolgáló elindítása
nem állítja be az alkalmazás végpontját.

## Beállítás és futtatás

Nyissa meg a PowerShellt a klónozott adattárban, majd lépjen a mintakönyvtárba.
A további parancsokat ebben a könyvtárban futtassa, hogy azok a minta jegyzékfájlját használják.

```powershell
cd Module08\samples\08
npm ci
npm start
```

`npm ci` telepíti a `package-lock.json`fájlban rögzített pontos függőségverziókat. A
jegyzék a Foundry Local natív telepítőszkriptjének jóváhagyását is rögzíti, amelyet a legújabb npm-kiadások ellenőriztek.
Ez a minta NSIS-telepítőket és hordozható futtatható fájlokat készít, ezért nincs szüksége az electron-builder Squirrel-telepítőcsomagjaira.
A minta
beállítása `.npmrc` értékre állítja `legacy-peer-deps=true`azt, így az npm nem telepíti automatikusan
ezeket a nem használt peer csomagokat. Az npm beállításának alkalmazásához ebből a könyvtárból futtassa a parancsokat.
így az npm ezt a beállítást használja.

Az első indítás letölti és betölti a `qwen3-0.6b` modellt, mielőtt megnyitná az ablakot.
Ez több percig is eltarthat. A katalógus elérhetősége a hardvertől függ, és változhat; egy felsorolt helyi modell nem jelent garanciát a felhőszolgáltatás életciklusára
vagy az elavulttá nyilvánítási szabályzatára.
Válassza ki a

Helyi modell **és a** Modell betöltése **lehetőséget a modellváltáshoz. Írjon be egy kérdést, majd** válassza a
Üzenet küldése **lehetőséget. A válaszok a generálás befejeztével jelennek meg**. (ez a felület (nem streameli a tokeneket
). Az). **Új beszélgetés** törli az aktuális beszélgetési kontextust.
A modellváltás is új beszélgetést indít.

### Függőségverziók

A lockfile az alább tesztelt verziókat rögzíti (2026. december 13-i ellenőrzés alapján).
Az Electron és az OpenAI a jegyzékben caret tartományokat használ, amelyek lehetővé teszik a frissítést ugyanazon
főverzión belül, amikor szándékosan frissíti a lockfile-t. `npm ci`
továbbra is a tesztelt verziókat használja.

| Csomag | Tesztelt verzió | Legutóbb ellenőrzött stabil kiadás |
| --- | --- | --- |
| [Electron](https://github.com/electron/electron/releases) | 45.6.1 | 45.7.0 |
| [OpenAI JavaScript SDK](https://github.com/openai/openai-node/releases) | 7.71.0 | 7.74.0 |
| [Foundry Local SDK](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0) | 2.5.0 | 2.5.0 |
| [electron-store](https://www.npmjs.com/package/electron-store) | 12.0.0 | 12.0.0 |
| [electron-window-state](https://www.npmjs.com/package/electron-window-state) | 5.0.3 | 5.0.3 |
| [electron-builder](https://github.com/electron-userland/electron-builder/releases) | 26.18.1 | 26.18.1 |

Az Electron 45.7.0 és az OpenAI 7.74.0 legújabb stabil kiadásait még nem
ellenőriztük ezzel a mintával. Nincs szükség előzetes verziójú csomagokra. Az alkalmazás a Node.js beépített
modulját használja `crypto.randomUUID()` külön UUID-függőség helyett.

## A minta felépítése

A renderer az Electronban megjelenített weboldal. Nem férhet hozzá közvetlenül a Node.js-hez vagy
a modellhez. Az előtöltő szkript néhány folyamatközi
kommunikációs ((IPC)) metódust tesz elérhetővé, hogy az oldal modellbetöltést és csevegést kérhessen.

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

Az SDK feloldja a katalógusbeli aliast, letölti és betölti a kiválasztott modellt, majd
elindítja a beágyazott webszolgáltatást. A fő folyamat átadja a `model.id` címet az OpenAI
kliensnek. A modellkezelők a fő folyamatban maradnak; az IPC-hídon csak szerializálható modelladatok
haladnak át.

Az OpenAI SDK továbbra is támogatja a `chat.completions.create()`használatát, amely megfelel a Foundry
Local `/v1/chat/completions` végpontjának. A kliens frissítése nem teszi szükségessé, hogy
ez a minta felhő-API-ra váltson. `electron-store` mostantól ES-modul
alapértelmezett exportot tesz elérhetővé, amelyhez a CommonJS főfolyamatból így lehet hozzáférni: `.default` a

## Fejlesztés és csomagolás

Fejlesztési módban nyissa meg az Electron fejlesztői eszközeit. Az egységtesztek a Node.js beépített
tesztfuttatóját használják, és nem igényelnek külön tesztelési keretrendszert.

```powershell
npm run dev
npm test
npm run test:smoke
```

A füstteszt ideiglenes beállítási profillal megnyitja a valódi alkalmazást,
betölti a natív SDK-t, ellenőrzi a katalógust és az előtöltő hidat, majd kilép. Nem
tölt le modellt és nem generál választ, a mentett csevegéseket pedig
változatlanul hagyja. Az egységtesztek valódi OpenAI SDK-kérést is küldenek egy helyi tesztkiszolgálónak; ez az ellenőrzés nem modellkövetkeztetési teszt. Nincs beállítva
JavaScript-lintelési parancs.
A

Windows-célokhoz Windows rendszeren készítsen buildet, a függőségek telepítéséhez használt gépével azonos
architektúrán (x64 x64-en, ARM64 ARM64-en). Az SDK
telepítési lépése előkészíti a gép natív könyvtárait; ne használja fel újra a
`node_modules` könyvtárát másik architektúrához. Az alapértelmezett Electron-ikon használatos;
nincs szükség egyéni ikonra vagy telepítői elemekre. Az Electron alkalmazásarchívuma
((ASAR)) ki van kapcsolva ebben a mintában, így az SDK natív könyvtárainak elérési útjai a lemezen található
valódi fájlokra mutatnak.

```powershell
# Create an unpacked application in dist/
npm run pack

# Create Windows installers and a portable executable in dist/
npm run dist
```

A telepítő kimenete nincs aláírva, és ez az oktatási minta nem tartalmaz frissítések
közzétételére szolgáló szolgáltatást vagy automatikus frissítőt. Ez nem
éles használatra kész alkalmazás.

Windows 11 x64 rendszeren a tiszta telepítés, mind a 10 egységteszt, az/API-tesztek, az Electron-füstteszt, a natív HTTP
végpont, a kicsomagolt build, valamint az NSIS- `/v1/models` és a hordozható csomagolás is sikeres volt. Az alább ismertetett buildeszköz-függőségek frissítése után
a tiszta telepítés, az egységtesztek, az
API-tesztek, a füstteszt, a kicsomagolt build, valamint az NSIS- és a hordozható csomagolás ismét sikeres volt./A kicsomagolt build
a frissítés előttivel megegyező fájlokat tartalmazta. A modell letöltését és a csevegési
következtetést, a létrehozott futtatható fájl telepítését és az ARM64-es működést nem
ellenőriztük.
Buildeszköz-függőségek felülbírálása

### A legújabb stabil kiadású electron-builder 26.18.1 olyan verzióktól függ, amelyeknél ismert biztonsági problémák vannak:

és
`tar`, `glob` csomagok. `minimatch` Ezeket a csomagokat csak a buildeszközök használják, a futó alkalmazás nem. A
mező `overrides` az
alatt `package.json` az electron-builder következő főverziója által már használt újabb verziókra állítja át a buildert:
Felülírás

| Hatás | A |
| --- | --- |
| `@electron/asar` `^4.3.4` | 7-es verzióját `glob` a `glob` 14.0.6-os vagy újabb verziójára cseréli |
| `@electron/universal` `^3.0.6` | ASAR 4-et használ; csak macOS-es univerzális buildekhez szükséges |
| `minimatch` `^11.0.8` a `app-builder-lib` | builder `minimatch` 10 |
| `tar` `^8.0.2` verzióját cseréli le `app-builder-lib` | A builder a letöltött buildeszközöket a `tar` |

segítségével bontja ki. `node-gyp` bejegyzés megtartja a `node-gyp` verziót `tar` 7-es főverzión. A node-gyp 12.4.0, amelyet a
`@electron/rebuild` 4.2.1 használ, nem tudja letölteni a Node.js fejléceit a `tar` 8.
címről. A node-gyp 13.2.0 hozzáadja a `tar` 8 támogatását. Amint ez a verzió elérhető, adjon hozzá egy
`node-gyp` `^13.2.0` felülírást, távolítsa el a `tar` 7-es bejegyzést, és emelje meg a
`engines.node` tartományt, hogy megfeleljen a node-gyp 13-nak (`^22.22.2 || ^24.15.0 || >=26.0.0`).
Ez a minta előre lefordított natív könyvtárakat használ, ezért a csomagolás nem futtatja a node-gyp-et.

Futtassa a `npm audit` parancsot a függőségek biztonsági problémáinak ellenőrzéséhez. 2026. december 13-án a teljes
audit **1 magas súlyosságú** problémát jelzett: a `tar` 7.5.24-es verziót, amelyet kizárólag a `node-gyp`
használ a `@electron/rebuild`. `npm audit --omit=dev` jelentette. **nulla**. Ne
futtassa ész nélkül az `npm audit fix --force` parancsot: megváltoztathatja a tesztelt eszközláncot.

## Hibaelhárítás és adattárolás

Ha az indítás nem sikerül, az alkalmazás hibaüzenetet jelenít meg. Ellenőrizze az üzenetet,
a rendelkezésre álló lemezterületet, az első letöltéshez szükséges hálózati hozzáférést és a modell
katalógusát. Az elérhető aliasek listáját ezzel tekintheti meg: `foundry model list` ha az
opcionális CLI telepítve van. Ha az alapértelmezett alias nem érhető el, az első indítás előtt módosítsa az alapértelmezést
`model` a `electron.js` fájlban.

A beállításokat és a beszélgetési előzményeket az `electron-store` tárolja az Electron
felhasználónkénti alkalmazásadat-könyvtárában. Ez a tárhely **nincs titkosítva.**. Az alkalmazás bezárásakor
az aktuális modell betöltése megszűnik, és az SDK-kezelő erőforrásai felszabadulnak.
Ne adjon meg bizalmas információkat ebben az oktatási mintában.

Ha már elindított egy korábbi verziót, a forráskódban megváltoztatott alapértelmezés nem írja felül a
mentett modellválasztást. Zárja be az alkalmazást, készítsen biztonsági másolatot, majd távolítsa el annak
fájlját `config.json` a `Foundry Local Chat` vagy
`foundry-local-chat-windows11` mappából, amely itt található: `%APPDATA%` a beállítások
és az előzmények alaphelyzetbe állításához. A mappa pontos neve attól függ, hogyan indította el az Electron alkalmazást.

Ez a minta nem valósít meg és nem állít be felhőre váltást, beszélgetésexportot, Mica-effekteket, automatikus frissítéseket vagy
végpontok közötti teszteket. A mintában beállított
tartalombiztonsági szabályzat letiltja a renderer hálózati kapcsolatait; a modellkéréseket
kizárólag a fő folyamat küldi.

## További tanulás

Nézze meg a [09. mintát](../09/README.md) a többügynökös vezénylésről, vagy a
[10. mintát](../10/README.md) az eszközintegrációról. Az SDK API-jairól a
[Foundry Local JavaScript SDK v2 dokumentációjában olvashat.](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->