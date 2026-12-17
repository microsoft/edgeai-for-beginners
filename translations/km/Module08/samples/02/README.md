# ឧទាហរណ៍ 02: ការរួមបញ្ចូល OpenAI SDK

បង្ហាញពីការរួមបញ្ចូលជាច្រើនជាមួយ OpenAI Python SDK ដោយគាំទ្រទាំង Microsoft Foundry Local និង Azure OpenAI ជាមួយការផ្តល់ចម្លើយជាមុខងារស្ទ្រីម និងការដោះស្រាយកំហុសដែលត្រឹមត្រូវ។

## ទិដ្ឋភាពទូទៅ

ឧទាហរណ៍នេះបង្ហាញ៖
- ការផ្លាស់ប្ដូរយ៉ាងរលូនរវាង Foundry Local និង Azure OpenAI
- ការ​ផ្តល់​ចម្លើយ​សន្ទនា​ជា​ស្ទ្រីម​សម្រាប់បទពិសោធន៍អ្នកប្រើល្អប្រសើរ
- ការ​ប្រើប្រាស់ FoundryLocalManager SDK ដោយត្រឹមត្រូវ
- ការគ្រប់គ្រងកំហុសរឹងមាំ និងយន្តការវិលត្រឡប់
- គំរូកូដដែលមានស្រាប់សម្រាប់ផលិតកម្ម

ផ្លូវ Azure cloud ប្រើ GA Microsoft Foundry Models v1 API។ កំណត់
ចំណុចបញ្ចប់ធនធានដោយគ្មានផ្លូវ; កម្មវិធីគំរូបន្ថែម `/openai/v1/` ហើយមិន
តម្រូវឱ្យមាន `api-version` ការកំណត់។

## លក្ខខណ្ឌជាមុន

- **Foundry Local**: បានដំឡើង (SDK នឹងផ្ទុកម៉ូដែលដែលបានជ្រើសរើស ហើយអាចចាប់ផ្ដើមសេវា HTTP ជាជម្រើសបាន)
- **Python**: 3.11–3.13 ជាមួយនឹងតម្រូវការរួមរបស់ Module08 និង OpenAI SDK
- **Azure OpenAI**: endpoint និង API key ត្រឹមត្រូវ (សម្រាប់ការដំណើរការអនុមានលើ cloud)

## Installation

1. **រៀបចំបរិស្ថាន Python:**
   ```cmd
   cd Module08
   py -m venv .venv
   .venv\Scripts\activate
   ```

2. **ដំឡើងភាពអាស្រ័យ:**
   ```cmd
   pip install -r requirements.txt
   ```

3. **ជ្រើសរើសម៉ូដែលមូលដ្ឋាន (ស្រេចចិត្ត):** កំណត់ `MODEL` ទៅជាឈ្មោះហៅកាត់ក្នុងកាតាឡុក; តម្លៃលំនាំដើមគឺ `qwen3-0.6b`.

ឧទាហរណ៍ការផ្សាយជាបន្តបន្ទាប់ព្រមាននៅពេលម៉ូដែលមិនបញ្ចេញអត្ថបទដែលអាចមើលឃើញ ឬឈានដល់
ដែនកំណត់លទ្ធផល។ ការឆ្លើយតបជោគជ័យ HTTP មិនមែនមានន័យជានិច្ចថាចម្លើយបានបញ្ចប់ទេ។
ជាមួយម៉ូដែល Foundry Local Qwen3 លំនាំដើម ការណែនាំចាប់ផ្ដើមរហ័សបន្ថែមនូវអ្វីដែលបានរៀបរាប់
`/no_think` ជម្រើស ហើយប្រើថូខឹនលទ្ធផលយ៉ាងតិច 512 ដើម្បីឱ្យការបង្ហាញខ្លីនេះមានកន្លែងគ្រប់គ្រាន់
សម្រាប់អត្ថបទដែលអាចមើលឃើញ។ អ្នកផ្ដល់សេវា និងឈ្មោះក្លែងក្លាយរបស់ម៉ូដែលផ្សេងទៀតនៅតែប្រើការកំណត់ដែលមានស្រាប់។

## Usage Scenarios

### Foundry Local (លំនាំដើម)

**ជម្រើស 1: ការប្រើ FoundryLocalManager (បានណែនាំ)**
```cmd
# Automatic service discovery and model management
set MODEL=qwen3-0.6b
python samples\02\sdk_quickstart.py
```

### Azure OpenAI

```cmd
# Azure OpenAI configuration
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\02\sdk_quickstart.py
```

## រៀបចំកូដ

### គំរូរបស់ Client Factory

ឧទាហរណ៍នេះប្រើគំរូ factory ដើម្បីបង្កើត client ដែលសមរម្យ៖

```python
def create_foundry_client():
    """Load a local model and create its OpenAI-compatible client."""
    alias = os.environ.get("MODEL", "qwen3-0.6b")
    FoundryLocalManager.initialize(Configuration(app_name="edgeai-sample-02"))
    manager = FoundryLocalManager.instance
    model = manager.catalog.get_model(alias)
    model.download()
    model.load()
    manager.start_web_service()
    client = OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="none")
    return client, model.id, manager, model

# After local use: client.close(); manager.stop_web_service(); model.unload(); manager.close()

def create_azure_client():
    """Create Azure OpenAI client."""
    client = OpenAI(
        base_url=f"{endpoint.rstrip('/')}/openai/v1/",
        api_key=api_key
    )
    return client, model
```

### ការ​ផ្តល់​ចម្លើយ​ជា​ស្ទ្រីម

