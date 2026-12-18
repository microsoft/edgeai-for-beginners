# Visual Studio Code 的 AI Toolkit — Edge AI 开发指南

## 简介

欢迎阅读本指南，了解如何在 Edge AI 开发中使用 Visual Studio Code 的 AI Toolkit。随着人工智能从集中式云计算转向分布式边缘设备，开发者需要功能强大且集成度高的工具，以应对边缘部署的独特挑战——从资源限制到离线运行要求。

Visual Studio Code 的 AI Toolkit 弥合了这一差距，提供专为构建、测试和优化可在边缘设备上高效运行的 AI 应用而设计的完整开发环境。无论你是为 IoT 传感器、移动设备、嵌入式系统还是边缘服务器开发应用，该工具包都能在熟悉的 VS Code 环境中简化整个开发工作流。

本指南将带你了解在 Edge AI 项目中使用 AI Toolkit 所需的核心概念、工具和最佳实践，内容涵盖从初始模型选择到生产部署的全过程。

## 概述

Visual Studio Code 的 AI Toolkit 是一个功能强大的扩展，可简化智能体开发和 AI 应用创建流程。该工具包提供全面的功能，可用于探索、评估和部署来自 Microsoft Foundry Models、Anthropic、OpenAI 和 Google 等提供商的 AI 模型，同时支持使用 ONNX 和 Ollama 在本地运行模型。

AI Toolkit 的独特之处在于它全面覆盖了整个 AI 开发生命周期。传统 AI 开发工具通常只关注单一环节，而 AI Toolkit 提供了集成环境，涵盖模型发现、实验、智能体开发、评估和部署——所有工作都可以在熟悉的 VS Code 环境中完成。

该平台专为快速原型设计和生产部署而设计，具备提示生成、快速入门、无缝的 MCP (模型上下文协议) 工具集成以及丰富的评估功能。对于 Edge AI 开发，这意味着你可以在 VS Code 中完成完整的开发工作流，高效地开发、测试和优化用于边缘部署场景的 AI 应用。

## 学习目标

完成本指南后，你将能够：

### 核心能力
- <strong>安装和配置</strong> Visual Studio Code 的 AI Toolkit，以支持 Edge AI 开发工作流
- <strong>浏览并使用</strong> AI Toolkit 界面，包括模型目录、Playground 和智能体生成器
- <strong>选择并评估</strong> 根据性能和资源限制，选择适合边缘部署的 AI 模型
- <strong>转换和优化</strong> 使用 ONNX 格式和量化技术处理模型，使其适用于边缘设备

### Edge AI 开发技能
- <strong>设计并实现</strong> 使用集成开发环境开发 Edge AI 应用
- <strong>执行模型测试</strong> 在类似边缘环境的条件下，使用本地推理和资源监控进行测试
- <strong>创建和定制</strong> 针对边缘部署场景优化的 AI 智能体
- <strong>评估模型性能</strong> 使用与边缘计算相关的指标 (延迟、内存使用量、准确率)

### 优化与部署
- <strong>应用量化和剪枝</strong> 技术，在保持可接受性能的同时缩小模型体积
- <strong>优化模型</strong> 以适配特定边缘硬件平台，包括 CPU、GPU 和 NPU 加速
- <strong>实施最佳实践</strong> 以支持 Edge AI 开发，包括资源管理和回退策略
- <strong>准备模型和应用</strong> 以便部署到边缘设备的生产环境

### 高级 Edge AI 概念
- **与边缘 AI 框架集成** 包括 ONNX Runtime、Windows ML 和 TensorFlow Lite
- <strong>实现多模型架构</strong> 以及适用于边缘环境的联邦学习场景
- **排查常见的边缘 AI 问题** 包括内存限制、推理速度和硬件兼容性
- <strong>设计监控和日志记录</strong> 策略，以支持生产环境中的边缘 AI 应用

### 实践应用
- **构建端到端的 Edge AI 解决方案** 涵盖从模型选择到部署的全过程
- <strong>展示熟练掌握能力</strong> 包括边缘专属开发工作流和优化技术
- <strong>应用所学概念</strong> 解决实际 Edge AI 用例，包括 IoT、移动设备和嵌入式应用
- <strong>评估和比较</strong> 不同的边缘 AI 部署策略及其权衡

