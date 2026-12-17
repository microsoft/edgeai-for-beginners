# Windows 11 聊天範例 - Foundry Local

此 Electron 範例提供簡易的桌面聊天介面，供在
您電腦上執行的模型使用。Electron 將網頁介面與桌面應用程式結合。
從這裡開始探索模型載入、聊天要求，以及介面與主應用程式程序之間
受限的橋接機制。

此範例使用 Foundry Local JavaScript SDK **2.5.0**. 它會啟動 SDK 選用的
本機 HTTP 服務，並使用與 OpenAI 相容的要求，搭配 **解析後的模型
ID**, 而非目錄別名。它不會使用雲端模型，也不需要雲端金鑰。

## 必要條件

使用 x64 或 ARM64 硬體的 Windows 11，至少具備 8 GB RAM 和 10 GB 可用
儲存空間。較大型的模型需要更多記憶體。安裝相依項目和下載模型需要
網際網路連線；回覆則在本機產生。

安裝 [Node.js 26 LTS](https://nodejs.org/en/download) 與 npm **11.21.3 或更新版本**,
以及 Git。以下檢查使用 Node.js 26.15.0 和 npm 11.21.3。此套件
支援 Node.js 22.12 或更新版本，但請使用受支援的 LTS 版本，而非
已終止生命週期的版本。Electron 是專案相依項目，因此您不需要全域安裝
Electron。

若要選擇性地檢查命令列目錄，請安裝 Foundry Local **2.5.0**
並依照以下 [Foundry Local](https://foundrylocal.ai).
中的指示操作。應用程式使用自己的 SDK 管理器；啟動另一個 CLI 伺服器
並不會設定應用程式的端點。

## 設定與執行

在複製的存放庫中開啟 PowerShell，然後切換至範例目錄。
後續指令請留在此目錄中執行，讓它們使用範例的資訊清單。

```powershell
cd Module08\samples\08
npm ci
npm start
```

`npm ci` 會安裝 `package-lock.json`中的確切相依項目版本。
資訊清單也記錄了 Foundry Local 原生安裝指令碼的核准狀態，此核准適用於近期的 npm 版本。
此範例會建置 NSIS 安裝程式和可攜式
可執行檔，因此不需要 electron-builder 的 Squirrel 安裝程式套件。
此範例的 `.npmrc` 設定 `legacy-peer-deps=true`，以避免 npm 自動安裝
這些未使用的同儕套件。請在此目錄中執行 npm 指令，
讓 npm 使用該設定。

第一次啟動時會下載並載入 `qwen3-0.6b` ，然後才會開啟視窗。
這可能需要幾分鐘。目錄中是否提供模型取決於您的硬體，
而且可能有所變動；列出的本機模型不代表任何雲端生命週期
或淘汰政策的保證。

選取 <strong>本機模型</strong> 和 <strong>載入模型</strong> 即可變更模型。輸入問題並
選擇 <strong>傳送訊息</strong>. 生成完成後便會顯示回覆 (此介面
不會串流傳送 token). <strong>新增對話</strong> 會清除目前的聊天脈絡。
變更模型也會開始新的對話。

### 相依項目版本

鎖定檔記錄了以下經測試的版本 (並於 2026 年 12 月 13 日檢查).
Electron 和 OpenAI 在資訊清單中使用插入符號範圍，允許在
您有意更新鎖定檔時，於相同主版本內更新。 `npm ci`
仍會使用經測試的版本。

| 套件 | 測試版本 | 檢查時的最新 GA 版本 |
| --- | --- | --- |
| [Electron](https://github.com/electron/electron/releases) | 45.6.1 | 45.7.0 |
| [OpenAI JavaScript SDK](https://github.com/openai/openai-node/releases) | 7.71.0 | 7.74.0 |
| [Foundry Local SDK](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0) | 2.5.0 | 2.5.0 |
| [electron-store](https://www.npmjs.com/package/electron-store) | 12.0.0 | 12.0.0 |
| [electron-window-state](https://www.npmjs.com/package/electron-window-state) | 5.0.3 | 5.0.3 |
| [electron-builder](https://github.com/electron-userland/electron-builder/releases) | 26.18.1 | 26.18.1 |

最新的 GA 版本 Electron 45.7.0 和 OpenAI 7.74.0 尚未在此範例中
驗證。不需要任何預覽套件。應用程式使用
Node.js 內建的 `crypto.randomUUID()` ，而非另外安裝 UUID 相依項目。

## 範例的運作方式

renderer 是 Electron 中顯示的網頁。它無法直接存取 Node.js 或
模型。preload 指令碼會公開一小組程序間
通訊 (IPC) 方法，讓網頁可以要求載入模型和聊天。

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

SDK 會解析目錄別名、下載並載入所選模型，然後
啟動其內嵌的 Web 服務。主程序會將 `model.id` 傳遞給 OpenAI
用戶端。模型控制代碼留在主程序中；只有可序列化的模型
資訊會通過 IPC 橋接。

OpenAI SDK 仍支援 `chat.completions.create()`，這與 Foundry
Local 的 `/v1/chat/completions` 端點相符。更新用戶端並不需要
將此範例改用雲端 API。 `electron-store` 現在公開 ES 模組
預設匯出，在 CommonJS 主程序中以 `.default` 存取。

## 開發與封裝

使用開發模式以開啟 Electron 的開發人員工具。單元測試使用 Node.js
內建的測試執行器，不需要另外安裝測試框架。

```powershell
npm run dev
npm test
npm run test:smoke
```

冒煙測試會使用暫存設定檔開啟實際應用程式，
載入原生 SDK、檢查目錄和 preload 橋接，然後結束。它
不會下載模型或生成回覆，也不會變更您儲存的聊天內容。單元測試也會將實際的 OpenAI SDK 要求傳送至本機測試
伺服器；這項檢查不是模型推論測試。沒有設定
JavaScript 程式碼檢查指令。
在 Windows 上為 Windows 目標建置，並使用與

安裝相依項目的機器相同的架構
x64 機器用 x64，ARM64 機器用 ARM64 (。SDK 的)安裝步驟會為該機器準備原生程式庫；請勿將其
目錄用於不同架構。會使用 Electron 預設圖示；
`node_modules` 不需要自訂圖示或安裝程式素材。此範例停用 Electron 的應用程式封存檔
ASAR
(，讓 SDK 的原生程式庫路徑指向) 磁碟上的實際檔案。
安裝程式輸出未經簽署，此教學範例沒有更新發布服務

```powershell
# Create an unpacked application in dist/
npm run pack

# Create Windows installers and a portable executable in dist/
npm run dist
```

或自動更新程式相依項目。這並不是
可供正式環境使用的應用程式。
在 Windows 11 x64 上，乾淨安裝、全部 10 個單元

API 測試、Electron 冒煙/測試、原生 HTTP
端點、未封裝建置，以及 NSIS `/v1/models` 和可攜式封裝皆通過。完成下方說明的建置工具相依項目更新後，
乾淨安裝、單元
API 測試、冒煙測試、未封裝/建置，以及 NSIS 和可攜式封裝皆再次通過。未封裝建置
包含與更新前相同的檔案。模型下載與聊天
推論、安裝產生的可執行檔，以及 ARM64 運作情形尚未
經過驗證。
建置工具相依項目覆寫

### electron-builder 26.18.1 是最新穩定版本，它相依於

和
`tar`, `glob` 這些已知有安全公告的版本。這些套件僅供 `minimatch` 建置工具使用，不會由執行中的應用程式使用。
欄位 `overrides` 中的
設定 `package.json` 會將 builder 更新至 electron-builder
下一個主要版本已使用的較新版：

| 覆寫項目 | 效果 |
| --- | --- |
| `@electron/asar` `^4.3.4` | 將 `glob` 7 替換為 `glob` 14.0.6 或更新版本 |
| `@electron/universal` `^3.0.6` | 使用 ASAR 4；僅 macOS 通用建置需要 |
| `minimatch` `^11.0.8` 將 `app-builder-lib` | builder 的 `minimatch` 10 |
| `tar` `^8.0.2` 替換為 `app-builder-lib` | builder 使用 `tar` |

解壓縮下載的建置工具 `node-gyp` 項目可讓 `node-gyp` 維持在 `tar` 7。node-gyp 12.4.0（採用此版本的
`@electron/rebuild` 4.2.1）無法下載 Node.js 標頭檔，若使用 `tar` 8.
node-gyp 13.2.0，便新增 `tar` 8 支援。該版本可用後，新增
`node-gyp` `^13.2.0` 覆寫項目、移除 `tar` 7 項目，並提高
`engines.node` 範圍以符合 node-gyp 13 (`^22.22.2 || ^24.15.0 || >=26.0.0`).
此範例使用預先建置的原生程式庫，因此封裝時不會執行 node-gyp。

執行 `npm audit` 以檢查相依項目的安全公告。2026 年 12 月 13 日的完整
稽核回報 **1 個高風險** 問題： `tar` 7.5.24，僅由 `node-gyp`
透過 `@electron/rebuild`. `npm audit --omit=dev` 回報 <strong>零個問題</strong>. 請勿
盲目執行 `npm audit fix --force` ：這可能會變更經測試的工具鏈。

## 疑難排解與資料儲存

如果啟動失敗，應用程式會顯示錯誤對話方塊。請檢查訊息、
可用磁碟空間、首次下載所需的網路連線，以及模型
目錄。您可以使用 `foundry model list` 查看可用的別名，前提是已安裝
選用的 CLI。如果預設別名無法使用，請在首次啟動前
`model` 修改 `electron.js` 中的預設值。

設定和對話記錄由 `electron-store` 儲存在 Electron 的
每位使用者的應用程式資料目錄中。此儲存內容 <strong>未經加密</strong>. 關閉
應用程式會卸載目前模型並處置其 SDK 管理器。
請勿在此教學範例中輸入敏感資訊。

如果您已啟動較舊版本，變更原始碼中的預設值並不會
取代已儲存的模型選擇。請在關閉應用程式後，先備份再移除其
，位置在 `config.json` 或 `Foundry Local Chat` 資料夾中，該資料夾位於
`foundry-local-chat-windows11` 底下，即可重設設定 `%APPDATA%` 和歷史記錄。確切的資料夾名稱取決於 Electron 的啟動方式。
雲端切換、對話匯出、Mica 效果、自動更新和

端對端測試皆未由此範例實作或設定。其
內容安全性政策會封鎖 renderer 的網路連線；模型要求
僅由主程序傳送。
繼續學習

## 探索

範例 09 [以了解多代理程式協調，或](../09/README.md) 範例 10
[以了解工具整合。如需 SDK API，請參閱](../10/README.md) Foundry Local JavaScript SDK v2 文件
[。](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->