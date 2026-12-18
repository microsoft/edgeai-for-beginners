# セッション 6：Foundry Local – モデルをツールとして活用

## 概要

モデルをローカル AI オペレーティングレイヤー内で組み合わせ可能なツールとして扱います。このセッションでは、複数の特化型 SLM を連鎖させる方法を紹介します。/LLM 呼び出しを連鎖させ、タスクを選択的にルーティングし、アプリケーションに統合 SDK インターフェイスを公開します。軽量なモデルルーターとタスクプランナーを構築してアプリのスクリプトに統合し、本番ワークロード向けに Azure AI Foundry へスケールする方法を概説します。

## 学習目標

- <strong>概念化する</strong> 宣言された機能を持つアトミックなツールとしてのモデル
- <strong>ルーティングする</strong> 意図に基づくリクエストの / ヒューリスティックなスコアリング
- <strong>連鎖させる</strong> 複数ステップのタスクにおける出力を (分解 → 解決 → 改良)
- <strong>統合する</strong> 下流アプリケーション向けの統合クライアント API
- <strong>スケールする</strong> 設計をクラウドへ (同じ OpenAI 互換のコントラクト)

## 前提条件

- セッション 1～5 の完了
- 複数のローカルモデルをキャッシュ済み (例： `phi-4-mini`, `qwen2.5-coder-0.5b`, `qwen2.5-0.5b`)

### クロスプラットフォーム環境のスニペット

Windows PowerShell：
```powershell
py -m venv .venv
 .\.venv\Scripts\Activate.ps1
pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

macOS / Linux：
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

リモート/macOS からの VM サービスアクセス：
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## デモの流れ (30 分)

### 1. ツール機能の宣言 (5 分)

作成する `samples/06-tools/models_catalog.py`:

```python
CATALOG = {
  "phi-4-mini": {
    "capabilities": ["general", "reasoning", "summarize"],
    "priority": 2
  },
  "qwen2.5-coder-0.5b": {
    "capabilities": ["code", "refactor", "explain_code"],
    "priority": 1
  },
  "qwen2.5-0.5b": {
    "capabilities": ["fast", "classification", "lightweight"],
    "priority": 3
  }
}
```

### 2. 意図の検出とルーティング (8 分)

作成する `samples/06-tools/router.py`:

```python
#!/usr/bin/env python3
"""Model-as-tool router using Foundry Local OpenAI-compatible endpoint."""
from openai import OpenAI
from models_catalog import CATALOG
import re

client = OpenAI(base_url="http://localhost:<port>/v1", api_key="not-needed")

INTENT_RULES = [
  (re.compile(r"code|function|refactor|bug|optimi", re.I), "code"),
  (re.compile(r"summari|abstract|tl;dr", re.I), "summarize"),
  (re.compile(r"classif|label|category", re.I), "classification"),
]

def detect_intent(prompt: str) -> str:
    for pat, intent in INTENT_RULES:
        if pat.search(prompt):
            return intent
    return "general"

def select_model(intent: str) -> str:
    # Score catalog: capability match first, then priority
    scored = []
    for name, meta in CATALOG.items():
        caps = meta["capabilities"]
        match = intent in caps
        scored.append((name, match, meta["priority"]))
    # Sort: match True first, then lowest priority value
    scored.sort(key=lambda t: (not t[1], t[2]))
    return scored[0][0]

def run(prompt: str):
    intent = detect_intent(prompt)
    model = select_model(intent)
    messages = [{"role": "user", "content": prompt}]
    max_tokens = 400
    if "qwen3" in model.casefold():
        # Ask Qwen3 for a direct answer and leave room for visible text.
        messages[0]["content"] += "\n/no_think"
        max_tokens = max(max_tokens, 512)

    resp = client.chat.completions.create(
        model=model,
        messages=messages,
        max_tokens=max_tokens,
        temperature=0.5
    )
    choice = resp.choices[0]
    output = choice.message.content or ""
    if choice.finish_reason == "length":
        print("[WARN] The response may be incomplete because it reached its output limit.")
    elif not output.strip():
        print("[WARN] The model returned no visible answer.")
    return {"intent": intent, "model": model, "output": output}

if __name__ == "__main__":
    tests = [
        "Refactor this Python function for readability",
        "Summarize the importance of local AI governance",
        "Classify this feedback: 'The UI is slow and confusing'"
    ]
    for t in tests:
        r = run(t)
        print(f"Prompt: {t}\nModel: {r['model']} (intent={r['intent']})\nOutput: {r['output'][:160]}...\n")
