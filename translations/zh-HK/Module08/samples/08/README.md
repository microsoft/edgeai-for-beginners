# Windows 11 聊天範例 - Foundry Local

這個 Electron 範例提供簡潔的桌面聊天介面，供在你的電腦上執行的模型使用。
Electron 將網頁介面與桌面應用程式結合。
由此開始探索模型載入、聊天要求，以及介面與主應用程式程序之間受限制的橋接
功能。

此範例使用 Foundry Local JavaScript SDK **2.5.0**. 它會啟動 SDK 的選用
本機 HTTP 服務，並使用 OpenAI 相容要求 **已解析的模型
ID**, 而非目錄別名。它不會使用雲端模型，也不需要雲端金鑰。

## 先決條件

在 x64 或 ARM64 硬件上使用 Windows 11，並至少配備 8 GB RAM 和 10 GB 可用
儲存空間。較大型的模型需要更多記憶體。安裝相依項目和下載模型需要互聯網連線；回覆會在本機生成。
回覆會在本機生成。

安裝 [Node.js 26 LTS](https://nodejs.org/en/download) 及 npm **11.21.3 或更新版本**,
和 Git。以下檢查使用 Node.js 26.15.0 和 npm 11.21.3。套件
支援 Node.js 22.12 或更新版本，但請使用受支援的 LTS 版本，而非已
終止支援的版本。Electron 是專案相依項目，因此無需全域安裝
Electron。

如要選擇性地檢查命令列目錄，請安裝 Foundry Local **2.5.0**
並按照 [Foundry Local](https://foundrylocal.ai).
的指示操作。應用程式使用自己的 SDK 管理器；啟動獨立的 CLI 伺服器
不會設定應用程式的端點。

## 設定及執行

在已複製的存放庫中開啟 PowerShell，然後切換至範例目錄。
之後的命令請留在此目錄中執行，以便使用範例的資訊清單。

```powershell
cd Module08\samples\08
npm ci
npm start
```

`npm ci` 會安裝 `package-lock.json`中指定的確切相依項目版本。
資訊清單亦會記錄近期 npm 版本所需、經審核的 Foundry Local 原生安裝指令碼核准設定。
此範例會建置 NSIS 安裝程式和可攜式可執行檔，因此不需要 electron-builder 的 Squirrel 安裝程式套件。
此範例的
設定了 `.npmrc` ，以防止 npm 自動安裝 `legacy-peer-deps=true`這些未使用的 peer 套件。請在此目錄中執行 npm 命令
，確保 npm 使用該設定。
請在此目錄中執行 npm 命令，以確保 npm 使用該設定。

首次啟動時會下載並載入 `qwen3-0.6b` ，然後才會開啟視窗。
這可能需要幾分鐘。目錄中的可用項目視乎你的硬件而定，
亦可能有所變動；列出的本機模型並不代表任何雲端生命週期
或棄用政策的保證。

選取 <strong>本機模型</strong> 及 <strong>載入模型</strong> 即可切換模型。輸入問題，然後
選擇 <strong>傳送訊息</strong>. 生成完成後便會顯示回覆 (此介面
不會串流顯示 tokens). <strong>新對話</strong> 會清除目前的聊天內容。
切換模型亦會開始新對話。

### 相依項目版本

鎖定檔記錄了以下經測試的版本 (於 2026 年 12 月 13 日檢查).
Electron 和 OpenAI 在資訊清單中使用 caret 範圍，讓你在刻意更新鎖定檔時，
可在同一個 major 版本內更新。 `npm ci`
會繼續使用經測試的版本。

| 套件 | 經測試版本 | 已檢查的最新 GA 版本 |
| --- | --- | --- |
| [Electron](https://github.com/electron/electron/releases) | 45.6.1 | 45.7.0 |
| [OpenAI JavaScript SDK](https://github.com/openai/openai-node/releases) | 7.71.0 | 7.74.0 |
| [Foundry Local SDK](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0) | 2.5.0 | 2.5.0 |
| [electron-store](https://www.npmjs.com/package/electron-store) | 12.0.0 | 12.0.0 |
| [electron-window-state](https://www.npmjs.com/package/electron-window-state) | 5.0.3 | 5.0.3 |
| [electron-builder](https://github.com/electron-userland/electron-builder/releases) | 26.18.1 | 26.18.1 |

最新 GA 版本 Electron 45.7.0 和 OpenAI 7.74.0 尚未經此範例
驗證。無需使用預覽套件。應用程式使用
Node.js 內置的 `crypto.randomUUID()` ，而非額外的 UUID 相依項目。

## 範例的組成方式

renderer 是 Electron 內顯示的網頁。它無法直接存取 Node.js 或
模型。preload 指令碼會公開一小組程序間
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

SDK 會解析目錄別名、下載並載入所選模型，然後啟動內置的網頁服務。主程序會將
傳遞至 OpenAI `model.id` 用戶端。模型控制代碼會留在主程序中；只有可序列化的模型
資訊會經 IPC 橋接傳遞。
資訊會經 IPC 橋接傳遞。

OpenAI SDK 仍支援 `chat.completions.create()`，與 Foundry
Local 的 `/v1/chat/completions` 端點相符。更新用戶端並不需要
將此範例改用雲端 API。 `electron-store` 現在會公開 ES module
預設匯出，並在 CommonJS 主程序中以 `.default` 存取。

## 開發及封裝

使用開發模式開啟 Electron 開發人員工具。單元測試使用 Node.js 內置的
測試執行器，無需額外的測試框架。

```powershell
npm run dev
npm test
npm run test:smoke
```

smoke test 會使用臨時設定檔開啟實際應用程式，
載入原生 SDK、檢查目錄和 preload 橋接，然後結束。它
不會下載模型或生成回覆，也不會更改已儲存的聊天內容。單元測試亦會向本機測試
伺服器傳送實際的 OpenAI SDK 要求；這項檢查並非模型推論測試。此專案沒有設定
JavaScript lint 命令。
此專案沒有設定 JavaScript lint 命令。

請在 Windows 上為 Windows 目標進行建置，並使用與
安裝相依項目的電腦相同的架構 (x64 電腦使用 x64，ARM64 電腦使用 ARM64)。SDK 的
安裝步驟會為該電腦準備原生程式庫；請勿將其目錄用於其他架構。預設會使用 Electron 圖示；
`node_modules` 無需自訂圖示或安裝程式素材。此範例會停用 Electron 的應用程式封存檔
ASAR
(，讓 SDK 的原生程式庫路徑指向) 磁碟上的實際檔案。
磁碟上的實際檔案。

```powershell
# Create an unpacked application in dist/
npm run pack

# Create Windows installers and a portable executable in dist/
npm run dist
```

安裝程式輸出未經簽署，而此教學範例沒有更新發佈服務
或自動更新器相依項目。這並非
可供正式環境使用的應用程式。

在 Windows 11 x64 上，乾淨安裝、全部 10 項單元/API 測試、Electron smoke
測試、原生 HTTP `/v1/models` 端點、未封裝建置，以及 NSIS
和可攜式封裝均已通過。完成下文所述的建置工具相依項目更新後，乾淨安裝、單元
API 測試、smoke test、未封裝/建置，以及 NSIS 和可攜式封裝均再次通過。未封裝建置
所包含的檔案與更新前相同。模型下載和聊天
推論、安裝生成的可執行檔，以及 ARM64 操作尚未
經過驗證。
尚未經過驗證。

### 建置工具相依項目覆寫

electron-builder 26.18.1（最新穩定版本）相依於若干已知存在安全公告的
`tar`, `glob` 及 `minimatch` 版本。這些套件只會由建置工具
使用，不會由正在執行的應用程式使用。 `overrides` 欄位
中的 `package.json` 會將 builder 更新至 electron-builder
下一個 major 版本已使用的較新版本：

| 覆寫項目 | 效果 |
| --- | --- |
| `@electron/asar` `^4.3.4` | 以 `glob` 7 取代 `glob` 14.0.6 或更新版本 |
| `@electron/universal` `^3.0.6` | 使用 ASAR 4；只適用於 macOS universal 建置 |
| `minimatch` `^11.0.8` 的 `app-builder-lib` | 取代 builder 的 `minimatch` 10 |
| `tar` `^8.0.2` 版本 `app-builder-lib` | builder 會使用以下工具解壓縮下載的建置工具： `tar` |

此 `node-gyp` 項目會將 `node-gyp` 保留在 `tar` 7。node-gyp 12.4.0（
`@electron/rebuild` 4.2.1 所用）無法下載 Node.js 標頭檔，而 `tar` 8.
node-gyp 13.2.0 加入了 `tar` 8 支援。該版本推出後，請加入
`node-gyp` `^13.2.0` 覆寫、移除 `tar` 7 項目，並提高
`engines.node` 範圍以配合 node-gyp 13 (`^22.22.2 || ^24.15.0 || >=26.0.0`).
此範例使用預先建置的原生程式庫，因此封裝時不會執行 node-gyp。

執行 `npm audit` 以檢查相依項目的安全公告。於 2026 年 12 月 13 日，完整
audit 報告顯示有 **1 項高風險** 發現： `tar` 7.5.24，只由 `node-gyp`
透過 `@electron/rebuild`. `npm audit --omit=dev` 報告顯示 <strong>零項</strong>. 請勿
盲目執行 `npm audit fix --force` ：它可能會更改經測試的工具鏈。

## 疑難排解及資料儲存

如果啟動失敗，應用程式會顯示錯誤對話方塊。請檢查錯誤訊息、
可用磁碟空間、首次下載所需的網絡連線，以及模型目錄。你可以使用
檢視可用的別名 `foundry model list` （如果已安裝選用的
CLI）。如果預設別名無法使用，請在首次啟動前更新
`model` 中的預設值 `electron.js` 。

設定和對話記錄由 `electron-store` 儲存在 Electron 的
每位使用者應用程式資料目錄中。這些資料 <strong>並未加密</strong>. 。關閉
應用程式時，會卸載目前的模型並清理其 SDK 管理器。
請勿在此教學範例中輸入敏感資料。

如果你已啟動較舊版本，更改來源中的預設值不會取代
已儲存的模型選擇。請先關閉應用程式，備份並移除其
資料 `config.json` ，位置在 `Foundry Local Chat` 或
`foundry-local-chat-windows11` 下的資料夾中 `%APPDATA%` ，即可重設設定
和對話記錄。確切的資料夾名稱視乎 Electron 的啟動方式而定。

此範例未實作或設定雲端切換、對話匯出、Mica 效果、自動更新，以及
端對端測試。其
Content Security Policy 會封鎖 renderer 的網絡連線；模型要求
只會由主程序發出。

## 繼續學習

探索 [範例 09](../09/README.md) 以了解多代理協調，或
[範例 10](../10/README.md) 以了解工具整合。如需 SDK API 資訊，請參閱
[Foundry Local JavaScript SDK v2 文件](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->