# Ukážka chatu vo Windows 11 – Foundry Local

Táto ukážka v Electron poskytuje jednoduché desktopové rozhranie na chatovanie s modelom spusteným
vo vašom počítači. Electron kombinuje webové rozhranie s desktopovou aplikáciou.
Začnite tu a preskúmajte načítavanie modelov, požiadavky na chat a obmedzený most
medzi rozhraním a procesom hlavnej aplikácie.

Ukážka používa JavaScriptové SDK Foundry Local **2.5.0**. Spúšťa voliteľnú
lokálnu službu HTTP a odosiela požiadavky kompatibilné s OpenAI pomocou **vyriešeného modelu
ID**, nie aliasu z katalógu. Nepoužíva cloudový model ani nevyžaduje cloudový kľúč.

## Požiadavky

Použite Windows 11 na hardvéri x64 alebo ARM64, s aspoň 8 GB RAM a 10 GB voľného
úložiska. Väčšie modely potrebujú viac pamäte. Na inštaláciu
závislostí a stiahnutie modelu je potrebný prístup na internet; odpovede sa generujú lokálne.

Nainštalujte [Node.js 26 LTS](https://nodejs.org/en/download) s npm **vo verzii 11.21.3 alebo novšej**,
a Git. Pri nasledujúcich kontrolách sa použili Node.js 26.15.0 a npm 11.21.3. Balík
podporuje Node.js 22.12 alebo novší, ale použite podporované vydanie LTS, nie
vydanie po skončení životnosti. Electron je závislosťou projektu, takže globálnu inštaláciu
Electronu nepotrebujete.

Ak chcete voliteľne kontrolovať katalóg z príkazového riadka, nainštalujte Foundry Local **2.5.0**
podľa pokynov na stránke [Foundry Local](https://foundrylocal.ai).
Aplikácia používa vlastného správcu SDK; spustenie samostatného servera CLI
nenastaví koncový bod aplikácie.

## Nastavenie a spustenie

Otvorte PowerShell v naklonovanom úložisku a prejdite do adresára ukážky.
Nasledujúce príkazy spúšťajte v tomto adresári, aby používali manifest ukážky.

```powershell
cd Module08\samples\08
npm ci
npm start
```

`npm ci` nainštaluje presné verzie závislostí uvedené v `package-lock.json`. V
manifeste je zaznamenané aj schválenie kontrolovaného natívneho inštalačného skriptu Foundry Local
pre novšie vydania npm. Táto ukážka vytvára inštalačné balíky NSIS a prenosné
spustiteľné súbory, preto nepotrebuje inštalačné balíky Squirrel z electron-builder.
Nastavenie ukážky `.npmrc` nastavuje `legacy-peer-deps=true`, čím sa zabráni tomu, aby npm automaticky inštaloval
tieto nepoužívané závislosti peer. Príkazy npm spúšťajte z tohto adresára,
aby npm použil toto nastavenie.

Pri prvom spustení sa stiahne a načíta `qwen3-0.6b` ešte pred otvorením okna.
Môže to trvať niekoľko minút. Dostupnosť v katalógu závisí od vášho hardvéru
a môže sa meniť; uvedenie lokálneho modelu nezaručuje žiadne pravidlá životného cyklu
ani ukončenia podpory v cloude.

Vyberte **Lokálny model** a **Načítať model** na zmenu modelov. Zadajte otázku a
vyberte **Odoslať správu**. Odpovede sa zobrazia po dokončení generovania (toto rozhranie
nezobrazuje tokeny priebežne). **Nová konverzácia** vymaže kontext aktuálneho chatu.
Zmena modelov tiež začne novú konverzáciu.

### Verzie závislostí

Súbor lockfile zaznamenáva nižšie uvedené testované verzie (skontrolované 13. decembra 2026).
Electron a OpenAI v manifeste používajú rozsahy s caretom, ktoré umožňujú aktualizácie v rámci
rovnakej hlavnej verzie pri zámernej aktualizácii súboru lockfile. `npm ci`
naďalej používa testované verzie.

| Balík | Testovaná verzia | Najnovšie overené stabilné vydanie |
| --- | --- | --- |
| [Electron](https://github.com/electron/electron/releases) | 45.6.1 | 45.7.0 |
| [OpenAI JavaScript SDK](https://github.com/openai/openai-node/releases) | 7.71.0 | 7.74.0 |
| [Foundry Local SDK](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0) | 2.5.0 | 2.5.0 |
| [electron-store](https://www.npmjs.com/package/electron-store) | 12.0.0 | 12.0.0 |
| [electron-window-state](https://www.npmjs.com/package/electron-window-state) | 5.0.3 | 5.0.3 |
| [electron-builder](https://github.com/electron-userland/electron-builder/releases) | 26.18.1 | 26.18.1 |

Najnovšie stabilné vydania Electron 45.7.0 a OpenAI 7.74.0 ešte neboli
overené s touto ukážkou. Nie sú potrebné žiadne predbežné balíky. Aplikácia používa
vstavaný modul Node.js `crypto.randomUUID()` namiesto samostatnej závislosti UUID.

## Ako táto ukážka funguje

Renderer je webová stránka zobrazená v Electron. Nemá priamy prístup k Node.js ani
k modelu. Preload skript sprístupňuje malú súpravu metód na
medziprocesovú komunikáciu (IPC) aby stránka mohla požiadať o načítanie modelu a chat.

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

SDK vyrieši alias katalógu, stiahne a načíta vybraný model a
spustí jeho vstavanú webovú službu. Hlavný proces odovzdá `model.id` klientovi OpenAI
Modely zostávajú v hlavnom procese; cez most IPC prechádzajú iba serializovateľné
informácie o modeloch.

SDK OpenAI stále podporuje `chat.completions.create()`, čo zodpovedá koncovému bodu
Foundry Local `/v1/chat/completions` . Aktualizácia klienta nevyžaduje
prepnúť túto ukážku na cloudové API. `electron-store` teraz sprístupňuje predvolený export modulu
ES, ku ktorému sa pristupuje ako k `.default` z hlavného procesu CommonJS.

## Vývoj a balenie

Vývojový režim otvorí vývojárske nástroje Electronu. Jednotkové testy používajú
vstavaný testovací nástroj Node.js a nevyžadujú samostatný testovací framework.

```powershell
npm run dev
npm test
npm run test:smoke
```

Test smoke spustí skutočnú aplikáciu s dočasným profilom nastavení,
načíta natívne SDK, skontroluje katalóg a most preload a ukončí sa. Model
nesťahuje ani negeneruje odpoveď a uložené chaty zostávajú
nezmenené. Jednotkové testy tiež odosielajú skutočnú požiadavku SDK OpenAI na lokálny testovací
server; táto kontrola nie je testom odvodenia modelu. Nie je nakonfigurovaný žiadny
príkaz na lintovanie JavaScriptu.

Zostavenie pre Windows vykonajte na Windows, pričom použite rovnakú architektúru ako na
počítači, na ktorom ste nainštalovali závislosti (x64 na x64, ARM64 na ARM64). Krok
inštalácie SDK pripraví natívne knižnice pre daný počítač; nepoužívajte znova jeho
`node_modules` adresár pre inú architektúru. Používa sa predvolená ikona Electronu;
nie sú potrebné vlastné ikony ani podklady inštalátora. Archív aplikácie Electron
(ASAR) je v tejto ukážke vypnutý, aby cesty k natívnym knižniciam SDK ukazovali na
skutočné súbory na disku.

```powershell
# Create an unpacked application in dist/
npm run pack

# Create Windows installers and a portable executable in dist/
npm run dist
```

Výstup inštalátora nie je podpísaný a táto vzdelávacia ukážka nemá službu na publikovanie aktualizácií
ani závislosť od automatického aktualizátora. Nejde o aplikáciu
pripravenú na produkčné nasadenie.

Vo Windows 11 x64 prešli čistá inštalácia, všetkých 10 jednotkových/testov API, test smoke Electronu,
natívny koncový bod HTTP, `/v1/models` nezabalené zostavenie a balenie NSIS
aj prenosnej verzie. Po aktualizácii závislosti nástroja na zostavovanie opísanej
nižšie znova prešli čistá inštalácia, jednotkové/testy API, test smoke, nezabalené
zostavenie a balenie NSIS aj prenosnej verzie. Nezabalené zostavenie
obsahovalo rovnaké súbory ako pred aktualizáciou. Sťahovanie modelu a generovanie odpovedí
modelom, inštalácia vygenerovaného spustiteľného súboru ani prevádzka ARM64 neboli
overené.

### Prepisy závislostí nástrojov na zostavovanie

electron-builder 26.18.1, najnovšie stabilné vydanie, závisí od verzií
`tar`, `glob` a `minimatch` s verejne známymi bezpečnostnými upozorneniami. Tieto balíky sa používajú iba
v nástrojoch na zostavovanie, nie v spustenej aplikácii. Pole `overrides` v
súbore `package.json` presunie zostavovač na novšie verzie, ktoré už používa nasledujúca hlavná
verzia electron-builder:

| Prepis | Účinok |
| --- | --- |
| `@electron/asar` `^4.3.4` | Nahrádza `glob` verziu 7 verziou `glob` 14.0.6 alebo novšou |
| `@electron/universal` `^3.0.6` | Používa ASAR 4; potrebné iba pri univerzálnych zostaveniach macOS |
| `minimatch` `^11.0.8` pre `app-builder-lib` | Nahrádza závislosť zostavovača `minimatch` 10 |
| `tar` `^8.0.2` za `app-builder-lib` | Zostavovač rozbaľuje stiahnuté nástroje na zostavovanie pomocou `tar` |

Položka `node-gyp` zachováva `node-gyp` vo verzii `tar` 7. node-gyp 12.4.0, ktorý používa
`@electron/rebuild` 4.2.1, nedokáže stiahnuť hlavičkové súbory Node.js pomocou `tar` 8.
node-gyp 13.2.0 pridáva podporu `tar` verzie 8. Keď bude táto verzia dostupná, pridajte prepis
`node-gyp` `^13.2.0` , odstráňte položku `tar` 7 a zvýšte rozsah
`engines.node` tak, aby zodpovedal node-gyp 13 (`^22.22.2 || ^24.15.0 || >=26.0.0`).
Táto ukážka používa vopred zostavené natívne knižnice, takže balenie nespúšťa node-gyp.

Spustite `npm audit` na kontrolu bezpečnostných upozornení závislostí. Dňa 13. decembra 2026 úplný
audit nahlásil **1 závažný** nález: `tar` 7.5.24, používaný iba `node-gyp`
prostredníctvom `@electron/rebuild`. `npm audit --omit=dev` nahlásil **žiadne**. Nespúšťajte
ho `npm audit fix --force` naslepo: môže zmeniť testovanú sadu nástrojov.

## Riešenie problémov a ukladanie údajov

Ak sa spustenie nepodarí, aplikácia zobrazí chybové dialógové okno. Skontrolujte správu,
dostupné miesto na disku, sieťové pripojenie potrebné pri prvom sťahovaní a katalóg
modelov. Dostupné aliasy si môžete prezrieť pomocou `foundry model list` ak je nainštalované
voliteľné CLI. Ak predvolený alias nie je dostupný, pred prvým spustením zmeňte
`model` predvolenú hodnotu v `electron.js` .

Nastavenia a história konverzácií sa ukladajú pomocou `electron-store` do používateľského
adresára s údajmi aplikácie Electron. Toto úložisko nie je **šifrované**. Zatvorením
aplikácie sa uvoľní aktuálny model a zruší sa správca SDK.
Do tejto vzdelávacej ukážky nezadávajte citlivé informácie.

Ak ste už spustili staršiu verziu, zmena predvolenej hodnoty v zdrojovom kóde nenahradí
uložený výber modelu. Keď je aplikácia zatvorená, zálohujte a odstráňte jej
súbor `config.json` z adresára `Foundry Local Chat` alebo
`foundry-local-chat-windows11` priečinka v rámci `%APPDATA%` na obnovenie predvolených nastavení
a histórie. Presný názov priečinka závisí od spôsobu spustenia Electronu.

Prepínanie na cloud, export konverzácií, efekty Mica, automatické aktualizácie a
testy typu end-to-end nie sú touto ukážkou implementované ani nakonfigurované. Jej
zásady zabezpečenia obsahu blokujú sieťové pripojenia rendereru; požiadavky na model
odosiela iba hlavný proces.

## Pokračujte v štúdiu

Pozrite si [ukážku 09](../09/README.md) venovanú orchestrácii viacerých agentov alebo
[ukážku 10](../10/README.md) venovanú integrácii nástrojov. Informácie o API SDK nájdete v dokumentácii
[JavaScriptového SDK Foundry Local v2](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->