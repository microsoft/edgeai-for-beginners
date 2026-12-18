# Workshop Notebook dem

> **Jupyter Notebook wey you fit use interactively learn Edge AI by doing**
>
> Na tutorial wey you fit follow gradually at your own pace, from basic chat completions reach advanced multi-agent systems, using Microsoft Foundry Local and Small Language Models.

---

## 📖 Introduction

Welcome to di **EdgeAI for Beginners Workshop Notebooks** collection. Dis interactive Jupyter notebook dem go give you practical learning experience wey you go write, run, and test Edge AI code as e dey happen.

### Why Jupyter Notebook?

Unlike regular tutorial dem, dis notebook dem get:

- **Interactive Learning**: Run code cells and see result sharp-sharp
- **Experimentation**: Change parameters and watch wetin change immediately
- **Documentation**: Explanation and markdown cells wey dey inside go guide you through di concepts
- **Reproducibility**: Complete working examples wey you fit use as reference and reuse
- **Visualization**: See performance metrics, embeddings, and results inside di notebook

### Wetin Make Dis Notebook Dem Special?

Dem design each notebook to follow **best practice wey ready for production**:

✅ **Complete Error Handling** - Graceful fallback and error message wey explain wetin happen  
✅ **Type Hints & Documentation** - Clear function signatures and docstrings  
✅ **Performance Monitoring** - Tracking of token usage and latency measurement  
✅ **Modular Design** - Reusable patterns wey you fit adapt for your project dem  
✅ **Gradual Complexity** - E dey build systematically on wetin you learn for previous sessions

---

## 🎯 Learning Objectives

### Main Skills Wey You Go Develop

As you dey work through dis notebook dem, you go master:

1. **Managing Local AI Service**
   - Configure and manage Microsoft Foundry Local services
   - Choose and load model wey fit your hardware
   - Monitor resource usage and improve performance
   - Handle service discovery and health checking

2. **Developing AI Application**
   - Implement OpenAI-compatible chat completions locally
   - Build streaming interface for better user experience
   - Design effective prompts for Small Language Models
   - Add local models to applications

3. **Retrieval Augmented Generation (RAG)**
   - Create semantic search with vector embeddings
   - Make LLM responses rely on documents for specific area
   - Check RAG quality with RAGAS metrics
   - Scale from prototype reach production

4. **Improve Performance**
   - Benchmark plenty models systematically
   - Measure latency, throughput, and time to first token
   - Compare Small Language Models with Large Language Models
   - Choose best model based on performance/and quality trade-off

5. **Multi-Agent Orchestration**
   - Design agents wey specialize for different tasks
   - Set up agent memory and context management
   - Coordinate plenty agents for complex workflows
   - Build coordinator patterns so agents fit work together

6. **Intelligent Model Routing**
   - Set up intent detection and pattern matching
   - Automatically send queries go di right models
   - Build pipeline wey get plenty steps (plan → execute → refine)
   - Design model-as-tools architecture wey fit scale

---

## 🎓 Learning Outcomes

### Wetin You Go Build

| Notebook | Wetin You Go Make | Skills Wey E Show | Difficulty |
|----------|-------------|---------------------|------------|
| **Session 01** | Chat app wey get streaming | Service setup, basic completions, streaming UX | ⭐ Beginner |
| **Session 02 (RAG)** | RAG pipeline wey get evaluation | Embeddings, semantic search, quality metrics | ⭐⭐ Intermediate |
| **Session 02 (Eval)** | RAG quality evaluator | RAGAS metrics, systematic evaluation | ⭐⭐ Intermediate |
| **Session 03** | Benchmark for plenty models | Performance measurement, model comparison | ⭐⭐ Intermediate |
| **Session 04** | SLM and LLM comparator | Trade-off analysis, optimization strategies | ⭐⭐⭐ Advanced |
| **Session 05** | Multi-agent orchestrator | Agent design, memory, coordination | ⭐⭐⭐ Advanced |
| **Session 06 (Router)** | Intelligent routing system | Intent detection, model selection | ⭐⭐⭐ Advanced |
| **Session 06 (Pipeline)** | Pipeline wey get plenty steps | Plan/execute/refine workflows | ⭐⭐⭐ Advanced |

### How Skill Go Improve

