# មគ្គុទ្ទេសក៍កំណត់រចនាសម្ព័ន្ធបរិស្ថាន

## ទិដ្ឋភាពទូទៅ

ឧទាហរណ៍ Workshop ប្រើអថេរបរិស្ថានសម្រាប់កំណត់រចនាសម្ព័ន្ធ ដែលត្រូវបានប្រមូលផ្តុំនៅក្នុង `.env` ឯកសារនៅថត root របស់ឃ្លាំងកូដ។ វាអនុញ្ញាតឱ្យកែតម្រូវបានយ៉ាងងាយស្រួល ដោយមិនចាំបាច់កែប្រែកូដ។

## ចាប់ផ្តើមរហ័ស

### ១. ផ្ទៀងផ្ទាត់តម្រូវការជាមុន

```bash
# Check Foundry Local is installed
foundry --version

# Check service is running
foundry server status

# Load a model
foundry run qwen3-0.6b
```

### ២. កំណត់រចនាសម្ព័ន្ធបរិស្ថាន

ឯកសារ `.env` ត្រូវបានកំណត់រចនាសម្ព័ន្ធរួចជាស្រេចដោយប្រើតម្លៃលំនាំដើមសមស្រប។ អ្នកប្រើភាគច្រើនមិនចាំបាច់ផ្លាស់ប្តូរអ្វីទេ។

**ជាជម្រើស**: ពិនិត្យ និងកែតម្រូវការកំណត់៖
```bash
# Edit .env file
notepad .env  # Windows
nano .env     # macOS/Linux
```

### ៣. អនុវត្តការកំណត់រចនាសម្ព័ន្ធ

**សម្រាប់ស្គ្រីប Python:**
```bash
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
# Environment variables automatically loaded
```

**សម្រាប់ Notebook:**
```python
# Restart kernel after .env changes
# Variables are loaded when cells execute
```

## សេចក្ដីយោងអថេរបរិស្ថាន

### ការកំណត់រចនាសម្ព័ន្ធស្នូល

| អថេរ | លំនាំដើម | ការពិពណ៌នា |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | `qwen3-0.6b` | ម៉ូដែលលំនាំដើមសម្រាប់ឧទាហរណ៍ |
| `FOUNDRY_LOCAL_ENDPOINT` | (ទទេ) | ភ្ជាប់ទៅសេវាកម្មដែលមានស្រាប់ និងឆបគ្នាជាមួយ OpenAI |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | URL ភ្ជាប់សេវាបណ្ដាញ SDK មូលដ្ឋាន ជាជម្រើស |
| `PYTHONPATH` | ផ្លូវ Workshop | ផ្លូវស្វែងរកម៉ូឌុល Python |

**ពេលណាត្រូវកំណត់ FOUNDRY_LOCAL_ENDPOINT:**
- អាំងស្តង់ Foundry Local ពីចម្ងាយ
- ប្រើ HTTPS សម្រាប់ម៉ាស៊ីនដែលមិនមែនជាអាសយដ្ឋាន loopback; HTTP អនុញ្ញាតតែសម្រាប់ localhost ឬ IP loopback ប៉ុណ្ណោះ។

**ឧទាហរណ៍:**
```bash
# Local custom bind port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Remote instance
FOUNDRY_LOCAL_ENDPOINT=https://192.168.1.50:<port>/v1
```

### អថេរជាក់លាក់តាមវគ្គ

#### វគ្គ 02៖ បំពង់ RAG
| អថេរ | លំនាំដើម | គោលបំណង |
|----------|---------|---------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | ម៉ូដែលបង្កប់ |
| `RAG_QUESTION` | បានកំណត់ជាមុន | សំណួរសាកល្បង |

