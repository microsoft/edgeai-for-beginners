# モジュール 08: Microsoft Foundry Local を実践する - 開発者向け完全ツールキット

## 概要

[Microsoft Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) は、エッジ AI 開発の次世代を担うもので、開発者は Azure AI Foundry とのシームレスな統合を維持しながら、AI アプリケーションをローカルで構築、デプロイ、拡張するための強力なツールを利用できます。このモジュールでは、インストールから高度なエージェント開発まで、Foundry Local を包括的に解説します。

**主要なテクノロジ:**
- Microsoft Foundry Local CLI と SDK
- Azure AI Foundry との統合
- デバイス上でのモデル推論
- ローカルモデルのキャッシュと最適化
- エージェントベースのアーキテクチャ

## 学習目標

このモジュールを完了すると、次のことができるようになります。

- **Foundry Local を習得する**: Windows 11 開発環境にインストール、設定し、最適化する
- <strong>多様なモデルをデプロイする</strong>: CLI コマンドを使って、phi、qwen、deepseek、GPT モデルをローカルで実行する
- <strong>本番環境向けソリューションを構築する</strong>: 高度なプロンプトエンジニアリングとデータ統合を用いて AI アプリケーションを作成する
- <strong>オープンソースエコシステムを活用する</strong>: Hugging Face モデルとコミュニティの貢献を統合する
- **AI エージェントを開発する**: グラウンディングとオーケストレーション機能を備えたインテリジェントエージェントを構築する
- <strong>エンタープライズパターンを実装する</strong>: 本番環境にデプロイできるモジュール式でスケーラブルな AI ソリューションを作成する

## セッション構成

### [1: Foundry Local を使い始める](./01.FoundryLocalSetup.md)
<strong>重点項目</strong>: インストール、CLI の設定、モデルのデプロイ、ハードウェアの最適化

<strong>主なトピック</strong>: 完全なインストール • CLI コマンド • モデルのキャッシュ • ハードウェアアクセラレーション • 複数モデルのデプロイ

<strong>サンプル</strong>: [REST チャットのクイックスタート](./samples/01/README.md) • [OpenAI SDK 統合](./samples/02/README.md) • [モデルの検出とベンチマーク](./samples/03/README.md)

<strong>所要時間</strong>: 2～3 時間 | <strong>レベル</strong>: 初級

---

### [2: Azure AI Foundry で AI ソリューションを構築する](./02.AzureAIFoundryIntegration.md)
<strong>重点項目</strong>: 高度なプロンプトエンジニアリング、データ統合、クラウド接続

<strong>主なトピック</strong>: プロンプトエンジニアリング • データ統合 • Azure ワークフロー • パフォーマンス最適化 • モニタリング

<strong>サンプル</strong>: [Chainlit RAG アプリケーション](./samples/04/README.md)

<strong>所要時間</strong>: 2～3 時間 | <strong>レベル</strong>: 中級

---

### [3: Foundry Local のオープンソースモデル](./03.OpenSourceModels.md)
<strong>重点項目</strong>: Hugging Face との統合、BYOM 戦略、コミュニティモデル

<strong>主なトピック</strong>: Hugging Face との統合 • 独自モデルの持ち込み • Model Mondays の知見 • コミュニティの貢献 • モデルの選択

<strong>サンプル</strong>: [マルチエージェントのオーケストレーション](./samples/05/README.md)

<strong>所要時間</strong>: 2～3 時間 | <strong>レベル</strong>: 中級

---

### [4: 最先端モデルを探る](./04.CuttingEdgeModels.md)
<strong>重点項目</strong>: LLM と SLM、EdgeAI の実装、高度なデモ

<strong>主なトピック</strong>: モデルの比較 • エッジとクラウドの推論 • Phi と ONNX Runtime • Chainlit RAG アプリ • WebGPU の最適化

<strong>サンプル</strong>: [モデルをツールとして使うルーター](./samples/06/README.md)

<strong>所要時間</strong>: 3～4 時間 | <strong>レベル</strong>: 上級

