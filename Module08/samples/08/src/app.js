const modelSelect = document.getElementById('model');
const loadButton = document.getElementById('load');
const prompt = document.getElementById('prompt');
const sendButton = document.getElementById('send');
const newChatButton = document.getElementById('new-chat');
const status = document.getElementById('status');
const messageLog = document.getElementById('messages');
let messages = [];
let conversationId;
let ready = false;

function setBusy(busy) {
  modelSelect.disabled = busy || modelSelect.options.length === 0;
  loadButton.disabled = modelSelect.disabled;
  prompt.disabled = busy || !ready;
  sendButton.disabled = busy || !ready;
  newChatButton.disabled = busy || !ready;
}

function resetConversation() {
  messages = [];
  conversationId = undefined;
  messageLog.replaceChildren();
}

function appendMessage(role, content) {
  document.getElementById('empty')?.remove();
  const entry = document.createElement('p');
  entry.className = 'message';
  const label = document.createElement('strong');
  label.textContent = role === 'user' ? 'You' : 'Assistant';
  entry.append(label, document.createTextNode(content));
  messageLog.append(entry);
  entry.scrollIntoView({ block: 'nearest' });
}

document.getElementById('model-form').addEventListener('submit', async event => {
  event.preventDefault();
  setBusy(true);
  status.textContent = 'Downloading and loading the model. This may take several minutes...';
  try {
    const result = await window.foundryChat.loadModel(modelSelect.value);
    if (!result.success) throw new Error(result.error);
    ready = true;
    resetConversation();
    status.textContent = `Ready: ${result.model.id}`;
  } catch (error) {
    status.textContent = `Could not load model: ${error.message}`;
  } finally {
    setBusy(false);
  }
});

document.getElementById('chat-form').addEventListener('submit', async event => {
  event.preventDefault();
  const content = prompt.value.trim();
  if (!content) {
    status.textContent = 'Enter a message before sending.';
    return;
  }
  setBusy(true);
  status.textContent = 'Generating a reply...';
  const requestMessages = [...messages, { role: 'user', content }];
  try {
    const result = await window.foundryChat.sendMessage({
      messages: requestMessages,
      options: { stream: false, conversationId }
    });
    if (!result.success) throw new Error(result.error);
    conversationId = result.conversationId;
    messages = [...requestMessages, { role: 'assistant', content: result.response }];
    appendMessage('user', content);
    appendMessage('assistant', result.response);
    prompt.value = '';
    status.textContent = 'Reply complete. You can send another message.';
  } catch (error) {
    status.textContent = `Could not send message: ${error.message}`;
  } finally {
    setBusy(false);
    prompt.focus();
  }
});

newChatButton.addEventListener('click', () => {
  resetConversation();
  status.textContent = 'New conversation started.';
  prompt.focus();
});

async function initialize() {
  try {
    const info = await window.foundryChat.getAppInfo();
    ready = Boolean(info.currentModel);
    const result = await window.foundryChat.listModels();
    if (!result.success) throw new Error(result.error);
    for (const model of result.models) {
      modelSelect.add(new Option(model.name, model.alias));
    }
    if (info.currentModel) modelSelect.value = info.currentModel.alias;
    status.textContent = ready
      ? `Ready: ${info.currentModel.id}`
      : 'Select a model and choose Load model.';
    if (!result.models.length) throw new Error('No models are available in the catalog.');
  } catch (error) {
    status.textContent = `Could not initialize chat: ${error.message}`;
  } finally {
    setBusy(false);
  }
}

initialize();
