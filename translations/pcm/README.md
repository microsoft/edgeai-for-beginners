# EdgeAI for Beginners 


![Image wey show course cover](../../translated_images/pcm/cover.eb18d1b9605d754b.webp)

[![People wey contribute to GitHub](https://img.shields.io/github/contributors/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/graphs/contributors)
[![GitHub issues](https://img.shields.io/github/issues/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/issues)
[![GitHub pull requests](https://img.shields.io/github/issues-pr/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/pulls)
[![We dey welcome pull requests](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)

[![GitHub forks](https://img.shields.io/github/forks/microsoft/edgeai-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/edgeai-for-beginners/fork)


[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Follow dis steps to start using dese resources:

1. **Fork di Repository**: Click [![GitHub forks](https://img.shields.io/github/forks/microsoft/edgeai-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/edgeai-for-beginners/fork)
2. **Clone di Repository**:   `git clone https://github.com/microsoft/edgeai-for-beginners.git`
3. [**Join di Azure AI Foundry Discord make you meet experts and other developers**](https://discord.com/invite/ByRwuEEgH4)


### 🌐 Support for Plenty Languages

#### Translations wey [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabic](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgarian](../bg/README.md) | [Burmese (Myanmar)](../my/README.md) | [Chinese (Simplified)](../zh-CN/README.md) | [Chinese (Traditional, Hong Kong)](../zh-HK/README.md) | [Chinese (Traditional, Macau)](../zh-MO/README.md) | [Chinese (Traditional, Taiwan)](../zh-TW/README.md) | [Croatian](../hr/README.md) | [Czech](../cs/README.md) | [Danish](../da/README.md) | [Dutch](../nl/README.md) | [Estonian](../et/README.md) | [Finnish](../fi/README.md) | [French](../fr/README.md) | [German](../de/README.md) | [Greek](../el/README.md) | [Hebrew](../he/README.md) | [Hindi](../hi/README.md) | [Hungarian](../hu/README.md) | [Indonesian](../id/README.md) | [Italian](../it/README.md) | [Japanese](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Korean](../ko/README.md) | [Lithuanian](../lt/README.md) | [Malay](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepali](../ne/README.md) | [Nigerian Pidgin](./README.md) | [Norwegian](../no/README.md) | [Persian (Farsi)](../fa/README.md) | [Polish](../pl/README.md) | [Portuguese (Brazil)](../pt-BR/README.md) | [Portuguese (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Romanian](../ro/README.md) | [Russian](../ru/README.md) | [Serbian (Cyrillic)](../sr/README.md) | [Slovak](../sk/README.md) | [Slovenian](../sl/README.md) | [Spanish](../es/README.md) | [Swahili](../sw/README.md) | [Swedish](../sv/README.md) | [Tagalog (Filipino)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Turkish](../tr/README.md) | [Ukrainian](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamese](../vi/README.md)

> **You prefer make you Clone am for Your Computer??**
>
> Dis repository get more than 50 language translations, and e dey make download size big well-well. To clone am without translations, use sparse checkout:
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
> Dis one go give you everything wey you need to complete di course, and download go faster well-well.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

**If you want make dem support more translation languages, dem list am [here](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md)**
## Introduction

Welcome to **EdgeAI for Beginners** — your complete journey into di transformative world of Edge Artificial Intelligence. Dis course connect powerful AI abilities with practical, real-world deployment for edge devices, so you fit use AI potential directly where dem dey generate data and where dem need make decisions.

### Wetin You Go Learn

Dis course go carry you from basic concepts reach implementations wey ready for production, and cover:
- **Small Language Models (SLMs)** wey dem optimize to deploy for edge devices
- **Hardware-aware optimization** across different platforms
- **Real-time inference** wey fit protect privacy
- **Production deployment** strategies for enterprise applications

### Why EdgeAI Matter

Edge AI na new way of doing things wey dey solve important challenges for today:
- **Privacy & Security**: Process sensitive data for local device without exposing am to cloud
- **Real-time Performance**: Remove network delay for applications wey need quick response
- **Cost Efficiency**: Reduce bandwidth and cloud computing costs
- **Resilient Operations**: Make things continue to work when network no dey
- **Regulatory Compliance**: Meet requirements for where data suppose stay

### Edge AI

Edge AI mean to run AI algorithms and language models locally for hardware, near where dem generate data, without depending on cloud resources to do inference. E dey reduce delay, improve privacy, and make real-time decision-making possible.

### Main Principles:
- **Inference for device**: AI models dey run for edge devices (phones, routers, microcontrollers, industrial PCs)
- **Ability to work offline**: E dey work without steady internet connection
- **Low latency**: Quick responses wey fit real-time systems
- **Data sovereignty**: E dey keep sensitive data for local device, wey dey improve security and compliance

### Small Language Models (SLMs)

SLMs like Phi-4, Mistral-7B, and Gemma na optimized versions of bigger LLMs—we train or distill dem for:
- **Smaller memory size**: Make good use of small memory for edge devices
- **Lower computing need**: Dem optimize am for CPU and edge GPU performance
- **Faster startup time**: Quick initialization so applications fit respond fast

Dem make powerful NLP abilities possible while meeting di limits of:
- **Embedded systems**: IoT devices and industrial controllers
- **Mobile devices**: Smartphones and tablets wey fit work offline
- **IoT Devices**: Sensors and smart devices wey get small resources
- **Edge servers**: Local processing units wey get small GPU resources
- **Personal Computers**: Desktop and laptop deployment situations

## Course Modules & Navigation

| Module | Topic | Main Area | Important Content | Level | Duration |
|--------|-------|------------|-------------|--------|----------|
| [📖 00 ](./introduction.md) | [Introduction to EdgeAI](./introduction.md) | Foundation & Context | EdgeAI overview • Industry applications • SLM introduction • Learning objectives | Beginner | 1–2 hours |
| [📚 01](../../Module01) | [EdgeAI Fundamentals](./Module01/README.md) | Comparison between Cloud AI and Edge AI | EdgeAI fundamentals • Real-world case studies • Implementation guide • Edge deployment | Beginner | 3–4 hours |
| [🧠 02](../../Module02) | [SLM Model Foundations](./Module02/README.md) | Model families & architecture | Phi family • Qwen family • Gemma family • BitNET • μModel • Phi-Silica | Beginner | 4–5 hours |
| [🚀 03](../../Module03) | [SLM Deployment Practice](./Module03/README.md) | Local & cloud deployment | Advanced learning • Local environment • Cloud deployment | Intermediate | 4–5 hours |
| [⚙️ 04](../../Module04) | [Model Optimization Toolkit](./Module04/README.md) | Optimization across platforms | Introduction • Llama.cpp • Microsoft Olive • OpenVINO • Apple MLX • Workflow synthesis | Intermediate | 5–6 hours |
| [🔧 05](../../Module05) | [SLMOps Production](./Module05/README.md) | Production operations | SLMOps introduction • Model distillation • Fine-tuning • Production deployment | Advanced | 5–6 hours |
| [🤖 06](../../Module06) | [AI Agents & Function Calling](./Module06/README.md) | Agent frameworks & MCP | Agent introduction • Function calling • Model Context Protocol | Advanced | 4–5 hours |
| [💻 07](../../Module07) | [Platform Implementation](./Module07/README.md) | Samples across platforms | AI Toolkit • Foundry Local • Windows development | Advanced | 3–4 hours |
| [🏭 08](../../Module08) | [Foundry Local Toolkit](./Module08/README.md) | Samples wey ready for production | Sample applications (see details below) | Expert | E go depend; see estimates for each section |

### 🏭 **Module 08: Sample Applications**

- [01: REST Chat Quickstart](./Module08/samples/01/README.md)
- [02: OpenAI SDK Integration](./Module08/samples/02/README.md)
- [03: Model Discovery & Benchmarking](./Module08/samples/03/README.md)
- [04: Chainlit RAG Application](./Module08/samples/04/README.md)
- [05: Multi-Agent Orchestration](./Module08/samples/05/README.md)
- [06: Models-as-Tools Router](./Module08/samples/06/README.md)
- [07: Direct API Client](./Module08/samples/07/README.md)
- [08: Windows 11 Chat App](./Module08/samples/08/README.md)
- [09: Advanced Multi-Agent System](./Module08/samples/09/README.md)
- [10: Foundry Tools Framework](./Module08/samples/10/README.md)

### 🎓 **Workshop: Learn by Doing**

Complete workshop materials wey you fit use hands-on, plus implementations wey ready for production:

- **[Workshop Guide](./Workshop/Readme.md)** - Complete learning goals, results, and guide to resources
- **Python Samples** (6 sessions) - Updated with best practices, error handling, and complete documentation
- **Jupyter Notebooks** (8 wey you fit interact with) - Tutorials wey dey show each step, plus benchmarks and performance monitoring
- **Session Guides** - Detailed Markdown guides for every workshop session
- **Validation Tools** - Scripts to check code quality and run smoke tests

**Wetin You Go Build:**
- Local AI chat applications wey support streaming
- RAG pipelines wey get quality evaluation (RAGAS)
- Tools to benchmark and compare plenty models
- Multi-agent orchestration systems
- Smart model routing wey dey choose based on task

### 🎙️ **Workshop for Agentic: Learn by Doing - The AI Podcast Studio**

Build AI-powered podcast production pipeline from scratch! Dis immersive workshop go teach you how to create complete multi-agent system wey dey turn ideas into professional podcast episodes.

**[🎬 Start The AI Podcast Studio Workshop](./WorkshopForAgentic/README.md)**

**Your Mission**: Launch "Future Bytes" — tech podcast wey AI agents go power completely, and na you go build dem. No cloud dependencies, no API costs — everything go run for your machine.

**Wetin Make Dis One Different:**
- **🤖 Real Multi-Agent Orchestration** - Build specialized AI agents wey go research, write, and produce audio
- **🎯 Complete Production Pipeline** - From choosing topic reach final podcast audio output
- **💻 100% Local Deployment** - E dey use Ollama and local models (Qwen-3-8B) to give you complete privacy and control
- **🎤 Text-to-Speech Integration** - Turn scripts into natural-sounding conversations wey get plenty speakers
- **✋ Workflows Wey Human Dey Check** - Approval steps dey make sure say quality dey okay while automation still dey work

**Learning Journey Wey Get Three Acts:**

| Act | Focus | Main Skills | Time |
|-----|-------|------------|----------|
| **[Act 1: Meet Your AI Assistants](./WorkshopForAgentic/md/01.BuildAIAgentWithSLM.md)** | Build your first AI agent | Tool integration • Web search • Problem-solving • Agentic reasoning | 2-3 hrs |
| **[Act 2: Assemble Your Production Team](./WorkshopForAgentic/md/02.AIAgentOrchestrationAndWorkflows.md)** | Coordinate plenty agents | Team coordination • Approval workflows • DevUI interface • Human oversight | 3-4 hrs |
| **[Act 3: Bring Your Podcast to Life](./WorkshopForAgentic/md/03.Multi-SpeakerPodcastGenerationWithVibeVoice.md)** | Generate podcast audio | Text-to-speech • Multi-speaker synthesis • Long-form audio • Full automation | 2-3 hrs |

**Technologies Wey We Use:**
- **Microsoft Agent Framework** - Arrange and coordinate plenty agents
- **Ollama** - Local AI model runtime (cloud no dey needed)
- **Qwen-3-8B** - Open-source language model wey dem optimize for agentic tasks
- **Text-to-Speech APIs** - Natural voice synthesis to generate podcast

**Hardware Support:**
- ✅ **CPU Mode** - E dey work for any modern computer (Dem recommend 8GB+ RAM)
- 🚀 **GPU Acceleration** - NVIDIA GPUs fit make inference much faster/AMD GPUs
- ⚡ **NPU Support** - Acceleration from next-generation neural processing unit

**E Good for:**
- Developers wey dey learn multi-agent AI systems
- Anybody wey get interest for AI automation and workflows
- Content creators wey dey explore AI-assisted production
- Students wey dey study practical AI orchestration patterns

**Start to Build**: [🎙️ AI Podcast Studio Workshop →](./WorkshopForAgentic/README.md)

### 📊 **Summary of Learning Path**
- **Beginner Path**: Modules 01-02, wey cover Edge AI basics and SLM model families
- **Intermediate Path**: Modules 03-04, wey cover local and cloud deployment plus model optimization
- **Advanced Path**: Modules 05-07, wey cover SLMOps, AI agents, and platform implementation
- **Expert Path**: Module 08, wey get ten Foundry Local samples

## Wetin You Go Build

### 🎯 Main Skills
- **Edge AI Architecture**: Design AI systems wey put local use first and connect to cloud
- **Model Optimization**: Quantize and compress models for edge deployment, then measure quality and performance for the target device
- **Deployment for Plenty Platforms**: Windows, mobile, embedded, and cloud-edge hybrid systems
- **Production Operations**: Monitor, scale, and maintain edge AI for production

### 🏗️ Practical Projects
- **Foundry Local Chat Apps**: Native Windows 11 application wey fit switch models
- **Multi-Agent Systems**: Coordinator wey get specialist agents for complex workflows  
- **RAG Applications**: Process local documents with vector search
- **Model Routers**: Intelligent selection between models based on task analysis
- **API Frameworks**: Clients wey ready for production, with streaming and health monitoring
- **Tools Wey Work for Plenty Platforms**: LangChain/Semantic Kernel integration patterns

### 🏢 How Industries Dey Use Am
**Manufacturing** • **Healthcare** • **Autonomous Vehicles** • **Smart Cities** • **Mobile Apps**

## Quick Start

**Learning Path Wey We Recommend** (time go depend on the modules, samples, and exercises wey you choose):

0. **📖 Introduction** ([Introduction.md](./introduction.md)): EdgeAI foundation + industry context + learning framework
1. **📚 Foundation** (Modules 01-02): EdgeAI concepts + SLM model families
2. **⚙️ Optimization** (Modules 03-04): Deployment + quantization frameworks  
3. **🚀 Production** (Modules 05-06): SLMOps + AI agents + function calling
4. **💻 Implementation** (Modules 07-08): Platform samples + Foundry Local toolkit

Every module get theory, practical exercises, and code samples wey ready for production.

## Wetin E Fit Do for Your Career

**Technical Roles**: EdgeAI Solutions Architect • ML Engineer (Edge) • IoT AI Developer • Mobile AI Developer

**Industry Sectors**: Manufacturing 4.0 • Healthcare Tech • Autonomous Systems • FinTech • Consumer Electronics

**Portfolio Projects**: Multi-agent systems • Production RAG apps • Cross-platform deployment • Performance optimization

## Repository Structure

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

## Course Highlights

✅ **Learning Wey Dey Build Small Small**: Theory → Practice → Production deployment  
✅ **Real Case Studies**: Microsoft, Japan Airlines, enterprise implementations  
✅ **Practical Samples**: 10 Foundry Local samples, 6 Workshop Python sessions, and 8 notebooks
✅ **Focus for Performance**: Measure model quality, latency, and resource use for your target device
✅ **Plenty Platforms**: Windows, mobile, embedded, cloud-edge hybrid  
✅ **Ready for Production**: Monitoring, scaling, security, compliance frameworks

📖 **[Study Guide Dey Available](STUDY_GUIDE.md)**: Learning paths wey get structure and self-assessment tools; choose activities wey go fit the time wey you get.

---

**EdgeAI na the future of how dem go deploy AI**: local-first, privacy-preserving, and efficient. Master these skills to build the next generation of intelligent applications.

## Other Courses

Our team dey create other courses! Check am out:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j for Beginners](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js for Beginners](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain for Beginners](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Agents
[![AZD for Beginners](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI for Beginners](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP for Beginners](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![AI Agents for Beginners](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Generative AI Series
[![Generative AI for Beginners](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Generative AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Generative AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Generative AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Core Learning
[![ML for Beginners](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Data Science for Beginners](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![AI for Beginners](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Cybersecurity for Beginners](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Web Dev for Beginners](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT for Beginners](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![XR Development for Beginners](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot Series
[![Copilot for AI Paired Programming](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot for C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot Adventure](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

## How to Get Help

If you get stuck or get any questions about how to build AI apps, join:

[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

If you get product feedback or notice errors as you dey build, visit:

[![Microsoft Foundry Developer Forum](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->