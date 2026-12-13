# Windows 11 Chat Sample - Foundry Local

This Electron sample provides a small desktop chat interface for a model running
on your computer. Electron combines a web interface with a desktop application.
Start here to explore model loading, chat requests, and a restricted bridge
between the interface and the main application process.

The sample uses Foundry Local JavaScript SDK **2.5.0**. It starts the SDK's optional
local HTTP service and sends OpenAI-compatible requests using the **resolved model
ID**, not the catalog alias. It does not use a cloud model or require a cloud key.

## Prerequisites

Use Windows 11 on x64 or ARM64 hardware, with at least 8 GB RAM and 10 GB free
storage. Larger models need more memory. Internet access is needed to install
dependencies and download a model; replies are generated locally.

Install a supported Node.js LTS release (Node.js 22.12 or newer) with npm 10 or newer,
and Git. The SDK requires Node.js 20 or newer; use a supported LTS release rather
than an end-of-life release. Electron is a project dependency, so you do not need
a global Electron installation.

For optional command-line catalog checks, install Foundry Local **2.5.0**
(CLI **0.14.0**) using the instructions at [Foundry Local](https://foundrylocal.ai).
The application uses its own SDK manager; starting a separate CLI server does
not configure the application's endpoint.

## Set up and run

Open PowerShell in your cloned repository, then move to the sample directory.
Keep subsequent commands in this directory so they use the sample's manifest.

```powershell
cd Module08/samples/08
npm install
npm start
```

The first launch downloads and loads `qwen3-0.6b` before opening the window.
This can take several minutes. Catalog availability depends on your hardware
and may change; a listed local model is not a guarantee of any cloud lifecycle
or deprecation policy.

Select **Local model** and **Load model** to change models. Enter a question and
choose **Send message**. Replies appear when generation completes (this interface
does not stream tokens). **New conversation** clears the current chat context.
Changing models also starts a fresh conversation.

### Lockfile status

There is currently no committed `package-lock.json`. The direct dependencies are
pinned to published versions, but transitive dependencies are not locked.
**Do not use `npm ci` yet:** it requires a generated lockfile. No lockfile was
fabricated by hand, and npm installation and application launch were not performed
as part of this repair.

A maintainer with npm available should generate and review the lockfile, then
commit it in this directory:

```powershell
npm install --package-lock-only
npm ci
npm test
npm start
```

Review the generated lockfile to ensure it uses only the public npm registry,
not a private mirror. After that lockfile is committed, new learners can use
`npm ci` instead of `npm install` for a reproducible installation.

## How the sample fits together

The renderer is the web page shown inside Electron. It cannot access Node.js or
the model directly. The preload script exposes a small set of inter-process
communication (IPC) methods so the page can request model loading and chat.

```text
08/
|-- README.md
|-- package.json
|-- electron.js                 Main process, SDK manager, chat and local storage
|-- preload.js                  Restricted IPC bridge
|-- src/
|   |-- index.html              Chat form and model selector
|   |-- styles.css              System-font light/dark styling
|   `-- app.js                  Renderer events and conversation context
`-- __tests__/
    |-- external-links.test.js  External-link policy regression tests
    `-- setup.test.js           Setup and preload contract checks
```

The SDK resolves the catalog alias, downloads and loads the selected model, and
starts its embedded web service. The main process passes `model.id` to the OpenAI
client. Model handles remain in the main process; only serializable model
information crosses the IPC bridge.

## Development and packaging

Use development mode to open Electron's developer tools. Unit tests use Node.js's
built-in test runner and do not require a separate test framework.

```powershell
npm run dev
npm test
```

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

Installer output is unsigned and this educational sample has no configured
update publishing service. Installation, native SDK loading, packaging, and
model inference still need verification on a Windows machine. This is not a
production-ready application.

## Troubleshooting and data storage

If startup fails, the application shows an error dialog. Check the message,
available disk space, network access for the initial download, and the model
catalog. You can inspect available aliases with `foundry model list` if the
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
[Foundry Local JavaScript SDK documentation](https://github.com/microsoft/Foundry-Local/tree/main/sdk/js).
