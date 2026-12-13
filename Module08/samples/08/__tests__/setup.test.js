const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const { test } = require('node:test');

const root = path.join(__dirname, '..');

test('entry points and renderer assets exist and packaging includes them', () => {
  const manifest = JSON.parse(fs.readFileSync(path.join(root, 'package.json'), 'utf8'));
  for (const file of [manifest.main, 'preload.js', 'src/index.html']) {
    assert.ok(fs.statSync(path.join(root, file)).isFile(), file);
  }
  const html = fs.readFileSync(path.join(root, 'src/index.html'), 'utf8');
  for (const [, file] of html.matchAll(/(?:src|href)="([^"]+)"/g)) {
    assert.ok(fs.statSync(path.join(root, 'src', file)).isFile(), file);
  }
  for (const pattern of manifest.build.files) {
    assert.ok(fs.existsSync(path.join(root, pattern.replace('/**/*', ''))), pattern);
  }
  assert.ok(manifest.build.files.includes('preload.js'));
  assert.ok(manifest.build.files.includes('src/**/*'));
  assert.equal(manifest.build.asar, false);
  assert.equal(manifest.build.win.icon, undefined);
  assert.equal(manifest.build.extraFiles, undefined);
});

test('preload exposes only named methods and forwards their arguments', async () => {
  let exposed;
  const calls = [];
  const source = fs.readFileSync(path.join(root, 'preload.js'), 'utf8');
  vm.runInNewContext(source, {
    require(name) {
      assert.equal(name, 'electron');
      return {
        contextBridge: {
          exposeInMainWorld(name, api) {
            assert.equal(name, 'foundryChat');
            exposed = api;
          }
        },
        ipcRenderer: {
          invoke(...args) {
            calls.push(args);
            return Promise.resolve('response');
          }
        }
      };
    }
  });
  assert.deepEqual(Object.keys(exposed).sort(), [
    'getAppInfo', 'listModels', 'loadModel', 'sendMessage'
  ]);
  const data = { messages: [{ role: 'user', content: 'Hello' }], options: { stream: false } };
  assert.equal(await exposed.getAppInfo(), 'response');
  await exposed.listModels();
  await exposed.loadModel('example-alias');
  await exposed.sendMessage(data);
  assert.deepEqual(calls, [
    ['get-app-info'],
    ['list-available-models'],
    ['load-model', 'example-alias'],
    ['send-message', data]
  ]);
});

test('saving another chat turn replaces the full transcript instead of duplicating history', async () => {
  const handlers = new Map();
  const data = { conversations: [], streaming: false };
  const context = vm.createContext({
    __dirname: root,
    console,
    process: { env: {}, argv: [], platform: 'win32' },
    require(name) {
      switch (name) {
        case 'electron':
          return {
            app: {
              whenReady: () => ({ then: () => ({ catch() {} }) }),
              on() {}
            },
            ipcMain: { handle: (name, handler) => handlers.set(name, handler) }
          };
        case 'electron-store':
          return class {
            get(key, fallback) { return data[key] ?? fallback; }
            set(key, value) { data[key] = value; }
          };
        case 'electron-updater':
          return { autoUpdater: { on() {} } };
        case 'electron-window-state':
        case 'openai':
          return class {};
        case 'uuid':
          return { v4: () => 'conversation' };
        case 'path':
          return path;
        default:
          throw new Error(`Unexpected dependency: ${name}`);
      }
    }
  });
  vm.runInContext(fs.readFileSync(path.join(root, 'electron.js'), 'utf8'), context);
  vm.runInContext(`
    setupIpcHandlers();
    currentModel = { id: 'resolved-model-id' };
    openaiClient = { chat: { completions: { create: async request => {
      if (request.model !== currentModel.id) throw new Error('Expected resolved model ID');
      return { choices: [{ message: { content: 'Reply' } }] };
    } } } };
  `, context);
  const send = handlers.get('send-message');
  const messages = [{ role: 'user', content: 'First question' }];
  const first = await send({}, { messages, options: { stream: false } });
  assert.equal(first.success, true);
  messages.push(
    { role: 'assistant', content: first.response },
    { role: 'user', content: 'Follow-up question' }
  );
  const second = await send({}, {
    messages,
    options: { stream: false, conversationId: first.conversationId }
  });
  assert.equal(second.success, true);
  assert.equal(data.conversations.length, 1);
  assert.equal(data.conversations[0].messages.length, 4);
});