## Edge AI 开发的主要功能

### 1. 模型目录与发现
- <strong>多提供商支持</strong>: 浏览并使用来自 Microsoft Foundry Models、Anthropic、OpenAI、Google 和其他提供商的 AI 模型
- <strong>本地模型集成</strong>: 简化 ONNX 和 Ollama 模型的发现流程，以便用于边缘部署
- **Microsoft Foundry Models**: 使用 Foundry 项目终结点和 API 密钥或 Microsoft Entra 身份验证连接到已部署的模型
- <strong>模型比较</strong>: 并排比较模型，找到最适合边缘设备限制的平衡方案

### 2. 交互式 Playground
- <strong>交互式测试环境</strong>: 在受控环境中快速试验模型功能
- <strong>多模态支持</strong>: 使用边缘场景中常见的图像、文本和其他输入进行测试
- <strong>实时试验</strong>: 即时获取模型响应和性能反馈
- <strong>参数优化</strong>: 微调模型参数以满足边缘部署要求

### 3. 提示 (智能体) 生成器
- <strong>自然语言生成</strong>: 使用自然语言描述生成初始提示
- <strong>迭代优化</strong>: 根据模型响应和性能改进提示
- <strong>任务分解</strong>: 通过提示链和结构化输出拆解复杂任务
- <strong>变量支持</strong>: 在提示中使用变量，实现智能体的动态行为
- <strong>生产代码生成</strong>: 生成可用于生产环境的代码，以加快应用开发

### 4. 批量运行与评估
- <strong>多模型测试</strong>: 同时在选定的多个模型上执行多个提示
- <strong>高效的大规模测试</strong>: 高效测试各种输入和配置
- <strong>自定义测试用例</strong>: 使用测试用例运行智能体，以验证其功能
- <strong>性能比较</strong>: 比较不同模型和配置的结果

### 5. 使用数据集评估模型
- <strong>标准指标</strong>: 使用内置评估器测试 AI 模型 (F1 分数、相关性、相似度、一致性)
- <strong>自定义评估器</strong>: 为特定用例创建自己的评估指标
- <strong>数据集集成</strong>: 使用全面的数据集测试模型
- <strong>性能测量</strong>: 量化模型性能，为边缘部署决策提供依据

### 6. 微调功能
- <strong>模型定制</strong>: 针对特定用例和领域定制模型
- <strong>专门适配</strong>: 使模型适应专业领域和特定要求
- <strong>边缘优化</strong>: 针对边缘部署限制专门微调模型
- <strong>领域专属训练</strong>: 创建针对特定边缘用例定制的模型

### 7. MCP 工具集成
- <strong>外部工具连接</strong>: 通过模型上下文协议服务器将智能体连接到外部工具
- <strong>实际操作</strong>: 使智能体能够查询数据库、访问 API 或执行自定义逻辑
- **现有 MCP 服务器**: 使用基于命令 (stdio) 或 HTTP (服务器发送事件) 协议的工具
- **自定义 MCP 开发**: 在智能体生成器中构建并搭建新的 MCP 服务器，同时进行测试

### 8. 智能体开发与测试
- <strong>函数调用支持</strong>: 使智能体能够动态调用外部函数
- <strong>实时集成测试</strong>: 通过实时运行和工具使用来测试集成
- <strong>智能体版本控制</strong>: 对智能体进行版本控制，并支持比较评估结果
- <strong>调试与跟踪</strong>: 为智能体开发提供本地跟踪和调试功能

## Edge AI 开发工作流

### 阶段 1：模型发现与选择
1. <strong>探索模型目录</strong>: 使用模型目录查找适合边缘部署的模型
2. <strong>比较性能</strong>: 根据大小、准确率和推理速度评估模型
3. <strong>本地测试</strong>: 在部署到边缘设备之前，使用 Ollama 或 ONNX 模型进行本地测试
4. <strong>评估资源需求</strong>: 确定目标边缘设备所需的内存和计算资源

