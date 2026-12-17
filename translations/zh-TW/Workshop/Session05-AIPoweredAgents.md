# Session 5：使用 Foundry Local 快速打造 AI 驅動的代理程式

## 摘要

運用 Foundry Local 低延遲、保護隱私的執行環境，設計並協調多角色 AI 代理程式。您將定義代理程式角色、記憶策略、工具呼叫模式及執行圖。本課程將介紹可使用 Chainlit 或 LangGraph 擴充的架構範本。入門專案將擴充現有的代理程式架構範例，加入記憶持續性與評估掛鉤。

## 學習目標

- <strong>定義角色</strong>: 系統提示與能力界線
- <strong>實作記憶</strong>: 短期 (對話)、長期 (向量 / 檔案)、暫存工作區
- <strong>建構工作流程</strong>: 循序、分支及平行的代理程式步驟
- <strong>整合工具</strong>: 輕量級函式工具呼叫模式
- <strong>評估</strong>: 基本追蹤紀錄與依評分規準進行的結果評分

## 先備條件

- 完成第 1–4 場課程
- 使用 Python `foundry-local-sdk`, `openai`，選用 `chainlit`
- 本機模型正在執行 (至少 `qwen3-0.6b`)

### 跨平台環境範例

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

若從 macOS 執行代理程式，並連線至遠端 Windows 主機服務：
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## 示範流程 (30 分鐘)

### 1. 定義代理程式角色與記憶 (7 分鐘)

建立 `samples/05-agents/agents_core.py`:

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

### 2. CLI 架構範本 (3 分鐘)

```powershell
python samples/05-agents/agents_core.py
```

### 3. 加入工具呼叫 (7 分鐘)

擴充 `samples/05-agents/tools.py`:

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

修改 `agents_core.py` 以允許簡易工具語法：使用者輸入 `#tool:get_time` ，代理程式會在生成前將工具輸出加入上下文。

### 4. 協調工作流程 (6 分鐘)

建立 `samples/05-agents/orchestrator.py`:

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

### 5. 入門專案：擴充 `05-agent-architecture` (7 分鐘)

新增：
1. 持續性記憶層 (例如以 JSON Lines 追加對話記錄)
2. 簡易評估評分規準：事實正確性 / 清晰度 / 風格佔位項目
3. 選用 Chainlit 前端 (兩個分頁：對話與追蹤紀錄)
4. 選用 LangGraph 風格的狀態機 (若要加入相依套件) 用於分支決策

## 驗證檢查清單

```powershell
foundry run qwen3-0.6b
python samples/05-agents/orchestrator.py
```

預期管線會輸出結構化結果，並附上工具注入說明。

## 記憶策略概覽

| 層級 | 用途 | 範例 |
|-------|---------|---------|
| 短期 | 對話連貫性 | 最近 N 則訊息 |
| 情節式 | 工作階段回憶 | 每個工作階段一份 JSON |
| 語意式 | 長期檢索 | 摘要的向量儲存庫 |
| 暫存區 | 推理步驟 | 內嵌思維鏈 (私有) |

## 評估掛鉤 (概念性)

```python
evaluation = {
  "factuality": None,  # manual or heuristic
  "clarity": None,
  "style": None,
  "latency_sec": generation_time,
  "model": model_used
}
```

## 疑難排解

| 問題 | 原因 | 解決方式 |
|-------|------|------------|
| 回答重複 | 上下文視窗過大/過小 | 調整記憶視窗參數 |
| 未呼叫工具 | 語法錯誤 | 使用 `#tool:tool_name` 格式 |
| 協調流程緩慢 | 多個冷啟動模型 | 事先執行暖機提示 |

## 參考資料

- Foundry Local SDK： https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- LangGraph (選用概念): https://github.com/langchain-ai/langgraph
- Chainlit： https://docs.chainlit.io

---

<strong>課程時間</strong>: 30 分鐘  
<strong>難度</strong>: 進階

## 範例情境與工作坊對應

| 工作坊腳本 | 情境 | 目標 | 提示範例 |
|-----------------|----------|-----------|----------------|
| `samples/session05/agents_orchestrator.py` / `notebooks/session05_agents_orchestrator.ipynb` | 產出適合主管閱讀摘要的知識研究機器人 | 雙代理程式管線 (研究 → 編輯潤飾) 可選用不同模型 | 說明邊緣推論對合規的重要性。 |
| (延伸) `tools.py` 概念 | 新增時間與 Token 估算工具 | 示範輕量級工具呼叫模式 | #工具：get_time |

### 情境敘述
合規文件團隊需要快速取得以本機知識為來源的內部簡報，且不得將草稿傳送至雲端服務。研究代理程式會整理精簡、符合事實的重點；編輯代理程式則會改寫內容，使其更清晰易懂，適合主管閱讀。可指派不同的模型別名以最佳化延遲 (快速的小型語言模型) 相較之下，風格潤飾可用 (僅在需要時使用較大型模型).

### 多模型環境範例
```powershell
cd Workshop/samples
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=gpt-oss-20b
python -m session05.agents_orchestrator
```

### 追蹤紀錄結構 (選用)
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

將每個步驟保存至 JSONL 檔案，以便日後依評分規準評分。

### 選用強化項目

| 主題 | 強化項目 | 效益 | 實作概要 |
|-------|------------|---------|-----------------------|
| 多模型角色 | 為每個代理程式指定不同模型 (`AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR`) | 專業化與速度 | 選擇別名環境變數，呼叫 `chat_once` 並為各角色指定別名 |
| 結構化追蹤紀錄 | 每個動作的 JSON 追蹤紀錄(工具、輸入、延遲、Token) | 偵錯與評估 | 將字典附加至清單；並在 `.jsonl` 結尾寫入 |
| 記憶持續性 | 可重新載入的對話上下文 | 工作階段連貫性 | 傾印 `Agent.memory` 至 `sessions/<ts>.json` |
| 工具註冊表 | 動態探索工具 | 可擴充性 | 維護 `TOOLS` 字典並自動檢查名稱/描述 |
| 重試與退避 | 穩健的長鏈流程 | 減少暫時性失敗 | 以 try `act` 包裝/except 與指數退避 |
| 評分規準評分 | 自動化質性標籤 | 追蹤改善情況 | 第二輪提示模型：「為清晰度評分，1–5 分」 |
| 向量記憶 | 語意回憶 | 豐富的長期上下文 | 嵌入摘要，並將前 k 個結果擷取至系統訊息 |
| 串流回覆 | 提升感知回應速度 | 改善使用者體驗 | 串流功能可用後，使用串流並逐步輸出部分 Token |
| 確定性測試 | 迴歸控制 | 穩定的 CI | 使用 `temperature=0`固定的提示種子執行 |
| 平行分支 | 加快探索 | 處理量 | 使用 `concurrent.futures` 處理互相獨立的代理程式步驟 |

#### 追蹤紀錄範例

```python
trace.append({
    "agent": agent.name,
    "input": prompt,
    "output_tokens": getattr(usage,'completion_tokens',None),
    "latency_ms": round((end-start)*1000,2),
    "tools_used": list(tool_calls)
})
```

#### 簡易評估提示

```python
score_prompt = f"Rate clarity (1-5) ONLY as a number for this answer:\n{answer}"
rating, _ = chat_once(PRIMARY_ALIAS, messages=[{"role":"user","content":score_prompt}], max_tokens=4, temperature=0)
```

保存 (`answer`, `rating`) 配對資料以建立歷史品質圖表。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->