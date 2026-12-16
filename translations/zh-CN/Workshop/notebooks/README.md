# 工作坊笔记本

> **通过交互式 Jupyter 笔记本实践边缘 AI 学习**
>
> 循序渐进、自定进度的教程，使用 Microsoft Foundry Local 和小型语言模型，从基础聊天补全逐步深入到高级多智能体系统。

---

## 📖 简介

欢迎来到 **面向初学者的 EdgeAI 工作坊笔记本** 合集。这些交互式 Jupyter 笔记本提供实践学习体验，让你实时编写、运行和试验边缘 AI 代码。

### 为什么选择 Jupyter 笔记本？

与传统教程不同，这些笔记本提供：

- <strong>交互式学习</strong>: 运行代码单元格并立即查看结果
- <strong>动手试验</strong>: 修改参数并实时观察变化
- <strong>文档说明</strong>: 内联说明和 Markdown 单元格将引导你理解相关概念
- <strong>可复现性</strong>: 可供参考和重复使用的完整示例
- <strong>可视化</strong>: 直接查看性能指标、嵌入向量和结果

### 这些笔记本有何特别之处？

每个笔记本的设计都遵循 <strong>可用于生产环境的最佳实践</strong>:

✅ <strong>全面的错误处理</strong> - 优雅降级并提供信息明确的错误消息  
✅ <strong>类型提示和文档</strong> - 清晰的函数签名和文档字符串  
✅ <strong>性能监控</strong> - 跟踪令牌用量并测量延迟  
✅ <strong>模块化设计</strong> - 可根据项目需求调整的可复用模式  
✅ <strong>循序渐进的复杂度</strong> - 系统地在前面课程的基础上逐步深入

---

## 🎯 学习目标

### 你将掌握的核心技能

通过学习这些笔记本，你将掌握：

1. **本地 AI 服务管理**
   - 配置和管理 Microsoft Foundry Local 服务
   - 为你的硬件选择并加载合适的模型
   - 监控资源用量并优化性能
   - 处理服务发现和运行状况检查

2. **AI 应用开发**
   - 在本地实现兼容 OpenAI 的聊天补全
   - 构建流式接口，提升用户体验
   - 为小型语言模型设计有效提示词
   - 将本地模型集成到应用中

3. **检索增强生成 (RAG)**
   - 使用向量嵌入创建语义搜索
   - 基于特定领域的文档生成 LLM 回复
   - 使用 RAGAS 指标评估 RAG 质量
   - 从原型扩展到生产环境

4. <strong>性能优化</strong>
   - 系统地对多个模型进行基准测试
   - 测量延迟、吞吐量和首令牌时间
   - 比较小型语言模型与大型语言模型
   - 根据性能选择最优模型/质量权衡

5. <strong>多智能体编排</strong>
   - 为不同任务设计专用智能体
   - 实现智能体记忆和上下文管理
   - 在复杂工作流中协调多个智能体
   - 构建用于智能体协作的协调器模式

6. <strong>智能模型路由</strong>
   - 实现意图检测和模式匹配
   - 自动将查询路由到合适的模型
   - 构建多步骤流水线 (规划 → 执行 → 优化)
   - 设计可扩展的模型即工具架构

---

## 🎓 学习成果

### 你将构建的内容

| 笔记本 | 交付成果 | 展示的技能 | 难度 |
|----------|-------------|---------------------|------------|
| **课程 01** | 支持流式输出的聊天应用 | 服务设置、基础补全、流式用户体验 | ⭐ 初级 |
| **课程 02 (RAG)** | 带评估功能的 RAG 流水线 | 嵌入、语义搜索、质量指标 | ⭐⭐ 中级 |
| **课程 02 (评估)** | RAG 质量评估器 | RAGAS 指标、系统化评估 | ⭐⭐ 中级 |
| **课程 03** | 多模型基准测试 | 性能测量、模型比较 | ⭐⭐ 中级 |
| **课程 04** | SLM 与 LLM 比较器 | 权衡分析、优化策略 | ⭐⭐⭐ 高级 |
| **课程 05** | 多智能体编排器 | 智能体设计、记忆、协调 | ⭐⭐⭐ 高级 |
| **课程 06 (路由器)** | 智能路由系统 | 意图检测、模型选择 | ⭐⭐⭐ 高级 |
| **课程 06 (流水线)** | 多步骤流水线 | 规划/执行/优化工作流 | ⭐⭐⭐ 高级 |

