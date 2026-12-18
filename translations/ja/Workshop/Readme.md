# 初心者のためのEdgeAI - ワークショップ

> **本番環境に対応したEdge AIアプリケーションを構築するための実践的な学習パス**
>
> 6つの段階的なセッションを通じて、最初のチャット補完からマルチエージェントのオーケストレーションまで、Microsoft Foundry LocalによるローカルAIデプロイを習得します。

---

## 🎯 はじめに

ようこそ、 **初心者のためのEdgeAIワークショップ** へ。ローカルハードウェアだけで動作するインテリジェントなアプリケーションを構築するための実践的なガイドです。このワークショップでは、Microsoft Foundry Localと小規模言語モデルを使った、段階的に難易度が上がる演習を通じて、Edge AIの理論を実践的なスキルへと変えていきます。 (SLM).

### このワークショップを開催する理由

**Edge AI革命の到来**

世界中の組織が、次の3つの重要な理由から、クラウド依存型AIからエッジコンピューティングへと移行しています。

1. <strong>プライバシーとコンプライアンス</strong> - クラウドに送信せず、機密データをローカルで処理 (HIPAA、GDPR、金融規制)
2. <strong>パフォーマンス</strong> - ネットワーク遅延を解消 (ローカルなら50～500ミリ秒、クラウド往復なら500～2,000ミリ秒)
3. <strong>コスト管理</strong> - トークンごとのAPI料金をなくし、クラウド費用をかけずにスケール

**しかし、Edge AIは一筋縄ではいきません**

AIをオンプレミスで実行するには、新たなスキルが必要です。
- リソース制約に合わせたモデルの選択と最適化
- ローカルサービスの管理とハードウェアアクセラレーション
- 小規模モデル向けのプロンプトエンジニアリング
- エッジデバイス向けの本番デプロイパターン

**このワークショップで、これらのスキルを習得できます**

6つの集中セッションを通じて、基本的なローカルチャットのサンプルから、モデル比較、検索拡張、マルチエージェントのパターンへと進みます。環境や利用可能な時間に応じて、任意の演習を選択できます。

---

## 📚 学習目標

このワークショップを修了すると、次のことができるようになります。

### 中核となる能力
1. **ローカルAIサービスのデプロイと管理**
   - Microsoft Foundry Localのインストールと構成
   - エッジデプロイに適したモデルの選択
   - モデルのライフサイクル管理 (ダウンロード、読み込み、キャッシュ)
   - リソース使用状況の監視とパフォーマンスの最適化

2. **AIを活用したアプリケーションの構築**
   - OpenAI互換のチャット補完をローカルで実装
   - 小規模言語モデル向けの効果的なプロンプト設計
   - ユーザー体験を向上させるストリーミング応答の処理
   - 既存アプリケーションへのローカルモデルの統合

3. **RAG (検索拡張生成) システムの構築**
   - 埋め込みを使ったセマンティック検索の構築
   - ドメイン固有の知識に基づいたLLMの応答
   - 業界標準の指標によるRAG品質の評価
   - プロトタイプから本番環境へのスケール

4. <strong>モデルパフォーマンスの最適化</strong>
   - ユースケースに応じた複数モデルのベンチマーク
   - レイテンシ、スループット、初回トークンまでの時間の測定
   - 速度に基づいた最適なモデルの選択/品質のトレードオフ
   - 実際のシナリオにおけるSLMとLLMのトレードオフの比較

5. <strong>マルチエージェントシステムのオーケストレーション</strong>
   - タスクごとに特化したエージェントの設計
   - エージェントのメモリとコンテキスト管理の実装
   - 複雑なワークフローにおけるエージェントの連携
   - 複数のモデル間でリクエストをインテリジェントにルーティング

6. <strong>本番環境に対応したソリューションのデプロイ</strong>
   - エラー処理と再試行ロジックの実装
   - トークン使用量とシステムリソースの監視
   - モデルをツールとして活用するパターンによるスケーラブルなアーキテクチャの構築
   - エッジからハイブリッドへの移行計画 (エッジ + クラウド)

---

## 🎓 学習成果

### 構築するもの

