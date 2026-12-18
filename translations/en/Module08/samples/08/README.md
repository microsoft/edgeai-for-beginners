# Windows 11 Chat Sample - Foundry Local

This Electron sample provides a small desktop chat interface for a model running
on your computer. Electron combines a web interface with a desktop application.
Start here to explore model loading, chat requests, and a restricted bridge
between the interface and the main application process.

The sample uses Foundry Local JavaScript SDK **2.5.0**. It starts the SDK's optional
local HTTP service and sends OpenAI-compatible requests using the **resolved model
ID**, not the catalogue alias. It does not use a cloud model or require a cloud key.

## Prerequisites

Use Windows 11 on x64 or ARM64 hardware, with at least 8 GB RAM and 10 GB free
storage. Larger models need more memory. Internet access is needed to install
dependencies and download a model; replies are generated locally.

Install [Node.js 26 LTS](https://nodejs.org/en/download) with npm **11.21.3 or newer**,
and Git. Node.js 26.15.0 and npm 11.21.3 were used for the checks below. The package
supports Node.js 22.12 or newer, but use a supported LTS release rather than an
end-of-life release. Electron is a project dependency, so you do not need a global
Electron installation.

For optional command-line catalogue checks, install Foundry Local **2.5.0**
using the instructions at [Foundry Local](https://foundrylocal.ai).
The application uses its own SDK manager; starting a separate CLI server does
not configure the application's endpoint.

## Set up and run

Open PowerShell in your cloned repository, then move to the sample directory.
Keep subsequent commands in this directory so they use the sample's manifest.

```powershell
cd Module08\samples\08
npm ci
npm start
```

`npm ci` installs the exact dependency versions in `package-lock.json`. The
manifest also records the reviewed Foundry Local native-install script approval
for recent npm releases. This sample builds NSIS installers and portable
executables, so it does not need electron-builder's Squirrel installer packages.
The sample's `.npmrc` sets `legacy-peer-deps=true`, which stops npm installing
those unused peer packages automatically. Run npm commands from this directory
so npm uses that setting.

The first launch downloads and loads `qwen3-0.6b` before opening the window.
This can take several minutes. Catalogue availability depends on your hardware
and may change; a listed local model is not a guarantee of any cloud lifecycle
or deprecation policy.

Select **Local model** and **Load model** to change models. Enter a question and
choose **Send message**. Replies appear when generation completes (this interface
does not stream tokens). **New conversation** clears the current chat context.
Changing models also starts a fresh conversation.

### Dependency versions

The lockfile records the tested versions below (checked on 13 December 2026).
Electron and OpenAI use caret ranges in the manifest, allowing updates within
the same major version when you deliberately update the lockfile. `npm ci`
continues to use the tested versions.

| Package | Tested version | Latest GA release checked |
| --- | --- | --- |
| [Electron](https://github.com/electron/electron/releases) | 45.6.1 | 45.7.0 |
| [OpenAI JavaScript SDK](https://github.com/openai/openai-node/releases) | 7.71.0 | 7.74.0 |
| [Foundry Local SDK](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0) | 2.5.0 | 2.5.0 |
| [electron-store](https://www.npmjs.com/package/electron-store) | 12.0.0 | 12.0.0 |
| [electron-window-state](https://www.npmjs.com/package/electron-window-state) | 5.0.3 | 5.0.3 |
| [electron-builder](https://github.com/electron-userland/electron-builder/releases) | 26.18.1 | 26.18.1 |

The latest GA Electron 45.7.0 and OpenAI 7.74.0 releases have not yet been
validated with this sample. No preview packages are required. The app uses
Node.js's built-in `crypto.randomUUID()` rather than a separate UUID dependency.

## How the sample fits together

The renderer is the web page shown inside Electron. It cannot access Node.js or
the model directly. The preload script exposes a small set of inter-process
communication (IPC) methods so the page can request model loading and chat.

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

The SDK resolves the catalogue alias, downloads and loads the selected model, and
starts its embedded web service. The main process passes `model.id` to the OpenAI
client. Model handles remain in the main process; only serialisable model
information crosses the IPC bridge.

The OpenAI SDK still supports `chat.completions.create()`, which matches Foundry
Local's `/v1/chat/completions` endpoint. Updating the client does not require
switching this sample to a cloud API. `electron-store` now exposes an ES module
default export, accessed as `.default` from the CommonJS main process.

## Development and packaging

Use development mode to open Electron's developer tools. Unit tests use Node.js's
built-in test runner and do not require a separate test framework.

```powershell
npm run dev
npm test
npm run test:smoke
```

The smoke test opens the real application with a temporary settings profile,
loads the native SDK, checks the catalogue and preload bridge, and exits. It
does not download a model or generate a reply, and it leaves your saved chats
unchanged. The unit tests also send a real OpenAI SDK request to a local test
server; that check is not a model-inference test. There is no configured
JavaScript lint command.

Build on Windows for the Windows targets, using the same architecture as the
machine where you installed dependencies (x64 on x64, ARM64 on ARM64). The SDK's
install step prepares native libraries for that machine; do not reuse its
`node_modules` directory for a different architecture. The default Electron icon is used;
no custom icon or installer assets are required. Electron's application archive
(ASAR) is disabled for this sample so the SDK's native library paths point to
real files on disk.

```powershell
# Create an unpacked application in dist/
npm run pack

# Create Windows installers and a portable executable in dist/
npm run dist
```

Installer output is unsigned and this educational sample has no update
publishing service or automatic updater dependency. This is not a
production-ready application.

On Windows 11 x64, clean installation, all 10 unit/API tests, the Electron smoke
test, the native HTTP `/v1/models` endpoint, the unpacked build, and both NSIS
and portable packaging passed. After the build-tool dependency update described
below, clean installation, the unit/API tests, the smoke test, the unpacked
build and both NSIS and portable packaging passed again. The unpacked build
contained the same files as before the update. Model download and chat
inference, installing the generated executable, and ARM64 operation have not
been validated.

### Build-tool dependency overrides

electron-builder 26.18.1, the latest stable release, depends on versions of
`tar`, `glob` and `minimatch` with known advisories. These packages are only
used by the build tools, not by the running application. The `overrides` field
in `package.json` moves the builder to the newer versions that electron-builder's
next major version already uses:

| Override | Effect |
| --- | --- |
| `@electron/asar` `^4.3.4` | Replaces `glob` 7 with `glob` 14.0.6 or later |
| `@electron/universal` `^3.0.6` | Uses ASAR 4; only needed for macOS universal builds |
| `minimatch` `^11.0.8` for `app-builder-lib` | Replaces the builder's `minimatch` 10 |
| `tar` `^8.0.2` for `app-builder-lib` | The builder extracts downloaded build tools with `tar` |

The `node-gyp` entry keeps `node-gyp` on `tar` 7. node-gyp 12.4.0, which
`@electron/rebuild` 4.2.1 uses, can't download Node.js headers with `tar` 8.
node-gyp 13.2.0 adds `tar` 8 support. Once that version is available, add a
`node-gyp` `^13.2.0` override, remove the `tar` 7 entry, and raise the
`engines.node` range to match node-gyp 13 (`^22.22.2 || ^24.15.0 || >=26.0.0`).
This sample uses prebuilt native libraries, so packaging doesn't run node-gyp.

Run `npm audit` to check dependency advisories. On 13 December 2026, the full
audit reported **1 high** finding: `tar` 7.5.24, used only by `node-gyp`
through `@electron/rebuild`. `npm audit --omit=dev` reported **zero**. Do not
run `npm audit fix --force` blindly: it can change the tested toolchain.

## Troubleshooting and data storage

If startup fails, the application shows an error dialog. Check the message,
available disk space, network access for the initial download, and the model
catalogue. You can inspect available aliases with `foundry model list` if the
optional CLI is installed. If the default alias is unavailable, update the
`model` default in `electron.js` before the first launch.

Settings and conversation history are stored by `electron-store` in Electron's
per-user application data directory. This storage is **not encrypted**. Closing
the application unloads the current model and disposes its SDK manager.
Do not enter sensitive information into this educational sample.

If you already launched an older version, changing the source default does not
replace a saved model selection. With the application closed, back up and remove
its `config.json` from the `Foundry Local Chat` or
`foundry-local-chat-windows11` folder under `%APPDATA%` to reset settings
and history. The exact folder name depends on how Electron was launched.

Cloud switching, conversation export, Mica effects, automatic updates, and
end-to-end tests are not implemented or configured by this sample. Its
Content Security Policy blocks renderer network connections; model requests
are made only by the main process.

## Continue learning

Explore [sample 09](../09/README.md) for multi-agent orchestration, or
[sample 10](../10/README.md) for tool integration. For SDK APIs, see the
[Foundry Local JavaScript SDK v2 documentation](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->