---

### [5: AI 搭載エージェントをすばやく構築する](./05.AIPoweredAgents.md)
<strong>重点項目</strong>: エージェントのアーキテクチャ、システムプロンプト、グラウンディング、オーケストレーション

<strong>主なトピック</strong>: エージェント設計パターン • システムプロンプトのエンジニアリング • グラウンディング手法 • マルチエージェントシステム • 本番環境へのデプロイ

<strong>サンプル</strong>: [マルチエージェントのオーケストレーション](./samples/05/README.md) • [高度なマルチエージェントシステム](./samples/09/README.md)

<strong>所要時間</strong>: 3～4 時間 | <strong>レベル</strong>: 上級

---

### [6: Foundry Local - モデルをツールとして使う](./06.ModelsAsTools.md)
<strong>重点項目</strong>: モジュール式 AI ソリューション、エンタープライズ規模への拡張、本番環境向けパターン

<strong>主なトピック</strong>: モデルをツールとして利用 • デバイス上へのデプロイ • SDK/API 統合 • エンタープライズアーキテクチャ • スケーリング戦略

<strong>サンプル</strong>: [モデルをツールとして使うルーター](./samples/06/README.md) • [Foundry Tools Framework](./samples/10/README.md)

<strong>所要時間</strong>: 3～4 時間 | <strong>レベル</strong>: エキスパート

---

### [7: 直接 API 統合パターン](./samples/07/README.md)
<strong>重点項目</strong>: 最大限の制御を実現する、SDK に依存しない純粋な REST API 統合

<strong>主なトピック</strong>: HTTP クライアントの実装 • カスタム認証 • モデルのヘルスモニタリング • ストリーミング応答 • 本番環境でのエラー処理

<strong>サンプル</strong>: [直接 API クライアント](./samples/07/README.md)

<strong>所要時間</strong>: 2～3 時間 | <strong>レベル</strong>: 中級

---

### [8: Windows 11 ネイティブチャットアプリケーション](./samples/08/README.md)
<strong>重点項目</strong>: Foundry Local と統合した最新のネイティブチャットアプリケーションを構築する

<strong>主なトピック</strong>: Electron 開発 • Fluent Design System • Windows ネイティブ統合 • リアルタイムストリーミング • チャットインターフェイス設計

<strong>サンプル</strong>: [Windows 11 チャットアプリケーション](./samples/08/README.md)

<strong>所要時間</strong>: 3～4 時間 | <strong>レベル</strong>: 上級

---

### [9: 高度なマルチエージェントオーケストレーション](./samples/09/README.md)
<strong>重点項目</strong>: 高度なエージェント連携、専門タスクの委任、協調型 AI ワークフロー

<strong>主なトピック</strong>: インテリジェントなエージェント連携 • 関数呼び出しパターン • エージェント間通信 • ワークフローオーケストレーション • 品質保証の仕組み

<strong>サンプル</strong>: [高度なマルチエージェントシステム](./samples/09/README.md)

<strong>所要時間</strong>: 4～5 時間 | <strong>レベル</strong>: エキスパート

---

### [10: Foundry Local をツールフレームワークとして使う](./samples/10/README.md)
<strong>重点項目</strong>: 既存のアプリケーションやフレームワークに Foundry Local を統合するための、ツール優先のアーキテクチャ

<strong>主なトピック</strong>: LangChain 統合 • Semantic Kernel 関数 • REST API フレームワーク • CLI ツール • Jupyter 統合 • 本番環境へのデプロイパターン

<strong>サンプル</strong>: [Foundry Tools Framework](./samples/10/README.md)

<strong>所要時間</strong>: 4～5 時間 | <strong>レベル</strong>: エキスパート

## 前提条件

Foundry Local は既定で動的ポートを割り当てます。v2
SDK を使用する Python サンプルでは、オプションの HTTP サービスを起動し、その URL を `manager.urls`から読み取ります。外部
クライアントでは、次の場所に表示されるポートが必要になることがあります。 `foundry server status`.