このワークショップの最後には、次のものを作成できています。

| セッション | 成果物 | 実証するスキル |
|---------|-------------|---------------------|
| **1** | ストリーミング対応チャットアプリケーション | サービスのセットアップ、基本的な補完、ストリーミングUX |
| **2** | 評価機能付きRAGシステム | 埋め込み、セマンティック検索、品質指標 |
| **3** | マルチモデルのベンチマークスイート | パフォーマンス測定、モデル比較 |
| **4** | SLMとLLMの比較ツール | トレードオフ分析、最適化戦略 |
| **5** | マルチエージェントオーケストレーター | エージェント設計、メモリ管理、連携 |
| **6** | インテリジェントなルーティングシステム | 意図の検出、モデル選択、スケーラビリティ |

### スキル習得マトリックス

| スキルレベル | セッション1～2 | セッション3～4 | セッション5～6 |
|-------------|-------------|-------------|-------------|
| <strong>初級</strong> | ✅ セットアップと基礎 | ⚠️ 難易度高め | ❌ 難しすぎる |
| <strong>中級</strong> | ✅ 簡単な復習 | ✅ 中核となる学習内容 | ⚠️ 挑戦課題 |
| <strong>上級</strong> | ✅ 余裕を持って取り組める | ✅ 応用・洗練 | ✅ 本番環境向けパターン |

### キャリアに役立つスキル

**このワークショップを修了すると、次のことに取り組めるようになります。:**

✅ <strong>プライバシーを最優先するアプリケーションの構築</strong>
- PHIを扱う医療アプリ/PIIをローカルで処理
- コンプライアンス要件のある金融サービス
- データ主権の要件がある政府システム

✅ <strong>エッジ環境に合わせた最適化</strong>
- リソースが限られたIoTデバイス
- オフライン優先のモバイルアプリケーション
- 低レイテンシのリアルタイムシステム

✅ <strong>インテリジェントなアーキテクチャの設計</strong>
- 複雑なワークフロー向けのマルチエージェントシステム
- エッジとクラウドのハイブリッドデプロイ
- コストを最適化したAIインフラストラクチャ

✅ **Edge AIイニシアチブの主導**
- プロジェクトにおけるEdge AIの実現可能性の評価
- 適切なモデルとフレームワークの選択
- スケーラブルなローカルAIソリューションの設計

---

## 🗺️ ワークショップの構成

### セッション概要 (6セッション × 30分 = 3時間)

| セッション | トピック | 内容 | 所要時間 |
|---------|-------|-------|----------|
| **1** | Foundry Localを使い始める | インストール、動作確認、最初の補完 | 30分 |
| **2** | RAGによるAIソリューションの構築 | プロンプトエンジニアリング、埋め込み、評価 | 30分 |
| **3** | オープンソースモデル | モデルの探索、ベンチマーク、選択 | 30分 |
| **4** | 最先端モデル | SLMとLLM、最適化、フレームワーク | 30分 |
| **5** | AIエージェント | エージェント設計、オーケストレーション、メモリ | 30分 |
| **6** | ツールとしてのモデル | ルーティング、連鎖、スケーリング戦略 | 30分 |

---

## 🚀 クイックスタート

### 前提条件

**システム要件:**
- **OS**: Windows 10/11、macOS 11以降、またはLinux (Ubuntu 20.04以降)
- **RAM**: 最小8GB、推奨16GB以上
- <strong>ストレージ</strong>: モデル用に10GB以上の空き容量
- **CPU**: AVX2に対応した最新のプロセッサ
- **GPU** (任意)：アクセラレーション用のCUDA互換GPUまたはQualcomm NPU

