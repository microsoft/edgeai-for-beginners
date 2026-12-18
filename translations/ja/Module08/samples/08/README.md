# Windows 11 チャットサンプル - Foundry Local

この Electron サンプルは、次の場所で実行されるモデル向けに小規模なデスクトップチャットインターフェースを提供します。
お使いのコンピューター上で動作します。Electron はウェブインターフェースとデスクトップアプリケーションを組み合わせます。
モデルの読み込み、チャットリクエスト、インターフェースとメインアプリケーションプロセス間の制限付きブリッジを
試すには、ここから始めてください。

このサンプルでは Foundry Local JavaScript SDK を使用します **2.5.0**. SDK のオプションの
ローカル HTTP サービスを起動し、OpenAI 互換のリクエストを送信します。使用するのは **解決済みモデル
ID**, であり、カタログのエイリアスではありません。クラウドモデルは使用せず、クラウドキーも必要ありません。

## 前提条件

x64 または ARM64 ハードウェアの Windows 11 を使用してください。RAM は 8 GB 以上、空き
ストレージは 10 GB 以上必要です。大きなモデルには、より多くのメモリが必要です。依存関係のインストールとモデルのダウンロードには
インターネット接続が必要ですが、応答はローカルで生成されます。

インストール [Node.js 26 LTS](https://nodejs.org/en/download) と npm **11.21.3 以降**,
および Git。以下の確認には Node.js 26.15.0 と npm 11.21.3 を使用しました。このパッケージは
Node.js 22.12 以降をサポートしていますが、サポート対象の LTS リリースを使用し、
サポート終了済みのリリースは使用しないでください。Electron はプロジェクトの依存関係であるため、グローバルな
Electron のインストールは不要です。

オプションのコマンドラインによるカタログ確認を行う場合は、Foundry Local を **2.5.0**
次の手順に従ってインストールしてください： [Foundry Local](https://foundrylocal.ai).
このアプリケーションは独自の SDK マネージャーを使用します。別途 CLI サーバーを起動しても、
アプリケーションのエンドポイントは設定されません。

## セットアップと実行

複製したリポジトリで PowerShell を開き、サンプルのディレクトリに移動します。
以降のコマンドはこのディレクトリで実行し、サンプルのマニフェストを使用してください。

```powershell
cd Module08\samples\08
npm ci
npm start
```

`npm ci` に記載された正確なバージョンの依存関係をインストールします `package-lock.json`。
マニフェストには、最近の npm リリース向けに確認済みの Foundry Local ネイティブインストールスクリプトの承認情報も記録されています。
このサンプルは NSIS インストーラーとポータブル実行ファイルをビルドするため、electron-builder の Squirrel インストーラーパッケージは必要ありません。
このサンプルの
では `.npmrc` が設定されており、npm が未使用の `legacy-peer-deps=true`ピアパッケージを自動インストールしないようにしています。npm がこの設定を使用するよう、コマンドはこのディレクトリから実行してください。
このディレクトリから npm コマンドを実行してください
npm がその設定を使用するようにするためです。

初回起動時に `qwen3-0.6b` をダウンロードして読み込んでから、ウィンドウを開きます。
これには数分かかることがあります。カタログで利用できるかどうかはハードウェアによって異なり、
変更される場合があります。ローカルモデルが掲載されていても、クラウドのライフサイクルや
非推奨ポリシーに関して何かが保証されるわけではありません。

モデルを変更するには <strong>ローカルモデル</strong> と <strong>モデルを読み込む</strong> を選択します。質問を入力して
次を選択してください： <strong>メッセージを送信</strong>. 生成が完了すると応答が表示されます (このインターフェースでは
トークンはストリーミングされません). <strong>新しい会話</strong> を選択すると、現在のチャットコンテキストがクリアされます。
モデルを変更すると、新しい会話も開始されます。

### 依存関係のバージョン

ロックファイルには、以下のテスト済みバージョンが記録されています (2026 年 12 月 13 日に確認).
Electron と OpenAI のマニフェストではキャレット範囲が指定されているため、
ロックファイルを意図的に更新すれば、同じメジャーバージョン内で更新できます。 `npm ci`
引き続きテスト済みのバージョンを使用します。

| パッケージ | テスト済みバージョン | 確認した最新の GA リリース |
| --- | --- | --- |
| [Electron](https://github.com/electron/electron/releases) | 45.6.1 | 45.7.0 |
| [OpenAI JavaScript SDK](https://github.com/openai/openai-node/releases) | 7.71.0 | 7.74.0 |
| [Foundry Local SDK](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0) | 2.5.0 | 2.5.0 |
| [electron-store](https://www.npmjs.com/package/electron-store) | 12.0.0 | 12.0.0 |
| [electron-window-state](https://www.npmjs.com/package/electron-window-state) | 5.0.3 | 5.0.3 |
| [electron-builder](https://github.com/electron-userland/electron-builder/releases) | 26.18.1 | 26.18.1 |

最新の GA 版である Electron 45.7.0 と OpenAI 7.74.0 は、まだこのサンプルで
検証されていません。プレビュー版パッケージは不要です。このアプリでは
Node.js 組み込みの `crypto.randomUUID()` を使用し、別途 UUID 依存関係を追加していません。

## サンプルの仕組み

レンダラーは Electron 内に表示されるウェブページです。Node.js やモデルに
直接アクセスすることはできません。プリロードスクリプトは、プロセス間
通信のための少数の (IPC) メソッドを公開し、ページからモデルの読み込みやチャットを要求できるようにします。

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

SDK はカタログのエイリアスを解決し、選択したモデルをダウンロードして読み込み、組み込みのウェブサービスを起動します。メインプロセスは
を OpenAI `model.id` クライアントに渡します。モデルハンドルはメインプロセス内に保持され、シリアル化可能なモデル
情報だけが IPC ブリッジを通過します。
IPC ブリッジを通過するのは、シリアル化可能なモデル情報だけです。

OpenAI SDK は引き続き `chat.completions.create()`をサポートしており、これは Foundry
Local の `/v1/chat/completions` エンドポイントに対応します。クライアントを更新しても、このサンプルを
クラウド API に切り替える必要はありません。 `electron-store` は現在、ES モジュールの
デフォルトエクスポートを公開しており、CommonJS のメインプロセスからは `.default` としてアクセスします。

## 開発とパッケージ化

開発モードを使うと、Electron の開発者ツールが開きます。ユニットテストでは Node.js の
組み込みテストランナーを使用するため、別のテストフレームワークは不要です。

```powershell
npm run dev
npm test
npm run test:smoke
```

スモークテストでは、一時的な設定プロファイルで実際のアプリケーションを開き、
ネイティブ SDK の読み込み、カタログ、プリロードブリッジを確認して終了します。
モデルのダウンロードや応答の生成は行わず、保存済みのチャットにも変更を加えません。
ユニットテストでも、ローカルのテストサーバーに実際の OpenAI SDK リクエストを送信します。
この確認はモデル推論テストではありません。設定済みの
JavaScript リントコマンドはありません。

Windows 用のターゲットをビルドする場合は、依存関係をインストールしたマシンと同じアーキテクチャを使用して、Windows 上でビルドしてください
依存関係をインストールしたマシンと同じアーキテクチャ、つまり (x64 マシンでは x64、ARM64 マシンでは ARM64)を使用してください。SDK の
インストール手順では、そのマシン用のネイティブライブラリを準備します。別のアーキテクチャではそのディレクトリを再利用しないでください。既定の Electron アイコンが使用されます。
`node_modules` カスタムアイコンやインストーラーのアセットは不要です。Electron のアプリケーションアーカイブ
は、このサンプルでは無効になっています。そのため SDK のネイティブライブラリのパスは
(ASAR) 上ではなく、ディスク上の実ファイルを指します。
ディスク上の実ファイルを指します。

```powershell
# Create an unpacked application in dist/
npm run pack

# Create Windows installers and a portable executable in dist/
npm run dist
```

インストーラーには署名がなく、この教育用サンプルには更新の公開サービスも
自動アップデーターの依存関係もありません。
本番環境に対応したアプリケーションではありません。

Windows 11 x64 では、クリーンインストール、ユニットテスト 10 件すべて、/API テスト、Electron スモーク
テスト、ネイティブ HTTP `/v1/models` エンドポイント、展開済みビルド、NSIS とポータブルの両方のパッケージ化が成功しました。
以下に説明するビルドツール依存関係の更新後も、クリーンインストール、
ユニット/API テスト、スモークテスト、展開済み
ビルド、NSIS とポータブルの両方のパッケージ化が再び成功しました。展開済みビルドには、
更新前と同じファイルが含まれていました。モデルのダウンロードとチャットの
推論、生成された実行ファイルのインストール、ARM64 での動作は
検証されていません。

### ビルドツールの依存関係のオーバーライド

最新の安定版である electron-builder 26.18.1 は、既知のアドバイザリがあるバージョンの
`tar`, `glob` および `minimatch` に依存しています。これらのパッケージは
実行中のアプリケーションではなく、ビルドツールによってのみ使用されます。 `overrides` フィールドを
に指定すると、 `package.json` electron-builder の次期メジャーバージョンがすでに使用している新しいバージョンに、ビルダーを更新できます。
次のとおりです。

| オーバーライド | 影響 |
| --- | --- |
| `@electron/asar` `^4.3.4` | を置き換えます。 `glob` 7 を `glob` 14.0.6 以降に置き換えます |
| `@electron/universal` `^3.0.6` | ASAR 4 を使用します。macOS のユニバーサルビルドでのみ必要です |
| `minimatch` `^11.0.8` の `app-builder-lib` | ビルダーの `minimatch` 10 |
| `tar` `^8.0.2` を置き換えます `app-builder-lib` | ビルダーはダウンロードしたビルドツールを `tar` |

展開します。 `node-gyp` エントリによって `node-gyp` は `tar` 7 に固定されます。node-gyp 12.4.0 は
`@electron/rebuild` 4.2.1 が使用するバージョンですが、node-gyp 13.2.0 は `tar` 8.
Node.js ヘッダーをダウンロードできません。node-gyp 13.2.0 では `tar` 8 のサポートが追加されます。このバージョンが利用可能になったら、
`node-gyp` `^13.2.0` オーバーライドを追加し、 `tar` 7 のエントリを削除して、
`engines.node` 範囲を node-gyp 13 に合わせて引き上げてください (`^22.22.2 || ^24.15.0 || >=26.0.0`).
このサンプルはビルド済みのネイティブライブラリを使用するため、パッケージ化時に node-gyp は実行されません。

次を実行して `npm audit` 依存関係のアドバイザリを確認してください。2026 年 12 月 13 日時点で、全体の
監査では **重大度「高」の問題が 1 件** 報告されました： `tar` 7.5.24。これは次の経由でのみ使用されます： `node-gyp`
を通じて `@electron/rebuild`. `npm audit --omit=dev` 報告された問題は **0 件**. でした。
を安易に `npm audit fix --force` 実行しないでください。テスト済みのツールチェーンが変更される可能性があります。

## トラブルシューティングとデータ保存

起動に失敗すると、アプリケーションはエラーダイアログを表示します。メッセージ、
利用可能なディスク容量、初回ダウンロード時のネットワーク接続、およびモデル
カタログを確認してください。利用可能なエイリアスは、次のコマンドで確認できます： `foundry model list` オプションの CLI がインストールされている場合は
です。既定のエイリアスを利用できない場合は、最初に起動する前に
`model` 内の既定値を更新してください `electron.js` 。

設定と会話履歴は、Electron の `electron-store` ユーザーごとのアプリケーションデータディレクトリにある
によって保存されます。このデータは <strong>暗号化されていません</strong>. アプリケーションを終了すると、
現在のモデルがアンロードされ、SDK マネージャーが破棄されます。
この教育用サンプルには機密情報を入力しないでください。

以前のバージョンをすでに起動している場合、ソースの既定値を変更しても保存済みのモデル選択は
置き換わりません。アプリケーションを終了した状態で、バックアップを作成してから
その `config.json` を `Foundry Local Chat` または
`foundry-local-chat-windows11` 内のフォルダーから削除すると、 `%APPDATA%` 設定と履歴がリセットされます
。フォルダー名は Electron の起動方法によって異なります。

クラウドへの切り替え、会話のエクスポート、Mica エフェクト、自動更新、
エンドツーエンドテストは、このサンプルでは実装も設定もされていません。
コンテンツセキュリティポリシーによりレンダラーのネットワーク接続はブロックされます。モデルリクエストは
メインプロセスのみが送信します。

## さらに学ぶ

次を確認してください： [サンプル 09](../09/README.md) マルチエージェントオーケストレーションについては、または
[サンプル 10](../10/README.md) ツール統合については、以下を参照してください：
[Foundry Local JavaScript SDK v2 のドキュメント](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->