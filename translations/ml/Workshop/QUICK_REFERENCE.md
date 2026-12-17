# വർക്ക്‌ഷോപ്പ് ഉദാഹരണങ്ങൾ - ദ്രുത റഫറൻസ് കാർഡ്

**അവസാനമായി പുതുക്കിയത്**: 2025 ഒക്ടോബർ 8

---

## 🚀 ദ്രുതാരംഭം

```bash
# 1. Ensure Foundry Local is running
foundry server status
foundry run qwen3-0.6b

# 2. Install dependencies
pip install -r Workshop/requirements.txt

# 3. Run a sample
cd Workshop/samples
python -m session01.chat_bootstrap "What is edge AI?"
```

---

## 📂 ഉദാഹരണങ്ങളുടെ അവലോകനം

| സെഷൻ | ഉദാഹരണം | ഉദ്ദേശ്യം | സമയം |
|---------|--------|---------|------|
| 01 | `chat_bootstrap.py` | അടിസ്ഥാന ചാറ്റും സ്ട്രീമിംഗും | ~30സെ |
| 02 | `rag_pipeline.py` | എംബെഡ്ഡിങ്ങുകളോടുകൂടിയ RAG | ~45സെ |
| 02 | `rag_eval_ragas.py` | RAG മൂല്യനിർണയം | ~60സെ |
| 03 | `benchmark_oss_models.py` | മോഡൽ ബെഞ്ച്മാർക്കിങ് | ~2മിനി |
| 04 | `model_compare.py` | SLM-ഉം LLM-ഉം | ~45സെ |
| 05 | `agents_orchestrator.py` | മൾട്ടി-ഏജന്റ് സിസ്റ്റം | ~60സെ |
| 06 | `models_router.py` | ഇന്റന്റ് റൂട്ടിങ് | ~45സെ |
| 06 | `models_pipeline.py` | മൾട്ടി-സ്റ്റെപ്പ് പൈപ്പ്‌ലൈൻ | ~60സെ |

---

## 🛠️ പരിസ്ഥിതി വേരിയബിളുകൾ

### അത്യാവശ്യമായവ
```bash
# Choose model
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b

# Connect to an existing service (optional)
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1

# Or bind the local SDK service to a custom port
set FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Show token usage
set SHOW_USAGE=1
```

### സെഷൻ-നിർദ്ദിഷ്ടം
```bash
# Session 02: RAG
set RAG_QUESTION="What is local inference?"
set EMBED_MODEL=sentence-transformers/all-MiniLM-L6-v2

# Session 03: Benchmarking
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=3
set BENCH_STREAM=1

# Session 04: Comparison
set SLM_ALIAS=qwen3-0.6b
set LLM_ALIAS=qwen2.5-7b

# Session 05: Agents
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_QUESTION="Why use edge AI?"

# Session 06: Pipeline
set PIPELINE_TASK="Your task here"
```

---

## ✅ സാധൂകരണവും പരിശോധനയും

```bash
# Validate syntax and imports
python scripts/validate_samples.py

# Validate specific session
python scripts/validate_samples.py --session 01

# Run smoke tests
python scripts/test_samples.py --quick

# Verbose testing
python scripts/test_samples.py --verbose
```

---

## 🐛 പ്രശ്നപരിഹാരം

### കണക്ഷൻ പിശക്
```bash
# Check Foundry Local
foundry server status

# Start if needed
foundry server start
foundry run qwen3-0.6b
```

### ഇംപോർട്ട് പിശക്
```bash
# Install missing dependencies
pip install sentence-transformers ragas==0.4.4 datasets

# Or install all
pip install -r Workshop/requirements.txt
```

### മോഡൽ കണ്ടെത്താനായില്ല
```bash
# List available models
foundry model list

# Download model
foundry model download qwen3-0.6b
```

### മന്ദഗതിയിലുള്ള പ്രകടനം
```bash
# Use smaller model
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b

# Reduce benchmark rounds
set BENCH_ROUNDS=1
```

---

## 📖 സാധാരണ മാതൃകകൾ

### അടിസ്ഥാന ചാറ്റ്
```python
from workshop_utils import chat_once

text, usage = chat_once(
    'phi-4-mini',
    messages=[{"role": "user", "content": "Hello"}],
    max_tokens=100,
    temperature=0.7
)
```

### ക്ലയന്റ് നേടുക
```python
from workshop_utils import get_client

manager, client, model_id = get_client(
    alias='phi-4-mini',
    endpoint=None  # Auto-detect
)
```