```

### 3. 複数ステップのタスク連鎖 (7 分)

作成する `samples/06-tools/pipeline.py`:

```python
#!/usr/bin/env python3
"""Multi-step pipeline: plan -> solve -> refine using specialized models."""
from openai import OpenAI
from router import detect_intent, select_model

client = OpenAI(base_url="http://localhost:<port>/v1", api_key="not-needed")

def chat(model, content, temp=0.4):
    r = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": content}],
        max_tokens=350,
        temperature=temp
    )
    return r.choices[0].message.content

def pipeline(task: str):
    plan_model = select_model("general")
    plan = chat(plan_model, f"Break the task into 3 ordered steps. Task: {task}")
    steps = [s for s in plan.split('\n') if s.strip()][:3]
    outputs = []
    for step in steps:
        intent = detect_intent(step)
        model = select_model(intent)
        out = chat(model, step)
        outputs.append((step, model, out))
    refine_model = select_model("summarize")
    combined = '\n'.join(o[2] for o in outputs)
    refined = chat(refine_model, f"Condense results into a cohesive answer:\n{combined}")
    return {"plan": plan, "steps": outputs, "final": refined}

if __name__ == '__main__':
    result = pipeline("Generate a refactored version of a slow Python loop and summarize performance gains.")
    print("PLAN:\n", result['plan'])
    print("FINAL:\n", result['final'][:400])