### システム要件
- <strong>オペレーティングシステム</strong>: Windows 11 (22H2 以降)
- <strong>メモリ</strong>: 16GB RAM (大規模モデルには 32GB を推奨)
- <strong>ストレージ</strong>: モデルのキャッシュ用に 50GB の空き容量
- <strong>ハードウェア</strong>: NPU 搭載デバイスを推奨 (Copilot+ PC)。GPU は任意
- <strong>ネットワーク</strong>: 初回のモデルダウンロードに高速インターネット接続

### 開発環境
- AI Toolkit 拡張機能を備えた Visual Studio Code
- Python 3.11～3.13 と pip (共有の Module08 要件との互換性あり)
- バージョン管理用の Git
- PowerShell またはコマンドプロンプト
- Azure CLI (クラウド統合時は任意)

### 必要な知識
- AI の基礎知識/ML の概念
- コマンドラインの基本操作
- Python プログラミングの基礎
- REST API の概念
- プロンプトとモデル推論の基礎知識

## モジュールの所要時間

<strong>各セクションの推定時間の合計</strong>: 10 個のセクションの推定時間をすべて合算すると 28～38 時間です。複数のセクションで同じサンプルを再利用するため、この合計は、それぞれ異なるサンプルを一度ずつ完了するのに必要な時間を表すものではありません。

| セッション | 重点分野 | サンプル | 時間 | 難易度 |
|---------|------------|---------|------|------------|
|  1 | セットアップと基礎 | 01, 02, 03 | 2～3 時間 | 初級 |
|  2 | AI ソリューション | 04 | 2～3 時間 | 中級 |
|  3 | オープンソース | 05 | 2～3 時間 | 中級 |
|  4 | 高度なモデル | 06 | 3～4 時間 | 上級 |
|  5 | AI エージェント | 05, 09 | 3～4 時間 | 上級 |
|  6 | エンタープライズツール | 06, 10 | 3～4 時間 | エキスパート |
|  7 | 直接 API 統合 | 07 | 2～3 時間 | 中級 |
|  8 | Windows 11 チャットアプリ | 08 | 3～4 時間 | 上級 |
|  9 | 高度なマルチエージェント | 09 | 4～5 時間 | エキスパート |
| 10 | ツールフレームワーク | 10 | 4～5 時間 | エキスパート |

## 主なリソース

