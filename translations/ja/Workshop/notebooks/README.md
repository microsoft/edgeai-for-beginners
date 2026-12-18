# ワークショップノートブック

> **エッジAIを実践的に学ぶためのインタラクティブなJupyterノートブック**
>
> Microsoft Foundry Localと小規模言語モデルを使用して、基本的なチャット補完から高度なマルチエージェントシステムまで段階的に学べる、自分のペースで進められるチュートリアルです。

---

## 📖 はじめに

ようこそ **EdgeAI for Beginners ワークショップノートブック** コレクションへ。このインタラクティブなJupyterノートブックでは、エッジAIのコードをリアルタイムで記述、実行、試行しながら実践的に学べます。

### Jupyterノートブックを使う理由

従来のチュートリアルとは異なり、これらのノートブックでは次のことができます。

- <strong>インタラクティブな学習</strong>: コードセルを実行して、すぐに結果を確認
- <strong>実験</strong>: パラメーターを変更し、リアルタイムで変化を観察
- <strong>ドキュメント</strong>: インラインの説明とMarkdownセルで概念を学習
- <strong>再現性</strong>: 参照や再利用ができる、完全に動作するサンプル
- <strong>可視化</strong>: パフォーマンス指標、埋め込み、結果をインラインで表示

### このノートブックの特長

各ノートブックは、 <strong>本番環境に対応したベストプラクティス</strong>:

✅ <strong>包括的なエラー処理</strong> - 適切な縮退動作と分かりやすいエラーメッセージ  
✅ <strong>型ヒントとドキュメント</strong> - 明確な関数シグネチャとdocstring  
✅ <strong>パフォーマンス監視</strong> - トークン使用量の追跡とレイテンシの測定  
✅ <strong>モジュール設計</strong> - プロジェクトに応用できる再利用可能なパターン  
✅ <strong>段階的な複雑さ</strong> - 前のセッションの内容を体系的に積み上げ

---

## 🎯 学習目標

### 身につける主要スキル

これらのノートブックを進めることで、次のスキルを習得できます。

1. **ローカルAIサービスの管理**
   - Microsoft Foundry Localサービスを構成、管理する
   - ハードウェアに適したモデルを選択して読み込む
   - リソース使用量を監視し、パフォーマンスを最適化する
   - サービスの検出と正常性チェックに対応する

2. **AIアプリケーション開発**
   - OpenAI互換のチャット補完をローカルで実装する
   - ユーザー体験を向上させるストリーミングインターフェースを構築する
   - 小規模言語モデル向けの効果的なプロンプトを設計する
   - ローカルモデルをアプリケーションに統合する

3. **検索拡張生成 (RAG)**
   - ベクトル埋め込みを使ったセマンティック検索を作成する
   - ドメイン固有のドキュメントに基づいてLLMの回答を生成する
   - RAGAS指標を使ってRAGの品質を評価する
   - プロトタイプから本番環境へと拡張する

4. <strong>パフォーマンスの最適化</strong>
   - 複数のモデルを体系的にベンチマークする
   - レイテンシ、スループット、初回トークンまでの時間を測定する
   - 小規模言語モデルと大規模言語モデルを比較する
   - パフォーマンスに基づいて最適なモデルを選択する/品質とのトレードオフ

5. <strong>マルチエージェントのオーケストレーション</strong>
   - タスクごとに特化したエージェントを設計する
   - エージェントのメモリとコンテキスト管理を実装する
   - 複雑なワークフローで複数のエージェントを連携させる
   - エージェント間の協調のためのコーディネーターパターンを構築する

6. <strong>インテリジェントなモデルルーティング</strong>
   - 意図検出とパターンマッチングを実装する
   - クエリを適切なモデルに自動的にルーティングする
   - 複数ステップのパイプラインを構築する (計画 → 実行 → 改良)
   - スケーラブルなモデル・アズ・ツールのアーキテクチャを設計する

---

## 🎓 学習成果

### 構築するもの

