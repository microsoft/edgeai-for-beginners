# Foundry Local នៅលើ Windows និង Mac

មគ្គុទ្ទេសក៍នេះជួយអ្នកដំឡើង ដំណើរការ និងបញ្ចូល Microsoft Foundry Local ទៅក្នុងប្រព័ន្ធនៅលើ Windows និង Mac។ ជំហាន និងពាក្យបញ្ជាទាំងអស់ត្រូវបានផ្ទៀងផ្ទាត់ជាមួយឯកសារ Microsoft Learn។

- ចាប់ផ្តើម៖ https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- ស្ថាបត្យកម្ម៖ https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- ឯកសារយោង CLI៖ https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- បញ្ចូល SDK៖ https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- ចងក្រងម៉ូដែល HF (BYOM): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models
- Windows AI៖ ក្នុងតំបន់ ទល់នឹង Cloud៖ https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers

## 1) ដំឡើង / ធ្វើបច្ចុប្បន្នភាពនៅលើ Windows

- ដំឡើង៖
```cmd
winget install Microsoft.FoundryLocal
```
- ធ្វើបច្ចុប្បន្នភាព៖
```cmd
winget upgrade --id Microsoft.FoundryLocal
```
- ពិនិត្យកំណែ៖
```cmd
foundry --version
```
     
**ដំឡើង / Mac**

**macOS**: 
បើកស្ថានីយ ហើយដំណើរការពាក្យបញ្ជាខាងក្រោម៖
```bash
   brew tap microsoft/foundrylocal
   brew install foundrylocal
```

## 2) មូលដ្ឋានគ្រឹះ CLI (បីប្រភេទ)

- ម៉ូដែល៖
```cmd
foundry model --help
foundry model list
foundry run qwen3-0.6b
```
- សេវាកម្ម៖
```cmd
foundry server --help
foundry server status
foundry status
```
- ឃ្លាំងសម្ងាត់៖
```cmd
foundry cache --help
foundry cache list
```

កំណត់ចំណាំ៖
- សេវាកម្មផ្តល់ REST API ដែលឆបគ្នាជាមួយ OpenAI។ ច្រក endpoint ត្រូវបានកំណត់ថាមវន្ត; ប្រើ `foundry server status` ដើម្បីស្វែងរកវា។
- ប្រើ SDK ដើម្បីងាយស្រួល; នៅកន្លែងដែលមានការគាំទ្រ វានឹងស្វែងរក endpoint ដោយស្វ័យប្រវត្តិ។
- សម្រាប់ Windows Foundry Local v2.5.0, alias small-chat `qwen3-0.6b` ត្រូវបានដោះស្រាយទៅជា `qwen3-0.6b-generic-cpu:4`. ប្រើ alias ជាមួយ CLI និង variant ID ដែលបានដោះស្រាយក្នុងសំណើដែលឆបគ្នាជាមួយ OpenAI។ ធាតុ catalog និង variant ដែលអាចប្រើបាន អាស្រ័យលើឧបករណ៍ ផ្នែករឹង និងភាពអាចរកបាននៃ catalog; សូមពិនិត្យ `foundry model list` នៅលើម៉ាស៊ីនគោលដៅ។
- មើល [កំណត់ចំណាំការចេញផ្សាយ Foundry Local v2.5.0](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0), [មគ្គុទ្ទេសក៍ចាប់ផ្តើមរហ័ស SDK v2.5.0](https://github.com/microsoft/foundry-local/blob/releases/rel-2.5.0/README.md)និង [ឯកសារយោង SDK បច្ចុប្បន្ន](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current).

## 3) ស្វែងរក Local Endpoint (ច្រកថាមវន្ត)

Foundry Local កំណត់ច្រកថាមវន្តរាល់ពេលសេវាកម្មចាប់ផ្តើម៖
```cmd
foundry server status
```
ប្រើតម្លៃដែលបានរាយការណ៍ `http://localhost:<PORT>` ជា `base_url` របស់អ្នក ជាមួយផ្លូវដែលឆបគ្នាជាមួយ OpenAI (ឧទាហរណ៍, `/v1/chat/completions`).

## 4) ការសាកល្បងរហ័សតាមរយៈ OpenAI Python SDK

```cmd
set BASE_URL=http://localhost:PORT
python - <<PY
from openai import OpenAI
client = OpenAI(base_url="%BASE_URL%/v1", api_key="")
resp = client.chat.completions.create(
    model="qwen3-0.6b-generic-cpu:4",
    messages=[{"role":"user","content":"Say hello from Foundry Local."}],
    max_tokens=64,
)
print(resp.choices[0].message.content)
PY
```
ឯកសារយោង៖
- ការបញ្ចូល SDK៖ https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

## 5) ប្រើម៉ូដែលផ្ទាល់ខ្លួនរបស់អ្នក (ចងក្រងដោយប្រើ Olive)

ប្រសិនបើអ្នកត្រូវការម៉ូដែលដែលមិនមានក្នុង catalog សូមចងក្រងវាទៅជា ONNX សម្រាប់ Foundry Local ដោយប្រើ Olive។

លំហូរការងារកម្រិតខ្ពស់ (មើលឯកសារសម្រាប់ជំហាន):
```cmd
foundry cache cd models
foundry cache list
foundry run qwen3-0.6b
```
ឯកសារ៖
- ការចងក្រង BYOM៖ https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## 6) ដោះស្រាយបញ្ហា

- ពិនិត្យស្ថានភាពសេវាកម្ម និងកំណត់ហេតុ៖
```cmd
foundry server status
foundry status
```
- សម្អាត ឬផ្លាស់ទីឃ្លាំងសម្ងាត់៖
```cmd
foundry cache list
foundry cache remove <model>
foundry cache cd <path>
```
- ធ្វើបច្ចុប្បន្នភាពទៅកំណែ preview ចុងក្រោយ៖
```cmd
winget upgrade --id Microsoft.FoundryLocal
```

## 7) បទពិសោធន៍អ្នកអភិវឌ្ឍន៍ Windows ពាក់ព័ន្ធ

- ជម្រើស AI ក្នុងតំបន់ និង cloud នៅលើ Windows រួមមាន Foundry Local និង Windows ML៖
  https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers
- VS Code AI Toolkit ជាមួយ Foundry Local (ប្រើ `foundry server status` ដើម្បីទទួល URL endpoint ជជែក):
  https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture#key-components

[អ្នកអភិវឌ្ឍន៍ Windows បន្ទាប់](./windowdeveloper.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->