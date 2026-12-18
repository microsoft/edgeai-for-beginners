# Chapter 07 : EdgeAI Samples

Edge AI na when artificial intelligence join edge computing, so e fit process things smartly straight for device without depending on cloud connection. This chapter go look five different EdgeAI implementations across different platforms and frameworks, to show how flexible and powerful e be to run AI models for edge.

## 1. EdgeAI for NVIDIA Jetson Orin Nano

NVIDIA Jetson Orin Nano na big breakthrough for easy-to-access edge AI computing. E fit deliver up to 67 TOPS of AI performance for small size wey be like credit card. This powerful edge AI platform make generative AI development open to hobbyists, students, and professional developers.

### Main Features
- E fit deliver up to 67 TOPS of AI performance—1.7X better pass the one wey come before am
- 1024 CUDA cores and up to 32 Tensor Cores for AI processing
- 6-core Arm Cortex-A78AE v8.2 64-bit CPU wey maximum frequency na 1.5 GHz
- E cost just $249, so developers, students, and makers fit use the most affordable and easy-to-access platform

### Where Dem Fit Use Am
Jetson Orin Nano dey very good to run modern generative AI models, including vision transformers, large language models, and vision-language models. Dem design am specially for GenAI use cases, and now you fit run some LLMs for device wey you fit hold for palm. Some popular uses na AI-powered robotics, smart drones, intelligent cameras, and autonomous edge devices.

