# AGENTS.md

> **EdgeAI for Beginnersへの貢献者向け開発者ガイド**
> 
> このドキュメントでは、このリポジトリを利用する開発者、AIエージェント、コントリビューター向けに包括的な情報を提供します。セットアップ、開発ワークフロー、テスト、ベストプラクティスについて説明します。
> 
> <strong>最終更新日</strong>: 2026年12月12日 | <strong>ドキュメントのバージョン</strong>: 3.1

## 目次

- [プロジェクト概要](#project-overview)
- [リポジトリの構成](#repository-structure)
- [前提条件](#prerequisites)
- [セットアップコマンド](#setup-commands)
- [開発ワークフロー](#development-workflow)
- [テスト手順](#testing-instructions)
- [コードスタイルガイドライン](#code-style-guidelines)
- [プルリクエストのガイドライン](#pull-request-guidelines)
- [翻訳システム](#translation-system)
- [Foundry Localとの統合](#foundry-local-integration)
- [ビルドとデプロイ](#build-and-deployment)
- [よくある問題とトラブルシューティング](#common-issues-and-troubleshooting)
- [その他のリソース](#additional-resources)
- [プロジェクト固有の注意事項](#project-specific-notes)
- [ヘルプを得る](#getting-help)

## プロジェクト概要

EdgeAI for Beginnersは、小規模言語モデルを使ったエッジAI開発を教える包括的な教育リポジトリです (SLM)。このコースでは、Microsoft Foundry LocalやさまざまなAIフレームワークを使い、エッジAIの基礎、モデルのデプロイ、最適化手法、本番環境に対応した実装を学びます。

**主なテクノロジー:**
- 一般的なサンプルにはPython 3.8以降、Foundry Local SDKサンプルにはPython 3.11以降
- .NET C# (AI/MLサンプル)
- JavaScript/Electronを使用したNode.js (デスクトップアプリケーション向け)
- Microsoft Foundry Local SDK
- Microsoft Windows ML 
- VSCode AI Toolkit
- OpenAI SDK
- AIフレームワーク: LangChain、Semantic Kernel、Chainlit
- モデル最適化: Llama.cpp、Microsoft Olive、OpenVINO、Apple MLX

**リポジトリの種類:** 8つのモジュールと10個の包括的なサンプルアプリケーションを含む教育コンテンツリポジトリ

**アーキテクチャ:** エッジAIのデプロイパターンを示す実践的なサンプルを含む、複数モジュールの学習パス

## リポジトリの構成

```
edgeai-for-beginners/
├── introduction.md          # Course introduction and overview
├── Module01-07/            # Core educational modules (Markdown)
├── Module08/               # Foundry Local toolkit with 10 samples
│   ├── samples/01-06/     # Foundation samples (Python)
│   ├── samples/07/        # API client (Python)
│   ├── samples/08/        # Windows 11 chat app (Electron)
│   └── samples/09-10/     # Advanced multi-agent systems (Python)
├── Workshop/               # Hands-on workshop materials
│   ├── samples/           # Workshop Python samples with utilities
│   │   ├── session01/     # Chat bootstrap samples
│   │   ├── session02-06/  # Progressive workshop sessions
│   │   └── util/          # Workshop utility modules
│   ├── notebooks/         # Jupyter notebook tutorials
│   └── scripts/           # Validation and testing tools
├── translations/          # Multi-language translations (50+ languages)
├── translated_images/     # Localized images
└── imgs/                  # Course images and assets
```

## 前提条件

### 必須ツール

- **Python 3.11+** - Foundry Local SDK 2.5.0のサンプル向け。他の例では独自の要件がある場合があります
- **Node.js 16+** - Electronサンプルアプリケーション向け
- **Git** - バージョン管理用
- **Microsoft Foundry Local** - AIモデルをローカルで実行するため

### 推奨ツール

- **Visual Studio Code** - Python、Jupyter、Pylance拡張機能を使用
- **Windows Terminal** - コマンドライン操作をより快適にするため (Windowsユーザー)
- **Docker** - コンテナー化された開発用 (任意)

### システム要件

- **RAM**: 最低8GB、複数モデルを扱う場合は16GB以上を推奨
- <strong>ストレージ</strong>: モデルと依存関係用に10GB以上の空き容量
- **OS**: Windows 10/11、macOS 11以降、またはLinux (Ubuntu 20.04以降)
- <strong>ハードウェア</strong>: AVX2対応CPU。GPUは (CUDA、Qualcomm NPUに対応) 任意ですが推奨

### 必要な知識

- Pythonプログラミングの基本的な理解
- コマンドラインインターフェイスの知識
- AIの理解/MLの概念 (サンプル開発に必要)
- Gitワークフローとプルリクエストの手順

## セットアップコマンド

### リポジトリのセットアップ

```bash
# Clone the repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners

# No build step required - this is primarily an educational content repository
```

### Pythonサンプルのセットアップ (Module08およびWorkshopのサンプル)

```bash
# Create and activate virtual environment
python -m venv .venv
# On Windows
.venv\Scripts\activate
# On macOS/Linux
source .venv/bin/activate

# Install Foundry Local SDK and dependencies
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"

# Install additional dependencies for Module08 samples
cd Module08
pip install -r requirements.txt

# Install Workshop dependencies
cd ../Workshop
pip install -r requirements.txt
```

### Node.jsサンプルのセットアップ (サンプル08 - Windows Chatアプリ)

```bash
cd Module08/samples/08
npm install

# Start in development mode
npm run dev

# Build for production
npm run build

# Create installer
npm run dist
```

### Foundry Localのセットアップ

サンプルの実行にはFoundry Localが必要です。公式リポジトリからダウンロードしてインストールしてください:

**インストール:**
- **Windows**: `winget install Microsoft.FoundryLocal`
- **macOS**: `brew tap microsoft/foundrylocal && brew install foundrylocal`
- <strong>手動</strong>: 次からダウンロード [リリースページ](https://github.com/microsoft/Foundry-Local/releases)

**クイックスタート:**
```bash
# Run a small model in the current Foundry Local catalog
foundry run qwen3-0.6b

# List available models
foundry model list

# Check service status
foundry server status
```

<strong>注意</strong>: Foundry Localはハードウェアに最適なモデルバリアントを自動的に選択します (CUDA GPU、Qualcomm NPU、またはCPU).

### GAステータスとAPIに関するガイダンス

- MicrosoftはFoundry Localの一般提供開始を発表しましたが、各SDKやツールのライフサイクルが同じだと想定しないでください。2026-12-13時点で、最新のPythonパッケージ `foundry-local-sdk` 2.5.0はPyPIでAlphaに分類されています。以前の1.2.4パッケージもAlphaに分類されています。これらのサンプルでは固定バージョンの2.5.0パッケージを使用しますが、公式パッケージメタデータでGAリリースが確認されるまでは、Python APIをAlphaとして説明してください。
- Foundry Local CLIはMicrosoft LearnでPreviewです。最新のCLIリリースは `cli-preview-0.14.0`です。CLIの手順はGAではなくPreviewとして説明してください。
- このコースのAzureクラウドの例では、一般提供されているMicrosoft Foundry Models v1のOpenAI互換APIを使用します。ベースURLを次のように設定してください `<resource-endpoint>/openai/v1/`。日付指定の `api-version` パラメーターを追加しないでください。現在、このコースでは `azure-ai-projects`を使用していないため、未使用の依存関係として追加しないでください。
- コース環境で必要なOpenAI Pythonクライアントの最低バージョンは `3.68.0`です。この最低バージョンをrequirementsファイルとノートブックのインストールセルで統一してください。

公式のステータス情報:

- [Foundry LocalのGA発表](https://devblogs.microsoft.com/foundry/foundry-local-ga/)
- [PyPI上のFoundry Local Python SDK](https://pypi.org/project/foundry-local-sdk/)
- [Foundry Local CLIリファレンス](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
- [Microsoft Foundry Models v1 APIのライフサイクル](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [PyPI上のOpenAI Python SDK](https://pypi.org/project/openai/)

## 開発ワークフロー

### コンテンツ開発

このリポジトリには主に **Markdown形式の教育コンテンツ**. が含まれます。変更を加える場合:

1. 該当するモジュールディレクトリ内の `.md` ファイルを編集する
2. 既存の書式パターンに従う
3. コード例が正確で、テスト済みであることを確認する
4. 必要に応じて対応する翻訳コンテンツを更新する (または、自動化に任せる)

### サンプルアプリケーションの開発

Module08のPythonサンプルの場合 (サンプル01～07、09～10):
```bash
cd Module08
python samples/01/chat_quickstart.py "Test message"
```

WorkshopのPythonサンプルの場合:
```bash
cd Workshop/samples/session01
python chat_bootstrap.py "Test message"
```

Electronサンプルの場合 (サンプル08):
```bash
cd Module08/samples/08
npm run dev  # Development with hot reload
```

### サンプルアプリケーションのテスト

Pythonサンプルには自動テストがありませんが、実行して検証できます:
```bash
# Test basic chat functionality
python samples/01/chat_quickstart.py "Hello"

# Test with specific model
set MODEL=phi-4-mini
python samples/02/openai_sdk_client.py
```

Electronサンプルにはテスト基盤があります:
```bash
cd Module08/samples/08
npm test           # Run unit tests
npm run test:e2e   # Run end-to-end tests
npm run lint       # Check code style
```

## テスト手順

### コンテンツの検証

このリポジトリでは自動翻訳ワークフローを使用します。翻訳に手動テストは不要です。

**コンテンツ変更の手動検証:**
1. プレビューでMarkdownの表示を確認する `.md` ファイル
2. すべてのリンクが有効なリンク先を指していることを確認する
3. ドキュメントに含まれるコードスニペットをテストする
4. 画像が正しく読み込まれることを確認する

### サンプルアプリケーションのテスト

**Module08/サンプル/08 (Electronアプリ) には包括的なテストがあります:**
```bash
cd Module08/samples/08

# Run all tests
npm test

# Run unit tests only
npm test -- --testPathPattern=unit

# Run integration tests
npm run test:integration

# Run E2E tests
npm run test:e2e

# Check test coverage
npm test -- --coverage
```

**Pythonサンプルは手動でテストしてください:**
```bash
# Module08 samples
python samples/01/chat_quickstart.py "Test prompt"
python samples/04/chainlit_rag.py
python samples/09/multi_agent_system.py

# Workshop samples
cd Workshop/samples/session01
python chat_bootstrap.py "Test prompt"

# Use Workshop validation tools
cd Workshop/scripts
python validate_samples.py  # Validate syntax and imports
python test_samples.py      # Run smoke tests
```

## コードスタイルガイドライン

### Markdownコンテンツ

- 見出しの階層を一貫させる (# タイトルには ## メインセクションには ### サブセクションには)
- 言語を指定したコードブロックを含める: ```python, ```bash、 ```javascript
- 表、リスト、強調の書式は既存の形式に従う
- 行を読みやすく保つ (目安は ~80～100文字ですが、厳密な制限ではありません)
- 内部参照には相対リンクを使用する

### Pythonコードのスタイル

- PEP 8の規約に従う
- 適切な場合は型ヒントを使用する
- 関数とクラスにdocstringを含める
- 意味のある変数名を使用する
- 関数の役割を絞り、簡潔に保つ

### JavaScript/Node.jsコードのスタイル

```bash
# Electron sample follows ESLint configuration
cd Module08/samples/08
npm run lint        # Check for style issues
npm run lint:fix    # Auto-fix style issues
npm run format      # Format with Prettier
```

**主な規約:**
- サンプル08にはESLint設定が用意されています
- コードのフォーマットにはPrettierを使用する
- 最新のES6以降の構文を使用する
- コードベースの既存パターンに従う

## プルリクエストのガイドライン

### 貢献ワークフロー

1. <strong>リポジトリをフォークする</strong> から新しいブランチを作成する `main`
2. <strong>変更を加える</strong> コードスタイルのガイドラインに従って
3. <strong>十分にテストする</strong> 上記のテスト手順を使用して
4. <strong>明確なメッセージでコミットする</strong> Conventional Commits形式に従って
5. <strong>フォークにプッシュする</strong> プルリクエストを作成する
6. <strong>フィードバックに対応する</strong> レビュー中にメンテナーから寄せられた

### ブランチ命名規則

- `feature/<module>-<description>` - 新機能またはコンテンツ用
- `fix/<module>-<description>` - バグ修正用
- `docs/<description>` - ドキュメント改善用
- `refactor/<description>` - コードのリファクタリング用

### コミットメッセージの形式

次に従ってください: [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(<scope>): <description>

[optional body]

[optional footer]
```

**例:**
```
feat(Module08): add intent-based routing notebook
docs(AGENTS): update Foundry Local setup instructions
fix(samples/08): resolve Electron build issue
```

### タイトルの形式
```
[ModuleXX] Brief description of change
```
または
```
[Module08/samples/XX] Description for sample changes
```

### 行動規範

すべてのコントリビューターは、次の規範に従う必要があります: [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/)。貢献する前に [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) を確認してください。

### 提出前の確認事項

**コンテンツの変更の場合:**
- 変更したMarkdownファイルをすべてプレビューする
- リンクと画像が機能することを確認する
- 誤字や文法上の誤りがないか確認する

**サンプルコードの変更の場合 (Module08/サンプル/08):**
```bash
npm run lint
npm test
```

**Pythonサンプルの変更の場合:**
- サンプルが正常に実行されることをテストする
- エラー処理が機能することを確認する
- Foundry Localとの互換性を確認する

### レビューのプロセス

- 教育コンテンツの変更は、正確さと明瞭さを基準にレビューされます
- コードサンプルは機能性をテストされます
- 翻訳の更新はGitHub Actionsで自動的に処理されます

## 翻訳システム

**重要:** このリポジトリでは、GitHub Actionsを介した自動翻訳を使用しています。

- 翻訳は次の場所にあります: `/translations/` ディレクトリ (50以上の言語)
- 次の方法で自動化されています: `co-op-translator.yml` ワークフロー
- <strong>翻訳ファイルを手動で編集しないでください</strong> - 上書きされます
- ルートおよびモジュールディレクトリにある英語のソースファイルのみを編集してください
- 翻訳は次のブランチへのプッシュ時に自動生成されます: `main` ブランチ

## Foundry Localとの統合

Module08のサンプルのほとんどは、Microsoft Foundry Localの実行を必要とします。

### インストールとセットアップ

**Foundry Localをインストール:**
```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Python SDKをインストール:**
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### Foundry Localを起動
```bash
# Start the runtime and run a small model from the current catalog
foundry run qwen3-0.6b

# Check service status
foundry server status

# List available models
foundry model list
```

### SDKの使用 (Python)
```python
from foundry_local_sdk import (
    ChatSession,
    Configuration,
    FoundryLocalManager,
    MessageItem,
    Request,
    TextItem,
)

FoundryLocalManager.initialize(Configuration(app_name="EdgeAIForBeginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen3-0.6b")
if model is None:
    raise RuntimeError("The qwen3-0.6b alias is not available in this catalog.")
model.download()
model.load()

with ChatSession(model) as session:
    with Request().add_item(MessageItem.user("Hello!")) as request:
        with session.process_request(request) as response:
            for item in response:
                if isinstance(item, TextItem):
                    print(item.text)

model.unload()
manager.close()
```

### Foundry Localの確認
```bash
# Service status and endpoint
foundry server status

# List loaded models (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models

# Note: Port is displayed when running 'foundry server status'
```

### サンプル用の環境変数

ほとんどのサンプルでは、次の環境変数を使用します:
```bash
# Foundry Local configuration
# Model alias used by the local samples
set MODEL=qwen3-0.6b
# The in-process SDK does not require an API key. HTTP samples may use a
# placeholder key when they explicitly start the optional local web service.
set API_KEY=none

# Optional HTTP endpoint (only for samples using the web service).
# Replace PORT with the port reported by the running service.
set BASE_URL=http://localhost:PORT

# Microsoft Foundry project clients use this endpoint with Microsoft Entra ID.
set FOUNDRY_PROJECT_ENDPOINT=https://your-resource.services.ai.azure.com/api/projects/your-project

# OpenAI-compatible Microsoft Foundry endpoints accept a key or bearer token.
set AZURE_INFERENCE_CREDENTIAL=your-key-or-token
```

<strong>注意</strong>: Foundry Local SDK 2.5.0は、デフォルトでプロセス内推論を実行します。OpenAI互換HTTPを使用するサンプルでは、オプションのWebサービスを明示的に起動し、報告されたURLを使用する必要があります。カタログのエイリアスと利用可能なバリアントはハードウェアによって異なり、時間とともに変わる可能性があります。PythonパッケージはAlphaに分類され、CLIはPreviewです。

## ビルドとデプロイ

### コンテンツのデプロイ

このリポジトリは主にドキュメントで構成されているため、コンテンツのビルドプロセスは不要です。

### サンプルアプリケーションのビルド

**Electronアプリケーション (Module08/サンプル/08):**
```bash
cd Module08/samples/08

# Development build
npm run dev

# Production build
npm run build

# Create Windows installer
npm run dist

# Create portable executable
npm run pack
```

**Pythonサンプル:**
ビルドプロセスはありません。Pythonインタープリターでサンプルを直接実行します。

## よくある問題とトラブルシューティング

> <strong>ヒント</strong>: 次を確認してください: [GitHub Issues](https://github.com/microsoft/edgeai-for-beginners/issues) 既知の問題と解決策を確認できます。

### 重大な問題 (ブロッキング)

#### Foundry Localが実行されていない
**問題:** サンプルで接続エラーが発生する

**解決策:**
```bash
# Check if service is running
foundry server status

# Start service with a model
foundry run qwen3-0.6b

# Or explicitly start service
foundry server start

# List loaded models
foundry model list

# Verify via REST API (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models
```

### よくある問題 (中程度)

#### Python仮想環境の問題
**問題:** モジュールのインポートエラー

**解決策:**
```bash
# Ensure virtual environment is activated
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

#### Electronのビルドに関する問題
**問題:** npm installまたはビルドの失敗

**解決策:**
```bash
cd Module08/samples/08
# Clean install
npm run clean
rm -rf node_modules package-lock.json
npm install
```

### ワークフローの問題 (軽微)

#### 翻訳ワークフローの競合
**問題:** 翻訳PRが自分の変更と競合する

**解決策:**
- 英語のソースファイルのみを編集する
- 翻訳は自動翻訳ワークフローに任せる
- 競合が発生した場合は、翻訳のマージ後に `main` を自分のブランチにマージする

#### モデルのダウンロード失敗
**問題:** Foundry Localでモデルをダウンロードできない

**解決策:**
```bash
# Check internet connectivity
# Clear model cache and retry
foundry cache remove <model-alias>
foundry run <model-alias>

# Check available disk space (models can be 2-16GB)
# Verify firewall settings allow downloads
```

## その他のリソース

### 学習パス
- **初級者向けパス:** モジュール01～02 (7～9時間)
- **中級者向けパス:** モジュール03～04 (9～11時間)
- **上級者向けパス:** モジュール05～07 (12～15時間)
- **エキスパート向けパス:** モジュール08 (8～10時間)
- **実践ワークショップ:** Workshopの教材 (6～8時間)

### 主なモジュール内容
- **Module01:** エッジAIの基礎と実世界の事例
- **Module02:** 小規模言語モデル (SLM) のファミリーとアーキテクチャ
- **Module03:** ローカルおよびクラウドへのデプロイ戦略
- **Module04:** 複数のフレームワークを使用したモデル最適化 (Llama.cpp、Microsoft Olive、OpenVINO、Qualcomm QNN、Apple MLX)
- **Module05:** SLMOps - 本番環境の運用
- **Module06:** AIエージェントと関数呼び出し
- **Module07:** プラットフォーム固有の実装
- **Module08:** 包括的なサンプルを10件含むFoundry Localツールキット

### 外部依存関係
- [Microsoft Foundry Local](https://github.com/microsoft/Foundry-Local) - OpenAI互換APIを備えたローカルAIモデルのランタイム
  - [ドキュメント](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
  - [Python SDK 2.5.0](https://github.com/microsoft/Foundry-Local/blob/releases/rel-2.5.0/sdk_v2/python/README.md)
  - [JavaScript SDK](https://github.com/microsoft/Foundry-Local/tree/main/sdk/javascript)
- [Llama.cpp](https://github.com/ggml-org/llama.cpp) - 最適化フレームワーク
- [Microsoft Olive](https://microsoft.github.io/Olive/) - モデル最適化ツールキット
- [OpenVINO](https://docs.openvino.ai/) - Intelの最適化ツールキット

## プロジェクト固有の注意事項

### Module08のサンプルアプリケーション

リポジトリには、包括的なサンプルアプリケーションが10件含まれています。

1. **01-REST Chat Quickstart** - OpenAI SDKとの基本的な統合
2. **02-OpenAI SDK Integration** - 高度なSDK機能
3. **03-Model Discovery & Benchmarking** - モデル比較ツール
4. **04-Chainlit RAG Application** - 検索拡張生成
5. **05-Multi-Agent Orchestration** - 基本的なエージェント連携
6. **06-Models-as-Tools Router** - インテリジェントなモデルルーティング
7. **07-Direct API Client** - 低レベルAPI統合
8. **08-Windows 11 Chat App** - Electronネイティブのデスクトップアプリケーション
9. **09-Advanced Multi-Agent System** - 複雑なエージェントオーケストレーション
10. **10-Foundry Tools Framework** - LangChain/Semantic Kernelとの統合

### ワークショップのサンプルアプリケーション

ワークショップには、実践的な実装を行う段階的なセッションが6つ含まれています。

1. **セッション01** - Foundry Localとの統合によるチャットのセットアップ
2. **セッション02** - RAGASを使用したRAGパイプラインと評価
3. **セッション03** - オープンソースモデルのベンチマーク
4. **セッション04** - モデルの比較と選択
5. **セッション05** - マルチエージェントオーケストレーションシステム
6. **セッション06** - モデルルーティングとパイプライン管理

各サンプルでは、Foundry Localを使ったエッジAI開発のさまざまな側面を紹介します。

### パフォーマンスに関する考慮事項

- SLMはエッジへのデプロイ向けに最適化されています (2～16GBのRAM)
- ローカル推論では50～500ミリ秒の応答時間を実現
- 量子化技術により、性能を85%維持しながらサイズを75%削減
- ローカルモデルによるリアルタイムの会話機能

### セキュリティとプライバシー

- すべての処理はローカルで行われ、データがクラウドに送信されることはありません
- プライバシーに配慮が必要なアプリケーションに適しています (医療、金融)
- データ主権の要件を満たします
- Foundry Localは完全にローカルのハードウェア上で実行されます

## サポートを受ける

### ドキュメント

- **メインREADME**: [README.md](README.md) - リポジトリの概要と学習パス
- <strong>学習ガイド</strong>: [STUDY_GUIDE.md](STUDY_GUIDE.md) - 学習リソースとスケジュール
- <strong>サポート</strong>: [SUPPORT.md](SUPPORT.md) - サポートを受ける方法
- <strong>セキュリティ</strong>: [SECURITY.md](SECURITY.md) - セキュリティ問題の報告

### コミュニティサポート

- **GitHub Issues**: [バグの報告や機能のリクエスト](https://github.com/microsoft/edgeai-for-beginners/issues)
- **GitHub Discussions**: [質問やアイデアの共有](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **Foundry Local Issues**: [Foundry Localに関する技術的な問題](https://github.com/microsoft/Foundry-Local/issues)

### お問い合わせ

- <strong>メンテナー</strong>: 参照先： [CODEOWNERS](https://github.com/microsoft/edgeai-for-beginners/blob/main/.github/CODEOWNERS)
- <strong>セキュリティ問題</strong>: 以下に記載された責任ある開示手順に従ってください： [SECURITY.md](SECURITY.md)
- **Microsoftサポート**: エンタープライズサポートについては、Microsoftカスタマーサービスにお問い合わせください

### その他のリソース

- **Microsoft Learn**: [AIと機械学習の学習パス](https://learn.microsoft.com/training/browse/?products=ai-services)
- **Foundry Localのドキュメント**: [公式ドキュメント](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
- <strong>コミュニティサンプル</strong>: こちらを確認してください： [GitHub Discussions](https://github.com/microsoft/edgeai-for-beginners/discussions) コミュニティからの投稿

---

**これは、エッジAI開発の教育を目的としたリポジトリです。主な貢献方法は、教育コンテンツの改善と、以下を実証する/エッジAIの概念を示すサンプルアプリケーションの追加です.**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->