#### វគ្គ 03៖ ការវាយតម្លៃសមត្ថភាព
| អថេរ | លំនាំដើម | គោលបំណង |
|----------|---------|---------|
| `BENCH_MODELS` | `qwen3-0.6b,qwen2.5-0.5b` | ម៉ូដែលដែលត្រូវវាយតម្លៃ |
| `BENCH_ROUNDS` | `3` | ចំនួនដំណើរការម្តងហើយម្តងទៀតក្នុងមួយម៉ូដែល |
| `BENCH_PROMPT` | បានកំណត់ជាមុន | ប្រអប់បញ្ចូលសម្រាប់សាកល្បង |
| `BENCH_STREAM` | `0` | វាស់រយៈពេលរង់ចាំរហូតដល់ token ដំបូង |

#### វគ្គ 04៖ ការប្រៀបធៀបម៉ូដែល
| អថេរ | លំនាំដើម | គោលបំណង |
|----------|---------|---------|
| `SLM_ALIAS` | `qwen3-0.6b` | ម៉ូដែលភាសាតូច |
| `LLM_ALIAS` | `qwen2.5-7b` | ម៉ូដែលភាសាធំ |
| `COMPARE_PROMPT` | បានកំណត់ជាមុន | ប្រអប់បញ្ចូលសម្រាប់ប្រៀបធៀប |
| `COMPARE_RETRIES` | `2` | ចំនួនដងសាកល្បងម្តងទៀត |

#### វគ្គ 05៖ ការសម្របសម្រួលភ្នាក់ងារច្រើន
| អថេរ | លំនាំដើម | គោលបំណង |
|----------|---------|---------|
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | ម៉ូដែលភ្នាក់ងារស្រាវជ្រាវ |
| `AGENT_MODEL_EDITOR` | `qwen3-0.6b` | ម៉ូដែលភ្នាក់ងារកែសម្រួល |
| `AGENT_QUESTION` | បានកំណត់ជាមុន | សំណួរសាកល្បង |

### ការកំណត់រចនាសម្ព័ន្ធភាពជឿជាក់

| អថេរ | លំនាំដើម | គោលបំណង |
|----------|---------|---------|
| `SHOW_USAGE` | `1` | បង្ហាញការប្រើប្រាស់ token |
| `RETRY_ON_FAIL` | `1` | បើកដំណើរការតក្កវិជ្ជាសាកល្បងម្តងទៀត |
| `RETRY_BACKOFF` | `1.0` | រយៈពេលពន្យារពេលមុនពេលសាកល្បងម្តងទៀត (វិនាទី) |

## ការកំណត់រចនាសម្ព័ន្ធទូទៅ

### ការរៀបចំសម្រាប់ការអភិវឌ្ឍ (ធ្វើការកែសម្រួលរហ័ស)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen3-0.6b
BENCH_MODELS=qwen3-0.6b
SHOW_USAGE=1
```

### ការរៀបចំសម្រាប់ផលិតកម្ម (ផ្តោតលើគុណភាព)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen2.5-7b
AGENT_MODEL_PRIMARY=phi-4-mini
AGENT_MODEL_EDITOR=qwen2.5-7b
SHOW_USAGE=0
```

### ការរៀបចំសម្រាប់ការវាយតម្លៃសមត្ថភាព
```bash
BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b,qwen2.5-7b
BENCH_ROUNDS=5
BENCH_STREAM=1
```

### ឯកទេសភ្នាក់ងារច្រើន
```bash
AGENT_MODEL_PRIMARY=qwen3-0.6b        # Small default model
AGENT_MODEL_EDITOR=qwen2.5-7b         # Quality for editing
```

### ការអភិវឌ្ឍពីចម្ងាយ
```bash
FOUNDRY_LOCAL_ENDPOINT=https://dev-server.local:<port>/v1
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
```

## ម៉ូដែលដែលណែនាំ

### តាមករណីប្រើប្រាស់

**ប្រើប្រាស់ទូទៅ:**
- `phi-4-mini` - តុល្យភាពរវាងគុណភាព និងល្បឿន

**ការឆ្លើយតបរហ័ស:**
- `qwen2.5-0.5b` - លឿនខ្លាំង និងល្អសម្រាប់ការចាត់ថ្នាក់
- `phi-4-mini` - លឿន និងមានគុណភាពល្អ

