# 第 6 場：Foundry Local – 將模型作為工具

## 摘要

將模型視為本機 AI 作業層中的可組合工具。本場將示範如何串接多個專門化 SLM/與 LLM 呼叫、有選擇地路由任務，並向應用程式提供統一的 SDK 介面。你將建置輕量級模型路由器與任務規劃器，將其整合至應用程式指令碼，並概述如何擴展至 Azure AI Foundry，以支援正式環境工作負載。

## 學習目標

- <strong>理解</strong> 模型是具備已宣告功能的原子化工具
- <strong>路由</strong> 依據意圖 / 啟發式評分來處理要求
- <strong>串接</strong> 多步驟任務中的輸出 (拆解 → 解決 → 改進)
- <strong>整合</strong> 供下游應用程式使用的統一用戶端 API
- <strong>擴展</strong> 設計至雲端 (相同的 OpenAI 相容合約)

## 先備條件

- 已完成第 1–5 場
- 已快取多個本機模型 (例如， `phi-4-mini`, `qwen2.5-coder-0.5b`, `qwen2.5-0.5b`)

### 跨平台環境片段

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

遠端/從 macOS 存取 VM 服務：
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## 示範流程 (30 分鐘)

### 1. 工具功能宣告 (5 分鐘)

建立 `samples/06-tools/models_catalog.py`:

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

### 2. 意圖偵測與路由 (8 分鐘)

建立 `samples/06-tools/router.py`:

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

### 3. 多步驟任務串接 (7 分鐘)

建立 `samples/06-tools/pipeline.py`:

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

### 4. 入門專案：調整 `06-models-as-tools` (5 分鐘)

強化項目：
- 加入串流 Token 支援 (漸進式 UI 更新)
- 加入信心分數：詞彙重疊或提示詞評分規準
- 匯出追蹤 JSON (意圖 → 模型 → 延遲 → Token 使用量)
- 為重複的子步驟實作快取重用

### 5. 擴展至 Azure 的路徑 (5 分鐘)

| 層級 | 本機 (Foundry) | 雲端 (Azure AI Foundry) | 轉換策略 |
|-------|-----------------|--------------------------|---------------------|
| 路由 | Python 啟發式方法 | 持久化微服務 | 容器化並部署 API |
| 模型 | 已快取的 SLM | 受控部署 | 將本機名稱對應至部署 ID |
| 可觀測性 | CLI 統計資料/手動 | 集中式記錄與指標 | 新增結構化追蹤事件 |
| 安全性 | 僅限本機主機 | Azure 驗證 / 網路 | 導入 Key Vault 來保存機密 |
| 成本 | 裝置資源 | 依用量計費 | 加入預算防護機制 |

## 驗證檢查清單

```powershell
foundry run phi-4-mini
foundry run qwen2.5-coder-0.5b
python samples/06-tools/router.py
python samples/06-tools/pipeline.py
```

預期會依據意圖選擇模型，並產生最終改進後的輸出。

## 疑難排解

| 問題 | 原因 | 修正方式 |
|---------|-------|-----|
| 所有任務都路由至同一個模型 | 規則不足 | 擴充 INTENT_RULES 正規表示式集合 |
| 管線在步驟中途失敗 | 未載入模型 | 執行 `foundry run <model>` |
| 輸出連貫性低 | 沒有改進階段 | 加入摘要/驗證階段 |

## 參考資料

- Foundry Local SDK： https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- Azure AI Foundry 文件： https://learn.microsoft.com/azure/ai-foundry
- 提示詞品質模式：請參閱第 2 場

---

<strong>課程時間</strong>: 30 分鐘  
<strong>難度</strong>: 專家

## 範例情境與工作坊對應

| 工作坊指令碼 / Notebook | 情境 | 目標 | 資料集 / 目錄來源 |
|------------------------------|----------|-----------|---------------------------|
| `samples/session06/models_router.py` / `notebooks/session06_models_router.ipynb` | 處理混合意圖提示詞的開發人員助理 (重構、摘要、分類) | 以啟發式意圖將模型別名路由，並追蹤 Token 使用量 | 內嵌 `CATALOG` + 正規表示式 `RULES` |
| `samples/session06/models_pipeline.py` / `notebooks/session06_models_pipeline.ipynb` | 針對複雜程式碼協助任務進行多步驟規劃與改進 | 拆解 → 專門化執行 → 摘要改進步驟 | 相同 `CATALOG`；步驟由計畫輸出推導而來 |