### 阶段 2：模型优化
1. **转换为 ONNX**: 将选定的模型转换为 ONNX 格式，以适配边缘设备
2. <strong>应用量化</strong>: 通过 INT8 或 INT4 量化缩小模型体积
3. <strong>硬件优化</strong>: 针对目标边缘硬件进行优化 (ARM、x86、专用加速器)
4. <strong>性能验证</strong>: 验证优化后的模型是否仍能保持可接受的准确率

### 阶段 3：应用开发
1. <strong>智能体设计</strong>: 使用智能体生成器创建针对边缘优化的 AI 智能体
2. <strong>提示工程</strong>: 开发可与较小型边缘模型有效配合的提示
3. <strong>集成测试</strong>: 在模拟的边缘条件下测试智能体
4. <strong>代码生成</strong>: 生成针对边缘部署优化的生产代码

### 阶段 4：评估与测试
1. <strong>批量评估</strong>: 测试多种配置，找出最佳边缘设置
2. <strong>性能分析</strong>: 分析推理速度、内存使用量和准确率
3. <strong>边缘模拟</strong>: 在类似目标边缘部署环境的条件下进行测试
4. <strong>压力测试</strong>: 评估各种负载条件下的性能

### 阶段 5：部署准备
1. <strong>最终优化</strong>: 根据测试结果应用最终优化
2. <strong>部署打包</strong>: 将模型和代码打包，以便部署到边缘设备
3. <strong>文档</strong>: 记录部署要求和配置
4. <strong>监控设置</strong>: 为边缘部署准备监控和日志记录

## Edge AI 开发的目标受众

### Edge AI 开发者
- 构建 AI 驱动型边缘设备和 IoT 解决方案的应用开发者
- 将 AI 功能集成到资源受限设备中的嵌入式系统开发者
- 为智能手机和平板电脑创建设备端 AI 应用的移动开发者

### Edge AI 工程师
- 针对边缘部署优化模型并管理推理管道的 AI 工程师
- 在分布式边缘基础设施中部署和管理 AI 模型的 DevOps 工程师
- 针对边缘硬件限制优化 AI 工作负载的性能工程师

### 研究人员与教育工作者
- 开发适用于边缘计算的高效模型和算法的 AI 研究人员
- 教授 Edge AI 概念并演示优化技术的教育工作者
- 学习 Edge AI 部署挑战和解决方案的学生

## Edge AI 用例

### 智能 IoT 设备
- <strong>实时图像识别</strong>: 在 IoT 摄像头和传感器上部署计算机视觉模型
- <strong>语音处理</strong>: 在智能音箱上实现语音识别和自然语言处理
- <strong>预测性维护</strong>: 在工业边缘设备上运行异常检测模型
- <strong>环境监测</strong>: 为环境应用部署传感器数据分析模型

### 移动与嵌入式应用
- <strong>设备端翻译</strong>: 实现可离线运行的语言翻译模型
- <strong>增强现实</strong>: 为 AR 应用部署实时物体识别和跟踪功能
- <strong>健康监测</strong>: 在可穿戴设备和医疗设备上运行健康分析模型
- <strong>自主系统</strong>: 为无人机、机器人和车辆实现决策模型

### 边缘计算基础设施
- <strong>边缘数据中心</strong>: 在边缘数据中心部署 AI 模型，以支持低延迟应用
- **CDN 集成**: 将 AI 处理能力集成到内容分发网络中
- **5G 边缘**: 利用 5G 边缘计算支持 AI 驱动型应用
- <strong>雾计算</strong>: 在雾计算环境中实现 AI 处理

## 安装与设置

### 安装扩展
直接从 Visual Studio Code Marketplace 安装 AI Toolkit 扩展：

**扩展 ID**: `ms-windows-ai-studio.windows-ai-studio`