**គុណភាពខ្ពស់:**
- `qwen2.5-7b` - គុណភាពល្អបំផុត ប៉ុន្តែប្រើប្រាស់ធនធានច្រើនជាង
- `phi-4-mini` - គុណភាពល្អ និងប្រើប្រាស់ធនធានតិចជាង

**ការបង្កើតកូដ:**
- `qwen2.5-coder-0.5b` - ឯកទេសសម្រាប់កូដ
- `phi-4-mini` - ការសរសេរកូដប្រើប្រាស់ទូទៅ

### តាមធនធានដែលមាន

**ធនធានតិច (< RAM 8GB):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-0.5b
SLM_ALIAS=qwen2.5-0.5b
LLM_ALIAS=phi-4-mini
```

**ធនធានមធ្យម (RAM 8-16GB):**
```bash
FOUNDRY_LOCAL_ALIAS=phi-4-mini
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-7b
```

**ធនធានច្រើន (RAM 16GB+):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-7b
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-14b
```

## ការកំណត់រចនាសម្ព័ន្ធកម្រិតខ្ពស់

### ចំណុចបញ្ចប់ផ្ទាល់ខ្លួន

```bash
# Connect to an existing service
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>

# Remote staging service
FOUNDRY_LOCAL_ENDPOINT=https://staging.internal:<port>/v1

# Remote production service
FOUNDRY_LOCAL_ENDPOINT=https://prod.internal:<port>/v1

# To change the local SDK service's listening address instead:
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>
```

### សីតុណ្ហភាព និងការយកគំរូ (បដិសេធតម្លៃក្នុងកូដ)

```python
# In your scripts/notebooks
os.environ['TEMPERATURE'] = '0.7'
os.environ['TOP_P'] = '0.9'
```

### ការរៀបចំ Azure OpenAI កូនកាត់

```bash
# Use local for development
FOUNDRY_LOCAL_ALIAS=phi-4-mini

# Configure Azure for production fallback
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
AZURE_OPENAI_API_KEY=your-key-here
```