```
Session 01 ────► Session 02 ────► Session 03 ────► Session 04 ────► Session 05-06
   Basic            RAG             Benchmarking      Comparison      Multi-Agent
   Chat             Systems         & Performance     & Optimization  Orchestration
   
Foundation    │   Intermediate   │   Advanced       │   Expert
──────────────┴──────────────────┴──────────────────┴──────────────►
```

---

## 📅 Workshop Schedule

### 🚀 Half-Day Workshop (3.5 hours)

**E good for: Team training sessions, hackathons, conference workshop dem**

| Time | Duration | Session | Topics | Activities |
|------|----------|---------|--------|------------|
| **0:00** | 30 min | Setup & Intro | Environment setup, Foundry Local installation | Install dependencies, confirm say setup don work |
| **0:30** | 30 min | Session 01 | Basic chat completions, streaming | Run notebook, change prompts |
| **1:00** | 45 min | Session 02 | RAG pipeline, embeddings, evaluation | Build RAG system, test queries |
| **1:45** | 15 min | Break | ☕ Coffee and questions | — |
| **2:00** | 30 min | Session 03 | Benchmark for plenty models | Compare 3+ models |
| **2:30** | 30 min | Session 04 | SLM and LLM trade-off | Analyze performance/quality |
| **3:00** | 30 min | Session 05-06 | Multi-agent systems and routing | Explore advanced patterns |

**Wetin You Go Get**: People wey attend go leave with 6 working Edge AI applications and code patterns wey ready for production.

---

### 🎓 Full-Day Workshop (6 hours)

**E good for: Deep training, bootcamps, university courses**

| Time | Duration | Session | Topics | Activities |
|------|----------|---------|--------|------------|
| **0:00** | 45 min | Setup & Theory | Environment setup, Edge AI fundamentals | Install, confirm say e work, discuss use cases |
| **0:45** | 45 min | Session 01 | Deep dive into chat completions | Implement basic and streaming chat |
| **1:30** | 30 min | Break | ☕ Coffee and networking | — |
| **2:00** | 60 min | Session 02 (Both) | RAG pipeline + RAGAS evaluation | Build complete RAG system |
| **3:00** | 30 min | Hands-On Lab 1 | Custom RAG for your area | Use am on your own documents |
| **3:30** | 30 min | Lunch | 🍽️ | — |
| **4:00** | 45 min | Session 03 | Benchmarking method | Systematic model comparison |
| **4:45** | 45 min | Session 04 | Optimization strategies | SLM and LLM analysis |
| **5:30** | 60 min | Session 05-06 | Advanced orchestration | Multi-agent systems, routing |
| **6:30** | 30 min | Hands-On Lab 2 | Build your own agent system | Design your own orchestrator |

**Wetin You Go Get**: Deep understanding of Edge AI patterns plus 2 custom projects.

---

### 📚 Learn At Your Own Pace (2 weeks)

**E good for: People wey dey learn alone, online courses, self-study**

#### Week 1: Foundations (6 hours)

| Day | Focus | Duration | Notebook dem | Homework |
|-----|-------|----------|-----------|----------|
| **Mon** | Setup & Basics | 1.5 hrs | Session 01 | Change prompts, test streaming |
| **Wed** | RAG Fundamentals | 2 hrs | Session 02 (both) | Add your own documents |
| **Fri** | Benchmarking | 1.5 hrs | Session 03 | Compare more models |
| **Sat** | Review & Practice | 1 hr | All Week 1 | Finish exercises, fix bugs |

#### Week 2: Advanced (5 hours)

| Day | Focus | Duration | Notebook dem | Homework |
|-----|-------|----------|-----------|----------|
| **Mon** | Optimization | 1.5 hrs | Session 04 | Write down trade-off dem |
| **Wed** | Multi-Agent Systems | 2 hrs | Session 05 | Design custom agents |
| **Fri** | Intelligent Routing | 1.5 hrs | Session 06 (both) | Build routing logic |
| **Sat** | Final Project | 2 hrs | Integration | Combine plenty patterns |

**Wetin You Go Get**: Mastery of Edge AI patterns plus portfolio project.

---

## 📔 Notebook Descriptions

### 📘 Session 01: Chat Bootstrap
**File**: `session01_chat_bootstrap.ipynb`  
**Duration**: 20-30 minutes  
**Prerequisites**: Nothing  
**Difficulty**: ⭐ Beginner

