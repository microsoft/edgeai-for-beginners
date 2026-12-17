# គំរូវគ្គ 5: ការសម្របសម្រួលភ្នាក់ងារ​ច្រើន

គំរូនេះបង្ហាញលំនាំ coordinator + specialists ដោយប្រើចំណុចបញ្ចប់ OpenAI-compatible របស់ Foundry Local។

## រត់ (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python -m samples.05.agents.coordinator
```

SDK ទាញយក និងផ្ទុកលំនាំដើម `qwen3-0.6b` ម៉ូដែល បន្ទាប់មកចាប់ផ្តើមសេវា HTTP ស្រេចចិត្តរបស់វា។

## ដោះស្រាយបញ្ហា
- ប្រសិនបើ VS Code ដាក់សញ្ញា `import specialists` មិនអាចដោះស្រាយបានក្នុង `coordinator.py`, សូមប្រាកដថាអ្នករត់ជាម៉ូឌុល និង interpreter បានបង្ហាញទៅ `Module08/.venv`:
	- រត់: `python -m samples.05.agents.coordinator`
	- ជ្រើស interpreter: `Module08/.venv/Scripts/python.exe` (Ctrl+Shift+P → Python: Select Interpreter)

## ឯកសារយោង
- Foundry Local (Learn): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- ទិដ្ឋភាពទូទៅពី Azure AI Agents: https://learn.microsoft.com/azure/ai-services/agents/overview
- គំរូការហៅមុខងារ (Foundry Local): https://github.com/microsoft/Foundry-Local/tree/main/samples/python/functioncalling

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->