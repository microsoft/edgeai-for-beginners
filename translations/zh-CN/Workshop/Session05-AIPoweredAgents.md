# 第 5 节：使用 Foundry Local 快速构建 AI 智能体

## 摘要

利用 Foundry Local 低延迟、保护隐私的运行时，设计并编排多角色 AI 智能体。你将定义智能体角色、记忆策略、工具调用模式和执行图。本节将介绍可通过 Chainlit 或 LangGraph 扩展的脚手架模式。入门项目在现有智能体架构示例的基础上，添加记忆持久化和评估钩子。

## 学习目标

- <strong>定义角色</strong>: 系统提示词和能力边界
- <strong>实现记忆</strong>: 短期 (对话)、长期 (向量 / 文件)以及临时草稿区
- <strong>搭建工作流脚手架</strong>: 顺序、分支和并行的智能体步骤
- <strong>集成工具</strong>: 轻量级函数工具调用模式
- <strong>评估</strong>: 基础跟踪记录和基于评分标准的结果评分

## 先决条件

- 已完成第 1–4 节
- 使用 Python 和 `foundry-local-sdk`, `openai`，可选 `chainlit`
- 正在运行的本地模型 (至少 `qwen3-0.6b`)

### 跨平台环境代码片段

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

如果从 macOS 运行智能体并连接到远程 Windows 主机服务：
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## 演示流程 (30 分钟)

### 1. 定义智能体角色和记忆 (7 分钟)

创建 `samples/05-agents/agents_core.py`:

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

### 2. CLI 脚手架模式 (3 分钟)

```powershell
python samples/05-agents/agents_core.py
```

### 3. 添加工具调用 (7 分钟)

扩展 `samples/05-agents/tools.py`:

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

修改 `agents_core.py` 以支持简单的工具语法：用户输入 `#tool:get_time` 然后智能体会在生成前将工具输出扩展到上下文中。

### 4. 编排工作流 (6 分钟)

创建 `samples/05-agents/orchestrator.py`:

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

### 5. 入门项目：扩展 `05-agent-architecture` (7 分钟)

添加：
1. 持久化记忆层 (例如，以 JSON Lines 格式追加对话内容)
2. 简单的评估评分标准：事实准确性 / 清晰度 / 风格占位符
3. 可选的 Chainlit 前端 (两个标签页：对话和跟踪记录)
4. 可选的 LangGraph 风格状态机 (如果添加依赖项) 用于分支决策

## 验证清单

```powershell
foundry run qwen3-0.6b
python samples/05-agents/orchestrator.py
```

预期会输出结构化管道结果，并附带工具注入说明。

## 记忆策略概览

| 层级 | 用途 | 示例 |
|-------|---------|---------|
| 短期 | 对话连贯性 | 最近 N 条消息 |
| 情景记忆 | 会话回忆 | 每个会话对应一个 JSON 文件 |
| 语义记忆 | 长期检索 | 摘要向量存储 |
| 草稿区 | 推理步骤 | 内联思维链 (私有) |

## 评估钩子 (概念性)

```python
evaluation = {
  "factuality": None,  # manual or heuristic
  "clarity": None,
  "style": None,
  "latency_sec": generation_time,
  "model": model_used
}
```

## 故障排除

| 问题 | 原因 | 解决方法 |
|-------|------|------------|
| 回答重复 | 上下文窗口过大/过小 | 调整记忆窗口参数 |
| 未调用工具 | 语法错误 | 使用 `#tool:tool_name` 格式 |
| 编排速度慢 | 多个冷启动模型 | 预先运行预热提示 |

## 参考资料

- Foundry Local SDK： https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- LangGraph (可选概念): https://github.com/langchain-ai/langgraph
- Chainlit： https://docs.chainlit.io

---

<strong>课程时长</strong>: 30 分钟  
<strong>难度</strong>: 高级

## 示例场景与工作坊映射

| 工作坊脚本 | 场景 | 目标 | 示例提示词 |
|-----------------|----------|-----------|----------------|
| `samples/session05/agents_orchestrator.py` / `notebooks/session05_agents_orchestrator.ipynb` | 知识研究机器人，生成便于高管阅读的摘要 | 双智能体管道 (研究 → 编辑润色) 可选使用不同模型 | 说明边缘推理为何对合规至关重要。 |
| (扩展) `tools.py` 概念 | 添加时间和令牌估算工具 | 演示轻量级工具调用模式 | #工具：get_time |

### 场景叙述
合规文档团队需要根据本地知识快速撰写内部简报，且不将草稿发送到云服务。研究智能体负责收集简洁、准确的要点；编辑智能体则将其改写得更清晰，便于高管阅读。可以为不同智能体分配不同的模型别名，以优化延迟 (快速 SLM) 与风格润色 (仅在需要时使用较大的模型).

### 多模型环境示例
```powershell
cd Workshop/samples
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=gpt-oss-20b
python -m session05.agents_orchestrator
```

### 跟踪记录结构 (可选)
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

将每个步骤保存到 JSONL 文件，以便之后根据评分标准进行评估。

### 可选增强项

| 主题 | 增强项 | 优势 | 实现概要 |
|-------|------------|---------|-----------------------|
| 多模型角色 | 为每个智能体指定不同的模型 (`AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR`) | 专业化与速度 | 选择别名环境变量，并调用 `chat_once` 使用各角色对应的别名 |
| 结构化跟踪记录 | 为每个操作生成 JSON 跟踪记录(工具、输入、延迟、令牌) | 调试与评估 | 将字典追加到列表中；在结束时写入 `.jsonl` 写入 |
| 记忆持久化 | 可重新加载的对话上下文 | 会话连续性 | 转储 `Agent.memory` 到 `sessions/<ts>.json` |
| 工具注册表 | 动态工具发现 | 可扩展性 | 维护 `TOOLS` 字典并检查名称/描述 |
| 重试与退避 | 增强长链的稳健性 | 减少暂时性故障 | 用 try 包装 `act` 使用 try/except 和指数退避 |
| 评分标准评分 | 自动生成定性标签 | 跟踪改进情况 | 使用模型进行二次提示：“为清晰度打 1–5 分” |
| 向量记忆 | 语义回忆 | 丰富的长期上下文 | 嵌入摘要，并将排名前 k 的结果检索到系统消息中 |
| 流式回复 | 提升感知响应速度 | 改善用户体验 | 可用时使用流式传输并刷新部分令牌 |
| 确定性测试 | 回归控制 | 稳定的 CI | 运行并使用 `temperature=0`固定的提示词种子 |
| 并行分支 | 加快探索 | 吞吐量 | 使用 `concurrent.futures` 处理独立的智能体步骤 |

#### 跟踪记录示例

```python
trace.append({
    "agent": agent.name,
    "input": prompt,
    "output_tokens": getattr(usage,'completion_tokens',None),
    "latency_ms": round((end-start)*1000,2),
    "tools_used": list(tool_calls)
})
```

#### 简单评估提示词

```python
score_prompt = f"Rate clarity (1-5) ONLY as a number for this answer:\n{answer}"
rating, _ = chat_once(PRIMARY_ALIAS, messages=[{"role":"user","content":score_prompt}], max_tokens=4, temperature=0)
```

持久化 (`answer`, `rating`) 配对数据，以构建历史质量图表。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->