ឧទាហរណ៍នេះបង្ហាញការស្ទ្រីមសម្រាប់ការបង្កើតចម្លើយពេលពិត៖

```python
stream = client.chat.completions.create(
    model=model,
    messages=[{"role": "user", "content": prompt}],
    stream=True
)

for chunk in stream:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
```

## អថេរបរិស្ថាន

### ការកំណត់ Foundry Local

| អថេរ | ការពិពណ៌នា | លំនាំដើម | តម្រូវឱ្យមាន |
|----------|-------------|---------|----------|
| `MODEL` | ឈ្មោះក្លែងក្លាយរបស់ Foundry Local ឬឈ្មោះការដាក់ពង្រាយរបស់ Azure | `qwen3-0.6b` | ទេ |

### ការកំណត់ Azure OpenAI

| អថេរ | ការពិពណ៌នា | តម្លៃលំនាំដើម | ចាំបាច់ |
|----------|-------------|---------|----------|
| `AZURE_OPENAI_ENDPOINT` | ចំណុចបញ្ចប់ធនធាន Azure OpenAI | - | បាទ/ចាស |
| `AZURE_OPENAI_API_KEY` | សោ API របស់ Azure OpenAI | - | បាទ/ចាស |
| `MODEL` | ឈ្មោះការដាក់ឱ្យប្រើប្រាស់ Azure | `your-deployment-name` | បាទ/ចាស |

## មុខងារខ្ពស់

### ការរកឃើញសេវាដោយស្វ័យប្រវត្តិ

ឧទាហរណ៍នេះគឺ​ស្វ័យគុណរកសេវាដែលសមរម្យ ដោយផ្អែកលើអថេរបរិស្ថាន៖

1. **របៀប Azure**: ប្រសិនបើ `AZURE_OPENAI_ENDPOINT` និង `AZURE_OPENAI_API_KEY` ត្រូវបានកំណត់
2. **Foundry Local**: ប្រើតាមលំនាំដើម នៅពេលដែលមិនបានកំណត់រចនាសម្ព័ន្ធព័ត៌មានសម្ងាត់ Azure

### ការដោះស្រាយកំហុស

- សារកំហុសច្បាស់លាស់សម្រាប់ការដោះស្រាយបញ្ហា
- សារកំហុសច្បាស់លាស់សម្រាប់ការដោះស្រាយបញ្ហា
- ការគ្រប់គ្រងករណីលើកលែងឱ្យបានត្រឹមត្រូវសម្រាប់បញ្ហាបណ្តាញ
- ការផ្ទៀងផ្ទាត់អថេរបរិស្ថានដែលត្រូវការ

## ចំណុចពិចារណាផ្នែកប្រសិទិ្ធភាព

### ការប្រៀបធៀបទៅលើក្នុងស្រុក និងពពក

**អត្ថប្រយោជន៍ Foundry Local:**
- ✅ គ្មានការចំណាយ API
- ✅ សម្ងាត់ទិន្នន័យ (ទិន្នន័យមិនចាកចេញពីឧបករណ៍)
- ✅ ចម្លើយយឺតតិចសម្រាប់ម៉ូដែលដែលគាំទ្រ
- ✅ អាចធ្វើការ​ឡើងវិញដោយអនឡាញ

**អត្ថប្រយោជន៍ Azure OpenAI:**
- ✅ ចូលដំណើរការទៅម៉ូដែលធំចុងក្រោយ
- ✅ ថាមពល throughput ខ្ពស់
- ✅ មិនត្រូវការគណនា​ទីតាំងក្នុងស្រុក
- ✅ SLA ស្តង់ដារសម្រាប់សហគ្រាស

## ការដោះស្រាយបញ្ហា

### បញ្ហាទូទៅ

1. **កំហុសក្នុងការនាំចូល SDK:**
   ```cmd
   pip install foundry-local-sdk
   ```

2. **កំហុសក្នុងការផ្ទៀងផ្ទាត់អត្តសញ្ញាណ Azure:**
   ```cmd
   # Verify your endpoint format
   echo %AZURE_OPENAI_ENDPOINT%
   # Should be: https://your-resource.openai.azure.com
   ```

3. **ម៉ូដែលមិនអាចប្រើបាន:**
   ```cmd
   # For Azure OpenAI
   # Check your deployment name in Azure Portal
   ```

### ការត្រួតពិនិត្យសុខភាព

```cmd
# Foundry Local starts its optional HTTP service through the Python SDK.

# Azure OpenAI
curl -H "api-key: %AZURE_OPENAI_API_KEY%" "%AZURE_OPENAI_ENDPOINT%/openai/v1/models"
```

## ជំហានបន្ទាប់

- **Sample 03**: ការស្វែងរកម៉ូដែល និងការវាស់ស្ទង់ប្រសិទ្ធភាព
- **Sample 04**: បង្កើតកម្មវិធី Chainlit RAG
- **Sample 05**: ការសម្របសម្រួលភ្នាក់ងារច្រើន
- **Sample 06**: ការបញ្ជូនដោយប្រើម៉ូឌែលជា​ឧបករណ៍

## ឯកសារ​យោង

- [ឯកសារ Azure OpenAI](https://learn.microsoft.com/azure/ai-services/openai/)
- [វដ្តជីវិត API របស់ Microsoft Foundry Models v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [ឯកសារយោង Foundry Local SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [ឯកសារ OpenAI Python SDK](https://github.com/openai/openai-python)
- [មគ្គុទ្ទេសក៍អំពីការបំពេញចម្លើយតាមការផ្សាយបន្តផ្ទាល់](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->