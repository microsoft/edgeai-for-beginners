# Workshop Quick Start Guide

## മുൻവ്യവസ്ഥകൾ

### 1. Foundry Local ഇൻസ്റ്റാൾ ചെയ്യുക

ഔദ്യോഗിക ഇൻസ്റ്റലേഷൻ ഗൈഡ് പിന്തുടരുക:
https://github.com/microsoft/Foundry-Local

```bash
# Start Foundry Local service
foundry server start

# Load a small CPU-capable model
foundry run qwen3-0.6b

# Verify service is running
foundry server status
```

### 2. Python ഡിപെൻഡൻസികൾ ഇൻസ്റ്റാൾ ചെയ്യുക

Workshop ഡയറക്ടറിയിൽ നിന്ന്:

```bash
# Create virtual environment (recommended)
python -m venv .venv

# Activate virtual environment
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# Install requirements
pip install -r requirements.txt
```

## Workshop സാമ്പിളുകൾ പ്രവർത്തിപ്പിക്കൽ

### സെഷൻ 01: അടിസ്ഥാന ചാറ്റ്

```bash
cd Workshop/samples
python -m session01.chat_bootstrap "What are the benefits of local AI?"
```

**പരിസ്ഥിതി വേരിയബിളുകൾ:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
```

### സെഷൻ 02: RAG പൈപ്പ്‌ലൈൻ

```bash
cd Workshop/samples
python -m session02.rag_pipeline
```

**പരിസ്ഥിതി വേരിയബിളുകൾ:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set RAG_QUESTION="Why use RAG with local inference?"
set EMBED_MODEL=sentence-transformers/all-MiniLM-L6-v2
```

### സെഷൻ 02: RAG മൂല്യനിർണയം (Ragas)

```bash
cd Workshop/samples
python -m session02.rag_eval_ragas
```

**കുറിപ്പ്**: ഇതിലൂടെ അധിക ഡിപെൻഡൻസികൾ ഇൻസ്റ്റാൾ ചെയ്യേണ്ടതുണ്ട് `requirements.txt`

### സെഷൻ 03: ബെഞ്ച്മാർക്കിംഗ്

```bash
cd Workshop/samples
python -m session03.benchmark_oss_models
```

**പരിസ്ഥിതി വേരിയബിളുകൾ:**
```bash
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=5
set BENCH_PROMPT="Explain RAG briefly"
set BENCH_STREAM=1
```

**ഔട്ട്പുട്ട്**: ലാറ്റൻസി, ത്രൂപുട്ട്, ആദ്യ ടോക്കൺ മെട്രിക്കുകൾ എന്നിവയുള്ള JSON

### സെഷൻ 04: മോഡൽ താരതമ്യം

```bash
cd Workshop/samples
python -m session04.model_compare
```

**പരിസ്ഥിതി വേരിയബിളുകൾ:**
```bash
set SLM_ALIAS=qwen3-0.6b
set LLM_ALIAS=qwen2.5-7b
set COMPARE_PROMPT="List 5 benefits of local AI inference"
```

### സെഷൻ 05: മൾട്ടി-ഏജന്റ് ഓർക്കസ്ട്രേഷൻ

```bash
cd Workshop/samples
python -m session05.agents_orchestrator
```

**പരിസ്ഥിതി വേരിയബിളുകൾ:**
```bash
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=qwen3-0.6b
set AGENT_QUESTION="Explain why edge AI matters for compliance"
```

### സെഷൻ 06: മോഡൽ റൂട്ടർ

```bash
cd Workshop/samples
python -m session06.models_router
```

**റൂട്ടിംഗ് ലോജിക് പരിശോധിക്കുന്നു** ഒന്നിലധികം ഉദ്ദേശ്യങ്ങൾ ഉപയോഗിച്ച് (കോഡ്, സംഗ്രഹം, വർഗ്ഗീകരണം)

### സെഷൻ 06: പൈപ്പ്‌ലൈൻ

```bash
python -m session06.models_pipeline
```

**സങ്കീർണ്ണമായ, നിരവധി ഘട്ടങ്ങളുള്ള പൈപ്പ്‌ലൈൻ** ആസൂത്രണം, നിർവഹണം, പരിഷ്കരണം എന്നിവയോടെ

## സ്ക്രിപ്റ്റുകൾ

### ബെഞ്ച്മാർക്ക് റിപ്പോർട്ട് എക്സ്പോർട്ട് ചെയ്യുക

```bash
cd Workshop/scripts
python export_benchmark_markdown.py \
    --models "qwen3-0.6b,qwen2.5-0.5b" \
    --prompt "Explain RAG briefly" \
    --rounds 3 \
    --output benchmark_report.md
```

**ഔട്ട്പുട്ട്**: Markdown പട്ടിക + JSON മെട്രിക്കുകൾ

### Markdown CLI പാറ്റേണുകൾ ലിന്റ് ചെയ്യുക

```bash
python lint_markdown_cli.py --verbose
```

**ഉദ്ദേശ്യം**: ഡോക്യുമെന്റേഷനിലെ ഒഴിവാക്കിയ CLI പാറ്റേണുകൾ കണ്ടെത്തുക

## പരിശോധന

### സ്മോക്ക് ടെസ്റ്റുകൾ

```bash
cd Workshop
python -m tests.smoke
```

**പരിശോധിക്കുന്നു**: പ്രധാന സാമ്പിളുകളുടെ അടിസ്ഥാന പ്രവർത്തനം

## പ്രശ്നപരിഹാരം

### സേവനം പ്രവർത്തിക്കുന്നില്ല

```bash
# Check status
foundry server status

# Start if not running
foundry server start

# Load a model
foundry run phi-4-mini
```