| ノートブック | 成果物 | 実証するスキル | 難易度 |
|----------|-------------|---------------------|------------|
| **セッション01** | ストリーミング対応チャットアプリ | サービスのセットアップ、基本的な補完、ストリーミングUX | ⭐ 初級 |
| **セッション02 (RAG)** | 評価機能付きRAGパイプライン | 埋め込み、セマンティック検索、品質指標 | ⭐⭐ 中級 |
| **セッション02 (評価)** | RAG品質評価ツール | RAGAS指標、体系的な評価 | ⭐⭐ 中級 |
| **セッション03** | マルチモデルベンチマーク | パフォーマンス測定、モデル比較 | ⭐⭐ 中級 |
| **セッション04** | SLMとLLMの比較ツール | トレードオフ分析、最適化戦略 | ⭐⭐⭐ 上級 |
| **セッション05** | マルチエージェントオーケストレーター | エージェント設計、メモリ、連携 | ⭐⭐⭐ 上級 |
| **セッション06 (ルーター)** | インテリジェントルーティングシステム | 意図検出、モデル選択 | ⭐⭐⭐ 上級 |
| **セッション06 (パイプライン)** | 複数ステップのパイプライン | 計画/実行/改良のワークフロー | ⭐⭐⭐ 上級 |

### スキル習得の進行

```
Session 01 ────► Session 02 ────► Session 03 ────► Session 04 ────► Session 05-06
   Basic            RAG             Benchmarking      Comparison      Multi-Agent
   Chat             Systems         & Performance     & Optimization  Orchestration
   
Foundation    │   Intermediate   │   Advanced       │   Expert
──────────────┴──────────────────┴──────────────────┴──────────────►
```

---

## 📅 ワークショップのスケジュール

### 🚀 半日ワークショップ (3.5時間)

**最適な対象：チーム研修、ハッカソン、カンファレンスのワークショップ**

| 時間 | 所要時間 | セッション | トピック | アクティビティ |
|------|----------|---------|--------|------------|
| **0:00** | 30分 | セットアップと導入 | 環境のセットアップ、Foundry Localのインストール | 依存関係をインストールし、セットアップを確認 |
| **0:30** | 30分 | セッション01 | 基本的なチャット補完、ストリーミング | ノートブックを実行し、プロンプトを変更 |
| **1:00** | 45分 | セッション02 | RAGパイプライン、埋め込み、評価 | RAGシステムを構築し、クエリをテスト |
| **1:45** | 15分 | 休憩 | ☕ コーヒーと質疑応答 | — |
| **2:00** | 30分 | セッション03 | マルチモデルのベンチマーク | 3つ以上のモデルを比較 |
| **2:30** | 30分 | セッション04 | SLMとLLMのトレードオフ | パフォーマンスを分析/品質 |
| **3:00** | 30分 | セッション05〜06 | マルチエージェントシステムとルーティング | 高度なパターンを試す |

<strong>成果</strong>: 参加者は、動作する6つのエッジAIアプリケーションと、本番環境に対応したコードパターンを持ち帰れます。

---

### 🎓 1日ワークショップ (6時間)

**最適な対象：詳細な研修、ブートキャンプ、大学の授業**

| 時間 | 所要時間 | セッション | トピック | アクティビティ |
|------|----------|---------|--------|------------|
| **0:00** | 45分 | セットアップと理論 | 環境のセットアップ、エッジAIの基礎 | インストール、確認、ユースケースの検討 |
| **0:45** | 45分 | セッション01 | チャット補完の詳細 | 基本的なチャットとストリーミングチャットを実装 |
| **1:30** | 30分 | 休憩 | ☕ コーヒーと交流 | — |
| **2:00** | 60分 | セッション02 (両方) | RAGパイプラインとRAGAS評価 | 完全なRAGシステムを構築 |
| **3:00** | 30分 | 実践ラボ1 | 独自ドメイン向けのRAG | 自分のドキュメントに適用 |
| **3:30** | 30分 | 昼食 | 🍽️ | — |
| **4:00** | 45分 | セッション03 | ベンチマーク手法 | 体系的なモデル比較 |
| **4:45** | 45分 | セッション04 | 最適化戦略 | SLMとLLMの分析 |
| **5:30** | 60分 | セッション05〜06 | 高度なオーケストレーション | マルチエージェントシステム、ルーティング |
| **6:30** | 30分 | 実践ラボ2 | 独自のエージェントシステムを構築 | 独自のオーケストレーターを設計 |

<strong>成果</strong>: エッジAIのパターンを深く理解し、独自のプロジェクトを2つ作成できます。

---

### 📚 自分のペースで学習 (2週間)

**最適な対象：個人学習者、オンラインコース、自習**

#### 第1週：基礎 (6時間)

