# EdgeAI for Beginners - Workshop

> **Hands-On Learning Path for Building Production-Ready Edge AI Applications**
>
> Master local AI deployment with Microsoft Foundry Local, from first chat completion to multi-agent orchestration in 6 progressive sessions.

---

## 🎯 Introduction

Welcome to the **EdgeAI for Beginners Workshop** - your practical, hands-on guide to building intelligent applications wey dey run completely for local hardware. Dis workshop dey turn theoretical Edge AI concepts into real-world skills through exercises wey dey get harder small small, using Microsoft Foundry Local and Small Language Models (SLMs).

### Why This Workshop?

**The Edge AI Revolution Don Reach**

Organizations around the world dey shift from AI wey depend on cloud to edge computing for three important reasons:

1. **Privacy & Compliance** - Process sensitive data locally without sending am through cloud (HIPAA, GDPR, financial regulations)
2. **Performance** - Remove network delay (50-500ms local vs 500-2000ms cloud round-trip)
3. **Cost Control** - Remove API cost wey dey charge per token and scale without cloud expenses

**But Edge AI No Be the Same**

To run AI on-premises, you need new skills:
- Model selection and optimization for limited resources
- Local service management and hardware acceleration
- Prompt engineering for smaller models
- Production deployment patterns for edge devices

**Dis Workshop Go Give You Those Skills**

Across six focused sessions, you go move from basic local chat sample to model comparison, retrieval, and multi-agent patterns. Choose optional exercises based on your setup and the time wey you get.

---

## 📚 Learning Objectives

After you complete dis workshop, you go fit:

### Main Skills
1. **Deploy and Manage Local AI Services**
   - Install and configure Microsoft Foundry Local
   - Choose models wey fit edge deployment
   - Manage model lifecycle (download, load, cache)
   - Monitor resource usage and improve performance

2. **Build AI-Powered Applications**
   - Use OpenAI-compatible chat completions locally
   - Design effective prompts for Small Language Models
   - Handle streaming responses for better user experience
   - Add local models to applications wey you already get

3. **Create RAG (Retrieval Augmented Generation) Systems**
   - Build semantic search with embeddings
   - Make LLM responses use knowledge for specific domain
   - Check RAG quality with metrics wey industry dey use
   - Grow from prototype reach production

4. **Improve Model Performance**
   - Benchmark different models for your use case
   - Measure latency, throughput, and first-token time
   - Choose the best models based on speed/quality tradeoffs
   - Compare SLM vs LLM trade-offs for real situations

5. **Coordinate Multi-Agent Systems**
   - Design agents wey get different roles for different tasks
   - Use agent memory and manage context
   - Coordinate agents for complex workflows
   - Route requests smartly across different models

6. **Deploy Solutions Wey Ready for Production**
   - Use error handling and retry logic
   - Monitor token usage and system resources
   - Build scalable architectures with model-as-tools patterns
   - Plan how to move from edge to hybrid (edge + cloud)

---

## 🎓 Learning Outcomes

### Wetin You Go Build

By the time you finish dis workshop, you go don create:

| Session | Wetin You Go Deliver | Skills Wey You Go Show |
|---------|-------------|---------------------|
| **1** | Chat application with streaming | Service setup, basic completions, streaming UX |
| **2** | RAG system with evaluation | Embeddings, semantic search, quality metrics |
| **3** | Multi-model benchmark suite | Performance measurement, model comparison |
| **4** | SLM vs LLM comparator | Trade-off analysis, optimization strategies |
| **5** | Multi-agent orchestrator | Agent design, memory management, coordination |
| **6** | Intelligent routing system | Intent detection, model selection, scalability |

### Skills Matrix

| Skill Level | Session 1-2 | Session 3-4 | Session 5-6 |
|-------------|-------------|-------------|-------------|
| **Beginner** | ✅ Setup and basics | ⚠️ E go challenge you | ❌ E pass your level for now |
| **Intermediate** | ✅ Quick review | ✅ Main learning | ⚠️ Extra challenge |
| **Advanced** | ✅ You go move through am easily | ✅ Improve am | ✅ Production patterns |

