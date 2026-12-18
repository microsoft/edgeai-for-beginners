# 面向初学者的 EdgeAI - 工作坊

> **构建可用于生产环境的 Edge AI 应用的动手学习路径**
>
> 通过 6 场循序渐进的课程，掌握使用 Microsoft Foundry Local 进行本地 AI 部署，从首次聊天补全到多智能体编排。

---

## 🎯 简介

欢迎参加 **面向初学者的 EdgeAI 工作坊** ——这是一本实用的动手指南，带你构建完全在本地硬件上运行的智能应用。本工作坊通过循序渐进、难度不断提高的练习，使用 Microsoft Foundry Local 和小型语言模型，将 Edge AI 理论概念转化为实际技能 (SLM).

### 为什么要参加这个工作坊？

**Edge AI 革命已经到来**

全球各地的组织正从依赖云端的 AI 转向边缘计算，主要有以下三个原因：

1. <strong>隐私与合规</strong> ——在本地处理敏感数据，无需传输到云端 (HIPAA、GDPR、金融法规)
2. <strong>性能</strong> ——消除网络延迟 (本地处理需 50–500 毫秒，云端往返需 500–2000 毫秒)
3. <strong>成本控制</strong> ——免除按令牌计费的 API 成本，无需承担云端扩展费用

**但 Edge AI 并不相同**

在本地部署 AI 需要掌握全新的技能：
- 针对资源限制选择和优化模型
- 本地服务管理和硬件加速
- 针对较小模型进行提示工程
- 边缘设备的生产部署模式

<strong>本工作坊将助你掌握这些技能</strong>

通过六场重点课程，你将从基础的本地聊天示例逐步进阶到模型比较、检索和多智能体模式。根据你的环境和可用时间，选择选修练习。

---

## 🎓 学习目标

完成本工作坊后，你将能够：

### 核心能力
1. **部署和管理本地 AI 服务**
   - 安装并配置 Microsoft Foundry Local
   - 为边缘部署选择合适的模型
   - 管理模型生命周期 (下载、加载、缓存)
   - 监控资源使用情况并优化性能

2. **构建 AI 驱动的应用**
   - 在本地实现兼容 OpenAI 的聊天补全
   - 为小型语言模型设计有效的提示
   - 处理流式响应，提升用户体验
   - 将本地模型集成到现有应用中

3. **创建 RAG (检索增强生成) 系统**
   - 使用嵌入构建语义搜索
   - 让 LLM 响应以特定领域的知识为依据
   - 使用行业标准指标评估 RAG 质量
   - 从原型扩展到生产环境

4. <strong>优化模型性能</strong>
   - 针对你的使用场景对多个模型进行基准测试
   - 测量延迟、吞吐量和首令牌时间
   - 根据速度/和质量之间的权衡进行选择
   - 在实际场景中比较 SLM 与 LLM 的权衡

5. <strong>编排多智能体系统</strong>
   - 为不同任务设计专用智能体
   - 实现智能体记忆和上下文管理
   - 在复杂工作流中协调智能体
   - 在多个模型之间智能路由请求

6. <strong>部署可用于生产环境的解决方案</strong>
   - 实现错误处理和重试逻辑
   - 监控令牌用量和系统资源
   - 使用模型即工具模式构建可扩展架构
   - 规划从边缘到混合部署的迁移路径 (边缘 + 云端)

---

## 🎓 学习成果

### 你将构建的内容

完成本工作坊后，你将创建：

| 课程 | 交付成果 | 展示的技能 |
|---------|-------------|---------------------|
| **1** | 支持流式传输的聊天应用 | 服务设置、基本补全、流式用户体验 |
| **2** | 带评估功能的 RAG 系统 | 嵌入、语义搜索、质量指标 |
| **3** | 多模型基准测试套件 | 性能测量、模型比较 |
| **4** | SLM 与 LLM 比较器 | 权衡分析、优化策略 |
| **5** | 多智能体编排器 | 智能体设计、记忆管理、协调 |
| **6** | 智能路由系统 | 意图检测、模型选择、可扩展性 |

### 能力矩阵

| 技能水平 | 课程 1–2 | 课程 3–4 | 课程 5–6 |
|-------------|-------------|-------------|-------------|
| <strong>初级</strong> | ✅ 设置与基础知识 | ⚠️ 有挑战性 | ❌ 难度过高 |
| <strong>中级</strong> | ✅ 快速复习 | ✅ 核心学习 | ⚠️ 进阶目标 |
| <strong>高级</strong> | ✅ 轻松掌握 | ✅ 深入完善 | ✅ 生产环境模式 |

