# Windows Edge AI 开发指南

## 简介

欢迎使用 Windows Edge AI 开发指南——这是一份全面指南，旨在帮助你使用 Microsoft Windows AI Foundry 平台，构建充分利用设备端 AI 能力的智能应用。本指南专为希望将前沿 Edge AI 功能集成到应用中，同时充分利用 Windows 硬件加速能力的 Windows 开发者设计。

### Windows AI 的优势

Windows AI Foundry 是一个统一、可靠且安全的平台，支持完整的 AI 开发生命周期——从模型选择和微调，到在 CPU、GPU、NPU 以及混合云架构上的优化和部署。该平台通过提供以下功能，让 AI 开发惠及更多开发者：

- <strong>硬件抽象</strong>: 可在 AMD、Intel、NVIDIA 和 Qualcomm 芯片上无缝部署
- <strong>设备端智能</strong>: 完全在本地硬件上运行、保护隐私的 AI
- <strong>优化性能</strong>: 针对 Windows 硬件配置预先优化的模型
- <strong>适用于企业</strong>: 企业级安全与合规功能

### Windows ML 
Windows 机器学习 (ML) 使 C#, C++ 和 Python 开发者能够通过 ONNX Runtime 在 Windows PC 上本地运行 ONNX AI 模型，并针对不同硬件自动管理执行提供程序 (CPU、GPU、NPU). [ONNX Runtime](https://onnxruntime.ai/docs/) 可与来自 PyTorch、Tensorflow/Keras、TFLite、scikit-learn 和其他框架的模型配合使用。