| 曜日 | テーマ | 所要時間 | ノートブック | 課題 |
|-----|-------|----------|-----------|----------|
| <strong>月</strong> | セットアップと基礎 | 1.5時間 | セッション01 | プロンプトを変更し、ストリーミングをテスト |
| <strong>水</strong> | RAGの基礎 | 2時間 | セッション02 (両方) | 独自のドキュメントを追加 |
| <strong>金</strong> | ベンチマーク | 1.5時間 | セッション03 | 追加のモデルを比較 |
| <strong>土</strong> | 復習と練習 | 1時間 | 第1週の全内容 | 演習を完了し、デバッグ |

#### 第2週：応用 (5時間)

| 曜日 | テーマ | 所要時間 | ノートブック | 課題 |
|-----|-------|----------|-----------|----------|
| <strong>月</strong> | 最適化 | 1.5時間 | セッション04 | トレードオフを記録 |
| <strong>水</strong> | マルチエージェントシステム | 2時間 | セッション05 | 独自のエージェントを設計 |
| <strong>金</strong> | インテリジェントルーティング | 1.5時間 | セッション06 (両方) | ルーティングロジックを構築 |
| <strong>土</strong> | 最終プロジェクト | 2時間 | 統合 | 複数のパターンを組み合わせる |

<strong>成果</strong>: エッジAIのパターンを習得し、ポートフォリオ用プロジェクトを作成します。

---

## 📔 ノートブックの説明

### 📘 セッション01：チャットの初期設定
<strong>ファイル</strong>: `session01_chat_bootstrap.ipynb`  
<strong>所要時間</strong>: 20〜30分  
<strong>前提条件</strong>: なし  
<strong>難易度</strong>: ⭐ 初級

<strong>学習内容</strong>:
- Foundry Local Python SDKをインストールして構成する
- 使用 `FoundryLocalManager` 自動サービス検出
- OpenAI互換APIを使った基本的なチャット補完を実装する
- ユーザー体験を向上させるストリーミング応答を構築する
- エラーやサービス停止に適切に対処する

<strong>主要な概念</strong>: サービス管理、チャット補完、ストリーミング、エラー処理

<strong>構築するもの</strong>: ストリーミングに対応したインタラクティブなチャットアプリケーション

---

### 📗 セッション02：RAGパイプライン
<strong>ファイル</strong>: `session02_rag_pipeline.ipynb`  
<strong>所要時間</strong>: 30〜45分  
<strong>前提条件</strong>: セッション01  
<strong>難易度</strong>: ⭐⭐ 中級

<strong>学習内容</strong>:
- 検索拡張生成を実装する (RAG) パターン
- sentence-transformersでベクトル埋め込みを作成する
- コサイン類似度を使ったセマンティック検索を構築する
- ドメインのドキュメントに基づいてLLMの回答を生成する
- インポートガードを使ってオプションの依存関係を処理する

<strong>主要な概念</strong>: RAGアーキテクチャ、埋め込み、セマンティック検索、ベクトル類似度

<strong>構築するもの</strong>: ドキュメントに基づく質問応答システム

---

### 📗 セッション02：RAGASによるRAG評価
<strong>ファイル</strong>: `session02_rag_eval_ragas.ipynb`  
<strong>所要時間</strong>: 30〜45分  
<strong>前提条件</strong>: セッション02のRAGパイプライン  
<strong>難易度</strong>: ⭐⭐ 中級

<strong>学習内容</strong>:
- 業界標準の指標でRAGの品質を評価する
- コンテキストの関連性、回答の関連性、忠実性を測定する
- 体系的な評価にRAGASフレームワークを使用する
- RAGの品質問題を特定して修正する
- 独自ドメイン向けの評価データセットを構築する

<strong>主要な概念</strong>: RAG評価、RAGAS指標、品質測定、体系的なテスト

<strong>構築するもの</strong>: RAG品質評価フレームワーク

---

### 📙 セッション03：OSSモデルのベンチマーク
<strong>ファイル</strong>: `session03_benchmark_oss_models.ipynb`  
<strong>所要時間</strong>: 30〜45分  
<strong>前提条件</strong>: セッション01  
<strong>難易度</strong>: ⭐⭐ 中級

<strong>学習内容</strong>:
- 複数のモデルを体系的にベンチマークする
- レイテンシ、スループット、初回トークンまでの時間を測定する
- モデル障害に対する適切な縮退動作を実装する
- モデルファミリー間でパフォーマンスを比較する
- ベンチマーク結果を可視化して分析する

<strong>主要な概念</strong>: パフォーマンスのベンチマーク、レイテンシ測定、モデル比較、統計分析

