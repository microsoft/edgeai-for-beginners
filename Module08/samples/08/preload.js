const { contextBridge, ipcRenderer } = require('electron');

contextBridge.exposeInMainWorld('foundryChat', {
  getAppInfo: () => ipcRenderer.invoke('get-app-info'),
  listModels: () => ipcRenderer.invoke('list-available-models'),
  loadModel: alias => ipcRenderer.invoke('load-model', alias),
  sendMessage: data => ipcRenderer.invoke('send-message', data)
});
