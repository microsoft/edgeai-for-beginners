# Windows 11 聊天示例 - Foundry Local

此 Electron 示例提供了一个小型桌面聊天界面，用于与运行在
你电脑上的模型交互。Electron 将 Web 界面与桌面应用程序结合起来。
从这里开始，探索模型加载、聊天请求，以及界面与主应用进程之间
受限的桥接。

此示例使用 Foundry Local JavaScript SDK **2.5.0**. 它会启动 SDK 可选的
本地 HTTP 服务，并使用与 OpenAI 兼容的请求，调用 **已解析的模型
ID**, 而不是目录别名。它不使用云模型，也不需要云密钥。

## 先决条件

使用搭载 x64 或 ARM64 硬件的 Windows 11，至少配备 8 GB RAM，并有 10 GB 可用
存储空间。较大的模型需要更多内存。安装
依赖项和下载模型需要互联网连接；回复在本地生成。

安装 [Node.js 26 LTS](https://nodejs.org/en/download) 和 npm **11.21.3 或更高版本**,
以及 Git。以下检查使用的是 Node.js 26.15.0 和 npm 11.21.3。该软件包
支持 Node.js 22.12 或更高版本，但请使用受支持的 LTS 版本，而不要使用
已停止维护的版本。Electron 是项目依赖项，因此无需全局安装
Electron。

如需可选的命令行目录检查，请按照说明安装 Foundry Local **2.5.0**
，说明请参阅 [Foundry Local](https://foundrylocal.ai).
应用程序使用自己的 SDK 管理器；启动单独的 CLI 服务器
不会配置应用程序的端点。

## 设置并运行

在克隆的仓库中打开 PowerShell，然后切换到示例目录。
后续命令请都在此目录中运行，以便使用示例的清单文件。

```powershell
cd Module08\samples\08
npm ci
npm start
```

`npm ci` 会安装 `package-lock.json`中指定的确切依赖版本。该
清单还记录了近期 npm 版本所需的 Foundry Local 原生安装脚本审批信息。
此示例会构建 NSIS 安装程序和便携式
可执行文件，因此不需要 electron-builder 的 Squirrel 安装程序包。
此示例的 `.npmrc` 设置为 `legacy-peer-deps=true`，以阻止 npm 自动安装
这些未使用的对等依赖项。请在此目录中运行 npm 命令，
以便 npm 使用该设置。

首次启动时会下载并加载 `qwen3-0.6b` 然后打开窗口。
此过程可能需要几分钟。目录中的可用性取决于你的硬件，
并且可能会变化；列出的本地模型并不代表其云端生命周期
或弃用政策有任何保证。

选择 <strong>本地模型</strong> 和 <strong>加载模型</strong> 以更换模型。输入问题，然后
选择 <strong>发送消息</strong>. 生成完成后会显示回复 (此界面
不会逐个流式显示令牌). <strong>新建对话</strong> 会清除当前聊天上下文。
更换模型也会开始一个新对话。

### 依赖项版本

锁文件中记录了以下经过测试的版本 (于 2026 年 12 月 13 日检查).
Electron 和 OpenAI 在清单中使用插入符号范围，因此在你主动更新锁文件时，
允许在同一主版本内更新。 `npm ci`
仍会使用经过测试的版本。

| 软件包 | 经过测试的版本 | 检查过的最新 GA 版本 |
| --- | --- | --- |
| [Electron](https://github.com/electron/electron/releases) | 45.6.1 | 45.7.0 |
| [OpenAI JavaScript SDK](https://github.com/openai/openai-node/releases) | 7.71.0 | 7.74.0 |
| [Foundry Local SDK](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0) | 2.5.0 | 2.5.0 |
| [electron-store](https://www.npmjs.com/package/electron-store) | 12.0.0 | 12.0.0 |
| [electron-window-state](https://www.npmjs.com/package/electron-window-state) | 5.0.3 | 5.0.3 |
| [electron-builder](https://github.com/electron-userland/electron-builder/releases) | 26.18.1 | 26.18.1 |

最新 GA 版本 Electron 45.7.0 和 OpenAI 7.74.0 尚未
通过此示例验证。不需要任何预览版软件包。应用使用
Node.js 内置的 `crypto.randomUUID()` 而不是单独的 UUID 依赖项。

## 示例的组成方式

渲染进程是 Electron 中显示的网页。它无法直接访问 Node.js 或
模型。预加载脚本会公开一小组进程间
通信 (IPC) 方法，以便网页请求加载模型和进行聊天。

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

SDK 会解析目录别名、下载并加载所选模型，
然后启动其内嵌 Web 服务。主进程将 `model.id` 传递给 OpenAI
客户端。模型句柄保留在主进程中；只有可序列化的模型
信息会通过 IPC 桥接传递。

OpenAI SDK 仍支持 `chat.completions.create()`，这与 Foundry
Local 的 `/v1/chat/completions` 端点相匹配。更新客户端并不要求
此示例切换到云 API。 `electron-store` 现在会公开一个 ES 模块
默认导出，可在 CommonJS 主进程中通过 `.default` 访问。

## 开发和打包

使用开发模式打开 Electron 的开发者工具。单元测试使用 Node.js 内置的
测试运行器，无需单独的测试框架。

```powershell
npm run dev
npm test
npm run test:smoke
```

冒烟测试会使用临时设置配置文件打开真实应用程序，
加载原生 SDK、检查目录和预加载桥接，然后退出。它
不会下载模型或生成回复，也不会更改你保存的聊天记录。
单元测试还会向本地测试服务器发送真实的 OpenAI SDK 请求；此检查
并非模型推理测试。没有配置
JavaScript lint 命令。

请在 Windows 上为 Windows 目标进行构建，并使用与
安装依赖项的机器相同的架构 (x64 机器使用 x64，ARM64 机器使用 ARM64)。SDK 的
安装步骤会为该机器准备原生库；不要将其
`node_modules` 目录用于不同的架构。使用 Electron 默认图标；
不需要自定义图标或安装程序资源。此示例禁用了 Electron 的
(ASAR) ，因此 SDK 的原生库路径会指向
磁盘上的实际文件。

```powershell
# Create an unpacked application in dist/
npm run pack

# Create Windows installers and a portable executable in dist/
npm run dist
```

安装程序输出未经签名，此教育示例没有更新发布
服务，也不依赖自动更新程序。这不是
可用于生产环境的应用程序。

在 Windows 11 x64 上，干净安装、全部 10 个单元/API 测试、Electron 冒烟
测试、原生 HTTP `/v1/models` 端点、未打包构建，以及 NSIS
和便携式打包均已通过。完成下文所述的构建工具依赖项更新后，干净安装、单元
API 测试、冒烟测试、未打包/构建以及 NSIS 和便携式打包再次全部通过。未打包构建
包含的文件与更新前相同。模型下载和聊天
推理、安装生成的可执行文件，以及 ARM64 运行情况均
尚未验证。
尚未验证。

### 构建工具依赖项覆盖

electron-builder 26.18.1（最新稳定版本）依赖于存在已知安全公告的
`tar`, `glob` 和 `minimatch` 版本。这些软件包仅供
构建工具使用，并非运行中应用程序的依赖项。 `overrides` 字段
中的 `package.json` 会将构建器切换到 electron-builder
下一个主版本已采用的较新版本：

| 覆盖项 | 效果 |
| --- | --- |
| `@electron/asar` `^4.3.4` | 将 `glob` 7 替换为 `glob` 14.0.6 或更高版本 |
| `@electron/universal` `^3.0.6` | 使用 ASAR 4；仅 macOS 通用构建需要 |
| `minimatch` `^11.0.8` 以 `app-builder-lib` | 替换构建器的 `minimatch` 10 |
| `tar` `^8.0.2` 版本 `app-builder-lib` | 构建器使用 `tar` |

解压下载的构建工具。 `node-gyp` 条目会让 `node-gyp` 保持在 `tar` 7。node-gyp 12.4.0（
`@electron/rebuild` 4.2.1 使用的版本）无法下载 Node.js 头文件。 `tar` 8.
node-gyp 13.2.0 增加了 `tar` 8 支持。该版本可用后，添加一个
`node-gyp` `^13.2.0` 覆盖项，移除 `tar` 7 条目，并提高
`engines.node` 范围以匹配 node-gyp 13 (`^22.22.2 || ^24.15.0 || >=26.0.0`).
此示例使用预构建的原生库，因此打包时不会运行 node-gyp。

运行 `npm audit` 以检查依赖项安全公告。2026 年 12 月 13 日的完整
审计报告显示有 **1 个高危** 问题： `tar` 7.5.24，仅由 `node-gyp`
通过 `@electron/rebuild`. `npm audit --omit=dev` 报告为 <strong>零项</strong>. 不要
盲目运行 `npm audit fix --force` ：这可能会更改经过测试的工具链。

## 故障排除和数据存储

如果启动失败，应用程序会显示错误对话框。请检查错误消息、
可用磁盘空间、用于首次下载的网络连接，以及模型
目录。你可以使用 `foundry model list` 检查可用别名，前提是已安装
可选 CLI。如果默认别名不可用，请在首次启动前
`model` 于 `electron.js` 中更新默认值。

设置和对话历史记录由 `electron-store` 存储在 Electron 的
每用户应用程序数据目录中。此存储 <strong>未加密</strong>. 。关闭
应用程序会卸载当前模型并释放其 SDK 管理器。
请勿在此教育示例中输入敏感信息。

如果你之前启动过旧版本，更改源代码中的默认值不会
替换已保存的模型选择。关闭应用程序后，请先备份，再删除其
文件，位置在 `config.json` 下的 `Foundry Local Chat` 或
`foundry-local-chat-windows11` 目录中， `%APPDATA%` 以重置设置和
历史记录。具体文件夹名称取决于 Electron 的启动方式。

此示例未实现或配置云端切换、对话导出、Mica 效果、自动更新和
端到端测试。其
内容安全策略会阻止渲染进程建立网络连接；模型请求
仅由主进程发出。

## 继续学习

探索 [示例 09](../09/README.md) 了解多智能体编排，或查看
[示例 10](../10/README.md) 了解工具集成。有关 SDK API，请参阅
[Foundry Local JavaScript SDK v2 文档](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->