**公式ドキュメント:**
- [Microsoft Foundry Local GitHub](https://github.com/microsoft/Foundry-Local) - ソースコードと公式サンプル
- [Azure AI Foundry ドキュメント](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/) - セットアップと使用方法の完全ガイド
- [Model Mondays シリーズ](https://aka.ms/model-mondays) - 毎週のモデル紹介とチュートリアル

**コミュニティとサポート:**
- [Foundry Local のディスカッション](https://github.com/microsoft/Foundry-Local/discussions) - コミュニティでの Q&A と機能のリクエスト
- [Microsoft AI Developer Community](https://techcommunity.microsoft.com/category/artificialintelligence) - 最新ニュースとベストプラクティス

## 学習成果

このモジュールを完了すると、次の能力を身につけることができます。

### 技術的な習熟
- <strong>デプロイと管理</strong>: 開発環境と本番環境における Foundry Local のインストール
- <strong>モデルの統合</strong>: Microsoft、Hugging Face、コミュニティの提供元による多様なモデルファミリーをシームレスに活用する
- <strong>アプリケーションの構築</strong>: 高度な機能と最適化を備えた、本番環境対応の AI アプリケーションを作成する
- <strong>エージェントの開発</strong>: グラウンディング、推論、ツール統合を備えた高度な AI エージェントを実装する

### 戦略的な理解
- <strong>アーキテクチャの選択</strong>: ローカルとクラウドのどちらにデプロイするかを、十分な情報に基づいて選択する
- <strong>パフォーマンスの最適化</strong>: さまざまなハードウェア構成で推論パフォーマンスを最適化する
- <strong>エンタープライズ規模への拡張</strong>: ローカルのプロトタイプからエンタープライズへのデプロイまで拡張できるアプリケーションを設計する
- <strong>プライバシーとセキュリティ</strong>: ローカル推論を用いたプライバシー保護型 AI ソリューションを実装する

### イノベーション能力
- <strong>迅速なプロトタイピング</strong>: 10 種類すべてのサンプルパターンを用いて、AI アプリケーションのコンセプトをすばやく構築し、テストする
- <strong>コミュニティとの連携</strong>: オープンソースモデルを活用し、エコシステムに貢献する
- <strong>高度なパターン</strong>: RAG、エージェント、ツール統合など、最先端の AI パターンを実装する
- <strong>フレームワークの習得</strong>: LangChain、Semantic Kernel、Chainlit、Electron とのエキスパートレベルの統合
- <strong>本番環境へのデプロイ</strong>: ローカルのプロトタイプからエンタープライズシステムまで、スケーラブルな AI ソリューションをデプロイする
- <strong>将来を見据えた開発</strong>: 新たな AI テクノロジとパターンに対応できるアプリケーションを構築する

## 始め方

1. <strong>環境のセットアップ</strong>: 推奨ハードウェアを備えた Windows 11 環境を用意する (「前提条件」を参照)
2. **Foundry Local のインストール**: 完全なインストールと設定については、セッション 1 に従う
3. **サンプル 01 を実行する**: 基本的な REST API 統合から始めて、セットアップを確認する
4. <strong>サンプルを順に進める</strong>: 包括的な習得のため、サンプル 01～10 を完了する

## 成功の指標

包括的な 10 個すべてのサンプルを通じて、進捗を確認しましょう。

### 基礎レベル (サンプル 01～03)
- [ ] Foundry Local を正常にインストールして設定する
- [ ] REST API 統合を完了する (サンプル 01)
- [ ] OpenAI SDK との互換性を実装する (サンプル 02)
- [ ] モデルの検出とベンチマークを実施する (サンプル 03)

### アプリケーションレベル (サンプル 04～06)
- [ ] 少なくとも 4 種類の異なるモデルファミリーをデプロイして実行する
- [ ] 実用的な RAG チャットアプリケーションを構築する (サンプル 04)
- [ ] マルチエージェントオーケストレーションシステムを作成する (サンプル 05)
- [ ] インテリジェントなモデルルーティングを実装する (サンプル 06)

### 高度な統合レベル (サンプル 07～10)
- [ ] 本番環境対応の API クライアントを構築する (サンプル 07)
- [ ] Windows 11 ネイティブチャットアプリケーションを開発する (サンプル 08)
- [ ] 高度なマルチエージェントシステムを実装する (サンプル 09)
- [ ] 包括的なツールフレームワークを作成する (サンプル 10)

### 習熟度の指標
- [ ] 10 個すべてのサンプルをエラーなく実行する
- [ ] 少なくとも 3 つのサンプルを特定のユースケースに合わせてカスタマイズする
- [ ] 本番環境に近い環境に 2 つ以上のサンプルをデプロイする
- [ ] サンプルコードの改善や拡張に貢献する
- [ ] Foundry Local のパターンを個人の/プロジェクトや業務上のプロジェクトに統合する

## クイックスタートガイド - 全 10 サンプル

### 環境のセットアップ (すべてのサンプルで必要)

```powershell
# 1. Clone and navigate to Module08
cd Module08

# 2. Create Python virtual environment
py -m venv .venv
.\.venv\Scripts\activate

# 3. Install base dependencies
pip install -r requirements.txt

# 4. Install Foundry Local (if not already installed)
winget install Microsoft.FoundryLocal

# 5. Verify Foundry Local and its catalog
foundry --version
foundry model ls
```

### コア基盤サンプル (01-06)

**サンプル 01: REST チャットのクイックスタート**
```powershell
# The SDK downloads/loads its catalog model and starts the optional HTTP service.
python samples/01/chat_quickstart.py
```

**サンプル 02: OpenAI SDK 統合**
```powershell
# Run SDK demo
python samples/02/sdk_quickstart.py
```

**サンプル 03: モデルの検出とベンチマーク**
```powershell
# Run comprehensive model testing
samples/03/list_and_bench.cmd

# Or run individual components
foundry model ls
foundry run qwen2.5-0.5b
python Workshop/samples/session03/benchmark_oss_models.py
```

**サンプル 04: Chainlit RAG アプリケーション**
```powershell
# Start RAG chat application
chainlit run samples/04/app.py -w
# Opens browser at http://localhost:<port>
```

**サンプル 05: マルチエージェントのオーケストレーション**
```powershell
# Run agent coordinator demo
python -m samples.05.agents.coordinator

# Run specific agent examples
python samples/05/examples/specialists_demo.py
```

**サンプル 06: モデルをツールとして使うルーター**
```powershell
# Optional catalog alias overrides
set GENERAL_MODEL=qwen3-0.6b
set CODE_MODEL=qwen2.5-0.5b

# Run intelligent router
python samples/06/router.py "Analyze this Python code for performance issues"
```

### 高度な統合サンプル (07-10)

**サンプル 07: 直接 API クライアント**
```powershell
# Navigate to sample directory
cd samples/07

# Install additional dependencies
pip install -r requirements.txt

# Run basic API examples
python examples/basic_usage.py

# Try streaming responses
python examples/streaming.py

# Test production patterns
python examples/production.py
```

**サンプル 08: Windows 11 チャットアプリケーション**
```powershell
# Navigate to sample directory
cd samples/08

# Install Node.js dependencies
npm install

# Start Electron application
npm start

# Or build for production
npm run build
```

**サンプル 09: 高度なマルチエージェントシステム**
```powershell
# Navigate to sample directory
cd samples/09

# Install agent system dependencies
pip install -r requirements.txt

# Run basic coordination example
python examples/basic_coordination.py

# Try complex workflow
python examples/complex_workflow.py

# Interactive agent demo
python examples/interactive_demo.py
```

**サンプル 10: Foundry Tools フレームワーク**
```powershell
# Navigate to sample directory
cd samples/10

# Install framework dependencies
pip install -r requirements.txt

# Run basic tools demo
python examples/basic_tools.py

# Start REST API server
python examples/rest_api_server.py
# API available at http://localhost:8080

# Try CLI application
python examples/cli_application.py --help

# Launch Jupyter notebook
jupyter notebook examples/jupyter_notebook.ipynb

# Test LangChain integration
python examples/langchain_demo.py
```

### よくある問題のトラブルシューティング

**Foundry Local の接続エラー**
```powershell
# Check service status
foundry model ls

# Restart if needed
foundry restart

# Verify endpoint accessibility
curl http://localhost:<port>/v1/models
```

<strong>モデルの読み込みに関する問題</strong>
```powershell
# Inspect catalog aliases with `foundry model ls`; Python SDK samples download
# and load their selected models through their catalog model handles.
```

<strong>依存関係に関する問題</strong>
```powershell
# Upgrade pip and reinstall
python -m pip install --upgrade pip
pip install -r requirements.txt --force-reinstall

# For Node.js samples
npm cache clean --force
npm install
```

## まとめ

このモジュールは、Microsoft のエンタープライズグレードのツールとオープンソースエコシステムの柔軟性および革新性を組み合わせた、エッジ AI 開発の最先端を体現しています。包括的な 10 個のサンプルを通じて Foundry Local を習得することで、AI アプリケーション開発の最前線に立つことができます。

**完全な学習パス:**
- <strong>基礎</strong> (サンプル 01～03): API 統合とモデル管理
- <strong>アプリケーション</strong> (サンプル 04～06): RAG、エージェント、インテリジェントなルーティング 
- <strong>上級</strong> (サンプル 07～10): 運用環境向けフレームワークとエンタープライズ統合

Azure OpenAI との統合については (セッション 2)、必要な環境変数と API バージョンの設定については、各サンプルの README ファイルを参照してください。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->