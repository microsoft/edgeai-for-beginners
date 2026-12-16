# 第 6 节：Foundry Local——将模型用作工具

## 摘要

将模型视为本地 AI 运行层中的可组合工具。本节将演示如何串联多个专用小型语言模型（SLM）/和大型语言模型（LLM）调用、按需路由任务，并向应用公开统一的 SDK 接口。你将构建一个轻量级模型路由器和任务规划器，将其集成到应用脚本中，并概述面向生产工作负载扩展到 Azure AI Foundry 的路径。

## 学习目标

- <strong>理解</strong> 模型是具有声明能力的原子工具
- <strong>根据意图</strong> 路由 / 请求
- <strong>串联</strong> 多步骤任务中的输出 (分解 → 求解 → 优化)
- <strong>集成</strong> 供下游应用使用的统一客户端 API
- <strong>扩展</strong> 设计到云端 (相同的 OpenAI 兼容契约)

## 先决条件

- 已完成第 1–5 节
- 已缓存多个本地模型 (例如， `phi-4-mini`, `qwen2.5-coder-0.5b`, `qwen2.5-0.5b`)

### 跨平台环境代码片段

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

远程/从 macOS 访问 VM 服务：
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## 演示流程 (30 分钟)

### 1. 工具能力声明 (5 分钟)

创建 `samples/06-tools/models_catalog.py`:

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

### 2. 意图检测与路由 (8 分钟)

创建 `samples/06-tools/router.py`:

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

### 3. 多步骤任务串联 (7 分钟)

创建 `samples/06-tools/pipeline.py`:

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

### 4. 入门项目：改造 `06-models-as-tools` (5 分钟)

增强功能：
- 添加流式令牌支持 (渐进式 UI 更新)
- 添加置信度评分：词汇重叠度或提示评分标准
- 导出跟踪 JSON (意图 → 模型 → 延迟 → 令牌用量)
- 为重复的子步骤实现缓存复用

### 5. 扩展到 Azure 的路径 (5 分钟)

| 层 | 本地 (Foundry) | 云端 (Azure AI Foundry) | 迁移策略 |
|-------|-----------------|--------------------------|---------------------|
| 路由 | 启发式 Python | 持久化微服务 | 容器化并部署 API |
| 模型 | 已缓存的 SLM | 托管部署 | 将本地名称映射到部署 ID |
| 可观测性 | CLI 统计信息/手动 | 集中式日志记录和指标 | 添加结构化跟踪事件 |
| 安全性 | 仅限本地主机 | Azure 身份验证 / 网络 | 使用密钥保管库管理机密 |
| 成本 | 设备资源 | 按用量计费 | 添加预算防护机制 |

## 验证清单

```powershell
foundry run phi-4-mini
foundry run qwen2.5-coder-0.5b
python samples/06-tools/router.py
python samples/06-tools/pipeline.py
```

预期效果：根据意图选择模型，并生成最终优化后的输出。

## 故障排除

| 问题 | 原因 | 修复方法 |
|---------|-------|-----|
| 所有任务都路由到同一模型 | 规则不够完善 | 扩充 INTENT_RULES 正则表达式集合 |
| 流水线在中间步骤失败 | 未加载模型 | 运行 `foundry run <model>` |
| 输出连贯性差 | 没有优化阶段 | 添加摘要/验证阶段 |

## 参考资料

- Foundry Local SDK： https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- Azure AI Foundry 文档： https://learn.microsoft.com/azure/ai-foundry
- 提示质量模式：参见第 2 节

---

<strong>课程时长</strong>: 30 分钟  
<strong>难度</strong>: 专家

## 示例场景与研讨会映射