**Wetin You Go Learn**:
- Install and configure Foundry Local Python SDK
- Use `FoundryLocalManager` for automatic service discovery
- Implement basic chat completions with OpenAI-compatible API
- Build streaming responses for better user experience
- Handle errors and service no dey available smoothly

**Main Concepts**: Service management, chat completions, streaming, error handling

**Wetin You Go Build**: Interactive chat application wey support streaming

---

### 📗 Session 02: RAG Pipeline
**File**: `session02_rag_pipeline.ipynb`  
**Duration**: 30-45 minutes  
**Prerequisites**: Session 01  
**Difficulty**: ⭐⭐ Intermediate

**Wetin You Go Learn**:
- Implement Retrieval Augmented Generation (RAG) pattern
- Create vector embeddings with sentence-transformers
- Build semantic search with cosine similarity
- Make LLM responses rely on documents for your area
- Handle optional dependencies with import guards

**Main Concepts**: RAG architecture, embeddings, semantic search, vector similarity

**Wetin You Go Build**: Question-answering system wey use documents as source

---

### 📗 Session 02: RAG Evaluation with RAGAS
**File**: `session02_rag_eval_ragas.ipynb`  
**Duration**: 30-45 minutes  
**Prerequisites**: Session 02 RAG Pipeline  
**Difficulty**: ⭐⭐ Intermediate

**Wetin You Go Learn**:
- Evaluate RAG quality with standard metrics wey industry dey use
- Measure context relevance, answer relevance, faithfulness
- Use RAGAS framework for systematic evaluation
- Find and fix RAG quality problems
- Build evaluation datasets for your area

**Main Concepts**: RAG evaluation, RAGAS metrics, quality measurement, systematic testing

**Wetin You Go Build**: RAG quality evaluation framework

---

### 📙 Session 03: Benchmark OSS Models
**File**: `session03_benchmark_oss_models.ipynb`  
**Duration**: 30-45 minutes  
**Prerequisites**: Session 01  
**Difficulty**: ⭐⭐ Intermediate

**Wetin You Go Learn**:
- Benchmark plenty models systematically
- Measure latency, throughput, time to first token
- Set up graceful fallback if model fail
- Compare performance across model families
- Show and analyze benchmark results

**Main Concepts**: Performance benchmarking, latency measurement, model comparison, statistical analysis

**Wetin You Go Build**: Benchmark suite for plenty models

---

### 📙 Session 04: Model Comparison (SLM vs LLM)
**File**: `session04_model_compare.ipynb`  
**Duration**: 30-45 minutes  
**Prerequisites**: Sessions 01, 03  
**Difficulty**: ⭐⭐⭐ Advanced

**Wetin You Go Learn**:
- Compare Small Language Models with Large Language Models
- Analyze performance and quality trade-off
- Measure metrics wey show how good model fit edge devices
- Choose best models for deployment limits
- Write down how to choose model

**Main Concepts**: Model selection, trade-off analysis, optimization strategies, deployment planning

**Wetin You Go Build**: SLM and LLM comparison framework

---

### 📕 Session 05: Multi-Agent Orchestrator
**File**: `session05_agents_orchestrator.ipynb`  
**Duration**: 45-60 minutes  
**Prerequisites**: Sessions 01-02  
**Difficulty**: ⭐⭐⭐ Advanced

**Wetin You Go Learn**:
- Design agents wey specialize for different tasks
- Set up agent memory and context management
- Build coordinator patterns so agents fit work together
- Handle agent communication and handoffs
- Monitor multi-agent system performance

**Main Concepts**: Agent architecture, coordinator patterns, memory management, agent orchestration

**Wetin You Go Build**: Multi-agent system with coordinator and specialists

---

### 📕 Session 06: Model Router
**File**: `session06_models_router.ipynb`  
**Duration**: 30-45 minutes  
**Prerequisites**: Sessions 01, 03  
**Difficulty**: ⭐⭐⭐ Advanced

**Wetin You Go Learn**:
- Set up intent detection and pattern matching
- Build model routing wey use keywords
- Automatically send queries go di right models
- Configure multi-model registries
- Monitor routing decisions and performance

**Main Concepts**: Intent detection, model routing, pattern matching, intelligent selection

**Wetin You Go Build**: Intelligent model routing system

---

