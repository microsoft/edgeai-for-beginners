# 環境設定ガイド

## 概要

Workshop のサンプルでは設定に環境変数を使用しており、これらは `.env` リポジトリのルートにあるファイルに一元管理されています。これにより、コードを変更せずに簡単にカスタマイズできます。

## クイックスタート

### 1. 前提条件を確認する

```bash
# Check Foundry Local is installed
foundry --version

# Check service is running
foundry server status

# Load a model
foundry run qwen3-0.6b
```

### 2. 環境を設定する

この `.env` ファイルには適切なデフォルト値がすでに設定されています。ほとんどのユーザーは変更する必要はありません。

<strong>任意</strong>: 設定を確認してカスタマイズします:
```bash
# Edit .env file
notepad .env  # Windows
nano .env     # macOS/Linux
```

### 3. 設定を適用する

**Python スクリプトの場合:**
```bash
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
# Environment variables automatically loaded
```

**ノートブックの場合:**
```python
# Restart kernel after .env changes
# Variables are loaded when cells execute
```

## 環境変数リファレンス

### 基本設定

| 変数 | デフォルト値 | 説明 |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | `qwen3-0.6b` | サンプルで使用するデフォルトモデル |
| `FOUNDRY_LOCAL_ENDPOINT` | (空) | 既存の OpenAI 互換サービスに接続 |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | 任意のローカル SDK Web サービスのバインド URL |
| `PYTHONPATH` | Workshop のパス | Python モジュールの検索パス |

**FOUNDRY_LOCAL_ENDPOINT を設定する場合 FOUNDRY_LOCAL_ENDPOINT:**
- リモートの Foundry Local インスタンス
- ループバック以外のホストには HTTPS を使用してください。HTTP が許可されるのは localhost またはループバック IP の場合のみです。

**例:**
```bash
# Local custom bind port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Remote instance
FOUNDRY_LOCAL_ENDPOINT=https://192.168.1.50:<port>/v1
```

### セッション固有の変数

#### セッション 02: RAG パイプライン
| 変数 | デフォルト値 | 用途 |
|----------|---------|---------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | 埋め込みモデル |
| `RAG_QUESTION` | 事前設定済み | テスト用の質問 |

#### セッション 03: ベンチマーク
| 変数 | デフォルト値 | 用途 |
|----------|---------|---------|
| `BENCH_MODELS` | `qwen3-0.6b,qwen2.5-0.5b` | ベンチマーク対象のモデル |
| `BENCH_ROUNDS` | `3` | モデルごとの反復回数 |
| `BENCH_PROMPT` | 事前設定済み | テスト用プロンプト |
| `BENCH_STREAM` | `0` | 最初のトークンまでの遅延を測定 |

#### セッション 04: モデル比較
| 変数 | デフォルト値 | 用途 |
|----------|---------|---------|
| `SLM_ALIAS` | `qwen3-0.6b` | 小規模言語モデル |
| `LLM_ALIAS` | `qwen2.5-7b` | 大規模言語モデル |
| `COMPARE_PROMPT` | 事前設定済み | 比較用プロンプト |
| `COMPARE_RETRIES` | `2` | 再試行回数 |

#### セッション 05: マルチエージェント オーケストレーション
| 変数 | デフォルト値 | 用途 |
|----------|---------|---------|
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | リサーチャーエージェントのモデル |
| `AGENT_MODEL_EDITOR` | `qwen3-0.6b` | エディターエージェントのモデル |
| `AGENT_QUESTION` | 事前設定済み | テスト用の質問 |

### 信頼性の設定

| 変数 | デフォルト値 | 用途 |
|----------|---------|---------|
| `SHOW_USAGE` | `1` | トークン使用量を表示 |
| `RETRY_ON_FAIL` | `1` | 再試行ロジックを有効化 |
| `RETRY_BACKOFF` | `1.0` | 再試行間隔 (秒) |

## 一般的な構成

### 開発環境の設定 (迅速な反復)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen3-0.6b
BENCH_MODELS=qwen3-0.6b
SHOW_USAGE=1
```

### 本番環境の設定 (品質重視)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen2.5-7b
AGENT_MODEL_PRIMARY=phi-4-mini
AGENT_MODEL_EDITOR=qwen2.5-7b
SHOW_USAGE=0
```

### ベンチマーク用の設定
```bash
BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b,qwen2.5-7b
BENCH_ROUNDS=5
BENCH_STREAM=1
```

### マルチエージェントの専門化
```bash
AGENT_MODEL_PRIMARY=qwen3-0.6b        # Small default model
AGENT_MODEL_EDITOR=qwen2.5-7b         # Quality for editing
```

### リモート開発
```bash
FOUNDRY_LOCAL_ENDPOINT=https://dev-server.local:<port>/v1
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
```

## 推奨モデル

### 用途別

**汎用:**
- `phi-4-mini` - 品質と速度のバランスが良好

**高速な応答:**
- `qwen2.5-0.5b` - 非常に高速で、分類に適している
- `phi-4-mini` - 高品質で高速

**高品質:**
- `qwen2.5-7b` - 最高品質だが、より多くのリソースを使用
- `phi-4-mini` - 品質が良く、必要なリソースが少ない

**コード生成:**
- `qwen2.5-coder-0.5b` - コードに特化
- `phi-4-mini` - 汎用的なコーディング

### 利用可能なリソース別

**少ないリソース (< RAM 8 GB):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-0.5b
SLM_ALIAS=qwen2.5-0.5b
LLM_ALIAS=phi-4-mini
```

**中程度のリソース (RAM 8～16 GB):**
```bash
FOUNDRY_LOCAL_ALIAS=phi-4-mini
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-7b
```

**豊富なリソース (RAM 16 GB 以上):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-7b
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-14b
```

