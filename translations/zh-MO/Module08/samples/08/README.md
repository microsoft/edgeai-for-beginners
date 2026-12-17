# Windows 11 聊天範例 - Foundry Local

此 Electron 範例提供簡潔的桌面聊天介面，供在您的電腦上執行的模型使用。
Electron 將網頁介面與桌面應用程式結合。
由此開始探索模型載入、聊天請求，以及介面與主應用程式程序之間
受限制的橋接機制。

此範例使用 Foundry Local JavaScript SDK **2.5.0**. 它會啟動 SDK 的可選
本機 HTTP 服務，並使用 OpenAI 相容的請求傳送 **已解析的模型
ID**, 而不是目錄別名。此範例不會使用雲端模型，也不需要雲端金鑰。

## 先決條件

使用 x64 或 ARM64 硬件的 Windows 11，並至少配備 8 GB RAM 和 10 GB 可用
儲存空間。較大的模型需要更多記憶體。安裝依賴項及下載模型需要
互聯網連線；回覆會在本機生成。

安裝 [Node.js 26 LTS](https://nodejs.org/en/download) 及 npm **11.21.3 或更新版本**,
和 Git。以下檢查使用 Node.js 26.15.0 和 npm 11.21.3。此套件
支援 Node.js 22.12 或更新版本，但請使用受支援的 LTS 版本，而非已
停止支援的版本。Electron 是此專案的依賴項，因此您無須全域安裝
Electron。

如要選用命令列目錄檢查，請按照 **2.5.0**
中的指示安裝 Foundry Local [Foundry Local](https://foundrylocal.ai).
此應用程式使用自己的 SDK 管理器；啟動獨立的 CLI 伺服器
不會設定應用程式的端點。

## 設定及執行

在複製的儲存庫中開啟 PowerShell，然後切換至範例目錄。
請在此目錄中執行其後的命令，以便使用範例的 manifest。

```powershell
cd Module08\samples\08
npm ci
npm start
```

`npm ci` 會安裝 `package-lock.json`中的確切依賴項版本。
manifest 亦記錄了此範例已審核的 Foundry Local 原生安裝指令碼核准資訊，適用於近期的 npm 版本。
此範例會建置 NSIS 安裝程式及可攜式
可執行檔，因此無須使用 electron-builder 的 Squirrel 安裝程式套件。
此範例的 `.npmrc` 會設定 `legacy-peer-deps=true`，以阻止 npm 自動安裝
這些未使用的同儕套件。請在此目錄中執行 npm 命令，
以便 npm 使用該設定。

首次啟動時會下載並載入 `qwen3-0.6b` ，然後才會開啟視窗。
這可能需要數分鐘。目錄中的可用項目取決於您的硬件，
亦可能有所變動；列出本機模型並不代表其雲端生命週期
或棄用政策有所保證。

選擇 <strong>本機模型</strong> 及 <strong>載入模型</strong> 以切換模型。輸入問題，然後
選擇 <strong>傳送訊息</strong>. 生成完成後便會顯示回覆 (此介面
不會逐個串流輸出 token). <strong>新對話</strong> 會清除目前的聊天內容。
切換模型亦會開始新的對話。

### 依賴項版本

鎖定檔案記錄了以下已測試的版本 (於 2026 年 12 月 13 日檢查).
manifest 中的 Electron 和 OpenAI 使用 caret 版本範圍，因此在您刻意更新鎖定檔案時，
可在相同的主版本內更新。 `npm ci`
會繼續使用已測試的版本。

| 套件 | 已測試版本 | 已檢查的最新 GA 版本 |
| --- | --- | --- |
| [Electron](https://github.com/electron/electron/releases) | 45.6.1 | 45.7.0 |
| [OpenAI JavaScript SDK](https://github.com/openai/openai-node/releases) | 7.71.0 | 7.74.0 |
| [Foundry Local SDK](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0) | 2.5.0 | 2.5.0 |
| [electron-store](https://www.npmjs.com/package/electron-store) | 12.0.0 | 12.0.0 |
| [electron-window-state](https://www.npmjs.com/package/electron-window-state) | 5.0.3 | 5.0.3 |
| [electron-builder](https://github.com/electron-userland/electron-builder/releases) | 26.18.1 | 26.18.1 |

最新的 GA 版本 Electron 45.7.0 和 OpenAI 7.74.0 尚未在此範例中
驗證。此範例不需要預覽套件。應用程式使用
Node.js 內置的 `crypto.randomUUID()` ，而非獨立的 UUID 依賴項。

## 範例的組成方式

renderer 是 Electron 內顯示的網頁。它無法直接存取 Node.js 或
模型。preload 指令碼會提供一小組程序間
通訊 (IPC) 方法，讓網頁可以要求載入模型及進行聊天。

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
啟動其內置網頁服務。主程序會將 `model.id` 傳遞給 OpenAI
用戶端。模型控制代碼會保留在主程序中；只有可序列化的模型
資訊會經由 IPC 橋接機制傳遞。

OpenAI SDK 仍支援 `chat.completions.create()`，這與 Foundry
Local 的 `/v1/chat/completions` 端點相符。更新用戶端並不需要
將此範例改為使用雲端 API。 `electron-store` 現在會提供 ES 模組
預設匯出，並在 CommonJS 主程序中以 `.default` 存取。

## 開發及封裝

使用開發模式開啟 Electron 的開發人員工具。單元測試使用 Node.js
內置的測試執行器，無須另外安裝測試框架。

```powershell
npm run dev
npm test
npm run test:smoke
```

冒煙測試會以暫存設定檔開啟實際應用程式，
載入原生 SDK、檢查目錄及 preload 橋接機制，然後結束。它
不會下載模型或生成回覆，亦不會更改您已儲存的聊天內容。單元測試亦會向本機測試
伺服器傳送實際的 OpenAI SDK 請求；該檢查並非模型推論測試。此專案沒有設定
JavaScript lint 命令。
在 Windows 上為 Windows 目標建置，並使用與

安裝依賴項的電腦相同的架構
（x64 電腦用 x64，ARM64 電腦用 ARM64） (。SDK 的)安裝步驟會為該電腦準備原生程式庫；請勿將其
目錄用於其他架構。此範例使用 Electron 預設圖示；
`node_modules` 無須自訂圖示或安裝程式素材。此範例停用了 Electron 的應用程式封存檔
ASAR
(，因此 SDK 的原生程式庫路徑會指向) 磁碟上的實際檔案。
安裝程式輸出未經簽署，而此教學範例沒有更新發布服務或自動更新程式依賴項。

```powershell
# Create an unpacked application in dist/
npm run pack

# Create Windows installers and a portable executable in dist/
npm run dist
```

這並非可供正式環境使用的
應用程式。
在 Windows 11 x64 上，已通過全新安裝、全部 10 項單元

API 測試、Electron 冒煙/測試、原生 HTTP
端點、未封裝建置，以及 NSIS `/v1/models` 和可攜式封裝測試。完成下方所述的建置工具依賴項更新後，已再次通過全新安裝、單元
API 測試、冒煙測試、未封裝
建置，以及 NSIS 和可攜式封裝測試。未封裝建置/所包含的檔案與更新前相同。尚未驗證模型下載及聊天
推論、安裝生成的可執行檔，以及 ARM64 運作。
建置工具依賴項覆寫
最新穩定版本 electron-builder 26.18.1，依賴的部分版本
存在已知安全公告。這些套件只會

### 供建置工具使用，不會用於執行中的應用程式。

欄位
`tar`, `glob` 中的 `minimatch` 會將 builder 更新至 electron-builder 下一個主版本已使用的較新版本：
覆寫 `overrides` 效果
取代 `package.json` 7，改用
14.0.6 或更新版本

| 使用 ASAR 4；只供 macOS 通用建置使用 | 以 |
| --- | --- |
| `@electron/asar` `^4.3.4` | 取代 builder 的 `glob` 以 `glob` 取代 builder 透過 |
| `@electron/universal` `^3.0.6` | 解壓縮下載的建置工具 |
| `minimatch` `^11.0.8` 項目會讓 `app-builder-lib` | 維持在 `minimatch` 10 |
| `tar` `^8.0.2` 7。node-gyp 12.4.0（ `app-builder-lib` | 4.2.1 所使用的版本）無法下載 Node.js 標頭檔； `tar` |

node-gyp 13.2.0 加入了 `node-gyp` 8 支援。此版本推出後，請加入一項 `node-gyp` 覆寫、移除 `tar` 7 項目，並將
`@electron/rebuild` 範圍提升至符合 node-gyp 13 的版本 `tar` 8.
此範例使用預先建置的原生程式庫，因此封裝時不會執行 node-gyp。 `tar` 執行
`node-gyp` `^13.2.0` 以檢查依賴項安全公告。於 2026 年 12 月 13 日，完整 `tar` audit 回報
`engines.node` 1 項高危 (`^22.22.2 || ^24.15.0 || >=26.0.0`).
弱點：

7.5.24，只由 `npm audit` 透過
使用 <strong>零</strong> 項。請勿 `tar` 盲目執行 `node-gyp`
：這可能會改變已測試的工具鏈。 `@electron/rebuild`. `npm audit --omit=dev` 疑難排解及資料儲存 **如果啟動失敗，應用程式會顯示錯誤對話方塊。請檢查訊息、**. 可用磁碟空間、首次下載所需的網絡連線，以及模型
目錄。如果已安裝 `npm audit fix --force` 選用的 CLI，可使用

## 檢查可用的別名。如果預設別名無法使用，請在

首次啟動前更新
中的預設值。
設定及對話記錄由 `foundry model list` 儲存在 Electron 的
每位使用者應用程式資料目錄中。此儲存內容
`model` 未經加密 `electron.js` 。關閉

應用程式會卸載目前模型，並處置其 SDK 管理器。 `electron-store` 請勿在此教學範例中輸入敏感資料。
如果您已啟動較舊版本，變更來源中的預設值並不會取代已儲存的模型選擇。請在關閉應用程式後，備份並移除其 **設定檔，位置在**. 或
底下的資料夾中，以重設設定
及對話記錄。確切的資料夾名稱取決於 Electron 的啟動方式。

此範例未實作或設定雲端切換、對話匯出、Mica 效果、自動更新，以及
端對端測試。此範例的
內容安全政策會封鎖 renderer 的網絡連線；模型請求 `config.json` 只會由主程序傳送。 `Foundry Local Chat` 繼續探索
`foundry-local-chat-windows11` 瀏覽 `%APPDATA%` 範例 09
以了解多代理協調，或瀏覽

範例 10
以了解工具整合。如需 SDK API 資訊，請參閱
Foundry Local JavaScript SDK v2 文件。
瀏覽更多範例

## 探索

範例 09 [以了解多代理協調，或瀏覽](../09/README.md) 範例 10
[以了解工具整合。如需 SDK API 資訊，請參閱](../10/README.md) Foundry Local JavaScript SDK v2 文件
[Foundry Local JavaScript SDK v2 文件](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->