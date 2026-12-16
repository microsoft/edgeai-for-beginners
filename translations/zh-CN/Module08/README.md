# 模块 08：动手体验 Microsoft Foundry Local——完整开发者工具包

## 概述

[Microsoft Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) 代表着边缘 AI 开发的下一代方案，为开发者提供强大的工具，可在本地构建、部署和扩展 AI 应用，同时与 Azure AI Foundry 无缝集成。本模块全面介绍 Foundry Local，涵盖从安装到高级智能体开发的内容。

**关键技术:**
- Microsoft Foundry Local CLI 和 SDK
- Azure AI Foundry 集成
- 设备端模型推理
- 本地模型缓存和优化
- 基于智能体的架构

## 学习目标

完成本模块后，你将能够：

- **掌握 Foundry Local**: 在 Windows 11 开发环境中安装、配置和优化
- <strong>部署多种模型</strong>: 使用 CLI 命令在本地运行 phi、qwen、deepseek 和 GPT 模型
- <strong>构建生产级解决方案</strong>: 通过高级提示工程和数据集成创建 AI 应用
- <strong>利用开源生态系统</strong>: 集成 Hugging Face 模型和社区贡献
- **开发 AI 智能体**: 构建具备接地和编排能力的智能智能体
- <strong>实现企业级模式</strong>: 创建可用于生产部署的模块化、可扩展 AI 解决方案

## 课程结构

### [1：开始使用 Foundry Local](./01.FoundryLocalSetup.md)
<strong>重点</strong>: 安装、CLI 设置、模型部署和硬件优化

<strong>主要主题</strong>: 完整安装 • CLI 命令 • 模型缓存 • 硬件加速 • 多模型部署

<strong>示例</strong>: [REST 聊天快速入门](./samples/01/README.md) • [OpenAI SDK 集成](./samples/02/README.md) • [模型发现与基准测试](./samples/03/README.md)

<strong>时长</strong>: 2-3 小时 | <strong>级别</strong>: 初级

---

### [2：使用 Azure AI Foundry 构建 AI 解决方案](./02.AzureAIFoundryIntegration.md)
<strong>重点</strong>: 高级提示工程、数据集成和云连接

<strong>主要主题</strong>: 提示工程 • 数据集成 • Azure 工作流 • 性能优化 • 监控

<strong>示例</strong>: [Chainlit RAG 应用](./samples/04/README.md)

<strong>时长</strong>: 2-3 小时 | <strong>级别</strong>: 中级

---

### [3：Foundry Local 开源模型](./03.OpenSourceModels.md)
<strong>重点</strong>: Hugging Face 集成、自带模型（BYOM）策略和社区模型

<strong>主要主题</strong>: HuggingFace 集成 • 自带模型 • Model Mondays 见解 • 社区贡献 • 模型选择

<strong>示例</strong>: [多智能体编排](./samples/05/README.md)

<strong>时长</strong>: 2-3 小时 | <strong>级别</strong>: 中级

---

### [4：探索前沿模型](./04.CuttingEdgeModels.md)
<strong>重点</strong>: LLM 与 SLM、EdgeAI 实现和高级演示

<strong>主要主题</strong>: 模型比较 • 边缘与云端推理 • Phi + ONNX Runtime • Chainlit RAG 应用 • WebGPU 优化

<strong>示例</strong>: [模型即工具路由器](./samples/06/README.md)

<strong>时长</strong>: 3-4 小时 | <strong>级别</strong>: 高级

---

### [5：快速构建 AI 驱动的智能体](./05.AIPoweredAgents.md)
<strong>重点</strong>: 智能体架构、系统提示、接地和编排

<strong>主要主题</strong>: 智能体设计模式 • 系统提示工程 • 接地技术 • 多智能体系统 • 生产部署

<strong>示例</strong>: [多智能体编排](./samples/05/README.md) • [高级多智能体系统](./samples/09/README.md)

<strong>时长</strong>: 3-4 小时 | <strong>级别</strong>: 高级

---

### [6：Foundry Local——模型即工具](./06.ModelsAsTools.md)
<strong>重点</strong>: 模块化 AI 解决方案、企业级扩展和生产模式

<strong>主要主题</strong>: 模型作为工具 • 设备端部署 • SDK/API 集成 • 企业架构 • 扩展策略