### Skills Wey Go Prepare You for Career

**After dis workshop, you go ready to:**

✅ **Build Applications Wey Put Privacy First**
- Healthcare apps wey dey handle PHI/PII locally
- Financial services wey get compliance requirements
- Government systems wey need data sovereignty

✅ **Optimize for Edge Environments**
- IoT devices wey get limited resources
- Mobile applications wey fit work offline first
- Real-time systems wey need low latency

✅ **Design Smart Architectures**
- Multi-agent systems for complex workflows
- Hybrid edge-cloud deployments
- AI infrastructure wey dey reduce cost

✅ **Lead Edge AI Projects**
- Check whether Edge AI fit work for projects
- Choose models and frameworks wey fit
- Design scalable local AI solutions

---

## 🗺️ Workshop Structure

### Session Overview (6 Sessions × 30 Minutes = 3 Hours)

| Session | Topic | Focus | Duration |
|---------|-------|-------|----------|
| **1** | Getting Started with Foundry Local | Install, check say e work, first completions | 30 min |
| **2** | Building AI Solutions with RAG | Prompt engineering, embeddings, evaluation | 30 min |
| **3** | Open Source Models | Model discovery, benchmarking, selection | 30 min |
| **4** | Cutting Edge Models | SLM vs LLM, optimization, frameworks | 30 min |
| **5** | AI-Powered Agents | Agent design, orchestration, memory | 30 min |
| **6** | Models as Tools | Routing, chaining, scaling strategies | 30 min |

---

## 🚀 Quick Start

### Wetin You Need Before You Start

**System Requirements:**
- **OS**: Windows 10/11, macOS 11+, or Linux (Ubuntu 20.04+)
- **RAM**: 8GB minimum, 16GB+ recommended
- **Storage**: 10GB+ free space for models
- **CPU**: Modern processor wey support AVX2
- **GPU** (optional): CUDA-compatible or Qualcomm NPU for acceleration

