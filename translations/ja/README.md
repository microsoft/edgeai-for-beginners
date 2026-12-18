# 初心者向けEdgeAI 


![コースのカバー画像](../../translated_images/ja/cover.eb18d1b9605d754b.webp)

[![GitHubのコントリビューター](https://img.shields.io/github/contributors/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/graphs/contributors)
[![GitHubのイシュー](https://img.shields.io/github/issues/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/issues)
[![GitHubのプルリクエスト](https://img.shields.io/github/issues-pr/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/pulls)
[![プルリクエスト歓迎](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)

[![GitHubのフォーク](https://img.shields.io/github/forks/microsoft/edgeai-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/edgeai-for-beginners/fork)


[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

これらのリソースを使い始めるには、次の手順に従ってください:

1. <strong>リポジトリをフォークする</strong>: クリックして [![GitHubのフォーク](https://img.shields.io/github/forks/microsoft/edgeai-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/edgeai-for-beginners/fork)
2. <strong>リポジトリをクローンする</strong>:   `git clone https://github.com/microsoft/edgeai-for-beginners.git`
3. [**Azure AI Foundry Discordに参加して、専門家や開発者仲間と交流しましょう**](https://discord.com/invite/ByRwuEEgH4)


### 🌐 多言語対応

#### 翻訳の管理: [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[アラビア語](../ar/README.md) | [ベンガル語](../bn/README.md) | [ブルガリア語](../bg/README.md) | [ビルマ語 (ミャンマー)](../my/README.md) | [中国語 (簡体字)](../zh-CN/README.md) | [中国語 (繁体字（香港）)](../zh-HK/README.md) | [中国語 (繁体字（マカオ）)](../zh-MO/README.md) | [中国語 (繁体字（台湾）)](../zh-TW/README.md) | [クロアチア語](../hr/README.md) | [チェコ語](../cs/README.md) | [デンマーク語](../da/README.md) | [オランダ語](../nl/README.md) | [エストニア語](../et/README.md) | [フィンランド語](../fi/README.md) | [フランス語](../fr/README.md) | [ドイツ語](../de/README.md) | [ギリシャ語](../el/README.md) | [ヘブライ語](../he/README.md) | [ヒンディー語](../hi/README.md) | [ハンガリー語](../hu/README.md) | [インドネシア語](../id/README.md) | [イタリア語](../it/README.md) | [日本語](./README.md) | [カンナダ語](../kn/README.md) | [クメール語](../km/README.md) | [韓国語](../ko/README.md) | [リトアニア語](../lt/README.md) | [マレー語](../ms/README.md) | [マラヤーラム語](../ml/README.md) | [マラーティー語](../mr/README.md) | [ネパール語](../ne/README.md) | [ナイジェリア・ピジン語](../pcm/README.md) | [ノルウェー語](../no/README.md) | [ペルシャ語 (ファルシー語)](../fa/README.md) | [ポーランド語](../pl/README.md) | [ポルトガル語 (ブラジル)](../pt-BR/README.md) | [ポルトガル語 (ポルトガル)](../pt-PT/README.md) | [パンジャーブ語 (グルムキー文字)](../pa/README.md) | [ルーマニア語](../ro/README.md) | [ロシア語](../ru/README.md) | [セルビア語 (キリル文字)](../sr/README.md) | [スロバキア語](../sk/README.md) | [スロベニア語](../sl/README.md) | [スペイン語](../es/README.md) | [スワヒリ語](../sw/README.md) | [スウェーデン語](../sv/README.md) | [タガログ語 (フィリピン語)](../tl/README.md) | [タミル語](../ta/README.md) | [テルグ語](../te/README.md) | [タイ語](../th/README.md) | [トルコ語](../tr/README.md) | [ウクライナ語](../uk/README.md) | [ウルドゥー語](../ur/README.md) | [ベトナム語](../vi/README.md)

> **ローカル環境にクローンする場合?**
>
> このリポジトリには50以上の言語への翻訳が含まれているため、ダウンロードサイズが大幅に増加します。翻訳を除外してクローンするには、スパースチェックアウトを使用します:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/edgeai-for-beginners.git
> cd edgeai-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/edgeai-for-beginners.git
> cd edgeai-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> これにより、ダウンロード時間を大幅に短縮しながら、コースの受講に必要なものをすべて取得できます。
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

**対応しているその他の翻訳言語については、 [こちら](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md)**
## はじめに

ようこそ、 **初心者向けEdgeAIへ** — エッジ人工知能の変革的な世界を包括的に学ぶコースです。このコースでは、強力なAI機能とエッジデバイスでの実用的な導入との隔たりを埋め、データが生成され意思決定が必要とされる場所で、AIの可能性を直接活用できるようにします。

### 習得できる内容

基礎概念から本番環境に対応した実装まで、次の内容を学びます:
- **小規模言語モデル (SLM)** エッジへの展開に最適化
- <strong>ハードウェアを考慮した最適化</strong> 多様なプラットフォームに対応
- <strong>リアルタイム推論</strong> プライバシー保護機能を備えた
- <strong>本番環境への展開</strong> エンタープライズアプリケーション向けの戦略

### エッジAIが重要な理由

エッジAIは、現代の重要な課題に対応するパラダイムシフトです:
- <strong>プライバシーとセキュリティ</strong>: 機密データをクラウドに公開せず、ローカルで処理
- <strong>リアルタイム性能</strong>: 時間制約の厳しいアプリケーションでネットワーク遅延を排除
- <strong>コスト効率</strong>: 帯域幅とクラウドコンピューティングの費用を削減
- <strong>回復力のある運用</strong>: ネットワーク障害時も機能を維持
- <strong>規制への準拠</strong>: データ主権の要件に対応

### エッジAI

エッジAIとは、推論にクラウドリソースを使わず、データが生成される場所の近くにあるハードウェア上でAIアルゴリズムや言語モデルをローカルに実行することです。遅延を減らし、プライバシーを強化し、リアルタイムの意思決定を可能にします。

### 基本原則:
- <strong>デバイス上での推論</strong>: AIモデルをエッジデバイス上で実行 (スマートフォン、ルーター、マイクロコントローラー、産業用PC)
- <strong>オフライン機能</strong>: インターネットへの常時接続がなくても動作
- <strong>低遅延</strong>: リアルタイムシステムに適した即時応答
- <strong>データ主権</strong>: 機密データをローカルに保持し、セキュリティとコンプライアンスを強化

### 小規模言語モデル (SLM)

Phi-4、Mistral-7B、GemmaなどのSLMは、大規模LLMをエッジ向けに最適化したモデルです。次の点を考慮して学習または蒸留されています:
- <strong>メモリ使用量の削減</strong>: エッジデバイスの限られたメモリを効率的に利用
- <strong>計算負荷の軽減</strong>: CPUおよびエッジGPUでの性能を最適化
- <strong>起動時間の短縮</strong>: 応答性の高いアプリケーションのための迅速な初期化

これにより、次のような制約がある環境でも、高度なNLP機能を利用できます:
- <strong>組み込みシステム</strong>: IoTデバイスや産業用コントローラー
- <strong>モバイルデバイス</strong>: オフライン機能を備えたスマートフォンやタブレット
- **IoTデバイス**: リソースが限られたセンサーやスマートデバイス
- <strong>エッジサーバー</strong>: GPUリソースが限られたローカル処理ユニット
- <strong>パーソナルコンピューター</strong>: デスクトップやノートPCへの展開シナリオ

## コースのモジュールとナビゲーション

| モジュール | トピック | 重点分野 | 主な内容 | レベル | 所要時間 |
|--------|-------|------------|-------------|--------|----------|
| [📖 00 ](./introduction.md) | [EdgeAI入門](./introduction.md) | 基礎と背景 | EdgeAIの概要 • 業界での応用 • SLM入門 • 学習目標 | 初級 | 1～2時間 |
| [📚 01](../../Module01) | [EdgeAIの基礎](./Module01/README.md) | クラウドAIとエッジAIの比較 | EdgeAIの基礎 • 実世界の事例 • 実装ガイド • エッジへの展開 | 初級 | 3～4時間 |
| [🧠 02](../../Module02) | [SLMモデルの基礎](./Module02/README.md) | モデルファミリーとアーキテクチャ | Phiファミリー • Qwenファミリー • Gemmaファミリー • BitNET • μModel • Phi-Silica | 初級 | 4～5時間 |
| [🚀 03](../../Module03) | [SLMの展開演習](./Module03/README.md) | ローカルおよびクラウドへの展開 | 発展的な学習 • ローカル環境 • クラウドへの展開 | 中級 | 4～5時間 |
| [⚙️ 04](../../Module04) | [モデル最適化ツールキット](./Module04/README.md) | クロスプラットフォーム最適化 | はじめに • Llama.cpp • Microsoft Olive • OpenVINO • Apple MLX • ワークフローの統合 | 中級 | 5～6時間 |
| [🔧 05](../../Module05) | [SLMOpsの本番運用](./Module05/README.md) | 本番運用 | SLMOps入門 • モデル蒸留 • ファインチューニング • 本番環境への展開 | 上級 | 5～6時間 |
| [🤖 06](../../Module06) | [AIエージェントと関数呼び出し](./Module06/README.md) | エージェントフレームワークとMCP | エージェント入門 • 関数呼び出し • Model Context Protocol | 上級 | 4～5時間 |
| [💻 07](../../Module07) | [プラットフォームへの実装](./Module07/README.md) | クロスプラットフォームのサンプル | AI Toolkit • Foundry Local • Windows開発 | 上級 | 3～4時間 |
| [🏭 08](../../Module08) | [Foundry Localツールキット](./Module08/README.md) | 本番環境に対応したサンプル | サンプルアプリケーション (詳細は以下を参照) | エキスパート | セクションごとの目安を参照 |

### 🏭 **モジュール08: サンプルアプリケーション**

- [01: REST Chatクイックスタート](./Module08/samples/01/README.md)
- [02: OpenAI SDKとの統合](./Module08/samples/02/README.md)
- [03: モデルの検出とベンチマーク](./Module08/samples/03/README.md)
- [04: Chainlit RAGアプリケーション](./Module08/samples/04/README.md)
- [05: マルチエージェントのオーケストレーション](./Module08/samples/05/README.md)
- [06: Models-as-Toolsルーター](./Module08/samples/06/README.md)
- [07: 直接APIクライアント](./Module08/samples/07/README.md)
- [08: Windows 11チャットアプリ](./Module08/samples/08/README.md)
- [09: 高度なマルチエージェントシステム](./Module08/samples/09/README.md)
- [10: Foundry Toolsフレームワーク](./Module08/samples/10/README.md)

### 🎓 **ワークショップ: 実践的な学習パス**

本番環境に対応した実装を含む、包括的な実践ワークショップの教材:

- **[ワークショップガイド](./Workshop/Readme.md)** - 学習目標、成果、リソースの利用方法を網羅
- **Pythonサンプル** (6セッション) - ベストプラクティス、エラー処理、包括的なドキュメントを加えて更新
- **Jupyterノートブック** (8つのインタラクティブなノートブック) - ベンチマークと性能監視を含むステップごとのチュートリアル
- <strong>セッションガイド</strong> - 各ワークショップセッションの詳細なMarkdownガイド
- <strong>検証ツール</strong> - コード品質の検証とスモークテストの実行に使用するスクリプト

**作成するもの:**
- ストリーミングに対応したローカルAIチャットアプリケーション
- 品質評価機能付きRAGパイプライン (RAGAS)
- 複数モデルのベンチマークおよび比較ツール
- マルチエージェントのオーケストレーションシステム
- タスクに応じた選択によるインテリジェントなモデルルーティング

### 🎙️ **エージェント構築ワークショップ: 実践編 - AI Podcast Studio**

AIを活用したポッドキャスト制作パイプラインをゼロから構築! この没入型ワークショップでは、アイデアをプロ品質のポッドキャストエピソードに変換する、完全なマルチエージェントシステムの作成方法を学びます。

**[🎬 AI Podcast Studioワークショップを始める](./WorkshopForAgentic/README.md)**

<strong>あなたのミッション</strong>: 自分で構築するAIエージェントだけで動くテクノロジーポッドキャスト「Future Bytes」を立ち上げましょう。クラウドへの依存もAPI費用も不要。すべてがあなたのマシン上でローカルに動作します。

**このワークショップの特徴:**
- **🤖 本格的なマルチエージェントのオーケストレーション** - 調査、執筆、音声制作を行う専門AIエージェントを構築
- **🎯 完全な制作パイプライン** - トピックの選定から最終的なポッドキャスト音声の出力まで
- **💻 100%ローカルで展開** - Ollamaとローカルモデルを使用 (Qwen-3-8B) 完全なプライバシーと制御を実現
- **🎤 音声合成の統合** - スクリプトを自然な複数話者の会話に変換
- **✋ 人間参加型ワークフロー** - 自動化を維持しながら、承認ゲートで品質を確保

**3幕構成の学習の旅:**

| 幕 | 重点項目 | 主なスキル | 所要時間 |
|-----|-------|------------|----------|
| **[第1幕：AIアシスタントに出会う](./WorkshopForAgentic/md/01.BuildAIAgentWithSLM.md)** | 最初のAIエージェントを構築 | ツール統合 • Web検索 • 問題解決 • エージェント推論 | 2～3時間 |
| **[第2幕：本番チームを編成する](./WorkshopForAgentic/md/02.AIAgentOrchestrationAndWorkflows.md)** | 複数のエージェントをオーケストレーション | チーム連携 • 承認ワークフロー • DevUIインターフェイス • 人間による監督 | 3～4時間 |
| **[第3幕：ポッドキャストに命を吹き込む](./WorkshopForAgentic/md/03.Multi-SpeakerPodcastGenerationWithVibeVoice.md)** | ポッドキャスト音声を生成 | テキスト読み上げ • 複数話者の音声合成 • 長尺音声 • 完全自動化 | 2～3時間 |

**使用技術:**
- **Microsoft Agent Framework** - マルチエージェントのオーケストレーションと連携
- **Ollama** - ローカルAIモデルの実行環境 (クラウド不要)
- **Qwen-3-8B** - エージェントタスク向けに最適化されたオープンソース言語モデル
- **音声合成API** - ポッドキャスト生成のための自然な音声合成

**ハードウェアのサポート:**
- ✅ **CPUモード** - 最新のコンピューターであれば動作 (RAMは8GB以上を推奨)
- 🚀 **GPUアクセラレーション** - NVIDIA GPUで推論を大幅に高速化/AMD GPU
- ⚡ **NPUサポート** - 次世代のニューラル処理ユニットによる高速化

**こんな方に最適:**
- マルチエージェントAIシステムを学ぶ開発者
- AIによる自動化やワークフローに関心のある方
- AIを活用した制作を試してみたいコンテンツクリエイター
- 実践的なAIオーケストレーションパターンを学ぶ学生

<strong>構築を始める</strong>: [🎙️ AIポッドキャストスタジオワークショップ →](./WorkshopForAgentic/README.md)

### 📊 <strong>学習パスの概要</strong>
- <strong>初級パス</strong>: モジュール01～02。Edge AIの基礎とSLMモデルファミリーを扱います
- <strong>中級パス</strong>: モジュール03～04。ローカルおよびクラウドへのデプロイとモデル最適化を扱います
- <strong>上級パス</strong>: モジュール05～07。SLMOps、AIエージェント、プラットフォームの実装を扱います
- <strong>エキスパートパス</strong>: モジュール08。Foundry Localのサンプルを10個用意しています

## 構築するもの

### 🎯 中核となる能力
- **Edge AIアーキテクチャ**: ローカルファーストのAIシステムをクラウドと統合して設計する
- <strong>モデルの最適化</strong>: エッジへのデプロイに向けてモデルを量子化・圧縮し、対象デバイスで品質とパフォーマンスを測定する
- <strong>マルチプラットフォームへのデプロイ</strong>: Windows、モバイル、組み込み、クラウドとエッジのハイブリッドシステム
- <strong>本番運用</strong>: 本番環境におけるエッジAIの監視、スケーリング、保守

### 🏗️ 実践プロジェクト
- **Foundry Localチャットアプリ**: モデル切り替えに対応するWindows 11ネイティブアプリケーション
- <strong>マルチエージェントシステム</strong>: 複雑なワークフローに対応する、専門エージェントを備えたコーディネーター  
- **RAGアプリケーション**: ベクトル検索を利用したローカル文書処理
- <strong>モデルルーター</strong>: タスク分析に基づくモデルのインテリジェントな選択
- **APIフレームワーク**: ストリーミングと正常性監視に対応する、本番運用可能なクライアント
- <strong>クロスプラットフォームツール</strong>: LangChain/Semantic Kernelの統合パターン

### 🏢 業界での活用例
<strong>製造業</strong> • <strong>医療</strong> • <strong>自動運転車</strong> • <strong>スマートシティ</strong> • <strong>モバイルアプリ</strong>

## クイックスタート

<strong>おすすめの学習パス</strong> (所要時間は、選択するモジュール、サンプル、演習によって異なります):

0. **📖 はじめに** ([Introduction.md](./introduction.md))：EdgeAIの基礎 + 業界の背景 + 学習フレームワーク
1. **📚 基礎** (モジュール01～02)：EdgeAIの概念 + SLMモデルファミリー
2. **⚙️ 最適化** (モジュール03～04)：デプロイ + 量子化フレームワーク  
3. **🚀 本番運用** (モジュール05～06)：SLMOps + AIエージェント + 関数呼び出し
4. **💻 実装** (モジュール07～08)：プラットフォームのサンプル + Foundry Localツールキット

各モジュールには、理論、実践演習、本番環境ですぐに使えるコードサンプルが含まれています。

## キャリアへの効果

<strong>技術職</strong>: EdgeAIソリューションアーキテクト • MLエンジニア (エッジ) • IoT AI開発者 • モバイルAI開発者

<strong>業界分野</strong>: 製造業4.0 • ヘルステック • 自律システム • フィンテック • 家電

<strong>ポートフォリオプロジェクト</strong>: マルチエージェントシステム • 本番運用向けRAGアプリ • クロスプラットフォームデプロイ • パフォーマンス最適化

## リポジトリ構成

```
edgeai-for-beginners/
├── 📖 introduction.md  # Foundation: EdgeAI Overview & Learning Framework
├── 📚 Module01-04/     # Fundamentals → SLMs → Deployment → Optimization  
├── 🔧 Module05-06/     # SLMOps → AI Agents → Function Calling
├── 💻 Module07/        # Platform Samples (VS Code, Windows, Jetson, Mobile)
├── 🏭 Module08/        # Foundry Local Toolkit + 10 Comprehensive Samples
│   ├── samples/01-06/  # Foundation: REST, SDK, RAG, Agents, Routing
│   └── samples/07-10/  # Advanced: API Client, Windows App, Enterprise Agents, Tools
├── 🌐 translations/    # Multi-language support (50+ languages)
└── 📋 STUDY_GUIDE.md   # Structured learning paths & time allocation
```

## コースの特長

✅ <strong>段階的な学習</strong>: 理論 → 実践 → 本番環境へのデプロイ  
✅ <strong>実際の事例</strong>: Microsoft、Japan Airlines、企業での実装  
✅ <strong>実践サンプル</strong>: Foundry Localのサンプル10個、ワークショップのPythonセッション6回、ノートブック8個
✅ <strong>パフォーマンス重視</strong>: 対象デバイスでモデルの品質、レイテンシ、リソース使用量を測定
✅ <strong>マルチプラットフォーム</strong>: Windows、モバイル、組み込み、クラウドとエッジのハイブリッド  
✅ <strong>本番環境ですぐに利用可能</strong>: 監視、スケーリング、セキュリティ、コンプライアンスのフレームワーク

📖 **[学習ガイドを利用可能](STUDY_GUIDE.md)**: 体系的な学習パスと自己評価ツールを用意。利用可能な時間に合わせて学習内容を選べます。

---

**EdgeAIはAIデプロイの未来を担います**: ローカルファーストで、プライバシーを保護し、効率的です。次世代のインテリジェントなアプリケーションを構築するため、これらのスキルを身につけましょう。

## その他のコース

私たちのチームは、ほかにもコースを制作しています! ぜひご覧ください：

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![初心者向けLangChain4j](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![初心者向けLangChain.js](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![初心者向けLangChain](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / エッジ / MCP / エージェント
[![初心者向けAZD](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![初心者向けEdge AI](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![初心者向けMCP](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![初心者向けAIエージェント](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### 生成AIシリーズ
[![初心者向け生成AI](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![生成AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![生成AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![生成AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### 基礎学習
[![初心者向け機械学習](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![初心者向けデータサイエンス](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![初心者向けAI](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![初心者向けサイバーセキュリティ](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![初心者向けWeb開発](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![初心者向けIoT](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![初心者向けXR開発](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilotシリーズ
[![AIペアプログラミング向けCopilot](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![C向けCopilot#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilotアドベンチャー](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

## サポートを受ける

行き詰まった場合や、AIアプリの構築について質問がある場合は、こちらにご参加ください：

[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

製品に関するフィードバックや、構築中に見つけたエラーを報告する場合は、こちらをご利用ください：

[![Microsoft Foundry Developer Forum](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->