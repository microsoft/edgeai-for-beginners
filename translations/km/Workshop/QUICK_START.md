# មគ្គុទ្ទេសក៍ចាប់ផ្តើមរហ័សសម្រាប់សិក្ខាសាលា

## តម្រូវការជាមុន

### ១. ដំឡើង Foundry Local

អនុវត្តតាមមគ្គុទ្ទេសក៍ដំឡើងផ្លូវការ៖
https://github.com/microsoft/Foundry-Local

```bash
# Start Foundry Local service
foundry server start

# Load a small CPU-capable model
foundry run qwen3-0.6b

# Verify service is running
foundry server status
```

### ២. ដំឡើងភាពអាស្រ័យរបស់ Python

ពីថត Workshop៖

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

## ដំណើរការគំរូសិក្ខាសាលា

### សម័យទី ០១៖ ការជជែកជាមូលដ្ឋាន

```bash
cd Workshop/samples
python -m session01.chat_bootstrap "What are the benefits of local AI?"
```

**អថេរបរិស្ថាន:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
```

### សម័យទី ០២៖ បំពង់លំហូរ RAG

```bash
cd Workshop/samples
python -m session02.rag_pipeline
```

**អថេរបរិស្ថាន:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set RAG_QUESTION="Why use RAG with local inference?"
set EMBED_MODEL=sentence-transformers/all-MiniLM-L6-v2
```

### សម័យទី ០២៖ ការវាយតម្លៃ RAG (Ragas)

```bash
cd Workshop/samples
python -m session02.rag_eval_ragas
```

**ចំណាំ**: តម្រូវឱ្យដំឡើងភាពអាស្រ័យបន្ថែមតាមរយៈ `requirements.txt`

### សម័យទី ០៣៖ ការធ្វើតេស្តសមត្ថភាព

```bash
cd Workshop/samples
python -m session03.benchmark_oss_models
```

**អថេរបរិស្ថាន:**
```bash
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=5
set BENCH_PROMPT="Explain RAG briefly"
set BENCH_STREAM=1
```

**លទ្ធផល**: JSON ដែលមានរង្វាស់រយៈពេលឆ្លើយតប ល្បឿនដំណើរការ និងរយៈពេលដល់ថូខឹនដំបូង

### សម័យទី ០៤៖ ការប្រៀបធៀបម៉ូដែល

```bash
cd Workshop/samples
python -m session04.model_compare
```

**អថេរបរិស្ថាន:**
```bash
set SLM_ALIAS=qwen3-0.6b
set LLM_ALIAS=qwen2.5-7b
set COMPARE_PROMPT="List 5 benefits of local AI inference"
```

### សម័យទី ០៥៖ ការរៀបចំប្រតិបត្តិការភ្នាក់ងារច្រើន

```bash
cd Workshop/samples
python -m session05.agents_orchestrator
```

**អថេរបរិស្ថាន:**
```bash
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=qwen3-0.6b
set AGENT_QUESTION="Explain why edge AI matters for compliance"
```

### សម័យទី ០៦៖ កម្មវិធីបញ្ជូនទៅម៉ូដែល

```bash
cd Workshop/samples
python -m session06.models_router
```

**សាកល្បងតក្កវិជ្ជាបញ្ជូន** ជាមួយបំណងប្រាថ្នាច្រើនប្រភេទ (កូដ សង្ខេប ចាត់ថ្នាក់)

### សម័យទី ០៦៖ បំពង់លំហូរ

```bash
python -m session06.models_pipeline
```

**បំពង់លំហូរពហុជំហានដ៏ស្មុគស្មាញ** ដែលមានការរៀបចំផែនការ ការអនុវត្ត និងការកែលម្អ

## ស្គ្រីប

### នាំចេញរបាយការណ៍តេស្តសមត្ថភាព

```bash
cd Workshop/scripts
python export_benchmark_markdown.py \
    --models "qwen3-0.6b,qwen2.5-0.5b" \
    --prompt "Explain RAG briefly" \
    --rounds 3 \
    --output benchmark_report.md
```

**លទ្ធផល**: តារាង Markdown និងរង្វាស់ JSON

### ពិនិត្យលំនាំ CLI ក្នុង Markdown

```bash
python lint_markdown_cli.py --verbose
```

**គោលបំណង**: រកឃើញលំនាំ CLI ដែលលែងប្រើក្នុងឯកសារ

## ការធ្វើតេស្ត

### ការធ្វើតេស្ត Smoke

```bash
cd Workshop
python -m tests.smoke
```

**សាកល្បង**: មុខងារមូលដ្ឋាននៃគំរូសំខាន់ៗ

## ការដោះស្រាយបញ្ហា

### សេវាកម្មមិនដំណើរការ

```bash
# Check status
foundry server status

# Start if not running
foundry server start

# Load a model
foundry run phi-4-mini
```

### កំហុសនាំចូលម៉ូឌុល