<strong>構築するもの</strong>: マルチモデルベンチマークスイート

---

### 📙 セッション04：モデル比較 (SLMとLLM)
<strong>ファイル</strong>: `session04_model_compare.ipynb`  
<strong>所要時間</strong>: 30〜45分  
<strong>前提条件</strong>: セッション01、03  
<strong>難易度</strong>: ⭐⭐⭐ 上級

<strong>学習内容</strong>:
- 小規模言語モデルと大規模言語モデルを比較する
- パフォーマンスと品質のトレードオフを分析する
- エッジへの適合性を示す指標を測定する
- デプロイ時の制約に最適なモデルを選択する
- モデル選定の判断基準を文書化する

<strong>主要な概念</strong>: モデル選択、トレードオフ分析、最適化戦略、デプロイ計画

<strong>構築するもの</strong>: SLMとLLMの比較フレームワーク

---

### 📕 セッション05：マルチエージェントオーケストレーター
<strong>ファイル</strong>: `session05_agents_orchestrator.ipynb`  
<strong>所要時間</strong>: 45〜60分  
<strong>前提条件</strong>: セッション01〜02  
<strong>難易度</strong>: ⭐⭐⭐ 上級

<strong>学習内容</strong>:
- タスクごとに特化したエージェントを設計する
- エージェントのメモリとコンテキスト管理を実装する
- エージェント間の協調のためのコーディネーターパターンを構築する
- エージェント間の通信と引き継ぎに対応する
- マルチエージェントシステムのパフォーマンスを監視する

<strong>主要な概念</strong>: エージェントアーキテクチャ、コーディネーターパターン、メモリ管理、エージェントオーケストレーション

<strong>構築するもの</strong>: コーディネーターと専門エージェントを備えたマルチエージェントシステム

---

### 📕 セッション06：モデルルーター
<strong>ファイル</strong>: `session06_models_router.ipynb`  
<strong>所要時間</strong>: 30〜45分  
<strong>前提条件</strong>: セッション01、03  
<strong>難易度</strong>: ⭐⭐⭐ 上級

<strong>学習内容</strong>:
- 意図検出とパターンマッチングを実装する
- キーワードベースのモデルルーティングを構築する
- クエリを適切なモデルに自動的にルーティングする
- マルチモデルレジストリを構成する
- ルーティングの判断とパフォーマンスを監視する

<strong>主要な概念</strong>: 意図検出、モデルルーティング、パターンマッチング、インテリジェントな選択

<strong>構築するもの</strong>: インテリジェントなモデルルーティングシステム

---

### 📕 セッション06：複数ステップのパイプライン
<strong>ファイル</strong>: `session06_models_pipeline.ipynb`  
<strong>所要時間</strong>: 30〜45分  
<strong>前提条件</strong>: セッション01、セッション06のルーター  
<strong>難易度</strong>: ⭐⭐⭐ 上級

<strong>学習内容</strong>:
- 複数ステップのAIパイプラインを構築する (計画 → 実行 → 改良)
- ルーターを統合してインテリジェントなモデル選択を行う
- パイプラインのエラー処理と復旧を実装する
- パイプラインのパフォーマンスと各段階を監視する
- スケーラブルなモデル・アズ・ツールのアーキテクチャを設計する

<strong>主要な概念</strong>: パイプラインアーキテクチャ、複数段階の処理、エラー復旧、スケーラビリティのパターン

<strong>構築するもの</strong>: ルーティング機能を備えた複数ステップのインテリジェントなパイプライン

---

## 🚀 はじめに

### 前提条件

<strong>システム要件</strong>:
- **OS**: Windows 10/11、macOS 11+、またはLinux (Ubuntu 20.04+)
- **RAM**: 最低8GB、16GB以上を推奨
- <strong>ストレージ</strong>: モデル用に10GB以上の空き容量
- <strong>ハードウェア</strong>: AVX2対応CPU、GPU (CUDA、Qualcomm NPU) は任意

<strong>ソフトウェア要件</strong>:
- **Python 3.11+** （pipを含む）
- **Jupyter Notebook** または **VS Code** Jupyter拡張機能を含む
- **Microsoft Foundry Local** インストールおよび構成済み
- **Git** (リポジトリのクローンに使用)

### インストール手順

#### 1. Foundry Localをインストール

**Windows**:
```cmd
winget install Microsoft.FoundryLocal
```

**macOS**:
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

<strong>インストールを確認</strong>:
```bash
foundry --version
```

