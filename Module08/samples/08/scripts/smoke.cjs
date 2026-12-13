const assert = require('node:assert/strict');
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const { spawnSync } = require('node:child_process');

if (process.versions.electron) {
  runElectronSmoke();
} else {
  const profile = fs.mkdtempSync(path.join(os.tmpdir(), 'foundry-chat-smoke-'));
  try {
    fs.writeFileSync(path.join(profile, 'config.json'), JSON.stringify({
      settings: { modelAutoLoad: false }
    }));
    const child = spawnSync(require('electron'), [__filename, profile], {
      stdio: 'inherit',
      timeout: 90000
    });
    if (child.error) throw child.error;
    process.exitCode = child.status ?? 1;
  } finally {
    // Chromium releases its profile files only after the Electron process exits.
    fs.rmSync(profile, { recursive: true, force: true, maxRetries: 3, retryDelay: 100 });
  }
}

function runElectronSmoke() {
  const { app, dialog } = require('electron');
  app.setPath('userData', process.argv[2]);
  app.setPath('sessionData', process.argv[2]);
  app.disableHardwareAcceleration();
  let passed = false;
  const timeout = setTimeout(() => fail(new Error('Electron startup timed out after 60 seconds.')), 60000);

  function fail(error) {
    console.error('Electron smoke test failed:', error);
    app.quit();
  }

  dialog.showErrorBox = (title, message) => fail(new Error(`${title}: ${message}`));
  app.on('browser-window-created', (_event, window) => {
    window.webContents.once('did-finish-load', async () => {
      try {
        const result = await window.webContents.executeJavaScript(`(async () => ({
          title: document.title,
          nodeIntegration: typeof require,
          info: await window.foundryChat.getAppInfo(),
          catalog: await window.foundryChat.listModels(),
          chat: await window.foundryChat.sendMessage({
            messages: [{ role: 'user', content: 'Hello' }],
            options: { stream: false }
          })
        }))()`);
        assert.equal(result.title, 'Foundry Local Chat');
        assert.equal(result.nodeIntegration, 'undefined');
        assert.equal(result.info.currentModel, null);
        assert.equal(result.catalog.success, true, result.catalog.error);
        assert.ok(result.catalog.models.some(model => model.alias === 'qwen3-0.6b'), 'The default model must be in the native catalog.');
        assert.equal(result.chat.success, false);
        assert.equal(result.chat.error, 'No model loaded');
        passed = true;
        console.log(`Electron smoke test passed: renderer, preload, native SDK and ${result.catalog.models.length} catalog models.`);
        app.quit();
      } catch (error) {
        fail(error);
      }
    });
  });

  app.once('will-quit', () => {
    clearTimeout(timeout);
    app.exit(passed ? 0 : 1);
  });
  try {
    require('../electron.js');
  } catch (error) {
    fail(error);
  }
}