### 能力进阶

```
Session 01 ────► Session 02 ────► Session 03 ────► Session 04 ────► Session 05-06
   Basic            RAG             Benchmarking      Comparison      Multi-Agent
   Chat             Systems         & Performance     & Optimization  Orchestration
   
Foundation    │   Intermediate   │   Advanced       │   Expert
──────────────┴──────────────────┴──────────────────┴──────────────►
```

---

## 📅 工作坊日程

### 🚀 半日工作坊 (3.5 小时)

**适合：团队培训、黑客马拉松、会议工作坊**

| 时间 | 时长 | 课程 | 主题 | 活动 |
|------|----------|---------|--------|------------|
| **0:00** | 30 分钟 | 设置与介绍 | 环境设置、安装 Foundry Local | 安装依赖项，验证设置 |
| **0:30** | 30 分钟 | 课程 01 | 基础聊天补全、流式输出 | 运行笔记本，修改提示词 |
| **1:00** | 45 分钟 | 课程 02 | RAG 流水线、嵌入、评估 | 构建 RAG 系统，测试查询 |
| **1:45** | 15 分钟 | 休息 | ☕ 咖啡与答疑 | — |
| **2:00** | 30 分钟 | 课程 03 | 多模型基准测试 | 比较 3 个以上模型 |
| **2:30** | 30 分钟 | 课程 04 | SLM 与 LLM 的权衡 | 分析性能/质量 |
| **3:00** | 30 分钟 | 课程 05–06 | 多智能体系统与路由 | 探索高级模式 |

<strong>成果</strong>: 参与者将带走 6 个可运行的边缘 AI 应用和可用于生产环境的代码模式。

---

### 🎓 全天工作坊 (6 小时)

**适合：深入培训、训练营、大学课程**

| 时间 | 时长 | 课程 | 主题 | 活动 |
|------|----------|---------|--------|------------|
| **0:00** | 45 分钟 | 设置与理论 | 环境设置、边缘 AI 基础 | 安装、验证并讨论应用场景 |
| **0:45** | 45 分钟 | 课程 01 | 深入了解聊天补全 | 实现基础聊天和流式聊天 |
| **1:30** | 30 分钟 | 休息 | ☕ 咖啡与交流 | — |
| **2:00** | 60 分钟 | 课程 02 (两者) | RAG 流水线 + RAGAS 评估 | 构建完整的 RAG 系统 |
| **3:00** | 30 分钟 | 动手实验 1 | 针对你的领域定制 RAG | 应用于自己的文档 |
| **3:30** | 30 分钟 | 午餐 | 🍽️ | — |
| **4:00** | 45 分钟 | 课程 03 | 基准测试方法 | 系统化模型比较 |
| **4:45** | 45 分钟 | 课程 04 | 优化策略 | SLM 与 LLM 分析 |
| **5:30** | 60 分钟 | 课程 05–06 | 高级编排 | 多智能体系统、路由 |
| **6:30** | 30 分钟 | 动手实验 2 | 构建自定义智能体系统 | 设计你自己的编排器 |

<strong>成果</strong>: 深入理解边缘 AI 模式，并完成 2 个自定义项目。

---

### 📚 自定进度学习 (2 周)

**适合：个人学习者、在线课程、自学**

#### 第 1 周：基础 (6 小时)