#### 2. Python環境をセットアップ

```bash
# Navigate to Workshop directory
cd Workshop

# Create virtual environment
python -m venv .venv

# Activate virtual environment
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

#### 3. Foundry Localを起動

```bash
# Load a model (auto-downloads if needed)
foundry run phi-4-mini

# Verify service is running
foundry server status
```

#### 4. Jupyterを起動

```bash
# Start Jupyter Notebook
jupyter notebook notebooks/

# Or use VS Code with Jupyter extension
code notebooks/
```

### 簡単な動作確認

セットアップを確認するには、Pythonセルで次を実行します：

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
import openai

# Initialize SDK and the optional OpenAI-compatible web service.
config = Configuration(
    app_name="edgeai-for-beginners-workshop",
    web=Configuration.WebService(urls="http://127.0.0.1:0"),
)
FoundryLocalManager.initialize(config)
manager = FoundryLocalManager.instance

# Resolve and load the catalog model.
model = manager.catalog.get_model("phi-4-mini")
if model is None:
    raise ValueError("Model 'phi-4-mini' was not found in the catalog")
model.download()
model.load()
manager.start_web_service()

# Configure OpenAI client
client = openai.OpenAI(
    base_url=f"{manager.urls[0].rstrip('/')}/v1",
    api_key="none"
)

# Test chat completion
response = client.chat.completions.create(
    model=model.id,
    messages=[{"role": "user", "content": "Hello!"}]
)

print(response.choices[0].message.content)
```

<strong>期待される出力</strong>: ローカルモデルからの挨拶の応答。

---

## 📝 ワークショップのベストプラクティス

### 講師向け

<strong>ワークショップ前</strong>:
- ✅ インストール手順を1週間前に送る
- ✅ 対象ハードウェアですべてのノートブックをテストする
- ✅ よくある問題のトラブルシューティングガイドを準備する
- ✅ 代替モデルを用意する (phi-4-miniが動作しない場合はphi-3.5-mini)
- ✅ 質問用の共有チャットチャンネルを用意する

<strong>ワークショップ中</strong>:
- ✅ 最初に環境を簡単に確認する (5分)
- ✅ トラブルシューティング資料をすぐに共有する
- ✅ 実験や変更を奨励する
- ✅ 休憩を効果的に取り入れる (2セッションごと)
- ✅ 1対1のサポートを行うTAを用意する

<strong>ワークショップ後</strong>:
- ✅ 動作するノートブックと解答一式を共有する
- ✅ 追加リソースへのリンクを提供する
- ✅ 改善のためのフィードバックアンケートを作成する
- フォローアップの質問に対応するオフィスアワーを設ける

### 受講者向け

<strong>学習効果を最大限に高める</strong>:
- ✅ ワークショップ開始前にセットアップを完了する
- ✅ すべてのコードセルを自分で実行する (読むだけにしない)
- ✅ パラメーターやプロンプトを試してみる
- ✅ 気づきや注意点をメモする
- ✅ 行き詰まったら質問する (同じ疑問を持っている人がほかにもいるはず)

<strong>避けるべきよくある落とし穴</strong>:
- ❌ セルの実行順序を飛ばす (順番に実行する)
- ❌ エラーメッセージを注意深く読まない
- ❌ 理解しないまま急いで進める
- ❌ Markdownの説明を無視する
- ❌ 変更したノートブックを保存しない

<strong>デバッグのヒント</strong>:
1. <strong>サービスが実行されていない</strong>: 確認 `foundry server status`
2. <strong>インポートエラー</strong>: 仮想環境が有効になっていることを確認する
3. <strong>モデルが見つからない</strong>: 実行 `foundry model list` 読み込まれたモデルを一覧表示するには
4. <strong>パフォーマンスが遅い</strong>: RAMの使用量を確認し、ほかのアプリケーションを閉じる
5. <strong>予期しない結果</strong>: カーネルを再起動し、すべてのセルを先頭から実行する

---

## 🔗 追加リソース

### ワークショップ資料

- **[ワークショップ総合ガイド](../Readme.md)** - 概要、学習目標、キャリア上の成果
- **[Pythonサンプル](../../../../Workshop/samples)** - 各セッションに対応するPythonスクリプト
- **[セッションガイド](../../../../Workshop)** - 詳細なMarkdownガイド (Session01-06)
- **[スクリプト](../../../../Workshop/scripts)** - 検証およびテスト用ユーティリティ
- **[トラブルシューティング](./TROUBLESHOOTING.md)** - よくある問題と解決策
- **[クイックスタート](./quickstart.md)** - 手早く始めるためのガイド