<strong>示例</strong>: [模型即工具路由器](./samples/06/README.md) • [Foundry Tools Framework](./samples/10/README.md)

<strong>时长</strong>: 3-4 小时 | <strong>级别</strong>: 专家

---

### [7：直接 API 集成模式](./samples/07/README.md)
<strong>重点</strong>: 不依赖 SDK 的纯 REST API 集成，提供最大程度的控制

<strong>主要主题</strong>: HTTP 客户端实现 • 自定义身份验证 • 模型运行状况监控 • 流式响应 • 生产环境错误处理

<strong>示例</strong>: [直接 API 客户端](./samples/07/README.md)

<strong>时长</strong>: 2-3 小时 | <strong>级别</strong>: 中级

---

### [8：Windows 11 原生聊天应用](./samples/08/README.md)
<strong>重点</strong>: 构建集成 Foundry Local 的现代原生聊天应用

<strong>主要主题</strong>: Electron 开发 • Fluent Design System • Windows 原生集成 • 实时流式传输 • 聊天界面设计

<strong>示例</strong>: [Windows 11 聊天应用](./samples/08/README.md)

<strong>时长</strong>: 3-4 小时 | <strong>级别</strong>: 高级

---

### [9：高级多智能体编排](./samples/09/README.md)
<strong>重点</strong>: 复杂的智能体协调、专门任务委派和协作式 AI 工作流

<strong>主要主题</strong>: 智能体协调 • 函数调用模式 • 智能体间通信 • 工作流编排 • 质量保证机制

<strong>示例</strong>: [高级多智能体系统](./samples/09/README.md)

<strong>时长</strong>: 4-5 小时 | <strong>级别</strong>: 专家

---

### [10：Foundry Local 作为工具框架](./samples/10/README.md)
<strong>重点</strong>: 以工具为先的架构，用于将 Foundry Local 集成到现有应用和框架中

<strong>主要主题</strong>: LangChain 集成 • Semantic Kernel 函数 • REST API 框架 • CLI 工具 • Jupyter 集成 • 生产部署模式

<strong>示例</strong>: [Foundry Tools Framework](./samples/10/README.md)

<strong>时长</strong>: 4-5 小时 | <strong>级别</strong>: 专家

## 先决条件

Foundry Local 默认分配动态端口。使用 v2 的 Python 示例
SDK 会启动可选的 HTTP 服务，并从 `manager.urls`获取其 URL；外部
客户端可能需要使用以下位置显示的端口： `foundry server status`.

### 系统要求
- <strong>操作系统</strong>: Windows 11 (22H2 或更高版本)
- <strong>内存</strong>: 16GB RAM (较大型号推荐使用 32GB)
- <strong>存储空间</strong>: 为模型缓存预留 50GB 可用空间
- <strong>硬件</strong>: 推荐使用支持 NPU 的设备 (Copilot+ PC)，GPU 可选
- <strong>网络</strong>: 首次下载模型需要高速互联网连接

### 开发环境
- Visual Studio Code 和 AI Toolkit 扩展
- Python 3.11–3.13 和 pip (与共享的 Module08 requirements 兼容)
- 用于版本控制的 Git
- PowerShell 或命令提示符
- Azure CLI (云集成可选)

### 知识先决条件
- 对 AI 的基本了解/机器学习概念
- 熟悉命令行
- Python 编程基础
- REST API 概念
- 对提示和模型推理有基本了解

## 模块时间安排

<strong>各部分预计总时长</strong>: 将十个部分的预计时长相加后为 28-38 小时。多个部分会重复使用相同示例，因此该总时长并不代表完成每个独特示例一次所需的时间。

| 课程 | 重点领域 | 示例 | 时间 | 复杂度 |
|---------|------------|---------|------|------------|
|  1 | 设置与基础知识 | 01, 02, 03 | 2-3 小时 | 初级 |
|  2 | AI 解决方案 | 04 | 2-3 小时 | 中级 |
|  3 | 开源 | 05 | 2-3 小时 | 中级 |
|  4 | 高级模型 | 06 | 3-4 小时 | 高级 |
|  5 | AI 智能体 | 05, 09 | 3-4 小时 | 高级 |
|  6 | 企业工具 | 06, 10 | 3-4 小时 | 专家 |
|  7 | 直接 API 集成 | 07 | 2-3 小时 | 中级 |
|  8 | Windows 11 聊天应用 | 08 | 3-4 小时 | 高级 |
|  9 | 高级多智能体 | 09 | 4-5 小时 | 专家 |
| 10 | 工具框架 | 10 | 4-5 小时 | 专家 |

