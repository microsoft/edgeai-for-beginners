# AGENTS.md

> **Guide for Developers wey dey Contribute to EdgeAI for Beginners**
> 
> Dis document dey give full information for developers, AI agents, and contributors wey dey work with dis repository. E cover setup, development workflows, testing, and better practices.
> 
> **Last Update**: December 12, 2026 | **Document Version**: 3.1

## Table of Contents

- [Project Overview](#project-overview)
- [Repository Structure](#repository-structure)
- [Wetin You Need Before You Start](#prerequisites)
- [Setup Commands](#setup-commands)
- [Development Workflow](#development-workflow)
- [Testing Instructions](#testing-instructions)
- [Code Style Guidelines](#code-style-guidelines)
- [Pull Request Guidelines](#pull-request-guidelines)
- [Translation System](#translation-system)
- [Foundry Local Integration](#foundry-local-integration)
- [Build and Deployment](#build-and-deployment)
- [Common Problems and How to Fix Them](#common-issues-and-troubleshooting)
- [More Resources](#additional-resources)
- [Notes About Dis Project](#project-specific-notes)
- [How to Get Help](#getting-help)

## Project Overview

EdgeAI for Beginners na complete educational repository wey dey teach Edge AI development with Small Language Models (SLMs). Di course cover EdgeAI fundamentals, how to deploy models, optimization techniques, and implementations wey ready for production, using Microsoft Foundry Local and different AI frameworks.

**Main Technologies:**
- Python 3.8+ for general samples; Python 3.11+ for Foundry Local SDK samples
- .NET C# (AI/ML Samples)
- JavaScript/Node.js with Electron (for desktop applications)
- Microsoft Foundry Local SDK
- Microsoft Windows ML 
- VSCode AI Toolkit
- OpenAI SDK
- AI Frameworks: LangChain, Semantic Kernel, Chainlit
- Model Optimization: Llama.cpp, Microsoft Olive, OpenVINO, Apple MLX

**Repository Type:** Educational content repository wey get 8 modules and 10 complete sample applications

**Architecture:** Learning path wey get many modules and practical samples wey dey show edge AI deployment patterns

## Repository Structure

```
edgeai-for-beginners/
├── introduction.md          # Course introduction and overview
├── Module01-07/            # Core educational modules (Markdown)
├── Module08/               # Foundry Local toolkit with 10 samples
│   ├── samples/01-06/     # Foundation samples (Python)
│   ├── samples/07/        # API client (Python)
│   ├── samples/08/        # Windows 11 chat app (Electron)
│   └── samples/09-10/     # Advanced multi-agent systems (Python)
├── Workshop/               # Hands-on workshop materials
│   ├── samples/           # Workshop Python samples with utilities
│   │   ├── session01/     # Chat bootstrap samples
│   │   ├── session02-06/  # Progressive workshop sessions
│   │   └── util/          # Workshop utility modules
│   ├── notebooks/         # Jupyter notebook tutorials
│   └── scripts/           # Validation and testing tools
├── translations/          # Multi-language translations (50+ languages)
├── translated_images/     # Localized images
└── imgs/                  # Course images and assets
```

## Wetin You Need Before You Start

### Tools Wey You Need

- **Python 3.11+** - For Foundry Local SDK 2.5.0 samples; other examples fit get their own requirements
- **Node.js 16+** - For Electron sample application
- **Git** - For version control
- **Microsoft Foundry Local** - To run AI models for your own device

### Tools Wey We Recommend

- **Visual Studio Code** - With Python, Jupyter, and Pylance extensions
- **Windows Terminal** - To make command-line use better (for people wey dey use Windows)
- **Docker** - For development inside containers (optional)

### System Requirements

- **RAM**: 8GB minimum; 16GB+ na wetin we recommend for when you dey use many models
- **Storage**: 10GB+ free space for models and dependencies
- **OS**: Windows 10/11, macOS 11+, or Linux (Ubuntu 20.04+)
- **Hardware**: CPU wey support AVX2; GPU (CUDA, Qualcomm NPU) optional but na wetin we recommend

### Wetin You Need to Know

- Basic understanding of Python programming
- Know small about command-line interfaces
- Understand AI/ML concepts (to develop samples)
- Git workflows and pull request processes

## Setup Commands

### Repository Setup

```bash
# Clone the repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners

# No build step required - this is primarily an educational content repository
```

### Python Sample Setup (Module08 and Workshop samples)

```bash
# Create and activate virtual environment
python -m venv .venv
# On Windows
.venv\Scripts\activate
# On macOS/Linux
source .venv/bin/activate

# Install Foundry Local SDK and dependencies
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"

# Install additional dependencies for Module08 samples
cd Module08
pip install -r requirements.txt

# Install Workshop dependencies
cd ../Workshop
pip install -r requirements.txt
```

### Node.js Sample Setup (Sample 08 - Windows Chat App)

```bash
cd Module08/samples/08
npm install

# Start in development mode
npm run dev

# Build for production
npm run build

# Create installer
npm run dist
```

### Foundry Local Setup

You need Foundry Local to run the samples. Download and install am from the official repository:

**Installation:**
- **Windows**: `winget install Microsoft.FoundryLocal`
- **macOS**: `brew tap microsoft/foundrylocal && brew install foundrylocal`
- **Manual**: Download am from [releases page](https://github.com/microsoft/Foundry-Local/releases)

**Quick Start:**
```bash
# Run a small model in the current Foundry Local catalog
foundry run qwen3-0.6b

# List available models
foundry model list

# Check service status
foundry server status
```

**Note**: Foundry Local dey automatically choose the best model variant for your hardware (CUDA GPU, Qualcomm NPU, or CPU).

### GA Status and API Guidance

- Microsoft announce say Foundry Local don generally available, but no assume say every SDK or tool get the same lifecycle. As of 2026-12-13, the latest Python package, `foundry-local-sdk` 2.5.0, dey classified as Alpha for PyPI; the earlier 1.2.4 package dey classified as Alpha too. Use the pinned 2.5.0 package for dis samples, but describe e Python API as Alpha until official package metadata identify one GA release.
- Foundry Local CLI na Preview for Microsoft Learn. The latest CLI release na `cli-preview-0.14.0`; describe CLI instructions as Preview, no be GA.
- The Azure cloud examples for dis course dey use the generally available Microsoft Foundry Models v1 OpenAI-compatible API. Set the base URL to `<resource-endpoint>/openai/v1/`; no add dated `api-version` parameter. The course no dey use `azure-ai-projects`, so no add am as dependency wey no dey used.
- The minimum OpenAI Python client version for course environments na `3.68.0`. Make sure say the minimum dey the same for requirements files and notebook install cells.

Official status references:

- [Foundry Local GA announcement](https://devblogs.microsoft.com/foundry/foundry-local-ga/)
- [Foundry Local Python SDK on PyPI](https://pypi.org/project/foundry-local-sdk/)
- [Foundry Local CLI reference](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
- [Microsoft Foundry Models v1 API lifecycle](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [OpenAI Python SDK on PyPI](https://pypi.org/project/openai/)

## Development Workflow

### Content Development

Dis repository mainly get **Markdown educational content**. When you dey make changes:

1. Edit `.md` files inside the correct module directories
2. Follow the formatting patterns wey dey already
3. Make sure code examples correct and don test am
4. Update the translated content wey match am if e need am (or make automation handle am)

### Sample Application Development

For Module08 Python samples (samples 01-07, 09-10):
```bash
cd Module08
python samples/01/chat_quickstart.py "Test message"
```

For Workshop Python samples:
```bash
cd Workshop/samples/session01
python chat_bootstrap.py "Test message"
```

For Electron sample (sample 08):
```bash
cd Module08/samples/08
npm run dev  # Development with hot reload
```

### Testing Sample Applications

Python samples no get automated tests, but you fit check dem by running dem:
```bash
# Test basic chat functionality
python samples/01/chat_quickstart.py "Hello"

# Test with specific model
set MODEL=phi-4-mini
python samples/02/openai_sdk_client.py
```

Electron sample get test infrastructure:
```bash
cd Module08/samples/08
npm test           # Run unit tests
npm run test:e2e   # Run end-to-end tests
npm run lint       # Check code style
```

## Testing Instructions

### Content Validation

Dis repository dey use automated translation workflows. You no need do manual testing for translations.

**Manual check for content changes:**
1. Check how Markdown go render by previewing `.md` files
2. Make sure all links dey point to correct places
3. Test any code snippets wey dey inside the documentation
4. Check say images dey load well

### Sample Application Testing

**Module08/samples/08 (Electron app) get complete testing:**
```bash
cd Module08/samples/08

# Run all tests
npm test

# Run unit tests only
npm test -- --testPathPattern=unit

# Run integration tests
npm run test:integration

# Run E2E tests
npm run test:e2e

# Check test coverage
npm test -- --coverage
```

**You suppose test Python samples by hand:**
```bash
# Module08 samples
python samples/01/chat_quickstart.py "Test prompt"
python samples/04/chainlit_rag.py
python samples/09/multi_agent_system.py

# Workshop samples
cd Workshop/samples/session01
python chat_bootstrap.py "Test prompt"

# Use Workshop validation tools
cd Workshop/scripts
python validate_samples.py  # Validate syntax and imports
python test_samples.py      # Run smoke tests
```

## Code Style Guidelines

### Markdown Content

- Use heading levels consistently (# for title, ## for main sections, ### for subsections)
- Add code blocks with language specifiers: ```python, ```bash, ```javascript
- Follow the formatting wey dey already for tables, lists, and emphasis
- Make lines easy to read (try make dem ~80-100 characters, but no be strict rule)
- Use relative links for references inside the repository

### Python Code Style

- Follow PEP 8 conventions
- Use type hints where e make sense
- Add docstrings for functions and classes
- Use variable names wey get meaning
- Make functions do one clear thing and no too long

### JavaScript/Node.js Code Style

```bash
# Electron sample follows ESLint configuration
cd Module08/samples/08
npm run lint        # Check for style issues
npm run lint:fix    # Auto-fix style issues
npm run format      # Format with Prettier
```

**Main conventions:**
- ESLint configuration dey inside sample 08
- Use Prettier to format code
- Use modern ES6+ syntax
- Follow patterns wey dey already for the codebase

## Pull Request Guidelines

### Contribution Workflow

1. **Fork the repository** and create new branch from `main`
2. **Make your changes** as the code style guidelines talk
3. **Test everything well** using the testing instructions wey dey above
4. **Commit with clear messages** as conventional commits format talk
5. **Push am to your fork** and create pull request
6. **Reply to feedback** from maintainers during review

### Branch Naming Convention

- `feature/<module>-<description>` - For new features or content
- `fix/<module>-<description>` - For bug fixes
- `docs/<description>` - For documentation improvements
- `refactor/<description>` - For code refactoring

### Commit Message Format

Follow [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(<scope>): <description>

[optional body]

[optional footer]
```

**Examples:**
```
feat(Module08): add intent-based routing notebook
docs(AGENTS): update Foundry Local setup instructions
fix(samples/08): resolve Electron build issue
```

### Title Format
```
[ModuleXX] Brief description of change
```
or
```
[Module08/samples/XX] Description for sample changes
```

### Code of Conduct

All contributors must follow the [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/). Abeg review [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) before you contribute.

### Before You Submit

**For content changes:**
- Preview all Markdown files wey you change
- Make sure links and images dey work
- Check for spelling and grammar mistakes

**For sample code changes (Module08/samples/08):**
```bash
npm run lint
npm test
```

**For Python sample changes:**
- Test say the sample dey run well
- Make sure error handling dey work
- Check compatibility with Foundry Local

### Review Process

- Dem dey review educational content changes to check say dem accurate and clear
- Dem dey test code samples to make sure say dem dey work
- GitHub Actions dey handle translation updates automatically

## Translation System

**IMPORTANT:** Dis repository dey use GitHub Actions to translate automatically.

- Translations dey inside `/translations/` directory (50+ languages)
- Automated through `co-op-translator.yml` workflow
- **NO edit translation files by hand** - dem go overwrite am
- Edit only English source files for root and module directories
- Dem dey generate translations automatically when you push to `main` branch

## Foundry Local Integration

Most Module08 samples need Microsoft Foundry Local to dey run.

### Installation & Setup

**Install Foundry Local:**
```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Install Python SDK:**
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### Start Foundry Local
```bash
# Start the runtime and run a small model from the current catalog
foundry run qwen3-0.6b

# Check service status
foundry server status

# List available models
foundry model list
```

### SDK Usage (Python)
```python
from foundry_local_sdk import (
    ChatSession,
    Configuration,
    FoundryLocalManager,
    MessageItem,
    Request,
    TextItem,
)

FoundryLocalManager.initialize(Configuration(app_name="EdgeAIForBeginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen3-0.6b")
if model is None:
    raise RuntimeError("The qwen3-0.6b alias is not available in this catalog.")
model.download()
model.load()

with ChatSession(model) as session:
    with Request().add_item(MessageItem.user("Hello!")) as request:
        with session.process_request(request) as response:
            for item in response:
                if isinstance(item, TextItem):
                    print(item.text)

model.unload()
manager.close()
```

### Check say Foundry Local dey work
```bash
# Service status and endpoint
foundry server status

# List loaded models (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models

# Note: Port is displayed when running 'foundry server status'
```

### Environment Variables for Samples

Most samples dey use these environment variables:
```bash
# Foundry Local configuration
# Model alias used by the local samples
set MODEL=qwen3-0.6b
# The in-process SDK does not require an API key. HTTP samples may use a
# placeholder key when they explicitly start the optional local web service.
set API_KEY=none

# Optional HTTP endpoint (only for samples using the web service).
# Replace PORT with the port reported by the running service.
set BASE_URL=http://localhost:PORT

# Microsoft Foundry project clients use this endpoint with Microsoft Entra ID.
set FOUNDRY_PROJECT_ENDPOINT=https://your-resource.services.ai.azure.com/api/projects/your-project

# OpenAI-compatible Microsoft Foundry endpoints accept a key or bearer token.
set AZURE_INFERENCE_CREDENTIAL=your-key-or-token
```

**Note**: Foundry Local SDK 2.5.0 dey run inference inside the process by default. Samples wey dey use OpenAI-compatible HTTP must start the optional web service by hand and use the URL wey e report. Catalog aliases and the variants wey dey available depend on hardware and fit change as time dey go. The Python package dey classified as Alpha; the CLI na Preview.

## Build and Deployment

### Content Deployment

Dis repository na mainly documentation - you no need build anything for the content.

### Building Sample Applications

**Electron Application (Module08/samples/08):**
```bash
cd Module08/samples/08

# Development build
npm run dev

# Production build
npm run build

# Create Windows installer
npm run dist

# Create portable executable
npm run pack
```

**Python Samples:**
No build process - run samples directly with Python interpreter.

## Common Problems and How to Fix Them

> **Tip**: Check [GitHub Issues](https://github.com/microsoft/edgeai-for-beginners/issues) to see known problems and solutions.

### Serious Problems (Blocking)

#### Foundry Local No Dey Run
**Problem:** Samples dey fail with connection errors

**Solution:**
```bash
# Check if service is running
foundry server status

# Start service with a model
foundry run qwen3-0.6b

# Or explicitly start service
foundry server start

# List loaded models
foundry model list

# Verify via REST API (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models
```

### Common Problems (Moderate)

#### Python Virtual Environment Problems
**Problem:** Module import errors

**Solution:**
```bash
# Ensure virtual environment is activated
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

#### Electron Build Problems
**Problem:** npm install or build failures

**Solution:**
```bash
cd Module08/samples/08
# Clean install
npm run clean
rm -rf node_modules package-lock.json
npm install
```

### Workflow Problems (Minor)

#### Translation Workflow Conflicts
**Problem:** Translation PR dey conflict with your changes

**Solution:**
- Edit only English source files
- Make the automated translation workflow handle translations
- If conflict happen, merge `main` inside your branch after translations don merge

#### Model Download Failures
**Problem:** Foundry Local dey fail to download models

**Solution:**
```bash
# Check internet connectivity
# Clear model cache and retry
foundry cache remove <model-alias>
foundry run <model-alias>

# Check available disk space (models can be 2-16GB)
# Verify firewall settings allow downloads
```

## More Resources

### Learning Paths
- **Beginner Path:** Modules 01-02 (7-9 hours)
- **Intermediate Path:** Modules 03-04 (9-11 hours)
- **Advanced Path:** Modules 05-07 (12-15 hours)
- **Expert Path:** Module 08 (8-10 hours)
- **Hands-On Workshop:** Workshop materials (6-8 hours)

### Main Module Content
- **Module01:** EdgeAI fundamentals and real-world case studies
- **Module02:** Small Language Model (SLM) families and architectures
- **Module03:** Local and cloud deployment strategies
- **Module04:** Optimize model wit plenty frameworks (Llama.cpp, Microsoft Olive, OpenVINO, Qualcomm QNN, Apple MLX)
- **Module05:** SLMOps - operations for production
- **Module06:** AI agents and function calling
- **Module07:** Implementations for different platforms
- **Module08:** Foundry Local toolkit wit 10 complete examples

### External Dependencies
- [Microsoft Foundry Local](https://github.com/microsoft/Foundry-Local) - Local AI model runtime wit API wey dey compatible wit OpenAI
  - [Documentation](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
  - [Python SDK 2.5.0](https://github.com/microsoft/Foundry-Local/blob/releases/rel-2.5.0/sdk_v2/python/README.md)
  - [JavaScript SDK](https://github.com/microsoft/Foundry-Local/tree/main/sdk/javascript)
- [Llama.cpp](https://github.com/ggml-org/llama.cpp) - Framework for optimization
- [Microsoft Olive](https://microsoft.github.io/Olive/) - Toolkit for model optimization
- [OpenVINO](https://docs.openvino.ai/) - Intel optimization toolkit

## Notes for This Project

### Module08 Sample Applications

This repository get 10 complete sample applications:

1. **01-REST Chat Quickstart** - Basic OpenAI SDK integration
2. **02-OpenAI SDK Integration** - Advanced SDK features
3. **03-Model Discovery & Benchmarking** - Tools to compare models
4. **04-Chainlit RAG Application** - Generation wey retrieval don improve
5. **05-Multi-Agent Orchestration** - Basic coordination of agents
6. **06-Models-as-Tools Router** - Smart model routing
7. **07-Direct API Client** - Low-level API integration
8. **08-Windows 11 Chat App** - Native Electron desktop application
9. **09-Advanced Multi-Agent System** - Complex coordination of agents
10. **10-Foundry Tools Framework** - LangChain/Integration wit Semantic Kernel

### Workshop Sample Applications

The Workshop get 6 sessions wey dey build on each other, wit practical implementations:

1. **Session 01** - Start chat wit Foundry Local integration
2. **Session 02** - RAG pipeline and evaluation wit RAGAS
3. **Session 03** - Benchmark open-source models
4. **Session 04** - Compare and choose models
5. **Session 05** - Systems for coordinating plenty agents
6. **Session 06** - Model routing and pipeline management

Each sample show different parts of edge AI development wit Foundry Local.

### Things to Consider About Performance

- Dem dey optimize SLMs for edge deployment (2-16GB RAM)
- Local inference dey give response time of 50-500ms
- Quantization techniques fit reduce size by 75% and still retain 85% performance
- You fit get real-time conversation wit local models

### Security and Privacy

- All processing dey happen locally - dem no dey send data go cloud
- E fit work for applications wey need strong privacy (healthcare, finance)
- E meet data sovereignty requirements
- Foundry Local dey run fully on local hardware

## Get Help

### Documentation

- **Main README**: [README.md](README.md) - Overview of repository and learning paths
- **Study Guide**: [STUDY_GUIDE.md](STUDY_GUIDE.md) - Learning resources and timeline
- **Support**: [SUPPORT.md](SUPPORT.md) - How to get help
- **Security**: [SECURITY.md](SECURITY.md) - How to report security issues

### Community Support

- **GitHub Issues**: [Report bugs or ask for new features](https://github.com/microsoft/edgeai-for-beginners/issues)
- **GitHub Discussions**: [Ask questions and share ideas](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **Foundry Local Issues**: [Technical issues wit Foundry Local](https://github.com/microsoft/Foundry-Local/issues)

### Contact

- **Maintainers**: See [CODEOWNERS](https://github.com/microsoft/edgeai-for-beginners/blob/main/.github/CODEOWNERS)
- **Security Issues**: Follow responsible disclosure for [SECURITY.md](SECURITY.md)
- **Microsoft Support**: For enterprise support, contact Microsoft customer service

### More Resources

- **Microsoft Learn**: [Learning paths for AI and Machine Learning](https://learn.microsoft.com/training/browse/?products=ai-services)
- **Foundry Local Documentation**: [Official Docs](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
- **Community Samples**: Check [GitHub Discussions](https://github.com/microsoft/edgeai-for-beginners/discussions) for contributions from the community

---

**Na educational repository wey focus on teaching Edge AI development. The main way to contribute na to improve educational content and add/and improve sample applications wey dey show Edge AI concepts.**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->