| 日期 | 重点 | 时长 | 笔记本 | 作业 |
|-----|-------|----------|-----------|----------|
| <strong>周一</strong> | 设置与基础 | 1.5 小时 | 课程 01 | 修改提示词，测试流式输出 |
| <strong>周三</strong> | RAG 基础 | 2 小时 | 课程 02 (两者) | 添加你自己的文档 |
| <strong>周五</strong> | 基准测试 | 1.5 小时 | 课程 03 | 比较其他模型 |
| <strong>周六</strong> | 复习与练习 | 1 小时 | 第 1 周全部内容 | 完成练习并调试 |

#### 第 2 周：进阶 (5 小时)

| 日期 | 重点 | 时长 | 笔记本 | 作业 |
|-----|-------|----------|-----------|----------|
| <strong>周一</strong> | 优化 | 1.5 小时 | 课程 04 | 记录权衡因素 |
| <strong>周三</strong> | 多智能体系统 | 2 小时 | 课程 05 | 设计自定义智能体 |
| <strong>周五</strong> | 智能路由 | 1.5 小时 | 课程 06 (两者) | 构建路由逻辑 |
| <strong>周六</strong> | 最终项目 | 2 小时 | 集成 | 组合多种模式 |

<strong>成果</strong>: 掌握边缘 AI 模式，并完成一个作品集项目。

---

## 📔 笔记本简介

### 📘 课程 01：聊天入门
<strong>文件</strong>: `session01_chat_bootstrap.ipynb`  
<strong>时长</strong>: 20–30 分钟  
<strong>先决条件</strong>: 无  
<strong>难度</strong>: ⭐ 初级

<strong>你将学到</strong>:
- 安装并配置 Foundry Local Python SDK
- 使用 `FoundryLocalManager` 实现自动服务发现
- 通过兼容 OpenAI 的 API 实现基础聊天补全
- 构建流式响应，提升用户体验
- 妥善处理错误和服务不可用的情况

<strong>关键概念</strong>: 服务管理、聊天补全、流式输出、错误处理

<strong>你将构建</strong>: 支持流式输出的交互式聊天应用

---

### 📗 课程 02：RAG 流水线
<strong>文件</strong>: `session02_rag_pipeline.ipynb`  
<strong>时长</strong>: 30–45 分钟  
<strong>先决条件</strong>: 课程 01  
<strong>难度</strong>: ⭐⭐ 中级

<strong>你将学到</strong>:
- 实现检索增强生成 (RAG) 模式
- 使用 sentence-transformers 创建向量嵌入
- 使用余弦相似度构建语义搜索
- 基于领域文档生成 LLM 回复
- 使用导入保护处理可选依赖项

<strong>关键概念</strong>: RAG 架构、嵌入、语义搜索、向量相似度

<strong>你将构建</strong>: 基于文档的问答系统

---

### 📗 课程 02：使用 RAGAS 评估 RAG
<strong>文件</strong>: `session02_rag_eval_ragas.ipynb`  
<strong>时长</strong>: 30–45 分钟  
<strong>先决条件</strong>: 课程 02：RAG 流水线  
<strong>难度</strong>: ⭐⭐ 中级

<strong>你将学到</strong>:
- 使用行业标准指标评估 RAG 质量
- 测量上下文相关性、答案相关性和忠实度
- 使用 RAGAS 框架进行系统化评估
- 发现并修复 RAG 质量问题
- 为你的领域构建评估数据集

<strong>关键概念</strong>: RAG 评估、RAGAS 指标、质量测量、系统化测试

<strong>你将构建</strong>: RAG 质量评估框架

---

### 📙 课程 03：开源模型基准测试
<strong>文件</strong>: `session03_benchmark_oss_models.ipynb`  
<strong>时长</strong>: 30–45 分钟  
<strong>先决条件</strong>: 课程 01  
<strong>难度</strong>: ⭐⭐ 中级

<strong>你将学到</strong>:
- 系统地对多个模型进行基准测试
- 测量延迟、吞吐量和首令牌时间
- 在模型发生故障时实现优雅降级
- 比较不同模型系列的性能
- 可视化并分析基准测试结果

