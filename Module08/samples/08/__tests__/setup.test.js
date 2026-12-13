const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const { test } = require('node:test');
const { createServer } = require('node:http');
const OpenAI = require('openai');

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
          return { default: class {
            get(key, fallback) { return data[key] ?? fallback; }
            set(key, value) { data[key] = value; }
          } };
        case 'electron-window-state':
        case 'openai':
          return class {};
        case 'node:crypto':
          return { randomUUID: () => 'conversation' };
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
      if (request.temperature !== 0) throw new Error('Expected the requested zero temperature');
      return { choices: [{ message: { content: 'Reply' } }] };
    } } } };
  `, context);
  const send = handlers.get('send-message');
  const messages = [{ role: 'user', content: 'First question' }];
  const first = await send({}, { messages, options: { stream: false, temperature: 0 } });
  assert.equal(first.success, true);
  messages.push(
    { role: 'assistant', content: first.response },
    { role: 'user', content: 'Follow-up question' }
  );
  const second = await send({}, {
    messages,
    options: { stream: false, temperature: 0, conversationId: first.conversationId }
  });
  assert.equal(second.success, true);
  assert.equal(data.conversations.length, 1);
  assert.equal(data.conversations[0].messages.length, 4);
});

test('OpenAI SDK sends the Foundry-compatible chat request to the local endpoint', async t => {
  let received;
  const server = createServer(async (request, response) => {
    let body = '';
    for await (const chunk of request) body += chunk;
    received = { method: request.method, url: request.url, body: JSON.parse(body) };
    response.writeHead(200, { 'Content-Type': 'application/json' });
    response.end(JSON.stringify({
      id: 'local-chat',
      object: 'chat.completion',
      created: 1,
      model: 'resolved-model-id',
      choices: [{ index: 0, message: { role: 'assistant', content: 'Local reply' }, finish_reason: 'stop' }]
    }));
  });
  await new Promise((resolve, reject) => {
    server.once('error', reject);
    server.listen(0, '127.0.0.1', resolve);
  });
  t.after(() => new Promise((resolve, reject) => server.close(error => error ? reject(error) : resolve())));
  const client = new OpenAI({
    baseURL: `http://127.0.0.1:${server.address().port}/v1`,
    apiKey: 'none',
    maxRetries: 0
  });
  const request = {
    model: 'resolved-model-id',
    messages: [{ role: 'user', content: 'Hello' }],
    max_tokens: 1000,
    temperature: 0,
    stream: false
  };
  const response = await client.chat.completions.create(request);
  assert.deepEqual(received, { method: 'POST', url: '/v1/chat/completions', body: request });
  assert.equal(response.choices[0].message.content, 'Local reply');
});
