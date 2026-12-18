# Change log

Dem change wey matter for EdgeAI for Beginners dey documented here. Dis project dey use entries wey follow date and Keep a Changelog style (Add, Change, Fix, Remove, Docs, Move).

## 2026-12-13

### Change
- Move Azure cloud examples from dated `2024-08-01-preview` endpoint go generally available Microsoft Foundry Models v1 API for `/openai/v1/`.
- Update minimum Python OpenAI SDK version to 3.68.0 for course requirements and install examples.
- Document say Foundry Local na GA product, but im current Python SDK package still dey Alpha for PyPI and im CLI still dey Preview; course keep the latest Python package pin because dem never confirm any GA Python SDK release.
- Update Workshop dependency pins to the newest releases wey support the course minimum Python 3.11: datasets 5.2.0, NumPy 2.4.6, pandas 3.1.2, scikit-learn 1.9.1, and Rich 15.0.0. NumPy 2.5 and scikit-learn 1.10 need Python 3.12.
- Update Module08 `requests` pin to 2.34.2.
- Move Workshop Session 2 RAGAS sample and notebook from deprecated `ragas.metrics` instances and `evaluate()` call go `ragas.metrics.collections` wey get `llm_factory`.
- Update LangChain and Semantic Kernel examples for Module08 sample 10 to use LangChain 1.x `create_agent` and Semantic Kernel `async_client` and keyword `kernel.invoke` arguments, and increase the matching minimum requirement versions.

### Remove
- Remove deprecated `asyncio` PyPI backport from Module08 samples 09 and 10; `asyncio` dey come wit Python.
- Remove the unused `langchain-community` dependency from Module08 sample 10.

## 2026-12-12

### Change
- Update Foundry Local CLI examples make dem use current `foundry run`, `foundry server`, and model/cache commands.
- Clarify say Foundry Local dey set dynamic port and samples suppose use the endpoint wey `foundry server status`.
- Remove unsupported claims about total course duration and Phi Silica performance.
- Update Gemma and Qwen guidance make e show difference between available model weights and license terms, and point to current model cards.

### Fix
- Correct import matching for Workshop validation script and fix Python syntax error.
- Update Workshop smoke runner make e run samples as modules and use current Foundry Local status commands.
- Correct Markdown CLI linter make e allow supported `foundry model info`, `download`, and `unload` commands; bring back their English examples and add regression tests.
- Update Chainlit dependency for Module08 chat sample to a current patched release.

## 2025-10-30

### Add - Big Improvement to Module06 AI Agents
- **Microsoft Agent Framework Integration** (`Module06/01.IntroduceAgent.md`):
  - Complete section about Microsoft Agent Framework for developing agents wey ready for production
  - Detailed integration patterns with Foundry Local for edge deployment
  - Examples of multi-agent orchestration with specialized SLM models
  - Enterprise deployment patterns with resource management and monitoring
  - Security and compliance features for edge agent systems
  - Examples of real-world implementation (retail, healthcare, customer service)

- **Production Deployment Strategies for SLM Agents**:
  - **Foundry Local**: Complete documentation for enterprise-grade edge AI runtime, including installation, configuration, and production patterns
  - **Ollama**: Improved community-focused deployment with full monitoring and model management
  - **VLLM**: High-performance inference engine with advanced optimization techniques and enterprise features
  - Production deployment checklists and comparison tables for all three platforms

- **Improvement to SLM Frameworks Optimized for Edge**:
  - **ONNX Runtime**: New full section about cross-platform deployment for SLM agents
  - Deployment patterns wey work across Windows, Linux, macOS, iOS, and Android
  - Hardware acceleration options (CPU, GPU, NPU) with automatic detection
  - Features wey ready for production and optimizations for agents
  - Complete implementation examples with Microsoft Agent Framework integration

- **References and More Reading**:
  - Full resource library with more than 100 trusted sources
  - Core research papers about AI agents and Small Language Models
  - Official documentation for all major frameworks and tools
  - Industry reports, market analysis, and technical benchmarks
  - Educational resources, conferences, and community forums
  - Standards, specifications, and compliance frameworks

### Change - Update Module06 Content
- **Better Learning Objectives**: Add mastery of Microsoft Agent Framework and edge deployment capabilities
- **Focus on Production**: Move from conceptual guidance go guidance wey ready for implementation, with production examples
- **Code Examples**: Update all examples to use modern SDK patterns and best practices
- **Architecture Patterns**: Add hierarchical agent architectures and coordination between edge and cloud
- **Performance Optimization**: Improve am with advice for resource management and auto-scaling

