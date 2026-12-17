# សៀវភៅកត់ត្រាសិក្ខាសាលា - មគ្គុទ្ទេសក៍ចាប់ផ្តើមរហ័ស

## តារាងមាតិកា

- [តម្រូវការជាមុន](#prerequisites)
- [ការរៀបចំដំបូង](#initial-setup)
- [វគ្គទី 04៖ ការប្រៀបធៀបម៉ូដែល](#session-04-model-comparison)
- [វគ្គទី 05៖ កម្មវិធីសម្របសម្រួលភ្នាក់ងារច្រើន](#session-05-multi-agent-orchestrator)
- [វគ្គទី 06៖ ការបញ្ជូនទៅម៉ូដែលផ្អែកលើចេតនា](#session-06-intent-based-model-routing)
- [អថេរបរិស្ថាន](#environment-variables)
- [ពាក្យបញ្ជាទូទៅ](#common-commands)

---

## តម្រូវការជាមុន

### 1. ដំឡើង Foundry Local

**Windows:**
```bash
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**ផ្ទៀងផ្ទាត់ការដំឡើង:**
```bash
foundry --version
```

### 2. ដំឡើងភាពអាស្រ័យ Python

```bash
cd Workshop
pip install -r requirements.txt
```

ឬដំឡើងម្តងមួយៗ៖
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0" numpy requests
```

---

## ការរៀបចំដំបូង

### ចាប់ផ្តើមសេវា Foundry Local

**ចាំបាច់ត្រូវធ្វើមុនពេលដំណើរការសៀវភៅកត់ត្រាណាមួយ:**

```bash
# Start the service
foundry server start

# Verify it's running
foundry server status
```

លទ្ធផលដែលរំពឹងទុក៖
```
✅ Service started successfully
Endpoint: http://localhost:<port>
```

### ទាញយក និងផ្ទុកម៉ូដែល

សៀវភៅកត់ត្រាប្រើម៉ូដែលទាំងនេះតាមលំនាំដើម៖

```bash
# Download models (first time only - may take several minutes)
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini
foundry model download qwen2.5-0.5b

# Load models into memory
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

### ផ្ទៀងផ្ទាត់ការរៀបចំ

```bash
# List loaded models
foundry model list

# Check service health
curl http://localhost:<port>/v1/models
```

---

## វគ្គទី 04៖ ការប្រៀបធៀបម៉ូដែល

### គោលបំណង
ប្រៀបធៀបដំណើរការរវាងម៉ូដែលភាសាតូច (SLM) និងម៉ូដែលភាសាធំ (LLM).

### ការរៀបចំរហ័ស

```bash
# Start service (if not already running)
foundry server start

# Load required models
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

### ដំណើរការសៀវភៅកត់ត្រា

1. **បើក** `session04_model_compare.ipynb` ក្នុង VS Code ឬ Jupyter
2. **ចាប់ផ្តើមខឺណែលឡើងវិញ** (ខឺណែល → ចាប់ផ្តើមខឺណែលឡើងវិញ)
3. **ដំណើរការគ្រប់ក្រឡា** តាមលំដាប់

### ការកំណត់រចនាសម្ព័ន្ធសំខាន់ៗ

**ម៉ូដែលលំនាំដើម:**
- **SLM:** `phi-4-mini` (~RAM 4GB ដំណើរការលឿនជាង)
- **LLM:** `qwen2.5-1.5b` (~RAM 3GB ប្រើអង្គចងចាំបានប្រសើរ)

**អថេរបរិស្ថាន (ស្រេចចិត្ត):**
```python
import os
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'
```

### លទ្ធផលដែលរំពឹងទុក

```
================================================================================
COMPARISON SUMMARY
================================================================================
Alias                Latency(s)      Tokens     Route
--------------------------------------------------------------------------------
phi-4-mini           1.234           150        chat.completions
qwen2.5-1.5b           2.456           180        chat.completions
================================================================================

💡 SLM is 1.99x faster than LLM for this prompt
```

### ការប្ដូរតាមបំណង

**ប្រើម៉ូដែលផ្សេងៗ:**
```python
os.environ['SLM_ALIAS'] = 'phi-3.5-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
```

**ប្រអប់បញ្ចូលផ្ទាល់ខ្លួន:**
```python
os.environ['COMPARE_PROMPT'] = 'Explain quantum computing in simple terms'
```

### បញ្ជីត្រួតពិនិត្យសុពលភាព

- [ ] ក្រឡា 12 បង្ហាញម៉ូដែលត្រឹមត្រូវ (phi-4-mini, qwen2.5-1.5b)
- [ ] ក្រឡា 12 បង្ហាញ endpoint ត្រឹមត្រូវ (ច្រក <port>)
- [ ] ការធ្វើរោគវិនិច្ឆ័យនៅក្រឡា 16 ជោគជ័យ (✅ សេវាកំពុងដំណើរការ)
- [ ] ការត្រួតពិនិត្យមុនដំណើរការនៅក្រឡា 20 ជោគជ័យ (ម៉ូដែលទាំងពីរដំណើរការល្អ)
- [ ] ការប្រៀបធៀបនៅក្រឡា 22 បញ្ចប់ដោយបង្ហាញតម្លៃរយៈពេលឆ្លើយតប
- [ ] ការផ្ទៀងផ្ទាត់នៅក្រឡា 24 បង្ហាញ 🎉 ការត្រួតពិនិត្យទាំងអស់បានជោគជ័យ!

### ការប៉ាន់ស្មានពេលវេលា
- **ដំណើរការលើកដំបូង:** 5-10 នាទី (រួមទាំងការទាញយកម៉ូដែល)
- **ដំណើរការលើកបន្ទាប់ៗ:** 1-2 នាទី

---

## វគ្គទី 05៖ កម្មវិធីសម្របសម្រួលភ្នាក់ងារច្រើន

### គោលបំណង
បង្ហាញពីការសហការរវាងភ្នាក់ងារច្រើន ដោយប្រើ Foundry Local SDK - ភ្នាក់ងារធ្វើការរួមគ្នាដើម្បីបង្កើតលទ្ធផលដែលបានកែលម្អ។

### ការរៀបចំរហ័ស

```bash
# Start service
foundry server start

# Load models
foundry run phi-4-mini  # Primary model
foundry run qwen2.5-7b  # Optional: higher quality editor
```

### ដំណើរការសៀវភៅកត់ត្រា

1. **បើក** `session05_agents_orchestrator.ipynb`
2. **ចាប់ផ្តើមខឺណែលឡើងវិញ**
3. **ដំណើរការគ្រប់ក្រឡា** តាមលំដាប់

### ការកំណត់រចនាសម្ព័ន្ធសំខាន់ៗ

**ការរៀបចំលំនាំដើម (ប្រើម៉ូដែលដូចគ្នាសម្រាប់ភ្នាក់ងារទាំងពីរ):**
```python
PRIMARY_ALIAS = 'phi-4-mini'
EDITOR_ALIAS = 'phi-4-mini'  # Uses same model
```

**ការរៀបចំកម្រិតខ្ពស់ (ម៉ូដែលផ្សេងៗគ្នា):**
```python
import os
os.environ['AGENT_MODEL_PRIMARY'] = 'phi-4-mini'     # Fast for research
os.environ['AGENT_MODEL_EDITOR'] = 'qwen2.5-7b'      # High quality for editing
```

### ស្ថាបត្យកម្ម

```
User Question
    ↓
Researcher Agent (phi-4-mini)
  → Gathers bullet points
    ↓
Editor Agent (phi-4-mini or qwen2.5-7b)
  → Refines into executive summary
    ↓
Final Output
```

### លទ្ធផលដែលរំពឹងទុក

```
================================================================================
[Pipeline] Question: Explain why edge AI matters for compliance.
================================================================================

[Stage 1: Research]
Output: • Edge AI processes data locally, reducing transmission...

[Stage 2: Editorial Refinement]
Output: Executive Summary: Edge AI enhances compliance by keeping data...

[FINAL OUTPUT]
Executive Summary: Edge AI enhances compliance by keeping sensitive data
on-premises and reduces latency through local processing.

[METADATA]
Models used: {'researcher': 'phi-4-mini', 'editor': 'phi-4-mini'}
```

### ការពង្រីកមុខងារ

**បន្ថែមភ្នាក់ងារបន្ថែម:**
```python
critic = Agent(
    name='Critic',
    system='Review content for accuracy',
    client=client,
    model_id=model_id
)
```

**ការធ្វើតេស្តជាបាច់:**
```python
test_questions = [
    "What are benefits of local AI?",
    "How does RAG improve accuracy?",
]

for q in test_questions:
    result = pipeline(q, verbose=False)
    print(result['final'])
```

### ការប៉ាន់ស្មានពេលវេលា
- **ដំណើរការលើកដំបូង:** 3-5 នាទី
- **ដំណើរការលើកបន្ទាប់ៗ:** 1-2 នាទីក្នុងមួយសំណួរ

---

## វគ្គទី 06៖ ការបញ្ជូនទៅម៉ូដែលផ្អែកលើចេតនា

### គោលបំណង
បញ្ជូនប្រអប់បញ្ចូលទៅម៉ូដែលឯកទេសដោយវៃឆ្លាត ដោយផ្អែកលើចេតនាដែលបានរកឃើញ។

### ការរៀបចំរហ័ស

```bash
# Start service
foundry server start

# Load all routing models (CPU variants recommended)
foundry run qwen3-0.6b
foundry run phi-4-mini
foundry run phi-3.5-mini
```

**ចំណាំ:** តាមលំនាំដើម វគ្គទី 06 ប្រើម៉ូដែល CPU ដើម្បីធានាភាពឆបគ្នាជាអតិបរមា។

### ដំណើរការសៀវភៅកត់ត្រា

1. **បើក** `session06_models_router.ipynb`
2. **ចាប់ផ្តើមខឺណែលឡើងវិញ**
3. **ដំណើរការគ្រប់ក្រឡា** តាមលំដាប់

### ការកំណត់រចនាសម្ព័ន្ធសំខាន់ៗ

**កាតាឡុកលំនាំដើម (ម៉ូដែល CPU):**
```python
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

**ជម្រើសជំនួស (ម៉ូដែល GPU):**
```python
# Uncomment GPU catalog in Cell #6 if you have sufficient VRAM (8GB+)
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

### ការរកឃើញចេតនា

រ៉ោតទ័រប្រើលំនាំ regex ដើម្បីរកចេតនា៖

| ចេតនា | ឧទាហរណ៍លំនាំ | បញ្ជូនទៅ |
|--------|-----------------|-----------|
| `code` | "refactor", "implement function" | phi-3.5-mini |
| `classification` | "categorize", "classify this" | qwen2.5-0.5b |
| `summarize` | "summarize", "tl;dr" | qwen3-0.6b |
| `general` | អ្វីៗផ្សេងទៀត | qwen3-0.6b |

### លទ្ធផលដែលរំពឹងទុក

```
✓ Using CPU-optimized models (default configuration)
  Models: qwen3-0.6b, qwen2.5-0.5b, phi-3.5-mini

Routing prompts to specialized models...
============================================================

Prompt: Refactor this Python function for readability
  Intent: code           | Model: phi-3.5-mini
  Output: Here's a refactored version...
  Tokens: 156

Prompt: Categorize this email as urgent or normal
  Intent: classification | Model: qwen2.5-0.5b
  Output: Category: Normal
  Tokens: 45

✓ Success! All prompts routed correctly.
```

### ការប្ដូរតាមបំណង

**បន្ថែមចេតនាផ្ទាល់ខ្លួន:**
```python
import re

# Add to RULES
RULES.append((re.compile('translate|翻译', re.I), 'translation'))

# Add capability to catalog
CATALOG['qwen3-0.6b']['capabilities'].append('translation')
```

**បើកការតាមដានថូខិន:**
```python
import os
os.environ['SHOW_USAGE'] = '1'
```

### ប្ដូរទៅប្រើម៉ូដែល GPU

ប្រសិនបើអ្នកមាន VRAM 8GB ឬច្រើនជាងនេះ៖

1. នៅក្នុង **ក្រឡា #6**, ដាក់មតិយោបល់បិទកាតាឡុក CPU
2. ដកមតិយោបល់ចេញពីកាតាឡុក GPU
3. ផ្ទុកម៉ូដែល GPU៖
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-0.5b
   foundry run phi-3.5-mini
   ```
4. ចាប់ផ្តើមខឺណែលឡើងវិញ ហើយដំណើរការសៀវភៅកត់ត្រាម្តងទៀត

### ការប៉ាន់ស្មានពេលវេលា
- **ដំណើរការលើកដំបូង:** 5-10 នាទី (ការផ្ទុកម៉ូដែល)
- **ដំណើរការលើកបន្ទាប់ៗ:** 30-60 វិនាទីក្នុងមួយការធ្វើតេស្ត

---

## អថេរបរិស្ថាន

### ការកំណត់រចនាសម្ព័ន្ធសកល

កំណត់មុនពេលចាប់ផ្តើម Jupyter/VS Code៖

**Windows (Command Prompt):**
```cmd
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
set SHOW_USAGE=1
set RETRY_ON_FAIL=1
```

**Windows (PowerShell):**
```powershell
$env:FOUNDRY_LOCAL_ENDPOINT="http://localhost:<port>/v1"
$env:SHOW_USAGE="1"
$env:RETRY_ON_FAIL="1"
```

**macOS/Linux:**
```bash
export FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
export SHOW_USAGE=1
export RETRY_ON_FAIL=1
```

### ការកំណត់រចនាសម្ព័ន្ធក្នុងសៀវភៅកត់ត្រា

កំណត់នៅដើមសៀវភៅកត់ត្រាណាមួយ៖

```python
import os

# Foundry Local configuration
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'

# Model selection
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'

# Agent models
os.environ['AGENT_MODEL_PRIMARY'] = 'phi-4-mini'
os.environ['AGENT_MODEL_EDITOR'] = 'qwen2.5-7b'

# Debugging
os.environ['SHOW_USAGE'] = '1'       # Show token usage
os.environ['RETRY_ON_FAIL'] = '1'    # Enable retries
os.environ['RETRY_BACKOFF'] = '2.0'  # Retry delay
```

---

## ពាក្យបញ្ជាទូទៅ

### ការគ្រប់គ្រងសេវា

```bash
# Start service
foundry server start

# Check status
foundry server status

# Stop service
foundry server stop

# View logs
foundry server logs
```

### ការគ្រប់គ្រងម៉ូដែល

```bash
# List all available models in catalog
foundry model list

# List loaded models
foundry model list

# Download a model
foundry model download phi-4-mini

# Load a model
foundry run phi-4-mini

# Unload a model
foundry model unload phi-4-mini

# Remove a model
foundry cache remove phi-4-mini

# Get model info
foundry model info phi-4-mini
```

### ការធ្វើតេស្ត Endpoints

```bash
# Check service health
curl http://localhost:<port>/health

# List available models via API
curl http://localhost:<port>/v1/models

# Test model completion
# Use the exact variant ID returned by /v1/models, not the catalog alias.
curl http://localhost:<port>/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "qwen3-0.6b-generic-cpu:4",
    "messages": [{"role":"user","content":"Hello"}],
    "max_tokens": 50
  }'
```

### ពាក្យបញ្ជាធ្វើរោគវិនិច្ឆ័យ

```bash
# Check everything
foundry --version
foundry server status
foundry model list
foundry device info

# GPU status (NVIDIA)
nvidia-smi

# NPU status (Qualcomm)
foundry device info
```

---

## ការអនុវត្តល្អបំផុត

### មុនចាប់ផ្តើមសៀវភៅកត់ត្រាណាមួយ

1. **ពិនិត្យមើលថាសេវាកំពុងដំណើរការ:**
   ```bash
   foundry server status
   ```

2. **ផ្ទៀងផ្ទាត់ថាម៉ូដែលបានផ្ទុករួចហើយ:**
   ```bash
   foundry model list
   ```

3. **ចាប់ផ្តើមខឺណែលសៀវភៅកត់ត្រាឡើងវិញ** ប្រសិនបើដំណើរការម្តងទៀត

4. **សម្អាតលទ្ធផលទាំងអស់** ដើម្បីដំណើរការស្អាត

### ការគ្រប់គ្រងធនធាន

1. **ប្រើម៉ូដែល CPU ជាលំនាំដើម** ដើម្បីធានាភាពឆបគ្នា
2. **ប្ដូរទៅប្រើម៉ូដែល GPU** លុះត្រាតែអ្នកមាន VRAM 8GB ឬច្រើនជាងនេះ
3. **បិទកម្មវិធី GPU ផ្សេងទៀត** មុនដំណើរការ
4. **ទុកឱ្យសេវាបន្តដំណើរការ** រវាងវគ្គសៀវភៅកត់ត្រា
5. **តាមដានការប្រើប្រាស់ធនធាន** ដោយប្រើ Task Manager / nvidia-smi

### ការដោះស្រាយបញ្ហា

1. **ពិនិត្យសេវាជាមុនជានិច្ច** មុនពេលស្វែងរកបញ្ហាក្នុងកូដ
2. **ចាប់ផ្តើមខឺណែលឡើងវិញ** ប្រសិនបើឃើញការកំណត់រចនាសម្ព័ន្ធចាស់
3. **ដំណើរការក្រឡាធ្វើរោគវិនិច្ឆ័យម្តងទៀត** បន្ទាប់ពីការផ្លាស់ប្តូរណាមួយ
4. **ពិនិត្យឈ្មោះម៉ូដែល** ឱ្យត្រូវនឹងម៉ូដែលដែលបានផ្ទុក
5. **ផ្ទៀងផ្ទាត់ច្រក endpoint** ឱ្យត្រូវនឹងស្ថានភាពសេវា

---

## ឯកសារយោងរហ័ស៖ ឈ្មោះហៅក្រៅម៉ូដែល

### ម៉ូដែលទូទៅ

| ឈ្មោះហៅក្រៅ | ទំហំ | ស័ក្តិសមបំផុតសម្រាប់ | RAM/VRAM | កំណែផ្សេងៗ |
|-------|------|----------|----------|----------|
| `phi-4-mini` | ~4B | ការជជែកទូទៅ ការសង្ខេប | 4-6GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `phi-3.5-mini` | ~3.5B | ការបង្កើតកូដ ការរៀបចំកូដឡើងវិញ | 3-5GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `qwen2.5-1.5b` | ~3B | កិច្ចការទូទៅ មានប្រសិទ្ធភាព | 3-4GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-1.5b` | ~1.5B | លឿន ប្រើធនធានតិច | 2-3GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-0.5b` | ~0.5B | ការចាត់ថ្នាក់ ប្រើធនធានតិចបំផុត | 1-2GB | `-cpu`, `-cuda-gpu` |

### ការដាក់ឈ្មោះកំណែផ្សេងៗ

- **ឈ្មោះមូលដ្ឋាន** (ឧទាហរណ៍ `phi-4-mini`)៖ ជ្រើសរើសកំណែដែលស័ក្តិសមបំផុតសម្រាប់ផ្នែករឹងរបស់អ្នកដោយស្វ័យប្រវត្តិ
- **`-cpu`**: ធ្វើឱ្យប្រសើរសម្រាប់ CPU ដំណើរការបានគ្រប់ទីកន្លែង
- **`-cuda-gpu`**: ធ្វើឱ្យប្រសើរសម្រាប់ NVIDIA GPU តម្រូវឱ្យមាន VRAM 8GB ឬច្រើនជាងនេះ
- **`-npu`**: ធ្វើឱ្យប្រសើរសម្រាប់ Qualcomm NPU តម្រូវឱ្យមានកម្មវិធីបញ្ជា NPU

**អនុសាសន៍:** ប្រើឈ្មោះមូលដ្ឋាន (ដោយគ្មានបច្ច័យ) ហើយអនុញ្ញាតឱ្យ Foundry Local ជ្រើសរើសកំណែដែលស័ក្តិសមបំផុតដោយស្វ័យប្រវត្តិ។

---

## សញ្ញាបង្ហាញពីភាពជោគជ័យ

អ្នកត្រៀមខ្លួនរួចរាល់ នៅពេលឃើញ៖

✅ `foundry server status` បង្ហាញស្ថានភាព "running"
✅ `foundry model list` បង្ហាញម៉ូដែលដែលអ្នកត្រូវការ
✅ អាចចូលប្រើសេវាតាម endpoint ត្រឹមត្រូវ
✅ ការត្រួតពិនិត្យសុខភាពត្រឡប់ 200 OK
✅ ក្រឡាធ្វើរោគវិនិច្ឆ័យក្នុងសៀវភៅកត់ត្រាជោគជ័យ
✅ គ្មានកំហុសក្នុងការតភ្ជាប់នៅក្នុងលទ្ធផល

---

## ទទួលបានជំនួយ

### ឯកសារណែនាំ
- **ឃ្លាំងកូដមេ**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **ឯកសារយោង CLI**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **ការដោះស្រាយបញ្ហា**: មើល `troubleshooting.md` នៅក្នុងថតនេះ

### បញ្ហា GitHub
- https://github.com/microsoft/Foundry-Local/issues
- https://github.com/microsoft/edgeai-for-beginners/issues

---

**ធ្វើបច្ចុប្បន្នភាពចុងក្រោយ:** 8 តុលា 2025
**កំណែ:** សៀវភៅកត់ត្រាសិក្ខាសាលា 2.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->