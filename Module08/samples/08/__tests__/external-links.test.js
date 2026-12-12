const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const test = globalThis.test || require('node:test').test;

function createHandler(openExternal = () => Promise.resolve()) {
  let handler;
  const openedUrls = [];
  const errors = [];
  const context = vm.createContext({
    URL,
    __dirname: path.join(__dirname, '..'),
    console: {
      log() {},
      warn() {},
      error(message) { errors.push(message); }
    },
    process: { env: {}, platform: 'win32' },
    require(name) {
      switch (name) {
        case 'electron':
          return {
            app: { whenReady: () => ({ then() {} }), on() {} },
            BrowserWindow: class {
              constructor() {
                this.webContents = {
                  setWindowOpenHandler(callback) { handler = callback; }
                };
              }
              loadFile() {}
              once() {}
              on() {}
            },
            shell: {
              openExternal(url) {
                openedUrls.push(url);
                return openExternal(url);
              }
            },
            nativeTheme: { shouldUseDarkColors: false }
          };
        case 'electron-updater':
          return { autoUpdater: { on() {} } };
        case 'electron-window-state':
          return () => ({ width: 1200, height: 800, manage() {} });
        case 'electron-store':
          return class {};
        case 'foundry-local-sdk':
          return { FoundryLocalManager: class {} };
        case 'openai':
          return class {};
        case 'uuid':
          return { v4() {} };
        case 'path':
          return path;
        default:
          throw new Error(`Unexpected dependency: ${name}`);
      }
    }
  });
  const source = fs.readFileSync(path.join(__dirname, '..', 'electron.js'), 'utf8');
  vm.runInContext(source, context);
  vm.runInContext('createMainWindow()', context);
  return { handler, openedUrls, errors };
}

function assertDenied(result) {
  assert.equal(result.action, 'deny');
  assert.deepEqual(Object.keys(result), ['action']);
}

test('opens approved HTTPS links externally without creating an Electron window', () => {
  for (const host of ['learn.microsoft.com', 'github.com', 'microsoft.github.io']) {
    const { handler, openedUrls } = createHandler();
    assertDenied(handler({ url: `https://${host}/docs?q=foundry#local` }));
    assert.deepEqual(openedUrls, [`https://${host}/docs?q=foundry#local`]);
  }
});

test('normalizes approved hosts and the default HTTPS port before opening', () => {
  const { handler, openedUrls } = createHandler();
  assertDenied(handler({ url: 'HTTPS://GITHUB.COM:443/microsoft/Foundry-Local' }));
  assert.deepEqual(openedUrls, ['https://github.com/microsoft/Foundry-Local']);
});

test('blocks local files, network shares, insecure URLs and custom protocols', () => {
  for (const url of [
    'file:///C:/Windows/System32/calc.exe',
    'file://server/share/payload',
    '\\\\server\\share\\payload',
    'smb://server/share',
    'ms-msdt:/id',
    'search-ms:query=test',
    'javascript:alert(1)',
    'data:text/html,test',
    'mailto:user@example.com',
    'http://github.com/microsoft',
    'https://127.0.0.1/',
    'https://localhost/',
    'https://169.254.169.254/',
    'https://[::1]/'
  ]) {
    const { handler, openedUrls } = createHandler();
    assertDenied(handler({ url }));
    assert.deepEqual(openedUrls, [], url);
  }
});

test('rejects unapproved hosts, lookalikes, credentials and nondefault ports', () => {
  for (const url of [
    'https://example.com/',
    'https://github.com.evil.example/',
    'https://evilgithub.com/',
    'https://subdomain.github.com/',
    'https://github.com./',
    'https://github.com@evil.example/',
    'https://user@github.com/',
    'https://user:password@github.com/',
    'https://github.com:8443/'
  ]) {
    const { handler, openedUrls } = createHandler();
    assertDenied(handler({ url }));
    assert.deepEqual(openedUrls, [], url);
  }
});

test('fails closed for malformed URLs', () => {
  for (const url of ['', 'not a URL', '/relative/path', '//github.com/docs', 'https://']) {
    const { handler, openedUrls } = createHandler();
    assertDenied(handler({ url }));
    assert.deepEqual(openedUrls, [], url);
  }
});

test('handles an external-open rejection without permitting a new window', async () => {
  const { handler, openedUrls, errors } = createHandler(() => Promise.reject(new Error('failed')));
  assertDenied(handler({ url: 'https://github.com/microsoft' }));
  await Promise.resolve();
  assert.deepEqual(openedUrls, ['https://github.com/microsoft']);
  assert.deepEqual(errors, ['Failed to open external link']);
});