**Software Requirements:**
- **Python 3.11+** ([Download](https://www.python.org/downloads/))
- **Microsoft Foundry Local** ([Installation Guide](#1-install-foundry-local))
- **Git** ([Download](https://git-scm.com/downloads))
- **Visual Studio Code** (recommended) ([Download](https://code.visualstudio.com/))

### Setup for 3 Steps

#### 1. Install Foundry Local

**Windows:**
```powershell
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Check Installation:**
```bash
foundry --version
foundry server status
```

**Start Foundry Local for dis example with clear port**

```bash
# Choose a port for this example; Foundry Local may otherwise use a dynamic port.
foundry server start --port 58123

# Or use a different port
foundry server start --port 58000
```

**Check say e dey work:**
```bash
# Check service status
foundry server status

# Test the endpoint
curl http://127.0.0.1:58123/v1/models
```
**Find Models Wey Dey Available**
To see which models dey available for your Foundry Local instance, you fit query the models endpoint:

```bash
# cmd/bash/powershell
foundry model list
```

Using Web Endpoint 

```bash
# Windows PowerShell
powershell -Command "Invoke-RestMethod -Uri 'http://127.0.0.1:58123/v1/models' -Method Get"

# Or using curl (if available)
curl http://127.0.0.1:58123/v1/models
```

#### 2. Clone Repository & Install Dependencies

```bash
# Clone repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners/Workshop

# Create virtual environment
python -m venv .venv

# Activate virtual environment
# Windows:
.\.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

#### 3. Run Your First Sample

```bash
# Start Foundry Local and load a model
foundry run phi-4-mini

# Run the chat bootstrap sample
cd samples
python -m session01.chat_bootstrap "What is edge AI?"
```

**✅ Success!** You suppose see streaming response wey talk about edge AI.

---

## 📦 Workshop Resources

### Python Samples

Examples wey dey get harder small small and show each concept by doing:

| Session | Sample | Description | Run Time |
|---------|--------|-------------|----------|
| 1 | [`chat_bootstrap.py`](../../../Workshop/samples/session01/chat_bootstrap.py) | Basic and streaming chat | ~30s |
| 2 | [`rag_pipeline.py`](../../../Workshop/samples/session02/rag_pipeline.py) | RAG with embeddings | ~45s |
| 2 | [`rag_eval_ragas.py`](../../../Workshop/samples/session02/rag_eval_ragas.py) | RAG quality evaluation | ~60s |
| 3 | [`benchmark_oss_models.py`](../../../Workshop/samples/session03/benchmark_oss_models.py) | Multi-model benchmarking | ~2-3m |
| 4 | [`model_compare.py`](../../../Workshop/samples/session04/model_compare.py) | SLM vs LLM comparison | ~45s |
| 5 | [`agents_orchestrator.py`](../../../Workshop/samples/session05/agents_orchestrator.py) | Multi-agent system | ~60s |
| 6 | [`models_router.py`](../../../Workshop/samples/session06/models_router.py) | Intent-based routing | ~45s |
| 6 | [`models_pipeline.py`](../../../Workshop/samples/session06/models_pipeline.py) | Multi-step pipeline | ~60s |

### Jupyter Notebooks

Explore interactively with explanations and visualizations:

| Session | Notebook | Description | Difficulty |
|---------|----------|-------------|------------|
| 1 | [`session01_chat_bootstrap.ipynb`](./notebooks/session01_chat_bootstrap.ipynb) | Chat basics and streaming | ⭐ Beginner |
| 2 | [`session02_rag_pipeline.ipynb`](./notebooks/session02_rag_pipeline.ipynb) | Build RAG system | ⭐⭐ Intermediate |
| 2 | [`session02_rag_eval_ragas.ipynb`](./notebooks/session02_rag_eval_ragas.ipynb) | Evaluate RAG quality | ⭐⭐ Intermediate |
| 3 | [`session03_benchmark_oss_models.ipynb`](./notebooks/session03_benchmark_oss_models.ipynb) | Model benchmarking | ⭐⭐ Intermediate |
| 4 | [`session04_model_compare.ipynb`](./notebooks/session04_model_compare.ipynb) | Model comparison | ⭐⭐ Intermediate |
| 5 | [`session05_agents_orchestrator.ipynb`](./notebooks/session05_agents_orchestrator.ipynb) | Agent orchestration | ⭐⭐⭐ Advanced |
| 6 | [`session06_models_router.ipynb`](./notebooks/session06_models_router.ipynb) | Intent routing | ⭐⭐⭐ Advanced |
| 6 | [`session06_models_pipeline.ipynb`](./notebooks/session06_models_pipeline.ipynb) | Pipeline orchestration | ⭐⭐⭐ Advanced |

### Documentation

Full guides and references:

| Document | Description | Use Am When |
|----------|-------------|----------|
| [QUICK_START.md](./QUICK_START.md) | Fast setup guide | If you dey start from scratch |
| [QUICK_REFERENCE.md](./QUICK_REFERENCE.md) | Command & API cheat sheet | If you need quick answers |
| [FOUNDRY_SDK_QUICKREF.md](./FOUNDRY_SDK_QUICKREF.md) | SDK patterns & examples | When you dey write code |
| [ENV_CONFIGURATION.md](./ENV_CONFIGURATION.md) | Environment variable guide | When you dey configure samples |
| [notebooks/TROUBLESHOOTING.md](./notebooks/TROUBLESHOOTING.md) | Common issues and how to fix dem | When you dey debug problems |

---

## 🎓 Learning Path Recommendations

### For Beginners (3-4 hours)
1. ✅ Session 1: Getting Started (focus on setup and basic chat)
2. ✅ Session 2: RAG Basics (skip evaluation at first)
3. ✅ Session 3: Simple Benchmarking (only 2 models)
4. ⏭️ Skip Sessions 4-6 for now
5. 🔄 Come back to Sessions 4-6 after you build your first application

### For Intermediate Developers (3 hours)
1. ⚡ Session 1: Quick setup check
2. ✅ Session 2: Complete RAG pipeline with evaluation
3. ✅ Session 3: Full benchmarking suite
4. ✅ Session 4: Model optimization
5. ✅ Sessions 5-6: Focus on architecture patterns

### For Advanced Practitioners (2-3 hours)
1. ⚡ Sessions 1-3: Quick review and check
2. ✅ Session 4: Deep dive into optimization
3. ✅ Session 5: Multi-agent architecture
4. ✅ Session 6: Production patterns and scaling
5. 🚀 Add More: Build custom routing logic and hybrid deployments

---

## Workshop Session Pack (Focused 30‑Minute Labs)

If you dey follow the condensed 6-session workshop format, use these special guides (each one dey match and add to the wider module docs wey dey above):

| Workshop Session | Guide | Main Focus |
|------------------|-------|------------|
| 1 | [Session01-GettingStartedFoundryLocal](./Session01-GettingStartedFoundryLocal.md) | Install, check, run phi & GPT-OSS-20B, acceleration |
| 2 | [Session02-BuildAISolutionsRAG](./Session02-BuildAISolutionsRAG.md) | Prompt engineering, RAG patterns, CSV & document grounding, migration |
| 3 | [Session03-OpenSourceModels](./Session03-OpenSourceModels.md) | Hugging Face integration, benchmarking, model selection |
| 4 | [Session04-CuttingEdgeModels](./Session04-CuttingEdgeModels.md) | SLM vs LLM, WebGPU, Chainlit RAG, ONNX acceleration |
| 5 | [Session05-AIPoweredAgents](./Session05-AIPoweredAgents.md) | Agent roles, memory, tools, orchestration |
| 6 | [Session06-ModelsAsTools](./Session06-ModelsAsTools.md) | Routing, chaining, scaling path to Azure |

Each session file get: abstract, wetin learners go sabi, 30-minute demo flow, starter project, validation checklist, troubleshooting, and links to official Foundry Local Python SDK.

### Sample Scripts

Install workshop dependencies (Windows):

```powershell
cd Workshop
py -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
```

macOS / Linux:

```bash
cd Workshop
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

If you dey run Foundry Local service on another (Windows) machine or VM from macOS, export the endpoint:

```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

| Session | Script(s) | Description |
|---------|-----------|-------------|
| 1 | `samples/session01/chat_bootstrap.py` | Set up service and stream chat |
| 2 | `samples/session02/rag_pipeline.py` | Basic RAG (in-memory embeddings) |
|   | `samples/session02/rag_eval_ragas.py` | RAG evaluation with ragas metrics |
| 3 | `samples/session03/benchmark_oss_models.py` | Benchmark latency and throughput for multiple models |
| 4 | `samples/session04/model_compare.py` | Compare SLM with LLM (latency and sample output) |
| 5 | `samples/session05/agents_orchestrator.py` | Two-agent research → editorial pipeline |
| 6 | `samples/session06/models_router.py` | Demo of intent-based routing |
|   | `samples/session06/models_pipeline.py` | Multi-step plan/execute/refine chain |

### Environment Variables (Common to All Samples)

| Variable | Wetin e do | Example |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | Default single model alias for basic samples | `qwen3-0.6b` |
| `SLM_ALIAS` / `LLM_ALIAS` | Choose SLM or bigger model for comparison | `qwen3-0.6b` / `qwen2.5-7b` |
| `BENCH_MODELS` | Comma-separated list of aliases to benchmark | `qwen2.5-0.5b,mistral-7b-v0.2` |
| `BENCH_ROUNDS` | How many times to repeat benchmark per model | `3` |
| `BENCH_PROMPT` | Prompt wey dem use for benchmarking | `Explain retrieval augmented generation briefly.` |
| `EMBED_MODEL` | Sentence-transformers embedding model | `sentence-transformers/all-MiniLM-L6-v2` |
| `RAG_QUESTION` | Change test query for RAG pipeline | `Why use RAG with local inference?` |
| `AGENT_QUESTION` | Change query for agents pipeline | `Explain why edge AI matters for compliance.` |
| `AGENT_MODEL_PRIMARY` | Model alias for research agent | `qwen3-0.6b` |
| `AGENT_MODEL_EDITOR` | Model alias for editor agent (fit dey different) | `gpt-oss-20b` |
| `SHOW_USAGE` | When `1`, e go print token usage for each completion | `1` |
| `RETRY_ON_FAIL` | When `1`, try again once if chat error no last | `1` |
| `RETRY_BACKOFF` | How many seconds to wait before trying again | `1.0` |

If you no set variable, scripts go use sensible defaults. For demos wey use one model, na usually only `FOUNDRY_LOCAL_ALIAS`.

### Utility Module

All samples now dey share one helper `samples/workshop_utils.py` wey provide:

* Cached `FoundryLocalManager` and OpenAI client setup
* `chat_once()` helper wey fit retry if needed and print usage
* Simple report of token usage (turn am on with `SHOW_USAGE=1`)

This one reduce repeated code and show best practices for managing local models efficiently.

## Optional Enhancements (Across Sessions)

| Theme | Enhancement | Sessions | Environment / Toggle |
|-------|-------------|----------|--------------|
| Consistency | Fixed temperature and stable prompt sets | 1–6 | Set `temperature=0`, `top_p=1` |
| Make Token Usage Visible | Teach consistent cost/efficiency | 1–6 | `SHOW_USAGE=1` |
| Stream First Token | Metric for perceived latency | 1,3,4,6 | `BENCH_STREAM=1` (benchmark) |
| Retry Resilience | Handle temporary cold-start issues | All | `RETRY_ON_FAIL=1` + `RETRY_BACKOFF` |
| Multi-Model Agents | Different roles get different specializations | 5 | `AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR` |
| Adaptive Routing | Intent and cost heuristics | 6 | Add escalation logic to router |
| Vector Memory | Long-term semantic recall | 2,5,6 | Integrate FAISS/Chroma embedding index |
| Trace Export | Auditing and evaluation | 2,5,6 | Append JSON lines for each step |
| Quality Rubrics | Qualitative tracking | 3–6 | Secondary scoring prompts |
| Smoke Tests | Quick validation before workshop | All | `python Workshop/tests/smoke.py` |

### Quick Start Wey Get Consistent Results

```powershell
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
python Workshop\tests\smoke.py
```

Expect token counts to stay stable when you repeat the same inputs.

### RAG Evaluation (Session 2)

Use `rag_eval_ragas.py` to calculate answer relevancy, faithfulness, and context precision on a small synthetic dataset:

```powershell
cd Workshop/samples
python -m session02.rag_eval_ragas
```

Extend am by supplying a bigger JSONL of questions, contexts, and ground truths, then converting am to a Hugging Face `Dataset`.

## Appendix: CLI Command Accuracy

The workshop deliberately only dey use / stable Foundry Local CLI commands wey documentation currently list.

### Stable Commands Wey This Guide Use

| Category | Command | Wetin e do |
|----------|---------|---------|
| Core | `foundry --version` | Show installed version |
| Service | `foundry server start` | Start local service (if e no start automatically) |
| Service | `foundry server status` | Show service status |
| Models | `foundry model list` | List catalog / models wey dey available |
| Models | `foundry model download <alias>` | Download model weights enter cache |
| Models | `foundry run <alias>` | Run model; CLI go download am if e need am |
| Models | `foundry model unload <alias>` | Unload model from memory |
| Models | `foundry complete <model> "<prompt>"` | Send one prompt |
| Service | `foundry server stop` | Stop Foundry Local server |
| Cache | `foundry cache remove <alias>` | Remove model from cache |
| Cache | `foundry cache list` | List models wey dey cache (downloaded) models |

### How to Use One-Shot Prompt

Instead of the deprecated `model chat` subcommand, use:

```powershell
foundry complete <alias> "Your question here"
```

This go run one prompt/response cycle, then e go exit.

### Removed / Patterns to Avoid

| Deprecated / No Documentation | Replacement / Guidance |
|---------------------------|------------------------|
| `foundry model chat <model> "..."` | `foundry complete <model> "..."` |
| `foundry model list --running` | Use plain `foundry model list` |
| `foundry model list --cached` | Use `foundry cache list` |
| `foundry model stats <model>` | Use benchmark Python script plus OS tools (Task Manager / `nvidia-smi`) |
| `foundry model benchmark ...` | `samples/session03/benchmark_oss_models.py` |

### Benchmarking and Telemetry

- Latency, p95, tokens/seconds: `samples/session03/benchmark_oss_models.py`
- Time to First Token (streaming): set `BENCH_STREAM=1`
- Resource usage: OS monitors (Task Manager, Activity Monitor, `nvidia-smi`).

As new CLI telemetry commands become stable upstream, dem fit add am with small edits to session markdown files.

### Automated Lint Guard

An automated linter dey stop deprecated CLI patterns from coming back inside fenced code blocks in markdown files:

Script: `Workshop/scripts/lint_markdown_cli.py`

Deprecated patterns no dey allowed inside code fences.

Replacements we recommend:
| Deprecated | Replacement |
|------------|-------------|
| `foundry model chat <a> "..."` | `foundry complete <a> "..."` |
| `model list --running` | `model list` |
| `model list --cached` | `cache list` |
| `model stats` | Benchmark script plus system tools |
| `model benchmark` | `samples/session03/benchmark_oss_models.py` |
| `model list --available` | `model list` |

Run locally:
```powershell
python Workshop\scripts\lint_markdown_cli.py --verbose
```

GitHub Action: `.github/workflows/markdown-cli-lint.yml` e run every time person push or open PR.

Optional pre-commit hook:
```bash
echo "python Workshop/scripts/lint_markdown_cli.py" > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```

## Quick CLI → SDK Migration Table

| Task | CLI One-Liner | SDK (Python) Equivalent | Notes |
|------|---------------|-------------------------|-------|
| Run model one time (prompt) | `foundry complete qwen3-0.6b "Hello"` | Set up `FoundryLocalManager` with `Configuration`, use `manager.catalog.get_model("qwen3-0.6b")`, download/load am, call `manager.start_web_service()`, then use `manager.urls[0] + "/v1"` | SDK 2.5.0 singleton and optional web service pattern |
| Download (cache) model | `foundry model download qwen2.5-0.5b` | `model = manager.catalog.get_model("qwen2.5-0.5b"); model.download()` | Get model from SDK catalog |
| List catalog | `foundry model list` | `# use manager for each alias or maintain known list` | CLI dey group everything; SDK dey set up each alias one by one for now |
| List models wey dey cache | `foundry cache list` | Use Foundry Local CLI to check models wey don download | SDK 2.5.0 dey manage models through the catalog |
| Get endpoint URL | (implicit) | `manager.urls[0] + "/v1"` | You need to configure the optional web service |
| Warm up model | `foundry run <alias>` then first prompt | `chat_once(alias, messages=[...])` (utility) | Utilities dey warm up the initial cold latency |
| Measure latency | `python -m session03.benchmark_oss_models` | `import benchmark_oss_models` (or new exporter script) | Use script for metrics wey stay consistent |
| Stop / unload model | `foundry model unload <alias>` | (No dey exposed – restart service / process) | Normally no need am for workshop flow |
| Get token usage | (view output) | `resp.usage.total_tokens` | E go dey available if backend return usage object |

## Export Benchmark to Markdown

Use the script `Workshop/scripts/export_benchmark_markdown.py` to run a fresh benchmark (same logic as `samples/session03/benchmark_oss_models.py`) and produce a Markdown table wey work well on GitHub plus raw JSON.

### Example

```powershell
python Workshop\scripts\export_benchmark_markdown.py --models "qwen2.5-0.5b,mistral-7b-v0.2" --prompt "Explain retrieval augmented generation briefly." --rounds 3 --output benchmark_report.md
```

Files wey dem generate:
| File | Contents |
|------|----------|
| `benchmark_report.md` | Markdown table plus hints for interpretation |
| `benchmark_report.json` | Raw metrics array (for comparing / tracking trends) |

Set `BENCH_STREAM=1` inside the environment to include first-token latency if e dey supported.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->