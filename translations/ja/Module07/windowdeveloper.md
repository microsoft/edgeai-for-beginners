# Windows Edge AI 開発ガイド

## はじめに

Windows Edge AI 開発へようこそ。このガイドでは、Microsoft の Windows AI Foundry プラットフォームを使用して、デバイス上の AI の力を活用するインテリジェントなアプリケーションを構築する方法を包括的に紹介します。Windows のハードウェアアクセラレーションを最大限に活用しながら、最先端の Edge AI 機能をアプリケーションに統合したい Windows 開発者向けに特化した内容です。

### Windows AI の利点

Windows AI Foundry は、CPU、GPU、NPU、およびハイブリッドクラウドアーキテクチャにわたって、モデルの選択や微調整から最適化、デプロイまで、AI 開発者のライフサイクル全体を支える、統合された信頼性と安全性の高いプラットフォームです。次の機能を提供することで、AI 開発を誰もが利用できるものにします。

- <strong>ハードウェア抽象化</strong>: AMD、Intel、NVIDIA、Qualcomm のシリコン全体にシームレスにデプロイ
- <strong>デバイス上のインテリジェンス</strong>: ローカルハードウェア上で完全に実行される、プライバシーを保護する AI
- <strong>最適化されたパフォーマンス</strong>: Windows のハードウェア構成向けに事前最適化されたモデル
- <strong>エンタープライズ対応</strong>: 本番環境水準のセキュリティとコンプライアンス機能

### Windows ML 
Windows Machine Learning (ML) を利用すると、C#、C++、Python の開発者は、ONNX Runtime を介して Windows PC 上で ONNX AI モデルをローカル実行できます。また、さまざまなハードウェアに応じて実行プロバイダーが自動的に管理されます (CPU、GPU、NPU). [ONNX Runtime](https://onnxruntime.ai/docs/) は、PyTorch、Tensorflow のモデルで使用できます/Keras、TFLite、scikit-learn などのフレームワークにも対応しています。