```bash
# Ensure virtual environment is activated
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# Reinstall dependencies
pip install -r requirements.txt
```

### កំហុសក្នុងការតភ្ជាប់

```bash
# Check endpoint
foundry server status

# Set explicit endpoint if needed
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>
```

### រកមិនឃើញម៉ូដែល

```bash
# List available models
foundry model list

# Download and run a model
foundry run phi-4-mini
```

## សេចក្តីយោងអថេរបរិស្ថាន

### ការកំណត់រចនាសម្ព័ន្ធស្នូល
| អថេរ | លំនាំដើម | ការពិពណ៌នា |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | ប្រែប្រួល | ឈ្មោះហៅក្រៅម៉ូដែលដែលត្រូវប្រើ |
| `FOUNDRY_LOCAL_ENDPOINT` | (ទទេ) | ភ្ជាប់ទៅសេវាកម្មដែលមានស្រាប់ និងឆបគ្នាជាមួយ OpenAI |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | URL ចងភ្ជាប់សេវាកម្ម SDK ក្នុងម៉ាស៊ីនមូលដ្ឋាន ជាជម្រើស |
| `SHOW_USAGE` | `0` | បង្ហាញស្ថិតិការប្រើប្រាស់ថូខឹន |
| `RETRY_ON_FAIL` | `1` | បើកតក្កវិជ្ជាសាកល្បងឡើងវិញ |
| `RETRY_BACKOFF` | `1.0` | រយៈពេលរង់ចាំដំបូងមុនសាកល្បងឡើងវិញ (វិនាទី) |

### ជាក់លាក់តាមសម័យ
| អថេរ | លំនាំដើម | ការពិពណ៌នា |
|----------|---------|-------------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | ម៉ូដែលបង្កប់ |
| `RAG_QUESTION` | មើលគំរូ | សំណួរសាកល្បង RAG |
| `BENCH_MODELS` | ប្រែប្រួល | ម៉ូដែលដែលបំបែកដោយសញ្ញាក្បៀស |
| `BENCH_ROUNDS` | `3` | ចំនួនជុំធ្វើតេស្តសមត្ថភាព |
| `BENCH_PROMPT` | មើលគំរូ | ប្រអប់បញ្ចូលសម្រាប់ធ្វើតេស្តសមត្ថភាព |
| `BENCH_STREAM` | `0` | វាស់រយៈពេលដល់ថូខឹនដំបូង |
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | ម៉ូដែលភ្នាក់ងារចម្បង |
| `AGENT_MODEL_EDITOR` | ចម្បង | ម៉ូដែលភ្នាក់ងារកែសម្រួល |
| `SLM_ALIAS` | `qwen3-0.6b` | ម៉ូដែលភាសាតូច |
| `LLM_ALIAS` | `qwen2.5-7b` | ម៉ូដែលភាសាធំ |
| `COMPARE_PROMPT` | មើលគំរូ | ប្រអប់បញ្ចូលសម្រាប់ការប្រៀបធៀប |

## ម៉ូដែលដែលណែនាំ

### ការអភិវឌ្ឍ និងការធ្វើតេស្ត
- **qwen3-0.6b** - ជម្រើសចាប់ផ្តើមតូច ដែលអាចដំណើរការលើ CPU
- **phi-4-mini** - តុល្យភាពរវាងគុណភាព និងល្បឿន
- **qwen2.5-0.5b** - លឿនខ្លាំងសម្រាប់ការចាត់ថ្នាក់
- **qwen3-1.7b** - ជម្រើស Qwen 3 ដែលមានទំហំធំជាង

### សេណារីយ៉ូផលិតកម្ម
- **phi-4-mini** - សម្រាប់ប្រើប្រាស់ទូទៅ
- **qwen2.5-coder-0.5b** - បង្កើតកូដ
- **qwen2.5-7b** - ចម្លើយមានគុណភាពខ្ពស់

## ឯកសារ SDK

- **Foundry Local**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python

## ទទួលជំនួយ

1. ពិនិត្យស្ថានភាពសេវាកម្ម៖ `foundry server status`
2. មើលកំណត់ហេតុ៖ ពិនិត្យកំណត់ហេតុសេវាកម្ម Foundry Local
3. ពិនិត្យឯកសារ SDK៖ https://github.com/microsoft/Foundry-Local
4. ពិនិត្យកូដគំរូ៖ គំរូទាំងអស់មាន docstring លម្អិត

## ជំហានបន្ទាប់

1. បញ្ចប់សម័យសិក្ខាសាលាទាំងអស់តាមលំដាប់
2. សាកល្បងប្រើម៉ូដែលផ្សេងៗ
3. កែប្រែគំរូឱ្យសមនឹងករណីប្រើប្រាស់របស់អ្នក

---

**កាលបរិច្ឆេទធ្វើបច្ចុប្បន្នភាពចុងក្រោយ**: 2025-01-08  
**កំណែសិក្ខាសាលា**: ចុងក្រោយបំផុត  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->