<strong>关键概念</strong>: 性能基准测试、延迟测量、模型比较、统计分析

<strong>你将构建</strong>: 多模型基准测试套件

---

### 📙 课程 04：模型比较 (SLM 与 LLM)
<strong>文件</strong>: `session04_model_compare.ipynb`  
<strong>时长</strong>: 30–45 分钟  
<strong>先决条件</strong>: 课程 01、03  
<strong>难度</strong>: ⭐⭐⭐ 高级

<strong>你将学到</strong>:
- 比较小型语言模型与大型语言模型
- 分析性能与质量之间的权衡
- 测量边缘部署适用性指标
- 根据部署限制选择最优模型
- 记录模型选择的决策标准

<strong>关键概念</strong>: 模型选择、权衡分析、优化策略、部署规划

<strong>你将构建</strong>: SLM 与 LLM 比较框架

---

### 📕 课程 05：多智能体编排器
<strong>文件</strong>: `session05_agents_orchestrator.ipynb`  
<strong>时长</strong>: 45–60 分钟  
<strong>先决条件</strong>: 课程 01–02  
<strong>难度</strong>: ⭐⭐⭐ 高级

<strong>你将学到</strong>:
- 为不同任务设计专用智能体
- 实现智能体记忆和上下文管理
- 构建用于智能体协作的协调器模式
- 处理智能体通信和交接
- 监控多智能体系统性能

<strong>关键概念</strong>: 智能体架构、协调器模式、记忆管理、智能体编排

<strong>你将构建</strong>: 包含协调器和专用智能体的多智能体系统

---

### 📕 课程 06：模型路由器
<strong>文件</strong>: `session06_models_router.ipynb`  
<strong>时长</strong>: 30–45 分钟  
<strong>先决条件</strong>: 课程 01、03  
<strong>难度</strong>: ⭐⭐⭐ 高级

<strong>你将学到</strong>:
- 实现意图检测和模式匹配
- 构建基于关键词的模型路由
- 自动将查询路由到合适的模型
- 配置多模型注册表
- 监控路由决策和性能

<strong>关键概念</strong>: 意图检测、模型路由、模式匹配、智能选择

<strong>你将构建</strong>: 智能模型路由系统

---

### 📕 课程 06：多步骤流水线
<strong>文件</strong>: `session06_models_pipeline.ipynb`  
<strong>时长</strong>: 30–45 分钟  
<strong>先决条件</strong>: 课程 01、06：路由器  
<strong>难度</strong>: ⭐⭐⭐ 高级

<strong>你将学到</strong>:
- 构建多步骤 AI 流水线 (规划 → 执行 → 优化)
- 集成路由器以智能选择模型
- 实现流水线错误处理和恢复
- 监控流水线性能和各个阶段
- 设计可扩展的模型即工具架构

<strong>关键概念</strong>: 流水线架构、多阶段处理、错误恢复、可扩展性模式

<strong>你将构建</strong>: 带路由功能的多步骤智能流水线

---

## 🚀 开始使用

### 先决条件

<strong>系统要求</strong>:
- <strong>操作系统</strong>: Windows 10/11、macOS 11+ 或 Linux (Ubuntu 20.04+)
- <strong>内存</strong>: 最低 8GB，建议 16GB+
- <strong>存储空间</strong>: 模型需要至少 10GB 可用空间
- <strong>硬件</strong>: 支持 AVX2 的 CPU；GPU (CUDA、Qualcomm NPU) 可选

<strong>软件要求</strong>:
- **Python 3.11+** 并安装 pip
- **Jupyter Notebook** 或 **VS Code** 并安装 Jupyter 扩展
- **Microsoft Foundry Local** 已安装并配置
- **Git** (用于克隆代码仓库)

### 安装步骤

#### 1. 安装 Foundry Local

**Windows**:
```cmd
winget install Microsoft.FoundryLocal
```

**macOS**:
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

<strong>验证安装</strong>:
```bash
foundry --version
```

