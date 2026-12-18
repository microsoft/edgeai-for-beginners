# ឧទាហរណ៍សិក្ខាសាលា - កាតយោងរហ័ស

**បានធ្វើបច្ចុប្បន្នភាពចុងក្រោយ**: ថ្ងៃទី 8 ខែតុលា ឆ្នាំ 2025

---

## 🚀 ចាប់ផ្តើមរហ័ស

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

## 📂 ទិដ្ឋភាពទូទៅនៃគំរូ

| វគ្គ | គំរូ | គោលបំណង | ពេលវេលា |
|---------|--------|---------|------|
| 01 | `chat_bootstrap.py` | ការជជែកមូលដ្ឋាន + ការផ្សាយជាបន្តបន្ទាប់ | ~30 វិនាទី |
| 02 | `rag_pipeline.py` | RAG ជាមួយ embeddings | ~45 វិនាទី |
| 02 | `rag_eval_ragas.py` | ការវាយតម្លៃ RAG | ~60 វិនាទី |
| 03 | `benchmark_oss_models.py` | ការធ្វើតេស្តសមត្ថភាពម៉ូដែល | ~2 នាទី |
| 04 | `model_compare.py` | SLM ធៀបនឹង LLM | ~45 វិនាទី |
| 05 | `agents_orchestrator.py` | ប្រព័ន្ធភ្នាក់ងារច្រើន | ~60 វិនាទី |
| 06 | `models_router.py` | ការបញ្ជូនតាមចេតនា | ~45 វិនាទី |
| 06 | `models_pipeline.py` | ដំណើរការច្រើនជំហាន | ~60 វិនាទី |

---

## 🛠️ អថេរបរិស្ថាន

### សំខាន់ៗ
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

### ជាក់លាក់តាមវគ្គ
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

## ✅ ការផ្ទៀងផ្ទាត់ និងការធ្វើតេស្ត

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

## 🐛 ការដោះស្រាយបញ្ហា

### កំហុសក្នុងការតភ្ជាប់
```bash
# Check Foundry Local
foundry server status

# Start if needed
foundry server start
foundry run qwen3-0.6b
```

### កំហុសក្នុងការនាំចូល
```bash
# Install missing dependencies
pip install sentence-transformers ragas==0.4.4 datasets

# Or install all
pip install -r Workshop/requirements.txt
```

### រកមិនឃើញម៉ូដែល
```bash
# List available models
foundry model list

# Download model
foundry model download qwen3-0.6b
```

### ដំណើរការយឺត
```bash
# Use smaller model
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b

# Reduce benchmark rounds
set BENCH_ROUNDS=1
```

---

## 📖 លំនាំទូទៅ

### ការជជែកមូលដ្ឋាន
```python
from workshop_utils import chat_once

text, usage = chat_once(
    'phi-4-mini',
    messages=[{"role": "user", "content": "Hello"}],
    max_tokens=100,
    temperature=0.7
)
```

### ទទួល Client
```python
from workshop_utils import get_client

manager, client, model_id = get_client(
    alias='phi-4-mini',
    endpoint=None  # Auto-detect
)
```

### ការដោះស្រាយកំហុស
```python
try:
    manager, client, model_id = get_client(alias)
except Exception as e:
    print(f"[ERROR] Failed: {e}")
    print("[INFO] Check: foundry server status")
    sys.exit(1)
```

### ការផ្សាយជាបន្តបន្ទាប់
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

## 📊 ការជ្រើសរើសម៉ូដែល

| ម៉ូដែល | ទំហំ | ស័ក្តិសមបំផុតសម្រាប់ | ល្បឿន |
|-------|------|----------|-------|
| `qwen2.5-0.5b` | 0.5B | ការចាត់ថ្នាក់រហ័ស | ⚡⚡⚡ |
| `qwen2.5-coder-0.5b` | 0.5B | ការបង្កើតកូដរហ័ស | ⚡⚡⚡ |
| `qwen3-1.7b` | 1.7B | ការសរសេរបែបច្នៃប្រឌិត | ⚡⚡ |
| `phi-3.5-mini` | 3.5B | កូដ ការរៀបចំកូដឡើងវិញ | ⚡⚡ |
| `qwen3-0.6b` | 0.6B | ការប្រើប្រាស់ទូទៅ ការសង្ខេប | ⚡⚡⚡ |
| `phi-4-mini` | 4B | ការប្រើប្រាស់ទូទៅ ការសង្ខេប | ⚡⚡ |
| `qwen2.5-7b` | 7B | ការវែកញែកស្មុគស្មាញ | ⚡ |

---

## 🔗 ធនធាន

- **ឯកសារ SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **ឯកសារយោងរហ័ស**: `Workshop/FOUNDRY_SDK_QUICKREF.md`

---

## 💡 គន្លឹះ

1. **រក្សាទុក Client ក្នុងឃ្លាំងសម្ងាត់**: `workshop_utils` នឹងរក្សាទុកក្នុងឃ្លាំងសម្ងាត់ជំនួសអ្នក
2. **ប្រើម៉ូដែលតូចជាង**: ចាប់ផ្តើមជាមួយ `qwen3-0.6b` សម្រាប់ការធ្វើតេស្ត
3. **បើកស្ថិតិការប្រើប្រាស់**: កំណត់ `SHOW_USAGE=1` ដើម្បីតាមដានចំនួន token
4. **ដំណើរការជាបាច់**: ដំណើរការ prompt ច្រើនតាមលំដាប់លំដោយ
5. **បន្ថយ max_tokens max_tokens**: ជួយកាត់បន្ថយភាពយឺតយ៉ាវ ដើម្បីទទួលបានការឆ្លើយតបរហ័ស

---

## 🎯 លំហូរការងារគំរូ

### សាកល្បងអ្វីៗទាំងអស់
```bash
python scripts/validate_samples.py
python scripts/test_samples.py --quick
```

### ធ្វើតេស្តសមត្ថភាពម៉ូដែល
```bash
cd samples
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=3
python -m session03.benchmark_oss_models
```

### បំពង់ដំណើរការ RAG
```bash
cd samples
set RAG_QUESTION="What is RAG?"
python -m session02.rag_pipeline
```

### ប្រព័ន្ធភ្នាក់ងារច្រើន
```bash
cd samples
set AGENT_QUESTION="Why edge AI for healthcare?"
python -m session05.agents_orchestrator
```

---

**ជំនួយរហ័ស**: ដំណើរការគំរូណាមួយដោយប្រើ `--help` ពីថត `samples` ឬពិនិត្យមើល docstring៖
```bash
python -c "import session01.chat_bootstrap; help(session01.chat_bootstrap)"
```

---

**គំរូទាំងអស់ត្រូវបានធ្វើបច្ចុប្បន្នភាពក្នុងខែតុលា ឆ្នាំ 2025 ដោយអនុវត្តតាមការអនុវត្តល្អបំផុតរបស់ Foundry Local SDK** ✨

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->