### 📕 Session 06: Multi-Step Pipeline
**File**: `session06_models_pipeline.ipynb`  
**Duration**: 30-45 minutes  
**Prerequisites**: Sessions 01, 06 Router  
**Difficulty**: ⭐⭐⭐ Advanced

**Wetin You Go Learn**:
- Build AI pipeline wey get plenty steps (plan → execute → refine)
- Add router for intelligent model selection
- Set up pipeline error handling and recovery
- Monitor pipeline performance and stages
- Design model-as-tools architecture wey fit scale

**Main Concepts**: Pipeline architecture, multi-stage processing, error recovery, scalability patterns

**Wetin You Go Build**: Intelligent pipeline wey get plenty steps and routing

---

## 🚀 How to Start

### Prerequisites

**System requirements**:
- **OS**: Windows 10/11, macOS 11+, abi Linux (Ubuntu 20.04+)
- **RAM**: 8GB minimum, 16GB+ na wetin we recommend
- **Storage**: Make 10GB+ free space dey for models
- **Hardware**: CPU wey get AVX2; GPU (CUDA, Qualcomm NPU) optional

**Software requirements**:
- **Python 3.11+** wey get pip
- **Jupyter Notebook** or **VS Code** wey get Jupyter extension
- **Microsoft Foundry Local** don install am and configure am
- **Git** (to clone repository)

### Steps to install am

#### 1. Install Foundry Local

**Windows**:
```cmd
winget install Microsoft.FoundryLocal
```

**macOS**:
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Check say installation don work**:
```bash
foundry --version
```

#### 2. Set up Python environment

```bash
# Navigate to Workshop directory
cd Workshop

# Create virtual environment
python -m venv .venv

# Activate virtual environment
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

#### 3. Start Foundry Local

```bash
# Load a model (auto-downloads if needed)
foundry run phi-4-mini

# Verify service is running
foundry server status
```

#### 4. Open Jupyter

```bash
# Start Jupyter Notebook
jupyter notebook notebooks/

# Or use VS Code with Jupyter extension
code notebooks/
```

### Quick check

Run this one for Python cell to check say setup don work:

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
import openai

# Initialize SDK and the optional OpenAI-compatible web service.
config = Configuration(
    app_name="edgeai-for-beginners-workshop",
    web=Configuration.WebService(urls="http://127.0.0.1:0"),
)
FoundryLocalManager.initialize(config)
manager = FoundryLocalManager.instance

# Resolve and load the catalog model.
model = manager.catalog.get_model("phi-4-mini")
if model is None:
    raise ValueError("Model 'phi-4-mini' was not found in the catalog")
model.download()
model.load()
manager.start_web_service()

# Configure OpenAI client
client = openai.OpenAI(
    base_url=f"{manager.urls[0].rstrip('/')}/v1",
    api_key="none"
)

# Test chat completion
response = client.chat.completions.create(
    model=model.id,
    messages=[{"role": "user", "content": "Hello!"}]
)

print(response.choices[0].message.content)
```

**Wetin you suppose see**: A greeting response from the local model.

---

## 📝 Better ways to run workshop

### For instructors

**Before the workshop**:
- ✅ Send installation instructions one week before
- ✅ Test all notebooks for the hardware wey dem go use
- ✅ Prepare guide to solve common problems
- ✅ Keep backup models ready (phi-3.5-mini if phi-4-mini no work)
- ✅ Set up shared chat channel for questions

**During the workshop**:
- ✅ Start with quick environment check (5 minutes)
- ✅ Share resources to solve problems immediately
- ✅ Encourage people to experiment and make changes
- ✅ Use breaks well (after every 2 sessions)
- ✅ Make TAs dey available to help people one-on-one

**After the workshop**:
- ✅ Share complete working notebooks and solutions
- ✅ Give links to more resources
- ✅ Create survey to get feedback and improve
- ✅ Arrange office hours for follow-up questions

### For learners

**Make your learning better**:
- ✅ Finish setup before workshop start
- ✅ Run every code cell by yourself (no just read am)
- ✅ Experiment with parameters and prompts
- ✅ Write down wetin you learn and any tricky parts
- ✅ Ask questions when you stuck (e fit be say other people get the same question)

**Common mistakes wey you suppose avoid**:
- ❌ No skip the order to run cells (run dem one after another)
- ❌ No read error messages well
- ❌ No rush through without understanding
- ❌ No ignore markdown explanations
- ❌ No forget to save the notebooks wey you change