| 研讨会脚本 / 笔记本 | 场景 | 目标 | 数据集 / 目录来源 |
|------------------------------|----------|-----------|---------------------------|
| `samples/session06/models_router.py` / `notebooks/session06_models_router.ipynb` | 处理混合意图提示的开发者助手 (重构、摘要、分类) | 基于启发式意图 → 模型别名的路由，并跟踪令牌用量 | 内联 `CATALOG` + 正则表达式 `RULES` |
| `samples/session06/models_pipeline.py` / `notebooks/session06_models_pipeline.ipynb` | 针对复杂编码辅助任务的多步骤规划与优化 | 分解 → 专项执行 → 摘要优化步骤 | 相同 `CATALOG`；步骤根据计划输出生成 |

### 场景说明
工程效率工具会收到各种不同的任务：重构代码、总结架构说明、对反馈分类。为了最大限度地减少延迟和资源使用，由小型通用模型负责规划和总结，专用于代码的模型负责重构，支持轻量级分类的模型负责标记反馈。流水线脚本演示了串联与优化；路由器脚本则将自适应的单提示路由单独实现。

### 目录快照
```python
CATALOG = {
    "phi-4-mini": {"capabilities": ["general", "summarize"], "priority": 2},
    "qwen2.5-coder-0.5b": {"capabilities": ["code", "refactor"], "priority": 1},
    "qwen2.5-0.5b": {"capabilities": ["classification", "fast"], "priority": 3}
}
```

### 示例测试提示
```json
[
    "Refactor this Python function for readability",
    "Summarize the importance of small language models",
    "Classify this feedback: The UI is slow but pretty",
    "Generate a refactored version of a slow Python loop and summarize performance gains."
]
```

### 跟踪扩展 (可选)
为以下内容添加逐步跟踪 JSON 行： `models_pipeline.py`:
```python
trace.append({
    "step": step_idx,
    "intent": intent,
    "alias": alias,
    "latency_ms": round((end-start)*1000,2),
    "tokens": getattr(usage,'total_tokens',None)
})
```

### 升级启发式规则 (思路)
如果计划包含“优化”“安全”之类的关键词，或者步骤长度 > 超过 280 个字符 → 升级到更大的模型 (例如， `gpt-oss-20b`) 仅对该步骤执行。

### 可选增强功能

| 领域 | 增强功能 | 价值 | 提示 |
|------|-------------|-------|------|
| 缓存 | 复用管理器和客户端对象 | 降低延迟，减少开销 | 使用 `workshop_utils.get_client` |
| 用量指标 | 捕获令牌数和每步延迟 | 性能分析与优化 | 为每次路由调用计时；将结果存储在跟踪列表中 |
| 自适应路由 | 置信度 / 成本感知 | 更好的质量与成本权衡 | 添加评分：如果提示 > 包含 N 个字符，或正则表达式匹配到特定领域 → 升级到更大的模型 |
| 动态能力注册表 | 热重载目录 | 无需重启或重新部署 | 加载 `catalog.json` 运行时；监视文件时间戳 |
| 回退策略 | 故障情况下的稳健性 | 更高的可用性 | 尝试主模型 → 出现异常时回退到别名 |
| 流式流水线 | 尽早反馈 | 改善用户体验 | 流式传输每个步骤，并缓冲最终优化步骤的输入 |
| 向量意图嵌入 | 更细致的路由 | 更高的意图准确率 | 嵌入提示、聚类并将质心映射到能力 |
| 跟踪导出 | 可审计的调用链 | 合规/报告 | 输出 JSON 行：步骤、意图、模型、 latency_ms、令牌 |
| 成本模拟 | 云端部署前估算 | 预算规划 | 为每个模型分配名义成本/每个令牌，并按任务汇总 |
| 确定性模式 | 可重复性 | 稳定的基准测试 | 环境变量： `temperature=0`，固定步骤数 |

#### 跟踪结构示例

```python
trace.append({
  "step": idx,
  "intent": intent,
  "alias": alias,
  "latency_ms": round((end-start)*1000,2),
  "tokens": getattr(usage,'total_tokens',None)
})
```

#### 自适应升级示意

```python
if len(prompt) > 280 or 'compliance' in prompt.lower():
    # escalate to larger reasoning model if available
    alias = 'gpt-oss-20b'
```

#### 模型目录热重载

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
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->