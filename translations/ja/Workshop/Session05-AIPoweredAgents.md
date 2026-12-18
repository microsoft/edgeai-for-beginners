# セッション5：Foundry LocalでAIエージェントをすばやく構築

## 概要

Foundry Localの低レイテンシでプライバシーを保護するランタイムを活用し、複数の役割を持つAIエージェントを設計して連携させます。エージェントの役割、メモリ戦略、ツール呼び出しのパターン、実行グラフを定義します。このセッションでは、ChainlitやLangGraphで拡張できるスキャフォールディングのパターンを紹介します。既存のエージェントアーキテクチャのサンプルを拡張するスタータープロジェクトに、メモリの永続化と評価フックを追加します。

## 学習目標

- <strong>役割を定義する</strong>: システムプロンプトと機能の境界
- <strong>メモリを実装する</strong>: 短期 (会話)、長期 (ベクトル / ファイル)、一時的なスクラッチパッド
- <strong>ワークフローを構築する</strong>: 順次実行、分岐、並列実行するエージェントのステップ
- <strong>ツールを統合する</strong>: 軽量な関数ツール呼び出しパターン
- <strong>評価する</strong>: 基本的なトレースとルーブリックに基づく結果のスコアリング

## 前提条件

- セッション1～4を完了していること
- Pythonと `foundry-local-sdk`, `openai`（任意） `chainlit`
- ローカルモデルが稼働していること (最低 `qwen3-0.6b`)

### クロスプラットフォーム環境のスニペット

Windows：
```powershell
py -m venv .venv
 .\.venv\Scripts\Activate.ps1
pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

macOS：
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

macOSからリモートのWindowsホストサービスに対してエージェントを実行する場合：
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## デモの流れ (30分)

### 1. エージェントの役割とメモリを定義 (7分)

作成する `samples/05-agents/agents_core.py`:

```python
#!/usr/bin/env python3
"""Minimal multi-agent scaffolding using Foundry Local (OpenAI-compatible)."""
from openai import OpenAI
from dataclasses import dataclass, field
from typing import List, Dict, Any, Callable
import time, json

client = OpenAI(base_url="http://localhost:<port>/v1", api_key="not-needed")

@dataclass
class AgentMessage:
    role: str
    content: str
    meta: Dict[str, Any] = field(default_factory=dict)

@dataclass
class Agent:
    name: str
    system_prompt: str
    tools: Dict[str, Callable] = field(default_factory=dict)
    memory: List[AgentMessage] = field(default_factory=list)

    def remember(self, role: str, content: str, **meta):
        self.memory.append(AgentMessage(role=role, content=content, meta=meta))

    def context(self, window:int=8):
        recent = self.memory[-window:]
        msgs = [ {"role": "system", "content": self.system_prompt}]
        msgs += [ {"role": m.role, "content": m.content} for m in recent ]
        return msgs

    def act(self, user_input: str, model: str = "qwen3-0.6b", temperature: float=0.4):
        self.remember("user", user_input)
        resp = client.chat.completions.create(
            model=model,
            messages=self.context() + [{"role": "user", "content": user_input}],
            temperature=temperature,
            max_tokens=400
        )
        answer = resp.choices[0].message.content
        self.remember("assistant", answer, model=model)
        return answer

researcher = Agent(
    name="Researcher",
    system_prompt="You gather factual, structured insights concisely."
)
writer = Agent(
    name="Writer",
    system_prompt="You rewrite content for clarity and engagement while preserving facts."
)

def demo():
    q = "Explain why edge inference matters for privacy and latency."
    r = researcher.act(q)
    print("Researcher ->", r[:200], "...\n")
    w = writer.act(f"Rewrite more user-friendly: {r}")
    print("Writer ->", w[:200], "...")

if __name__ == "__main__":
    demo()
```

### 2. CLIのスキャフォールディングパターン (3分)

```powershell
python samples/05-agents/agents_core.py
```

### 3. ツール呼び出しを追加 (7分)

拡張する `samples/05-agents/tools.py`:

```python
from datetime import datetime
import math, json

