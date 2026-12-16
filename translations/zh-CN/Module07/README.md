# 第 07 章：EdgeAI 示例

边缘 AI 将人工智能与边缘计算融合，使设备无需依赖云端连接即可直接进行智能处理。本章将介绍五种在不同平台和框架上实现的 EdgeAI 方案，展示在边缘端运行 AI 模型的灵活性与强大能力。

## 1. NVIDIA Jetson Orin Nano 上的 EdgeAI

NVIDIA Jetson Orin Nano 在普及型边缘 AI 计算领域实现了突破，以信用卡大小的紧凑外形提供高达 67 TOPS 的 AI 性能。这款强大的边缘 AI 平台让业余爱好者、学生和专业开发者都能轻松开展生成式 AI 开发。

### 主要特性
- 提供高达 67 TOPS 的 AI 性能，较上一代提升 1.7 倍
- 配备 1024 个 CUDA 核心和多达 32 个 Tensor 核心，用于 AI 处理
- 6 核 Arm Cortex-A78AE v8.2 64 位 CPU，最高频率为 1.5 GHz
- 售价仅为 $249，为开发者、学生和创客提供最实惠、最易上手的平台

### 应用场景
Jetson Orin Nano 擅长运行现代生成式 AI 模型，包括视觉 Transformer、大语言模型和视觉语言模型。它专为 GenAI 用例设计，现在可以在掌上设备上运行多个 LLM。常见用例包括 AI 驱动的机器人、智能无人机、智能摄像头和自主边缘设备。