## 关键资源

**官方文档:**
- [Microsoft Foundry Local GitHub](https://github.com/microsoft/Foundry-Local) - 源代码和官方示例
- [Azure AI Foundry 文档](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/) - 完整的设置和使用指南
- [Model Mondays 系列](https://aka.ms/model-mondays) - 每周模型亮点和教程

**社区与支持:**
- [Foundry Local 讨论区](https://github.com/microsoft/Foundry-Local/discussions) - 社区问答和功能请求
- [Microsoft AI Developer Community](https://techcommunity.microsoft.com/category/artificialintelligence) - 最新消息和最佳实践

## 学习成果

完成本模块后，你将具备以下能力：

### 技术精通
- <strong>部署和管理</strong>: 在开发和生产环境中安装 Foundry Local
- <strong>集成模型</strong>: 无缝使用来自 Microsoft、Hugging Face 和社区资源的多种模型系列
- <strong>构建应用</strong>: 创建具备高级功能和优化的生产就绪型 AI 应用
- <strong>开发智能体</strong>: 实现具备接地、推理和工具集成功能的复杂 AI 智能体

### 战略理解
- <strong>架构决策</strong>: 在本地部署与云端部署之间做出明智选择
- <strong>性能优化</strong>: 针对不同硬件配置优化推理性能
- <strong>企业级扩展</strong>: 设计可从本地原型扩展到企业级部署的应用
- <strong>隐私与安全</strong>: 通过本地推理实现保护隐私的 AI 解决方案

### 创新能力
- <strong>快速原型设计</strong>: 快速构建并测试全部 10 种示例模式的 AI 应用概念
- <strong>社区集成</strong>: 利用开源模型并为生态系统作出贡献
- <strong>高级模式</strong>: 实现包括 RAG、智能体和工具集成在内的前沿 AI 模式
- <strong>框架精通</strong>: 以专家级水平集成 LangChain、Semantic Kernel、Chainlit 和 Electron
- <strong>生产部署</strong>: 将可扩展的 AI 解决方案从本地原型部署到企业系统
- <strong>面向未来的开发</strong>: 构建适用于新兴 AI 技术和模式的应用

## 开始使用

1. <strong>环境设置</strong>: 确保使用 Windows 11 和推荐的硬件 (参见先决条件)
2. **安装 Foundry Local**: 按照课程 1 完成安装和配置
3. **运行示例 01**: 从基本 REST API 集成开始，以验证设置
4. <strong>逐步完成示例</strong>: 完成示例 01-10，全面掌握相关内容

## 成功指标

通过全部 10 个综合示例跟踪你的进度：

### 基础级 (示例 01-03)
- [ ] 成功安装并配置 Foundry Local
- [ ] 完成 REST API 集成 (示例 01)
- [ ] 实现 OpenAI SDK 兼容性 (示例 02)
- [ ] 执行模型发现和基准测试 (示例 03)

### 应用级 (示例 04-06)
- [ ] 部署并运行至少 4 种不同的模型系列
- [ ] 构建可正常使用的 RAG 聊天应用 (示例 04)
- [ ] 创建多智能体编排系统 (示例 05)
- [ ] 实现智能模型路由 (示例 06)

### 高级集成级 (示例 07-10)
- [ ] 构建生产就绪型 API 客户端 (示例 07)
- [ ] 开发 Windows 11 原生聊天应用 (示例 08)
- [ ] 实现高级多智能体系统 (示例 09)
- [ ] 创建全面的工具框架 (示例 10)

### 精通指标
- [ ] 成功运行全部 10 个示例且无错误
- [ ] 至少针对特定用例自定义 3 个示例
- [ ] 在类似生产环境中部署 2 个或更多示例
- [ ] 为示例代码贡献改进或扩展
- [ ] 将 Foundry Local 模式集成到个人/和专业项目中

## 快速入门指南——全部 10 个示例

### 环境设置 (所有示例的必备条件)

```powershell
# 1. Clone and navigate to Module08
cd Module08

# 2. Create Python virtual environment
py -m venv .venv
.\.venv\Scripts\activate

# 3. Install base dependencies
pip install -r requirements.txt

# 4. Install Foundry Local (if not already installed)
winget install Microsoft.FoundryLocal

# 5. Verify Foundry Local and its catalog
foundry --version
foundry model ls
```

### 核心基础示例 (01-06)

**示例 01：REST 聊天快速入门**
```powershell
# The SDK downloads/loads its catalog model and starts the optional HTTP service.
python samples/01/chat_quickstart.py
```

**示例 02：OpenAI SDK 集成**
```powershell
# Run SDK demo
python samples/02/sdk_quickstart.py
```

**示例 03：模型发现与基准测试**
```powershell
# Run comprehensive model testing
samples/03/list_and_bench.cmd

# Or run individual components
foundry model ls
foundry run qwen2.5-0.5b
python Workshop/samples/session03/benchmark_oss_models.py
```

**示例 04：Chainlit RAG 应用**
```powershell
# Start RAG chat application
chainlit run samples/04/app.py -w
# Opens browser at http://localhost:<port>
```

**示例 05：多智能体编排**
```powershell
# Run agent coordinator demo
python -m samples.05.agents.coordinator

# Run specific agent examples
python samples/05/examples/specialists_demo.py
```

**示例 06：模型即工具路由器**
```powershell
# Optional catalog alias overrides
set GENERAL_MODEL=qwen3-0.6b
set CODE_MODEL=qwen2.5-0.5b

# Run intelligent router
python samples/06/router.py "Analyze this Python code for performance issues"
```

### 高级集成示例 (07-10)

**示例 07：直接 API 客户端**
```powershell
# Navigate to sample directory
cd samples/07

# Install additional dependencies
pip install -r requirements.txt

# Run basic API examples
python examples/basic_usage.py

# Try streaming responses
python examples/streaming.py

# Test production patterns
python examples/production.py
```

**示例 08：Windows 11 聊天应用**
```powershell
# Navigate to sample directory
cd samples/08

# Install Node.js dependencies
npm install

# Start Electron application
npm start

# Or build for production
npm run build
```

**示例 09：高级多智能体系统**
```powershell
# Navigate to sample directory
cd samples/09

# Install agent system dependencies
pip install -r requirements.txt

# Run basic coordination example
python examples/basic_coordination.py

# Try complex workflow
python examples/complex_workflow.py

# Interactive agent demo
python examples/interactive_demo.py
```

**示例 10：Foundry Tools 框架**
```powershell
# Navigate to sample directory
cd samples/10

# Install framework dependencies
pip install -r requirements.txt

# Run basic tools demo
python examples/basic_tools.py

# Start REST API server
python examples/rest_api_server.py
# API available at http://localhost:8080

# Try CLI application
python examples/cli_application.py --help

# Launch Jupyter notebook
jupyter notebook examples/jupyter_notebook.ipynb

# Test LangChain integration
python examples/langchain_demo.py
```

### 常见问题故障排除

**Foundry Local 连接错误**
```powershell
# Check service status
foundry model ls

# Restart if needed
foundry restart

# Verify endpoint accessibility
curl http://localhost:<port>/v1/models
```

<strong>模型加载问题</strong>
```powershell
# Inspect catalog aliases with `foundry model ls`; Python SDK samples download
# and load their selected models through their catalog model handles.
```

<strong>依赖项问题</strong>
```powershell
# Upgrade pip and reinstall
python -m pip install --upgrade pip
pip install -r requirements.txt --force-reinstall

# For Node.js samples
npm cache clean --force
npm install
```

## 总结

本模块代表了边缘 AI 开发的前沿，将 Microsoft 的企业级工具与开源生态系统的灵活性和创新相结合。通过完成全部 10 个综合示例，掌握 Foundry Local，你将走在 AI 应用开发的最前沿。

**完整学习路径:**
- <strong>基础</strong> (示例 01-03)：API 集成和模型管理
- <strong>应用</strong> (示例 04-06)：RAG、代理和智能路由 
- <strong>进阶</strong> (示例 07-10)：生产框架和企业集成

有关 Azure OpenAI 集成 (第 2 节)，请参阅各个示例的 README 文件，了解所需的环境变量和 API 版本设置。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->