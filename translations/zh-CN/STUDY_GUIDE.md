# EdgeAI 入门：学习路径与学习计划

本课程包含一段导言和模块 01–08。请使用以下路径
选择符合你目标的学习顺序，然后选择相关练习和
示例。

本仓库未提供经过验证的总时长。Module08 列出了各
部分的预估时间，但有些部分会重复使用相同的示例。请将这些
预估时间视为各部分的参考，而非完成整个端到端课程
所需的时间。

## 导言

欢迎阅读《EdgeAI 入门》学习指南! 本文档旨在帮助你有效浏览课程材料，最大限度地提升学习体验。文档提供了结构化学习路径、建议的学习计划、关键概念摘要以及补充资源，助你深入理解边缘 AI 技术。

请将本指南用于规划学习，而不要将其视为固定时长的课程。所需
时间取决于你完成的模块、可选示例和练习
数量。

## 课程概览

课程包含一段导言，随后是八个模块：

0. **EdgeAI 导论** - 奠定基础并建立背景，介绍行业应用和学习目标
1. **EdgeAI 基础与变革** - 理解核心概念和技术转型
2. <strong>小型语言模型基础</strong> - 探索不同的 SLM 系列及其架构
3. <strong>小型语言模型部署</strong> - 实施实用的部署策略
4. <strong>模型格式转换与量化</strong> - 使用包括 OpenVINO 在内的 6 个框架进行高级优化
5. **SLMOps - 小型语言模型运维** - 生产生命周期管理与部署
6. **SLM 智能体系统** - AI 智能体、函数调用和模型上下文协议
7. **EdgeAI 实施示例** - AI Toolkit、Windows 开发和平台专属实现
8. **Microsoft Foundry Local – 完整开发者工具包** - 以本地优先方式开发，并与 Azure 混合集成 (模块 08)

## 如何使用本学习指南

- <strong>循序渐进地学习</strong>: 按顺序学习各模块，获得最连贯的学习体验
- <strong>知识检查点</strong>: 每个部分结束后使用自我评估问题
- <strong>动手实践</strong>: 完成建议的练习，以巩固理论概念
- <strong>补充资源</strong>: 探索你最感兴趣主题的其他材料

## 学习计划建议

### 集中学习路径

依次学习导言和模块 01–08。重点关注每个
模块的学习目标，然后选择符合你的
经验和可用环境的练习。

### 兼职学习路径

| 学习时段 | 重点内容 |
|-------------|-------|
| 1 | 模块 01–02：边缘 AI 基础知识和 SLM 模型系列 |
| 2 | 模块 03–04：本地与云端部署及模型优化 |
| 3 | 模块 05–07：SLMOps、AI 智能体和平台实现 |
| 4 | 模块 08：Foundry Local 示例和可选高级主题 |

## 模块 0：EdgeAI 导论

### 关键学习目标

- 了解什么是边缘 AI，以及它为何在当今技术领域至关重要
- 识别受边缘 AI 改变的主要行业及其具体用例
- 了解小型语言模型的优势 (SLM) 在边缘部署方面的优势
- 明确整个课程的学习预期和成果
- 了解边缘 AI 领域的职业机会和技能要求

### 学习重点

#### 第 1 部分：边缘 AI 范式与定义
- <strong>重点概念</strong>: 
  - 边缘 AI 与传统云端 AI 处理的区别
  - 硬件、模型优化和业务需求的融合
  - 实时、保护隐私且经济高效的 AI 部署

#### 第 2 部分：行业应用
- <strong>重点概念</strong>: 
  - 制造业与工业 4.0：预测性维护和质量控制
  - 医疗保健：诊断成像和患者监护
  - 自主系统：自动驾驶汽车和交通运输
  - 智慧城市：交通管理和公共安全
  - 消费技术：智能手机、可穿戴设备和智能家居

#### 第 3 部分：小型语言模型基础
- <strong>重点概念</strong>: 
  - SLM 特征和性能比较
  - 参数效率与能力之间的权衡
  - 边缘部署限制和优化策略