### ドキュメント

- **[Foundry Localドキュメント](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)** - Microsoft公式ドキュメント
- **[OpenAI Python SDK](https://github.com/openai/openai-python)** - OpenAI SDKリファレンス
- **[Sentence Transformers](https://www.sbert.net/)** - 埋め込みモデルのドキュメント
- **[RAGAS Framework](https://docs.ragas.io/)** - RAG評価指標

### コミュニティ

- **[GitHub Discussions](https://github.com/microsoft/edgeai-for-beginners/discussions)** - 質問やプロジェクトの共有
- **[Azure AI Foundry Discord](https://discord.com/invite/ByRwuEEgH4)** - リアルタイムのコミュニティサポート
- **[Stack Overflow](https://stackoverflow.com/questions/tagged/foundry-local)** - 技術的な質疑応答

---

## 🎯 おすすめの学習パス

### 初級者向けトラック (ここから開始)

1. **セッション01** - チャットの基本設定
2. **セッション02** - RAGパイプライン
3. **セッション03** - モデルのベンチマーク

<strong>所要時間</strong>: ~2時間 | <strong>重点分野</strong>: 基礎的なパターン

---

### 中級者向けトラック

1. 初級者向けトラックを完了
2. **セッション02** - RAGの評価
3. **セッション04** - モデル比較

<strong>所要時間</strong>: ~4時間 | <strong>重点分野</strong>: 品質と最適化

---

### 上級者向けトラック (ワークショップ全体)

1. 中級者向けトラックを完了
2. **セッション05** - マルチエージェントオーケストレーター
3. **セッション06** - モデルルーター
4. **セッション06** - マルチステップパイプライン

<strong>所要時間</strong>: ~6時間 | <strong>重点分野</strong>: 本番環境向けのパターン

---

### カスタムプロジェクトトラック

1. 初級者向けトラックを完了 (セッション01～03)
2. 目標に応じて上級セッションを1つ選択してください：
   - **RAGアプリの構築?** → セッション02 評価
   - **パフォーマンスの最適化?** → セッション04 比較
   - **複雑なワークフロー?** → セッション05 オーケストレーター
   - **スケーラブルなアーキテクチャ?** → セッション06 ルーター＋パイプライン

<strong>所要時間</strong>: ~3時間 | <strong>重点分野</strong>: プロジェクト固有のスキル

---

## 📊 成功指標

次のマイルストーンで進捗を確認しましょう：

- [ ] <strong>セットアップ完了</strong> - Foundry Localが実行中で、すべての依存関係がインストール済み
- [ ] <strong>初めてのチャット</strong> - セッション01を完了し、ストリーミングチャットが動作
- [ ] **RAGの構築** - セッション02を完了し、ドキュメントQAシステムが動作
- [ ] <strong>モデルのベンチマーク完了</strong> - セッション03を完了し、パフォーマンスデータを収集済み
- [ ] <strong>トレードオフの分析</strong> - セッション04を完了し、モデル選定基準を文書化済み
- [ ] <strong>エージェントのオーケストレーション</strong> - セッション05を完了し、マルチエージェントシステムが動作
- [ ] <strong>ルーティングの実装</strong> - セッション06を完了し、インテリジェントなモデル選択が動作
- [ ] <strong>カスタムプロジェクト</strong> - ワークショップのパターンを独自のユースケースに適用

---

## 🤝 コントリビューション

問題を見つけた場合や提案がある場合は、ぜひご協力ください!

- <strong>問題を報告</strong>: [GitHub Issues](https://github.com/microsoft/edgeai-for-beginners/issues)
- <strong>改善を提案</strong>: [GitHub Discussions](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **PRを送信**: 参照 [コントリビューションガイドライン](../../AGENTS.md)

---

## 📄 ライセンス

このワークショップは、次のリポジトリの一部であり、 [EdgeAI for Beginners](https://github.com/microsoft/edgeai-for-beginners) リポジトリに含まれ、次のライセンスの下で公開されています： [MIT License](../../../../LICENSE).

---

**本番環境に対応したEdge AIアプリケーションを構築する準備はできましたか?**  
**まずは [セッション01：チャットの基本設定](./session01_chat_bootstrap.ipynb) →**

---

*最終更新日：2025年10月8日 | ワークショップのバージョン：2.0*

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->