ឧទាហរណ៍ Azure cloud ប្រើ API Foundry Models v1 ដែលមានផ្តល់ជូនទូទៅ នៅ
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; មិនចាំបាច់កំណត់ `api-version` ទេ។
សូមមើល [វដ្តជីវិត API v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

## ការដោះស្រាយបញ្ហា

### អថេរបរិស្ថានមិនត្រូវបានផ្ទុក

**រោគសញ្ញា:**
- ស្គ្រីបប្រើម៉ូដែលខុស
- មានកំហុសក្នុងការតភ្ជាប់
- មិនស្គាល់អថេរ

**ដំណោះស្រាយ:**
```bash
# 1. Verify .env exists in repository root
ls -la .env  # macOS/Linux
dir .env     # Windows

# 2. Check file is not .env.txt (Windows)
# Ensure no hidden extension

# 3. For notebooks: Restart kernel
# Kernel > Restart

# 4. For scripts: Check working directory
pwd  # Should be in Workshop or repository root
```

### បញ្ហាការតភ្ជាប់សេវាកម្ម

**រោគសញ្ញា:**
- កំហុស «បដិសេធការតភ្ជាប់»
- «សេវាកម្មមិនអាចប្រើបាន»
- កំហុសអស់ពេលរង់ចាំ

**ដំណោះស្រាយ:**
```bash
# 1. Check service status
foundry server status

# 2. Start if not running
foundry server start

# 3. Verify endpoint
# Check port in status output
foundry server status | grep "Port"

# 4. Update .env if needed
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>
```

### រកមិនឃើញម៉ូដែល

**រោគសញ្ញា:**
- កំហុស «រកមិនឃើញម៉ូដែល»
- «មិនស្គាល់ឈ្មោះក្លែងក្លាយ»

**ដំណោះស្រាយ:**
```bash
# 1. List available models
foundry model list

# 2. Load required model
foundry run phi-4-mini

# 3. Update .env with available model
FOUNDRY_LOCAL_ALIAS=<available-model>
```

### កំហុសក្នុងការនាំចូល

**រោគសញ្ញា:**
- កំហុស «រកមិនឃើញម៉ូឌុល»

**ដំណោះស្រាយ:**

```bash
# 1. Activate virtual environment
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# 2. Install dependencies
pip install -r requirements.txt
```

## ការសាកល្បងការកំណត់រចនាសម្ព័ន្ធ

### ផ្ទៀងផ្ទាត់ការផ្ទុកបរិស្ថាន

```python
# test_env.py
import os
from dotenv import load_dotenv

load_dotenv()

print("Core Configuration:")
print(f"  FOUNDRY_LOCAL_ALIAS: {os.getenv('FOUNDRY_LOCAL_ALIAS')}")
print(f"  FOUNDRY_LOCAL_ENDPOINT: {os.getenv('FOUNDRY_LOCAL_ENDPOINT') or 'auto'}")

print("\nSession 04:")
print(f"  SLM_ALIAS: {os.getenv('SLM_ALIAS')}")
print(f"  LLM_ALIAS: {os.getenv('LLM_ALIAS')}")

print("\nSession 05:")
print(f"  AGENT_MODEL_PRIMARY: {os.getenv('AGENT_MODEL_PRIMARY')}")
print(f"  AGENT_MODEL_EDITOR: {os.getenv('AGENT_MODEL_EDITOR')}")
```

### សាកល្បងការតភ្ជាប់ Foundry Local

```python
# test_connection.py
import os
from foundry_local_sdk import Configuration, FoundryLocalManager

alias = os.getenv('FOUNDRY_LOCAL_ALIAS', 'qwen3-0.6b')
endpoint = os.getenv('FOUNDRY_LOCAL_BIND_URL', 'http://127.0.0.1:0').rstrip('/')
if endpoint.endswith('/v1'):
    endpoint = endpoint[:-3]

try:
    config = Configuration(
        app_name="edgeai-for-beginners-workshop",
        web=Configuration.WebService(urls=endpoint),
    )
    FoundryLocalManager.initialize(config)
    manager = FoundryLocalManager.instance
    model = manager.catalog.get_model(alias)
    if model is None:
        raise ValueError(f"Model {alias!r} was not found in the catalog")
    model.download()
    model.load()
    manager.start_web_service()
    print(f"✓ Connected to {manager.urls[0]}/v1")
    print(f"✓ Model: {model.id}")
except Exception as e:
    print(f"✗ Connection failed: {e}")
```

## វិធីអនុវត្តល្អបំផុតសម្រាប់សុវត្ថិភាព

### ១. កុំដាក់បញ្ចូល Secrets ក្នុងឃ្លាំងកូដជាដាច់ខាត

```bash
# .gitignore should include:
.env
.env.local
*.key
```

### ២. ប្រើឯកសារ .env ដាច់ដោយឡែក

```bash
.env              # Default configuration
.env.local        # Local overrides (gitignored)
.env.production   # Production config (secure storage)
```

### ៣. ប្តូរ API Keys ជាប្រចាំ

```bash
# For Azure OpenAI or other cloud services
# Regularly rotate keys and update .env
```

### ៤. ប្រើការកំណត់រចនាសម្ព័ន្ធតាមបរិស្ថាន

```bash
# Connect to an existing development service
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1

# Or bind the local SDK web service to a custom port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Production (use secrets management)
FOUNDRY_LOCAL_ENDPOINT=${PROD_FOUNDRY_ENDPOINT}
```

## ឯកសារ SDK

- **ឃ្លាំងកូដចម្បង**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **ឯកសារ API**: ពិនិត្យឃ្លាំងកូដ SDK ដើម្បីទទួលបានព័ត៌មានថ្មីៗបំផុត

## ធនធានបន្ថែម

- `QUICK_START.md` - មគ្គុទ្ទេសក៍ចាប់ផ្តើម
- `Workshop/samples/*/README.md` - មគ្គុទ្ទេសក៍ជាក់លាក់សម្រាប់ឧទាហរណ៍

---

**បានធ្វើបច្ចុប្បន្នភាពចុងក្រោយ**: 2025-01-08  
**កំណែ**: 2.0  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->