### 情境敘述
工程生產力工具會接收各種不同任務：重構程式碼、摘要架構筆記、分類意見回饋。為了將延遲與資源使用量降至最低，小型通用模型負責規劃與摘要，專門處理程式碼的模型負責重構，而具備分類能力的輕量模型則為意見回饋加上標籤。管線指令碼示範串接與改進；路由器指令碼則獨立處理適應式的單一提示詞路由。

### 目錄快照
```python
CATALOG = {
    "phi-4-mini": {"capabilities": ["general", "summarize"], "priority": 2},
    "qwen2.5-coder-0.5b": {"capabilities": ["code", "refactor"], "priority": 1},
    "qwen2.5-0.5b": {"capabilities": ["classification", "fast"], "priority": 3}
}
```

### 範例測試提示詞
```json
[
    "Refactor this Python function for readability",
    "Summarize the importance of small language models",
    "Classify this feedback: The UI is slow but pretty",
    "Generate a refactored version of a slow Python loop and summarize performance gains."
]
```

### 追蹤擴充 (選用)
為每個步驟新增追蹤 JSON 行 `models_pipeline.py`:
```python
trace.append({
    "step": step_idx,
    "intent": intent,
    "alias": alias,
    "latency_ms": round((end-start)*1000,2),
    "tokens": getattr(usage,'total_tokens',None)
})
```

### 升級啟發式規則 (構想)
如果計畫包含「optimize」、「security」等關鍵字，或步驟長度 > 超過 280 個字元 → 升級至較大型模型 (例如， `gpt-oss-20b`) 僅針對該步驟。

### 選用強化項目

| 領域 | 強化項目 | 效益 | 提示 |
|------|-------------|-------|------|
| 快取 | 重用管理器與用戶端物件 | 降低延遲、減少額外負荷 | 使用 `workshop_utils.get_client` |
| 使用量指標 | 擷取 Token 數與每個步驟的延遲 | 效能分析與最佳化 | 為每次路由呼叫計時；儲存至追蹤清單 |
| 適應式路由 | 信心度 / 考量成本 | 更佳的品質與成本取捨 | 加入評分：如果提示詞 > 有 N 個字元，或符合領域正規表示式 → 升級至較大型模型 |
| 動態功能登錄表 | 熱重載目錄 | 無須重新啟動或重新部署 | 載入 `catalog.json` 執行階段；監看檔案時間戳記 |
| 備援策略 | 故障時的穩健性 | 提高可用性 | 先嘗試主要模型 → 發生例外時改用備援別名 |
| 串流管線 | 及早提供回饋 | 改善使用者體驗 | 串流每個步驟，並緩衝最終改進步驟的輸入 |
| 向量意圖嵌入 | 更細緻的路由 | 更高的意圖判斷準確度 | 嵌入提示詞、分群並將中心點對應至功能 |
| 追蹤匯出 | 可稽核的串接流程 | 合規/報告 | 輸出 JSON 行：步驟、意圖、模型、 latency_ms、Token |
| 成本模擬 | 雲端部署前估算 | 預算規劃 | 為每個模型指定估算成本/每個 Token 的成本，並彙總每項任務 |
| 確定性模式 | 重現性 | 穩定的基準測試 | 環境變數： `temperature=0`，步驟數固定 |

#### 追蹤結構範例

```python
trace.append({
  "step": idx,
  "intent": intent,
  "alias": alias,
  "latency_ms": round((end-start)*1000,2),
  "tokens": getattr(usage,'total_tokens',None)
})
```

#### 適應式升級示意

```python
if len(prompt) > 280 or 'compliance' in prompt.lower():
    # escalate to larger reasoning model if available
    alias = 'gpt-oss-20b'
```

#### 模型目錄熱重載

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
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->