**ソフトウェア要件:**
- **Python 3.11+** ([ダウンロード](https://www.python.org/downloads/))
- **Microsoft Foundry Local** ([インストールガイド](#1-install-foundry-local))
- **Git** ([ダウンロード](https://git-scm.com/downloads))
- **Visual Studio Code** (推奨) ([ダウンロード](https://code.visualstudio.com/))

### 3ステップでセットアップ

#### 1. Foundry Localをインストール

**Windows:**
```powershell
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**インストールを確認:**
```bash
foundry --version
foundry server status
```

**この例では、明示的なポートを指定してFoundry Localを起動します**

```bash
# Choose a port for this example; Foundry Local may otherwise use a dynamic port.
foundry server start --port 58123

# Or use a different port
foundry server start --port 58000
```

**動作を確認:**
```bash
# Check service status
foundry server status

# Test the endpoint
curl http://127.0.0.1:58123/v1/models
```
<strong>利用可能なモデルを探す</strong>
Foundry Localインスタンスで利用可能なモデルを確認するには、モデルエンドポイントに問い合わせます。

```bash
# cmd/bash/powershell
foundry model list
```

Webエンドポイントを使用 

```bash
# Windows PowerShell
powershell -Command "Invoke-RestMethod -Uri 'http://127.0.0.1:58123/v1/models' -Method Get"

# Or using curl (if available)
curl http://127.0.0.1:58123/v1/models
```

#### 2. リポジトリをクローンして依存関係をインストール

```bash
# Clone repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners/Workshop

# Create virtual environment
python -m venv .venv

# Activate virtual environment
# Windows:
.\.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

#### 3. 最初のサンプルを実行

```bash
# Start Foundry Local and load a model
foundry run phi-4-mini

# Run the chat bootstrap sample
cd samples
python -m session01.chat_bootstrap "What is edge AI?"
```

**✅ 成功!** Edge AIについてのストリーミング応答が表示されます。

---

## 📦 ワークショップのリソース

### Pythonサンプル

各コンセプトを実演する段階的なハンズオン例：

| セッション | サンプル | 説明 | 実行時間 |
|---------|--------|-------------|----------|
| 1 | [`chat_bootstrap.py`](../../../Workshop/samples/session01/chat_bootstrap.py) | 基本的なチャットとストリーミング | ~約30秒 |
| 2 | [`rag_pipeline.py`](../../../Workshop/samples/session02/rag_pipeline.py) | 埋め込みを使ったRAG | ~約45秒 |
| 2 | [`rag_eval_ragas.py`](../../../Workshop/samples/session02/rag_eval_ragas.py) | RAG品質の評価 | ~約60秒 |
| 3 | [`benchmark_oss_models.py`](../../../Workshop/samples/session03/benchmark_oss_models.py) | マルチモデルのベンチマーク | ~約2～3分 |
| 4 | [`model_compare.py`](../../../Workshop/samples/session04/model_compare.py) | SLMとLLMの比較 | ~約45秒 |
| 5 | [`agents_orchestrator.py`](../../../Workshop/samples/session05/agents_orchestrator.py) | マルチエージェントシステム | ~約60秒 |
| 6 | [`models_router.py`](../../../Workshop/samples/session06/models_router.py) | 意図に基づくルーティング | ~約45秒 |
| 6 | [`models_pipeline.py`](../../../Workshop/samples/session06/models_pipeline.py) | マルチステップのパイプライン | ~約60秒 |

### Jupyterノートブック

解説と可視化を含むインタラクティブな探索：

| セッション | ノートブック | 説明 | 難易度 |
|---------|----------|-------------|------------|
| 1 | [`session01_chat_bootstrap.ipynb`](./notebooks/session01_chat_bootstrap.ipynb) | チャットの基礎とストリーミング | ⭐ 初級 |
| 2 | [`session02_rag_pipeline.ipynb`](./notebooks/session02_rag_pipeline.ipynb) | RAGシステムの構築 | ⭐⭐ 中級 |
| 2 | [`session02_rag_eval_ragas.ipynb`](./notebooks/session02_rag_eval_ragas.ipynb) | RAG品質の評価 | ⭐⭐ 中級 |
| 3 | [`session03_benchmark_oss_models.ipynb`](./notebooks/session03_benchmark_oss_models.ipynb) | モデルのベンチマーク | ⭐⭐ 中級 |
| 4 | [`session04_model_compare.ipynb`](./notebooks/session04_model_compare.ipynb) | モデルの比較 | ⭐⭐ 中級 |
| 5 | [`session05_agents_orchestrator.ipynb`](./notebooks/session05_agents_orchestrator.ipynb) | エージェントのオーケストレーション | ⭐⭐⭐ 上級 |
| 6 | [`session06_models_router.ipynb`](./notebooks/session06_models_router.ipynb) | 意図に基づくルーティング | ⭐⭐⭐ 上級 |
| 6 | [`session06_models_pipeline.ipynb`](./notebooks/session06_models_pipeline.ipynb) | パイプラインのオーケストレーション | ⭐⭐⭐ 上級 |

### ドキュメント

包括的なガイドとリファレンス：

| ドキュメント | 説明 | 利用する場面 |
|----------|-------------|----------|
| [QUICK_START.md](./QUICK_START.md) | 短時間で始めるためのセットアップガイド | 初めてセットアップするとき |
| [QUICK_REFERENCE.md](./QUICK_REFERENCE.md) | コマンドとAPIのチートシート | すぐに答えが必要なとき |
| [FOUNDRY_SDK_QUICKREF.md](./FOUNDRY_SDK_QUICKREF.md) | SDKのパターンと例 | コードを書くとき |
| [ENV_CONFIGURATION.md](./ENV_CONFIGURATION.md) | 環境変数ガイド | サンプルを構成するとき |
| [ノートブック/TROUBLESHOOTING.md](./notebooks/TROUBLESHOOTING.md) | よくある問題と解決策 | 問題をデバッグするとき |

---

## 🎓 推奨学習パス

### 初心者向け (3～4時間)
1. ✅ セッション1：はじめに (セットアップと基本的なチャットに集中)
2. ✅ セッション2：RAGの基礎 (最初は評価を省略)
3. ✅ セッション3：基本的なベンチマーク (モデルは2つだけ)
4. ⏭️ セッション4～6はひとまずスキップ
5. 🔄 最初のアプリケーションを構築した後、セッション4～6に戻る

### 中級開発者向け (3時間)
1. ⚡ セッション1：セットアップを手早く確認
2. ✅ セッション2：評価を含むRAGパイプライン全体
3. ✅ セッション3：ベンチマークスイート全体
4. ✅ セッション4：モデルの最適化
5. ✅ セッション5～6：アーキテクチャパターンに重点を置く

### 上級者向け (2～3時間)
1. ⚡ セッション1～3：手早く復習して確認
2. ✅ セッション4：最適化を深く掘り下げる
3. ✅ セッション5：マルチエージェントアーキテクチャ
4. ✅ セッション6：本番環境向けパターンとスケーリング
5. 🚀 発展：独自のルーティングロジックとハイブリッドデプロイを構築

---

## ワークショップセッションパック (30分の集中ラボ)

全6セッションの短縮ワークショップ形式で進める場合は、専用ガイドを利用してください (各ガイドは、上記のより広範なモジュールドキュメントに対応し、それを補完します):

| ワークショップセッション | ガイド | 主な内容 |
|------------------|-------|------------|
| 1 | [Session01-GettingStartedFoundryLocal](./Session01-GettingStartedFoundryLocal.md) | インストール、動作確認、phiとGPT-OSS-20Bの実行、アクセラレーション |
| 2 | [Session02-BuildAISolutionsRAG](./Session02-BuildAISolutionsRAG.md) | プロンプトエンジニアリング、RAGパターン、CSVとドキュメントに基づくグラウンディング、移行 |
| 3 | [Session03-OpenSourceModels](./Session03-OpenSourceModels.md) | Hugging Faceとの統合、ベンチマーク、モデル選択 |
| 4 | [Session04-CuttingEdgeModels](./Session04-CuttingEdgeModels.md) | SLMとLLM、WebGPU、Chainlit RAG、ONNXアクセラレーション |
| 5 | [Session05-AIPoweredAgents](./Session05-AIPoweredAgents.md) | エージェントの役割、メモリ、ツール、オーケストレーション |
| 6 | [Session06-ModelsAsTools](./Session06-ModelsAsTools.md) | ルーティング、連鎖、Azureへのスケーリングパス |

各セッションファイルには、概要、学習目標、30分間のデモ手順、スタータープロジェクト、検証チェックリスト、トラブルシューティング、および公式 Foundry Local Python SDK への参照が含まれます。

### サンプルスクリプト

ワークショップの依存関係をインストール (Windows):

```powershell
cd Workshop
py -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
```

macOS / Linux:

```bash
cd Workshop
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Foundry Local サービスを別の (Windows) macOS からマシンまたは VM で実行する場合は、エンドポイントをエクスポートします:

```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

| セッション | スクリプト(数) | 説明 |
|---------|-----------|-------------|
| 1 | `samples/session01/chat_bootstrap.py` | サービスの初期化とストリーミングチャット |
| 2 | `samples/session02/rag_pipeline.py` | 最小限の RAG (インメモリ埋め込み) |
|   | `samples/session02/rag_eval_ragas.py` | ragas メトリクスによる RAG 評価 |
| 3 | `samples/session03/benchmark_oss_models.py` | 複数モデルのレイテンシとスループットのベンチマーク |
| 4 | `samples/session04/model_compare.py` | SLM と LLM の比較 (レイテンシとサンプル出力) |
| 5 | `samples/session05/agents_orchestrator.py` | 2エージェントによる調査 → 編集パイプライン |
| 6 | `samples/session06/models_router.py` | インテントベースのルーティングデモ |
|   | `samples/session06/models_pipeline.py` | 複数ステップの計画/実行/改善チェーン |

### 環境変数 (サンプル共通)

| 変数 | 用途 | 例 |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | 基本サンプル用のデフォルトの単一モデルエイリアス | `qwen3-0.6b` |
| `SLM_ALIAS` / `LLM_ALIAS` | 比較用の明示的な SLM と大規模モデル | `qwen3-0.6b` / `qwen2.5-7b` |
| `BENCH_MODELS` | ベンチマーク対象エイリアスのカンマ区切りリスト | `qwen2.5-0.5b,mistral-7b-v0.2` |
| `BENCH_ROUNDS` | モデルごとのベンチマーク反復回数 | `3` |
| `BENCH_PROMPT` | ベンチマークで使用するプロンプト | `Explain retrieval augmented generation briefly.` |
| `EMBED_MODEL` | Sentence-transformers の埋め込みモデル | `sentence-transformers/all-MiniLM-L6-v2` |
| `RAG_QUESTION` | RAG パイプラインのテストクエリを上書き | `Why use RAG with local inference?` |
| `AGENT_QUESTION` | エージェントパイプラインのクエリを上書き | `Explain why edge AI matters for compliance.` |
| `AGENT_MODEL_PRIMARY` | 調査エージェントのモデルエイリアス | `qwen3-0.6b` |
| `AGENT_MODEL_EDITOR` | 編集エージェントのモデルエイリアス (異なる場合があります) | `gpt-oss-20b` |
| `SHOW_USAGE` | 場合 `1`、完了ごとにトークン使用量を出力します | `1` |
| `RETRY_ON_FAIL` | 場合 `1`、一時的なチャットエラー時に1回再試行します | `1` |
| `RETRY_BACKOFF` | 再試行までの待機秒数 | `1.0` |

変数が設定されていない場合、スクリプトは妥当なデフォルト値を使用します。単一モデルのデモでは、通常必要なのは `FOUNDRY_LOCAL_ALIAS`.

### ユーティリティモジュール

すべてのサンプルで、共通のヘルパー `samples/workshop_utils.py` を提供するようになりました:

* キャッシュ済み `FoundryLocalManager` + OpenAI クライアントの作成
* `chat_once()` 任意の再試行と使用量出力に対応するヘルパー
* シンプルなトークン使用量レポート (有効化するには `SHOW_USAGE=1`)

これにより重複が減り、ローカルモデルを効率的にオーケストレーションするベストプラクティスが明確になります。

## 任意の拡張機能 (セッション横断)

| テーマ | 拡張機能 | セッション | 環境変数 / 切り替え |
|-------|-------------|----------|--------------|
| 決定性 | 固定温度と安定したプロンプトセット | 1–6 | 設定 `temperature=0`, `top_p=1` |
| トークン使用量の可視化 | 一貫したコスト/効率性の指導 | 1–6 | `SHOW_USAGE=1` |
| 最初のトークンをストリーミング | 体感レイテンシの指標 | 1,3,4,6 | `BENCH_STREAM=1` (ベンチマーク) |
| 再試行の耐障害性 | 一時的なコールドスタートに対応 | すべて | `RETRY_ON_FAIL=1` + `RETRY_BACKOFF` |
| 複数モデルのエージェント | 役割に応じた異種の専門化 | 5 | `AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR` |
| 適応型ルーティング | インテントとコストのヒューリスティクス | 6 | エスカレーションロジックでルーターを拡張 |
| ベクトルメモリ | 長期的な意味記憶 | 2,5,6 | FAISS を統合/Chroma 埋め込みインデックス |
| トレースのエクスポート | 監査と評価 | 2,5,6 | 各ステップで JSON 行を追加 |
| 品質評価基準 | 定性的な追跡 | 3–6 | 二次評価用プロンプト |
| スモークテスト | ワークショップ前の簡易検証 | すべて | `python Workshop/tests/smoke.py` |

### 決定論的クイックスタート

```powershell
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
python Workshop\tests\smoke.py
```

同一の入力を繰り返し使用すると、トークン数が安定することを確認してください。

### RAG 評価 (セッション2)

を使用して `rag_eval_ragas.py` 小規模な合成データセットで、回答の関連性、忠実性、コンテキスト精度を計算します:

```powershell
cd Workshop/samples
python -m session02.rag_eval_ragas
```

質問、コンテキスト、正解を含むより大きな JSONL を指定し、それを Hugging Face の `Dataset`.

## CLI コマンド精度の付録

このワークショップでは意図的に、現在ドキュメント化されている / 安定版の Foundry Local CLI コマンドのみを使用します。

### 参照している安定版コマンド

| カテゴリ | コマンド | 用途 |
|----------|---------|---------|
| コア | `foundry --version` | インストール済みバージョンを表示 |
| サービス | `foundry server start` | ローカルサービスを起動 (自動で起動しない) |
| サービス | `foundry server status` | サービスの状態を表示 |
| モデル | `foundry model list` | カタログを一覧表示 / 利用可能なモデル |
| モデル | `foundry model download <alias>` | モデルの重みをキャッシュにダウンロード |
| モデル | `foundry run <alias>` | モデルを実行。必要に応じて CLI がダウンロード |
| モデル | `foundry model unload <alias>` | メモリからモデルをアンロード |
| モデル | `foundry complete <model> "<prompt>"` | 単発のプロンプトを送信 |
| サービス | `foundry server stop` | Foundry Local サーバーを停止 |
| キャッシュ | `foundry cache remove <alias>` | キャッシュ済みモデルを削除 |
| キャッシュ | `foundry cache list` | キャッシュ済みモデルを一覧表示 (ダウンロード済み) モデル |

### 単発プロンプトのパターン

非推奨の `model chat` サブコマンドではなく、次を使用します:

```powershell
foundry complete <alias> "Your question here"
```

これにより単一のプロンプト/応答サイクルを実行して終了します。

### 削除済み / 避けるべきパターン

| 非推奨 / 未文書化 | 置き換え方法 / ガイダンス |
|---------------------------|------------------------|
| `foundry model chat <model> "..."` | `foundry complete <model> "..."` |
| `foundry model list --running` | 通常の `foundry model list` |
| `foundry model list --cached` | を使用 `foundry cache list` |
| `foundry model stats <model>` | ベンチマーク用 Python スクリプトと OS ツールを使用 (タスク マネージャー / `nvidia-smi`) |
| `foundry model benchmark ...` | `samples/session03/benchmark_oss_models.py` |

### ベンチマークとテレメトリ

- レイテンシ、p95、トークン/秒: `samples/session03/benchmark_oss_models.py`
- 最初のトークンまでのレイテンシ (ストリーミング): 設定 `BENCH_STREAM=1`
- リソース使用量: OS の監視ツール (タスク マネージャー、アクティビティモニタ、 `nvidia-smi`).

上流で新しい CLI テレメトリコマンドが安定したら、セッションの Markdown を最小限の編集で更新して取り込めます。

### 自動リンターガード

自動リンターにより、Markdown ファイルのフェンス付きコードブロック内に非推奨の CLI パターンが再導入されるのを防ぎます:

スクリプト: `Workshop/scripts/lint_markdown_cli.py`

非推奨のパターンはコードフェンス内で禁止されます。

推奨される置き換え方法:
| 非推奨 | 置き換え方法 |
|------------|-------------|
| `foundry model chat <a> "..."` | `foundry complete <a> "..."` |
| `model list --running` | `model list` |
| `model list --cached` | `cache list` |
| `model stats` | ベンチマークスクリプトとシステムツール |
| `model benchmark` | `samples/session03/benchmark_oss_models.py` |
| `model list --available` | `model list` |

ローカルで実行:
```powershell
python Workshop\scripts\lint_markdown_cli.py --verbose
```

GitHub Action: `.github/workflows/markdown-cli-lint.yml` すべての push と PR で実行されます。

任意の pre-commit フック:
```bash
echo "python Workshop/scripts/lint_markdown_cli.py" > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```

## CLI から SDK へのクイック移行表

| タスク | CLI のワンライナー | SDK (Python) 相当 | 注記 |
|------|---------------|-------------------------|-------|
| モデルを1回実行 (プロンプト) | `foundry complete qwen3-0.6b "Hello"` | 初期化 `FoundryLocalManager` を `Configuration`とともに使用し、 `manager.catalog.get_model("qwen3-0.6b")`でダウンロードして/ロードし、呼び出し、 `manager.start_web_service()`を使用 `manager.urls[0] + "/v1"` | SDK 2.5.0 のシングルトンと任意の Web サービスパターン |
| ダウンロード (キャッシュ) モデル | `foundry model download qwen2.5-0.5b` | `model = manager.catalog.get_model("qwen2.5-0.5b"); model.download()` | SDK カタログからモデルを解決 |
| カタログを一覧表示 | `foundry model list` | `# use manager for each alias or maintain known list` | CLI は集約表示しますが、SDK では現在エイリアスごとにインスタンスを作成します |
| キャッシュ済みモデルを一覧表示 | `foundry cache list` | Foundry Local CLI を使ってダウンロード済みモデルを確認 | SDK 2.5.0 はカタログを通じてモデルを管理 |
| エンドポイント URL を取得 | (暗黙的) | `manager.urls[0] + "/v1"` | 任意の Web サービスの設定が必要 |
| モデルをウォームアップ | `foundry run <alias>` その後、最初のプロンプト | `chat_once(alias, messages=[...])` (ユーティリティ) | ユーティリティが初回のコールドレイテンシのウォームアップを処理 |
| レイテンシを測定 | `python -m session03.benchmark_oss_models` | `import benchmark_oss_models` (または新しいエクスポータースクリプト) | 一貫したメトリクスを得るにはスクリプトを推奨 |
| 停止 / モデルをアンロード | `foundry model unload <alias>` | (公開されていません – サービス / プロセスを再起動) | 通常、ワークショップの進行では不要 |
| トークン使用量を取得 | (出力を表示) | `resp.usage.total_tokens` | バックエンドが使用量オブジェクトを返す場合に提供 |

## ベンチマークの Markdown エクスポート

スクリプトを使用して `Workshop/scripts/export_benchmark_markdown.py` 新しいベンチマークを実行し (と同じロジックで `samples/session03/benchmark_oss_models.py`) GitHub で見やすい Markdown 表と生の JSON を出力します。

### 例

```powershell
python Workshop\scripts\export_benchmark_markdown.py --models "qwen2.5-0.5b,mistral-7b-v0.2" --prompt "Explain retrieval augmented generation briefly." --rounds 3 --output benchmark_report.md
```

生成されたファイル:
| ファイル | 内容 |
|------|----------|
| `benchmark_report.md` | Markdown 表と解釈のヒント |
| `benchmark_report.json` | 生のメトリクス配列 (差分比較用 / 傾向追跡) |

設定 `BENCH_STREAM=1` サポートされている場合に最初のトークンまでのレイテンシを含めるには、環境変数で指定します。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->