# Module 08: Hands-on With Microsoft Foundry Local - Complete Developer Toolkit

## Overview

[Microsoft Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) na di next generation of edge AI development, e dey give developers powerful tools to build, deploy, and scale AI applications locally while e still dey integrate smoothly with Azure AI Foundry. This module cover Foundry Local well-well, from installation reach advanced agent development.

**Key Technologies:**
- Microsoft Foundry Local CLI and SDK
- Azure AI Foundry integration
- On-device model inference
- Local model caching and optimization
- Agent-based architectures

## Learning Objectives

When you finish this module, you go fit:

- **Master Foundry Local**: Install, configure, and optimize am for Windows 11 development
- **Deploy Different Models**: Run phi, qwen, deepseek, and GPT models locally with CLI commands
- **Build Production Solutions**: Create AI applications with advanced prompt engineering and data integration
- **Use Open-Source Ecosystem**: Integrate Hugging Face models and contributions from the community
- **Develop AI Agents**: Build intelligent agents wey get grounding and orchestration capabilities
- **Use Enterprise Patterns**: Create modular, scalable AI solutions for production deployment

## Session Structure

### [1: Start With Foundry Local](./01.FoundryLocalSetup.md)
**Focus**: Installation, CLI setup, model deployment, and hardware optimization

**Main Topics**: Complete installation • CLI commands • Model caching • Hardware acceleration • Deploy multiple models

**Sample**: [REST Chat Quickstart](./samples/01/README.md) • [OpenAI SDK Integration](./samples/02/README.md) • [Model Discovery & Benchmarking](./samples/03/README.md)

**Duration**: 2-3 hours | **Level**: Beginner

---

### [2: Build AI Solutions with Azure AI Foundry](./02.AzureAIFoundryIntegration.md)
**Focus**: Advanced prompt engineering, data integration, and cloud connectivity

**Main Topics**: Prompt engineering • Data integration • Azure workflows • Performance optimization • Monitoring

**Sample**: [Chainlit RAG Application](./samples/04/README.md)

**Duration**: 2-3 hours | **Level**: Intermediate

---

### [3: Open-Source Models for Foundry Local](./03.OpenSourceModels.md)
**Focus**: Hugging Face integration, BYOM strategies, and community models

**Main Topics**: HuggingFace integration • Bring-your-own-model • Model Mondays insights • Community contributions • Model selection

**Sample**: [Multi-Agent Orchestration](./samples/05/README.md)

**Duration**: 2-3 hours | **Level**: Intermediate

---

### [4: Explore Cutting-Edge Models](./04.CuttingEdgeModels.md)
**Focus**: LLMs vs SLMs, EdgeAI implementation, and advanced demos

**Main Topics**: Model comparison • Edge vs cloud inference • Phi + ONNX Runtime • Chainlit RAG app • WebGPU optimization

**Sample**: [Models-as-Tools Router](./samples/06/README.md)

**Duration**: 3-4 hours | **Level**: Advanced

---

### [5: Build AI-Powered Agents Fast](./05.AIPoweredAgents.md)
**Focus**: Agent architectures, system prompts, grounding, and orchestration

**Main Topics**: Agent design patterns • System prompt engineering • Grounding techniques • Multi-agent systems • Production deployment

**Sample**: [Multi-Agent Orchestration](./samples/05/README.md) • [Advanced Multi-Agent System](./samples/09/README.md)

**Duration**: 3-4 hours | **Level**: Advanced

---

### [6: Foundry Local - Models as Tools](./06.ModelsAsTools.md)
**Focus**: Modular AI solutions, enterprise scaling, and production patterns

**Main Topics**: Models as tools • On-device deployment • SDK/API integration • Enterprise architectures • Scaling strategies

**Sample**: [Models-as-Tools Router](./samples/06/README.md) • [Foundry Tools Framework](./samples/10/README.md)

**Duration**: 3-4 hours | **Level**: Expert

---

### [7: Direct API Integration Patterns](./samples/07/README.md)
**Focus**: Pure REST API integration without SDK dependencies, so you get maximum control

**Main Topics**: HTTP client implementation • Custom authentication • Model health monitoring • Streaming responses • Production error handling

**Sample**: [Direct API Client](./samples/07/README.md)

**Duration**: 2-3 hours | **Level**: Intermediate

---

### [8: Windows 11 Native Chat Application](./samples/08/README.md)
**Focus**: Build modern native chat applications wey integrate with Foundry Local

**Main Topics**: Electron development • Fluent Design System • Native Windows integration • Real-time streaming • Chat interface design

**Sample**: [Windows 11 Chat Application](./samples/08/README.md)

**Duration**: 3-4 hours | **Level**: Advanced

---

