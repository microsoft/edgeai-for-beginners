# ワークショップサンプル — クイックリファレンス

<strong>最終更新日</strong>: 2025年10月8日

---

## 🚀 クイックスタート

```bash
# 1. Ensure Foundry Local is running
foundry server status
foundry run qwen3-0.6b

# 2. Install dependencies
pip install -r Workshop/requirements.txt

# 3. Run a sample
cd Workshop/samples
python -m session01.chat_bootstrap "What is edge AI?"
```

---

## 📂 サンプルの概要

| セッション | サンプル | 目的 | 所要時間 |
|---------|--------|---------|------|
| 01 | `chat_bootstrap.py` | 基本的なチャット + ストリーミング | ~30秒 |
| 02 | `rag_pipeline.py` | 埋め込みを使ったRAG | ~45秒 |
| 02 | `rag_eval_ragas.py` | RAGの評価 | ~60秒 |
| 03 | `benchmark_oss_models.py` | モデルのベンチマーク | ~2分 |
| 04 | `model_compare.py` | SLMとLLMの比較 | ~45秒 |
| 05 | `agents_orchestrator.py` | マルチエージェントシステム | ~60秒 |
| 06 | `models_router.py` | インテントルーティング | ~45秒 |
| 06 | `models_pipeline.py` | マルチステップパイプライン | ~60秒 |

---

## 🛠️ 環境変数

### 必須
```bash
# Choose model
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b

# Connect to an existing service (optional)
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1

# Or bind the local SDK service to a custom port
set FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Show token usage
set SHOW_USAGE=1
```

### セッション固有
```bash
# Session 02: RAG
set RAG_QUESTION="What is local inference?"
set EMBED_MODEL=sentence-transformers/all-MiniLM-L6-v2

# Session 03: Benchmarking
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=3
set BENCH_STREAM=1

# Session 04: Comparison
set SLM_ALIAS=qwen3-0.6b
set LLM_ALIAS=qwen2.5-7b

# Session 05: Agents
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_QUESTION="Why use edge AI?"

# Session 06: Pipeline
set PIPELINE_TASK="Your task here"
```

---

## ✅ 検証とテスト

```bash
# Validate syntax and imports
python scripts/validate_samples.py

# Validate specific session
python scripts/validate_samples.py --session 01

# Run smoke tests
python scripts/test_samples.py --quick

# Verbose testing
python scripts/test_samples.py --verbose
```

---

## 🐛 トラブルシューティング

### 接続エラー
```bash
# Check Foundry Local
foundry server status

# Start if needed
foundry server start
foundry run qwen3-0.6b
```

### インポートエラー
```bash
# Install missing dependencies
pip install sentence-transformers ragas==0.4.4 datasets

# Or install all
pip install -r Workshop/requirements.txt
```

### モデルが見つからない
```bash
# List available models
foundry model list

# Download model
foundry model download qwen3-0.6b
```

### パフォーマンスが遅い
```bash
# Use smaller model
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b

# Reduce benchmark rounds
set BENCH_ROUNDS=1
```

---

## 📖 よく使われるパターン

### 基本的なチャット
```python
from workshop_utils import chat_once

text, usage = chat_once(
    'phi-4-mini',
    messages=[{"role": "user", "content": "Hello"}],
    max_tokens=100,
    temperature=0.7
)
```

### クライアントの取得
```python
from workshop_utils import get_client

manager, client, model_id = get_client(
    alias='phi-4-mini',
    endpoint=None  # Auto-detect
)
```

### エラー処理
```python
try:
    manager, client, model_id = get_client(alias)
except Exception as e:
    print(f"[ERROR] Failed: {e}")
    print("[INFO] Check: foundry server status")
    sys.exit(1)
```

### ストリーミング
```python
stream = client.chat.completions.create(
    model=model_id,
    messages=messages,
    stream=True
)

for chunk in stream:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
```

---

## 📊 モデルの選択

| モデル | サイズ | 最適な用途 | 速度 |
|-------|------|----------|-------|
| `qwen2.5-0.5b` | 0.5B | 高速な分類 | ⚡⚡⚡ |
| `qwen2.5-coder-0.5b` | 0.5B | 手早いコード生成 | ⚡⚡⚡ |
| `qwen3-1.7b` | 1.7B | 創作的な文章作成 | ⚡⚡ |
| `phi-3.5-mini` | 3.5B | コード、リファクタリング | ⚡⚡ |
| `qwen3-0.6b` | 0.6B | 汎用、要約 | ⚡⚡⚡ |
| `phi-4-mini` | 4B | 汎用、要約 | ⚡⚡ |
| `qwen2.5-7b` | 7B | 複雑な推論 | ⚡ |

---

## 🔗 リソース

- **SDKドキュメント**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- <strong>クイックリファレンス</strong>: `Workshop/FOUNDRY_SDK_QUICKREF.md`

---

## 💡 ヒント

1. <strong>クライアントをキャッシュする</strong>: `workshop_utils` が自動でキャッシュします
2. <strong>小さいモデルを使う</strong>: テストでは `qwen3-0.6b` から始めましょう
3. <strong>使用状況の統計情報を有効にする</strong>: トークンを追跡するには `SHOW_USAGE=1` を設定します
4. <strong>バッチ処理</strong>: 複数のプロンプトを順番に処理する
5. **下げる max_tokens**: 応答をすばやく返す場合のレイテンシが低減します

---

## 🎯 サンプルのワークフロー

### すべてをテスト
```bash
python scripts/validate_samples.py
python scripts/test_samples.py --quick
```

### モデルのベンチマーク
```bash
cd samples
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=3
python -m session03.benchmark_oss_models
```

### RAGパイプライン
```bash
cd samples
set RAG_QUESTION="What is RAG?"
python -m session02.rag_pipeline
```

### マルチエージェントシステム
```bash
cd samples
set AGENT_QUESTION="Why edge AI for healthcare?"
python -m session05.agents_orchestrator
```

---

<strong>クイックヘルプ</strong>: 任意のサンプルを次の方法で実行します： `--help` ディレクトリにある `samples` またはdocstringを確認してください：
```bash
python -c "import session01.chat_bootstrap; help(session01.chat_bootstrap)"
```

---

**すべてのサンプルは、Foundry Local SDKのベストプラクティスに沿って2025年10月に更新されました ✨** ✨

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->