### Docs - Improve Module06 Structure
- **Full Coverage of Agent Framework**: From basic ideas to enterprise deployment
- **Production Deployment Strategies**: Complete guides for Foundry Local, Ollama, and VLLM
- **Cross-Platform Optimization**: Add ONNX Runtime for deployment wey work everywhere
- **Resource Library**: Plenty references to continue learning and implementation

### Add - Module06 Model Context Protocol (MCP) Documentation Update
- **Modernize MCP Introduction** (`Module06/03.IntroduceMCP.md`):
  - Update am with the latest MCP specifications from modelcontextprotocol.io (version wey come out 2025-06-18)
  - Add the official USB-C comparison for standardized connections to AI applications
  - Update architecture section with official two-layer design (Data Layer + Transport Layer)
  - Improve documentation for core primitives with server primitives (Tools, Resources, Prompts) and client primitives (Sampling, Elicitation, Logging)

- **Full MCP References and Resources**:
  - Add **MCP for Beginners** link (https://aka.ms/mcp-for-beginners) 
  - Official MCP documentation and specifications (modelcontextprotocol.io)
  - Development resources, including MCP Inspector and reference implementations
  - Technical standards (JSON-RPC 2.0, JSON Schema, OpenAPI, Server-Sent Events)


### Add - Module04 Qualcomm QNN Integration
- **New Section 7: Qualcomm QNN Optimization Suite** (`Module04/05.QualcommQNN.md`):
  - Full guide of over 400 lines about Qualcomm unified AI inference framework
  - Detailed coverage of heterogeneous computing (Hexagon NPU, Adreno GPU, Kryo CPU)
  - Hardware-aware optimization for Snapdragon platforms, with smart workload distribution
  - Advanced quantization techniques (INT8, INT16, mixed-precision) for mobile deployment
  - Power-efficient inference optimization for devices wey use battery and real-time applications
  - Complete installation guide with QNN SDK setup and environment configuration
  - Practical examples: convert PyTorch to QNN, optimize multiple backends, generate context binaries
  - Advanced usage patterns: custom backend configuration, dynamic quantization, performance profiling
  - Full troubleshooting section and community resources

- **Improve Module04 structure**:
  - Update README.md make e include 7 sections wey increase step by step (na 6 before)
  - Add Qualcomm QNN to performance benchmarks table (5-15x faster performance, 50-80% less memory)
  - Full learning outcomes for mobile AI deployment and power optimization

### Change - Module04 Documentation Updates
- **Improve Microsoft Olive documentation** (`Module04/03.MicrosoftOlive.md`):
  - Add complete "Olive Recipes Repository" section about over 100 ready-made optimization recipes
  - Detailed coverage of supported model families (Phi, Llama, Qwen, Gemma, Mistral, DeepSeek)
  - Practical examples for changing recipes and contributing to the community
  - Improve am with performance benchmarks and integration guidance

- **Reorder sections for Module04**:
  - Move Apple MLX go Section 5 (na Section 6 before)
  - Move Workflow Synthesis go Section 6 (na Section 7 before)  
  - Put Qualcomm QNN as Section 7 (specialized mobile/edge focus)
  - Update all file references and navigation links to match

### Fix - Check Workshop Samples
- **chat_bootstrap.py validation and repair**:
  - Fix corrupted import statement (`util.util.workshop_utils` → `util.workshop_utils`)
  - Create missing `__init__.py` inside util package so Python fit resolve module properly
  - Install the dependencies wey dem need (openai, foundry-local-sdk) inside conda environment
  - Successfully check say samples fit run with both default and custom prompts
  - Confirm integration with Foundry Local service and model loading (phi-4-mini with CUDA optimization)

### Docs - Update Full Guide
- **Restructure Module04 README.md completely**:
  - Add Qualcomm QNN as major optimization framework alongside OpenVINO, Olive, MLX
  - Update chapter learning outcomes to include mobile AI deployment and power optimization
  - Improve performance comparison table with QNN metrics and mobile/edge use cases
  - Keep logical order from enterprise solutions to optimizations for specific platforms

- **Cross-references and navigation**:
  - Update all internal links and file references to match new section numbering
  - Improve workflow synthesis description to include mobile, desktop, and cloud environments
  - Add full set of resource links for Qualcomm developer ecosystem

## 2025-10-08

### Add - Full Workshop Update
- **Rewrite Workshop README.md completely**:
  - Add full introduction wey explain the value of Edge AI (privacy, performance, cost)
  - Create 6 main learning objectives with detailed skills
  - Add learning outcomes table with things to deliver and skills matrix
  - Add section about skills wey ready for career and relevant to industry
  - Add quick start guide with requirements and 3-step setup
  - Create resource tables for Python samples (8 files with running times)
  - Add table for Jupyter notebooks (8 notebooks with difficulty levels)
  - Create documentation table (7 important docs with "When to Use" guidance)
  - Add learning path recommendations for different skill levels

- **Workshop validation and testing setup**:
  - Create `scripts/validate_samples.py` - Full validation tool for syntax, imports, and best practices
  - Create `scripts/test_samples.py` - Smoke test runner for all Python samples
  - Add validation documentation to `scripts/README.md`

- **Full documentation**:
  - Create `SAMPLES_UPDATE_SUMMARY.md` - Detailed guide over 400 lines wey cover all improvements
  - Create `UPDATE_COMPLETE.md` - Executive summary of completed updates
  - Create `QUICK_REFERENCE.md` - Quick reference card for Workshop

### Change - Update Workshop Python Samples
- **Update all 8 Python samples with best practices**:
  - Improve error handling with try-except blocks around all I/O operations
  - Add type hints and full docstrings
  - Use one consistent [INFO]/[ERROR]/[RESULT] logging pattern
  - Protect optional imports and add installation hints
  - Improve feedback to users throughout all samples

- **session01/chat_bootstrap.py**:
  - Improve client initialization with full error messages
  - Improve streaming error handling with chunk validation
  - Add better exception handling when service no dey available

- **session02/rag_pipeline.py**:
  - Add import guards for sentence-transformers with installation hints
  - Improve error handling for embedding and generation operations
  - Improve output formatting with organized results

- **session02/rag_eval_ragas.py**:
  - Protect optional imports (ragas, datasets) with error messages wey easy for users to understand
  - Add error handling for evaluation metrics
  - Improve output formatting for evaluation results

- **session03/benchmark_oss_models.py**:
  - Set am up make e fit continue if something fail (continues when models fail)
  - Add detailed progress reports and error handling for each model
  - Improve statistics calculation with full error recovery

- **session04/model_compare.py**:
  - Add type hints (Tuple return types)
  - Improve output formatting with organized JSON results
  - Add error handling for each model and recovery

- **session05/agents_orchestrator.py**:
  - Improve Agent.act() with full docstrings
  - Add pipeline error handling with logging for each stage
  - Improve memory management and state tracking

- **session06/models_router.py**:
  - Improve function documentation for all routing components
  - Add detailed logging inside route() function
  - Improve test output with organized results

- **session06/models_pipeline.py**:
  - Add error handling to chat() helper function
  - Improve pipeline() with stage logging and progress reports
  - Improve main() with full error recovery

### Docs - Improve Workshop Documentation
- Update main README.md with Workshop section to highlight hands-on learning path
- Improve STUDY_GUIDE.md with full Workshop section, including:
  - Learning objectives and study focus areas
  - Questions for self-assessment
  - Hands-on exercises with time estimates
  - Time allocation for focused and part-time study
  - Add Workshop to progress tracking template
- Update time allocation guide from 20 hours to 30 hours (including Workshop)
- Add Workshop sample descriptions and learning outcomes to README

### Fix
- Fix inconsistent error handling patterns across Workshop samples
- Fix optional dependency import errors with proper guards
- Fix missing type hints in important functions
- Fix not enough user feedback when errors happen
- Fix validation issues with full testing setup

---

## 2025-09-23

### Wetin change - Big modernization of Module 08
- **Full alignment wit Microsoft Foundry-Local repository patterns**
  - Update all code examples make dem use modern `FoundryLocalManager` and OpenAI SDK integration
  - Replace old manual `requests` calls wit correct SDK usage
  - Align implementation patterns wit official Microsoft documentation and samples

- **Modernization of 05.AIPoweredAgents.md**:
  - Update multi-agent orchestration make e use modern SDK patterns
  - Improve coordinator implementation wit advanced features (feedback loops, performance monitoring)
  - Add full error handling and service health checks
  - Integrate correct references to local samples (`samples/05/multi_agent_orchestration.ipynb`)
  - Update function calling examples make dem use modern `tools` parameter instead of old `functions`
  - Add production-ready patterns wit monitoring and statistics tracking

- **Complete rewrite of 06.ModelsAsTools.md**:
  - Replace basic tool registry wit intelligent model router implementation
  - Add keyword-based model selection for different types of tasks (general, reasoning, code, creative)
  - Integrate environment-based configuration wit flexible model assignment
  - Improve am wit full service health monitoring and error handling
  - Add production deployment patterns wit request monitoring and performance tracking
  - Align am wit local implementation inside `samples/06/router.py` and `samples/06/model_router.ipynb`

- **Improve documentation structure**:
  - Add overview sections wey highlight modernization and SDK alignment
  - Improve am wit emojis and better formatting so e go easy to read
  - Add correct references to local sample files throughout the documentation
  - Include production-ready implementation guidance and best practices

### Add
- Full overview sections for Module 08 files wey highlight modern SDK integration
- Architecture highlights wey show advanced features (multi-agent systems, intelligent routing)
- Direct references to local sample implementations so people fit try am hands-on
- Production deployment guidance wit monitoring and error handling patterns
- Interactive Jupyter notebook examples wit advanced features and benchmarks

### Fix
- Differences between documentation and the actual sample implementations
- Old SDK usage patterns throughout Module 08
- Missing references to the full local sample library
- Different implementation approaches across different sections

---

## 2025-09-18

### Add
- Module 08: Microsoft Foundry Local – Complete Developer Toolkit
  - Six sessions: setup, Azure AI Foundry integration, open-source models, cutting-edge demos, agents, and models-as-tools
  - Runnable samples inside `Module08/samples/01`–`06` wit Windows cmd instructions
    - `01` REST quick chat (`chat_quickstart.py`)
    - `02` SDK quickstart wit OpenAI/Foundry Local and Azure OpenAI support (`sdk_quickstart.py`)
    - `03` CLI list-and-bench (`list_and_bench.cmd`)
    - `04` Chainlit demo (`app.py`)
    - `05` Multi-agent orchestration (`python -m samples.05.agents.coordinator`)
    - `06` Models-as-Tools router (`router.py`)
- Add Azure OpenAI support to Session 2 SDK sample wit environment variable configuration
- `.vscode/settings.json` to point to `Module08/.venv` and improve Python analysis resolution
- `.env` wit `PYTHONPATH` hint for VS Code/Pylance awareness

### Change
- Set default model to `phi-4-mini` throughout Module 08 docs and samples; remove all remaining `phi-3.5` mentions inside Module 08
- Router (`Module08/samples/06/router.py`) improvements:
  - Find endpoint through `foundry service status` wit regex parsing
  - `/v1/models` health check when e start
  - Model registry wey environment fit configure (`GENERAL_MODEL`, `REASONING_MODEL`, `CODE_MODEL`, `TOOL_REGISTRY` JSON)
- Update requirements: `Module08/requirements.txt` now get `openai` (alongside `requests`, `chainlit`)
- Make Chainlit sample guidance clearer and add troubleshooting; resolve imports through workspace settings

### Fix
- Solve import issues:
  - Router no longer depend on non-existent `utils` module; functions dey inline
  - Coordinator use relative import (`from .specialists import ...`) and dem run am through module path
  - VS Code/Pylance configuration to resolve `chainlit` and package imports
- Correct small typo inside `STUDY_GUIDE.md` and add Module 08 coverage

### Remove
- Delete unused `Module08/infra/obs.py` and remove the empty `infra/` directory; keep observability patterns as optional for docs

### Move
- Bring Module 08 demos together under `Module08/samples` wit folders wey get session numbers
  - Move Chainlit app to `samples/04`
  - Move agents to `samples/05` and add `__init__.py` files for package resolution

### Docs
- Make Module 08 session docs and all sample READMEs richer wit Microsoft Learn and trusted vendor references
- `Module08/README.md` update am wit Samples Overview, router configuration, and validation tips
- `Module07/README.md` Check Windows Foundry Local section against Learn docs
- `STUDY_GUIDE.md` update am:
  - Add Module 08 to overview, schedules, progress tracker
  - Add full References section (Foundry Local, Azure AI, Olive, ONNX Runtime, OpenVINO, MLX, Llama.cpp, vLLM, Ollama, AI Toolkit, Windows ML)

---

## History (summary)
- Set up course architecture and modules (Modules 01–07)
- Keep improving content, standardize formatting, and add case studies
- Expand coverage of optimization frameworks (Llama.cpp, Olive, OpenVINO, Apple MLX)

## Wetin never release / Backlog (proposals)
- Optional smoke tests for each sample to confirm say Foundry Local dey available
- Review translations so model references match (for example, `phi-4-mini`) where e make sense
- Add small pyright config if teams prefer strictness across the whole workspace

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->