```

### 4. スタータープロジェクト：適応 `06-models-as-tools` (5 分)

機能強化：
- ストリーミングトークンのサポートを追加 (段階的な UI 更新)
- 信頼度スコアリングを追加：語彙の重複またはプロンプトの評価基準
- トレース JSON をエクスポート (意図 → モデル → レイテンシ → トークン使用量)
- 繰り返されるサブステップでキャッシュを再利用する機能を実装

### 5. Azure へのスケーリングパス (5 分)

| レイヤー | ローカル (Foundry) | クラウド (Azure AI Foundry) | 移行戦略 |
|-------|-----------------|--------------------------|---------------------|
| ルーティング | ヒューリスティックな Python | 永続的なマイクロサービス | コンテナー化して API をデプロイ |
| モデル | SLM をキャッシュ | マネージドデプロイ | ローカル名をデプロイ ID に対応付け |
| 可観測性 | CLI 統計/手動 | 一元化されたログとメトリクス | 構造化されたトレースイベントを追加 |
| セキュリティ | ローカルホストのみ | Azure 認証 / ネットワーク | シークレット用のキーコンテナーを導入 |
| コスト | デバイスリソース | 従量課金 | 予算のガードレールを追加 |

## 検証チェックリスト

```powershell
foundry run phi-4-mini
foundry run qwen2.5-coder-0.5b
python samples/06-tools/router.py
python samples/06-tools/pipeline.py
```

意図に基づくモデル選択と、最終的に改良された出力が得られることを確認します。

## トラブルシューティング

| 問題 | 原因 | 修正方法 |
|---------|-------|-----|
| すべてのタスクが同じモデルにルーティングされる | ルールが不十分 | 拡充する INTENT_RULES 正規表現セット |
| パイプラインが途中で失敗する | モデルが読み込まれていない | 実行する `foundry run <model>` |
| 出力の一貫性が低い | 改良フェーズがない | 要約を追加する/検証パス |

## 参考資料

- Foundry Local SDK： https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- Azure AI Foundry ドキュメント： https://learn.microsoft.com/azure/ai-foundry
- プロンプト品質のパターン：セッション 2 を参照

---

<strong>セッション時間</strong>: 30 分  
<strong>難易度</strong>: 上級

## サンプルシナリオとワークショップの対応付け

| ワークショップスクリプト / ノートブック | シナリオ | 目的 | データセット / カタログソース |
|------------------------------|----------|-----------|---------------------------|
| `samples/session06/models_router.py` / `notebooks/session06_models_router.ipynb` | 複数の意図が混在するプロンプトに対応する開発者アシスタント (リファクタリング、要約、分類) | ヒューリスティックな意図 → モデルエイリアスのルーティングとトークン使用量 | インライン `CATALOG` + 正規表現 `RULES` |
| `samples/session06/models_pipeline.py` / `notebooks/session06_models_pipeline.ipynb` | 複雑なコーディング支援タスクのための複数ステップの計画と改良 | 分解 → 特化型の実行 → 要約・改良ステップ | 同じ `CATALOG`；ステップは計画の出力から導出 |

### シナリオの説明
エンジニアリングの生産性向上ツールが、コードのリファクタリング、アーキテクチャに関するメモの要約、フィードバックの分類など、さまざまなタスクを受け取ります。レイテンシとリソース使用量を最小限に抑えるため、小型の汎用モデルが計画と要約を行い、コード特化モデルがリファクタリングを担当し、分類機能を備えた軽量モデルがフィードバックにラベルを付けます。パイプラインスクリプトでは連鎖と改良を示し、ルータースクリプトでは適応型の単一プロンプトルーティングを切り離して実装します。

### カタログのスナップショット
```python
CATALOG = {
    "phi-4-mini": {"capabilities": ["general", "summarize"], "priority": 2},
    "qwen2.5-coder-0.5b": {"capabilities": ["code", "refactor"], "priority": 1},
    "qwen2.5-0.5b": {"capabilities": ["classification", "fast"], "priority": 3}
}
```

### テストプロンプトの例
```json
[
    "Refactor this Python function for readability",
    "Summarize the importance of small language models",
    "Classify this feedback: The UI is slow but pretty",
    "Generate a refactored version of a slow Python loop and summarize performance gains."
]
```

### トレースの拡張 (任意)
ステップごとのトレース JSON 行を追加： `models_pipeline.py`:
```python
trace.append({
    "step": step_idx,
    "intent": intent,
    "alias": alias,
    "latency_ms": round((end-start)*1000,2),
    "tokens": getattr(usage,'total_tokens',None)
})
```

### エスカレーションのヒューリスティック (アイデア)
計画に「最適化」「セキュリティ」などのキーワード、またはステップの長さが含まれる場合 > 280 文字 → より大きなモデルにエスカレーション (例： `gpt-oss-20b`) そのステップのみ。

### 任意の機能強化

| 領域 | 機能強化 | 価値 | ヒント |
|------|-------------|-------|------|
| キャッシュ | マネージャーとクライアントオブジェクトを再利用 | レイテンシの低減、オーバーヘッドの削減 | 使用する `workshop_utils.get_client` |
| 使用状況メトリクス | トークン数とステップごとのレイテンシを記録 | プロファイリングと最適化 | ルーティングされた呼び出しごとに時間を計測し、トレースリストに保存 |
| 適応型ルーティング | 信頼度 / コストを考慮 | 品質とコストのより良いトレードオフ | スコアリングを追加：プロンプトが > N 文字、または正規表現がドメインに一致する場合は、より大きなモデルにエスカレーション |
| 動的な機能レジストリ | カタログをホットリロード | 再起動や再デプロイが不要 | 読み込む `catalog.json` 実行時に読み込み、ファイルのタイムスタンプを監視 |
| フォールバック戦略 | 障害時の堅牢性 | 可用性の向上 | プライマリを試し、例外発生時はフォールバックエイリアスを使用 |
| ストリーミングパイプライン | 早期のフィードバック | UX の向上 | 各ステップをストリーミングし、最終改良用の入力をバッファリング |
| ベクトル意図埋め込み | より精緻なルーティング | 意図の精度向上 | プロンプトを埋め込み、クラスタリングして重心を機能に対応付け |
| トレースのエクスポート | 監査可能な連鎖 | コンプライアンス/レポート | JSON 行を出力：ステップ、意図、モデル、 latency_ms、トークン |
| コストシミュレーション | クラウド移行前の見積もり | 予算計画 | 仮想コストを割り当てる/モデルごとのトークン単価とタスクごとの合計 |
| 決定論的モード | 再現性 | 安定したベンチマーク | 環境変数： `temperature=0`、ステップ数を固定 |

#### トレース構造の例

```python
trace.append({
  "step": idx,
  "intent": intent,
  "alias": alias,
  "latency_ms": round((end-start)*1000,2),
  "tokens": getattr(usage,'total_tokens',None)
})
```

#### 適応型エスカレーションの概要

```python
if len(prompt) > 280 or 'compliance' in prompt.lower():
    # escalate to larger reasoning model if available
    alias = 'gpt-oss-20b'
```

#### モデルカタログのホットリロード

```python
import json, time, os
CATALOG_PATH = 'catalog.json'
last_mtime = 0
def get_catalog():
    global last_mtime, CATALOG
    m = os.path.getmtime(CATALOG_PATH)
    if m != last_mtime:
        CATALOG = json.load(open(CATALOG_PATH))
        last_mtime = m
    return CATALOG
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->