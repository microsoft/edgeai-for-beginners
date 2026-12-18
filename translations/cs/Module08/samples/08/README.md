# Ukázková aplikace chatu pro Windows 11 – Foundry Local

Tato ukázková aplikace Electron nabízí jednoduché desktopové rozhraní chatu pro model spuštěný
ve vašem počítači. Electron kombinuje webové rozhraní s desktopovou aplikací.
Začněte zde a prozkoumejte načítání modelů, požadavky chatu a omezený most
mezi rozhraním a hlavním procesem aplikace.

Ukázka používá JavaScript SDK Foundry Local **2.5.0**. Spouští volitelnou
lokální službu HTTP SDK a odesílá požadavky kompatibilní s OpenAI pomocí **vyřešeného modelu
ID**, nikoli aliasu z katalogu. Nepoužívá cloudový model ani nevyžaduje cloudový klíč.

## Předpoklady

Použijte Windows 11 na hardwaru x64 nebo ARM64 s alespoň 8 GB RAM a 10 GB volného
místa na disku. Větší modely potřebují více paměti. K instalaci
závislostí a stažení modelu je potřeba připojení k internetu; odpovědi se generují lokálně.

Nainstalujte [Node.js 26 LTS](https://nodejs.org/en/download) s npm **11.21.3 nebo novější**,
a Git. Při níže uvedených kontrolách byly použity Node.js 26.15.0 a npm 11.21.3. Balíček
podporuje Node.js 22.12 nebo novější, ale použijte podporovanou verzi LTS, nikoli
verzi po ukončení podpory. Electron je závislostí projektu, takže nepotřebujete globální
instalaci Electronu.

Chcete-li volitelně kontrolovat katalog z příkazového řádku, nainstalujte Foundry Local **2.5.0**
podle pokynů na stránce [Foundry Local](https://foundrylocal.ai).
Aplikace používá vlastního správce SDK; spuštění samostatného serveru CLI
nenastaví koncový bod aplikace.

## Nastavení a spuštění

Otevřete PowerShell ve svém naklonovaném úložišti a přejděte do adresáře ukázky.
Následující příkazy spouštějte v tomto adresáři, aby používaly manifest ukázky.

```powershell
cd Module08\samples\08
npm ci
npm start
```

`npm ci` nainstaluje přesné verze závislostí uvedené v `package-lock.json`. V
manifestu je také zaznamenán souhlas s kontrolovaným nativním instalačním skriptem Foundry Local
pro novější verze npm. Tato ukázka vytváří instalační programy NSIS a přenosné
spustitelné soubory, takže nepotřebuje balíčky instalačního programu Squirrel z electron-builder.
Nastavení `.npmrc` ukázky nastavuje `legacy-peer-deps=true`, čímž npm zabrání automatické instalaci
těchto nepoužívaných závislostí typu peer. Příkazy npm spouštějte z tohoto adresáře,
aby npm toto nastavení použil.

Při prvním spuštění se stáhne a načte `qwen3-0.6b` ještě před otevřením okna.
Může to trvat několik minut. Dostupnost v katalogu závisí na vašem hardwaru
a může se měnit; uvedení lokálního modelu v seznamu nezaručuje žádnou zásadu životního cyklu
ani ukončení podpory pro cloudové modely.

Vyberte **Lokální model** a **Načíst model** pro změnu modelů. Zadejte otázku a
zvolte **Odeslat zprávu**. Odpovědi se zobrazí po dokončení generování (toto rozhraní
nezobrazuje tokeny průběžně). **Nová konverzace** vymaže kontext aktuálního chatu.
Změna modelů také zahájí novou konverzaci.

### Verze závislostí

Soubor lock zaznamenává níže uvedené testované verze (zkontrolované 13. prosince 2026).
Electron a OpenAI v manifestu používají rozsahy s caret, které umožňují aktualizace v rámci
stejné hlavní verze, pokud soubor lock aktualizujete záměrně. `npm ci`
nadále používá testované verze.

| Balíček | Testovaná verze | Nejnovější zkontrolovaná stabilní verze |
| --- | --- | --- |
| [Electron](https://github.com/electron/electron/releases) | 45.6.1 | 45.7.0 |
| [OpenAI JavaScript SDK](https://github.com/openai/openai-node/releases) | 7.71.0 | 7.74.0 |
| [Foundry Local SDK](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0) | 2.5.0 | 2.5.0 |
| [electron-store](https://www.npmjs.com/package/electron-store) | 12.0.0 | 12.0.0 |
| [electron-window-state](https://www.npmjs.com/package/electron-window-state) | 5.0.3 | 5.0.3 |
| [electron-builder](https://github.com/electron-userland/electron-builder/releases) | 26.18.1 | 26.18.1 |

Nejnovější stabilní vydání Electron 45.7.0 a OpenAI 7.74.0 zatím nebyla
s touto ukázkou ověřena. Nejsou potřeba žádné předběžné balíčky. Aplikace používá
vestavěný modul Node.js `crypto.randomUUID()` místo samostatné závislosti UUID.

## Jak ukázka funguje

Renderer je webová stránka zobrazená uvnitř Electronu. Nemá přímý přístup k Node.js ani
k modelu. Skript preload zpřístupňuje malou sadu metod pro
meziprocesovou komunikaci (IPC) které umožňují stránce požadovat načtení modelu a chat.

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

SDK vyřeší alias z katalogu, stáhne a načte vybraný model a
spustí vloženou webovou službu. Hlavní proces předává `model.id` klientovi OpenAI
Modely zůstávají v hlavním procesu; přes most IPC se přenášejí pouze serializovatelné informace
o modelech.

SDK OpenAI nadále podporuje `chat.completions.create()`, což odpovídá službě Foundry
Local `/v1/chat/completions` Aktualizace klienta nevyžaduje
přechod této ukázky na cloudové API. `electron-store` nyní zpřístupňuje výchozí export modulu ES
který se z hlavního procesu CommonJS načítá jako `.default` .

## Vývoj a sestavení balíčku

Vývojový režim otevře vývojářské nástroje Electronu. Jednotkové testy používají
vestavěný testovací nástroj Node.js a nevyžadují samostatný testovací framework.

```powershell
npm run dev
npm test
npm run test:smoke
```

Smoke test otevře skutečnou aplikaci s dočasným profilem nastavení,
načte nativní SDK, zkontroluje katalog a most preload a poté se ukončí. Nestahuje
model ani negeneruje odpověď a uložené chaty ponechá beze změny. Jednotkové testy také odešlou skutečný požadavek SDK OpenAI místnímu testovacímu
serveru; nejde o test inference modelu. Není nakonfigurován žádný
příkaz pro lint JavaScriptu.
Sestavujte na Windows pro cíle Windows a použijte stejnou architekturu jako na počítači,

na kterém jste nainstalovali závislosti
x64 na x64, ARM64 na ARM64 (. Krok)instalace SDK připraví nativní knihovny pro tento počítač; jeho adresář
nepoužívejte pro jinou architekturu. Použije se výchozí ikona Electronu;
`node_modules` nejsou potřeba vlastní ikony ani prostředky instalačního programu. Archiv aplikace Electronu
ASAR
(je v této ukázce vypnutý, takže cesty k nativním knihovnám SDK odkazují na) skutečné soubory na disku.
Výstup instalačního programu není podepsaný a tato vzdělávací ukázka nemá službu

```powershell
# Create an unpacked application in dist/
npm run pack

# Create Windows installers and a portable executable in dist/
npm run dist
```

pro publikování aktualizací ani závislost na automatickém aktualizátoru. Nejde o
aplikaci připravenou pro produkční nasazení.
V systému Windows 11 x64 prošla čistá instalace, všech 10 jednotkových testů

API, smoke test Electronu, nativní koncový bod HTTP/, rozbalené sestavení a vytvoření balíčků NSIS
i přenosné verze. Po níže popsané aktualizaci závislostí nástrojů pro sestavení znovu prošly čistá instalace, jednotkové testy `/v1/models` API, smoke test, rozbalené
sestavení i vytvoření balíčků NSIS a přenosné verze. Rozbalené sestavení
obsahovalo stejné soubory jako před aktualizací. Stažení modelu a inference chatu,/instalace vytvořeného spustitelného souboru ani provoz na ARM64 nebyly
ověřeny.
Přepsání závislostí nástrojů pro sestavení
electron-builder 26.18.1, nejnovější stabilní verze, závisí na verzích
a

### se známými bezpečnostními upozorněními. Tyto balíčky používají pouze

nástroje pro sestavení, nikoli spuštěná aplikace. Pole
`tar`, `glob` v `minimatch` přepne
na novější verze, které již používá další hlavní verze electron-builderu: `overrides` Přepsání
Účinek `package.json` Nahrazuje
7 za

| 14.0.6 nebo novější | Používá ASAR 4; potřeba pouze pro univerzální sestavení macOS |
| --- | --- |
| `@electron/asar` `^4.3.4` | pro `glob` Nahrazuje `glob` verzi používanou nástrojem builder za |
| `@electron/universal` `^3.0.6` | Nástroj builder rozbaluje stažené nástroje pro sestavení pomocí |
| `minimatch` `^11.0.8` Položka `app-builder-lib` | ponechává `minimatch` 10 |
| `tar` `^8.0.2` na `app-builder-lib` | 7. node-gyp 12.4.0, který `tar` |

používá, nemůže stahovat hlavičkové soubory Node.js s `node-gyp` node-gyp 13.2.0 přidává podporu `node-gyp` 8. Jakmile bude tato verze dostupná, přidejte `tar` přepsání, odeberte položku
`@electron/rebuild` 7 a upravte rozsah `tar` 8.
tak, aby odpovídal node-gyp 13 `tar` Tato ukázka používá předem sestavené nativní knihovny, takže se při tvorbě balíčku node-gyp nespouští.
`node-gyp` `^13.2.0` Spusťte `tar` a zkontrolujte bezpečnostní upozornění závislostí. Dne 13. prosince 2026 úplný
`engines.node` audit nahlásil (`^22.22.2 || ^24.15.0 || >=26.0.0`).
1 závažný

nález: `npm audit` 7.5.24, používaná pouze nástrojem
prostřednictvím **nahlásil** nula `tar` Nespouštějte bez rozmyslu `node-gyp`
: může změnit testovanou sadu nástrojů. `@electron/rebuild`. `npm audit --omit=dev` Řešení problémů a ukládání dat **Pokud se spuštění nezdaří, aplikace zobrazí chybové dialogové okno. Zkontrolujte zprávu,**. volné místo na disku, síťové připojení potřebné pro první stažení a katalog
modelů. Dostupné aliasy můžete zobrazit pomocí `npm audit fix --force` pokud je nainstalováno

## volitelné CLI. Pokud výchozí alias není dostupný, před prvním spuštěním upravte výchozí

hodnotu v
.
Nastavení a historie konverzací se ukládají pomocí `foundry model list` do uživatelského
adresáře dat aplikace Electron. Toto úložiště není
`model` šifrované `electron.js` Zavřením

aplikace se uvolní aktuální model a odstraní se správce SDK. `electron-store` Do této vzdělávací ukázky nezadávejte citlivé informace.
Pokud jste již spustili starší verzi, změna výchozí hodnoty ve zdrojovém kódu nenahradí **uložený výběr modelu. Po zavření aplikace zálohujte a odstraňte její**. soubor
z adresáře
nebo složky v rámci

a obnovte tak nastavení
i historii. Přesný název složky závisí na způsobu spuštění Electronu.
Přepínání do cloudu, export konverzací, efekty Mica, automatické aktualizace a `config.json` end-to-end testy nejsou v této ukázce implementovány ani nakonfigurovány. Zásady `Foundry Local Chat` Content Security Policy blokují síťová připojení rendereru; požadavky na model
`foundry-local-chat-windows11` odesílá pouze hlavní proces. `%APPDATA%` Pokračujte v objevování
Prozkoumejte

ukázku 09
pro orchestraci více agentů nebo
ukázku 10
pro integraci nástrojů. Informace o API SDK najdete v dokumentaci

## Foundry Local JavaScript SDK v2.

Prozkoumejte [ukázku 09](../09/README.md) pro orchestraci více agentů nebo
[ukázku 10](../10/README.md) pro integraci nástrojů. Informace o API SDK najdete v dokumentaci
[Foundry Local JavaScript SDK v2.](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->