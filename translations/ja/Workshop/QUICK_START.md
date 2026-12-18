# ワークショップ クイックスタートガイド

## 前提条件

### 1. Foundry Localをインストールする

公式のインストールガイドに従ってください：
https://github.com/microsoft/Foundry-Local

```bash
# Start Foundry Local service
foundry server start

# Load a small CPU-capable model
foundry run qwen3-0.6b

# Verify service is running
foundry server status
```

### 2. Pythonの依存関係をインストールする

Workshopディレクトリから実行します：

```bash
# Create virtual environment (recommended)
python -m venv .venv

# Activate virtual environment
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# Install requirements
pip install -r requirements.txt
```

## ワークショップのサンプルを実行する

### セッション01：基本的なチャット

```bash
cd Workshop/samples
python -m session01.chat_bootstrap "What are the benefits of local AI?"
```

**環境変数:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
```

### セッション02：RAGパイプライン

```bash
cd Workshop/samples
python -m session02.rag_pipeline
```

**環境変数:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set RAG_QUESTION="Why use RAG with local inference?"
set EMBED_MODEL=sentence-transformers/all-MiniLM-L6-v2
```

### セッション02：RAG評価 (Ragas)

```bash
cd Workshop/samples
python -m session02.rag_eval_ragas
```

<strong>注</strong>: 追加の依存関係を次の方法でインストールする必要があります： `requirements.txt`

### セッション03：ベンチマーク

```bash
cd Workshop/samples
python -m session03.benchmark_oss_models
```

**環境変数:**
```bash
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=5
set BENCH_PROMPT="Explain RAG briefly"
set BENCH_STREAM=1
```

<strong>出力</strong>: レイテンシ、スループット、初回トークンの指標を含むJSON

### セッション04：モデルの比較

```bash
cd Workshop/samples
python -m session04.model_compare
```

**環境変数:**
```bash
set SLM_ALIAS=qwen3-0.6b
set LLM_ALIAS=qwen2.5-7b
set COMPARE_PROMPT="List 5 benefits of local AI inference"
```

### セッション05：マルチエージェントのオーケストレーション

```bash
cd Workshop/samples
python -m session05.agents_orchestrator
```

**環境変数:**
```bash
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=qwen3-0.6b
set AGENT_QUESTION="Explain why edge AI matters for compliance"
```

### セッション06：モデルルーター

```bash
cd Workshop/samples
python -m session06.models_router
```

<strong>複数のインテントを使ったルーティングロジックをテストします</strong> 複数のインテントを使って (コード、要約、分類)

### セッション06：パイプライン

```bash
python -m session06.models_pipeline
```

<strong>複雑なマルチステップパイプライン</strong> 計画、実行、改善を含む

## スクリプト

### ベンチマークレポートをエクスポート

```bash
cd Workshop/scripts
python export_benchmark_markdown.py \
    --models "qwen3-0.6b,qwen2.5-0.5b" \
    --prompt "Explain RAG briefly" \
    --rounds 3 \
    --output benchmark_report.md
```

<strong>出力</strong>: Markdownテーブル＋JSONメトリクス

### Markdown CLIパターンのLint

```bash
python lint_markdown_cli.py --verbose
```

<strong>目的</strong>: ドキュメント内の非推奨CLIパターンを検出する

## テスト

### スモークテスト

```bash
cd Workshop
python -m tests.smoke
```

<strong>テスト内容</strong>: 主要なサンプルの基本機能

## トラブルシューティング

### サービスが実行されていない

```bash
# Check status
foundry server status

# Start if not running
foundry server start

# Load a model
foundry run phi-4-mini
```

### モジュールのインポートエラー

```bash
# Ensure virtual environment is activated
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# Reinstall dependencies
pip install -r requirements.txt
```

### 接続エラー

```bash
# Check endpoint
foundry server status

# Set explicit endpoint if needed
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>
```

### モデルが見つからない

```bash
# List available models
foundry model list

# Download and run a model
foundry run phi-4-mini
```

## 環境変数リファレンス

### 基本設定
| 変数 | 既定値 | 説明 |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | 変動 | 使用するモデルのエイリアス |
| `FOUNDRY_LOCAL_ENDPOINT` | (空) | 既存のOpenAI互換サービスに接続する |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | 任意のローカルSDKサービスのバインドURL |
| `SHOW_USAGE` | `0` | トークン使用状況の統計を表示する |
| `RETRY_ON_FAIL` | `1` | 再試行ロジックを有効にする |
| `RETRY_BACKOFF` | `1.0` | 初回の再試行までの待機時間 (秒) |

### セッション別
| 変数 | 既定値 | 説明 |
|----------|---------|-------------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | 埋め込みモデル |
| `RAG_QUESTION` | サンプルを参照 | RAGのテスト用質問 |
| `BENCH_MODELS` | 変動 | カンマ区切りのモデル |
| `BENCH_ROUNDS` | `3` | ベンチマークの反復回数 |
| `BENCH_PROMPT` | サンプルを参照 | ベンチマーク用プロンプト |
| `BENCH_STREAM` | `0` | 初回トークンのレイテンシを測定する |
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | プライマリエージェントのモデル |
| `AGENT_MODEL_EDITOR` | プライマリ | エディターエージェントのモデル |
| `SLM_ALIAS` | `qwen3-0.6b` | 小規模言語モデル |
| `LLM_ALIAS` | `qwen2.5-7b` | 大規模言語モデル |
| `COMPARE_PROMPT` | サンプルを参照 | 比較用プロンプト |

## 推奨モデル

### 開発とテスト
- **qwen3-0.6b** - CPUで動作する小型モデルの出発点
- **phi-4-mini** - 品質と速度のバランスが良好
- **qwen2.5-0.5b** - 分類が非常に高速
- **qwen3-1.7b** - より大型のQwen 3モデル

### 本番環境のシナリオ
- **phi-4-mini** - 汎用
- **qwen2.5-coder-0.5b** - コード生成
- **qwen2.5-7b** - 高品質な応答

## SDKドキュメント

- **Foundry Local**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python

## ヘルプの利用

1. サービスの状態を確認する： `foundry server status`
2. ログを表示する：Foundry Localサービスのログを確認します
3. SDKドキュメントを確認する： https://github.com/microsoft/Foundry-Local
4. サンプルコードを確認する：すべてのサンプルに詳細なdocstringがあります

## 次のステップ

1. ワークショップの全セッションを順番に完了する
2. さまざまなモデルを試す
3. 用途に合わせてサンプルを変更する

---

<strong>最終更新日</strong>: 2025-01-08  
<strong>ワークショップのバージョン</strong>: 最新  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->