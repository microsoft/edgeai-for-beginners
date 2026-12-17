# សៀវភៅ Notebook សម្រាប់សិក្ខាសាលា - មគ្គុទ្ទេសក៍ដោះស្រាយបញ្ហា

## តារាងមាតិកា

- [បញ្ហាទូទៅ និងដំណោះស្រាយ](#common-issues-and-solutions)
- [បញ្ហាជាក់លាក់សម្រាប់វគ្គ 04](#session-04-specific-issues)
- [បញ្ហាជាក់លាក់សម្រាប់វគ្គ 05](#session-05-specific-issues)
- [បញ្ហាជាក់លាក់សម្រាប់វគ្គ 06](#session-06-specific-issues)
- [បញ្ហាជាក់លាក់តាមផ្នែករឹង](#hardware-specific-issues)
- [ពាក្យបញ្ជាវិនិច្ឆ័យ](#diagnostic-commands)
- [ស្វែងរកជំនួយ](#getting-help)

---

## បញ្ហាទូទៅ និងដំណោះស្រាយ

### 🔴 CUDA អស់អង្គចងចាំ

**សារកំហុស:**
```
CUDA failure 2: out of memory
```

**មូលហេតុដើម:** GPU មិនមាន VRAM គ្រប់គ្រាន់សម្រាប់ផ្ទុកម៉ូដែលទេ។

**ដំណោះស្រាយ:**

#### ជម្រើសទី 1៖ ប្រើកំណែ CPU (ណែនាំ)
```python
# In your notebook, update the CATALOG to use CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

#### ជម្រើសទី 2៖ ប្រើម៉ូដែលតូចជាងនៅលើ GPU
```python
# Use only the smallest model
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['general','code','summarize','classification'],'priority':1},
}
```

#### ជម្រើសទី 3៖ សម្អាតអង្គចងចាំ GPU
```bash
# Close other GPU-intensive applications
# Check GPU memory usage
nvidia-smi

# Restart Foundry Local service
foundry server stop
foundry server start
```

#### ជម្រើសទី 4៖ បង្កើនអង្គចងចាំ GPU (ប្រសិនបើអាច)
- បិទផ្ទាំងកម្មវិធីរុករក កម្មវិធីកាត់តវីដេអូ ឬកម្មវិធី GPU ផ្សេងៗ
- បន្ថយបែបផែនរូបភាពរបស់ Windows
- ប្រើ GPU ដាច់ដោយឡែក ប្រសិនបើអ្នកមាន GPU រួមបញ្ចូល និង GPU ដាច់ដោយឡែក

---

### 🔴 APIConnectionError៖ កំហុសការតភ្ជាប់

**សារកំហុស:**
```
APIConnectionError: Connection error
[Retry 1/2] Setup failed for 'phi-4-mini': APIConnectionError: Connection error.
```

**មូលហេតុដើម:** សេវា Foundry Local មិនដំណើរការ ឬមិនអាចចូលប្រើបាន។

**ដំណោះស្រាយ:**

#### ជំហានទី 1៖ ពិនិត្យស្ថានភាពសេវា
```bash
foundry server status
```

#### ជំហានទី 2៖ ចាប់ផ្ដើមសេវា ប្រសិនបើវាបានឈប់
```bash
foundry server start
```

#### ជំហានទី 3៖ ផ្ទៀងផ្ទាត់ Endpoint
```bash
# Check what port the service is using
foundry server status

# Test with curl (adjust port if different)
curl http://localhost:<port>/health
curl http://localhost:<port>/health
```

#### ជំហានទី 4៖ ផ្ទុកម៉ូដែលដែលត្រូវការ
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### ជំហានទី 5៖ ចាប់ផ្ដើម Kernel របស់ Notebook ឡើងវិញ
បន្ទាប់ពីចាប់ផ្ដើមសេវា និងផ្ទុកម៉ូដែលរួច សូមចាប់ផ្ដើម kernel របស់ notebook ឡើងវិញ ហើយដំណើរការក្រឡាទាំងអស់ម្ដងទៀត។

---

### 🔴 រកមិនឃើញម៉ូដែលក្នុងកាតាឡុក

**សារកំហុស:**
```
ValueError: Model phi-3.5-mini not found in the catalog.
[ERROR] Model 'phi-4-mini' not found in the catalog
```

**មូលហេតុដើម:** ម៉ូដែលមិនទាន់បានទាញយក ឬផ្ទុកក្នុង Foundry Local ទេ។

**ដំណោះស្រាយ:**

#### ជម្រើសទី 1៖ ទាញយក និងផ្ទុកម៉ូដែល
```bash
# List available models
foundry model list

# Download the model if not present
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the model into memory
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### ជម្រើសទី 2៖ ប្រើរបៀបជ្រើសរើសស្វ័យប្រវត្តិ
កែប្រែ CATALOG របស់អ្នកឱ្យប្រើឈ្មោះម៉ូដែលគោល (ដោយគ្មាន `-cpu` បច្ច័យ):

```python
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

Foundry Local SDK នឹងជ្រើសរើសកំណែដែលសមស្របបំផុតដោយស្វ័យប្រវត្តិ (CPU, GPU ឬ NPU) សម្រាប់ផ្នែករឹងរបស់អ្នក។

---

### 🔴 HttpResponseError៖ 500 - ផ្ទុកម៉ូដែលមិនបានសម្រេច

**សារកំហុស:**
```
HttpResponseError: 500 - Failed loading model
```

**មូលហេតុដើម:** ឯកសារម៉ូដែលខូច ឬមិនត្រូវគ្នានឹងផ្នែករឹង។

**ដំណោះស្រាយ:**

#### ទាញយកម៉ូដែលម្ដងទៀត
```bash
# Remove corrupted model
foundry cache remove phi-3.5-mini

# Download fresh copy
foundry model download phi-3.5-mini
```

#### ប្រើកំណែផ្សេង
```bash
# Try CPU variant instead
foundry run phi-3.5-mini
```

---

### 🔴 ImportError៖ រកមិនឃើញម៉ូឌុល

**សារកំហុស:**
```
ModuleNotFoundError: No module named 'foundry_local_sdk'
```

**មូលហេតុដើម:** មិនទាន់បានដំឡើងកញ្ចប់ foundry-local-sdk ទេ។

**ដំណោះស្រាយ:**

```bash
# Install SDK
pip install foundry-local-sdk==2.5.0

# Verify installation
pip show foundry-local-sdk
python -c "from foundry_local_sdk import Configuration, FoundryLocalManager; print('SDK OK')"
```

---

### � សំណើដំបូងយឺត

**រោគសញ្ញា:** ការបំពេញដំបូងចំណាយពេល 30 វិនាទីឡើងទៅ ខណៈសំណើបន្ទាប់ៗលឿន។

**មូលហេតុដើម:** នេះជាឥរិយាបថធម្មតា - សេវាកំពុងផ្ទុកម៉ូដែលទៅក្នុងអង្គចងចាំនៅពេលទទួលសំណើដំបូង។

**ដំណោះស្រាយ:**

#### ផ្ទុកម៉ូដែលជាមុន
```bash
# Download models you'll use before running notebooks
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the models you need
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

#### ទុកឱ្យសេវាដំណើរការជានិច្ច
```bash
# Start service manually and leave it running
foundry server start
```

---

## បញ្ហាជាក់លាក់សម្រាប់វគ្គ 04

### ការកំណត់ច្រកមិនត្រឹមត្រូវ

**បញ្ហា:** Notebook កំពុងប្រើ endpoint ដែលហួសសម័យ ឬមិនត្រឹមត្រូវ។

**ដំណោះស្រាយ:**

1. ពិនិត្យមើលថា Foundry Local កំពុងប្រើ endpoint មួយណា៖
```bash
foundry server status
# Use the URL shown in the status output.
```

2. កែប្រែក្រឡា 10 ក្នុង notebook៖
```python
ENDPOINT = os.getenv('FOUNDRY_LOCAL_ENDPOINT', 'http://localhost:<port>/v1')
# Replace <port> with your actual port
```

3. ចាប់ផ្ដើម kernel ឡើងវិញ ហើយដំណើរការក្រឡា 6, 8, 10, 12, 16, 20, 22 ម្ដងទៀត

---

### ជ្រើសរើសម៉ូដែលមិនត្រឹមត្រូវ

**បញ្ហា:** Notebook បង្ហាញ gpt-oss-20b ឬ qwen2.5-7b ជំនួសឱ្យ qwen2.5-1.5b

**ដំណោះស្រាយ:**

1. ចាប់ផ្ដើម kernel របស់ notebook ឡើងវិញ (សម្អាតស្ថានភាពអថេរចាស់)
2. ដំណើរការក្រឡា 10 ម្ដងទៀត (កំណត់ឈ្មោះកាត់របស់ម៉ូដែល)
3. ដំណើរការក្រឡា 12 ម្ដងទៀត (បង្ហាញការកំណត់)
4. **ផ្ទៀងផ្ទាត់:** ក្រឡា 12 គួរតែបង្ហាញ `LLM Model: qwen2.5-1.5b`

---

### ក្រឡាវិនិច្ឆ័យដំណើរការមិនជោគជ័យ

**បញ្ហា:** ក្រឡា 16 បង្ហាញ "❌ រកមិនឃើញសេវា Foundry Local!"

**ដំណោះស្រាយ:**

1. ផ្ទៀងផ្ទាត់ថាសេវាកំពុងដំណើរការ៖
```bash
foundry server status
```

2. សាកល្បង endpoint ដោយដៃ៖
```bash
curl http://localhost:<port>/v1/models
```

3. ប្រសិនបើ curl ដំណើរការ ប៉ុន្តែ notebook មិនដំណើរការ៖
   - ចាប់ផ្ដើម kernel របស់ notebook ឡើងវិញ
   - ដំណើរការក្រឡាតាមលំដាប់ឡើងវិញ៖ 6, 8, 10, 12, 14, 16

4. ប្រសិនបើ curl បរាជ័យ៖
   - ចាប់ផ្ដើមសេវា៖ `foundry server start`
   - ផ្ទុកម៉ូដែល៖ `foundry run phi-4-mini` និង `foundry run qwen2.5-1.5b`

---

### ការត្រួតពិនិត្យមុនដំណើរការបរាជ័យ

**បញ្ហា:** ក្រឡា 20 បង្ហាញកំហុសការតភ្ជាប់ ទោះបីការវិនិច្ឆ័យបានជោគជ័យក៏ដោយ

**ដំណោះស្រាយ:**

1. ពិនិត្យថាម៉ូដែលបានផ្ទុកហើយឬនៅ៖
```bash
foundry model list
# Should show phi-4-mini and qwen2.5-1.5b
```

2. ប្រសិនបើខ្វះម៉ូដែល៖
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

3. ដំណើរការក្រឡា 20 ម្ដងទៀត បន្ទាប់ពីផ្ទុកម៉ូដែលរួច

---

### ការប្រៀបធៀបបរាជ័យដោយមានតម្លៃ None

**បញ្ហា:** ក្រឡា 22 ដំណើរការចប់ ប៉ុន្តែបង្ហាញ latency ជា None

**ដំណោះស្រាយ:**

1. ពិនិត្យថាការត្រួតពិនិត្យមុនដំណើរការបានជោគជ័យជាមុន (ក្រឡា 20)
2. ដំណើរការក្រឡា 22 ម្ដងទៀត - ម៉ូដែលអាចត្រូវការពេលកម្ដៅនៅពេលសំណើដំបូង
3. ផ្ទៀងផ្ទាត់ថាម៉ូដែលទាំងពីរបានផ្ទុកហើយ៖ `foundry model list`

---

## បញ្ហាជាក់លាក់សម្រាប់វគ្គ 05

### Agent ប្រើម៉ូដែលខុស

**បញ្ហា:** Agent មិនប្រើម៉ូដែលដែលរំពឹងទុក

**ដំណោះស្រាយ:**

ផ្ទៀងផ្ទាត់ការកំណត់៖
```python
# Check which models are assigned
print(f"Researcher: {researcher.model_id}")
print(f"Editor: {editor.model_id}")
```

ចាប់ផ្ដើម kernel ឡើងវិញ ប្រសិនបើម៉ូដែលមិនត្រឹមត្រូវ។

---

### បរិបទអង្គចងចាំលើសកំណត់

**បញ្ហា:** ការឆ្លើយតបរបស់ Agent កាន់តែអន់ទៅៗតាមពេលវេលា

**ដំណោះស្រាយ:** បានដោះស្រាយដោយស្វ័យប្រវត្តិរួចហើយ - Agent រក្សាទុកតែសារ 6 ចុងក្រោយក្នុងអង្គចងចាំប៉ុណ្ណោះ។

---

## បញ្ហាជាក់លាក់សម្រាប់វគ្គ 06

### ច្រឡំរវាងម៉ូដែល CPU និង GPU

**បញ្ហា:** ទទួលបានកំហុស CUDA នៅពេលប្រើការកំណត់លំនាំដើម

**ដំណោះស្រាយ:** ឥឡូវនេះ ការកំណត់លំនាំដើមប្រើម៉ូដែល CPU។ ប្រសិនបើអ្នកឃើញកំហុស CUDA៖

1. ផ្ទៀងផ្ទាត់ថាអ្នកកំពុងប្រើកាតាឡុក CPU លំនាំដើម៖
```python
# Cell should show CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

2. ចាប់ផ្ដើម kernel ឡើងវិញ ហើយដំណើរការក្រឡាទាំងអស់ម្ដងទៀត

---

### ការរកឃើញចេតនាមិនដំណើរការ

**បញ្ហា:** Prompt ត្រូវបានបញ្ជូនទៅម៉ូដែលខុស

**ដំណោះស្រាយ:**

សាកល្បងការរកឃើញចេតនា៖
```python
# Run the intent detection test cell
for prompt in test_prompts:
    intent = detect_intent(prompt)
    print(f"{prompt[:50]}... → {intent}")
```

កែប្រែ RULES ប្រសិនបើលំនាំត្រូវការការកែតម្រូវ។

---

## បញ្ហាជាក់លាក់តាមផ្នែករឹង

### NVIDIA GPU

**ពិនិត្យស្ថានភាព GPU:**
```bash
nvidia-smi
```

**បញ្ហាទូទៅ:**
- **កម្មវិធីបញ្ជាហួសសម័យ**: ធ្វើបច្ចុប្បន្នភាពកម្មវិធីបញ្ជា NVIDIA
- **កំណែ CUDA មិនត្រូវគ្នា**: ដំឡើង Foundry Local ឡើងវិញ
- **អង្គចងចាំ GPU បែកខ្ញែក**: ចាប់ផ្ដើមប្រព័ន្ធឡើងវិញ

### Qualcomm NPU

**ពិនិត្យស្ថានភាព NPU:**
```bash
foundry device info
```

**បញ្ហាទូទៅ:**
- **មិនទាន់ដំឡើងកម្មវិធីបញ្ជា NPU**: ដំឡើងកម្មវិធីបញ្ជា Qualcomm NPU
- **មិនមានកំណែ NPU ទេ**: ប្រើកំណែ CPU
- **កំណែ Windows ចាស់ពេក**: ធ្វើបច្ចុប្បន្នភាពទៅ Windows 11 ជំនាន់ចុងក្រោយ

### ប្រព័ន្ធដែលប្រើតែ CPU

**ម៉ូដែលដែលណែនាំ:**
```python
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','general'],'priority':2},
}
```

**គន្លឹះបង្កើនប្រសិទ្ធភាព:**
- ប្រើម៉ូដែលដែលតូចបំផុត
- បន្ថយ max_tokens
- បង្កើនការអត់ធ្មត់ចំពោះសំណើដំបូង

---

## ពាក្យបញ្ជាវិនិច្ឆ័យ

### ពិនិត្យអ្វីៗទាំងអស់
```bash
# Service status
foundry server status

# List models
foundry model list

# Device info
foundry device info

# Version info
foundry --version

# Health check
curl http://localhost:<port>/health
```

### ក្នុង Python
```python
# Check SDK import
try:
    from foundry_local_sdk import Configuration, FoundryLocalManager
    print('✓ SDK imported')
except ImportError as e:
    print(f'✗ SDK import failed: {e}')

# Check service connectivity
from openai import OpenAI

try:
    client = OpenAI(base_url='http://localhost:<port>/v1', api_key='test')
    models = client.models.list()
    print(f'✓ Service reachable, {len(list(models.data))} models available')
except Exception as e:
    print(f'✗ Service not reachable: {e}')
```

---

## ស្វែងរកជំនួយ

### 1. ពិនិត្យកំណត់ហេតុ
```bash
# Windows
foundry server logs

# Or check Windows Event Viewer
# Application Logs -> Microsoft-FoundryLocal
```

### 2. បញ្ហានៅ GitHub
- ស្វែងរកបញ្ហាដែលមានស្រាប់៖ https://github.com/microsoft/Foundry-Local/issues
- បង្កើតបញ្ហាថ្មីដោយបញ្ចូល៖
  - សារកំហុស (អត្ថបទពេញលេញ)
  - លទ្ធផលពី `foundry server status`
  - លទ្ធផលពី `foundry --version`
  - ព័ត៌មាន GPU/ព័ត៌មាន NPU (nvidia-smi ជាដើម។)
  - ជំហានដើម្បីបង្កើតបញ្ហាឡើងវិញ

### 3. ឯកសារណែនាំ
- **ឃ្លាំងកូដចម្បង**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **ឯកសារយោង CLI**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **ដោះស្រាយបញ្ហា**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-troubleshooting.md

---

## បញ្ជីត្រួតពិនិត្យដំណោះស្រាយរហ័ស

នៅពេលមានបញ្ហា សូមសាកល្បងតាមលំដាប់នេះ៖

- [ ] ពិនិត្យថាសេវាកំពុងដំណើរការ៖ `foundry server status`
- [ ] ចាប់ផ្ដើមសេវាឡើងវិញ៖ `foundry server stop && foundry server start`
- [ ] ផ្ទៀងផ្ទាត់ថាមានម៉ូដែល៖ `foundry model list | grep phi-4-mini`
- [ ] ផ្ទុកម៉ូដែលដែលត្រូវការ៖ `foundry run phi-4-mini`
- [ ] ពិនិត្យអង្គចងចាំ GPU៖ `nvidia-smi` (ប្រសិនបើប្រើ NVIDIA)
- [ ] ប្រើឈ្មោះកាត់គោលដែលអាចដំណើរការជាមួយ CPU ដូចជា `qwen3-0.6b`; អនុញ្ញាតឱ្យកាតាឡុកជ្រើសរើសកំណែ
- [ ] ចាប់ផ្ដើម kernel របស់ notebook ឡើងវិញ
- [ ] សម្អាតលទ្ធផលក្នុង notebook ហើយដំណើរការក្រឡាទាំងអស់ម្ដងទៀត
- [ ] ដំឡើង SDK ឡើងវិញ៖ `pip install --upgrade --force-reinstall foundry-local-sdk==2.5.0`
- [ ] ចាប់ផ្ដើមប្រព័ន្ធឡើងវិញ (ជាជម្រើសចុងក្រោយ)

---

## គន្លឹះបង្ការបញ្ហា

### ការអនុវត្តល្អបំផុត

1. **ពិនិត្យសេវាជានិច្ចជាមុន:**
   ```bash
   foundry server status
   ```

2. **ប្រើកំណែ CPU ជាលំនាំដើម:**
   ```python
   CATALOG = {
       'qwen3-0.6b': {...},
       'qwen2.5-0.5b': {...},
   }
   ```

3. **ផ្ទុកម៉ូដែលជាមុន មុនពេលដំណើរការ notebook:**
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-1.5b
   ```

4. **ទុកឱ្យសេវាដំណើរការជានិច្ច:**
   - កុំបញ្ឈប់/និងចាប់ផ្ដើមសេវាដោយមិនចាំបាច់
   - ទុកឱ្យវាដំណើរការនៅផ្ទៃខាងក្រោយរវាងវគ្គនីមួយៗ

5. **តាមដានធនធាន:**
   - ពិនិត្យអង្គចងចាំ GPU មុនពេលដំណើរការ
   - បិទកម្មវិធី GPU ដែលមិនចាំបាច់
   - ប្រើ Task Manager / nvidia-smi

6. **ធ្វើបច្ចុប្បន្នភាពជាប្រចាំ:**
   ```bash
   winget upgrade Microsoft.FoundryLocal
   pip install --upgrade foundry-local-sdk==2.5.0
   ```

---

**បានធ្វើបច្ចុប្បន្នភាពចុងក្រោយ:** ថ្ងៃទី 8 ខែតុលា ឆ្នាំ 2025

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->