### [9: Advanced Multi-Agent Orchestration](./samples/09/README.md)
**Focus**: Sophisticated agent coordination, delegation of specialized tasks, and collaborative AI workflows

**Main Topics**: Intelligent agent coordination • Function calling patterns • Communication between agents • Workflow orchestration • Quality assurance mechanisms

**Sample**: [Advanced Multi-Agent System](./samples/09/README.md)

**Duration**: 4-5 hours | **Level**: Expert

---

### [10: Foundry Local as Tools Framework](./samples/10/README.md)
**Focus**: Tool-first architecture to integrate Foundry Local into existing applications and frameworks

**Main Topics**: LangChain integration • Semantic Kernel functions • REST API frameworks • CLI tools • Jupyter integration • Production deployment patterns

**Sample**: [Foundry Tools Framework](./samples/10/README.md)

**Duration**: 4-5 hours | **Level**: Expert

## Prerequisites

Foundry Local dey assign dynamic port by default. Python samples wey use v2
SDK dey start the optional HTTP service and read the URL from `manager.urls`; external
clients fit need the port wey `foundry server status`.

### System Requirements
- **Operating System**: Windows 11 (22H2 or newer)
- **Memory**: 16GB RAM (Dem recommend 32GB for bigger models)
- **Storage**: 50GB free space for model caching
- **Hardware**: Dem recommend device wey get NPU (Copilot+ PC), GPU na optional
- **Network**: High-speed internet for the first model downloads

### Development Environment
- Visual Studio Code with AI Toolkit extension
- Python 3.11–3.13 and pip (e compatible with the shared Module08 requirements)
- Git for version control
- PowerShell or Command Prompt
- Azure CLI (na optional for cloud integration)

### Knowledge Prerequisites
- Basic understanding of AI/ML concepts
- Familiarity with command line
- Python programming basics
- REST API concepts
- Basic knowledge of prompting and model inference

## Module Timeline

**Total estimated time for sections**: 28-38 hours if you add the estimated time for all ten sections. Some sections dey use the same samples, so this total no represent the time wey you need to complete each unique sample once.

| Session | Focus Area | Samples | Time | Complexity |
|---------|------------|---------|------|------------|
|  1 | Setup & Basics | 01, 02, 03 | 2-3 hours | Beginner |
|  2 | AI Solutions | 04 | 2-3 hours | Intermediate |
|  3 | Open Source | 05 | 2-3 hours | Intermediate |
|  4 | Advanced Models | 06 | 3-4 hours | Advanced |
|  5 | AI Agents | 05, 09 | 3-4 hours | Advanced |
|  6 | Enterprise Tools | 06, 10 | 3-4 hours | Expert |
|  7 | Direct API Integration | 07 | 2-3 hours | Intermediate |
|  8 | Windows 11 Chat App | 08 | 3-4 hours | Advanced |
|  9 | Advanced Multi-Agent | 09 | 4-5 hours | Expert |
| 10 | Tools Framework | 10 | 4-5 hours | Expert |

## Key Resources