### പിശക് കൈകാര്യം ചെയ്യൽ
```python
try:
    manager, client, model_id = get_client(alias)
except Exception as e:
    print(f"[ERROR] Failed: {e}")
    print("[INFO] Check: foundry server status")
    sys.exit(1)
```

### സ്ട്രീമിങ്
```python
stream = client.chat.completions.create(
    model=model_id,
    messages=messages,
    stream=True
)

for chunk in stream:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
```

---

## 📊 മോഡൽ തിരഞ്ഞെടുക്കൽ

| മോഡൽ | വലുപ്പം | ഏറ്റവും അനുയോജ്യം | വേഗത |
|-------|------|----------|-------|
| `qwen2.5-0.5b` | 0.5B | വേഗത്തിലുള്ള വർഗ്ഗീകരണം | ⚡⚡⚡ |
| `qwen2.5-coder-0.5b` | 0.5B | വേഗത്തിലുള്ള കോഡ് ജനറേഷൻ | ⚡⚡⚡ |
| `qwen3-1.7b` | 1.7B | സൃഷ്ടിപരമായ എഴുത്ത് | ⚡⚡ |
| `phi-3.5-mini` | 3.5B | കോഡ്, റീഫാക്ടറിങ് | ⚡⚡ |
| `qwen3-0.6b` | 0.6B | പൊതുവായ ഉപയോഗം, സംഗ്രഹം | ⚡⚡⚡ |
| `phi-4-mini` | 4B | പൊതുവായ ഉപയോഗം, സംഗ്രഹം | ⚡⚡ |
| `qwen2.5-7b` | 7B | സങ്കീർണ്ണമായ യുക്തിവിചാരം | ⚡ |

---

## 🔗 വിഭവങ്ങൾ

- **SDK ഡോക്യുമെന്റേഷൻ**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **ദ്രുത റഫറൻസ്**: `Workshop/FOUNDRY_SDK_QUICKREF.md`

---

## 💡 നുറുങ്ങുകൾ

1. **ക്ലയന്റുകൾ കാഷെ ചെയ്യുക**: `workshop_utils` നിങ്ങൾക്കായി കാഷെ ചെയ്യും
2. **ചെറിയ മോഡലുകൾ ഉപയോഗിക്കുക**: ഇതുപയോഗിച്ച് തുടങ്ങുക `qwen3-0.6b` പരിശോധനയ്ക്കായി
3. **ഉപയോഗ സ്ഥിതിവിവരക്കണക്കുകൾ പ്രവർത്തനക്ഷമമാക്കുക**: സജ്ജമാക്കുക `SHOW_USAGE=1` ടോക്കണുകൾ നിരീക്ഷിക്കാൻ
4. **ബാച്ച് പ്രോസസ്സിങ്**: ഒന്നിലധികം പ്രോംപ്റ്റുകൾ തുടർച്ചയായി പ്രോസസ്സ് ചെയ്യുക
5. **കുറയ്ക്കുക max_tokens**: പെട്ടെന്നുള്ള പ്രതികരണങ്ങൾക്കായി ലേറ്റൻസി കുറയ്ക്കുന്നു

---

## 🎯 ഉദാഹരണ പ്രവർത്തനക്രമങ്ങൾ

### എല്ലാം പരിശോധിക്കുക
```bash
python scripts/validate_samples.py
python scripts/test_samples.py --quick
```

### മോഡലുകൾ ബെഞ്ച്മാർക്ക് ചെയ്യുക
```bash
cd samples
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=3
python -m session03.benchmark_oss_models
```

### RAG പൈപ്പ്‌ലൈൻ
```bash
cd samples
set RAG_QUESTION="What is RAG?"
python -m session02.rag_pipeline
```

### മൾട്ടി-ഏജന്റ് സിസ്റ്റം
```bash
cd samples
set AGENT_QUESTION="Why edge AI for healthcare?"
python -m session05.agents_orchestrator
```

---

**ദ്രുത സഹായം**: ഏതെങ്കിലും ഉദാഹരണം പ്രവർത്തിപ്പിക്കുക `--help` എന്നതിൽ നിന്ന് `samples` ഡയറക്ടറിയിൽ നിന്ന്, അല്ലെങ്കിൽ ഡോക്‌സ്ട്രിങ് പരിശോധിക്കുക:
```bash
python -c "import session01.chat_bootstrap; help(session01.chat_bootstrap)"
```

---

**Foundry Local SDK-യുടെ മികച്ച രീതികൾ ഉൾപ്പെടുത്തി എല്ലാ ഉദാഹരണങ്ങളും 2025 ഒക്ടോബറിൽ പുതുക്കി** ✨

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->