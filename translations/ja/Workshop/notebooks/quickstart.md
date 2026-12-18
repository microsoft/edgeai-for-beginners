# ワークショップノートブック - クイックスタートガイド

## 目次

- [前提条件](#prerequisites)
- [初期設定](#initial-setup)
- [セッション 04：モデルの比較](#session-04-model-comparison)
- [セッション 05：マルチエージェントオーケストレーター](#session-05-multi-agent-orchestrator)
- [セッション 06：インテントベースのモデルルーティング](#session-06-intent-based-model-routing)
- [環境変数](#environment-variables)
- [よく使うコマンド](#common-commands)

---

## 前提条件

### 1. Foundry Local をインストールする

**Windows:**
```bash
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**インストールを確認する:**
```bash
foundry --version
```

### 2. Python の依存関係をインストールする

```bash
cd Workshop
pip install -r requirements.txt
```

または個別にインストールします：
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0" numpy requests
```

---

## 初期設定

### Foundry Local サービスを起動する

**ノートブックを実行する前に必須:**

```bash
# Start the service
foundry server start

# Verify it's running
foundry server status
```

期待される出力：
```
✅ Service started successfully
Endpoint: http://localhost:<port>
```

### モデルをダウンロードして読み込む

ノートブックでは、既定で次のモデルを使用します：

```bash
# Download models (first time only - may take several minutes)
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini
foundry model download qwen2.5-0.5b

# Load models into memory
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

### 設定を確認する

```bash
# List loaded models
foundry model list

# Check service health
curl http://localhost:<port>/v1/models
```

---

## セッション 04：モデルの比較

### 目的
小規模言語モデルのパフォーマンスを比較する (SLM) と大規模言語モデルのパフォーマンスを比較する (LLM).

### クイックセットアップ

```bash
# Start service (if not already running)
foundry server start

# Load required models
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

### ノートブックの実行

1. <strong>開く</strong> `session04_model_compare.ipynb` を VS Code または Jupyter で
2. <strong>カーネルを再起動</strong> (カーネル → カーネルを再起動)
3. <strong>すべてのセルを実行</strong> 順番に

### 主要な設定

**既定のモデル:**
- **SLM:** `phi-4-mini` (~4GB の RAM、高速)
- **LLM:** `qwen2.5-1.5b` (~3GB の RAM、メモリ最適化)

**環境変数 (任意):**
```python
import os
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'
```

### 期待される出力

```
================================================================================
COMPARISON SUMMARY
================================================================================
Alias                Latency(s)      Tokens     Route
--------------------------------------------------------------------------------
phi-4-mini           1.234           150        chat.completions
qwen2.5-1.5b           2.456           180        chat.completions
================================================================================

💡 SLM is 1.99x faster than LLM for this prompt
```

### カスタマイズ

**別のモデルを使用する:**
```python
os.environ['SLM_ALIAS'] = 'phi-3.5-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
```

**カスタムプロンプト:**
```python
os.environ['COMPARE_PROMPT'] = 'Explain quantum computing in simple terms'
```

### 検証チェックリスト

- [ ] セル 12 に正しいモデルが表示される (phi-4-mini、qwen2.5-1.5b)
- [ ] セル 12 に正しいエンドポイントが表示される (ポート <port>)
- [ ] セル 16 の診断に合格する (✅ サービスが実行中)
- [ ] セル 20 の実行前チェックに合格する (両方のモデルが正常)
- [ ] セル 22 の比較がレイテンシ値とともに完了する
- [ ] セル 24 の検証に「🎉 すべてのチェックに合格」と表示される!

### 所要時間
- **初回実行:** 5～10 分 (モデルのダウンロードを含む)
- **2 回目以降の実行:** 1～2 分

---

## セッション 05：マルチエージェントオーケストレーター

### 目的
Foundry Local SDK を使用したマルチエージェント連携を実演します。エージェントが協力して、より洗練された出力を作成します。

### クイックセットアップ

```bash
# Start service
foundry server start

# Load models
foundry run phi-4-mini  # Primary model
foundry run qwen2.5-7b  # Optional: higher quality editor
```

### ノートブックの実行

1. <strong>開く</strong> `session05_agents_orchestrator.ipynb`
2. <strong>カーネルを再起動</strong>
3. <strong>すべてのセルを実行</strong> 順番に

### 主要な設定

**既定の設定 (両方のエージェントで同じモデルを使用):**
```python
PRIMARY_ALIAS = 'phi-4-mini'
EDITOR_ALIAS = 'phi-4-mini'  # Uses same model
```

**詳細設定 (異なるモデル):**
```python
import os
os.environ['AGENT_MODEL_PRIMARY'] = 'phi-4-mini'     # Fast for research
os.environ['AGENT_MODEL_EDITOR'] = 'qwen2.5-7b'      # High quality for editing
```

### アーキテクチャ

```
User Question
    ↓
Researcher Agent (phi-4-mini)
  → Gathers bullet points
    ↓
Editor Agent (phi-4-mini or qwen2.5-7b)
  → Refines into executive summary
    ↓
Final Output
```

### 期待される出力

```
================================================================================
[Pipeline] Question: Explain why edge AI matters for compliance.
================================================================================

[Stage 1: Research]
Output: • Edge AI processes data locally, reducing transmission...

[Stage 2: Editorial Refinement]
Output: Executive Summary: Edge AI enhances compliance by keeping data...

[FINAL OUTPUT]
Executive Summary: Edge AI enhances compliance by keeping sensitive data
on-premises and reduces latency through local processing.

[METADATA]
Models used: {'researcher': 'phi-4-mini', 'editor': 'phi-4-mini'}
```

### 拡張

**エージェントを追加する:**
```python
critic = Agent(
    name='Critic',
    system='Review content for accuracy',
    client=client,
    model_id=model_id
)
```

**バッチテスト:**
```python
test_questions = [
    "What are benefits of local AI?",
    "How does RAG improve accuracy?",
]

for q in test_questions:
    result = pipeline(q, verbose=False)
    print(result['final'])
```

### 所要時間
- **初回実行:** 3～5 分
- **2 回目以降の実行:** 質問ごとに 1～2 分

---

## セッション 06：インテントベースのモデルルーティング

### 目的
検出されたインテントに基づいて、プロンプトを専門モデルにインテリジェントにルーティングします。

### クイックセットアップ

```bash
# Start service
foundry server start

# Load all routing models (CPU variants recommended)
foundry run qwen3-0.6b
foundry run phi-4-mini
foundry run phi-3.5-mini
```

**注:** セッション 06 では、互換性を最大限に高めるため、既定で CPU モデルを使用します。

### ノートブックの実行

1. <strong>開く</strong> `session06_models_router.ipynb`
2. <strong>カーネルを再起動</strong>
3. <strong>すべてのセルを実行</strong> 順番に

### 主要な設定

**既定のカタログ (CPU モデル):**
```python
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

**代替 (GPU モデル):**
```python
# Uncomment GPU catalog in Cell #6 if you have sufficient VRAM (8GB+)
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

### インテント検出

ルーターは正規表現パターンを使用してインテントを検出します：

| インテント | パターンの例 | ルーティング先 |
|--------|-----------------|-----------|
| `code` | 「refactor」、「implement function」 | phi-3.5-mini |
| `classification` | 「categorize」、「classify this」 | qwen2.5-0.5b |
| `summarize` | 「summarize」、「tl;dr」 | qwen3-0.6b |
| `general` | その他すべて | qwen3-0.6b |

### 期待される出力

```
✓ Using CPU-optimized models (default configuration)
  Models: qwen3-0.6b, qwen2.5-0.5b, phi-3.5-mini

Routing prompts to specialized models...
============================================================

Prompt: Refactor this Python function for readability
  Intent: code           | Model: phi-3.5-mini
  Output: Here's a refactored version...
  Tokens: 156

Prompt: Categorize this email as urgent or normal
  Intent: classification | Model: qwen2.5-0.5b
  Output: Category: Normal
  Tokens: 45

✓ Success! All prompts routed correctly.
```

### カスタマイズ

**カスタムインテントを追加する:**
```python
import re

# Add to RULES
RULES.append((re.compile('translate|翻译', re.I), 'translation'))

# Add capability to catalog
CATALOG['qwen3-0.6b']['capabilities'].append('translation')
```

**トークン追跡を有効にする:**
```python
import os
os.environ['SHOW_USAGE'] = '1'
```

### GPU モデルに切り替える

VRAM が 8GB 以上ある場合：

1. 「 **セル #6**, で CPU カタログをコメントアウトする
2. GPU カタログのコメントアウトを解除する
3. GPU モデルを読み込む：
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-0.5b
   foundry run phi-3.5-mini
   ```
4. カーネルを再起動してノートブックを再実行する

### 所要時間
- **初回実行:** 5～10 分 (モデルの読み込み)
- **2 回目以降の実行:** テストごとに 30～60 秒

---

## 環境変数

### グローバル設定

Jupyter を起動する前に設定する/VS Code：

**Windows (コマンドプロンプト):**
```cmd
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
set SHOW_USAGE=1
set RETRY_ON_FAIL=1
```

**Windows (PowerShell):**
```powershell
$env:FOUNDRY_LOCAL_ENDPOINT="http://localhost:<port>/v1"
$env:SHOW_USAGE="1"
$env:RETRY_ON_FAIL="1"
```

**macOS/Linux:**
```bash
export FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
export SHOW_USAGE=1
export RETRY_ON_FAIL=1
```

### ノートブック内の設定

任意のノートブックの冒頭で設定します：

```python
import os

# Foundry Local configuration
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'

# Model selection
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'

# Agent models
os.environ['AGENT_MODEL_PRIMARY'] = 'phi-4-mini'
os.environ['AGENT_MODEL_EDITOR'] = 'qwen2.5-7b'

# Debugging
os.environ['SHOW_USAGE'] = '1'       # Show token usage
os.environ['RETRY_ON_FAIL'] = '1'    # Enable retries
os.environ['RETRY_BACKOFF'] = '2.0'  # Retry delay
```

---

## よく使うコマンド

### サービス管理

```bash
# Start service
foundry server start

# Check status
foundry server status

# Stop service
foundry server stop

# View logs
foundry server logs
```

### モデル管理

```bash
# List all available models in catalog
foundry model list

# List loaded models
foundry model list

# Download a model
foundry model download phi-4-mini

# Load a model
foundry run phi-4-mini

# Unload a model
foundry model unload phi-4-mini

# Remove a model
foundry cache remove phi-4-mini

# Get model info
foundry model info phi-4-mini
```

### エンドポイントのテスト

```bash
# Check service health
curl http://localhost:<port>/health

# List available models via API
curl http://localhost:<port>/v1/models

# Test model completion
# Use the exact variant ID returned by /v1/models, not the catalog alias.
curl http://localhost:<port>/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "qwen3-0.6b-generic-cpu:4",
    "messages": [{"role":"user","content":"Hello"}],
    "max_tokens": 50
  }'
```

### 診断コマンド

```bash
# Check everything
foundry --version
foundry server status
foundry model list
foundry device info

# GPU status (NVIDIA)
nvidia-smi

# NPU status (Qualcomm)
foundry device info
```

---

## ベストプラクティス

### ノートブックを開始する前に

1. **サービスが実行中か確認する:**
   ```bash
   foundry server status
   ```

2. **モデルが読み込まれていることを確認する:**
   ```bash
   foundry model list
   ```

3. <strong>ノートブックのカーネルを再起動する</strong> 再実行する場合

4. <strong>すべての出力を消去する</strong> クリーンな状態で実行するため

### リソース管理

1. **既定では CPU モデルを使用する** 互換性のため
2. **GPU モデルに切り替える** VRAM が 8GB 以上ある場合のみ
3. **他の GPU アプリケーションを終了する** 実行前に
4. <strong>サービスを実行したままにする</strong> ノートブックのセッション間も
5. <strong>リソース使用量を監視する</strong> タスクマネージャーで / nvidia-smi

### トラブルシューティング

1. <strong>まず必ずサービスを確認する</strong> コードのデバッグを始める前に
2. <strong>カーネルを再起動する</strong> 古い設定が表示される場合
3. <strong>診断セルを再実行する</strong> 変更を加えた後に
4. <strong>モデル名を確認する</strong> 読み込まれているモデルと一致すること
5. <strong>エンドポイントのポートを確認する</strong> サービスの状態と一致すること

---

## クイックリファレンス：モデルのエイリアス

### よく使うモデル

| エイリアス | サイズ | 最適な用途 | RAM/VRAM | バリエーション |
|-------|------|----------|----------|----------|
| `phi-4-mini` | ~4B | 一般的なチャット、要約 | 4～6GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `phi-3.5-mini` | ~3.5B | コード生成、リファクタリング | 3～5GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `qwen2.5-1.5b` | ~3B | 一般的なタスク、効率性 | 3～4GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-1.5b` | ~1.5B | 高速、低リソース | 2～3GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-0.5b` | ~0.5B | 分類、最小限のリソース | 1～2GB | `-cpu`, `-cuda-gpu` |

### バリエーションの命名

- <strong>ベース名</strong> (例： `phi-4-mini`)：ハードウェアに最適なバリエーションを自動選択します
- **`-cpu`**: CPU 最適化版。あらゆる環境で動作
- **`-cuda-gpu`**: NVIDIA GPU 最適化版。VRAM が 8GB 以上必要
- **`-npu`**: Qualcomm NPU 最適化版。NPU ドライバーが必要

**推奨:** ベース名を使用し (サフィックスを付けずに) Foundry Local に最適なバリエーションを自動選択させます。

---

## 成功の目安

次の状態が確認できれば準備完了です：

✅ `foundry server status` に「running」と表示される
✅ `foundry model list` に必要なモデルが表示される
✅ 正しいエンドポイントでサービスにアクセスできる
✅ ヘルスチェックが 200 OK を返す
✅ ノートブックの診断セルに合格する
✅ 出力に接続エラーがない

---

## ヘルプを得る

### ドキュメント
- <strong>メインリポジトリ</strong>: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **CLI リファレンス**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- <strong>トラブルシューティング</strong>: 参照先： `troubleshooting.md` このディレクトリ内

### GitHub の問題
- https://github.com/microsoft/Foundry-Local/issues
- https://github.com/microsoft/edgeai-for-beginners/issues

---

**最終更新日:** 2025年10月8日
**バージョン:** ワークショップノートブック 2.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->