<strong>了解详情</strong>: [NVIDIA 的 Jetson Orin Nano 超级计算机：EdgeAI 的下一个重大突破](https://medium.com/data-science-in-your-pocket/nvidias-jetson-orin-nano-supercomputer-the-next-big-thing-in-edgeai-e9eff687ae62)

## 2. 使用 .NET MAUI 和 ONNX Runtime GenAI 在移动应用中实现 EdgeAI

此解决方案展示了如何将生成式 AI 和大语言模型 (LLM) 集成到使用 .NET MAUI 构建的跨平台移动应用中 (多平台应用 UI) 以及 ONNX Runtime GenAI。此方法使 .NET 开发者能够构建复杂的 AI 驱动型移动应用，并使其原生运行于 Android 和 iOS 设备上。

### 主要特性
- 基于 .NET MAUI 框架构建，只需一套代码即可支持 Android 和 iOS 应用
- 集成 ONNX Runtime GenAI，可直接在移动设备上运行生成式 AI 模型
- 支持针对移动设备优化的各种硬件加速器，包括 CPU、GPU 和专用移动 AI 处理器
- 通过 ONNX Runtime 提供平台专属优化，例如 iOS 上的 CoreML 和 Android 上的 NNAPI
- 实现完整的生成式 AI 循环，包括预处理和后处理、推理、logits 处理、搜索与采样，以及 KV 缓存管理

### 开发优势
.NET MAUI 方法使开发者能够利用现有的 C# 和 .NET 技能来构建跨平台 AI 应用。ONNX Runtime GenAI 框架支持多种模型架构，包括 Llama、Mistral、Phi、Gemma 等。经过优化的 ARM64 内核可加速 INT4 量化矩阵乘法，确保在移动硬件上高效运行，同时保留熟悉的 .NET 开发体验。

### 用例
此解决方案非常适合希望使用 .NET 技术构建 AI 驱动型移动应用的开发者，应用类型包括智能聊天机器人、图像识别应用、语言翻译工具和个性化推荐系统。这些应用完全在设备端运行，从而增强隐私保护并支持离线使用。

<strong>了解详情</strong>: [.NET MAUI ONNX Runtime GenAI 示例](https://github.com/microsoft/onnxruntime-genai/tree/jialli/genny-maui/examples/csharp/GennyMaui)

## 3. 使用小型语言模型引擎在 Azure 中实现 EdgeAI

Microsoft 基于 Azure 的 EdgeAI 解决方案专注于在云边混合环境中高效部署小型语言模型 (SLM) 。此方法弥合了云规模 AI 服务与边缘部署需求之间的差距。

### 架构优势
- 与 Azure AI 服务无缝集成
- 在设备端和云端运行 SLM/、LLM 及多模态模型，并使用 ONNX Runtime
- 针对企业级部署进行优化
- 支持持续更新和管理模型

### 用例
Azure EdgeAI 实现方案擅长需要企业级 AI 部署和云端管理能力的场景，包括智能文档处理、实时分析，以及充分利用云计算和边缘计算资源的混合 AI 工作流。

<strong>了解详情</strong>: [Azure EdgeAI SLM 引擎](https://github.com/microsoft/onnxruntime-genai/tree/main/examples/slm_engine)

## [4. 使用 Windows ML 实现 EdgeAI](./windowdeveloper.md)

Windows ML 是 Microsoft 推出的前沿运行时，针对高性能设备端模型推理和简化部署进行了优化，是 Windows AI Foundry 的基础。该平台使开发者能够创建 AI 驱动型 Windows 应用，充分利用 PC 硬件的全部能力。

### 平台功能
- 适用于运行 24H2 版本的所有 Windows 11 PC (版本 26100) 或更高版本
- 适用于所有 x64 和 ARM64 PC 硬件，即使 PC 没有 NPU 或 GPU 也能运行
- 开发者可以使用自己的模型，并在 AMD、Intel、NVIDIA 和 Qualcomm 等芯片合作伙伴的生态系统中高效部署，覆盖 CPU、GPU 和 NPU
- 借助基础设施 API，开发者无需为适配不同芯片而创建多个应用版本

### 开发者优势
Windows ML 对硬件和执行提供程序进行了抽象，因此你可以专注于编写代码。此外，Windows ML 会自动更新，以支持最新推出的 NPU、GPU 和 CPU。该平台为多样化的 Windows 硬件生态系统提供统一的 AI 开发框架。

<strong>了解详情</strong>: 
- [Windows ML 概述](https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/overview)
- [Windows EdgeAI 开发指南](./windowdeveloper.md) - Windows Edge AI 开发综合指南

## [5. 使用 Foundry Local 应用实现 EdgeAI](./foundrylocal.md)

Foundry Local 使 Windows 和 Mac 开发者能够使用 .NET 和本地资源构建检索增强生成 (RAG) 应用，将本地语言模型与语义搜索功能相结合。此方法提供以隐私保护为核心的 AI 解决方案，并完全依托本地基础设施运行。

### 技术架构
- 结合 Phi 语言模型、本地嵌入和 Semantic Kernel，构建 RAG 场景
- 将嵌入表示为向量 (数组) 其中的浮点值用于表示内容及其语义含义
- Semantic Kernel 作为主要协调器，集成 Phi 和 Smart Components，构建无缝的 RAG 流水线
- 支持 SQLite 和 Qdrant 等本地向量数据库

### 实现优势
RAG（检索增强生成）说白了就是“查找一些内容并将其放入提示词中”。这种本地实现方案在保障数据隐私的同时，可基于自定义知识库提供智能回答。对于需要数据主权和离线运行能力的企业场景，此方法尤其有价值。

<strong>了解详情</strong>: 
- [Foundry Local](./foundrylocal.md)
- [Foundry Local RAG 示例](https://github.com/microsoft/Foundry-Local/tree/main/samples/dotNET/rag)

### Windows Foundry Local

Microsoft Foundry Local 提供由 ONNX Runtime 驱动、兼容 OpenAI 的 REST 服务器，可在 Windows 上本地运行模型。以下是经过验证的简要说明；完整信息请参阅官方文档。

- 快速入门： https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- 架构： https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- CLI 参考： https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- 本仓库中的完整 Windows 指南： [foundrylocal.md](./foundrylocal.md)

在 Windows 上安装或升级 (cmd.exe):
```cmd
winget install Microsoft.FoundryLocal
winget upgrade --id Microsoft.FoundryLocal
foundry --version
```

浏览 CLI 分类：
```cmd
foundry model --help
foundry server --help
foundry cache --help
```

运行模型并查找动态终结点：
```cmd
foundry run qwen3-0.6b
foundry server status
```

在 Windows Foundry Local v2.5.0 示例中， `qwen3-0.6b` 是 CLI 别名。模型和变体是否可用可能取决于目标设备；有关目录的详细信息，请参阅 [Foundry Local 指南](./foundrylocal.md) 。

快速 REST 检查以列出模型 (将 PORT 替换为 status 中显示的端口):
```cmd
curl -s http://localhost:PORT/v1/models
```

提示：
- SDK 集成： https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- 使用自有模型 (编译): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## Windows EdgeAI 开发资源

我们为专门面向 Windows 平台的开发者编写了一份全面指南，涵盖完整的 Windows EdgeAI 生态系统。该资源详细介绍了 Windows AI Foundry，包括其 API、工具以及在 Windows 上进行 EdgeAI 开发的最佳实践。

### Windows AI Foundry 平台
Windows AI Foundry 平台提供一套全面的工具和 API，专为在 Windows 设备上进行 Edge AI 开发而设计。其中包括对 NPU 加速硬件的专门支持、Windows ML 集成以及平台专属优化技术。

<strong>综合指南</strong>: [Windows EdgeAI 开发指南](./windowdeveloper.md)

本指南涵盖：
- Windows AI Foundry 平台概述及其组件
- 用于在 NPU 硬件上高效推理的 Phi Silica API
- 用于图像处理和 OCR 的计算机视觉 API
- Windows ML 运行时集成与优化
- 用于本地开发和测试的 Foundry Local CLI
- 面向 Windows 设备的硬件优化策略
- 实际实现示例和最佳实践

### [用于 Edge AI 开发的 AI Toolkit](./aitoolkit.md)
对于使用 Visual Studio Code 的开发者，AI Toolkit 扩展提供了全面的开发环境，专为构建、测试和部署 Edge AI 应用而设计。该工具包简化了 VS Code 中完整的 Edge AI 开发工作流。

<strong>开发指南</strong>: [用于 Edge AI 开发的 AI Toolkit](./aitoolkit.md)

AI Toolkit 指南涵盖：
- 用于边缘部署的模型发现与选择
- 本地测试与优化工作流
- 用于边缘模型的 ONNX 和 Ollama 集成
- 模型转换与量化技术
- 面向边缘场景的代理开发
- 性能评估与监控
- 部署准备与最佳实践

## 结论

这五种 EdgeAI 实现方案展示了当今边缘 AI 解决方案的成熟度和多样性。从 Jetson Orin Nano 等硬件加速边缘设备，到 ONNX Runtime GenAI 和 Windows ML 等软件框架，开发者如今拥有前所未有的选择，可以在边缘部署智能应用。 

这些平台的共同特点是让 AI 能力更加普及，使不同技能水平的开发者能够在各种用例中使用复杂的机器学习技术。无论是构建移动应用、桌面软件还是嵌入式系统，这些 EdgeAI 解决方案都为新一代智能应用奠定了基础，使其能够在边缘高效运行并保护隐私。

每个平台都有独特优势：Jetson Orin Nano 适用于硬件加速边缘计算；ONNX Runtime GenAI 适用于跨平台移动开发；Azure EdgeAI 适用于企业级云边集成；Windows ML 适用于原生 Windows 应用；Foundry Local 适用于注重隐私的 RAG 实现。它们共同构成了全面的 EdgeAI 开发生态系统。

[下一步：AI Toolkit](aitoolkit.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->