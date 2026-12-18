# EdgeAI 入门 


![课程封面图片](../../translated_images/zh-CN/cover.eb18d1b9605d754b.webp)

[![GitHub 贡献者](https://img.shields.io/github/contributors/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/graphs/contributors)
[![GitHub 问题](https://img.shields.io/github/issues/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/issues)
[![GitHub 拉取请求](https://img.shields.io/github/issues-pr/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/pulls)
[![欢迎提交 PR](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)

[![GitHub 分支](https://img.shields.io/github/forks/microsoft/edgeai-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/edgeai-for-beginners/fork)


[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

按照以下步骤开始使用这些资源：

1. <strong>复刻此仓库</strong>: 点击 [![GitHub 分支](https://img.shields.io/github/forks/microsoft/edgeai-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/edgeai-for-beginners/fork)
2. <strong>克隆此仓库</strong>:   `git clone https://github.com/microsoft/edgeai-for-beginners.git`
3. [**加入 Azure AI Foundry Discord，与专家和其他开发者交流**](https://discord.com/invite/ByRwuEEgH4)


### 🌐 多语言支持

#### 翻译由以下项目维护 [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[阿拉伯语](../ar/README.md) | [孟加拉语](../bn/README.md) | [保加利亚语](../bg/README.md) | [缅甸语 (缅甸)](../my/README.md) | [中文 (简体)](./README.md) | [中文 (繁体，香港)](../zh-HK/README.md) | [中文 (繁体，澳门)](../zh-MO/README.md) | [中文 (繁体，台湾)](../zh-TW/README.md) | [克罗地亚语](../hr/README.md) | [捷克语](../cs/README.md) | [丹麦语](../da/README.md) | [荷兰语](../nl/README.md) | [爱沙尼亚语](../et/README.md) | [芬兰语](../fi/README.md) | [法语](../fr/README.md) | [德语](../de/README.md) | [希腊语](../el/README.md) | [希伯来语](../he/README.md) | [印地语](../hi/README.md) | [匈牙利语](../hu/README.md) | [印度尼西亚语](../id/README.md) | [意大利语](../it/README.md) | [日语](../ja/README.md) | [卡纳达语](../kn/README.md) | [高棉语](../km/README.md) | [韩语](../ko/README.md) | [立陶宛语](../lt/README.md) | [马来语](../ms/README.md) | [马拉雅拉姆语](../ml/README.md) | [马拉地语](../mr/README.md) | [尼泊尔语](../ne/README.md) | [尼日利亚皮钦语](../pcm/README.md) | [挪威语](../no/README.md) | [波斯语 (法尔西语)](../fa/README.md) | [波兰语](../pl/README.md) | [葡萄牙语 (巴西)](../pt-BR/README.md) | [葡萄牙语 (葡萄牙)](../pt-PT/README.md) | [旁遮普语 (古木基文)](../pa/README.md) | [罗马尼亚语](../ro/README.md) | [俄语](../ru/README.md) | [塞尔维亚语 (西里尔字母)](../sr/README.md) | [斯洛伐克语](../sk/README.md) | [斯洛文尼亚语](../sl/README.md) | [西班牙语](../es/README.md) | [斯瓦希里语](../sw/README.md) | [瑞典语](../sv/README.md) | [他加禄语 (菲律宾语)](../tl/README.md) | [泰米尔语](../ta/README.md) | [泰卢固语](../te/README.md) | [泰语](../th/README.md) | [土耳其语](../tr/README.md) | [乌克兰语](../uk/README.md) | [乌尔都语](../ur/README.md) | [越南语](../vi/README.md)

> **偏好在本地克隆?**
>
> 此仓库包含 50 多种语言的翻译，会显著增加下载量。若要在克隆时排除翻译文件，请使用稀疏检出：
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/edgeai-for-beginners.git
> cd edgeai-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/edgeai-for-beginners.git
> cd edgeai-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> 这样即可获取完成课程所需的全部内容，而且下载速度会快得多。
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

**如需支持其他翻译语言，请参见 [此处](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md)**
## 简介

欢迎来到 **EdgeAI 入门** ——开启全面探索边缘人工智能变革性世界的旅程。本课程将强大的 AI 能力与在边缘设备上的实际部署连接起来，助你直接在数据产生并需要做出决策的地方发挥 AI 的潜力。

### 你将掌握的内容

本课程将带你从基础概念一路学到可用于生产环境的实现，内容包括：
- **小型语言模型 (SLM)** 针对边缘部署进行优化
- <strong>硬件感知优化</strong> 适用于多种平台
- <strong>实时推理</strong> 具备隐私保护能力
- <strong>生产环境部署</strong> 面向企业应用的策略

### 边缘 AI 的重要性

边缘 AI 带来了一种范式转变，可应对当前的重要挑战：
- <strong>隐私与安全</strong>: 在本地处理敏感数据，避免将数据暴露给云端
- <strong>实时性能</strong>: 消除网络延迟，满足时间敏感型应用的需求
- <strong>成本效益</strong>: 降低带宽和云计算开支
- <strong>弹性运行</strong>: 在网络中断期间仍能保持功能正常
- <strong>法规合规</strong>: 满足数据主权要求

### 边缘 AI

边缘 AI 指在靠近数据生成位置的硬件上本地运行 AI 算法和语言模型，而无需依赖云资源进行推理。它能够降低延迟、增强隐私保护，并支持实时决策。

### 核心原则：
- <strong>设备端推理</strong>: AI 模型在边缘设备上运行 (手机、路由器、微控制器、工业 PC)
- <strong>离线能力</strong>: 无需持续连接互联网即可运行
- <strong>低延迟</strong>: 能够快速响应，适用于实时系统
- <strong>数据主权</strong>: 将敏感数据保留在本地，提升安全性并满足合规要求

### 小型语言模型 (SLM)

Phi-4、Mistral-7B 和 Gemma 等 SLM 是经过优化的大型 LLM 版本，经过训练或蒸馏，具备以下特点：
- <strong>更小的内存占用</strong>: 高效利用边缘设备有限的内存
- <strong>更低的计算需求</strong>: 针对 CPU 和边缘 GPU 性能进行优化
- <strong>更快的启动速度</strong>: 快速初始化，支持响应迅速的应用

它们在满足以下设备限制的同时，提供强大的 NLP 能力：
- <strong>嵌入式系统</strong>: 物联网设备和工业控制器
- <strong>移动设备</strong>: 支持离线功能的智能手机和平板电脑
- <strong>物联网设备</strong>: 资源有限的传感器和智能设备
- <strong>边缘服务器</strong>: GPU 资源有限的本地处理单元
- <strong>个人电脑</strong>: 台式机和笔记本电脑部署场景

## 课程模块与导航

| 模块 | 主题 | 重点领域 | 主要内容 | 级别 | 时长 |
|--------|-------|------------|-------------|--------|----------|
| [📖 00 ](./introduction.md) | [EdgeAI 简介](./introduction.md) | 基础与背景 | EdgeAI 概览 • 行业应用 • SLM 简介 • 学习目标 | 初级 | 1-2 小时 |
| [📚 01](../../Module01) | [EdgeAI 基础知识](./Module01/README.md) | 云端 AI 与边缘 AI 对比 | EdgeAI 基础知识 • 真实案例研究 • 实施指南 • 边缘部署 | 初级 | 3-4 小时 |
| [🧠 02](../../Module02) | [SLM 模型基础](./Module02/README.md) | 模型系列与架构 | Phi 系列 • Qwen 系列 • Gemma 系列 • BitNET • μModel • Phi-Silica | 初级 | 4-5 小时 |
| [🚀 03](../../Module03) | [SLM 部署实践](./Module03/README.md) | 本地与云端部署 | 进阶学习 • 本地环境 • 云端部署 | 中级 | 4-5 小时 |
| [⚙️ 04](../../Module04) | [模型优化工具包](./Module04/README.md) | 跨平台优化 | 简介 • Llama.cpp • Microsoft Olive • OpenVINO • Apple MLX • 工作流综合 | 中级 | 5-6 小时 |
| [🔧 05](../../Module05) | [SLMOps 生产实践](./Module05/README.md) | 生产运营 | SLMOps 简介 • 模型蒸馏 • 微调 • 生产环境部署 | 高级 | 5-6 小时 |
| [🤖 06](../../Module06) | [AI 智能体与函数调用](./Module06/README.md) | 智能体框架与 MCP | 智能体简介 • 函数调用 • 模型上下文协议 | 高级 | 4-5 小时 |
| [💻 07](../../Module07) | [平台实施](./Module07/README.md) | 跨平台示例 | AI Toolkit • Foundry Local • Windows 开发 | 高级 | 3-4 小时 |
| [🏭 08](../../Module08) | [Foundry Local 工具包](./Module08/README.md) | 可用于生产环境的示例 | 示例应用 (请参见下文详情) | 专家级 | 时长不定；请参见各部分的估算 |

### 🏭 **模块 08：示例应用**

- [01：REST 聊天快速入门](./Module08/samples/01/README.md)
- [02：OpenAI SDK 集成](./Module08/samples/02/README.md)
- [03：模型发现与基准测试](./Module08/samples/03/README.md)
- [04：Chainlit RAG 应用](./Module08/samples/04/README.md)
- [05：多智能体编排](./Module08/samples/05/README.md)
- [06：模型即工具路由器](./Module08/samples/06/README.md)
- [07：直接 API 客户端](./Module08/samples/07/README.md)
- [08：Windows 11 聊天应用](./Module08/samples/08/README.md)
- [09：高级多智能体系统](./Module08/samples/09/README.md)
- [10：Foundry Tools 框架](./Module08/samples/10/README.md)

### 🎓 **工作坊：动手实践学习路径**

全面的动手实践工作坊材料，包含可用于生产环境的实现：

- **[工作坊指南](./Workshop/Readme.md)** - 完整的学习目标、预期成果和资源导航
- **Python 示例** (6 个课程单元) - 根据最佳实践更新，包含错误处理和全面的文档
- **Jupyter Notebook** (8 个交互式笔记本) - 分步教程，包含基准测试和性能监控
- <strong>课程指南</strong> - 为每个工作坊课程单元提供详细的 Markdown 指南
- <strong>验证工具</strong> - 用于验证代码质量和运行冒烟测试的脚本

**你将构建的内容:**
- 支持流式输出的本地 AI 聊天应用
- 带质量评估的 RAG 流水线 (RAGAS)
- 多模型基准测试与比较工具
- 多智能体编排系统
- 根据任务选择模型的智能路由

### 🎙️ **智能体动手实践工作坊——AI 播客工作室**

从零开始构建 AI 驱动的播客制作流水线! 这个沉浸式工作坊将教你创建完整的多智能体系统，把创意转化为专业的播客节目。

**[🎬 开始 AI 播客工作室工作坊](./WorkshopForAgentic/README.md)**

<strong>你的任务</strong>: 推出“Future Bytes”——一档完全由你亲手构建的 AI 智能体驱动的科技播客。无需依赖云服务，也没有 API 费用——所有内容都在你的计算机本地运行。

**本工作坊的独特之处:**
- **🤖 真正的多智能体编排** - 构建专门的 AI 智能体，用于研究、撰稿和音频制作
- **🎯 完整的制作流水线** - 从主题选择到最终播客音频输出
- **💻 100% 本地部署** - 使用 Ollama 和本地模型 (Qwen-3-8B) 实现全面的隐私保护和自主控制
- **🎤 文本转语音集成** - 将脚本转化为自然流畅的多说话人对话
- **✋ 人在回路工作流** - 通过审批关卡确保质量，同时维持自动化

**三幕式学习之旅:**

| 幕 | 重点 | 关键技能 | 时长 |
|-----|-------|------------|----------|
| **[第一幕：认识你的 AI 助手](./WorkshopForAgentic/md/01.BuildAIAgentWithSLM.md)** | 构建你的第一个 AI 智能体 | 工具集成 • 网页搜索 • 问题解决 • 智能体推理 | 2-3 小时 |
| **[第二幕：组建你的制作团队](./WorkshopForAgentic/md/02.AIAgentOrchestrationAndWorkflows.md)** | 协调多个智能体 | 团队协调 • 审批工作流 • DevUI 界面 • 人工监督 | 3-4 小时 |
| **[第三幕：让你的播客焕发生机](./WorkshopForAgentic/md/03.Multi-SpeakerPodcastGenerationWithVibeVoice.md)** | 生成播客音频 | 文本转语音 • 多说话人合成 • 长篇音频 • 全自动化 | 2-3 小时 |

**使用的技术:**
- **Microsoft Agent Framework** - 多智能体编排与协调
- **Ollama** - 本地 AI 模型运行时 (无需云端)
- **Qwen-3-8B** - 针对智能体任务优化的开源语言模型
- **文本转语音 API** - 用于生成播客的自然语音合成

**硬件支持:**
- ✅ **CPU 模式** - 可在任何现代计算机上运行 (建议配备 8GB 以上内存)
- 🚀 **GPU 加速** - 使用 NVIDIA/AMD GPU 可显著加快推理速度
- ⚡ **NPU 支持** - 新一代神经处理单元加速

**适合人群:**
- 正在学习多智能体 AI 系统的开发者
- 对 AI 自动化和工作流感兴趣的任何人
- 探索 AI 辅助制作的内容创作者
- 学习实用 AI 编排模式的学生

<strong>开始构建</strong>: [🎙️ AI 播客工作室研习坊 →](./WorkshopForAgentic/README.md)

### 📊 <strong>学习路径概要</strong>
- <strong>初学者路径</strong>: 模块 01-02，涵盖 Edge AI 基础知识和 SLM 模型系列
- <strong>中级路径</strong>: 模块 03-04，涵盖本地与云端部署以及模型优化
- <strong>高级路径</strong>: 模块 05-07，涵盖 SLMOps、AI 智能体和平台实现
- <strong>专家路径</strong>: 模块 08，包含十个 Foundry Local 示例

## 你将构建的内容

### 🎯 核心能力
- **Edge AI 架构**: 设计本地优先并集成云端的 AI 系统
- <strong>模型优化</strong>: 量化并压缩模型以便在边缘设备上部署，然后在目标设备上测量质量和性能
- <strong>多平台部署</strong>: Windows、移动设备、嵌入式设备以及云边混合系统
- <strong>生产运维</strong>: 在生产环境中监控、扩展和维护边缘 AI

### 🏗️ 实践项目
- **Foundry Local 聊天应用**: 支持模型切换的 Windows 11 原生应用
- <strong>多智能体系统</strong>: 由协调器和专业智能体组成，可处理复杂工作流  
- **RAG 应用**: 结合向量搜索的本地文档处理
- <strong>模型路由器</strong>: 根据任务分析在模型之间进行智能选择
- **API 框架**: 具备流式处理和运行状况监控功能、可用于生产环境的客户端
- <strong>跨平台工具</strong>: LangChain/Semantic Kernel 集成模式

### 🏢 行业应用
<strong>制造业</strong> • <strong>医疗保健</strong> • <strong>自动驾驶汽车</strong> • <strong>智慧城市</strong> • <strong>移动应用</strong>

## 快速入门

<strong>推荐学习路径</strong> (所需时间取决于你选择的模块、示例和练习):

0. **📖 简介** ([Introduction.md](./introduction.md))：EdgeAI 基础知识 + 行业背景 + 学习框架
1. **📚 基础** (模块 01-02)：EdgeAI 概念 + SLM 模型系列
2. **⚙️ 优化** (模块 03-04)：部署 + 量化框架  
3. **🚀 生产** (模块 05-06)：SLMOps + AI 智能体 + 函数调用
4. **💻 实现** (模块 07-08)：平台示例 + Foundry Local 工具包

每个模块都包含理论、实践练习和可用于生产环境的代码示例。

## 职业发展影响

<strong>技术岗位</strong>: EdgeAI 解决方案架构师 • 机器学习工程师 (边缘) • IoT AI 开发者 • 移动 AI 开发者

<strong>行业领域</strong>: 工业 4.0 • 医疗科技 • 自动驾驶系统 • 金融科技 • 消费电子

<strong>作品集项目</strong>: 多智能体系统 • 生产级 RAG 应用 • 跨平台部署 • 性能优化

## 代码库结构

```
edgeai-for-beginners/
├── 📖 introduction.md  # Foundation: EdgeAI Overview & Learning Framework
├── 📚 Module01-04/     # Fundamentals → SLMs → Deployment → Optimization  
├── 🔧 Module05-06/     # SLMOps → AI Agents → Function Calling
├── 💻 Module07/        # Platform Samples (VS Code, Windows, Jetson, Mobile)
├── 🏭 Module08/        # Foundry Local Toolkit + 10 Comprehensive Samples
│   ├── samples/01-06/  # Foundation: REST, SDK, RAG, Agents, Routing
│   └── samples/07-10/  # Advanced: API Client, Windows App, Enterprise Agents, Tools
├── 🌐 translations/    # Multi-language support (50+ languages)
└── 📋 STUDY_GUIDE.md   # Structured learning paths & time allocation
```

## 课程亮点

✅ <strong>循序渐进的学习</strong>: 理论 → 实践 → 生产部署  
✅ <strong>真实案例研究</strong>: Microsoft、日本航空以及企业级实现  
✅ <strong>实践示例</strong>: 10 个 Foundry Local 示例、6 个 Workshop Python 课程和 8 个笔记本
✅ <strong>注重性能</strong>: 在目标设备上测量模型质量、延迟和资源使用情况
✅ <strong>多平台</strong>: Windows、移动设备、嵌入式设备、云边混合环境  
✅ <strong>可用于生产环境</strong>: 监控、扩展、安全性和合规性框架

📖 **[提供学习指南](STUDY_GUIDE.md)**: 结构化学习路径和自我评估工具；可根据可用时间选择活动。

---

**EdgeAI 代表着 AI 部署的未来**: 本地优先、保护隐私且高效。掌握这些技能，构建新一代智能应用。

## 其他课程

我们的团队还制作了其他课程! 欢迎查看：

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j 初学者课程](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js 初学者课程](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain 初学者课程](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / 边缘 / MCP / 智能体
[![AZD 初学者课程](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI 初学者课程](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP 初学者课程](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![AI 智能体初学者课程](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### 生成式 AI 系列
[![生成式 AI 初学者课程](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![生成式 AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![生成式 AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![生成式 AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### 核心学习
[![机器学习初学者课程](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![数据科学初学者课程](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![AI 初学者课程](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![网络安全初学者课程](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Web 开发初学者课程](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![物联网初学者课程](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![XR 开发初学者课程](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot 系列
[![Copilot AI 结对编程](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![C# Copilot#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot 探索之旅](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

## 获取帮助

如果遇到困难，或对构建 AI 应用有任何疑问，请加入：

[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

如果在构建过程中有产品反馈或发现错误，请访问：

[![Microsoft Foundry 开发者论坛](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->