<strong>安装方式</strong>:
1. **VS Code Marketplace**: 在扩展视图中搜索“AI Toolkit”
2. <strong>命令行</strong>: `code --install-extension ms-windows-ai-studio.windows-ai-studio`
3. <strong>直接安装</strong>: 从以下位置下载： [VS Code Marketplace](https://marketplace.visualstudio.com/items?itemName=ms-windows-ai-studio.windows-ai-studio)

### Edge AI 开发的先决条件
- **Visual Studio Code**: 建议使用最新版本
- **Python 环境**: Python 3.8+ 及所需的 AI 库
- **ONNX Runtime** (可选)：用于 ONNX 模型推理
- **Ollama** (可选)：用于在本地提供模型服务
- <strong>硬件加速工具</strong>: CUDA、OpenVINO 或平台专属加速器

### 初始配置
1. <strong>激活扩展</strong>: 打开 VS Code，并确认 AI Toolkit 显示在活动栏中
2. <strong>模型提供商设置</strong>: 配置对 Microsoft Foundry Models、OpenAI、Anthropic 或其他模型提供商的访问
3. <strong>本地环境</strong>: 设置 Python 环境并安装所需的软件包
4. <strong>硬件加速</strong>: 配置 GPU/如果可用，也可配置 NPU 加速
5. **MCP 集成**: 如有需要，设置模型上下文协议服务器

### 首次设置检查清单
- [ ] 已安装并激活 AI Toolkit 扩展
- [ ] 可以访问模型目录并发现模型
- [ ] Playground 可正常用于模型测试
- [ ] 可以使用智能体生成器进行提示开发
- [ ] 已配置本地开发环境
- [ ] 硬件加速 (如果可用) 已正确配置

## 开始使用 AI Toolkit

### 快速入门指南

本指南推荐使用 Microsoft Foundry Models 作为云模型方案。GitHub Models 已于 2026 年 7 月 30 日退役，因此其 Playground、目录和推理 API 均已不可用。请改用 Foundry 项目终结点，并通过 API 密钥或 Microsoft Entra 身份验证进行身份验证。

1. <strong>安装</strong>: 请按照 [安装指南](https://code.visualstudio.com/docs/intelligentapps/overview#_install-and-setup) 为你的设备设置 AI Toolkit
2. <strong>发现模型</strong>: 在扩展树视图中，选择 **目录 > 模型** 以探索可用模型
3. **连接到 Foundry**: 在聊天视图中，选择 <strong>管理语言模型</strong>, 选择 <strong>添加模型</strong> > **Azure**, 并按照迁移指南中的说明输入 Foundry 项目终结点和 API 密钥。
4. **在 Playground 中测试**: 在任意模型卡片中，选择 **在 Playground 中试用** 以开始试验模型功能

Foundry 项目终结点和兼容 OpenAI 的资源终结点是不同的 URL。项目终结点的格式为 `https://<resource>.services.ai.azure.com/api/projects/<project>` ，并与 Foundry 项目 SDK 配合使用。而 OpenAI SDK 则连接到 `https://<resource>.openai.azure.com/openai/v1/`.

例如，Foundry 项目 SDK 可以使用 Microsoft Entra 身份验证：

```python
import os
from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential

project = AIProjectClient(
    endpoint=os.environ["PROJECT_ENDPOINT"],
    credential=DefaultAzureCredential(),
)
openai = project.get_openai_client()
```

对于直接使用 OpenAI SDK 的应用，将 `model` 设置为部署名称。将 `AZURE_INFERENCE_CREDENTIAL` 设置为 Foundry API 密钥，或改用 Microsoft Entra 令牌提供程序。

**部署审核策略:** 本次审核要求从 2026 年 12 月 12 日起至少有八个月的运行时间。只有当官方生命周期证据表明，在 2027 年 8 月 12 日之前不会弃用时，才部署确切的 GA Microsoft Foundry 模型/版本/产品/服务/区域。请查看实时的 [Microsoft Foundry 模型退役计划](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) 和 [区域可用性](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability)。退役日期晚于截止日期，并不能证明弃用日期会更晚。如果来源无法证明满足所需的运行时间，请将部署保留为占位项，不要声称符合要求。

```python
import os
from openai import OpenAI

client = OpenAI(
    base_url="https://<resource>.openai.azure.com/openai/v1/",
    api_key=os.environ["AZURE_INFERENCE_CREDENTIAL"],
)

response = client.chat.completions.create(
    model="<deployment-name>",
    messages=[{"role": "user", "content": "Hello!"}],
)
print(response.choices[0].message.content)
```

这样即可沿用熟悉的 OpenAI SDK 工作流：资源终结点用于标识 Foundry 资源，环境变量用于提供密钥，而 `model` 用于指定部署。有关迁移详情，请参阅 [从 GitHub Models 迁移到 Microsoft Foundry Models](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/quickstart-github-models), [开始使用 Microsoft Foundry SDK](https://learn.microsoft.com/en-us/azure/foundry/quickstarts/get-started-code)，以及 [迁移到 OpenAI SDK](https://learn.microsoft.com/en-us/azure/foundry/how-to/model-inference-to-openai-migration).

### 逐步开发边缘 AI

#### 步骤 1：模型探索与选择
1. 在 VS Code 活动栏中打开 AI Toolkit 视图
2. 在模型目录中浏览适合边缘部署的模型
3. 按提供商筛选 (Microsoft Foundry Models、ONNX、Ollama) ，以满足边缘需求
4. 使用 **在 Playground 中试用** ，立即测试模型能力

#### 步骤 2：代理开发
1. 使用 **提示 (代理) 生成器** 创建针对边缘优化的 AI 代理
2. 使用自然语言描述生成起始提示
3. 根据模型响应迭代并优化提示
4. 集成 MCP 工具以增强代理功能

#### 步骤 3：测试与评估
1. 使用 <strong>批量运行</strong> ，针对所选模型测试多个提示
2. 使用测试用例运行代理以验证功能
3. 使用内置或自定义指标评估准确性和性能
4. 比较不同模型和配置

#### 步骤 4：微调与优化
1. 针对特定边缘应用场景自定义模型
2. 应用特定领域的微调
3. 针对边缘部署约束进行优化
4. 对不同的代理配置进行版本管理和比较

#### 步骤 5：部署准备
1. 使用代理生成器生成可用于生产环境的代码
2. 设置用于生产环境的 MCP 服务器连接
3. 为边缘设备准备部署包
4. 配置监控和评估指标

## AI Toolkit 示例 

试用我们的示例
这些 [AI Toolkit 示例](https://github.com/Azure-Samples/AI_Toolkit_Samples) 旨在帮助开发者和研究人员有效地探索和实现 AI 解决方案。 

我们的示例包括：

示例代码：预先构建的示例，用于演示 AI 功能，例如训练、部署模型或将模型集成到应用程序中。
文档：帮助用户了解 AI Toolkit 功能及其使用方法的指南和教程。
先决条件

- Visual Studio Code
- 适用于 Visual Studio Code 的 AI Toolkit
- Microsoft Foundry 项目终结点
- Foundry API 密钥或 Microsoft Entra 身份验证
- Foundry Local

## 边缘 AI 开发最佳实践

### 模型选择
- <strong>大小限制</strong>: 选择适合目标设备内存限制的模型
- <strong>推理速度</strong>: 对于实时应用，优先选择推理速度快的模型
- <strong>准确性权衡</strong>: 在模型准确性与资源限制之间取得平衡
- <strong>格式兼容性</strong>: 边缘部署时优先选择 ONNX 或针对硬件优化的格式

### 优化技术
- <strong>量化</strong>: 使用 INT8 或 INT4 量化来缩小模型并提高速度
- <strong>剪枝</strong>: 移除不必要的模型参数以降低计算需求
- <strong>知识蒸馏</strong>: 创建性能接近大型模型的小型模型
- <strong>硬件加速</strong>: 在可用时利用 NPU、GPU 或专用加速器

### 开发工作流
- <strong>迭代测试</strong>: 开发期间经常在类似边缘设备的条件下进行测试
- <strong>性能监控</strong>: 持续监控资源使用情况和推理速度
- <strong>版本控制</strong>: 跟踪模型版本和优化设置
- <strong>文档</strong>: 记录所有优化决策和性能权衡

### 部署注意事项
- <strong>资源监控</strong>: 在生产环境中监控内存、CPU 和功耗
- <strong>回退策略</strong>: 为模型故障实施回退机制
- <strong>更新机制</strong>: 规划模型更新和版本管理
- <strong>安全</strong>: 为边缘 AI 应用实施适当的安全措施

## 与边缘 AI 框架集成

### ONNX Runtime
- <strong>跨平台部署</strong>: 在不同边缘平台上部署 ONNX 模型
- <strong>硬件优化</strong>: 利用 ONNX Runtime 针对特定硬件的优化
- <strong>移动设备支持</strong>: 在智能手机和平板电脑应用中使用 ONNX Runtime Mobile
- <strong>物联网集成</strong>: 使用 ONNX Runtime 的轻量级发行版在物联网设备上部署

### Windows ML
- **Windows 设备**: 针对基于 Windows 的边缘设备和 PC 进行优化
- **NPU 加速**: 利用 Windows 设备上的神经处理单元
- **DirectML**: 在 Windows 平台上使用 DirectML 实现 GPU 加速
- **UWP 集成**: 与通用 Windows 平台应用程序集成

### TensorFlow Lite
- <strong>移动设备优化</strong>: 在移动设备和嵌入式设备上部署 TensorFlow Lite 模型
- <strong>硬件委托</strong>: 使用专用硬件委托实现加速
- <strong>微控制器</strong>: 使用 TensorFlow Lite Micro 在微控制器上部署
- <strong>跨平台支持</strong>: 在 Android、iOS 和嵌入式 Linux 系统上部署

### Azure IoT Edge
- <strong>云与边缘混合</strong>: 结合云端训练与边缘推理
- <strong>模块部署</strong>: 将 AI 模型作为 IoT Edge 模块部署
- <strong>设备管理</strong>: 远程管理边缘设备和模型更新
- <strong>遥测</strong>: 收集边缘部署中的性能数据和模型指标

## 高级边缘 AI 场景

### 多模型部署
- <strong>模型集成</strong>: 部署多个模型以提高准确性或实现冗余
- **A/B 测试**: 在边缘设备上同时测试不同模型
- <strong>动态选择</strong>: 根据当前设备状况选择模型
- <strong>资源共享</strong>: 优化多个已部署模型之间的资源使用

### 联邦学习
- <strong>分布式训练</strong>: 在多个边缘设备上训练模型
- <strong>隐私保护</strong>: 在本地保留训练数据，同时共享模型改进
- <strong>协作学习</strong>: 让设备从集体经验中学习
- <strong>边缘与云端协调</strong>: 协调边缘设备与云基础设施之间的学习

### 实时处理
- <strong>流处理</strong>: 在边缘设备上处理连续数据流
- <strong>低延迟推理</strong>: 优化以尽可能降低推理延迟
- <strong>批处理</strong>: 在边缘设备上高效处理数据批次
- <strong>自适应处理</strong>: 根据当前设备能力调整处理方式

## 边缘 AI 开发故障排除

### 常见问题
- <strong>内存限制</strong>: 模型对于目标设备的内存而言过大
- <strong>推理速度</strong>: 模型推理速度无法满足实时要求
- <strong>准确性下降</strong>: 优化导致模型准确性出现不可接受的下降
- <strong>硬件兼容性</strong>: 模型与目标硬件不兼容

### 调试策略
- <strong>性能分析</strong>: 使用 AI Toolkit 的跟踪功能识别性能瓶颈
- <strong>资源监控</strong>: 开发期间监控内存和 CPU 使用情况
- <strong>增量测试</strong>: 逐步测试优化，以隔离问题
- <strong>硬件模拟</strong>: 使用开发工具模拟目标硬件

### 优化解决方案
- <strong>进一步量化</strong>: 应用更激进的量化技术
- <strong>模型架构</strong>: 考虑针对边缘优化的其他模型架构
- <strong>预处理优化</strong>: 针对边缘限制优化数据预处理
- <strong>推理优化</strong>: 使用针对特定硬件的推理优化

## 资源与后续步骤

### 官方文档
- [AI Toolkit 开发人员文档](https://aka.ms/AIToolkit/doc)
- [安装和设置指南](https://code.visualstudio.com/docs/intelligentapps/overview#_install-and-setup)
- [VS Code 智能应用文档](https://code.visualstudio.com/docs/intelligentapps)
- [从 GitHub Models 迁移到 Microsoft Foundry Models](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/quickstart-github-models)
- [Microsoft Foundry Models 终结点](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/endpoints)
- [Microsoft Foundry 模型退役计划](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule)
- [从 Azure AI Inference SDK 迁移到 OpenAI SDK](https://learn.microsoft.com/en-us/azure/foundry/how-to/model-inference-to-openai-migration)
- [开始使用 Microsoft Foundry SDK](https://learn.microsoft.com/en-us/azure/foundry/quickstarts/get-started-code)
- [模型上下文协议 (MCP) 文档](https://modelcontextprotocol.io/)

### 社区与支持
- [AI Toolkit GitHub 存储库](https://github.com/microsoft/vscode-ai-toolkit)
- [GitHub 问题和功能请求](https://aka.ms/AIToolkit/feedback)
- [Azure AI Foundry Discord 社区](https://aka.ms/azureaifoundry/discord)
- [VS Code 扩展市场](https://marketplace.visualstudio.com/items?itemName=ms-windows-ai-studio.windows-ai-studio)

### 技术资源
- [ONNX Runtime 文档](https://onnxruntime.ai/)
- [Ollama 文档](https://ollama.ai/)
- [Windows ML 文档](https://docs.microsoft.com/en-us/windows/ai/)
- [Azure AI Foundry 文档](https://learn.microsoft.com/en-us/azure/ai-foundry/)

### 学习路径
- [边缘 AI 基础课程](../Module01/README.md)
- [小型语言模型指南](../Module02/README.md)
- [边缘部署策略](../Module03/README.md)
- [Windows 边缘 AI 开发](./windowdeveloper.md)

### 其他资源
- <strong>存储库统计数据</strong>: 1.8k+ 星标、150+ 个复刻、18+ 位贡献者
- <strong>许可证</strong>: MIT 许可证
- <strong>安全</strong>: 适用 Microsoft 安全策略
- <strong>遥测</strong>: 遵循 VS Code 遥测设置

## 结论

适用于 Visual Studio Code 的 AI Toolkit 是一个全面的现代 AI 开发平台，提供精简的代理开发功能，对边缘 AI 应用尤其有价值。该工具包的模型目录支持 Microsoft Foundry Models、Anthropic、OpenAI 和 Google 等提供商，并可通过 ONNX 和 Ollama 在本地运行，从而为各种边缘部署场景提供所需的灵活性。

该工具包的优势在于其集成式方法——从 Playground 中发现和试验模型，到使用提示生成器进行高级代理开发、全面的评估功能，以及无缝集成 MCP 工具。对于边缘 AI 开发者而言，这意味着可以在边缘部署之前快速构建 AI 代理原型并进行测试，还能快速迭代，并针对资源受限环境进行优化。

边缘 AI 开发的主要优势包括：
- <strong>快速试验</strong>: 在确定边缘部署方案之前快速测试模型和代理
- <strong>多提供商灵活性</strong>: 访问来自各种来源的模型，以找到最佳边缘解决方案
- <strong>本地开发</strong>: 使用 ONNX 和 Ollama 进行离线且保护隐私的开发测试
- <strong>面向生产环境</strong>: 生成可用于生产环境的代码，并通过 MCP 与外部工具集成
- <strong>全面评估</strong>: 使用内置和自定义指标验证边缘 AI 性能

随着 AI 不断转向边缘部署场景，适用于 VS Code 的 AI Toolkit 提供了所需的开发环境和工作流，帮助开发者为资源受限环境构建、测试和优化智能应用。无论您是在开发物联网解决方案、移动 AI 应用还是嵌入式智能系统，该工具包全面的功能集和集成工作流都能支持整个边缘 AI 开发生命周期。

随着持续开发和活跃社区的发展 (GitHub 星标超过 1.8k)，AI Toolkit 仍处于 AI 开发工具的前沿，不断发展以满足现代 AI 开发者针对边缘部署场景进行构建的需求。

[后续：Foundry Local](./foundrylocal.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->