### 为职业发展做好准备的技能

**完成本工作坊后，你将能够:**

✅ <strong>构建以隐私为先的应用</strong>
- 处理 PHI 的医疗应用/在本地处理 PII
- 满足合规要求的金融服务
- 满足数据主权要求的政府系统

✅ <strong>针对边缘环境进行优化</strong>
- 资源有限的 IoT 设备
- 离线优先的移动应用
- 低延迟实时系统

✅ <strong>设计智能架构</strong>
- 用于复杂工作流的多智能体系统
- 边缘与云端混合部署
- 经过成本优化的 AI 基础设施

✅ **引领 Edge AI 项目**
- 评估项目采用 Edge AI 的可行性
- 选择合适的模型和框架
- 设计可扩展的本地 AI 解决方案

---

## 🗺️ 工作坊结构

### 课程概览 (6 场课程 × 30 分钟 = 3 小时)

| 课程 | 主题 | 重点 | 时长 |
|---------|-------|-------|----------|
| **1** | 开始使用 Foundry Local | 安装、验证、首次补全 | 30 分钟 |
| **2** | 使用 RAG 构建 AI 解决方案 | 提示工程、嵌入、评估 | 30 分钟 |
| **3** | 开源模型 | 模型发现、基准测试、选择 | 30 分钟 |
| **4** | 前沿模型 | SLM 与 LLM、优化、框架 | 30 分钟 |
| **5** | AI 驱动的智能体 | 智能体设计、编排、记忆 | 30 分钟 |
| **6** | 将模型用作工具 | 路由、链式调用、扩展策略 | 30 分钟 |

---

## 🚀 快速开始

### 先决条件

**系统要求:**
- <strong>操作系统</strong>: Windows 10/11、macOS 11+ 或 Linux (Ubuntu 20.04+)
- <strong>内存</strong>: 最低 8GB，建议 16GB+
- <strong>存储空间</strong>: 为模型预留 10GB+ 可用空间
- **CPU**: 支持 AVX2 的现代处理器
- **GPU** (可选)：兼容 CUDA 的设备或用于加速的 Qualcomm NPU

