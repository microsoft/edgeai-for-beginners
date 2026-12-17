# Session 6 គំរូ: ម៉ូឌែលជាឧបករណ៍

គំរូនេះ អនុវត្ត router តិចតួច និងបញ្ជីឧបករណ៍ ដែលជ្រើសម៉ូឌែលដោយផ្អែកលើសំណើរអ្នកប្រើ ហើយហៅ endpoint របស់ Foundry Local ដែលឆបគ្នានឹង OpenAI។

## ឯកសារ
- `router.py`: បញ្ជីសាមញ្ញ និងការបង្វិលដោយ heuristic; ការរកឃើញ endpoint + ការត្រួតពិនិត្យសុខភាព។

## រត់ (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python samples\06\router.py "Explain how local-first AI improves privacy in two sentences."
```

## កំណត់ចំណាំ
- រ៉ោតទ័រផ្ទុកម៉ូដែលកាតាឡុកនីមួយៗដែលបានកំណត់រចនាសម្ព័ន្ធ ដោះស្រាយ ID វ៉ារ្យ៉ង់របស់វា ចាប់ផ្តើមសេវាកម្មបណ្ដាញ SDK ជាជម្រើស ហើយបញ្ជូនសំណើដោយប្រើ ID ទាំងនោះ។
- កំណត់រចនាសម្ព័ន្ធតាមរយៈអថេរបរិស្ថាន៖
```cmd
REM Override models per tool
set GENERAL_MODEL=qwen3-0.6b
set REASONING_MODEL=phi-3.5-mini
set CODE_MODEL=qwen2.5-0.5b
REM Or provide a full JSON registry
set TOOL_REGISTRY={"general":{"model":"qwen3-0.6b"},"reasoning":{"model":"phi-3.5-mini"},"code":{"model":"qwen2.5-0.5b"}}
```

## យោង
- Foundry Local (រៀន): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- រួមបញ្ចូលជាមួយ inference SDKs: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->