def tool_time(_:str)->str:
    return f"Current UTC time: {datetime.utcnow().isoformat()}"

def tool_estimate_tokens(text:str)->str:
    approx = len(text.split()) * 1.35
    return f"Estimated tokens ~ {int(approx)}"

TOOLS = {
    "get_time": tool_time,
    "estimate_tokens": tool_estimate_tokens
}
```

変更する `agents_core.py` シンプルなツール構文を使えるようにする：ユーザーが次のように入力し `#tool:get_time` 生成前にエージェントがツールの出力をコンテキストに展開する。

### 4. オーケストレーションされたワークフロー (6分)

作成する `samples/05-agents/orchestrator.py`:

```python
from agents_core import researcher, writer, Agent
from tools import TOOLS
from openai import OpenAI

client = OpenAI(base_url="http://localhost:<port>/v1", api_key="not-needed")

def inject_tools(agent: Agent, user_input: str) -> str:
    if user_input.startswith('#tool:'):
        name = user_input.split(':',1)[1].strip()
        if name in TOOLS:
            out = TOOLS[name](../../../Workshop/"")
            agent.remember("tool", out, tool=name)
            return f"Tool[{name}] => {out}"
    return None

def pipeline(question: str):
    tool_note = inject_tools(researcher, '#tool:get_time')
    r = researcher.act(question)
    w = writer.act(f"Improve readability:\n{r}\nAdd a friendly summary line.")
    return {"raw": r, "refined": w, "tool": tool_note}

if __name__ == '__main__':
    result = pipeline("List three concrete benefits of local SLM inference for regulated industries.")
    for k,v in result.items():
        print(f"== {k.upper()} ==\n{v}\n")
```

### 5. スタータープロジェクトを拡張 `05-agent-architecture` (7分)

追加する：
1. 永続メモリ層 (例：会話をJSON Lines形式で追記)
2. シンプルな評価ルーブリック：事実の正確さ / 明瞭さ / 文体のプレースホルダー
3. 任意のChainlitフロントエンド (2つのタブ：会話とトレース)
4. 任意のLangGraph風ステートマシン (依存関係を追加する場合) 分岐の判断用

## 検証チェックリスト

```powershell
foundry run qwen3-0.6b
python samples/05-agents/orchestrator.py
```

ツール注入の注記を含む、構造化されたパイプライン出力を確認します。

## メモリ戦略の概要

| 層 | 目的 | 例 |
|-------|---------|---------|
| 短期 | 対話の継続性 | 直近N件のメッセージ |
| エピソード | セッションの想起 | セッションごとのJSON |
| セマンティック | 長期検索 | 要約のベクトルストア |
| スクラッチパッド | 推論ステップ | インラインの思考連鎖 (非公開) |

## 評価フック (概念)

```python
evaluation = {
  "factuality": None,  # manual or heuristic
  "clarity": None,
  "style": None,
  "latency_sec": generation_time,
  "model": model_used
}
```

## トラブルシューティング

| 問題 | 原因 | 解決策 |
|-------|------|------------|
| 回答の繰り返し | コンテキストウィンドウが大きすぎる/小さい | メモリウィンドウのパラメーターを調整する |
| ツールが呼び出されない | 構文が間違っている | 次の `#tool:tool_name` 形式を使用する |
| オーケストレーションが遅い | 複数のモデルがコールド状態 | 事前ウォームアップ用プロンプトを実行する |

## 参考資料

- Foundry Local SDK： https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- LangGraph (任意の概念): https://github.com/langchain-ai/langgraph
- Chainlit： https://docs.chainlit.io

---

<strong>セッション時間</strong>: 30分  
<strong>難易度</strong>: 上級

## サンプルシナリオとワークショップの対応