### മൊഡ്യൂൾ ഇറക്കുമതി പിശകുകൾ

```bash
# Ensure virtual environment is activated
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# Reinstall dependencies
pip install -r requirements.txt
```

### കണക്ഷൻ പിശകുകൾ

```bash
# Check endpoint
foundry server status

# Set explicit endpoint if needed
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>
```

### മോഡൽ കണ്ടെത്തിയില്ല

```bash
# List available models
foundry model list

# Download and run a model
foundry run phi-4-mini
```

## പരിസ്ഥിതി വേരിയബിൾ റഫറൻസ്

### പ്രധാന കോൺഫിഗറേഷൻ
| വേരിയബിൾ | സ്ഥിരസ്ഥിതി | വിവരണം |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | വ്യത്യാസപ്പെടും | ഉപയോഗിക്കേണ്ട മോഡൽ അപരനാമം |
| `FOUNDRY_LOCAL_ENDPOINT` | (ശൂന്യം) | നിലവിലുള്ള OpenAI-അനുയോജ്യമായ സേവനവുമായി ബന്ധിപ്പിക്കുക |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | ഐച്ഛികമായ ലോക്കൽ SDK സേവന ബൈൻഡ് URL |
| `SHOW_USAGE` | `0` | ടോക്കൺ ഉപയോഗത്തിന്റെ സ്ഥിതിവിവരക്കണക്കുകൾ കാണിക്കുക |
| `RETRY_ON_FAIL` | `1` | റിട്രൈ ലോജിക് പ്രവർത്തനക്ഷമമാക്കുക |
| `RETRY_BACKOFF` | `1.0` | റിട്രൈയുടെ പ്രാരംഭ വൈകൽ (സെക്കൻഡ്) |

### സെഷൻ-നിർദ്ദിഷ്ടം
| വേരിയബിൾ | സ്ഥിരസ്ഥിതി | വിവരണം |
|----------|---------|-------------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | എംബെഡ്ഡിംഗ് മോഡൽ |
| `RAG_QUESTION` | സാമ്പിൾ കാണുക | RAG പരിശോധനാ ചോദ്യം |
| `BENCH_MODELS` | വ്യത്യാസപ്പെടും | കോമ ഉപയോഗിച്ച് വേർതിരിച്ച മോഡലുകൾ |
| `BENCH_ROUNDS` | `3` | ബെഞ്ച്മാർക്ക് ആവർത്തനങ്ങൾ |
| `BENCH_PROMPT` | സാമ്പിൾ കാണുക | ബെഞ്ച്മാർക്ക് പ്രോംപ്റ്റ് |
| `BENCH_STREAM` | `0` | ആദ്യ ടോക്കൺ ലാറ്റൻസി അളക്കുക |
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | പ്രാഥമിക ഏജന്റ് മോഡൽ |
| `AGENT_MODEL_EDITOR` | പ്രാഥമികം | എഡിറ്റർ ഏജന്റ് മോഡൽ |
| `SLM_ALIAS` | `qwen3-0.6b` | ചെറിയ ഭാഷാ മോഡൽ |
| `LLM_ALIAS` | `qwen2.5-7b` | വലിയ ഭാഷാ മോഡൽ |
| `COMPARE_PROMPT` | സാമ്പിൾ കാണുക | താരതമ്യ പ്രോംപ്റ്റ് |

## ശുപാർശ ചെയ്യുന്ന മോഡലുകൾ

### വികസനവും പരിശോധനയും
- **qwen3-0.6b** - CPU-യിൽ പ്രവർത്തിപ്പിക്കാവുന്ന ചെറിയ തുടക്ക ഓപ്ഷൻ
- **phi-4-mini** - ഗുണനിലവാരവും വേഗതയും തമ്മിലുള്ള സമതുലിതാവസ്ഥ
- **qwen2.5-0.5b** - വർഗ്ഗീകരണത്തിന് വളരെ വേഗതയുള്ളത്
- **qwen3-1.7b** - കൂടുതൽ വലുപ്പമുള്ള Qwen 3 ഓപ്ഷൻ

### പ്രൊഡക്ഷൻ സാഹചര്യങ്ങൾ
- **phi-4-mini** - പൊതുവായ ആവശ്യങ്ങൾക്കായി
- **qwen2.5-coder-0.5b** - കോഡ് ജനറേഷൻ
- **qwen2.5-7b** - ഉയർന്ന ഗുണനിലവാരമുള്ള പ്രതികരണങ്ങൾ

## SDK ഡോക്യുമെന്റേഷൻ

- **Foundry Local**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python

## സഹായം തേടുക

1. സേവന നില പരിശോധിക്കുക: `foundry server status`
2. ലോഗുകൾ കാണുക: Foundry Local സേവന ലോഗുകൾ പരിശോധിക്കുക
3. SDK ഡോക്യുമെന്റേഷൻ പരിശോധിക്കുക: https://github.com/microsoft/Foundry-Local
4. സാമ്പിൾ കോഡ് അവലോകനം ചെയ്യുക: എല്ലാ സാമ്പിളുകളിലും വിശദമായ docstring-കൾ ഉണ്ട്

## അടുത്ത ഘട്ടങ്ങൾ

1. എല്ലാ Workshop സെഷനുകളും ക്രമമായി പൂർത്തിയാക്കുക
2. വ്യത്യസ്ത മോഡലുകൾ പരീക്ഷിക്കുക
3. നിങ്ങളുടെ ഉപയോഗ സാഹചര്യങ്ങൾക്കായി സാമ്പിളുകൾ പരിഷ്കരിക്കുക

---

**അവസാനം പുതുക്കിയത്**: 2025-01-08  
**Workshop പതിപ്പ്**: ഏറ്റവും പുതിയത്  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->