![WindowsML 示意图：展示 ONNX 模型经由 Windows ML 处理后，连接到 NPU、GPU 和 CPU。](https://learn.microsoft.com/en-us/windows/ai/images/winml-diagram.png)

Windows ML 提供 Windows 范围内共享的 ONNX Runtime 副本，并支持动态下载执行提供程序 (EP).

### 为什么选择 Windows 进行 Edge AI 开发？

<strong>通用硬件支持</strong>
Windows ML 可在整个 Windows 生态系统中自动优化硬件，确保 AI 应用无论底层芯片架构如何，都能发挥最佳性能。

**集成式 AI 运行时**
内置的 Windows ML 推理引擎消除了复杂的设置要求，让开发者能够专注于应用逻辑，而不是基础设施问题。

**针对 Copilot+ PC 进行优化**
专为新一代 Windows 设备设计的 API，支持配备专用神经处理单元的设备 (NPU) 实现出色的每瓦性能。

<strong>开发者生态系统</strong>
提供丰富的工具，包括 Visual Studio 集成、全面的文档和示例应用，可加快开发周期。

## 学习目标

完成本 Windows Edge AI 开发指南后，你将掌握在 Windows 平台上构建可用于生产环境的 AI 应用所需的核心技能。

### 核心技术能力

**精通 Windows AI Foundry**
- 了解 Windows AI Foundry 平台的架构和组件
- 掌握 Windows 生态系统中的完整 AI 开发生命周期
- 为设备端 AI 应用实施安全最佳实践
- 针对不同的 Windows 硬件配置优化应用

**API 集成专业知识**
- 掌握适用于文本、视觉和多模态应用的 Windows AI API
- 集成 Phi Silica 语言模型以实现文本生成和推理
- 使用内置图像处理 API 部署计算机视觉功能
- 使用 LoRA 自定义预训练模型 (低秩适配) 技术

**Foundry Local 实施**
- 使用 Foundry Local CLI 浏览、评估和部署开源语言模型
- 了解本地部署的模型优化和量化
- 实现无需互联网连接即可运行的离线 AI 功能
- 在生产环境中管理模型生命周期和更新

**Windows ML 部署**
- 使用 Windows ML 将自定义 ONNX 模型集成到 Windows 应用中
- 利用 CPU、GPU 和 NPU 架构的自动硬件加速
- 以最佳资源利用率实现实时推理
- 为各种 Windows 设备类别设计可扩展的 AI 应用

### 应用开发技能

**跨平台 Windows 开发**
- 使用 .NET MAUI 构建 AI 驱动的应用，实现通用 Windows 部署
- 将 AI 功能集成到 Win32、UWP 和渐进式 Web 应用中
- 实现可根据 AI 处理状态灵活调整的响应式 UI 设计
- 使用恰当的用户体验模式处理异步 AI 操作

<strong>性能优化</strong>
- 分析并优化不同硬件配置上的 AI 推理性能
- 为大型语言模型实现高效的内存管理
- 设计能够根据可用硬件能力优雅降级的应用
- 为常用 AI 操作应用缓存策略

<strong>生产就绪</strong>
- 实现全面的错误处理和回退机制
- 为 AI 应用性能设计遥测和监视
- 为本地 AI 模型的存储和执行应用安全最佳实践
- 为企业和消费者应用规划部署策略

### 业务与战略认知

**AI 应用架构**
- 设计可优化本地与云端 AI 处理方式的混合架构
- 评估模型大小、准确率和推理速度之间的权衡
- 规划兼顾隐私保护与智能功能的数据流架构
- 实施可随用户需求扩展且经济高效的 AI 解决方案

<strong>市场定位</strong>
- 了解 Windows 原生 AI 应用的竞争优势
- 识别设备端 AI 可提供更出色用户体验的使用场景
- 为 AI 增强型 Windows 应用制定上市策略
- 定位应用以充分利用 Windows 生态系统优势

## Windows App SDK AI 示例

Windows App SDK 提供了全面的示例，展示了多种框架和部署场景中的 AI 集成。这些示例是了解 Windows AI 开发模式的重要参考。

### Windows AI Foundry 示例

| 示例 | 框架 | 重点领域 | 主要功能 |
|--------|-----------|------------|-------------|
| [cs-winui](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsAIFoundry/cs-winui) | C# WinUI 3 | Windows AI API 集成 | 完整的 WinUI 应用，展示 Windows AI API、ARM64 优化和打包部署 |

**关键技术:**
- Windows AI API
- WinUI 3 框架
- ARM64 平台优化
- 兼容 Copilot+ PC
- 打包应用部署

**先决条件:**
- 建议使用搭载 Copilot+ PC 的 Windows 11
- Visual Studio 2022
- ARM64 生成配置
- Windows App SDK 1.8.1+

### Windows ML 示例

#### C++ 示例

| 示例 | 类型 | 重点领域 | 主要功能 |
|--------|------|------------|-------------|
| [CppConsoleDesktop](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | 控制台应用 | Windows ML 基础 | EP 发现、命令行选项、模型编译 |
| [CppConsoleDesktop.FrameworkDependent](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | 控制台应用 | 框架依赖部署 | 共享运行时、更小的部署占用 |
| [CppConsoleDesktop.SelfContained](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | 控制台应用 | 独立部署 | 独立部署，无运行时依赖 |
| [CppConsoleDll](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | DLL | 库的使用 | 共享库中的 WindowsML、内存管理 |
| [CppResnetBuildDemo](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | 演示 | ResNet 教程 | 模型转换、EP 编译、Build 2025 教程 |

#### C# 示例

<strong>控制台应用</strong>

| 示例 | 类型 | 重点领域 | 主要功能 |
|--------|------|------------|-------------|
| [CSharpConsoleDesktop](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs) | 控制台应用 | C 基础# 集成 | 共享辅助程序的使用、命令行界面 |
| [ResnetBuildDemoCS](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs) | 演示 | ResNet 教程 | 模型转换、EP 编译、Build 2025 教程 |

<strong>图形用户界面应用</strong>

| 示例 | 框架 | 重点领域 | 主要功能 |
|--------|-----------|------------|-------------|
| [cs-wpf](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-wpf) | WPF | 桌面图形用户界面 | 使用 WPF 界面进行图像分类 |
| [cs-winforms](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-winforms) | Windows Forms | 传统图形用户界面 | 使用 Windows Forms 进行图像分类 |
| [cs-winui](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-winui) | WinUI 3 | 现代图形用户界面 | 使用 WinUI 3 界面进行图像分类 |

#### Python 示例

| 示例 | 语言 | 重点领域 | 主要功能 |
|--------|----------|------------|-------------|
| [SqueezeNetPython](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/python) | Python | 图像分类 | WinML Python 绑定、批量图像处理 |

### 示例的先决条件

**系统要求:**
- 运行 24H2 版本的 Windows 11 PC (内部版本 26100) 或更高版本
- 安装了 C++ 和 .NET 工作负载的 Visual Studio 2022
- Windows App SDK 1.8.1 或更高版本
- x64 和 ARM64 设备上的 Python 示例需使用 Python 3.10-3.13

**Windows AI Foundry 特定要求:**
- 建议使用 Copilot+ PC 以获得最佳性能
- Windows AI 示例需使用 ARM64 生成配置
- 需要包标识 (不再支持未打包的应用)

### 常见示例工作流

大多数 Windows ML 示例都遵循以下标准模式：

1. <strong>初始化环境</strong> - 创建 ONNX Runtime 环境
2. <strong>注册执行提供程序</strong> - 发现并注册可用的硬件加速器 (CPU、GPU、NPU)
3. <strong>加载模型</strong> - 加载 ONNX 模型，可选择针对目标硬件进行编译
4. <strong>预处理输入</strong> - 将图像/数据转换为模型输入格式
5. <strong>运行推理</strong> - 执行模型并获取预测结果
6. <strong>处理结果</strong> - 应用 softmax 并显示排名靠前的预测结果

### 使用的模型文件

| 模型 | 用途 | 是否包含 | 备注 |
|-------|---------|----------|-------|
| SqueezeNet | 轻量级图像分类 | ✅ 已包含 | 已预训练，可直接使用 |
| ResNet-50 | 高准确率图像分类 | ❌ 需要转换 | 使用 [AI Toolkit](https://code.visualstudio.com/docs/intelligentapps/modelconversion) 进行转换 |

### 硬件支持

所有示例都会自动检测并利用可用硬件：
- **CPU** - 所有 Windows 设备均普遍支持
- **GPU** - 自动检测并优化可用的图形硬件
- **NPU** - 在受支持的设备上利用神经处理单元 (Copilot+ PC)

## Windows AI Foundry 平台组件

### 1. Windows AI API

Windows AI API 提供由设备端模型驱动的即用型 AI 功能，针对 Copilot+ PC 设备上的效率和性能进行了优化，且只需极少的设置。

#### 核心 API 类别

**Phi Silica 语言模型**
- 小巧而强大的语言模型，可用于文本生成和推理
- 针对实时推理进行了优化，功耗极低
- 支持使用 LoRA 技术进行自定义微调
- 与 Windows 语义搜索和知识检索集成

**计算机视觉 API**
- **文本识别 (OCR)**: 以高准确率从图像中提取文本
- <strong>图像超分辨率</strong>: 使用本地 AI 模型放大图像
- <strong>图像分割</strong>: 识别并分离图像中的特定对象
- <strong>图像描述</strong>: 为视觉内容生成详细的文本描述
- <strong>对象擦除</strong>: 使用 AI 修复技术从图像中移除不需要的对象

<strong>多模态功能</strong>
- **视觉-语言集成**: 结合文本和图像理解能力
- <strong>语义搜索</strong>: 支持对多媒体内容进行自然语言查询
- <strong>知识检索</strong>: 使用本地数据构建智能搜索体验

### 2. Foundry Local

Foundry Local 可让开发者快速访问 Windows 芯片上的即用型开源语言模型，并能够浏览、测试、交互和部署模型到本地应用中。

#### Foundry Local 示例应用

该 [Foundry Local 存储库](https://github.com/microsoft/Foundry-Local/tree/main/samples) 提供了涵盖多种编程语言和框架的全面示例，展示了各种集成模式和使用场景。

| 示例 | 语言/框架 | 重点领域 | 主要功能 |
|--------|-------------------|------------|-------------|
| [dotNET/rag](https://github.com/microsoft/Foundry-Local/tree/main/samples/dotNET/rag) | C# / .NET | RAG 实现 | Semantic Kernel 集成、Qdrant 向量存储、JINA 嵌入、文档导入、流式聊天 |
| [electron/foundry-chat](https://github.com/microsoft/Foundry-Local/tree/main/samples/electron/foundry-chat) | JavaScript / Electron | 桌面聊天应用 | 跨平台聊天、本地/云端模型切换、OpenAI SDK 集成、实时流式传输 |
| [js/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/js/hello-foundry-local) | JavaScript / Node.js | 基础集成 | 简单的 SDK 使用、模型初始化、基本聊天功能 |
| [python/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/python/hello-foundry-local) | Python | 基础集成 | Python SDK 使用、流式响应、兼容 OpenAI 的 API |
| [rust/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/rust/hello-foundry-local) | Rust | 系统集成 | 底层 SDK 使用、异步操作、reqwest HTTP 客户端 |

#### 按使用场景划分的示例类别

**RAG (检索增强生成)**
- **dotNET/rag**: 使用 Semantic Kernel、Qdrant 向量数据库和 JINA 嵌入实现的完整 RAG 方案
- <strong>架构</strong>: 文档导入 → 文本分块 → 向量嵌入 → 相似度搜索 → 上下文感知响应
- <strong>技术</strong>: Microsoft.SemanticKernel、Qdrant.Client、BERT ONNX 嵌入、流式聊天补全

<strong>桌面应用</strong>
- **electron/foundry-chat**: 可用于生产环境的聊天应用，支持本地/云端模型切换
- <strong>功能</strong>: 模型选择器、流式响应、错误处理、跨平台部署
- <strong>架构</strong>: Electron 主进程、IPC 通信、安全的预加载脚本

**SDK 集成示例**
- **JavaScript (Node.js)**: 基本模型交互和流式响应
- **Python**: 使用兼容 OpenAI 的 API 实现异步流式传输
- **Rust**: 使用 reqwest 和 tokio 进行底层集成，以支持异步操作

#### Foundry Local 示例的先决条件

**系统要求:**
- 安装了 Foundry Local 的 Windows 11
- JavaScript 需 Node.js v16+/Electron 示例
- C 示例需 .NET 8.0+# 示例
- Python 示例需 Python 3.10+
- Rust 示例需 Rust 1.70+

**安装:**
```powershell
# Install Foundry Local
winget install Microsoft.FoundryLocal

# Verify installation
foundry --version
foundry model list
```

#### 特定示例的设置

**.NET RAG 示例:**
```powershell
# Install required packages via NuGet
# Microsoft.SemanticKernel.Connectors.Onnx
# Microsoft.SemanticKernel.Connectors.Qdrant
# Qdrant.Client

# Start Qdrant vector database
docker run -p 6333:6333 qdrant/qdrant

# Run Jupyter notebook
jupyter notebook rag_foundrylocal_demo.ipynb
```

**Electron 聊天示例:**
```powershell
# Set environment variables for cloud fallback
$env:YOUR_API_KEY="your-cloud-api-key"
$env:YOUR_ENDPOINT="your-cloud-endpoint"
$env:YOUR_MODEL_NAME="your-cloud-model"

# Install dependencies and run
npm install
npm start
```

**JavaScript/Python/Rust 示例:**
```powershell
# Download model (confirmed Windows v2.5.0 small-chat alias)
foundry run qwen3-0.6b

# Run respective sample
node src/app.js          # JavaScript
python src/app.py        # Python
cargo run               # Rust
```

#### 主要功能

<strong>模型目录</strong>
- 全面收录经过预优化的开源模型
- 针对 CPU、GPU 和 NPU 优化的模型，可立即部署
- 支持 Llama、Mistral、Phi 等热门模型系列以及专用领域模型

**CLI 集成**
- 用于模型管理和部署的命令行界面
- 自动化优化和量化工作流
- 与热门开发环境和 CI/CD 管道集成

<strong>本地部署</strong>
- 完全离线运行，无需依赖云服务
- 支持自定义模型格式和配置
- 通过自动硬件优化实现高效模型服务

### 3. Windows ML

Windows ML 是 Windows 上的核心 AI 平台和集成推理运行时，使开发人员能够在广泛的 Windows 硬件生态系统中高效部署自定义模型。

#### 架构优势

<strong>通用硬件支持</strong>
- 针对 AMD、Intel、NVIDIA 和 Qualcomm 芯片自动优化
- 支持 CPU、GPU 和 NPU 执行，并可透明切换
- 硬件抽象，无需进行特定平台的优化工作

<strong>模型灵活性</strong>
- 支持 ONNX 模型格式，并可从热门框架自动转换
- 以生产级性能部署自定义模型
- 与现有 Windows 应用程序架构集成

<strong>企业集成</strong>
- 兼容 Windows 安全与合规性框架
- 支持企业部署和管理工具
- 与 Windows 设备管理和监控系统集成

## 开发工作流

### 阶段 1：环境设置和工具配置

<strong>准备开发环境</strong>
1. 安装 Visual Studio 2022，并选择 C++ 和 .NET 工作负载
2. 安装 Windows App SDK 1.8.1 或更高版本
3. 配置 Windows AI Foundry CLI 工具
4. 为 Visual Studio Code 设置 AI Toolkit 扩展
5. 配置性能分析和监控工具
6. 确保 ARM64 构建配置，以优化 Copilot+ PC

<strong>示例存储库设置</strong>
1. 克隆 [Windows App SDK Samples 存储库](https://github.com/microsoft/WindowsAppSDK-Samples)
2. 导航到 `Samples/WindowsAIFoundry/cs-winui` 以查看 Windows AI API 示例
3. 导航到 `Samples/WindowsML` 以查看全面的 Windows ML 示例
4. 查看 [构建要求](https://learn.microsoft.com/windows/apps/windows-app-sdk/system-requirements) 了解目标平台的要求

**探索 AI Dev Gallery**
- 探索示例应用程序和参考实现
- 通过交互式演示测试 Windows AI API
- 查看源代码，了解最佳实践和模式
- 为特定用例确定相关示例

### 阶段 2：模型选择和集成

<strong>需求分析</strong>
- 定义 AI 功能的功能需求
- 确定性能限制和优化目标
- 评估隐私和安全要求
- 规划部署架构和扩展策略

<strong>模型评估</strong>
- 使用 Foundry Local 测试适用于用例的开源模型
- 根据自定义模型要求评估 Windows AI API
- 评估模型大小、准确度和推理速度之间的权衡
- 使用选定模型对集成方案进行原型设计

### 阶段 3：应用程序开发

<strong>核心集成</strong>
- 集成 Windows AI API，并妥善处理错误
- 设计能够适应 AI 处理工作流的用户界面
- 为模型推理实现缓存和优化策略
- 添加遥测和监控，以跟踪 AI 操作性能

<strong>测试与验证</strong>
- 在不同 Windows 硬件配置上测试应用程序
- 在各种负载条件下验证性能指标
- 为 AI 功能实现可靠性的自动化测试
- 针对 AI 增强功能开展用户体验测试

### 阶段 4：优化和部署

<strong>性能优化</strong>
- 分析应用程序在目标硬件配置上的性能
- 优化内存使用和模型加载策略
- 根据可用硬件能力实现自适应行为
- 针对不同性能场景微调用户体验

<strong>生产部署</strong>
- 将应用程序与适当的 AI 模型依赖项一起打包
- 为模型和应用程序逻辑实现更新机制
- 为生产环境配置监控和分析
- 规划面向企业和消费者部署的发布策略

## 实际实施示例

### 示例 1：智能文档处理应用程序

构建一个使用多种 AI 功能处理文档的 Windows 应用程序：

**使用的技术:**
- 使用 Phi Silica 进行文档摘要和问答
- 使用 OCR API 从扫描文档中提取文本
- 使用图像描述 API 分析图表和示意图
- 使用自定义 ONNX 模型进行文档分类

**实施方法:**
- 设计可插拔 AI 组件的模块化架构
- 为大型文档批次实现异步处理
- 为长时间运行的操作添加进度指示和取消支持
- 为敏感文档处理提供离线功能

### 示例 2：零售库存管理系统

为零售应用创建 AI 驱动的库存系统：

**使用的技术:**
- 使用图像分割识别产品
- 使用自定义视觉模型进行品牌和类别分类
- 通过 Foundry Local 部署专用零售语言模型
- 与现有 POS 和库存系统集成

**实施方法:**
- 构建摄像头集成，实现实时产品扫描
- 实现条码和视觉产品识别
- 使用本地语言模型添加自然语言库存查询
- 为多门店部署设计可扩展架构

### 示例 3：医疗文档助手

开发一款保护隐私的医疗文档工具：

**使用的技术:**
- 使用 Phi Silica 生成医疗记录并支持临床决策
- 使用 OCR 将手写医疗记录数字化
- 通过 Windows ML 部署自定义医疗语言模型
- 使用本地向量存储检索医学知识

**实施方法:**
- 确保完全离线运行，以保护患者隐私
- 实现医学术语验证和建议
- 添加审计日志以满足法规合规要求
- 设计与现有电子健康记录系统的集成

## 性能优化策略

### 硬件感知型开发

**NPU 优化**
- 设计应用程序以利用 Copilot+ PC 上的 NPU 能力
- 实现平稳回退到 GPU/在没有 NPU 的设备上回退到 CPU
- 针对 NPU 专用加速优化模型格式
- 监控 NPU 使用率和热特性

<strong>内存管理</strong>
- 实现高效的模型加载和缓存策略
- 对大型模型使用内存映射以缩短启动时间
- 为资源受限设备设计节省内存的应用程序
- 通过模型量化优化内存

<strong>电池效率</strong>
- 优化 AI 操作以尽量降低功耗
- 根据电池状态实现自适应处理
- 为持续运行的 AI 操作设计高效的后台处理
- 使用功耗分析工具优化能源使用

### 可扩展性注意事项

<strong>多线程</strong>
- 设计线程安全的 AI 操作，以支持并发处理
- 实现可用核心之间的高效工作分配
- 使用 async/await 模式实现非阻塞 AI 操作
- 针对不同硬件配置规划线程池优化

<strong>缓存策略</strong>
- 为频繁使用的 AI 操作实现智能缓存
- 为模型更新设计缓存失效策略
- 对开销较大的预处理操作使用持久缓存
- 为多用户场景实现分布式缓存

## 安全和隐私最佳实践

### 数据保护

<strong>本地处理</strong>
- 确保敏感数据绝不离开本地设备
- 为 AI 模型和临时数据实现安全存储
- 使用 Windows 安全功能实现应用程序沙盒
- 对存储的模型和中间处理结果进行加密

<strong>模型安全</strong>
- 在加载和执行前验证模型完整性
- 实现安全的模型更新机制
- 使用经过签名的模型以防篡改
- 对模型文件和配置应用访问控制

### 合规性注意事项

<strong>法规合规</strong>
- 设计应用程序以满足 GDPR、HIPAA 及其他法规要求
- 为 AI 决策过程实现审计日志
- 为 AI 生成的结果提供透明度功能
- 允许用户控制 AI 数据处理

<strong>企业安全</strong>
- 与 Windows 企业安全策略集成
- 支持通过企业管理工具进行托管部署
- 为 AI 功能实现基于角色的访问控制
- 为 AI 功能提供管理控制

## 故障排除和调试

### 常见开发难题

<strong>构建配置问题</strong>
- 确保 Windows AI API 示例使用 ARM64 平台配置
- 验证 Windows App SDK 版本兼容性 (需要 1.8.1+)
- 检查包标识是否已正确配置 (Windows AI API 所必需)
- 验证构建工具是否支持目标框架版本

<strong>模型加载问题</strong>
- 验证 ONNX 模型与 Windows ML 的兼容性
- 检查模型文件完整性和格式要求
- 验证特定模型的硬件能力要求
- 调试模型加载期间的内存分配问题
- 确保已注册硬件加速的执行提供程序

<strong>部署模式注意事项</strong>
- <strong>独立模式</strong>: 完全支持，但部署体积较大
- <strong>依赖框架的模式</strong>: 占用空间较小，但需要共享运行时
- <strong>未打包应用程序</strong>: Windows AI API 不再支持
- 使用 `dotnet run -p:Platform=ARM64 -p:SelfContained=true` 进行独立 ARM64 部署

<strong>性能问题</strong>
- 分析应用程序在不同硬件配置下的性能
- 找出 AI 处理管道中的瓶颈
- 优化数据预处理和后处理操作
- 实现性能监控和警报

<strong>集成困难</strong>
- 通过妥善处理错误来调试 API 集成问题
- 验证输入数据格式和预处理要求
- 全面测试边缘案例和错误条件
- 实现全面的日志记录，以便调试生产问题

### 调试工具和技术

**Visual Studio 集成**
- 使用 AI Toolkit 调试器分析模型执行
- 为 AI 操作实现性能分析
- 通过妥善处理异常来调试异步 AI 操作
- 使用内存分析工具进行优化

**Windows AI Foundry 工具**
- 使用 Foundry Local CLI 测试和验证模型
- 使用 Windows AI API 测试工具验证集成
- 为 AI 操作监控实现自定义日志记录
- 创建 AI 功能可靠性的自动化测试

## 让应用程序面向未来

### 新兴技术

<strong>新一代硬件</strong>
- 设计应用程序以利用未来的 NPU 能力
- 为模型规模和复杂度的提升做好规划
- 实现能够适应不断演进的硬件的架构
- 考虑采用量子计算就绪算法，以确保未来兼容性

**高级 AI 功能**
- 为更多数据类型的多模态 AI 集成做好准备
- 规划多设备之间的实时协作式 AI
- 设计联邦学习功能
- 考虑边缘与云混合智能架构

### 持续学习和适应

<strong>模型更新</strong>
- 实现无缝的模型更新机制
- 设计应用程序以适应不断增强的模型能力
- 规划与现有模型的向后兼容性
- 实现 A/B 测试以评估模型性能

<strong>功能演进</strong>
- 设计可容纳新 AI 功能的模块化架构
- 规划集成新兴 Windows AI API
- 实现功能标志，以逐步推出功能
- 设计能够适应增强型 AI 功能的用户界面

## 结论

Windows Edge AI 开发代表着强大的 AI 能力与稳健、安全且可扩展的 Windows 平台的融合。通过掌握 Windows AI Foundry 生态系统，开发人员可以创建智能应用程序，在提供卓越用户体验的同时，保持最高水平的隐私、安全性和性能。

Windows AI API、Foundry Local 和 Windows ML 的组合，为构建新一代智能 Windows 应用程序提供了无与伦比的基础。随着 AI 不断发展，Windows 平台可确保您的应用程序能够随着新兴技术扩展，同时在多样化的 Windows 硬件生态系统中保持兼容性和性能。

无论您是在构建消费者应用程序、企业解决方案还是专业行业工具，Windows Edge AI 开发都能助您打造智能、响应迅速且深度集成的体验，充分发挥现代 Windows 设备的潜力。

## 其他资源

### 文档和学习资源
- [Windows AI Foundry 文档](https://learn.microsoft.com/windows/ai/)
- [Windows AI API 参考](https://learn.microsoft.com/windows/ai/apis/)
- [开始使用 Windows AI API 构建应用](https://learn.microsoft.com/windows/ai/apis/model-setup)
- [Foundry Local 入门](https://learn.microsoft.com/windows/ai/foundry-local/get-started/)
- [Windows ML 概述](https://learn.microsoft.com/windows/ai/new-windows-ml/overview/)
- [Windows App SDK 系统要求](https://docs.microsoft.com/windows/apps/windows-app-sdk/system-requirements)
- [Windows App SDK 开发环境设置](https://docs.microsoft.com/windows/apps/windows-app-sdk/set-up-your-development-environment)
- 

### 示例存储库和代码
- [Windows App SDK Samples - Windows AI Foundry](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsAIFoundry)
- [Windows App SDK Samples - Windows ML](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML)
- [ONNX Runtime 推理示例](https://github.com/microsoft/onnxruntime-inference-examples)
- [Windows App SDK Samples 存储库](https://github.com/microsoft/WindowsAppSDK-Samples)

### 开发工具
- [Visual Studio Code 的 AI Toolkit](https://learn.microsoft.com/windows/ai/toolkit/)
- [AI Dev Gallery](https://learn.microsoft.com/windows/ai/ai-dev-gallery/)
- [Windows AI 示例](https://learn.microsoft.com/windows/ai/samples/)
- [模型转换工具](https://code.visualstudio.com/docs/intelligentapps/modelconversion)

### 技术支持
- [Windows ML 文档](https://learn.microsoft.com/windows/ai/new-windows-ml/overview)
- [ONNX Runtime 文档](https://onnxruntime.ai/docs/)
- [Windows App SDK 文档](https://docs.microsoft.com/windows/apps/windows-app-sdk/)
- [报告问题 - Windows App SDK Samples](https://github.com/microsoft/WindowsAppSDK-Samples/issues)

### 社区和支持
- [Windows 开发者社区](https://developer.microsoft.com/en-us/windows/)
- [Windows AI Foundry 博客](https://blogs.windows.com/windowsdeveloper/)
- [Microsoft Learn AI 培训](https://learn.microsoft.com/training/browse/?products=windows&subjects=artificial-intelligence)

---

*本指南旨在随着 Windows AI 生态系统的快速发展而不断更新。定期更新可确保内容与最新的平台功能和开发最佳实践保持一致.*

[08. Microsoft Foundry Local 实战 - 完整开发者工具包](../Module08/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->