#### 第 4 部分：学习框架与职业发展路径
- <strong>重点概念</strong>: 
  - 课程架构和循序渐进的精通方法
  - 技术技能和实践实施目标
  - 职业发展机会和行业应用

### 自我评估问题

1. 促成边缘 AI 发展的三大技术趋势是什么？
2. 比较边缘 AI 与云端 AI 的优势和挑战。
3. 列举三个边缘 AI 能带来关键业务价值的行业，并说明原因。
4. 小型语言模型如何让边缘 AI 能够在现实环境中实际部署？
5. 在本课程中你将培养哪些关键技术技能？
6. 描述本课程采用的四阶段学习方法。

### 动手练习

1. <strong>行业研究</strong>: 选择一个行业应用，研究一个真实的边缘 AI 实施案例 (30 分钟)
2. <strong>模型探索</strong>: 浏览 Hugging Face 上可用的小型语言模型，并比较其参数量和能力 (30 分钟)
3. <strong>学习规划</strong>: 查看完整课程结构，并制定个人学习计划 (15 分钟)

### 补充材料

- [边缘 AI 市场概览 - McKinsey](https://www.mckinsey.com/capabilities/mckinsey-digital/our-insights/the-age-of-ai)
- [小型语言模型概览 - Hugging Face](https://huggingface.co/blog/small-language-models)
- [边缘计算基金会](https://www.edgecomputing.org/)

## 模块 1：EdgeAI 基础与变革

### 关键学习目标

- 了解基于云和基于边缘的 AI 之间的区别
- 掌握适用于资源受限环境的核心优化技术
- 分析 EdgeAI 技术的实际应用
- 为 EdgeAI 项目搭建开发环境

### 学习重点

#### 第 1 部分：EdgeAI 基础知识
- <strong>重点概念</strong>: 
  - 边缘计算与云计算范式
  - 模型量化技术
  - 硬件加速选项 (NPU、GPU、CPU)
  - 隐私和安全优势

- <strong>补充材料</strong>:
  - [TensorFlow Lite 文档](https://www.tensorflow.org/lite)
  - [ONNX Runtime GitHub](https://github.com/microsoft/onnxruntime)
  - [Edge Impulse 文档](https://docs.edgeimpulse.com)

#### 第 2 部分：真实案例研究
- <strong>重点概念</strong>: 
  - Microsoft Phi 和 Mu 模型生态系统
  - 跨行业的实际实现
  - 部署注意事项

#### 第 3 部分：实践实施指南
- <strong>重点概念</strong>: 
  - 开发环境设置
  - 量化和优化工具
  - EdgeAI 实施的评估方法

#### 第 4 部分：边缘部署硬件
- <strong>重点概念</strong>: 
  - 硬件平台比较
  - 针对特定硬件的优化策略
  - 部署注意事项

### 自我评估问题

1. 比较并对照基于云和基于边缘的 AI 实现。
2. 说明三种用于优化边缘部署模型的关键技术。
3. 在边缘运行 AI 模型的主要优势是什么？
4. 描述模型量化的过程及其对性能的影响。
5. 说明不同的硬件加速器 (NPU、GPU、CPU) 如何影响 EdgeAI 部署。

### 动手练习

1. <strong>快速设置环境</strong>: 使用必要的软件包配置最精简的开发环境 (30 分钟)
2. <strong>模型探索</strong>: 下载并检查一个预训练的小型语言模型 (1 小时)
3. <strong>基础量化</strong>: 尝试对一个小型模型进行简单量化 (1 小时)

## 模块 2：小型语言模型基础

### 关键学习目标

- 了解不同 SLM 系列的架构原理
- 比较不同参数规模模型的能力
- 根据效率、能力和部署要求评估模型
- 识别不同模型系列的适用场景

### 学习重点

#### 第 1 部分：Microsoft Phi 模型系列
- <strong>重点概念</strong>: 
  - 设计理念的演进
  - 效率优先的架构
  - 专用能力

#### 第 2 部分：Qwen 系列
- <strong>重点概念</strong>: 
  - 开源贡献
  - 可扩展的部署选项
  - 高级推理架构

#### 第 3 部分：Gemma 系列
- <strong>重点概念</strong>: 
  - 以研究为导向的创新
  - 多模态能力
  - 移动设备优化

#### 第 4 部分：BitNET 系列
- <strong>重点概念</strong>: 
  - 1 位量化技术
  - 推理优化框架
  - 可持续性考量

#### 第 5 部分：Microsoft Mu 模型
- <strong>重点概念</strong>: 
  - 设备优先架构
  - 与 Windows 的系统集成
  - 保护隐私的运行方式

#### 第 6 部分：Phi-Silica
- <strong>重点概念</strong>: 
  - 针对 NPU 优化的架构
  - 性能指标
  - 开发者集成

### 自我评估问题

1. 比较 Phi 和 Qwen 模型系列的架构方法。
2. 说明 BitNET 的量化技术与传统量化技术有何不同。
3. Mu 模型在 Windows 集成方面有哪些独特优势？
4. 描述 Phi-Silica 如何利用 NPU 硬件优化性能。
5. 对于网络连接有限的移动应用，哪种模型系列最合适？为什么？

### 动手练习

1. <strong>模型比较</strong>: 快速对两个不同的 SLM 模型进行基准测试 (1 小时)
2. <strong>简单文本生成</strong>: 使用小型模型实现基础文本生成 (1 小时)
3. <strong>快速优化</strong>: 应用一种优化技术以提升推理速度 (1 小时)

## 模块 3：小型语言模型部署

### 关键学习目标

- 根据部署限制选择合适的模型
- 掌握适用于各种部署场景的优化技术
- 在本地和云环境中实现 SLM
- 为 EdgeAI 应用设计可用于生产环境的配置

### 学习重点

#### 第 1 部分：SLM 深入学习
- <strong>重点概念</strong>: 
  - 参数分类框架
  - 高级优化技术
  - 模型获取策略

#### 第 2 部分：本地环境部署
- <strong>重点概念</strong>: 
  - 通过 Ollama 平台部署
  - Microsoft Foundry 本地解决方案
  - 框架对比分析

#### 第 3 部分：容器化云部署
- <strong>重点概念</strong>: 
  - vLLM 高性能推理
  - 容器编排
  - ONNX Runtime 实现

### 自我评估问题

1. 在选择本地部署还是云端部署时，应考虑哪些因素？
2. 比较 Ollama 和 Microsoft Foundry Local 作为部署选项的异同。
3. 说明容器化对 SLM 部署的好处。
4. 边缘部署的 SLM 需要监控哪些关键性能指标？
5. 描述从模型选择到投入生产的完整部署工作流程。

### 动手练习

1. <strong>基础本地部署</strong>: 使用 Ollama 部署一个简单的 SLM (1 小时)
2. <strong>性能检查</strong>: 对已部署的模型进行快速基准测试 (30 分钟)
3. <strong>简单集成</strong>: 创建一个使用已部署模型的最简应用 (1 小时)

## 模块 4：模型格式转换与量化

### 关键学习目标

- 掌握从 1 位到 8 位精度的高级量化技术
- 了解格式转换策略 (GGUF、ONNX)
- 在六个框架中实施优化 (Llama.cpp、Olive、OpenVINO、MLX、工作流综合)
- 针对 Intel、Apple 和跨平台硬件，在生产级边缘环境中部署优化后的模型

### 学习重点

#### 第 1 部分：量化基础
- <strong>重点概念</strong>: 
  - 精度分类框架
  - 性能与准确率之间的权衡
  - 内存占用优化

#### 第 2 部分：Llama.cpp 实现
- <strong>重点概念</strong>: 
  - 跨平台部署
  - GGUF 格式优化
  - 硬件加速技术

#### 第 3 部分：Microsoft Olive 套件
- <strong>重点概念</strong>: 
  - 硬件感知优化
  - 企业级部署
  - 自动化优化工作流

#### 第 4 部分：OpenVINO 工具套件
- <strong>重点概念</strong>: 
  - Intel 硬件优化
  - 神经网络压缩框架 (NNCF)
  - 跨平台推理部署
  - 用于 LLM 部署的 OpenVINO GenAI

#### 第 5 部分：Apple MLX 框架
- <strong>重点概念</strong>: 
  - Apple Silicon 优化
  - 统一内存架构
  - LoRA 微调能力

#### 第 6 部分：边缘 AI 开发工作流综合
- <strong>重点概念</strong>: 
  - 统一工作流架构
  - 框架选择决策树
  - 生产就绪验证
  - 面向未来的策略

### 自我评估问题

1. 比较不同精度级别的量化策略 (1 位到 8 位).
2. 说明 GGUF 格式对边缘部署的优势。
3. Microsoft Olive 的硬件感知优化如何提高部署效率？
4. OpenVINO 的 NNCF 在模型压缩方面有哪些主要优势？
5. 描述 Apple MLX 如何利用统一内存架构进行优化。
6. 工作流综合如何帮助选择最佳优化框架？

### 动手练习

1. <strong>模型量化</strong>: 对模型应用不同的量化级别并比较结果 (1 小时)
2. **OpenVINO 优化**: 使用 NNCF 压缩模型，使其适用于 Intel 硬件 (1 小时)
3. <strong>框架比较</strong>: 在三个不同的优化框架中测试同一模型 (1 小时)
4. <strong>性能基准测试</strong>: 衡量优化对推理速度和内存使用的影响 (1 小时)

## 模块 5：SLMOps - 小型语言模型运维

### 关键学习目标

- 了解 SLMOps 生命周期管理原则
- 掌握用于边缘部署的蒸馏和微调技术
- 实施包含监控的生产部署策略
- 构建企业级 SLM 运维工作流

### 学习重点

#### 第 1 节：SLMOps 简介
- <strong>重点概念</strong>: 
  - AI 运维中的 SLMOps 范式转变
  - 成本效益和隐私优先架构
  - 战略业务影响和竞争优势

#### 第 2 节：模型蒸馏
- <strong>重点概念</strong>: 
  - 知识迁移技术
  - 两阶段蒸馏流程实施
  - Azure ML 蒸馏工作流

#### 第 3 节：微调策略
- <strong>重点概念</strong>: 
  - 参数高效微调 (PEFT)
  - LoRA 和 QLoRA 高级方法
  - 多适配器训练和超参数优化

#### 第 4 节：生产部署
- <strong>重点概念</strong>: 
  - 面向生产的模型转换和量化
  - Foundry Local 部署配置
  - 性能基准测试和质量验证

### 自我评估问题

1. SLMOps 与传统 MLOps 有何不同？
2. 说明模型蒸馏对边缘部署的优势。
3. 在资源受限的环境中微调 SLM 时，需要考虑哪些关键因素？
4. 描述边缘 AI 应用的完整生产部署管道。

### 实践练习

1. <strong>基础蒸馏</strong>: 从较大的教师模型创建较小的模型 (1 小时)
2. <strong>微调实验</strong>: 针对特定领域微调模型 (1 小时)
3. <strong>部署管道</strong>: 搭建基本的 CI/用于模型部署的 CD 管道 (1 小时)

## 模块 6：SLM 智能体系统 - AI 智能体和函数调用

### 关键学习目标

- 使用小型语言模型为边缘环境构建智能 AI 智能体
- 通过系统化工作流实现函数调用能力
- 掌握模型上下文协议 (MCP) 集成，实现标准化工具交互
- 以最少的人工干预创建复杂的智能体系统

### 学习重点

#### 第 1 节：AI 智能体和 SLM 基础
- <strong>重点概念</strong>: 
  - 智能体分类框架 (反射型、基于模型、基于目标、学习型智能体)
  - SLM 与 LLM 的权衡分析
  - 边缘专用智能体设计模式
  - 智能体资源优化

#### 第 2 节：小型语言模型中的函数调用
- <strong>重点概念</strong>: 
  - 系统化工作流实施 (意图检测、JSON 输出、外部执行)
  - 特定平台的实现 (Phi-4-mini、部分 Qwen 模型、Microsoft Foundry Local)
  - 高级示例 (多智能体协作、动态工具选择)
  - 生产环境注意事项 (速率限制、审计日志、安全措施)

#### 第 3 节：模型上下文协议 (MCP) 集成
- <strong>重点概念</strong>: 
  - 协议架构和分层系统设计
  - 多后端支持 (用于开发的 Ollama、用于生产环境的 vLLM)
  - 连接协议 (STDIO 和 SSE 模式)
  - 实际应用 (Web 自动化、数据处理、API 集成)

### 自我评估问题

1. 边缘 AI 智能体有哪些关键架构考量？
2. 函数调用如何增强智能体的能力？
3. 说明模型上下文协议在智能体通信中的作用。

### 实践练习

1. <strong>简单智能体</strong>: 构建具备函数调用能力的基础 AI 智能体 (1 小时)
2. **MCP 集成**: 在智能体应用中实现 MCP (30 分钟)

## 工作坊：动手学习路径

### 关键学习目标

- 使用 Foundry Local SDK 和最佳实践构建可用于生产环境的 AI 应用
- 实施全面的错误处理和用户反馈模式
- 创建包含质量评估和性能监控的 RAG 管道
- 使用协调器模式开发多智能体系统
- 掌握用于基于任务选择模型的智能模型路由
- 部署采用保护隐私架构的本地优先 AI 解决方案

### 学习重点

#### 课程 01：开始使用 Foundry Local
- <strong>重点概念</strong>:
  - FoundryLocalManager SDK 集成和自动服务发现
  - 基础聊天和流式聊天实现
  - 错误处理模式和用户反馈
  - 基于环境的配置

#### 课程 02：使用 RAG 构建 AI 解决方案
- <strong>重点概念</strong>:
  - 使用 sentence-transformers 在内存中生成向量嵌入
  - RAG 管道实现 (检索 → 生成)
  - 使用 RAGAS 指标进行质量评估
  - 可选依赖项的导入安全性

#### 课程 03：开源模型
- <strong>重点概念</strong>:
  - 多模型基准测试策略
  - 延迟和吞吐量测量
  - 优雅降级和错误恢复
  - 跨模型系列的性能比较

#### 课程 04：前沿模型
- <strong>重点概念</strong>:
  - SLM 与 LLM 的比较方法
  - 类型提示和全面的输出格式化
  - 针对每个模型的错误处理
  - 用于分析的结构化结果

#### 课程 05：AI 驱动的智能体
- <strong>重点概念</strong>:
  - 使用协调器模式进行多智能体编排
  - 智能体记忆管理和状态跟踪
  - 管道错误处理和阶段日志记录
  - 性能监控和统计信息

#### 课程 06：作为工具的模型
- <strong>重点概念</strong>:
  - 意图检测和模式匹配
  - 基于关键词的模型路由算法
  - 多步骤管道 (规划 → 执行 → 优化)
  - 全面的函数文档

### 自我评估问题

1. 与手动 REST 调用相比，FoundryLocalManager 如何简化服务管理？
2. 说明为何需要为 sentence-transformers 等可选依赖项设置导入保护。
3. 哪些策略可确保多模型基准测试能够优雅降级？
4. 协调器模式如何编排多个专业智能体？
5. 智能模型路由器由哪些组件构成？
6. 生产级错误处理有哪些关键要素？

### 实践练习

1. <strong>聊天应用</strong>: 实现带错误处理的流式聊天 (45 分钟)
2. **RAG 管道**: 构建包含质量评估的最小化 RAG (1 小时)
3. <strong>模型基准测试</strong>: 比较 3 个或更多模型的性能 (1 小时)
4. <strong>多智能体系统</strong>: 创建包含 2 个专业智能体的协调器 (1.5 小时)
5. <strong>智能路由器</strong>: 构建基于任务的模型选择 (1 小时)
6. <strong>生产部署</strong>: 添加监控和全面的错误处理 (45 分钟)

### 时间安排

**集中学习 (1 周)**:
- 第 1 天：课程 01–02 (聊天 + RAG) - 3 小时
- 第 2 天：课程 03–04 (基准测试 + 比较) - 3 小时
- 第 3 天：课程 05–06 (智能体 + 路由) - 3 小时
- 第 4 天：动手练习和验证 - 2 小时

**业余时间学习 (2 周)**:
- 第 1 周：课程 01–03
- 第 2 周：课程 04–06 和选定的练习

## 模块 7：EdgeAI 实施示例

### 关键学习目标

- 掌握 Visual Studio Code 的 AI Toolkit，以全面开展 EdgeAI 开发工作流
- 深入了解 Windows AI Foundry 平台和 NPU 优化策略
- 在多个硬件平台和部署场景中实施 EdgeAI
- 构建具有平台专属优化的生产级 EdgeAI 应用

### 学习重点

#### 第 1 节：Visual Studio Code 的 AI Toolkit
- <strong>重点概念</strong>: 
  - VS Code 中全面的边缘 AI 开发环境
  - 用于边缘部署的模型目录和发现功能
  - 本地测试、优化和智能体开发工作流
  - 针对边缘场景的性能监控和评估

#### 第 2 节：Windows EdgeAI 开发指南
- <strong>重点概念</strong>: 
  - Windows AI Foundry 平台全面概述
  - 用于高效 NPU 推理的 Phi Silica API
  - 用于图像处理和 OCR 的计算机视觉 API
  - 用于本地开发和测试的 Foundry Local CLI

#### 第 3 节：特定平台的实现
- <strong>重点概念</strong>: 
  - 部署到 NVIDIA Jetson Orin Nano (67 TOPS AI 性能)
  - 使用 .NET MAUI 和 ONNX Runtime GenAI 构建移动应用
  - 采用云边混合架构的 Azure EdgeAI 解决方案
  - 支持通用硬件的 Windows ML 优化
  - 采用注重隐私的 RAG 实现的 Foundry Local 应用

### 自我评估问题

1. AI Toolkit 如何简化 EdgeAI 开发工作流？
2. 比较不同硬件平台的部署策略。
3. Windows AI Foundry 对边缘开发有哪些优势？
4. 说明 NPU 优化在现代边缘 AI 应用中的作用。
5. Phi Silica API 如何利用 NPU 硬件优化性能？
6. 比较本地部署和云端部署对隐私敏感型应用的优势。

### 实践练习

1. **AI Toolkit 设置**: 配置 AI Toolkit 并优化模型 (1 小时)
2. **Windows AI Foundry**: 使用 Phi Silica API 构建简单的 Windows AI 应用 (1 小时)
3. <strong>跨平台部署</strong>: 在两个不同平台上部署同一模型 (1 小时)
4. **NPU 优化**: 使用 Windows AI Foundry 工具测试 NPU 性能 (30 分钟)

## 模块 8：Microsoft Foundry Local – 完整开发者工具包 (现代化)

### 关键学习目标

- 安装和配置 Foundry Local，并集成现代 SDK
- 使用协调器模式实施高级多智能体系统
- 构建可根据任务自动选择模型的智能模型路由器
- 部署具有全面监控的生产级 AI 解决方案
- 与 Azure AI Foundry 集成，以支持混合部署场景
- 掌握使用 FoundryLocalManager 和 OpenAI 客户端的现代 SDK 模式

### 学习重点

#### 第 1 节：现代化安装和配置
- <strong>重点概念</strong>: 
  - FoundryLocalManager SDK 集成
  - 自动服务发现和运行状况监控
  - 基于环境的配置模式
  - 生产部署注意事项

#### 第 2 节：高级多智能体系统
- <strong>重点概念</strong>: 
  - 采用专业智能体的协调器模式
  - 检索、推理和执行智能体的专业分工
  - 用于优化的反馈循环机制
  - 性能监控和统计跟踪

#### 第 3 节：智能模型路由
- <strong>重点概念</strong>: 
  - 基于关键词的模型选择算法
  - 支持多个模型 (通用、推理、代码、创意)
  - 通过环境变量配置实现灵活性
  - 服务运行状况检查和错误处理

#### 第 4 节：生产级实现
- <strong>重点概念</strong>: 
  - 全面的错误处理和回退机制
  - 请求监控和性能跟踪
  - 包含基准测试的交互式 Jupyter 笔记本示例
  - 与现有应用的集成模式

### 自我评估问题

1. 现代 FoundryLocalManager 方法与手动 REST 调用有何不同？
2. 说明协调器模式以及它如何编排专业智能体。
3. 智能路由器如何根据查询内容选择合适的模型？
4. 生产级 AI 智能体系统有哪些关键组件？
5. 如何为 Foundry Local 服务实施全面的运行状况监控？
6. 比较现代化方法与传统实现模式的优势。

### 实践练习

1. **现代 SDK 设置**: 配置 FoundryLocalManager 并启用自动服务发现 (30 分钟)
2. <strong>多智能体系统</strong>: 运行由专业智能体组成的高级协调器 (30 分钟)
3. <strong>智能路由</strong>: 使用不同类型的查询测试模型路由器 (30 分钟)
4. <strong>交互式探索</strong>: 使用 Jupyter 笔记本探索高级功能 (45 分钟)
5. <strong>生产部署</strong>: 实现监控和错误处理模式 (30 分钟)
6. <strong>混合集成</strong>: 配置 Azure AI Foundry 回退场景 (30 分钟)


## 时间安排指南

请根据所选主题和动手实践安排时间。本仓库并未提供
课程与工作坊合计时长的经过验证的总数。

| 活动 | 建议重点 |
|----------|-----------------|
| 核心材料 | 阅读符合你学习目标的模块。 |
| 动手练习 | 根据你可用的运行时和硬件选择练习。 |
| 自我评估 | 使用每个部分之后的问题检查你的理解程度。 |
| 小型项目 | 将一个或多个课程概念应用于小型实践项目。 |

### 选择学习范围

**简短入门:**
- 阅读简介，并从模块 01–03 中选择核心概念。
- 完成一个能在你现有环境中运行的练习。

**课程概览:**
- 学习模块 01–08 中的学习目标。
- 根据自己的兴趣选择动手练习和小型项目。

**深入实践:**
- 除学习模块课程外，还要完成可选示例和笔记本。
- 在适用时，加入 Workshop 或 WorkshopForAgentic 材料。

## 核心资源

以下精心挑选的资源能在有限的学习时间内带来最大价值：

### 必读文档
- [ONNX Runtime 入门](https://onnxruntime.ai/docs/get-started/with-python.html) - 最有效的模型优化工具
- [Ollama 快速入门](https://github.com/ollama/ollama#get-started) - 在本地部署 SLM 的最快方式
- [Microsoft Phi 模型](https://ai.azure.com/explore/models?q=phi) - 浏览当前的 Phi 模型目录
- [OpenVINO 文档](https://docs.openvino.ai/2025/index.html) - Intel 全面的优化工具包
- [适用于 VS Code 的 AI Toolkit](https://code.visualstudio.com/docs/intelligentapps/overview) - 集成式 EdgeAI 开发环境
- [Windows AI Foundry](https://docs.microsoft.com/en-us/windows/ai/) - 面向 Windows 的 EdgeAI 开发平台

### 节省时间的工具
- [Hugging Face Transformers](https://huggingface.co/docs/transformers/index) - 快速访问和部署模型
- [Gradio](https://www.gradio.app/docs/interface) - 快速开发 AI 演示界面
- [Microsoft Olive](https://github.com/microsoft/Olive) - 简化模型优化
- [Llama.cpp](https://github.com/ggml-ai/llama.cpp) - 高效的 CPU 推理
- [OpenVINO NNCF](https://github.com/openvinotoolkit/nncf) - 神经网络压缩框架
- [OpenVINO GenAI](https://github.com/openvinotoolkit/openvino.genai) - 大语言模型部署工具包

## 进度跟踪模板

使用此模板跟踪你的学习进度：

| 模块 | 完成日期 | 花费小时数 | 主要收获 |
|--------|----------------|-------------|---------------|
| 模块 0：EdgeAI 简介 | | | |
| 模块 1：EdgeAI 基础知识 | | | |
| 模块 2：SLM 基础 | | | |
| 模块 3：SLM 部署 | | | |
| 模块 4：模型优化 | | | |
| 模块 5：SLMOps | | | |
| 模块 6：AI 智能体 | | | |
| 模块 7：开发工具 | | | |
| 研讨会：实践学习 | | | |
| 模块 8：Foundry Local 工具包 | | | |
| 实践练习 | | | |
| 迷你项目 | | | |

## 迷你项目创意

不妨完成以下项目之一，练习 EdgeAI 概念 (每个项目预计用时 2–4 小时):

### 初级项目 (每个项目 2–3 小时)
1. **Edge 文本助手**: 使用小型语言模型创建简单的离线文本补全工具
2. <strong>模型对比仪表板</strong>: 构建一个基本可视化界面，展示不同 SLM 的性能指标
3. <strong>优化实验</strong>: 衡量不同量化级别对同一基础模型的影响

### 中级项目 (每个项目 3–4 小时)
4. **AI Toolkit 工作流**: 使用 VS Code AI Toolkit 从头到尾优化并部署模型
5. **Windows AI Foundry 应用**: 使用 Phi Silica API 和 NPU 优化创建 Windows 应用
6. <strong>跨平台部署</strong>: 在 Windows 上部署同一个优化后的模型 (OpenVINO) 和移动端 (.NET MAUI)
7. <strong>函数调用智能体</strong>: 构建一个具备函数调用能力、适用于边缘场景的 AI 智能体

### 高级集成项目 (每个项目 4–5 小时)
8. **OpenVINO 优化管道**: 使用 NNCF 和 GenAI 工具包实现完整的模型优化
9. **SLMOps 管道**: 实现从训练到边缘部署的完整模型生命周期
10. <strong>多模型边缘系统</strong>: 在边缘硬件上部署多个协同工作的专用模型
11. **MCP 集成系统**: 使用 Model Context Protocol 构建可与工具交互的智能体系统

## 参考资料

- Microsoft Learn (Foundry Local)
  - 概述： https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/
  - 入门： https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/get-started
  - CLI 参考： https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/reference/reference-cli
  - 与推理 SDK 集成： https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
  - Open WebUI 使用指南： https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/how-to/how-to-chat-application-with-open-web-ui
  - 编译 Hugging Face 模型： https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models
- Azure AI Foundry
  - 概述： https://learn.microsoft.com/en-us/azure/ai-foundry/
  - 智能体 (概述): https://learn.microsoft.com/en-us/azure/ai-services/agents/overview
- 优化和推理工具
  - Microsoft Olive (文档): https://microsoft.github.io/Olive/
  - Microsoft Olive (GitHub): https://github.com/microsoft/Olive
  - ONNX Runtime (入门): https://onnxruntime.ai/docs/get-started/with-python.html
  - ONNX Runtime Olive 集成： https://onnxruntime.ai/docs/performance/olive.html
  - OpenVINO (文档): https://docs.openvino.ai/2025/index.html
  - Apple MLX (文档): https://ml-explore.github.io/mlx/build/html/index.html
- 部署框架和模型
  - Llama.cpp： https://github.com/ggml-ai/llama.cpp
  - Hugging Face Transformers： https://huggingface.co/docs/transformers/index
  - vLLM (文档): https://docs.vllm.ai/
  - Ollama (快速入门): https://github.com/ollama/ollama#get-started
- 开发者工具 (Windows 和 VS Code)
  - 适用于 VS Code 的 AI Toolkit： https://learn.microsoft.com/en-us/azure/ai-toolkit/overview
  - Windows ML (概述): https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/overview

## 学习社区

加入讨论，与其他学习者交流：
- 关于以下项目的 GitHub 讨论区： [EdgeAI for Beginners 存储库](https://github.com/microsoft/edgeai-for-beginners/discussions)
- [Microsoft Tech Community](https://techcommunity.microsoft.com/)
- [Stack Overflow](https://stackoverflow.com/questions/tagged/edge-ai)

## 总结

EdgeAI 将 AI 能力带到使用这些能力的设备和服务附近。本指南可帮助你打好基础、使用精选示例进行练习，并按照自己的节奏探索高级主题。

本课程刻意精简，重点讲解最重要的概念，让你无需投入过多时间，就能快速掌握宝贵的专业知识。请记住，动手练习（即使只是简单示例）是巩固所学内容的关键。

祝你学习愉快!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->