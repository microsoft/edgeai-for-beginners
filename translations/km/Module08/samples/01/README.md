# ឧទាហរណ៍ 01: ការជជែករហ័សតាមរយៈ OpenAI SDK

ឧទាហរណ៍សាមញ្ញមួយបង្ហាញពីរបៀបប្រើ OpenAI SDK ជាមួយ Microsoft Foundry Local សម្រាប់ការសន្មត់ AI ក្នុងស្រុក។

## ទិដ្ឋភាពទូទៅ

ឧទាហរណ៍នេះបង្ហាញពីរបៀប:
- ប្រើ OpenAI Python SDK ជាមួយ Foundry Local
- ដោះស្រាយការកំណត់ទាំង Azure OpenAI និង ការកំណត់ Foundry ក្នុងស្រុក
- អនុវត្តការគ្រប់គ្រងកំហុស និងយុទ្ធសាស្ត្រការធ្លាក់ចុះ
- ប្រើ FoundryLocalManager សម្រាប់ការគ្រប់គ្រងសេវា

## តម្រូវការមុន

- **Foundry Local**: បានដំឡើង និងអាចប្រើបានតាមរយៈ PATH
- **Python**: 3.11–3.13 (តម្រូវការរួមរបស់ Module08)
- **ម៉ូដែល**: ឈ្មោះហៅកាត់របស់ម៉ូដែលដែលមាននៅក្នុង Foundry Local (default: `qwen3-0.6b`)

## ការតំឡើង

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

3. **ជ្រើសរើសម៉ូដែល (ស្រេចចិត្ត):** កំណត់ `MODEL` ទៅជាឈ្មោះក្លែងក្លាយក្នុងកាតាឡុក Foundry Local។ SDK ទាញយក និងផ្ទុកវា។

## ការប្រើប្រាស់

### Foundry Local (លំនាំដើម)

```cmd
# Using FoundryLocalManager (recommended)
python samples\01\chat_quickstart.py "Explain what Foundry Local is"

# Select another catalog alias
set MODEL=qwen2.5-0.5b
python samples\01\chat_quickstart.py "Write a welcome message"
```

### Azure OpenAI

ផ្លូវ cloud ប្រើ Microsoft Foundry Models v1 API ដែលមានជាទូទៅ សម្រាប់ប្រើប្រាស់ នៅ
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; មិនចាំបាច់កំណត់ API-version ដែលមានកាលបរិច្ឆេទទេ។

```cmd
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\01\chat_quickstart.py "Hello from Azure OpenAI"
```

## លក្ខណៈពិសេសកូដ

### ការរួមបញ្ចូល FoundryLocalManager

ឧទាហរណ៍នេះប្រើ Foundry Local SDK ផ្លូវការសម្រាប់ការគ្រប់គ្រងសេវាកម្មយ៉ាងត្រឹមត្រូវ៖

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

# Initialize Foundry Local
FoundryLocalManager.initialize(Configuration(app_name="edgeai-sample-01"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen3-0.6b")
model.download()
model.load()
manager.start_web_service()
client = OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="none")
# After use: client.close(); manager.stop_web_service(); model.unload(); manager.close()
```

### ការគ្រប់គ្រងកំហុស

គំរូនេះរាយការណ៍អំពីកំហុសក្នុងការផ្ទុកម៉ូដែល និងការស្នើសុំ។ Azure OpenAI នៅតែអាចប្រើបាន នៅពេលកំណត់រចនាសម្ព័ន្ធ endpoint និង key របស់វា។

## អថេរ​បរិយាកាស

| អថេរ | ការពិពណ៌នា | លំនាំដើម | តម្រូវឱ្យមាន |
|----------|-------------|---------|----------|
| `MODEL` | ឈ្មោះក្លែងក្លាយរបស់ Foundry Local ឬឈ្មោះការដាក់ពង្រាយ Azure | `qwen3-0.6b` | ទេ |
| `AZURE_OPENAI_ENDPOINT` | ចំណុចបញ្ចប់ធនធាន Azure OpenAI ដោយគ្មាន `/openai/v1/` | - | សម្រាប់ Azure |
| `AZURE_OPENAI_API_KEY` | សោ API របស់ Azure OpenAI | - | សម្រាប់ Azure |

## ការដោះស្រាយបញ្ហា

### បញ្ហាទូទៅ

1. **កំហុសនាំចូល SDK:** ដំឡើងតម្រូវការរបស់ Module08 ដែលបានកំណត់ជាក់លាក់។

2. **ការតភ្ជាប់ត្រូវបានបដិសេធ:**
   - បញ្ជាក់ថាឈ្មោះកាតាឡុកក្លែងក្លាយដែលបានជ្រើសរើសមាន ហើយបានដំឡើង runtime ក្នុងមូលដ្ឋាន។

3. **រកមិនឃើញម៉ូដែល:**
   - រាយបញ្ជីម៉ូដែលដែលមាន៖ `foundry model ls`
   - ពិនិត្យឈ្មោះក្លែងក្លាយដោយប្រើ `manager.catalog.list_models()` ហើយព្យាយាមទាញយកម្តងទៀត។

### ការផ្ទៀងផ្ទាត់

```cmd
# The SDK starts the optional HTTP service and discovers its URL.
```

## ឯកសារ​យោង

- [ឯកសារ Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [OpenAI Python SDK](https://github.com/openai/openai-python)
- [Foundry Local GitHub](https://github.com/microsoft/Foundry-Local)
- [យោងអំពី API ស្របនឹង OpenAI](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->