**Official Documentation:**
- [Microsoft Foundry Local GitHub](https://github.com/microsoft/Foundry-Local) - Source code and official samples
- [Azure AI Foundry Documentation](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/) - Complete setup and usage guide
- [Model Mondays Series](https://aka.ms/model-mondays) - Weekly model highlights and tutorials

**Community & Support:**
- [Foundry Local Discussions](https://github.com/microsoft/Foundry-Local/discussions) - Community Q&A and feature requests
- [Microsoft AI Developer Community](https://techcommunity.microsoft.com/category/artificialintelligence) - Latest news and best practices

## Learning Outcomes

When you finish this module, you go get the skills to:

### Technical Mastery
- **Deploy and Manage**: Foundry Local installations across development and production environments
- **Integrate Models**: Work smoothly with different model families from Microsoft, Hugging Face, and community sources
- **Build Applications**: Create AI applications wey ready for production, with advanced features and optimizations
- **Develop Agents**: Build sophisticated AI agents wey get grounding, reasoning, and tool integration

### Strategic Understanding
- **Architecture Decisions**: Make informed choices between local and cloud deployment
- **Performance Optimization**: Optimize inference performance across different hardware configurations
- **Enterprise Scaling**: Design applications wey fit scale from local prototypes reach enterprise deployments
- **Privacy and Security**: Implement AI solutions wey protect privacy with local inference

### Innovation Capabilities
- **Rapid Prototyping**: Quickly build and test AI application ideas across all 10 sample patterns
- **Community Integration**: Use open-source models and contribute to the ecosystem
- **Advanced Patterns**: Implement cutting-edge AI patterns, including RAG, agents, and tool integration
- **Framework Mastery**: Expert-level integration with LangChain, Semantic Kernel, Chainlit, and Electron
- **Production Deployment**: Deploy scalable AI solutions from local prototypes reach enterprise systems
- **Future-Ready Development**: Build applications wey ready for new AI technologies and patterns wey dey come

## Getting Started

1. **Environment Setup**: Make sure say you get Windows 11 and the recommended hardware (check Prerequisites)
2. **Install Foundry Local**: Follow Session 1 for complete installation and configuration
3. **Run Sample 01**: Start with basic REST API integration to check say setup dey work
4. **Move Through the Samples**: Complete samples 01-10 to get full mastery

## Success Metrics

Track your progress through all 10 detailed samples:

### Foundation Level (Samples 01-03)
- [ ] Successfully install and configure Foundry Local
- [ ] Complete REST API integration (Sample 01)
- [ ] Set up OpenAI SDK compatibility (Sample 02)
- [ ] Do model discovery and benchmarking (Sample 03)

### Application Level (Samples 04-06)
- [ ] Deploy and run at least 4 different model families
- [ ] Build a working RAG chat application (Sample 04)
- [ ] Create multi-agent orchestration system (Sample 05)
- [ ] Set up intelligent model routing (Sample 06)

### Advanced Integration Level (Samples 07-10)
- [ ] Build API client wey ready for production (Sample 07)
- [ ] Develop Windows 11 native chat application (Sample 08)
- [ ] Set up advanced multi-agent system (Sample 09)
- [ ] Create complete tools framework (Sample 10)

### Signs of Mastery
- [ ] Run all 10 samples successfully without errors
- [ ] Customize at least 3 samples for specific use cases
- [ ] Deploy 2+ samples in production-like environments
- [ ] Contribute improvements or extensions to sample code
- [ ] Integrate Foundry Local patterns into your personal/and professional projects

## Quick Start Guide - All 10 Samples

### Environment Setup (Needed for All Samples)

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

### Core Foundation Samples (01-06)

**Sample 01: REST Chat Quickstart**
```powershell
# The SDK downloads/loads its catalog model and starts the optional HTTP service.
python samples/01/chat_quickstart.py
```

**Sample 02: OpenAI SDK Integration**
```powershell
# Run SDK demo
python samples/02/sdk_quickstart.py
```

**Sample 03: Model Discovery & Benchmarking**
```powershell
# Run comprehensive model testing
samples/03/list_and_bench.cmd

# Or run individual components
foundry model ls
foundry run qwen2.5-0.5b
python Workshop/samples/session03/benchmark_oss_models.py
```

**Sample 04: Chainlit RAG Application**
```powershell
# Start RAG chat application
chainlit run samples/04/app.py -w
# Opens browser at http://localhost:<port>
```

**Sample 05: Multi-Agent Orchestration**
```powershell
# Run agent coordinator demo
python -m samples.05.agents.coordinator

# Run specific agent examples
python samples/05/examples/specialists_demo.py
```

**Sample 06: Models-as-Tools Router**
```powershell
# Optional catalog alias overrides
set GENERAL_MODEL=qwen3-0.6b
set CODE_MODEL=qwen2.5-0.5b

# Run intelligent router
python samples/06/router.py "Analyze this Python code for performance issues"
```

### Advanced Integration Samples (07-10)

**Sample 07: Direct API Client**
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

**Sample 08: Windows 11 Chat Application**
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

**Sample 09: Advanced Multi-Agent System**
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

**Sampul 10: Foundry Tools Framework**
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

### How to Fix Common Problems

**Foundry Local Connection Errors**
```powershell
# Check service status
foundry model ls

# Restart if needed
foundry restart

# Verify endpoint accessibility
curl http://localhost:<port>/v1/models
```

**Problems When Loading Model**
```powershell
# Inspect catalog aliases with `foundry model ls`; Python SDK samples download
# and load their selected models through their catalog model handles.
```

**Dependency Problems**
```powershell
# Upgrade pip and reinstall
python -m pip install --upgrade pip
pip install -r requirements.txt --force-reinstall

# For Node.js samples
npm cache clean --force
npm install
```

## Summary

Dis module dey represent di latest level of edge AI development, as e dey combine Microsoft's enterprise-grade tools wit di flexibility and innovation wey dey open-source ecosystem. As you master Foundry Local through all 10 complete samples, you go dey for di forefront of AI application development.

**Complete Learning Path:**
- **Foundation** (Samples 01-03): API integration and model management
- **Applications** (Samples 04-06): RAG, agents, and intelligent routing 
- **Advanced** (Samples 07-10): Production frameworks and enterprise integration

For Azure OpenAI integration (Session 2), check di README files for each sample to see di environment variables and API version settings wey you need.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->