**Learn More**: [NVIDIA's Jetson Orin Nano SuperComputer: The Next Big Thing for EdgeAI](https://medium.com/data-science-in-your-pocket/nvidias-jetson-orin-nano-supercomputer-the-next-big-thing-in-edgeai-e9eff687ae62)

## 2. EdgeAI for Mobile Apps wit .NET MAUI and ONNX Runtime GenAI

This solution show how to add Generative AI and Large Language Models (LLMs) inside mobile apps wey fit work across platforms, using .NET MAUI (Multi-platform App UI) and ONNX Runtime GenAI. This method help .NET developers build advanced mobile apps wey AI power, and wey fit run natively for Android and iOS devices.

### Main Features
- Dem build am on .NET MAUI framework, wey provide one codebase for both Android and iOS apps
- ONNX Runtime GenAI integration make e possible to run generative AI models straight for mobile devices
- E support different hardware accelerators wey dem tailor for mobile devices, including CPU, GPU, and special mobile AI processors
- Platform-specific optimizations like CoreML for iOS and NNAPI for Android through ONNX Runtime
- E implement the complete generative AI cycle, including pre and post processing, inference, logits processing, search and sampling, and KV cache management

### Benefits for Development
The .NET MAUI method allow developers to use the C# and .NET skills wey dem already get as dem dey build AI apps wey fit work across platforms. The ONNX Runtime GenAI framework support many model architectures, including Llama, Mistral, Phi, Gemma, and plenty others. Optimized ARM64 kernels speed up INT4 quantized matrix multiplication, so e fit perform well for mobile hardware while developers still enjoy the .NET development experience wey dem sabi.

### Where Dem Fit Use Am
This solution good for developers wey wan build mobile apps wey AI power, using .NET technologies. Examples include intelligent chatbots, image recognition apps, language translation tools, and personalized recommendation systems wey run completely for the device, to improve privacy and work offline.

**Learn More**: [.NET MAUI ONNX Runtime GenAI Example](https://github.com/microsoft/onnxruntime-genai/tree/jialli/genny-maui/examples/csharp/GennyMaui)

## 3. EdgeAI for Azure wit Small Language Models Engine

Microsoft Azure-based EdgeAI solution focus on how to deploy Small Language Models (SLMs) well for cloud-edge hybrid environments. This method connect the gap between AI services wey work at cloud scale and the needs of edge deployment.

### Architecture Advantages
- E connect smoothly wit Azure AI services
- Run SLMs/LLMs and multi-modal models for device and cloud wit ONNX Runtime
- Dem optimize am for enterprise-scale deployment
- E support continuous model updates and management

### Where Dem Fit Use Am
The Azure EdgeAI implementation dey work well for situations wey need AI deployment at enterprise level, together wit cloud management capabilities. This include intelligent document processing, real-time analytics, and hybrid AI workflows wey use both cloud and edge computing resources.

**Learn More**: [Azure EdgeAI SLM Engine](https://github.com/microsoft/onnxruntime-genai/tree/main/examples/slm_engine)

## [4. EdgeAI wit Windows ML](./windowdeveloper.md)

Windows ML na Microsoft latest runtime, wey dem optimize for fast on-device model inference and easy deployment. E serve as the foundation for Windows AI Foundry. This platform help developers create Windows apps wey AI power and wey fit use the full range of PC hardware.

### Platform Capabilities
- E work for all Windows 11 PCs wey dey run version 24H2 (build 26100) or higher
- E work for all x64 and ARM64 PC hardware, even PCs wey no get NPUs or GPUs
- E allow developers bring their own models and deploy dem well across the silicon partner ecosystem, including AMD, Intel, NVIDIA, and Qualcomm, for CPU, GPU, and NPU
- As dem dey use infrastructure APIs, developers no need create different builds of their app to support different silicon

### Benefits for Developers
Windows ML hide the hardware and execution providers from you, so you fit focus on writing your code. Plus, Windows ML dey update by itself to support the latest NPUs, GPUs, and CPUs as dem dey come out. The platform provide one framework for AI development across the different Windows hardware ecosystem.

**Learn More**: 
- [Windows ML Overview](https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/overview)
- [Windows EdgeAI Development Guide](./windowdeveloper.md) - Complete guide for Windows Edge AI development

## [5. EdgeAI wit Foundry Local Apps](./foundrylocal.md)

Foundry Local help Windows and Mac developers build Retrieval Augmented Generation (RAG) apps using local resources for .NET. E combine local language models wit semantic search capabilities. This method provide AI solutions wey put privacy first and dey work completely on local infrastructure.

### Technical Architecture
- E combine Phi language model, Local Embeddings, and Semantic Kernel to create RAG scenario
- E use embeddings as vector (arrays) wey be floating-point values wey represent content and the meaning wey e get
- Semantic Kernel dey act as the main orchestrator, e join Phi and Smart Components to create RAG pipeline wey flow well
- E support local vector databases, including SQLite and Qdrant

### Benefits of Implementation
RAG, or Retrieval Augmented Generation, na just big-big way to talk say “look for some information and put am inside the prompt”. This local implementation protect data privacy and still provide smart answers wey custom knowledge bases support. This method dey especially useful for enterprise situations wey need control over data and ability to work offline.

**Learn More**: 
- [Foundry Local](./foundrylocal.md)
- [Foundry Local RAG Samples](https://github.com/microsoft/Foundry-Local/tree/main/samples/dotNET/rag)

### Windows Foundry Local

Microsoft Foundry Local provide OpenAI-compatible REST server wey ONNX Runtime power, so e fit run models locally for Windows. Below na quick summary wey dem check say e correct; check official docs for full details.

- Start here: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- Architecture: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- CLI reference: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- Full Windows guide for this repo: [foundrylocal.md](./foundrylocal.md)

Install or upgrade for Windows (cmd.exe):
```cmd
winget install Microsoft.FoundryLocal
winget upgrade --id Microsoft.FoundryLocal
foundry --version
```

Check CLI categories:
```cmd
foundry model --help
foundry server --help
foundry cache --help
```

Run model and find the dynamic endpoint:
```cmd
foundry run qwen3-0.6b
foundry server status
```

For the Windows Foundry Local v2.5.0 example, `qwen3-0.6b` na the CLI alias. The model and variant wey dey available fit depend on the target device; check the [Foundry Local guide](./foundrylocal.md) to see catalog details.

Quick REST check to list models (change PORT from status):
```cmd
curl -s http://localhost:PORT/v1/models
```

Tips:
- SDK integration: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- Bring your own model (compile): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## Windows EdgeAI Development Resources

We don create complete guide for developers wey dey target Windows platform specially. The guide cover the whole Windows EdgeAI ecosystem. E give detailed information about Windows AI Foundry, including APIs, tools, and best practices for EdgeAI development for Windows.

### Windows AI Foundry Platform
Windows AI Foundry platform provide complete set of tools and APIs wey dem design specially for Edge AI development for Windows devices. This include special support for NPU-accelerated hardware, Windows ML integration, and optimization techniques wey fit Windows platform.

**Complete Guide**: [Windows EdgeAI Development Guide](./windowdeveloper.md)

This guide cover:
- Overview and parts of Windows AI Foundry platform
- Phi Silica API for efficient inference on NPU hardware
- Computer Vision APIs for image processing and OCR
- Windows ML runtime integration and optimization
- Foundry Local CLI for local development and testing
- Hardware optimization strategies for Windows devices
- Practical implementation examples and best practices

### [AI Toolkit for Edge AI Development](./aitoolkit.md)
For developers wey dey use Visual Studio Code, the AI Toolkit extension provide complete development environment wey dem design specially to build, test, and deploy Edge AI apps. This toolkit make the whole Edge AI development workflow inside VS Code easier.

**Development Guide**: [AI Toolkit for Edge AI Development](./aitoolkit.md)

The AI Toolkit guide cover:
- How to find and choose models for edge deployment
- Local testing and optimization workflows
- ONNX and Ollama integration for edge models
- Model conversion and quantization techniques
- Agent development for edge situations
- Performance evaluation and monitoring
- Deployment preparation and best practices

## Conclusion

These five EdgeAI implementations show say edge AI solutions wey dey available today don mature and come in different forms. From hardware-accelerated edge devices like Jetson Orin Nano to software frameworks like ONNX Runtime GenAI and Windows ML, developers get more options than before to deploy intelligent apps for edge. 

The thing wey all these platforms get in common na say dem dey make AI capabilities available to more people, so developers wey get different skill levels and use cases fit access advanced machine learning. Whether na mobile apps, desktop software, or embedded systems you dey build, these EdgeAI solutions provide the foundation for the next generation of intelligent apps wey fit work well and protect privacy for edge.

Each platform get im own advantages: Jetson Orin Nano for hardware-accelerated edge computing, ONNX Runtime GenAI for mobile development across platforms, Azure EdgeAI for enterprise cloud-edge integration, Windows ML for Windows-native apps, and Foundry Local for RAG implementations wey put privacy first. Together, dem form complete ecosystem for EdgeAI development.

[Next AI Toolkit](aitoolkit.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->