## 高度な設定

### カスタム エンドポイント

```bash
# Connect to an existing service
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>

# Remote staging service
FOUNDRY_LOCAL_ENDPOINT=https://staging.internal:<port>/v1

# Remote production service
FOUNDRY_LOCAL_ENDPOINT=https://prod.internal:<port>/v1

# To change the local SDK service's listening address instead:
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>
```

### 温度とサンプリング (コード内で上書き)

```python
# In your scripts/notebooks
os.environ['TEMPERATURE'] = '0.7'
os.environ['TOP_P'] = '0.9'
```

### Azure OpenAI のハイブリッド設定

```bash
# Use local for development
FOUNDRY_LOCAL_ALIAS=phi-4-mini

# Configure Azure for production fallback
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
AZURE_OPENAI_API_KEY=your-key-here
```

Azure クラウドのサンプルでは、一般提供されている Foundry Models v1 API を
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`で使用します。日付付きの `api-version` 設定は必要ありません。
詳しくは [v1 API のライフサイクル](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

## トラブルシューティング

### 環境変数が読み込まれない

**症状:**
- スクリプトで誤ったモデルが使用される
- 接続エラー
- 変数が認識されない

**解決策:**
```bash
# 1. Verify .env exists in repository root
ls -la .env  # macOS/Linux
dir .env     # Windows

# 2. Check file is not .env.txt (Windows)
# Ensure no hidden extension

# 3. For notebooks: Restart kernel
# Kernel > Restart

# 4. For scripts: Check working directory
pwd  # Should be in Workshop or repository root
```

### サービス接続の問題

**症状:**
- 「接続が拒否されました」というエラー
- 「サービスを利用できません」
- タイムアウトエラー

**解決策:**
```bash
# 1. Check service status
foundry server status

# 2. Start if not running
foundry server start

# 3. Verify endpoint
# Check port in status output
foundry server status | grep "Port"

# 4. Update .env if needed
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>
```

### モデルが見つからない

**症状:**
- 「モデルが見つかりません」というエラー
- 「エイリアスが認識されません」

**解決策:**
```bash
# 1. List available models
foundry model list

# 2. Load required model
foundry run phi-4-mini

# 3. Update .env with available model
FOUNDRY_LOCAL_ALIAS=<available-model>
```

### インポートエラー

**症状:**
- 「モジュールが見つかりません」というエラー

**解決策:**

```bash
# 1. Activate virtual environment
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# 2. Install dependencies
pip install -r requirements.txt
```

## 設定のテスト

### 環境変数の読み込みを確認する

```python
# test_env.py
import os
from dotenv import load_dotenv

load_dotenv()

print("Core Configuration:")
print(f"  FOUNDRY_LOCAL_ALIAS: {os.getenv('FOUNDRY_LOCAL_ALIAS')}")
print(f"  FOUNDRY_LOCAL_ENDPOINT: {os.getenv('FOUNDRY_LOCAL_ENDPOINT') or 'auto'}")

print("\nSession 04:")
print(f"  SLM_ALIAS: {os.getenv('SLM_ALIAS')}")
print(f"  LLM_ALIAS: {os.getenv('LLM_ALIAS')}")

print("\nSession 05:")
print(f"  AGENT_MODEL_PRIMARY: {os.getenv('AGENT_MODEL_PRIMARY')}")
print(f"  AGENT_MODEL_EDITOR: {os.getenv('AGENT_MODEL_EDITOR')}")
```

### Foundry Local への接続をテストする

```python
# test_connection.py
import os
from foundry_local_sdk import Configuration, FoundryLocalManager

alias = os.getenv('FOUNDRY_LOCAL_ALIAS', 'qwen3-0.6b')
endpoint = os.getenv('FOUNDRY_LOCAL_BIND_URL', 'http://127.0.0.1:0').rstrip('/')
if endpoint.endswith('/v1'):
    endpoint = endpoint[:-3]

try:
    config = Configuration(
        app_name="edgeai-for-beginners-workshop",
        web=Configuration.WebService(urls=endpoint),
    )
    FoundryLocalManager.initialize(config)
    manager = FoundryLocalManager.instance
    model = manager.catalog.get_model(alias)
    if model is None:
        raise ValueError(f"Model {alias!r} was not found in the catalog")
    model.download()
    model.load()
    manager.start_web_service()
    print(f"✓ Connected to {manager.urls[0]}/v1")
    print(f"✓ Model: {model.id}")
except Exception as e:
    print(f"✗ Connection failed: {e}")
```

## セキュリティのベストプラクティス

### 1. シークレットを絶対にコミットしない

```bash
# .gitignore should include:
.env
.env.local
*.key
```

### 2. .env ファイルを分けて使用する

```bash
.env              # Default configuration
.env.local        # Local overrides (gitignored)
.env.production   # Production config (secure storage)
```

### 3. API キーをローテーションする

```bash
# For Azure OpenAI or other cloud services
# Regularly rotate keys and update .env
```

### 4. 環境ごとに設定を使い分ける

```bash
# Connect to an existing development service
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1

# Or bind the local SDK web service to a custom port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Production (use secrets management)
FOUNDRY_LOCAL_ENDPOINT=${PROD_FOUNDRY_ENDPOINT}
```

## SDK ドキュメント

- <strong>メインリポジトリ</strong>: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **API ドキュメント**: 最新情報については SDK リポジトリを確認してください

## その他のリソース

- `QUICK_START.md` - はじめにガイド
- `Workshop/samples/*/README.md` - サンプル別ガイド

---

<strong>最終更新日</strong>: 2025-01-08  
<strong>バージョン</strong>: 2.0  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->