![WindowsML。ONNX モデルが Windows ML を経由し、NPU、GPU、CPU に到達する様子を示す図。](https://learn.microsoft.com/en-us/windows/ai/images/winml-diagram.png)

Windows ML は、Windows 全体で共有される ONNX Runtime のコピーに加え、実行プロバイダーを動的にダウンロードする機能を提供します (EP).

### Edge AI に Windows を選ぶ理由

<strong>幅広いハードウェアをサポート</strong>
Windows ML は、Windows エコシステム全体でハードウェアを自動的に最適化し、基盤となるシリコンアーキテクチャにかかわらず、AI アプリケーションが最適に動作するようにします。

**統合された AI ランタイム**
組み込みの Windows ML 推論エンジンにより、複雑なセットアップが不要になり、開発者はインフラストラクチャではなくアプリケーションロジックに集中できます。

**Copilot+ PC 向けに最適化**
専用のニューラル処理ユニットを搭載した次世代 Windows デバイス向けに特化して設計された API (NPU) 優れた電力あたり性能を実現します。

<strong>開発者エコシステム</strong>
Visual Studio との統合、充実したドキュメント、開発サイクルを加速するサンプルアプリケーションなど、豊富なツールを利用できます。

## 学習目標

この Windows Edge AI 開発ガイドを修了すると、Windows プラットフォームで本番環境に対応した AI アプリケーションを構築するために必要なスキルを習得できます。

### 中核となる技術スキル

**Windows AI Foundry の習得**
- Windows AI Foundry プラットフォームのアーキテクチャとコンポーネントを理解する
- Windows エコシステム内で AI 開発のライフサイクル全体を進める
- デバイス上の AI アプリケーションにセキュリティのベストプラクティスを実装する
- さまざまな Windows ハードウェア構成に合わせてアプリケーションを最適化する

**API 統合の専門知識**
- テキスト、ビジョン、マルチモーダルアプリケーション向けの Windows AI API を使いこなす
- テキスト生成と推論のために Phi Silica 言語モデルを統合する
- 組み込みの画像処理 API を使用してコンピュータービジョン機能をデプロイする
- LoRA を使用して事前トレーニング済みモデルをカスタマイズする (低ランク適応) 手法

**Foundry Local の実装**
- Foundry Local CLI を使用してオープンソース言語モデルを検索、評価、デプロイする
- ローカルデプロイに向けたモデルの最適化と量子化を理解する
- インターネット接続なしで動作するオフライン AI 機能を実装する
- 本番環境でモデルのライフサイクルと更新を管理する

**Windows ML のデプロイ**
- Windows ML を使用してカスタム ONNX モデルを Windows アプリケーションに組み込む
- CPU、GPU、NPU アーキテクチャ全体で自動ハードウェアアクセラレーションを活用する
- リソースを最適に利用したリアルタイム推論を実装する
- 多様な Windows デバイスカテゴリに対応するスケーラブルな AI アプリケーションを設計する

### アプリケーション開発スキル

**クロスプラットフォームの Windows 開発**
- .NET MAUI を使用して、Windows に広く展開できる AI 搭載アプリケーションを構築する
- Win32、UWP、プログレッシブ Web アプリケーションに AI 機能を統合する
- AI の処理状態に適応するレスポンシブな UI デザインを実装する
- 適切なユーザーエクスペリエンスのパターンで非同期 AI 操作を処理する

<strong>パフォーマンスの最適化</strong>
- さまざまなハードウェア構成における AI 推論のパフォーマンスをプロファイリングして最適化する
- 大規模言語モデル向けに効率的なメモリ管理を実装する
- 利用可能なハードウェア機能に応じて適切に機能を縮退させるアプリケーションを設計する
- 頻繁に使用される AI 操作にキャッシュ戦略を適用する

<strong>本番環境への対応</strong>
- 包括的なエラー処理とフォールバック機構を実装する
- AI アプリケーションのパフォーマンスに関するテレメトリと監視を設計する
- ローカル AI モデルの保存と実行にセキュリティのベストプラクティスを適用する
- エンタープライズアプリケーションとコンシューマーアプリケーションのデプロイ戦略を計画する

### ビジネスと戦略への理解

**AI アプリケーションのアーキテクチャ**
- ローカルとクラウドの AI 処理を最適に組み合わせるハイブリッドアーキテクチャを設計する
- モデルサイズ、精度、推論速度のトレードオフを評価する
- プライバシーを維持しつつインテリジェンスを実現するデータフローアーキテクチャを計画する
- ユーザーの需要に応じて拡張できる費用対効果の高い AI ソリューションを実装する

<strong>市場での位置付け</strong>
- Windows ネイティブ AI アプリケーションの競争優位性を理解する
- デバイス上の AI によって優れたユーザーエクスペリエンスを実現できるユースケースを特定する
- AI 強化型 Windows アプリケーションの市場投入戦略を策定する
- Windows エコシステムの利点を活用できるようにアプリケーションを位置付ける

## Windows App SDK AI サンプル

Windows App SDK には、複数のフレームワークやデプロイシナリオにわたる AI 統合を実演する包括的なサンプルが含まれています。これらのサンプルは、Windows AI 開発のパターンを理解するうえで重要な参考資料です。

### Windows AI Foundry サンプル

| サンプル | フレームワーク | 重点分野 | 主な機能 |
|--------|-----------|------------|-------------|
| [cs-winui](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsAIFoundry/cs-winui) | C# WinUI 3 | Windows AI API の統合 | Windows AI API、ARM64 最適化、パッケージ化されたデプロイを実演する完全な WinUI アプリ |

**主なテクノロジ:**
- Windows AI API
- WinUI 3 フレームワーク
- ARM64 プラットフォームの最適化
- Copilot+ PC との互換性
- パッケージ化されたアプリのデプロイ

**前提条件:**
- Copilot+ PC 推奨の Windows 11
- Visual Studio 2022
- ARM64 ビルド構成
- Windows App SDK 1.8.1 以降

### Windows ML サンプル

#### C++ サンプル

| サンプル | 種類 | 重点分野 | 主な機能 |
|--------|------|------------|-------------|
| [CppConsoleDesktop](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | コンソールアプリ | Windows ML の基本 | EP の検出、コマンドラインオプション、モデルのコンパイル |
| [CppConsoleDesktop.FrameworkDependent](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | コンソールアプリ | フレームワーク依存デプロイ | 共有ランタイム、より小さなデプロイフットプリント |
| [CppConsoleDesktop.SelfContained](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | コンソールアプリ | 自己完結型デプロイ | スタンドアロンデプロイ、ランタイム依存なし |
| [CppConsoleDll](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | DLL | ライブラリの使用 | 共有ライブラリでの WindowsML、メモリ管理 |
| [CppResnetBuildDemo](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | デモ | ResNet チュートリアル | モデル変換、EP コンパイル、Build 2025 チュートリアル |

#### C# サンプル

<strong>コンソールアプリケーション</strong>

| サンプル | 種類 | 重点分野 | 主な機能 |
|--------|------|------------|-------------|
| [CSharpConsoleDesktop](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs) | コンソールアプリ | C の基本# 統合 | 共有ヘルパーの使用、コマンドラインインターフェイス |
| [ResnetBuildDemoCS](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs) | デモ | ResNet チュートリアル | モデル変換、EP コンパイル、Build 2025 チュートリアル |

**GUI アプリケーション**

| サンプル | フレームワーク | 重点分野 | 主な機能 |
|--------|-----------|------------|-------------|
| [cs-wpf](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-wpf) | WPF | デスクトップ GUI | WPF インターフェイスを使った画像分類 |
| [cs-winforms](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-winforms) | Windows Forms | 従来型 GUI | Windows Forms を使った画像分類 |
| [cs-winui](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-winui) | WinUI 3 | モダン GUI | WinUI 3 インターフェイスを使った画像分類 |

#### Python サンプル

| サンプル | 言語 | 重点分野 | 主な機能 |
|--------|----------|------------|-------------|
| [SqueezeNetPython](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/python) | Python | 画像分類 | WinML Python バインディング、バッチ画像処理 |

### サンプルの前提条件

**システム要件:**
- バージョン 24H2 を実行する Windows 11 PC (ビルド 26100) 以降
- C++ および .NET ワークロードを含む Visual Studio 2022
- Windows App SDK 1.8.1 以降
- x64 および ARM64 デバイス上の Python サンプル向け Python 3.10～3.13

**Windows AI Foundry 固有の要件:**
- 最適なパフォーマンスを得るには Copilot+ PC を推奨
- Windows AI サンプル向け ARM64 ビルド構成
- パッケージ ID が必要 (パッケージ化されていないアプリはサポートされなくなりました)

### 一般的なサンプルのワークフロー

ほとんどの Windows ML サンプルは、次の標準的なパターンに従います。

1. <strong>環境を初期化する</strong> - ONNX Runtime 環境を作成する
2. <strong>実行プロバイダーを登録する</strong> - 利用可能なハードウェアアクセラレータを検出して登録する (CPU、GPU、NPU)
3. <strong>モデルを読み込む</strong> - ONNX モデルを読み込み、必要に応じて対象ハードウェア向けにコンパイルする
4. <strong>入力を前処理する</strong> - 画像/データをモデル入力形式に変換する
5. <strong>推論を実行する</strong> - モデルを実行して予測結果を取得する
6. <strong>結果を処理する</strong> - softmax を適用し、上位の予測結果を表示する

### 使用するモデルファイル

| モデル | 用途 | 同梱 | 備考 |
|-------|---------|----------|-------|
| SqueezeNet | 軽量な画像分類 | ✅ 同梱 | 事前トレーニング済みですぐに使用可能 |
| ResNet-50 | 高精度な画像分類 | ❌ 変換が必要 | 変換には [AI Toolkit](https://code.visualstudio.com/docs/intelligentapps/modelconversion) を使用 |

### ハードウェアサポート

すべてのサンプルで、利用可能なハードウェアが自動的に検出され、活用されます。
- **CPU** すべての Windows デバイスで広くサポート
- **GPU** 利用可能なグラフィックスハードウェアを自動的に検出して最適化
- **NPU** 対応デバイス上のニューラル処理ユニットを活用 (Copilot+ PC)

## Windows AI Foundry プラットフォームのコンポーネント

### 1. Windows AI API

Windows AI API は、デバイス上のモデルを利用したすぐに使える AI 機能を提供します。効率とパフォーマンスが最適化されており、Copilot+ PC デバイス上で最小限のセットアップで使用できます。

#### 主な API カテゴリ

**Phi Silica 言語モデル**
- テキスト生成と推論に対応する、小型ながら高性能な言語モデル
- 最小限の電力消費でリアルタイム推論を実行できるよう最適化
- LoRA 手法を使用したカスタム微調整をサポート
- Windows のセマンティック検索およびナレッジ検索との統合

**コンピュータービジョン API**
- **テキスト認識 (OCR)**: 画像から高精度でテキストを抽出
- <strong>画像の超解像</strong>: ローカル AI モデルを使用して画像を拡大
- <strong>画像のセグメンテーション</strong>: 画像内の特定のオブジェクトを識別して分離
- <strong>画像の説明</strong>: 視覚コンテンツの詳細なテキスト説明を生成
- <strong>オブジェクトの消去</strong>: AI によるインペインティングで画像から不要なオブジェクトを削除

<strong>マルチモーダル機能</strong>
- <strong>ビジョンと言語の統合</strong>: テキストと画像の理解を組み合わせる
- <strong>セマンティック検索</strong>: マルチメディアコンテンツ全体を対象とする自然言語クエリを実現
- <strong>ナレッジ検索</strong>: ローカルデータを活用したインテリジェントな検索エクスペリエンスを構築

### 2. Foundry Local

Foundry Local を使うと、開発者は Windows Silicon 上ですぐに使えるオープンソース言語モデルにすばやくアクセスでき、モデルの検索、テスト、対話、ローカルアプリケーションへのデプロイが可能になります。

#### Foundry Local のサンプルアプリケーション

この [Foundry Local リポジトリ](https://github.com/microsoft/Foundry-Local/tree/main/samples) には、複数のプログラミング言語やフレームワークに対応した包括的なサンプルが含まれており、さまざまな統合パターンとユースケースを紹介しています。

| サンプル | 言語/フレームワーク | 重点分野 | 主な機能 |
|--------|-------------------|------------|-------------|
| [dotNET/rag](https://github.com/microsoft/Foundry-Local/tree/main/samples/dotNET/rag) | C# / .NET | RAG の実装 | Semantic Kernel の統合、Qdrant ベクトルストア、JINA 埋め込み、ドキュメント取り込み、ストリーミングチャット |
| [electron/foundry-chat](https://github.com/microsoft/Foundry-Local/tree/main/samples/electron/foundry-chat) | JavaScript / Electron | デスクトップチャットアプリ | クロスプラットフォームチャット、ローカル/クラウドモデルの切り替え、OpenAI SDK の統合、リアルタイムストリーミング |
| [js/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/js/hello-foundry-local) | JavaScript / Node.js | 基本的な統合 | シンプルな SDK の使用、モデルの初期化、基本的なチャット機能 |
| [python/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/python/hello-foundry-local) | Python | 基本的な統合 | Python SDK の使用、ストリーミング応答、OpenAI 互換 API |
| [rust/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/rust/hello-foundry-local) | Rust | システム統合 | 低レベル SDK の使用、非同期操作、reqwest HTTP クライアント |

#### ユースケース別のサンプルカテゴリ

**RAG (検索拡張生成)**
- **dotNET/rag**: Semantic Kernel、Qdrant ベクトルデータベース、JINA 埋め込みを使用した完全な RAG 実装
- <strong>アーキテクチャ</strong>: ドキュメント取り込み → テキスト分割 → ベクトル埋め込み → 類似検索 → コンテキストを踏まえた応答
- <strong>テクノロジ</strong>: Microsoft.SemanticKernel、Qdrant.Client、BERT ONNX 埋め込み、ストリーミングチャット補完

<strong>デスクトップアプリケーション</strong>
- **electron/foundry-chat**: ローカルモデルの切り替えに対応した、本番環境対応のチャットアプリケーション/クラウドモデルの切り替え
- <strong>機能</strong>: モデルセレクター、ストリーミング応答、エラー処理、クロスプラットフォームデプロイ
- <strong>アーキテクチャ</strong>: Electron のメインプロセス、IPC 通信、安全な preload スクリプト

**SDK 統合の例**
- **JavaScript (Node.js)**: 基本的なモデル操作とストリーミング応答
- **Python**: 非同期ストリーミングによる OpenAI 互換 API の使用
- **Rust**: 非同期操作に向けた reqwest および tokio との低レベル統合

#### Foundry Local サンプルの前提条件

**システム要件:**
- Foundry Local がインストールされた Windows 11
- JavaScriptサンプル用Node.js v16以降/Electronサンプル
- Cサンプル用.NET 8.0以降# サンプル
- Pythonサンプル用Python 3.10以降
- Rustサンプル用Rust 1.70以降

**インストール:**
```powershell
# Install Foundry Local
winget install Microsoft.FoundryLocal

# Verify installation
foundry --version
foundry model list
```

#### サンプル固有のセットアップ

**dotNET RAGサンプル:**
```powershell
# Install required packages via NuGet
# Microsoft.SemanticKernel.Connectors.Onnx
# Microsoft.SemanticKernel.Connectors.Qdrant
# Qdrant.Client

# Start Qdrant vector database
docker run -p 6333:6333 qdrant/qdrant

# Run Jupyter notebook
jupyter notebook rag_foundrylocal_demo.ipynb
```

**Electronチャットサンプル:**
```powershell
# Set environment variables for cloud fallback
$env:YOUR_API_KEY="your-cloud-api-key"
$env:YOUR_ENDPOINT="your-cloud-endpoint"
$env:YOUR_MODEL_NAME="your-cloud-model"

# Install dependencies and run
npm install
npm start
```

**JavaScript/Python/Rustサンプル:**
```powershell
# Download model (confirmed Windows v2.5.0 small-chat alias)
foundry run qwen3-0.6b

# Run respective sample
node src/app.js          # JavaScript
python src/app.py        # Python
cargo run               # Rust
```

#### 主な機能

<strong>モデルカタログ</strong>
- 最適化済みオープンソースモデルの包括的なコレクション
- CPU、GPU、NPU向けに最適化されたモデルをすぐに導入可能
- Llama、Mistral、Phiなどの人気モデルファミリーや、特定分野向けモデルをサポート

**CLIとの連携**
- モデル管理とデプロイのためのコマンドラインインターフェイス
- 最適化と量子化のワークフローを自動化
- 一般的な開発環境やCIとの連携/CDパイプライン

<strong>ローカルデプロイ</strong>
- クラウドに依存しない完全オフライン動作
- カスタムモデル形式と構成をサポート
- ハードウェアを自動最適化する効率的なモデルサービング

### 3. Windows ML

Windows MLは、Windowsの中核となるAIプラットフォームおよび統合推論ランタイムとして機能し、幅広いWindowsハードウェア環境全体にカスタムモデルを効率的にデプロイできます。

#### アーキテクチャ上の利点

<strong>幅広いハードウェアのサポート</strong>
- AMD、Intel、NVIDIA、Qualcommのシリコン向けに自動最適化
- CPU、GPU、NPUでの実行をサポートし、実行先を透過的に切り替え
- プラットフォーム固有の最適化作業を不要にするハードウェア抽象化

<strong>モデルの柔軟性</strong>
- ONNXモデル形式をサポートし、一般的なフレームワークから自動変換
- 本番環境レベルのパフォーマンスを備えたカスタムモデルのデプロイ
- 既存のWindowsアプリケーションアーキテクチャとの連携

<strong>エンタープライズとの連携</strong>
- Windowsのセキュリティおよびコンプライアンスフレームワークに対応
- エンタープライズ向けデプロイおよび管理ツールをサポート
- Windowsのデバイス管理および監視システムとの連携

## 開発ワークフロー

### フェーズ1：環境のセットアップとツールの構成

<strong>開発環境の準備</strong>
1. C++および.NETワークロードを含めてVisual Studio 2022をインストールする
2. Windows App SDK 1.8.1以降をインストールする
3. Windows AI Foundry CLIツールを構成する
4. Visual Studio Code用AI Toolkit拡張機能をセットアップする
5. パフォーマンスのプロファイリングおよび監視ツールを導入する
6. Copilot+ PC向けに最適化するため、ARM64ビルド構成を確実に設定する

<strong>サンプルリポジトリのセットアップ</strong>
1. 次のリポジトリをクローンします： [Windows App SDK Samplesリポジトリ](https://github.com/microsoft/WindowsAppSDK-Samples)
2. 次の場所に移動します： `Samples/WindowsAIFoundry/cs-winui` Windows AI APIのサンプル
3. 次の場所に移動します： `Samples/WindowsML` Windows MLの包括的なサンプル
4. 次を確認します： [ビルド要件](https://learn.microsoft.com/windows/apps/windows-app-sdk/system-requirements) 対象プラットフォームの

**AI Dev Galleryの探索**
- サンプルアプリケーションとリファレンス実装を確認する
- インタラクティブなデモでWindows AI APIを試す
- ベストプラクティスやパターンを理解するため、ソースコードを確認する
- 具体的なユースケースに関連するサンプルを特定する

### フェーズ2：モデルの選定と統合

<strong>要件分析</strong>
- AI機能の機能要件を定義する
- パフォーマンスの制約と最適化目標を設定する
- プライバシーとセキュリティの要件を評価する
- デプロイアーキテクチャとスケーリング戦略を計画する

<strong>モデルの評価</strong>
- Foundry Localを使って、ユースケースに合ったオープンソースモデルをテストする
- カスタムモデルの要件に対してWindows AI APIをベンチマークする
- モデルサイズ、精度、推論速度のトレードオフを評価する
- 選択したモデルで統合方法のプロトタイプを作成する

### フェーズ3：アプリケーション開発

<strong>中核機能の統合</strong>
- 適切なエラー処理を行いながらWindows AI APIとの連携を実装する
- AI処理のワークフローに対応したユーザーインターフェイスを設計する
- モデル推論のキャッシュおよび最適化戦略を実装する
- AI処理のパフォーマンスを計測するテレメトリと監視機能を追加する

<strong>テストと検証</strong>
- さまざまなWindowsハードウェア構成でアプリケーションをテストする
- さまざまな負荷条件でパフォーマンス指標を検証する
- AI機能の信頼性を確保する自動テストを実装する
- AI機能を活用したユーザー体験テストを実施する

### フェーズ4：最適化とデプロイ

<strong>パフォーマンスの最適化</strong>
- 対象となるさまざまなハードウェア構成でアプリケーションのパフォーマンスをプロファイリングする
- メモリ使用量とモデル読み込みの方法を最適化する
- 利用可能なハードウェア機能に応じた適応的な動作を実装する
- さまざまなパフォーマンス状況に合わせてユーザー体験を微調整する

<strong>本番環境へのデプロイ</strong>
- 適切なAIモデル依存関係とともにアプリケーションをパッケージ化する
- モデルとアプリケーションロジックの更新機構を実装する
- 本番環境の監視と分析を構成する
- エンタープライズおよび一般消費者向けの展開戦略を計画する

## 実践的な実装例

### 例1：インテリジェントな文書処理アプリケーション

複数のAI機能を使って文書を処理するWindowsアプリケーションを構築します：

**使用するテクノロジ:**
- 文書の要約と質問応答にPhi Silicaを使用
- スキャンした文書からテキストを抽出するOCR API
- グラフや図を分析する画像説明API
- 文書分類用のカスタムONNXモデル

**実装方法:**
- 交換可能なAIコンポーネントを備えたモジュール式アーキテクチャを設計する
- 大量の文書を非同期で処理する
- 長時間実行される処理に進行状況インジケーターとキャンセル機能を追加する
- 機密文書の処理をオフラインで行えるようにする

### 例2：小売在庫管理システム

小売アプリケーション向けのAI搭載在庫システムを作成します：

**使用するテクノロジ:**
- 商品識別のための画像セグメンテーション
- ブランドとカテゴリの分類に使うカスタムビジョンモデル
- 小売業界に特化した言語モデルをFoundry Localでデプロイ
- 既存のPOSおよび在庫システムとの連携

**実装方法:**
- リアルタイムの商品スキャン用にカメラ連携を構築する
- バーコードと画像による商品認識を実装する
- ローカル言語モデルを使った自然言語による在庫照会を追加する
- 複数店舗への展開に対応するスケーラブルなアーキテクチャを設計する

### 例3：医療文書作成アシスタント

プライバシーを保護する医療文書作成ツールを開発します：

**使用するテクノロジ:**
- 診療記録の作成と臨床意思決定支援にPhi Silicaを使用
- 手書きの医療記録をデジタル化するOCR
- Windows ML経由でデプロイするカスタム医療言語モデル
- 医療知識の検索に使うローカルベクトルストレージ

**実装方法:**
- 患者のプライバシー保護のため、完全オフライン動作を確保する
- 医療用語の検証と候補提示を実装する
- 規制遵守のための監査ログを追加する
- 既存の電子カルテシステムとの連携を設計する

## パフォーマンス最適化戦略

### ハードウェアを考慮した開発

**NPUの最適化**
- Copilot+ PCのNPU機能を活用するアプリケーションを設計する
- GPUへのスムーズなフォールバックを実装する/NPUを搭載していないデバイスではCPUにフォールバックする
- NPU固有のアクセラレーションに合わせてモデル形式を最適化する
- NPUの使用率と熱特性を監視する

<strong>メモリ管理</strong>
- 効率的なモデル読み込みおよびキャッシュ戦略を実装する
- 大規模モデルにはメモリマッピングを利用し、起動時間を短縮する
- リソースが限られたデバイス向けにメモリ使用量を抑えたアプリケーションを設計する
- メモリ最適化のためにモデルを量子化する

<strong>バッテリー効率</strong>
- 消費電力を最小限に抑えるようAI処理を最適化する
- バッテリー状態に応じた適応的な処理を実装する
- 継続的なAI処理に向けて効率的なバックグラウンド処理を設計する
- 電力プロファイリングツールを使ってエネルギー使用量を最適化する

### スケーラビリティに関する考慮事項

<strong>マルチスレッド</strong>
- 並行処理に対応するスレッドセーフなAI処理を設計する
- 利用可能なコア全体に効率よく作業を分配する
- async/awaitパターンを使ってAI処理をノンブロッキングにする
- ハードウェア構成に応じたスレッドプールの最適化を計画する

<strong>キャッシュ戦略</strong>
- 頻繁に使用するAI処理に対してインテリジェントなキャッシュを実装する
- モデル更新時のキャッシュ無効化戦略を設計する
- コストの高い前処理には永続キャッシュを使用する
- 複数ユーザーのシナリオ向けに分散キャッシュを実装する

## セキュリティとプライバシーのベストプラクティス

### データ保護

<strong>ローカル処理</strong>
- 機密データがデバイス外に出ないようにする
- AIモデルと一時データ用のセキュアなストレージを実装する
- アプリケーションのサンドボックス化にWindowsのセキュリティ機能を使用する
- 保存済みモデルと中間処理結果を暗号化する

<strong>モデルのセキュリティ</strong>
- 読み込みと実行の前にモデルの整合性を検証する
- セキュアなモデル更新機構を実装する
- 改ざんを防ぐため、署名付きモデルを使用する
- モデルファイルと構成にアクセス制御を適用する

### コンプライアンスに関する考慮事項

<strong>規制への準拠</strong>
- GDPR、HIPAA、その他の規制要件を満たすアプリケーションを設計する
- AIの意思決定プロセスに対する監査ログを実装する
- AIが生成した結果の透明性を高める機能を提供する
- AIによるデータ処理をユーザーが制御できるようにする

<strong>エンタープライズセキュリティ</strong>
- Windowsのエンタープライズセキュリティポリシーと連携する
- エンタープライズ管理ツールによる管理対象デプロイをサポートする
- AI機能にロールベースのアクセス制御を実装する
- AI機能の管理者向け制御機能を提供する

## トラブルシューティングとデバッグ

### よくある開発上の課題

<strong>ビルド構成の問題</strong>
- Windows AI APIサンプルのプラットフォーム構成がARM64であることを確認する
- Windows App SDKのバージョン互換性を確認する (1.8.1以降が必要)
- パッケージIDが適切に構成されていることを確認する (Windows AI APIには必須)
- ビルドツールが対象のフレームワークバージョンをサポートしていることを確認する

<strong>モデル読み込みの問題</strong>
- ONNXモデルがWindows MLと互換性があることを確認する
- モデルファイルの整合性と形式要件を確認する
- 特定モデルのハードウェア要件を確認する
- モデル読み込み時のメモリ割り当ての問題をデバッグする
- ハードウェアアクセラレーション用の実行プロバイダーが登録されていることを確認する

<strong>デプロイモードに関する考慮事項</strong>
- <strong>自己完結型モード</strong>: 完全にサポートされますが、デプロイサイズは大きくなります
- <strong>フレームワーク依存モード</strong>: サイズは小さくなりますが、共有ランタイムが必要です
- <strong>パッケージ化されていないアプリケーション</strong>: Windows AI APIではサポートされなくなりました
- 次を使用してください： `dotnet run -p:Platform=ARM64 -p:SelfContained=true` 自己完結型ARM64デプロイ用

<strong>パフォーマンスの問題</strong>
- さまざまなハードウェア構成でアプリケーションのパフォーマンスをプロファイリングする
- AI処理パイプラインのボトルネックを特定する
- データの前処理および後処理を最適化する
- パフォーマンスの監視とアラートを実装する

<strong>統合時の問題</strong>
- 適切なエラー処理を行い、API統合の問題をデバッグする
- 入力データ形式と前処理要件を検証する
- エッジケースとエラー条件を十分にテストする
- 本番環境の問題をデバッグするため、包括的なログ機能を実装する

### デバッグツールと手法

**Visual Studioとの連携**
- AI Toolkitデバッガーを使ってモデル実行を分析する
- AI処理のパフォーマンスプロファイリングを実装する
- 適切な例外処理を行い、非同期AI処理をデバッグする
- 最適化にはメモリプロファイリングツールを使用する

**Windows AI Foundryツール**
- モデルのテストと検証にFoundry Local CLIを活用する
- 統合の検証にはWindows AI APIテストツールを使用する
- AI処理の監視用にカスタムログを実装する
- AI機能の信頼性を確保する自動テストを作成する

## アプリケーションを将来に備える

### 新興テクノロジ

<strong>次世代ハードウェア</strong>
- 将来のNPU機能を活用するアプリケーションを設計する
- モデルサイズと複雑さの増大を見越して計画する
- 進化するハードウェアに対応する適応型アーキテクチャを実装する
- 将来の互換性を考慮し、量子コンピューティングに対応可能なアルゴリズムを検討する

**高度なAI機能**
- より多くのデータ形式に対応するマルチモーダルAIの統合に備える
- 複数デバイス間でリアルタイムに連携するAIを計画する
- 連合学習機能を念頭に設計する
- エッジとクラウドを組み合わせたハイブリッドインテリジェンスのアーキテクチャを検討する

### 継続的な学習と適応

<strong>モデルの更新</strong>
- シームレスなモデル更新機構を実装する
- モデル機能の向上に適応するアプリケーションを設計する
- 既存モデルとの後方互換性を計画する
- A/Bテストを実施してモデルのパフォーマンスを評価する

<strong>機能の進化</strong>
- 新しいAI機能に対応できるモジュール式アーキテクチャを設計する
- 新たなWindows AI APIとの連携を計画する
- 段階的な機能展開に向けて機能フラグを実装する
- 強化されたAI機能に適応するユーザーインターフェイスを設計する

## まとめ

Windows Edge AI開発は、強力なAI機能と、堅牢で安全かつスケーラブルなWindowsプラットフォームの融合を実現します。Windows AI Foundryエコシステムを習得することで、開発者は最高水準のプライバシー、セキュリティ、パフォーマンスを維持しながら、優れたユーザー体験を提供するインテリジェントなアプリケーションを作成できます。

Windows AI API、Foundry Local、Windows MLの組み合わせは、次世代のインテリジェントなWindowsアプリケーションを構築するための比類ない基盤となります。AIが進化し続けるなか、Windowsプラットフォームなら、多様なWindowsハードウェア環境にわたる互換性とパフォーマンスを維持しつつ、新たなテクノロジに合わせてアプリケーションを拡張できます。

一般消費者向けアプリケーション、エンタープライズソリューション、特定業界向けツールのいずれを構築する場合でも、Windows Edge AI開発を活用すれば、最新のWindowsデバイスの可能性を最大限に引き出す、インテリジェントで応答性に優れ、深く統合されたエクスペリエンスを作成できます。

## その他のリソース

### ドキュメントと学習資料
- [Windows AI Foundryドキュメント](https://learn.microsoft.com/windows/ai/)
- [Windows AI APIリファレンス](https://learn.microsoft.com/windows/ai/apis/)
- [Windows AI APIを使用したアプリの構築を始める](https://learn.microsoft.com/windows/ai/apis/model-setup)
- [Foundry Local入門](https://learn.microsoft.com/windows/ai/foundry-local/get-started/)
- [Windows MLの概要](https://learn.microsoft.com/windows/ai/new-windows-ml/overview/)
- [Windows App SDKのシステム要件](https://docs.microsoft.com/windows/apps/windows-app-sdk/system-requirements)
- [Windows App SDK開発環境のセットアップ](https://docs.microsoft.com/windows/apps/windows-app-sdk/set-up-your-development-environment)
- 

### サンプルリポジトリとコード
- [Windows App SDK Samples - Windows AI Foundry](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsAIFoundry)
- [Windows App SDK Samples - Windows ML](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML)
- [ONNX Runtime推論のサンプル](https://github.com/microsoft/onnxruntime-inference-examples)
- [Windows App SDK Samplesリポジトリ](https://github.com/microsoft/WindowsAppSDK-Samples)

### 開発ツール
- [Visual Studio Code用AI Toolkit](https://learn.microsoft.com/windows/ai/toolkit/)
- [AI Dev Gallery](https://learn.microsoft.com/windows/ai/ai-dev-gallery/)
- [Windows AIサンプル](https://learn.microsoft.com/windows/ai/samples/)
- [モデル変換ツール](https://code.visualstudio.com/docs/intelligentapps/modelconversion)

### テクニカルサポート
- [Windows MLドキュメント](https://learn.microsoft.com/windows/ai/new-windows-ml/overview)
- [ONNX Runtimeドキュメント](https://onnxruntime.ai/docs/)
- [Windows App SDKドキュメント](https://docs.microsoft.com/windows/apps/windows-app-sdk/)
- [問題を報告 - Windows App SDK Samples](https://github.com/microsoft/WindowsAppSDK-Samples/issues)

### コミュニティとサポート
- [Windows開発者コミュニティ](https://developer.microsoft.com/en-us/windows/)
- [Windows AI Foundryブログ](https://blogs.windows.com/windowsdeveloper/)
- [Microsoft Learn AIトレーニング](https://learn.microsoft.com/training/browse/?products=windows&subjects=artificial-intelligence)

---

*このガイドは、急速に進歩するWindows AIエコシステムとともに進化することを目的としています。定期的な更新により、最新のプラットフォーム機能と開発のベストプラクティスに沿った内容を維持します.*

[08. Microsoft Foundry Localを実践する - 開発者向け完全ツールキット](../Module08/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->