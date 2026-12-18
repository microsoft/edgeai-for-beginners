# Windows 11 Chat Sample - Foundry Local

Dis Electron sample dey provide small desktop chat interface for model wey dey run
for your computer. Electron dey combine web interface with desktop application.
Start from here make you explore model loading, chat requests, and restricted bridge
between the interface and the main application process.

Di sample dey use Foundry Local JavaScript SDK **2.5.0**. E start di SDK own optional
local HTTP service and e dey send OpenAI-compatible requests wey use di **model wey dem don resolve
ID**, no be di catalogue alias. E no use cloud model or need cloud key.

## Prerequisites

Use Windows 11 for x64 or ARM64 hardware, wey get at least 8 GB RAM and 10 GB free
storage. Bigger models need more memory. You need internet access to install
dependencies and download one model; dem dey generate replies locally.

Install [Node.js 26 LTS](https://nodejs.org/en/download) wit npm **11.21.3 or newer**,
and Git. Dem use Node.js 26.15.0 and npm 11.21.3 do di checks wey dey below. Di package
dey support Node.js 22.12 or newer, but make you use LTS release wey dem still support instead of
release wey don reach end-of-life. Electron na project dependency, so you no need global
installation of Electron.

For optional checks of the command-line catalogue, install Foundry Local **2.5.0**
wey you go find for [Foundry Local](https://foundrylocal.ai).
The application dey use e own SDK manager; starting another CLI server no
configure the application endpoint.

## Set am up and run am

Open PowerShell for your cloned repository, then move go the sample directory.
Make sure say the commands wey follow dey this directory, so dem go use the sample manifest.

```powershell
cd Module08\samples\08
npm ci
npm start
```

`npm ci` dey install di exact dependency versions wey dey inside `package-lock.json`. Di
di manifest still dey record approval wey dem review for Foundry Local native-install script
for recent npm releases. Dis sample dey build NSIS installers and portable
executable files, so e no need electron-builder's Squirrel installer packages.
Di sample own `.npmrc` dey set `legacy-peer-deps=true`, wey dey stop npm from installing
those unused peer packages automatically. Run npm commands from dis directory
so npm go use dat setting.

The first time you launch am, e go download and load `qwen3-0.6b` before e open the window.
This fit take some minutes. Whether catalogue dey available depend on your hardware
and e fit change; model wey dey listed as local no be guarantee say e get any cloud lifecycle
or deprecation policy.

Pick **Local model** and **Load model** to change models. Enter one question and
pick **Send message**. Replies go show when generation don finish (this interface
no dey stream tokens). **Fresh conversation** go clear the current chat context.
If you change models, e go start fresh conversation too.

### Veshen dependency

Lockfile dey record di versions wey dem test wey dey below (dem check am on 13 December 2026).
Electron and OpenAI dey use caret ranges for di manifest, wey allow updates inside
di same major version wen you deliberately update di lockfile. `npm ci`
e still dey use di versions wey dem test.

| Package | Version we test | Latest GA release we check |
| --- | --- | --- |
| [Electron](https://github.com/electron/electron/releases) | 45.6.1 | 45.7.0 |
| [OpenAI JavaScript SDK](https://github.com/openai/openai-node/releases) | 7.71.0 | 7.74.0 |
| [Foundry Local SDK](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0) | 2.5.0 | 2.5.0 |
| [electron-store](https://www.npmjs.com/package/electron-store) | 12.0.0 | 12.0.0 |
| [electron-window-state](https://www.npmjs.com/package/electron-window-state) | 5.0.3 | 5.0.3 |
| [electron-builder](https://github.com/electron-userland/electron-builder/releases) | 26.18.1 | 26.18.1 |

The latest GA Electron 45.7.0 and OpenAI 7.74.0 releases never yet
don validate am with this sample. Dem no need any preview packages. The app dey use
the one wey Node.js get inside `crypto.randomUUID()` instead of one separate UUID dependency.

## Wetin make the sample work together

Renderer na di web page wey dem dey show inside Electron. E no fit access Node.js or
di model direct. Di preload script dey expose small set of inter-process
communication (IPC) methods so di page fit request make dem load model and chat.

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

SDK dey resolve the catalogue alias, download and load the model wey dem select, and
e start im embedded web service. The main process dey pass `model.id` give the OpenAI
client. Model handles dey remain for the main process; na only serialisable model
information dey cross the IPC bridge.

OpenAI SDK still dey support `chat.completions.create()`, wey match Foundry
Local own `/v1/chat/completions` endpoint. To update di client no require
make you switch dis sample go cloud API. `electron-store` now dey expose an ES module
default export, wey dem dey access as `.default` from di CommonJS main process.

## Development and packaging

Use development mode take open Electron's developer tools. Unit tests dey use Node.js's
built-in test runner, and dem no need separate test framework.

```powershell
npm run dev
npm test
npm run test:smoke
```

Di smoke test go open di real application wit temporary settings profile,
load di native SDK, check di catalogue and preload bridge, and comot. E
no go download any model or generate reply, and e go leave your saved chats
as dem be. Di unit tests still dey send one real OpenAI SDK request go one local test
server; dat check no be model-inference test. No get any configured
JavaScript lint command.

Build am for di Windows targets for Windows, using di same architecture as di
machine wey you install dependencies on (x64 for x64, ARM64 for ARM64). Di SDK im
install step dey prepare native libraries for dat machine; no use im
`node_modules` directory for another architecture. Dem dey use default Electron icon;
No custom icon or installer assets dey needed. Electron im application archive
(ASAR) dem disable am for dis sample so di SDK im native library paths dey point to
real files wey dey disk.

```powershell
# Create an unpacked application in dist/
npm run pack

# Create Windows installers and a portable executable in dist/
npm run dist
```

Installer output no get digital signature, and this educational sample no get update
publishing service or dependence on automatic updater. This no be a
application wey ready for production.

For Windows 11 x64, for clean installation, all 10 unit/API tests, the Electron smoke
test, the native HTTP `/v1/models` endpoint, the unpacked build, and both NSIS
and portable packaging don pass. After the build-tool dependency update wey dem describe
below, clean installation, the unit/API tests, the smoke test, the unpacked
build and both NSIS and portable packaging don pass again. The unpacked build
get the same files as before the update. Model download and chat
inference, installing the generated executable, and ARM64 operation never
don get validated.

### Override wey dey affect build-tool dependencies

electron-builder 26.18.1, di latest stable release, dey depend on versions of
`tar`, `glob` and `minimatch` wey get known advisories. Dem dey use dis packages only
na di build tools dey use dem, no be di application wey dey run. Di `overrides` field
inside `package.json` dey move di builder go di newer versions wey electron-builder im
next major version don already dey use:

| Override | Wetin e dey do |
| --- | --- |
| `@electron/asar` `^4.3.4` | E replace `glob` 7 wit `glob` 14.0.6 or any later version |
| `@electron/universal` `^3.0.6` | E dey use ASAR 4; na only macOS universal builds need am |
| `minimatch` `^11.0.8` for `app-builder-lib` | E replace the builder own `minimatch` 10 |
| `tar` `^8.0.2` for `app-builder-lib` | The builder dey extract build tools wey e don download wit `tar` |

Di `node-gyp` entry dey keep `node-gyp` for `tar` 7. node-gyp 12.4.0, wey
`@electron/rebuild` 4.2.1 dey use, no fit download Node.js headers wit `tar` 8.
node-gyp 13.2.0 add `tar` 8 support. Once dat version dey available, add one
`node-gyp` `^13.2.0` override, remove di `tar` 7 entry, and raise di
`engines.node` range make e match node-gyp 13 (`^22.22.2 || ^24.15.0 || >=26.0.0`).
Dis sample dey use prebuilt native libraries, so packaging no dey run node-gyp.

Run `npm audit` to check warning about dependencies. On 13 Disemba 2026, di full
audit report **1 serious** problem: `tar` 7.5.24, wey na only `node-gyp`
dey use am through `@electron/rebuild`. `npm audit --omit=dev` report **zero**. No
run am `npm audit fix --force` blindly: e fit change di toolchain wey dem test.

## How to solve wahala and store data

If startup no work, di application go show error dialog. Check di message,
disk space wey dey available, network access for di first download, and di model
catalogue. You fit check di aliases wey dey available with `foundry model list` if di
optional CLI dey installed. If di default alias no dey available, update di
`model` default inside `electron.js` before di first launch.

Dem dey store settings and conversation history by `electron-store` for Electron's
directory wey dey hold application data for each user. Dem store dis data **no dey encrypted**. When you close
the application, e dey unload the current model and dispose im SDK manager.
No enter sensitive information inside dis educational sample.

If you don already launch an older version, changing the source default no go
replace a model choice wey dem don save. When you don close the application, back up and remove
im `config.json` from di `Foundry Local Chat` or
`foundry-local-chat-windows11` folder wey dey under `%APPDATA%` to reset settings
and history. The exact folder name depend on how dem launch Electron.

switching between cloud services, exporting conversations, Mica effects, automatic updates, and
end-to-end tests no dey implemented or configured by dis sample. Im
Content Security Policy dey block network connections from renderer; model requests
na only the main process dey make.

## Continue to dey learn

Check out [sample 09](../09/README.md) for how to coordinate multiple agents, abi
[sample 10](../10/README.md) for how to integrate tools. For SDK APIs, check
[Foundry Local JavaScript SDK v2 documentation](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->