#### 2. 设置 Python 环境

```bash
# Navigate to Workshop directory
cd Workshop

# Create virtual environment
python -m venv .venv

# Activate virtual environment
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

#### 3. 启动 Foundry Local

```bash
# Load a model (auto-downloads if needed)
foundry run phi-4-mini

# Verify service is running
foundry server status
```

#### 4. 启动 Jupyter

```bash
# Start Jupyter Notebook
jupyter notebook notebooks/

# Or use VS Code with Jupyter extension
code notebooks/
```

### 快速验证

在 Python 单元格中运行以下代码以验证设置：

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
import openai

# Initialize SDK and the optional OpenAI-compatible web service.
config = Configuration(
    app_name="edgeai-for-beginners-workshop",
    web=Configuration.WebService(urls="http://127.0.0.1:0"),
)
FoundryLocalManager.initialize(config)
manager = FoundryLocalManager.instance

# Resolve and load the catalog model.
model = manager.catalog.get_model("phi-4-mini")
if model is None:
    raise ValueError("Model 'phi-4-mini' was not found in the catalog")
model.download()
model.load()
manager.start_web_service()

# Configure OpenAI client
client = openai.OpenAI(
    base_url=f"{manager.urls[0].rstrip('/')}/v1",
    api_key="none"
)

# Test chat completion
response = client.chat.completions.create(
    model=model.id,
    messages=[{"role": "user", "content": "Hello!"}]
)

print(response.choices[0].message.content)
```

<strong>预期输出</strong>: 本地模型返回问候语。

---

## 📝 工作坊最佳实践

### 面向讲师

<strong>工作坊开始前</strong>:
- ✅ 提前 1 周发送安装说明
- ✅ 在目标硬件上测试所有笔记本
- ✅ 为常见问题准备故障排除指南
- ✅ 准备备用模型 (如果 phi-4-mini 无法运行，可使用 phi-3.5-mini)
- ✅ 建立共享聊天频道以解答问题

<strong>工作坊期间</strong>:
- ✅ 先快速检查环境 (5 分钟)
- ✅ 立即分享故障排除资源
- ✅ 鼓励尝试和修改
- ✅ 合理安排休息时间 (每 2 节课后)
- ✅ 安排助教提供一对一帮助

<strong>工作坊结束后</strong>:
- ✅ 分享完整的可运行笔记本和解决方案
- ✅ 提供更多资源的链接
- ✅ 创建反馈调查以便改进
- ✅ 安排答疑时间以跟进后续问题

### 面向学习者

<strong>最大化学习效果</strong>:
- ✅ 在工作坊开始前完成设置
- ✅ 亲自运行每个代码单元格 (不要只看)
- ✅ 尝试不同的参数和提示词
- ✅ 记录心得和注意事项
- ✅ 遇到困难时及时提问 (其他人可能也有同样的问题)

<strong>应避免的常见陷阱</strong>:
- ❌ 跳过单元格执行顺序 (按顺序运行)
- ❌ 没有仔细阅读错误消息
- ❌ 不求甚解地匆忙完成
- ❌ 忽略 Markdown 说明
- ❌ 未保存修改后的笔记本

<strong>调试技巧</strong>:
1. <strong>服务未运行</strong>: 检查 `foundry server status`
2. <strong>导入错误</strong>: 确认已激活虚拟环境
3. <strong>找不到模型</strong>: 运行 `foundry model list` 以列出已加载的模型
4. <strong>性能缓慢</strong>: 检查内存使用情况并关闭其他应用程序
5. <strong>结果异常</strong>: 重启内核并从头运行所有单元格

---

## 🔗 其他资源

### 工作坊材料

- **[工作坊主指南](../Readme.md)** - 概述、学习目标、职业发展成果
- **[Python 示例](../../../../Workshop/samples)** - 各节课对应的 Python 脚本
- **[课程指南](../../../../Workshop)** - 详细的 Markdown 指南 (Session01-06)
- **[脚本](../../../../Workshop/scripts)** - 验证和测试工具
- **[故障排除](./TROUBLESHOOTING.md)** - 常见问题及解决方案
- **[快速入门](./quickstart.md)** - 快速入门指南

