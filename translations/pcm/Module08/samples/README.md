# Module 08 Samples: Foundry Local Development Guide

## Overview

Dis kain collection dey show how to use **Foundry Local SDK** and **Shell Command** to build AI apps wey fit work well for production. Each sample dey show different ways to do edge AI development, from simple REST integration to advanced multi-agent systems.

Python examples dey use Foundry Local Python SDK 2.5.0. Dem initialize
`FoundryLocalManager`, download am yourself/load one catalog model, start the
optional HTTP service, then use `manager.urls[0]` for requests wey dey compatible with OpenAI.
External clients fit use the endpoint wey come from `foundry server status`.

## Development Approach: SDK vs Shell Commands

### Use Foundry Local SDK When:

- **Programmatic Control**: You need full control to manage agent lifecycle, evaluation, or deployment workflows
- **Custom Tooling**: To build automation around Foundry Local (like CI/CD integration, multi-agent orchestration)
- **Fine-Grained Access**: If you need detailed agent metadata, versioning, or evaluation runner control
- **Python Integration**: If you dey work for Python-heavy environments or wan put Foundry logic inside bigger applications
- **Enterprise Workflows**: To create modular workflows and reproducible evaluation pipelines wey match Microsoft reference architectures

### Use Shell Commands When:

- **Quick Testing**: To do fast local testing, launch agents manually, or check setup
- **CLI Simplicity**: If you need simple CLI operations to start/stop agents, check logs, or do basic evaluations
- **Lightweight Automation**: To write small automation scripts wey no need full SDK integration
- **Rapid Iteration**: For debugging and development cycles, especially for environments wey dey tight or resource group-level deployments
- **Setup & Validation**: To configure environment and verify things quickly

## Best Practices & Recommended Workflow

Based on agent lifecycle management, dependency tracking, and least-privilege reproducibility principles:

### Phase 1: Foundation & Setup
1. **Start with Shell Commands** to set up and validate things fast
2. **Verify Environment** with CLI tools and deploy simple model
3. **Test Connectivity** using small REST calls and health checks

### Phase 2: Development & Integration
1. **Transition to SDK** for workflows wey fit scale and trace well
2. **Implement Programmatic Control** for complex agent interactions
3. **Build Custom Tools** for templates wey community fit use and Azure OpenAI integration

### Phase 3: Production & Scale
1. **Hybrid Approach** wey combine CLI for operations and SDK for application logic
2. **Enterprise Integration** with monitoring, logging, and deployment pipelines
3. **Community Contribution** by sharing reusable templates and best practices

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->