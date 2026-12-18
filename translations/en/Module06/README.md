# Chapter 06: SLM Agentic Systems: A Comprehensive Overview

This chapter introduces AI agents and Small Language Models (SLMs) through three lessons: agent concepts and a documented local integration, function calling, and the Model Context Protocol (MCP). The examples distinguish runnable Python from conceptual comparisons so you can check each API against its current documentation.

## [Section 1: AI Agents and Small Language Models Foundation](./01.IntroduceAgent.md)

The first section introduces agent concepts, small models, and edge deployment trade-offs. It includes one documented Python example using Microsoft Agent Framework with Foundry Local. Comparisons with other runtimes are conceptual, not installation instructions or verified API samples.

### Key Concepts Covered:
- **Agent concepts**: How models, tools, and applications work together
- **SLM fundamentals**: How local model size and capability affect device requirements
- **Edge deployment trade-offs**: Considerations for model formats, hardware, and local inference
- **Documented integration**: A Python example for connecting an agent to Foundry Local

The lesson describes other runtime approaches at a conceptual level. It does not claim that local processing alone ensures privacy, security, or offline operation.

## [Section 2: Function Calling in Small Language Models](./02.FunctionCalling.md)

The second section delves deep into **function calling capabilities**, the mechanism that transforms static language models into dynamic AI agents capable of real-world interaction. This technical deep-dive covers the complete workflow from intent detection to response integration.

### Core Implementation Areas:
- **Systematic Workflow**: Detailed exploration of tool integration, function definition, intent detection, JSON output generation, and external execution
- **Foundry Local integration**: A Python example using the current SDK and OpenAI-compatible tool-calling request shape
- **Conceptual patterns**: Examples of custom tools, multi-step workflows, and application-side validation
- **Production Considerations**: Rate limiting, audit logging, security measures, and performance optimization strategies

The lesson distinguishes the runnable Foundry Local example from conceptual or externally hosted integrations that require their own current package and service setup.

## [Section 3: Model Context Protocol (MCP) Integration](./03.IntroduceMCP.md)

The final section introduces the **Model Context Protocol (MCP)**, an open standard for connecting AI applications with tools and data. Its examples use the official Python SDK `mcp` 2.3.0 and cover stdio and the current Streamable HTTP transport.

### Integration Highlights:
- **Protocol architecture**: Hosts, clients, servers, and the tools, resources, and prompts they expose
- **Current protocol flow**: Discovery metadata, stateless HTTP POST requests, and request-scoped responses
- **Transports**: stdio for local subprocesses and Streamable HTTP for network access; the old GET stream is legacy
- **Security**: Origin validation, local binding, authentication, untrusted tool output, and sandboxing

MCP is independent of model size or provider. Connecting a server does not automatically make its tools safe; the host application must validate outputs and control permissions.

## Strategic Implications

Together, these three sections build from agent fundamentals through function calling to MCP interoperability:

- **Model choice** balances task quality with device constraints
- **Application-controlled tools** can extend a model's capabilities
- **MCP** provides a shared protocol for connecting clients and servers
- **Security controls** remain the responsibility of the application and server

The lessons use a documented local integration where available and clearly mark unverified code patterns as conceptual. Confirm package versions, model capability, and security behavior before adapting examples to an application.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->