### 文档

- **[Foundry Local 文档](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)** - Microsoft 官方文档
- **[OpenAI Python SDK](https://github.com/openai/openai-python)** - OpenAI SDK 参考文档
- **[Sentence Transformers](https://www.sbert.net/)** - 嵌入模型文档
- **[RAGAS 框架](https://docs.ragas.io/)** - RAG 评估指标

### 社区

- **[GitHub 讨论区](https://github.com/microsoft/edgeai-for-beginners/discussions)** - 提问并分享项目
- **[Azure AI Foundry Discord](https://discord.com/invite/ByRwuEEgH4)** - 实时社区支持
- **[Stack Overflow](https://stackoverflow.com/questions/tagged/foundry-local)** - 技术问答

---

## 🎯 学习路径建议

### 初学者路线 (从这里开始)

1. **第 01 节** - 聊天入门
2. **第 02 节** - RAG 流水线
3. **第 03 节** - 模型基准测试

<strong>时长</strong>: ~2 小时 | <strong>重点</strong>: 基础模式

---

### 中级路线

1. 完成初学者路线
2. **第 02 节** - RAG 评估
3. **第 04 节** - 模型比较

<strong>时长</strong>: ~4 小时 | <strong>重点</strong>: 质量与优化

---

### 高级路线 (完整工作坊)

1. 完成中级路线
2. **第 05 节** - 多智能体编排器
3. **第 06 节** - 模型路由器
4. **第 06 节** - 多步骤流水线

<strong>时长</strong>: ~6 小时 | <strong>重点</strong>: 生产环境模式

---

### 自定义项目路线

1. 完成初学者路线 (第 01-03 节)
2. 根据你的目标选择一个高级课程：
   - **构建 RAG 应用?** → 第 02 节：评估
   - **优化性能?** → 第 04 节：比较
   - **复杂工作流?** → 第 05 节：编排器
   - **可扩展架构?** → 第 06 节：路由器 + 流水线

<strong>时长</strong>: ~3 小时 | <strong>重点</strong>: 项目特定技能

---

## 📊 成功指标

通过以下里程碑跟踪进度：

- [ ] <strong>完成设置</strong> - Foundry Local 正在运行，所有依赖项均已安装
- [ ] <strong>首次聊天</strong> - 已完成第 01 节，聊天流式传输正常
- [ ] **构建 RAG** - 已完成第 02 节，文档问答系统正常运行
- [ ] <strong>完成模型基准测试</strong> - 已完成第 03 节，已收集性能数据
- [ ] <strong>分析权衡</strong> - 已完成第 04 节，已记录模型选择标准
- [ ] <strong>完成智能体编排</strong> - 已完成第 05 节，多智能体系统正常运行
- [ ] <strong>实现路由</strong> - 已完成第 06 节，智能模型选择功能正常
- [ ] <strong>自定义项目</strong> - 将工作坊中的模式应用于你自己的用例

---

## 🤝 参与贡献

发现问题或有建议？欢迎参与贡献!

- <strong>报告问题</strong>: [GitHub 问题](https://github.com/microsoft/edgeai-for-beginners/issues)
- <strong>提出改进建议</strong>: [GitHub 讨论区](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **提交 PR**: 请参阅 [贡献指南](../../AGENTS.md)

---

## 📄 许可证

本工作坊属于 [EdgeAI for Beginners](https://github.com/microsoft/edgeai-for-beginners) 代码库，并根据 [MIT 许可证](../../../../LICENSE).

---

**准备好构建可用于生产环境的 Edge AI 应用了吗?**  
**从 [第 01 节：聊天入门](./session01_chat_bootstrap.ipynb) →**

---

*最后更新：2025 年 10 月 8 日 | 工作坊版本：2.0*

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->