**Tips to debug**:
1. **Service no dey run**: Check `foundry server status`
2. **Import errors**: Check say virtual environment don activate
3. **Model no dey**: Run `foundry model list` to list models wey don load
4. **Performance slow**: Check RAM usage, close other apps
5. **Results no be wetin you expect**: Restart kernel and run all cells from the beginning

---

## 🔗 More resources

### Workshop materials

- **[Main workshop guide](../Readme.md)** - Overview, learning objectives, career outcomes
- **[Python samples](../../../../Workshop/samples)** - Python scripts wey match each session
- **[Session guides](../../../../Workshop)** - Detailed markdown guides (Session01-06)
- **[Scripts](../../../../Workshop/scripts)** - Tools to validate and test
- **[Troubleshooting](./TROUBLESHOOTING.md)** - Common problems and solutions
- **[Quick start](./quickstart.md)** - Guide to start sharp sharp

### Documentation

- **[Foundry Local Docs](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)** - Official Microsoft documentation
- **[OpenAI Python SDK](https://github.com/openai/openai-python)** - OpenAI SDK reference
- **[Sentence Transformers](https://www.sbert.net/)** - Documentation for embedding models
- **[RAGAS Framework](https://docs.ragas.io/)** - Metrics to evaluate RAG

### Community

- **[GitHub Discussions](https://github.com/microsoft/edgeai-for-beginners/discussions)** - Ask questions, share projects
- **[Azure AI Foundry Discord](https://discord.com/invite/ByRwuEEgH4)** - Real-time community support
- **[Stack Overflow](https://stackoverflow.com/questions/tagged/foundry-local)** - Technical Q&A

---

## 🎯 Recommendations for learning path

### Beginner path (Start here)

1. **Session 01** - Chat Bootstrap
2. **Session 02** - RAG Pipeline
3. **Session 03** - Benchmark Models

**Time**: ~2 hours | **Focus**: Basic patterns

---

### Intermediate path

1. Finish Beginner path
2. **Session 02** - RAG Evaluation
3. **Session 04** - Model Comparison

**Time**: ~4 hours | **Focus**: Quality and optimization

---

### Advanced path (Full workshop)

1. Finish Intermediate path
2. **Session 05** - Multi-Agent Orchestrator
3. **Session 06** - Model Router
4. **Session 06** - Multi-Step Pipeline

**Time**: ~6 hours | **Focus**: Patterns for production

---

### Custom project path

1. Finish Beginner path (Sessions 01-03)
2. Choose ONE advanced session based on wetin you wan do:
   - **To build RAG app?** → Session 02 Evaluation
   - **To make performance better?** → Session 04 Comparison
   - **Complex workflows?** → Session 05 Orchestrator
   - **Scalable architecture?** → Session 06 Router + Pipeline

**Time**: ~3 hours | **Focus**: Skills for your specific project

---

## 📊 Success measurements

Track your progress with these milestones:

- [ ] **Setup don complete** - Foundry Local dey run, all dependencies don install
- [ ] **First chat** - Session 01 don complete, streaming chat dey work
- [ ] **RAG don build** - Session 02 don complete, document QA system dey work
- [ ] **Models don benchmark** - Session 03 don complete, performance data don collect
- [ ] **Trade-offs don analyze** - Session 04 don complete, model selection criteria don document
- [ ] **Agents don orchestrate** - Session 05 don complete, multi-agent system dey work
- [ ] **Routing don implement** - Session 06 don complete, intelligent model selection dey work
- [ ] **Custom project** - Use workshop patterns for your own use case

---

## 🤝 Contributing

You see problem or get suggestion? We welcome contributions!

- **Report problems**: [GitHub Issues](https://github.com/microsoft/edgeai-for-beginners/issues)
- **Suggest improvements**: [GitHub Discussions](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **Send PRs**: Follow [Contributing Guidelines](../../AGENTS.md)

---

## 📄 License

This workshop dey inside the [EdgeAI for Beginners](https://github.com/microsoft/edgeai-for-beginners) repository and dem license am under the [MIT License](../../../../LICENSE).

---

**You ready to build Edge AI applications wey fit work for production?**  
**Start with [Session 01: Chat Bootstrap](./session01_chat_bootstrap.ipynb) →**

---

*Last Updated: October 8, 2025 | Workshop Version: 2.0*

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->