**软件要求:**
- **Python 3.11+** ([下载](https://www.python.org/downloads/))
- **Microsoft Foundry Local** ([安装指南](#1-install-foundry-local))
- **Git** ([下载](https://git-scm.com/downloads))
- **Visual Studio Code** (推荐) ([下载](https://code.visualstudio.com/))

### 分三步完成设置

#### 1. 安装 Foundry Local

**Windows:**
```powershell
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**验证安装:**
```bash
foundry --version
foundry server status
```

**在此示例中使用显式端口启动 Foundry Local**

```bash
# Choose a port for this example; Foundry Local may otherwise use a dynamic port.
foundry server start --port 58123

# Or use a different port
foundry server start --port 58000
```

**验证是否正常运行:**
```bash
# Check service status
foundry server status

# Test the endpoint
curl http://127.0.0.1:58123/v1/models
```
<strong>查找可用模型</strong>
若要查看 Foundry Local 实例中有哪些可用模型，可以查询模型端点：

```bash
# cmd/bash/powershell
foundry model list
```

使用 Web 端点 

```bash
# Windows PowerShell
powershell -Command "Invoke-RestMethod -Uri 'http://127.0.0.1:58123/v1/models' -Method Get"

# Or using curl (if available)
curl http://127.0.0.1:58123/v1/models
```

#### 2. 克隆代码库并安装依赖项

```bash
# Clone repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners/Workshop

# Create virtual environment
python -m venv .venv

# Activate virtual environment
# Windows:
.\.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

#### 3. 运行你的第一个示例

```bash
# Start Foundry Local and load a model
foundry run phi-4-mini

# Run the chat bootstrap sample
cd samples
python -m session01.chat_bootstrap "What is edge AI?"
```

**✅ 成功!** 你应该会看到一条关于边缘 AI 的流式响应。

---

## 📦 工作坊资源

### Python 示例

循序渐进的动手示例，演示每个概念：

| 课程 | 示例 | 说明 | 运行时间 |
|---------|--------|-------------|----------|
| 1 | [`chat_bootstrap.py`](../../../Workshop/samples/session01/chat_bootstrap.py) | 基础聊天和流式传输 | ~30 秒 |
| 2 | [`rag_pipeline.py`](../../../Workshop/samples/session02/rag_pipeline.py) | 使用嵌入的 RAG | ~45 秒 |
| 2 | [`rag_eval_ragas.py`](../../../Workshop/samples/session02/rag_eval_ragas.py) | RAG 质量评估 | ~60 秒 |
| 3 | [`benchmark_oss_models.py`](../../../Workshop/samples/session03/benchmark_oss_models.py) | 多模型基准测试 | ~2–3 分钟 |
| 4 | [`model_compare.py`](../../../Workshop/samples/session04/model_compare.py) | SLM 与 LLM 比较 | ~45 秒 |
| 5 | [`agents_orchestrator.py`](../../../Workshop/samples/session05/agents_orchestrator.py) | 多智能体系统 | ~60 秒 |
| 6 | [`models_router.py`](../../../Workshop/samples/session06/models_router.py) | 基于意图的路由 | ~45 秒 |
| 6 | [`models_pipeline.py`](../../../Workshop/samples/session06/models_pipeline.py) | 多步骤流水线 | ~60 秒 |

### Jupyter 笔记本

通过说明和可视化进行交互式探索：

| 课程 | 笔记本 | 说明 | 难度 |
|---------|----------|-------------|------------|
| 1 | [`session01_chat_bootstrap.ipynb`](./notebooks/session01_chat_bootstrap.ipynb) | 聊天基础与流式传输 | ⭐ 初级 |
| 2 | [`session02_rag_pipeline.ipynb`](./notebooks/session02_rag_pipeline.ipynb) | 构建 RAG 系统 | ⭐⭐ 中级 |
| 2 | [`session02_rag_eval_ragas.ipynb`](./notebooks/session02_rag_eval_ragas.ipynb) | 评估 RAG 质量 | ⭐⭐ 中级 |
| 3 | [`session03_benchmark_oss_models.ipynb`](./notebooks/session03_benchmark_oss_models.ipynb) | 模型基准测试 | ⭐⭐ 中级 |
| 4 | [`session04_model_compare.ipynb`](./notebooks/session04_model_compare.ipynb) | 模型比较 | ⭐⭐ 中级 |
| 5 | [`session05_agents_orchestrator.ipynb`](./notebooks/session05_agents_orchestrator.ipynb) | 智能体编排 | ⭐⭐⭐ 高级 |
| 6 | [`session06_models_router.ipynb`](./notebooks/session06_models_router.ipynb) | 意图路由 | ⭐⭐⭐ 高级 |
| 6 | [`session06_models_pipeline.ipynb`](./notebooks/session06_models_pipeline.ipynb) | 流水线编排 | ⭐⭐⭐ 高级 |

### 文档

全面的指南和参考资料：

| 文档 | 说明 | 适用场景 |
|----------|-------------|----------|
| [QUICK_START.md](./QUICK_START.md) | 快速设置指南 | 从头开始时 |
| [QUICK_REFERENCE.md](./QUICK_REFERENCE.md) | 命令和 API 速查表 | 需要快速解答时 |
| [FOUNDRY_SDK_QUICKREF.md](./FOUNDRY_SDK_QUICKREF.md) | SDK 模式和示例 | 编写代码时 |
| [ENV_CONFIGURATION.md](./ENV_CONFIGURATION.md) | 环境变量指南 | 配置示例时 |
| [notebooks/TROUBLESHOOTING.md](./notebooks/TROUBLESHOOTING.md) | 常见问题及解决方法 | 调试问题时 |

---

## 🎓 学习路径建议

### 适合初学者 (3–4 小时)
1. ✅ 课程 1：开始使用 (重点关注设置和基础聊天)
2. ✅ 课程 2：RAG 基础 (初期可跳过评估)
3. ✅ 课程 3：简单基准测试 (仅测试 2 个模型)
4. ⏭️ 暂时跳过课程 4–6
5. 🔄 构建第一个应用后再回来学习课程 4–6

### 适合中级开发者 (3 小时)
1. ⚡ 课程 1：快速验证设置
2. ✅ 课程 2：完成包含评估的 RAG 流水线
3. ✅ 课程 3：完整的基准测试套件
4. ✅ 课程 4：模型优化
5. ✅ 课程 5–6：重点学习架构模式

### 适合高级从业者 (2–3 小时)
1. ⚡ 课程 1–3：快速复习和验证
2. ✅ 课程 4：深入优化
3. ✅ 课程 5：多智能体架构
4. ✅ 课程 6：生产环境模式和扩展
5. 🚀 拓展：构建自定义路由逻辑和混合部署

---

## 工作坊课程资料包 (聚焦式 30 分钟实验)

如果你正在按照精简的 6 课程工作坊形式学习，请使用这些专门指南 (每份指南都对应并补充上文更全面的模块文档):

| 工作坊课程 | 指南 | 核心重点 |
|------------------|-------|------------|
| 1 | [Session01-GettingStartedFoundryLocal](./Session01-GettingStartedFoundryLocal.md) | 安装、验证、运行 phi 和 GPT-OSS-20B、加速 |
| 2 | [Session02-BuildAISolutionsRAG](./Session02-BuildAISolutionsRAG.md) | 提示工程、RAG 模式、CSV 和文档依据、迁移 |
| 3 | [Session03-OpenSourceModels](./Session03-OpenSourceModels.md) | Hugging Face 集成、基准测试、模型选择 |
| 4 | [Session04-CuttingEdgeModels](./Session04-CuttingEdgeModels.md) | SLM 与 LLM、WebGPU、Chainlit RAG、ONNX 加速 |
| 5 | [Session05-AIPoweredAgents](./Session05-AIPoweredAgents.md) | 智能体角色、记忆、工具、编排 |
| 6 | [Session06-ModelsAsTools](./Session06-ModelsAsTools.md) | 路由、链式调用、扩展至 Azure 的路径 |

每个会话文件都包含：摘要、学习目标、30 分钟演示流程、起始项目、验证清单、故障排除，以及官方 Foundry Local Python SDK 的参考资料。

### 示例脚本

安装研讨会依赖项 (Windows):

```powershell
cd Workshop
py -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
```

macOS / Linux：

```bash
cd Workshop
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

如果在与 macOS 不同的 (Windows) 机器或虚拟机上运行 Foundry Local 服务，请导出端点：

```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

| 会话 | 脚本(复数) | 说明 |
|---------|-----------|-------------|
| 1 | `samples/session01/chat_bootstrap.py` | 初始化服务并进行流式聊天 |
| 2 | `samples/session02/rag_pipeline.py` | 最简 RAG (内存嵌入) |
|   | `samples/session02/rag_eval_ragas.py` | 使用 ragas 指标评估 RAG |
| 3 | `samples/session03/benchmark_oss_models.py` | 多模型延迟与吞吐量基准测试 |
| 4 | `samples/session04/model_compare.py` | SLM 与 LLM 对比 (延迟与示例输出) |
| 5 | `samples/session05/agents_orchestrator.py` | 双智能体研究 → 编辑流程 |
| 6 | `samples/session06/models_router.py` | 基于意图的路由演示 |
|   | `samples/session06/models_pipeline.py` | 多步计划/执行/优化链 |

### 环境变量 (所有示例通用)

| 变量 | 用途 | 示例 |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | 基础示例的默认单模型别名 | `qwen3-0.6b` |
| `SLM_ALIAS` / `LLM_ALIAS` | 用于对比的明确 SLM 与较大模型 | `qwen3-0.6b` / `qwen2.5-7b` |
| `BENCH_MODELS` | 用于基准测试的别名逗号分隔列表 | `qwen2.5-0.5b,mistral-7b-v0.2` |
| `BENCH_ROUNDS` | 每个模型的基准测试重复次数 | `3` |
| `BENCH_PROMPT` | 基准测试中使用的提示 | `Explain retrieval augmented generation briefly.` |
| `EMBED_MODEL` | sentence-transformers 嵌入模型 | `sentence-transformers/all-MiniLM-L6-v2` |
| `RAG_QUESTION` | 覆盖 RAG 流程的测试查询 | `Why use RAG with local inference?` |
| `AGENT_QUESTION` | 覆盖智能体流程的查询 | `Explain why edge AI matters for compliance.` |
| `AGENT_MODEL_PRIMARY` | 研究智能体的模型别名 | `qwen3-0.6b` |
| `AGENT_MODEL_EDITOR` | 编辑智能体的模型别名 (可以不同) | `gpt-oss-20b` |
| `SHOW_USAGE` | 当 `1`时，会输出每次补全的 token 用量 | `1` |
| `RETRY_ON_FAIL` | 当 `1`时，遇到临时聊天错误会重试一次 | `1` |
| `RETRY_BACKOFF` | 重试前等待的秒数 | `1.0` |

如果未设置变量，脚本会采用合理的默认值。对于单模型演示，通常只需设置 `FOUNDRY_LOCAL_ALIAS`.

### 实用工具模块

现在，所有示例都共用一个辅助工具 `samples/workshop_utils.py` 它提供：

* 缓存 `FoundryLocalManager` 以及 OpenAI 客户端创建
* `chat_once()` 支持可选重试和用量输出的辅助工具
* 简单的 token 用量报告 (通过以下方式启用 `SHOW_USAGE=1`)

这减少了重复代码，并展示了高效编排本地模型的最佳实践。

## 可选增强功能 (跨会话)

| 主题 | 增强功能 | 会话 | 环境变量 / 开关 |
|-------|-------------|----------|--------------|
| 确定性 | 固定温度值 + 稳定的提示集 | 1–6 | 设置 `temperature=0`, `top_p=1` |
| Token 用量可见性 | 一致的成本/效率教学 | 1–6 | `SHOW_USAGE=1` |
| 优先流式传输首个 token | 感知延迟指标 | 1,3,4,6 | `BENCH_STREAM=1` (基准测试) |
| 重试韧性 | 处理临时冷启动 | 所有会话 | `RETRY_ON_FAIL=1` + `RETRY_BACKOFF` |
| 多模型智能体 | 异构角色分工 | 5 | `AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR` |
| 自适应路由 | 意图 + 成本启发式规则 | 6 | 通过升级逻辑扩展路由器 |
| 向量记忆 | 长期语义回忆 | 2,5,6 | 集成 FAISS/Chroma 嵌入索引 |
| 跟踪导出 | 审计与评估 | 2,5,6 | 每步追加 JSON 行 |
| 质量评估标准 | 定性跟踪 | 3–6 | 辅助评分提示 |
| 冒烟测试 | 研讨会前快速验证 | 所有会话 | `python Workshop/tests/smoke.py` |

### 确定性快速入门

```powershell
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
python Workshop\tests\smoke.py
```

对重复的相同输入，预期 token 数保持稳定。

### RAG 评估 (会话 2)

使用 `rag_eval_ragas.py` 在一个小型合成数据集上计算答案相关性、忠实度和上下文精确率：

```powershell
cd Workshop/samples
python -m session02.rag_eval_ragas
```

可以提供包含问题、上下文和标准答案的更大 JSONL 文件来扩展，然后将其转换为 Hugging Face `Dataset`.

## CLI 命令准确性附录

本研讨会特意只使用当前文档中列出的 / 稳定版 Foundry Local CLI 命令。

### 文档中列出的稳定命令

| 类别 | 命令 | 用途 |
|----------|---------|---------|
| 核心 | `foundry --version` | 显示已安装的版本 |
| 服务 | `foundry server start` | 启动本地服务 (（如果未自动启动）) |
| 服务 | `foundry server status` | 显示服务状态 |
| 模型 | `foundry model list` | 列出目录中的 / 可用模型 |
| 模型 | `foundry model download <alias>` | 将模型权重下载到缓存 |
| 模型 | `foundry run <alias>` | 运行模型；如果需要，CLI 会下载该模型 |
| 模型 | `foundry model unload <alias>` | 从内存中卸载模型 |
| 模型 | `foundry complete <model> "<prompt>"` | 发送一次性提示 |
| 服务 | `foundry server stop` | 停止 Foundry Local 服务器 |
| 缓存 | `foundry cache remove <alias>` | 移除缓存的模型 |
| 缓存 | `foundry cache list` | 列出缓存中的 (已下载的) 模型 |

### 一次性提示模式

不要使用已弃用的 `model chat` 子命令，请改用：

```powershell
foundry complete <alias> "Your question here"
```

这会执行一次提示/响应循环，然后退出。

### 已移除 / 应避免的模式

| 已弃用 / 未记录 | 替代方案 / 指南 |
|---------------------------|------------------------|
| `foundry model chat <model> "..."` | `foundry complete <model> "..."` |
| `foundry model list --running` | 使用普通的 `foundry model list` |
| `foundry model list --cached` | 使用 `foundry cache list` |
| `foundry model stats <model>` | 使用基准测试 Python 脚本 + 操作系统工具 (任务管理器 / `nvidia-smi`) |
| `foundry model benchmark ...` | `samples/session03/benchmark_oss_models.py` |

### 基准测试与遥测

- 延迟、p95、每秒 token 数：/首个 token 延迟 `samples/session03/benchmark_oss_models.py`
- 流式传输 (：设置)资源用量：操作系统监视工具 `BENCH_STREAM=1`
- 任务管理器、活动监视器， (随着上游 CLI 遥测命令趋于稳定，可通过少量编辑将其纳入会话 Markdown 文件。 `nvidia-smi`).

自动化代码检查防护

### 自动化代码检查工具可防止已弃用的 CLI 模式重新出现在 Markdown 文件的围栏代码块中：

脚本：

已弃用的模式会在代码围栏中被禁止。 `Workshop/scripts/lint_markdown_cli.py`

建议的替代方案：

已弃用
| 替代方案 | 基准测试脚本 + 系统工具 |
|------------|-------------|
| `foundry model chat <a> "..."` | `foundry complete <a> "..."` |
| `model list --running` | `model list` |
| `model list --cached` | `cache list` |
| `model stats` | 在本地运行： |
| `model benchmark` | `samples/session03/benchmark_oss_models.py` |
| `model list --available` | `model list` |

GitHub Action：
```powershell
python Workshop\scripts\lint_markdown_cli.py --verbose
```

每次推送和 PR 时都会运行。 `.github/workflows/markdown-cli-lint.yml` 可选的 pre-commit 钩子：

快速 CLI → SDK 迁移对照表
```bash
echo "python Workshop/scripts/lint_markdown_cli.py" > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```

## 任务

| CLI 单行命令 | SDK | Python (等效实现) 备注 | 运行一次模型 |
|------|---------------|-------------------------|-------|
| 提示 (初始化) | `foundry complete qwen3-0.6b "Hello"` | 使用 `FoundryLocalManager` ，使用 `Configuration`，下载 `manager.catalog.get_model("qwen3-0.6b")`加载它，调用/然后使用 `manager.start_web_service()`SDK 2.5.0 单例及可选 Web 服务模式 `manager.urls[0] + "/v1"` | 下载 |
| 缓存 (模型) 从 SDK 目录中解析模型 | `foundry model download qwen2.5-0.5b` | `model = manager.catalog.get_model("qwen2.5-0.5b"); model.download()` | 列出目录 |
| CLI 会汇总；SDK 目前需要按别名逐个实例化 | `foundry model list` | `# use manager for each alias or maintain known list` | 列出缓存中的模型 |
| 使用 Foundry Local CLI 检查已下载的模型 | `foundry cache list` | SDK 2.5.0 通过目录管理模型 | 获取端点 URL |
| 隐式 | (需要配置可选的 Web 服务) | `manager.urls[0] + "/v1"` | 预热模型 |
| 然后发送第一个提示 | `foundry run <alias>` 实用工具 | `chat_once(alias, messages=[...])` (实用工具会处理初始冷延迟预热) | 测量延迟 |
| 或新的导出脚本 | `python -m session03.benchmark_oss_models` | `import benchmark_oss_models` (建议使用脚本以获得一致的指标) | 停止 |
| 卸载模型 / 未提供此功能——请重启服务 | `foundry model unload <alias>` | (进程 / 通常不需要用于研讨会流程) | 获取 token 用量 |
| 查看输出 | (如果后端返回用量对象，则会提供) | `resp.usage.total_tokens` | 基准测试 Markdown 导出 |

## 使用脚本

运行一次新的基准测试 `Workshop/scripts/export_benchmark_markdown.py` 逻辑与……相同 (并生成适用于 GitHub 的 Markdown 表格及原始 JSON。 `samples/session03/benchmark_oss_models.py`) 示例

### 生成的文件：

```powershell
python Workshop\scripts\export_benchmark_markdown.py --models "qwen2.5-0.5b,mistral-7b-v0.2" --prompt "Explain retrieval augmented generation briefly." --rounds 3 --output benchmark_report.md
```

文件
| 内容 | Markdown 表格 + 结果解读提示 |
|------|----------|
| `benchmark_report.md` | 原始指标数组 |
| `benchmark_report.json` | 用于差异对比 (趋势跟踪 / 设置) |

在环境中，以便在支持时包含首个 token 延迟。 `BENCH_STREAM=1` 在

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->