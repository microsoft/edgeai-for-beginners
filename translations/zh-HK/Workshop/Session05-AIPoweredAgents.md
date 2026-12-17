# 工作坊 5：使用 Foundry Local 快速建構 AI 智能代理

## 摘要

運用 Foundry Local 低延遲、保障私隱的執行環境，設計及編排多角色 AI 智能代理。你會定義代理角色、記憶策略、工具呼叫模式及執行圖。課堂會介紹可擴展至 Chainlit 或 LangGraph 的腳手架模式。入門專案會擴展現有的智能代理架構範例，加入記憶持續性及評估掛鉤。

## 學習目標

- <strong>定義角色</strong>: 系統提示及能力界限
- <strong>實作記憶</strong>: 短期 (對話)、長期 (向量 / 檔案)、暫存工作區
- <strong>建立工作流程腳手架</strong>: 順序、分支及平行的代理步驟
- <strong>整合工具</strong>: 輕量級函式工具呼叫模式
- <strong>評估</strong>: 基本追蹤及由評分準則驅動的結果評分

## 先決條件

- 已完成第 1–4 節
- Python，並 `foundry-local-sdk`, `openai`可選 `chainlit`
- 本機模型正在執行 (至少 `qwen3-0.6b`)

### 跨平台環境程式碼片段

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

如果從 macOS 執行智能代理，並連接遠端 Windows 主機服務：
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## 示範流程 (30 分鐘)

### 1. 定義智能代理角色及記憶 (7 分鐘)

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

### 2. CLI 腳手架模式 (3 分鐘)

```powershell
python samples/05-agents/agents_core.py
```

### 3. 加入工具呼叫 (7 分鐘)

擴展 `samples/05-agents/tools.py`:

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

修改 `agents_core.py` 以容許簡單的工具語法：使用者輸入 `#tool:get_time` 而智能代理會將工具輸出擴展至上下文中，再進行生成。

### 4. 編排工作流程 (6 分鐘)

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

### 5. 入門專案：擴展 `05-agent-architecture` (7 分鐘)

加入：
1. 持續性記憶層 (例如，以 JSON lines 方式附加對話內容)
2. 簡單評估準則：事實準確度 / 清晰度 / 風格佔位符
3. 可選的 Chainlit 前端 (兩個分頁：對話及追蹤)
4. 可選的 LangGraph 風格狀態機 (如需新增相依項目) 以作分支決策

## 驗證清單

```powershell
foundry run qwen3-0.6b
python samples/05-agents/orchestrator.py
```

預期會輸出結構化管線結果，並附有工具注入說明。

## 記憶策略概覽

| 層級 | 用途 | 範例 |
|-------|---------|---------|
| 短期 | 維持對話連貫性 | 最近 N 則訊息 |
| 情節式 | 工作階段回想 | 每個工作階段的 JSON |
| 語義式 | 長期檢索 | 摘要向量儲存庫 |
| 暫存工作區 | 推理步驟 | 內嵌思維鏈 (私密) |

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

| 問題 | 原因 | 解決方法 |
|-------|------|------------|
| 回答重複 | 上下文視窗太大/小 | 調整記憶視窗參數 |
| 未呼叫工具 | 語法錯誤 | 使用 `#tool:tool_name` 格式 |
| 編排緩慢 | 多個冷啟動模型 | 預先執行預熱提示 |

## 參考資料

- Foundry Local SDK： https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- LangGraph (可選概念): https://github.com/langchain-ai/langgraph
- Chainlit： https://docs.chainlit.io

---

<strong>工作坊時長</strong>: 30 分鐘  
<strong>難度</strong>: 進階

## 範例情境及工作坊對應

| 工作坊講稿 | 情境 | 目標 | 提示範例 |
|-----------------|----------|-----------|----------------|
| `samples/session05/agents_orchestrator.py` / `notebooks/session05_agents_orchestrator.ipynb` | 知識研究機械人，產生方便管理層閱讀的摘要 | 雙智能代理管線 (研究 → 編輯潤飾) 可選用不同模型 | 解釋邊緣推論為何對合規至關重要。 |
| (擴展) `tools.py` 概念 | 加入時間及 token 估算工具 | 示範輕量級工具呼叫模式 | #工具：get_time |

### 情境敘述
合規文件團隊需要快速製作內部簡報，內容須取材自本機知識，而且不能將草稿傳送至雲端服務。研究員智能代理會整理精簡、準確的要點；編輯智能代理則會改寫內容，令管理層更易理解。可指定不同的模型別名，以優化延遲 (快速 SLM) 與風格潤飾相比 (只在有需要時使用較大型模型).

### 多模型環境範例
```powershell
cd Workshop/samples
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=gpt-oss-20b
python -m session05.agents_orchestrator
```

### 追蹤結構 (可選)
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

將每個步驟保存至 JSONL 檔案，以便日後按評分準則評分。

### 可選的增強功能

| 主題 | 增強功能 | 優點 | 實作概要 |
|-------|------------|---------|-----------------------|
| 多模型角色 | 為每個智能代理指定不同模型 (`AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR`) | 專業化及速度 | 選取別名環境變數，呼叫 `chat_once` 並為每個角色指定別名 |
| 結構化追蹤 | 每個動作的 JSON 追蹤(工具、輸入、延遲、tokens) | 除錯及評估 | 將字典附加至清單；最後寫入 `.jsonl` 於結尾 |
| 記憶持續性 | 可重新載入的對話上下文 | 工作階段連貫性 | 傾印 `Agent.memory` 至 `sessions/<ts>.json` |
| 工具登錄表 | 動態工具探索 | 可擴展性 | 維護 `TOOLS` 字典並內省名稱/描述 |
| 重試及退避 | 穩健的長鏈 | 減少暫時性故障 | 包裝 `act` 並使用 try/except 及指數退避 |
| 評分準則評分 | 自動化質性標籤 | 追蹤改進 | 使用次要步驟提示模型：「為清晰度評分（1–5）」 |
| 向量記憶 | 語義回想 | 豐富的長期上下文 | 嵌入摘要，並將 top-k 結果擷取至系統訊息 |
| 串流回覆 | 提升感知回應速度 | 改善 UX | 可用時使用串流，並即時輸出部分 tokens |
| 確定性測試 | 迴歸控制 | 穩定的 CI | 使用 `temperature=0`及固定的提示種子執行 |
| 平行分支 | 加快探索 | 吞吐量 | 使用 `concurrent.futures` 處理互相獨立的智能代理步驟 |

#### 追蹤記錄範例

```python
trace.append({
    "agent": agent.name,
    "input": prompt,
    "output_tokens": getattr(usage,'completion_tokens',None),
    "latency_ms": round((end-start)*1000,2),
    "tools_used": list(tool_calls)
})
```

#### 簡單評估提示

```python
score_prompt = f"Rate clarity (1-5) ONLY as a number for this answer:\n{answer}"
rating, _ = chat_once(PRIMARY_ALIAS, messages=[{"role":"user","content":score_prompt}], max_tokens=4, temperature=0)
```

保存 (`answer`, `rating`) 配對，以建立歷史品質圖表。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->