| ワークショップのスクリプト | シナリオ | 目的 | プロンプトの例 |
|-----------------|----------|-----------|----------------|
| `samples/session05/agents_orchestrator.py` / `notebooks/session05_agents_orchestrator.ipynb` | 経営層向けの要約を作成するナレッジ調査ボット | 2エージェントのパイプライン (調査 → 編集による推敲) 異なるモデルを任意で使用 | コンプライアンスにおいてエッジ推論が重要な理由を説明する。 |
| (拡張) `tools.py` 概念 | 時間とトークンの推定ツールを追加する | 軽量なツール呼び出しパターンを実演する | #ツール：get_time |

### シナリオの説明
コンプライアンス文書チームは、草稿をクラウドサービスに送信せず、ローカルのナレッジを情報源とする社内向けブリーフを迅速に作成する必要があります。調査エージェントが簡潔で事実に基づく箇条書きを集め、編集エージェントが経営層向けに明瞭な文章へ書き直します。レイテンシを最適化するため、異なるモデルエイリアスを割り当てられます。 (高速なSLM) 対 文体の洗練 (必要な場合に限り、より大きなモデルを使用).

### マルチモデル環境の例
```powershell
cd Workshop/samples
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=gpt-oss-20b
python -m session05.agents_orchestrator
```

### トレース構造 (任意)
```json
{
    "step": 1,
    "agent": "Researcher",
    "latency_ms": 412.3,
    "tokens_in": 22,
    "tokens_out": 168,
    "model": "qwen3-0.6b"
}
```

後でルーブリックによる採点を行えるよう、各ステップをJSONLファイルに永続化します。

### 任意の拡張機能

| テーマ | 拡張機能 | メリット | 実装の概要 |
|-------|------------|---------|-----------------------|
| マルチモデルの役割 | エージェントごとに異なるモデルを使用 (`AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR`) | 専門性と速度 | 環境変数でエイリアスを選択し、呼び出す `chat_once` 役割ごとのエイリアスを指定して |
| 構造化トレース | 各アクションのJSONトレース(tool、input、latency、tokens) | デバッグと評価 | 辞書をリストに追加し、最後に書き込む `.jsonl` 最後に |
| メモリの永続化 | 再読み込み可能な対話コンテキスト | セッションの継続性 | ダンプする `Agent.memory` ～へ `sessions/<ts>.json` |
| ツールレジストリ | 動的なツール検出 | 拡張性 | 維持する `TOOLS` 辞書を作成し、名前を調べる/説明 |
| 再試行とバックオフ | 長いチェーンの堅牢性 | 一時的な障害を軽減 | ラップする `act` try/exceptと指数バックオフを使って |
| ルーブリックによる採点 | 定性的なラベルの自動付与 | 改善状況を追跡する | モデルに「明瞭さを1～5で評価して」とプロンプトする二次処理 |
| ベクトルメモリ | セマンティック検索 | 豊富な長期コンテキスト | 要約を埋め込み、上位k件を取得してシステムメッセージに追加する |
| ストリーミング応答 | 体感応答速度の向上 | UXの改善 | 利用可能になったらストリーミングを使い、部分トークンをフラッシュする |
| 決定論的テスト | 回帰の制御 | 安定したCI | 次を使って実行する `temperature=0`固定されたプロンプトシード |
| 並列分岐 | 探索の高速化 | スループット | 使用する `concurrent.futures` 独立したエージェントのステップに対して |

#### トレースレコードの例

```python
trace.append({
    "agent": agent.name,
    "input": prompt,
    "output_tokens": getattr(usage,'completion_tokens',None),
    "latency_ms": round((end-start)*1000,2),
    "tools_used": list(tool_calls)
})
```

#### シンプルな評価プロンプト

```python
score_prompt = f"Rate clarity (1-5) ONLY as a number for this answer:\n{answer}"
rating, _ = chat_once(PRIMARY_ALIAS, messages=[{"role":"user","content":score_prompt}], max_tokens=4, temperature=0)
```

永続化する (`answer`, `rating`) 過去の品質グラフを作成するためのペア

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->